"""Unit test for skill: scientific-claim-verification."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_claim_verification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-claim-verification")
    assert res["success"] is True
    assert res["validated"] is True
