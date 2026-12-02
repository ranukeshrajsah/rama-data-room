---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-25.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 3.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~1,800 (this installment; cumulative updated in continuity record)"
completion_status: "SUPPLEMENTS IN PROGRESS — Installment 25"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–15 complete; Supplements A–B done"
primary_subjects: "Supplement C — equivalence proofs matrix↔wave;"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series — SUPPLEMENT)
VERSION:                3.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~1,800 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      SUPPLEMENTS IN PROGRESS — Installment 25
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–15 complete; Supplements A–B done
PRIMARY SUBJECTS:       Supplement C — equivalence proofs matrix↔wave;
                        Supplement D — exactly-solvable model zoo detail
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D18, PHYS-D19, PHYS-D26, PHYS-D30, PHYS-D49
MATHEMATICAL REQUIREMENTS: Eigenfunction expansions, special potentials,
                        spectral theory
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES        Schrödinger 1926; Born 1926; Dirac 1926/27; von Neumann 1932
SECONDARY SOURCES      Sakurai; Shankar; Landau–Lifshitz; Teschl
KNOWN LIMITATIONS:      Supplements continue in Inst-26–27; audit pending
NEXT INSTALLMENT:       PHYS-D20-Inst-26.md
```

**Installment:** 25 · **Parts covered:** Supplement C (Part 6 supplement: matrix↔wave mechanics equivalence proofs) and Supplement D (Part 7 supplement: exactly-solvable model zoo — Morse, Pöschl–Teller, Kronig–Penney, delta comb, quantum graphs) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** This installment covers two supplements. Supplement C gives the detailed proof that matrix mechanics and wave mechanics are equivalent — the mechanism Schrödinger sketched in 1926 and Dirac generalized in 1926–27, made rigorous through the spectral theorem. Supplement D catalogs the exactly-solvable potentials beyond the six of §5.4.3: the Morse potential (molecular vibrations), Pöschl–Teller (nuclear/molecular model), Kronig–Penney (band structure of solids), delta comb, and quantum graphs — each with its spectrum and physical application.

---

# SUPPLEMENT C — EQUIVALENCE PROOFS: MATRIX MECHANICS ↔ WAVE MECHANICS

## C.1 Schrödinger's 1926 proof

Schrödinger's fourth 1926 paper [D20-B10] proved that his wave equation was mathematically equivalent to Heisenberg's matrix mechanics. The proof proceeds in three steps. First, expand the wavefunction in a complete set of eigenfunctions of the Hamiltonian: \(\psi(x,t)=\sum_n c_n\phi_n(x)e^{-iE_nt/\hbar}\). Second, substitute into the time-dependent Schrödinger equation and project onto each eigenfunction — the coefficients \(c_n\) satisfy a system of coupled differential equations. Third, show that these equations are *identical* to the matrix equations of Heisenberg's formulation when the matrix elements are identified as \(A_{mn}=\langle\phi_m|\hat A|\phi_n\rangle=\int\phi_m^*(x)\hat A\phi_n(x)dx\). The eigenvalues of the matrix problem are the same as the eigenvalues of the differential equation — the spectra coincide, and the eigenfunctions are the eigenvectors expressed in the position basis (Level A [D20-B10, B12]).

The key insight is that the "wavefunction" \(\psi(x)=\langle x|\psi\rangle\) is just the position-space representation of the abstract state vector \(|\psi\rangle\); the "matrix elements" \(A_{mn}=\langle m|\hat A|n\rangle\) are just the operator \(\hat A\) expressed in the energy eigenbasis. The two formulations are the same theory in different coordinates — the abstract Hilbert-space formulation of §6.1 is the representation-independent statement of what both are instances of (Level A [D20-B12, B15]).

## C.2 Dirac's transformation theory

Dirac's transformation theory [D20-B12] generalized Schrödinger's proof to arbitrary bases. The central object is the **transformation function** \(\langle a|b\rangle\) — the overlap between eigenstates of two different observables. For position and momentum, \(\langle x|p\rangle=e^{ipx/\hbar}/\sqrt{2\pi\hbar}\) — the Fourier kernel. For any two complete bases \(\{|a\rangle\}\) and \(\{|b\rangle\}\), the transformation is unitary: \(\sum_a|a\rangle\langle a|=\hat I=\sum_b|b\rangle\langle b|\), and the components transform as \(c_a=\sum_b\langle a|b\rangle c_b\) (Level A [D20-B12]).

The physical content is that *all* representations are unitarily equivalent — the choice of basis is a choice of coordinates, not a choice of physics. This is the precise sense in which "wave mechanics" and "matrix mechanics" are one theory: they are the same abstract dynamics expressed in different bases, and the transformation theory provides the dictionary between them (Level A [D20-B12, B15]).

## C.3 von Neumann's rigorous completion

Von Neumann's 1932 treatment [D20-B15] supplied the rigorous foundation: the spectral theorem makes the eigenfunction expansions legitimate for both discrete and continuous spectra; the Stone–von Neumann theorem proves the uniqueness of the CCR representation; and the theory of unbounded operators handles the domain subtleties that Dirac's informal treatment glossed over. The result is that the equivalence of formulations is not just a formal analogy but a *theorem* of functional analysis applied to quantum mechanics (Level A [D20-B15, B45]).

---

# SUPPLEMENT D — THE EXACTLY-SOLVABLE MODEL ZOO (deep-dive on §10.9)

## D.1 The Morse potential

\(V(x)=D_e(1-e^{-a(x-x_e)})^2\) models molecular vibrations with anharmonicity. Its eigenvalues are
\[
E_n=\hbar\omega_e\left(n+\tfrac12\right)-\frac{[\hbar\omega_e(n+\tfrac12)]^2}{4D_e},
\]
showing the vibrational anharmonicity of real molecules — the level spacing decreases with \(n\), and the potential has a finite number of bound states (the dissociation energy \(D_e\)). The Morse potential is the standard model for diatomic molecular vibrations (→ PHYS-D19) (Level A [D20-B27, B29]).

## D.2 The Pöschl–Teller potential

\(V(x)=-\frac{\hbar^2\lambda(\lambda+1)}{2m a^2}\mathrm{sech}^2(x/a)\) is a solvable potential with a finite number of bound states. Its eigenfunctions are associated Legendre functions, and its spectrum is \(E_n=-\frac{\hbar^2}{2ma^2}(\lambda-n)^2\) for \(n=0,1,\ldots,[\lambda]\). The Pöschl–Teller potential is used as a model for nuclear and molecular potentials and as a benchmark for approximation methods (Level A [D20-B27]).

## D.3 The Kronig–Penney model

The Kronig–Penney model — a periodic array of delta-function or square barriers — is the simplest model of a solid. Its band structure shows how periodic potentials produce allowed bands and forbidden gaps: the eigenvalue equation is a transcendental equation whose solutions form bands in \(k\)-space. The Kronig–Penney model is the conceptual foundation of band theory (→ PHYS-D26/D30) (Level A [D20-B27]).

## D.4 The delta comb and quantum graphs

The delta comb — an infinite array of delta potentials — is exactly solvable for both bound and scattering states, modeling superlattices and quantum graphs. Quantum graphs — networks of one-dimensional wires connected at vertices — are exactly solvable for simple topologies and model mesoscopic systems and quantum chaos (→ PHYS-D49) (Level B [D20-B27, B48]).

## D.5 Why the zoo matters

Each model in the zoo illustrates a different aspect of quantum mechanics — anharmonicity (Morse), finite-range potentials (Pöschl–Teller), periodicity (Kronig–Penney), singular interactions (delta comb), and network topology (quantum graphs). They serve as benchmarks for the approximation methods of §7.8 and §10.8: any method that fails on an exactly-solvable model is wrong, and any method that works on all of them is probably right (Level B [D20-B27, B48]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          Supplements IN PROGRESS
CURRENT CHAPTER:       Supplement C (equivalence proofs) + Supplement D
                       (model zoo)
COMPLETED SECTIONS:    Supplement C §C.1–C.3 (Schrödinger's 1926 proof:
                       eigenfunction expansion → matrix equations;
                       Dirac transformation theory: ⟨a|b⟩ overlaps,
                       unitary basis changes; von Neumann rigorous
                       completion via spectral theorem + Stone–von
                       Neumann); Supplement D §D.1–D.5 (Morse potential
                       E_n=ħω_e(n+½)−[ħω_e(n+½)]²/4D_e; Pöschl–Teller
                       E_n=−ħ²(λ−n)²/2ma²; Kronig–Penney bands →D26/D30;
                       delta comb; quantum graphs →D49; zoo as benchmarks)
IN PROGRESS SECTIONS:  Supplement E (scattering worked examples)
WORD COUNT:            This installment ~1,800; cumulative ~78,456
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: 2,357; Inst-11: 2,335; Inst-12: 2,992;
                       Inst-13: 1,904; Inst-14: 2,278; Inst-15: 1,952;
                       Inst-16: 1,621; Inst-17: 1,512; Inst-18: 1,700;
                       Inst-19: 1,511; Inst-20: ~2,100; Inst-21: ~1,800;
                       Inst-22: ~1,500; Inst-23: ~2,400; Inst-24: ~2,000;
                       Inst-25: ~1,800)
WORKED EXAMPLES:       none (supplement parts)
FIGURES:               none
IMPORTANT CONCEPTS ESTABLISHED: equivalence proofs detailed; model zoo
                       spectra; benchmarks for approximation methods
CROSS-REFERENCES CREATED: PHYS-D01–D03, PHYS-D18/D19 (molecular vibrations),
                       PHYS-D21 (QFT), PHYS-D26/D30 (bands), PHYS-D42,
                       PHYS-D49 (quantum chaos)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-26.md — Supplement E
                       (Part 7 supplement: scattering worked examples —
                       Rutherford QM derivation detail, square barrier/well
                       transmission, hard sphere phase shifts); Supplement
                       F (Part 8 supplement: modern precision QM experiments
                       review — g−2, Lamb shift, Bell tests, atom
                       interferometry); then Supplements G/H/I in Inst-27.
```
