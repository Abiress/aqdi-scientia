"""Unit test for skill: nanoparticle-size-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_nanoparticle_size_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("nanoparticle-size-analysis")
    assert res["success"] is True
    assert res["validated"] is True
