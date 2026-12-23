"""Unit test for skill: biological-network-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_biological_network_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("biological-network-analysis")
    assert res["success"] is True
    assert res["validated"] is True
