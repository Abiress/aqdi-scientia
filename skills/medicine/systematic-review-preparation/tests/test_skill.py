"""Unit test for skill: systematic-review-preparation."""

from core.skill_runtime.registry import SkillRegistry


def test_systematic_review_preparation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("systematic-review-preparation")
    assert res["success"] is True
    assert res["validated"] is True
