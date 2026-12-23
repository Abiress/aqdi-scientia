"""Unit test for skill: synthetic-dataset-generation."""

from core.skill_runtime.registry import SkillRegistry


def test_synthetic_dataset_generation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("synthetic-dataset-generation")
    assert res["success"] is True
    assert res["validated"] is True
