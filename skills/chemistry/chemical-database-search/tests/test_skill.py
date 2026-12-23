"""Unit test for skill: chemical-database-search."""

from core.skill_runtime.registry import SkillRegistry


def test_chemical_database_search() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("chemical-database-search")
    assert res["success"] is True
    assert res["validated"] is True
