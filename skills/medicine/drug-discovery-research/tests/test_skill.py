"""Unit test for skill: drug-discovery-research."""

from core.skill_runtime.registry import SkillRegistry


def test_drug_discovery_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("drug-discovery-research")
    assert res["success"] is True
    assert res["validated"] is True
