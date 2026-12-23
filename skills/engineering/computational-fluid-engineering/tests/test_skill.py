"""Unit test for skill: computational-fluid-engineering."""

from core.skill_runtime.registry import SkillRegistry


def test_computational_fluid_engineering() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("computational-fluid-engineering")
    assert res["success"] is True
    assert res["validated"] is True
