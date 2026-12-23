"""Unit test for skill: novel-hypothesis-generation."""

from core.skill_runtime.registry import SkillRegistry


def test_novel_hypothesis_generation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("novel-hypothesis-generation")
    assert res["success"] is True
    assert res["validated"] is True
