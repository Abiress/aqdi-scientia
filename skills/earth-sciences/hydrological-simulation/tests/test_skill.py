"""Unit test for skill: hydrological-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_hydrological_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("hydrological-simulation")
    assert res["success"] is True
    assert res["validated"] is True
