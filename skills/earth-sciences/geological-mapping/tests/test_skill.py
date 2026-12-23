"""Unit test for skill: geological-mapping."""

from core.skill_runtime.registry import SkillRegistry


def test_geological_mapping() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("geological-mapping")
    assert res["success"] is True
    assert res["validated"] is True
