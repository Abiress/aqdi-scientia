"""Unit test for skill: laboratory-quality-control."""

from core.skill_runtime.registry import SkillRegistry


def test_laboratory_quality_control() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("laboratory-quality-control")
    assert res["success"] is True
    assert res["validated"] is True
