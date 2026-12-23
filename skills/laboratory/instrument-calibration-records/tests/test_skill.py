"""Unit test for skill: instrument-calibration-records."""

from core.skill_runtime.registry import SkillRegistry


def test_instrument_calibration_records() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("instrument-calibration-records")
    assert res["success"] is True
    assert res["validated"] is True
