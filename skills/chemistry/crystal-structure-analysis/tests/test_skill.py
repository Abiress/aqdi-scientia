"""Unit test for skill: crystal-structure-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_crystal_structure_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("crystal-structure-analysis")
    assert res["success"] is True
    assert res["validated"] is True
