"""Unit test for skill: data-cleaning."""

from core.skill_runtime.registry import SkillRegistry


def test_data_cleaning() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("data-cleaning")
    assert res["success"] is True
    assert res["validated"] is True
