"""Unit test for skill: drug-target-interaction-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_drug_target_interaction_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("drug-target-interaction-analysis")
    assert res["success"] is True
    assert res["validated"] is True
