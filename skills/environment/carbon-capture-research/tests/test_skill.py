"""Unit test for skill: carbon-capture-research."""

from core.skill_runtime.registry import SkillRegistry


def test_carbon_capture_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("carbon-capture-research")
    assert res["success"] is True
    assert res["validated"] is True
