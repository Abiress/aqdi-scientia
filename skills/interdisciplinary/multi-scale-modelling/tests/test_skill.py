"""Unit test for skill: multi-scale-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_multi_scale_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("multi-scale-modelling")
    assert res["success"] is True
    assert res["validated"] is True
