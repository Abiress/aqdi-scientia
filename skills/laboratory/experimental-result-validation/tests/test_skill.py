"""Unit test for skill: experimental-result-validation."""

from core.skill_runtime.registry import SkillRegistry


def test_experimental_result_validation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("experimental-result-validation")
    assert res["success"] is True
    assert res["validated"] is True
