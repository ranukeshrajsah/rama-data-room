---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-19.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 2.8
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~1,600 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 19 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–11 complete"
primary_subjects: "Open problems, research frontiers, unsolved questions"
related_domains: "PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.8
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~1,600 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 19 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–11 complete
PRIMARY SUBJECTS:       Open problems, research frontiers, unsolved questions
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,
                        PHYS-D21–D26, PHYS-D42, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: None new; problem cataloging
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES        All previous installments' sources
SECONDARY SOURCES      All previous installments' sources
KNOWN LIMITATIONS:      Installments 20–40 pending; Parts 12–15 and supplements
                        incomplete
NEXT INSTALLMENT:       PHYS-D20-Inst-20.md
```

**Installment:** 19 · **Parts covered:** Part 12 §12.1 (open problems and research frontiers) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** Part 12 catalogs the open problems and research frontiers of quantum mechanics — the questions that remain unsolved within the scope of nonrelativistic QM and the pointers to where their deeper versions live. This installment covers §12.1 in full: the measurement problem and interpretation status (→ D25), unsolved bound-state spectra and semiclassical quantization rigor, the relativistic bound-state problem (→ D21/D22), the many-body correlation problem beyond Hartree–Fock (→ D26), low-energy effective field theory connections (→ D21), quantum chaos and spectral statistics (→ D49), foundations tests (Bell, Leggett–Garg), and the computational frontier of ab-initio many-body methods (→ D42). Each problem is stated precisely with its current status and the domain where the deeper treatment lives. Part 13 (reference archive) follows in Installments 20–21.

---

# PART 12 — OPEN PROBLEMS AND RESEARCH FRONTIERS

## 12.1 Open Problems and Research Frontiers

Quantum mechanics is the most precisely tested theory in physics, yet it remains conceptually incomplete and computationally intractable for many systems of interest. The open problems fall into three categories: (a) *foundations* — questions about what the theory means; (b) *technical* — questions about solving the equations for realistic systems; and (c) *frontier* — questions at the boundary with other domains where the deeper versions live. Each is stated with its status and pointer.

### 12.1.1 The measurement problem and interpretation

The measurement problem — why and how quantum superpositions yield definite outcomes — remains unsolved. The projection postulate (§5.1) is an operational rule, not an explanation; the unitary evolution of Postulate 4 applied to system + apparatus produces an entangled superposition, not a definite outcome. Proposed resolutions (Copenhagen, many-worlds, Bohmian mechanics, objective collapse, QBism, decoherence-based approaches) are catalogued in PHYS-D25 [D20-B33, B57]. The status is Level D/E: the problem is recognized as open, the proposals are interpretational rather than predictive, and no consensus exists. Within the scope of this treatise, the projection rule is used as an operational axiom; its interpretational status is deferred to D25.

### 12.1.2 Unsolved bound-state spectra

For a generic potential \(V(\mathbf{x})\), the bound-state spectrum must be computed numerically (§10.10) or approximated (WKB, perturbation theory). There is no general analytical method — this is the practical limitation of the theory. The semiclassical quantization of §10.8 (Bohr–Sommerfeld, Gutzwiller trace formula) is rigorous only in the limit of large quantum numbers or for integrable systems; for chaotic systems, the spectral statistics are described by random matrix theory (→ PHYS-D49) but the rigorous connection remains an active research area (Level B [D20-B27, B34]).

### 12.1.3 Relativistic bound states

The bound-state problem for relativistic particles — atoms, muonic atoms, hadrons — requires the Bethe–Salpeter equation or its nonperturbative generalizations in QFT (→ PHYS-D21). The nonrelativistic Schrödinger equation with relativistic corrections (fine structure, Lamb shift) is accurate to parts per million for light atoms but fails for heavy atoms and for precision tests of QED. The rigorous treatment of relativistic bound states is a frontier of theoretical physics (Level B [D20-B13, B21]).

### 12.1.4 Many-body correlation beyond Hartree–Fock

The independent-particle approximation (Hartree–Fock, §10.7.2) neglects electron correlation — the beyond-mean-field effects that are essential for accurate energies and for understanding chemical bonding. The correlation problem is computationally intractable for more than a few particles: exact diagonalization scales exponentially, and the frontier methods (density functional theory, quantum Monte Carlo, tensor networks, coupled-cluster) are approximate with controlled but limited accuracy (→ PHYS-D26/D42) (Level B [D20-B48]).

### 12.1.5 Low-energy scattering and effective field theory

At low energies, scattering is described by effective range theory and effective field theory (EFT) — the systematic expansion in powers of momentum that connects to QFT (→ PHYS-D21). The EFT approach provides a model-independent description of low-energy scattering and is the foundation of precision few-body physics (nuclear physics, cold atoms) (Level B [D20-B27, B21]).

### 12.1.6 Quantum chaos and spectral statistics

The relationship between classical chaos and quantum spectral statistics is an active research area: classically chaotic systems show level repulsion and random-matrix-theory spectral statistics, while integrable systems show Poisson statistics. The rigorous connection — the Bohigas–Giannoni–Schmit conjecture and its generalizations — remains unproven but is supported by extensive numerical and experimental evidence (→ PHYS-D49) (Level B [D20-B27, B34]).

### 12.1.7 Foundations: Bell tests and Leggett–Garg

Bell's theorem (1964) shows that no local hidden-variable theory can reproduce all quantum predictions; Bell tests (Aspect 1982, and many subsequent experiments) have confirmed quantum mechanics' nonlocal correlations to high precision. The status is experimentally settled (quantum mechanics wins) but interpretationally open — the experiments rule out local hidden variables but do not select among the remaining interpretations (→ PHYS-D25) (Level A experimental [D20-B24]; interpretation → D25).

Leggett–Garg inequalities test macroscopic realism and noninvasive measurability — the classical assumptions underlying the measurement problem. Violations have been observed in superconducting qubits and other systems, providing evidence against macroscopic realism at the quantum scale (Level A experimental [D20-B24]; interpretation → D25).

### 12.1.8 Computational frontier

The exact solution of the many-body Schrödinger equation for more than a few particles remains computationally intractable. The frontier is in approximate methods: density functional theory (DFT), quantum Monte Carlo (QMC), tensor network methods (DMRG, PEPS), and machine-learning-accelerated methods. These methods have revolutionized computational chemistry, materials science, and condensed-matter physics, but they are approximations with controlled but limited accuracy — the "exponential wall" of quantum many-body physics remains (→ PHYS-D26/D42) (Level B [D20-B48]).

**Figure 12.1** (textual description): A problem map with three categories. Left "Foundations" (measurement problem →D25, Bell tests, Leggett–Garg, interpretations). Middle "Technical" (bound-state spectra, semiclassical rigor, relativistic bound states →D21/D22, many-body correlation →D26, EFT →D21). Right "Frontier" (quantum chaos →D49, computational methods →D42, precision tests →D44). Each problem node labeled with status (open/partial/active) and domain pointer.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          12 COMPLETE; Part 13 IN PROGRESS
CURRENT CHAPTER:       Ch. 12 closed (Part 12 done); Ch. 13 opened
COMPLETED SECTIONS:    Part 12 §12.1.1–12.1.8 (open problems: measurement
                       problem →D25, unsolved bound-state spectra,
                       semiclassical quantization rigor →D49,
                       relativistic bound states →D21/D22, many-body
                       correlation →D26, low-energy EFT →D21, quantum
                       chaos →D49, Bell/Leggett–Garg foundations →D25,
                       computational frontier →D42)
IN PROGRESS SECTIONS:  Part 13 §13.1 (glossary)
WORD COUNT:            This installment ~1,600; cumulative ~67,490
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: 2,357; Inst-11: 2,335; Inst-12: 2,992;
                       Inst-13: 1,904; Inst-14: 2,278; Inst-15: 1,952;
                       Inst-16: 1,621; Inst-17: 1,512; Inst-18: 1,700;
                       Inst-19: ~1,600)
WORKED EXAMPLES:       none (problem catalog part)
FIGURES:               Fig 12.1 problem map (foundations/technical/frontier)
IMPORTANT CONCEPTS ESTABLISHED: open problems in three categories;
                       foundations vs technical vs frontier; domain
                       pointers for deeper treatments
CROSS-REFERENCES CREATED: PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,
                       PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26,
                       PHYS-D42, PHYS-D44, PHYS-D49
UNRESOLVED RESEARCH QUESTIONS: none blocking (this part catalogs them)
KNOWN ERRORS REQUIRING REVIEW: none known; numbering divergence continues
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-20.md — Part 13 §13.1–13.6:
                       reference archive part A (glossary ~300 terms,
                       equation index ~120 entries, symbol index, constants
                       table, unit conversions, mathematical identities) —
                       then §13.7–13.12 part B (special functions, experiment
                       tables, timeline, scientists, publications,
                       textbooks) in Inst-21.
```
