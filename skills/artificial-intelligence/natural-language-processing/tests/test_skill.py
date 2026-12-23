"""Unit test for skill: natural-language-processing."""

from core.skill_runtime.registry import SkillRegistry


def test_natural_language_processing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("natural-language-processing")
    assert res["success"] is True
    assert res["validated"] is True
