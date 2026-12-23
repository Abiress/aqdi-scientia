"""Unit test for skill: optimization-algorithms."""

from core.skill_runtime.registry import SkillRegistry


def test_optimization_algorithms() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("optimization-algorithms")
    assert res["success"] is True
    assert res["validated"] is True
