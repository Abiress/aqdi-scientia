"""Unit test for skill: supply-chain-optimization."""

from core.skill_runtime.registry import SkillRegistry


def test_supply_chain_optimization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("supply-chain-optimization")
    assert res["success"] is True
    assert res["validated"] is True
