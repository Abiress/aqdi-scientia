"""Unit test for skill: neuroscience-data-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_neuroscience_data_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neuroscience-data-analysis")
    assert res["success"] is True
    assert res["validated"] is True
