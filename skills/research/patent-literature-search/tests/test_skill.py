"""Unit test for skill: patent-literature-search."""

from core.skill_runtime.registry import SkillRegistry


def test_patent_literature_search() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("patent-literature-search")
    assert res["success"] is True
    assert res["validated"] is True
