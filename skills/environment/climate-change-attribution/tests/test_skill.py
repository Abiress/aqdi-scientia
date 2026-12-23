"""Unit test for skill: climate-change-attribution."""

from core.skill_runtime.registry import SkillRegistry


def test_climate_change_attribution() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("climate-change-attribution")
    assert res["success"] is True
    assert res["validated"] is True
