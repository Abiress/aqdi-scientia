"""Unit test for skill: mathematical-model-discovery."""

from core.skill_runtime.registry import SkillRegistry


def test_mathematical_model_discovery() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("mathematical-model-discovery")
    assert res["success"] is True
    assert res["validated"] is True
