"""Unit test for skill: geophysical-data-interpretation."""

from core.skill_runtime.registry import SkillRegistry


def test_geophysical_data_interpretation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("geophysical-data-interpretation")
    assert res["success"] is True
    assert res["validated"] is True
