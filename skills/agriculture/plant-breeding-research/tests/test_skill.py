"""Unit test for skill: plant-breeding-research."""

from core.skill_runtime.registry import SkillRegistry


def test_plant_breeding_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("plant-breeding-research")
    assert res["success"] is True
    assert res["validated"] is True
