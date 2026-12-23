"""Unit test for skill: reaction-kinetics."""

from core.skill_runtime.registry import SkillRegistry


def test_reaction_kinetics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("reaction-kinetics")
    assert res["success"] is True
    assert res["validated"] is True
