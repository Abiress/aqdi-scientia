"""Unit test for skill: astrometric-calculations."""

from core.skill_runtime.registry import SkillRegistry


def test_astrometric_calculations() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("astrometric-calculations")
    assert res["success"] is True
    assert res["validated"] is True
