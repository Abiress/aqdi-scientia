"""Unit test for skill: dark-energy-research."""

from core.skill_runtime.registry import SkillRegistry


def test_dark_energy_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("dark-energy-research")
    assert res["success"] is True
    assert res["validated"] is True
