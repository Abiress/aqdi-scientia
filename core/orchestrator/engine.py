"""Multi-Agent Orchestrator and Research Workspace Engine."""

from __future__ import annotations

import uuid
from typing import Any

from core.agent_runtime.registry import AgentMessage, AgentProfile, AgentRegistry
from core.audit.logger import record_audit_event
from core.database.models import ResearchProject, get_session
from core.provenance.tracker import collect_software_versions, hash_bytes
from core.skill_runtime.registry import SkillRegistry
from core.tool_registry.registry import detect_scientific_tools
from core.verification.integrity import EvidenceCategory, ScientificClaim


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
        selected_agent_ids = [a.agent_id for a in agents]

        activated_skills: list[str] = []
        for a in agents:
            for s in a.required_skills:
                if s not in activated_skills:
                    activated_skills.append(s)

        plan = {
            "objective": question,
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

    def execute_research(
        self,
        research_id: str,
        skill_inputs: dict[str, dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        """Execute planned skills through selected agents and record structured messages & provenance."""
        project = self.get_research(research_id)
        skill_inputs = skill_inputs or {}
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
                payload = skill_inputs.get(skill_id, {})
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
                    claims.append(
                        ScientificClaim(
                            statement=f"Executed skill '{skill_id}' via agent '{agent_id}'.",
                            category=EvidenceCategory.D_REPRODUCIBLE_COMPUTATION,
                            sources=[f"skill://{skill_id}"],
                            verified=bool(exec_result.get("validated", False)),
                            verification_method="skill_validator",
                        ).model_dump()
                    )

        results = {
            "messages": messages,
            "skill_outputs": skill_outputs,
            "claims": claims,
            "tools_snapshot": tools_available,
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
