"""Unit test for skill: plant-genome-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_plant_genome_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("plant-genome-analysis")
    assert res["success"] is True
    assert res["validated"] is True
