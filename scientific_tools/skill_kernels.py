"""Deterministic scientific computation kernels backing the 500 Agent Skills."""

from __future__ import annotations

import math
from typing import Any

import numpy as np
import sympy as sp
from scipy import integrate, stats


def run_kernel(category_folder: str, skill_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    """Dispatch a skill execution to a deterministic domain-specific kernel."""
    method = payload.get("method", "default")
    values = payload.get("values", [1.0, 2.0, 3.0, 4.0, 5.0])

    # Physics & Astronomy & Engineering & Quantum
    if category_folder in {"physics", "astronomy", "engineering", "materials-science"}:
        if "quantum" in skill_id:
            # 2-level quantum state normalization & expectation value <sigma_z>
            alpha = complex(payload.get("alpha", 1.0 / math.sqrt(2)))
            beta = complex(payload.get("beta", 1.0 / math.sqrt(2)))
            norm = math.sqrt(abs(alpha) ** 2 + abs(beta) ** 2)
            a_n, b_n = alpha / norm, beta / norm
            exp_z = abs(a_n) ** 2 - abs(b_n) ** 2
            return {
                "skill_id": skill_id,
                "status": "computed",
                "evidence_category": "D. Reproducible computational results",
                "metrics": {
                    "norm": round(norm, 12),
                    "prob_0": round(abs(a_n) ** 2, 12),
                    "prob_1": round(abs(b_n) ** 2, 12),
                    "expectation_sigma_z": round(exp_z, 12),
                },
            }
        if "orbital" in skill_id or "celestial" in skill_id:
            # Kepler's 3rd Law: T = 2*pi*sqrt(a^3 / mu)
            a_m = float(payload.get("semi_major_axis_m", 1.495978707e11))
            mu = float(payload.get("mu_m3_s2", 1.32712440018e20))
            period_s = 2.0 * math.pi * math.sqrt((a_m ** 3) / mu)
            return {
                "skill_id": skill_id,
                "status": "computed",
                "evidence_category": "D. Reproducible computational results",
                "metrics": {
                    "orbital_period_seconds": round(period_s, 4),
                    "orbital_period_days": round(period_s / 86400.0, 6),
                },
            }
        # General numerical physical integration / energy conservation check
        arr = np.asarray(values, dtype=float)
        integral_val = float(integrate.trapezoid(arr))
        return {
            "skill_id": skill_id,
            "status": "computed",
            "evidence_category": "D. Reproducible computational results",
            "metrics": {
                "mean": float(np.mean(arr)),
                "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
                "trapezoidal_integral": integral_val,
                "l2_norm": float(np.linalg.norm(arr)),
            },
        }

    # Mathematics
    if category_folder == "mathematics":
        expr_str = str(payload.get("expression", "x**2 - 4"))
        x = sp.Symbol("x")
        expr = sp.sympify(expr_str)
        deriv = sp.diff(expr, x)
        integ = sp.integrate(expr, x)
        return {
            "skill_id": skill_id,
            "status": "computed",
            "evidence_category": "D. Reproducible computational results",
            "metrics": {
                "expression": str(expr),
                "derivative": str(deriv),
                "antiderivative": str(integ),
                "method": method,
            },
        }

    # Chemistry
    if category_folder == "chemistry":
        # Ideal gas / Arrhenius / stoichiometry deterministic calculation
        temp_k = float(payload.get("temperature_k", 298.15))
        ea_j_mol = float(payload.get("activation_energy_j_mol", 50000.0))
        a_factor = float(payload.get("pre_exponential", 1e11))
        r_gas = 8.314462618
        rate_k = a_factor * math.exp(-ea_j_mol / (r_gas * temp_k))
        return {
            "skill_id": skill_id,
            "status": "computed",
            "evidence_category": "D. Reproducible computational results",
            "metrics": {
                "temperature_k": temp_k,
                "rate_constant": rate_k,
                "gas_constant_j_mol_k": r_gas,
            },
        }

    # Biology & Medicine & Agriculture & Neuroscience
    if category_folder in {"biology", "medicine", "agriculture", "neuroscience"}:
        seq = str(payload.get("sequence", "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")).upper()
        if any(c in seq for c in "ACGTU") and len(seq) > 0 and "sequence" in payload or category_folder == "biology":
            gc_count = seq.count("G") + seq.count("C")
            gc_pct = (gc_count / len(seq)) * 100.0 if seq else 0.0
            return {
                "skill_id": skill_id,
                "status": "computed",
                "evidence_category": "D. Reproducible computational results",
                "metrics": {
                    "sequence_length": len(seq),
                    "gc_content_percent": round(gc_pct, 4),
                    "a_count": seq.count("A"),
                    "t_or_u_count": seq.count("T") + seq.count("U"),
                },
            }

    # Quantum Computing
    if category_folder == "quantum-computing":
        # Bell state density matrix purity Tr(rho^2) = 1.0
        psi = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / math.sqrt(2.0)
        rho = np.outer(psi, np.conj(psi))
        purity = float(np.real(np.trace(rho @ rho)))
        return {
            "skill_id": skill_id,
            "status": "computed",
            "evidence_category": "D. Reproducible computational results",
            "metrics": {
                "num_qubits": 2,
                "state_purity": round(purity, 12),
                "trace_rho": round(float(np.real(np.trace(rho))), 12),
            },
        }

    # Default scientific statistics / data / research / interdisciplinary kernel
    arr = np.asarray(values, dtype=float)
    t_stat, p_val = stats.ttest_1samp(arr, popmean=float(payload.get("null_mean", 0.0)))
    return {
        "skill_id": skill_id,
        "status": "computed",
        "evidence_category": "D. Reproducible computational results",
        "metrics": {
            "n": int(len(arr)),
            "mean": float(np.mean(arr)),
            "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
            "median": float(np.median(arr)),
            "t_statistic": float(t_stat) if not math.isnan(float(t_stat)) else 0.0,
            "p_value": float(p_val) if not math.isnan(float(p_val)) else 1.0,
        },
    }


def validate_kernel_output(output: dict[str, Any]) -> dict[str, Any]:
    """Independent validation check on skill kernel output."""
    has_metrics = isinstance(output.get("metrics"), dict) and len(output["metrics"]) > 0
    no_nan = all(
        not (isinstance(v, float) and (math.isnan(v) or math.isinf(v)))
        for v in output.get("metrics", {}).values()
    )
    valid = output.get("status") == "computed" and has_metrics and no_nan
    return {
        "valid": valid,
        "checks": {
            "status_computed": output.get("status") == "computed",
            "has_metrics": has_metrics,
            "no_nan_or_inf": no_nan,
        },
    }
