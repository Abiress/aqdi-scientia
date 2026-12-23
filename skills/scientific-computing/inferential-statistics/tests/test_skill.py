"""Unit test for skill: inferential-statistics."""

from core.skill_runtime.registry import SkillRegistry


def test_inferential_statistics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("inferential-statistics")
    assert res["success"] is True
    assert res["validated"] is True
