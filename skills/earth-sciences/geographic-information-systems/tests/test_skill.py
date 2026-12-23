"""Unit test for skill: geographic-information-systems."""

from core.skill_runtime.registry import SkillRegistry


def test_geographic_information_systems() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("geographic-information-systems")
    assert res["success"] is True
    assert res["validated"] is True
