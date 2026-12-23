"""Unit test for skill: fermentation-process-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_fermentation_process_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("fermentation-process-modelling")
    assert res["success"] is True
    assert res["validated"] is True
