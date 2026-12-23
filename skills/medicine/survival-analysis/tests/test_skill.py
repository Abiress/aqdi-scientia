"""Unit test for skill: survival-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_survival_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("survival-analysis")
    assert res["success"] is True
    assert res["validated"] is True
