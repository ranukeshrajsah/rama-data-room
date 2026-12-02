---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "TBD (wc -w, this installment; cumulative ~16,5xx)"
completion_status: "IN PROGRESS — Installment 3 of ~30 (see continuity record)"
academic_level: Graduate
prerequisite_knowledge: "Advanced calculus, linear algebra, basic ODEs/PDEs, complex analysis"
primary_subjects: "PDE theory, special functions, asymptotics, distributions, operator theory, Lie theory, differential geometry, calculus of variations, integrable systems, inverse problems"
related_domains: "PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D42, PHYS-D49"
mathematical_requirements: "Multivariable calculus, ODE/PDE theory, complex analysis, linear algebra, functional analysis"
experimental_requirements: "None (methods discipline)"
primary_sources: "Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93; Courant–Hilbert 1924–37; Sobolev 1936; Schwartz 1950–51; Hörmander 1983–85; Leray 1934"
secondary_sources: "Arfken–Weber–Harris; Bender–Orszag; Olver 1974; Evans; Reed–Simon; Varadarajan; Frankel; Nakahara; DLMF"
known_limitations: "Installments 4–30 pending; Parts 3–15 incomplete; Part 3 formal development in progress (§§3.1–3.11 covered, §3.8–3.10 at statement level)"
next_installment: "PHYS-D03-Inst-04.md (Part 3 completion: §3.8 special functions at concept level, §3.10 variational concepts formal, remainder of §3.12–3.13 tables if needed, or transition to Part 4 Ch. 4)"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      TBD (wc -w, this installment; cumulative ~16,5xx)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate
PREREQUISITE KNOWLEDGE: Advanced calculus, linear algebra, basic ODEs/PDEs, complex analysis
PRIMARY SUBJECTS:       PDE theory, special functions, asymptotics, distributions, operator theory, Lie theory, differential geometry, calculus of variations, integrable systems, inverse problems
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Multivariable calculus, ODE/PDE theory, complex analysis, linear algebra, functional analysis
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES:        Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93; Courant–Hilbert 1924–37; Sobolev 1936; Schwartz 1950–51; Hörmander 1983–85; Leray 1934
SECONDARY SOURCES:      Arfken–Weber–Harris; Bender–Orszag; Olver 1974; Evans; Reed–Simon; Varadarajan; Frankel; Nakahara; DLMF
KNOWN LIMITATIONS:      Installments 4–30 pending; Parts 3–15 incomplete; Part 3 formal development in progress (§§3.1–3.11 covered, §3.8–3.10 at statement level)
NEXT INSTALLMENT:       PHYS-D03-Inst-04.md (Part 3 completion: §3.8 special functions at concept level, §3.10 variational concepts formal, remainder of §3.12–3.13 tables if needed, or transition to Part 4 Ch. 4)
```

**Installment:** 03 · **Parts covered:** Part 3 §§3.1–3.11 formal development + §§3.12–3.13 (terminology tables, misconceptions catalog) · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7.

**Editorial note on method.** Installment 02 delivered the core analytic vocabulary of Part 3 in compressed glossary form (§§3.A–3.D). This installment does not repeat those entries; it supplies the *formal development* they point to: precise definitions, conditions of validity, worked derivations, and the distinction/misconception apparatus of §§3.12–3.13. Where a concept is fully formalized in Part 4 (Chapters 4–13), this installment states the concept and its physical meaning at the level needed to read the rest of the corpus; full proofs are deferred to the indicated chapter. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (formal development)

*Reconciliation note.* The compressed entries of §§3.A–3.D (Installment 02) remain Part 3's quick-reference glossary; the sections below supply their formal development — precise definitions, conditions, derivations, and the §§3.12–3.13 apparatus. Where a concept is fully formalized in Part 4 (Chapters 4–13), it is stated here at corpus-reading level; proofs are deferred to the indicated chapter.

## 3.1 The mathematical-physics problem types

Before individual concepts, the discipline's objects are organized by *problem type*: a template pairing a class of equations with a specification of which data are given and which are sought. Each type carries its own well-posedness theory, canonical solution method, and physical interpretation.

**3.1.1 Initial-value problems (IVPs).** *Formal definition:* an IVP specifies a differential equation plus the unknown and its derivatives on an initial hypersurface (a point for ODEs, a spacelike hypersurface for evolution PDEs). *Physical meaning:* prediction — given the state now, determine it later. *Conditions:* well-posedness typically requires hyperbolicity (finite propagation speed) or parabolicity (infinite speed but smoothing); elliptic equations are ill-posed as IVPs. *Representation:* u_t = Lu + f with u(·,0) = u₀; u_tt = c²∇²u with (u, u_t)|_{t=0} = (u₀, v₀). *Example:* the Cauchy problem for the wave equation. *Misunderstanding:* for second-order hyperbolic equations, specifying only u on the initial surface is insufficient — the time derivative is independent data. *Connections:* §3.3, Ch. 5.

**3.1.2 Boundary-value problems (BVPs).** *Formal definition:* the equation is supplemented by conditions on the boundary of a spatial domain (or a timelike boundary). *Physical meaning:* equilibrium and steady-state problems — electrostatics, steady heat conduction, elasticity, Helmholtz with sources. *Conditions:* elliptic operators need boundary conditions for uniqueness (Dirichlet, Neumann, Robin); too many overdetermine, too few leave a kernel. *Representation:* −∇²u = f in Ω with u|_{∂Ω} = g or ∂u/∂n|_{∂Ω} = h. *Example:* membrane deflection under load. *Misunderstanding:* pure Neumann problems determine u only up to an additive constant, with compatibility condition ∫_Ω f = ∮ ∂u/∂n. *Connections:* §3.5, Ch. 5, §3.6.

**3.1.3 Eigenvalue problems.** *Formal definition:* find λ and nonzero u solving Lu = λu (or Lu = λMu) subject to boundary conditions. *Physical meaning:* normal modes — resonant frequencies, energy levels; the eigenvalues are the measurable quantities. *Conditions:* for self-adjoint L with self-adjoint boundary conditions, eigenvalues are real, eigenfunctions orthogonal and (under discreteness hypotheses) complete. *Representation:* Sturm–Liouville form −(p u′)′ + q u = λ w u. *Example:* vibrating string, particle in a box. *Misunderstanding:* "eigenvalue" belongs to the operator *with its boundary conditions*, not to the differential expression alone. *Connections:* §3.6, Ch. 4.

**3.1.4 Scattering problems.** *Formal definition:* determine the solution in an unbounded domain from prescribed incoming data, with a radiation condition at infinity (outgoing waves only). *Physical meaning:* collisions and propagation to infinity — particle scattering, radar, seismology, acoustic far fields. *Conditions:* the Sommerfeld radiation condition ∂u/∂r − ik u = o(1/r) replaces boundary conditions at infinity and selects the physical solution. *Representation:* Lippmann–Schwinger equation u = u₀ + G₀ V u; far field u ~ f(θ,φ) e^{ikr}/r. *Example:* plane-wave scattering by a dielectric sphere (Mie theory). *Misunderstanding:* the radiation condition is not optional — without it the Helmholtz problem admits incoming and outgoing solutions; only one is physical. *Connections:* §3.5, §3.6.

**3.1.5 Singular perturbation problems.** *Formal definition:* a problem with a small parameter ε multiplying the highest derivative (or a coefficient), where the ε → 0 limit differs qualitatively from the ε > 0 problem. *Physical meaning:* multiscale physics — boundary layers, WKB regimes, stiff equations; ε is a ratio of physical scales. *Conditions:* naive expansion in ε fails (secular terms, lost boundary conditions); matched asymptotics or uniform methods are required. *Representation:* ε² u″ + Q(x) u = 0; ε u_t = u_xx. *Example:* Prandtl boundary layer; quantum tunneling. *Misunderstanding:* singular perturbation is structural — the equation's order drops at ε = 0, so fewer boundary conditions can be imposed and thin layers form. *Connections:* §3.11.2, Ch. 9, Ch. 16.

## 3.2 Well-posedness: the Hadamard conditions, formally

**Formal definition.** Let P be a problem: a differential operator L, a data space X (initial and/or boundary data), and a solution map S: X → Y into a solution space Y. *Hadamard well-posedness* [D03-B08] requires:

1. **Existence:** for every admissible datum, S(d) exists in Y.
2. **Uniqueness:** S(d) is a single element of Y.
3. **Continuous dependence:** S: X → Y is continuous — small data changes produce small solution changes, measured in the norms of X and Y.

*Physical meaning.* Condition (3) is what physics cares about most: a law predicting the future unstably — small measurement errors producing large prediction errors — is useless even if solutions exist and are unique. Hadamard's framing (Level A as definition) turned "solve the equation" into "analyze the solution map."

*Conditions.* Well-posedness is *relative to the choice of function spaces*: the heat equation is well-posed in L²-based Sobolev norms forward in time but ill-posed backward; the Cauchy problem for Laplace's equation is ill-posed in every standard space. The spaces are part of the problem's statement.

**Worked example 3.2 — why the backward heat equation is ill-posed.** Consider u_t = κ u_xx on x ∈ ℝ (κ > 0 the thermal diffusivity, m²/s) posed *backward*: given u(x, T), find u(x, 0). Separated solutions u = e^{ikx} e^{σt} give σ = −κk². The backward evolution in τ = T − t reads u_τ = −κ u_xx, whose mode evolves as e^{+κk²τ}. A terminal-data perturbation of amplitude ε₀ in wavenumber k grows to ε₀ e^{κk²T}. For any T > 0 and any desired error E, choose k with κk²T > ln(E/ε₀): the solution map is discontinuous — unbounded — in every Sobolev norm. No amount of data precision controls the prediction: the precise mechanism of "the heat equation cannot be run backward" (Level A). Forward in time, σ = −κk² damps every mode and energy estimates give continuous dependence.

*Connections.* Energy estimates (the standard tool proving conditions 2–3, Ch. 5); Holmgren's uniqueness theorem; Leray–Hopf theory (Inst-02 §2.10); inverse problems, where ill-posedness is the generic obstacle (Ch. 19).

## 3.3 Characteristics and the domain of dependence

**Formal definition.** For a second-order scalar PDE, the *principal symbol* is obtained by replacing each derivative ∂/∂x^μ by ξ_μ and discarding lower-order terms: p(x, ξ) = a^{μν}(x) ξ_μ ξ_ν. A nonzero covector ξ is **characteristic** at x if p(x, ξ) = 0; a *characteristic surface* is a hypersurface whose conormal satisfies p = 0 everywhere on it, and its integral curves are characteristic curves (Level A; full theory Ch. 5, [D03-B15]).

*Physical meaning.* Characteristics are the paths along which information propagates: light rays for the wave equation, flow lines for transport equations. For diffusion equations there are no real characteristics — information spreads infinitely fast, the sharp distinction between hyperbolic and parabolic physics.

**Canonical example.** The wave equation u_tt = c² u_xx: p = ξ_t² − c² ξ_x² = 0 gives ξ_t = ±c ξ_x, i.e., curves x ± ct = const — two characteristic families. d'Alembert's solution u = f(x − ct) + g(x + ct) superposes right- and left-moving profiles, each constant along its characteristics. *Domain of dependence:* u(x₀, t₀) depends only on initial data in [x₀ − ct₀, x₀ + ct₀] — the intersection of the domain with the backward light cone; the forward cone is the *domain of influence*. This is the mathematical content of "no signal travels faster than c."

*Conditions.* Characteristic analysis is local and needs smooth coefficients classically; for nonsmooth coefficients the modern tool is Hörmander's propagation-of-singularities theorem (Ch. 19). In several spatial dimensions the characteristic surfaces are cones, not curves. *Connections.* Huygens' principle (wave signals in odd spatial dimensions are supported exactly on the light cone, Level A); the eikonal equation of geometric optics is the characteristic equation; finite propagation speed underlies causality (→ D16/D17).

**Figure 3.2 (described).** Spacetime diagram of the 1 + 1 dimensional wave equation: the (x, t) plane with two families of characteristic lines x − ct = const and x + ct = const forming a diamond (light cone) with vertex at the observation point (x₀, t₀). The backward light cone intersects the initial line t = 0 in the segment [x₀ − ct₀, x₀ + ct₀], shaded as the domain of dependence; the forward cone is shaded as the domain of influence. Annotations mark that data outside the dependence segment cannot affect u(x₀, t₀) — the geometric statement of finite propagation speed.

## 3.4 Boundary-condition taxonomy

Boundary conditions are not ancillary; they are part of the problem's definition and determine existence, uniqueness, and the spectrum. The standard taxonomy:

- **Dirichlet:** u|_{∂Ω} = g — the field value is prescribed (fixed temperature, grounded conductor).
- **Neumann:** ∂u/∂n|_{∂Ω} = h — the normal flux is prescribed (insulated boundary, prescribed heat flux). Pure Neumann problems determine u only up to a constant, with compatibility condition ∫_Ω f = ∮ ∂u/∂n.
- **Robin:** α u + β ∂u/∂n = γ — a linear combination; models radiation into a surrounding medium or elastic support.
- **Periodic:** u and its derivatives match on identified boundary pieces — the torus; produces discrete spectra via Bloch/Floquet theory (band structure).
- **Radiation (Sommerfeld):** for Helmholtz-type equations on unbounded domains, ∂u/∂r − ik u → 0 as r → ∞ — selects outgoing waves; the boundary condition at infinity.
- **Matching:** continuity of field and flux across an interface between two media — the interface conditions of electromagnetism and elasticity.
- **Initial conditions** for evolution problems, and **absorbing/artificial boundary conditions** for truncated computational domains (Ch. 5; numerics → D42).

*Formal note — essential vs. natural boundary conditions.* In the variational formulation, **essential** (Dirichlet-type) conditions are imposed on the trial-function space, while **natural** conditions emerge from the vanishing of the first variation without being imposed — the Neumann condition is the natural boundary condition of the Dirichlet energy. Which boundary conditions are admissible is therefore a structural question, not bookkeeping (Ch. 12). *Connections.* Self-adjointness requires symmetric boundary conditions (Dirichlet or Neumann, not arbitrary Robin); the spectral theorem (§3.6) applies only with such conditions.

## 3.5 Green's functions and fundamental solutions: formal definitions and construction

**Definitions.** Let L be a linear differential operator.

- A **fundamental solution** E is a distribution satisfying LE = δ — the response to a point source in free space.
- A **Green's function** G(x, x′) for L on a domain Ω with boundary conditions B solves LG(x, ·) = δ_x′ with G satisfying B in the second argument; then u(x) = ∫_Ω G(x, x′) f(x′) dx′ solves Lu = f with homogeneous boundary conditions.
- The **jump condition** is the distributional content of the delta source: integrating across a small surface enclosing x′ gives ∂G/∂n|₊ − ∂G/∂n|₋ = −1 (sign conventions vary).
- **Reciprocity:** for formally self-adjoint L with symmetric boundary conditions, G(x, x′) = G(x′, x).

**Worked example 3.5 — the free-space Green's function of −∇² in ℝ³.** We construct E satisfying −∇²E = δ³(x). For x ≠ 0 this is Laplace's equation; the point source is rotationally invariant, so E = E(r) is radial. Then ∇²E = (1/r²) d/dr(r² E′); for r > 0, ∇²E = 0 gives r²E′ = const, E′ = A/r², E = −A/r + const, and E → 0 at infinity fixes the constant: E = A/r.

The constant A is fixed by the delta condition. Integrate −∇²E = δ over a ball B_ε and apply the divergence theorem:

∫_{B_ε} −∇²E dV = −∮_{∂B_ε} ∂E/∂n dS = ∫_{B_ε} δ dV = 1.

With E = A/r: ∂E/∂r = −A/r², so ∮ ∂E/∂n dS = (−A/ε²)(4πε²) = −4πA, and 4πA = 1 gives **A = 1/(4π)**:

E(x) = 1/(4π|x|),   i.e.,   −∇² (1/(4πr)) = δ³(x).

This is the Newtonian potential kernel — the electrostatic potential of a point charge in SI units is φ = q/(4πε₀ r), the Green's function of −ε₀∇² evaluated at the source. The same function gives the steady-state temperature field of a point heat source: one Green's function, every Laplace-type physics problem.

**Worked example 3.5b — the 1 + 1 dimensional wave equation.** For L = ∂_t² − c²∂_x², the fundamental solution is supported on the light cone. The operator factors, (∂_t − c∂_x)(∂_t + c∂_x)G = δ; each first-order factor has fundamental solution a Heaviside step propagating along its characteristic, and composition gives

G(x, t; x′, t′) = (1/2c) θ(t − t′) θ( c(t−t′) − |x − x′| ),

nonzero only inside the forward light cone of the source event (x′, t′), the prefactor 1/(2c) fixed by the delta normalization. The field u(x,t) = ∫∫ G f dx′dt′ is the accumulated contribution of sources on the past light-cone segment — the mathematical form of Huygens' principle in 1D (in 3D the support is the cone *surface*, the sharp signal; in 2D it fills the cone interior — a dimension-dependent fact with real consequences, Level A).

*Misunderstanding.* "Green's function" is used loosely for both the free-space fundamental solution and the domain Green's function satisfying boundary conditions; they coincide only on unbounded domains or for image constructions. Green's functions are distributions — the 1/r singularity is integrable, but derivatives of Green's functions (field strengths, e.g., E = −∇φ) are genuinely distributional.

*Connections.* Method of images (domain Green's functions by image sources, Inst-02 §2.2); eigenfunction expansion G = Σ φ_n(x)φ_n(x′)/λ_n — the resolvent kernel; Duhamel's principle (Ch. 6).

## 3.6 Eigenvalues, eigenfunctions, and the spectrum: formal development

**The Sturm–Liouville problem.** The canonical eigenvalue problem is

− d/dx [ p(x) du/dx ] + q(x) u = λ w(x) u,   x ∈ (a, b),

with separated self-adjoint boundary conditions (u(a) = u(b) = 0, or u′(a) = u′(b) = 0, or periodic). Here p > 0, w > 0 are weight functions, q a potential; λ is the spectral parameter. *Physical meaning:* the normal-mode equation — p relates to stiffness/tension, q to the potential, w to mass density, λ to squared frequency or energy. Level A as standard form.

**Discrete vs. continuous spectrum.** On a *bounded* interval with separated self-adjoint boundary conditions the spectrum is **discrete**: λ₁ < λ₂ < ⋯ → ∞, each eigenvalue simple, eigenfunctions a complete orthonormal set in L²_w(a,b). On the half-line or whole line the spectrum typically has a **continuous** part (scattering states, not normalizable) plus possibly discrete eigenvalues below threshold — the finite square well has finitely many bound states and a continuum of scattering states. Discrete vs. continuous is the mathematical shadow of bound vs. free states.

**Spectral theorem for self-adjoint operators (statement level).** Let A be self-adjoint on a Hilbert space H (possibly unbounded, dense domain). Then there is a unique projection-valued measure E on the Borel σ-algebra of ℝ with A = ∫_ℝ λ dE(λ); every ψ ∈ H decomposes as ψ = ∫ dE(λ) ψ. Consequences (Level A; proofs in Ch. 4, Ch. 10): the spectrum σ(A) is real; eigenvectors for distinct eigenvalues are orthogonal; A generates a unitary group e^{−itA} (Stone's theorem) — the rigorous content of "quantum time evolution is unitary." For *compact* self-adjoint operators the spectral measure is a discrete sum A = Σ λ_n ⟨·, e_n⟩ e_n with orthonormal eigenbasis — the infinite-dimensional analogue of the symmetric-matrix spectral theorem.

**Completeness.** {e_n} ⊂ H is *complete* if span{e_n} is dense — equivalently ⟨f, e_n⟩ = 0 ∀n ⟹ f = 0; then f = Σ ⟨f, e_n⟩ e_n converges in norm and Parseval's identity ‖f‖² = Σ |⟨f, e_n⟩|² holds. For Sturm–Liouville problems completeness is a theorem (Titchmarsh [D03-B13]; Weyl–Kodaira theory); for non-self-adjoint or singular problems it can fail — completeness belongs to the operator *with its boundary conditions*, not the differential expression.

**Worked example 3.6 — particle in a box vs. free particle.** Ĥ = −(ℏ²/2m) d²/dx² on [0, L] with Dirichlet conditions has eigenfunctions φ_n = √(2/L) sin(nπx/L), eigenvalues E_n = n²π²ℏ²/(2mL²) — a *discrete* spectrum, a complete orthonormal basis of L²[0,L]. The same operator on ℝ has *continuous* spectrum E = ℏ²k²/2m, k ∈ ℝ, with generalized eigenfunctions e^{ikx} not in L² — normalized via δ in the rigged-Hilbert-space sense (Gel'fand triple, Ch. 10). Confinement quantizes energy; freedom gives a continuum — the physics is immediate, and the mathematics is the spectral theorem distinguishing pure-point from continuous spectrum.

*Connections.* Fourier series = eigenfunction expansion of −d²/dx² on the circle; spherical harmonics = eigenfunctions of the angular Laplacian on S²; Weyl's law N(λ) ~ C λ^{n/2} connects spectrum to geometry (Ch. 19).

## 3.7 Distributions: formal development

**Test functions.** The space 𝒟(Ω) = C^∞_c(Ω) of smooth compactly supported functions, with its inductive-limit topology, is the arena of *distribution theory* [D03-B10]. Its dual 𝒟′(Ω) — continuous linear functionals T: 𝒟(Ω) → ℂ — is the space of **distributions** (generalized functions), written ⟨T, φ⟩. The smaller test space 𝒮(ℝⁿ) of Schwartz functions (rapidly decreasing with all derivatives) yields **tempered distributions** 𝒮′ — containing δ, polynomials, and all tempered Fourier transforms.

**The delta distribution.** δ is defined not as a function but by its action: ⟨δ, φ⟩ = φ(0) — it "picks out the value at the origin." Properties (Level A theorems):

- **Sifting:** ∫ f(x) δ(x − a) dx = f(a) for continuous f (the integral is the pairing).
- **Scaling:** δ(ax) = δ(x)/|a|; δ(g(x)) = Σ δ(x − x_i)/|g′(x_i)| over simple zeros.
- **Derivatives:** ⟨δ^{(k)}, φ⟩ = (−1)^k φ^{(k)}(0); δ′ is a dipole, δ″ a quadrupole — the multipole expansion of charge distributions.
- **Composition:** f(x)δ(x − a) = f(a)δ(x − a); f(x)δ′(x) = f(0)δ′(x) − f′(0)δ(x).
- **Convolution:** δ * f = f; (δ′) * f = f′ — differentiation as convolution; ℱ[δ] = 1 tempered.

**Operations.** Every distribution has derivatives of all orders: ⟨T′, φ⟩ = −⟨T, φ′⟩ — this is how the step function's derivative is δ. Products of distributions are *not* defined in general — δ² and f·δ for discontinuous f are meaningless; a structural fact (wavefront-set obstruction, Ch. 19), not a technicality. Linear PDEs with distributional data have distributional solutions; the theory legitimizes every Green's function, propagator, and Feynman-diagram internal line of QFT (→ D21).

*Misunderstanding.* "δ(x) is the limit of narrow tall functions" suggests δ is approximately a function; the precise statement is that δ is the limit *in 𝒟′* of such sequences — weak (distributional) convergence, not pointwise. That is why physicists' "δ ≈ narrow Gaussian" computations give correct answers when integrated against test functions.

## 3.8 Symmetry concepts: Lie groups and Lie algebras, formal development

**Definitions.** A **Lie group** G is a smooth manifold with a group structure whose multiplication and inversion are smooth; its **Lie algebra** 𝔤 = T_eG is the tangent space at the identity, with bracket [X, Y] = XY − YX in matrix realizations. The **exponential map** exp: 𝔤 → G sends X to the value at t = 1 of the one-parameter subgroup e^{tX} generated by X; locally it is a diffeomorphism near 0.

**Canonical example — so(3) and su(2).** The Lie algebra so(3) consists of 3×3 real antisymmetric matrices, equivalently ℝ³ with the cross product: identify X ∈ so(3) with **a** ∈ ℝ³ via X**v** = **a** × **v**; then [**a**, **b**] = **a** × **b**. The exponential is Rodrigues' formula,

exp(**a**) = I + (sin|a|/|a|)[a]× + ((1 − cos|a|)/|a|²)[a]×²,

a rotation by angle |a| about axis **a**/|a|. This is the rigorous form of "angular velocity ↔ rotation": the algebra element is the angular velocity, the group element the finite rotation. For su(2) — 2×2 anti-Hermitian traceless matrices, equivalently ℝ³ via Pauli matrices — exp gives SU(2), and the covering map SU(2) → SO(3), U ↦ R_{ij} = (1/2)Tr(σ_i U σ_j U†), is 2-to-1 with kernel {±I}: *SU(2) is the double cover of SO(3)* — the origin of spinors and of the fact that a 2π rotation is not the identity on spin-½ states (→ D20). Same algebra locally (so(3) ≅ su(2)), different global groups: the algebra sees infinitesimal symmetry, the group sees global topology.

**Representations.** A representation is a homomorphism ρ: G → GL(V); its differential dρ: 𝔤 → gl(V) linearizes it. *Peter–Weyl theorem* (statement level): for compact G, matrix elements of irreducible unitary representations form a complete orthogonal system in L²(G) — harmonic analysis on groups, the reason angular-momentum states |l, m⟩ are complete. **Casimir operators** — central elements of the universal enveloping algebra — label irreducible representations (J² has eigenvalue ℓ(ℓ+1)ℏ² on spin-ℓ). **Invariants** of group actions organize separation of variables: spherical symmetry ⟹ spherical harmonics diagonalize the angular Laplacian.

*Conditions.* Every finite-dimensional Lie algebra integrates to a Lie group (Lie's third theorem), but the group is not unique globally — SU(2) vs. SO(3). Noncompact groups (Lorentz O(1,3), gauge groups) require more care: unitary representations are infinite-dimensional.

*Misunderstanding.* "Lie algebra is the group for small rotations" understates it: the algebra is the *infinitesimal* structure — it determines the group's local structure completely but not its global topology, and it is the natural object for physics because conserved quantities, angular momenta, and gauge fields live in the algebra, not the group.

*Connections.* Noether's theorem links continuous symmetries to conservation laws (general statement Ch. 12; mechanics → D02); Killing–Cartan classification (Ch. 11); gauge theories are connections on principal bundles with structure group G (→ D21).

## 3.9 Variational concepts: statement level

A **functional** J[u] = ∫_Ω F(x, u, ∇u) dx assigns a number to each admissible function; **extremals** satisfy δJ = 0, yielding the **Euler–Lagrange equation** ∂F/∂u − Σ ∂/∂x^i (∂F/∂u_i) = 0 (derivation in Ch. 12). Two methods exist: *indirect* (formulate the equation, then solve) and *direct* (minimize J in a function space — Tonelli's theorem gives existence under coercivity; the foundation of modern elliptic theory). **Constraints** are handled by Lagrange multipliers; **Noether's theorem** in general form states that every continuous symmetry of J yields a conserved current — the deepest single result connecting symmetry to conservation (mechanical version → D02; Ch. 12). *Physical meaning:* variational principles are not merely solution techniques — they encode the deepest structure of the laws (least action, Dirichlet principle for electrostatics, maximum entropy in statistical mechanics).

## 3.10 Geometric concepts: connections and curvature, formal development

**Covariant derivative.** On a Riemannian manifold (M, g), a **connection** assigns to vector fields X, Y a derivative ∇_X Y that is C^∞-linear in X, satisfies the Leibniz rule in Y, and — for the Levi-Civita connection — is **torsion-free** (∇_X Y − ∇_Y X = [X, Y]) and **metric-compatible** (∇g = 0). The fundamental theorem (Level A; Kobayashi–Nomizu [D03-B39]): there is a *unique* such connection, with Christoffel symbols

Γ^λ_{μν} = (1/2) g^{λσ} (∂_μ g_{νσ} + ∂_ν g_{μσ} − ∂_σ g_{μν}),

so that in coordinates (∇_μ V)^ν = ∂_μ V^ν + Γ^ν_{μλ} V^λ. *Physical meaning:* the covariant derivative is the derivative an observer comoving with the geometry would take — it removes the "apparent" change due to the coordinate frame, leaving the intrinsic change of the field. Parallel transport along γ is defined by ∇_γ̇ V = 0; a vector is parallel iff its covariant derivative along every curve vanishes.

**Curvature.** The **Riemann curvature tensor**

R(X, Y) Z = ∇_X ∇_Y Z − ∇_Y ∇_X Z − ∇_[X,Y] Z,

in coordinates R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} − ∂_ν Γ^ρ_{μσ} + Γ^ρ_{μλ}Γ^λ_{νσ} − Γ^ρ_{νλ}Γ^λ_{μσ}, measures the failure of covariant derivatives to commute — equivalently, the failure of parallel transport around an infinitesimal loop to return a vector to itself. Contractions give the **Ricci tensor** R_{μν} = R^λ_{μλν} and **scalar curvature** R = g^{μν} R_{μν}. *Physical meaning:* curvature is the geometric content of gravity — Einstein's equation G_{μν} = (8πG/c⁴) T_{μν} equates the Einstein tensor (built from R) to the stress-energy tensor (physics → D17); for gauge theories the field strength F_{μν} = ∂_μ A_ν − ∂_ν A_μ + [A_μ, A_ν] is the curvature of a connection on a principal bundle (→ D21). *Conditions:* R ≡ 0 iff the manifold is locally flat (isometric to Euclidean space locally); curvature is tensorial — its vanishing is coordinate-independent. *Misunderstanding:* curvature is not extrinsic bending — intrinsically curved surfaces need not be embedded (detected by parallel transport around loops: a vector transported around a loop on a sphere rotates by the enclosed area); and flat (R = 0) does not imply trivial topology (a flat torus).

*Connections.* The same formalism with structure group U(1) gives electromagnetism's vector potential (Weyl's gauge principle, Inst-02 §2.12); geodesics are curves of parallel-transported tangent vectors, extremizing length (→ D01/D17); the Gauss–Bonnet theorem links curvature to topology.

## 3.11 Asymptotics, integrability, and complex-analytic concepts: formal development

**3.11.1 Asymptotic vs. convergent expansions.** A series Σ a_n(x) *converges* as x → x₀ if partial sums have a finite limit; it is an *asymptotic expansion* of f if, for every N, f(x) − Σ_{n≤N} a_n(x) = o(a_N(x)) as x → x₀ (Bender–Orszag [D03-B23]; Olver [D03-B24]). Asymptotic series in physics typically *diverge* for every fixed x — coefficients grow factorially — yet at optimal truncation they achieve exponential accuracy, often far better than any convergent series of comparable effort. Resurgence theory shows divergent series encode exact information in their exponentially small remainder — the tail "knows" about nonperturbative physics (tunneling, instantons).

**3.11.2 WKB approximation: derivation sketch.** Consider the 1D Schrödinger-type equation in Liouville normal form (after removing first-derivative terms)

eps² y″(x) + Q(x) y(x) = 0,   eps ≪ 1,

the dimensionless form of −(ℏ²/2m)y″ + V(x)y = Ey. Seek y = exp(i S(x)/eps) — the WKB ansatz (Wentzel–Kramers–Brillouin, 1926; Level A as method). Substituting and expanding S = S₀ + eps S₁ + …:

- Order eps⁰: −(S₀′)² + Q = 0, the **eikonal equation** S₀′ = ±√Q = ±p(x) — the classical momentum; y ~ exp(±i ∫ p dx/eps) are locally plane waves with slowly varying wavenumber.
- Order eps¹: transport equation 2 S₀′ S₁′ + S₀″ = 0 gives S₁ = −(1/2) ln p, amplitude A ∝ p^{−1/2} — conservation of probability current (amplitude inversely proportional to classical velocity).

So y(x) ≈ C p(x)^{−1/2} exp(±(i/eps) ∫^x p dx′). *Physical meaning:* quantum mechanics reduces to classical mechanics plus O(eps) corrections — the semiclassical limit. *Conditions:* requires p ≠ 0 and p varying slowly on the local wavelength (|p′/p²| ≪ 1/eps); it **breaks down at turning points** where Q = 0 (p = 0): the eikonal equation degenerates and the approximation diverges — the Airy-type transition is handled by Langer's uniform approximation or matched asymptotics (Ch. 9). WKB quantization (∮ p dx = 2π eps (n + 1/2)) reproduces the Bohr–Sommerfeld spectrum and is the ancestor of modern exact WKB and resurgence (→ D20).

**3.11.3 Stokes phenomenon.** For solutions of ODEs with irregular singular points, asymptotic expansions in different sectors of the complex plane differ by exponentially small terms that switch on — in the *asymptotic description*, not the function — across **Stokes lines**, defined by coincidence of the imaginary parts of two competing exponential phases (Inst-02 §3.D.3, Figure 3.1). *Physical meaning:* exponentially small effects (tunneling amplitudes ~ e^{−S/eps}, nonperturbative sectors) are invisible in one sector's expansion and dominant in another's; Stokes multipliers are determined by global monodromy data. Level A as theory (Olver [D03-B24]; Dingle's formulation).

**3.11.4 Monodromy.** Analytically continuing a solution of a linear ODE around a singular point z₀ returns a possibly different solution: Y(z) → Y(z) M, M ∈ GL(n, ℂ) the **monodromy matrix**. The monodromy representation of the fundamental group of ℂ minus the singular set is the equation's global invariant. *Physical meaning:* monodromy encodes connection formulas between asymptotic regions; quantization conditions often require single-valuedness, i.e., trivial monodromy (the hypergeometric equation's exponents determine when solutions are single-valued — the origin of quantized angular momentum ℓ). For Fuchsian equations (regular singular points only) monodromy is determined by local exponents; irregular singular points bring in Stokes data. *Misunderstanding:* monodromy is not multivaluedness of the solution — a single-valued function like J_ν(z) can have solutions with nontrivial monodromy; conversely nontrivial monodromy does not make the function "physically ambiguous" — it is the connection data.

**3.11.5 Riemann surfaces and branch cuts.** A multi-valued analytic function f(z) (e.g., z^{1/2}, log z, ₂F₁) becomes single-valued on its **Riemann surface**: n sheets (n = number of branches) glued along **branch cuts** emanating from branch points, permuted on crossing. The surface is a one-dimensional complex manifold whose genus and topology encode the monodromy group. *Physical meaning:* scattering amplitudes, conformal-field-theory correlators, and integrable-system solutions are naturally single-valued on Riemann surfaces; the branch cut is a *choice of representation*, not a physical singularity — moving it changes the sheet decomposition, not the function. The hyperelliptic curve y² = ∏(x − e_i) underlies finite-gap KdV solutions and the theory of elliptic functions (Ch. 8; soliton physics → D49).

**3.11.6 Integrability: Liouville–Arnol'd and Painlevé.** A Hamiltonian system with n degrees of freedom is **Liouville integrable** if it admits n independent conserved quantities in involution (mutually Poisson-commuting); the **Liouville–Arnol'd theorem** (statement level) then says compact connected level sets of the integrals are n-tori on which motion is quasiperiodic, and action–angle variables exist making the dynamics linear — integrability = solvability by quadratures plus explicit spectral data. The **Painlevé property** for an ODE: all movable singularities of solutions are poles (no movable branch points or essential singularities); Painlevé's classification (1900) showed only six second-order ODE families have this property — the **Painlevé transcendents**, nonlinear special functions generalizing elliptic functions. For PDEs, the **Painlevé test** (singularities confined to movable poles in complexified variables) is a necessary indicator — KdV, NLS, sine-Gordon pass; generic nonlinear PDEs fail. *Physical meaning:* integrable systems are the exactly solvable sector of nonlinear physics — solitons, finite-gap potentials, isomonodromic deformations (IST, Ch. 19; → D49).

## 3.12 Terminology distinction tables (Part 3)

*Table 3.1 — Solution concepts.*

| Term | Definition | Key distinction |
|---|---|---|
| Classical solution | u ∈ C^k satisfies Lu = f pointwise | requires more regularity than physics often provides |
| Weak solution | u ∈ H^s satisfies ∫ u L*φ = ∫ f φ ∀ test φ | exact, not approximate; regularity may be lower |
| Distributional solution | equality holds in 𝒟′ | permits δ-type sources and singular data |
| Fundamental solution | LE = δ in free space | no boundary conditions; unique up to homogeneous solutions |
| Green's function | LG = δ_x′ with boundary conditions B | depends on Ω and B; unique given B |
| Eigenfunction | Lu = λu, u ≠ 0, with boundary conditions | property of operator + boundary conditions, not of L alone |
| Normal mode | eigenfunction of a self-adjoint spatial operator | the time dependence is then fixed (e.g., e^{±iωt}) |

*Table 3.2 — Spectral terminology.*

| Term | Meaning |
|---|---|
| Eigenvalue | λ with Lu = λu having nonzero solution |
| Continuous spectrum | λ for which Lu − λu is injective with dense nonclosed range; generalized eigenfunctions not in H |
| Point spectrum | set of eigenvalues |
| Resolvent set | ℂ ∖ σ(A); (A − z)⁻¹ exists and is bounded there |
| Essential spectrum | spectrum not consisting of isolated finite-multiplicity eigenvalues |
| Characteristic value | synonym for eigenvalue in older texts (avoid; prefer eigenvalue) |

*Table 3.3 — Geometry and group terminology.*

| Term | Definition | Common confusion |
|---|---|---|
| Lie group G | smooth manifold + group | vs. Lie algebra 𝔤 = T_eG — algebra is infinitesimal |
| Exponential map | exp: 𝔤 → G, one-parameter subgroups | not globally invertible (e.g., SO(3) rotations by 2π) |
| Covariant derivative ∇_X Y | intrinsic derivative along X | vs. partial derivative — differs by connection terms |
| Christoffel symbols Γ | Levi-Civita connection coefficients | not tensors — transform with an inhomogeneous term |
| Riemann tensor R | curvature of Levi-Civita connection | vs. Ricci/scalar — different contractions, different info |
| Principal bundle connection | gauge-covariant derivative on a bundle | generalizes Γ; curvature = field strength F_{μν} |
| Monodromy | analytic continuation around singularity | vs. multivaluedness of the function itself |
| Branch cut | curve where sheets of a Riemann surface are joined | representation choice, not a physical singularity |

*Table 3.4 — Asymptotic terminology.*

| Term | Meaning |
|---|---|
| Convergent series | partial sums → finite limit |
| Asymptotic series | error after N terms is o(a_N); typically divergent |
| Optimal truncation | stop at least term; error ~ first omitted term, often exponentially small |
| Uniform asymptotics | valid across transition regions (turning points, caustics) |
| Stokes phenomenon | exponentially small terms switch across Stokes lines |
| WKB | semiclassical ansatz y ~ A e^{iS/eps}; eikonal + transport |
| Matched asymptotics | separate inner/outer expansions matched in overlap |

## 3.13 Common misconceptions catalog (Part 3)

1. **"A solution exists" suffices.** No — Hadamard well-posedness requires existence *and* uniqueness *and* continuous dependence; the backward heat equation has solutions but is useless for prediction.
2. **"Green's function" is unambiguous.** It is not — free-space fundamental solution vs. domain Green's function with boundary conditions are different objects; reciprocity and jump conditions are theorems, not definitions.
3. **"The delta function is a very tall narrow function."** It is a distribution defined by ⟨δ, φ⟩ = φ(0); products like δ² are undefined, and δ is a limit in 𝒟′, not a function.
4. **"Weak solutions are approximate solutions."** They are exact solutions in a generalized (variational/integral) sense; the open question is whether they are also classical (regularity).
5. **"Classification of a PDE is classification of its solutions."** The elliptic/hyperbolic/parabolic type is a property of the operator's principal symbol — a hyperbolic equation can have smooth or singular solutions; the type constrains which *problems* are well-posed.
6. **"Eigenvalues belong to the equation."** They belong to the operator *with its boundary conditions*; changing boundary conditions changes the spectrum.
7. **"Completeness is automatic."** Eigenfunctions of self-adjoint problems with self-adjoint boundary conditions are complete; for non-self-adjoint or singular problems completeness can fail.
8. **"Symmetric = self-adjoint."** For unbounded operators they differ by domain; this distinction generates the theory of self-adjoint extensions and is why boundary conditions are spectral data.
9. **"The Lie algebra is just the group near the identity."** The algebra determines local structure but not global topology — SO(3) and SU(2) share so(3) ≅ su(2) but are different groups with different representation theories.
10. **"Covariant derivative is just partial derivative plus corrections."** It is the intrinsic derivative on the manifold/bundle; in flat space with Cartesian coordinates the correction vanishes, but the concept is geometric, not notational.
11. **"Curvature = bending in embedding space."** Curvature is intrinsic — detected by parallel transport around loops; a manifold need not be embedded to be curved, and extrinsic curvature is a different notion.
12. **"Divergent series are useless."** Asymptotic series, though divergent, give exponentially accurate approximations at optimal truncation and encode nonperturbative information (resurgence).
13. **"WKB is ordinary perturbation theory."** It is a *singular* perturbation expansion — the small parameter multiplies the highest derivative — and it fails at turning points where the classical picture degenerates.
14. **"Stokes lines are singularities."** They are properties of the asymptotic representation; the function is analytic across them — only the asymptotic expansion changes.
15. **"Branch cuts are physical."** They are bookkeeping devices for multi-valued functions; the function on its Riemann surface is single-valued and the cut position is arbitrary within homotopy constraints.
16. **"Integrable means easy."** Integrable means solvable by quadratures/spectral methods — the solutions (Painlevé transcendents, finite-gap potentials) can be extremely complicated.
17. **"The radiation condition is a technicality."** Without it, the Helmholtz problem admits incoming + outgoing solutions; the Sommerfeld condition is what selects the physical one — it *is* the boundary condition at infinity.

---

## SESSION CONTINUITY RECORD (Installment 03)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          3 (formal development §§3.1–3.13; glossary §3.A–3.D retained)
CURRENT CHAPTER:       Ch. 3 (Part 3 substantially complete at concept level)
COMPLETED SECTIONS:    Part 3 §§3.1–3.11 formal development — problem types
                       (IVP/BVP/eigenvalue/scattering/singular perturbation);
                       Hadamard well-posedness with backward-heat worked
                       example; characteristics/domain of dependence with
                       d'Alembert derivation and Figure 3.2; boundary
                       condition taxonomy incl. essential/natural; Green's
                       functions with full derivations (3D Poisson E=1/4πr;
                       1+1 wave retarded G); spectral theory formal
                       (Sturm–Liouville, discrete vs continuous spectrum,
                       spectral theorem statement, particle-in-box example);
                       distributions (test functions, delta properties,
                       operations, no-product theorem); Lie groups/algebras
                       (so(3)/su(2), exponential/Rodrigues, double cover,
                       Peter–Weyl/Casimir statements); variational concepts
                       (statement level); covariant derivative/Levi-Civita/
                       curvature tensors; Liouville–Arnol'd + Painlevé
                       property; asymptotic vs convergent; WKB derivation
                       sketch for eps²y″+Qy=0; Stokes phenomenon;
                       monodromy; Riemann surfaces/branch cuts;
                       §§3.12 terminology tables (4 tables); §3.13
                       misconceptions catalog (17 items)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 residual: §3.8 special functions at concept
                       level may need a short formal entry if required by
                       audit; Parts 4–15 (see TOC_AND_ALLOCATION.md —
                       Inst-04 onward: Ch. 4 ODE/Sturm–Liouville/spectral)
APPROXIMATE WORD COUNT: TBD of 80,000 target; cumulative ~16,5xx
SOURCES CONSULTED:     Hadamard 1923 [B08]; Sobolev 1936 [B09]; Schwartz
                       1950–51 [B10]; Titchmarsh [B13]; Hörmander
                       [B15]; Olver 1974 [B24]; Evans [B27]; Reed–Simon
                       [B30]; Varadarajan [B33]; Hall [B34]; Frankel
                       [B35]; Nakahara [B36]; Kobayashi–Nomizu [B39];
                       Painlevé 1900 [B05]; Bender–Orszag [B23];
                       Courant–Hilbert [B06]; DLMF [B51]
EQUATIONS DOCUMENTED:  backward-heat mode amplification eps0·e^{κk²T};
                       d'Alembert u=f(x−ct)+g(x+ct); domain-of-dependence
                       segment [x0−ct0, x0+ct0]; −∇²(1/4πr)=δ³(x) full
                       derivation; 1+1 wave retarded Green's function
                       (1/2c)θ(t−t′)θ(c(t−t′)−|x−x′|); Sturm–Liouville
                       normal form; box eigenvalues n²π²ℏ²/2mL²;
                       Rodrigues formula; Christoffel symbols; Riemann
                       tensor coordinate form; WKB eikonal (S0′)²=Q and
                       transport A∝p^{−1/2}; WKB quantization ∮pdx=2πeps(n+1/2)
IMPORTANT CONCEPTS ESTABLISHED: Hadamard three conditions + space-relative
                       well-posedness; characteristics via principal symbol;
                       domain of dependence = backward light cone; BC
                       taxonomy incl. essential/natural; fundamental
                       solution vs Green's function + jump/reciprocity;
                       discrete vs continuous spectrum; spectral theorem
                       (projection-valued measure, Stone); completeness =
                       Parseval; distribution operations incl. no-product;
                       Lie algebra vs group (SO(3)/SU(2) double cover);
                       Levi-Civita uniqueness; curvature as holonomy;
                       Liouville–Arnol'd; Painlevé property/test; Stokes
                       lines; monodromy matrices; Riemann surfaces
UNRESOLVED RESEARCH QUESTIONS: Navier–Stokes regularity; Calderón
                       stability; inverse spectral problems (carried
                       forward from Inst-02)
KNOWN ERRORS REQUIRING REVIEW: none flagged; §3.8 special-functions
                       concept entry intentionally deferred to Part 4 Ch. 8
                       scope if audit requires
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-04.md — per TOC
                       Inst-04 covers Part 3 Ch 3A (ODE/PDE/spectral
                       concepts) tail + Part 4 Ch. 4 beginning:
                       ODE theory — Picard existence/uniqueness, linear
                       ODE systems, regular/irregular singular points,
                       Frobenius method, asymptotic behavior of ODE
                       solutions, Sturm–Liouville theory at proof level,
                       Weyl limit-point/limit-circle, spectral theorem
                       for compact/self-adjoint operators; reconcile with
                       §3.6 statement-level treatment already delivered.
```
