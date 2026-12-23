"""Unit test for skill: medical-statistics."""

from core.skill_runtime.registry import SkillRegistry


def test_medical_statistics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("medical-statistics")
    assert res["success"] is True
    assert res["validated"] is True
