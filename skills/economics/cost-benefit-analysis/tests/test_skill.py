"""Unit test for skill: cost-benefit-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_cost_benefit_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("cost-benefit-analysis")
    assert res["success"] is True
    assert res["validated"] is True
