"""Unit test for skill: neural-decoding-research."""

from core.skill_runtime.registry import SkillRegistry


def test_neural_decoding_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neural-decoding-research")
    assert res["success"] is True
    assert res["validated"] is True
