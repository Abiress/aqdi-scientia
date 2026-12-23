"""Unit test for skill: small-language-model-research."""

from core.skill_runtime.registry import SkillRegistry


def test_small_language_model_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("small-language-model-research")
    assert res["success"] is True
    assert res["validated"] is True
