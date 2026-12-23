"""Unit test for skill: operations-research-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_operations_research_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("operations-research-modelling")
    assert res["success"] is True
    assert res["validated"] is True
