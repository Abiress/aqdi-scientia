"""Unit test for skill: fertilizer-optimization."""

from core.skill_runtime.registry import SkillRegistry


def test_fertilizer_optimization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("fertilizer-optimization")
    assert res["success"] is True
    assert res["validated"] is True
