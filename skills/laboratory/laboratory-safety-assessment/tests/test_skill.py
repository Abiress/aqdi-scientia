"""Unit test for skill: laboratory-safety-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_laboratory_safety_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("laboratory-safety-assessment")
    assert res["success"] is True
    assert res["validated"] is True
