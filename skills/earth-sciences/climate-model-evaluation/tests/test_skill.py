"""Unit test for skill: climate-model-evaluation."""

from core.skill_runtime.registry import SkillRegistry


def test_climate_model_evaluation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("climate-model-evaluation")
    assert res["success"] is True
    assert res["validated"] is True
