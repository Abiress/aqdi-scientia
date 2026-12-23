"""Unit test for skill: fossil-image-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_fossil_image_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("fossil-image-analysis")
    assert res["success"] is True
    assert res["validated"] is True
