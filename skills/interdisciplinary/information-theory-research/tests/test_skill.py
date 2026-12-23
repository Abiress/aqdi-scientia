"""Unit test for skill: information-theory-research."""

from core.skill_runtime.registry import SkillRegistry


def test_information_theory_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("information-theory-research")
    assert res["success"] is True
    assert res["validated"] is True
