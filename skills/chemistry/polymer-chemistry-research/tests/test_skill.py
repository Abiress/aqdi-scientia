"""Unit test for skill: polymer-chemistry-research."""

from core.skill_runtime.registry import SkillRegistry


def test_polymer_chemistry_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("polymer-chemistry-research")
    assert res["success"] is True
    assert res["validated"] is True
