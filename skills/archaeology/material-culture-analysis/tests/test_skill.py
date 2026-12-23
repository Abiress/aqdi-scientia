"""Unit test for skill: material-culture-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_material_culture_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("material-culture-analysis")
    assert res["success"] is True
    assert res["validated"] is True
