"""Unit test for skill: mathematical-proof-verification."""

from core.skill_runtime.registry import SkillRegistry


def test_mathematical_proof_verification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("mathematical-proof-verification")
    assert res["success"] is True
    assert res["validated"] is True
