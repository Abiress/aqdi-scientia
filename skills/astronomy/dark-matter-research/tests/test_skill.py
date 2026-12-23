"""Unit test for skill: dark-matter-research."""

from core.skill_runtime.registry import SkillRegistry


def test_dark_matter_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("dark-matter-research")
    assert res["success"] is True
    assert res["validated"] is True
