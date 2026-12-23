"""Unit test for skill: research-data-provenance."""

from core.skill_runtime.registry import SkillRegistry


def test_research_data_provenance() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("research-data-provenance")
    assert res["success"] is True
    assert res["validated"] is True
