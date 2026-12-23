"""Unit test for skill: superconductivity-research."""

from core.skill_runtime.registry import SkillRegistry


def test_superconductivity_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("superconductivity-research")
    assert res["success"] is True
    assert res["validated"] is True
