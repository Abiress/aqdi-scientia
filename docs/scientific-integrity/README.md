# Scientific Integrity Standard

AQDI Scientia enforces strict separation between verified computations, literature evidence, and unverified suggestions:

- **A.** Established scientific knowledge
- **B.** Peer-reviewed evidence
- **C.** Preprint evidence
- **D.** Reproducible computational results
- **E.** Simulated results
- **F.** Experimental measurements
- **G.** Theoretical derivations
- **H.** Proposed hypotheses
- **I.** Unverified AI-generated suggestions

## Rules
1. Factual/literature claims (`A`, `B`, `C`) require at least one traceable source.
2. Proposed hypotheses (`H`) cannot be marked `verified=True` without computational or experimental proof.
3. Raw uploaded datasets are never silently overwritten; SHA-256 checksums are recorded in workspace provenance.
