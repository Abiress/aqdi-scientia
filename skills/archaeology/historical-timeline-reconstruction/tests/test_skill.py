"""Unit test for skill: historical-timeline-reconstruction."""

from core.skill_runtime.registry import SkillRegistry


def test_historical_timeline_reconstruction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("historical-timeline-reconstruction")
    assert res["success"] is True
    assert res["validated"] is True
