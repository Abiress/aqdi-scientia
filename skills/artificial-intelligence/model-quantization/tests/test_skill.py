"""Unit test for skill: model-quantization."""

from core.skill_runtime.registry import SkillRegistry


def test_model_quantization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("model-quantization")
    assert res["success"] is True
    assert res["validated"] is True
