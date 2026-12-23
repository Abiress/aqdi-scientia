"""Unit test for skill: paleontological-classification."""

from core.skill_runtime.registry import SkillRegistry


def test_paleontological_classification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("paleontological-classification")
    assert res["success"] is True
    assert res["validated"] is True
