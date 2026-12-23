"""Generate all 500 modular Agent Skills (20 categories x 25 skills) and skills/registry.json."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"

CATEGORIES: list[tuple[str, str, list[str]]] = [
    ("Physics", "physics", [
        "Classical Mechanics", "Lagrangian Mechanics", "Hamiltonian Mechanics", "Newtonian Dynamics",
        "Electromagnetic Field Analysis", "Maxwell Equation Solver", "Quantum Mechanics", "Quantum State Analysis",
        "Quantum Entanglement Analysis", "Quantum Field Theory Research", "General Relativity", "Special Relativity",
        "Tensor Calculus", "Statistical Mechanics", "Thermodynamic Modelling", "Fluid Dynamics",
        "Computational Fluid Dynamics", "Plasma Physics Simulation", "Nuclear Physics Analysis", "Particle Physics Analysis",
        "Condensed Matter Modelling", "Solid State Physics", "Optical Physics Simulation", "Wave Mechanics", "Dimensional Analysis",
    ]),
    ("Mathematics", "mathematics", [
        "Symbolic Mathematics", "Algebraic Equation Solving", "Linear Algebra", "Matrix Decomposition",
        "Eigenvalue Analysis", "Differential Equations", "Partial Differential Equations", "Numerical Integration",
        "Numerical Differentiation", "Calculus Analysis", "Multivariable Calculus", "Real Analysis",
        "Complex Analysis", "Number Theory", "Prime Number Research", "Abstract Algebra",
        "Group Theory", "Graph Theory", "Topology Analysis", "Differential Geometry",
        "Probability Modelling", "Bayesian Statistics", "Statistical Hypothesis Testing", "Optimization Algorithms", "Mathematical Proof Verification",
    ]),
    ("Chemistry", "chemistry", [
        "Molecular Structure Prediction", "Chemical Equation Balancing", "Stoichiometric Calculations", "Reaction Kinetics",
        "Chemical Thermodynamics", "Organic Reaction Prediction", "Inorganic Compound Analysis", "Electrochemistry Modelling",
        "Quantum Chemistry Calculations", "Density Functional Theory Workflows", "Molecular Orbital Analysis", "Molecular Dynamics Simulation",
        "Chemical Spectroscopy Analysis", "Chromatography Data Analysis", "NMR Spectrum Interpretation", "Mass Spectrometry Analysis",
        "Catalysis Modelling", "Polymer Chemistry Research", "Surface Chemistry Analysis", "Crystal Structure Analysis",
        "Chemical Database Search", "Reaction Pathway Analysis", "Solvent Property Prediction", "Green Chemistry Assessment", "Chemical Safety Assessment",
    ]),
    ("Biology and biotechnology", "biology", [
        "DNA Sequence Analysis", "RNA Sequence Analysis", "Genome Annotation", "Comparative Genomics",
        "Gene Expression Analysis", "Protein Structure Analysis", "Protein Sequence Alignment", "Protein Folding Research",
        "Molecular Phylogenetics", "Evolutionary Analysis", "Microbiome Analysis", "Microbial Genome Analysis",
        "Cell Biology Research", "Cellular Pathway Analysis", "Metabolic Network Modelling", "Synthetic Biology Design",
        "CRISPR Research Planning", "Genetic Variant Annotation", "Epigenetic Data Analysis", "Transcriptomics Analysis",
        "Proteomics Data Analysis", "Metabolomics Analysis", "Biological Network Analysis", "Phylogenetic Tree Construction", "Biological Literature Mining",
    ]),
    ("Medicine and biomedical research", "medicine", [
        "Clinical Literature Review", "Clinical Trial Analysis", "Clinical Data Quality Assessment", "Epidemiological Modelling",
        "Disease Classification Research", "Medical Image Segmentation", "Radiology Image Analysis", "Histopathology Image Analysis",
        "Pharmacokinetic Modelling", "Pharmacodynamic Modelling", "Drug Discovery Research", "Drug-Target Interaction Analysis",
        "Toxicology Literature Assessment", "Biomarker Discovery", "Medical Statistics", "Survival Analysis",
        "Systematic Review Preparation", "Meta-Analysis", "Medical Guideline Comparison", "Diagnostic Evidence Evaluation",
        "Public Health Modelling", "Health Economics Analysis", "Neuroscience Data Analysis", "Brain Signal Analysis", "Biomedical Research Reproducibility",
    ]),
    ("Astronomy and astrophysics", "astronomy", [
        "Astronomical Catalogue Analysis", "Telescope Data Processing", "Stellar Classification", "Galaxy Classification",
        "Exoplanet Detection Analysis", "Orbital Mechanics", "Celestial Mechanics", "Astrometric Calculations",
        "Photometric Analysis", "Spectroscopic Analysis", "Radio Astronomy Processing", "Gravitational Wave Data Analysis",
        "Cosmic Microwave Background Analysis", "Dark Matter Research", "Dark Energy Research", "Black Hole Physics",
        "Neutron Star Modelling", "Supernova Analysis", "Solar Observation Analysis", "Space Weather Forecast Research",
        "Planetary Surface Analysis", "Astrobiology Literature Review", "Cosmological Parameter Estimation", "N-Body Simulation", "Astronomical Image Calibration",
    ]),
    ("Earth sciences", "earth-sciences", [
        "Geological Mapping", "Mineral Identification", "Rock Classification", "Geochemical Analysis",
        "Geophysical Data Interpretation", "Seismic Signal Processing", "Earthquake Risk Modelling", "Volcanic Activity Analysis",
        "Plate Tectonic Modelling", "Paleontological Classification", "Fossil Image Analysis", "Soil Composition Analysis",
        "Groundwater Modelling", "Hydrological Simulation", "River Basin Analysis", "Watershed Modelling",
        "Ocean Current Modelling", "Oceanographic Data Analysis", "Atmospheric Data Analysis", "Climate Model Evaluation",
        "Weather Dataset Analysis", "Environmental Impact Modelling", "Remote Sensing Analysis", "Geographic Information Systems", "Geospatial Change Detection",
    ]),
    ("Engineering", "engineering", [
        "Mechanical Component Design", "Structural Analysis", "Finite Element Analysis", "Computational Fluid Engineering",
        "Heat Transfer Modelling", "HVAC Engineering Analysis", "Electrical Circuit Simulation", "Electronic Circuit Design",
        "Semiconductor Device Analysis", "Signal Processing", "Control Systems Design", "Power Systems Analysis",
        "Renewable Energy Modelling", "Battery Performance Modelling", "Robotics Kinematics", "Robotic Dynamics",
        "Autonomous Systems Research", "Aerospace Trajectory Analysis", "Aircraft Aerodynamics", "Civil Infrastructure Analysis",
        "Bridge Structural Assessment", "Materials Failure Analysis", "Fatigue Life Prediction", "Manufacturing Process Optimization", "Engineering Design Verification",
    ]),
    ("Artificial intelligence and computer science", "artificial-intelligence", [
        "Machine Learning Pipeline Design", "Deep Learning Architecture Design", "Neural Network Analysis", "Transformer Architecture Research",
        "Large Language Model Evaluation", "Small Language Model Research", "Fine-Tuning Experiment Planning", "Dataset Preparation",
        "Dataset Quality Auditing", "Synthetic Dataset Generation", "Computer Vision Research", "Natural Language Processing",
        "Reinforcement Learning Research", "Federated Learning Research", "Explainable AI Evaluation", "AI Benchmarking",
        "Model Quantization", "Model Compression", "Distributed Training Analysis", "Neural Architecture Search",
        "Retrieval-Augmented Generation", "AI Agent Workflow Design", "Multimodal Model Analysis", "AI Safety Evaluation", "ML Reproducibility Auditing",
    ]),
    ("Quantum computing and information science", "quantum-computing", [
        "Quantum Circuit Construction", "Quantum Circuit Simulation", "Quantum Gate Analysis", "Quantum Algorithm Design",
        "Quantum Fourier Transform", "Shor Algorithm Research", "Grover Algorithm Research", "Variational Quantum Eigensolver",
        "Quantum Approximate Optimization", "Quantum Error Correction", "Quantum Noise Modelling", "Quantum Hardware Benchmarking",
        "Quantum Complexity Analysis", "Quantum Cryptography Research", "Quantum Information Theory", "Quantum Entropy Analysis",
        "Quantum Channel Analysis", "Quantum State Tomography", "Quantum Measurement Analysis", "Quantum Annealing Research",
        "Quantum Machine Learning", "Quantum Chemistry Simulation", "Quantum-Classical Hybrid Algorithms", "Quantum Network Modelling", "Quantum Algorithm Verification",
    ]),
    ("Materials science and nanotechnology", "materials-science", [
        "Materials Discovery", "Crystal Structure Prediction", "Materials Property Prediction", "Phase Diagram Analysis",
        "Alloy Composition Optimization", "Ceramic Materials Analysis", "Composite Materials Modelling", "Nanomaterial Characterization",
        "Nanoparticle Size Analysis", "Surface Morphology Analysis", "X-Ray Diffraction Interpretation", "Electron Microscopy Analysis",
        "Scanning Probe Microscopy Analysis", "Materials Spectroscopy", "Electronic Materials Research", "Magnetic Materials Research",
        "Superconductivity Research", "Semiconductor Materials Research", "Battery Materials Discovery", "Hydrogen Storage Materials Research",
        "Polymer Property Modelling", "Corrosion Analysis", "Material Degradation Modelling", "Materials Life Cycle Assessment", "Materials Database Integration",
    ]),
    ("Environment and climate science", "environment", [
        "Carbon Footprint Analysis", "Greenhouse Gas Modelling", "Carbon Capture Research", "Carbon Storage Assessment",
        "Climate Change Attribution", "Climate Risk Assessment", "Biodiversity Monitoring", "Ecosystem Modelling",
        "Habitat Suitability Analysis", "Species Distribution Modelling", "Deforestation Detection", "Land Use Change Analysis",
        "Air Quality Modelling", "Water Quality Analysis", "Waste Management Modelling", "Plastic Pollution Analysis",
        "Renewable Resource Assessment", "Environmental Toxicity Research", "Ecological Network Analysis", "Conservation Planning",
        "Environmental Sensor Analysis", "Life Cycle Assessment", "Circular Economy Modelling", "Climate Scenario Comparison", "Sustainability Metrics Auditing",
    ]),
    ("Agriculture and food sciences", "agriculture", [
        "Crop Yield Prediction", "Soil Nutrient Analysis", "Soil Moisture Modelling", "Plant Disease Detection",
        "Plant Genome Analysis", "Plant Phenotyping", "Agricultural Remote Sensing", "Precision Agriculture Planning",
        "Irrigation Optimization", "Fertilizer Optimization", "Pest Population Modelling", "Agricultural Weather Analysis",
        "Crop Rotation Planning", "Seed Trait Analysis", "Plant Breeding Research", "Food Composition Analysis",
        "Food Chemistry Research", "Food Microbiology Analysis", "Food Safety Risk Assessment", "Food Preservation Modelling",
        "Food Shelf-Life Prediction", "Nutritional Composition Analysis", "Food Processing Optimization", "Fermentation Process Modelling", "Agricultural Life Cycle Assessment",
    ]),
    ("Archaeology, history and anthropology", "archaeology", [
        "Archaeological Site Analysis", "Artifact Classification", "Ancient Inscription Analysis", "Epigraphic Data Extraction",
        "Historical Document OCR", "Manuscript Digitization", "Paleographic Analysis", "Historical Timeline Reconstruction",
        "Archaeological GIS Mapping", "Ancient DNA Literature Analysis", "Archaeobotanical Analysis", "Archaeozoological Analysis",
        "Radiocarbon Dating Interpretation", "Isotope Analysis Research", "Cultural Heritage Documentation", "Historical Source Verification",
        "Comparative Civilization Research", "Linguistic Evolution Analysis", "Historical Population Modelling", "Ancient Trade Network Analysis",
        "Historical Climate Reconstruction", "Digital Heritage Preservation", "Material Culture Analysis", "Archaeological Literature Review", "Historical Hypothesis Evaluation",
    ]),
    ("Economics, finance and operations research", "economics", [
        "Econometric Modelling", "Macroeconomic Analysis", "Microeconomic Modelling", "Game Theory Analysis",
        "Financial Time Series Analysis", "Risk Modelling", "Monte Carlo Financial Simulation", "Portfolio Optimization Research",
        "Market Microstructure Analysis", "Operations Research Modelling", "Linear Programming", "Integer Programming",
        "Nonlinear Optimization", "Supply Chain Optimization", "Network Optimization", "Queuing Theory Modelling",
        "Demand Forecasting", "Resource Allocation Optimization", "Decision Theory Analysis", "Causal Inference",
        "Agent-Based Economic Modelling", "Economic Impact Assessment", "Cost-Benefit Analysis", "Energy Economics Modelling", "Financial Dataset Auditing",
    ]),
    ("Neuroscience and cognitive sciences", "neuroscience", [
        "EEG Signal Processing", "MEG Data Analysis", "fMRI Data Analysis", "Neuroimaging Registration",
        "Brain Connectivity Analysis", "Neural Spike Analysis", "Neural Population Modelling", "Computational Neuroscience",
        "Neural Dynamics Simulation", "Synaptic Plasticity Modelling", "Cognitive Task Analysis", "Memory Research Analysis",
        "Attention Modelling", "Learning Behaviour Analysis", "Decision-Making Modelling", "Language Cognition Research",
        "Neuropsychological Data Analysis", "Brain-Computer Interface Research", "Neural Decoding Research", "Computational Psychiatry Research",
        "Circadian Rhythm Analysis", "Sleep Research Data Analysis", "Sensory Processing Modelling", "Cognitive Experiment Design", "Neuroscience Literature Synthesis",
    ]),
    ("Statistics, data and scientific computing", "scientific-computing", [
        "Data Cleaning", "Data Normalization", "Missing Data Imputation", "Exploratory Data Analysis",
        "Statistical Visualization", "Descriptive Statistics", "Inferential Statistics", "Multivariate Analysis",
        "Regression Diagnostics", "Time Series Forecasting", "Anomaly Detection", "Outlier Analysis",
        "Experimental Design", "Power Analysis", "Uncertainty Quantification", "Sensitivity Analysis",
        "Error Propagation", "Reproducible Notebook Generation", "Scientific Python Computing", "Scientific R Computing",
        "High Performance Computing", "Parallel Computing", "Distributed Data Processing", "Scientific Workflow Automation", "Research Data Provenance",
    ]),
    ("Scientific research and publishing", "research", [
        "Research Question Formulation", "Hypothesis Development", "Research Gap Identification", "Literature Discovery",
        "Literature Screening", "Citation Verification", "DOI Resolution", "Scientific Paper Summarization",
        "Systematic Literature Review", "Research Methodology Design", "Experimental Protocol Development", "Research Ethics Assessment",
        "Statistical Methods Review", "Scientific Manuscript Drafting", "Scientific Peer Review Simulation", "Reviewer Response Preparation",
        "Reference Management", "Bibliometric Analysis", "Research Trend Analysis", "Patent Literature Search",
        "Research Novelty Assessment", "Reproducibility Checklist", "Open Science Compliance", "Research Collaboration Management", "Scientific Report Generation",
    ]),
    ("Laboratory and experimental sciences", "laboratory", [
        "Laboratory Inventory Management", "Laboratory Protocol Execution Planning", "Instrument Calibration Records", "Laboratory Quality Control",
        "Experimental Data Capture", "Sensor Data Acquisition", "Laboratory Notebook Generation", "Experiment Scheduling",
        "Sample Tracking", "Measurement Uncertainty Analysis", "Instrument Data Parsing", "Laboratory Automation Planning",
        "Experimental Control Design", "Sample Preparation Documentation", "Experiment Repetition Analysis", "Control Group Analysis",
        "Experimental Result Validation", "Laboratory Safety Assessment", "Chemical Compatibility Review", "Biological Sample Data Governance",
        "Laboratory Information System Integration", "Experimental Failure Analysis", "Protocol Deviation Tracking", "Laboratory Audit Preparation", "Experimental Reproducibility Verification",
    ]),
    ("Advanced interdisciplinary discovery", "interdisciplinary", [
        "Cross-Disciplinary Research", "Scientific Knowledge Graph Construction", "Novel Hypothesis Generation", "Contradiction Discovery",
        "Scientific Analogy Discovery", "Mathematical Model Discovery", "Physical Law Consistency Analysis", "Complex Systems Modelling",
        "Emergent Behaviour Analysis", "Network Science Research", "Information Theory Research", "Thermodynamic Information Analysis",
        "Universal Scaling Law Analysis", "Causal Mechanism Discovery", "Multi-Physics Simulation Coordination", "Multi-Scale Modelling",
        "Digital Twin Development", "Scientific Simulation Orchestration", "Research Agent Collaboration", "Automated Experiment Planning",
        "Scientific Claim Verification", "Independent Result Replication", "Interdisciplinary Literature Synthesis", "Scientific Discovery Portfolio Management", "Open Research Knowledge Integration",
    ]),
]


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


INPUT_SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
        "values": {"type": "array", "items": {"type": "number"}},
        "expression": {"type": "string"},
        "sequence": {"type": "string"},
        "temperature_k": {"type": "number", "minimum": 0},
        "method": {"type": "string"},
    },
    "additionalProperties": True,
}

OUTPUT_SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "required": ["skill_id", "status", "evidence_category", "metrics"],
    "properties": {
        "skill_id": {"type": "string"},
        "status": {"type": "string"},
        "evidence_category": {"type": "string"},
        "metrics": {"type": "object"},
    },
}


def build_all_skills() -> None:
    registry_entries: list[dict[str, str | int]] = []
    idx = 1

    for category_name, folder, skill_names in CATEGORIES:
        assert len(skill_names) == 25, f"{category_name} must have 25 skills"
        for name in skill_names:
            skill_id = slugify(name)
            rel_path = f"{folder}/{skill_id}"
            base = SKILLS_DIR / rel_path
            for sub in ("schemas", "scripts", "references", "tests", "examples"):
                (base / sub).mkdir(parents=True, exist_ok=True)

            description = f"Executable {category_name} skill for {name} with schema validation, deterministic computation, and reproducibility checks."

            skill_md = f"""---
