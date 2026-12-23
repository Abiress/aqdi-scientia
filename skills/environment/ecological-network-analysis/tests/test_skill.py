"""Unit test for skill: ecological-network-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_ecological_network_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ecological-network-analysis")
    assert res["success"] is True
    assert res["validated"] is True
