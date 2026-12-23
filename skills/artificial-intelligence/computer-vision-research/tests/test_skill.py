"""Unit test for skill: computer-vision-research."""

from core.skill_runtime.registry import SkillRegistry


def test_computer_vision_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("computer-vision-research")
    assert res["success"] is True
    assert res["validated"] is True
