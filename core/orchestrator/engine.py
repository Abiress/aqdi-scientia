"""Multi-Agent Orchestrator and Research Workspace Engine."""

from __future__ import annotations

import csv
import io
import json
import re
import uuid
from pathlib import Path
from typing import Any

from core.agent_runtime.registry import AgentMessage, AgentProfile, AgentRegistry
from core.audit.logger import record_audit_event
from core.config.settings import get_settings
from core.database.models import ResearchProject, get_session
from core.model_router.router import ModelRouter
from core.permissions.policy import PermissionProfile, PermissionScope, check_permission
from core.provenance.tracker import collect_software_versions, hash_bytes
from core.skill_runtime.registry import SkillRegistry
from core.tool_registry.registry import detect_scientific_tools
from core.verification.integrity import EvidenceCategory, ScientificClaim, validate_claim_integrity
from core.verification.novelty import NoveltyAssessment, NoveltyVerdict, assess_discovery_novelty
from providers.base.adapter import GenerateRequest


class MultiAgentOrchestrator:
    """Coordinates task decomposition, agent selection, skill execution, and provenance."""

    def __init__(self, database_url: str | None = None) -> None:
        self.database_url = database_url
        self.agent_registry = AgentRegistry()
        self.skill_registry = SkillRegistry()

    def create_research(
        self,
        title: str,
        question: str,
        description: str = "",
    ) -> dict[str, Any]:
        """Create a new persisted research workspace."""
        research_id = f"res-{uuid.uuid4().hex[:10]}"
        agents = self.agent_registry.select_for_question(question)
        inferred_disciplines = self.agent_registry.infer_disciplines(question)
        selected_agent_ids = [a.agent_id for a in agents]

        activated_skills: list[str] = []
        for a in agents:
            for s in a.required_skills:
                if s not in activated_skills:
                    activated_skills.append(s)

        plan = {
            "objective": question,
            "inferred_disciplines": inferred_disciplines,
            "steps": [
                {
                    "step": idx + 1,
                    "agent_id": a.agent_id,
                    "skills": a.required_skills,
                    "status": "planned",
                }
                for idx, a in enumerate(agents)
            ],
        }

        with get_session(self.database_url) as session:
            proj = ResearchProject(
                id=research_id,
                title=title,
                question=question,
                description=description,
                status="created",
                selected_agents=selected_agent_ids,
                activated_skills=activated_skills,
                plan=plan,
                results={},
                provenance={
                    "software_versions": collect_software_versions(),
                    "input_sha256": hash_bytes(question.encode("utf-8")),
                },
            )
            session.add(proj)
            session.commit()

        record_audit_event(
            event_type="research_created",
            actor="orchestrator",
            action=f"Created research {research_id}",
            status="success",
            details={"agents": selected_agent_ids, "skills": activated_skills},
            database_url=self.database_url,
        )
        return self.get_research(research_id)

    def get_research(self, research_id: str) -> dict[str, Any]:
        """Fetch research workspace state."""
        with get_session(self.database_url) as session:
            proj = session.get(ResearchProject, research_id)
            if not proj:
                raise KeyError(f"Research project '{research_id}' not found.")
            return {
                "id": proj.id,
                "title": proj.title,
                "question": proj.question,
                "description": proj.description,
                "status": proj.status,
                "selected_agents": proj.selected_agents,
                "activated_skills": proj.activated_skills,
                "plan": proj.plan,
                "results": proj.results,
                "provenance": proj.provenance,
                "created_at": proj.created_at.isoformat() if proj.created_at else None,
                "updated_at": proj.updated_at.isoformat() if proj.updated_at else None,
            }

    def list_research(self) -> list[dict[str, Any]]:
        """List all research projects."""
        with get_session(self.database_url) as session:
            rows = session.query(ResearchProject).order_by(ResearchProject.created_at.desc()).all()
            return [
                {
                    "id": r.id,
                    "title": r.title,
                    "question": r.question,
                    "status": r.status,
                    "selected_agents": r.selected_agents,
                    "created_at": r.created_at.isoformat() if r.created_at else None,
                }
                for r in rows
            ]

    def attach_file(
        self,
        research_id: str,
        filename: str,
        content: bytes,
        human_approved: bool = False,
    ) -> dict[str, Any]:
        """Attach an untrusted user file to a research workspace with permission & integrity checks."""
        decision = check_permission(
            PermissionProfile(),
            PermissionScope.UPLOAD_DATA,
            human_approved=human_approved,
        )
        if not decision.allowed:
            record_audit_event(
                event_type="file_upload_blocked",
                actor="user",
                action=f"Blocked upload '{filename}' to {research_id}",
                status="denied",
                details={"reason": decision.reason},
                database_url=self.database_url,
            )
            raise PermissionError(decision.reason)

        safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", Path(filename).name) or "dataset.dat"
        digest = hash_bytes(content)

        with get_session(self.database_url) as session:
            proj = session.get(ResearchProject, research_id)
            if not proj:
                raise KeyError(f"Research project '{research_id}' not found.")

            inputs_dir = get_settings().workspaces_dir / research_id / "inputs"
            inputs_dir.mkdir(parents=True, exist_ok=True)
            dest = inputs_dir / safe_name
            dest.write_bytes(content)

            parsed_hints = self._extract_dataset_hints(safe_name, content)
            prov = dict(proj.provenance or {})
            datasets = list(prov.get("datasets", []))
            datasets.append(
                {
                    "filename": safe_name,
                    "size_bytes": len(content),
                    "sha256": digest,
                    "hints": parsed_hints,
                }
            )
            prov["datasets"] = datasets
            proj.provenance = prov
            session.commit()

        record_audit_event(
            event_type="file_uploaded",
            actor="user",
            action=f"Uploaded '{safe_name}' to {research_id}",
            status="success",
            details={"sha256": digest, "size_bytes": len(content)},
            database_url=self.database_url,
        )
        return {"research_id": research_id, "filename": safe_name, "sha256": digest, "hints": parsed_hints}

    @staticmethod
    def _extract_dataset_hints(filename: str, content: bytes) -> dict[str, Any]:
        """Safely parse numeric/sequence/JSON hints from uploaded files without executing code."""
        text = content.decode("utf-8", errors="ignore").strip()
        hints: dict[str, Any] = {}
        lower = filename.lower()
        if lower.endswith(".json"):
            try:
                obj = json.loads(text)
                if isinstance(obj, dict):
                    hints.update(obj)
            except json.JSONDecodeError:
                pass
        elif lower.endswith(".csv"):
            reader = csv.reader(io.StringIO(text))
            nums: list[float] = []
            for row in reader:
                for cell in row:
                    try:
                        nums.append(float(cell))
                    except ValueError:
                        continue
            if nums:
                hints["values"] = nums[:1000]
        elif lower.endswith((".fasta", ".fa", ".seq")):
            seq_lines = [line.strip() for line in text.splitlines() if line.strip() and not line.startswith(">")]
            if seq_lines:
                hints["sequence"] = "".join(seq_lines)[:10000]
        else:
            nums = []
            for tok in re.split(r"[\s,;]+", text):
                try:
                    nums.append(float(tok))
                except ValueError:
                    continue
            if nums:
                hints["values"] = nums[:1000]
        return hints

    def _synthesize_results(
        self,
        question: str,
        selected_agents: list[str],
        skill_outputs: dict[str, Any],
        novelty: NoveltyAssessment,
        use_llm: bool,
    ) -> dict[str, Any]:
        """Build a deterministic synthesis summary and optionally refine it via ModelRouter."""
        agents_summary = ", ".join(selected_agents) or "none"
        total_skills = len(skill_outputs)
        succeeded_skills = sum(1 for r in skill_outputs.values() if r.get("success"))
        validated_skills = sum(
            1 for r in skill_outputs.values() if r.get("success") and r.get("validated")
        )
        deterministic_summary = (
            f"Agents [{agents_summary}] executed {succeeded_skills}/{total_skills} skills "
            f"({validated_skills} validated). Novelty verdict: {novelty.verdict.value}."
        )
        synthesis: dict[str, Any] = {
            "mode": "deterministic_fallback",
            "provider": "deterministic",
            "model_id": "none",
            "summary": deterministic_summary,
        }
        if not use_llm:
            return synthesis

        try:
            router = ModelRouter(self.database_url)
            active = router.get_active_model()
            requested_model = (
                str(active["model_name"])
                if active and active.get("model_name")
                else "auto"
            )
            resp = router.generate(
                GenerateRequest(
                    model_id=requested_model,
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a concise scientific research synthesizer. "
                                "Summarize the findings accurately without fabricating claims."
                            ),
                        },
                        {
                            "role": "user",
                            "content": (
                                f"Question: {question}\n"
                                f"Summary metrics: {deterministic_summary}\n"
                                f"Novelty note: {novelty.confidence_note}"
                            ),
                        },
                    ],
                )
            )
            return {
                "mode": "llm",
                "provider": resp.provider,
                "model_id": resp.model_id,
                "summary": resp.content,
            }
        except Exception:
            return synthesis

    def execute_research(
        self,
        research_id: str,
        skill_inputs: dict[str, dict[str, Any]] | None = None,
        local_reference_titles: list[str] | None = None,
        use_llm: bool = True,
    ) -> dict[str, Any]:
        """Execute planned skills through selected agents and record structured messages & provenance."""
        project = self.get_research(research_id)
        skill_inputs = skill_inputs or {}
        # Merge any uploaded dataset hints as default input if not explicitly overridden
        dataset_defaults: dict[str, Any] = {}
        for ds in project.get("provenance", {}).get("datasets", []):
            dataset_defaults.update(ds.get("hints", {}))

        messages: list[dict[str, Any]] = []
        skill_outputs: dict[str, Any] = {}
        claims: list[dict[str, Any]] = []
        tools_available = {t.tool_id: t.installed for t in detect_scientific_tools()}

        for agent_id in project["selected_agents"]:
            agent: AgentProfile | None = self.agent_registry.get_agent(agent_id)
            if not agent:
                continue
            messages.append(
                AgentMessage(
                    sender_agent_id="orchestrator",
                    recipient_agent_id=agent_id,
                    message_type="task_assignment",
                    payload={"question": project["question"], "skills": agent.required_skills},
                ).model_dump()
            )
            for skill_id in agent.required_skills:
                payload = skill_inputs.get(skill_id) or dataset_defaults or {}
                exec_result = self.skill_registry.execute_skill(skill_id, payload)
                skill_outputs[skill_id] = exec_result
                messages.append(
                    AgentMessage(
                        sender_agent_id=agent_id,
                        recipient_agent_id="orchestrator",
                        message_type="skill_result",
                        payload={"skill_id": skill_id, "result": exec_result},
                    ).model_dump()
                )
                if exec_result.get("success"):
                    claim = ScientificClaim(
                        statement=f"Executed skill '{skill_id}' via agent '{agent_id}'.",
                        category=EvidenceCategory.D_REPRODUCIBLE_COMPUTATION,
                        sources=[f"skill://{skill_id}"],
                        verified=bool(exec_result.get("validated", False)),
                        verification_method="skill_validator",
                    )
                    valid_claim, _ = validate_claim_integrity(claim)
                    if valid_claim:
                        claims.append(claim.model_dump())

        computational_support = any(
            bool(r.get("success")) and bool(r.get("validated"))
            for r in skill_outputs.values()
        )
        novelty = assess_discovery_novelty(
            question=project["question"],
            computational_support=computational_support,
            local_reference_titles=local_reference_titles,
        )
        if novelty.verdict == NoveltyVerdict.POTENTIALLY_NOVEL:
            claims.append(
                ScientificClaim(
                    statement=novelty.confidence_note,
                    category=EvidenceCategory.H_PROPOSED_HYPOTHESES,
                    sources=[w.doi or w.url or w.title for w in novelty.closest_works[:2]],
                    verified=False,
                    verification_method="novelty_assessment",
                ).model_dump()
            )
        elif novelty.verdict == NoveltyVerdict.UNKNOWN_INSUFFICIENT_EVIDENCE:
            claims.append(
                ScientificClaim(
                    statement=novelty.confidence_note,
                    category=EvidenceCategory.I_UNVERIFIED_AI_SUGGESTION,
                    sources=[],
                    verified=False,
                    verification_method="novelty_assessment",
                ).model_dump()
            )

        synthesis = self._synthesize_results(
            question=project["question"],
            selected_agents=project["selected_agents"],
            skill_outputs=skill_outputs,
            novelty=novelty,
            use_llm=use_llm,
        )

        results = {
            "messages": messages,
            "skill_outputs": skill_outputs,
            "claims": claims,
            "novelty_assessment": novelty.model_dump(),
            "tools_snapshot": tools_available,
            "synthesis": synthesis,
        }

        with get_session(self.database_url) as session:
            proj = session.get(ResearchProject, research_id)
            assert proj is not None
            proj.status = "completed"
            proj.results = results
            session.commit()

        record_audit_event(
            event_type="research_executed",
            actor="orchestrator",
            action=f"Executed research {research_id}",
            status="success",
            details={"skills_run": list(skill_outputs.keys())},
            database_url=self.database_url,
        )
        return self.get_research(research_id)

    def solve_command(
        self,
        command: str,
        all_fields: bool = False,
        file_path: Path | None = None,
        human_approved_file: bool = False,
        local_reference_titles: list[str] | None = None,
        use_llm: bool = True,
    ) -> dict[str, Any]:
        """One-command end-to-end solver: create workspace, select specialists (or all 10 fields), execute, and assess novelty."""
        proj = self.create_research(
            title=command[:80],
            question=command,
            description="Single-command discovery & synthesis run",
        )
        research_id = proj["id"]

        if all_fields:
            all_agents = self.agent_registry.list_agents()
            all_skills = self.skill_registry.list_skills()
            # Engage one representative skill from all 20 scientific disciplines and matching agents
            first_skill_per_cat: dict[str, str] = {}
            for s in all_skills:
                if s.category_folder not in first_skill_per_cat:
                    first_skill_per_cat[s.category_folder] = s.skill_id
            activated = list(first_skill_per_cat.values())

            selected_ids: list[str] = []
            for a in all_agents:
                if any(req in activated for req in a.required_skills) or a.discipline_folder not in {
                    self.agent_registry.get_agent(aid).discipline_folder  # type: ignore[union-attr]
                    for aid in selected_ids
                }:
                    selected_ids.append(a.agent_id)
                if len(selected_ids) >= 20:
                    break
            with get_session(self.database_url) as session:
                db_proj = session.get(ResearchProject, research_id)
                assert db_proj is not None
                db_proj.selected_agents = selected_ids
                db_proj.activated_skills = activated
                session.commit()

        if file_path is not None:
            self.attach_file(
                research_id=research_id,
                filename=file_path.name,
                content=file_path.read_bytes(),
                human_approved=human_approved_file,
            )

        return self.execute_research(
            research_id=research_id,
            local_reference_titles=local_reference_titles,
            use_llm=use_llm,
        )
