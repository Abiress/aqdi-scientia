"""Unit test for skill: missing-data-imputation."""

from core.skill_runtime.registry import SkillRegistry


def test_missing_data_imputation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("missing-data-imputation")
    assert res["success"] is True
    assert res["validated"] is True
