"""Unit test for skill: engineering-design-verification."""

from core.skill_runtime.registry import SkillRegistry


def test_engineering_design_verification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("engineering-design-verification")
    assert res["success"] is True
    assert res["validated"] is True
