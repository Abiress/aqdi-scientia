"""Unit test for skill: emergent-behaviour-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_emergent_behaviour_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("emergent-behaviour-analysis")
    assert res["success"] is True
    assert res["validated"] is True
