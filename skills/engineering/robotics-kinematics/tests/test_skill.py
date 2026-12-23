"""Unit test for skill: robotics-kinematics."""

from core.skill_runtime.registry import SkillRegistry


def test_robotics_kinematics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("robotics-kinematics")
    assert res["success"] is True
    assert res["validated"] is True
