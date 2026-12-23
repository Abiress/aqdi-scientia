"""Unit test for skill: data-normalization."""

from core.skill_runtime.registry import SkillRegistry


def test_data_normalization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("data-normalization")
    assert res["success"] is True
    assert res["validated"] is True
