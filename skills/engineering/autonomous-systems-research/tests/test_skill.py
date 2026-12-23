"""Unit test for skill: autonomous-systems-research."""

from core.skill_runtime.registry import SkillRegistry


def test_autonomous_systems_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("autonomous-systems-research")
    assert res["success"] is True
    assert res["validated"] is True
