"""Unit test for skill: high-performance-computing."""

from core.skill_runtime.registry import SkillRegistry


def test_high_performance_computing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("high-performance-computing")
    assert res["success"] is True
    assert res["validated"] is True
