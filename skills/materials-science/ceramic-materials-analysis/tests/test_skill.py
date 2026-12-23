"""Unit test for skill: ceramic-materials-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_ceramic_materials_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ceramic-materials-analysis")
    assert res["success"] is True
    assert res["validated"] is True
