"""Tests for all 100 specialised scientific agents."""

from core.agent_runtime.registry import AgentRegistry
from core.skill_runtime.registry import SkillRegistry


def test_all_100_agents_registered_and_unique() -> None:
    agent_reg = AgentRegistry()
    agents = agent_reg.list_agents()
    assert len(agents) == 100

    ids = [a.agent_id for a in agents]
    numbers = [a.number for a in agents]
    assert len(set(ids)) == 100
    assert numbers == list(range(1, 101))


def test_agent_required_skills_exist_in_skill_registry() -> None:
    agent_reg = AgentRegistry()
    skill_reg = SkillRegistry()
    skill_ids = {s.skill_id for s in skill_reg.list_skills()}

    for agent in agent_reg.list_agents():
        assert len(agent.required_skills) >= 1
        for sid in agent.required_skills + agent.optional_skills:
            assert sid in skill_ids, f"Agent {agent.agent_id} references unknown skill {sid}"


def test_agent_selection_for_thermal_conductivity() -> None:
    agent_reg = AgentRegistry()
    selected = agent_reg.select_for_question(
        "Investigate whether a proposed material could have unusual thermal conductivity."
    )
    assert len(selected) == 3
    disciplines = {a.discipline_folder for a in selected}
    assert len(disciplines) >= 2
    astro = agent_reg.get_agent("astrobiologist")
    assert astro is not None
    assert "astrobiology-literature-review" in astro.required_skills


def test_discipline_inference_for_diverse_projects() -> None:
    agent_reg = AgentRegistry()

    battery_discs = agent_reg.infer_disciplines(
        "Design a solid-state lithium battery electrolyte with high ionic conductivity"
    )
    assert "materials-science" in battery_discs

    econ_discs = agent_reg.infer_disciplines(
        "Optimize supply chain portfolio risk and linear programming"
    )
    assert "economics" in econ_discs

    bio_agents = agent_reg.select_for_question(
        "Analyze CRISPR gene editing and protein folding stability"
    )
    assert any(a.discipline_folder == "biology" for a in bio_agents)

    astro_agents = agent_reg.select_for_question(
        "Detect exoplanet transit signals in telescope photometry"
    )
    assert any(a.discipline_folder == "astronomy" for a in astro_agents)
