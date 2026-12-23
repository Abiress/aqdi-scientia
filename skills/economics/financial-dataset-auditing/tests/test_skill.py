"""Unit test for skill: financial-dataset-auditing."""

from core.skill_runtime.registry import SkillRegistry


def test_financial_dataset_auditing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("financial-dataset-auditing")
    assert res["success"] is True
    assert res["validated"] is True
