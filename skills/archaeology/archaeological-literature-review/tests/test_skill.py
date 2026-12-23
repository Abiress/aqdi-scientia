"""Unit test for skill: archaeological-literature-review."""

from core.skill_runtime.registry import SkillRegistry


def test_archaeological_literature_review() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("archaeological-literature-review")
    assert res["success"] is True
    assert res["validated"] is True
