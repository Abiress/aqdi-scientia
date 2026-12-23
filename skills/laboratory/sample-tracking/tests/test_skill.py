"""Unit test for skill: sample-tracking."""

from core.skill_runtime.registry import SkillRegistry


def test_sample_tracking() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("sample-tracking")
    assert res["success"] is True
    assert res["validated"] is True
