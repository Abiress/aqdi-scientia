"""Unit test for skill: stellar-classification."""

from core.skill_runtime.registry import SkillRegistry


def test_stellar_classification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("stellar-classification")
    assert res["success"] is True
    assert res["validated"] is True
