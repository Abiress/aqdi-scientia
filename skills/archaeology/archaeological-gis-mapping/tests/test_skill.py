"""Unit test for skill: archaeological-gis-mapping."""

from core.skill_runtime.registry import SkillRegistry


def test_archaeological_gis_mapping() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("archaeological-gis-mapping")
    assert res["success"] is True
    assert res["validated"] is True
