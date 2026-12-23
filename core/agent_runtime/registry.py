"""Agent schema, registry loader, and runtime for AQDI Scientia."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field

from core.config.settings import get_settings
from core.permissions.policy import PermissionProfile


class AgentProfile(BaseModel):
    """Complete specification of a specialised scientific agent."""

    agent_id: str
    number: int
    name: str
    discipline: str
    discipline_folder: str
    specialisation: str
    system_instructions: str
    required_skills: list[str] = Field(default_factory=list)
    optional_skills: list[str] = Field(default_factory=list)
    available_tools: list[str] = Field(default_factory=list)
    model_requirements: dict[str, Any] = Field(default_factory=dict)
    input_schema: dict[str, Any] = Field(default_factory=dict)
    output_schema: dict[str, Any] = Field(default_factory=dict)
    permission_profile: PermissionProfile = Field(default_factory=PermissionProfile)
    execution_limits: dict[str, int] = Field(
        default_factory=lambda: {"max_steps": 10, "timeout_seconds": 60}
    )
    verification_strategy: str = ""
    evaluation_suite: list[str] = Field(default_factory=list)
    version: str = "1.0.0"


class AgentMessage(BaseModel):
    """Structured message passed between agents during orchestration."""

    sender_agent_id: str
    recipient_agent_id: str
    message_type: str  # task_assignment | skill_result | verification_request | synthesis
    payload: dict[str, Any] = Field(default_factory=dict)


class AgentRegistry:
    """Loads and queries all registered scientific agents."""

    def __init__(self, agents_dir: Path | None = None) -> None:
        self.agents_dir = agents_dir or get_settings().agents_dir
        self._agents: dict[str, AgentProfile] = {}

    def load(self) -> dict[str, AgentProfile]:
        registry_file = self.agents_dir / "registry.json"
        if not registry_file.exists():
            return {}
        data = json.loads(registry_file.read_text(encoding="utf-8"))
        self._agents = {}
        for entry in data.get("agents", []):
            profile_path = self.agents_dir / entry["path"]
            if profile_path.exists():
                raw = json.loads(profile_path.read_text(encoding="utf-8"))
                profile = AgentProfile.model_validate(raw)
                self._agents[profile.agent_id] = profile
        return self._agents

    def list_agents(self, discipline: str | None = None) -> list[AgentProfile]:
        if not self._agents:
            self.load()
        agents = list(self._agents.values())
        if discipline:
            agents = [a for a in agents if a.discipline_folder == discipline or a.discipline.lower() == discipline.lower()]
        return sorted(agents, key=lambda a: a.number)

    def get_agent(self, agent_id: str) -> AgentProfile | None:
        if not self._agents:
            self.load()
        return self._agents.get(agent_id)

    def infer_disciplines(self, question: str) -> list[str]:
        """Infer which scientific discipline folders are needed for a natural-language project."""
        q_lower = question.lower()
        discipline_keywords: dict[str, set[str]] = {
            "physics": {"physics", "quantum", "photon", "laser", "plasma", "nuclear", "relativity", "thermodynamic", "thermal", "phonon", "superconduct", "condensed", "fluid", "optics", "particle"},
            "mathematics": {"math", "algebra", "calculus", "equation", "integral", "derivative", "matrix", "eigenvalue", "topology", "prime", "probability", "bayesian", "theorem", "proof", "optimization"},
            "chemistry": {"chemistry", "chemical", "molecule", "molecular", "reaction", "catalyst", "catalysis", "battery", "electrolyte", "electrode", "polymer", "crystal", "solvent", "spectroscopy", "synthesis"},
            "biology": {"biology", "dna", "rna", "gene", "genetic", "genome", "protein", "crispr", "cell", "microbe", "virus", "immune", "phylogenetic", "evolution", "enzyme"},
            "medicine": {"medicine", "clinical", "drug", "pharma", "disease", "patient", "tumor", "cancer", "epidemiology", "brain", "neural", "neuron", "radiology", "biomarker", "vaccine"},
            "earth-sciences": {"earth", "geology", "seismic", "earthquake", "volcano", "ocean", "climate", "atmosphere", "hydrology", "groundwater", "glacier", "fossil", "mineral", "soil"},
            "astronomy": {"astronomy", "space", "orbit", "orbital", "planet", "exoplanet", "star", "stellar", "galaxy", "cosmology", "black hole", "telescope", "solar", "gravitational wave", "astrobiology"},
            "engineering": {"engineering", "mechanical", "electrical", "circuit", "robot", "robotics", "aerospace", "aircraft", "bridge", "structural", "finite element", "hvac", "turbine", "semiconductor", "nanotech"},
            "computer-science": {"ai", "machine learning", "deep learning", "neural network", "transformer", "llm", "vision", "nlp", "cybersecurity", "distributed", "qubit", "quantum computing", "algorithm"},
            "interdisciplinary": {"archaeology", "radiocarbon", "anthropology", "agriculture", "crop", "food", "veterinary", "economics", "finance", "supply chain", "complex system", "network science"},
        }
        scores: list[tuple[int, str]] = []
        for disc, kws in discipline_keywords.items():
            hits = sum(1 for kw in kws if kw in q_lower)
            if hits > 0:
                scores.append((hits, disc))
        scores.sort(key=lambda item: -item[0])
        return [disc for _, disc in scores]

    def select_for_question(self, question: str, max_agents: int = 3) -> list[AgentProfile]:
        """Select relevant specialist agents using discipline inference, stem matching, and skill matching."""
        if not self._agents:
            self.load()
        q_lower = question.lower()
        q_tokens = {t.strip(".,?!:;()[]{}") for t in q_lower.split() if len(t) > 3}
        inferred_disciplines = set(self.infer_disciplines(question))

        # Expand key scientific concepts for accurate cross-disciplinary routing
        expansions: dict[str, set[str]] = {
            "thermal": {"thermodynamic", "thermodynamics", "heat", "condensed", "solid"},
            "conductivity": {"condensed", "solid", "materials", "semiconductor", "electronic"},
            "material": {"materials", "crystal", "condensed", "solid"},
            "battery": {"electrochemistry", "battery", "materials", "energy"},
            "electrolyte": {"electrochemistry", "materials", "polymer", "chemical"},
            "quantum": {"quantum", "qubit", "entanglement"},
            "gene": {"genetic", "genomics", "dna", "rna"},
            "crispr": {"crispr", "genetic", "synthetic", "dna"},
            "exoplanet": {"exoplanet", "photometric", "orbital", "astrobiology"},
            "climate": {"climatologist", "atmospheric", "greenhouse", "carbon"},
        }
        expanded_tokens = set(q_tokens)
        for tok in q_tokens:
            for key, syns in expansions.items():
                if tok.startswith(key):
                    expanded_tokens |= syns

        def _token_match(a_tok: str, b_tok: str) -> bool:
            if a_tok == b_tok:
                return True
            if len(a_tok) >= 5 and len(b_tok) >= 5:
                return a_tok.startswith(b_tok[:5]) or b_tok.startswith(a_tok[:5])
            return False

        scored: list[tuple[int, AgentProfile]] = []
        for agent in self._agents.values():
            score = 0
            if agent.discipline_folder in inferred_disciplines:
                score += 4
            if agent.name.lower() in q_lower:
                score += 6
            agent_tokens = {
                t.strip(".,?!:;()[]{}")
                for t in (agent.name + " " + agent.discipline + " " + agent.specialisation).lower().split()
                if len(t) > 3
            }
            for qt in expanded_tokens:
                if any(_token_match(qt, at) for at in agent_tokens):
                    score += 2
            for skill in agent.required_skills:
                skill_tokens = {p for p in skill.split("-") if len(p) > 3}
                for qt in expanded_tokens:
                    if any(_token_match(qt, st) for st in skill_tokens):
                        score += 3
            for skill in agent.optional_skills:
                skill_tokens = {p for p in skill.split("-") if len(p) > 3}
                for qt in expanded_tokens:
                    if any(_token_match(qt, st) for st in skill_tokens):
                        score += 1
            if score > 0:
                scored.append((score, agent))

        scored.sort(key=lambda item: (-item[0], item[1].number))
        selected: list[AgentProfile] = []
        seen_disciplines: set[str] = set()
        # First pass: encourage cross-disciplinary diversity among top matches
        for _, agent in scored:
            if agent.discipline_folder not in seen_disciplines:
                selected.append(agent)
                seen_disciplines.add(agent.discipline_folder)
                if len(selected) >= max_agents:
                    break
        # Second pass: fill remaining slots with highest-scoring specialists
        if len(selected) < max_agents:
            for _, agent in scored:
                if agent not in selected:
                    selected.append(agent)
                    if len(selected) >= max_agents:
                        break
        if not selected and "interdisciplinary-discovery-scientist" in self._agents:
            selected = [self._agents["interdisciplinary-discovery-scientist"]]
        return selected
