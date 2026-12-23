"""Unit test for skill: materials-life-cycle-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_materials_life_cycle_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("materials-life-cycle-assessment")
    assert res["success"] is True
    assert res["validated"] is True
