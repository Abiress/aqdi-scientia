"""Unit test for skill: model-compression."""

from core.skill_runtime.registry import SkillRegistry


def test_model_compression() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("model-compression")
    assert res["success"] is True
    assert res["validated"] is True
