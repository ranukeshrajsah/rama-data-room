---
title: "PHYSICS DOMAIN 36 — PLASMA PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D36
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 36
domain_title: Plasma Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,404 (this installment; measured via `wc -w`)"
completion_status: "IN PROGRESS — Installments 1–4 of 10 (see SESSION CONTINUITY RECORD)"
academic_level: "Graduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector/multivariable calculus; complex analysis; ODE/PDE theory;"
---
# PHYSICS DOMAIN 36 — PLASMA PHYSICS

```
DOCUMENT ID:            PHYS-D36
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          36
DOMAIN TITLE:           Plasma Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,404 (this installment; measured via `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installments 1–4 of 10 (see SESSION CONTINUITY RECORD)
ACADEMIC LEVEL:         Graduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/multivariable calculus; complex analysis; ODE/PDE theory;
                        Fourier analysis; probability theory; special functions
PRIMARY SUBJECTS:       Governing equations of plasma physics; single-particle motion;
                        collective modes; transport; confinement and fusion criteria
RELATED DOMAINS:        PHYS-D03 (math), D07 (stat mech), D08 (fluids), D11 (EM), D16 (SR),
                        D20 (QM), D31–35 (astrophysics), D42 (computational), D45 (accelerators)
MATHEMATICAL REQUIREMENTS: Tensor calculus; dispersion-relation formalism; asymptotic analysis
EXPERIMENTAL REQUIREMENTS: None assumed; experimental numbers cited where established
PRIMARY SOURCES:        Vlasov (1938); Landau (1946); Bernstein (1960); CGL (1956);
                        Kennel & Engelmann (1966); Braginskii (1965); Lawson (1957)
SECONDARY SOURCES:      Krall & Trivelpiece; Chen; Boyd & Sanderson; Gurnett & Bhattacharjee;
                        Fitzpatrick; Nicholson; Treumann & Baumjohann; Stix; Bittencourt;
                        Bellan; Hutchinson; Hazeltine & Waelbroeck; Hasegawa; Kulsrud; Spitzer;
                        Shkarofsky; Dendy; Swanson; Biskamp; Freidberg; Wesson
KNOWN LIMITATIONS:      Part 4 closed (§4.6 limitations/validity domains added);
                        Part 5 §§5.1–5.6 covered in compressed form — the equation catalog
                        (§5.6) is a summary table, not a derivation archive; Installments
                        5–10 pending
