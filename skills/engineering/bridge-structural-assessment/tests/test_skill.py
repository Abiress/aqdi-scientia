"""Unit test for skill: bridge-structural-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_bridge_structural_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("bridge-structural-assessment")
    assert res["success"] is True
    assert res["validated"] is True
