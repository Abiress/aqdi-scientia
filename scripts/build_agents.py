"""Generate all 100 specialised scientific agent profiles with per-agent skill mappings."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS_DIR = ROOT / "agents"

# Exact per-agent required & optional skill mappings into the 500-skill catalogue
AGENT_SKILL_MAP: dict[str, tuple[list[str], list[str]]] = {
    # 1-10 Physics
    "theoretical-physicist": (["classical-mechanics", "lagrangian-mechanics", "hamiltonian-mechanics"], ["dimensional-analysis", "mathematical-model-discovery"]),
    "quantum-physicist": (["quantum-mechanics", "quantum-state-analysis", "quantum-entanglement-analysis"], ["quantum-field-theory-research", "wave-mechanics"]),
    "astrophysicist": (["orbital-mechanics", "stellar-classification", "gravitational-wave-data-analysis"], ["cosmological-parameter-estimation", "n-body-simulation"]),
    "particle-physicist": (["particle-physics-analysis", "quantum-field-theory-research", "dimensional-analysis"], ["statistical-hypothesis-testing", "uncertainty-quantification"]),
    "nuclear-physicist": (["nuclear-physics-analysis", "quantum-mechanics", "statistical-mechanics"], ["radiation" if False else "uncertainty-quantification", "error-propagation"]),
    "condensed-matter-physicist": (["condensed-matter-modelling", "solid-state-physics", "thermodynamic-modelling"], ["crystal-structure-prediction", "materials-property-prediction"]),
    "plasma-physicist": (["plasma-physics-simulation", "electromagnetic-field-analysis", "maxwell-equation-solver"], ["fluid-dynamics", "computational-fluid-dynamics"]),
    "optics-physicist": (["optical-physics-simulation", "wave-mechanics", "electromagnetic-field-analysis"], ["maxwell-equation-solver", "quantum-state-analysis"]),
    "thermodynamics-researcher": (["thermodynamic-modelling", "statistical-mechanics", "heat-transfer-modelling"], ["chemical-thermodynamics", "thermodynamic-information-analysis"]),
    "relativity-researcher": (["general-relativity", "special-relativity", "tensor-calculus"], ["black-hole-physics", "differential-geometry"]),
    # 11-20 Mathematics
    "pure-mathematician": (["symbolic-mathematics", "abstract-algebra", "real-analysis"], ["complex-analysis", "mathematical-proof-verification"]),
    "applied-mathematician": (["differential-equations", "partial-differential-equations", "optimization-algorithms"], ["numerical-integration", "linear-algebra"]),
    "algebra-researcher": (["abstract-algebra", "group-theory", "algebraic-equation-solving"], ["linear-algebra", "matrix-decomposition"]),
    "number-theory-researcher": (["number-theory", "prime-number-research", "symbolic-mathematics"], ["algebraic-equation-solving", "mathematical-proof-verification"]),
    "geometry-researcher": (["differential-geometry", "tensor-calculus", "topology-analysis"], ["symbolic-mathematics", "linear-algebra"]),
    "topology-researcher": (["topology-analysis", "graph-theory", "differential-geometry"], ["abstract-algebra", "complex-systems-modelling"]),
    "mathematical-logician": (["mathematical-proof-verification", "symbolic-mathematics", "abstract-algebra"], ["decision-theory-analysis", "scientific-claim-verification"]),
    "statistics-scientist": (["statistical-hypothesis-testing", "bayesian-statistics", "inferential-statistics"], ["regression-diagnostics", "power-analysis"]),
    "probability-researcher": (["probability-modelling", "bayesian-statistics", "uncertainty-quantification"], ["monte-carlo-financial-simulation", "sensitivity-analysis"]),
    "numerical-mathematics-researcher": (["numerical-integration", "numerical-differentiation", "eigenvalue-analysis"], ["matrix-decomposition", "partial-differential-equations"]),
    # 21-30 Chemistry
    "organic-chemist": (["organic-reaction-prediction", "chemical-equation-balancing", "nmr-spectrum-interpretation"], ["reaction-pathway-analysis", "chemical-safety-assessment"]),
    "inorganic-chemist": (["inorganic-compound-analysis", "crystal-structure-analysis", "chemical-equation-balancing"], ["stoichiometric-calculations", "chemical-database-search"]),
    "physical-chemist": (["chemical-thermodynamics", "reaction-kinetics", "chemical-spectroscopy-analysis"], ["statistical-mechanics", "quantum-chemistry-calculations"]),
    "analytical-chemist": (["chromatography-data-analysis", "mass-spectrometry-analysis", "nmr-spectrum-interpretation"], ["chemical-spectroscopy-analysis", "measurement-uncertainty-analysis"]),
    "computational-chemist": (["molecular-dynamics-simulation", "molecular-structure-prediction", "density-functional-theory-workflows"], ["quantum-chemistry-calculations", "solvent-property-prediction"]),
    "quantum-chemist": (["quantum-chemistry-calculations", "density-functional-theory-workflows", "molecular-orbital-analysis"], ["quantum-chemistry-simulation", "quantum-mechanics"]),
    "biochemist": (["metabolic-network-modelling", "protein-structure-analysis", "reaction-kinetics"], ["chemical-thermodynamics", "biological-network-analysis"]),
    "electrochemist": (["electrochemistry-modelling", "battery-performance-modelling", "corrosion-analysis"], ["reaction-kinetics", "chemical-thermodynamics"]),
    "materials-chemist": (["materials-discovery", "crystal-structure-analysis", "materials-property-prediction"], ["polymer-chemistry-research", "surface-chemistry-analysis"]),
    "catalysis-researcher": (["catalysis-modelling", "surface-chemistry-analysis", "reaction-pathway-analysis"], ["reaction-kinetics", "green-chemistry-assessment"]),
    # 31-40 Biology and life sciences
    "molecular-biologist": (["dna-sequence-analysis", "rna-sequence-analysis", "protein-structure-analysis"], ["gene-expression-analysis", "biological-literature-mining"]),
    "cell-biologist": (["cell-biology-research", "cellular-pathway-analysis", "biological-network-analysis"], ["gene-expression-analysis", "transcriptomics-analysis"]),
    "geneticist": (["genetic-variant-annotation", "dna-sequence-analysis", "comparative-genomics"], ["epigenetic-data-analysis", "evolutionary-analysis"]),
    "genomics-researcher": (["genome-annotation", "comparative-genomics", "transcriptomics-analysis"], ["dna-sequence-analysis", "genetic-variant-annotation"]),
    "proteomics-researcher": (["proteomics-data-analysis", "protein-sequence-alignment", "protein-folding-research"], ["protein-structure-analysis", "mass-spectrometry-analysis"]),
    "microbiologist": (["microbiome-analysis", "microbial-genome-analysis", "dna-sequence-analysis"], ["metabolic-network-modelling", "phylogenetic-tree-construction"]),
    "virologist": (["rna-sequence-analysis", "molecular-phylogenetics", "evolutionary-analysis"], ["protein-sequence-alignment", "epidemiological-modelling"]),
    "immunologist": (["cellular-pathway-analysis", "gene-expression-analysis", "biological-network-analysis"], ["protein-structure-analysis", "clinical-literature-review"]),
    "evolutionary-biologist": (["evolutionary-analysis", "molecular-phylogenetics", "phylogenetic-tree-construction"], ["comparative-genomics", "population" if False else "species-distribution-modelling"]),
    "synthetic-biologist": (["synthetic-biology-design", "crispr-research-planning", "metabolic-network-modelling"], ["dna-sequence-analysis", "experimental-protocol-development"]),
    # 41-50 Medicine and neuroscience
    "medical-researcher": (["clinical-literature-review", "medical-statistics", "biomedical-research-reproducibility"], ["systematic-review-preparation", "diagnostic-evidence-evaluation"]),
    "clinical-research-scientist": (["clinical-trial-analysis", "clinical-data-quality-assessment", "survival-analysis"], ["medical-statistics", "meta-analysis"]),
    "pharmacologist": (["pharmacokinetic-modelling", "pharmacodynamic-modelling", "drug-target-interaction-analysis"], ["drug-discovery-research", "toxicology-literature-assessment"]),
    "neuroscientist": (["neuroscience-data-analysis", "brain-signal-analysis", "neural-spike-analysis"], ["eeg-signal-processing", "brain-connectivity-analysis"]),
    "cognitive-scientist": (["cognitive-task-analysis", "decision-making-modelling", "memory-research-analysis"], ["attention-modelling", "cognitive-experiment-design"]),
    "epidemiologist": (["epidemiological-modelling", "public-health-modelling", "survival-analysis"], ["medical-statistics", "time-series-forecasting"]),
    "bioinformatics-researcher": (["dna-sequence-analysis", "protein-sequence-alignment", "biomarker-discovery"], ["transcriptomics-analysis", "gene-expression-analysis"]),
    "medical-imaging-researcher": (["medical-image-segmentation", "radiology-image-analysis", "histopathology-image-analysis"], ["fmri-data-analysis", "neuroimaging-registration"]),
    "pathology-researcher": (["histopathology-image-analysis", "disease-classification-research", "biomarker-discovery"], ["diagnostic-evidence-evaluation", "clinical-literature-review"]),
    "public-health-scientist": (["public-health-modelling", "health-economics-analysis", "epidemiological-modelling"], ["medical-guideline-comparison", "systematic-review-preparation"]),
    # 51-60 Earth and environmental sciences
    "geologist": (["geological-mapping", "mineral-identification", "rock-classification"], ["geochemical-analysis", "plate-tectonic-modelling"]),
    "geophysicist": (["geophysical-data-interpretation", "seismic-signal-processing", "plate-tectonic-modelling"], ["earthquake-risk-modelling", "remote-sensing-analysis"]),
    "seismologist": (["seismic-signal-processing", "earthquake-risk-modelling", "geophysical-data-interpretation"], ["signal-processing", "time-series-forecasting"]),
    "volcanologist": (["volcanic-activity-analysis", "geochemical-analysis", "seismic-signal-processing"], ["remote-sensing-analysis", "geological-mapping"]),
    "oceanographer": (["ocean-current-modelling", "oceanographic-data-analysis", "fluid-dynamics"], ["climate-model-evaluation", "water-quality-analysis"]),
    "atmospheric-scientist": (["atmospheric-data-analysis", "weather-dataset-analysis", "air-quality-modelling"], ["climate-model-evaluation", "greenhouse-gas-modelling"]),
    "climatologist": (["climate-model-evaluation", "climate-change-attribution", "climate-scenario-comparison"], ["greenhouse-gas-modelling", "historical-climate-reconstruction"]),
    "hydrologist": (["hydrological-simulation", "groundwater-modelling", "watershed-modelling"], ["river-basin-analysis", "water-quality-analysis"]),
    "environmental-scientist": (["environmental-impact-modelling", "ecosystem-modelling", "life-cycle-assessment"], ["carbon-footprint-analysis", "environmental-toxicity-research"]),
    "paleontologist": (["paleontological-classification", "fossil-image-analysis", "radiocarbon-dating-interpretation"], ["evolutionary-analysis", "geological-mapping"]),
    # 61-70 Astronomy and space
    "cosmologist": (["cosmological-parameter-estimation", "cosmic-microwave-background-analysis", "dark-matter-research"], ["dark-energy-research", "general-relativity"]),
    "planetary-scientist": (["planetary-surface-analysis", "orbital-mechanics", "astronomical-catalogue-analysis"], ["remote-sensing-analysis", "geological-mapping"]),
    "exoplanet-researcher": (["exoplanet-detection-analysis", "photometric-analysis", "spectroscopic-analysis"], ["orbital-mechanics", "astrobiology-literature-review"]),
    "solar-physicist": (["solar-observation-analysis", "space-weather-forecast-research", "plasma-physics-simulation"], ["spectroscopic-analysis", "electromagnetic-field-analysis"]),
    "stellar-astrophysicist": (["stellar-classification", "spectroscopic-analysis", "supernova-analysis"], ["neutron-star-modelling", "nuclear-physics-analysis"]),
    "galactic-astronomer": (["galaxy-classification", "astronomical-catalogue-analysis", "n-body-simulation"], ["dark-matter-research", "astrometric-calculations"]),
    "radio-astronomer": (["radio-astronomy-processing", "signal-processing", "astronomical-image-calibration"], ["telescope-data-processing", "spectroscopic-analysis"]),
    "space-weather-researcher": (["space-weather-forecast-research", "solar-observation-analysis", "atmospheric-data-analysis"], ["plasma-physics-simulation", "time-series-forecasting"]),
    "astrobiologist": (["astrobiology-literature-review", "exoplanet-detection-analysis", "planetary-surface-analysis"], ["microbial-genome-analysis", "spectroscopic-analysis"]),
    "space-systems-scientist": (["orbital-mechanics", "celestial-mechanics", "aerospace-trajectory-analysis"], ["control-systems-design", "engineering-design-verification"]),
    # 71-80 Engineering and technology
    "mechanical-engineer": (["mechanical-component-design", "structural-analysis", "finite-element-analysis"], ["fatigue-life-prediction", "heat-transfer-modelling"]),
    "electrical-engineer": (["electrical-circuit-simulation", "power-systems-analysis", "control-systems-design"], ["signal-processing", "renewable-energy-modelling"]),
    "electronics-researcher": (["electronic-circuit-design", "semiconductor-device-analysis", "signal-processing"], ["electrical-circuit-simulation", "semiconductor-materials-research"]),
    "civil-engineer": (["civil-infrastructure-analysis", "bridge-structural-assessment", "structural-analysis"], ["finite-element-analysis", "earthquake-risk-modelling"]),
    "aerospace-engineer": (["aerospace-trajectory-analysis", "aircraft-aerodynamics", "computational-fluid-engineering"], ["structural-analysis", "control-systems-design"]),
    "robotics-engineer": (["robotics-kinematics", "robotic-dynamics", "autonomous-systems-research"], ["control-systems-design", "computer-vision-research"]),
    "materials-engineer": (["materials-failure-analysis", "fatigue-life-prediction", "alloy-composition-optimization"], ["composite-materials-modelling", "corrosion-analysis"]),
    "chemical-process-engineer": (["heat-transfer-modelling", "manufacturing-process-optimization", "chemical-thermodynamics"], ["reaction-kinetics", "computational-fluid-engineering"]),
    "energy-systems-engineer": (["renewable-energy-modelling", "battery-performance-modelling", "power-systems-analysis"], ["energy-economics-modelling", "hvac-engineering-analysis"]),
    "nanotechnology-researcher": (["nanomaterial-characterization", "nanoparticle-size-analysis", "scanning-probe-microscopy-analysis"], ["surface-morphology-analysis", "quantum-mechanics"]),
    # 81-90 Computer and computational science
    "ai-researcher": (["ai-agent-workflow-design", "ai-benchmarking", "ai-safety-evaluation"], ["large-language-model-evaluation", "explainable-ai-evaluation"]),
    "machine-learning-scientist": (["machine-learning-pipeline-design", "dataset-quality-auditing", "ml-reproducibility-auditing"], ["optimization-algorithms", "statistical-hypothesis-testing"]),
    "deep-learning-researcher": (["deep-learning-architecture-design", "neural-network-analysis", "transformer-architecture-research"], ["distributed-training-analysis", "model-quantization"]),
    "quantum-computing-researcher": (["quantum-circuit-simulation", "quantum-algorithm-design", "quantum-algorithm-verification"], ["quantum-error-correction", "variational-quantum-eigensolver"]),
    "computer-vision-scientist": (["computer-vision-research", "multimodal-model-analysis", "medical-image-segmentation"], ["deep-learning-architecture-design", "dataset-preparation"]),
    "computational-linguist": (["natural-language-processing", "large-language-model-evaluation", "retrieval-augmented-generation"], ["linguistic-evolution-analysis", "transformer-architecture-research"]),
    "cybersecurity-researcher": (["quantum-cryptography-research", "anomaly-detection", "ai-safety-evaluation"], ["network-science-research", "information-theory-research"]),
    "distributed-systems-researcher": (["distributed-data-processing", "parallel-computing", "high-performance-computing"], ["distributed-training-analysis", "queuing-theory-modelling"]),
    "computational-neuroscientist": (["computational-neuroscience", "neural-dynamics-simulation", "neural-population-modelling"], ["synaptic-plasticity-modelling", "neural-decoding-research"]),
    "scientific-computing-researcher": (["scientific-python-computing", "high-performance-computing", "uncertainty-quantification"], ["numerical-integration", "reproducible-notebook-generation"]),
    # 91-100 Interdisciplinary and emerging science
    "archaeological-scientist": (["archaeological-site-analysis", "radiocarbon-dating-interpretation", "artifact-classification"], ["archaeological-gis-mapping", "material-culture-analysis"]),
    "anthropological-researcher": (["comparative-civilization-research", "historical-population-modelling", "cultural-heritage-documentation"], ["ancient-trade-network-analysis", "historical-source-verification"]),
    "agricultural-scientist": (["crop-yield-prediction", "soil-nutrient-analysis", "precision-agriculture-planning"], ["irrigation-optimization", "agricultural-remote-sensing"]),
    "food-science-researcher": (["food-composition-analysis", "food-safety-risk-assessment", "food-preservation-modelling"], ["food-microbiology-analysis", "nutritional-composition-analysis"]),
    "veterinary-scientist": (["disease-classification-research", "epidemiological-modelling", "toxicology-literature-assessment"], ["clinical-literature-review", "microbiome-analysis"]),
    "behavioural-scientist": (["learning-behaviour-analysis", "decision-making-modelling", "causal-inference"], ["experimental-design", "statistical-hypothesis-testing"]),
    "cognitive-psychology-researcher": (["cognitive-experiment-design", "memory-research-analysis", "neuropsychological-data-analysis"], ["attention-modelling", "language-cognition-research"]),
    "operations-research-scientist": (["operations-research-modelling", "linear-programming", "supply-chain-optimization"], ["integer-programming", "resource-allocation-optimization"]),
    "complex-systems-researcher": (["complex-systems-modelling", "emergent-behaviour-analysis", "network-science-research"], ["agent-based-economic-modelling", "universal-scaling-law-analysis"]),
    "interdisciplinary-discovery-scientist": (["cross-disciplinary-research", "scientific-claim-verification", "contradiction-discovery"], ["novel-hypothesis-generation", "scientific-knowledge-graph-construction"]),
}

DISCIPLINES: list[tuple[str, str, list[str], list[str], str]] = [
    ("Physics", "physics", [
        "Theoretical Physicist", "Quantum Physicist", "Astrophysicist", "Particle Physicist",
        "Nuclear Physicist", "Condensed Matter Physicist", "Plasma Physicist", "Optics Physicist",
        "Thermodynamics Researcher", "Relativity Researcher",
    ], ["numpy", "scipy", "sympy", "mpmath", "matplotlib"],
     "Verify conservation laws, dimensional consistency, and symbolic/numerical agreement within tolerance."),
    ("Mathematics", "mathematics", [
        "Pure Mathematician", "Applied Mathematician", "Algebra Researcher", "Number Theory Researcher",
        "Geometry Researcher", "Topology Researcher", "Mathematical Logician", "Statistics Scientist",
        "Probability Researcher", "Numerical Mathematics Researcher",
    ], ["sympy", "numpy", "scipy", "mpmath"],
     "Verify symbolic identities with SymPy and cross-check numerical approximations with high-precision mpmath."),
    ("Chemistry", "chemistry", [
        "Organic Chemist", "Inorganic Chemist", "Physical Chemist", "Analytical Chemist",
        "Computational Chemist", "Quantum Chemist", "Biochemist", "Electrochemist",
        "Materials Chemist", "Catalysis Researcher",
    ], ["numpy", "scipy", "sympy", "rdkit", "ase"],
     "Verify mass/charge balance, thermodynamic feasibility, and chemical safety constraints."),
    ("Biology and life sciences", "biology", [
        "Molecular Biologist", "Cell Biologist", "Geneticist", "Genomics Researcher",
        "Proteomics Researcher", "Microbiologist", "Virologist", "Immunologist",
        "Evolutionary Biologist", "Synthetic Biologist",
    ], ["numpy", "scipy", "pandas", "biopython"],
     "Verify sequence alphabet validity, reading-frame invariants, and statistical significance."),
    ("Medicine and neuroscience", "medicine", [
        "Medical Researcher", "Clinical Research Scientist", "Pharmacologist", "Neuroscientist",
        "Cognitive Scientist", "Epidemiologist", "Bioinformatics Researcher", "Medical Imaging Researcher",
        "Pathology Researcher", "Public Health Scientist",
    ], ["numpy", "scipy", "pandas", "statsmodels"],
     "Distinguish clinical evidence tiers, report confidence intervals, and flag unverified hypotheses."),
    ("Earth and environmental sciences", "earth-sciences", [
        "Geologist", "Geophysicist", "Seismologist", "Volcanologist",
        "Oceanographer", "Atmospheric Scientist", "Climatologist", "Hydrologist",
        "Environmental Scientist", "Paleontologist",
    ], ["numpy", "scipy", "pandas", "matplotlib", "geopandas"],
     "Verify geospatial coordinate bounds, physical unit consistency, and dataset provenance."),
    ("Astronomy and space", "astronomy", [
        "Cosmologist", "Planetary Scientist", "Exoplanet Researcher", "Solar Physicist",
        "Stellar Astrophysicist", "Galactic Astronomer", "Radio Astronomer", "Space Weather Researcher",
        "Astrobiologist", "Space Systems Scientist",
    ], ["numpy", "scipy", "sympy", "astropy"],
     "Verify Keplerian/relativistic invariants, epoch references, and observational uncertainties."),
    ("Engineering and technology", "engineering", [
        "Mechanical Engineer", "Electrical Engineer", "Electronics Researcher", "Civil Engineer",
        "Aerospace Engineer", "Robotics Engineer", "Materials Engineer", "Chemical Process Engineer",
        "Energy Systems Engineer", "Nanotechnology Researcher",
    ], ["numpy", "scipy", "sympy", "matplotlib"],
     "Verify safety factors, boundary conditions, stability margins, and unit consistency."),
    ("Computer and computational science", "computer-science", [
        "AI Researcher", "Machine Learning Scientist", "Deep Learning Researcher", "Quantum Computing Researcher",
        "Computer Vision Scientist", "Computational Linguist", "Cybersecurity Researcher", "Distributed Systems Researcher",
        "Computational Neuroscientist", "Scientific Computing Researcher",
    ], ["numpy", "scipy", "pandas", "qiskit", "torch"],
     "Verify deterministic seeds, train/test separation, complexity bounds, and reproducible metrics."),
    ("Interdisciplinary and emerging science", "interdisciplinary", [
        "Archaeological Scientist", "Anthropological Researcher", "Agricultural Scientist", "Food Science Researcher",
        "Veterinary Scientist", "Behavioural Scientist", "Cognitive Psychology Researcher", "Operations Research Scientist",
        "Complex Systems Researcher", "Interdisciplinary Discovery Scientist",
    ], ["numpy", "scipy", "pandas", "sympy"],
     "Cross-check assumptions across disciplines, preserve contradictory evidence, and document provenance."),
]


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def build_all_agents() -> None:
    registry_entries: list[dict[str, str | int]] = []
    idx = 1
    for discipline, folder, names, tools, verification in DISCIPLINES:
        out_dir = AGENTS_DIR / folder
        out_dir.mkdir(parents=True, exist_ok=True)
        for name in names:
            agent_id = slugify(name)
            req_skills, opt_skills = AGENT_SKILL_MAP[agent_id]
            profile = {
                "agent_id": agent_id,
                "number": idx,
                "name": name,
                "discipline": discipline,
                "discipline_folder": folder,
                "specialisation": (
                    f"{name} specialising in {', '.join(s.replace('-', ' ') for s in req_skills)} "
                    f"within {discipline}."
                ),
                "system_instructions": (
                    f"You are the {name} (#{idx}) in AQDI Scientia. "
                    f"Focus on {', '.join(req_skills)} using deterministic tools and verified literature. "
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
                "evaluation_suite": [f"eval-{agent_id}-core", f"eval-{req_skills[0]}"],
                "version": "1.1.0",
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
        "version": "1.1.0",
        "total_agents": len(registry_entries),
        "agents": registry_entries,
    }
    (AGENTS_DIR / "registry.json").write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {len(registry_entries)} agents with domain-specific skill mappings.")


if __name__ == "__main__":
    build_all_agents()
