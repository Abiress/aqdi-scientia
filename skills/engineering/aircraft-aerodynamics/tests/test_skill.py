"""Unit test for skill: aircraft-aerodynamics."""

from core.skill_runtime.registry import SkillRegistry


def test_aircraft_aerodynamics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("aircraft-aerodynamics")
    assert res["success"] is True
    assert res["validated"] is True
