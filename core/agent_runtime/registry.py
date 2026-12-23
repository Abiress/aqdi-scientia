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

    def select_for_question(self, question: str, max_agents: int = 3) -> list[AgentProfile]:
        """Select relevant specialist agents for a research question using keyword & discipline matching."""
        if not self._agents:
            self.load()
        q_lower = question.lower()
        scored: list[tuple[int, AgentProfile]] = []
        for agent in self._agents.values():
            score = 0
            for token in (
                agent.name.lower().split()
                + agent.discipline.lower().split()
                + agent.specialisation.lower().split()
            ):
                if len(token) > 3 and token in q_lower:
                    score += 2
            for skill in agent.required_skills + agent.optional_skills:
                for part in skill.split("-"):
                    if len(part) > 3 and part in q_lower:
                        score += 1
            if score > 0:
                scored.append((score, agent))

        scored.sort(key=lambda item: (-item[0], item[1].number))
        selected = [a for _, a in scored[:max_agents]]
        if not selected and "interdisciplinary-discovery-scientist" in self._agents:
            selected = [self._agents["interdisciplinary-discovery-scientist"]]
        return selected
