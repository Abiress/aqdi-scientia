"""Unit test for skill: biological-literature-mining."""

from core.skill_runtime.registry import SkillRegistry


def test_biological_literature_mining() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("biological-literature-mining")
    assert res["success"] is True
    assert res["validated"] is True
