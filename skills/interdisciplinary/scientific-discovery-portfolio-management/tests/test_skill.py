"""Unit test for skill: scientific-discovery-portfolio-management."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_discovery_portfolio_management() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-discovery-portfolio-management")
    assert res["success"] is True
    assert res["validated"] is True
