"""Unit test for skill: electronic-circuit-design."""

from core.skill_runtime.registry import SkillRegistry


def test_electronic_circuit_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("electronic-circuit-design")
    assert res["success"] is True
    assert res["validated"] is True
