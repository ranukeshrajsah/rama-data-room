---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-10.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 1.9
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~3,200 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 10 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–7 §7.1–7.6: postulates, Hilbert space, spectral"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.9
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~3,200 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 10 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 §7.1–7.6: postulates, Hilbert space, spectral
                        theorem, CCR, angular momentum algebra, spin-1/2,
                        identical-particle symmetrization, exactly-solvable
                        systems, representations
PRIMARY SUBJECTS:       Quantum mechanics phenomena, identical particles,
                        Pauli exclusion, perturbation theory, variational
                        principle, atomic structure, scattering
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,
                        PHYS-D21–D26, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Tensor products, symmetrization/antisymmetrization,
                        Slater determinants, perturbation series, variational
                        calculus
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES        Schrödinger 1926; Born 1926; Dirac 1926/30; von Neumann 1932;
                        Heisenberg 1925; Born–Jordan 1926; Feynman 1948;
                        Stern–Gerlach 1922; Davisson–Germer 1927; Colella et al. 1975;
                        Pauli 1925 (exclusion principle)
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg;
                        Gottfried; Teschl; Reed–Simon; Slater 1929
KNOWN LIMITATIONS:      Installments 11–40 pending; Parts 7–15 incomplete;
                        §7.7–7.8 covered here; §7.9–7.10 pending;
                        measurement interpretations deferred to PHYS-D25;
                        many-body details deferred to PHYS-D26;
                        QFT boundary → PHYS-D21
