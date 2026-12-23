"""Unit test for skill: game-theory-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_game_theory_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("game-theory-analysis")
    assert res["success"] is True
    assert res["validated"] is True
