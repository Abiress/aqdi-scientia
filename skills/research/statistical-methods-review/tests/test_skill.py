"""Unit test for skill: statistical-methods-review."""

from core.skill_runtime.registry import SkillRegistry


def test_statistical_methods_review() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("statistical-methods-review")
    assert res["success"] is True
    assert res["validated"] is True
