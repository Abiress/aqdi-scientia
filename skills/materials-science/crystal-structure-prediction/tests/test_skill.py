"""Unit test for skill: crystal-structure-prediction."""

from core.skill_runtime.registry import SkillRegistry


def test_crystal_structure_prediction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("crystal-structure-prediction")
    assert res["success"] is True
    assert res["validated"] is True
