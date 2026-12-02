---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-11.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 2.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~3,400 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 11 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–7 §7.1–7.8: postulates, Hilbert space, spectral"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~3,400 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 11 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 §7.1–7.8: postulates, Hilbert space, spectral
                        theorem, CCR, perturbation theory (time-independent),
                        variational principle, exactly-solvable systems,
                        representations, identical particles
PRIMARY SUBJECTS:       Quantum mechanics phenomena, time-dependent
                        perturbation theory, Fermi's golden rule, Rabi
                        oscillations, scattering theory, cross sections,
                        partial-wave analysis, Born approximation
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,
                        PHYS-D21–D26, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Time-dependent perturbation series, interaction
                        picture, transition amplitudes, partial-wave expansion,
                        phase shifts, differential cross sections
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES        Schrödinger 1926; Born 1926; Dirac 1926/30; von Neumann 1932;
                        Heisenberg 1925; Born–Jordan 1926; Feynman 1948;
                        Stern–Gerlach 1922; Davisson–Germer 1927; Colella et al. 1975;
                        Pauli 1925; Fermi 1950 (golden rule)
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg;
                        Gottfried; Teschl; Reed–Simon; Taylor "Scattering Theory"
KNOWN LIMITATIONS:      Installments 12–40 pending; Parts 7–15 incomplete;
                        §7.9–7.10 covered here — Part 7 COMPLETE after this;
                        measurement interpretations deferred to PHYS-D25;
                        many-body details deferred to PHYS-D26;
                        QFT boundary → PHYS-D21
