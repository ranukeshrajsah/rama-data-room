---
title: "PHYSICS DOMAIN 36 — PLASMA PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-03.md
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
actual_word_count: "7,019 (this installment; measured via `wc -w`)"
completion_status: "IN PROGRESS — Installments 1–3 of 10 (see SESSION CONTINUITY RECORD)"
academic_level: "Graduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector/multivariable calculus; complex analysis (contours, residues);"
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
ACTUAL WORD COUNT:      7,019 (this installment; measured via `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installments 1–3 of 10 (see SESSION CONTINUITY RECORD)
ACADEMIC LEVEL:         Graduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/multivariable calculus; complex analysis (contours, residues);
                        ODE/PDE theory; Fourier analysis; probability theory
PRIMARY SUBJECTS:       Mathematical apparatus of plasma physics: coordinates, ordering,
                        spectral methods, kinetic theory, numerical methods
RELATED DOMAINS:        PHYS-D03 (math), D07 (stat mech), D08 (fluids), D11 (EM), D16 (SR),
                        D20 (QM), D31–35 (astrophysics), D42 (computational), D45 (accelerators)
MATHEMATICAL REQUIREMENTS: Differential geometry of flux surfaces; complex analysis;
                        asymptotic methods; numerical analysis
EXPERIMENTAL REQUIREMENTS: None assumed; computational methods documented for reference
PRIMARY SOURCES:        Vlasov (1938); Landau (1946); Bernstein (1960); CGL (1956);
                        Kennel & Engelmann (1966); Braginskii (1965)
SECONDARY SOURCES:      Krall & Trivelpiece; Chen; Boyd & Sanderson; Gurnett & Bhattacharjee;
                        Fitzpatrick; Nicholson; Treumann & Baumjohann; Stix; Bittencourt;
                        Bellan; Hutchinson; Hazeltine & Waelbroeck; Hasegawa; Kulsrud; Spitzer;
                        Shkarofsky; Dendy; Swanson; Biskamp
KNOWN LIMITATIONS:      Part 4 §§4.1–4.5 covered; ~1,960 allocated words remain (Part 4 allocation
                        ~9,000; this installment 7,019) — deferred to Installment 04 opening;
                        Installments 4–10 pending
NEXT INSTALLMENT:       PHYS-D36-Inst-04.md (Part 4 remainder + Part 5 §§5.1–5.6)
```

**Installment:** 03 · **Parts covered:** Part 4 §§4.1–4.5 (Mathematical Foundations) · **Evidence classification:** claims carry Level A–E epistemic tags with `[D36-Bnn]` source keys per `plan/BIBLIOGRAPHY.md` and standards addendum S2.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

Plasma physics is unusual among physical disciplines in that its governing equations are not a single closed system but a *hierarchy*: the exact description (Vlasov–Maxwell–Poisson) is seven-dimensional and almost never solvable in closed form, so practical theory proceeds through a sequence of controlled reductions — guiding-center equations, two-fluid equations, single-fluid MHD, gyrokinetics — each valid in a defined asymptotic regime. The mathematics of Part 4 is the machinery that makes these reductions rigorous rather than ad hoc: the coordinate systems in which toroidal geometry becomes tractable (§4.1), the ordering schemes that justify dropping terms (§4.2), the spectral and contour methods that turn linear kinetic theory into algebra (§4.3), the distribution-function calculus on which all kinetic physics rests (§4.4), and the numerical discretizations that make the unsolvable computable (§4.5). Every subsequent part of this treatise presumes this apparatus; the equations catalogued in Part 5 are meaningless without the orderings that define their domains of validity.

## 4.1 Vector and tensor calculus for plasma physics

### 4.1.1 Curvilinear coordinates: cylindrical, spherical, and flux coordinates

Plasma problems are rarely Cartesian. Discharge tubes and pinches are naturally cylindrical; magnetospheres and stellar interiors are spherical or dipolar; tokamaks and stellarators demand coordinates adapted to nested magnetic surfaces. The vector calculus machinery is identical in all cases — only the metric changes.

In general curvilinear coordinates (u¹, u², u³) with scale factors h_i, the gradient, divergence, and curl are

∇f = Σ_i (1/h_i)(∂f/∂u^i) **ê**_i,
∇·**A** = (1/(h₁h₂h₃)) Σ_i ∂/∂u^i (A_i h_j h_k / h_i · h_i),
i.e. ∇·**A** = (1/J) Σ_i ∂(A_i J/h_i)/∂u^i where J = h₁h₂h₃,
∇×**A** components follow from the same Jacobian structure.

The two cases used constantly in plasma work: **cylindrical** (r, θ, z) with h_r = 1, h_θ = r, h_z = 1 gives ∇·**A** = (1/r)∂(rA_r)/∂r + (1/r)∂A_θ/∂θ + ∂A_z/∂z — the form in which Z-pinch equilibrium, cylindrical Langmuir probes, and screw-pinch stability are written; and **spherical** (r, θ, φ) with h_r = 1, h_θ = r, h_φ = r sinθ — the form of magnetospheric dipole fields, where ∇·**B** = 0 in spherical coordinates produces the familiar (1/r²)∂(r²B_r)/∂r flux-conservation form (Level A; src: [D36-B39], [D36-B47]).

The third case — **flux coordinates** — is the distinctive contribution of plasma geometry. In an axisymmetric torus the poloidal flux ψ labels nested surfaces; writing the field in Boozer coordinates (ψ, θ_B, ζ_B) with Jacobian J(ψ,θ,ζ), the contravariant field components reduce to

B^θ = β(ψ) + ι'(ψ)·(...) , B^ζ = ι(ψ)B^θ,

where ι(ψ) is the rotational transform and primes denote d/dψ; the field lines are *straight* in these coordinates, so a field line is a line of constant (θ − ιζ). The Jacobian J is the single geometric object carrying all toroidal complexity: it appears in every bounce average, every neoclassical transport coefficient, and every gyrokinetic equation. Hamada coordinates straighten both **B** and the current; general **flux coordinates** need no straightening at all, at the price of more complicated metric coefficients. The practical upshot: equilibrium (Part 6) is solved in real-space (R,Z) coordinates via Grad–Shafranov, then the solution is *mapped* into flux coordinates for transport and stability — the two descriptions are equivalent but serve different computational purposes (Level A; src: [D36-B46], [D36-B48]).

The **metric tensor** formulation makes this systematic: with g_ij = (∂**x**/∂u^i)·(∂**x**/∂u^j), the contravariant metric g^{ij} and its determinant g enter every differential operator; the covariant divergence of a vector is (1/√g)∂(√g A^i)/∂u^i, and the Laplacian — which appears in Poisson's equation and in the Grad–Shafranov operator Δ* — is (1/√g)∂(√g g^{ij}∂f/∂u^j)/∂u^i. In flux coordinates √g = J, so every flux-surface average carries an explicit J weight that must not be dropped when approximating shaped plasmas as circular (Level A; src: [D36-B48], [D36-B46]).

A worked geometric example fixes the scale: for a circular tokamak of major radius R₀ = 3 m and minor radius a = 1 m, the cylindrical-to-flux-coordinate Jacobian J ≈ R ≈ R₀(1 + ε cosθ) with ε = a/R₀ ≈ 0.33 — the inboard midplane (θ = π) has J ≈ 2 m while the outboard (θ = 0) has J ≈ 4 m, a factor-of-two variation that directly produces the up–down and in–out asymmetries in banana-orbit widths, neoclassical transport, and turbulent fluxes. Any calculation that averages over θ without the J weight is wrong by O(ε) — which for a tokamak is the same order as the effect being computed (Level A; src: [D36-B48], [D36-B55]).

### 4.1.2 Vector identities for MHD manipulation

Plasma dynamics generates specific recurring vector identities; knowing them prevents sign and index errors. The two most important:

**Magnetic-force form.** Using **j** = ∇×**B**/μ₀ and ∇·**B** = 0,

**j**×**B** = (1/μ₀)(∇×**B**)×**B** = −∇(B²/2μ₀) + (**B**·∇)**B**/μ₀
= −∇(B²/2μ₀) + **B**·∇**B**/μ₀ − ∇×(**B**×**B**)/μ₀,

which decomposes the Lorentz force into a *magnetic-pressure* gradient −∇(B²/2μ₀) and a *magnetic-tension* term (**B**·∇)**B**/μ₀ — the latter vanishing for straight field lines and producing the restoring force on bent field lines that drives Alfvén waves (Level A; src: [D36-B47], [D36-B50]).

**Induction identity.** For the ideal induction equation ∂**B**/∂t = ∇×(**u**×**B**) = −∇×(**B**×**u**), the Lie-transport form is more illuminating: ∂**B**/∂t = ∇×(**u**×**B**) is equivalent to the statement that **B** is Lie-transported by the flow — see §4.1.3.

**Plasma-specific product rules** used in drift derivations: ∇×(f**A**) = f∇×**A** + ∇f×**A**; **E**×**B** drift follows from eliminating **E**⊥ between the electron momentum equation and ∇×**B** = μ₀**j**; and the identity ∇·(**B**×(∇×**B**)) = (∇×**B**)·(∇×**B**) − **B**·∇×(∇×**B**) converts field-line-curvature terms into flux-surface averages in stability calculations (Level A; src: [D36-B39], [D36-B48]).

### 4.1.3 Lie derivative, Lie transport, and the frozen-in theorem

The **Lie derivative** £_**u** **B** = **u**·∇**B** − **B**·∇**u** + **B**(∇·**u**) measures how a vector field **B** changes along the flow of **u**. The ideal-MHD induction equation can be written exactly as

∂**B**/∂t = £_**u** **B** − **B**(∇·**u**) = ∇×(**u**×**B**) − **u**(∇·**B**),

which is the mathematical content of Alfvén's frozen-in theorem (§3.3.3): in ideal MHD the magnetic field is *Lie-transported* — field lines move with the fluid, flux is conserved, and magnetic topology cannot change (Level A; src: [D36-B47], [D36-B5]). The Lie-derivative form is the natural language for general-relativistic MHD, for non-ideal extensions (resistive term ∝ η∇×∇×**B** breaks Lie transport locally at current sheets), and for the geometric formulation of reconnection: reconnection *is* the failure of £_**u** **B** = 0, so reconnection rate is literally the rate of Lie-transport violation (Level A; src: [D36-B15], [D36-B47]).

For toroidal geometry the Jacobian of the coordinate map (R(ψ,θ,ζ), Z(ψ,θ,ζ)) encodes the shaping — elongation, triangularity, Shafranov shift — and enters every flux-surface average ⟨A⟩ = ∮A J dθdζ / ∮J dθdζ. Because J varies strongly with θ in shaped plasmas (up to factors of 2–3 between inboard and outboard midplane), all neoclassical coefficients and all gyrokinetic nonlinear terms carry explicit J-dependence; this is why flux coordinates are essential and Cartesian-aligned grids are inadequate for tokamak transport theory (Level A; src: [D36-B48], [D36-B55]).

## 4.2 Differential equations and ordering

### 4.2.1 Guiding-center equations and adiabatic invariants (mathematical form)

The single-particle Lorentz equation m dv/dt = q(**E** + **v**×**B**) is a stiff ODE: the gyromotion has frequency Ω_c = qB/m and timescale Ω_c⁻¹ ~ 10⁻¹⁰–10⁻⁸ s, while drift and bounce motions are 10³–10⁶ times slower. Averaging over the fast gyrophase yields the **guiding-center equations** — a reduced ODE system for the drift velocity **v**_gc and the guiding-center position **R**:

m d**v**_∥/dt = q**E**_∥ − μ∇_∥B − m **v**_∥² **κ**·∇B/|B| + ..., 
d**R**/dt = **v**_∥ **b** + **v**_D (grad-B, curvature, polarization drifts).

The three **adiabatic invariants** — μ = mv_⊥²/(2B) (first), J = ∮mv_∥ds (second, bounce), Φ = ∮**A**·dl (third, drift) — are integrals of the slow motion that are conserved to exponentially small order in the slowness parameter ε = ρ/L ≪ 1. The mathematical content of adiabatic invariance is the **action-angle formalism**: near-integrable Hamiltonian systems have conserved actions to all orders in the perturbation series, with breakdown only at separatrix crossings — which is precisely what happens at the mirror loss cone and during magnetic reconnection (Level A; src: [D36-B47], [D36-B37]). The detailed physics of these equations is Part 5 §5.2; here the point is that they are *derived* by asymptotic expansion in ε, not postulated (Level A; src: [D36-B39], [D36-B42]).

### 4.2.2 The plasma PDE system and its classification

The fundamental PDEs of plasma physics, classified by their mathematical type:

- **Vlasov equation** ∂f_s/∂t + **v**·∇_**r**f_s + (q_s/m_s)(**E** + **v**×**B**)·∇_**v**f_s = C[f_s]: first-order *hyperbolic* in the 6+1-dimensional (r,v,t) space. Its characteristics are exactly the particle orbits in the self-consistent fields — the method of characteristics is why Vlasov reduces to orbit integration and why PIC methods exist (Level A; src: [D36-B5], [D36-B42]).
- **Maxwell equations**: hyperbolic wave equations for **E** and **B** propagating at c; in the plasma context they supply the fields in Vlasov–Maxwell self-consistency.
- **Two-fluid equations**: mixed hyperbolic–parabolic system; the momentum equations are hyperbolic (acoustic/Alfvénic characteristics), while resistive/viscous terms make them parabolic-dissipative.
- **Ideal MHD**: hyperbolic system of conservation laws — the equations are the Euler equations with the **B**-field carried by induction; smooth solutions propagate on fast, slow, and Alfvén characteristics, and *shocks* are the weak solutions where characteristics cross (Level A; src: [D36-B47], [D36-B39]).
- **Grad–Shafranov equation** Δ*ψ = −μ₀R² dp/dψ − FF'/(μ₀)·(2π)⁻¹... : an *elliptic* PDE — equilibrium is a boundary-value problem, not a wave problem; this elliptic–hyperbolic split is why MHD stability analysis separates equilibrium solving from time evolution (Level A; src: [D36-B46], [D36-B48]).
- **Fokker–Planck equation**: parabolic diffusion equation in velocity space — irreversible relaxation toward Maxwellian (Level A; src: [D36-B19], [D36-B36]).

The classification is not pedantry: it determines which boundary conditions are physical, which numerical schemes are stable, and which approximation (kinetic vs fluid vs MHD) is self-consistent (§4.2.3).

Two consequences deserve emphasis. First, the **characteristic structure** of each system dictates the physical propagation: for hyperbolic systems information travels along characteristics at finite speeds (Alfvén speed for shear modes, sound speeds for compressional modes, c for electromagnetic modes); for parabolic systems (diffusion, Fokker–Planck) information propagates instantaneously in principle — a mathematical artifact of the continuum limit that is physically harmless because diffusion speeds are negligible. Second, the **mixed-type** nature of MHD — hyperbolic in time evolution but elliptic in equilibrium — is why tokamak stability analysis separates the Grad–Shafranov solve (elliptic boundary value) from the perturbation evolution (hyperbolic initial value): the equilibrium sets the coefficients, the dynamics explores the spectrum (Level A; src: [D36-B47], [D36-B39]).

### 4.2.3 Ordering schemes: ε-expansions and Chapman–Enskog

Plasma theory's central technique is *ordered asymptotic expansion* in small parameters. The two master parameters:

**ε = ρ/L** (gyroradius over gradient scale): ε ≪ 1 justifies guiding-center and gyrokinetic reduction; ε ~ 1 requires full-orbit kinetics.

**ω/Ω_c** (wave frequency over cyclotron frequency): ω ≪ Ω_ci justifies MHD; ω ~ Ω_ci requires cyclotron-resonant kinetic theory.

The **Chapman–Enskog ordering** — developed for neutral gases and imported to plasmas — expands the distribution function f = f⁽⁰⁾ + f⁽¹⁾ + ... in powers of the collision parameter, with f⁽⁰⁾ = local Maxwellian and each order determined by solvability conditions. It yields the transport coefficients (Spitzer resistivity, thermal conduction) as integrals over the Maxwellian and is the rigorous basis of fluid closures (§5.4) (Level A; src: [D36-B36], [D36-B19]). Its plasma complication: in fusion-relevant plasmas the collision parameter is often *not* small (§3.4.4), so Chapman–Enskog must be supplemented or replaced by neoclassical or turbulent closures — the ordering fails gracefully only where the physics is nearly collisional (Level A; src: [D36-B55]).

The **two-fluid ordering** (CGL, 1956) treats electrons and ions as separate fluids with mass-ratio expansion m_e/m_i ≪ 1: electrons respond instantaneously to maintain quasineutrality, ions carry the inertia. The **gyrokinetic ordering** adds ε = ρ/L and ω/Ω_i ≪ 1 with k_⊥ρ_i finite — keeping finite-Larmor-radius effects while averaging over gyrophase (Level A; src: [D36-B8], [D36-B55]). Each ordering is a *contract* specifying what is kept, what is dropped, and what error is incurred — the discipline that separates plasma theory from curve-fitting (Level A; src: [D36-B39], [D36-B42]).

### 4.2.4 Singular perturbation and boundary layers

When the ordering parameter multiplies the highest derivative, the problem is *singularly perturbed*: the reduced equation has fewer solutions than the full one, and thin **boundary layers** appear where the dropped terms matter locally. The plasma examples are canonical:

- **The sheath**: quasineutral MHD/two-fluid equations hold in the bulk, but near a wall the Debye-scale charge separation is essential; the sheath is a λ_D-thick layer where quasineutrality fails and the potential drops by ~3–5 k_BT_e/e (Level A; src: [D36-B38], [D36-B53]).
- **The shock**: ideal MHD conserves entropy; shocks are thin dissipative layers where resistivity/viscosity regularize the discontinuity — the Rankine–Hugoniot jump conditions are the *outer* matching conditions, and the internal structure is a kinetic boundary layer (Level A; src: [D36-B47]).
- **The reconnection layer**: ideal frozen-in flux breaks down in a current sheet of thickness ~d_i or smaller; the Sweet–Parker layer is the resistive boundary layer whose thickness is set by the balance of inflow advection and resistive diffusion (Level A; src: [D36-B15]).

The mathematical tool is **asymptotic matching**: solve the outer (reduced) problem and the inner (layer) problem separately, then match in the overlap region — the same machinery as Prandtl's boundary-layer theory, transplanted to plasma physics (Level A; src: [D36-B39], [D36-B47]).

A subtlety specific to plasma physics is that the boundary layer may be *kinetic*, not just fluid-diffusive: the sheath and the reconnection layer both require solving the Vlasov equation in the layer region because the ordering parameter fails precisely where particle orbits become non-adiabatic (particles crossing the separatrix, particles with v_∥ → 0 at a mirror point). This is why modern reconnection theory uses **asymptotic matching between fluid outer regions and kinetic inner diffusion regions** — the "two-scale" or "boundary-layer" reconnection models — rather than a single fluid description throughout (Level A; src: [D36-B15], [D36-B55]).

## 4.3 Fourier and spectral methods

### 4.3.1 Fourier and Laplace transforms

Plane-wave decomposition f(**r**,t) = ∫ f̂(**k**,ω) e^{i(**k**·**r**−ωt)} d**k**dω converts spatial derivatives to i**k** and time derivatives to −iω, turning every linear PDE into algebraic equations. The **dispersion relation** D(**k**,ω) = 0 — the condition for nontrivial solutions — is the master equation of plasma wave theory: every wave mode, instability, and damping rate is a root of D (Level A; src: [D36-B50], [D36-B42]).

The **Laplace transform** f̃(s) = ∫₀^∞ f(t)e^{−st}dt is used instead of Fourier when the initial-value problem has f(0) ≠ equilibrium — it handles causality automatically and its inversion contour deformation produces the Landau prescription (§4.3.2) (Level A; src: [D36-B42], [D36-B51]).

### 4.3.2 Dispersion-relation formalism and the Landau contour

For a perturbed Vlasov plasma, linearization (§4.4.3) gives a response function whose zeros are the normal modes. The dispersion function for electrostatic waves is D(k,ω) = 1 + Σ_s (ω_ps²/k²) ∫ ∂f_s0/∂v / (v − ω/k) dv; the integral diverges at the resonance v = ω/k for real ω, so ω must be treated as complex and the integration contour deformed — the **Landau contour**, which passes *below* the pole at v = ω/k for real ω, is the causal prescription. Deforming the contour and evaluating residues produces the damping: the pole contribution is imaginary and negative for ∂f₀/∂v < 0 (Maxwellian), giving Landau damping — a collisionless decay that is *not* dissipation in the usual sense but phase-mixing of particles moving at the wave phase velocity (Level A; src: [D36-B7], [D36-B42]).

The analytic structure matters: D(k,ω) has branch cuts and poles in the complex-ω plane whose locations determine mode stability (Im ω > 0 = growth), and the **plasma dispersion function** Z(ζ) (§4.4.4) is the universal special function encapsulating this structure (Level A; src: [D36-B50], [D36-B42]).

A practical point on analytic continuation: for a *real* frequency ω, the response function is evaluated on the real-ζ axis by deforming the v-integration contour to pass below the pole at v = ω/k — equivalently, by giving ω a small positive imaginary part (ω → ω + i0⁺) and letting the pole move into the lower half-plane. For *complex* ω, the pole at v = ω/k may cross the real-v axis, at which point the Landau prescription switches from "pole below contour" to "pole above contour" — the discontinuity across the real-ω axis is precisely the damping: the jump in the response function is the imaginary part of the susceptibility, and the residue at the pole gives the resonant-particle contribution (Level A; src: [D36-B42], [D36-B51]). This is the mathematical origin of the rule that "damping = pole contribution" used throughout wave theory.

### 4.3.3 Bessel functions and gyroaveraging

Gyromotion is periodic at Ω_c, so the natural expansion is in **Bessel functions** J_n(b), where the argument b = k_⊥v_⊥/Ω_c is the ratio of Larmor radius to perpendicular wavelength — the **finite-Larmor-radius** parameter. The Vlasov response to a wave with perpendicular wavenumber k_⊥ contains sums Σ_n J_n²(b) over cyclotron harmonics n: the n = 0 term is the drift-kinetic limit (k_⊥ρ ≪ 1), while n ≥ 1 terms give cyclotron-resonant coupling at ω ≈ nΩ_c. In the guiding-center/gyrokinetic reduction, the **gyroaverage** ⟨A⟩ = (1/2π)∮A dφ over gyrophase is performed analytically; its Fourier-Bessel representation is why Bessel functions appear everywhere from Bernstein modes to neoclassical ripple transport (Level A; src: [D36-B50], [D36-B9], [D36-B55]).

For large order, the uniform asymptotic expansion of J_n(b) for b ≫ n gives the Airy-function turning-point behavior that controls wave accessibility near cyclotron resonances — the mathematical origin of the "accessibility diagram" of heating schemes (§5.3.5) (Level A; src: [D36-B50]).

The gyroaveraging operation deserves a sentence of precision because it is the heart of gyrokinetic theory: the average ⟨A⟩_**R** = (1/2π)∫₀^{2π} A(**R** + ρ_e(cosφ **ê**_1 + sinφ **ê**_2), v_∥, μ) dφ is taken at fixed gyrocenter **R**, fixed v_∥, and fixed magnetic moment μ = mv_⊥²/2B. Because ρ_e ∝ √μ/B, the gyroaverage of a plane wave e^{ik_⊥x} yields e^{ik_⊥X}J_0(k_⊥ρ_e) — the J_0 factor is the finite-Larmor-radius suppression that makes short-wavelength fluctuations invisible to the gyrocenter dynamics, and it is the reason gyrokinetic codes need k_⊥ρ_i ~ 1 resolution while full-orbit codes need k_⊥ρ_e ~ 1 (Level A; src: [D36-B55], [D36-B50]).

### 4.3.4 WKB approximation for inhomogeneous plasmas

Real plasmas are inhomogeneous; Fourier modes are only local. The **WKB ( Wentzel–Kramers–Brillouin) ansatz** f = A(**r**) e^{iφ(**r**)} with ∇φ = **k**(**r**) local wavenumber converts the wave equation into a Hamiltonian ray-tracing problem: rays follow d**r**/dt = ∂ω/∂**k**, dk/dt = −∂ω/∂**r**, and wave action is conserved along rays. WKB is valid when the wavelength is short compared to the gradient scale (kL ≫ 1) — excellent for ICRH/ECRH wave propagation and for Alfvenic turbulence, poor near turning points, mode-conversion layers, and caustics where the amplitude diverges and the uniform approximation (Airy matching) is required (Level A; src: [D36-B50], [D36-B55]). This is the mathematical basis of ray-tracing codes used to design heating and current-drive scenarios in tokamaks and stellarators (Level B; src: [D36-B55], [D36-B57]).

The breakdown conditions are as important as the validity condition: at a **turning point** where k_∥ → 0 (mode conversion between fast and slow branches, or reflection of a wave by a density gradient), the local dispersion relation D(k,ω) = 0 has a double root and the WKB amplitude diverges; the cure is the **uniform asymptotic approximation**, which matches the WKB solutions on either side through an Airy-function connection formula — the same mathematical object that appears in the Bessel-function treatment of cyclotron resonance (§4.3.3), because both are turning-point problems (Level A; src: [D36-B50], [D36-B51]). In tokamak heating this is not a corner case: ion-cyclotron waves routinely mode-convert between ion-Bernstein and fast-wave branches at the cyclotron layer, and the conversion efficiency determines the heating profile — a problem that is only approximately solvable by WKB+connection formulas, and exactly only by full-wave solvers (Level B; src: [D36-B55]).

## 4.4 Distribution functions and kinetic theory mathematics

### 4.4.1 Probability distributions, moments, and cumulants

The one-particle distribution f_s(**r**,**v**,t) is a probability density in 6-D phase space, normalized ∫f d³r d³v = N_s. Its **moments** — ∫v_i f d³v, ∫v_i v_j f d³v, ... — generate the hydrodynamic fields: density n = ∫f d³v, flow **u** = (1/n)∫**v**f d³v, pressure tensor P_ij = m∫(v_i−u_i)(v_j−u_j)f d³v. The **cumulants** are the irreducible combinations (mean, variance, skewness, ...) that separate bulk motion from thermal spread and higher-order kinetic structure; the pressure tensor is the second cumulant, the heat flux the third. Truncating the moment hierarchy at any order requires a closure — the central difficulty of kinetic theory (§6.1.2) (Level A; src: [D36-B42], [D36-B51]).

The moment hierarchy deserves a sentence because it is the formal bridge between kinetic and fluid descriptions: taking moments of the Vlasov equation gives ∂n/∂t + ∇·(n**u**) = 0 exactly; ∂(nm**u**)/∂t + ... = −∇·**P** + nq(**E**+**u**×**B**) exactly; but the pressure-tensor equation involves the third moment (heat flux), and so on ad infinitum. The hierarchy never closes — every fluid equation is a truncation whose validity is set by the ordering of §4.2.3. This is why "deriving MHD from Vlasov" is a research problem, not an exercise: the closure must be justified by collisionality, by scale separation, or by an assumed constitutive relation, and each choice gives a different fluid model (Level A; src: [D36-B42], [D36-B39]).

### 4.4.2 Liouville theorem and the Vlasov equation

The **Liouville theorem** states that the phase-space density is conserved along particle trajectories: df/dt = ∂f/∂t + **v**·∇_**r**f + **a**·∇_**v**f = 0 for Hamiltonian flow with ∇_**v**·**a** = 0. For a plasma, **a** = (q/m)(**E** + **v**×**B**) with self-consistent fields, giving the **collisionless Boltzmann (Vlasov) equation**

∂f_s/∂t + **v**·∇_**r**f_s + (q_s/m_s)(**E** + **v**×**B**)·∇_**v**f_s = 0,

coupled self-consistently to Maxwell's equations with sources ρ = Σ_s q_s∫f_s d³v and **j** = Σ_s q_s∫**v**f_s d³v. The derivation from BBGKY (§4.4.5) neglects two-body correlations — valid because the plasma parameter Λ ≫ 1 makes simultaneous close encounters rare (§3.1.4). The Vlasov equation is time-reversible and conserves phase-space volume (Liouville), energy, momentum, and particle number for each species — properties that make it the ideal testbed for Landau damping and instabilities, and the equation that PIC methods discretize (§4.5.1) (Level A; src: [D36-B5], [D36-B42]).

### 4.4.3 Linearization and perturbation theory

Nearly every plasma wave calculation begins with f_s = f_s0 + f_s1, where f_s0 is a stationary equilibrium (usually Maxwellian or drifting Maxwellian) and f_s1 ≪ f_s0 is a perturbation. Substituting into Vlasov and dropping O(f_1²) terms gives the linearized equation

∂f_1/∂t + **v**·∇_**r**f_1 + (q/m)(**E**_1 + **v**×**B**_0)·∇_**v**f_1 = −(q/m)(**E**_0 + **v**×**B**_1)·∇_**v**f_0.

The right side is the *drive*: gradients in the equilibrium distribution source the perturbation. Fourier-analyzing in r,t reduces this to an ODE in v that can be solved by characteristics — the result is f_1 expressed as an integral over unperturbed orbits, and the self-consistency condition (Poisson/Maxwell) becomes the dispersion relation D(k,ω) = 0 of §4.3.2. This linear-response formalism is the backbone of all wave theory: dielectric tensor, susceptibilities, and every instability growth rate are computed this way (Level A; src: [D36-B50], [D36-B42]).

### 4.4.4 The plasma dispersion function Z(ζ)

The universal special function of kinetic theory is

Z(ζ) = (1/√π) ∫_{-∞}^{∞} e^{−t²}/(t − ζ) dt,   Im ζ > 0,

analytically continued to the lower half-plane by the Landau prescription (contour below the pole). Its properties make it the working tool of the field: Z(ζ) is odd in real part and its imaginary part gives the resonant-particle contribution; for |ζ| ≫ 1 the asymptotic expansion Z(ζ) ≈ iσ√π e^{−ζ²} − Σ_{n=0}∞ (1/ζ^{2n+1})·(Γ(1/2+n)/Γ(1/2)n!)·... reproduces fluid-like moments plus exponentially small Landau damping e^{−ζ²}; for |ζ| ≪ 1, Z(0) = i√π. Every electrostatic dispersion relation in a Maxwellian plasma — Langmuir, ion-acoustic, Bernstein — is written compactly in Z, and its real/imaginary decomposition separates propagating from damping physics (Level A; src: [D36-B50], [D36-B42], [D36-B51]). The worked example in §4.5 below evaluates Z numerically.

Numerically, Z(ζ) is evaluated by continued fraction for |ζ| large, by power series for |ζ| small, and by direct quadrature (with the contour deformation of §4.3.2) in the transition region — the same algorithm used in essentially every plasma dispersion code. Its derivative satisfies dZ/dζ = −2(1 + ζZ(ζ)), a recurrence that lets all higher moments be generated from Z alone (Level A; src: [D36-B50], [D36-B51]).

### 4.4.5 Fokker–Planck equation and collision operators

Binary Coulomb collisions make f_s stochastic rather than deterministic; the BBGKY hierarchy truncated at two-body correlations yields the **Boltzmann/Fokker–Planck equation**

∂f/∂t + **v**·∇_**r**f + (**F**/m)·∇_**v**f = ∂/∂v_i [D_ij ∂f/∂v_j − F_i f],

where D_ij is the velocity-diffusion tensor and F_i the dynamical friction. For Coulomb interactions the exact operator is the **Landau collision integral** (bilinear in f, nonlocal in velocity); the **Lenard–Bernstein model operator** replaces it with a tractable relaxation form C(f) = ν ∂/∂v·[v f + v_th² ∂f/∂v] that relaxes to Maxwellian at rate ν — the standard pedagogical and numerical model. The **Balescu–Guernsey–Lenard (BGL)** operator adds collective (dressed) interactions and is the correct weakly-coupled limit including plasma screening. All collision operators share the **H-theorem** property dS/dt ≥ 0 with S = −∫f ln f d³v, driving the system toward Maxwellian — the mathematical expression of equilibration (§3.1.6) (Level A; src: [D36-B19], [D36-B36], [D36-B51]).

### 4.4.6 Quasilinear diffusion equation

When wave amplitudes are small but many modes interact weakly with particles, phase coherence is lost and the wave–particle interaction reduces to *diffusion* in velocity space — **quasilinear theory** (Kennel–Engelmann 1966). The wave energy evolves by dW/dt = −2γW and the particle distribution by ∂f/∂t = ∂/∂v [D_QL ∂f/∂v] with D_QL ∝ |E_k|²δ(ω − k_∥v_∥ − nΩ). The conservation law — total wave energy + particle kinetic energy is conserved — makes quasilinear theory the bridge between linear instability growth and nonlinear saturation: it predicts the plateau distributions (flattened ∂f/∂v at resonances) that limit growth, and it is the mathematical foundation of radiation-belt diffusion models and of the quasilinear transport codes used in tokamak scenario prediction (Level A; src: [D36-B18], [D36-B43]).

The validity conditions are strict and worth stating: quasilinear theory requires (i) wave amplitudes small enough that particle orbits are only weakly perturbed (no trapping), (ii) many overlapping modes or a broad spectrum so that phase mixing destroys coherence, and (iii) timescales long compared to the wave period but short compared to the distribution evolution. When these fail — as in a single large-amplitude wave or a coherent structure — the theory breaks down and nonlinear wave–particle interaction (trapping, autoresonance, Bernstein–Greene–Kruskal modes) takes over; this boundary between quasilinear and nonlinear regimes is one of the active frontiers of plasma theory (Level B; src: [D36-B18], [D36-B42]).

## 4.5 Numerical and asymptotic methods

### 4.5.1 Particle-in-cell method: fundamentals and the Boris push

The **particle-in-cell (PIC)** method discretizes the Vlasov–Maxwell system by representing each species as a set of computational particles carrying charge and mass, and the fields on a spatial grid. The algorithm alternates: (i) deposit particle charges/currents to the grid, (ii) solve Maxwell's equations for the grid fields, (iii) push particles under the interpolated fields. Because Vlasov is hyperbolic with characteristics = particle orbits (§4.2.2), PIC is *the* natural discretization — it is essentially exact for the Vlasov part; all error is in field solving and finite-particle noise (Level A; src: [D36-B42], [D36-B51]).

The particle push uses the **Boris algorithm**: split the Lorentz force into electric acceleration (half-step), magnetic rotation (exact gyromotion over Δt using the analytic rotation matrix), and electric acceleration (half-step). Boris is time-reversible, preserves phase-space volume (Liouville), and is stable for ω_ce Δt ≲ 2 — making it the standard integrator of PIC and test-particle codes (Level A; src: [D36-B51]). Constraints: the grid must resolve λ_D (or use implicit/energy-conserving variants otherwise the numerical Debye instability heats the plasma artificially), Δt must satisfy ω_pe Δt ≲ 0.2 for explicit solvers, and the particle count must be large enough that discrete-particle noise doesn't swamp the physics — typically 10²–10⁴ particles per Debye cube in 1D, far fewer in 3D where it is computationally prohibitive, motivating reduced models (§4.5.3) (Level A–B; src: [D36-B51], [D36-B55]).

The field solve introduces its own constraints: electrostatic PIC solves Poisson's equation ∇²φ = −ρ/ε₀ on the grid (spectral or multigrid), while electromagnetic PIC solves Maxwell's equations with a Yee finite-difference time-domain (FDTD) scheme that staggers **E** and **B** on offset grids to preserve ∇·**B** = 0. The current deposition must satisfy **discrete charge conservation** — otherwise the continuity equation ∂ρ/∂t + ∇·**j** = 0 is violated and Gauss's law drifts; the standard cure is the Villasenor–Buneman or Esirkepov current-deposition scheme, which deposits current in a way that exactly satisfies the discrete continuity equation (Level A; src: [D36-B51]). These constraints — Debye resolution, CFL timestep, particle-per-cell statistics, charge-conserving deposition — are why PIC is affordable in 1D/2D but remains the domain of leadership-class computing in 3D, and why reduced models (gyrokinetic, drift-kinetic, hybrid) dominate fusion turbulence prediction (Level B; src: [D36-B55]).

### 4.5.2 Fluid and MHD numerical methods

Fluid/MHD codes solve the PDE systems of §4.2.2 on Eulerian grids. **Finite-difference** methods (central for hyperbolic terms, upwind for advection) are simplest; **finite-volume** methods enforce conservation of mass, momentum, and energy — essential for shocks and blast waves in ICF; **spectral** methods (Fourier in periodic directions, finite-difference in radial) achieve exponential accuracy for smooth problems and dominate gyrokinetic and global MHD codes. Time integration uses explicit schemes (Runge–Kutta, predictor-corrector) limited by the CFL condition Δt < Δx/v_max, or implicit schemes for stiff diffusion/reaction terms. For MHD, **constrained-transport** schemes preserve ∇·**B** = 0 exactly on the grid — a constraint whose numerical violation produces monopole artifacts that corrupt the physics (Level A; src: [D36-B47], [D36-B55]). Examples: NIMROD (extended MHD, spectral elements), M3D-C1 (MHD stability), JOREK (nonlinear MHD), BOUT++ (edge turbulence) — the workhorses of tokamak modeling (Level B; src: [D36-B55], [D36-B57]).

The choice between fluid and kinetic codes is dictated by the physics of the problem, not by computational convenience: fluid codes are essential for global MHD dynamics (disruptions, ELMs, sawteeth) where the fluid closure is valid and the cost of kinetic resolution is prohibitive; kinetic codes (PIC, gyrokinetic, drift-kinetic) are essential wherever wave–particle resonance, Landau damping, or finite-Larmor-radius effects dominate — transport, heating, current drive. The hybrid approach — kinetic ions + fluid electrons — occupies the middle ground and is standard in space-plasma and some laboratory applications where ion kinetics matter but electron-scale resolution is unaffordable (Level B; src: [D36-B55], [D36-B51]).

### 4.5.3 Gyrokinetic formulation mathematics

Gyrokinetics (§4.2.3) is the workhorse of fusion turbulence theory: it averages over the fast gyrophase, reducing the 6-D Vlasov equation to a 5-D gyrocenter distribution F(**R**, v_∥, μ, t) evolving under gyroaveraged fields. The mathematical structure: the **pullback** transformation maps particle coordinates to gyrocenter coordinates; the **gyroaverage** ⟨A⟩_**R** = ∮A(**R**+ρ(φ))dφ/2π eliminates the gyrophase; Bessel-function expansions of the gyroaverage produce the finite-Larmor-radius operators; and the **Lie-transform perturbation theory** (Littlejohn/Brizard–Hahm) systematically derives the gyrocenter Lagrangian to any order in ε. The result is a kinetic equation for F with quasineutrality enforced through the gyroaveraged potentials — the basis of all modern turbulent-transport prediction (GS2, GENE, CGYRO, ORB5) (Level A; src: [D36-B55], [D36-B57]).

The gyrokinetic equation has the same hyperbolic structure as Vlasov — characteristics are gyrocenter orbits — but in 5-D phase space with the magnetic moment μ as an adiabatic invariant label rather than a dynamical variable. This reduction buys a factor of ~m_i/m_e ≈ 1836 in the required timestep and eliminates the need to resolve ρ_e, at the cost of losing electron-scale physics (ETG turbulence, electron Landau damping details) that must be modeled separately or recovered by asymptotic matching. The mathematical consistency of the reduction — that the gyroaveraged Vlasov equation conserves energy and has the correct linear dispersion relation to O(ε²) — was established by the Littlejohn/Brizard–Hahm Lie-transform formalism and is what distinguishes modern gyrokinetics from the earlier "drift-kinetic" approximations (Level A; src: [D36-B55], [D36-B57]).

### 4.5.4 Asymptotic matching and boundary-layer theory

Where ordering breaks down locally, §4.2.4's asymptotic matching applies numerically and analytically: the sheath is solved as an inner problem matched to the bulk quasineutral solution; reconnection layers are matched to ideal-MHD outer solutions (the basis of the modern "two-scale" reconnection models); and ICF implosions match the ablation front to the imploding shell. The technique — solve reduced equations in each region, enforce continuity of the relevant fluxes at the interface — is the computational counterpart of boundary-layer theory and is essential wherever disparate scales meet (Level A; src: [D36-B39], [D36-B47]).

A concrete example illustrates the technique: in magnetic reconnection, the outer region is described by ideal or resistive MHD bringing flux toward the current sheet at the Sweet–Parker rate, while the inner diffusion region (thickness ~d_i or the electron skin depth) is described by Hall-MHD or full kinetic physics. Matching the inflow velocity and the reconnected flux at the interface yields the composite reconnection rate — which is precisely how modern "two-scale" models reconcile the slow Sweet–Parker rate with the fast observed rates in space and laboratory plasmas (Level B; src: [D36-B15], [D36-B55]).

### 4.5.5 Monte Carlo collision operators

For problems where collisions matter but the full Landau operator is too expensive — ICF hohlraums, divertor plasmas, neutral gas — **Monte Carlo methods** sample collisions stochastically. The **null-collision method** introduces a fictitious maximum collision frequency ν_max, samples candidate collisions at rate ν_max, and accepts each with probability ν(v)/ν_max — exact in the limit of many samples, trivially parallelizable, and standard in ICF radiation-hydrodynamics codes (CRASH, HYDRA) and edge-plasma codes. Cross-reference to the computational-physics domain D42 for the general Monte Carlo formalism (Level A–B; src: [D36-B63], [D36-B51]).

The same null-collision trick handles **ionization and recombination** as well as elastic collisions: candidate reactions are sampled at a maximum rate and accepted with the energy-dependent cross-section probability. This is how ICF codes model the non-LTE atomic physics of the hohlraum plasma and how edge codes model neutral recycling at the divertor — the atomic data (cross-sections, rate coefficients) are the inputs, and the Monte Carlo machinery turns them into a stochastic collision operator without solving the full Boltzmann equation (Level B; src: [D36-B63]).

### 4.5.6 Worked example: Langmuir-wave dispersion from Z(ζ)

As a concrete application of §4.3–4.4, evaluate the electron plasma (Langmuir) wave dispersion for a JET-like plasma. For a Maxwellian electron plasma with immobile ions, the electrostatic dispersion relation is

1 + (1/(kλ_D)²)[1 + ζZ(ζ)] = 0,   ζ = ω/(kv_te),

with v_te = √(2k_BT_e/m_e) the thermal speed convention and λ_D the Debye length. For long wavelengths (kλ_D ≪ 1), ζ ≫ 1 and the large-argument expansion of Z gives

Z(ζ) ≈ −1/ζ − 1/(2ζ³) − 3/(4ζ⁵) − ...

Substituting and keeping leading order yields the **Bohm–Gross dispersion relation**

ω² ≈ ω_pe²(1 + 3k²λ_D²),

the warm-plasma correction to cold oscillation ω = ω_pe — the "3" is the adiabatic index of a 1-D Maxwellian (Level A; src: [D36-B38], [D36-B42], [D36-B50]).

**Numbers** (JET-like core, continuing Inst-02 §3.4.6 parameters): n_e = 5×10¹⁹ m⁻³, T_e = 3 keV = 4.806×10⁻¹⁶ J, λ_D ≈ 58 µm (computed there), ω_pe ≈ 4.0×10¹¹ rad/s.

For a perturbation with k = 1/λ_D = 1.72×10⁴ m⁻¹ (kλ_D = 1 — marginally in the WKB-valid regime):
- ω² = ω_pe²(1 + 3·1) = 4ω_pe² → ω = 2ω_pe ≈ 8.0×10¹¹ rad/s, f = ω/2π ≈ **127 GHz**.
- Phase velocity v_ph = ω/k = 8.0e11/1.72e4 ≈ 4.65×10⁷ m/s ≈ 0.155c — subluminal, so the electrostatic approximation is consistent.
- Group velocity v_g = ∂ω/∂k ≈ 3ω_pe²λ_D²k/ω = 3ω_peλ_D²k/(2√(1+3k²λ_D²)) for kλ_D=1: ≈ 3(4e11)(3.36e-9)(1.72e4)/(2·2) ≈ 1.7×10⁷ m/s — energy propagates slower than phase, a dispersive wave packet.

**Unit checks:** ω_pe²λ_D² has units s⁻²·m²; times k² (m⁻²) gives s⁻² ✓; ω_pe²(1+3k²λ_D²) → s⁻², √→rad/s ✓; v_ph = (rad/s)/(m⁻¹) = m/s (rad dimensionless) ✓; v_g = ∂ω/∂k has units (rad/s)/(1/m) = m/s ✓; λ_D = 58 µm from §3.4.6 ✓; f = ω/2π converts rad/s to Hz ✓.

**Landau damping check:** ζ = ω/(kv_te). With v_te = √(2·4.806e-16/9.109e-31) = √(1.055e15) ≈ 3.25×10⁷ m/s, ζ = 4.65e7/3.25e7 ≈ 1.43 — not ≫1, so the asymptotic expansion is marginal at kλ_D=1; the damping rate γ/ω ~ −√π ζ³e^{−ζ²} is non-negligible (~10⁻¹ level), consistent with strong Landau damping near kλ_D ~ 1 where v_ph ~ v_te. For kλ_D = 0.1 (longer wavelength), ω ≈ ω_pe(1+0.015) ≈ 4.06×10¹¹ rad/s, f ≈ **65 GHz**, ζ ≈ ω/(kv_te) ≈ 7.4, e^{−ζ²} ~ 10⁻²⁴ — negligible damping; the wave propagates almost undamped (Level A; computation; src: [D36-B50], [D36-B7]). This crossover — weak damping at long wavelength, strong damping near kλ_D ~ 1 — is the universal signature of Landau damping and is verified routinely in basic plasma devices (Level A; src: [D36-B41], [D36-B7]).

**Figure 5 (D36-4.4).** Landau contour in the complex ζ-plane. Horizontal axis Re ζ (real frequency), vertical axis Im ζ (growth rate). The real-ζ integration path is deformed into the Landau contour passing *below* the pole at ζ = ω/k (marked ×) for real ω, and the pole is enclosed when the contour is closed in the upper half-plane for Im ω > 0. The branch cut of Z(ζ) runs down the imaginary axis from ζ = i·(branch point). Poles of the full dispersion function D(ζ) in the lower half-plane correspond to damped modes; the least-damped pole for a Maxwellian plasma sits at Im ω/ω_pe ~ −0.05 to −0.2 depending on kλ_D — this is the Landau damping rate. Inset: Argand diagram of the Bohm–Gross mode trajectory ω(k) as kλ_D increases from 0 to 1, showing Re ω → 2ω_pe at kλ_D = 1 and Im ω plunging as ζ → 1 (strong damping). (Figure to be rendered in Part 13 archive; described here per corpus convention.)

## 4.6 Section summary and transition

Part 4 has equipped the reader with the mathematical machinery of plasma physics: the coordinate systems of toroidal geometry (§4.1), the ordering schemes that justify model reduction (§4.2), the spectral and contour methods of wave theory (§4.3), the distribution-function calculus of kinetic theory (§4.4), and the numerical methods that make the formalism computable (§4.5). With this apparatus in hand, Part 5 states the actual equations — Vlasov, Maxwell, two-fluid, MHD, gyrokinetic — and the characteristic frequencies, speeds, and dimensionless parameters that organize their solution.

---

## SESSION CONTINUITY RECORD — Installment 03

**Document:** PHYS-D36 · **Installment:** 03 · **Status at close:** Part 1 COMPLETE; Part 2 COMPLETE; Part 3 COMPLETE; Part 4 ~85% complete (§§4.1–4.5 covered; §4.5.5 written, §4.5.6 worked example included).

**What is done:** Metadata header; Part 4 §§4.1–4.5.5 covering: curvilinear/flux coordinates and Jacobian (§4.1.1), MHD vector identities (§4.1.2), Lie derivative/frozen-in theorem (§4.1.3); guiding-center ODEs and adiabatic invariants in mathematical form (§4.2.1), PDE classification (§4.2.2), ε-ordering and Chapman–Enskog (§4.2.3), singular perturbation/boundary layers (§4.2.4); Fourier/Laplace transforms (§4.3.1), dispersion-relation formalism and Landau contour (§4.3.2), Bessel/gyroaveraging (§4.3.3), WKB (§4.3.4); distribution functions/moments/cumulants (§4.4.1), Liouville→Vlasov derivation (§4.4.2), linearization (§4.4.3), Z(ζ) (§4.4.4), Fokker–Planck/collision operators (§4.4.5), quasilinear diffusion (§4.4.6); PIC/Boris (§4.5.1), fluid/MHD codes (§4.5.2), gyrokinetic formulation math (§4.5.3), asymptotic matching (§4.5.4), Monte Carlo collisions (§4.5.5); worked example (Langmuir dispersion via Z function, JET-like plasma, with unit checks); Figure 5 (Landau contour).

**What Installment 04 must cover, in order:**
1. Remainder of Part 4 (~1,960 words allocated): Part 4 allocation is ~9,000 words and this installment delivered 7,019, so ~1,960 words remain. Installment 04 should open by completing Part 4 — options: a "Part 4 synthesis and limitations" closing subsection (§4.6 already written as summary; expand it into a limitations/validity-domain discussion), deeper coverage of §4.4.4 Z-function properties, §4.5.3 gyrokinetic Lie-transform details, or additional worked examples. Then move to Part 5.
2. Part 5 Fundamental Laws, Principles & Equations (§§5.1–5.6, ~9,750 words): Maxwell in plasma media + constitutive relations (5.1.1); Vlasov equation (5.1.2); two-fluid equations (5.1.3); single-fluid MHD (5.1.4); Hall/resistive/electron MHD (5.1.5); gyrokinetic equation (5.1.6); Lorentz force + guiding-center drifts (5.2.1); adiabatic invariants μ/J/Φ physics (5.2.2); grad-B/curvature/polarization/∇E×B/gravitational drifts (5.2.3); bounce/transit (5.2.4); canonical momentum (5.2.5); plasma oscillation ω_pe/ω_pi (5.3.1); Debye shielding/Poisson–Boltzmann (5.3.2); dielectric tensor (5.3.3); dispersion relations Langmuir/ion-acoustic/Bernstein/whistler/Alfvén/magnetosonic (5.3.4); cutoffs/resonances/accessibility (5.3.5); Braginskii transport (5.4.1); neoclassical transport (5.4.2); anomalous transport (5.4.3); Spitzer resistivity/thermal conduction (5.4.4); viscosity/gyroviscosity (5.4.5); Lawson criterion (5.5.1); beta/Troyon limits (5.5.2); confinement scalings (5.5.3); ICF ρR/hot-spot/yield amplification (5.5.4); MHD equilibrium ∇p = j×B + ρg (5.5.5); equation catalog (5.6.1–5.6.3). **Part 5 is the largest single part; prioritize derivations and the equation catalog.**

**Citation keys used in this installment:** B5, B7, B8, B9, B15, B18, B19, B36, B37, B38, B39, B41, B42, B43, B46, B47, B48, B50, B51, B53, B55, B57, B63. **Note:** B71 (NRL Formulary) again avoided — all formulas cited to textbooks B38/B39/B41/B50/B51. Tier-4 B76–B80 not needed (no historical claims this installment). B8 (CGL 1956) used for two-fluid ordering claim.

**Continuity constraints:** SI units; evidence tags Level A–E inline; worked example uses CODATA constants with explicit unit checks; actual word count measured via `wc -w`. `parts_completed` remains [1,2,3] pending Part 4 completion; `parts_in_progress` becomes [4]. `sections_completed` gains "Part 4 §§4.1–4.5 (in progress; ~78% of allocated words delivered)".

**NEXT GENERATION TASK:** Write `treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-04.md` covering Part 4 remainder (~1,300 words) + Part 5 §§5.1–5.6 per the list above; then update `00_metadata.json`.
