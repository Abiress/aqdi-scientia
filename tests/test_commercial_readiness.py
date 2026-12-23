"""Commercial readiness, license compliance, and analytical scientific accuracy tests."""

import math

from core.agent_runtime.registry import AgentRegistry
from core.permissions.policy import PermissionScope
from core.skill_runtime.registry import SkillRegistry
from core.tool_registry.registry import detect_scientific_tools
from core.verification.integrity import verify_numerical_tolerance


def test_all_100_agents_commercial_safety_and_governance() -> None:
    agents = AgentRegistry().list_agents()
    assert len(agents) == 100
    for agent in agents:
        assert agent.verification_strategy.strip(), f"{agent.agent_id} missing verification_strategy"
        assert agent.system_instructions.strip(), f"{agent.agent_id} missing system_instructions"
        assert PermissionScope.LAB_EQUIPMENT in agent.permission_profile.require_human_approval
        assert PermissionScope.PHYSICAL_EXPERIMENT in agent.permission_profile.require_human_approval


def test_all_20_categories_execute_and_validate_in_sandbox() -> None:
    reg = SkillRegistry()
    seen_categories: dict[str, str] = {}
    for s in reg.list_skills():
        assert s.license == "Apache-2.0"
        if s.category_folder not in seen_categories:
            seen_categories[s.category_folder] = s.skill_id

    assert len(seen_categories) == 20
    for cat, sid in seen_categories.items():
        res = reg.execute_skill(sid)
        assert res["success"] is True, f"Category {cat} skill {sid} failed: {res}"
        assert res["validated"] is True, f"Category {cat} skill {sid} failed validation"


def test_analytical_scientific_accuracy_benchmarks() -> None:
    reg = SkillRegistry()

    # 1. Orbital mechanics: Earth's sidereal orbital period (~365.2569 days)
    orb = reg.execute_skill("orbital-mechanics")
    assert verify_numerical_tolerance(
        orb["output"]["metrics"]["orbital_period_days"], 365.2569, rel_tol=1e-4
    ).passed

    # 2. Arrhenius reaction kinetics: k = A * exp(-Ea / (R * T))
    kin = reg.execute_skill(
        "reaction-kinetics",
        {"temperature_k": 298.15, "activation_energy_j_mol": 50000.0, "pre_exponential": 1e11},
    )
    expected_k = 1e11 * math.exp(-50000.0 / (8.314462618 * 298.15))
    assert verify_numerical_tolerance(
        kin["output"]["metrics"]["rate_constant"], expected_k, rel_tol=1e-9
    ).passed

    # 3. Pharmacokinetics: 2 half-lives -> 25% of C0
    pk = reg.execute_skill(
        "pharmacokinetic-modelling",
        {"initial_conc_mg_l": 10.0, "half_life_hours": 4.0, "time_hours": 8.0},
    )
    assert verify_numerical_tolerance(
        pk["output"]["metrics"]["concentration_mg_l"], 2.5, rel_tol=1e-6
    ).passed

    # 4. IPCC radiative forcing at doubled CO2: 5.35 * ln(2) ~= 3.7083 W/m^2
    env = reg.execute_skill(
        "carbon-footprint-analysis",
        {"co2_ppm": 560.0, "co2_ref_ppm": 280.0},
    )
    assert verify_numerical_tolerance(
        env["output"]["metrics"]["radiative_forcing_w_m2"], 5.35 * math.log(2.0), rel_tol=1e-5
    ).passed


def test_tool_registry_reports_licenses_accurately() -> None:
    tools = detect_scientific_tools()
    assert len(tools) >= 20
    for tool in tools:
        assert tool.license_name.strip() != ""
