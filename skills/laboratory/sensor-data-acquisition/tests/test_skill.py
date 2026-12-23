"""Unit test for skill: sensor-data-acquisition."""

from core.skill_runtime.registry import SkillRegistry


def test_sensor_data_acquisition() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("sensor-data-acquisition")
    assert res["success"] is True
    assert res["validated"] is True
