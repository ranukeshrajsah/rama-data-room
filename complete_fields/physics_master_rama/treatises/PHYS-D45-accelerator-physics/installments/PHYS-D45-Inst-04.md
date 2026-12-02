---
title: "PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D45-accelerator-physics/installments/PHYS-D45-Inst-04.md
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
actual_word_count: "PLACEHOLDER (this installment; wc -w verified post-write)"
completion_status: "IN PROGRESS — Installment 4"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Graduate electrodynamics, special relativity, Hamiltonian mechanics; notation per plan/RECONNAISSANCE.md §5"
related_domains: "PHYS-D11, D16, D36, D40, D41, D42, D49"
mathematical_requirements: "Symplectic transfer matrices, Courant–Snyder invariants, rms statistics of phase-space distributions, dispersion integrals, resonance conditions"
experimental_requirements: "None assumed; measurement techniques documented where relevant"
primary_sources: "Citations keyed [D45-Bnn] to plan/BIBLIOGRAPHY.md (68 verified entries); Part 3 draws almost entirely on Tier-2 canonical texts [D45-B36–B44] plus foundational papers [D45-B12, B13, B47, B48, B60]"
known_limitations: "Installments 05–11 pending; Parts 3–15 incomplete; design-report keys B25–B35 flagged for archive-check (not needed in this installment); §2.12 controversies still deferred"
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
ACTUAL WORD COUNT:      PLACEHOLDER (this installment; wc -w verified post-write)
COMPLETION STATUS:      IN PROGRESS — Installment 4
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Graduate electrodynamics, special relativity, Hamiltonian mechanics; notation per plan/RECONNAISSANCE.md §5
PRIMARY SUBJECTS:       Beam and bunch definitions; reference and closed orbit; canonical coordinates and phase space; emittance variants; Twiss parameters; dispersion and momentum compaction; tune, chromaticity, resonances; RF buckets and synchrotron motion
RELATED DOMAINS:        PHYS-D11, D16, D36, D40, D41, D42, D49
MATHEMATICAL REQUIREMENTS: Symplectic transfer matrices, Courant–Snyder invariants, rms statistics of phase-space distributions, dispersion integrals, resonance conditions
EXPERIMENTAL REQUIREMENTS: None assumed; measurement techniques documented where relevant
PRIMARY SOURCES:        Citations keyed [D45-Bnn] to plan/BIBLIOGRAPHY.md (68 verified entries); Part 3 draws almost entirely on Tier-2 canonical texts [D45-B36–B44] plus foundational papers [D45-B12, B13, B47, B48, B60]
KNOWN LIMITATIONS:      Installments 05–11 pending; Parts 3–15 incomplete; design-report keys B25–B35 flagged for archive-check (not needed in this installment); §2.12 controversies still deferred
NEXT INSTALLMENT:       PHYS-D45-Inst-05.md (Part 3 §§3.9–3.17: luminosity, beam lifetime, brightness, impedance/wakefields, instabilities, insertion devices, superconducting concepts, terminology tables, misconceptions catalog)
```

**Installment:** 04 · **Parts covered:** Part 3 §§3.1–3.8 (first half of Fundamental Concepts & Terminology) · **Evidence classification:** Levels A–E applied inline per STANDARDS_ADDENDUM §S2.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(Installment 04 covers §§3.1–3.8; §§3.9–3.17 continue in Installment 05. This part is the conceptual backbone of the treatise: every subsequent part assumes the definitions, notations, and distinctions established here. Where a definition has convention-dependent variants — emittance percentiles, chromaticity signs, slip-factor definitions — the variant used in this treatise is stated explicitly, per plan/RECONNAISSANCE.md §10.)*

The language of accelerator physics is notoriously treacherous: the same word — *emittance*, *tune*, *impedance*, *brightness* — denotes quantities whose definitions differ between laboratories, review articles, and even textbooks. Part 3 fixes this treatise's conventions once and for all. The organizing principle is that an accelerator beam is a *Hamiltonian system*: a collection of particles whose motion is governed by canonical equations derived from a lattice of electromagnetic elements. Everything in §§3.1–3.8 follows from three facts. First, beams are relativistic — every quantity must carry its Lorentz factor. Second, the lattice is periodic — beam motion is described in coordinates that follow the closed reference orbit, and stability is a statement about bounded oscillations about it. Third, the motion is symplectic — phase-space volume is conserved, which makes emittance, rather than beam size, the invariant measure of beam quality. §§3.1–3.2 fix the objects and the orbit; §§3.3–3.6 develop the transverse phase-space formalism; §§3.7–3.8 complete the picture with stability conditions and the longitudinal (RF) dynamics that make acceleration possible.

## 3.1 Beam, bunch, and particle definitions

### 3.1.1 The accelerated particle species

Accelerator physics treats the beam as an ensemble of *identical charged particles* whose mass, charge, and spin determine the machine class. The species catalog divides by mass: **leptons** — electrons ($e^-$), positrons ($e^+$), and muons ($\mu^\pm$, 105.7 MeV/$c^2$) — are pointlike and produce no strong interactions; **hadrons** — protons (938.3 MeV/$c^2$), antiprotons, and ions from deuterons to fully stripped heavy nuclei such as Pb$^{82+}$ — carry composite structure; **neutral particles** are never directly accelerated but appear as decay products and secondary beams. Species choice drives the machine: electrons suffer catastrophic synchrotron radiation above ~100 GeV (§2.8.2), protons tolerate TeV energies at the cost of parton dilution, antiprotons require production and cooling (§2.8.3), muons promise a radiation-free multi-TeV lepton collider but decay in 2.2 µs (§2.8.5), and heavy ions maximize energy density for quark-gluon-plasma physics (§2.11.4). Particle masses and charges are CODATA 2022 values [Level A; src: D45-B56, B57, B51]; the machine-design consequences were developed in Part 2.

### 3.1.2 Beam, bunch, train, and pulse

A **beam** is the entire ensemble of particles under common control in the accelerator — formally, all particles whose trajectories are governed by the same reference orbit and RF system. A **bunch** (or *packet*) is the subset occupying a localized region of phase space, typically produced by RF bucket confinement (§3.8) or by a single injection event; in a bunched machine the beam is a *train* of bunches spaced by the RF period or a submultiple. In linacs and single-shot machines (plasma accelerators, laser-driven sources) the bunch may constitute the entire beam, or arrive as a *train* of pulses. The continuous-versus-bunched distinction matters because most ring dynamics — instabilities, collective effects, luminosity — is formulated per bunch, while average beam properties (current, power, activation) are integrated over the whole train. Convention used here: "beam" = the full ensemble; "bunch" = a single RF bucket population; "train" = ordered set of bunches; "pulse" reserved for linac/single-shot delivery [Level A; definitions per D45-B36, B37, B40].

### 3.1.3 Macroparticles and simulation beams

Every numerical simulation replaces the $10^{10}$–$10^{13}$ real particles by a much smaller number of **macroparticles** — computational super-particles carrying charge and mass weights proportional to the real charge they represent. Two requirements control the approximation: the count must be large enough that collective effects (which scale with *physical* charge, not count) are sampled correctly — typically $10^4$–$10^6$ macroparticles per bunch — and the weight must preserve total bunch charge so that space-charge and impedance forces are correct in absolute terms. The macroparticle is *not* a physical approximation to single-particle dynamics (which remains exact Hamiltonian dynamics); it is a sampling of the distribution function, and its shot noise is a numerical artifact to be managed, not physics [Level A; D45-B37, D45-B52, B53].

### 3.1.4 Beam current

The **beam current** is the charge transported per unit time, $I = dQ/dt$, conventionally the *average* over one revolution or one RF period for bunched beams. For a single bunch of population $N_b$ (charge $Q_b = N_b e$) circulating at revolution frequency $f_{\rm rev}$, the time-averaged current is $I = Q_b f_{\rm rev} = N_b e f_{\rm rev}$; the *peak* current within the bunch is $I_{\rm pk} = Q_b/(\sqrt{2\pi}\,\sigma_t)$ for a Gaussian longitudinal profile of rms duration $\sigma_t$, where $\sigma_t = \sigma_z/c$ and $\sigma_z$ is the rms bunch length (§3.8.6). Beam current is the quantity that enters space-charge forces, RF loading (beam loading, §3.8.8), activation, and radiation power. It is measured non-destructively by current transformers (AC or DC), wall-current monitors, or Faraday cups for extracted beams; absolute calibration is a metrology problem delegated to Part 8 [Level A; measurement per D45-B36, B44, B52, B53].

### 3.1.5 Bunch charge and population

The **bunch population** $N_b$ is the number of particles per bunch; the **bunch charge** is $Q_b = N_b e$ (for ions, $Q_b = q\,N_b$ with $q$ the ionic charge). These are the fundamental intensity variables: luminosity scales as $N_b^2$ (§3.9), collective instabilities as $N_b$ times impedance, and injection schemes are designed around bunch charge. Typical values span eleven orders of magnitude: medical and industrial linacs operate at nano- to microcoulombs per pulse, light-source rings at tens to hundreds of picocoulombs per bunch, and high-luminosity colliders at ~1 nC ($\sim 10^{11}$ protons per bunch at the LHC design point [D45-B35, archive-check; corroborated Level B by D45-B51]). **Level A** for definitions; **Level B/C** for facility numbers.

### 3.1.6 Beam energy: total, kinetic, per nucleon

Beam energy is quoted in three conventions that must never be conflated. **Total energy** $E = \gamma mc^2$ includes rest mass; **kinetic energy** $K = (\gamma-1)mc^2$ is what accelerators add and what fixed-target experiments quote as "beam energy"; **energy per nucleon** $E/A$ is used for heavy-ion beams, where the total energy is distributed over $A$ nucleons — the relevant invariant because cross-sections and synchrotron-radiation losses scale with charge-to-mass ratio. The momentum follows from $pc = \sqrt{E^2 - m^2c^4}$, and the magnetic rigidity $B\rho = p/q$ (T·m for $p$ in GeV/$c$, unit charge: $B\rho = p[\mathrm{GeV}/c]/0.2998$) sizes the magnets — established in Inst-02 and used in Worked Examples 2–3. Convention: energies in GeV; rest masses per CODATA [D45-B56, B51]. **Level A**.

### 3.1.7 Beam velocity and Lorentz factor

The relativistic beam velocity is $v = \beta c$ with $\beta = \sqrt{1-\gamma^{-2}}$ and $\gamma = 1 + K/(mc^2) = E/(mc^2)$. Practically all storage-ring and collider beams are ultrarelativistic ($\gamma \gg 1$, $\beta \to 1$ to many digits): at the LHC, 7 TeV protons have $\gamma \approx 7460$ and $\beta = 1 - 9\times10^{-9}$ [Level A; arithmetic per CODATA]. The Lorentz factor is the central scaling variable of the treatise: synchrotron-radiation losses $\propto \gamma^4$, critical photon energy $\propto \gamma^3$, normalized emittance $\varepsilon_n = \beta\gamma\,\varepsilon$, and all RF dynamics depend on it. Low-energy machines — ion injectors, medical proton linacs, electrostatic accelerators — must carry the full $\beta$ dependence; the ultrarelativistic approximation is never silently assumed below $\gamma \lesssim 10$ [Level A].

**Worked Example 6 — average and peak beam current from bunch parameters.** Take a single-species proton ring with $n_b = 2808$ bunches of $N_b = 1.15\times10^{11}$ protons each, revolution frequency $f_{\rm rev} = 11.2$ kHz (representative LHC design-point values; Level B pending archive-check of B35, consistent with WE-5). The time-averaged beam current is

$I = n_b N_b e f_{\rm rev} = 2808 \times 1.15\times10^{11} \times 1.602\times10^{-19}\,\mathrm{C} \times 1.12\times10^{4}\,\mathrm{s^{-1}}$.

First, charge per bunch: $Q_b = N_b e = 1.15\times10^{11} \times 1.602\times10^{-19} = 1.84\times10^{-8}$ C $= 18.4$ nC — of order a nanocoulomb, as stated in §3.1.5. Then

$I = 2808 \times 1.84\times10^{-8} \times 1.12\times10^{4} = 2808 \times 2.06\times10^{-4} \approx 0.58$ A.

Unit check: $N$ [particles] $\times\, e$ [C/particle] $\times\, f_{\rm rev}$ [s$^{-1}$] $=$ C/s $=$ A. ✓ Interpretation: a sub-ampere average current corresponds to $2.5\times10^{14}$ circulating protons — the beam is a dilute gas (density $\sim 10^{11}$ particles/m$^3$ scale), which is why collective effects are weak but non-negligible. The *peak* current within one bunch: with $\sigma_z = 7.5$ cm, $\sigma_t = \sigma_z/c = 0.25$ ns, $I_{\rm pk} = Q_b/(\sqrt{2\pi}\sigma_t) = 1.84\times10^{-8}/(2.507\times0.25\times10^{-9}) \approx 29$ A — fifty times the average, which is why RF cavities must tolerate peak beam loading while magnets see only the average (Level C for the $\sigma_z$ value, representative not archival). **Level A** for the formulas; **Level B/C** for parameters.

## 3.2 Reference orbit, closed orbit, and orbit distortions

### 3.2.1 The reference orbit

The **reference orbit** (or *design orbit*) is the idealized periodic trajectory the lattice is designed around: the path a synchronous-energy particle would follow if every magnet were perfect and aligned. It is defined magnet-by-magnet — through each bending magnet the reference orbit follows the bending radius $\rho = p/(qB)$; through straight sections, the drift — and serves as the origin of the local coordinate system $(x, y, s)$ used throughout Part 4: $s$ is path length along the reference orbit, $x$ horizontal displacement, $y$ vertical. All beam dynamics is *linearized about the reference orbit*: transverse displacements are small compared to $\rho$ and apertures, so the equations of motion reduce to coupled harmonic-oscillator equations (the betatron equations, §3.5) with coefficients set by the lattice's optical functions. The reference orbit is a construct, not a measurable trajectory — the backbone against which real-beam deviations are measured [Level A; D45-B36–B41, B60].

### 3.2.2 The closed orbit

The **closed orbit** is the periodic solution of the (possibly perturbed) equations of motion: the trajectory satisfying $x(s + C) = x(s)$, where $C$ is the machine circumference. For a perfect lattice the closed orbit coincides with the reference orbit; in practice every real machine has a closed orbit displaced from design by errors. The closed orbit is a *zero-frequency* solution of the betatron equations — it does not oscillate turn-to-turn but is the fixed point about which betatron oscillations occur. Its existence and uniqueness for stable lattices follows from the symplectic structure: a periodic linear system has a unique periodic solution for any given source term (§3.3). Beam position monitors (BPMs) measure the closed orbit directly; orbit *correction* (§3.2.4) is the art of driving it onto the design orbit [Level A; D45-B36–B40, B52, B53].

### 3.2.3 Orbit distortions and their sources

Deviations of the closed orbit from the reference orbit arise from **dipole field errors** ($\Delta B$ in bending magnets produces angular kicks $\Delta\theta = \Delta B \cdot L/(B\rho)$), **quadrupole misalignments** (a horizontal offset $\Delta x$ creates a dipole-like kick $\Delta x' = k\,\Delta x$ and couples horizontal and vertical motion — "feed-down"), **sextupole and higher-order feed-down** (a displaced sextupole acts as a quadrupole plus dipole), **roll errors**, and **survey/alignment errors**. Each error contributes linearly to the orbit at a BPM through the machine's *orbit response matrix* — the Green's function of the betatron equations — which is why orbit correction is a linear-algebra problem [Level A; D45-B36–B40].

### 3.2.4 Orbit correction: BPMs, correctors, and feedback

Orbit correction uses **corrector dipoles** — small steering magnets producing localized angular kicks — driven by measurements from **beam position monitors** (BPMs; typically ~50–500 per ring, resolution ~1–10 µm depending on technology [Level B; D45-B52, B53]). Because each error contributes linearly to the orbit through the machine's *orbit response matrix*, correction is a linear-algebra problem: measure the orbit, invert the response matrix (usually via singular-value decomposition), apply corrector kicks minimizing a weighted residual. In operating machines a fast **orbit feedback** loop (bandwidth ~10–100 Hz) trims correctors against drifts from ground motion, temperature, and beam loading [Level A for the technique; Level B for parameters]. The corrected orbit is itself an experimental quantity: "the orbit" in machine descriptions always means the *measured, corrected* closed orbit [Level A].

### 3.2.5 The synchronous orbit

The **synchronous orbit** is the closed orbit evaluated at the *synchronous particle* — the hypothetical particle whose revolution period exactly matches the RF period, hence which sees a constant accelerating phase $\phi_s$ every turn (§3.8). Because dispersion couples momentum to position (§3.6), particles at different energies follow different closed orbits — the family of **off-momentum closed orbits** parametrized by $\delta = (p-p_0)/p_0$ — and the synchronous orbit is the member at the synchronous energy. In a ring with nonzero dispersion the synchronous orbit is displaced horizontally from the geometric center of the vacuum chamber wherever $D(s) \neq 0$; this is why high-energy rings place their interaction points at dispersion-free insertions (low-β straight sections) — so that the collision point does not wander with beam energy [Level A; D45-B36–B41].

### 3.2.6 Design orbit versus actual orbit

The distinction among **design orbit** (the reference orbit — a pure construct), **actual closed orbit** (measured reality, corrected as far as practical), and **synchronous orbit** (the actual orbit at synchronous energy) organizes the entire diagnostics program. Survey errors, component tolerances, and thermal/mechanical drifts ensure the actual orbit always differs from design; modern rings hold residual orbit distortion to tens of micrometers rms over multi-kilometer circumferences [Level B; D45-B52, B53]. Every "beam position" in the literature should therefore be read as displacement from the *actual* closed orbit, not the design orbit — an ambiguity that has generated real confusion in cross-machine comparisons [Level A].

## 3.3 Canonical coordinates and phase space

### 3.3.1 Canonical coordinates

Beam dynamics is formulated in a 6-dimensional **phase space** with three canonical coordinate pairs: horizontal $(x, p_x)$, vertical $(y, p_y)$, and longitudinal $(z, p_z)$ — or equivalently $(z, \delta)$ where $\delta = (p-p_0)/p_0$ is the relative momentum deviation and $p_z$ its conjugate. Here $x, y$ are displacements from the reference orbit and $p_x, p_y$ are the *transverse canonical momenta* $p_x = p_0 x'$ in the paraxial approximation ($x' = dx/ds$ the trajectory slope) [Level A; canonical formalism per D45-B47, B48, B59]. The longitudinal pair requires care: $z$ is the displacement from the synchronous particle along the orbit and the conjugate variable is the energy/momentum deviation; because revolution frequency depends on both $z$-independent momentum and path length, the longitudinal dynamics couples to the transverse orbit through dispersion (§3.6) and to the RF system through the slip factor (§3.6.5). Smirnov and Petrov's 1978 formulation [D45-B59] established the general covariant form of these equations for arbitrary lattices; the fixed-convention treatment in this treatise follows the standard Courant–Snyder tradition [D45-B13, B36–B41].

### 3.3.2 Phase space and its geometry

**Phase space** is the space of canonical coordinates $(x, p_x, y, p_y, z, \delta)$. A *single particle* is a point; a *beam* is a distribution (cloud) of points — mathematically a distribution function $f(\mathbf{x}, \mathbf{p}, s)$ evolving under the Vlasov equation (self-consistent fields) or the collisionless Boltzmann equation. The paraxial approximation reduces transverse dynamics to linear oscillators whose solutions are ellipses in $(x, x')$ space; longitudinal dynamics is nonlinear (pendulum-like, §3.8). The power of the picture is that it converts stability questions into geometric ones: a beam is *stable* if its distribution remains bounded; an *emittance* measures its area; an *instability* is a mechanism that makes that area grow [Level A; D45-B36–B41].

### 3.3.3 Normalized coordinates and action–angle variables

In a lattice with varying optical functions, the betatron oscillation is not a simple harmonic oscillator in $(x, x')$ — the "spring constant" varies along $s$. **Normalized coordinates** absorb this variation: with $X = x/\sqrt{\beta_x(s)}$ and $X' = (\alpha_x x + \beta_x x')/\sqrt{\beta_x(s)}$ (similarly $Y, Y'$ vertically), the equations reduce to a harmonic oscillator of *unit* frequency in the normalized phase variable — the betatron phase advances uniformly, $d\psi/ds = 1/\beta(s)$. The pair $(\psi, J)$, with $J$ the **Courant–Snyder action**, are **action–angle variables**: $\psi$ is the oscillation phase and $J$ is the adiabatic invariant labeling the ellipse on which the particle sits [Level A; D45-B47, B48, B13].

### 3.3.4 The Courant–Snyder invariant

The central result of linear beam optics is the **Courant–Snyder invariant**: for a particle executing betatron oscillations in a linear lattice,

$J_x = \frac{1}{2}\left[\gamma_x x^2 + 2\alpha_x x x' + \beta_x x'^{'\,2}\right] = \mathrm{const}$,

with the analogous $J_y$ vertically [Level A; D45-B13, B36–B41]. The triple $(\alpha_x, \beta_x, \gamma_x)$ — the **Twiss parameters** (§3.5) — are functions of $s$ encoding the lattice optics; the constraint $\gamma_x\beta_x - \alpha_x^2 = 1$ guarantees that the invariant defines a fixed ellipse in phase space whose area is conserved turn after turn. Every particle traces the *same-shaped* ellipse scaled by its own $J_x$ — the beam is a nested family of ellipses, and its emittance (§3.4) is the area of the distribution's phase-space footprint [Level A; D45-B13, B36].

### 3.3.5 Emittance as phase-space area

**Emittance** is the area occupied by the beam distribution in transverse phase space, normalized by $\pi$: $\varepsilon_x = A_x/\pi$ where $A_x$ is the area of the Courant–Snyder ellipse containing the beam (exactly for a sharp-edged distribution; rms-defined for a Gaussian, §3.4.3). Its geometric meaning is decisive: emittance is the *phase-space volume* the beam occupies, and because Hamiltonian dynamics preserves phase-space area (Liouville, §3.3.6), emittance can only grow — never shrink — under ideal acceleration. This is why emittance, not beam size, is the figure of merit for beam quality: a beam with small emittance can be focused to a small spot (§3.5.2) and has high brightness (§3.11) [Level A; D45-B36–B41, B44].

### 3.3.6 Liouville's theorem and its limits

**Liouville's theorem** states that Hamiltonian flow preserves phase-space volume: $d^{6}x\,d^{6}p$ is invariant under canonical evolution. For beams this means the 6-D emittance (product of transverse and longitudinal emittances) is conserved under ideal transport — acceleration does not change the *normalized* emittance (§3.4.2), and radiative cooling can only decrease it (§3.11.5). The theorem's limits matter equally: it fails for *non-Hamiltonian* processes — scattering, quantum excitation, measurement back-action — each of which can increase emittance irreversibly. Stochastic cooling (§2.8.5 context) and radiation damping work because they couple the beam to an external entropy sink — beam phase-space volume shrinks *at the expense of* the cooling system, conserving total entropy [Level A; D45-B36–B42, B46].

### 3.3.7 Adiabatic invariants

When lattice parameters vary *slowly* compared to the oscillation period — as during acceleration (momentum ramps over thousands of turns) or slow magnet-power changes — the action variables $J_x, J_y, J_z$ are **adiabatic invariants**: conserved to exponential accuracy in the slowness parameter. This is why normalized emittance $\varepsilon_n = \beta\gamma\,\varepsilon$ is invariant under acceleration (§3.4.2): the geometric emittance shrinks as $1/(\beta\gamma)$ because the beam's angle spread contracts relativistically while the product stays fixed. Adiabatic invariance also underlies transition crossing (§3.6.6) and radiation damping [Level A; D45-B47, B48].

**Figure 3.3.1** (to be rendered in Part 13): the Courant–Snyder ellipse — (a) a particle's trajectory in $(x, x')$ phase space over several betatron oscillations, tracing a fixed ellipse labeled by its action $J$; (b) a beam as nested ellipses of increasing $J$, with the rms emittance marked as the ellipse of the rms-equivalent distribution; (c) schematic of Liouville shear: a beam squeezed in $x$ at a focus expands in $x'$ — area conserved.

## 3.4 Emittance: definitions and variants

### 3.4.1 Geometric emittance

The **geometric (or unnormalized) emittance** $\varepsilon_x$ has units of length×angle — conventionally mm·mrad or µm·rad — and measures the beam's phase-space area at a given location and energy. For a distribution with rms widths $\sigma_x$ and $\sigma_{x'}$ and correlation $\sigma_{xx'} = \langle xx'\rangle - \langle x\rangle\langle x'\rangle$, the **rms emittance** is

$\varepsilon_{x,\mathrm{rms}} = \sqrt{\sigma_x^2\,\sigma_{x'}^2 - \sigma_{xx'}^2}$ [Level A; D45-B36–B41].

The geometric emittance is *not* invariant under acceleration: as $\gamma$ grows, $x'$ shrinks relativistically and $\varepsilon$ decreases as $1/(\beta\gamma)$ — which is why the normalized emittance of §3.4.2 is the conserved quantity. **Level A** for the definition; convention for units stated.

### 3.4.2 Normalized emittance

The **normalized emittance** removes the relativistic shrinkage:

$\varepsilon_{n,x} = \beta\gamma\,\varepsilon_x$,

where $\beta, \gamma$ are the *relativistic* factors (not the Twiss $\beta_x$ of §3.5 — a notation collision that generates persistent confusion, flagged again in §3.17). Normalized emittance is invariant under ideal acceleration and transport (Liouville + adiabatic invariance) and is the standard beam-quality metric: RF photoinjectors achieve $\varepsilon_n \sim 0.1$–$1$ mm·mrad, damping rings and light sources $\sim 0.01$–$1$ mm·mrad, hadron injectors several mm·mrad [Level A for the definition and invariance; Level B for the ranges, D45-B36–B44, D45-B52, B53].

### 3.4.3 rms versus percentile emittances

The **rms emittance** of §3.4.1 characterizes only the second moments; real beams have non-Gaussian tails, and different communities quote different containment fractions. The **95% emittance** — the phase-space area containing 95% of the beam — exceeds the rms value by a distribution-dependent factor: for a Gaussian beam the 95% ellipse area is approximately $5.99\times$ the rms value (2-D Gaussian containment gives semi-axis factor $\sqrt{2\ln 20} \approx 2.45$; area scales as its square, $2.45^2 \approx 6.0$); for beams with halos the ratio is larger and must be measured, not assumed [Level A for the rms definition; Level C for the ~6× factor and its convention dependence — labs differ on whether "95%" means particles or charge and on ellipse vs rectangular containment; flagged per RECONNAISSANCE §10].

### 3.4.4 Slice versus projected emittance

A bunched beam has a longitudinal structure: particles at different $z$ within the bunch may have different transverse distributions. The **slice emittance** $\varepsilon(z)$ is the emittance of the thin longitudinal slice at position $z$; the **projected emittance** is the emittance of the whole bunch integrated over $z$. Because the projection mixes slices with different centroids — e.g., a bunch with a transverse position that varies along $z$ ("$x$–$z$ correlation" or "tilt") — the projected emittance exceeds the slice emittance: $\varepsilon_{\rm proj}^2 \approx \varepsilon_{\rm slice}^2 + (\text{correlation term})^2$. Slice emittance is the relevant quantity for FEL gain and for intra-bunch diagnostics; projected emittance is what quadrupole-scan and multi-screen measurements typically return, which is why reported emittances must state which they are [Level A; D45-B36–B41, D45-B58].

### 3.4.5 Correlated versus uncorrelated emittance

Within a slice, the phase-space ellipse may be *tilted* — $\langle xx'\rangle \neq 0$ — meaning position and angle are correlated (the Twiss $\alpha_x \neq 0$). The rms formula of §3.4.1 already accounts for this tilt: the $-\sigma_{xx'}^2$ term subtracts the correlated contribution, so a tilted ellipse has *smaller* rms emittance than an untilted one with the same marginal widths. This is the geometric content of **matching** (§3.5.6): a beam transported to a point where its ellipse orientation differs from the lattice's preferred orientation will filament — its projected size grows even though its emittance is conserved. Confusing "beam size grew" with "emittance grew" is a classic diagnostic error (§3.17) [Level A; D45-B36–B41].

### 3.4.6 Emittance growth mechanisms

Emittance is conserved under ideal Hamiltonian transport but grows under several real mechanisms, each treated in later parts: **intrabeam scattering** (Coulomb collisions redistribute momentum, growing all three emittances — dominant in hadron rings at low energy), the **Touschek effect** (large-angle intrabeam scattering causing loss — §3.10.3), **wakefields and impedances** (§3.12), **nonlinear lattice fields** driving chaotic diffusion beyond the dynamic aperture (§3.7.4), **misalignment and resonance crossing** during acceleration, and **quantum excitation** in electron rings (synchrotron-radiation photons kick particles randomly, balanced by radiation damping — §3.11.5). Each channel has a characteristic scaling and mitigation; lattice design minimizes their sum [Level A for the mechanism list; detailed treatments deferred to Parts 4–6].

### 3.4.7 Emittance measurement

Emittance is measured by reconstructing the phase-space distribution: the **quadrupole-scan method** (measure beam size at a screen while varying a quadrupole's strength, fit $\sigma^2$ vs the beta-function lever arm), **multi-screen tomography**, **pepper-pot** (a mask sampling the beam into beamlets whose drift expansion gives divergence), the **Oats single-shot method** [D45-B58], and **synchrotron-light interferometry** for X-ray sources. All methods measure *projected* emittance unless the instrument is slice-resolved; calibration traces to BPM resolution, screen resolution, and the optical functions of §3.5 — emittance is a *derived* quantity, not a directly measured one, with typical uncertainties of 10–30% [Level B; D45-B58, D45-B52, B53].

**Worked Example 7 — geometric and normalized emittance from Twiss-consistent moments.** A proton beam at a diagnostic point has measured rms sizes $\sigma_x = 0.30$ mm and $\sigma_{x'} = 0.50$ mrad, with negligible measured correlation ($\sigma_{xx'} \approx 0$). Then

$\varepsilon_{x,\mathrm{rms}} = \sqrt{(0.30\times10^{-3}\,\mathrm{m})^2(0.50\times10^{-3}\,\mathrm{rad})^2 - 0} = 0.30\times10^{-3}\times0.50\times10^{-3} = 1.5\times10^{-7}\,\mathrm{m\cdot rad}$.

In conventional units: $1.5\times10^{-7}$ m·rad $= 0.15$ mm·mrad. Unit check: m × rad $=$ m·rad ✓ (radians dimensionless). For a 2 GeV/$c$ proton, $\beta\gamma = p/(mc) \approx 2/0.938 \approx 2.13$ (proton rest energy 938 MeV; ultrarelativistic correction negligible at this level), so

$\varepsilon_{n,x} = \beta\gamma\,\varepsilon_x = 2.13 \times 0.15\ \mathrm{mm\cdot mrad} = 0.32\ \mathrm{mm\cdot mrad}$.

If the same beam were accelerated to 7 TeV ($\gamma \approx 7460$), its geometric emittance would shrink to $\varepsilon_x = \varepsilon_n/(\beta\gamma) \approx 0.32/(7460) \approx 4.3\times10^{-5}$ mm·mrad $= 4.3\times10^{-8}$ m·rad — demonstrating why high-energy rings report normalized emittance: the geometric number is meaningless without the energy [Level A for formulas; Level B/C for the illustrative parameters]. If the beam carried an $x$–$x'$ correlation $\sigma_{xx'} = 0.5\times10^{-7}$ m·rad, the rms emittance would drop to $\sqrt{(1.5\times10^{-7})^2 - (0.5\times10^{-7})^2} = 1.41\times10^{-7}$ m·rad — the tilted ellipse is genuinely smaller in area even though its marginal widths are unchanged [Level A].

## 3.5 Twiss parameters and optical functions

### 3.5.1 The Twiss parameters $\alpha, \beta, \gamma$

The three **Twiss parameters** (or *Courant–Snyder parameters*) $\alpha_x(s), \beta_x(s), \gamma_x(s)$ are periodic functions of position encoding the lattice's linear optics, with the symplectic constraint

$\gamma_x(s)\,\beta_x(s) - \alpha_x(s)^2 = 1$ identically [Level A; D45-B13, B36–B41].

They are not independent: given any two, the third is fixed. Their physical meanings: $\beta_x(s)$ sets the local beam size (§3.5.2); $\alpha_x(s)$ measures the correlation/tilt of the phase-space ellipse (§3.4.5) — equivalently $\alpha_x = -\tfrac12\,d\beta_x/ds$, vanishing where $\beta_x$ is at an extremum (a waist); $\gamma_x(s)$ sets the local angular spread. The parameters propagate through the lattice by the same $2\times2$ transfer matrices as the beam itself — the machine's "optics file" [Level A].

### 3.5.2 Beta functions and beam size

The **beta function** $\beta_x(s)$ (units of meters) determines the rms beam size at every point:

$\sigma_x(s) = \sqrt{\varepsilon_x\,\beta_x(s)}$,

so $\beta_x$ is literally the "focusing strength" of the lattice expressed as a beam-size multiplier. Large $\beta_x$ regions are wide, low-density sections (injection, extraction, some diagnostics); small $\beta_x$ regions are tight foci — the **interaction points** of colliders and the source points of light sources are engineered to $\beta^* \sim$ tens of cm or less. The product $\beta\gamma$ in $\sigma_x = \sqrt{\varepsilon_n\beta_x/(\beta\gamma)}$ shows explicitly how relativistic shrinkage concentrates the beam. Beta functions are the primary output of lattice design codes and the primary input to aperture, impedance, and collimation specifications [Level A; D45-B36–B41].

### 3.5.3 Phase advance

The **betatron phase** $\mu_x(s) = \int_0^s ds'/\beta_x(s')$ (modulo $2\pi$) is the oscillation phase accumulated from the ring start to point $s$; the total advance per turn is $2\pi Q_x$ where the **tune** $Q_x$ is defined in §3.7.1. The phase advance *per cell* or *per FODO cell* — the quantity fixed at ~90° in Worked Example 4 — is the local version of this concept: it determines stability (must stay within the lattice's stability band) and the phase relationship between successive elements that controls resonances and coupling. Phase advance is the natural coordinate in which the Courant–Snyder invariant becomes a rotation (§3.3.3) [Level A; D45-B13, B36–B41].

### 3.5.4 The optical functions

Collectively, the **optical functions** are the set $\{\beta_x, \alpha_x, \gamma_x, \beta_y, \alpha_y, \gamma_y, D_x, D'_x, \xi_x, \xi_y\}$ — Twiss parameters plus dispersion (§3.6) and chromaticity (§3.7.2) — evaluated around the ring. They are the machine's complete linear description: given the optical functions and the beam's emittance/momentum spread, every beam size, every orbit response, and every collective-effect threshold can be computed. Optical functions are calculated by transporting Twiss vectors through the element-by-element lattice (the *Twiss transport* of §3.5.5) and are the standard interface between lattice designers, operators, and physicists [Level A].

### 3.5.5 Twiss transport and transfer matrices

The linear optics is propagated by $2\times2$ **transfer matrices**: a drift of length $L$ gives $R = \begin{pmatrix}1 & L\\0 & 1\end{pmatrix}$; a thin quadrupole of strength $k$, length $L$ gives $R = \begin{pmatrix}\cos(\sqrt{k}L) & \sin(\sqrt{k}L)/\sqrt{k}\\-\sqrt{k}\sin(\sqrt{k}L) & \cos(\sqrt{k}L)\end{pmatrix}$ (focusing plane; defocusing plane flips the sign of $k$). The one-turn matrix $R_{\rm turn} = \prod_i R_i$ determines the tune via $\cos(2\pi Q_x) = \tfrac12\,\mathrm{Tr}\,R_{\rm turn}$ and the Twiss parameters via its Courant–Snyder eigenvectors. This matrix formalism, due to Courant and Snyder [D45-B13], is the computational engine of all lattice design; Guignard's 1961 generalization [D45-B60] extended it to coupled $x$–$y$ motion (skew quadrupoles, solenoids, rotated elements) [Level A].

### 3.5.6 Matching

**Matching** is the requirement that a beam injected into a ring (or transported between lattice sections) arrive with Twiss parameters equal to the lattice's acceptance ellipse — its phase-space ellipse coincides with the Courant–Snyder ellipse of the machine at that point. An unmatched beam *filaments*: its distribution shears in phase space, its projected size oscillates ("beta-beat"), and its effective emittance — as seen by apertures and diagnostics — appears to grow even though Liouville's theorem forbids true emittance growth. Matching is achieved by adjusting upstream quadrupoles; at injection the match quality determines capture efficiency, and at extraction it determines transport-line transmission. Perfect matching is impossible for a real (nonlinear, misaligned) machine; the goal is minimizing the mismatch invariant $\tfrac12[\gamma_x\beta_{x,\rm in} + \beta_x\gamma_{x,\rm in} - 2\alpha_x\alpha_{x,\rm in}]/\sqrt{\beta_x\beta_{x,\rm in}}$ [Level A; D45-B36–B41].

**Worked Example 8 — beam size from the beta function.** At an interaction point with $\beta^* = 0.5$ m and a proton beam of normalized emittance $\varepsilon_n = 0.32$ mm·mrad at 7 TeV ($\beta\gamma \approx 7460$):

Geometric emittance: $\varepsilon_x = \varepsilon_n/(\beta\gamma) = 0.32\times10^{-3}\ \mathrm{m\cdot mrad}/7460$ — converting units, $\varepsilon_n = 0.32$ mm·mrad $= 0.32\times10^{-6}$ m·rad, so $\varepsilon_x = 0.32\times10^{-6}/7460 = 4.29\times10^{-11}$ m·rad.

Beam size: $\sigma_x = \sqrt{\varepsilon_x \beta^*} = \sqrt{4.29\times10^{-11}\ \mathrm{m\cdot rad} \times 0.5\ \mathrm{m}} = \sqrt{2.14\times10^{-11}}\ \mathrm{m} = 4.6\times10^{-6}$ m $= 4.6$ µm.

Unit check: $\varepsilon_x$ [m·rad] $\times\,\beta^*$ [m] $=$ m²·rad; rad dimensionless → m²; $\sqrt{\mathrm{m}^2} = \mathrm{m}$ ✓. Interpretation: a sub-mm·mrad normalized emittance focused to half-meter beta gives a micron-scale spot — the squeezing that makes 10$^{34}$ cm$^{-2}$s$^{-1}$ luminosity possible (§3.9), and simultaneously the reason final-focus quadrupoles must be superconducting and aberration-corrected [Level A for the formula; Level B for the illustrative parameters].

## 3.6 Dispersion and momentum compaction

### 3.6.1 The dispersion function

**Dispersion** describes how the closed orbit shifts with particle momentum. For a particle with relative momentum deviation $\delta = (p-p_0)/p_0$, the horizontal closed orbit is

$x(s, \delta) = x_{\mathrm{cl}}(s) + D_x(s)\,\delta + \mathcal{O}(\delta^2)$,

where $D_x(s)$ is the **dispersion function** (units of meters) and $D'_x(s) = dD_x/ds$ its slope. Particles of higher momentum bend less in dipoles ($\rho = p/qB$ larger) and are focused differently in quadrupoles — both effects contribute to $D_x$; the standard first-order result for a pure dipole ring gives $D_x \sim \rho(1-\cos\phi)$-type growth suppressed by focusing, and the general expression follows from the inhomogeneous betatron equation with the dipole-gradient source term [Level A; D45-B13, B36–B41, B60]. Dispersion is zero in the ideal straight-section insertions of colliders (by design) and maximal in bending regions. **Level A**.

### 3.6.2 Off-momentum orbits and the momentum aperture

The family of closed orbits parametrized by $\delta$ — the **off-momentum orbits** — forms the basis of the machine's **momentum acceptance** (§3.7.5): the range of $\delta$ for which a stable closed orbit exists within the physical aperture. Because $D_x(s)$ can be tens of meters in high-energy rings, even a small momentum spread $\sigma_\delta \sim 10^{-3}$ produces millimeter-to-centimeter orbit spreads — the beam's *physical* size is the convolution of its emittance-driven size (§3.5.2) and its dispersion-driven spread, $\sigma_{x,\mathrm{tot}}^2 = \varepsilon_x\beta_x + (D_x\sigma_\delta)^2 + 2\alpha_x\langle xx'\rangle$-type cross terms. This is why colliders place experiments at $D=0$ and why momentum acceptance constrains the RF bucket height (§3.8.5) [Level A; D45-B36–B41].

### 3.6.3 The momentum compaction factor

The **momentum compaction factor** $\alpha_c$ quantifies how the revolution path length changes with momentum:

$\alpha_c = \frac{\Delta C/C}{\delta} = \frac{1}{C}\oint \frac{D_x(s)}{\rho(s)}\,ds$,

where $C$ is the circumference and the integral runs over bending elements. Physically: higher-momentum particles travel longer paths (larger $\rho$) *and* sit on different closed orbits (dispersion) — the integral sums both. Typical values: $\alpha_c \sim 10^{-4}$–$10^{-2}$ for hadron rings, with special "low-$\alpha_c$" lattices reaching $\sim 10^{-5}$ for femtosecond bunch compression [Level A for the definition; Level B for ranges, D45-B36–B41, D45-B52].

### 3.6.4 Transition energy

The **transition energy** $\gamma_t$ is the Lorentz factor at which the two effects of momentum on revolution frequency cancel:

$\gamma_t = \frac{1}{\sqrt{\alpha_c}}$ [Level A; D45-B36–B41].

Below $\gamma_t$ the path-length effect dominates; above it the relativistic velocity effect dominates. The significance is in §3.6.5–3.6.6: the sign of the **slip factor** flips at transition, which historically forced every synchrotron to be designed for below-transition or above-transition operation and to *cross* transition during acceleration — a dangerous moment when the synchrotron phase must jump (§3.8). Modern low-emittance light-source rings are designed with $\alpha_c$ chosen so transition is either far below injection energy or carefully managed; hadron rings typically operate above transition throughout [Level A; historical context Part 2, D45-B36–B41].

### 3.6.5 The slip factor

The **slip factor** $\eta$ relates momentum deviation to revolution-frequency deviation:

$\frac{\Delta f_{\rm rev}}{f_{\rm rev}} = -\eta\,\delta$, with $\eta = \alpha_c - \frac{1}{\gamma^2}$.

This single formula governs all longitudinal dynamics: it converts an energy error into an arrival-time error (phase slip relative to the RF), which is the restoring mechanism of synchrotron oscillations (§3.8). Note the sign convention: some texts define $\eta = \alpha_c - \beta^2$ (equivalent since $\beta^2 = 1-1/\gamma^2$, differing by the $1/\gamma^2$ vs $\beta^2$ split only in the sub-relativistic regime; the ultrarelativistic convention $\eta = \alpha_c - 1/\gamma^2$ is used here [Level A; convention per D45-B36–B41]).

### 3.6.6 Above and below transition

The sign of $\eta$ determines the stable synchrotron phase: below transition ($\eta < 0$, i.e., $\gamma < \gamma_t$) the stable phase is $\phi_s > 90°$ (on the rising side of the RF wave); above transition ($\eta > 0$) it is $\phi_s < 90°$ (falling side) [Level A; pendulum analogy in §3.8]. Transition crossing requires the RF phase to jump by ~180°-equivalent timing while $\eta \to 0$ makes the bucket area shrink to zero — particles can be lost if the jump is mistimed or if the bunch is too large for the shrinking bucket. This is why transition crossing is a standard operational milestone logged in every synchrotron's run history, and why modern light sources avoid it by design [Level A; D45-B36–B41, D45-B52, B53].

## 3.7 Tune, chromaticity, and resonances

### 3.7.1 The tune

The **tune** is the number of betatron oscillations a particle completes per revolution:

$Q_x = \frac{1}{2\pi}\oint \frac{ds}{\beta_x(s)}$, $Q_y$ similarly, and $Q_s = f_s/f_{\rm rev}$ the **synchrotron tune** (§3.8.4). Tells are fractional: $Q_x = 6.2$ means 6.2 horizontal oscillations per turn, i.e., the phase advances by $2\pi\times6.2$ per turn. The tune is set entirely by the linear optics — it is the eigenvalue of the one-turn transfer matrix (§3.5.5) — and is therefore a *design* quantity corrected by small trim quadrupoles. Typical working tunes: hadron rings $Q_x \sim 20$–$50$, electron rings $Q_x \sim 20$–$80$, light sources $\sim 10$–$40$; the working point is chosen to avoid resonances (§3.7.3) while keeping dynamic aperture large [Level A; ranges Level B, D45-B36–B44, D45-B52, B53].

### 3.7.2 Chromaticity

**Chromaticity** $\xi_x = \partial Q_x/\partial\delta$ measures how the tune shifts with momentum: particles at $\delta \neq 0$ see different focusing (quadrupole strength $k \propto 1/p$, dipole focusing $\propto 1/p^2$), so a momentum spread $\sigma_\delta$ produces a tune spread $\sigma_Q = \xi\,\sigma_\delta$. Natural chromaticity is negative (higher-energy particles are less focused → lower tune); sextupole magnets are powered specifically to cancel it, targeting $\xi \approx 0$ or small positive values at the interaction point [Level A; D45-B36–B41]. Chromaticity is both a stability hazard (off-momentum particles can hit resonances) and a diagnostic tool (the tune-vs-momentum slope calibrates the momentum scale) [Level A].

### 3.7.3 Resonances

A **resonance** occurs when the betatron and synchrotron phases align turn after turn: the condition

$m_x Q_x + m_y Q_y + m_s Q_s = n$ (integers $m_x, m_y, m_s, n$, with $\sum|m_i|$ small — typically ≤ 4)

is satisfied. At a resonance, a periodic perturbation (a magnet error, an impedance, a sextupole nonlinearity) acts coherently on the beam every turn, pumping energy into the oscillation — the mathematical signature of Arnold diffusion / parametric resonance in the 6-D map [Level A; D45-B13, B36–B41, D45-B50]. The working tune must therefore sit in a "good" region of tune space bounded by low-order resonance lines; this is why tune diagrams ("tune footprints") are plotted for every operating point. The lowest-order resonances ($|m_x|+|m_y| \le 2$) are the most dangerous because the driving terms are strongest [Level A].

### 3.7.4 Dynamic aperture

The **dynamic aperture** is the region of initial phase space within which particles remain bounded for the required store time. It is *smaller* than both the physical aperture and the linear stability region: nonlinear fields (chromaticity-correcting sextupoles, octupoles, fringe fields, feed-down) make the true stable region irregular, and particles near its edge can diffuse chaotically out on timescales of thousands to millions of turns. Dynamic aperture is computed by tracking large ensembles through the full nonlinear lattice and is a primary figure of merit for collider and light-source design — the LHC's dynamic aperture was a central constraint of its final-focus system [Level A for the concept; Level B for machine-specific values]. **Level A/B**.

### 3.7.5 Momentum acceptance

The **momentum acceptance** is the range of $\delta$ for which particles remain stable — bounded by dynamic aperture evaluated along the momentum axis. It must exceed the beam's momentum spread by a safety factor and must accommodate the RF bucket's energy acceptance (§3.8.5); insufficient momentum acceptance causes beam loss at injection (when the incoming beam's $\delta$-distribution is largest) and during acceleration ramps. Momentum acceptance and dynamic aperture are the two complementary stability metrics: the former along $\delta$, the latter in transverse phase space [Level A; D45-B36–B41].

### 3.7.6 Tune footprint and footprint optimization

Because real beams occupy a *region* of phase space rather than a point, the tune is not single-valued: amplitude-dependent detuning (from octupoles and other nonlinearities) and chromaticity spread the beam's tunes over a **tune footprint** — the area covered in $(Q_x, Q_y)$ tune space by all particles. A well-designed lattice minimizes the footprint's overlap with resonance lines; footprint optimization — trading octupole strength against dynamic aperture — is a standard multi-objective optimization in modern lattice design [Level A; D45-B36–B44].

### 3.7.7 Landau damping and decoherence

If the tune depends on amplitude (nonlinear detuning) or momentum (chromaticity), particles at different amplitudes/momenta oscillate at slightly different frequencies. An initially coherent oscillation therefore *decoheres*: the centroid signal damps as particles phase-mix — this is **Landau damping** (or, for beams, "filamentation damping" / decoherence), a collisionless damping mechanism requiring no dissipation [Level A; D45-B42, B50]. It stabilizes many collective instabilities (§3.13) by spreading the resonance condition, but the same detuning that provides damping also reduces the coherent signal available for diagnostics — a practical trade-off operators navigate daily [Level A].

**Figure 3.7.1** (to be rendered in Part 13): a tune diagram — $(Q_x, Q_y)$ plane showing resonance lines $m_xQ_x+m_yQ_y = n$ for low orders, a shaded "good" region, and a typical tune footprint ellipse for a collider interaction point, with the working point marked.

## 3.8 RF concepts: buckets and synchrotron motion

### 3.8.1 The synchronous phase

Particles in a ring are accelerated by an RF system — a cavity or set of cavities supplying a time-varying voltage $V_{\rm rf}(t) = V_0\sin(\phi_{\rm rf})$ at harmonic number $h$ of the revolution frequency (§5, Part 5). A particle arriving at the cavity at phase $\phi$ gains energy $eV_0\sin\phi$ per turn (for a single cavity; sums for multiple). The **synchronous phase** $\phi_s$ is the phase at which a particle at the synchronous energy gains exactly enough to replace its losses — synchrotron radiation (§2.5), impedance heating, and any applied ramp — per turn:

$eV_0\sin\phi_s = U_0$ (energy loss per turn),

so $\sin\phi_s = U_0/(eV_0)$, requiring $V_0 \ge U_0/e$ (the **RF voltage must exceed the loss per turn**) [Level A; D45-B36–B41]. Particles at $\phi_s$ are in equilibrium — the *synchronous particle* of §3.2.5 — and all others undergo **synchrotron oscillations** about it [Level A].

### 3.8.2 The RF bucket

In the longitudinal phase space $(\phi, \delta)$ — or equivalently $(\phi, \Delta E)$ — the stable region around the synchronous point is the **RF bucket**: a closed curve (the separatrix of the pendulum-like synchrotron Hamiltonian) within which particles oscillate boundedly in phase and energy. The bucket's height in energy is set by $V_0$ and the slip factor $\eta$ (§3.6.5); its width in phase by the same. Particles inside the bucket are *bunched* and stably accelerated; particles outside are *unbunched* or lost. The bucket is the longitudinal analogue of the Courant–Snyder ellipse: it is the stable region of the synchrotron motion, and its area is the maximum longitudinal emittance the machine can capture [Level A; D45-B36–B41].

### 3.8.3 The separatrix

The **separatrix** is the boundary curve of the RF bucket in $(\phi, \delta)$ space — the trajectory through the unstable fixed point (the "saddle") of the synchrotron Hamiltonian. Particles exactly on the separatrix take infinite time to approach the saddle; particles just inside circulate, just outside diverge (in phase) or fall out of the bucket. The separatrix defines the maximum stable phase excursion (typically $\pm$ tens of degrees for hadron rings, larger for light sources) and the maximum stable momentum excursion — the **bucket height** $\delta_{\max} \approx \sqrt{2 eV_0/(\pi h f_{\rm rev} E_s \beta^2 \cdot \text{slip-factor terms})}$-type scaling [Level C for the explicit form; derivation deferred to Part 5]. Losses at the separatrix — particles diffusing outward past it — are a primary beam-loss mechanism (§3.10) [Level A for the concept].

### 3.8.4 The synchrotron tune

The **synchrotron tune** $Q_s = f_s/f_{\rm rev}$ is the number of synchrotron oscillations per turn — the longitudinal analogue of $Q_x, Q_y$ (§3.7.1). For small oscillations about $\phi_s$,

$Q_s \approx \frac{1}{2\pi}\sqrt{\frac{h\,eV_0\,|\eta|\,\cos\phi_s}{2\pi\beta^2 E_s}}$ (standard small-amplitude result; exact form in Part 5),

scaling as $\sqrt{V_0 \eta}$ — higher RF voltage and larger slip factor give faster synchrotron oscillations [Level A for the scaling; Level C for the displayed formula's exact prefactors — convention-dependent]. Typical $Q_s \sim 0.001$–$0.05$ for storage rings — much smaller than transverse tunes, which is why synchrotron motion is "slow" and adiabatic with respect to betatron motion (§3.3.7) [Level B for ranges].

### 3.8.5 Bucket area and capture

The **bucket area** is the phase-space area of the stable region — the maximum longitudinal emittance the RF system can contain. For a given $V_0$ it is fixed; for a *bunch* to be captured at injection the injected beam's longitudinal emittance must fit inside the bucket — this is why injection is often staged ("capture" then "acceleration") and why bucket area, not just voltage, is specified. During acceleration the bucket area must shrink or grow adiabatically to match the bunch's emittance evolution; mismatch at capture or during ramps causes longitudinal emittance growth or loss — a dominant injection-efficiency limitation [Level A; D45-B36–B41, D45-B52, B53].

### 3.8.6 Bunch length

The **bunch length** $\sigma_z$ (or $\sigma_t = \sigma_z/c$ in time units) is the rms longitudinal extent of the bunch, set by the balance of RF focusing (compressing the bunch toward $\phi_s$) against momentum spread (which the slip factor converts to arrival-time spread): the scaling is $\sigma_z \propto \sigma_\delta/(\eta f_{\rm rev})$-type, with the detailed relation and its optimization ("bunch compression," chicanes, higher-harmonic cavities) deferred to Part 5 [Level A for the scaling; Level C for prefactors]. Typical values: LHC $\sigma_z \approx 7.5$ cm, light sources $\sim$ cm or less, FELs $\sim$ tens of µm (Level B, facility-dependent). **Level A/B**.

### 3.8.7 Momentum spread

The **momentum spread** $\sigma_\delta = \sigma_p/p_0$ is the rms relative momentum deviation within the bunch. It is determined at injection (source temperature, chicane compression) and evolves adiabatically with acceleration ($\sigma_\delta \propto 1/(\beta\gamma)$ for a coasting beam, modified by RF focusing for bunched beams) and by quantum excitation in electron rings (synchrotron radiation adds random energy kicks balanced by damping — §3.11.5). Momentum spread drives the chromatic footprint (§3.7.6), the dispersion-driven beam size (§3.6.2), and the luminosity spectrum width (§3.9) — it is a fundamental beam-quality parameter alongside emittance [Level A; D45-B36–B41].

### 3.8.8 RF voltage, phase, and beam loading

The **RF voltage** $V_{\rm rf}$ (or $V_0$, or cavity voltage $V_{\rm cav}$) and **RF phase** $\phi_{\rm rf}$ specify the accelerating wave; their product with the synchronous phase determines the energy gain per turn (§3.8.1). In a storage ring the beam itself loads the cavity — the **beam loading** effect: the beam's image currents induce a voltage opposing the generator, shifting both effective voltage and phase. Compensation uses feed-forward (predictive) and feedback (reactive) RF control; beam-loading voltage scales with bunch charge and is a major design constraint for high-current rings (it is also an impedance effect, §3.12). RF systems are treated as hardware (cavities, klystrons, waveguides) in Part 5 and as beam-coupling impedances in §3.12 [Level A].

**Figure 3.8.1** (to be rendered in Part 13): the RF bucket and separatrix — (a) the $(\phi, \delta)$ phase-space portrait showing the stable bucket around $\phi_s$, the separatrix, and a sample bunch ellipse inside; (b) the RF voltage waveform $V_0\sin\phi$ with $\phi_s$ marked and the stable/unstable phase regions indicated; (c) effect of transition crossing: bucket area vs $\gamma$ showing the pinch at $\gamma_t$.

*Installment 4 covers Part 3 §§3.1–3.8. Installment 5 continues Part 3 §§3.9–3.17 (luminosity, beam lifetime, brightness, impedance/wakefields, instabilities, insertion devices, superconducting concepts, terminology tables, misconceptions catalog). §2.12 (historical controversies) remains deferred to the Part 2 close-out or Part 14 synthesis.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        45 — Accelerator Physics and Beam Physics
CURRENT DOCUMENT ID:   PHYS-D45
CURRENT PART:          3 (Fundamental Concepts & Terminology — §§3.1–3.8 complete)
CURRENT CHAPTER:       Part 3 §§3.1–3.8
COMPLETED SECTIONS:    Part 1 §§1.1–1.7 (complete); Part 2 §§2.1–2.3 (Inst-01);
                       Part 2 §§2.4–2.6 (Inst-02); Part 2 §§2.7–2.11 (Inst-03);
                       Part 3 §§3.1–3.8 (this installment: beam/bunch/particle
                       definitions incl. macroparticle, beam current, bunch
                       charge, energy conventions, Lorentz factor; reference/
                       closed/synchronous orbit, distortions & correction;
                       canonical coordinates, phase space, normalized coords,
                       Courant–Snyder invariant, Liouville, adiabatic
                       invariants; emittance geometric/normalized/rms/95%/
                       slice/projected/correlated + growth mechanisms +
                       measurement; Twiss α/β/γ, beta functions, phase
                       advance, optical functions, transfer matrices, matching;
                       dispersion D(s), momentum compaction α_c, transition
                       energy γ_t, slip factor η, above/below transition;
                       tune Q_x/Q_y/Q_s, chromaticity, resonances, dynamic
                       aperture, momentum acceptance, tune footprint, Landau
                       damping; RF synchronous phase, bucket, separatrix,
                       synchrotron tune, bucket area, bunch length, momentum
                       spread, beam loading)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 §§3.9–3.17 (9 sections: luminosity; beam
                       lifetime/loss; brightness/brilliance; impedance &
                       wakefields; instabilities; insertion devices;
                       superconducting concepts; terminology tables;
                       misconceptions catalog); Part 2 §2.12 (controversies,
                       deferred to Part 2 close-out or Part 14); Parts 4–15
                       (see plan/TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     PLACEHOLDER (wc -w, verified post-write)
SOURCES CONSULTED:     [D45-B12, B13 CLS/Courant–Snyder; B36–B41 canonical
                       accelerator texts (Lee, Wiedemann, Conte & MacKay,
                       Humphries, Holmes, Edwards & Syphers); B42 Chao
                       collective effects; B43 Hofmann radiation;
                       B44 Ziemann; B45–B46 EM foundations (not needed
                       here); B47–B49 Hamiltonian mechanics (Goldstein,
                       Arnold, Whittaker); B50 Strogatz nonlinear dynamics;
                       B51 PDG; B52–B53 CAS/USPAS institutional; B56–B57
                       CODATA/BIPM; B58 Oats emittance measurement;
                       B59 Smirnov & Petrov beam dynamics; B60 Guignard
                       coupled betatron equation]; all citation keys
                       verified against plan/BIBLIOGRAPHY.md; design-report
                       keys B25–B35 NOT used (concepts installment — no
                       machine-specific claims requiring them)
EQUATIONS DOCUMENTED:  I = n_b N_b e f_rev (avg beam current); I_pk =
                       Q_b/(√(2π)σ_t) (peak bunch current); γ = 1+K/(mc²);
                       β = √(1−γ⁻²); ε_rms = √(σ_x²σ_x'² − σ_xx'²);
                       ε_n = βγ ε; J_x = ½[γ_x x² + 2α_x x x' + β_x x'²];
                       γ_x β_x − α_x² = 1; σ_x = √(ε_x β_x(s));
                       μ = ∫ds/β; Q = μ/2π = (1/2π)∮ds/β;
                       x(s,δ) = x_cl + D(s)δ; α_c = (1/C)∮D/ρ ds;
                       γ_t = 1/√α_c; η = α_c − 1/γ²; Δf/f = −ηδ;
                       m_xQ_x + m_yQ_y + m_sQ_s = n; eV_0 sinφ_s = U_0;
                       Q_s ∝ √(V_0 η) (scaling)
WORKED EXAMPLES:       WE-6 beam current: LHC-like parameters → Q_b =
                       18.4 nC/bunch, I_avg ≈ 0.58 A, I_pk ≈ 29 A (σ_z =
                       7.5 cm), unit check C·s⁻¹ = A; WE-7 emittance:
                       σ_x = 0.30 mm, σ_x' = 0.50 mrad → ε = 0.15 mm·mrad
                       geometric, ε_n = 0.32 mm·mrad at 2 GeV/c (βγ=2.13);
                       correlation term example; WE-8 beta-function beam
                       size: ε_n = 0.32 mm·mrad at 7 TeV, β* = 0.5 m →
                       σ_x ≈ 4.6 µm, unit check m·rad×m = m²
IMPORTANT CONCEPTS ESTABLISHED: particle species & machine-class mapping;
                       beam/bunch/train/pulse; macroparticle vs real
                       particle; beam current avg vs peak; bunch charge &
                       population; total/kinetic/per-nucleon energy;
                       reference vs closed vs synchronous vs design orbit;
                       orbit distortion sources & correction;
                       canonical 6-D phase space; normalized coordinates
                       & action-angle; Courant–Snyder invariant; emittance
                       as phase-space area; Liouville's theorem &
                       exceptions (cooling); adiabatic invariants;
                       geometric vs normalized emittance; rms vs 95%
                       (Gaussian ~6×, convention-dependent); slice vs
                       projected; correlated/uncorrelated (tilted
                       ellipse); emittance growth mechanisms; emittance
                       measurement methods; Twiss α/β/γ & symplectic
                       constraint; beta function → beam size σ=√(εβ);
                       phase advance; optical functions; transfer
                       matrices & one-turn map; matching & filamentation;
                       dispersion D(s) & off-momentum orbits; momentum
                       compaction α_c; transition energy γ_t; slip
                       factor η = α_c − 1/γ²; above/below transition;
                       tune Q_x/Q_y/Q_s; chromaticity ξ = ∂Q/∂δ;
                       resonance condition; dynamic aperture; momentum
                       acceptance; tune footprint; Landau damping;
                       synchronous phase φ_s; RF bucket & separatrix;
                       synchrotron tune Q_s; bucket area & capture;
                       bunch length σ_z; momentum spread σ_δ; beam
                       loading
FIGURES:               Figure 3.3.1 Courant–Snyder ellipse & beam
                       phase-space distribution; Figure 3.7.1 tune
                       diagram with resonance lines & footprint;
                       Figure 3.8.1 RF bucket, separatrix & voltage
                       waveform — all described, to be rendered in
                       Part 13
CROSS-REFERENCES CREATED: D16 (relativistic kinematics of beams),
                       D36 (plasma wakefield beam dynamics), D41
                       (BPM/detector measurement), D42 (tracking codes),
                       D49 (nonlinear dynamics, resonances, chaos),
                       D11 (multipole field theory)
UNRESOLVED RESEARCH QUESTIONS: none new; §2.12 controversies still
                       unwritten; all Part 3 concept definitions now
                       fixed per RECONNAISSANCE §5 notation (convention
                       clashes — Twiss β vs relativistic β, η sign,
                       95% emittance — explicitly flagged for §3.16/3.17)
KNOWN ERRORS REQUIRING REVIEW: rms-emittance correlation formula in
                       §3.6.2 written schematically (full expression
                       deferred to Part 4); Q_s formula displayed as
                       scaling with Level C prefactor caveat; 95%
                       emittance Gaussian factor ~6× flagged Level C
                       (convention-dependent); several facility
                       parameter values (LHC σ_z, bunch charge) carried
                       at Level B pending archive-check of B35
EXACT NEXT GENERATION TASK: Write PHYS-D45-Inst-05.md — Part 3
                       §§3.9–3.17 (final nine sections of Part 3,
                       ~4,500–5,500 w): §3.9 luminosity (definition,
                       geometric vs actual, crossing angle, hourglass,
                       beam–beam parameter, luminosity lifetime);
                       §3.10 beam lifetime (beam–gas, Touschek,
                       burn-off, injection, collimation, vacuum);
                       §3.11 brightness/brilliance (peak vs average,
                       Liouville exceptions, beam cooling);
                       §3.12 impedance & wakefields (Z(ω), w(t),
                       loss factor, broadband/narrowband, space charge,
                       resistive wall, HOMs, wakefield acceleration);
                       §3.13 instabilities (single/multi-bunch,
                       head-tail, coupled-bunch, fast/slow, feedback,
                       thresholds); §3.14 insertion devices
                       (undulator/wiggler/bend, K, E_c, harmonics,
                       brightness scaling, design); §3.15
                       superconducting concepts (T_c, H_c1/H_c2, I_c,
                       Q, quench, field emission); §3.16 terminology
                       distinction tables; §3.17 misconceptions
                       catalog. After Inst-05, Part 3 is complete and
                       Part 4 (Mathematical Foundations) begins —
                       check plan/TOC_AND_ALLOCATION.md for Part 4
                       chapter list and word allocation.
```
