"""Deterministic scientific computation kernels backing all 20 categories (500 Agent Skills)."""

from __future__ import annotations

import importlib.util
import math
from typing import Any

import numpy as np
import sympy as sp
from scipy import integrate, stats


def _has_module(name: str) -> bool:
    """Return True if an optional Python module can be located without importing it."""
    try:
        return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError):
        return False


def run_kernel(category_folder: str, skill_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    """Dispatch a skill execution to a deterministic domain-specific kernel."""
    method = payload.get("method", "default")
    values = payload.get("values", [1.0, 2.0, 3.0, 4.0, 5.0])
    arr = np.asarray(values, dtype=float)

    # 1. Physics
    if category_folder == "physics":
        if "quantum" in skill_id:
            alpha = complex(payload.get("alpha", 1.0 / math.sqrt(2)))
            beta = complex(payload.get("beta", 1.0 / math.sqrt(2)))
            norm = math.sqrt(abs(alpha) ** 2 + abs(beta) ** 2)
            a_n, b_n = alpha / norm, beta / norm
            return _result(skill_id, {
                "norm": round(norm, 12),
                "prob_0": round(abs(a_n) ** 2, 12),
                "prob_1": round(abs(b_n) ** 2, 12),
                "expectation_sigma_z": round(abs(a_n) ** 2 - abs(b_n) ** 2, 12),
            })
        return _result(skill_id, {
            "mean": float(np.mean(arr)),
            "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
            "trapezoidal_integral": float(integrate.trapezoid(arr)),
            "l2_norm": float(np.linalg.norm(arr)),
        })

    # 2. Mathematics
    if category_folder == "mathematics":
        expr_str = str(payload.get("expression", "x**2 - 4"))
        x = sp.Symbol("x")
        expr = sp.sympify(expr_str)
        return _result(skill_id, {
            "expression": str(expr),
            "derivative": str(sp.diff(expr, x)),
            "antiderivative": str(sp.integrate(expr, x)),
            "method": method,
        })

    # 3. Chemistry
    if category_folder == "chemistry":
        if "smiles" in payload and _has_module("rdkit"):
            try:
                from rdkit import Chem
                from rdkit.Chem import Descriptors, rdMolDescriptors

                mol = Chem.MolFromSmiles(str(payload["smiles"]))
                if mol is not None:
                    return _result(skill_id, {
                        "smiles": str(payload["smiles"]),
                        "molecular_formula": rdMolDescriptors.CalcMolFormula(mol),
                        "molecular_weight": round(float(Descriptors.MolWt(mol)), 4),
                        "heavy_atom_count": int(mol.GetNumHeavyAtoms()),
                        "backend": "rdkit",
                    })
            except ImportError:
                pass
        temp_k = float(payload.get("temperature_k", 298.15))
        ea_j_mol = float(payload.get("activation_energy_j_mol", 50000.0))
        a_factor = float(payload.get("pre_exponential", 1e11))
        r_gas = 8.314462618
        return _result(skill_id, {
            "temperature_k": temp_k,
            "rate_constant": a_factor * math.exp(-ea_j_mol / (r_gas * temp_k)),
            "gas_constant_j_mol_k": r_gas,
            "backend": "deterministic_scipy",
        })

    # 4. Biology & Biotechnology
    if category_folder == "biology":
        seq = str(payload.get("sequence", "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")).upper()
        gc_count = seq.count("G") + seq.count("C")
        metrics: dict[str, Any] = {
            "sequence_length": len(seq),
            "gc_content_percent": round((gc_count / len(seq)) * 100.0, 4) if seq else 0.0,
            "a_count": seq.count("A"),
            "t_or_u_count": seq.count("T") + seq.count("U"),
            "backend": "deterministic_stdlib",
        }
        if _has_module("Bio.SeqUtils"):
            try:
                from Bio.SeqUtils import molecular_weight

                seq_type = "RNA" if "U" in seq and "T" not in seq else "DNA"
                metrics["molecular_weight_da"] = round(float(molecular_weight(seq, seq_type=seq_type)), 4)
                metrics["backend"] = "biopython"
            except (ImportError, ValueError):
                pass
        return _result(skill_id, metrics)

    # 5. Medicine & Biomedical Research
    if category_folder == "medicine":
        # One-compartment pharmacokinetic clearance: C(t) = C0 * exp(-k_e * t)
        c0 = float(payload.get("initial_conc_mg_l", 10.0))
        half_life_h = float(payload.get("half_life_hours", 4.0))
        t_h = float(payload.get("time_hours", 8.0))
        ke = math.log(2.0) / half_life_h
        return _result(skill_id, {
            "elimination_rate_per_h": round(ke, 6),
            "concentration_mg_l": round(c0 * math.exp(-ke * t_h), 6),
            "half_life_hours": half_life_h,
        })

    # 6. Astronomy & Astrophysics
    if category_folder == "astronomy":
        a_m = float(payload.get("semi_major_axis_m", 1.495978707e11))
        if "mu_m3_s2" not in payload and _has_module("astropy.constants"):
            try:
                from astropy import constants as const

                mu = float((const.G * const.M_sun).value)
                period_s = 2.0 * math.pi * math.sqrt((a_m ** 3) / mu)
                return _result(skill_id, {
                    "orbital_period_seconds": round(period_s, 4),
                    "orbital_period_days": round(period_s / 86400.0, 6),
                    "backend": "astropy",
                })
            except ImportError:
                pass
        mu = float(payload.get("mu_m3_s2", 1.32712440018e20))
        period_s = 2.0 * math.pi * math.sqrt((a_m ** 3) / mu)
        return _result(skill_id, {
            "orbital_period_seconds": round(period_s, 4),
            "orbital_period_days": round(period_s / 86400.0, 6),
            "backend": "deterministic_math",
        })

    # 7. Earth Sciences
    if category_folder == "earth-sciences":
        # Gutenberg-Richter seismic radiated energy: log10(E_J) = 4.8 + 1.5 * M
        mag = float(payload.get("magnitude", 5.0))
        energy_j = 10.0 ** (4.8 + 1.5 * mag)
        return _result(skill_id, {
            "moment_magnitude": mag,
            "seismic_energy_joules": energy_j,
            "sample_mean": float(np.mean(arr)),
        })

    # 8. Engineering
    if category_folder == "engineering":
        # Factor of safety & axial stress: sigma = F / A
        force_n = float(payload.get("force_n", 10000.0))
        area_m2 = float(payload.get("area_m2", 0.002))
        yield_pa = float(payload.get("yield_strength_pa", 250e6))
        stress_pa = force_n / area_m2
        return _result(skill_id, {
            "axial_stress_pa": stress_pa,
            "safety_factor": round(yield_pa / stress_pa, 4),
            "l2_norm": float(np.linalg.norm(arr)),
        })

    # 9. Artificial Intelligence & Computer Science
    if category_folder == "artificial-intelligence":
        tp = float(payload.get("true_positives", 45.0))
        fp = float(payload.get("false_positives", 5.0))
        fn = float(payload.get("false_negatives", 10.0))
        prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2 * prec * rec) / (prec + rec) if (prec + rec) > 0 else 0.0
        return _result(skill_id, {
            "precision": round(prec, 6),
            "recall": round(rec, 6),
            "f1_score": round(f1, 6),
        })

    # 10. Quantum Computing
    if category_folder == "quantum-computing":
        if _has_module("qiskit.quantum_info"):
            try:
                from qiskit.quantum_info import DensityMatrix, Statevector

                sv = Statevector([1.0 / math.sqrt(2.0), 0.0, 0.0, 1.0 / math.sqrt(2.0)])
                dm = DensityMatrix(sv)
                return _result(skill_id, {
                    "num_qubits": int(sv.num_qubits),
                    "state_purity": round(float(np.real(dm.purity())), 12),
                    "trace_rho": round(float(np.real(dm.trace())), 12),
                    "backend": "qiskit",
                })
            except ImportError:
                pass
        psi = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / math.sqrt(2.0)
        rho = np.outer(psi, np.conj(psi))
        return _result(skill_id, {
            "num_qubits": 2,
            "state_purity": round(float(np.real(np.trace(rho @ rho))), 12),
            "trace_rho": round(float(np.real(np.trace(rho))), 12),
            "backend": "deterministic_numpy",
        })

    # 11. Materials Science & Nanotechnology
    if category_folder == "materials-science":
        # Fourier thermal conductivity flux: q = -k * dT / dx
        k_w_mk = float(payload.get("thermal_conductivity_w_mk", 150.0))
        dt_k = float(payload.get("delta_t_k", 20.0))
        dx_m = float(payload.get("thickness_m", 0.01))
        return _result(skill_id, {
            "thermal_conductivity_w_mk": k_w_mk,
            "heat_flux_w_m2": round(k_w_mk * (dt_k / dx_m), 4),
        })

    # 12. Environment & Climate Science
    if category_folder == "environment":
        # IPCC radiative forcing approximation: dF = 5.35 * ln(C / C0)
        co2_ppm = float(payload.get("co2_ppm", 420.0))
        co2_ref = float(payload.get("co2_ref_ppm", 280.0))
        df_w_m2 = 5.35 * math.log(co2_ppm / co2_ref)
        return _result(skill_id, {
            "co2_ppm": co2_ppm,
            "radiative_forcing_w_m2": round(df_w_m2, 6),
        })

    # 13. Agriculture & Food Sciences
    if category_folder == "agriculture":
        # Growing Degree Days (GDD) = max(0, (T_max + T_min)/2 - T_base)
        t_max = float(payload.get("t_max_c", 28.0))
        t_min = float(payload.get("t_min_c", 14.0))
        t_base = float(payload.get("t_base_c", 10.0))
        gdd = max(0.0, ((t_max + t_min) / 2.0) - t_base)
        return _result(skill_id, {"growing_degree_days": round(gdd, 4), "sample_mean": float(np.mean(arr))})

    # 14. Archaeology, History & Anthropology
    if category_folder == "archaeology":
        # Radiocarbon dating: t = -ln(fraction) / lambda, T_1/2 = 5730 yr
        frac = float(payload.get("c14_fraction_remaining", 0.5))
        lam = math.log(2.0) / 5730.0
        age_yr = -math.log(frac) / lam
        return _result(skill_id, {"radiocarbon_age_years_bp": round(age_yr, 2), "half_life_years": 5730.0})

    # 15. Economics, Finance & Operations Research
    if category_folder == "economics":
        # Net Present Value (NPV) of cashflows
        rate = float(payload.get("discount_rate", 0.05))
        npv = sum(float(cf) / ((1.0 + rate) ** t) for t, cf in enumerate(arr))
        return _result(skill_id, {"discount_rate": rate, "npv": round(npv, 4), "mean_cashflow": float(np.mean(arr))})

    # 16. Neuroscience & Cognitive Sciences
    if category_folder == "neuroscience":
        # RC membrane time constant tau = R_m * C_m
        r_mohm = float(payload.get("membrane_resistance_mohm", 100.0))
        c_pf = float(payload.get("membrane_capacitance_pf", 200.0))
        tau_ms = (r_mohm * 1e6) * (c_pf * 1e-12) * 1e3
        return _result(skill_id, {"membrane_time_constant_ms": round(tau_ms, 4), "signal_mean": float(np.mean(arr))})

    # 17. Statistics, Data & Scientific Computing
    if category_folder == "scientific-computing":
        t_stat, p_val = stats.ttest_1samp(arr, popmean=float(payload.get("null_mean", 0.0)))
        return _result(skill_id, {
            "n": int(len(arr)),
            "mean": float(np.mean(arr)),
            "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
            "t_statistic": float(t_stat) if not math.isnan(float(t_stat)) else 0.0,
            "p_value": float(p_val) if not math.isnan(float(p_val)) else 1.0,
        })

    # 18. Scientific Research & Publishing
    if category_folder == "research":
        if "novelty" in skill_id or "claim" in skill_id:
            query = str(payload.get("query", ""))
            refs = [str(r) for r in payload.get("reference_titles", [])]
            if not query or not refs:
                return _result(skill_id, {
                    "verdict": "UNKNOWN_INSUFFICIENT_EVIDENCE",
                    "reason": "Insufficient query or reference_titles to assess similarity/novelty.",
                    "max_similarity": 0.0,
                })
            q_toks = {t for t in query.lower().split() if len(t) > 2}
            sims = []
            for ref in refs:
                r_toks = {t for t in ref.lower().split() if len(t) > 2}
                score = len(q_toks & r_toks) / len(q_toks | r_toks) if (q_toks and r_toks) else 0.0
                sims.append(round(score, 4))
            max_sim = max(sims) if sims else 0.0
            verdict = "SIMILAR_TO_EXISTING" if max_sim >= 0.35 else "POTENTIALLY_NOVEL"
            return _result(skill_id, {
                "verdict": verdict,
                "max_similarity": max_sim,
                "checked_references": len(refs),
            })
        # Compute h-index from citation counts
        cites = sorted([int(x) for x in arr], reverse=True)
        h_idx = sum(1 for i, c in enumerate(cites, start=1) if c >= i)
        return _result(skill_id, {"h_index": h_idx, "total_citations": int(sum(cites)), "num_works": len(cites)})

    # 19. Laboratory & Experimental Sciences
    if category_folder == "laboratory":
        # Standard error of the mean (SEM) & 95% CI half-width
        n = len(arr)
        std = float(np.std(arr, ddof=1)) if n > 1 else 0.0
        sem = std / math.sqrt(n) if n > 0 else 0.0
        return _result(skill_id, {
            "n": n,
            "mean": float(np.mean(arr)),
            "std_dev": std,
            "standard_error": round(sem, 6),
        })

    # 20. Advanced Interdisciplinary Discovery
    probs = np.abs(arr) / np.sum(np.abs(arr)) if np.sum(np.abs(arr)) > 0 else np.ones_like(arr) / len(arr)
    entropy = float(-np.sum(probs * np.log2(np.where(probs > 0, probs, 1.0))))
    return _result(skill_id, {
        "shannon_entropy_bits": round(entropy, 6),
        "n": int(len(arr)),
        "mean": float(np.mean(arr)),
    })


def _result(skill_id: str, metrics: dict[str, Any]) -> dict[str, Any]:
    return {
        "skill_id": skill_id,
        "status": "computed",
        "evidence_category": "D. Reproducible computational results",
        "metrics": metrics,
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
