"""Unit test for skill: ancient-trade-network-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_ancient_trade_network_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ancient-trade-network-analysis")
    assert res["success"] is True
    assert res["validated"] is True
