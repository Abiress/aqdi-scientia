"""Unit test for skill: stoichiometric-calculations."""

from core.skill_runtime.registry import SkillRegistry


def test_stoichiometric_calculations() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("stoichiometric-calculations")
    assert res["success"] is True
    assert res["validated"] is True
