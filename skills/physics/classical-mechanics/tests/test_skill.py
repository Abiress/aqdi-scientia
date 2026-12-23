"""Unit test for skill: classical-mechanics."""

from core.skill_runtime.registry import SkillRegistry


def test_classical_mechanics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("classical-mechanics")
    assert res["success"] is True
    assert res["validated"] is True
