"""Unit test for skill: battery-materials-discovery."""

from core.skill_runtime.registry import SkillRegistry


def test_battery_materials_discovery() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("battery-materials-discovery")
    assert res["success"] is True
    assert res["validated"] is True
