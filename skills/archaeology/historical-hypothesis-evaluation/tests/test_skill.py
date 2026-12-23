"""Unit test for skill: historical-hypothesis-evaluation."""

from core.skill_runtime.registry import SkillRegistry


def test_historical_hypothesis_evaluation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("historical-hypothesis-evaluation")
    assert res["success"] is True
    assert res["validated"] is True
