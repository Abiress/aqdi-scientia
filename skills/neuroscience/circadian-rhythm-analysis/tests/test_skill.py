"""Unit test for skill: circadian-rhythm-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_circadian_rhythm_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("circadian-rhythm-analysis")
    assert res["success"] is True
    assert res["validated"] is True
