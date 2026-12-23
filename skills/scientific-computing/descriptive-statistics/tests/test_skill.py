"""Unit test for skill: descriptive-statistics."""

from core.skill_runtime.registry import SkillRegistry


def test_descriptive_statistics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("descriptive-statistics")
    assert res["success"] is True
    assert res["validated"] is True
