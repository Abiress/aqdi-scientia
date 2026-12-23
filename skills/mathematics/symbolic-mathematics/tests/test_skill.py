"""Unit test for skill: symbolic-mathematics."""

from core.skill_runtime.registry import SkillRegistry


def test_symbolic_mathematics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("symbolic-mathematics")
    assert res["success"] is True
    assert res["validated"] is True
