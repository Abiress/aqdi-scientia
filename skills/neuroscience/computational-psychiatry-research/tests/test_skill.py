"""Unit test for skill: computational-psychiatry-research."""

from core.skill_runtime.registry import SkillRegistry


def test_computational_psychiatry_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("computational-psychiatry-research")
    assert res["success"] is True
    assert res["validated"] is True
