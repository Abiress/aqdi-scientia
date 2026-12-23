"""Unit test for skill: reviewer-response-preparation."""

from core.skill_runtime.registry import SkillRegistry


def test_reviewer_response_preparation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("reviewer-response-preparation")
    assert res["success"] is True
    assert res["validated"] is True
