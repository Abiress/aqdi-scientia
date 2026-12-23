"""Unit test for skill: inorganic-compound-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_inorganic_compound_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("inorganic-compound-analysis")
    assert res["success"] is True
    assert res["validated"] is True
