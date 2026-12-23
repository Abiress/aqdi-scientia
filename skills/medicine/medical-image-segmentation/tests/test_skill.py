"""Unit test for skill: medical-image-segmentation."""

from core.skill_runtime.registry import SkillRegistry


def test_medical_image_segmentation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("medical-image-segmentation")
    assert res["success"] is True
    assert res["validated"] is True
