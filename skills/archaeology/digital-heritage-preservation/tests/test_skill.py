"""Unit test for skill: digital-heritage-preservation."""

from core.skill_runtime.registry import SkillRegistry


def test_digital_heritage_preservation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("digital-heritage-preservation")
    assert res["success"] is True
    assert res["validated"] is True
