"""Unit test for skill: crop-yield-prediction."""

from core.skill_runtime.registry import SkillRegistry


def test_crop_yield_prediction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("crop-yield-prediction")
    assert res["success"] is True
    assert res["validated"] is True
