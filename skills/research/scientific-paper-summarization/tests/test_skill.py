"""Unit test for skill: scientific-paper-summarization."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_paper_summarization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-paper-summarization")
    assert res["success"] is True
    assert res["validated"] is True
