"""Unit test for skill: experimental-data-capture."""

from core.skill_runtime.registry import SkillRegistry


def test_experimental_data_capture() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("experimental-data-capture")
    assert res["success"] is True
    assert res["validated"] is True
