"""Unit test for skill: ai-benchmarking."""

from core.skill_runtime.registry import SkillRegistry


def test_ai_benchmarking() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ai-benchmarking")
    assert res["success"] is True
    assert res["validated"] is True
