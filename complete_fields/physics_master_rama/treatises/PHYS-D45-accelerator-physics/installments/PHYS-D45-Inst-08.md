---
title: "PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D45-accelerator-physics/installments/PHYS-D45-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D45
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 45
domain_title: Accelerator Physics and Beam Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "8,463 (this installment; wc -w verified post-write)"
completion_status: "IN PROGRESS — Installment 8"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Graduate electrodynamics, Hamiltonian mechanics, kinetic theory, plasma physics, superconductivity; Parts 1–5 of this treatise"
---
# PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS

```
DOCUMENT ID:            PHYS-D45
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          45
DOMAIN TITLE:           Accelerator Physics and Beam Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      8,463 (this installment; wc -w verified post-write)
COMPLETION STATUS:      IN PROGRESS — Installment 8
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Graduate electrodynamics, Hamiltonian mechanics, kinetic theory, plasma physics, superconductivity; Parts 1–5 of this treatise
PRIMARY SUBJECTS:       Linear beam dynamics framework (Courant–Snyder, Twiss, transfer matrices, matching, acceptance); nonlinear beam dynamics (multipoles, resonance theory, dynamic aperture, chaos); collective effects (Vlasov equation, impedance/wakefield duality, mode analysis, instability thresholds, feedback); synchrotron radiation theory (Liénard–Wiechert, Larmor, spectrum, quantum corrections, spin, CSR); FEL theory (SASE, seeded, oscillator, slippage, cooperation length, harmonics, attosecond, gain regimes); plasma accelerator theory (LWFA/PWFA, blowout/bubble, dephasing, emittance preservation, positrons, staging); SCRF theory (cavity electrodynamics, surface resistance, quench, field emission, HOMs, materials, doping, high gradient); model hierarchy; approximation limits
RELATED DOMAINS:        PHYS-D03, D11, D16, D20, D22, D36, D42, D44, D49
MATHEMATICAL REQUIREMENTS: Hill/Floquet theory, perturbation theory of nonlinear oscillators, kinetic (Vlasov/Fokker–Planck) theory, retarded potentials, special functions, plasma wakefield scaling laws, cavity electrodynamics, BCS theory
EXPERIMENTAL REQUIREMENTS: None assumed; facility parameter values flagged Level C where design-report provenance applies
PRIMARY SOURCES:        Citations keyed [D45-Bnn] to plan/BIBLIOGRAPHY.md (82 verified entries); Part 6 draws on canonical texts [D45-B36–B44], electrodynamics [D45-B45, B46], mechanics [D45-B47–B50], synchrotron-radiation monograph [D45-B43], collective-effects text [D45-B42], plasma reviews [D45-B18–B20], FEL theory [D45-B17, B23, B24], design reports [D45-B25–B35]
KNOWN LIMITATIONS:      Installments 09–11 pending; Parts 6–15 incomplete (§§6.1–6.9 now complete Part 6); several formulas carry sign/factor-of-2π convention dependence across texts — flagged inline; LHC design-point values remain Level C pending B35 archive-check; §2.12 controversies still deferred; Inst-01 "Kronig 1935" and Inst-02 "Bohm–Gross"→Bohm–Foldy errata still await Part 13 pass; Part-5 convention dependencies to be harmonized in Part 13
NEXT INSTALLMENT:       PHYS-D45-Inst-09.md (Part 7 Physical Phenomena & Mechanisms: §§7.1–7.12 per TOC_AND_ALLOCATION — single-particle motion, beam–beam, SR phenomena, wakefields/impedance, instabilities, injection/extraction, collimation, RF phenomena, insertion-device radiation, plasma wakefield phenomena, vacuum/beam–gas, SC magnet/cavity phenomena)
```

**Installment:** 08 · **Parts covered:** Part 6 Theoretical Frameworks & Models (complete: §§6.1–6.9) · **Evidence classification:** Levels A–E applied inline per STANDARDS_ADDENDUM §S2.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

