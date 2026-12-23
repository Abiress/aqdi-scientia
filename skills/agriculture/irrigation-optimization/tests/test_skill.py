"""Unit test for skill: irrigation-optimization."""

from core.skill_runtime.registry import SkillRegistry


def test_irrigation_optimization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("irrigation-optimization")
    assert res["success"] is True
    assert res["validated"] is True
