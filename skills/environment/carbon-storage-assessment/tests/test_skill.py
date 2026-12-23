"""Unit test for skill: carbon-storage-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_carbon_storage_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("carbon-storage-assessment")
    assert res["success"] is True
    assert res["validated"] is True
