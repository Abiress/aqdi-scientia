"""Unit test for skill: solvent-property-prediction."""

from core.skill_runtime.registry import SkillRegistry


def test_solvent_property_prediction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("solvent-property-prediction")
    assert res["success"] is True
    assert res["validated"] is True
