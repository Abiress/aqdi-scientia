"""Unit test for skill: brain-computer-interface-research."""

from core.skill_runtime.registry import SkillRegistry


def test_brain_computer_interface_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("brain-computer-interface-research")
    assert res["success"] is True
    assert res["validated"] is True