name: {skill_id}
description: {description}
---

# {name}

- **Skill ID**: `{skill_id}`
- **Catalogue Number**: {idx:03d}
- **Category**: {category_name}
- **Version**: 1.0.0
- **License**: Apache-2.0

## Purpose
Provides reproducible, schema-validated {name} workflows for AQDI Scientia agents.

## Instructions
1. Validate input parameters against `schemas/input.schema.json`.
2. Execute `scripts/execute.py` inside the AQDI Scientia sandbox.
3. Verify output invariants with `scripts/validate.py`.
4. Label all computational outputs as `D. Reproducible computational results`.

## Dependencies
- `numpy`, `scipy`, `sympy` (deterministic scientific computing)

## Limitations
- Deterministic computational approximations are bounded by numerical precision and model assumptions.

## Safety
- Never fabricate experimental data or claim peer-reviewed validation without external evidence.
"""
            (base / "SKILL.md").write_text(skill_md, encoding="utf-8")
            (base / "README.md").write_text(
                f"# {name}\n\nCategory: {category_name}\n\n{description}\n",
                encoding="utf-8",
            )
            (base / "schemas" / "input.schema.json").write_text(
                json.dumps(INPUT_SCHEMA, indent=2) + "\n", encoding="utf-8"
            )
            (base / "schemas" / "output.schema.json").write_text(
                json.dumps(OUTPUT_SCHEMA, indent=2) + "\n", encoding="utf-8"
            )
            (base / "references" / "methodology.md").write_text(
                f"# Methodology: {name}\n\nAuthoritative deterministic workflow for {name} in {category_name}.\n",
                encoding="utf-8",
            )
            (base / "examples" / "example.json").write_text(
                json.dumps(
                    {
                        "skill_id": skill_id,
                        "input": {"values": [1.0, 2.0, 3.0, 4.0, 5.0], "method": "default"},
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )

            execute_py = f'''"""Executable script for skill: {skill_id}."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {{}}
    result = run_kernel("{folder}", "{skill_id}", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
'''
            (base / "scripts" / "execute.py").write_text(execute_py, encoding="utf-8")

            validate_py = f'''"""Independent validator for skill: {skill_id}."""

import json
import sys

from scientific_tools.skill_kernels import validate_kernel_output


def main() -> None:
    raw = sys.stdin.read().strip()
    data = json.loads(raw) if raw else {{}}
    output = data.get("output", {{}})
    print(json.dumps(validate_kernel_output(output)))


if __name__ == "__main__":
    main()
'''
            (base / "scripts" / "validate.py").write_text(validate_py, encoding="utf-8")

            test_py = f'''"""Unit test for skill: {skill_id}."""

from core.skill_runtime.registry import SkillRegistry


def test_{skill_id.replace("-", "_")}() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("{skill_id}")
    assert res["success"] is True
    assert res["validated"] is True
'''
            (base / "tests" / "test_skill.py").write_text(test_py, encoding="utf-8")

            registry_entries.append(
                {
                    "number": idx,
                    "skill_id": skill_id,
                    "name": name,
                    "category": category_name,
                    "category_folder": folder,
                    "description": description,
                    "version": "1.0.0",
                    "license": "Apache-2.0",
                    "path": rel_path,
                }
            )
            idx += 1

    registry = {
        "name": "AQDI Scientia Skill Registry",
        "version": "1.0.0",
        "total_skills": len(registry_entries),
        "skills": registry_entries,
    }
    (SKILLS_DIR / "registry.json").write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(registry_entries)} skills across {len(CATEGORIES)} categories.")


if __name__ == "__main__":
    build_all_skills()
