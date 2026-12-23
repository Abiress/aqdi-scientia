"""Unit test for skill: differential-equations."""

from core.skill_runtime.registry import SkillRegistry


def test_differential_equations() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("differential-equations")
    assert res["success"] is True
    assert res["validated"] is True
