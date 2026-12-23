"""Unit test for skill: causal-mechanism-discovery."""

from core.skill_runtime.registry import SkillRegistry


def test_causal_mechanism_discovery() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("causal-mechanism-discovery")
    assert res["success"] is True
    assert res["validated"] is True
