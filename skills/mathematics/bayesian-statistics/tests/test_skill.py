"""Unit test for skill: bayesian-statistics."""

from core.skill_runtime.registry import SkillRegistry


def test_bayesian_statistics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("bayesian-statistics")
    assert res["success"] is True
    assert res["validated"] is True
