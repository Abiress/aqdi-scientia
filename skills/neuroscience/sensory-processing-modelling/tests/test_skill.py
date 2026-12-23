"""Unit test for skill: sensory-processing-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_sensory_processing_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("sensory-processing-modelling")
    assert res["success"] is True
    assert res["validated"] is True