NEXT INSTALLMENT:       PHYS-D20-Inst-12.md
```

**Installment:** 11 · **Parts covered:** Part 7 §7.9 (time-dependent perturbation theory: interaction picture, transition amplitudes, Fermi's golden rule, Einstein A/B coefficients, two-level systems, Rabi oscillations, sudden and adiabatic approximations) and §7.10 (scattering formalism: cross sections, partial-wave expansion, phase shifts, optical theorem, Born approximation, Rutherford scattering) — **completing Part 7** · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** This installment completes Part 7 — the phenomenological core of the treatise. §7.9 develops time-dependent perturbation theory: how systems transition between states under time-dependent perturbations, the golden rule that governs transition rates, the two-level system that underlies all of quantum optics and NMR, and the sudden/adiabatic approximations that bracket the sudden-change limit. §7.10 develops scattering theory: how particles interact with targets, the partial-wave expansion that decomposes scattering into angular-momentum channels, the optical theorem that links forward scattering to total cross section, and the Born approximation that makes weak-potential scattering calculable. Together these are the tools for understanding all collision experiments, spectroscopic transitions, and quantum transitions in atoms, molecules, and nuclei. Two worked examples and one figure accompany the text. Part 8 (experimental foundations) begins in Installment 12.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (CONCLUDED)

## 7.9 Time-Dependent Perturbation Theory

### 7.9.1 The interaction picture and transition amplitudes

When the Hamiltonian has a time-dependent perturbation \(\hat H=\hat H_0+\hat V(t)\), the system can transition between eigenstates of \(\hat H_0\). The interaction picture of §5.1.4 separates the evolution: states evolve under \(\hat V_I(t)=e^{i\hat H_0t/\hbar}\hat V(t)e^{-i\hat H_0t/\hbar}\), while operators evolve under \(\hat H_0\). The transition amplitude from initial state \(|i\rangle\) to final state \(|f\rangle\) to first order is
\[
c_f^{(1)}(t)=\frac{1}{i\hbar}\int_{t_0}^{t}dt'\,\langle f|\hat V_I(t')|i\rangle
=\frac{1}{i\hbar}\int_{t_0}^{t}dt'\,e^{i\omega_{fi}t'}\langle f|\hat V(t')|i\rangle,
\]
where \(\omega_{fi}=(E_f-E_i)/\hbar\) is the transition frequency. The probability is \(P_{i\to f}=|c_f^{(1)}|^2\). For a perturbation that is turned on at \(t=0\) and remains constant, the integral gives
\[
c_f^{(1)}(t)=\frac{\langle f|\hat V|i\rangle}{i\hbar}\cdot\frac{e^{i\omega_{fi}t}-1}{i\omega_{fi}}
=\frac{\langle f|\hat V|i\rangle}{\hbar\omega_{fi}}\left(e^{i\omega_{fi}t}-1\right),
\]
so \(|c_f^{(1)}|^2=\frac{4|\langle f|\hat V|i\rangle|^2}{\hbar^2\omega_{fi}^2}\sin^2(\omega_{fi}t/2)\) — the probability oscillates in time rather than growing, a signature that first-order perturbation theory for discrete states predicts Rabi-like oscillations, not irreversible transitions (Level A [D20-B27, B32]).

### 7.9.2 Fermi's golden rule and Einstein coefficients

For transitions to a *continuum* of final states (or a dense spectrum), the oscillating probability averages to a constant transition *rate*. Fermi's golden rule E14,
\[
W_{i\to f}=\frac{2\pi}{\hbar}|\langle f|\hat V|i\rangle|^2\rho(E_f),
\]
gives the rate for a perturbation coupling \(|i\rangle\) to a continuum of density \(\rho(E_f)\). For a sinusoidal perturbation \(\hat V(t)=\hat V_0\cos\omega t\), the rule becomes
\[
W_{i\to f}=\frac{\pi}{2\hbar^2}|\langle f|\hat V_0|i\rangle|^2\rho(E_f)\left[\delta(\omega_{fi}-\omega)+\delta(\omega_{fi}+\omega)\right],
\]
showing that transitions occur only when the perturbation frequency matches the transition frequency \(\omega_{fi}\) — resonance. This is the quantum origin of absorption and emission spectra: atoms absorb photons only at their resonant frequencies (Level A [D20-B27, B32]).

The golden rule connects directly to Einstein's A and B coefficients for spontaneous and stimulated emission. The spontaneous emission rate (Einstein \(A\) coefficient) is
\[
A_{if}=\frac{\omega_{if}^3|\langle f|\hat{\mathbf d}|i\rangle|^2}{3\pi\epsilon_0\hbar c^3},
\]
where \(\hat{\mathbf d}=-e\hat{\mathbf r}\) is the dipole operator — the rate at which an excited atom emits a photon spontaneously. The stimulated emission rate (Einstein \(B\) coefficient) is proportional to the radiation energy density, and the absorption rate is related by detailed balance. These coefficients are the foundation of laser physics: population inversion requires \(B_{12}>B_{21}\) or \(A_{21}\) small enough that stimulated emission dominates spontaneous emission — the condition for laser action (→ PHYS-D15) (Level B [D20-B27, B29]).

### 7.9.3 Two-level systems and Rabi oscillations

The simplest nontrivial system is the **two-level system**: a system with only two relevant states \(|g\rangle\) (ground) and \(|e\rangle\) (excited), coupled by a perturbation \(\hat V\) with matrix element \(V_{eg}=\langle e|\hat V|g\rangle\). In the rotating-wave approximation (valid near resonance \(\omega\approx\omega_{eg}\)), the dynamics reduces to a 2×2 problem with Rabi frequency
\[
\Omega_R=\frac{|V_{eg}|}{\hbar},
\]
and the state oscillates between \(|g\rangle\) and \(|e\rangle\) with period \(T_R=2\pi/\Omega_R\) — **Rabi oscillations**. These are the quantum analogue of classical driven oscillations, and they are the operational principle of NMR, ESR, atomic clocks, and quantum computing (a two-level system is a qubit) (Level A [D20-B27, B29]; applications → PHYS-D44/D24).

The two-level system also illustrates the **sudden approximation**: if the perturbation changes faster than the system's response time \(\sim1/\omega_{eg}\), the state does not have time to adjust and remains in its initial configuration — the sudden approximation says the state is unchanged immediately after a sudden change, then evolves under the new Hamiltonian. The **adiabatic approximation** is the opposite limit: if the perturbation changes slowly compared to \(1/\omega_{eg}\), the system stays in the instantaneous eigenstate of \(\hat H(t)\), accumulating only a phase — the adiabatic theorem. These two limits bracket all time-dependent processes and are essential for understanding quantum control and quantum annealing (Level B [D20-B27]).

**Worked Example 7.9 — Rabi frequency and π-pulse in NMR.** A proton spin in a 1 T magnetic field has Larmor frequency \(\nu_L=\gamma_p B_0/2\pi\), where \(\gamma_p=2\pi\times42.58\) MHz/T is the proton gyromagnetic ratio. At \(B_0=1\) T, \(\nu_L=42.58\) MHz. A resonant RF field \(B_1=10\) µT drives Rabi oscillations with frequency \(\nu_R=\gamma_p B_1/2\pi=42.58\times10^{-3}\times10^{-5}=4.26\) kHz — wait, let me recompute: \(\gamma_p/2\pi=42.58\) MHz/T, so \(\nu_R=(\gamma_p/2\pi)B_1=42.58\times10^6\times10^{-5}=425.8\) Hz. A π-pulse (complete inversion) takes \(t_\pi=1/(2\nu_R)=1/(2\times425.8)=1.17\) ms. **Unit check:** \(\nu_R=(\gamma_p/2\pi)B_1\): (Hz/T)·T = Hz ✓; \(t_\pi=1/2\nu_R\): s ✓. This is the timescale of NMR pulses — milliseconds for protons at 1 T, microseconds for electrons at the same field (because \(\gamma_e/\gamma_p\approx658\)). The Rabi formula \(\Omega_R=\gamma B_1\) is the same for all magnetic resonance: the coupling strength is the gyromagnetic ratio times the driving field, and the oscillation frequency determines how fast you can flip the spin — the fundamental limit on quantum gate speed in spin-based quantum computing (Level B [D20-B27]; NMR → PHYS-D44/D42).

## 7.10 Scattering Theory

### 7.10.1 Cross sections and the scattering amplitude

Scattering is the experimental probe of quantum mechanics: fire particles at a target, measure the angular distribution of scattered particles, and infer the interaction. The fundamental quantity is the **differential cross section** \(d\sigma/d\Omega\), defined so that the number of particles scattered into solid angle \(d\Omega\) is
\[
dN=\frac{d\sigma}{d\Omega}\,d\Omega\times(\text{incident flux}).
\]
For a central potential, the scattered wavefunction at large distances has the form
\[
\psi(\mathbf r)\xrightarrow{r\to\infty}e^{ikz}+f(\theta)\frac{e^{ikr}}{r},
\]
where the first term is the incident plane wave and the second is the scattered spherical wave with amplitude \(f(\theta)\) — the **scattering amplitude**. The differential cross section is \(|f(\theta)|^2\), and the total cross section is
\[
\sigma_{\mathrm{tot}}=\int|f(\theta)|^2d\Omega=2\pi\int_0^\pi|f(\theta)|^2\sin\theta\,d\theta.
\]
This is Born's 1926 scattering theory [D20-B11] — the same paper that introduced the probability interpretation — and it remains the foundation of all scattering calculations (Level A [D20-B11, B27]).

### 7.10.2 Partial-wave expansion and phase shifts

For a central potential, the scattering problem separates into angular-momentum channels. Expanding the plane wave in spherical waves (partial waves) and solving the radial equation for each orbital angular momentum \(l\), the scattering amplitude becomes the partial-wave series E15:
\[
f(\theta)=\sum_{\ell=0}^{\infty}(2\ell+1)\frac{e^{2i\delta_\ell}-1}{2ik}P_\ell(\cos\theta),
\]
where \(\delta_\ell\) is the **phase shift** for the \(\ell\)-th partial wave — the phase by which the scattered wave is shifted relative to the free wave due to the potential. The phase shifts are determined by matching the radial wavefunction at the potential's edge; they contain all the information about the interaction (Level A [D20-B27, B32]).

The physical interpretation is powerful: each partial wave \(\ell\) corresponds to a definite angular momentum, and the phase shift \(\delta_\ell\) measures how much the potential "delays" or "advances" that wave. For a hard sphere of radius \(a\), \(\delta_\ell=-ka j_\ell'(ka)/n_\ell'(ka)\) (Bessel functions); for a square well or barrier, the phase shifts are found from matching conditions; for weak potentials, the Born approximation gives \(\delta_\ell\approx-\frac{2mk}{\hbar^2}\int_0^\infty j_\ell^2(kr)V(r)r^2dr\) (Level A [D20-B27]).

The **optical theorem** E16,
\[
\sigma_{\mathrm{tot}}=\frac{4\pi}{k}\mathrm{Im}\,f(0),
\]
links the total cross section to the imaginary part of the forward-scattering amplitude — a consequence of unitarity (probability conservation) that holds for any potential. It is the scattering analogue of the continuity equation and is one of the most elegant results in quantum mechanics (Level A [D20-B27]).

### 7.10.3 The Born approximation and Rutherford scattering

For weak potentials or high energies, the **Born approximation** treats the scattering amplitude as the Fourier transform of the potential:
\[
f_B(\theta)=-\frac{2m}{4\pi\hbar^2}\int e^{-i\mathbf q\cdot\mathbf r}V(\mathbf r)d^3r,\qquad \mathbf q=\mathbf k_f-\mathbf k_i,
\]
where \(q=2k\sin(\theta/2)\) is the momentum transfer. This is the first-order term of the Dyson series E4 and is valid when the potential is weak compared to the kinetic energy or when the de Broglie wavelength is small compared to the potential's range (Level A [D20-B27]).

For the Coulomb potential \(V(r)=-e^2/(4\pi\epsilon_0 r)\) (Rutherford scattering), the Born approximation gives
\[
\frac{d\sigma}{d\Omega}=\left(\frac{2m e^2}{4\pi\epsilon_0\hbar^2}\right)^2\frac{1}{16k^4\sin^4(\theta/2)}
=\left(\frac{e^2}{16\pi\epsilon_0 E}\right)^2\frac{1}{\sin^4(\theta/2)},
\]
which is exactly the Rutherford formula — the quantum-mechanical derivation of the classical result, valid because the Coulomb potential is long-range and the Born approximation happens to be exact for it (a special property of the Coulomb potential, related to its hidden symmetry) (Level A [D20-B27]; Rutherford scattering history → Part 2/8).

The Born approximation also gives the **hard-sphere** result \(d\sigma/d\Omega=a^2/4\) (isotropic scattering) and the **square-barrier** tunneling result — the same exponential suppression as §7.2.2, now derived from the scattering formalism. These examples show that scattering theory unifies bound-state physics (tunneling) and collision physics (cross sections) in a single framework (Level B [D20-B27]).

**Figure 7.4** (textual description): Left panel "Partial waves": incident plane wave decomposed into spherical waves labeled by l=0,1,2,...; each partial wave acquires phase shift δ_l at the potential; outgoing waves interfere to give angular distribution. Right panel "Rutherford scattering": differential cross section dσ/dΩ vs θ on log scale, showing 1/sin⁴(θ/2) divergence at small angles; inset showing classical hyperbolic trajectory and impact parameter b related to scattering angle.

**Worked Example 7.10 — Hard-sphere scattering cross section.** For a hard sphere of radius \(a\), the phase shifts are \(\delta_\ell=-ka\,j_\ell'(ka)/n_\ell'(ka)\) where \(j_\ell,n_\ell\) are spherical Bessel functions. In the low-energy limit \(ka\ll1\), only the \(\ell=0\) partial wave contributes significantly, giving \(\delta_0\approx-ka\) and
\[
\frac{d\sigma}{d\Omega}\approx\left|\frac{e^{2i\delta_0}-1}{2ik}\right|^2\approx a^2,
\]
so the total cross section \(\sigma=4\pi a^2\) — four times the geometric cross section \(\pi a^2\). This factor of 4 is a purely quantum effect: the de Broglie wavelength is much larger than the sphere, so the particle "sees" a larger effective target. At high energies \(ka\gg1\), many partial waves contribute and the cross section approaches the classical \(\pi a^2\) — the quantum-classical transition in scattering. **Unit check:** \(\delta_0\) dimensionless (phase), \(k\) in m⁻¹, \(a\) in m, \(f\) in m, \(d\sigma/d\Omega\) in m² ✓; \(\sigma=4\pi a^2\): m² ✓. This example shows that even the simplest scattering problem has quantum surprises — the factor of 4 is invisible classically but essential for understanding neutron scattering, atomic collisions, and nuclear reactions (Level B [D20-B27]; applications → Part 8/9).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          7 COMPLETE; Part 8 IN PROGRESS
CURRENT CHAPTER:       Ch. 7 closed (§7.9–7.10 done); Ch. 8 opened
COMPLETED SECTIONS:    Part 7 §7.9.1–7.9.3 (interaction picture, transition
                       amplitude c_f^(1)=(1/iħ)∫e^{iω_fi t'}V(t')dt',
                       discrete-state oscillation |c|²∝sin²(ωt/2);
                       Fermi golden rule W=(2π/ħ)|V_fi|²ρ(E), resonance
                       condition, Einstein A coefficient A_if=ω³|d_if|²/
                       3πε₀ħc³, B coefficients, population inversion →D15;
                       two-level system, Rabi frequency Ω_R=|V_eg|/ħ,
                       Rabi oscillations period 2π/Ω_R, sudden vs adiabatic
                       approximations); Part 7 §7.10.1–7.10.3 (scattering:
                       ψ→e^{ikz}+f(θ)e^{ikr}/r, dσ/dΩ=|f|², σ_tot=∫|f|²dΩ;
                       partial-wave expansion f=Σ(2l+1)(e^{2iδ_l}−1)/2ik
                       P_l(cosθ), phase shifts δ_l; optical theorem
                       σ_tot=4π Im f(0)/k; Born approximation f_B=−2m/4πħ²
                       ∫e^{−iq·r}V(r)d³r; Rutherford dσ/dΩ=(e²/16πε₀E)²/
                       sin⁴(θ/2) exact for Coulomb; hard-sphere σ=4πa²
                       low-energy, πa² high-energy)
IN PROGRESS SECTIONS:  Part 8 §8.1 (blackbody, photoelectric, Compton
                       experiments)
WORD COUNT:            This installment ~3,600; cumulative ~53,196
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: 2,357; Inst-11: ~3,600)
WORKED EXAMPLES:       Worked Example 7.9: proton NMR at 1 T — ν_L=42.58 MHz,
                       B_1=10 µT → ν_R=425.8 Hz, π-pulse 1.17 ms, electron
                       658× faster; Worked Example 7.10: hard-sphere
                       scattering — low-energy σ=4πa² (4× geometric),
                       high-energy →πa² classical limit
FIGURES:               Fig 7.4 partial-wave decomposition + Rutherford
                       scattering dσ/dΩ vs θ
IMPORTANT CONCEPTS ESTABLISHED: interaction picture for time-dependent
                       perturbations; Fermi golden rule as continuum limit;
                       Einstein A/B coefficients → laser physics; two-level
                       system = qubit; Rabi oscillations; sudden/adiabatic
                       approximations; scattering amplitude f(θ); partial
                       waves = angular momentum channels; phase shifts;
                       optical theorem = unitarity in scattering; Born
                       approximation; Rutherford formula from QM
CROSS-REFERENCES CREATED: PHYS-D01–D03, PHYS-D15 (lasers, quantum optics),
                       PHYS-D18/D19 (atomic/molecular spectra), PHYS-D21
                       (QFT, S-matrix), PHYS-D22 (nuclear reactions),
                       PHYS-D24 (qubits, quantum computing), PHYS-D25
                       (interpretation), PHYS-D26/D42 (many-body,
                       computation), PHYS-D44 (NMR, clocks, metrology),
                       PHYS-D49 (quantum chaos)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; Part 7 numbering now matches
                       TOC content (all §7.x covered); file numbering
                       still diverges from TOC installment plan
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-12.md — Part 8 §8.1:
                       blackbody spectrum measurements (Planck, Wien,
                       Rayleigh–Jeans), photoelectric effect (Millikan
                       1916, h determination), Compton scattering 1923;
                       then §8.2 atomic spectra (Balmer/Lyman/Paschen,
                       Franck–Hertz 1914, Rydberg formula verification)
                       if scope permits.
```
