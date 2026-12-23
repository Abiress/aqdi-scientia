"""Unit test for skill: eeg-signal-processing."""

from core.skill_runtime.registry import SkillRegistry


def test_eeg_signal_processing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("eeg-signal-processing")
    assert res["success"] is True
    assert res["validated"] is True
