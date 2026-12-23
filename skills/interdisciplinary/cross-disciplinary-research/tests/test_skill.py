"""Unit test for skill: cross-disciplinary-research."""

from core.skill_runtime.registry import SkillRegistry


def test_cross_disciplinary_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("cross-disciplinary-research")
    assert res["success"] is True
    assert res["validated"] is True
