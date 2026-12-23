"""Unit test for skill: green-chemistry-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_green_chemistry_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("green-chemistry-assessment")
    assert res["success"] is True
    assert res["validated"] is True
