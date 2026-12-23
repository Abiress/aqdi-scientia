"""AQDI Scientia — Scientific Intelligence Dashboard (Streamlit)."""

from __future__ import annotations

import streamlit as st

from core.agent_runtime.registry import AgentRegistry
from core.audit.logger import list_audit_events
from core.database.models import init_db
from core.model_router.router import ModelRouter
from core.orchestrator.engine import MultiAgentOrchestrator
from core.skill_runtime.registry import SkillRegistry
from core.tool_registry.registry import detect_scientific_tools
from core.verification.integrity import verify_symbolic_equality

st.set_page_config(page_title="AQDI SCIENTIA", layout="wide")
init_db()

st.title("AQDI SCIENTIA")
st.caption("Every Discipline. Every Discovery. One Scientific Intelligence.")

agent_reg = AgentRegistry()
skill_reg = SkillRegistry()
router = ModelRouter()
orchestrator = MultiAgentOrchestrator()

agents = agent_reg.list_agents()
skills = skill_reg.list_skills()
installed_skills = skill_reg.list_installed_skills()
tools = detect_scientific_tools()
providers = router.detect_available_providers()
projects = orchestrator.list_research()

section = st.sidebar.radio(
    "Navigation",
    [
        "Command Centre",
        "Scientific Agent Directory",
        "Scientific Skill Marketplace",
        "Research Workspace",
        "Model & Provider Manager",
        "Scientific Tool Registry",
        "Verification Centre",
        "Execution History",
    ],
)

if section == "Command Centre":
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Registered Agents", len(agents))
    col2.metric("Registered Skills", len(skills))
    col3.metric("Installed Skills", len(installed_skills))
    col4.metric("Installed Tools", f"{sum(t.installed for t in tools)}/{len(tools)}")
    st.subheader("Active Model Configuration")
    st.json(router.get_active_model() or {"mode": "offline_deterministic"})
    st.subheader("Research Projects")
    st.dataframe(projects)

elif section == "Scientific Agent Directory":
    disciplines = sorted({a.discipline for a in agents})
    sel = st.selectbox("Filter by Discipline", ["All"] + disciplines)
    filtered = agents if sel == "All" else [a for a in agents if a.discipline == sel]
    st.dataframe([{"#": a.number, "id": a.agent_id, "name": a.name, "discipline": a.discipline} for a in filtered])

elif section == "Scientific Skill Marketplace":
    q = st.text_input("Search 500 Skills")
    items = skill_reg.search_skills(q) if q else skills[:50]
    st.dataframe([{"#": s.number, "id": s.skill_id, "category": s.category, "name": s.name} for s in items])

elif section == "Research Workspace":
    with st.form("new_research"):
        title = st.text_input("Title", "Thermal Conductivity Investigation")
        question = st.text_area("Research Question", "Investigate anomalous thermal conductivity in layered crystals.")
        uploaded_file = st.file_uploader("Optional Dataset / Input File (CSV, JSON, FASTA, TXT)")
        human_approved = st.checkbox("I approve uploading and processing this file in the isolated sandbox", value=False)
        submitted = st.form_submit_button("Create & Run Research")
        if submitted and title and question:
            proj = orchestrator.create_research(title=title, question=question)
            if uploaded_file is not None:
                try:
                    orchestrator.attach_file(
                        proj["id"],
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        human_approved=human_approved,
                    )
                except PermissionError as exc:
                    st.error(str(exc))
            done = orchestrator.execute_research(proj["id"])
            st.success(f"Completed {done['id']}")
            st.json(done)

elif section == "Model & Provider Manager":
    st.json(providers)

elif section == "Scientific Tool Registry":
    st.dataframe([t.model_dump() for t in tools])

elif section == "Verification Centre":
    lhs = st.text_input("LHS Expression", "(x + 1)**2")
    rhs = st.text_input("RHS Expression", "x**2 + 2*x + 1")
    if st.button("Verify Symbolic Equality"):
        st.json(verify_symbolic_equality(lhs, rhs).model_dump())

elif section == "Execution History":
    st.dataframe(list_audit_events(limit=50))
