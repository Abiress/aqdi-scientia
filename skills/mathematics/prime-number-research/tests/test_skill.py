"""Unit test for skill: prime-number-research."""

from core.skill_runtime.registry import SkillRegistry


def test_prime_number_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("prime-number-research")
    assert res["success"] is True
    assert res["validated"] is True
