"""Unit test for skill: spectroscopic-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_spectroscopic_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("spectroscopic-analysis")
    assert res["success"] is True
    assert res["validated"] is True
