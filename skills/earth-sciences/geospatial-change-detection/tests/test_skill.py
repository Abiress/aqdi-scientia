"""Unit test for skill: geospatial-change-detection."""

from core.skill_runtime.registry import SkillRegistry


def test_geospatial_change_detection() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("geospatial-change-detection")
    assert res["success"] is True
    assert res["validated"] is True
