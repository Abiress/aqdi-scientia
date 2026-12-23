"""Unit test for skill: alloy-composition-optimization."""

from core.skill_runtime.registry import SkillRegistry


def test_alloy_composition_optimization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("alloy-composition-optimization")
    assert res["success"] is True
    assert res["validated"] is True
