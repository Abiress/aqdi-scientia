"""Unit test for skill: hypothesis-development."""

from core.skill_runtime.registry import SkillRegistry


def test_hypothesis_development() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("hypothesis-development")
    assert res["success"] is True
    assert res["validated"] is True
