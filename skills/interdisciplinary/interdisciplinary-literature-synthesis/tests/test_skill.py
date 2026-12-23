"""Unit test for skill: interdisciplinary-literature-synthesis."""

from core.skill_runtime.registry import SkillRegistry


def test_interdisciplinary_literature_synthesis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("interdisciplinary-literature-synthesis")
    assert res["success"] is True
    assert res["validated"] is True
