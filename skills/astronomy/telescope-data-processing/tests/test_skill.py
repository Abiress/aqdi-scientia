"""Unit test for skill: telescope-data-processing."""

from core.skill_runtime.registry import SkillRegistry


def test_telescope_data_processing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("telescope-data-processing")
    assert res["success"] is True
    assert res["validated"] is True
