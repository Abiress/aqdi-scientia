"""Unit test for skill: multimodal-model-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_multimodal_model_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("multimodal-model-analysis")
    assert res["success"] is True
    assert res["validated"] is True
