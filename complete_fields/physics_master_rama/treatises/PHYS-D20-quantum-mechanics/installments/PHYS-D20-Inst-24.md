---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-24.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 3.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~2,000 (this installment; cumulative updated in continuity record)"
completion_status: "SUPPLEMENTS IN PROGRESS — Installment 24"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–15 complete"
primary_subjects: "Supplement A — uncertainty principles deep-dive;"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series — SUPPLEMENT)
VERSION:                3.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~2,000 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      SUPPLEMENTS IN PROGRESS — Installment 24
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–15 complete
PRIMARY SUBJECTS:       Supplement A — uncertainty principles deep-dive;
                        Supplement B — functional analysis for physicists
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D24, PHYS-D25, PHYS-D33
MATHEMATICAL REQUIREMENTS: Operator theory, entropy, domain theory
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES        Robertson 1929; Schrödinger 1930; Białynicki-Birula & Mycielski 1975
SECONDARY SOURCES      Sakurai; Shankar; Teschl; Reed–Simon; Peres
KNOWN LIMITATIONS:      Supplements continue in Inst-25–27; audit pending
NEXT INSTALLMENT:       PHYS-D20-Inst-25.md
```

**Installment:** 24 · **Parts covered:** Supplement A (Part 3 deep-dive: uncertainty principles — Robertson–Schrödinger derivation, entropic uncertainty) and Supplement B (Part 4 supplement: functional analysis for physicists — domains, self-adjoint extensions) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** This installment begins the supplement series — deeper treatments of topics that were covered at statement level in the main body. Supplement A develops the uncertainty principle beyond the Robertson–Schrödinger bound of §5.3.1: the full derivation, the stronger entropic uncertainty relations, and their information-theoretic significance (→ PHYS-D24). Supplement B develops the functional-analytic machinery of Part 4 in greater depth: operator domains, self-adjoint extensions, and the rigorous treatment of unbounded operators that was flagged as deferred to PHYS-D03/D33. These supplements are not new content but deeper versions of existing sections — they assume the main-body treatment and extend it.

---

# SUPPLEMENT A — UNCERTAINTY PRINCIPLES (deep-dive on Part 3 §3.2.2, Part 5 §5.3.1)

## A.1 The Robertson–Schrödinger derivation in detail

The uncertainty relation §5.3.1 was stated as a theorem; here is the full derivation. For any two observables \(\hat A,\hat B\) and any state \(|\psi\rangle\), define the centered operators \(\Delta\hat A=\hat A-\langle\hat A\rangle\), \(\Delta\hat B=\hat B-\langle\hat B\rangle\), and the vectors \(|\psi_A\rangle=\Delta\hat A|\psi\rangle\), \(|\psi_B\rangle=\Delta\hat B|\psi\rangle\) in Hilbert space. The variances are \((\Delta A)^2=\|\psi_A\|^2\), \((\Delta B)^2=\|\psi_B\|^2\). Consider the inner product
\[
\langle\psi_A|\psi_B\rangle=\langle\psi|\Delta\hat A\Delta\hat B|\psi\rangle.
\]
By Cauchy–Schwarz, \(|\langle\psi_A|\psi_B\rangle|^2\le(\Delta A)^2(\Delta B)^2\). Now decompose \(\Delta\hat A\Delta\hat B=\frac12\{\Delta\hat A,\Delta\hat B\}+\frac12[\Delta\hat A,\Delta\hat B]\): the anticommutator part is Hermitian (real expectation value), the commutator part is anti-Hermitian (purely imaginary expectation value). Therefore
\[
|\langle\psi_A|\psi_B\rangle|^2=\frac14\left|\langle\{\Delta\hat A,\Delta\hat B\}\rangle+\langle[\Delta\hat A,\Delta\hat B]\rangle\right|^2
\ge\frac14\left|\langle[\Delta\hat A,\Delta\hat B]\rangle\right|^2=\frac14\left|\langle[\hat A,\hat B]\rangle\right|^2,
\]
since the centered commutator equals the original commutator (the c-number terms cancel). Combining gives the **Robertson–Schrödinger inequality**
\[
(\Delta A)^2(\Delta B)^2\ge\frac14\left|\langle[\hat A,\hat B]\rangle\right|^2
+\frac14\left|\langle\{\Delta\hat A,\Delta\hat B\}\rangle\right|^2,
\]
which is *stronger* than the simpler Robertson form \(\Delta A\,\Delta B\ge\frac12|\langle[\hat A,\hat B]\rangle|\) stated in §5.3.1 — the Schrödinger refinement includes the anticommutator term, which vanishes only for minimum-uncertainty states (Level A [D20-B27, B28]).

For \([\hat x,\hat p]=i\hbar\), the anticommutator term vanishes for Gaussian states (which have \(\langle\{\Delta x,\Delta p\}\rangle=0\)), giving the saturated bound \(\Delta x\,\Delta p=\hbar/2\) — the minimum-uncertainty states are exactly the Gaussians of §7.1.2 and the coherent states of §7.3.1 (Level A [D20-B27]).

## A.2 Entropic uncertainty relations

The variance-based uncertainty relation measures spread in a *quadratic* sense. A stronger, information-theoretic version uses **entropies**: for position and momentum, the entropic uncertainty relation (Białynicki-Birula & Mycielski 1975; Deutsch 1983) states
\[
S_x+S_p\ge\ln(e\pi\hbar/2),
\]
where \(S_x=-\int|\psi(x)|^2\ln|\psi(x)|^2dx\) is the position-space Shannon entropy and \(S_p\) the momentum-space entropy (with appropriate normalization). This bound is *stronger* than the Heisenberg relation: it constrains the *information content* of the distributions, not just their widths, and it is saturated by Gaussians in the appropriate limit (Level A [D20-B27]; entropic uncertainty → PHYS-D24 for information-theoretic applications).

The entropic formulation has several advantages: it is basis-independent (unlike variance, which depends on the choice of observable), it applies to discrete as well as continuous variables, and it connects directly to quantum information theory — the entropic uncertainty relation is the foundation of quantum cryptography's security proofs (→ PHYS-D24) (Level B [D20-B15, B36]).

## A.3 Uncertainty for angular momentum and spin

For angular momentum, the commutation relations \([\hat L_i,\hat L_j]=i\hbar\epsilon_{ijk}\hat L_k\) give state-dependent uncertainty bounds: \(\Delta L_x\,\Delta L_y\ge\frac{\hbar}{2}|\langle L_z\rangle|\). For a state \(|l,m\rangle\) with definite \(L_z=\hbar m\), the uncertainty in \(L_x,L_y\) is fixed by the angular momentum algebra — there is no state with definite values of two components simultaneously, which is the group-theoretic origin of the uncertainty principle for angular momentum (Level A [D20-B27]).

For spin-1/2, the uncertainty relation \(\Delta S_x\,\Delta S_y\ge\frac{\hbar}{2}|\langle S_z\rangle|\) applies to the two-component spinor; for a spin-up state \(|\uparrow\rangle\), \(\Delta S_z=0\) but \(\Delta S_x=\Delta S_y=\hbar/2\) — maximal uncertainty in the transverse components, as required by the spin algebra (Level A [D20-B27]).

## A.4 Number-phase uncertainty and beyond

For the harmonic oscillator, the number operator \(\hat N=\hat a^\dagger\hat a\) and phase operator \(\hat\phi\) (defined via \(\hat a=\sqrt{\hat N}e^{i\hat\phi}\)) satisfy a number-phase uncertainty relation \(\Delta N\,\Delta\phi\ge\frac12\) — the quantum limit on phase estimation, which is the foundation of quantum metrology and atomic clocks (→ PHYS-D44) (Level B [D20-B27, B29]).

The general lesson is that *every* pair of noncommuting observables has an uncertainty relation, and the specific form depends on the commutator: for canonical pairs \([\hat x,\hat p]=i\hbar\) it is state-independent; for angular momentum it is state-dependent through \(\langle L_z\rangle\); for number-phase it involves the phase operator's subtleties. The uncertainty principle is not a single inequality but a *family* of inequalities, one for each pair of incompatible observables — the algebraic consequence of noncommutativity (Level A [D20-B27, B28]).

---

# SUPPLEMENT B — FUNCTIONAL ANALYSIS FOR PHYSICISTS (deep-dive on Part 4)

## B.1 Operator domains and the domain problem

Part 4 introduced unbounded operators and domains at statement level; here is the deeper treatment. An operator \(\hat A\) on Hilbert space \(\mathcal{H}\) is defined not just by its action \(\hat A|\psi\rangle\) but by its **domain** \(D(\hat A)\subset\mathcal{H}\) — the set of vectors on which it is defined. For unbounded operators like \(\hat x,\hat p\), the domain is a proper dense subset of \(\mathcal{H}\), not all of it. The domain is not a technicality — it is where the physics lives: the self-adjointness of \(\hat H\) depends on its domain, which determines the boundary conditions and hence the allowed states (Level A [D20-B15, B45, B46]).

The position operator \(\hat x\) has domain \(D(\hat x)=\{\psi\in L^2(\mathbb{R}):x\psi(x)\in L^2(\mathbb{R})\}\) — wavefunctions that decay fast enough that \(x\psi\) is still square-integrable. The momentum operator \(\hat p=-i\hbar\partial_x\) has domain \(D(\hat p)=H^1(\mathbb{R})\) — wavefunctions with square-integrable first derivatives (the Sobolev space \(H^1\)). These domains are dense in \(L^2\) but proper subsets — most wavefunctions are in neither domain, which is why the CCR \([\hat x,\hat p]=i\hbar\) holds only on the intersection \(D(\hat x)\cap D(\hat p)\cap D(\hat x\hat p)\cap D(\hat p\hat x)\), which is dense but not all of \(\mathcal{H}\) (Level A [D20-B45]).

## B.2 Self-adjoint extensions

A symmetric operator \(\hat A\) (one satisfying \(\langle\phi|\hat A\psi\rangle=\langle\hat A\phi|\psi\rangle\) on its domain) may have many self-adjoint extensions — different choices of boundary conditions that make it self-adjoint. The **deficiency indices** \(n_\pm=\dim\ker(\hat A^\dagger\mp i)\) classify the extensions: if \(n_+=n_-=0\), the operator is essentially self-adjoint (unique extension); if \(n_+=n_-=n>0\), there is an \(n\)-parameter family of self-adjoint extensions; if \(n_+\neq n_-\), there is no self-adjoint extension (Level A [D20-B45, B46]).

The physical content is profound: the same formal Hamiltonian can describe different physical systems depending on the boundary conditions — the infinite square well with different wall types, the delta-function potential with different strengths, the Aharonov–Bohm solenoid with different fluxes. The choice of self-adjoint extension is a *physical input*, not a mathematical convenience — it encodes what happens at the boundaries of the system (Level B [D20-B15, B46]).

## B.3 Stone's theorem and unitary groups

Stone's theorem (§4.3.5) states that every strongly continuous one-parameter unitary group \(\hat U(t)=e^{-i\hat Gt/\hbar}\) has a unique self-adjoint generator \(\hat G\), and conversely every self-adjoint operator generates such a group. This is the rigorous foundation of the postulate that time evolution is unitary: the Hamiltonian \(\hat H\) is the generator of time translations, and its self-adjointness is what guarantees unitarity (Level A [D20-B45]).

The theorem applies to all continuous symmetries: translations (generator \(\hat{\mathbf p}\)), rotations (generator \(\hat{\mathbf J}\)), gauge transformations (generator charge), and time evolution itself (generator \(\hat H\)). The classification of quantum symmetries is therefore the classification of self-adjoint operators and their unitary groups — the mathematical foundation of Wigner's theorem (§10.1) (Level A [D20-B15, B34]).

## B.4 The rigged Hilbert space

For continuous spectra (position, momentum), the eigenstates are not normalizable and do not belong to \(\mathcal{H}\) — they are generalized eigenstates in the sense of Gelfand's rigged Hilbert space (Gel'fand triple) \(\Phi\subset\mathcal{H}\subset\Phi'\), where \(\Phi\) is a dense subspace of "nice" test functions (e.g., Schwartz space \(\mathcal{S}\)) and \(\Phi'\) is its dual space of distributions. The position eigenstates \(|x\rangle\) and momentum eigenstates \(|p\rangle\) live in \(\Phi'\), not \(\mathcal{H}\), which is why they have delta-function normalization and why the Fourier transform is a unitary map between them (Level A [D20-B45, B46]; detailed → PHYS-D03 for the full rigged Hilbert space formalism).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          Supplements IN PROGRESS
CURRENT CHAPTER:       Supplement A (uncertainty deep-dive) + Supplement B
                       (functional analysis deep-dive)
COMPLETED SECTIONS:    Supplement A §A.1–A.4 (Robertson–Schrödinger full
                       derivation with anticommutator term; entropic
                       uncertainty S_x+S_p≥ln(eπħ/2); angular momentum
                       state-dependent bounds; number-phase uncertainty;
                       uncertainty as family of inequalities);
                       Supplement B §B.1–B.4 (operator domains D(x̂),
                       D(p̂)=H¹; self-adjoint extensions and deficiency
                       indices n±; Stone's theorem for unitary groups;
                       rigged Hilbert space Gel'fand triple)
IN PROGRESS SECTIONS:  Supplement C (equivalence proofs matrix↔wave)
WORD COUNT:            This installment ~2,000; cumulative ~76,897
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: 2,357; Inst-11: 2,335; Inst-12: 2,992;
                       Inst-13: 1,904; Inst-14: 2,278; Inst-15: 1,952;
                       Inst-16: 1,621; Inst-17: 1,512; Inst-18: 1,700;
                       Inst-19: 1,511; Inst-20: ~2,100; Inst-21: ~1,800;
                       Inst-22: ~1,500; Inst-23: ~2,400; Inst-24: ~2,000)
WORKED EXAMPLES:       none (supplement deep-dive parts)
FIGURES:               none
IMPORTANT CONCEPTS ESTABLISHED: Robertson–Schrödinger stronger than
                       Robertson; entropic uncertainty; operator domains;
                       deficiency indices; self-adjoint extensions as
                       physical input; Stone's theorem; rigged Hilbert space
CROSS-REFERENCES CREATED: PHYS-D01–D03 (functional analysis), PHYS-D15,
                       PHYS-D18/D19, PHYS-D21 (QFT), PHYS-D24 (information
                       theory), PHYS-D25 (interpretation), PHYS-D26/D42,
                       PHYS-D33, PHYS-D44 (metrology), PHYS-D49
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-25.md — Supplement C
                       (Part 6 supplement: equivalence proofs matrix↔
                       wave mechanics — detailed Schrödinger 1926 proof,
                       Dirac transformation theory rigorous version);
                       Supplement D (Part 7 supplement: exactly-solvable
                       model zoo detail — Morse, Pöschl–Teller, Kronig–
                       Penney, delta comb, quantum graphs with spectra);
                       then Supplement E/F/G/H/I in Inst-26–27.
```
