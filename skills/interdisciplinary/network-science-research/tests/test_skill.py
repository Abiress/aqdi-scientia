"""Unit test for skill: network-science-research."""

from core.skill_runtime.registry import SkillRegistry


def test_network_science_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("network-science-research")
    assert res["success"] is True
    assert res["validated"] is True
