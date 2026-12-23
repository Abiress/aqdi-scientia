"""Unit test for skill: quantum-complexity-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_complexity_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-complexity-analysis")
    assert res["success"] is True
    assert res["validated"] is True
