"""Unit test for skill: experimental-reproducibility-verification."""

from core.skill_runtime.registry import SkillRegistry


def test_experimental_reproducibility_verification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("experimental-reproducibility-verification")
    assert res["success"] is True
    assert res["validated"] is True
