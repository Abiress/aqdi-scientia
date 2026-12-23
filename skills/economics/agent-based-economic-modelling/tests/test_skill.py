"""Unit test for skill: agent-based-economic-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_agent_based_economic_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("agent-based-economic-modelling")
    assert res["success"] is True
    assert res["validated"] is True