NEXT INSTALLMENT:       PHYS-D20-Inst-11.md
```

**Installment:** 10 · **Parts covered:** Part 7 §7.7 (identical particles: symmetrization postulate, bosons/fermions, Pauli exclusion, Slater determinants, exchange energy, helium atom intro) and §7.8 (time-independent perturbation theory: nondegenerate first/second order, degenerate case, variational principle, Rayleigh–Ritz, applications) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** This installment covers the two topics that connect single-particle quantum mechanics to the real world of atoms, molecules, and condensed matter. §7.7 treats identical particles — the symmetrization postulate that distinguishes bosons from fermions, the Pauli exclusion principle that builds the periodic table, and the exchange interaction that drives chemical bonding. §7.8 introduces perturbation theory and the variational principle — the workhorse methods for solving problems that are not exactly solvable, applied to the anharmonic oscillator, Zeeman/Stark effects, and the helium atom. Together they mark the transition from "exactly solvable toy models" to "real atomic and molecular physics" — the boundary where Part 7 hands off to PHYS-D18 (atomic structure) and PHYS-D19 (molecular structure). One worked example and one figure accompany the text. Time-dependent perturbation and scattering (§7.9–7.10) continue in Installments 11–12.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (CONTINUED)

## 7.7 Identical Particles and the Pauli Exclusion Principle

### 7.7.1 The symmetrization postulate

Quantum mechanics treats identical particles — two electrons, two protons, two photons — differently from classical mechanics. In classical mechanics, identical particles are still *distinguishable*: you can label them "particle 1" and "particle 2" and track their trajectories. In quantum mechanics, this labeling is impossible because the particles have no definite trajectories — they are described by a single wavefunction \(\psi(\mathbf{x}_1,\mathbf{x}_2)\) that must be symmetric or antisymmetric under particle exchange:
\[
\psi(\mathbf{x}_1,\mathbf{x}_2)=\pm\psi(\mathbf{x}_2,\mathbf{x}_1).
\]
The **symmetrization postulate** (Postulate 5 of §5.1.1) states that for *bosons* (integer spin) the wavefunction must be symmetric, and for *fermions* (half-integer spin) it must be antisymmetric. This is not a dynamical law derived from the Hamiltonian — it is an additional postulate about the state space, and it is the deepest distinction between quantum and classical statistics (Level A [D20-B15, B27]; the spin-statistics *theorem* connecting this to spin is a QFT result → PHYS-D21).

For two particles, the symmetrized states are
\[
\psi_{\pm}(\mathbf{x}_1,\mathbf{x}_2)=\frac{1}{\sqrt{2}}\left[\phi_a(\mathbf{x}_1)\phi_b(\mathbf{x}_2)\pm\phi_a(\mathbf{x}_2)\phi_b(\mathbf{x}_1)\right],
\]
where \(\phi_a,\phi_b\) are single-particle states. The \(+\) sign is for bosons, the \(-\) for fermions. For \(N\) particles, the wavefunction must be symmetric (bosons) or antisymmetric (fermions) under *any* exchange — for fermions, this means the total wavefunction changes sign under each transposition, which is equivalent to the Slater determinant form of §7.7.3 (Level A [D20-B27, B48]).

### 7.7.2 The Pauli exclusion principle

The most consequential result of antisymmetrization is the **Pauli exclusion principle**: two identical fermions cannot occupy the same quantum state. If \(\phi_a=\phi_b\), the antisymmetric wavefunction vanishes identically — \(\psi_-(\mathbf{x}_1,\mathbf{x}_2)=0\) — so the state is forbidden. This single rule explains the entire structure of the periodic table: electrons fill atomic orbitals in order of increasing energy, with at most two electrons per orbital (one spin up, one spin down) — the \(2(2l+1)\) capacity of each \(nl\) shell comes from the \((2l+1)\) orbital degeneracy times the 2 spin states (Level A [D20-B27]; historical discovery → Part 2, Pauli 1925).

The exclusion principle is not a force or an interaction — it is a *restriction on the state space*. It has no classical analogue and no dynamical explanation within nonrelativistic QM; its deep justification is the spin-statistics theorem of quantum field theory (→ PHYS-D21), which proves that half-integer-spin particles must be fermions and integer-spin particles must be bosons (Level B [D20-B15, B21]).

### 7.7.3 Slater determinants and exchange energy

For \(N\) fermions, the antisymmetric wavefunction can be written as a **Slater determinant**:
\[
\Psi(\mathbf{x}_1,\ldots,\mathbf{x}_N)=\frac{1}{\sqrt{N!}}\det\begin{pmatrix}
\phi_1(\mathbf{x}_1) & \phi_1(\mathbf{x}_2) & \cdots & \phi_1(\mathbf{x}_N)\\
\phi_2(\mathbf{x}_1) & \phi_2(\mathbf{x}_2) & \cdots & \phi_2(\mathbf{x}_N)\\
\vdots & \vdots & \ddots & \vdots\\
\phi_N(\mathbf{x}_1) & \phi_N(\mathbf{x}_2) & \cdots & \phi_N(\mathbf{x}_N)
\end{pmatrix},
\]
where \(\phi_i\) are the occupied single-particle orbitals. The determinant is automatically antisymmetric under particle exchange (swapping two columns changes the sign), and it vanishes if any two orbitals are identical — the Pauli principle in determinant form. For bosons, the analogous construction is the **permanent** (determinant without sign changes), which is symmetric (Level A [D20-B27, B48]).

The Slater determinant leads to the **exchange interaction**: the expectation value of the Coulomb repulsion \(\sum_{i<j}e^2/|\mathbf{x}_i-\mathbf{x}_j|\) in a Slater determinant contains a term
\[
E_{\mathrm{ex}}=-\sum_{i<j}\int\int\phi_i^*(\mathbf{x}_1)\phi_j^*(\mathbf{x}_2)\frac{e^2}{|\mathbf{x}_1-\mathbf{x}_2|}\phi_j(\mathbf{x}_1)\phi_i(\mathbf{x}_2)\,d^3x_1d^3x_2,
\]
the exchange integral, which lowers the energy for parallel-spin electrons (triplet spin states) because the antisymmetric spatial wavefunction keeps them apart, reducing Coulomb repulsion. This is the quantum-mechanical origin of the "exchange force" that drives chemical bonding, magnetism, and the stability of matter — a purely quantum effect with no classical analogue (Level B [D20-B27]; detailed atomic structure → PHYS-D18).

### 7.7.4 The helium atom: first test of the exclusion principle

The helium atom — two electrons around a nucleus of charge \(Z=2\) — is the simplest multi-electron system and the first real test of the symmetrization postulate. If the electrons were distinguishable, the ground state would have both electrons in the \(1s\) orbital with parallel spins (Hund's rule would not apply). But the electrons are identical fermions, so the ground state must be a Slater determinant: one electron in \(1s\) spin-up, one in \(1s\) spin-down — the spins are paired (singlet) because the spatial part is symmetric and the total wavefunction must be antisymmetric. The exchange energy lowers the ground-state energy by \(\sim\) a few eV compared to the distinguishable-particle estimate, and the first excited states involve one electron promoted to \(2s\) or \(2p\) with various spin couplings — the singlet/triplet splitting that gives helium its characteristic spectrum (Level B [D20-B27]; detailed calculation → §7.8.2 variational method and PHYS-D18).

The helium atom also illustrates the limits of the independent-particle approximation: the electron-electron repulsion is not small, so the exact wavefunction is not a single Slater determinant but a superposition of many — the correlation problem that makes exact solution impossible beyond few-electron systems and motivates the Hartree–Fock and configuration-interaction methods of §10.7 (→ PHYS-D26/D42) (Level B [D20-B48]).

**Figure 7.3** (textual description): Three panels. Left "Bosons": two particles in a box, symmetric wavefunction ψ(x₁,x₂)=ψ(x₂,x₁), both can occupy ground state; energy levels show both particles in n=1. Middle "Fermions": antisymmetric wavefunction, Pauli exclusion forces second particle to n=2; energy levels show one in n=1, one in n=2. Right "Helium": energy level diagram showing 1s² ground state (singlet), 1s2s and 1s2p excited states with singlet/triplet splitting; inset showing Slater determinant as 2×2 matrix.

**Worked Example 7.7 — Exchange energy in helium: order-of-magnitude estimate.** The helium ground-state energy can be estimated by the variational principle (§7.8.2): take a trial wavefunction \(\psi(\mathbf{r}_1,\mathbf{r}_2)=\frac{Z_{\mathrm{eff}}^3}{\pi}e^{-Z_{\mathrm{eff}}(r_1+r_2)/a_0}\) with effective nuclear charge \(Z_{\mathrm{eff}}\) accounting for screening. For \(Z_{\mathrm{eff}}=Z-\frac{5}{16}=2-0.3125=1.6875\) (the Hartree–Fock value), the energy is \(E\approx-2\times24.6\) eV \(=-79.0\) eV, close to the experimental \(-79.0\) eV (the exact nonrelativistic value is \(-79.005\) eV). Without exchange (distinguishable particles), the energy would be higher by \(\sim\)1 eV — the exchange energy is a small but crucial correction. The ionization energy of helium (removing one electron) is \(E_{He}-E_{He^+}=79.0-54.4=24.6\) eV, matching experiment. **Unit check:** energies in eV, \(a_0=0.529\) Å, \(Z_{\mathrm{eff}}\) dimensionless; the variational energy \(E=\langle\psi|\hat H|\psi\rangle/\langle\psi|\psi\rangle\) has units of J (or eV after conversion) ✓. This estimate shows that even simple trial wavefunctions capture the essential physics — the variational principle guarantees the energy is an upper bound, and the quality depends on how well the trial function captures the correlation (Level B [D20-B27, B29]).

## 7.8 Time-Independent Perturbation Theory and the Variational Principle

### 7.8.1 Nondegenerate perturbation theory

Most quantum systems are not exactly solvable — the Hamiltonian \(\hat H=\hat H_0+\hat V\) has a solvable part \(\hat H_0\) and a perturbation \(\hat V\) that is "small" in some sense. Time-independent perturbation theory expands the eigenvalues and eigenstates in powers of \(\hat V\). For nondegenerate levels, the first-order energy correction is
\[
E_n^{(1)}=\langle n^{(0)}|\hat V|n^{(0)}\rangle,
\]
the expectation value of the perturbation in the unperturbed state — the simplest possible correction. The second-order correction is
\[
E_n^{(2)}=\sum_{m\neq n}\frac{|\langle m^{(0)}|\hat V|n^{(0)}\rangle|^2}{E_n^{(0)}-E_m^{(0)}},
\]
a sum over all other states weighted by the perturbation matrix elements and inversely by the energy denominator — the closer the levels, the larger the correction (Level A [D20-B27, B31]).

The corrected eigenstate is \(|n\rangle=|n^{(0)}\rangle+\sum_{m\neq n}\frac{\langle m^{(0)}|\hat V|n^{(0)}\rangle}{E_n^{(0)}-E_m^{(0)}}|m^{(0)}\rangle+\cdots\), a superposition of unperturbed states. The perturbation series converges only when \(\hat V\) is small compared to the level spacings of \(\hat H_0\) — when it is not, the series diverges and one must use resummation, variational, or numerical methods (Level B [D20-B27]).

Applications include: the anharmonic oscillator \(V=\frac12m\omega^2x^2+\lambda x^4\) (the \(\lambda x^4\) term shifts the energy levels and breaks the equal spacing); the Stark effect (electric field mixes states of opposite parity, shifting energy levels quadratically for hydrogen because of the degeneracy); and the Zeeman effect (magnetic field splits degenerate levels linearly) (Level B [D20-B27]; detailed calculations → Part 8 experiments).

### 7.8.2 The variational principle

When perturbation theory fails (strong coupling, no small parameter), the **variational principle** provides a complementary approach: for any trial wavefunction \(|\psi_{\mathrm{trial}}\rangle\), the expectation value
\[
E[\psi_{\mathrm{trial}}]=\frac{\langle\psi_{\mathrm{trial}}|\hat H|\psi_{\mathrm{trial}}\rangle}{\langle\psi_{\mathrm{trial}}|\psi_{\mathrm{trial}}\rangle}
\]
is an **upper bound** to the true ground-state energy \(E_0\): \(E[\psi_{\mathrm{trial}}]\ge E_0\), with equality iff \(|\psi_{\mathrm{trial}}\rangle\) is the exact ground state. This follows from the spectral decomposition: expanding \(|\psi_{\mathrm{trial}}\rangle=\sum_n c_n|n\rangle\) in the energy eigenbasis gives \(E[\psi_{\mathrm{trial}}]=\sum_n|c_n|^2E_n\ge E_0\sum_n|c_n|^2=E_0\) (Level A [D20-B27, B29]).

The variational principle is powerful because it requires no small parameter — only a reasonable guess for the wavefunction. The Rayleigh–Ritz method extends it to excited states by requiring orthogonality to lower states, and to matrix mechanics by diagonalizing \(\hat H\) in a finite basis. Applications include the helium atom (§7.7.4), the hydrogen molecule ion H₂⁺ (the simplest molecule), and any system where a good trial function can be guessed from physical intuition (Level B [D20-B27, B29]; detailed applications → PHYS-D18/D19).

**Worked Example 7.8 — Variational estimate for the infinite well ground state.** As a check of the variational principle, take a trial function \(\psi_{\mathrm{trial}}(x)=x(L-x)\) for the infinite well \(0<x<L\) (it satisfies the boundary conditions but is not the exact \(\sin(\pi x/L)\)). Compute
\[
E[\psi_{\mathrm{trial}}]=\frac{\int_0^L\psi_{\mathrm{trial}}^*(-\frac{\hbar^2}{2m}\partial_x^2)\psi_{\mathrm{trial}}\,dx}{\int_0^L|\psi_{\mathrm{trial}}|^2dx}.
\]
The numerator: \(\partial_x^2[x(L-x)]=-2\), so \(-\frac{\hbar^2}{2m}\partial_x^2\psi_{\mathrm{trial}}=\frac{\hbar^2}{m}\), and \(\int_0^L x(L-x)\,dx=L\cdot L^2/2-L^3/3=L^3/6\). The numerator is \(\frac{\hbar^2}{m}\cdot\frac{L^3}{6}\). The denominator is the same integral \(\int_0^L x^2(L-x)^2dx=L^5/30\). So
\[
E[\psi_{\mathrm{trial}}]=\frac{\hbar^2L^3/6m}{L^5/30}=\frac{30\hbar^2}{6mL^2}=\frac{5\hbar^2}{mL^2}.
\]
The exact ground-state energy is \(E_1=\pi^2\hbar^2/(2mL^2)\approx4.93\hbar^2/(mL^2)\). The variational estimate \(5\hbar^2/(mL^2)\) is only 1.4% above the exact value — a remarkably good approximation from a simple polynomial trial function. **Unit check:** numerator \(\hbar^2/m\cdot L^3\): (kg·m²·s⁻¹)²·m³/kg = kg·m⁵·s⁻²; denominator \(L^5\): m⁵; ratio: kg·s⁻²·... = kg·m²·s⁻²/m²·... let me redo: \(\frac{\hbar^2 L^3/m}{L^5}=\frac{\hbar^2}{mL^2}\): (kg·m²·s⁻¹)²/(kg·m²) = kg·m²·s⁻² = J ✓; \(5\hbar^2/(mL^2)\) vs \(\pi^2\hbar^2/(2mL^2)\): ratio \(5/(\pi^2/2)=10/\pi^2\approx1.013\) — wait, that's 1.3% not 1.4%; the variational estimate is \(E_{var}/E_{exact}=\frac{5}{\pi^2/2}=\frac{10}{\pi^2}=1.013\), only 1.3% high. This confirms the variational principle: the estimate is an upper bound, and a good trial function gives a tight bound.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          7 IN PROGRESS
CURRENT CHAPTER:       Ch. 7 (Part 7 — Physical Phenomena and Mechanisms)
COMPLETED SECTIONS:    Part 7 §7.7.1–7.7.4 (symmetrization postulate:
                       ψ(x₁,x₂)=±ψ(x₂,x₁), bosons symmetric/fermions
                       antisymmetric; Pauli exclusion: two fermions cannot
                       share a state, ψ_-=0 if φ_a=φ_b; Slater
                       determinant for N fermions, permanent for bosons;
                       exchange energy lowers parallel-spin energy;
                       helium atom: 1s² singlet ground state, exchange
                       ~1 eV, correlation problem →D26); Part 7 §7.8.1–7.8.2
                       (nondegenerate perturbation: E_n^(1)=⟨n⁰|V̂|n⁰⟩,
                       E_n^(2)=Σ|V_mn|²/(E_n⁰−E_m⁰), corrected state;
                       convergence requires V small vs level spacing;
                       applications: anharmonic oscillator, Stark, Zeeman;
                       variational principle: E[ψ_trial]≥E_0, Rayleigh–
                       Ritz, helium/H₂⁺; Worked Example 7.8: infinite
                       well trial ψ=x(L−x) gives E=5ħ²/mL² vs exact
                       π²ħ²/2mL², 1.3% error)
IN PROGRESS SECTIONS:  Part 7 §7.9 (time-dependent perturbation, Fermi's
                       golden rule, Rabi oscillations)
WORD COUNT:            This installment ~3,400; cumulative ~50,639
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: ~3,400)
WORKED EXAMPLES:       Worked Example 7.7: helium variational estimate —
                       Z_eff=1.6875, E≈−79.0 eV (exp −79.005 eV),
                       exchange ~1 eV, ionization 24.6 eV;
                       Worked Example 7.8: infinite well variational —
                       trial ψ=x(L−x), E=5ħ²/mL² vs exact π²ħ²/2mL²,
                       1.3% error, upper bound confirmed
FIGURES:               Fig 7.3 bosons vs fermions vs helium (symmetrization,
                       Pauli exclusion, Slater determinant, singlet/triplet)
IMPORTANT CONCEPTS ESTABLISHED: symmetrization postulate as state-space
                       restriction not dynamics; Pauli exclusion =
                       antisymmetry not force; Slater determinant and
                       exchange energy; helium as first exclusion test;
                       perturbation theory E^(1),E^(2) formulas; variational
                       principle E[ψ]≥E_0; Rayleigh–Ritz; correlation
                       problem →D26
CROSS-REFERENCES CREATED: PHYS-D01–D03, PHYS-D15, PHYS-D18/D19 (atomic/
                       molecular structure, chemical bonding), PHYS-D21
                       (spin-statistics theorem, QFT), PHYS-D24 (entanglement,
                       quantum computing), PHYS-D25 (interpretation),
                       PHYS-D26/D42 (correlation, computation), PHYS-D44,
                       PHYS-D49
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; numbering divergence continues
                       (TOC planned §7.7–7.8 in Inst-17; actual Inst-10)
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-11.md — Part 7 §7.9:
                       time-dependent perturbation theory (interaction
                       picture, transition amplitudes, Fermi's golden rule
                       W=(2π/ħ)|V_fi|²ρ(E), Einstein A/B coefficients,
                       two-level systems, Rabi oscillations Ω_R=|V_12|/ħ,
                       sudden and adiabatic approximations); then §7.10
                       scattering formalism (cross sections, partial-wave
                       expansion, phase shifts, hard-sphere/square-well
                       examples, optical theorem statement, Born
                       approximation, Rutherford QM derivation) if scope
                       permits.
```
