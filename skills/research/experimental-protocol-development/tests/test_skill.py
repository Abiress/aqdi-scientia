"""Unit test for skill: experimental-protocol-development."""

from core.skill_runtime.registry import SkillRegistry


def test_experimental_protocol_development() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("experimental-protocol-development")
    assert res["success"] is True
    assert res["validated"] is True
