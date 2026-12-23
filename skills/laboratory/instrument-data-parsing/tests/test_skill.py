"""Unit test for skill: instrument-data-parsing."""

from core.skill_runtime.registry import SkillRegistry


def test_instrument_data_parsing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("instrument-data-parsing")
    assert res["success"] is True
    assert res["validated"] is True