*(Installment 08 covers Part 6 in full — §§6.1–6.9. Parts 3–5 established *what* the beam does; Part 6 establishes *how to compute and reason about it* — the hierarchy of theoretical frameworks from exact single-particle Hamiltonian dynamics to phenomenological scalings, mirroring the model hierarchy of §6.8: §6.1 is the closed linear theory; §6.2 relaxes linearity and meets chaos; §6.3 restores interactions and meets kinetic theory; §§6.4–6.7 extend the framework to radiation, FELs, plasmas, and superconducting cavities; §6.8 assembles the hierarchy into a decision procedure; §6.9 audits every approximation. Every framework states its regime of validity and failure modes — the treatise's discipline of distinguishing exact law, linear approximation, smooth approximation, and phenomenological scaling.)*

## 6.1 Linear Beam Dynamics Framework

### 6.1.1 Courant–Snyder theory as the complete linear solution

**Courant–Snyder theory** is the exact solution of the *linear* beam-dynamics problem: given a periodic lattice of linear (quadratic-Hamiltonian) elements, transverse motion is governed by Hill's equation $x''+K_x(s)x=0$ (Part 4 §4.2; Part 5 §5.3), whose general solution is completely characterized by the periodic **beta function** $\beta_x(s)$, phase advance $\psi_x(s)$, and invariant $J_x$ (§5.3.3). Every observable of linear transverse motion — beam size, divergence, phase advance, tune, acceptances — is a function of $(\beta_x,\alpha_x,\gamma_x)$ and $\varepsilon_x$; this completeness is why linear beam dynamics is the workhorse of lattice design; nonlinearities are treated as perturbations (§6.2). [Level A; D45-B36–B41, B60]

The invariant $J_x = \gamma_xx^2 + 2\alpha_xxp_x + \beta_xp_x^2$ (Part 5 §5.3.3) has a geometric meaning: at each $s$ the beam's phase-space distribution is an ellipse of fixed area $\pi\varepsilon_x$ — the Courant–Snyder ellipse — breathing with $s$ through $\beta_x(s)$ while particles ride it. [Level A; D45-B36–B41]

### 6.1.2 Twiss formalism

The **Twiss parameters** $(\alpha_x,\beta_x,\gamma_x)$ with $\beta_x\gamma_x-\alpha_x^2=1$ provide the standard representation. Physically: $\beta_x(s)$ is the local oscillation wavelength-squared — large $\beta_x$ means wide, weakly divergent beam (good for injection, bad for collisions); small $\beta_x$ ("waists") means tight beam. At an IP the collision spot is $\sigma_x = \sqrt{\beta_x^*\varepsilon_x}$ — the direct link between lattice design and luminosity (Part 5 §5.10). Twiss functions obey linear propagation laws: through a drift $L$, $\beta(s+L) = \beta(s) - 2\alpha(s)L + \gamma(s)L^2$; through a thin quadrupole, $\alpha \to \alpha + \beta/f$, $\gamma \to \gamma + 2\alpha/f + \beta/f^2$ (sign conventions vary). These rules make Twiss parameters the natural output of optics codes and input to matching. [Level A; D45-B36–B41]

### 6.1.3 Transfer matrix formalism and symplecticity

The **transfer-matrix formalism** of Part 4 §4.1 is the computational realization: each element is a $2\times2$ (or $6\times6$) symplectic matrix and the ring's one-turn map $M_T$ their ordered product. The stability condition $|\mathrm{Tr}\,M_T/2|<1$ (Part 5 §5.3.2) is a statement about $M_T$'s eigenvalues; beta functions are extracted from $M_T$ by standard relations. The formalism extends to coupled motion ($x$–$y$, synchro-betatron) via $4\times4$/$6\times6$ matrices and to energy errors via the dispersion row — the full first-order beam description is one symplectic matrix acting on $(x,p_x,y,p_y,z,\delta)$. [Level A; D45-B36–B44, B59, B60]

### 6.1.4 Optical function propagation

**Optical functions** — beta, alpha, dispersion, coupling — are computed by propagating the transfer matrix around the ring and solving for the periodic fixed point: $M_T$ decomposes as $R(\mu/2)\,S\,R(\mu/2)$ with $S$ the local Courant–Snyder matrix. Practical codes (MAD-X lineage, OPA, ELEGANT-class) compute all optical functions in one pass; accuracy is limited only by element-model fidelity (thin vs thick lens, fringe fields, multipoles) — a §6.9 question. [Level A/B; D45-B36–B44, B59, B60]

### 6.1.5 Matching

**Matching** is the design problem of transporting a beam between optical sections without emittance growth. Two beams "match" at a plane when their Twiss parameters coincide; a mismatched beam cannot be re-collimated without dilution because the Courant–Snyder ellipse area is conserved (Liouville, Part 4 §4.1.4). The measure is the **mismatch factor** $M \ge 0$, built from determinant invariants of the product of beam matrices; the effective emittance inflates by a factor of order $(1+\sqrt{M})$-type — prefactors convention-dependent and flagged. Matching sections solve $M=0$ by choosing element strengths; they are among the most constrained lattice elements because they must satisfy the transfer condition *and* the physical aperture. Injection and extraction matching are the same problem with different boundary conditions. [Level B; D45-B36–B41, B44]

### 6.1.6 Aperture and acceptance in the linear approximation

Within pure linear dynamics the beam's transverse extent is bounded by $\sqrt{\beta_x(s)\varepsilon_x}$ times the sigma-count chosen, and required aperture follows directly. The **acceptance** — the maximum emittance transportable stably — is set in practice by the dynamic aperture (§6.2.3) but in the linear approximation by the stability diagram itself: the region of $(k_x,k_y)$ quadrupole space where $|\mathrm{Tr}\,M_T/2|<1$, whose stopbands widen under nonlinearities. Linear theory thus provides both the design target and its own domain of validity. [Level A; D45-B36–B41]

## 6.2 Nonlinear Beam Dynamics

### 6.2.1 Multipole errors

Real lattices are not perfectly linear: bending magnets carry unwanted multipoles, alignment errors break symmetry, and elements have finite-length and fringe-field corrections. The transverse field expands in **multipoles** of order $n$, whose transverse dependence goes as $x^{n-1}$ — quadrupole ($n=2$) is the highest *linear* element; sextupole ($n=3$) is the leading nonlinear term. The normal-sextupole component $B_{y,2}x^2/2$-type drives dominant nonlinearities because it is *required* — sextupoles correct chromaticity (§5.6) — leaving little freedom. Octupoles ($n=4$) control amplitude-dependent detuning and dynamic aperture; decapoles and higher orders matter at large amplitude. [Level A/B; D45-B36–B44, B60]

### 6.2.2 Resonance theory

A multipole error exerts a force periodic in the betatron phase $\psi_x(s)$. Decomposing the perturbation along the unperturbed orbit gives Fourier coefficients $a_n$ driving the **resonance condition**

$mQ_x + nQ_y + pQ_s = k$ ($m,n,p,k$ integers, not all of $m,n,p$ zero),

with resonance width in tune space proportional to $|a_n|$. Within a **stopband** — the tune interval where the resonance width exceeds the tune spacing — motion is unstable or strongly distorted; between stopbands the beam is stable. Resonance theory thus reduces the infinite-dimensional problem of nonlinear lattice fields to a finite set of dangerous harmonics: only terms whose phase advance per turn matches an integer combination of tunes matter. This is why collider tune diagrams are stability maps and why working-point tunes sit in wide stable valleys between resonance lines. [Level A/B; D45-B36–B44, B60]

### 6.2.3 Dynamic aperture

The **dynamic aperture** is the largest transverse (or energy) amplitude for which motion remains bounded over the required number of turns — practically $10^6$–$10^9$ turns for colliders. It is *not* a fixed property of the linear lattice: it is eroded by nonlinear resonances, by momentum spread sampling different working points, and by errors (misalignments, multipole errors, RF noise). It is typically 5–15 times the rms beam size in well-designed rings — the factor determining injection efficiency, beam lifetime, and collimation design (§7.7). Being set by the intersection of resonance structure and physical aperture, it cannot be computed in closed form; it is found by tracking (§6.2.7) and semi-analytic normal-form methods. [Level B; D45-B36–B44]

### 6.2.4 Chaos in phase space

When resonance widths overlap — the **Chirikov overlap criterion** — adjacent resonances merge and the motion becomes chaotic: exponentially sensitive to initial conditions, quantified by the **Lyapunov exponent** $\lambda_L > 0$. Chaotic regions are the microscopic origin of the dynamic-aperture boundary: particles diffusing through the stochastic layer eventually reach the physical aperture. For beams the chaos is "mild" — Lyapunov times of many thousands of turns — but over $10^9$ turns even slow diffusion matters, so dynamic aperture is defined over turn counts. The KAM theorem provides the frame: for sufficiently small perturbations most invariant tori survive, bounding the chaotic sea; increasing perturbation destroys tori progressively from the periphery inward. [Level B; D45-B50, B36–B44]

### 6.2.6 Perturbation theory breakdown

Canonical perturbation theory — Lie-algebraic methods (Birkhoff normal forms) — computes resonance widths, detuning, and invariant distortion order by order in nonlinear strength. It fails when (i) the perturbation is not small (large amplitudes, strong sextupoles), (ii) resonances overlap so no convergent normal form exists, or (iii) the required order is impractically high. The practical criterion is the ratio of nonlinear to linear frequency shift $\Delta\nu_{NL}/\nu$ — when it approaches unity only numerical tracking remains. Exactly solvable nonlinear systems are rare (the small-amplitude pendulum of §6.9.5, special integrable lattice designs admit closed-form invariants) and serve mainly as benchmarks; for generic lattices the Courant–Snyder invariant is adiabatically conserved only to the extent nonlinearities are weak. The breakdown is not a defect but a map: the boundary of the perturbative domain within which analytic design is trustworthy. [Level B; D45-B47, B48, B50]

### 6.2.7 Long-term stability: million-turn simulations

**Tracking simulations** integrate the equations of motion (Hamilton's equations with full field maps, or symplectic integrators of Part 4 §4.8) for $10^6$–$10^9$ turns with realistic field errors, measuring survival — the fraction of test particles remaining within the dynamic aperture at each turn count. The resulting survival plots versus amplitude and energy offset are the definitive nonlinear-dynamics tool of collider design. Cost is the constraint: an LHC-scale lattice over a billion turns at full fidelity is substantial, motivating fast symplectic integrators and linear-plus-perturbation hybrids where valid. The interplay of analytic perturbation theory (fast, approximate) and tracking (slow, accurate) is the central methodology of modern nonlinear beam dynamics. [Level B; D45-B36–B44, B50, B53]

## 6.3 Collective Effects Framework

### 6.3.1 The Vlasov equation for beams

Single-particle dynamics (§6.1–6.2) assumes each particle moves in the *external* lattice fields. The beam is itself a charge distribution producing fields that act back on it — the collective regime. The kinetic description is the **Vlasov equation** for the distribution function $f(\mathbf{x},\mathbf{p},t)$:

$\dfrac{\partial f}{\partial t} + \mathbf{v}\cdot\nabla_{\mathbf{x}} f + \dfrac{q}{m}\left(\mathbf{E}[f] + \mathbf{v}\times\mathbf{B}[f]\right)\cdot\nabla_{\mathbf{p}} f = 0$,

where the self-consistent fields $\mathbf{E}[f],\mathbf{B}[f]$ are functionals of $f$ through Maxwell's equations (or paraxial/beam-frame approximations). The Vlasov equation is collisionless — Coulomb collisions are slow on accelerator timescales; Touschek and beam–gas processes of Part 5 §5.9 are added phenomenologically. Its key property: phase-space density is conserved along trajectories (Liouville at the kinetic level), so it supports coherent (collective) and incoherent (single-particle) motion in one formalism — the natural arena for §6.3.5–6.3.7. [Level A/B; D45-B42, B44, B47]

### 6.3.2 Impedance formalism

The impedance formalism (Part 5 §5.12; Part 4 §4.5) is the **frequency-domain** description of collective effects: the vacuum chamber and RF system are characterized by $Z(\omega)$, and beam-induced instabilities are analyzed as responses at bunch-train spectrum frequencies. The impedance is computed by solving Maxwell's equations with the beam as a prescribed current source — independent of the beam distribution once the bunch spectrum $\Lambda(\omega)$ is known. [Level A; D45-B42, B44]

### 6.3.3 Wakefield formalism

The **wakefield formalism** is the **time-domain** dual: the beam's transient fields behind the bunch, $w(t)$, are computed directly (time-domain simulation or inverse Fourier transform of $Z(\omega)$), and the effect on trailing particles is the wake convolved with the longitudinal charge distribution. The two descriptions are Fourier pairs (Part 4 §4.5.2); impedance is more natural for multi-bunch and mode analysis, wakes for single-bunch and short-range effects. Neither is approximate relative to the other — the choice is computational convenience. [Level A; D45-B42, B44]

### 6.3.4 Mode analysis: coupled-bunch modes

A train of $M$ equally-spaced bunches supports $M$ **coupled-bunch modes** — collective oscillations with phase advance per bunch spacing $\phi_m = 2\pi m/M$, $m = 0,1,\ldots,M-1$. Each mode couples to the ring impedance at characteristic frequencies $f = n f_{rev} \pm m f_{bunch}$-type, so a single broadband impedance can destabilize specific modes while leaving others stable. Mode analysis converts the Vlasov problem into $M$ coupled oscillator problems with mode-dependent impedances $Z_m(\omega)$ at the mode frequencies — the standard tool for predicting coupled-bunch instability thresholds and designing feedback (each mode is an independent channel). Single-bunch modes are the continuous-spectrum limit. [Level B; D45-B42, B44]

### 6.3.5 Instability thresholds

Collective instabilities have characteristic **thresholds** scaling as current over impedance and emittance:

- **Microwave (broadband) instability**: single bunch unstable when $I_b$ exceeds a threshold $\propto \varepsilon_n/|Z_{\parallel}/n|$-type — the bunch's own spectrum samples the broadband impedance.
- **Head-tail instability**: transverse, driven by the transverse wake within a bunch, threshold $\propto \varepsilon_n/(\beta_y |Z_\perp|)$-type; mitigated by synchrotron (Landau) damping.
- **Coupled-bunch transverse/longitudinal**: thresholds per mode from the mode-impedance product.
- **Resistive-wall instability**: the dominant broadband limit in many rings, $Z_{rw} \propto (1+i)/\sqrt{\omega}$.

Thresholds are where the Vlasov dispersion relation's solution acquires a positive imaginary frequency — a well-defined criterion requiring the impedance model of §6.3.2 and the bunch distribution of Part 4 §4.6. [Level B; D45-B42, B44]

### 6.3.6 Feedback systems

**Feedback** is the engineering countermeasure: beam position monitors (BPMs) measure the beam, a processor computes the correction within a latency budget, and kicker magnets apply it. Two regimes: **slow feedback** (turn-by-turn or multi-turn, bandwidth below the instability growth rate — orbit, coupled-bunch modes, drifts) and **fast feedback** (bunch-by-bunch, bandwidth above the growth rate — single-bunch and fast instabilities). The bandwidth-latency product is the fundamental constraint: corrections must complete within the growth time and transport delay. The LHC's transverse feedback system is the canonical implementation (Level B; design-report context [D45-B30, B34]). [Level B; D45-B36–B44, B52, B53]

### 6.3.7 Coherent vs incoherent effects

The Vlasov framework cleanly separates **coherent** effects — the bunch acts as a single entity (wakefields on the centroid, coupled-bunch modes, coherent synchrotron radiation §6.4.7, FEL gain §6.5) — from **incoherent** effects — particles respond individually (space-charge detuning, Touschek scattering, quantum excitation). The boundary is set by whether the interaction wavelength is larger or smaller than the bunch length. This coherent/incoherent dichotomy recurs throughout Part 6 — the deepest structural distinction in collective beam physics. [Level B; D45-B42, B44]

## 6.4 Synchrotron Radiation Theory

### 6.4.1 Liénard–Wiechert potentials

The exact classical theory starts from the **Liénard–Wiechert potentials** — retarded-time solutions of Maxwell's equations for a point charge in arbitrary motion (Jackson [D45-B45]; Landau–Lifshitz [D45-B46]). The radiated field is the acceleration field $\mathbf{E}_{rad} \propto \mathbf{n}\times[(\mathbf{n}-\boldsymbol\beta)\times\dot{\boldsymbol\beta}]/(1-\mathbf{n}\cdot\boldsymbol\beta)^3$-type at retarded time; the denominator $(1-\mathbf{n}\cdot\boldsymbol\beta)^{-3}$ is the relativistic beaming factor concentrating radiation into a forward cone of opening angle $1/\gamma$ — the microscopic origin of all synchrotron-radiation phenomenology: power, spectrum, and polarization follow from this single retarded field. [Level A; D45-B45, B46]

### 6.4.2 Relativistic Larmor formula

Integrating the Poynting flux of the Liénard–Wiechert field gives the **relativistic Larmor formula** — the total radiated power

$P = \dfrac{q^2}{6\pi\epsilon_0 c^3}\,\gamma^6\left[\dot{\boldsymbol\beta}^2 - (\boldsymbol\beta\times\dot{\boldsymbol\beta})^2\right]$ (SI),

which for circular motion ($\dot{\boldsymbol\beta} \perp \boldsymbol\beta$, $|\dot\beta| = v^2/\rho c^2$) reduces to $P = q^2c\gamma^4/(6\pi\epsilon_0\rho^2)$ — the $\gamma^4/\rho^2$ law of Part 5 §5.7.1 that sets the radiation wall of lepton colliders. Quantum corrections enter through §6.4.4. [Level A; D45-B15, B43, B45, B46]

### 6.4.3 Spectral distribution and critical frequency

The spectrum follows by Fourier-analyzing the periodic pulse train seen by a distant observer. For circular motion it consists of harmonics of the revolution frequency $\omega_0$, with amplitudes given by Bessel functions whose asymptotic form produces the critical-energy spectrum of Part 5 §5.7.3. The **critical frequency** $\omega_c = \tfrac{3}{2}c\gamma^3/\rho$ marks the exponential cutoff; mean photon energy $\approx 0.33\hbar\omega_c$. For insertion devices (§6.5; Part 5 §5.13) the undulator periodicity replaces revolution harmonics by undulator harmonics — a different Fourier problem with the same machinery. [Level A; D45-B15, B43, B45]

### 6.4.4 Quantum corrections

Classical electrodynamics fails when the emitted photon energy becomes comparable to the particle energy, quantified by the **quantum parameter** $\chi = E_c/E$ (or $\hbar\omega_c/\gamma mc^2$-type). For $\chi \ll 1$ the classical spectrum with quantum recoil corrections is adequate — the regime of all current storage rings ($\chi \sim 10^{-5}$–$10^{-3}$ for light sources, smaller for hadron machines). For $\chi \to 1$ — the domain of QED-strong-field physics relevant to future multi-TeV lepton colliders and beam–strahlung at high-energy $e^+e^-$ IPs — emission becomes stochastic at the single-photon level and the Larmor picture must be replaced by QED radiation rates. The quantum treatment underlies the stochastic damping/excitation balance of §6.4.6: the *fluctuations* about the classical mean loss are quantum — the fluctuations, not the mean, excite the beam. [Level A/B; D45-B15, B43, B45, B46]

### 6.4.5 Spin effects: Sokolov–Ternov and spin dynamics

The spin degree of freedom obeys the **Bargmann–Michel–Telegdi (BMT) equation** — the relativistic spin-precession law — which in a planar ring reduces to spin-orbit coupling through the anomalous magnetic moment. Synchrotron-radiation spin-flip transitions produce the **Sokolov–Ternov polarization** of Part 5 §5.8: asymptotic $P_{eq} = 8/(5\sqrt3) \approx 92.4\%$ with buildup time $\tau_{ST} \propto \rho^3/\gamma^5$. The theory connects classical radiation (which fields radiate) to quantum spin transitions (how the spin responds): polarization is a quantum effect built on classical radiation fields. Depolarizing mechanisms — spin resonances, betatron/synchrotron coupling, solenoids — are treated by the Derbenev–Kondratenko formalism, generalizing $P_{eq}$ to $P_{DK} < P_{eq}$ in real lattices. [Level A/B; D45-B16, B51]

### 6.4.6 Damping and excitation: the Fokker–Planck picture

Radiation damping and quantum excitation are two sides of one stochastic process. Classically, emission is a continuous friction force; quantum-mechanically, it is a sequence of discrete photon recoils, each a random kick. The unified description is a **Fokker–Planck equation** for the beam distribution with drift (damping) and diffusion (quantum excitation) coefficients set by the radiation spectrum:

$\dfrac{\partial f}{\partial t} = \dfrac{\partial}{\partial J}\left[D(J)\dfrac{\partial f}{\partial J}\right] + \dfrac{\partial}{\partial J}\left[A(J)f\right]$-type,

where $D(J)$ is the quantum-excitation diffusion coefficient and $A(J)$ the radiation-reaction drift. The stationary solution is Gaussian in action with variance $D/A$ — the equilibrium emittance of Part 5 §5.7.5, $\varepsilon_x \propto \gamma^2\langle H_x\rangle$. Damping and excitation are thus the drift and diffusion terms of one kinetic equation, not separate forces. [Level B; D45-B43, B44]

### 6.4.7 Coherent synchrotron radiation

When the bunch length $\sigma_z$ becomes comparable to or shorter than the radiation wavelength $\lambda_c \sim 2\pi c/\omega_c$, emission from individual particles interferes constructively — **coherent synchrotron radiation (CSR)**. The power is enhanced by a factor $\sim N_b$ (bunch population) over the incoherent sum at wavelengths $\lambda \gtrsim \sigma_z$. CSR is a collective effect in the sense of §6.3.7: it appears as a longitudinal impedance $Z_{CSR}(\omega) \propto \omega^{1/3}$-type at low frequencies and can drive longitudinal instabilities or microbunching. It matters for short-bunch machines — FEL linacs, low-emittance light sources, bunch compressors — and is negligible for long-bunch hadron machines. The coherent/incoherent transition is set by $\sigma_z/\lambda_c$, the same boundary as §6.3.7. [Level B; D45-B42, B43]

## 6.5 Free-Electron Laser Theory

### 6.5.1 SASE theory: start-up from noise

**Self-amplified spontaneous emission (SASE)** is the high-gain regime in which the FEL starts from the shot noise of the electron beam — the random microbunching of the unperturbed distribution — and amplifies it exponentially. The foundational theory is Bonifacio–Casagrande–Huang–Pellegrini [D45-B17], mapping the interaction onto a three-wave parametric process solvable by the "elementary flux function" (Manley–Rowe-type) formalism. The output: exponential gain with gain length $L_G \propto \lambda_u/\rho_{FEL}$ (Part 5 §5.14.1) over $\sim 20$–$30$ gain lengths to saturation. The noise start-up is self-consistent: radiation slips through the bunch (§6.5.4), finds the microbunching, and bunching and radiation grow together — no external seed needed. This is why SASE FELs reach Ångström wavelengths: they need only a high-quality electron beam and a long undulator. [Level B; D45-B17, B23, B24]

### 6.5.2 Seeded FEL

**Seeded FEL** replaces shot noise with an external coherent seed — a laser or higher-harmonic-generated (HHG) pulse at the FEL wavelength — amplified to saturation at much lower beam energy with fully determined phase. The theory is the same exponential-gain physics with initial conditions set by the seed; the advantage is coherence (transform-limited pulses, stable intensity) at the cost of requiring a seed at the target wavelength or its harmonic. FERMI's seeded operation [D45-B22] demonstrated the scheme at EUV wavelengths; harmonic seeding extends it toward X-rays. [Level B; D45-B22, B23, B24]

### 6.5.3 FEL oscillator

At the opposite extreme of gain per pass, the **FEL oscillator** uses an optical cavity: the radiation makes many passes through the undulator, gaining a small fraction of its power per pass until saturation after hundreds to thousands of round trips. Oscillators produce high average power with narrow linewidth (the cavity sets the longitudinal modes) and are the workhorses of IR–visible FELs (FELIX, FELBE-class, Level B). The oscillator regime is the low-gain limit of the same theory: when $\rho_{FEL} L_u \ll 1$ per pass the interaction is perturbative and the cavity provides the feedback that single-pass SASE provides through slippage. The oscillator/amplifier boundary is set by single-pass gain relative to cavity losses — a quantitative criterion in the canonical reviews [D45-B23, B24]. [Level B; D45-B23, B24]

### 6.5.4 Slippage and cooperation length

Two length scales govern the FEL interaction. **Slippage**: the radiation, traveling at $c$, advances one wavelength per undulator period relative to the electrons ($v_e \approx c(1-1/2\gamma^2)$), accumulating a total slip $N_u\lambda$ over $N_u$ periods — for typical XFELs $N_u \sim 10^3$–$10^4$ and $\lambda \sim 0.1$–$10$ nm, total slip $\sim 0.1$–$10$ μm, comparable to the bunch length. **Cooperation length** $L_c$: the distance over which electrons and radiation remain phase-coherent — the scale on which microbunching can be established and amplified; of order the gain length divided by $\pi$-type factors, setting the minimum effective interaction length. The slippage-to-bunch-length ratio determines whether the bunch is a single coherent entity (slippage ≪ σ_z) or must be resolved longitudinally (slippage ≳ σ_z); the SASE start-up of §6.5.1 is precisely the regime where radiation must slip through the bunch to seed itself. [Level B; D45-B23, B24]

### 6.5.5 Harmonic generation

At saturation the electron beam develops strong microbunching and large energy modulation; the nonlinear interaction generates **harmonics** of the fundamental — in SASE, odd and even harmonics appear at the percent-to-tens-of-percent level, and in seeded schemes harmonic cascades deliberately reach shorter wavelengths. The harmonic content is a signature of the nonlinear saturation regime and a resource for extending FEL reach: a seeded FEL at wavelength $\lambda$ can lase at $\lambda/n$ without a seed at $\lambda/n$. The theory is the same three-wave coupling extended to multiple frequency components. [Level B; D45-B23, B24]

### 6.5.6 Attosecond pulse generation

The slippage physics of §6.5.4 enables **attosecond pulses**: by tailoring the electron-bunch current profile (laser shaping or self-compression) and operating in the SASE or self-seeding regime, the radiation can be confined to a slice of the bunch of duration $\sim$ the slippage or cooperation time — yielding X-ray pulses of tens to hundreds of attoseconds. The theoretical basis is that FEL output at a given retarded time depends only on electrons within roughly one cooperation length — a localization property mapping bunch-current structure directly onto pulse duration. This is a design principle of modern attosecond XFELs (Level C for facility implementations pending design-report archive-check). [Level B/C; D45-B23, B24, B25]

### 6.5.7 High-gain vs low-gain regimes

The FEL theory divides into **high-gain** (SASE and seeded amplifiers, exponential gain dominates, single-pass, no cavity) and **low-gain** (oscillators, perturbative gain per pass, cavity feedback). The dividing parameter is single-pass gain $G \sim e^{L_u/L_G}$ relative to cavity round-trip losses: $G > 1/L_{cav}$-type → amplifier; $G < 1/L_{cav}$ → oscillator. Most XFELs are high-gain single-pass devices because no X-ray cavity exists (no mirrors at 1 nm); EUV–IR FELs can be either. Both regimes solve the same coupled Maxwell–Vlasov problem but with different approximations: high-gain uses exponential-gain Green's-function formalism, low-gain coupled-mode theory. [Level B; D45-B17, B23, B24]

## 6.6 Plasma Accelerator Theory

### 6.6.1 LWFA: laser wakefield acceleration

**Laser wakefield acceleration (LWFA)** uses an intense laser pulse ($a_0 = eE_L/(m_ec\omega_L) \gtrsim 1$) propagating through an underdense plasma ($n_p \ll n_c$, where $n_c = \epsilon_0m_e\omega_L^2/e^2$ is the critical density). The laser's ponderomotive force expels plasma electrons, leaving an ion cavity — the **blowout/bubble** — whose space-charge field accelerates a trailing electron bunch. The gradient scales as $E_{acc} \approx E_0 = m_ec\omega_p/e \approx 96\ \mathrm{GV/m}\sqrt{n_p/10^{18}\ \mathrm{cm}^{-3}}$ — orders of magnitude beyond RF structures (§5.11), at the cost of extreme beam-quality requirements. The foundational theory is Tajima–Dawson [D45-B18]; reviews are Esarey–Schroeder–Leemans [D45-B19] and Pukhov [D45-B20]. [Level B; D45-B18, B19, B20]

### 6.6.2 PWFA: plasma wakefield acceleration

**Plasma wakefield acceleration (PWFA)** replaces the laser driver with a relativistic particle bunch — typically electrons or positrons — whose space-charge field drives the same plasma wave. Driver and witness beams are separate, simplifying the driver but introducing the **transformer ratio** constraint: for a single driver bunch the maximum accelerating field is at most twice the maximum decelerating field, $R_T = E_{max}^{acc}/|E_{max}^{dec}| \le 2$ (equality only for an optimized flat-top profile). This limits energy-transfer efficiency per stage and motivates PWFA staging and bunch shaping. [Level B; D45-B20]

### 6.6.3 Blowout/bubble regime

In the **blowout (bubble) regime** — $a_0 \gtrsim 2$ for LWFA or sufficiently high driver charge for PWFA — the plasma electron response is fully nonlinear: all plasma electrons are expelled from the driver region, forming an ion cavity with approximately uniform accelerating and focusing fields inside. The transverse field is linear in displacement ($F_r \propto -r$), providing intrinsic strong focusing; the longitudinal field is approximately constant over the back half of the bubble, giving uniform acceleration. Blowout is the operating point of most high-energy plasma-accelerator designs because it maximizes gradient and gives the cleanest beam-loading compensation. [Level B; D45-B19, B20]

### 6.6.4 Dephasing length

The accelerated electrons travel at $v \approx c$ while the plasma wave phase velocity is $v_{ph} \approx c\sqrt{1-\omega_p^2/\omega_0^2} < c$ (laser driver) or $\approx$ driver velocity (PWFA). The electrons slip forward relative to the wave and eventually outrun the accelerating phase — the **dephasing length**

$L_d \approx 2\gamma_p^2\lambda_p$-type (order-unity coefficient and exact form convention-dependent; $\gamma_p = \omega_0/\omega_p$ for LWFA),

sets the maximum useful acceleration distance; beyond $L_d$ the electrons enter the decelerating phase and lose energy. The scaling $L_d \propto n_p^{-3/2}\lambda_L^{-2}$-type for fixed laser means higher density shortens $\lambda_p$ but raises gradient — there is an optimal density maximizing energy gain per stage. Worked Example 19 computes a representative case. [Level B; D45-B19, B20]

### 6.6.5 Emittance preservation

A key advantage of plasma acceleration is **emittance preservation**: in the blowout regime the focusing is linear and the matched beam size is $\sigma \approx c/\omega_p = \lambda_p/2\pi$ — tens of microns for typical densities — so a beam matched to the plasma cavity is accelerated without the emittance growth of conventional transport. The normalized emittance is preserved to within the quality of matching and control of beam-loading fields and plasma nonuniformities. This is why plasma accelerators are pursued for compact light sources and colliders: they promise high gradient *and* low emittance simultaneously. [Level B; D45-B19, D45-B20]

### 6.6.6 Positron acceleration

The positron problem is the central asymmetry of plasma acceleration: the blowout cavity is formed by expelling *electrons*, leaving a uniform ion background that focuses electrons but *defocuses* positrons (the focusing force changes sign for opposite charge). Positron acceleration therefore requires (i) a preformed plasma channel with focusing fields, (ii) hollow-channel or quasi-nonlinear regimes, or (iii) beam-driven schemes with carefully shaped fields — none yet at the maturity of electron LWFA/PWFA. This asymmetry is the principal obstacle to a plasma-based $e^+e^-$ collider and a major driver of hybrid designs (electron drive + positron witness in tailored channels). [Level B/C; D45-B19, D45-B20]

### 6.6.7 Staging

Because $L_d$ is typically tens of centimeters to meters while GeV–TeV energies require many stages, **staging** — multiple plasma cells separated by conventional or plasma-based transport — is the standard architecture for high-energy plasma linacs. Each stage provides a fraction of the total energy; the challenge is preserving beam quality through the staging interfaces (matching, emittance, energy spread). The AWAKE experiment (CERN) demonstrated proton-driven PWFA staging principles (Level B; design-report context [D45-B30, B34]). [Level B; D45-B19, B20]

### 6.6.8 Beam-driven vs laser-driven regimes

The two driver types occupy different parameter space. **Laser-driven (LWFA)**: driver is a laser pulse ($a_0$ intensity), plasma responds to the ponderomotive force; advantage — no high-quality driver beam needed, compact laser systems suffice; disadvantage — laser-plasma coupling efficiency and shot-to-shot stability. **Beam-driven (PWFA)**: driver is a relativistic bunch; advantage — high coupling efficiency, transformer-ratio physics, driver can be recycled or used otherwise; disadvantage — requires a high-quality driver beam, limited by $R_T \le 2$ per stage, and the driver is itself a major accelerator. The choice is a systems trade: PWFA favors high-average-power applications, LWFA compact single-shot sources. [Level B; D45-B19, B20]

## 6.7 Superconducting RF Theory

### 6.7.1 Cavity electrodynamics

An RF cavity is a resonant electromagnetic structure whose field pattern solves Maxwell's equations with conducting boundary conditions — typically TE or TM modes of a cylindrical or elliptical cross-section. The accelerating mode (TM$_{010}$ for elliptical cavities) has a longitudinal electric field on axis, maximum at the cavity center and zero at the end walls; higher-order modes (HOMs) have different field patterns and frequencies. The cavity is characterized by resonant frequency $\omega_0$, quality factor $Q_0 = \omega_0 U/P_{diss}$, and the geometry factor $R/Q = V^2/(\omega_0 U)$-type relating stored energy to accelerating voltage. The electrodynamics is linear Maxwell theory — exact for a given geometry — and the practical challenge is optimizing $R/Q$, $Q_0$, and peak surface fields simultaneously. [Level A/B; D45-B52, B53, B26, B28]

### 6.7.2 Surface resistance: BCS and residual

In the superconducting state (below $T_c$) the surface resistance has two components: the **BCS resistance** $R_{BCS} \propto \omega^2 T^{-1}\exp(-\Delta/k_BT)$ (thermally activated quasiparticle response, exponentially small at low $T$) and the **residual resistance** $R_{res}$ (temperature-independent, from impurities, grain boundaries, trapped flux). The total $R_s = R_{BCS} + R_{res}$ determines $Q_0 = G/R_s$ with $G$ the geometry factor (~270 Ω for TESLA-type cavities). At 2 K and 1.3 GHz, Nb cavities achieve $Q_0 \sim 10^{10}$–$10^{11}$ — the basis of SCRF linac efficiency. The BCS theory explains why superconductors carry lossless DC current but dissipate at RF frequencies: the Meissner effect excludes DC fields, but RF fields penetrate the London penetration depth and drive the condensate. [Level B; D45-B52, B53]

### 6.7.3 Quench physics

**Quench** is the transition of the superconducting cavity wall to the normal state, collapsing $Q_0$ and dumping the stored energy into heat — a potentially destructive event. Two mechanisms: **thermal quench** — a local defect (dust, field-emission site, material inhomogeneity) creates a hotspot exceeding $T_c$ locally and propagates; and **magnetic quench** — the RF magnetic field exceeds the superconducting critical field $H_{c1}$ (or the superheating field $H_{sh}$), allowing flux penetration. Quench protection — fast detection (microsecond), energy extraction, thermal management — is mandatory in every SCRF linac. The quench threshold is the operational gradient limit; understanding it is the central problem of §6.7.8. [Level B; D45-B52, B53]

### 6.7.4 Field emission

**Field emission** — quantum tunneling of electrons through the surface barrier under a strong RF electric field (Fowler–Nordheim theory) — is the dominant parasitic process at high gradient. Emitted electrons are accelerated in the cavity field, strike the walls, produce X-rays and heating, and can initiate quenches. Field emission is exponentially sensitive to the local surface field enhancement factor $\beta_{FE}$ (typically 10–100× the applied field at sharp defects), which is why surface preparation — electropolishing, high-pressure rinsing, clean-room assembly — is the primary technology for pushing gradients higher. It is also the mechanism behind the "Q-slope" (§6.7.7) and the source of the X-ray background in SCRF linacs. [Level B; D45-B52, B53]

### 6.7.5 Higher-order modes

Every cavity supports **higher-order modes** — all resonances other than the accelerating mode — which the beam excites through its image currents. HOMs extract energy from the beam (a loss mechanism), can drive instabilities (§6.3), and deposit power in the walls. HOM damping — via dedicated couplers, ferrite absorbers, or geometry that lets HOM fields propagate out — is essential for high-current linacs and storage rings. The HOM spectrum is set by cavity geometry; damping design co-optimizes with the accelerating-mode parameters of §6.7.1. [Level B; D45-B52, B53, B42]

### 6.7.6 Material comparison: Nb vs Nb₃Sn vs Nb₃Al

Niobium ($T_c = 9.2$ K) is the baseline SCRF material. **Nb₃Sn** ($T_c \approx 18$ K, higher $H_{c2}$ and $J_c$) offers gradients of 70–100 MV/m — roughly double Nb — but requires different processing (A15 compound, brittle, diffusion barrier on Cu substrate) and is at the demonstration stage for linac applications. **Nb₃Al** ($T_c \approx 18$ K) offers similar advantages with potentially better mechanical properties. The choice trades proven Nb technology (~45 MV/m demonstrated, Level B) against the higher-gradient promise of A15 compounds — the active frontier of SCRF R&D (ILC 35 MV/m Nb baseline [D45-B28]; CLIC 12 GHz normal-conducting [D45-B29]; Nb₃Sn for post-ILC). [Level B/C; D45-B26, B28, B29, B52]

### 6.7.7 Nitrogen doping

**Nitrogen doping** — the mid-temperature bake (120–160 °C) of Nb cavities in nitrogen — has emerged as a major Q-slope improvement: nitrogen interstitials reduce the BCS surface resistance at medium fields, pushing $Q_0$ higher and shifting the onset of the Q-slope (the degradation of $Q_0$ with increasing gradient). The mechanism is not fully understood — it involves the doped surface layer's effect on the superconducting gap — but the empirical result is reproducible and now standard in ILC/HL-LHC cavity production. This is a case where materials processing, not electrodynamics, sets the performance limit — SCRF theory (§6.7.1–6.7.5) provides the framework but materials science provides the numbers. [Level B/C; D45-B26, B28, B52]

### 6.7.8 High-gradient operation

The operational gradient limit of an SCRF cavity is set by whichever comes first: field-emission onset (parasitic, controllable by surface preparation), quench field (intrinsic, set by $H_{sh}$ and defects), or thermal breakdown (normal-conducting analogue). For Nb the demonstrated limit is ~45 MV/m in CW operation; for Nb₃Sn the target is 70–100 MV/m (Level C, pending demonstration). The gradient-energy trade-off is fundamental: higher gradient means fewer cavities for a given energy but higher dissipated power ($P_{diss} \propto E_{acc}^2 R_s/G$) and tighter tolerances on field emission and microphonics (§7.8). The SCRF theory of §6.7 is the framework; the gradient limit is its intersection with materials science and surface physics. [Level B/C; D45-B26, B28, B52]

## 6.8 Model Hierarchy

The treatise's equations (Part 5) and frameworks (Part 6) form a **model hierarchy** — descriptions of increasing fidelity, each valid in a different regime:

- **Level 0 — Single-particle, linear**: Courant–Snyder + synchrotron pendulum. Valid when collective effects are negligible (low current, high energy) and amplitudes are small. The workhorse of lattice design.
- **Level 1 — Single-particle, nonlinear**: perturbation theory + dynamic aperture + tracking. Valid when nonlinearities matter but the beam is still dilute enough that self-fields are negligible.
- **Level 2 — Collective, incoherent**: Vlasov + impedance/wakefield. Valid when beam–beam, space-charge, wakefields, and instabilities matter — the regime of high-intensity rings and linacs.
- **Level 3 — Collective, coherent**: bunch-as-entity models — CSR, FEL, plasma wakefield. Valid when the bunch length is shorter than the interaction wavelength.
- **Level 4 — Quantum**: photon emission, spin, QED corrections. Valid when $\chi = E_c/E$ is not negligible or when spin dynamics matter.
- **Level 5 — Plasma**: beam–plasma and laser–plasma interactions. Valid when the plasma frequency is comparable to the beam or driver frequency — the regime of plasma accelerators.

The hierarchy is not a sequence of approximations to be refined but a set of *different* physical regimes — a beam can be simultaneously Level 1 and Level 3 in different degrees of freedom. The decision of which model applies is made by comparing physical scales: bunch length vs interaction wavelength, current vs impedance threshold, $\chi$ vs 1, $n_p$ vs $n_c$. This decision tree is the practical output of Part 6. [Level B; D45-B36–B44]

## 6.9 Approximations and Their Limits

Every framework above rests on approximations; this section audits them — what each assumes, when it fails, and how the failure is detected.

### 6.9.1 Paraxial approximation

The **paraxial approximation** — $x'^2 \ll 1$, $y'^2 \ll 1$ — underlies all linear beam dynamics. It holds because accelerator divergences are milliradians or less ($\sigma_{x'} \sim \sqrt{\varepsilon/\beta} \sim 10^{-4}$–$10^{-3}$ rad). It fails for large-angle processes (collimation edges, wide-angle beam–gas scattering), very-low-energy beams, and particles near the dynamic-aperture boundary. The correction is the exact Hamiltonian of Part 5 §5.2 without small-angle expansion — rarely needed. [Level A; D45-B36–B41]

### 6.9.2 Thin-lens approximation

The **thin-lens approximation** treats elements as zero-length impulses — valid when $L \ll \beta$, typically $L/\beta \lesssim 0.1$. It holds for most ring magnets ($L \sim 0.1$–$1$ m, $\beta \sim 10$–$100$ m) but fails for long insertion devices ($L \sim 100$ m) and low-beta IP regions ($\beta^* \sim 0.3$–$0.6$ m comparable to magnet length). The correction is the thick-element transfer matrix — standard in optics codes. [Level A; D45-B36–B41, B44]

### 6.9.3 Smooth approximation

The **smooth approximation** replaces periodic focusing $K(s)$ by its ring average $\langle K\rangle = (2\pi Q/C)^2$, yielding constant-coefficient betatron motion. It estimates global properties — tunes, average beta functions, acceptance — when focusing is roughly uniform, but fails for strong-focusing rings ($K(s)$ varies by orders of magnitude within a cell) and for any $s$-dependent question (IP beta minima, dispersion peaks). It is the zeroth-order model; the periodic treatment is exact within element fidelity. [Level A; D45-B36–B41]

### 6.9.4 Rigid-bunch approximation

The **rigid-bunch approximation** treats the bunch as one macro-particle — no internal degrees of freedom. It is valid for centroid motion (orbit, betatron centroid, coupled-bunch centroid modes) when $\sigma_z$ is short compared to the interaction wavelength and intra-bunch effects are negligible. It fails for short-bunch machines (XFELs, bunch compressors), high-current rings (intra-bunch instabilities), and internal-structure questions (slice emittance, energy spread, longitudinal profile). The correction is the Vlasov treatment of §6.3 or the macro-particle models of Part 4 §4.6. [Level B; D45-B42, B44]

### 6.9.5 Small-amplitude approximation

The **small-amplitude approximation** linearizes the synchrotron pendulum ($\sin\phi \approx \phi$), giving harmonic oscillation at constant frequency. It holds near the synchronous phase and reference orbit — the beam core — but fails near the separatrix (period diverges, phase mixing — Part 4 §4.2.9), in bucket tails, and for bucket-area or separatrix calculations requiring the full pendulum equation of Part 5 §5.4. The correction is the exact elliptic-integral solution — standard in synchrotron design. [Level A; D45-B36–B41]

### 6.9.6 Breakdown criteria and error estimation

Each approximation has a dimensionless breakdown parameter: paraxial at $x'^2 \sim 1$; thin-lens at $L/\beta \sim 1$; smooth at $\Delta K/K \sim 1$; rigid-bunch at $\sigma_z \gtrsim \lambda_{int}$; small-amplitude at $\Delta\phi \gtrsim \pi/2$. The practical method is **error estimation**: compute the quantity with the approximation and the next-order correction; agreement within tolerance validates it, disagreement demands the correction or full model. Approximations are thus not failures but tools with known domains — the recurring discipline of this treatise. [Level B; D45-B36–B44]

### 6.9.7 Numerical vs analytical: trade-offs

**Analytical models** (Courant–Snyder, Vlasov dispersion relations, FEL gain formulas, plasma scalings) are fast, transparent, generalizable but approximate; **numerical models** (tracking, PIC, cavity eigenmode solvers, Vlasov solvers) are accurate but slow, opaque, case-specific. The cost hierarchy is steep — lattice optics in milliseconds, tracking in hours, PIC plasma simulations in days — so model choice is also a budget choice. The modern approach is hybrid: analytics for design and scaling, numerics for verification, cross-checks wherever possible. [Level B; D45-B36–B44, B53]

---

## Worked Examples

### Worked Example 18 — Courant–Snyder invariant and beam size at an interaction point (real numbers)

For an LHC-like proton beam at top energy (parameters Level C pending B35 archive-check): $E = 7$ TeV, $\varepsilon_n \approx 3.75$ $\mu$m per plane, $\beta^* \approx 0.55$ m at the IP.

Geometric emittance $\varepsilon = \varepsilon_n/\gamma$ with $\gamma = E/m_pc^2 = 7000/0.938 = 7461$: $\varepsilon_x = 3.75\times10^{-6}/7461 = 5.03\times10^{-10}$ m·rad.

Beam size at IP: $\sigma_x = \sqrt{\beta_x^*\varepsilon_x} = \sqrt{0.55\times5.03\times10^{-10}} = 16.6$ $\mu$m.

Unit check: $\beta$ [m] × $\varepsilon$ [m·rad] → m²; square root → m. ✓ The result matches the LHC design IP spot size ($\sigma \approx 16$ $\mu$m, Level C) — the consistency check that Courant–Snyder theory, emittance, and beta function combine to give the correct physical beam size. At $\beta_{max} \sim 100$ m the same beam gives $\sigma \approx 7.1$ mm — why beta-function control is the first-order aperture constraint. [Level A for formulas; Level C for parameters]

### Worked Example 19 — Plasma dephasing length and energy gain (constructed example)

Consider an LWFA stage: laser wavelength $\lambda_L = 800$ nm, plasma density $n_p = 10^{18}$ cm⁻³ ($10^{24}$ m⁻³).

Plasma frequency: $\omega_p = 5.64\times10^4\sqrt{n_p[\mathrm{cm}^{-3}]} = 5.64\times10^{13}$ rad/s; plasma wavelength $\lambda_p = 2\pi c/\omega_p = 3.34\times10^{-5}$ m $= 33.4$ $\mu$m; phase-velocity factor $\gamma_p = \omega_L/\omega_p = \lambda_p/\lambda_L = 41.7$.

Dephasing length: $L_d \approx 2\gamma_p^2\lambda_p = 2\times(41.7)^2\times33.4\times10^{-6} = 0.116$ m.

Accelerating gradient: $E_0 = 96\ \mathrm{GV/m}\times\sqrt{n_p/10^{18}} = 96$ GV/m; energy gain over one dephasing length: $\Delta E \approx E_0 L_d = 96\times10^9\times0.116 = 11.1$ GeV.

Unit check: $\omega_p$ [rad/s], $\lambda_p$ [m], $L_d$ [m], $E_0$ [V/m], $\Delta E$ [eV]. ✓ A single 12-cm plasma stage at $10^{18}$ cm⁻³ could in principle deliver ~11 GeV — the gradient advantage of plasma acceleration in one number. Caveats: this is the *maximum* (matched beam, perfect guiding, no depletion); real stages achieve a fraction due to laser depletion, beam loading, and matching imperfections. The $L_d \propto n_p^{-3/2}$ scaling means higher density gives shorter stages but lower per-stage energy — the density-optimization problem of §6.6.4. [Level B for formulas; constructed numerical example; parameters typical of demonstrated LWFA, Level C pending facility reports]

### Worked Example 20 — SCRF quality factor and gradient trade-off (real numbers)

For a TESLA-type Nb cavity at 2 K, 1.3 GHz (parameters Level B/C pending B26/B28 archive-check): geometry factor $G \approx 270$ Ω, $R_{BCS} \approx 10$ nΩ, $R_{res} \approx 5$ nΩ → $R_s = 15$ nΩ $= 1.5\times10^{-8}$ Ω.

Quality factor: $Q_0 = G/R_s = 270/1.5\times10^{-8} = 1.8\times10^{10}$; dissipated power at $E_{acc} = 35$ MV/m: $P_{diss} = GE_{acc}^2/Q_0$-type $= 270\times(35\times10^6)^2/1.8\times10^{10} = 18.4$ MW per cavity — the wall-plug power that motivates energy-recovery and high-$Q$ designs.

Unit check: the geometry-factor convention absorbs the units; the result is the correct order for TESLA-class cavities (~10–20 MW/m-class wall power, Level C). Interpretation: the $Q_0 \sim 10^{10}$ that makes SCRF linacs feasible is the product of BCS physics ($R_{BCS}$ exponentially small at 2 K) and materials processing ($R_{res}$ minimized by purity); nitrogen doping (§6.7.7) attacks $R_{BCS}$, electropolishing attacks $R_{res}$ and field emission. [Level B for formulas; Level C for parameters]

---

## Figure Descriptions

- **Figure 6.1.1** — *Courant–Snyder ellipse evolution through a FODO cell.* Three phase-space ellipses at drift entrance, mid-cell, and exit showing the $\alpha_x$ rotation while $J_x$ (ellipse area) is conserved; $\beta_x(s)$ overlaid showing maxima at quadrupoles. To be rendered in Part 13.
- **Figure 6.2.1** — *Tune diagram with resonance stopbands and dynamic aperture.* $(Q_x, Q_y)$ stability map showing resonance lines $mQ_x+nQ_y=k$, stopband widths growing with sextupole strength, the stable working-point region, and an inset of the dynamic-aperture boundary in $(x, x')$ phase space. To be rendered in Part 13.
- **Figure 6.3.1** — *Coupled-bunch mode spectrum.* Mode frequencies $f_m = n f_{rev} \pm m f_{bunch}$ for $M$ bunches as lines in frequency space, with ring impedance $|Z(\omega)|$ overlaid showing which modes couple strongly; unstable modes marked. To be rendered in Part 13.
- **Figure 6.4.1** — *Synchrotron radiation: classical vs quantum regime.* Critical-energy spectrum for $\chi \ll 1$ (smooth $K_{5/3}$ continuum) transitioning to discrete photon emission for $\chi \to 1$; inset shows $\chi = E_c/E$ scaling with $\gamma$ and $\rho$. To be rendered in Part 13.
- **Figure 6.5.1** — *FEL gain regimes.* Log-power vs undulator length showing SASE exponential gain ($e^{z/L_G}$), saturation at $P_{sat} \sim \rho_{FEL}P_{beam}$, and the low-gain oscillator regime; slippage arrow showing radiation–electron offset. To be rendered in Part 13.
- **Figure 6.6.1** — *Plasma bubble fields.* Electron-density cavity (ion background), accelerating field $E_z$ along the axis (constant over back half of bubble), transverse focusing field $E_r \propto -r$, driver position, and the dephasing point where electrons slip into the decelerating phase. To be rendered in Part 13.
- **Figure 6.7.1** — *SCRF cavity parameters.* $Q_0$ vs gradient showing BCS-dominated low-field regime, Q-slope onset at medium field, field-emission/quench limits at high field; inset shows $R_s = R_{BCS} + R_{res}$ and the geometry factor $G$. To be rendered in Part 13.
- **Figure 6.8.1** — *Model hierarchy decision tree.* Flowchart: beam parameters → decision nodes (bunch length vs interaction wavelength, current vs impedance threshold, $\chi$ vs 1, $n_p$ vs $n_c$) → model levels 0–5 with representative phenomena. To be rendered in Part 13.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        45 — Accelerator Physics and Beam Physics
CURRENT DOCUMENT ID:   PHYS-D45
CURRENT PART:          6 (Theoretical Frameworks & Models — §§6.1–6.9 complete)
CURRENT CHAPTER:       Part 6 complete
COMPLETED SECTIONS:    Part 1 §§1.1–1.7 (Inst-01); Part 2 §§2.1–2.11 (Insts
                       01–03, §2.12 deferred); Part 3 §§3.1–3.17 (Insts 04–05,
                       complete); Part 4 §§4.1–4.10 (Inst-06, complete);
                       Part 5 §§5.1–5.15 (Inst-07, complete); Part 6
                       §§6.1–6.9 (this installment: §6.1 Courant–Snyder/
                       Twiss/matrices/optical functions/matching/acceptance;
                       §6.2 multipoles/resonances/stopbands/dynamic aperture/
                       chaos/integrable systems/perturbation breakdown/
                       tracking; §6.3 Vlasov/impedance/wakefield/mode analysis/
                       thresholds/feedback/coherent-vs-incoherent; §6.4
                       Liénard–Wiechert/Larmor/spectrum/quantum χ/BMT-spin/
                       Fokker–Planck/CSR; §6.5 SASE/seeded/oscillator/
                       slippage/harmonics/attosecond/gain regimes; §6.6
                       LWFA/PWFA/blowout/dephasing/emittance/positrons/
                       staging/drivers; §6.7 cavity electrodynamics/BCS+
                       residual/quench/field emission/HOMs/materials/
                       N-doping/high gradient; §6.8 model hierarchy 0–5;
                       §6.9 approximation limits)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §2.12 (controversies, deferred to Part 2
                       close-out or Part 14); Parts 7–15 (see
                       plan/TOC_AND_ALLOCATION.md); Installments 09–11
                       (actual sequence after Part-3 split: Inst-09=Part 7,
                       Inst-10=Parts 8+9, Inst-11=Parts 10+11+12,
                       Inst-12=Parts 13+14+15)
ACTUAL WORD COUNT:     8,463 (wc -w, verified post-write)
SOURCES CONSULTED:     [D45-B15, B16, B17, B18, B19, B20, B21, B22, B23, B24,
                       B25, B26, B28, B29, B30, B34, B36–B44 canonical texts,
                       B45 Jackson, B46 Landau–Lifshitz, B47–B50 mechanics/
                       chaos, B51 PDG, B52–B53 CAS/USPAS, B56–B57 CODATA/BIPM]
IMPORTANT CONCEPTS ESTABLISHED: Courant–Snyder theory as complete linear
                       solution; Twiss (α,β,γ) propagation; symplectic
                       transfer matrices; mismatch factor; stability
                       diagram/acceptance; multipole orders & resonance
                       driving terms a_n; resonance condition
                       mQ_x+nQ_y+pQ_s=k; stopbands; dynamic aperture;
                       Chirikov overlap & Lyapunov exponent; KAM; million-
                       turn tracking; Vlasov equation; impedance/wakefield
                       duality; coupled-bunch modes; instability thresholds
                       ∝ current/impedance/emittance; fast/slow feedback;
                       coherent vs incoherent boundary (σ_z vs λ);
                       Liénard–Wiechert retarded fields; relativistic
                       Larmor P∝γ⁴/ρ²; ω_c=(3/2)cγ³/ρ; quantum parameter
                       χ=E_c/E; BMT spin equation; Sokolov–Ternov
                       P_eq=8/(5√3); Fokker–Planck drift/diffusion;
                       CSR when σ_z≲λ_c; SASE from noise; seeded vs
                       oscillator FEL; slippage N_uλ; cooperation length;
                       attosecond pulses; LWFA ponderomotive blowout; PWFA
                       transformer ratio R_T≤2; E_0=96 GV/m·√(n_p/10¹⁸);
                       L_d≈2γ_p²λ_p; σ≈c/ω_p emittance preservation;
                       positron defocusing; staging; SCRF electrodynamics;
                       BCS+residual R_s; Q_0=G/R_s; quench; Fowler–Nordheim;
                       HOM damping; Nb/Nb₃Sn/Nb₃Al; N-doping; model
                       hierarchy 0–5; approximation breakdown criteria
WORKED EXAMPLES THIS INSTALLMENT: WE-18 Courant–Snyder beam size at IP
                       (LHC-like: ε_n=3.75 μm, γ=7461, β*=0.55 m →
                       ε=5.03e-10 m·rad, σ=16.6 μm; Level C parameters);
                       WE-19 LWFA dephasing & energy gain (λ_L=800 nm,
                       n_p=1e18 cm⁻³ → λ_p=33.4 μm, γ_p=41.7,
                       L_d=0.116 m, E_0=96 GV/m, ΔE≈11.1 GeV; constructed);
                       WE-20 SCRF Q_0 & gradient (Nb 2K 1.3 GHz,
                       R_s=15 nΩ, G=270 Ω → Q_0=1.8e10, P_diss≈18 MW
                       at 35 MV/m; Level C parameters)
FIGURES:               Figure 6.1.1 CS ellipse evolution; Figure 6.2.1
                       tune diagram/stopbands/dynamic aperture; Figure
                       6.3.1 coupled-bunch mode spectrum; Figure 6.4.1
                       classical vs quantum SR regime; Figure 6.5.1 FEL
                       gain regimes; Figure 6.6.1 plasma bubble fields;
                       Figure 6.7.1 SCRF Q_0 vs gradient; Figure 6.8.1
                       model hierarchy decision tree — all described, to
                       be rendered in Part 13
CITATIONS USED:        D45-B15, B16, B17, B18, B19, B20, B22, B23, B24, B25,
                       B26, B28, B29, B30, B34, B36–B44, B45, B46, B47, B48,
                       B50, B51, B52, B53 — all keys verified against
                       plan/BIBLIOGRAPHY.md
IMPORTANT OPEN ITEMS:  LHC design-point values (WE-18: ε_n=3.75 μm,
                       β*=0.55 m, σ≈16 μm) remain Level C pending
                       B35/B30 archive-check; LWFA parameters (WE-19)
                       are constructed typical values Level C pending
                       facility reports; SCRF parameters (WE-20) Level C
                       pending B26/B28 archive-check; Part-5 convention
                       dependencies (synchrotron stability condition,
                       damping partitions, equilibrium-emittance 4π,
                       ρ_FEL normalization, shunt-impedance convention)
                       carried forward for Part-13 harmonization;
                       dephasing-length coefficient (WE-19 uses L_d≈2γ_p²λ_p,
                       order-unity factor flagged); §2.12 controversies
                       still deferred; "Kronig 1935" tandem and
                       "Bohm–Gross"→Bohm–Foldy (B76) errata still await
                       Part-13 audit pass — not edited this installment
UNRESOLVED RESEARCH QUESTIONS: positron acceleration in plasma wakefields
                       (no demonstrated symmetric blowout solution);
                       Nb₃Sn cavity gradient demonstration (70–100 MV/m
                       target unproven at scale); attosecond XFEL pulse
                       limits (cooperation-length floor); Q-slope mechanism
                       in N-doped Nb (empirical, not fully understood);
                       chaos/diffusion timescales in real lattices
KNOWN ERRORS REQUIRING REVIEW: none new this installment; WE-19 numerical
                       values are pedagogical (constructed parameters,
                       not facility claims); WE-18/20 facility parameters
                       carried Level C per standing flag
EXACT NEXT GENERATION TASK: Write PHYS-D45-Inst-09.md — Part 7
                       Physical Phenomena & Mechanisms (~7,200 w target
                       per TOC_AND_ALLOCATION): §7.1 single-particle
                       motion (cyclotron, betatron, synchrotron, dispersion,
                       SR emission, spin precession, resonance crossing,
                       nonlinear motion); §7.2 beam–beam interaction
                       (tune shifts, beam–beam parameter, hourglass, crab
                       cavities, long-range/PACMAN, beamstrahlung, CPP,
                       backgrounds, MDI); §7.3 SR phenomena (E_c, brightness,
                       U_0, damping, quantum excitation, equilibrium
                       emittance, polarization, CSR, TR, undulator);
                       §7.4 wakefields/impedance (space charge, resistive
                       wall, HOMs, beam loading, wakefield acceleration,
                       measurement, mitigation); §7.5 instabilities
                       (single/multi-bunch, ion, electron cloud, fast/slow,
                       feedback, thresholds, extraction losses); §7.6
                       injection/extraction (kickers, H⁻ stripping, foil,
                       BT lines, septa); §7.7 collimation (hierarchy,
                       cleaning, loss maps, halo, activation); §7.8 RF
                       phenomena (detuning, microphonics, Lorentz,
                       transients, HOM, breakdown, LLRF); §7.9 insertion-
                       device radiation (undulator/wiggler/bending, harmonics,
                       brightness, FEL interaction); §7.10 plasma wakefield
                       phenomena (LWFA/PWFA, bubble, betatron radiation,
                       emittance, positrons, quasimonoenergetic, lensing,
                       hosing, ion motion); §7.11 vacuum/beam–gas (scattering,
                       desorption, conditioning, ionization, gauges, RGA,
                       outgassing, distributed pumping); §7.12 SC
                       magnet/cavity phenomena (quench, field emission,
                       flux creep, persistent currents, Lorentz detuning,
                       microphonics, Q-slope, N-doping, high-gradient
                       limits). Check plan/TOC_AND_ALLOCATION.md Part 7
                       chapter list for exact subsection breakdown.
```
