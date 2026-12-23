"""Unit test for skill: differential-geometry."""

from core.skill_runtime.registry import SkillRegistry


def test_differential_geometry() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("differential-geometry")
    assert res["success"] is True
    assert res["validated"] is True
