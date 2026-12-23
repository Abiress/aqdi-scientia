"""Unit test for skill: scientific-peer-review-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_peer_review_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-peer-review-simulation")
    assert res["success"] is True
    assert res["validated"] is True
