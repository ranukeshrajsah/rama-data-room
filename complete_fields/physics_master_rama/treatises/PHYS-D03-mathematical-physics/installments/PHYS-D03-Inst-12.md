---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-12.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 2.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "3,894 (wc -w, this installment; cumulative 65,515 per verified wc -w totals)"
completion_status: "IN PROGRESS — Installment 12 of ~30 (see continuity record)"
academic_level: Graduate / research monograph
prerequisite_knowledge: "Parts 1–4 complete (ODE/PDE theory, Green's functions, transforms, special functions, asymptotics, functional analysis, Lie theory, calculus of variations, differential geometry)"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      3,894 (wc -w, this installment; cumulative 65,515 per verified wc -w totals)
COMPLETION STATUS:      IN PROGRESS — Installment 12 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Parts 1–4 complete (ODE/PDE theory, Green's functions, transforms, special functions, asymptotics, functional analysis, Lie theory, calculus of variations, differential geometry)
PRIMARY SUBJECTS        Equation archive: classification of equations of physics, ODE/elliptic/parabolic/hyperbolic/quantum/geometric equation families, catalog tables, units conventions
RELATED DOMAINS        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D09, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D36, PHYS-D42
MATHEMATICAL REQUIREMENTS: PDE classification, special functions, dimensional analysis
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES        Courant–Hilbert; Whittaker–Watson; Bateman–Erdélyi; DLMF; Morse–Feshbach; Arfken; Boas; Riley; Ince; Titchmarsh
SECONDARY SOURCES      Evans; John; Strauss; Bender–Orszag; Olver 1974; Andrews–Askey–Roy; Drazin–Johnson; Ablowitz–Clarkson
KNOWN LIMITATIONS:      Installments 13–30 pending; Part 3 residual (§3.8) optional pending audit; Parts 6–15 pending; equation catalog is a survey level (full derivations → domain treatises D02–D21)
NEXT INSTALLMENT:       PHYS-D03-Inst-13.md (Part 6 Ch. 15 — theoretical frameworks: operator/spectral, symmetry/group, variational, geometric, asymptotic, integrable, distributional)
```

**Installment:** 12 · **Parts covered:** Part 5 Ch. 14 — the equation archive (§14.1–§14.9): how to read an equation of physics, ODE canon, elliptic/parabolic/hyperbolic equation families, quantum-type equations, geometric equations, catalog tables, units conventions · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7; source classes per standards addendum S2.

**Editorial note on method.** Parts 1–4 supplied the machinery; Part 5 is the *catalog* — the equations of physics collected, classified, and annotated with the symbols, units, and domains of validity that make them usable. The organizing principle throughout: an equation in mathematical physics is never just a formula — it is a claim about a class of systems, an approximation scheme, and a regime of validity, and reading it correctly requires knowing which of the three it is. Each family below is presented with its canonical form, its type (elliptic/parabolic/hyperbolic per §5.1's principal-symbol classification), its solution technology (which chapters of Part 4 apply), and pointers to the domain treatises that own the physics. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

# Chapter 14 — The Equation Archive

## 14.1 How to read an equation of physics

**Three kinds of equation.** Every equation encountered in physics is one of three epistemic types, and the type determines how it may be used:

1. **Exact laws** — statements believed exact within their domain (conservation laws, Maxwell's equations in vacuum, the Dirac equation): they define the theory; violations signal new physics.
2. **Constitutive relations** — material- or medium-specific closure laws (Ohm's law, Fick's law, the ideal-gas law, Newton's viscosity law): they encode approximations about matter and fail outside their regime.
3. **Model equations** — derived or phenomenological reductions (Navier–Stokes as a model of water, KdV as a model of shallow water, Ginzburg–Landau as a model of superconductivity): they are controlled approximations whose validity conditions must be checked, not assumed.

The mathematical-physics discipline studies all three but *owns* primarily the first two categories' mathematical structure — existence, uniqueness, behavior, approximation — while the third is where asymptotic methods (§9) do their work. Level A as methodology [D03-B19], [D03-B23]; Level B for the taxonomy's standardness (textbook consensus).

**The classification reminder.** The principal-symbol classification of §5.1 governs everything downstream: second-order scalar PDEs are elliptic (no real characteristics — boundary-value problems, smoothing, maximum principles: Laplace, Poisson, Helmholtz at low frequency), parabolic (one-sided time — initial-value problems, infinite propagation speed, smoothing: heat, diffusion, Fokker–Planck), or hyperbolic (real characteristics — finite propagation speed, domain of dependence, conservation-law structure: wave, transport, Klein–Gordon, Euler, Maxwell). The type is read off the symbol σ(ξ) = Σ a^{ij}ξ_iξ_j: positive/negative definite → elliptic, one zero eigenvalue direction → parabolic, indefinite → hyperbolic. This classification predicts the *behavior* — which Chapter 16's archetypes then instantiate. Level A [D03-B15], [D03-B27], [D03-B28].

## 14.2 The ODE canon

The ordinary differential equations that recur across physics — each is a Sturm–Liouville problem (§4.5–4.8) whose solutions are the special functions of Ch. 8:

**Harmonic oscillator:** ẍ + ω₀²x = 0 — solution A cos ω₀t + B sin ω₀t; frequency ω₀ = √(k/m) for a spring; *units:* ω₀ in rad/s; validity: linear restoring force, no damping (add −2γẋ for the damped form → §7.3's worked example). Level A.

**Airy equation:** y″ − xy = 0 — solutions Ai(x), Bi(x); describes linear potentials (uniform field, WKB turning points §9.6, neutron quantum bouncer Worked 8.3). *Units:* the independent variable must be dimensionless — physical form is d²y/dz² = (z − z₀)/ℓ³ y with ℓ = (ℏ²/2mF)^{1/3}-type length scale. Level A [D03-B51].

**Bessel equation:** x²y″ + xy′ + (x² − ν²)y = 0 — cylindrical/spherical waves, drums, waveguides (§8.2); *units:* x = kr dimensionless; ν = order (angular momentum index for cylindrical problems). Level A.

**Legendre equation:** (1−x²)y″ − 2xy′ + l(l+1)y = 0 — spherical harmonics angular part (§8.4); x = cos θ dimensionless; l ∈ ℤ≥0 quantized by regularity at poles. Level A.

**Confluent/hypergeometric equations:** Kummer zy″ + (b−z)y′ − ay = 0 and the ₂F₁ master (§8.9–8.10) — Coulomb, oscillator-in-field, Pöschl–Teller potentials (→ D18/D19); parameters a,b,c dimensionless; quantization via polynomial termination. Level A.

**Mathieu equation:** y″ + (a − 2q cos 2x)y = 0 — periodic potentials, band structure (§8.11); x dimensionless (period π), a the characteristic value, q the coupling. Level A.

Each entry is a *named* ODE because each is the normal form of a physical situation — the catalog's point is that recognizing the ODE identifies the physics. Level A [D03-B07], [D03-B14], [D03-B51].

## 14.3 Elliptic equations: no propagation, boundary-value problems

**Laplace equation:** ∇²φ = 0 — steady-state potential/temperature/concentration with no sources; harmonic functions obey the maximum principle (no interior extrema — maximum on boundary), mean-value property, and are real-analytic. Green's function −1/(4πr) (§6.2); solutions via separation of variables (§8.4 spherical harmonics), integral equations, or numerical methods. Level A [D03-B06], [D03-B27].

**Poisson equation:** ∇²φ = −ρ/ε₀ (or −f generally) — Laplace with sources; the potential of a charge distribution (§6.2–6.3); the Newtonian gravitational potential satisfies ∇²Φ = 4πGρ (→ D17). *Units:* φ in volts for electrostatics, m²/s² for gravity — the equation's meaning depends on the source term's units; dimensional consistency is the check. Level A.

**Helmholtz equation:** (∇² + k²)u = 0 — the time-harmonic wave equation e^{−iωt}u(x); k = ω/c the wavenumber; *units:* k in m⁻¹ (or rad/m — radians dimensionless); boundary conditions determine everything: Dirichlet/Neumann for interior problems (drums, cavities → discrete spectrum), Sommerfeld radiation for exterior (scattering → continuous spectrum, §6.4); the sign convention (∇² + k² vs ∇² − k²) distinguishes oscillatory from evanescent — the modified Helmholtz (∇² − κ²)u = 0 governs screened/Yukawa fields with decay length 1/κ. Level A [D03-B27], [D03-B28], [D03-B22].

**Biharmonic equation:** ∇⁴u = f — the squared Laplacian; governs thin-plate bending (∇⁴w = p/D with D the flexural rigidity → D08), Stokes stream functions in 2D viscous flow, and elastic equilibrium; *fourth order* means four boundary conditions (two per boundary — deflection + slope, or stress resultants) — the price of the higher-order operator, and the reason plate problems are technically harder than membrane problems. Level A [D03-B22], [D03-B27].

**Screened Poisson (Yukawa):** (∇² − μ²)φ = −ρ — Poisson with exponential screening; Green's function e^{−μr}/(4πr) decays on length 1/μ; physics: Debye screening in plasmas (→ D36), meson theory's historical form (Yukawa 1935 — the equation that predicted the pion's range), massive-field propagators (→ D21). *Units:* μ in m⁻¹ = inverse screening length. Level A [D03-B22], [D03-B51].

## 14.4 Parabolic equations: initial-value problems with infinite propagation speed

**Heat/diffusion equation:** ∂u/∂t = κ∇²u — κ the diffusivity; *units:* κ in m²/s (the dimensional fingerprint of diffusion — mean-square displacement ⟨x²⟩ = 2κt); fundamental solution the Gaussian heat kernel of §6.6; maximum principle (no interior extrema for t > 0 — temperature can't exceed initial/boundary maxima); smoothing is instantaneous but exponentially weighted — the infinite propagation speed that makes the backward problem ill-posed (§4.2, Tychonoff). Level A [D03-B27], [D03-B28].

**Telegraph equation:** ∂²u/∂t² + 2γ∂u/∂t − c²∇²u = 0 — damped wave equation interpolating between wave (γ → 0) and diffusion (γ → ∞, u_t = (c²/2γ)∇²u); describes signal propagation in cables/leaky transmission lines (→ D10/D12); the crossover frequency ω ~ γ separates wave-like (high-ω) from diffusion-like (low-ω) regimes — a concrete example of asymptotic regime analysis (§9). Level A [D03-B22].

**Fokker–Planck equation:** ∂P/∂t = −∇·(μP) + ∇·(D∇P) — the probability-density evolution for stochastic processes (drift μ, diffusion D); the PDE form of the Langevin equation's statistics (→ D07); stationary solutions satisfy zero-flux (∇·J = 0); detailed balance gives the Boltzmann/Gibbs equilibrium P ∝ e^{−V/kT} — *statistical mechanics as the steady state of a parabolic equation* (→ D02). *Units:* P in m⁻³ (3D) or m⁻¹, μ in m/s, D in m²/s. Level A [D03-B22], [D03-B27].

## 14.5 Hyperbolic equations: finite propagation speed and conservation

**Wave equation:** ∂²u/∂t² = c²∇²u — c the wave speed; scalar (acoustic pressure, → D10), vector (electromagnetic field components, → D11/D12), elastic (displacement, → D08); d'Alembert solution in 1D (§5.5), Huygens principle (odd dimensions only — §16.4), energy conservation ∫(u_t² + c²|∇u|²)dx const (§5B energy method); *units:* c in m/s, u whatever the field is. Level A [D03-B27], [D03-B28].

**Transport/advection equation:** ∂u/∂t + **v**·∇u = 0 — pure advection along characteristics dx/dt = **v**; solution u(x,t) = u₀(x − **v**t) — the profile translates rigidly; first-order, needs only initial data (no BCs on inflow-free problems — characteristics carry information); the simplest hyperbolic equation and the prototype of conservation laws (add source/sink → ∂u/∂t + ∇·**F**(u) = 0, the form of Euler equations §below). Level A [D03-B27], [D03-B28].

**Klein–Gordon equation:** (∂²/∂t² − c²∇² + ω₀²)φ = 0 — massive relativistic field; dispersion ω² = c²k² + ω₀² (mass gap ω₀ = mc²/ℏ); the wave equation with a mass term — appears as the classical field of spin-0 particles (→ D20/D21) and as the Proca equation's cousin for massive vector fields. Level A [D03-B22].

**Integrable-family equations:** sine-Gordon u_tt − u_xx + sin u = 0; KdV u_t + 6uu_x + u_xxx = 0; nonlinear Schrödinger iψ_t + ψ_xx + 2|ψ|²ψ = 0 — exactly solvable nonlinear equations with soliton solutions (§9.5's WKB fails here — integrability replaces perturbation; full treatment → Ch. 19, D49); *units:* each has its own scaling — the KdV coefficient 6 is conventional (scaling-dependent); these equations model shallow water, plasmas, optical fibers, Bose–Einstein condensates (→ D49/D26/D20). Level A [D03-B42], [D03-B45], [D03-B48].

**Euler equations (fluid):** ∂**v**/∂t + (**v**·∇)**v** = −∇p/ρ + ν∇²**v**, ∇·**v** = 0 — inviscid (ν = 0) or viscous momentum + incompressibility; the Navier–Stokes equation when ν > 0 (§5B, Millennium problem); *units:* **v** in m/s, p in Pa = kg/(m·s²), ν in m²/s; hyperbolic-ish (the Euler part) with the viscous term parabolic — a mixed-type system whose well-posedness is subtle (Level A for equations [D03-B46], [D03-B47]; the physics → D08).

**Maxwell's equations as PDE:** ∇·**E** = ρ/ε₀, ∇·**B** = 0, ∇×**E** = −∂**B**/∂t, ∇×**B** = μ₀**J** + μ₀ε₀∂**E**/∂t — a first-order symmetric hyperbolic system (§5B energy method applies — symmetric hyperbolic ⇒ well-posed, unlike Navier–Stokes); in vacuum reduces to the wave equation for each component with c = 1/√(μ₀ε₀) — *the wave speed is determined by the constitutive constants*; full physics → D11/D12. Level A [D03-B22], [D03-B27].

## 14.6 Quantum-type equations as mathematics

**Schrödinger equation:** iℏ∂ψ/∂t = −(ℏ²/2m)∇²ψ + Vψ — the fundamental quantum wave equation; *units:* ψ in m^{−3/2} (3D normalization ∫|ψ|²d³x = 1), V in J; its stationary version −(ℏ²/2m)∇²ψ + Vψ = Eψ is the eigenvalue problem of Ch. 4–5 (discrete spectrum for bound states, continuous for scattering); the equation is parabolic in t (first-order time) — which is why it smooths instantly like the heat equation but preserves L² norm (unitary evolution e^{−iHt/ℏ} — the spectral theorem of §10.5 in action). Level A [D03-B30], [D03-B22].

**Dirac equation:** (iℏγ^μ∂_μ − mc)ψ = 0 — the relativistic spin-½ equation; *first-order* in space-time derivatives (unlike Schrödinger's second-order space), guaranteeing finite propagation speed c; the γ^μ are 4×4 Dirac matrices satisfying the Clifford algebra {γ^μ,γ^ν} = 2η^{μν}; squared gives the Klein–Gordon equation plus spin terms — *the Dirac equation is the "square root" of the Klein–Gordon operator*; physics → D20/D21. Level A [D03-B30], [D03-B22].

**Proca equation:** ∂_μF^{μν} + m²A^ν = j^ν — the massive vector-field equation; reduces to Klein–Gordon for each component plus the Lorenz constraint; describes massive spin-1 fields (W/Z bosons, → D21); the mass term breaks gauge invariance — a mathematical statement with deep physical consequences. Level A [D03-B22].

## 14.7 Geometric equations: statements only

**Geodesic equation:** d²x^k/ds² + Γ^k_{ij}(dx^i/ds)(dx^j/ds) = 0 — extremals of length/energy on a manifold (§13.2); in GR it is the equation of free-fall (test particles follow geodesics of spacetime — the Einstein equivalence principle's mathematical content → D17); *units:* affine parameter s has units of length (or proper time); Γ has units of 1/length. Level A [D03-B39], [D03-B60].

**Einstein field equations:** G_{μν} + Λg_{μν} = (8πG/c⁴)T_{μν} — geometry (Einstein tensor G_{μν} = R_{μν} − ½Rg_{μν}) sourced by matter (stress-energy T_{μν}); a system of ten coupled nonlinear PDEs on the metric; *units:* G_{μν} in m⁻² (curvature), T_{μν} in J/m³ = Pa, the factor 8πG/c⁴ converts; vacuum (T = 0) gives Ricci-flat spacetimes whose linearization yields gravitational waves → D17. Level A for the equation [D03-B39]; the physics → D17.

**Yang–Mills equations:** D_μF^{μν} = J^ν with F_{μν} = ∂_μA_ν − ∂_νA_μ + [A_μ,A_ν] — nonabelian gauge-field equations (the [A,A] commutator term is the nonlinearity that makes QCD/QFT hard — confinement and mass gap are open problems, Part 12); for abelian G = U(1) reduces to Maxwell. Level A for the equation [D03-B39], [D03-B36]; physics → D21.

## 14.8 The equation catalog table

| Equation | Canonical form | Type | Key parameter | Solution technology | Physics home |
|---|---|---|---|---|---|
| Harmonic oscillator | ẍ+ω²x=0 | ODE | ω [s⁻¹] | trig functions | D02 |
| Bessel | x²y″+xy′+(x²−ν²)y=0 | ODE | ν, x=kr | J/Y/I/K (§8.2) | D10/D08 |
| Airy | y″−xy=0 | ODE | turning point | Ai/Bi (§8.3) | D20/D26 |
| Legendre | (1−x²)y″−2xy′+l(l+1)y=0 | ODE | l∈ℤ | P_l, Y_l^m (§8.4) | D20/D17 |
| Mathieu | y″+(a−2q cos2x)y=0 | ODE | q | ce_n, se_n (§8.11) | D26/D42 |
| Laplace | ∇²φ=0 | elliptic | — | harmonics, Green (§6) | D11/D17 |
| Poisson | ∇²φ=−ρ/ε | elliptic | source | Newtonian potential | D11/D17 |
| Helmholtz | (∇²+k²)u=0 | elliptic* | k [m⁻¹] | eigenfunctions, Green | D10/D11/D20 |
| Yukawa | (∇²−μ²)φ=−ρ | elliptic | μ [m⁻¹] | screened Green | D21/D36 |
| Biharmonic | ∇⁴u=f | elliptic | order 4 | plate theory | D08 |
| Heat | u_t=κ∇²u | parabolic | κ [m²/s] | heat kernel (§6.6) | D02/D07 |
| Telegraph | u_tt+2γu_t−c²∇²u=0 | parabolic↔hyperbolic | γ [s⁻¹] | transform methods | D10/D12 |
| Fokker–Planck | P_t=−∇·μP+∇·D∇P | parabolic | D [m²/s] | spectral, steady states | D07 |
| Wave | u_tt=c²∇²u | hyperbolic | c [m/s] | d'Alembert, Huygens | D10/D11/D08 |
| Transport | u_t+**v**·∇u=0 | hyperbolic | **v** | characteristics | D08/D26 |
| Klein–Gordon | (□+ω₀²)φ=0 | hyperbolic | ω₀ | modified Bessel | D20/D21 |
| sine-Gordon/KdV/NLS | nonlinear | hyperbolic-ish | — | IST, solitons (Ch.19) | D49 |
| Euler/Navier–Stokes | v_t+(v·∇)v=−∇p/ρ+ν∇²v | mixed | ν [m²/s] | energy method, weak sol. | D08 |
| Maxwell | ∇×B=μ₀J+μ₀ε₀E_t etc. | hyperbolic (symmetric) | c=1/√(μ₀ε₀) | vector potentials, Mie | D11/D12 |
| Schrödinger | iℏψ_t=−(ℏ²/2m)∇²ψ+Vψ | parabolic (unitary) | ℏ [J·s] | spectral theory, WKB | D20 |
| Dirac | (iℏγ^μ∂_μ−mc)ψ=0 | hyperbolic (first-order) | m | spinor reps | D20/D21 |
| Proca | ∂_μF^{μν}+m²A^ν=j^ν | hyperbolic | m | massive vector | D21 |
| Geodesic | ẍ^k+Γ^k_{ij}ẋ^iẋ^j=0 | ODE on manifold | metric g | geodesic flow | D17 |
| Einstein | G_{μν}+Λg_{μν}=(8πG/c⁴)T_{μν} | geometric PDE system | G,c | numerical relativity | D17 |
| Yang–Mills | D_μF^{μν}=J^ν | gauge PDE | coupling g | lattice, perturbation | D21 |

*Helmholtz marked elliptic*: its principal symbol is definite, but with k² > 0 the operator ∇²+k² is *indefinite* — the spectral signature of wave propagation; the correct classification is "elliptic-type with oscillatory kernel" — the boundary-condition type (radiation vs Dirichlet) decides whether the problem is elliptic-boundary-value or scattering. Level A for the table entries [D03-B22], [D03-B27], [D03-B28], [D03-B51].

## 14.9 Symbols, units, and the c/ℏ policy

**Dimensional consistency as a diagnostic.** Every term in a physical equation must have the same units — checking dimensions is the first test of any derivation and catches most errors (Worked examples throughout this treatise include explicit unit checks for this reason). The recurring dimensionless groups: Reynolds number Re = UL/ν (inertia/viscosity → D08), Mach number Ma = U/c (flow speed/wave speed), Knudsen number Kn = λ/L (molecular mean free path/system size — the continuum limit Kn ≪ 1 is *why* fluid equations work → D08/D26), WKB parameter ℏ/S (action scale → D20), and the fine-structure constant α = e²/(4πε₀ℏc) ≈ 1/137 (the strength of electromagnetism — Level A CODATA). Level A.

**The c and ℏ policy.** This treatise follows the standard physics convention: equations are written in SI units unless stated; c and ℏ are kept explicit where their presence carries information (relativistic/quantum regimes) and set to 1 in formal developments where only the structure matters (natural units, stated explicitly when used). The ℏ → 0 limit is the classical limit (§9.5 WKB); c → ∞ is the nonrelativistic limit; both are *singular* limits whose asymptotic analysis (§9) is nontrivial — the reason "taking ℏ → 0" is a research subject (semiclassical analysis → D20), not a trivial substitution. Level A as convention; Level B for the limit subtleties (standard mathematical-physics knowledge).

**Figure 14.1 (described).** A "periodic-table" style chart of the equation archive: rows grouped by PDE type (elliptic/parabolic/hyperbolic/geometric), columns showing canonical form, characteristic feature (spectrum type, propagation speed, smoothing), and the special-function family of Ch. 8 that solves it — e.g., Helmholtz row connects to Bessel/Airy/Legendre; heat row to heat kernel/Gaussian; wave row to d'Alembert/Huygens. Arrows trace the confluence limits: telegraph → wave (γ→0) and → diffusion (γ→∞); Helmholtz → Laplace (k→0); Klein–Gordon → wave (ω₀→0); Yukawa → Poisson (μ→0). The figure visualizes the archive's deepest fact: the equations form a connected web of limits and degenerations, and the special functions are the eigenfunctions at each node.

**Worked example 14.1 — dimensional analysis of the Yukawa screening length.** The Yukawa equation (∇² − μ²)φ = −ρ has Green's function G(r) = e^{−μr}/(4πr) — check units: ∇²G has units G/m²; μ²G has units G·μ²; for the equation ∇²G − μ²G = −δ³(r), δ³ has units m⁻³, so G must have units m⁻¹ — and e^{−μr}/(4πr) has units 1/m ✓ (μr dimensionless requires μ in m⁻¹). The screening length ℓ_D = 1/μ: for a plasma with Debye length λ_D = √(ε₀kT/ne²) (→ D36), μ = 1/λ_D. *Number:* for n = 10¹⁸ m⁻³ electrons at T = 300 K: λ_D = √(8.85e-12×1.38e-23×300/(1e18×(1.6e-19)²)) = √(3.664e-32/2.566e-20) = √(1.428e-12) ≈ 1.20×10⁻⁶ m ≈ 1.2 μm — the range over which Coulomb interactions are screened in a weakly ionized gas. Level A for mathematics and standard plasma formula → D36.

---

## SESSION CONTINUITY RECORD (Installment 12)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          5 — Fundamental Laws, Principles & Equations
                       (Ch. 14 — in progress; §14.1–14.9 written)
CURRENT CHAPTER:       Ch. 14 — The Equation Archive (COMPLETE
                       this installment at survey/catalog level)
COMPLETED SECTIONS:    §14.1 three equation types (exact law/
                       constitutive/model), principal-symbol
                       classification recap predicting behavior;
                       §14.2 ODE canon — harmonic oscillator,
                       Airy, Bessel, Legendre, Kummer/₂F₁,
                       Mathieu, each with symbols/units/validity;
                       §14.3 elliptic — Laplace (max principle),
                       Poisson (sources, gravitational ∇²Φ=4πGρ),
                       Helmholtz (∇²+k², k=ω/c, radiation vs
                       Dirichlet, modified Helmholtz screening),
                       biharmonic (∇⁴, plates →D08, 4 BCs),
                       Yukawa screened Poisson (Debye, meson);
                       §14.4 parabolic — heat/diffusion (κ m²/s,
                       ⟨x²⟩=2κt, infinite propagation speed,
                       backward ill-posed), telegraph (γ crossover
                       ω~γ wave↔diffusion), Fokker–Planck
                       (drift/diffusion →D07, detailed balance
                       →Boltzmann); §14.5 hyperbolic — wave
                       (c, Huygens odd-dim, energy conservation),
                       transport/advection (characteristics,
                       conservation-law form), Klein–Gordon
                       (dispersion ω²=c²k²+ω₀² mass gap),
                       integrable family sine-Gordon/KdV/NLS
                       (→Ch.19/D49), Euler/Navier–Stokes
                       (v_t+(v·∇)v=−∇p/ρ+ν∇²v, ∇·v=0, mixed type,
                       Millennium link), Maxwell as first-order
                       symmetric hyperbolic system (c=1/√(μ₀ε₀));
                       §14.6 quantum-type — Schrödinger
                       (iℏψ_t=−ℏ²∇²ψ/2m+Vψ, parabolic-unitary,
                       spectral theorem link), Dirac
                       ((iℏγ^μ∂_μ−mc)ψ=0, first-order,
                       Clifford algebra, KG square root),
                       Proca (∂_μF^{μν}+m²A^ν=j^ν, massive
                       vector, gauge breaking); §14.7 geometric —
                       geodesic eq (=GR free fall →D17),
                       Einstein field equations G_{μν}+Λg_{μν}=
                       (8πG/c⁴)T_{μν} (10 coupled nonlinear
                       PDEs, →D17), Yang–Mills D_μF^{μν}=J^ν
                       (nonabelian commutator, mass gap open
                       →D21); §14.8 catalog table 24 equations
                       (form/type/parameter/technology/physics
                       home) + Helmholtz classification nuance;
                       §14.9 units conventions — dimensional
                       groups Re/Ma/Kn/WKB/α, c/ℏ policy
                       (explicit vs natural units, singular
                       limits ℏ→0, c→∞); Figure 14.1 periodic-
                       table description; Worked 14.1 Yukawa
                       Green's function units + Debye length
                       λ_D≈1.2 μm for n=1e18 m⁻³, T=300 K.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 Ch.15 theoretical frameworks
                       COMPLETE SCOPE (§15.1–15.8): operator-
                       theoretic framework (physics as spectral
                       problem); symmetry/group framework;
                       variational framework; geometric
                       framework; asymptotic framework;
                       integrable framework (Lax pairs,
                       isospectral flows, solitons →D49);
                       distributional/rigged-Hilbert-space
                       framework (Gelfand triple →D20);
                       comparison table (what each predicts/
                       where it fails). Then Parts 7–15.
REMAINING SECTIONS (Part 3 residual): §3.8 special-functions concept
                       entry still optional pending audit
APPROXIMATE WORD COUNT: 3,894 (wc -w); cumulative
                       65,515 of 80,000 target
SOURCES CONSULTED:     Courant–Hilbert [B06]; Whittaker–Watson
                       [B07]; Bateman project [B14]; DLMF [B51];
                       Morse–Feshbach [B22]; Arfken [B19]; Boas
                       [B20]; Riley [B21]; Ince [B12]; Titchmarsh
                       [B13]; Evans [B27]; John [B28]; Strauss
                       [B29]; Bender–Orszag [B23]; Olver 1974
                       [B24]; Andrews–Askey–Roy [B43]; Drazin–
                       Johnson [B45]; Ablowitz–Clarkson [B42];
                       Calogero–Degasperis [B48]; Reed–Simon
                       [B30]; Ladyzhenskaya [B46]; Temam [B47];
                       Kobayashi–Nomizu [B39]; Nakahara [B36]
EQUATIONS DOCUMENTED:  catalog of ~24 canonical equations with
                       forms/types/parameters (see §14.8 table);
                       Yukawa G(r)=e^{−μr}/4πr units m⁻¹;
                       Debye λ_D=√(ε₀kT/ne²)≈1.2e-6 m example;
                       telegraph→wave/diffusion limits;
                       Helmholtz dispersion ω=ck;
                       Schrödinger parabolic-unitary structure;
                       Dirac Clifford {γ^μ,γ^ν}=2η^{μν};
                       EFE G_{μν}+Λg_{μν}=(8πG/c⁴)T_{μν};
                       YM F_{μν}=∂_μA_ν−∂_νA_μ+[A_μ,A_ν].
IMPORTANT CONCEPTS ESTABLISHED: three equation types (exact/
                       constitutive/model); principal-symbol
                       classification predicts behavior;
                       ODE canon = SL problems → Ch.8 functions;
                       elliptic=boundary-value/no propagation/
                       maximum principle; parabolic=initial-value/
                       infinite speed/smoothing; hyperbolic=
                       finite speed/characteristics/conservation;
                       Helmholtz indefinite-elliptic nuance;
                       telegraph interpolation; Fokker–Planck
                       →statistical mechanics; integrable
                       family →IST/Ch.19; Euler/NS mixed type;
                       Maxwell symmetric hyperbolic well-posed;
                       Schrödinger parabolic-unitary; Dirac
                       first-order square root of KG; geometric
                       equations as statements →D16/D17/D21;
                       dimensional groups Re/Ma/Kn/α; c/ℏ
                       policy and singular limits.
UNRESOLVED RESEARCH QUESTIONS: (carried) Navier–Stokes 3D
                       regularity (now anchored in Ch.14
                       catalog); Yang–Mills mass gap; Calderón
                       stability; inverse spectral problems;
                       low-regularity well-posedness; quantum
                       unique ergodicity; resurgence gap.
KNOWN ERRORS REQUIRING REVIEW: none in Inst-12; Inst-08
                       artifacts corrected pre-finalization
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-13.md —
                       Part 6 Ch. 15 THEORETICAL FRAMEWORKS
                       (§15.1–15.8): operator-theoretic
                       framework (physics= spectral problem,
                       self-adjointness→real spectra); symmetry/
                       group framework (groups generate equations,
                       reps as decomposition); variational
                       framework (laws as critical points,
                       direct methods); geometric framework
                       (fields as sections, gauge as
                       connection); asymptotic framework
                       (multiscale physics, WKB=semiclassical
                       →D20); integrable framework (Lax pairs,
                       isospectral flows, solitons as math
                       objects →D49); distributional/rigged-
                       Hilbert framework (Gelfand triple
                       Φ⊂H⊂Φ′ →D20); comparison table (what
                       each framework predicts/where fails).
                       Target ~5k words; worked example:
                       same problem (e.g., 1D infinite well or
                       free particle) solved in 3 frameworks
                       showing the unity. Then Part 7 Ch.16
                       archetypes in Inst-14.
```