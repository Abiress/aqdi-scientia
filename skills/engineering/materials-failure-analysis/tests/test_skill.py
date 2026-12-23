"""Unit test for skill: materials-failure-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_materials_failure_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("materials-failure-analysis")
    assert res["success"] is True
    assert res["validated"] is True
