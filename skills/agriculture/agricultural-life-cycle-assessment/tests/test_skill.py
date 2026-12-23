"""Unit test for skill: agricultural-life-cycle-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_agricultural_life_cycle_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("agricultural-life-cycle-assessment")
    assert res["success"] is True
    assert res["validated"] is True
