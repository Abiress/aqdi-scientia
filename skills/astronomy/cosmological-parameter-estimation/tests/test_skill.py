"""Unit test for skill: cosmological-parameter-estimation."""

from core.skill_runtime.registry import SkillRegistry


def test_cosmological_parameter_estimation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("cosmological-parameter-estimation")
    assert res["success"] is True
    assert res["validated"] is True
