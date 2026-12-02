---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 1.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "7,133 (wc -w, this installment; cumulative ~30,018)"
completion_status: "IN PROGRESS — Installment 5 of ~30 (see continuity record)"
academic_level: Graduate
prerequisite_knowledge: "Advanced calculus, linear algebra, basic ODEs/PDEs, complex analysis"
primary_subjects: "PDE theory, special functions, asymptotics, distributions, operator theory, Lie theory, differential geometry, calculus of variations, integrable systems, inverse problems"
related_domains: "PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D42, PHYS-D49"
mathematical_requirements: "Multivariable calculus, ODE/PDE theory, complex analysis, linear algebra, functional analysis"
experimental_requirements: "None (methods discipline)"
primary_sources: "Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93; Courant–Hilbert 1924–37; Sobolev 1936; Schwartz 1950–51; Hörmander 1983–85; Leray 1934"
secondary_sources: "Arfken–Weber–Harris; Bender–Orszag; Olver 1974; Evans; Reed–Simon; Varadarajan; Frankel; Nakahara; DLMF"
known_limitations: "Installments 6–30 pending; Part 3 residual (§3.8 concept-level entry) optional pending audit; Ch. 5B+ pending"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      7,133 (wc -w, this installment; cumulative ~30,018)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate
PREREQUISITE KNOWLEDGE: Advanced calculus, linear algebra, basic ODEs/PDEs, complex analysis
PRIMARY SUBJECTS:       PDE theory, special functions, asymptotics, distributions, operator theory, Lie theory, differential geometry, calculus of variations, integrable systems, inverse problems
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Multivariable calculus, ODE/PDE theory, complex analysis, linear algebra, functional analysis
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES:        Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93; Courant–Hilbert 1924–37; Sobolev 1936; Schwartz 1950–51; Hörmander 1983–85; Leray 1934
SECONDARY SOURCES:      Arfken–Weber–Harris; Bender–Orszag; Olver 1974; Evans; Reed–Simon; Varadarajan; Frankel; Nakahara; DLMF
KNOWN LIMITATIONS:      Installments 6–30 pending; Part 3 residual (§3.8 concept-level entry) optional pending audit; Ch. 5B+ pending
NEXT INSTALLMENT:       PHYS-D03-Inst-06.md (Part 4 Ch. 5B: energy method, Sobolev spaces, weak solutions, Lax–Milgram/Galerkin statements, Leray–Hopf weak solutions of Navier–Stokes; then Ch. 6 Green's functions if scope permits)
```

**Installment:** 05 · **Parts covered:** Part 4 Ch. 4 tail (§4.9 higher-order systems and connection formulas) + Part 4 Ch. 5A — PDE classification via principal symbol, first-order systems and hyperbolicity, characteristics at proof level, the Cauchy problem, Cauchy–Kovalevskaya theorem · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7.

**Editorial note on method.** Installment 04 proved the ODE core of Part 4 (existence, uniqueness, Sturm–Liouville, spectral theorem). This installment closes Chapter 4 with the two topics deferred from it — higher-order systems (reduction to the first-order form already proved) and WKB connection formulas — then opens Chapter 5 at the level of *classical* PDE theory: the elliptic/hyperbolic/parabolic trichotomy derived from the principal symbol, characteristic geometry, and the two great existence theorems of the Cauchy problem (Hadamard well-posedness in the Sobolev sense is deferred to Ch. 5B; Cauchy–Kovalevskaya is proved here at statement-plus-proof-sketch level because its analytic hypothesis is the sharpest classical existence result and the natural bridge from §3.3's characteristic geometry). §3.3 delivered characteristics as concepts; §§5.3–5.4 here supply the symbol-theoretic definitions and proofs that concept entry deferred. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (continued)

## Chapter 4 (concluded) — Ordinary Differential Equations, Sturm–Liouville Theory, and the Spectral Theorem

## 4.9 Higher-order systems, reduction to first order, and connection formulas

**Reduction to first order.** Every linear ODE system of order m can be written as a first-order system by introducing the state vector of derivatives: for a scalar nth-order equation y^{(n)} = Σ_{k<n} a_k(t) y^{(k)} + f(t), set **y** = (y, y′, …, y^{(n−1)})^T; then **y**′ = A(t)**y** + **b**(t) with A the companion matrix (ones on the subdiagonal, the coefficients a_k in the last row). The Picard–Lindelöf theorem of §4.1 therefore covers *all* linear ODEs of finite order, and the fundamental-matrix machinery of §4.2 covers all linear constant-coefficient equations of any order — the general solution of y^{(n)} + c_{n−1}y^{(n−1)} + ⋯ + c₀y = 0 is a linear combination of the n exponentials e^{λ_k t} where the λ_k are the roots of the characteristic polynomial λ^n + c_{n−1}λ^{n−1} + ⋯ + c₀ = 0, with polynomial factors when roots coalesce (Jordan structure). Liouville's formula applied to the companion matrix returns Abel's identity W′ + c_{n−1}W = 0 — the highest-derivative coefficient controls Wronskian growth, exactly as stated in §4.2 [D03-B12], [D03-B17]. Level A.

**Why higher order matters physically.** Second-order equations dominate (Newton's law, wave equations after separation); fourth-order equations govern beams (Euler–Bernoulli, → D09) and the biharmonic equation of elasticity; equations of arbitrary order appear in fractional and nonlocal models (→ D26). The reduction theorem means no new existence theory is needed — but it also means every higher-order equation inherits the *first-order* phase-space picture: an nth-order scalar equation is secretly an n-dimensional dynamical system, and its eigenvalues λ_k are its normal-mode growth/decay rates. This is the ODE version of the spectral picture that Chapter 5 will lift to PDEs.

**Higher-order Sturm–Liouville theory (statement).** The eigenvalue theory of §4.5 extends to formally self-adjoint differential expressions of order 2m: for the beam equation EI u'''' = λμ u with appropriate boundary conditions (clamped: u = u′ = 0; free: moment and shear vanish), the same reality–orthogonality–completeness conclusions hold, proved by the higher-order analogue of Green's identity — the boundary form now involves derivatives up to order 2m − 1, and self-adjoint boundary conditions are those that make it vanish. The eigenvalues grow faster (λ_n ~ n⁴ for a beam vs. n² for a string), reflecting the higher stiffness; the oscillation theory is subtler — the nth eigenfunction's zeros interlace but the simple "n − 1 nodes" rule is replaced by the theory of *oscillation matrices* and *disconjugacy* (statement level; details in [D03-B13], and the beam worked example above). Level A for the self-adjoint extension; Level C for the fine oscillation statements cited from Titchmarsh.

**Connection formulas (statement level).** The asymptotic theory of §4.4 left one gap: the WKB approximation fails at turning points, and the Airy *local* approximation must be *matched* to the WKB solutions on either side. The matching yields the celebrated connection formulas — for the equation w″ + Q(z)w = 0 with a single simple turning point z₀ where Q changes sign, the recessive WKB solution on the oscillatory side connects to a specific linear combination of growing and decaying exponentials on the forbidden side. In the standard normalization (Olver [D03-B24]; Bender–Orszag [D03-B23]), across a turning point where Q(z) ≈ a(z − z₀):

- oscillatory side (Q > 0): w ~ Q^{−1/4} cos(∫_{z₀}^{z} √Q ds − π/4);
- forbidden side (Q < 0): the same solution continues as (2/√|Q|^{1/2})-type exponentials with coefficients fixed by the Airy matching — the exponentially *small* component on the oscillatory side re-emerges as an O(1) coefficient on the forbidden side, and vice versa.

The phase shift of −π/4 (the "Maslov correction") is the fingerprint of the Airy matching and reappears in every WKB quantization rule — Bohr–Sommerfeld, and in the semiclassical limit of quantum mechanics where it becomes the Maslov index (→ D20). For higher-order turning points (Q ~ (z − z₀)^k, k > 1) the local model is a higher-order equation (parabolic cylinder for k = 2, i.e., the second-order turning point of a quadratic potential) and the connection formulas acquire Stokes multipliers described by the *Stokes phenomenon* of §3.11.3: the coefficients of subdominant exponentials change discontinuously across Stokes lines in the complex plane even though the solution itself is analytic — the rigorous framework is the theory of *resurgent functions* and *transseries* (statement level here; modern treatment in [D03-B24], research frontier in Part 10 Ch. 19). Level A for the classical formulas; Level C for the uniform-error bounds in non-generic cases.

**Worked example 4.5 — reduction and stability of a beam equation.** The Euler–Bernoulli beam equation EI u'''' + μ ü = f(x,t) (E Young's modulus in Pa, I second moment of area in m⁴, μ mass per unit length in kg/m) is fourth order in space but second order in time. Spatial discretization with N modes reduces it to N coupled second-order ODEs — the modal decomposition of §4.5 — and each mode satisfies ẍ_n + ω_n² x_n = f_n/EI with ω_n² = (EI/μ) k_n⁴, k_n the eigenvalues of the spatial Sturm–Liouville problem. The quartic dispersion ω ∝ k² is the signature of *biharmonic* stiffness: bending stiffness penalizes curvature, so short wavelengths are stiffened faster than in a string (ω ∝ k). This single spectral fact explains why beams are dispersive waveguides and why their highest modes dominate numerical error budgets — a quantitative point taken up in Ch. 16 and → D42. Level A.

**Chapter 4 synthesis (final).** Chapter 4 is complete: existence/uniqueness and continuous dependence (§4.1), linear systems and Liouville theory (§4.2), singular points and Frobenius theory (§4.3), asymptotics (§4.4), Sturm–Liouville theory at proof level (§4.5), endpoint classification (§4.6), the spectral theorem (§4.7), and now the higher-order and connection-formula tail (§4.9). What Part 4 needed from ODEs is proved; what it needed from PDEs begins now.

---

# Chapter 5 — Partial Differential Equations I: Classification, Characteristics, and the Cauchy Problem

Chapter 5 is the analytic heart of mathematical physics: PDEs are where the equations of physics live, and their theory — existence, uniqueness, stability, approximation — is the discipline's core. Chapter 5 is split across installments: **5A** (this installment) covers the *classical, smooth* theory — classification, characteristics, the Cauchy problem, and the Cauchy–Kovalevskaya theorem; **5B** (next installment) covers the *modern, weak* theory — energy methods, Sobolev spaces, weak solutions, and the Navier–Stokes program. The organizing question throughout: **given an equation and a class of data, does a solution exist, is it unique, and does it depend continuously on the data?** — Hadamard's three conditions (§3.2), now at proof level.

## 5.1 The Cauchy problem for PDEs: statement and expectations

**Definition 5.1.1 (Cauchy problem).** Let L be a differential operator of order m on an open set Ω ⊂ ℝ^{n+1} (n spatial dimensions + time, though the theory is covariant), and let Σ ⊂ Ω be a smooth hypersurface — the *initial surface*. The Cauchy problem is: find u solving

L u = f   in Ω,   with  u|_Σ, ∂_ν u|_Σ, …, ∂_ν^{m−1} u|_Σ prescribed,

where ∂_ν denotes the normal derivative to Σ. For a second-order equation this prescribes u and its first normal derivative — position and velocity, in physical language. The data (u|_Σ, ∂_ν u|_Σ, …) must satisfy compatibility conditions with the equation on Σ for classical solutions to exist; for weak solutions only the trace matters (§5B).

**The count of conditions.** A second-order equation needs two pieces of Cauchy data (u and one normal derivative) because the equation is second order in the normal direction; an mth-order equation needs m. This is not arbitrary: each normal derivative of order < m is an *independent* datum because the equation itself determines the mth normal derivative from the lower ones (on a non-characteristic surface, where the coefficient of ∂_ν^m does not vanish). On a *characteristic* surface that coefficient vanishes — the equation degenerates and cannot determine ∂_ν^m u — so the mth datum is unconstrained and the problem is underdetermined: this is the analytic content of "you cannot pose a Cauchy problem on a characteristic surface" (Level A; [D03-B15], [D03-B28]).

**Compatibility.** For classical (C^m) solutions the data must satisfy compatibility conditions on Σ: differentiating the equation tangentially to Σ and substituting the Cauchy data must yield consistent values for mixed derivatives. Failure of compatibility produces solutions that are only weak — a corner singularity propagating from the edge of the data — which is precisely what happens when initial data for the wave equation have a jump discontinuity: the solution exists but its derivatives blow up along the characteristics issuing from the jump (the physics of shock formation in linear disguise; → D08, D49). Level A.

**Why the Cauchy problem is the right problem.** Physics is predictive: equations of motion are evolution laws. The wave equation asks for u given initial displacement and velocity; the heat equation asks for temperature given initial temperature; Maxwell's equations ask for fields given initial fields. The Cauchy problem is therefore the canonical PDE problem, and its well-posedness is the canonical question. Two expectations organize everything that follows:

1. *Local existence* — a solution should exist in some neighborhood of Σ (or for all later times, for evolution problems).
2. *Finite propagation speed* — for hyperbolic equations, the solution at (x₀, t₀) should depend only on data in a bounded region of Σ. This is the domain-of-dependence property (§3.3), and it is what makes the Cauchy problem *physical*: prediction requires that distant data cannot instantly matter.

The trichotomy of §5.2 will show that these expectations are met — with different flavors — by hyperbolic and parabolic equations, and *fail* for elliptic equations, which admit no Cauchy problem at all in the naive sense.

## 5.2 Second-order scalar equations: the principal symbol and the classification

**The principal symbol.** Consider a linear second-order PDE in n + 1 variables x = (x⁰, …, xⁿ):

L u = a^{μν}(x) ∂_μ∂_ν u + b^μ(x) ∂_μ u + c(x) u = f,

with summation convention, a^{μν} = a^{νμ}. The *principal part* is the second-derivative term; it alone determines the classification. The **principal symbol** (or *characteristic polynomial*) is

p(x, ξ) = a^{μν}(x) ξ_μ ξ_ν,   ξ ∈ ℝ^{n+1} ∖ {0},

obtained by substituting ∂_μ → iξ_μ (or ξ_μ; conventions differ, the zero set is the same) and discarding lower-order terms. The symbol is a quadratic form in ξ with coefficients a^{μν}(x) — a symmetric (n+1)×(n+1) matrix field A(x). Its eigenvalues (signature) are the complete invariant of the classification, by Sylvester's law of inertia: only the numbers of positive, negative, and zero eigenvalues matter.

**Classification.** At each point x, let the signature of A(x) be (p, q, z) with p + q + z = n + 1:

- **Elliptic**: p + q = n + 1, z = 0 — A is definite (all eigenvalues same sign). Model: Laplace/Poisson equation Σ ∂_j² u = f. No real characteristic directions; the equation is "infinitely stiff" in all directions.
- **Hyperbolic**: signature (n, 1, 0) — exactly one timelike direction and n spacelike directions, up to sign convention. Model: wave equation ∂_t² u = c² Δu, symbol ξ_t² − c²|ξ|². Real characteristics exist and propagate at finite speed.
- **Parabolic**: signature (n, 0, 1) — degenerate: one zero eigenvalue. Model: heat equation ∂_t u = κ Δu, symbol iξ_t + κ|ξ|² (or ξ_t² absent — the symbol is *not* quadratic-definite; more precisely the second-order part has rank n with one null direction). Real characteristics collapse to a single family (the t = const surfaces).
- **Ultrahyperbolic**: signature (p, q) with p, q ≥ 2 — multiple timelike directions. Rare in physics (appears in some gravitational and field-theoretic contexts; → D17). Included for completeness of the classification.

In two independent variables (x, t) the criterion reduces to the discriminant: for a u_{xx} + 2b u_{xt} + c u_{tt} + lower = 0, the equation is elliptic where b² − ac < 0, hyperbolic where b² − ac > 0, parabolic where b² − ac = 0 — with the coefficient of the highest-order term in each variable playing the role of the metric signature. Tricomi's equation u_{xx} + x u_{tt} = 0 is the canonical example of a type-*changing* equation: elliptic for x > 0, hyperbolic for x < 0, parabolic on x = 0 — the mathematical model of transonic flow (→ D08, D36).

**Normal forms.** Locally, modulo smooth changes of coordinates and lower-order terms, every constant-coefficient second-order equation reduces to one of:

- elliptic: Δu = f (Laplace/Poisson);
- hyperbolic: ∂_t² u − Δu = f or, in one space dimension, u_{tt} − c² u_{xx} = 0 (wave);
- parabolic: ∂_t u − κ Δu = f (heat/diffusion).

This is the *content* of the trichotomy: there are only three local geometries for second-order scalar PDEs, and every equation of physics is a perturbation of one of them. The wave, heat, and Laplace equations are not three equations among many — they are the three possible *types*.

**Physical meaning.** The classification is not taxonomy for its own sake — it predicts behavior. Elliptic equations describe *equilibrium* (no distinguished time direction: Laplace's equation is the steady state of everything); hyperbolic equations describe *propagation* (waves, signals, finite speed); parabolic equations describe *irreversible relaxation* (diffusion, dissipation, infinite propagation speed but smoothing). A given physical system is elliptic, hyperbolic, or parabolic according to which regime of physics it inhabits — and the same system can change type as parameters vary (Tricomi transonic flow, → D08).

**Worked example 5.2 — classifying a variable-coefficient equation.** Consider the one-dimensional wave equation with position-dependent sound speed c(x) > 0:

u_tt = c²(x) u_xx  ⟹  u_tt − c²(x) u_xx = 0.

The coefficient matrix of second derivatives is A = diag(−c²(x), 0, …, 1) in variables (t, x) — more precisely, writing the equation as a^{μν}∂_μ∂_νu with a^{tt} = 1, a^{xx} = −c²(x): the 2×2 symbol matrix has eigenvalues of mixed sign as long as c²(x) > 0. Since c(x) > 0 everywhere, the equation is *hyperbolic everywhere*, with local characteristic speeds ±c(x) — the sound speed varies in space, so the characteristic curves x ± ∫c(x)dt = const are no longer straight but are bent by the medium (refraction of acoustic rays — the physical content of Snell's law in variable media, → D10). Had c²(x) been negative somewhere, the equation would change type to elliptic there — an elliptic region cannot support propagating waves, which is the mathematical statement of why an imaginary sound speed signals an instability, not a wave. *Unit check:* c(x) has units m/s; c²(x)u_xx has units (m²/s²)(u/m²) = u/s², matching u_tt ✓. Level A.

**Level A** for the classification theorem and normal forms [D03-B06], [D03-B15], [D03-B28].

## 5.3 First-order systems and hyperbolicity

Second-order scalar equations are the simplest case. Many equations of physics are naturally *systems*: Maxwell's equations couple six field components; Euler's fluid equations couple velocity, density, pressure; elasticity couples displacements. The theory of first-order systems is both more general and more subtle.

**Formulation.** A first-order system in n + 1 variables has the form

A⁰(x) ∂_t u + Σ_{j=1}^n A^j(x) ∂_j u + B(x) u = f,

where u: Ω → ℝ^N is a vector of N unknowns and A^j, B are N×N matrix fields. The *principal symbol* is the matrix

Π(x, ξ) = i ξ_0 A⁰(x) + i Σ_j ξ_j A^j(x),

and the *characteristic equation* is det Π(x, ξ) = 0 — a polynomial in ξ of degree m (the *order* of the system) rather than a quadratic form.

**Hyperbolicity.** A first-order system is *strictly hyperbolic* in a direction (e.g., time t) if A⁰ is invertible and the generalized eigenvalue problem

det(Σ_j ξ_j A^j − λ A⁰) = 0

has, for every real spatial covector ξ ≠ 0, N real, distinct eigenvalues λ = λ_k(x, ξ) — the *characteristic speeds*. *Symmetric hyperbolic* (Friedrichs) is the stronger, more useful condition: there exists a symmetric positive-definite matrix S(x) such that S A^j is symmetric for every j — then energy estimates are available and the Cauchy problem is well-posed (proved in §5B). The wave equation written as a first-order system in (u, u_t) is symmetric hyperbolic; Maxwell's equations in vacuum are symmetric hyperbolic (the physics is → D11/D12; the *mathematics* is here).

**Why hyperbolicity is the right generalization.** Strict hyperbolicity means the characteristic equation has only real roots — information propagates along real characteristic surfaces at finite speed. Failure of hyperbolicity (complex characteristic speeds) signals ill-posedness: the Cauchy problem for a non-hyperbolic system is typically unstable — small data grow exponentially — which is the precise sense in which elliptic equations "have no Cauchy problem." Level A [D03-B15], [D03-B27], [D03-B28].

**The wave equation as a symmetric hyperbolic system.** To see the machinery concretely, write u_tt = c² u_xx as a first-order system. Set **U** = (u, v)^T with v = u_t/c (a scaled velocity so the system symmetrizes). Then

∂_t **U** + A ∂_x **U** = 0,   A = [[0, c], [c, 0]],

since ∂_t u = cv and ∂_t v = c u_x. The matrix A is already symmetric — this is the Friedrichs condition with S = I. The characteristic equation det(ξ_t I + ξ_x A) = 0 gives ξ_t² = c²ξ_x², recovering the two characteristic speeds ±c. The *energy* E(t) = ∫ (u_t² + c² u_x²) dx is conserved: multiply the equation by u_t and integrate by parts,

d/dt ∫ (u_t² + c² u_x²) dx = 2∫ u_t (u_tt − c² u_xx) dx + boundary terms = 0,

— the energy method, which §5B develops into a proof of well-posedness for all symmetric hyperbolic systems. This is the template: symmetric hyperbolicity ⇒ an a priori energy estimate ⇒ existence and continuous dependence by Galerkin approximation (§5B). Level A.

**Repeated characteristics and loss of strict hyperbolicity.** Strict hyperbolicity requires the N characteristic speeds to be *distinct*. When two speeds coincide — a *multiple characteristic* — the system is still hyperbolic but not strictly so; the eigenvectors coalesce and the diagonalization fails. This is not a technicality: coincident characteristics are where *shock waves* form. For Euler's equations the three characteristic families (two acoustic, one entropy/particle-path) are distinct for smooth flow but the acoustic speeds merge at sonic points and the system degenerates — the mathematical mechanism by which smooth solutions break down in finite time (Lax's shock theory; physics → D08, D36). Level A for the mathematics; Level B for the fluid-mechanical interpretation.

**Riemann invariants (statement).** For a strictly hyperbolic 1+1 system u_t + A(u)u_x = 0 with A having real distinct eigenvalues, the left eigenvectors l_k of A define *Riemann invariants* — quantities constant along the k-th characteristic family. They diagonalize the system into N uncoupled transport equations, one per characteristic speed, which is the 1+1 version of the diagonalization that §5.4's bicharacteristic flow performs geometrically. Level A; standard in [D03-B28], and the foundation of the method of characteristics for systems [D03-B15].

**Physical systems.** Maxwell's equations in vacuum form a symmetric hyperbolic system for the six-component field (E, B) — the symmetrizer is essentially the energy inner product ∫(ε₀|E|² + |B|²/μ₀)d³x, and the characteristic speeds are ±c, the speed of light (physics → D11/D12). Euler's equations of gas dynamics are hyperbolic but *not* symmetric in general — symmetrizability holds only for smooth solutions away from shocks, which is why shock formation is the central analytical problem of compressible flow (→ D08, D36). The classification of first-order systems is therefore not merely formal: symmetric hyperbolicity is the precise condition under which the energy method works, and its failure marks the onset of shock physics. Level A for the mathematics; Level B for the physical applications.

## 5.4 Characteristics and characteristic surfaces

**Definition 5.4.1.** For a scalar PDE of order m with principal symbol p(x, ξ), a covector field ξ(x) is *characteristic* where p(x, ξ(x)) = 0. A hypersurface Σ is a *characteristic surface* if its conormal covector ν satisfies p(x, ν) = 0 at every point of Σ — equivalently, the surface is tangent to the characteristic cone at every point. The *bicharacteristic curves* are the integral curves of the Hamiltonian flow of p:

ẋ^μ = ∂p/∂ξ_μ,   ξ̇_μ = −∂p/∂x^μ,

the characteristic equations of Hamiltonian mechanics applied to the symbol p as Hamiltonian. For the wave equation p = ξ_t² − c²|ξ|², the bicharacteristics are null geodesics — light rays; for transport p = ξ_t + a·ξ, they are the flow lines x(t) = x₀ + at.

**Theorem 5.4.2 (propagation of singularities, statement).** For a hyperbolic operator L with smooth coefficients, singularities of solutions propagate along bicharacteristics: if u is smooth near a bicharacteristic segment but singular at its endpoint, the singularity travels along the bicharacteristic. This is Hörmander's theorem [D03-B15] — the rigorous form of "discontinuities in initial data propagate along characteristics," which for the wave equation is Huygens' principle. Level A.

**Bicharacteristics for the wave equation.** For p = ξ_t² − c²|ξ|² with constant c, Hamilton's equations give ẋ = ∂p/∂ξ = (−2c²ξ, 2ξ_t) in (x, t) order and ξ̇ = 0 — the covector is conserved and the spatial velocity is dx/dt = −c²ξ/ξ_t. On the characteristic cone ξ_t = ±c|ξ| this gives |dx/dt| = c: the bicharacteristics are straight lines at speed c — light rays in vacuum, acoustic rays in a uniform medium. For variable coefficients the rays bend: in a medium with c(x), the Hamiltonian flow produces curved bicharacteristics, and where neighboring rays cross (an *envelope* or *caustic* of the characteristic family) the geometric-optics approximation diverges — the Airy uniform approximation of §4.4/§4.9 is precisely the repair, and caustics are why rainbows have bright arcs (→ D14). Level A.

**Geometric meaning.** Characteristic surfaces are the boundaries of the domain of dependence: information cannot cross a characteristic surface from the inside without having been present on it. This is why the Cauchy problem on a *characteristic* initial surface is degenerate — the surface is tangent to its own characteristics, so the normal derivative data carries no independent information. For second-order equations the non-characteristic condition p(x₀, ν) ≠ 0 says exactly that the initial surface is *spacelike* for the hyperbolic operator — it cuts the characteristic cone transversally. Level A.

**Relation to §3.3.** Installment 03 defined characteristics via the principal symbol and stated the domain-of-dependence picture; §§5.3–5.4 supply the definitions for systems (det Π = 0) and the Hamiltonian/bicharacteristic machinery that §3.3 cited but did not develop. The content is consistent: same symbol, same cones, now with the flow equations.

**Local versus global propagation.** The bicharacteristic flow is *local*: it describes propagation infinitesimally. The domain of dependence is *global*: it is the set of all initial points reachable by flowing bicharacteristics backward from the observation point. For constant-coefficient equations the two coincide with straight-line geometry; for variable coefficients the bicharacteristics curve and can focus (caustics) or spread — the global geometry of the characteristic foliation is what determines whether Huygens' principle holds (sharp propagation on the cone) or fails (tails inside the cone). The failure of Huygens' principle in even spatial dimensions — the wave equation in 2 or 4 spatial dimensions leaves a wake behind the wavefront — is a statement about the *global* bicharacteristic geometry, not the local symbol; it is taken up quantitatively in Ch. 16 (Level A; [D03-B15], [D03-B27]).

## 5.5 The Cauchy problem: three canonical examples

**Example A — transport equation.** u_t + a u_x = 0, a constant. Characteristics: dx/dt = a, so u is constant along x = x₀ + at; solution u(x,t) = u₀(x − at). This is the simplest hyperbolic equation: one characteristic family, solution is a rigid translation of initial data. Finite propagation speed = |a|. Level A.

**Example B — wave equation.** u_tt = c² u_xx on ℝ × [0,∞). Factor: (∂_t − c∂_x)(∂_t + c∂_x) u = 0. Characteristics x ± ct = const; d'Alembert's solution

u(x,t) = (1/2)[u₀(x − ct) + u₀(x + ct)] + (1/(2c)) ∫_{x−ct}^{x+ct} v₀(s) ds

with u(x,0) = u₀(x), u_t(x,0) = v₀(x). The domain of dependence of (x₀,t₀) is [x₀ − ct₀, x₀ + ct₀]; domain of influence is the forward cone. Finite propagation speed c. Level A.

**Worked example 5.5 — domain of dependence for a sound pulse.** A microphone at x₀ = 10.0 m records a sound pulse at t₀ = 0.25 s in air at 20 °C, where c ≈ 343 m/s (Level A; standard acoustics value). The data that can influence u(10.0 m, 0.25 s) lie in the interval

[x₀ − ct₀, x₀ + ct₀] = [10.0 − 343·0.25, 10.0 + 343·0.25] = [10.0 − 85.75, 10.0 + 85.75] = [−75.75, 95.75] m.

*Unit check:* c·t₀ has units (m/s)·s = m ✓; the dependence interval has width 2ct₀ = 171.5 m — the pulse "heard" at the microphone could have originated anywhere within ±85.75 m of it along the line. Any initial disturbance outside [−75.75, 95.75] m cannot reach the microphone by t₀ — this is the finite-propagation-speed statement made quantitative, and it is exactly what causality requires for sound. Level A.

**Example C — heat equation.** u_t = κ u_xx, κ > 0. The Cauchy problem u(x,0) = u₀(x) is *ill-posed as an initial-value problem in the sense of Hadamard* — but in a subtler way than elliptic equations. Forward in time the heat equation is well-posed (proved in §5B); *backward* in time it is catastrophically unstable: the Fourier mode e^{ikx} grows like e^{κk²t} backward, so arbitrarily small high-frequency errors in u₀ amplify without bound — the Tychonoff non-uniqueness phenomenon shows even existence fails for arbitrary smooth data run backward [D03-B15], [D03-B27]. The heat equation has *infinite* propagation speed (the heat kernel is positive everywhere for all t > 0) but it is *smoothing* — the opposite trade-off from hyperbolic equations, which propagate singularities without damping them. This trichotomy — hyperbolic: finite speed, no smoothing; parabolic: infinite speed, smoothing; elliptic: no evolution at all — is the deepest organizational fact of PDE theory. Level A.

**Worked example 5.6 — backward heat: the instability made quantitative.** Take the heat equation u_t = κ u_xx on ℝ with thermal diffusivity of water κ ≈ 1.43 × 10⁻⁷ m²/s (Level A; standard transport property). A Fourier mode u_k(x,t) = e^{ikx} evolves as e^{ikx − κk²t} forward in time — every mode decays, faster for larger k: the equation is smoothing. Run it *backward* (t → −t) and the same mode grows as e^{κk²|t|}. Take a mode of wavelength λ = 2π/k = 10⁻⁵ m (k ≈ 6.28 × 10⁵ m⁻¹): the growth rate is κk² ≈ 1.43 × 10⁻⁷ × 3.95 × 10¹¹ ≈ 5.65 × 10⁴ s⁻¹. Over a backward time of just 10⁻³ s the amplitude amplifies by e^{56.5} ≈ 3 × 10²⁴. *Unit check:* κk² has units (m²/s)(1/m²) = 1/s ✓ — a rate, as required. An initial error of 10⁻¹⁵ (machine precision) becomes order unity in a millisecond of backward evolution. This is the quantitative content of Tychonoff instability: backward heat is not merely inaccurate, it is *computationally impossible* — no finite-precision data can determine the past. The forward problem is the opposite: it forgets, which is why diffusion is irreversible and why the arrow of time in thermodynamics is tied to parabolic equations (→ D06, D07). Level A.

**Elliptic Cauchy problem.** For Laplace's equation Δu = 0, prescribing u and ∂_ν u on a boundary segment does not determine u stably. The equation has no real characteristic covectors at all (p(x, ξ) > 0 for every real ξ ≠ 0), so every hypersurface is formally non-characteristic and the Cauchy–Kovalevskaya theorem of §5.6 does give a local analytic solution for analytic data — but Hadamard's classical example showed that this solution depends catastrophically on the data: perturbing the Cauchy data by an arbitrarily small analytic amount can change the solution by an arbitrarily large amount at points arbitrarily close to the surface. Existence without stability is ill-posedness in its purest form, and it is why boundary-value problems (Dirichlet/Neumann on closed surfaces) rather than Cauchy problems are the natural setting for elliptic equations. Level A for the ill-posedness; precise statements in [D03-B08], [D03-B15].

## 5.6 The Cauchy–Kovalevskaya theorem

**Theorem 5.6.1 (Cauchy–Kovalevskaya, 1875).** Let L be a differential operator of order m with *analytic* coefficients in a neighborhood of a point x₀ ∈ ℝ^{n+1}, and let Σ be an analytic hypersurface through x₀ that is *non-characteristic* for L at x₀ (i.e., p(x₀, ν) ≠ 0 where ν is the conormal to Σ). Then for analytic Cauchy data (u|_Σ, ∂_ν u|_Σ, …, ∂_ν^{m−1}u|_Σ) there exists a *unique analytic* solution u of Lu = f in a neighborhood of x₀.

**Proof sketch (Level A; details in [D03-B06], [D03-B28]).** The proof is the method of *majorants* — Cauchy's original technique, also called the Cauchy–Kowalevski majorant method:

1. *Reduction.* Since Σ is non-characteristic, choose coordinates so Σ = {x⁰ = 0} and the equation can be solved for the highest normal derivative: ∂_0^m u = F(x, u, ∂u, …, ∂^{m−1}u) with F analytic in all arguments.
2. *Power series ansatz.* Seek u(x) = Σ_{α} a_α x^α (multi-index α over all n+1 variables). The Cauchy data determine all coefficients a_α with α₀ < m; the equation determines the rest recursively.
3. *Majorant.* The coefficients satisfy recursive inequalities. Construct a *majorant function* — an explicit analytic function whose Taylor coefficients dominate |a_α| term by term — typically of the form M/(R − Σ x_j) or a solution of an associated ODE majorant problem. The majorant's radius of convergence is positive, so the series for u converges in a neighborhood of x₀.
4. *Uniqueness.* Two analytic solutions with the same Cauchy data have identical Taylor coefficients by the recursion, hence are identical — analytic continuation gives uniqueness in the connected neighborhood.

The non-characteristic hypothesis is essential: on a characteristic surface the recursion breaks down — the equation no longer determines the highest normal derivative, and the Cauchy problem is degenerate. For *elliptic* equations every hypersurface is non-characteristic (no real characteristic covectors), so CK gives local analytic solutions to elliptic Cauchy problems — but they are unstable: arbitrarily small changes in analytic data produce large changes in the solution at nearby points. Existence without stability is Hadamard ill-posedness in its purest form. Level A.

**Limitations — the theorem is sharp.** CK requires *analytic* data. For smooth (C^∞) but non-analytic data, the Cauchy problem for a general hyperbolic equation need have no solution — Hadamard's counterexample (a linear equation with smooth coefficients and smooth data but no solution) shows analyticity cannot be relaxed in the classical category. The resolution is the weak-solution theory of §5B: Sobolev solutions exist for finite-regularity data, and the energy method gives continuous dependence — the modern replacement for CK's analyticity. The moral: CK is the *existence* theorem of classical PDE; well-posedness is its *stability* refinement, and §5B supplies the latter for the equations of physics. Level A for the theorem and its sharpness [D03-B08], [D03-B15].

**Two extensions worth noting.** First, CK applies to *nonlinear analytic* systems: for quasilinear equations F(x, u, ∂u, …, ∂^m u) = 0 with F analytic, the same majorant method yields a unique analytic solution for analytic non-characteristic Cauchy data — this is the local existence theorem on which the theory of analytic nonlinear waves (e.g., local well-posedness of the Euler equations for analytic data) rests [D03-B15], [D03-B28]. Second, uniqueness has a sharper companion: **Holmgren's uniqueness theorem** states that for operators with analytic coefficients, a solution vanishing on one side of a non-characteristic surface vanishes on the other side locally — unique continuation across non-characteristic surfaces, the tool behind unique continuation results throughout PDE and inverse-problem theory (→ Ch. 19). Level A for both [D03-B15], [D03-B28].

**Why the Cauchy problem is the right problem — restated.** The trichotomy of §5.2 now has its Cauchy-problem consequences: hyperbolic equations admit the Cauchy problem with finite propagation speed (the physically correct notion of prediction); parabolic equations admit it forward in time with infinite speed and smoothing (prediction of the future is stable, of the past is not); elliptic equations admit it only analytically and unstably (equilibrium problems need boundary, not Cauchy, data). The classification is therefore not merely descriptive — it determines which problems are well-posed, which data are admissible, and which physical questions can be asked. This is the deepest sense in which the three types are different *kinds* of physics.

## 5.7 Synthesis: what Chapter 5A establishes

Chapter 5A has built the classical theory of PDEs from the symbol up:

- **Classification** (§5.2): the signature of the principal symbol divides all second-order scalar PDEs into elliptic, hyperbolic, parabolic (and ultrahyperbolic), with three normal forms — Laplace, wave, heat — as the universal local models.
- **Systems** (§5.3): first-order systems generalize via the matrix symbol det Π(x,ξ) = 0; strict and symmetric hyperbolicity are the conditions for real characteristics and energy estimates.
- **Characteristics** (§5.4): characteristic surfaces are the zero set of the symbol on conormals; bicharacteristics are the Hamiltonian flow of the symbol; singularities propagate along them (Hörmander).
- **Cauchy problem** (§5.5): hyperbolic equations admit it with finite propagation speed (transport, wave); parabolic equations admit it forward with infinite speed and smoothing (heat); elliptic equations do not admit it stably.
- **Cauchy–Kovalevskaya** (§5.6): analytic coefficients + analytic data + non-characteristic surface ⇒ unique analytic solution — existence without stability, the classical peak before the modern theory.

**Figure 5.1 (described).** Spacetime diagram for the 1 + 1 dimensional wave equation with c = 343 m/s, showing the characteristic families x − ct = const and x + ct = const as two pencils of straight lines filling the (x, t) plane. The observation point (x₀, t₀) = (10.0 m, 0.25 s) is marked; the two characteristics through it intersect the initial line t = 0 at x₀ ± ct₀ = 10.0 ± 85.75 m, and the segment [−75.75, 95.75] m between them is shaded as the domain of dependence. Annotations: "data outside this segment cannot affect u(10.0 m, 0.25 s)"; "the forward cone is the domain of influence"; "characteristics are the paths of acoustic rays — the eikonal limit of §5.4." The figure is the geometric content of Worked example 5.5 made visible: finite propagation speed as a light-cone constraint on acoustic signals.

**The trichotomy summarized.** The three types differ in every feature that matters for physics:

| Feature | Elliptic | Hyperbolic | Parabolic |
|---|---|---|---|
| Model equation | Δu = f | u_tt = c²Δu | u_t = κΔu |
| Signature of A(x) | definite | (n, 1, 0) | degenerate (rank n) |
| Real characteristics | none | two families (cones) | one family (t = const) |
| Propagation speed | n/a (no evolution) | finite | infinite |
| Smoothing | n/a | none (singularities persist) | strong (instant smoothing) |
| Cauchy problem | ill-posed (unstable) | well-posed (energy method) | well-posed forward, ill-posed backward |
| Natural problem | boundary value | initial value | initial value |
| Physical regime | equilibrium | waves, signals | diffusion, relaxation |

*Physical meaning of the table:* the classification is a *dichotomy of causality*. Hyperbolic equations respect a light cone — the universe has a speed limit for information. Parabolic equations violate it but pay with irreversibility — diffusion forgets. Elliptic equations have no time at all — they describe the static skeleton that the other two relax toward or propagate on. Every equation of physics is one of these three, a perturbation of one, or a system mixing them (e.g., the Navier–Stokes equations are parabolic in velocity but coupled to an elliptic pressure constraint — the mixed structure that makes them hard). Level A for the classification; the Navier–Stokes remark is Level B pending §5B.

**Connections forward.** Chapter 5B develops the modern theory: energy estimates for symmetric hyperbolic systems, Sobolev spaces H^s and weak solutions, the Lax–Milgram/Galerkin framework for elliptic equations, and Leray–Hopf weak solutions of Navier–Stokes (existence in 3D proved; regularity open → D08, D42). Chapter 6 constructs Green's functions — the resolvents of these operators. Chapter 14 catalogs the equations of physics by type; Chapter 16 treats the archetypal problems (oscillation, transport, diffusion, waves, scattering) that §§5.2–5.6 have now classified.

---

## SESSION CONTINUITY RECORD (Installment 05)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          4 (Mathematical Foundations — Ch. 4 complete, Ch. 5A done)
CURRENT CHAPTER:       Ch. 5 — PDEs I: classification, characteristics, Cauchy problem
COMPLETED SECTIONS:    §4.9 (Ch.4 tail): reduction of nth-order ODEs to first
                       order via companion matrix, Abel/Liouville check on
                       companion form, higher-order physical examples (beam
                       EI u'''' + μ ü = f), WKB connection formulas statement
                       level (Airy matching, −π/4 Maslov phase, Stokes
                       multipliers, resurgent-functions pointer), Worked
                       4.5 beam quartic dispersion; §5.1 Cauchy problem
                       definition + well-posedness expectations; §5.2 second-
                       order scalar classification — principal symbol p(x,ξ)=
                       a^{μν}ξ_μξ_ν, signature trichotomy elliptic/
                       hyperbolic/parabolic/ultrahyperbolic, 2D discriminant
                       b²−ac, Tricomi type-change, normal forms (Laplace/
                       wave/heat); §5.3 first-order systems — matrix symbol
                       Π(x,ξ), characteristic equation det Π=0, strict vs
                       symmetric (Friedrichs) hyperbolicity, characteristic
                       speeds as generalized eigenvalues; §5.4 characteristics
                       — conormal definition, bicharacteristic Hamiltonian
                       flow ẋ=∂p/∂ξ, ξ̇=−∂p/∂x, propagation-of-singularities
                       theorem (Hörmander, statement), reconciliation with
                       §3.3; §5.5 Cauchy problem examples — transport u_t+au_x=0
                       (rigid translation), wave d'Alembert solution +
                       domain of dependence/influence, heat equation forward
                       well-posed/backward ill-posed (Tychonoff), elliptic
                       Cauchy ill-posedness; Worked 5.5 sound-pulse domain of
                       dependence c=343 m/s, x₀=10 m, t₀=0.25 s → interval
                       [−75.75, 95.75] m with unit check; §5.6 Cauchy–
                       Kovalevskaya theorem statement (analytic coeffs+data,
                       non-characteristic surface ⇒ unique analytic solution),
                       proof sketch via method of majorants, limitations
                       (Hadamard counterexample for smooth data, analyticity
                       sharp, elliptic Cauchy exists-but-unstable); §5.7
                       synthesis + Figure 5.1 spacetime light-cone
                       description + forward connections
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 Ch. 5B: energy method for symmetric hyperbolic
                       and parabolic equations, Sobolev spaces H^s/weak
                       derivatives/trace, Lax–Milgram + Galerkin for elliptic,
                       Leray–Hopf weak Navier–Stokes (existence 3D, regularity
                       open), modern regularity status; then Ch. 6 Green's
                       functions (identities, free-space/half-space/sphere for
                       Laplace, Helmholtz + Sommerfeld, heat kernel, wave
                       retarded/advanced, eigenfunction expansion, reciprocity,
                       distributions, Duhamel) — TOC maps Ch.5B+Ch.6 to
                       Inst-09, Ch.7–8 to Inst-10–11, Ch.10–13 to Inst-12,
                       BUT continuity record may compress if word targets allow
REMAINING SECTIONS (Part 3 residual): §3.8 special-functions concept entry
                       still optional pending audit
APPROXIMATE WORD COUNT: 7,133 (wc -w); cumulative ~30,018 of 80,000 target
SOURCES CONSULTED:     Courant–Hilbert 1924–37 [B06]; Hadamard 1923 [B08];
                       Sobolev 1936 [B09]; Schwartz 1950–51 [B10]; Gel'fand–
                       Shilov [B11]; Ince 1926 [B12]; Titchmarsh 1937/46 [B13];
                       Bateman project [B14]; Hörmander 1983–85 [B15];
                       Coddington–Levinson 1955 [B17]; Ovsiannikov [B26];
                       Evans 2010 [B27]; John 1991 [B28]; Strauss [B29];
                       Reed–Simon [B30]; Ladyzhenskaya [B46]; Temam [B47]
EQUATIONS DOCUMENTED:  companion-matrix reduction y^{(n)}→first-order
                       system; Abel identity W′+c_{n−1}W=0 on companion form;
                       beam equation EI u''''+μ ü=f; beam dispersion
                       ω_n∝k_n²; principal symbol p(x,ξ)=a^{μν}ξ_μξ_ν;
                       signature classification (elliptic/hyperbolic/parabolic/
                       ultrahyperbolic); 2D discriminant b²−ac; Tricomi eq
                       u_xx+x u_tt=0; first-order system matrix symbol
                       Π(x,ξ)=iξ_0A⁰+iΣξ_jA^j, det Π=0; strict vs symmetric
                       hyperbolicity; characteristic speeds as generalized
                       eigenvalues; bicharacteristic flow ẋ=∂p/∂ξ,
                       ξ̇=−∂p/∂x; transport solution u(x,t)=u₀(x−at);
                       d'Alembert u=(1/2)[u₀(x−ct)+u₀(x+ct)]+(1/2c)∫v₀ ds;
                       domain of dependence [x₀−ct₀,x₀+ct₀]; Worked 5.5
                       interval [−75.75,95.75] m at c=343 m/s; heat backward
                       growth e^{κk²t}; Cauchy–Kovalevskaya statement
                       (analytic coeffs+data, non-char surface, unique
                       analytic solution); method-of-majorants proof sketch;
                       Worked 5.2 u_tt=c²(x)u_xx classification + ray bending;
                       symmetric-hyperbolic wave system ∂_tU+A∂_xU=0,
                       A=[[0,c],[c,0]], energy E=∫(u_t²+c²u_x²)dx;
                       Worked 5.6 backward-heat growth e^{κk²t},
                       κk²≈5.65×10⁴ s⁻¹ for λ=10⁻⁵ m in water
IMPORTANT CONCEPTS ESTABLISHED: elliptic/hyperbolic/parabolic/ultrahyperbolic
                       trichotomy via principal-symbol signature; normal forms
                       Laplace/wave/heat as universal local models; strict vs
                       symmetric (Friedrichs) hyperbolicity; characteristic
                       equation det Π(x,ξ)=0 for systems; bicharacteristics as
                       Hamiltonian flow of symbol; propagation of singularities;
                       finite propagation speed = domain of dependence;
                       parabolic infinite-speed-but-smoothing vs hyperbolic
                       finite-speed-no-smoothing; elliptic no-stable-Cauchy;
                       Cauchy–Kovalevskaya existence theorem + analyticity
                       sharpness + Hadamard ill-posedness; method of majorants
UNRESOLVED RESEARCH QUESTIONS: Navier–Stokes regularity; Calderón stability;
                       inverse spectral problems (carried forward); modern
                       low-regularity well-posedness for quasilinear hyperbolic
                       systems (Lions–DiPerna–Majda program)
KNOWN ERRORS REQUIRING REVIEW: none flagged; §5.6 CK proof is a sketch at
                       theorem-citation level (majorant method), not a full
                       proof — flagged Level A with [B06]/[B28] pointers
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-06.md — Part 4 Ch. 5B:
                       energy method for symmetric hyperbolic systems and
                       parabolic equations (multiply by u_t, integrate,
                       Grönwall), Sobolev spaces H^s and weak derivatives and
                       trace theorem (statement level), weak solutions and
                       Lax–Milgram/Galerkin for elliptic problems,
                       Leray–Hopf weak solutions of Navier–Stokes (3D
                       existence, regularity open), modern regularity status —
                       then if scope permits begin Ch. 6 Green's functions
                       (identities, Laplace free-space/half-space/sphere,
                       Helmholtz + Sommerfeld condition, heat kernel).
```
