"""Unit test for skill: plant-phenotyping."""

from core.skill_runtime.registry import SkillRegistry


def test_plant_phenotyping() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("plant-phenotyping")
    assert res["success"] is True
    assert res["validated"] is True
