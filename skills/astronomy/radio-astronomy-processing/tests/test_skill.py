"""Unit test for skill: radio-astronomy-processing."""

from core.skill_runtime.registry import SkillRegistry


def test_radio_astronomy_processing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("radio-astronomy-processing")
    assert res["success"] is True
    assert res["validated"] is True
