"""Generate all 100 specialised scientific agent profiles and agents/registry.json."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS_DIR = ROOT / "agents"

DISCIPLINES: list[tuple[str, str, list[str], list[str], list[str], str]] = [
    (
        "Physics",
        "physics",
        [
            "Theoretical Physicist", "Quantum Physicist", "Astrophysicist", "Particle Physicist",
            "Nuclear Physicist", "Condensed Matter Physicist", "Plasma Physicist", "Optics Physicist",
            "Thermodynamics Researcher", "Relativity Researcher",
        ],
        ["dimensional-analysis", "classical-mechanics", "quantum-mechanics", "thermodynamic-modelling", "general-relativity"],
        ["numpy", "scipy", "sympy", "mpmath", "matplotlib"],
        "Verify conservation laws, dimensional consistency, and symbolic/numerical agreement within tolerance.",
    ),
    (
        "Mathematics",
        "mathematics",
        [
            "Pure Mathematician", "Applied Mathematician", "Algebra Researcher", "Number Theory Researcher",
            "Geometry Researcher", "Topology Researcher", "Mathematical Logician", "Statistics Scientist",
            "Probability Researcher", "Numerical Mathematics Researcher",
        ],
        ["symbolic-mathematics", "linear-algebra", "differential-equations", "bayesian-statistics", "numerical-integration"],
        ["sympy", "numpy", "scipy", "mpmath"],
        "Verify symbolic identities with SymPy and cross-check numerical approximations with high-precision mpmath.",
    ),
    (
        "Chemistry",
        "chemistry",
        [
            "Organic Chemist", "Inorganic Chemist", "Physical Chemist", "Analytical Chemist",
            "Computational Chemist", "Quantum Chemist", "Biochemist", "Electrochemist",
            "Materials Chemist", "Catalysis Researcher",
        ],
        ["chemical-equation-balancing", "stoichiometric-calculations", "reaction-kinetics", "chemical-thermodynamics", "chemical-safety-assessment"],
        ["numpy", "scipy", "sympy", "rdkit", "ase"],
        "Verify mass/charge balance, thermodynamic feasibility, and chemical safety constraints.",
    ),
    (
        "Biology and life sciences",
        "biology",
        [
            "Molecular Biologist", "Cell Biologist", "Geneticist", "Genomics Researcher",
            "Proteomics Researcher", "Microbiologist", "Virologist", "Immunologist",
            "Evolutionary Biologist", "Synthetic Biologist",
        ],
        ["dna-sequence-analysis", "rna-sequence-analysis", "protein-sequence-alignment", "gene-expression-analysis", "biological-literature-mining"],
        ["numpy", "scipy", "pandas", "biopython"],
        "Verify sequence alphabet validity, GC/reading-frame invariants, and statistical significance.",
    ),
    (
        "Medicine and neuroscience",
        "medicine",
        [
            "Medical Researcher", "Clinical Research Scientist", "Pharmacologist", "Neuroscientist",
            "Cognitive Scientist", "Epidemiologist", "Bioinformatics Researcher", "Medical Imaging Researcher",
            "Pathology Researcher", "Public Health Scientist",
        ],
        ["clinical-literature-review", "epidemiological-modelling", "pharmacokinetic-modelling", "medical-statistics", "survival-analysis"],
        ["numpy", "scipy", "pandas", "statsmodels"],
        "Distinguish clinical evidence tiers, report confidence intervals, and flag unverified hypotheses.",
    ),
    (
        "Earth and environmental sciences",
        "earth-sciences",
        [
            "Geologist", "Geophysicist", "Seismologist", "Volcanologist",
            "Oceanographer", "Atmospheric Scientist", "Climatologist", "Hydrologist",
            "Environmental Scientist", "Paleontologist",
        ],
        ["seismic-signal-processing", "hydrological-simulation", "climate-model-evaluation", "atmospheric-data-analysis", "geochemical-analysis"],
        ["numpy", "scipy", "pandas", "matplotlib", "geopandas"],
        "Verify geospatial coordinate bounds, physical unit consistency, and dataset provenance.",
    ),
    (
        "Astronomy and space",
        "astronomy",
        [
            "Cosmologist", "Planetary Scientist", "Exoplanet Researcher", "Solar Physicist",
            "Stellar Astrophysicist", "Galactic Astronomer", "Radio Astronomer", "Space Weather Researcher",
            "Astrobiologist", "Space Systems Scientist",
        ],
        ["orbital-mechanics", "celestial-mechanics", "cosmological-parameter-estimation", "exoplanet-detection-analysis", "astrometric-calculations"],
        ["numpy", "scipy", "sympy", "astropy"],
        "Verify Keplerian/relativistic invariants, epoch references, and observational uncertainties.",
    ),
    (
        "Engineering and technology",
        "engineering",
        [
            "Mechanical Engineer", "Electrical Engineer", "Electronics Researcher", "Civil Engineer",
            "Aerospace Engineer", "Robotics Engineer", "Materials Engineer", "Chemical Process Engineer",
            "Energy Systems Engineer", "Nanotechnology Researcher",
        ],
        ["structural-analysis", "heat-transfer-modelling", "electrical-circuit-simulation", "control-systems-design", "engineering-design-verification"],
        ["numpy", "scipy", "sympy", "matplotlib"],
        "Verify safety factors, boundary conditions, stability margins, and unit consistency.",
    ),
    (
        "Computer and computational science",
        "computer-science",
        [
            "AI Researcher", "Machine Learning Scientist", "Deep Learning Researcher", "Quantum Computing Researcher",
            "Computer Vision Scientist", "Computational Linguist", "Cybersecurity Researcher", "Distributed Systems Researcher",
            "Computational Neuroscientist", "Scientific Computing Researcher",
        ],
        ["machine-learning-pipeline-design", "quantum-circuit-simulation", "ai-benchmarking", "ml-reproducibility-auditing", "quantum-algorithm-verification"],
        ["numpy", "scipy", "pandas", "qiskit", "torch"],
        "Verify deterministic seeds, train/test separation, complexity bounds, and reproducible metrics.",
    ),
    (
        "Interdisciplinary and emerging science",
        "interdisciplinary",
        [
            "Archaeological Scientist", "Anthropological Researcher", "Agricultural Scientist", "Food Science Researcher",
            "Veterinary Scientist", "Behavioural Scientist", "Cognitive Psychology Researcher", "Operations Research Scientist",
            "Complex Systems Researcher", "Interdisciplinary Discovery Scientist",
        ],
        ["cross-disciplinary-research", "complex-systems-modelling", "operations-research-modelling", "scientific-claim-verification", "uncertainty-quantification"],
        ["numpy", "scipy", "pandas", "sympy"],
        "Cross-check assumptions across disciplines, preserve contradictory evidence, and document provenance.",
    ),
]


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def build_all_agents() -> None:
    registry_entries: list[dict[str, str | int]] = []
    idx = 1
    for discipline, folder, names, base_skills, tools, verification in DISCIPLINES:
        out_dir = AGENTS_DIR / folder
        out_dir.mkdir(parents=True, exist_ok=True)
        for pos, name in enumerate(names):
            agent_id = slugify(name)
            # Rotate primary required skills so each agent has a distinct focus
            req_skills = [base_skills[pos % len(base_skills)], base_skills[(pos + 1) % len(base_skills)]]
            opt_skills = [s for s in base_skills if s not in req_skills]
            profile = {
                "agent_id": agent_id,
                "number": idx,
                "name": name,
                "discipline": discipline,
                "discipline_folder": folder,
                "specialisation": f"{name} specialising in {discipline} research, quantitative modelling, and verified execution.",
                "system_instructions": (
                    f"You are the {name} (#{idx}) in AQDI Scientia. "
                    f"Conduct rigorous {discipline} analysis using deterministic tools and verified literature. "
                    "Never fabricate experimental data, citations, or simulation outputs. "
                    "Classify every claim using Evidence Categories A-I."
                ),
                "required_skills": req_skills,
                "optional_skills": opt_skills,
                "available_tools": tools,
                "model_requirements": {
                    "min_context_window": 8192,
                    "prefer_structured_output": True,
                    "local_first": True,
                },
                "input_schema": {
                    "type": "object",
                    "required": ["question"],
                    "properties": {
                        "question": {"type": "string"},
                        "parameters": {"type": "object"},
                    },
                },
                "output_schema": {
                    "type": "object",
                    "required": ["summary", "evidence_category", "reproducible"],
                    "properties": {
                        "summary": {"type": "string"},
                        "evidence_category": {"type": "string"},
                        "reproducible": {"type": "boolean"},
                        "calculations": {"type": "object"},
                        "sources": {"type": "array", "items": {"type": "string"}},
                    },
                },
                "permission_profile": {
                    "allowed": ["read_local_data", "write_workspace", "execute_sandbox", "query_approved_literature"],
                    "require_human_approval": [
                        "network_external",
                        "install_package",
                        "upload_data",
                        "publish_research",
                        "lab_equipment",
                        "physical_experiment",
                    ],
                },
                "execution_limits": {"max_steps": 10, "timeout_seconds": 60},
                "verification_strategy": verification,
                "evaluation_suite": [f"eval-{agent_id}-core"],
                "version": "1.0.0",
            }
            rel_path = f"{folder}/{agent_id}.json"
            (AGENTS_DIR / rel_path).write_text(json.dumps(profile, indent=2) + "\n", encoding="utf-8")
            registry_entries.append(
                {
                    "number": idx,
                    "agent_id": agent_id,
                    "name": name,
                    "discipline": discipline,
                    "discipline_folder": folder,
                    "path": rel_path,
                }
            )
            idx += 1

    registry = {
        "name": "AQDI Scientia Agent Registry",
        "version": "1.0.0",
        "total_agents": len(registry_entries),
        "agents": registry_entries,
    }
    (AGENTS_DIR / "registry.json").write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(registry_entries)} agents.")


if __name__ == "__main__":
    build_all_agents()
