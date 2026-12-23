"""Unit test for skill: environmental-toxicity-research."""

from core.skill_runtime.registry import SkillRegistry


def test_environmental_toxicity_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("environmental-toxicity-research")
    assert res["success"] is True
    assert res["validated"] is True
