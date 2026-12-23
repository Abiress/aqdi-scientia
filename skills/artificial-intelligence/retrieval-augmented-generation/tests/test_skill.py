"""Unit test for skill: retrieval-augmented-generation."""

from core.skill_runtime.registry import SkillRegistry


def test_retrieval_augmented_generation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("retrieval-augmented-generation")
    assert res["success"] is True
    assert res["validated"] is True
