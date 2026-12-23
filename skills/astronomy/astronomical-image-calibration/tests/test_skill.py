"""Unit test for skill: astronomical-image-calibration."""

from core.skill_runtime.registry import SkillRegistry


def test_astronomical_image_calibration() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("astronomical-image-calibration")
    assert res["success"] is True
    assert res["validated"] is True
