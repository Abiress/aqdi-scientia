"""Unit test for skill: systematic-literature-review."""

from core.skill_runtime.registry import SkillRegistry


def test_systematic_literature_review() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("systematic-literature-review")
    assert res["success"] is True
    assert res["validated"] is True