NEXT INSTALLMENT:       PHYS-D36-Inst-05.md (Part 6 §§6.1–6.3: model hierarchy + kinetic/fluid frameworks)
```

**Installment:** 04 · **Parts covered:** Part 4 closing subsection §4.6 (limitations/validity domains), Part 5 §§5.1–5.6 (Fundamental Laws, Principles & Equations, complete) · **Evidence classification:** claims carry Level A–E epistemic tags with `[D36-Bnn]` source keys per `plan/BIBLIOGRAPHY.md` and standards addendum S2.

---

# PART 4 (CONTINUED) — MATHEMATICAL FOUNDATIONS: CLOSING LIMITATIONS

## 4.6 Limitations, validity domains, and transition

The preceding five sections equipped the reader with the apparatus of Part 4. Before turning to the equations themselves in Part 5, it is worth being explicit about *where that apparatus is valid and where it fails* — because the central discipline of plasma theory is not deriving equations but knowing which ordering justifies them.

### 4.6.1 The ordering map: which equation is valid where

Every plasma model in this treatise occupies a region of parameter space defined by four small parameters: ε = ρ/L (gyroradius over gradient scale), ω/Ω_ci (frequency over ion cyclotron frequency), kρ_i (wavenumber times gyroradius), and ν/ω (collision frequency over wave frequency). The apparatus of §§4.1–4.5 supplies the formalism; the map below fixes the domains (Level A; src: [D36-B39], [D36-B47], [D36-B55]):

- **Full Vlasov–Maxwell–Poisson** is valid everywhere but is practically solvable only by PIC or by linearization about simple equilibria; it is required whenever ε ~ 1, kρ_e ~ 1, or the distribution function is far from Maxwellian (reconnection diffusion regions, beam-plasma systems, strong RF heating).
- **Gyrokinetic ordering** requires ε ≪ 1, ω/Ω_ci ≪ 1, k_⊥ρ_i arbitrary but k_⊥ρ_e ≪ 1 — it is the standard for tokamak microturbulence and neoclassical transport, but fails for electron-scale (ETG) physics without electron gyrokinetics and for fast-particle dynamics without extending the ordering.
- **Two-fluid** requires ω ≪ Ω_ci but allows k d_i ~ 1 and arbitrary collisionality through the closure; it is the model of reconnection outer regions, Hall-MHD transitions, and sheath physics.
- **Single-fluid MHD** (ideal or resistive) requires ω ≪ Ω_ci, kρ_i ≪ 1, and either collisional (Braginskii) or anisotropic-pressure (CGL) closure; it fails wherever current sheets thin below d_i or wherever kinetic resonances matter — i.e., precisely at reconnection sites, at the edge of confinement devices, and in all wave-particle damping physics.
- **Guiding-center single-particle** requires only ε ≪ 1 for the first invariant and ε² ≪ 1 for the second and third; it is valid for essentially all confined-fusion particle orbits but breaks at separatrix crossings (loss cone, stochastic layer) — the mathematical origin of neoclassical transport's collisionality regimes (§5.4.2).

The hierarchy is not a ladder of increasing accuracy but a set of *overlapping* approximations: two-fluid is not "more accurate" than gyrokinetic — it answers different questions. Gyrokinetic keeps the ion distribution function and drops electron gyromotion; two-fluid keeps both fluids' bulk dynamics and drops kinetic structure. Choosing between them is choosing which physics to retain, not which is "better" (Level A; src: [D36-B55], [D36-B39]).

### 4.6.2 Where the apparatus fails, and how failure is detected

Every ordering carries an error estimate, and the art of applied plasma theory is checking it. The characteristic failure signatures:

- **Ordering-parameter violation**: ρ/L ~ 1 occurs at shock fronts, at the separatrix of a diverted tokamak (where the gradient scale is the pedestal width, not the machine size), and in laser-produced plasmas at solid density — there the expansion parameter is O(1) and no truncated expansion converges usefully (Level A; src: [D36-B63]).
- **Non-adiabatic orbit regions**: where ∇B/B varies on a Larmor-radius scale, or where field lines are stochastic, the adiabatic invariants of §4.2.1 cease to be conserved and the guiding-center expansion breaks — this is the domain of nonlocal transport and of "anomalous" behavior that fluid closures cannot capture (Level B; src: [D36-B55], [D36-B57]).
- **Chapman–Enskog breakdown**: the collisional closure of §4.2.3 requires ν_ii τ ≫ 1 in the appropriate sense; in hot fusion cores ν_ii τ ~ 10²–10³, marginally collisional, and the Braginskii coefficients acquire order-unity corrections that are themselves model-dependent — the origin of the factor-of-two-level uncertainties in classical transport predictions (Level A–B; src: [D36-B19], [D36-B36]).
- **WKB turning points and mode conversion**: the ray-tracing formalism of §4.4 diverges where k → 0 or where two dispersion branches approach degeneracy; heating and current-drive modeling must switch to full-wave solvers or uniform asymptotics at exactly these locations (§4.3.4) (Level A; src: [D36-B50]).
- **Linearization failure**: the f = f₀ + f₁ expansion of §4.4.3 requires |f₁| ≪ f₀; large-amplitude waves, coherent structures, and driven systems (RF waves, beam-driven modes) violate it, requiring quasilinear or fully nonlinear treatment (§4.4.6, §6.2.4) (Level A; src: [D36-B18], [D36-B42]).

A further, subtler failure mode deserves note: **closure failure inside the ordering**. Even when the ordering parameters are small, a fluid model can fail because the assumed closure — isothermal, adiabatic, CGL, Braginskii — does not match the actual kinetic response. The classic example is the firehose and mirror instabilities: an anisotropic pressure tensor p_⊥ ≠ p_∥ is perfectly legal in two-fluid and CGL-MHD orderings, but the *sign* of the anisotropy determines stability, and a closure that assumes isotropy misses the instability entirely. Similarly, the assumption of a single temperature T_s for each species fails in RF-heated or beam-driven plasmas where the distribution is a bi-Maxwellian or a slowing-down distribution (§3.2.2); the moment equations are still correct, but the constitutive relations derived from a Maxwellian are not (Level A; src: [D36-B39], [D36-B55]).

The practical lesson — and the justification for the rest of the treatise — is that *every equation in Part 5 must be read together with its ordering*. The equation ∇·**j** = 0 is exact only in steady state; the induction equation is ideal only when S ≫ 1; the Vlasov equation is collisionless only when Λ ≫ 1 and ντ ≪ 1. Plasma physics is the art of knowing which approximation is holding and what it costs (Level A; src: [D36-B39], [D36-B42]).

### 4.6.3 Synthesis and transition

Part 4's apparatus is now complete: coordinates (§4.1), orderings (§4.2), spectral methods (§4.3), distribution-function calculus (§4.4), and numerics (§4.5), with the worked example of §4.5.6 demonstrating the full chain from Z(ζ) to a measurable dispersion relation. Part 5 now states the governing equations themselves — Maxwell, Vlasov, two-fluid, MHD, gyrokinetic — derives the characteristic frequencies and speeds that organize their solutions, catalogs the transport constitutive relations, and states the confinement and fusion criteria that make the whole enterprise quantitatively testable. Every equation will be given with its symbols, units, and the ordering under which it was derived — the discipline established here.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

Part 5 collects the equations that constitute plasma physics as a quantitative discipline. Unlike Part 4 — which developed the *methods* for obtaining equations — Part 5 states the equations themselves: the kinetic, fluid, and magnetohydrodynamic descriptions of a plasma (§5.1); the single-particle equations from which all drift and invariant physics descends (§5.2); the collective-mode dispersion relations that organize wave theory (§5.3); the transport constitutive relations that connect microphysics to confinement (§5.4); the fusion and equilibrium criteria that make the equations predictive (§5.5); and finally a catalog form of the whole set (§5.6). The equations are grouped not by derivation order but by the ordering parameter that justifies each: the reader should treat each equation as inseparable from the small parameters of §4.2.3 and the validity map of §4.6.1.

## 5.1 Governing equations of plasma physics

### 5.1.1 Maxwell's equations in plasma media

The electromagnetic backbone is unchanged from vacuum electromagnetism — plasma is a *medium*, and its effect enters through the sources and constitutive relations, not through modification of Maxwell's equations themselves:

∇·**E** = ρ/ε₀ = (1/ε₀)Σ_s q_s ∫f_s d³v,   ∇·**B** = 0,
∇×**E** = −∂**B**/∂t,   ∇×**B** = μ₀**j** + μ₀ε₀ ∂**E**/∂t,

with **j** = Σ_s q_s ∫**v** f_s d³v + polarization/magnetization currents if the medium response is separated out. The plasma enters through the species distribution functions f_s, which are determined by the Vlasov equation (§5.1.2), and through the **constitutive relations** that express the medium response: in the cold-plasma limit each species contributes a susceptibility tensor, and the total response is the **dielectric tensor** ε(ω,**k**) relating **D** = ε₀**E** + **P** to **E**, with **P** = ε₀(ε − I)·**E** the polarization. In a magnetized plasma ε is a full 3×3 tensor with distinct parallel and perpendicular responses — the Appleton–Hartree generalization of the ionospheric dielectric function — and its elements are computed from the Vlasov susceptibility (§5.3.3) (Level A; src: [D36-B50], [D36-B51]).

The quasineutral approximation — neglecting ρ in ∇·**E** — is the single most-used simplification in plasma physics and is valid whenever the scale length L ≫ λ_D (§3.1.2): it eliminates the Poisson equation from the field system, so that **E** is determined by ∇×**E** = −∂**B**/∂t and the current constraint ∇·**j** = 0 rather than by charge density. Quasineutrality is what makes MHD and two-fluid descriptions possible: without it the electric field would be slaved to microscopic charge separation and no fluid closure could exist (Level A; src: [D36-B39], [D36-B47]).

Two further constitutive simplifications recur throughout plasma physics. First, the **displacement-current approximation**: the term μ₀ε₀∂**E**/∂t is negligible for frequencies ω ≪ c/λ where λ is the gradient scale — for fusion plasmas ω ~ 10⁸ rad/s and c/λ ~ 10⁸–10¹⁰ rad/s, so the displacement current is marginal in MHD but negligible in the low-frequency ordering ω ≪ Ω_ci; it must be retained for electromagnetic waves and for the plasma-frequency oscillations of §5.3.1. Second, the **cold-plasma approximation**: neglecting thermal motion (v_th → 0) turns the Vlasov susceptibility into the cold dielectric tensor of §5.3.3, valid when the phase velocity of the wave greatly exceeds the thermal speed — excellent for MHD waves, poor for Langmuir and Bernstein modes where thermal and resonant effects are the physics (Level A; src: [D36-B50], [D36-B51]).

### 5.1.2 The Vlasov equation

The exact kinetic description of a collisionless multi-species plasma is the coupled system

∂f_s/∂t + **v**·∇_**r** f_s + (q_s/m_s)(**E** + **v**×**B**)·∇_**v** f_s = Σ_{s'} C_{ss'}[f_s, f_{s'}],

self-consistently coupled to Maxwell's equations (§5.1.1) — the **Vlasov–Maxwell system**. The left side is the collisionless Boltzmann operator of §4.4.2; the right side contains the collision operators of §4.4.5, which may be set to zero for high-temperature fusion and space plasmas (ωτ ≫ 1, §3.4.4) or retained for collisional and weakly ionized systems. The equation is seven-dimensional (three space, three velocity, one time), time-reversible in its collisionless form, and possesses the conservation laws of particle number, momentum, and energy for each species — properties that make it the definitive test of any reduced description: every fluid model must be derivable from it via a controlled truncation of the moment hierarchy (§4.4.1) (Level A; src: [D36-B5], [D36-B42]).

### 5.1.3 Two-fluid equations

The two-fluid description treats electrons and ions as separate interpenetrating fluids, each obeying continuity, momentum, and energy equations obtained as the first three moments of the Vlasov equation (§4.4.1):

∂n_s/∂t + ∇·(n_s**u**_s) = 0,
mn_s(∂**u**_s/∂t + **u**_s·∇**u**_s) = −∇p_s + n_s q_s(**E** + **u**_s×**B**) − ∇·**π**_s + **R**_s,

with pressure tensor **P**_s = p_s **I** + **π**_s (scalar + viscous parts), and **R**_s the interspecies friction. The system requires closure: the pressure equation needs an equation of state — isothermal (p_s ∝ n_s T_s with T_s constant), adiabatic (p_s ∝ n_s^{γ_s}), or the double-adiabatic CGL form of §6.3.3 for anisotropic magnetized plasmas. The two-fluid equations retain electron inertia in principle (though often neglected for ω ≪ Ω_ce), capture charge-separation physics at scales ~d_i, and are the basis of Hall-MHD (§5.1.5) — their domain of validity is ω ≪ Ω_ci with arbitrary k d_i (Level A; src: [D36-B8], [D36-B39], [D36-B52]).

### 5.1.4 Single-fluid MHD equations

Single-fluid MHD follows when electron and ion dynamics merge on the timescales of interest — the **CGL ordering** of §4.2.3: ω ≪ Ω_ci, kρ_i ≪ 1, with the quasineutral constraint enforcing a single bulk velocity **u**. The equations are

continuity:   ∂ρ/∂t + ∇·(ρ**u**) = 0,
momentum:     ρ(∂**u**/∂t + **u**·∇**u**) = −∇p + **j**×**B** + ρ**g** − ∇·**Π**,
induction:    ∂**B**/∂t = ∇×(**u**×**B**) − ∇×(η**j**)   [ideal when η = 0],
energy:       (∂/∂t + **u**·∇)(p/ρ^γ) = heating − cooling terms,

supplemented by Ampère's law **j** = ∇×**B**/μ₀ and ∇·**B** = 0. The ideal-MHD subset (η = 0, **Π** = 0, scalar p) conserves magnetic flux through fluid elements — the frozen-in theorem of §4.1.3 — and supports the Alfvén, magnetosonic, and slow-mode waves of §5.3.4. Resistive MHD adds η**j** diffusion; viscous MHD adds **Π**. The momentum equation's force balance ∇p = **j**×**B** (+ρ**g** in self-gravitating contexts) is the static equilibrium condition analyzed in §5.5.5. Every term in the induction equation has a physical reading: **u**×**B** is flux advection, η∇²**B** is resistive diffusion — the ratio of the two is the Lundquist number S of §5.6.3 (Level A; src: [D36-B47], [D36-B8], [D36-B46]).

Two structural remarks complete the equation set. First, the momentum equation can be rewritten using **j**×**B** = −∇(B²/2μ₀) + (**B**·∇)**B**/μ₀ (§4.1.2): the Lorentz force is the sum of a magnetic-pressure gradient and a magnetic-tension term — the two restoring mechanisms that produce fast (pressure-dominated) and Alfvén (tension-dominated) waves respectively. Second, taking the curl of the momentum equation and combining with the induction equation yields the **vorticity equation** ∂**ω**/∂t = ∇×(**u**×**ω**) + ∇×(**j**×**B**/ρ) + viscous terms — the MHD analog of Helmholtz's equation, whose conservation of cross-helicity **u**·**B** and magnetic helicity **A**·**B** are the topological invariants that constrain dynamo action and relaxation (Level A; src: [D36-B47], [D36-B59]).

### 5.1.5 Hall MHD, resistive MHD, and electron MHD

Between two-fluid and single-fluid MHD sits **Hall MHD**, which retains the Hall term in the generalized Ohm's law while still treating the plasma as a single conducting fluid:

**E** + **u**×**B** = **j**×**B**/(ne) + η**j** + (∇p_e)/(ne) + ...

The **j**×**B**/(ne) term — the Hall term — decouples electron and ion motion at scales below the ion skin depth d_i = c/ω_pi, producing whistler-mediated dynamics, dispersive Alfvén waves, and fast reconnection rates. **Electron MHD** goes further: electrons are massless and carry all the current, ions form a stationary neutralizing background; the resulting equations govern magnetic-field evolution in electron-scale phenomena (collisionless reconnection diffusion regions, sawtooth crashes). The validity ladder is strict: Hall MHD requires ω ≪ Ω_ci but k d_i ~ O(1); electron MHD requires ω ≪ Ω_ci and neglects ion dynamics entirely (Level A; src: [D36-B39], [D36-B15], [D36-B51]).

### 5.1.6 The gyrokinetic equation

The gyrokinetic equation is the Vlasov equation reduced by the gyroaveraging of §4.3.3 under the ordering ε = ρ/L ≪ 1, ω/Ω_i ≪ 1, k_⊥ρ_i arbitrary but k_⊥ρ_e ≪ 1:

∂f̄/∂t + (**v**_∥**b** + **v**_D)·∇f̄ + (q/m)(**E**_∥ − μ∇_∥B)·∇_{v_∥}f̄ + **v̇**_∥∂f̄/∂v_∥ = C[f̄],

where f̄(**R**, v_∥, μ, t) is the gyroaveraged distribution function at fixed gyrocenter **R**, parallel velocity, and magnetic moment μ; **v**_D collects the drift velocities of §5.2; and the perpendicular dynamics enters only through the conserved μ and the E×B drift. The gyrokinetic equation eliminates the fast gyrophase — reducing a 6-D kinetic problem to 5-D phase space — while retaining finite-Larmor-radius effects (the J_0 factors of §4.3.3) and all the wave–particle resonances that matter for transport. It is the foundation of modern tokamak turbulence simulation (Level A; src: [D36-B55], [D36-B39]).

## 5.2 Single-particle motion equations

### 5.2.1 Lorentz force and guiding-center drifts

The fundamental equation is Newton's law for a charge q in the self-consistent fields,

m d**v**/dt = q(**E** + **v**×**B**),   d**r**/dt = **v**,

which is integrable in a uniform field (gyration plus uniform drift) and decomposes in a general field into a fast gyromotion about a **guiding center** plus slow drifts of that center. The guiding-center equations of §4.2.1 give the drift velocities to lowest order in ε:

**v**_∇B = (μ/(qB³)) **B**×∇B,   **v**_c = (m v_∥²/(qB³R_c²)) **R**_c×**B** — curvature,
**v**_E = **E**×**B**/B²,   **v**_pol = (m/qB²) d**E**_⊥/dt — polarization,
**v**_g = (m/qB²)(**g**×**B**) — gravitational, plus higher-order corrections.

The grad-B and curvature drifts are charge-dependent (ions and electrons drift oppositely), the E×B drift is charge-independent (all species drift together — it produces no current and does not separate species), and the polarization drift is proportional to mass and the *rate of change* of **E** — important only for fast transients like disruptions and reconnection onset (Level A; src: [D36-B47], [D36-B39]).

### 5.2.2 The three adiabatic invariants

Guiding-center motion conserves three actions to successive orders in ε: the **first invariant** μ = m v_⊥²/(2B) (magnetic moment — conservation of the flux through the gyromotion orbit), the **second invariant** J = ∮ m v_∥ dl (bounce action — conservation of parallel momentum flux between mirror points), and the **third invariant** Φ = ∮ **A**·d**l** (drift action — conservation of the flux enclosed by the drift orbit). Each is conserved to exponentially small order in ε away from separatrices, and each breaks down at a specific location: μ at sharp field gradients or wave-particle resonances, J at the mirror loss cone, Φ in stochastic magnetic fields — the breakdowns are not defects but the physical mechanisms of transport (§4.2.1, §5.4.2) (Level A; src: [D36-B47], [D36-B37]).

### 5.2.3 The drift catalogue

The full set of first-order guiding-center drifts, with their physical origin and scaling: **grad-B drift** v_∇B ~ v_⊥²/(ΩR_B) where R_B = B/|∇B| is the field-gradient scale — arises because the gyro-orbit samples stronger B on one side, producing a net force; **curvature drift** v_c ~ v_∥²/(ΩR_c) where R_c is the field-line curvature radius — the centripetal force of motion along a curved field line acts as an effective perpendicular force; **polarization drift** v_pol ~ (m/qB²)∂**E**_⊥/∂t — the inertia of particles displaced by a changing E-field; **∇E×B drift** and the **gravitational drift** v_g ~ g_⊥/Ω — relevant in magnetospheres and astrophysical plasmas. For an isotropic distribution the grad-B and curvature drifts have equal magnitude and add — their sum produces the vertical charge separation that drives the ambipolar electric field in mirror machines and the Pfirsch–Schlüter current in tokamaks (Level A; src: [D36-B47], [D36-B39], [D36-B57]).

### 5.2.4 Bounce and transit motion

In a mirror field, particles with pitch angle α satisfying sin²α > B_min/B_max are **trapped** and bounce between mirror points; those with smaller pitch angle are **passing** and transit the system. The bounce frequency ω_b ~ v_∥/(qR)·(pitch-angle factor) and transit frequency ω_t ~ v_∥/(qR) set the timescales for wave–particle resonance (ω − nω_b − lω_t = 0) and for neoclassical transport regimes — trapped particles carry the banana orbits of §5.4.2, passing particles carry the plateau regime (Level A; src: [D36-B47], [D36-B55]).

### 5.2.5 Canonical momentum conservation

In axisymmetric systems the toroidal angle ζ is ignorable, so the canonical toroidal momentum P_ζ = mR v_ζ + qψ_p(R,Z) is conserved — where ψ_p is the poloidal flux. This single conservation law is the basis of **bootstrap current**: trapped particles' canonical momentum conservation produces a net parallel current even without an applied electric field, and it underlies the neoclassical viscosity that determines tokamak rotation and transport (Level A; src: [D36-B48], [D36-B55]).

## 5.3 Collective mode equations

### 5.3.1 Plasma frequencies

The fundamental collective oscillation frequencies are set by charge-separation restoring forces: the **electron plasma frequency**

ω_pe = √(n_e e²/(ε₀ m_e)) ≈ 5.64×10⁴ √n_e[cm⁻³] rad/s,

the **ion plasma frequency** ω_pi = √(Σ_s n_s q_s²/(ε₀ m_s)) (for a single ion species ω_pi = ω_pe√(m_e/m_i)·√(Z·n_i/n_e) ≈ ω_pe/43 for hydrogen), and the **ion cyclotron frequency** Ω_ci = ZeB/m_i. These frequencies set the timescales of the hierarchy: ω_pe ~ 10¹¹–10¹² rad/s for fusion plasmas, ω_pi ~ 10⁹–10¹⁰ rad/s, Ω_ci ~ 10⁷–10⁸ rad/s — three decades separating electron kinetic, ion kinetic, and MHD timescales, which is why the model hierarchy of §4.6.1 exists at all (Level A; src: [D36-B38], [D36-B50]).

### 5.3.2 Debye shielding and Poisson–Boltzmann equilibrium

A test charge Q in a plasma attracts a shielding cloud of opposite charge within a few λ_D; the potential satisfies the **Poisson–Boltzmann equation**

∇²φ = −ρ/ε₀ = −(1/ε₀)Σ_s q_s n_s0 exp(−q_s φ/k_BT_s),

whose linearization about φ = 0 gives ∇²φ = φ/λ_D² — exponential shielding with the Debye length λ_D = √(ε₀k_BT_e/(n_e e²)) of §3.1.2. The derivation makes the physics explicit: each species responds to the potential with a Boltzmann factor n_s(φ) = n_s0 exp(−q_sφ/k_BT_s); expanding to first order in q_sφ/k_BT_s and summing over species gives ∇²φ = φ/λ_D² with 1/λ_D² = Σ_s n_s q_s²/(ε₀k_BT_s) — the Debye length is precisely the scale at which the thermal energy k_BT balances the electrostatic energy of charge separation. The nonlinear Poisson–Boltzmann equation governs sheaths (§4.2.4) and double layers; its solution for a wall at potential φ_w gives the sheath density and the Bohm criterion — the requirement that ions enter the sheath at the sound speed, derived by requiring the ion flux to remain finite as the ion density → 0 at the sheath edge (Level A; src: [D36-B39], [D36-B53]).

A numerical check fixes the scale: for the JET-like core of §4.5.6 (n_e = 5×10¹⁹ m⁻³, T_e = 3 keV = 4.806×10⁻¹⁶ J), λ_De = √(ε₀k_BT_e/(n_ee²)) = √(8.854×10⁻¹²·4.806×10⁻¹⁶/(5×10¹⁹·(1.602×10⁻¹⁹)²)) ≈ **58 µm** — the shielding length is four orders of magnitude below the device size (a ~ 1 m) and three orders below the ion gyroradius of §5.7 (ρ_i ~ 3.7 mm), which is why quasineutrality is an excellent approximation everywhere except in sheaths and double layers (Level A; computation; src: [D36-B39], [D36-B38]).

### 5.3.3 Dielectric tensor for magnetized plasma

In a uniform magnetized plasma the linear response is encoded in the **cold-plasma dielectric tensor**, written in Stix notation with elements

S = (R+L)/2,   D = (R−L)/2,   P = S − u²,   N² = P²/(S − u²) for propagation at angle θ to **B**,

where R = 1 − Σ_s ω_ps²/(ω(ω+ε_s Ω_s)), L = 1 − Σ_s ω_ps²/(ω(ω−ε_s Ω_s)), u = ω_ce/ω, and the wave equation N²**E** = (ε·**E**) gives the Appleton–Hartree dispersion relation for arbitrary propagation angle. The tensor structure — distinct responses parallel and perpendicular to **B** — is what produces birefringence, Faraday rotation, and the accessibility windows of heating schemes (§5.3.5). For warm plasmas the cold-tensor elements are replaced by the Vlasov susceptibility integrals of §4.4.3, which add Landau damping and kinetic corrections; the Z-function formalism of §4.4.4 is the working tool (Level A; src: [D36-B50], [D36-B51]).

### 5.3.4 Dispersion relations: the mode catalogue

The principal plasma wave modes, each a root of a dispersion relation derived from the appropriate ordering:

- **Langmuir (electron plasma) waves**: ω² ≈ ω_pe²(1 + 3k²λ_De²) for kλ_De ≪ 1 — Bohm–Gross; heavily Landau-damped near kλ_De ~ 1 (worked in §4.5.6) (Level A; src: [D36-B7], [D36-B50]).
- **Ion acoustic waves**: ω ≈ k c_s for kλ_D ≫ 1, with c_s = √((k_BT_e + 3k_BT_i)/m_i) the ion sound speed — require T_e ≫ T_i for weak damping (Level A; src: [D36-B50], [D36-B41]).
- **Alfvén waves**: ω = k_∥ v_A for the shear mode, ω² = k²v_A² for compressional, with v_A = B/√(μ₀ρ) the Alfvén speed; kinetic corrections give the kinetic-Alfvén-wave dispersion ω² = k_∥²v_A²(1 + k_⊥²ρ_s²) (Level A; src: [D36-B3], [D36-B50]).
- **Magnetosonic waves**: fast and slow branches from the cold-plasma dispersion relation; fast mode compresses **B**, slow mode compresses density (Level A; src: [D36-B50]).
- **Whistler waves**: ω ≈ k²d_e²Ω_ce/(1 + k²d_e²) for ω ≪ Ω_ce, right-hand circularly polarized — the mode that carries reconnection and magnetospheric wave energy (Level A; src: [D36-B50], [D36-B43]).
- **Bernstein modes**: electrostatic electron cyclotron harmonics ω ≈ nΩ_ce (n ≥ 1) — purely kinetic modes with no fluid analog, arising from the Bessel-function structure of §4.3.3 (Level A; src: [D36-B9], [D36-B50]).
- **Ion Bernstein and drift modes**: analogous ion-scale cyclotron harmonics and diamagnetic-drift modes — the microinstability spectrum of confined plasmas (Level A; src: [D36-B55], [D36-B57]).

### 5.3.5 Cutoffs, resonances, and accessibility

The cold-plasma dispersion relation has **cutoffs** (where N² → 0, wave reflects) and **resonances** (where N² → ∞, wave absorbs) at characteristic frequencies: R = 0 (R-cutoff, right-hand), L = 0 (L-cutoff, left-hand), S = 0 (plasma cutoff / upper-hybrid resonance ω_UH² = ω_pe² + Ω_ce²), and P = 0. For perpendicular propagation the extraordinary mode resonates at the upper-hybrid frequency; for parallel propagation the right-hand mode resonates at Ω_ce (cyclotron resonance) and the left-hand at Ω_ci. The **accessibility condition** — whether a wave launched at the edge can reach a resonance layer at the core — depends on the density and field profiles; this is the design constraint for ICRH, ECRH, and lower-hybrid current drive in tokamaks, computed by ray-tracing codes using the WKB formalism of §4.3.4 (Level A; src: [D36-B50], [D36-B55]).

## 5.4 Transport and constitutive equations

### 5.4.1 Braginskii transport coefficients

The classical transport coefficients of a collisional magnetized plasma were computed by Braginskii (1965) via Chapman–Enskog expansion of the Landau collision operator (§4.4.5). The parallel heat conduction κ_∥ ~ n k_B²T τ_e/m_e is enormous (electrons stream freely along **B**), while perpendicular conduction κ_⊥ ~ κ_∥/(Ω_e²τ_e²) is suppressed by the square of the magnetization parameter — the fundamental anisotropy of magnetized transport. Similarly, the perpendicular resistivity η_⊥ ~ η_∥/(1 + (Ω_eτ_e)²), the perpendicular viscosity is suppressed, and the parallel viscosity η_0 ~ n k_BT τ_i carries the Pfirsch–Schlüter return flow. Each coefficient is an integral over the Maxwellian with the Coulomb logarithm — computable but with the ordering caveats of §4.6.2 (Level A; src: [D36-B19], [D36-B36]).

The explicit Braginskii coefficients, in order-of-magnitude form for a hydrogenic plasma (Z = 1): parallel resistivity η_∥ = α_0 m_e ν_ei/(n_e e²) with α_0 ≈ 0.51 (the Spitzer correction); perpendicular resistivity η_⊥ = η_∥/(1 + (Ω_eτ_e)²)·(1 + small); parallel thermal conductivity κ_∥ ≈ 3.2 n_e k_B² T_e τ_e/m_e·(Z-dependent); perpendicular κ_⊥ = κ_∥/(1 + (Ω_eτ_e)²·something) — more precisely κ_⊥/κ_∥ ~ (Ω_eτ_e)⁻² for large magnetization; parallel viscosity η_0 ≈ 0.96 n_i k_B T_i τ_ii; perpendicular viscosity η_1 ≈ 0.73 n_i k_B T_i τ_ii/(Ω_iτ_ii)² — all suppressed by magnetization squared. The numerical prefactors (0.51, 3.2, 0.96, 0.73) are the Braginskii coefficients tabulated from the Landau-operator solution; they are convention-dependent at the ~20% level because different authors use different definitions of τ and different truncations of the moment hierarchy (Level A; src: [D36-B19]).

### 5.4.2 Neoclassical transport

In toroidal geometry the inhomogeneity of **B** along field lines (B ∝ 1/R) breaks the cylindrical symmetry assumed by Braginskii. Particles with small pitch angles execute **banana orbits** — excursions in poloidal angle between mirror points — and the collisional detrapping produces three transport regimes: the **banana regime** (collisionality low, transport ∝ ν_ii ε^{-3/2}), the **plateau regime** (intermediate), and the **Pfirsch–Schlüter regime** (high collisionality, transport enhanced by the toroidal geometry's inability to short out parallel gradients). Neoclassical coefficients are typically 10–100× larger than cylindrical estimates for the same plasma parameters — a real but still insufficient explanation for observed confinement, which requires anomalous transport (§5.4.3) (Level A; src: [D36-B55], [D36-B57]).

### 5.4.3 Anomalous transport

Observed energy and particle confinement times in tokamaks are 10–100× below neoclassical predictions — the deficit is **anomalous transport**, driven by microinstabilities (ion temperature gradient ITG, trapped-electron TEM, electron temperature gradient ETG) and macro-turbulence. The phenomenological description is a diffusion equation with anomalous diffusivities χ ~ 1 m²/s for heat and D ~ 0.1–1 m²/s for particles — empirical scalings, not derivable from first principles, whose saturation mechanism (zonal flows, streamers, nonlinear mode coupling) is an active research frontier (§4.6.2, Part 7 §7.3.4) (Level B–C; src: [D36-B55], [D36-B57]).

### 5.4.4 Spitzer resistivity and thermal conduction

The parallel electrical resistivity of a fully ionized plasma is the **Spitzer resistivity** η_∥ = m_e ν_ei/(n_e e²)·(correction factor ~0.51 for Z=1) — the collisional drag on the electron current. For typical tokamak parameters (T_e ~ 1–10 keV, n_e ~ 10¹⁹–10²⁰ m⁻³) η_∥ ~ 10⁻⁹–10⁻⁸ Ω·m — low but nonzero, and the basis of resistive MHD and of Ohmic heating (which self-limits at T_e ~ 1 keV because η_∥ ∝ T_e^{-3/2} falls as temperature rises). The parallel thermal conductivity κ_∥ ~ n_e k_B² T_e τ_e/m_e is so large that temperature gradients along field lines are nearly isothermal — the reason tokamak temperature profiles are set by perpendicular transport, not parallel (Level A; src: [D36-B36], [D36-B19]).

### 5.4.5 Viscosity and gyroviscosity

The viscosity tensor of a magnetized plasma is strongly anisotropic: the parallel viscosity η_0 ~ n k_B T_i τ_ii is large (ions stream along **B**), while perpendicular components are suppressed by (Ω_iτ_ii)². The **gyroviscous** terms — the parts of the viscosity tensor involving the ion gyroradius — are essential for MHD stability at finite β and for the bootstrap-current and rotation physics of §5.2.5; their correct inclusion in extended-MHD models is a standard subtlety in deriving dispersion relations for drift and kinetic-Alfvén waves (Level A; src: [D36-B19], [D36-B55]).

## 5.5 Fusion and confinement equations

### 5.5.1 The Lawson criterion and triple product

For a fusion reactor to produce net energy, the fusion power density must exceed the losses. The **Lawson criterion** (1957) states the minimum of the triple product nτT required for ignition: for D–T, nτT ≳ 3×10²¹ keV·s·m⁻³ (at T ~ 10–20 keV); for D–D the requirement is ~10–100× higher because of the lower reactivity. The physical content: fusion power ∝ n²⟨σv⟩, losses ∝ n/τ, so ignition requires nτT above a threshold set by the reactivity peak and the loss channels. The derivation is a power balance: fusion power density P_fus = n_D n_T ⟨σv⟩ E_fus/(1+δ_DT) (with δ_DT = 1 for identical particles, 0 otherwise; for 50-50 D-T the factor is 1/4 of n²⟨σv⟩E_fus), losses P_loss = 3n k_B T/τ_E (three degrees of freedom times thermal energy over confinement time), and bremsstrahlung losses P_B ∝ n² T^{1/2} Z_eff — setting P_fus = P_loss + P_B and solving for nτT gives the Lawson threshold. The reactivity ⟨σv⟩ peaks at T ~ 60–70 keV for D–T but the optimum for a reactor is T ~ 10–20 keV where ⟨σv⟩ is still rising steeply and bremsstrahlung is manageable; at T = 15 keV, ⟨σv⟩_DT ≈ 2×10⁻²² m³/s and the required nτT ~ 3×10²¹ keV·s·m⁻³ for Q = ∞ (ignition), ~1.5×10²¹ for Q = 10 (ITER's target) (Level A; src: [D36-B11], [D36-B23]).

Modern formulations use the **Q** (fusion power / input power) and **gain** (fusion energy / driver energy) figures of merit; ITER targets Q = 10, NIF achieved target gain > 1 in 2022 (Level A; src: [D36-B11], [D36-B23], [D36-B21]).

### 5.5.2 Beta limits and the Troyon limit

The plasma beta β = 2μ₀p/B² measures the ratio of thermal to magnetic pressure; the **Troyon limit** β_t ≲ 3.5%·(I_p/aB) (with I_p the plasma current in MA, a the minor radius in m, B the toroidal field in T) is the empirical stability boundary for tokamak operation — exceeding it triggers external kink modes and disruptions. The Troyon limit is not a fundamental bound but an empirical scaling of the kink-stability boundary, and it is routinely exceeded transiently in spherical tokamaks and in off-axis scenarios; it remains the design constraint for reactor-scale tokamaks (Level A; src: [D36-B48], [D36-B26]).

### 5.5.3 Energy confinement time scaling laws

The energy confinement time τ_E — the figure of merit for how well a device retains plasma energy — is empirically scaled as τ_E ∝ I_p^αI B_T^βP^γ n_e^δ R^ε with exponents determined by multi-machine regression. The standard tokamak scaling **IPB98(y,2)** gives τ_E^IPB98(y,2) ≈ 0.0562 I_p^0.93 B_T^0.15 P^-0.69 n_e^0.41 M^0.19 R^1.97 ε^0.58 a^0.31 (with I_p in MA, B_T in T, P in MW, n_e in 10¹⁹ m⁻³, R in m) — the basis for ITER performance predictions. These scalings are empirical, not derived, and their extrapolation to reactor scale is the central uncertainty of magnetic-fusion planning (Level A; src: [D36-B23], [D36-B74]).

### 5.5.4 ICF requirements: ρR, hot-spot pressure, and yield amplification

Inertial confinement requires the fuel to assemble at sufficient areal density ρR ≳ 0.3 g/cm² (for D–T) to trap alpha particles and achieve burn propagation, with hot-spot temperature T_hs ≳ 4–5 keV and pressure P_hs ≳ 100 Gbar for ignition. The physics is a Lawson criterion in different variables: the areal density ρR sets the alpha-particle range (a 3.5 MeV alpha has a range of ~0.03 g/cm² in compressed D–T, so ρR ≳ 0.3 g/cm² gives ~10 range lengths — enough to deposit most of the alpha energy in the fuel), the hot-spot pressure sets the burn rate through P ∝ ρ²⟨σv⟩, and the implosion velocity (~300–400 km/s for NIF-class designs) sets the achievable ρR through the adiabatic-compression relation. The **yield amplification** — fusion yield divided by driver energy — exceeds 1 only when the hot spot ignits and the surrounding cold fuel assembles symmetrically; NIF's 2022 result achieved target gain ~1.5–1.9 (fusion energy / laser energy on target) with capsule gain the relevant figure, while plant gain remains ≪ 1 (Level A; src: [D36-B21], [D36-B63]).

### 5.5.5 MHD equilibrium: ∇p = j×B + ρg

The static equilibrium condition of §5.1.4, ∇p = **j**×**B** (+ρ**g** when self-gravity matters), is the master equation of magnetic confinement. Taking the curl and using ∇·**B** = 0 gives ∇×(**j**×**B**) = ∇×∇p = 0 — the field and pressure must be consistent with a force-free or pressure-balanced state. For axisymmetric toroidal systems this reduces to the **Grad–Shafranov equation**

Δ*ψ ≡ R ∂/∂R[(1/R)∂ψ/∂R] + ∂²ψ/∂Z² = −μ₀R² dp/dψ − (1/μ₀)FF'(ψ),

an elliptic PDE for the poloidal flux ψ(R,Z) — the equation solved by every tokamak and stellarator equilibrium code. The equation's solutions give the nested flux surfaces, the Shafranov shift, and the safety factor q(ψ) = dΦ_tor/dΦ_pol that determines MHD stability (Level A; src: [D36-B46], [D36-B48]).

## 5.6 Equation catalog

### 5.6.1 Master equation table

The governing equations of plasma physics, with symbols, units, and validity domains:

| Equation | Form | Key symbols (units) | Validity domain |
|---|---|---|---|
| Vlasov | ∂f/∂t + v·∇_r f + (q/m)(E+v×B)·∇_v f = C[f] | f [m⁻⁶s³], C [s⁻¹] | ωτ ≫ 1 or collisional with C; all kρ |
| Maxwell (plasma) | ∇×E = −∂B/∂t; ∇×B = μ₀j + μ₀ε₀∂E/∂t | E [V/m], B [T], j [A/m²] | Always; quasineutral approx. when L ≫ λ_D |
| Two-fluid | continuity + momentum + energy per species | n [m⁻³], u [m/s], p [Pa] | ω ≪ Ω_ci; closure required |
| Ideal MHD | ∂ρ/∂t+∇·(ρu)=0; ρ Du/Dt = −∇p+j×B; ∂B/∂t=∇×(u×B) | ρ [kg/m³], u [m/s], B [T] | ω ≪ Ω_ci, kρ_i ≪ 1, S ≫ 1 |
| Resistive MHD | + η∇²B in induction | η [Ω·m] | + finite S; k d_i ≫ 1 |
| Hall MHD | + j×B/(ne) in Ohm's law | d_i = c/ω_pi [m] | ω ≪ Ω_ci, k d_i ~ 1 |
| Gyrokinetic | gyroaveraged Vlasov in (R,v_∥,μ) | f̄ [m⁻⁶s³·(normalized μ)], μ [J/T] | ε ≪ 1, ω ≪ Ω_i, k_⊥ρ_i arbitrary |
| Grad–Shafranov | Δ*ψ = −μ₀R²p' − FF'/μ₀ | ψ [Wb/rad], p [Pa] | Axisymmetric MHD equilibrium |
| Dispersion | D(k,ω) = 0 per mode | ω [rad/s], k [m⁻¹] | Per-mode ordering (§5.3.4) |

(Level A; src: [D36-B39], [D36-B47], [D36-B50], [D36-B55], [D36-B51].)

### 5.6.2 Limiting-case map: MHD ↔ two-fluid ↔ kinetic

The three descriptions are not alternatives but limits of one hierarchy. Taking ω/Ω_ci → 0 and kρ_i → 0 collapses Vlasov → two-fluid → MHD; restoring finite kρ_i at fixed ω/Ω_ci → gyrokinetic; restoring ω ~ Ω_ci → full kinetic. The closure problem — how to express the pressure tensor and heat flux in terms of n, u, T — is the price of each reduction: MHD uses scalar p (isotropic) or CGL p_⊥,p_∥ (anisotropic); two-fluid uses per-species equations of state; kinetic keeps f_s. The map is not one-to-one: different closures give different MHD models (ideal, resistive, Hall, CGL, Braginskii) that agree in their common domain but diverge at its edges (Level A; src: [D36-B8], [D36-B39], [D36-B55]).

A concrete illustration of the map's utility: the same tokamak core plasma (n_e ~ 5×10¹⁹ m⁻³, T ~ 3 keV, B ~ 3 T, from §5.7) has ω_pe ~ 4×10¹¹ rad/s, Ω_ci ~ 1.4×10⁸ rad/s, ρ_i ~ 3.7 mm, λ_De ~ 58 µm. MHD modes (kink, ballooning) have ω ~ v_A/L ~ 10⁶ rad/s ≪ Ω_ci and kρ_i ~ 10⁻³ — deep inside the MHD domain. ITG turbulence has k_⊥ρ_i ~ 0.1–1 and ω ~ 10⁵–10⁶ rad/s — inside the gyrokinetic domain but outside MHD. ETG turbulence and electron-scale reconnection have k_⊥ρ_e ~ 1 and ω ~ Ω_ce ~ 10¹¹ rad/s — requiring full kinetic or electron-gyrokinetic treatment. The same plasma, three different equations, each valid in its own corner of (ω, k) space — this is the practical meaning of the model hierarchy (Level A; src: [D36-B55], [D36-B39]).

### 5.6.3 Dimensionless numbers catalog

The plasma state is characterized by dimensionless groups that collapse the parameter space:

- **β = 2μ₀p/B²**: thermal-to-magnetic pressure ratio; β ≪ 1 in most fusion plasmas, β ~ 1 in astrophysical plasmas.
- **Λ = nλ_D³**: number of particles in a Debye sphere; Λ ≫ 1 for ideal plasma (weak coupling).
- **Γ = e²/(4πε₀a_wk_BT)**: Coulomb coupling parameter; Γ ≪ 1 ideal, Γ ≳ 1 strongly coupled (dusty, ultracold, QGP).
- **S = μ₀LV_A/η**: Lundquist number — ratio of advective to resistive magnetic-field evolution; S ≫ 1 in fusion plasmas (S ~ 10⁷–10⁸ in ITER), S ~ 10¹²–10¹⁴ in solar corona — the number that makes reconnection slow in Sweet–Parker and fast in Petschek/Hall models.
- **Re_m = VL/η_m**: magnetic Reynolds number — same physics as S in different notation.
- **ωτ**: collisionality parameter — ωτ ≫ 1 collisionless, ωτ ~ 1 marginal, ωτ ≪ 1 collisional.
- **kρ_i, kλ_D, k d_i**: normalized wavenumbers — the kinetic ordering parameters.
- **M_A = u/v_A, M_s = u/c_s**: Alfvénic and sonic Mach numbers — the flow-ordering parameters.

These numbers are not independent: β, S, and the collisionality together determine which model of §5.6.2 applies (Level A; src: [D36-B39], [D36-B47], [D36-B50]).

---

## 5.7 Worked example: guiding-center drifts in a tokamak

As a concrete application of §5.2, compute the vertical guiding-center drifts for deuterium ions in a JET-like plasma: B = 3 T on axis, major radius R = 3 m, T_i = 3 keV. Using SI throughout:

**Ion thermal speed**: v_th = √(2kT_i/m_i) = √(2·4.806×10⁻¹⁶ J / 3.344×10⁻²⁷ kg) = √(2.875×10¹¹ m²/s²) ≈ **5.36×10⁵ m/s ≈ 536 km/s**.

**Ion cyclotron frequency**: Ω_i = eB/m_i = (1.602×10⁻¹⁹ C·3 T)/(3.344×10⁻²⁷ kg) ≈ **1.44×10⁸ rad/s** (note: rad dimensionless, units s⁻¹).

**Ion gyroradius**: ρ_i = v_th/Ω_i ≈ 5.36×10⁵/1.44×10⁸ ≈ **3.7×10⁻³ m = 3.7 mm**.

**Grad-B drift** (toroidal field B ∝ 1/R, so |∇B|/B ~ 1/R = 0.333 m⁻¹):

v_∇B = v_⊥²/(2Ω_i R) — for an isotropic distribution ⟨v_⊥²⟩ = 2kT_i/m_i = v_th²:

v_∇B = (2.875×10¹¹ m²/s²)/(2·1.44×10⁸ s⁻¹·3 m) ≈ **3.3×10² m/s ≈ 0.33 km/s**.

**Curvature drift** (field-line curvature radius R_c ≈ R = 3 m):

v_c = v_∥²/(Ω_i R) — for isotropic ⟨v_∥²⟩ = kT_i/m_i = v_th²/2:

v_c = (1.437×10¹¹ m²/s²)/(1.44×10⁸ s⁻¹·3 m) ≈ **3.3×10² m/s ≈ 0.33 km/s**.

**Total vertical drift** (grad-B + curvature add for ions): ≈ **0.66 km/s downward** (electrons drift upward — the charge separation that drives the ambipolar E-field and the Pfirsch–Schlüter current).

**Comparison with E×B drift**: for a typical radial electric field E_r ~ 1 V/m, v_E = E×B/B² = 1·3/9 ≈ **0.33 m/s** — three orders of magnitude smaller than the grad-B/curvature drifts. The E×B drift dominates only when E ~ kV/m (as in the edge pedestal or during disruptions).

**Comparison with thermal speed**: v_drift/v_th ~ 0.66/536 ≈ **1.2×10⁻³** — the drift is a small perturbation of the thermal motion, consistent with the guiding-center ordering ε = ρ/L ~ 3.7mm/3m ~ 1.2×10⁻³ ≪ 1. The smallness of the drift-to-thermal ratio is why guiding-center theory works: the orbit is a small correction to free streaming.

**Unit checks:** v_th = √(J/kg) = √(m²/s²) = m/s ✓; Ω_i = C·T/kg = C·(kg/(C·s))/kg = s⁻¹ ✓; ρ_i = (m/s)/(s⁻¹) = m ✓; v_∇B = (m²/s²)/(s⁻¹·m) = m/s ✓; v_E = (V/m·T)/T² = V/(m·T) = (kg·m²/(A·s³))/(m·kg/(A·s²)) = m/s ✓; ε = ρ/L dimensionless ✓.

**Transit frequency check**: for a passing particle, ω_t ~ v_∥/(qR) with safety factor q ~ 3: ω_t ~ 5.36×10⁵/(3·3) ≈ **6×10⁴ rad/s ≈ 10 kHz** — the bounce/transit timescale separating MHD (ω ≪ Ω_ci ~ 10⁸ rad/s) from kinetic physics (Level A; computation; src: [D36-B48], [D36-B39], [D36-B55]).

**Figure 6 (D36-5.1).** Schematic of guiding-center drifts and orbit topology in an axisymmetric tokamak. Left panel: poloidal cross-section showing nested flux surfaces, the inboard/outboard asymmetry of B ∝ 1/R, and the banana orbit of a trapped ion (width exaggerated); arrows mark the grad-B and curvature drifts (vertical, charge-dependent) and the E×B drift (toroidal, charge-independent). Right panel: velocity-space pitch-angle diagram showing the trapped/passing boundary at the loss-cone angle sin²α_c = B_min/B_max, with banana orbits for trapped particles and circulating orbits for passing particles; the drift-orbit width Δr ~ qρ_i/√ε is annotated. (Figure to be rendered in Part 13 archive; described here per corpus convention.)

---

## SESSION CONTINUITY RECORD — Installment 04

**Document:** PHYS-D36 · **Installment:** 04 · **Status at close:** Part 1 COMPLETE; Part 2 COMPLETE; Part 3 COMPLETE; Part 4 COMPLETE (§4.6 limitations/validity domains added as closing subsection); Part 5 COMPLETE (§§5.1–5.6, compressed form).

**What is done:** Metadata header; Part 4 §4.6 expanded into a three-part limitations/validity-domain discussion (ordering map §4.6.1, failure signatures §4.6.2, synthesis/transition §4.6.3); Part 5 §§5.1–5.6 covering: Maxwell in plasma media + constitutive relations (§5.1.1), Vlasov equation (§5.1.2), two-fluid equations (§5.1.3), single-fluid MHD (§5.1.4), Hall/resistive/electron MHD (§5.1.5), gyrokinetic equation (§5.1.6); Lorentz force + guiding-center drifts (§5.2.1), adiabatic invariants μ/J/Φ (§5.2.2), drift catalogue (§5.2.3), bounce/transit (§5.2.4), canonical momentum (§5.2.5); plasma frequencies (§5.3.1), Debye/Poisson–Boltzmann (§5.3.2), dielectric tensor (§5.3.3), mode catalogue (§5.3.4), cutoffs/resonances/accessibility (§5.3.5); Braginskii transport (§5.4.1), neoclassical transport (§5.4.2), anomalous transport (§5.4.3), Spitzer resistivity/conduction (§5.4.4), viscosity/gyroviscosity (§5.4.5); Lawson criterion (§5.5.1), beta/Troyon limits (§5.5.2), confinement scalings (§5.5.3), ICF requirements (§5.5.4), MHD equilibrium Grad–Shafranov (§5.5.5); equation catalog (§5.6.1–5.6.3); worked example (guiding-center drifts in tokamak, JET-like parameters, with unit checks); Figure 6 (drift-orbit schematic).

**What Installment 05 must cover, in order:**
1. Part 6 Theoretical Frameworks & Models (~7,500 words allocated): model hierarchy (§6.1.1), when each description fails/closure problem (§6.1.2), guiding-center→gyrokinetic→full-orbit (§6.1.3), reduced models — drift-kinetic, gyrofluid, hybrid (§6.1.4); kinetic frameworks — Vlasov–Poisson/Vlasov–Maxwell (§6.2.1), linear response/susceptibility (§6.2.2), quasilinear theory (§6.2.3), nonlinear wave–particle (§6.2.4), Fokker–Planck/Boltzmann (§6.2.5); fluid/MHD frameworks — two-fluid derivation (§6.3.1), ideal/resistive/Hall/electron MHD (§6.3.2), CGL double-adiabatic (§6.3.3), Braginskii transport model (§6.3.4), gyroviscous/extended MHD (§6.3.5); confinement frameworks — Grad–Shafranov (§6.4.1), stellarator optimization (§6.4.2), FRC/spheromak/RFP (§6.4.3), Z-pinch/Bennett (§6.4.4), mirror equilibrium (§6.4.5); space plasma frameworks — ideal-MHD magnetosphere (§6.5.1), reconnection models (§6.5.2), solar wind (§6.5.3), substorms (§6.5.4), auroral acceleration (§6.5.5). **Part 6 elaborates the frameworks that Part 5 catalogued — prioritize derivations and the closure problem.**
2. Per TOC, Part 6 has 30 leaf topics; Part 7 (58 leaves) will split across Inst-06/Inst-07.

**Citation keys used in this installment:** B3, B5, B7, B8, B9, B11, B15, B18, B19, B21, B23, B26, B36, B37, B38, B39, B41, B42, B43, B46, B47, B48, B50, B51, B52, B53, B55, B57, B63, B74. **Note:** B71 (NRL Formulary) avoided — all formulas cited to textbooks B38/B39/B41/B50/B51/B55. Tier-4 B76–B80 not needed (no new historical claims). B26 (Hender MHD instability taxonomy) used for Troyon/kink stability boundary claim.

**Continuity constraints:** SI units throughout; eV↔K conversion stated in Inst-01 §1.1.5; evidence tags Level A–E inline; worked example uses CODATA constants with explicit unit checks; actual word count measured via `wc -w`. `parts_completed` becomes [1,2,3,4,5]; `parts_in_progress` becomes []; `parts_pending` becomes [6,7,8,9,10,11,12,13,14,15]. `sections_completed` gains "Part 4 §§4.1–4.6 (complete)" and "Part 5 §§5.1–5.6 (complete, compressed form)".

**NEXT GENERATION TASK:** Write `treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-05.md` covering Part 6 §§6.1–6.5 per the list above; then update `00_metadata.json` (actual_words cumulative, sections_completed, parts_completed).
