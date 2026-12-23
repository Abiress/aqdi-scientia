"""Unit test for skill: comparative-civilization-research."""

from core.skill_runtime.registry import SkillRegistry


def test_comparative_civilization_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("comparative-civilization-research")
    assert res["success"] is True
    assert res["validated"] is True
