"""Unit test for skill: distributed-data-processing."""

from core.skill_runtime.registry import SkillRegistry


def test_distributed_data_processing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("distributed-data-processing")
    assert res["success"] is True
    assert res["validated"] is True
