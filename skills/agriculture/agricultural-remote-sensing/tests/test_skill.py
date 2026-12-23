"""Unit test for skill: agricultural-remote-sensing."""

from core.skill_runtime.registry import SkillRegistry


def test_agricultural_remote_sensing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("agricultural-remote-sensing")
    assert res["success"] is True
    assert res["validated"] is True
