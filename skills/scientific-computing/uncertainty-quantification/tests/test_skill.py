"""Unit test for skill: uncertainty-quantification."""

from core.skill_runtime.registry import SkillRegistry


def test_uncertainty_quantification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("uncertainty-quantification")
    assert res["success"] is True
    assert res["validated"] is True
