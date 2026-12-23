"""Unit test for skill: network-optimization."""

from core.skill_runtime.registry import SkillRegistry


def test_network_optimization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("network-optimization")
    assert res["success"] is True
    assert res["validated"] is True
