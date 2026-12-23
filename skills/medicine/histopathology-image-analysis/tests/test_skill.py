"""Unit test for skill: histopathology-image-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_histopathology_image_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("histopathology-image-analysis")
    assert res["success"] is True
    assert res["validated"] is True
