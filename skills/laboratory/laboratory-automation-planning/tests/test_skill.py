"""Unit test for skill: laboratory-automation-planning."""

from core.skill_runtime.registry import SkillRegistry


def test_laboratory_automation_planning() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("laboratory-automation-planning")
    assert res["success"] is True
    assert res["validated"] is True
