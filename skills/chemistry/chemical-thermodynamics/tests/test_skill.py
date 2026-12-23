"""Unit test for skill: chemical-thermodynamics."""

from core.skill_runtime.registry import SkillRegistry


def test_chemical_thermodynamics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("chemical-thermodynamics")
    assert res["success"] is True
    assert res["validated"] is True
