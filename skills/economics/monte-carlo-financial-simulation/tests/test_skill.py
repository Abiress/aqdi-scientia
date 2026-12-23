"""Unit test for skill: monte-carlo-financial-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_monte_carlo_financial_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("monte-carlo-financial-simulation")
    assert res["success"] is True
    assert res["validated"] is True
