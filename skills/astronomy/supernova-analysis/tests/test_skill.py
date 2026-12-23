"""Unit test for skill: supernova-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_supernova_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("supernova-analysis")
    assert res["success"] is True
    assert res["validated"] is True
