"""Unit test for skill: deforestation-detection."""

from core.skill_runtime.registry import SkillRegistry


def test_deforestation_detection() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("deforestation-detection")
    assert res["success"] is True
    assert res["validated"] is True
