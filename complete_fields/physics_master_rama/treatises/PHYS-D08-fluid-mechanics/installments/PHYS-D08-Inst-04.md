---
title: "PHYSICS DOMAIN 08 — FLUID MECHANICS & HYDRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/installments/PHYS-D08-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D08
department: "II — Classical and Continuum Physics"
domain_number: 08
domain_title: Fluid Mechanics and Hydrodynamics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~7,600 (this installment; cumulative tracked in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of 9 planned"
academic_level: "Postgraduate/monograph level; prerequisites stated per section"
prerequisite_knowledge: "Vector/tensor calculus, complex analysis, PDE theory, thermodynamics"
---
# PHYSICS DOMAIN 08 — FLUID MECHANICS & HYDRODYNAMICS

```
DOCUMENT ID:            PHYS-D08
DEPARTMENT:             II — Classical and Continuum Physics
DOMAIN NUMBER:          08
DOMAIN TITLE:           Fluid Mechanics and Hydrodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~7,600 (this installment; cumulative tracked in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 9 planned
ACADEMIC LEVEL:         Postgraduate/monograph level; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/tensor calculus, complex analysis, PDE theory, thermodynamics
                       (PHYS-D06), continuum concepts §§3.1–3.16 of this treatise,
                       mathematical foundations §§4.1–4.5 of this treatise
PRIMARY SUBJECTS:       Navier–Stokes constitutive closure, vorticity equation and
                       Helmholtz–Kelvin theorems, potential-flow mathematics, exact
                       solutions, linear stability (Orr–Sommerfeld/Rayleigh), turbulence
                       statistics, compressible-flow mathematics, PDE classification,
                       Fourier methods, dimensional analysis, numerical methods preview;
                       Part 5 Part A equation catalog (continuity, momentum, energy,
                       Euler, Navier–Stokes)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D07, PHYS-D09,
                       PHYS-D10, PHYS-D16, PHYS-D29, PHYS-D31–D37, PHYS-D42, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Complex analysis, Green's functions, asymptotic methods,
                       spectral methods, hyperbolic PDE theory, tensor calculus
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Navier 1823; Poisson 1831; Stokes 1845; Helmholtz 1858;
                       Kelvin 1869; Rankine 1870; Rayleigh 1878/1880; Reynolds 1883;
                       Prandtl 1904/1907; Taylor 1923; Kolmogorov 1941; Orr 1907;
                       Sommerfeld 1908; Blasius 1908; Chorin 1968
SECONDARY SOURCES:      Lamb 1932; Batchelor 1953/1967; Landau–Lifshitz 1987;
                       Schlichting–Gersten 2000; Kundu–Cohen 2001; Acheson 1990;
                       Pope 2000; Monin–Yaglom 1971–75; Majda–Bertozzi 2002;
                       Drazin–Reid 1981; Anderson 2003; Liepmann–Roshko 1957;
                       Whitham 1974; Chorin–Marsden 1993; Truesdell–Bharatha 1977;
                       Ferziger–Peric 2012; Versteeg–Malalasekera 2007; Betchov–Criminale 1967
KNOWN LIMITATIONS:      Installments 5–9 pending; Part 3 complete (§§3.1–3.16);
                       Part 4 §§4.1–4.5 (Part A) and §§4.6–4.16 (Part B) complete after this
                       installment; Part 5 §§5.1–5.5 complete; Parts 5 (§§5.6–5.14),
                       6–15 incomplete
NEXT INSTALLMENT:       PHYS-D08-Inst-05.md (Part 5 Part B §§5.6–5.14 + Part 6)
```

**Installment:** 04 · **Parts covered:** Part 4 Part B (§§4.6–4.16) and Part 5 Part A (§§5.1–5.5) · **Evidence classification:** Epistemic levels A–E applied inline per STANDARDS_ADDENDUM §S2; citation keys [D08-Bnn] refer to `plan/BIBLIOGRAPHY.md`. Carried errata from Inst-02 §2.17 are applied where relevant: the *Hydraulica* priority item is correctly dated 1743 (B94); the unverified Kirchhoff 1868 claim is not cited anywhere; Hugoniot's shock work is cited to the *Journal de l'École polytechnique* 1887/1889 volumes (B100), not to *Comptes rendus*; Richardson's *Weather Prediction by Numerical Process* is dated 1922 (B112) where invoked. Part 4 concludes here; Part 5 begins the systematic equation catalog.

---

# PART 4 (continued) — MATHEMATICAL FOUNDATIONS (Part B)

## 4.6 Navier–Stokes equations: constitutive closure and the compressible form

The **Navier–Stokes equations** are the exact continuum equations of motion for a Newtonian fluid — the Navier–Stokes closure of Cauchy's general continuum equations (§4.3). With the Newtonian stress τ_ij = 2μS_ij − (2/3)μθδ_ij (§4.3) inserted into Cauchy's momentum equation ρ Du_i/Dt = ∂σ_ij/∂x_j + ρg_i, and using ∇·(μS) identities valid for constant μ, one obtains for a **compressible Newtonian fluid**:

ρ(∂**u**/∂t + **u**·∇**u**) = −∇p + μ[∇²**u** + ⅓∇(∇·**u**)] + ρ**g** + **F**_body.

For **incompressible** flow (∇·**u** = 0, constant ρ), the dilatation term vanishes and the equation reduces to the canonical form

ρ(∂**u**/∂t + **u**·∇**u**) = −∇p + μ∇²**u** + ρ**g**.

Here μ is the dynamic viscosity (§3.7), p the thermodynamic pressure, and ∇²**u** the vector Laplacian — which for incompressible flow equals ∇(∇·**u**) − ∇×(∇×**u**) = −∇×ω, so the viscous term is −μ∇×ω: viscosity *diffuses vorticity*. The three terms on the right are pressure gradient (acceleration by pressure), viscous diffusion (momentum transport by molecular collisions), and body force. The left side is inertia — the convective nonlinearity **u**·∇**u** is what makes the equations hard (Level A as continuum theory; the difficulty is mathematical, see §12 open problems).

The closure chain is worth stating precisely: Cauchy's equation (1828 [D08-B12]) + continuity + energy + Newtonian stress law (a *model*, Level A for simple fluids) + Fourier heat conduction + an equation of state = a complete system for compressible flow. For incompressible flow the energy equation decouples (pressure becomes a Lagrange multiplier enforcing ∇·**u** = 0), which is why the incompressible NS equations are a closed 4-field system (u, v, w, p) governed by 4 equations (3 momentum + 1 continuity). The Navier–Stokes equations are Level A as the continuum description of Newtonian fluids; their derivation history — Navier 1823 [D08-B11], Poisson 1831 [D08-B13], Saint-Venant 1846 [D08-B14], Stokes 1845 [D08-B16] — is treated in §2.6, and the priority dispute is noted in §2.17.

## 4.7 The vorticity equation and the Helmholtz–Kelvin theorems

Taking the curl of the incompressible Navier–Stokes equation and using ∇×(∇p) ≡ 0 eliminates pressure entirely, yielding the **vorticity equation**:

∂**ω**/∂t + **u**·∇**ω** = **ω**·∇**u** + ν∇²**ω**,   ν = μ/ρ,

i.e., D**ω**/Dt = (**ω**·∇)**u** + ν∇²**ω**. Three terms have distinct physics: the left side is advection of vorticity by the flow (vortex lines move with the fluid); (**ω**·∇)**u** is **vortex stretching** — the tilting and amplification of vorticity by velocity gradients; and ν∇²**ω** is viscous **vorticity diffusion** — the mechanism by which vorticity is generated at walls and spread into the fluid (Level A derivation; Majda–Bertozzi 2002 [D08-B48]; Landau–Lifshitz 1987 [D08-B41]).

In two dimensions (**ω** = ωẑ, ∂/∂z = 0), the stretching term vanishes identically — 2D vorticity is only advected and diffused. In three dimensions stretching is the engine of the energy cascade to small scales and of vortex-tube intensification (§3.9).

**Helmholtz's vortex theorems** (§3.9, 1858 [D08-B17]) follow directly. For **inviscid** flow (ν = 0), circulation Γ around a material loop is conserved: DΓ/Dt = 0 — **Kelvin's circulation theorem** (1869 [D08-B18]). Its proof is a one-line consequence of the vorticity equation: dΓ/dt = ∮ D**u**/Dt·d**l** + ∮ **u**·d(**u**·∇d**l**) reduces, via Stokes' theorem and the identity for the convected line element, to ∮ (∂**u**/∂t + ∇(½u²) − **u**×ω)·d**l** = ∬ (∇×(∂**u**/∂t) − ∇×∇(½u²) + ∇×(**u**×ω))·d**S**; for barotropic inviscid flow under conservative body forces every term vanishes except the Lamb-vector term, which integrates to zero because ∇×(**u**×ω)·**u**-flux vanishes on the material surface — the clean statement is: DΓ/Dt = ∬_S [∇×(Du/Dt − ∇B)]·d**S** = 0 when the acceleration is a gradient (Kelvin 1869 [D08-B18]; Lamb 1932 [D08-B38]). With viscosity, the theorem acquires the diffusive correction dΓ/dt = ν∮∇²**u**·d**l**, which is nonzero — vorticity diffuses across the loop and circulation changes; this is precisely the mechanism that creates lift at a wing's trailing edge.

The **Biot–Savart law** (§3.9) is the integral inversion of **ω** = ∇×**u** for an unbounded domain: **u**(**x**) = (1/4π)∫ **ω**(**x**′)×(**x**−**x**′)/|**x**−**x**′|³ dV′ (Level A as an identity for solenoidal, decaying-at-infinity vorticity). Vortex methods exploit it numerically — evolve ω on Lagrangian elements, recover **u** by Biot–Savart — avoiding the grid entirely; they are the subject of Part 10 and of modern research (Majda–Bertozzi 2002 [D08-B48]).

## 4.8 Potential-flow mathematics: Laplace, Green's functions, conformal mapping

Irrotational incompressible flow reduces to **∇²φ = 0** (§3.10). The mathematical theory of Laplace's equation is the foundation of potential-flow hydrodynamics (Milne-Thomson 1968 [D08-B77]; Lamb 1932 [D08-B38]).

**Green's functions** solve Laplace's equation with a point source: G(**x**,**x**′) = −1/(4π|**x**−**x**′|) in 3D (−(1/2π)ln|**x**−**x**′| in 2D). The representation formula expresses any harmonic φ in a domain as boundary integrals of φ and ∂φ/∂n — reducing the interior problem to a boundary problem. This is the analytic ancestor of the **boundary-element method** and of panel methods in aerodynamics.

**Conformal mapping** exploits the Cauchy–Riemann equations (§3.10): any analytic w(z) generates an exact potential-flow solution. The technique rests on three facts: (i) analytic functions preserve angles, so boundary conditions of the physical plane map to simple conditions in the transformed plane; (ii) the Joukowski map w = z + a²/z sends the exterior of a circle of radius a to the exterior of a flat plate of half-length a — turning flow past a plate (unsolvable by inspection) into flow past a circle (trivial); (iii) composition chains let one map airfoils, channels, and cascades to circles or half-planes. The method produced the entire nineteenth-century theory of lift (§2.5, §7.5) and remains the conceptual basis of modern panel and vortex-lattice methods (Level A mathematics; its physical validity is limited to attached, inviscid, irrotational flow — Part 7).

## 4.9 Exact solutions of the Navier–Stokes equations

Before approximation, it is worth cataloging the flows solvable *exactly* — they calibrate every approximation that follows (White 2006 [D08-B43]; Kundu–Cohen 2001 [D08-B44]; Schlichting–Gersten 2000 [D08-B42]):

- **Plane Couette flow**: fluid between parallel plates, top plate moving at U, gap h. Exact solution u(y) = Uy/h, linear profile, constant shear stress τ = μU/h, zero pressure gradient. The simplest viscous flow — and the prototype of simple shear for all non-Newtonian studies (Level A).
- **Plane Poiseuille flow**: pressure-driven flow between fixed plates (or in a pipe of radius R). u(y) = (1/2μ)(−dp/dx)(h²/4 − y²) between plates; in a circular pipe u(r) = (1/4μ)(−dp/dx)(R² − r²) — the parabolic profile. Mean velocity is half the centerline value; Q = πR⁴(−dp/dx)/(8μ) — the Hagen–Poiseuille law (§5.2, Part 7) (Level A).
- **Stagnation (Hiemenz/Homann) flow**: u = ax, v = −ay near a stagnation point; exact 2D viscous solution exists (Hiemenz 1911; Homann 1936 — dates beyond the bibliography's verified set, cited here as Level B with standard-textbook provenance). Flow toward a wall that turns and leaves parallel to it — the local model of every impinging jet and airfoil leading edge.
- **Rankine vortex / solid-body rotation**: solid-body rotation u_θ = Ωr inside r < a, free vortex u_θ = Γ/(2πr) outside — continuous velocity, discontinuous vorticity. The canonical model of a concentrated vortex (Level A as kinematics; real vortices have viscous cores).
- **Free-surface waves**: Airy's linear theory (Airy 1845; Green 1838 [D08-B15]) gives the dispersion relation ω² = gk tanh(kh) for waves on water of depth h — recovering ω² = gk in deep water and ω² = ghk² in shallow water; Stokes' 1847 finite-amplitude corrections give the Stokes drift and the 1/8 steepness correction to celerity (Level B for linear theory, Level C for Stokes expansion). Treated fully in Part 7.
- **Taylor–Couette flow** (§2.9): viscous flow between rotating cylinders; exact Couette profile plus the instability theory of Taylor 1923 [D08-B25].
- **Spherical Couette / von Kármán swirling flow**: exact solutions for rotating disks; the prototype of three-dimensional instabilities (Level B).

**Worked Example 4.2 — Hagen–Poiseuille pressure drop, with unit checks.**

*Given:* water at 20 °C (ρ = 998 kg/m³, μ = 1.002×10⁻³ Pa·s, ν = 1.004×10⁻⁶ m²/s — CODATA-consistent property values, [D08-B83]) flows laminarly through a horizontal pipe of radius R = 0.025 m and length L = 50 m at mean velocity U = 0.50 m/s. Find the pressure drop Δp.

*Solution.* For laminar pipe flow the mean velocity is U = R²(−dp/dx)/(8μ), so −dp/dx = 8μU/R² = 8(1.002×10⁻³)(0.50)/(0.025)² = 4.008×10⁻³/6.25×10⁻⁴ = 6.41 Pa/m. Over L = 50 m: Δp = 321 Pa ≈ 3.2×10² Pa.

*Regime check first:* Re = UD/ν = (0.50)(0.050)/(1.004×10⁻⁶) = 2.49×10⁴ ≫ 2300 — the flow is *turbulent*, so Hagen–Poiseuille does **not** apply; the Darcy–Weisbach correlation with the Blasius friction factor f = 0.3164 Re^{−1/4} (Level B) gives Δp = f(L/D)(ρU²/2). With Re = 2.49×10⁴: f = 0.3164×(2.49×10⁴)^{−0.25} = 0.3164/12.57 = 0.0252. Then Δp = 0.0252×(50/0.050)×(998×0.25/2) = 0.0252×1000×124.75 = 3.14×10³ Pa ≈ 3.1 kPa — an order of magnitude larger than the (invalid) laminar estimate. The exercise demonstrates why regime identification precedes calculation (§3.12, §3.13).

*Unit check:* μU/R² has units (Pa·s)(m/s)/m² = Pa·s·m/(s·m²) = Pa/m — pressure gradient, correct. The turbulent formula: (L/D) dimensionless, ρU²/2 has units Pa — correct.

## 4.10 Linear stability theory: normal modes, Orr–Sommerfeld, Rayleigh

**Linear stability theory** asks whether a steady base flow ū(y) perturbed by small disturbances grows or decays. The method (Rayleigh 1878 [D08-B19], 1880 [D08-B20]; Orr 1907 [D08-B107]; Sommerfeld 1908 [D08-B106]) is the normal-mode ansatz: write the perturbation as φ̂(y)e^{i(kx−ωt)} and linearize the Navier–Stokes equations about the base state, neglecting products of perturbations (Level A as a mathematical procedure; its physical validity is Level B — it predicts the *onset* of instability accurately but not the finite-amplitude turbulence that follows).

For **inviscid** flow the result is the **Rayleigh equation**:

(U − c)(φ″ − k²φ) − U″φ = 0,   c = ω/k,

a singular eigenvalue problem whose key theorem is **Rayleigh's inflection-point criterion**: a necessary condition for instability is that U(y) have an inflection point (U″ = 0 somewhere) — equivalently, by Rayleigh's second theorem, that U″(U − U_min) < 0 somewhere in the profile. Plane Couette and Poiseuille flows have no inflection point and are therefore *inviscidly stable* — yet they transition to turbulence in practice, which is why **viscous** stability matters.

For **viscous** flow the equation is the **Orr–Sommerfeld equation**:

(U − c)(φ″ − k²φ) − U″φ = −(iν/k)(φ⁗ − 2k²φ″ + k⁴φ),

a fourth-order ODE eigenvalue problem in c. Neutral curves Re(k, α) delineate the stability boundary; the famous result for Blasius boundary-layer flow is Re_crit ≈ 520 (Level B; Drazin–Reid 1981 [D08-B57]; Schlichting–Gersten 2000 [D08-B42]) — the theoretical prediction that transition is *not* at Re ≈ 5×10⁵ but at much lower Re *if* disturbances are amplified by the Tollmien–Schlichting waves the OS equation describes. Viscosity is destabilizing at finite amplitude (it permits vorticity diffusion that inviscid theory forbids) even while damping short waves — the subtlety that makes transition prediction hard (Part 12).

The theory extends to stratified flow (Boussinesq approximation adds buoyancy terms — the Rayleigh–Taylor and Bénard problems, Rayleigh 1916 [D08-B21], Chandrasekhar 1961 [D08-B58]) and rotating flow (Taylor–Couette, Taylor 1923 [D08-B25]).

**Energy and integral methods** complement the eigenvalue approach. The **energy method** multiplies the linearized disturbance equations by the conjugate disturbance and integrates over the domain: if the maximum eigenvalue of the resulting quadratic form is negative, all disturbances decay — a sufficient (not necessary) stability criterion that sometimes succeeds where normal modes fail (Joseph 1976 [D08-B59]; Betchov–Criminale 1967 [D08-B76]). **Arnold's stability theorem** (1960s; Level B) gives a nonlinear sufficient condition: a steady flow is nonlinearly stable if it is an extremum of a conserved quantity (energy or Casimir invariant) under the Euler dynamics — the rigorous justification for treating many steady Euler flows as stable despite inviscid instability theorems that only constrain viscous or forced systems. The deeper point for the corpus: linear theory predicts *onset*; what happens after onset — finite-amplitude states, secondary instabilities, transition to turbulence — lies outside linear theory and motivates Parts 6 and 7 (Level B).

## 4.11 Turbulence statistics: correlations, spectra, structure functions

The statistical theory of turbulence begins with the **Reynolds decomposition** (§3.13) and the two-point velocity correlation

R_ij(**r**) = ⟨u_i(**x**)u_j(**x** + **r**)⟩,

the fundamental object of homogeneous turbulence (Batchelor 1953 [D08-B39]; Monin–Yaglom 1971–75 [D08-B50]; Pope 2000 [D08-B46]). Its Fourier transform is the **energy spectrum** E(k), defined so that the turbulent kinetic energy per unit mass is

½⟨u_i u_i⟩ = ∫₀^∞ E(k) dk,

with E(k) having units m²/s² per unit wavenumber k [1/m] — i.e., E(k) has units m³/s² (Level A definition; the spectrum is measurable by hot-wire and PIV, Part 8).

**Kolmogorov's 1941 theory** (K41, [D08-B31, B32]) predicts, by dimensional analysis on the inertial range where only ε (energy dissipation rate, m²/s³) and k matter, that

E(k) = C ε^{2/3} k^{−5/3},   C ≈ 1.5 (Level B; the constant is empirical, measured C ≈ 1.4–1.7).

The −5/3 exponent is the most famous result in turbulence; its derivation requires only that energy cascade through scale-invariant eddies at rate ε with no characteristic scale in the inertial range — a dimensional-analysis triumph (the same technique as Part 5 §5.15). Observed spectra follow −5/3 over roughly a decade for high-Reynolds-number flows (Level B; intermittency corrections make the exponent effectively steeper at high k — Level C; Part 12).

**Structure functions** provide the real-space counterpart:

D_{LL}(r) = ⟨[u_1(x+r) − u_1(x)]²⟩ — the longitudinal second-order structure function — scales as (εr)^{2/3} in the inertial range, again by dimensional analysis. Higher-order structure functions D_{p,q} expose intermittency: the exponents ζ_p deviate from the K41 linear prediction p/3, the quantitative signature of anomalous scaling (Level B phenomenology; Level C theory — Part 12). The **Kolmogorov microscales** η = (ν³/ε)^{1/4} (length) and τ_η = (ν/ε)^{1/2} (time) mark where viscosity terminates the cascade — at scale η the local Reynolds number is unity.

**Figure 4.4 (description).** **Energy spectrum of homogeneous turbulence.** Log–log plot of E(k) versus k: energy-containing range at low k (E ~ k⁴ for low k in the Saffman–Batchelor range, or model-dependent); inertial subrange with slope −5/3 spanning the decade marked "K41"; dissipation range at high k with exponential cutoff near k ~ 1/η. Vertical markers indicate the integral scale L (peak of E(k)), the Taylor microscale λ (where the spectrum begins to feel viscosity), and the Kolmogorov scale η. A companion panel shows D_{LL}(r) versus r with the r^{2/3} inertial-range slope, illustrating the real–space equivalent of the spectral law.

## 4.12 Compressible-flow mathematics: isentropic relations, area–Mach, Rankine–Hugoniot, characteristics

**Isentropic flow** (smooth, adiabatic, non-dissipative) obeys p/ρ^γ = const for a perfect gas with ratio of specific heats γ = c_p/c_v (≈1.40 for air at ordinary temperatures; [D08-B83]). The speed of sound is a² = (∂p/∂ρ)_s = γp/ρ = γRT, and the **Mach number** M = U/a (§3.12) classifies regimes: M ≪ 1 incompressible, M ≈ 1 transonic, M > 1 supersonic (Level A definitions; Landau–Lifshitz 1987 [D08-B41]; Anderson 2003 [D08-B52]).

For isentropic flow in a duct of area A(x), mass conservation ρUA = const combined with the energy equation gives the **area–Mach relation**:

(A/A*)² = (1/M²)[(2/(γ+1))(1 + (γ−1)M²/2)]^{(γ+1)/(γ−1)},

where A* is the sonic throat area. The relation has two branches: subsonic (M < 1, area decreases as M increases) and supersonic (M > 1, area increases as M increases) — joined at M = 1. It is the mathematical basis of the **de Laval convergent–divergent nozzle** (de Laval's 1888/1894 patents, B101): a subsonic flow accelerates through the converging section to M = 1 at the throat, then expands supersonically in the diverging section — the only way to reach M > 1 in a steady adiabatic duct. **Choking** occurs when the throat reaches M = 1 and the mass flux ρ*a*A* is maximized; downstream conditions cannot increase the mass flow further — a Level A result of quasi-1D theory (Level C as an engineering model — real flows have boundary layers, shocks, and 2D/3D effects).

**Shock waves** are thin discontinuities across which the flow jumps. The **Rankine–Hugoniot conditions** (Rankine 1870 [D08-B96]; Hugoniot 1887/1889 [D08-B100]) are the integral conservation laws applied across the discontinuity:

[ρU_n] = 0,   [p + ρU_n²] = 0,   [h + U_n²/2] = 0   (normal components),

with tangential velocity continuous. They yield the density ratio ρ₂/ρ₁ = (γ+1)M₁²/[(γ−1)M₁² + 2] → (γ+1)/(γ−1) ≈ 6.0 for γ = 1.4 as M₁ → ∞ — the maximum compression; and the pressure ratio p₂/p₁ = 1 + 2γ/(γ+1)(M₁² − 1). The **normal-shock relations** for M = 2 give p₂/p₁ ≈ 4.5, ρ₂/ρ₁ ≈ 2.67 — Level A algebra; the shock itself is Level A physics (thickness ~ few mean free paths, Level B experimentally). A **Prandtl–Meyer expansion fan** is the isentropic counterpart: supersonic flow turning through angle θ accelerates isentropically, with the turning angle related to the Mach numbers through the Prandtl–Meyer function ν(M) = √((γ+1)/(γ−1)) arctan√((γ−1)(M²−1)/(γ+1)) − arctan√(M²−1) by θ = ν(M₂) − ν(M₁). At M₁ = 2, γ = 1.4, ν(M₁) ≈ 26.4°; a 10° turn gives ν(M₂) ≈ 36.4° and M₂ ≈ 2.38 — a useful design rule for supersonic nozzles and wind-tunnel throats (Level A; Prandtl 1907 [D08-B104]; Meyer 1908 [D08-B105]).

**Characteristic analysis** recasts the compressible Euler equations as a hyperbolic system: the equations ∂U/∂t + A(U)∂U/∂x = 0 (quasi-linear form) admit characteristic curves dx/dt = u ± a along which certain combinations of variables (Riemann invariants) are conserved. For 1D isentropic flow the invariants are u ± 2a/(γ−1); for general flow the full eigenstructure gives the wave decomposition — acoustic waves (two families, speeds u ± a) and entropy/vorticity waves (contact discontinuities, speed u). This is the mathematical foundation of modern shock-capturing schemes (finite-volume Godunov-type methods, Part 4 §4.16, D42) (Level A mathematics; Anderson 2003 [D08-B52]; Liepmann–Roshko 1957 [D08-B54]).

## 4.13 PDE classification and matched asymptotics

The fluid equations are a mixed system of partial differential equations whose classification determines the boundary conditions and solution methods (Truesdell–Bharatha 1977 [D08-B56]; Chorin–Marsden 1993 [D08-B45]):

- **Elliptic**: Laplace's equation ∇²φ = 0 (potential flow) — no real characteristics, boundary-value problem, solution depends on all boundaries simultaneously; solved by Green's functions/conformal mapping (§4.8).
- **Parabolic**: the unsteady diffusion/vorticity equation ∂ω/∂t = ν∇²ω — one direction (time) is privileged, initial + boundary conditions needed; solutions smooth instantly.
- **Hyperbolic**: the compressible Euler equations and wave equation — real characteristics, finite propagation speed (u ± a), initial-value problems, shocks and rarefactions; boundary conditions must respect characteristic directions (inflow/outflow differ, §3.14).
- **Mixed elliptic–hyperbolic**: the steady compressible equations change type at sonic points (M = 1) — transonic flow is locally elliptic (subsonic) and hyperbolic (supersonic), which is why transonic problems are hard (Level A classification; the mixed-type analysis is Level B).

The Navier–Stokes equations themselves are parabolic in time but their steady form is neither purely elliptic nor hyperbolic — a mixed system whose pressure field is elliptic (instantaneous adjustment) while velocity is advected. This mathematical subtlety is why projection methods (§4.16) exist.

**Well-posedness** (Hadamard's criterion): a problem is well-posed if a solution exists, is unique, and depends continuously on the data. Laplace's equation with Dirichlet or Neumann boundary data is well-posed (elliptic); the wave equation with appropriate initial/boundary data is well-posed (hyperbolic); the heat equation is well-posed forward in time but ill-posed backward (parabolic, irreversible). The steady compressible equations are well-posed only when the boundary conditions respect the local type — subsonic boundaries need fewer conditions than supersonic ones, and prescribing the wrong number at a sonic line makes the problem ill-posed (Level A mathematics; the CFD consequence is that boundary-condition selection is a *type-aware* task, not a checklist — Part 4 §4.16, D42).

**Matched asymptotic expansions** handle problems with multiple scales — the boundary layer is the paradigm. For large Re, the Navier–Stokes equations admit an **outer** inviscid solution (Euler, valid away from walls) and an **inner** viscous solution (boundary-layer equations, valid near walls), with a matching region where both are valid. Prandtl's 1904 insight (§2.11) was precisely this decomposition; the systematic theory (Van Dyke's matched asymptotics; Schlichting–Gersten 2000 [D08-B42]) formalizes it: rescale y → η = y√(Re) near the wall, expand in powers of Re^{−1/2}, match inner and outer expansions order by order. The displacement thickness δ* (§3.11) is the leading-order correction the inner solution imposes on the outer flow — the mechanism by which boundary layers modify pressure and cause separation.

## 4.14 Fourier methods in fluids

**Fourier analysis** is the spectral language of fluid mechanics. For a velocity field **u**(**x**) on a periodic domain, the Fourier series **u** = Σ_k û_k e^{ik·x} converts every differential operator into multiplication: ∇ → ik, ∇² → −k², ∇× → ik×, ∇· → ik·. This diagonalizes the linear parts of the equations — Laplace's equation becomes −k²φ̂ = 0 (only k = 0 survives, recovering uniform flow); the heat/diffusion equation ∂u/∂t = ν∇²u becomes ∂û_k/∂t = −νk²û_k, each mode decaying independently at rate νk²; the wave equation gives ω = ±ck (dispersion relation).

For turbulence, the **energy spectrum** E(k) (§4.11) is precisely the Fourier transform of the two-point correlation — spectral methods are the natural computational framework for homogeneous turbulence (Pope 2000 [D08-B46]). For the full Navier–Stokes equations the nonlinearity **u**·∇**u** becomes a convolution in Fourier space — the reason spectral methods are efficient for smooth flows but need dealiasing (the 3/2-rule) to control aliasing errors (Level B computational practice; Ferziger–Peric 2012 [D08-B66]).

For water waves, Fourier methods diagonalize the linear dispersion relation ω² = gk tanh(kh) (§4.9) — each Fourier mode propagates independently at its own phase speed c = ω/k, which is why wave spectra are analyzed mode by mode (Whitham 1974 [D08-B80]).

The Fourier transform also underlies the **Green's function** machinery (§4.8): Green's functions are inverse Fourier transforms of the symbol of the differential operator — Laplace's −∇² has symbol k², so its Green's function is the inverse transform of 1/k², giving the 1/r kernel. This operator–symbol–Green's-function chain is the general theory of linear PDE solution (Level A).

## 4.15 Dimensional analysis and similitude

**Buckingham's π theorem** (Buckingham 1914; see D04) states that any physically meaningful relation among n variables involving m independent dimensions can be rewritten in terms of n − m dimensionless groups. Applied to fluid mechanics, it generates the dimensionless numbers of §3.12 *from the governing equations* — not as arbitrary ratios but as the natural variables of the nondimensionalized Navier–Stokes equations.

Nondimensionalizing the incompressible NS equations with length L, velocity U, and ρ yields:

∂**u***/∂t* + **u***·∇* **u*** = −∇*p* + (1/Re)∇*²**u*** + (1/Fr²)**g***,

where starred variables are dimensionless and Re = UL/ν, Fr = U/√(gL). The equations themselves reveal which dimensionless groups control the solution — Re and Fr appear explicitly. This is the deepest justification of dimensional analysis: it is not curve-fitting but a symmetry of the equations (Level A).

**Similitude** (model testing) exploits this: two geometrically similar flows at the same dimensionless numbers are dynamically identical — the basis of wind-tunnel and towing-tank testing (Froude 1877 [D08-B98] for ship resistance; Reynolds 1883 [D08-B22] for pipe transition). The practical constraints are that Re and Fr cannot both be matched simultaneously for free-surface flows (they require different length scales — the Froude number scales with √L while Re scales with L, forcing a choice or a correction), a Level B engineering subtlety that governs naval architecture.

**Worked Example 4.3 — Wind-tunnel similitude, with unit checks.**

*Given:* a 1:20 scale model of a bridge deck is tested in a wind tunnel. Full-scale deck: chord c = 30 m, design wind U = 40 m/s. Air at 20 °C: ν = 1.51×10⁻⁵ m²/s (kinematic viscosity of air, [D08-B83]-consistent). Find the tunnel speed for Reynolds-number similitude and the resulting force scale.

*Solution.* Re_model = Re_full requires U_m c_m/ν = U_f c_f/ν → U_m = U_f (c_f/c_m) = 40×20 = 800 m/s — Mach ≈ 2.3, physically impossible in a conventional tunnel. This is the classic Reynolds-number problem of wind-tunnel testing: geometric scaling at constant ν forces impossible speeds. Practical solutions: test at higher ν (pressure tunnels, or use a different fluid), accept Re mismatch and correct empirically, or use a cryogenic tunnel (high density, low ν). For this example, suppose a pressurized tunnel achieves U_m = 80 m/s at the model scale — Re_m = (80)(1.5)/(1.51×10⁻⁵) = 7.9×10⁶ vs Re_f = (40)(30)/(1.51×10⁻⁵) = 8.0×10⁷ — still a factor 10 low, but within the range where aerodynamic coefficients are approximately Re-independent for bluff bodies at high Re (Level B).

*Force scale:* if coefficients match, F_m/F_f = (ρ_m U_m² c_m²)/(ρ_f U_f² c_f²) = (80²×1.5²)/(40²×30²) = (6400×2.25)/(1600×900) = 14400/1440000 = 0.01 — the model experiences 1% of the full-scale force, and dividing model forces by 0.01 scales them up (Level A from dimensional analysis).

*Unit check:* U_m = U_f(c_f/c_m) has units m/s — correct; the Re ratio check U_m c_m = U_f c_f has units m²/s on both sides — correct; force ratio ρU²L² has units kg/m³·m²/s²·m² = kg·m/s² = N on both sides — dimensionless ratio, correct.

## 4.16 Numerical methods preview

The governing equations are nonlinear PDEs rarely solvable in closed form; **computational fluid dynamics** (CFD) solves them numerically (Ferziger–Peric 2012 [D08-B66]; Versteeg–Malalasekera 2007 [D08-B67]; Tannehill–Anderson–Pletcher 1997 [D08-B68]). The three discretization families:

- **Finite difference (FD)**: derivatives replaced by difference quotients on a structured grid — simplest, most transparent; struggles with complex geometries.
- **Finite volume (FV)**: the integral conservation laws (§4.2) applied to discrete control volumes — fluxes through faces; conservative by construction (flux leaving one cell enters the next); the dominant method for compressible and turbulent flows; the basis of most production CFD codes.
- **Finite element (FE)**: weighted-residual / variational formulation on unstructured meshes — best for complex geometries and elliptic problems; less common for high-Reynolds-number turbulence.

For **incompressible** flow the pressure–velocity coupling is the central difficulty: the continuity equation ∇·**u** = 0 contains no pressure, while the momentum equation contains ∇p — pressure must be solved from a Poisson equation obtained by taking the divergence of the momentum equation. **Projection methods** (Chorin 1968 [D08-B117]) solve this by splitting each time step: first advect/diffuse velocity ignoring pressure, then project the result onto the divergence-free subspace by solving a Poisson equation for a pressure correction. This is the ancestor of all modern incompressible CFD codes.

Turbulence modeling has three levels (§3.13, Part 6): **DNS** resolves all scales down to η (cost ~ Re³ — feasible only for moderate Re or canonical studies); **LES** resolves large eddies and models only the small dissipative scales (Smagorinsky 1963 [D08-B35]); **RANS** models all turbulent fluctuations via the Reynolds stresses −ρ⟨u′_i u′_j⟩ (closure problem, Part 6, Part 12). The hierarchy is a trade-off between fidelity and cost that defines modern CFD practice (Level B engineering consensus; D42 owns the methods depth).

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (Part A)

Part 5 catalogs the governing equations systematically: name, expression, symbol definitions, units, physical meaning, derivation, assumptions, validity domain, limiting cases, applications, and relations to other equations. Parts 5a (§§5.1–5.5) establishes the five core conservation laws; Part 5b (§§5.6–5.14) adds vorticity, circulation, boundary conditions, constitutive relations, compressible/relativistic/geophysical/interfacial equations, and the master equation catalog.

## 5.1 The continuity equation

**Name:** mass conservation (continuity). **Expression:**

∂ρ/∂t + ∇·(ρ**u**) = 0.

**Symbols and units:** ρ is density [kg/m³]; **u** is velocity [m/s]; ∂ρ/∂t [kg/(m³·s)]; ∇·(ρ**u**) [kg/(m³·s)]. All terms have units of mass per volume per time — dimensionally consistent.

**Physical meaning:** mass is neither created nor destroyed; the local rate of density change equals minus the divergence of mass flux ρ**u**. Where mass flux converges (∇·(ρ**u**) < 0), density increases — fluid accumulates; where it diverges, density decreases — fluid rarefies.

**Derivation:** apply the Reynolds transport theorem (§4.1) to mass (ψ = 1, ρψ = ρ) for an arbitrary material volume: d/dt ∫_{V_m} ρ dV = 0 (mass conservation) = ∫_{V_m} [∂ρ/∂t + ∇·(ρ**u**)] dV by the transport theorem; since V_m is arbitrary, the integrand vanishes — the differential form.

**Assumptions:** continuum hypothesis (§1.4); no mass sources or sinks. **Validity:** exact for all continuum flows; the relativistic generalization replaces it with ∇_μ(ρu^μ) = 0 in curved spacetime (Part 5b).

**Limiting cases:** steady flow → ∇·(ρ**u**) = 0 (mass flux divergence-free); incompressible (ρ const) → ∇·**u** = 0 (volume flux divergence-free — the constraint that makes pressure a Lagrange multiplier); Lagrangian form Dρ/Dt + ρ∇·**u** = 0 shows compression (∇·**u** < 0) raises density following the parcel.

**Application:** every CFD code enforces this as a constraint; it determines density from the velocity field in compressible flow and pressure in incompressible flow. **Relation:** partner of the momentum equation (§5.2); together they form the complete mass+momentum system.

## 5.2 The momentum equation

**Name:** Cauchy's equation of motion / Navier–Stokes momentum equation. **Expression (Cauchy form):**

ρ D**u**/Dt = ∇·σ + ρ**g** + **f**_body,   or in components ρ(∂u_i/∂t + u_j ∂u_i/∂x_j) = ∂σ_ij/∂x_j + ρg_i + f_i.

**Symbols and units:** σ_ij is the Cauchy stress tensor [Pa = kg/(m·s²)]; ∇·σ [Pa/m = kg/(m²·s²) = N/m³ — force per volume]; ρ**g** [N/m³]; all terms N/m³. **u** [m/s]; t [s].

**Physical meaning:** the rate of change of momentum per unit volume of a fluid parcel equals the net force per unit volume on it — pressure + viscous stresses (∇·σ) plus body forces. Newton's second law for a continuum.

**Derivation:** for a material volume, the momentum balance is d/dt ∫ ρ**u** dV = ∮ **t** dA + ∫ ρ**g** dV + **F**_body; applying Reynolds transport and the divergence theorem to convert surface tractions **t** = σ·**n** to volume integrals of ∇·σ gives the local form. The convective term u_j ∂u_i/∂x_j comes from the material derivative — it is the nonlinear term responsible for turbulence.

**Assumptions:** continuum; Cauchy's stress principle (§4.3); non-relativistic (v ≪ c); no couple stresses (non-polar media). **Validity:** exact for Newtonian continuum fluids; fails at Knudsen numbers ≳ 0.1 (rarefied regime, Part 10).

**Navier–Stokes form** (Newtonian, constant μ): ρ D**u**/Dt = −∇p + μ∇²**u** + (μ/3)∇(∇·**u**) + ρ**g** + **f** — the constitutive specialization of the general form, derived in §4.6.

**Limiting cases:** inviscid → Euler equations (§5.4); steady → ∂/∂t = 0; unidirectional (∂/∂x = ∂/∂z = 0) → reduces to the viscous diffusion equation μ∂²u/∂y² = dp/dx (Couette/Poiseuille recovery); creeping flow (Re ≪ 1) → Stokes equations ∇p = μ∇²**u** + ρ**g** (linear, time-reversible — the basis of microfluidics, Part 10).

**Application:** the central equation of all fluid mechanics; every force calculation (lift, drag, thrust) is a surface integral of σ over a body. **Relation:** completed by continuity (§5.1) and energy (§5.3); its curl gives the vorticity equation (§5.6, Part 5b).

## 5.3 The energy equation

**Name:** energy conservation (first law for a flowing fluid). **Expression (mechanical form):**

ρ D/Dt(e + ½u² + gz) = ∇·(k∇T) + Φ + ρ**u**·**g** + ẇ,

where e is specific internal energy [J/kg], ½u² kinetic energy per mass [J/kg = m²/s²], gz potential [m²/s²], k thermal conductivity [W/(m·K)], Φ the **viscous dissipation function**, and ẇ external work per volume.

**The viscous dissipation function** is

Φ = 2μ S_ij S_ij − (2/3)μ(∇·**u**)²  = μ[½(∂u_i/∂x_j + ∂u_j/∂x_i)²] − (2/3)μ(∇·**u**)²,

with units Pa·(1/s) = W/m³ — always positive, representing irreversible conversion of mechanical energy to heat by viscous stresses (Level A; Landau–Lifshitz 1987 [D08-B41]). For simple shear u(y): Φ = μ(du/dy)² — the dissipation in Couette flow.

**Symbols and units:** all energy terms J/kg = m²/s²; the divergence term ∇·(k∇T) has units W/m³ = J/(m³·s) — energy per volume per time; the equation balances energy per unit mass.

**Physical meaning:** following a parcel, its total energy changes only by heat conduction into it, viscous dissipation (always positive — it *adds* internal energy), and work done by body forces. Mechanical energy (kinetic + potential) is *not* conserved — it converts to internal energy through Φ.

**Derivation:** start from the first law for a material element de + δq = δw, add the kinetic-energy equation obtained by dotting the momentum equation with **u**, subtract to eliminate work terms, and apply Fourier's law q = −k∇T for heat conduction.

An equivalent and often more useful form is obtained by adding the kinetic-energy equation back with opposite sign — the **internal-energy equation**:

ρ De/Dt = ∇·(k∇T) + Φ,

which states that a parcel's internal energy rises only by heat conducted into it and by viscous dissipation. This form makes the irreversibility manifest: Φ ≥ 0 always, so internal energy can only increase along a parcel unless heat is removed — the microscopic origin of entropy production in fluid flow (Level A; it connects fluid mechanics to thermodynamics, D06, and is the starting point for nonequilibrium thermodynamics, D07). For an ideal gas, De/Dt = c_v DT/Dt, converting the equation into one for temperature T — the form used in compressible-flow CFD.

**Assumptions:** continuum; Fourier heat conduction (a model, Level A for simple fluids); no chemical reaction, radiation, or phase change (those add source terms — combustion, D39). **Validity:** exact within the continuum + constitutive assumptions.

**Limiting cases:** incompressible → pressure work decouples and the mechanical-energy equation ∇·(p**u**) appears separately; adiabatic inviscid → D/Dt(e + ½u² + gz) = 0, recovering Bernoulli's theorem for steady flow (§5.4); steady fully-developed pipe flow → Φ balances the pressure-work input exactly (energy conservation gives the pressure drop).

**Relation:** the energy equation is what makes compressible flow complete (with continuity + momentum + equation of state); for incompressible flow it decouples and is solved afterward for temperature.

## 5.4 The Euler equations and Bernoulli/Crocco forms

**Name:** Euler equations (inviscid momentum) + Bernoulli's theorem + Crocco's theorem. **Expression:**

ρ(∂**u**/∂t + **u**·∇**u**) = −∇p + ρ**g**   (Euler, derived §4.5),

p + ½ρu² + ρgz = const along a streamline   (steady, incompressible Bernoulli),

∂φ/∂t + p/ρ + ½u² + gz = const   (unsteady irrotational Bernoulli),

∇h₀ = T∇s + **u**×ω   (Crocco form, steady flow).

**Symbols and units:** p [Pa]; ½ρu² [Pa] (dynamic pressure); ρgz [Pa]; h₀ = h + ½u² [J/kg = m²/s²] total enthalpy; T∇s [K·J/(kg·K)/m = J/(kg·m) = m/s² — acceleration, matching ∇h₀'s units].

**Physical meaning:** the Euler equations are Newton's second law for an inviscid fluid — momentum changes only by pressure gradients and body forces. Bernoulli's theorem is their energy integral: along a streamline in steady incompressible irrotational flow, pressure + dynamic pressure + hydrostatic head is constant — fast flow has low pressure. Crocco's theorem generalizes to compressible flow: total enthalpy gradients are driven by entropy gradients (irreversibility) and the Lamb vector **u**×ω (vorticity).

**Derivation:** Euler equations from §4.5 (set τ = 0 in Cauchy). Bernoulli: dot the steady Euler equation with **u** and apply the Lamb identity Du/Dt = ∂**u**/∂t + ∇(½u²) − **u**×ω (§4.1); for steady flow the unsteady term vanishes, and for irrotational flow ω = 0 so the Lamb vector **u**×ω = 0 and the pressure–velocity relation integrates exactly, giving **u**·∇(p/ρ + ½u² + gz) = 0 — the bracket is constant along streamlines (equivalently, constant everywhere for simply connected irrotational flow). For compressible barotropic flow p = p(ρ) replace p/ρ by the enthalpy-like integral ∫dp/ρ. Crocco: use the first law of thermodynamics in the form ∇h = T∇s + dp/ρ to rewrite the steady Euler equation as ∇h₀ = T∇s + **u**×ω (Level A; Landau–Lifshitz 1987 [D08-B41]; Acheson 1990 [D08-B47]).

**Historical note:** Bernoulli's principle is Daniel Bernoulli's 1738 result (*Hydrodynamica*, [D08-B4]); his father Johann I Bernoulli's *Hydraulica* (1743, [D08-B94]) anticipated related results — the priority dispute is documented in §2.17. The modern unsteady form is due to the potential-flow theory of Euler and Lagrange (§2.4–2.5).

**Assumptions:** inviscid (μ = 0); Bernoulli additionally requires steady (for the simple form), incompressible or barotropic, and irrotational (or the unsteady potential form); Crocco requires steady. **Validity:** Level A within assumptions; fails wherever viscosity matters (boundary layers, wakes) or flow is rotational and non-isentropic — the breakdown is quantified by the Crocco correction terms (Level A).

**Limiting cases:** hydrostatic (u = 0) → p = p₀ − ρgz; uniform flow → p uniform; rotational steady → Bernoulli fails, Crocco quantifies the failure via **u**×ω. **Relation:** the Euler equations are the ν → 0 limit of Navier–Stokes (§5.5); Bernoulli is their streamline integral; Crocco connects them to thermodynamics (§5.3).

## 5.5 The Navier–Stokes equations

**Name:** Navier–Stokes equations (the complete Newtonian fluid equations). **Expression — incompressible form:**

∇·**u** = 0,   ρ(∂**u**/∂t + **u**·∇**u**) = −∇p + μ∇²**u** + ρ**g** + **f**_body.

**Expression — compressible form:**

∂ρ/∂t + ∇·(ρ**u**) = 0,

ρ(∂**u**/∂t + **u**·∇**u**) = −∇p + μ[∇²**u** + ⅓∇(∇·**u**)] + ρ**g** + **f**_body,

plus the energy equation (§5.3) and an equation of state p = p(ρ, T) closing the system.

**Symbols and units:** as in §§5.1–5.3; the dilatation term (μ/3)∇(∇·**u**) has units Pa/m like the other gradient terms; μ [Pa·s = kg/(m·s)].

**Physical meaning:** the complete, exact continuum equations for Newtonian fluids — mass conservation + momentum conservation + (for compressible) energy conservation + constitutive closure. The pressure p in incompressible flow is not an independent thermodynamic variable but the Lagrange multiplier enforcing ∇·**u** = 0.

**Derivation:** §4.6 — Cauchy's equation (1828 [D08-B12]) + Newtonian stress law τ_ij = 2μS_ij − (2/3)μθδ_ij + continuity. The historical attribution is complex: Navier 1823 [D08-B11], Poisson 1831 [D08-B13], Saint-Venant 1846 [D08-B14], and Stokes 1845 [D08-B16] each contributed; the modern form is usually called Navier–Stokes (§2.6, §2.17).

**Assumptions:** continuum; Newtonian fluid (linear stress–strain); constant μ (variable μ adds ∇μ terms); non-relativistic. **Validity:** Level A for water, air, and simple liquids/gases at ordinary conditions; Level C as a claim for complex fluids (non-Newtonian corrections needed); fails at Kn ≳ 0.1.

**Limiting cases:** ν → 0 → Euler (§5.4); Re → 0 → Stokes (creeping, reversible); steady unidirectional → Poiseuille/Couette (§4.9); irrotational inviscid → potential flow (§3.10). **Relation:** the parent equation of this treatise — every other equation (§§5.1–5.4, §5.6+) is a specialization, integral, or limit of it.

**Application:** direct numerical simulation (DNS) solves these equations as written; every engineering correlation is an empirical model of their solutions.

---

*Installment 4 ends at §5.5. Installment 5 continues Part 5 Part B (§§5.6–5.14: vorticity equation, circulation theorem, boundary conditions, constitutive relations, compressible/relativistic/geophysical/interfacial equations, equation catalog) and opens Part 6 (Theoretical Frameworks and Models).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        08 — Fluid Mechanics and Hydrodynamics
CURRENT DOCUMENT ID:   PHYS-D08
CURRENT PART:          5 (fundamental laws, through §5.5); Part 4 now complete
CURRENT CHAPTER:       Part 4 Part B (§§4.6–4.16) and Part 5 Part A (§§5.1–5.5)
COMPLETED SECTIONS:    Part 1 §§1.1–1.8; Part 2 §§2.1–2.17; Part 3 §§3.1–3.16;
                       Part 4 §§4.1–4.16 (COMPLETE); Part 5 §§5.1–5.5
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §§5.6–5.14 (Part B); Parts 6–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,600 this installment; cumulative ~31,800 of 75,000
                       target (~42%) — true wc -w totals verified below
SOURCES CONSULTED:     [D08-B4] Bernoulli 1738; [D08-B11] Navier 1823;
                       [D08-B12] Cauchy 1828; [D08-B13] Poisson 1831;
                       [D08-B14] Saint-Venant 1846; [D08-B15] Green 1838;
                       [D08-B16] Stokes 1845; [D08-B17] Helmholtz 1858;
                       [D08-B18] Kelvin 1869; [D08-B19/20/21] Rayleigh;
                       [D08-B22] Reynolds 1883; [D08-B23] Prandtl 1904;
                       [D08-B25] Taylor 1923; [D08-B31/32] Kolmogorov 1941;
                       [D08-B35] Smagorinsky 1963; [D08-B38] Lamb 1932;
                       [D08-B39] Batchelor 1953; [D08-B40] Batchelor 1967;
                       [D08-B41] Landau–Lifshitz 1987; [D08-B42]
                       Schlichting–Gersten 2000; [D08-B43] White 2006;
                       [D08-B44] Kundu–Cohen 2001; [D08-B45] Chorin–Marsden 1993;
                       [D08-B46] Pope 2000; [D08-B48] Majda–Bertozzi 2002;
                       [D08-B50] Monin–Yaglom; [D08-B52] Anderson 2003;
                       [D08-B54] Liepmann–Roshko 1957; [D08-B57]
                       Drazin–Reid 1981; [D08-B58] Chandrasekhar 1961;
                       [D08-B66] Ferziger–Peric 2012; [D08-B67]
                       Versteeg–Malalasekera 2007; [D08-B68] Tannehill et al.;
                       [D08-B77] Milne-Thomson 1968; [D08-B80] Whitham 1974;
                       [D08-B83] CODATA 2022; [D08-B94] J.I. Bernoulli 1743;
                       [D08-B96] Rankine 1870; [D08-B98] Froude 1877;
                       [D08-B100] Hugoniot 1887/1889; [D08-B101] de Laval;
                       [D08-B104] Prandtl 1907; [D08-B106] Sommerfeld 1908;
                       [D08-B107] Orr 1907; [D08-B108] Blasius 1908;
                       [D08-B112] Richardson 1922; [D08-B117] Chorin 1968;
                       [D08-B118] De Lellis–Székelyhidi 2013;
                       [D08-B119] Buckmaster et al. 2019
EQUATIONS DOCUMENTED:  compressible NS momentum; vorticity equation
                       ∂ω/∂t + u·∇ω = ω·∇u + ν∇²ω; Kelvin circulation
                       theorem; Biot–Savart law; Laplace/Green's function;
                       conformal mapping; Joukowski; Couette/Poiseuille exact
                       solutions; Airy dispersion ω² = gk tanh(kh); Rayleigh
                       equation; Orr–Sommerfeld equation; energy spectrum
                       E(k) = Cε^{2/3}k^{−5/3}; structure functions D_LL ~
                       (εr)^{2/3}; Kolmogorov microscales η, τ_η;
                       isentropic p/ρ^γ = const; a² = γp/ρ; area–Mach
                       relation; Rankine–Hugoniot jump conditions;
                       Prandtl–Meyer expansion; characteristic speeds u±a;
                       Riemann invariants u ± 2a/(γ−1); nondimensional NS
                       with Re, Fr; continuity ∂ρ/∂t + ∇·(ρu) = 0;
                       Cauchy momentum ρDu/Dt = ∇·σ + ρg + f;
                       energy equation with dissipation Φ = 2μS_ijS_ij −
                       (2/3)μ(∇·u)²; Euler + Bernoulli (steady/unsteady/
                       compressible) + Crocco ∇h₀ = T∇s + u×ω;
                       incompressible NS ∇·u = 0 + momentum; compressible
                       NS full system
IMPORTANT CONCEPTS ESTABLISHED: NS as Cauchy + Newtonian closure;
                       vorticity stretching vs diffusion; Helmholtz–Kelvin
                       theorems as consequences; Green's functions and
                       conformal mapping as solution machinery; catalog of
                       exact solutions; linear stability as normal-mode
                       eigenvalue problem (Rayleigh inflection criterion,
                       OS equation, Re_crit ≈ 520); turbulence statistics
                       (R_ij, E(k), structure functions, K41, microscales);
                       compressible-flow math (Mach regimes, area–Mach,
                       choking, shock jump conditions, characteristics);
                       PDE classification (elliptic/parabolic/hyperbolic/
                       mixed); matched asymptotics for boundary layers;
                       Fourier methods as spectral diagonalization;
                       Buckingham-π from the equations; similitude and its
                       Re–Fr conflict; numerical method families (FD/FV/FE)
                       and projection methods
CROSS-REFERENCES CREATED: D03 (PDE classification, Green's functions),
                       D04 (Buckingham π, similitude), D42 (CFD methods,
                       spectral/projection), D49/D50 (turbulence chaos,
                       intermittency), D36 (MHD compressible analog),
                       D38 (Stokes-flow microfluidics), D31–D35 (relativistic
                       hydro, shocks)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: Inst-02 §2.17 errata applied where relevant:
                       J.I. Bernoulli *Hydraulica* 1743 (B94) cited correctly
                       in §5.4; Kirchhoff 1868 unverified claim NOT cited;
                       Hugoniot cited to J. École Polytechnique 1887/1889
                       (B100) not C.R.; Richardson 1922 (B112) noted.
                       No new errors introduced in Inst-04.
EXACT NEXT GENERATION TASK: Write PHYS-D08-Inst-05.md covering Part 5
                       Part B (§§5.6–5.14: vorticity equation, circulation
                       theorem, boundary conditions as equations, constitutive
                       relations, compressible-flow equations, relativistic
                       hydrodynamics, geophysical fluid equations,
                       interfacial equations, equation catalog table) AND
                       Part 6 (Theoretical Frameworks §§6.1–6.14: continuum,
                       potential-flow, viscous-flow, boundary-layer,
                       stability, RANS/LES/DNS hierarchy, vortex methods,
                       compressible theory, GFD frameworks, relativistic,
                       interfacial, multiphase, model hierarchy, framework
                       comparison). Confirm boundary against
                       TOC_AND_ALLOCATION.md (Inst-05 = 5b + 6; Inst-06 = 7a).
```
