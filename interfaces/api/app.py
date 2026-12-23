"""Versioned FastAPI REST API for AQDI Scientia."""

from __future__ import annotations

import json
from contextlib import asynccontextmanager
from typing import Any

from fastapi import Depends, FastAPI, File, Form, Header, HTTPException, UploadFile
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field

from core.agent_runtime.registry import AgentRegistry
from core.config.settings import get_settings
from core.database.models import init_db
from core.model_router.router import ModelRouter
from core.orchestrator.engine import MultiAgentOrchestrator
from core.skill_runtime.registry import SkillRegistry
from core.tool_registry.registry import detect_scientific_tools
from core.verification.integrity import (
    verify_numerical_tolerance,
    verify_symbolic_equality,
)
from core.verification.novelty import assess_discovery_novelty


@asynccontextmanager
async def _lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="AQDI Scientia API",
    description="Open-source multi-agent scientific intelligence and execution platform.",
    version="0.2.0",
    lifespan=_lifespan,
)


def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    """Enforce optional API key in deployed environments when SCIENTIA_API_KEY is set."""
    configured = get_settings().scientia_api_key
    if configured and x_api_key != configured:
        raise HTTPException(status_code=401, detail="Invalid or missing X-API-Key")


class SkillInstallRequest(BaseModel):
    skill_id: str


class ModelConfigureRequest(BaseModel):
    provider: str
    model_name: str
    license_name: str = "unknown"


class ResearchCreateRequest(BaseModel):
    title: str
    question: str
    description: str = ""


class ResearchExecuteRequest(BaseModel):
    skill_inputs: dict[str, dict[str, Any]] = Field(default_factory=dict)


class VerificationRequest(BaseModel):
    mode: str = "symbolic"  # symbolic | numerical
    lhs: str | None = None
    rhs: str | None = None
    computed: float | None = None
    expected: float | None = None
    rel_tol: float = 1e-6


class NoveltyCheckRequest(BaseModel):
    question: str
    computational_support: bool = False
    local_reference_titles: list[str] = Field(default_factory=list)
    similarity_threshold: float = 0.35


class SolveRequest(BaseModel):
    command: str
    all_fields: bool = False
    local_reference_titles: list[str] = Field(default_factory=list)


