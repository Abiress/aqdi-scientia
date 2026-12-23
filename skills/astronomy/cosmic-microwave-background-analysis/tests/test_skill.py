"""Unit test for skill: cosmic-microwave-background-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_cosmic_microwave_background_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("cosmic-microwave-background-analysis")
    assert res["success"] is True
    assert res["validated"] is True
