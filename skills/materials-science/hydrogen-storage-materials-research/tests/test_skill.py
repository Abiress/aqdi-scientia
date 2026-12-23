"""Unit test for skill: hydrogen-storage-materials-research."""

from core.skill_runtime.registry import SkillRegistry


def test_hydrogen_storage_materials_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("hydrogen-storage-materials-research")
    assert res["success"] is True
    assert res["validated"] is True
