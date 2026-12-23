"""Unit test for skill: computational-neuroscience."""

from core.skill_runtime.registry import SkillRegistry


def test_computational_neuroscience() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("computational-neuroscience")
    assert res["success"] is True
    assert res["validated"] is True
