"""Unit test for skill: laboratory-protocol-execution-planning."""

from core.skill_runtime.registry import SkillRegistry


def test_laboratory_protocol_execution_planning() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("laboratory-protocol-execution-planning")
    assert res["success"] is True
    assert res["validated"] is True
