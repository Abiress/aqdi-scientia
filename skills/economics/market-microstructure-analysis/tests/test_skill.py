"""Unit test for skill: market-microstructure-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_market_microstructure_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("market-microstructure-analysis")
    assert res["success"] is True
    assert res["validated"] is True
