"""Unit test for skill: seed-trait-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_seed_trait_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("seed-trait-analysis")
    assert res["success"] is True
    assert res["validated"] is True
