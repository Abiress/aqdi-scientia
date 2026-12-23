"""Unit test for skill: precision-agriculture-planning."""

from core.skill_runtime.registry import SkillRegistry


def test_precision_agriculture_planning() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("precision-agriculture-planning")
    assert res["success"] is True
    assert res["validated"] is True
