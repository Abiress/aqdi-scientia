"""Unit test for skill: chemical-safety-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_chemical_safety_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("chemical-safety-assessment")
    assert res["success"] is True
    assert res["validated"] is True
