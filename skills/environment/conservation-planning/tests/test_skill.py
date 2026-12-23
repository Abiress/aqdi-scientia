"""Unit test for skill: conservation-planning."""

from core.skill_runtime.registry import SkillRegistry


def test_conservation_planning() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("conservation-planning")
    assert res["success"] is True
    assert res["validated"] is True
