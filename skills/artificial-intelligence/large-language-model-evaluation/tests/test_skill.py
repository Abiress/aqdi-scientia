"""Unit test for skill: large-language-model-evaluation."""

from core.skill_runtime.registry import SkillRegistry


def test_large_language_model_evaluation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("large-language-model-evaluation")
    assert res["success"] is True
    assert res["validated"] is True
