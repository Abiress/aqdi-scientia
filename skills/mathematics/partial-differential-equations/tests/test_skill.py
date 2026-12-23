"""Unit test for skill: partial-differential-equations."""

from core.skill_runtime.registry import SkillRegistry


def test_partial_differential_equations() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("partial-differential-equations")
    assert res["success"] is True
    assert res["validated"] is True
