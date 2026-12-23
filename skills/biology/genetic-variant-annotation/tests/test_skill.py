"""Unit test for skill: genetic-variant-annotation."""

from core.skill_runtime.registry import SkillRegistry


def test_genetic_variant_annotation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("genetic-variant-annotation")
    assert res["success"] is True
    assert res["validated"] is True
