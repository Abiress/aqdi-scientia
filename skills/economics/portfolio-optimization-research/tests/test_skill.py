"""Unit test for skill: portfolio-optimization-research."""

from core.skill_runtime.registry import SkillRegistry


def test_portfolio_optimization_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("portfolio-optimization-research")
    assert res["success"] is True
    assert res["validated"] is True