@app.get("/api/v1/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "aqdi-scientia", "version": "0.2.0"}


@app.get("/api/v1/agents")
def list_agents(discipline: str | None = None) -> dict[str, Any]:
    agents = AgentRegistry().list_agents(discipline=discipline)
    return {"total": len(agents), "agents": [a.model_dump() for a in agents]}


@app.get("/api/v1/agents/{agent_id}")
def get_agent(agent_id: str) -> dict[str, Any]:
    agent = AgentRegistry().get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent.model_dump()


@app.get("/api/v1/skills")
def list_skills(category: str | None = None, q: str | None = None) -> dict[str, Any]:
    reg = SkillRegistry()
    items = reg.search_skills(q) if q else reg.list_skills(category=category)
    return {"total": len(items), "skills": [s.model_dump() for s in items]}


@app.get("/api/v1/skills/{skill_id}")
def get_skill(skill_id: str) -> dict[str, Any]:
    try:
        return SkillRegistry().activate_skill(skill_id).model_dump()
    except KeyError:
        raise HTTPException(status_code=404, detail="Skill not found")


@app.post("/api/v1/skills/install", dependencies=[Depends(require_api_key)])
def install_skill(body: SkillInstallRequest) -> dict[str, Any]:
    init_db()
    try:
        return SkillRegistry().install_skill(body.skill_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Skill not found")


@app.delete("/api/v1/skills/{skill_id}", dependencies=[Depends(require_api_key)])
def remove_skill(skill_id: str) -> dict[str, Any]:
    init_db()
    return SkillRegistry().remove_skill(skill_id)


@app.get("/api/v1/models")
def list_models() -> dict[str, Any]:
    init_db()
    router = ModelRouter()
    return {
        "providers": router.detect_available_providers(),
        "provider_metadata": router.list_provider_metadata(),
        "active_model": router.get_active_model(),
        "discovered_models": [m.model_dump() for m in router.list_all_models()],
    }


@app.get("/api/v1/models/providers")
def list_model_providers(group: str | None = None) -> dict[str, Any]:
    """List all supported model providers (local, indian, chinese, global)."""
    items = ModelRouter().list_provider_metadata()
    if group:
        items = [p for p in items if p["group"] == group.lower()]
    return {"total": len(items), "providers": items}


@app.post("/api/v1/models/configure", dependencies=[Depends(require_api_key)])
def configure_model(body: ModelConfigureRequest) -> dict[str, Any]:
    init_db()
    try:
        return ModelRouter().configure_active_model(body.provider, body.model_name, body.license_name)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.get("/api/v1/tools")
def list_tools() -> dict[str, Any]:
    tools = detect_scientific_tools()
    return {"total": len(tools), "tools": [t.model_dump() for t in tools]}


@app.post("/api/v1/research", dependencies=[Depends(require_api_key)])
def create_research(body: ResearchCreateRequest) -> dict[str, Any]:
    init_db()
    return MultiAgentOrchestrator().create_research(body.title, body.question, body.description)


@app.get("/api/v1/research/{research_id}")
def get_research(research_id: str) -> dict[str, Any]:
    init_db()
    try:
        return MultiAgentOrchestrator().get_research(research_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Research project not found")


@app.post("/api/v1/research/{research_id}/upload", dependencies=[Depends(require_api_key)])
async def upload_research_file(
    research_id: str,
    file: UploadFile = File(...),
    human_approved: bool = Form(False),
) -> dict[str, Any]:
    """Upload a dataset/file to a research workspace (requires explicit human_approved=true)."""
    init_db()
    content = await file.read()
    try:
        return MultiAgentOrchestrator().attach_file(
            research_id=research_id,
            filename=file.filename or "uploaded_data.txt",
            content=content,
            human_approved=human_approved,
        )
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc))
    except KeyError:
        raise HTTPException(status_code=404, detail="Research project not found")


@app.post("/api/v1/research/{research_id}/execute", dependencies=[Depends(require_api_key)])
def execute_research(research_id: str, body: ResearchExecuteRequest | None = None) -> dict[str, Any]:
    init_db()
    try:
        return MultiAgentOrchestrator().execute_research(
            research_id, skill_inputs=body.skill_inputs if body else None
        )
    except KeyError:
        raise HTTPException(status_code=404, detail="Research project not found")


@app.get("/api/v1/research/{research_id}/export")
def export_research(research_id: str, fmt: str = "markdown") -> Any:
    init_db()
    try:
        proj = MultiAgentOrchestrator().get_research(research_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Research project not found")

    if fmt == "json":
        return proj
    md = (
        f"# {proj['title']} ({proj['id']})\n\n"
        f"**Question:** {proj['question']}\n\n"
        f"**Status:** {proj['status']}\n\n"
        f"**Agents:** {', '.join(proj['selected_agents'])}\n\n"
        f"**Skills:** {', '.join(proj['activated_skills'])}\n\n"
        f"## Provenance\n```json\n{json.dumps(proj['provenance'], indent=2)}\n```\n\n"
        f"## Results\n```json\n{json.dumps(proj['results'], indent=2)}\n```\n"
    )
    return PlainTextResponse(content=md, media_type="text/markdown")


@app.get("/api/v1/research/{research_id}/results")
def get_research_results(research_id: str) -> dict[str, Any]:
    init_db()
    try:
        return MultiAgentOrchestrator().get_research(research_id)["results"]
    except KeyError:
        raise HTTPException(status_code=404, detail="Research project not found")


@app.get("/api/v1/research/{research_id}/provenance")
def get_research_provenance(research_id: str) -> dict[str, Any]:
    init_db()
    try:
        return MultiAgentOrchestrator().get_research(research_id)["provenance"]
    except KeyError:
        raise HTTPException(status_code=404, detail="Research project not found")


@app.post("/api/v1/verification")
def verify_claim(body: VerificationRequest) -> dict[str, Any]:
    if body.mode == "symbolic":
        if body.lhs is None or body.rhs is None:
            raise HTTPException(status_code=400, detail="lhs and rhs required for symbolic verification")
        return verify_symbolic_equality(body.lhs, body.rhs).model_dump()
    if body.mode == "numerical":
        if body.computed is None or body.expected is None:
            raise HTTPException(status_code=400, detail="computed and expected required for numerical verification")
        return verify_numerical_tolerance(body.computed, body.expected, rel_tol=body.rel_tol).model_dump()
    raise HTTPException(status_code=400, detail="Unsupported verification mode")


@app.post("/api/v1/solve", dependencies=[Depends(require_api_key)])
def solve_command_api(body: SolveRequest) -> dict[str, Any]:
    """One-command solve & discovery across selected specialists or all 10 scientific disciplines."""
    init_db()
    return MultiAgentOrchestrator().solve_command(
        command=body.command,
        all_fields=body.all_fields,
        local_reference_titles=body.local_reference_titles or None,
    )


@app.post("/api/v1/discovery/novelty")
def check_discovery_novelty(body: NoveltyCheckRequest) -> dict[str, Any]:
    """Assess whether a finding is SIMILAR_TO_EXISTING, POTENTIALLY_NOVEL, or UNKNOWN_INSUFFICIENT_EVIDENCE."""
    return assess_discovery_novelty(
        question=body.question,
        computational_support=body.computational_support,
        local_reference_titles=body.local_reference_titles or None,
        similarity_threshold=body.similarity_threshold,
    ).model_dump()


@app.get("/api/v1/system/status")
def system_status() -> dict[str, Any]:
    init_db()
    agents = AgentRegistry().list_agents()
    skills_reg = SkillRegistry()
    skills = skills_reg.list_skills()
    installed_skills = skills_reg.list_installed_skills()
    tools = detect_scientific_tools()
    projects = MultiAgentOrchestrator().list_research()
    return {
        "agents_registered": len(agents),
        "skills_registered": len(skills),
        "skills_installed": len(installed_skills),
        "tools_installed": sum(1 for t in tools if t.installed),
        "tools_total": len(tools),
        "research_projects": len(projects),
        "active_model": ModelRouter().get_active_model(),
    }
