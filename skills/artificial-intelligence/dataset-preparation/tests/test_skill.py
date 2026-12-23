"""Unit test for skill: dataset-preparation."""

from core.skill_runtime.registry import SkillRegistry


def test_dataset_preparation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("dataset-preparation")
    assert res["success"] is True
    assert res["validated"] is True
