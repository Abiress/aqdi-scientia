"""Unit test for skill: language-cognition-research."""

from core.skill_runtime.registry import SkillRegistry


def test_language_cognition_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("language-cognition-research")
    assert res["success"] is True
    assert res["validated"] is True
