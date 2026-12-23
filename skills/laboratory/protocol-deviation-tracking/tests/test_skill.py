"""Unit test for skill: protocol-deviation-tracking."""

from core.skill_runtime.registry import SkillRegistry


def test_protocol_deviation_tracking() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("protocol-deviation-tracking")
    assert res["success"] is True
    assert res["validated"] is True
