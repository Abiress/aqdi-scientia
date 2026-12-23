"""Unit test for skill: contradiction-discovery."""

from core.skill_runtime.registry import SkillRegistry


def test_contradiction_discovery() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("contradiction-discovery")
    assert res["success"] is True
    assert res["validated"] is True
