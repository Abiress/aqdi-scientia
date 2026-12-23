"""Unit test for skill: molecular-structure-prediction."""

from core.skill_runtime.registry import SkillRegistry


def test_molecular_structure_prediction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("molecular-structure-prediction")
    assert res["success"] is True
    assert res["validated"] is True
