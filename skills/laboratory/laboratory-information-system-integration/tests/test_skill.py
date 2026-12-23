"""Unit test for skill: laboratory-information-system-integration."""

from core.skill_runtime.registry import SkillRegistry


def test_laboratory_information_system_integration() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("laboratory-information-system-integration")
    assert res["success"] is True
    assert res["validated"] is True
