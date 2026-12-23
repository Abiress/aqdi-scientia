"""Unit test for skill: radiocarbon-dating-interpretation."""

from core.skill_runtime.registry import SkillRegistry


def test_radiocarbon_dating_interpretation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("radiocarbon-dating-interpretation")
    assert res["success"] is True
    assert res["validated"] is True
