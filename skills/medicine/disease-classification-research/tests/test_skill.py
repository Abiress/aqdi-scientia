"""Unit test for skill: disease-classification-research."""

from core.skill_runtime.registry import SkillRegistry


def test_disease_classification_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("disease-classification-research")
    assert res["success"] is True
    assert res["validated"] is True
