"""Unit test for skill: archaeological-site-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_archaeological_site_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("archaeological-site-analysis")
    assert res["success"] is True
    assert res["validated"] is True
