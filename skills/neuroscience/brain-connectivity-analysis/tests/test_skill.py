"""Unit test for skill: brain-connectivity-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_brain_connectivity_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("brain-connectivity-analysis")
    assert res["success"] is True
    assert res["validated"] is True
