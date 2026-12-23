"""Unit test for skill: galaxy-classification."""

from core.skill_runtime.registry import SkillRegistry


def test_galaxy_classification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("galaxy-classification")
    assert res["success"] is True
    assert res["validated"] is True
