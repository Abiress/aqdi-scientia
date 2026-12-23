"""Unit test for skill: genome-annotation."""

from core.skill_runtime.registry import SkillRegistry


def test_genome_annotation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("genome-annotation")
    assert res["success"] is True
    assert res["validated"] is True
