"""Unit test for skill: causal-inference."""

from core.skill_runtime.registry import SkillRegistry


def test_causal_inference() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("causal-inference")
    assert res["success"] is True
    assert res["validated"] is True
