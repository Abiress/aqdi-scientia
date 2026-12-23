"""Unit test for skill: radiology-image-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_radiology_image_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("radiology-image-analysis")
    assert res["success"] is True
    assert res["validated"] is True
