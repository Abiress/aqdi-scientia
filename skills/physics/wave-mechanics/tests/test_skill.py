"""Unit test for skill: wave-mechanics."""

from core.skill_runtime.registry import SkillRegistry


def test_wave_mechanics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("wave-mechanics")
    assert res["success"] is True
    assert res["validated"] is True
