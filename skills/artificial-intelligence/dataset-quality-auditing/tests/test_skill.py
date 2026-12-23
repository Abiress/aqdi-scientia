"""Unit test for skill: dataset-quality-auditing."""

from core.skill_runtime.registry import SkillRegistry


def test_dataset_quality_auditing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("dataset-quality-auditing")
    assert res["success"] is True
    assert res["validated"] is True
