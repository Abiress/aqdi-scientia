"""Unit test for skill: seismic-signal-processing."""

from core.skill_runtime.registry import SkillRegistry


def test_seismic_signal_processing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("seismic-signal-processing")
    assert res["success"] is True
    assert res["validated"] is True
