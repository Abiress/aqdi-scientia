"""Unit test for skill: bibliometric-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_bibliometric_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("bibliometric-analysis")
    assert res["success"] is True
    assert res["validated"] is True
