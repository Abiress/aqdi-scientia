"""Unit test for skill: doi-resolution."""

from core.skill_runtime.registry import SkillRegistry


def test_doi_resolution() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("doi-resolution")
    assert res["success"] is True
    assert res["validated"] is True
