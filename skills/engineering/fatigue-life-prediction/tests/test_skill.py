"""Unit test for skill: fatigue-life-prediction."""

from core.skill_runtime.registry import SkillRegistry


def test_fatigue_life_prediction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("fatigue-life-prediction")
    assert res["success"] is True
    assert res["validated"] is True
