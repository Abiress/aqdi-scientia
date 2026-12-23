"""Unit test for skill: scientific-simulation-orchestration."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_simulation_orchestration() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-simulation-orchestration")
    assert res["success"] is True
    assert res["validated"] is True
