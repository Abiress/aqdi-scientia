"""Unit test for skill: astrobiology-literature-review."""

from core.skill_runtime.registry import SkillRegistry


def test_astrobiology_literature_review() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("astrobiology-literature-review")
    assert res["success"] is True
    assert res["validated"] is True
