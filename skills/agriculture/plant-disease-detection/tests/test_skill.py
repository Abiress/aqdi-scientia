"""Unit test for skill: plant-disease-detection."""

from core.skill_runtime.registry import SkillRegistry


def test_plant_disease_detection() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("plant-disease-detection")
    assert res["success"] is True
    assert res["validated"] is True
