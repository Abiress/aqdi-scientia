"""Unit test for skill: historical-climate-reconstruction."""

from core.skill_runtime.registry import SkillRegistry


def test_historical_climate_reconstruction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("historical-climate-reconstruction")
    assert res["success"] is True
    assert res["validated"] is True
