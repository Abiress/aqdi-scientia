"""Unit test for skill: robotic-dynamics."""

from core.skill_runtime.registry import SkillRegistry


def test_robotic_dynamics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("robotic-dynamics")
    assert res["success"] is True
    assert res["validated"] is True
