"""Unit test for skill: historical-source-verification."""

from core.skill_runtime.registry import SkillRegistry


def test_historical_source_verification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("historical-source-verification")
    assert res["success"] is True
    assert res["validated"] is True
