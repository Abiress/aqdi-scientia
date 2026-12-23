"""Unit test for skill: digital-twin-development."""

from core.skill_runtime.registry import SkillRegistry


def test_digital_twin_development() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("digital-twin-development")
    assert res["success"] is True
    assert res["validated"] is True
