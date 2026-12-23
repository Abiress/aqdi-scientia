"""Unit test for skill: statistical-visualization."""

from core.skill_runtime.registry import SkillRegistry


def test_statistical_visualization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("statistical-visualization")
    assert res["success"] is True
    assert res["validated"] is True
