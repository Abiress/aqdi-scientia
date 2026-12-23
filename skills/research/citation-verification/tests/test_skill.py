"""Unit test for skill: citation-verification."""

from core.skill_runtime.registry import SkillRegistry


def test_citation_verification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("citation-verification")
    assert res["success"] is True
    assert res["validated"] is True
