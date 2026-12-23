"""Unit test for skill: life-cycle-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_life_cycle_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("life-cycle-assessment")
    assert res["success"] is True
    assert res["validated"] is True
