"""Unit test for skill: brain-signal-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_brain_signal_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("brain-signal-analysis")
    assert res["success"] is True
    assert res["validated"] is True
