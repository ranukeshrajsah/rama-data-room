---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-10.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 1.9
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "4,009 (wc -w, this installment; cumulative 58,288 per verified wc -w totals)"
completion_status: "IN PROGRESS — Installment 10 of ~30 (see continuity record)"
academic_level: Graduate / research monograph
prerequisite_knowledge: "Advanced calculus, complex analysis, linear algebra, ODE/PDE through Ch. 9, special functions"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.9
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      4,009 (wc -w, this installment; cumulative 58,288 per verified wc -w totals)
COMPLETION STATUS:      IN PROGRESS — Installment 10 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Advanced calculus, complex analysis, linear algebra, ODE/PDE through Ch. 9, special functions
PRIMARY SUBJECTS        Distribution theory, functional analysis (Sobolev/Hilbert/Banach/closed operators/spectral theorem), Lie groups/Lie algebras/representations
RELATED DOMAINS        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D09, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D36, PHYS-D42
MATHEMATICAL REQUIREMENTS: Functional analysis, operator theory, Lie theory, representation theory
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES        Schwartz 1950–51; Gel'fand–Shilov; Stone 1930s; Kato 1966; Varadarajan 1984; Hall 2015; Lie 1888–93; Sobolev 1936
SECONDARY SOURCES      Reed–Simon; Hörmander; Evans; John; Strauss; Dieudonné history; Gilmore; Sternberg; Arfken; Boas
KNOWN LIMITATIONS:      Installments 11–30 pending; Part 3 residual (§3.8) optional pending audit; Ch. 12–13 pending; Parts 5–15 pending
NEXT INSTALLMENT:       PHYS-D03-Inst-11.md (Part 4 Ch. 12 calculus of variations + Ch. 13 differential geometry — completes Part 4)
```

**Installment:** 10 · **Parts covered:** Part 4 Ch. 10 — distribution theory and functional analysis; Part 4 Ch. 11 — Lie groups, Lie algebras, and representations · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7; source classes per standards addendum S2.

**Editorial note on method.** Chapters 4–9 built the *computational* machinery of mathematical physics: ODE/PDE theory, Green's functions, transforms, special functions, asymptotics. Chapters 10–13 supply the *structural* frameworks that make the machinery rigorous and general. Chapter 10 answers the question the delta function forced on physics since Dirac's 1920s heuristic: what kind of mathematical object *is* δ? Schwartz's answer — distributions as continuous linear functionals on test functions [D03-B10] — legitimized the entire apparatus of sources, Green's functions, and field operators, and functional analysis supplies the Hilbert-space language of quantum mechanics and spectral theory. Chapter 11 supplies the other great unifying structure: symmetry as groups, with Lie's transformation groups (1876–93 [D03-B04]) and the Killing–Cartan classification making "symmetry" a computable property of equations. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (continued)

# Chapter 10 — Distribution Theory and Functional Analysis

## 10.1 Test functions and distributions

**The problem.** Physics uses objects that are not functions: the Dirac delta δ(x) "infinite at a point, zero elsewhere, integral 1"; its derivatives δ′(x); surface deltas on boundaries; principal-value prescriptions 1/x. For 150 years these were formal devices whose manipulation rules were justified *a posteriori* by correct answers. Schwartz's theory [D03-B10] makes them rigorous by changing the question: instead of asking "what function is δ?" ask "how does δ act on test functions?" — δ acts by evaluation: ⟨δ, φ⟩ = φ(0). Level A [D03-B10], [D03-B11].

**Test functions.** The space 𝒟(Ω) = C_c^∞(Ω) of smooth compactly supported functions on an open set Ω ⊂ ℝⁿ is the arena: its topology (uniform convergence of all derivatives on compact sets) is designed so that differentiation and integration by parts are continuous. A **distribution** T ∈ 𝒟′(Ω) is a continuous linear functional on 𝒟(Ω): ⟨T, φ⟩ linear in φ, continuous under the test-function topology. Every locally integrable function f defines a distribution via ⟨T_f, φ⟩ = ∫fφ dx — so distributions *extend* functions; the extension is faithful (T_f = 0 ⟺ f = 0 a.e.). Level A [D03-B10], [D03-B11].

**Tempered distributions.** For Fourier analysis one needs growth control: the Schwartz space 𝒮(ℝⁿ) of rapidly decreasing smooth functions (all derivatives decay faster than any power) has dual 𝒮′(ℝⁿ) = tempered distributions — the natural home of δ, polynomials, e^{x²}, and all objects with at-most-polynomial growth. The Fourier transform extends to 𝒮′ by duality: ⟨F[T], φ⟩ = ⟨T, Fφ⟩ (with the symmetric normalization absorbed), giving F[δ] = 1, F[1] = 2πδ, F[e^{ik₀x}] = 2πδ(k−k₀) — plane waves are delta functions in k-space, which is the distributional form of the eigenfunction statement of §7.1. Level A [D03-B10], [D03-B11], [D03-B15].

## 10.2 Operations on distributions

**Derivatives.** Distributions are infinitely differentiable *by definition*: ⟨T′, φ⟩ = −⟨T, φ′⟩ — differentiation becomes *easier*, not harder, which is why distribution solutions of PDEs exist where classical ones don't (Sobolev's 1936 insight [D03-B09] made rigorous by Schwartz). Iterating: ⟨T^{(n)}, φ⟩ = (−1)ⁿ⟨T, φ^{(n)}⟩. For T_f a function, this reproduces integration by parts — the definition is engineered so the classical formula survives. Level A [D03-B10].

**Delta and its derivatives.** ⟨δ, φ⟩ = φ(0); ⟨δ′, φ⟩ = −φ′(0); ⟨δ^{(n)}, φ⟩ = (−1)ⁿφ^{(n)}(0). The dipole δ′ is the derivative of a point source — the building block of double-layer potentials in potential theory (§6.1) and of contact interactions in quantum mechanics (→ D20). Level A [D03-B10], [D03-B11].

**Products and the no-product theorem.** Multiplication of distributions is *not* generally defined: δ·δ, δ·θ (Heaviside), δ′·δ are meaningless in 𝒟′ — there is no continuous bilinear product extending the function product (Schwartz's impossibility theorem, 1954). What saves physics: products are defined when *one factor is smooth* (T·ψ for ψ ∈ C^∞: ⟨Tψ, φ⟩ = ⟨T, ψφ⟩) — which covers multiplying fields by smooth potentials, cutoffs, and coefficients; and convolution *is* always defined for suitable pairs (T * φ for φ ∈ 𝒟 gives a smooth function; T*S for S ∈ 𝒮′, T ∈ 𝒮 with support conditions). The Green's-function machinery of Ch. 6 lives in this world: G is a distribution solving LP = δ, and its singularities are distribution singularities. Level A [D03-B10], [D03-B11], [D03-B15].

**Principal value and finite-part prescriptions.** The distribution p.v.(1/x) defined by ⟨p.v. 1/x, φ⟩ = lim_{ε→0} ∫_{|x|>ε} φ(x)/x dx exists and is the distributional derivative of ln|x|: d/dx ln|x| = p.v.(1/x). Differentiating once more does *not* produce p.v.(1/x²) — the naive integral diverges — but rather the **finite-part** (Hadamard partie finie) distribution fp(1/x²) defined by ⟨fp(1/x²), φ⟩ = ∫₀^∞ [φ(x) + φ(−x) − 2φ(0)]/x² dx, which subtracts the divergent pieces through second order. These prescriptions are how physics handles 1/r²-type singularities in field theory (→ D21) — the Hadamard finite-part and dimensional regularization are its descendants. Level A [D03-B10], [D03-B11].

**Convolution theorem for distributions.** For T ∈ 𝒮′, φ ∈ 𝒮: T*φ is smooth and slowly growing; F[T*φ] = F[T]·F[φ] — convolution with a test function is multiplication by an entire function in k-space, which is the rigorous form of "smoothing by convolution." The Green's operator of §6 is convolution with G when the problem is translation-invariant — the distribution language is what makes "Green's function = fundamental solution" precise. Level A [D03-B10], [D03-B11], [D03-B15].

## 10.3 Sobolev spaces: where weak solutions live

**Weak derivatives.** A function u ∈ L¹_loc has weak derivative ∂u/∂x_j = v if ∫u ∂φ/∂x_j dx = −∫v φ dx for all φ ∈ C_c^∞ — the distributional derivative that need not exist classically (e.g., |x| has weak derivative sign(x); corner functions have piecewise-continuous weak derivatives). The Sobolev space H^s(Ω) (s ≥ 0 integer first) consists of u ∈ L² with all weak derivatives through order s in L², norm ‖u‖_{H^s}² = Σ_{|α|≤s}∫|D^αu|²dx; H^s for real s via Fourier transform (H^s = {u : (1+|k|²)^{s/2}û ∈ L²} — the transform definition makes the whole scale manifest). Level A [D03-B09], [D03-B27], [D03-B29].

**Why Sobolev spaces are the right arena.** Three structural facts make them indispensable (all Level A [D03-B27], [D03-B29]): (i) **H^s is a Hilbert space** — complete inner-product space, so orthogonal-projection and Riesz-representation machinery applies; (ii) **embedding theorems** — in n dimensions, H^s ↪ C^k when s > n/2 + k (Sobolev functions are classically differentiable when s is large enough — weak solutions become classical above a regularity threshold); H^1 ↪ L^{2n/(n−2)} (the Sobolev inequality that controls nonlinear terms in energy methods, §5B); (iii) **trace theorems** — boundary values of H^s functions exist in H^{s−1/2}(∂Ω) for s > 1/2, which is what makes "boundary conditions for weak solutions" meaningful — Dirichlet data lives on the boundary trace, Neumann data on the conormal derivative. The energy method of §5B.8 is precisely an H¹-estimate; Lax–Milgram produces H¹ weak solutions; Leray–Hops weak solutions live in L^∞(H¹-divergence-free) ∩ L²(H¹) — the spaces were invented for the equations, not the reverse. Level A [D03-B09], [D03-B27], [D03-B46], [D03-B47].

**Worked example 10.1 — a function with a weak but not classical derivative.** u(x) = |x| on ℝ. Classically u′(0) does not exist. Weakly: ⟨u′, φ⟩ = −∫|x|φ′dx = −∫₀^∞ xφ′dx − ∫_{−∞}⁰(−x)φ′dx = [integration by parts] = ∫₀^∞ φ dx − ∫_{−∞}⁰ φ dx = ∫ sign(x) φ(x) dx. So u′ = sign(x) ∈ L²_loc — u ∈ H¹_loc but u ∉ C¹. *Check:* sign(x) is bounded, so u′ ∈ L² on compact sets ✓; u ∈ H¹(−1,1) since ∫(u′)² = ∫1 dx = 2 < ∞ ✓. The weak derivative exists precisely where the function is "not too singular" — corners are fine, jumps are not (a jump's weak derivative is a delta: H(x)′ = δ(x) — the step function's derivative *is* the delta, which is why δ is a distribution, not a function). Level A [D03-B10], [D03-B27].

## 10.4 Hilbert and Banach space essentials for physics

**The two categories.** A **Banach space** is a complete normed vector space (‖·‖ with ‖x+y‖ ≤ ‖x‖+‖y‖, completeness: Cauchy sequences converge). A **Hilbert space** adds an inner product inducing the norm — the geometry of quantum mechanics: states are vectors (or rays), observables are self-adjoint operators, probabilities are |⟨ψ|φ⟩|². L²(Ω), H^s, ℓ², and the sequence spaces of Fourier coefficients are the Hilbert spaces of physics; C([a,b]) with sup norm, L^p for p ≠ 2, and C^k are Banach spaces without inner product. Level A [D03-B30], [D03-B31], [D03-B27].

**Operators.** A linear operator T: D(T) ⊂ H → H is **bounded** if ‖Tu‖ ≤ M‖u‖ (continuous, everywhere-defined after closure); **unbounded** operators — differentiation d/dx on L², the Hamiltonian, momentum −iℏd/dx — are the physically important ones and require a **domain** D(T) specification: "self-adjoint" is a property of (operator, domain) pairs, not of the formal expression. The **adjoint** T* is defined by ⟨Tu,v⟩ = ⟨u,T*v⟩ on maximal domains; T is **self-adjoint** (T = T*, including domains) iff its spectrum is real and its eigenfunctions complete — the precise condition for quantum observables to have real eigenvalues and for the spectral theorem (§10.5) to apply. The harmonic oscillator Hamiltonian H = −(ℏ²/2m)d²/dx² + ½mω²x² on domain {ψ ∈ H² : x²ψ ∈ L²} is self-adjoint with spectrum {ℏω(n+½)} — Chapter 8's eigenvalues are the spectral theorem's output. Level A [D03-B30], [D03-B31], [D03-B32].

**Compact operators and discrete spectrum.** An operator K is **compact** if it maps bounded sets to precompact sets — equivalently (for Hilbert spaces) it is a norm limit of finite-rank operators. The spectral theorem for compact self-adjoint operators: eigenvalues λ_n → 0 with finite multiplicities, eigenvectors forming an orthonormal basis of (ker K)⊥ — *discrete spectrum accumulating only at 0*. This is why bound-state problems (compact resolvents on bounded domains) have discrete spectra λ_n → ∞ while scattering problems (whole space) have continuous spectrum — the spectral dichotomy of §4.7 made operator-theoretic. Level A [D03-B30], [D03-B31], [D03-B13].

## 10.5 The spectral theorem and sesquilinear forms

**Spectral theorem (statement level).** For a self-adjoint operator A on a Hilbert space H, there is a projection-valued measure E(λ) such that A = ∫λ dE(λ) — every self-adjoint operator is unitarily equivalent to multiplication by a real function on an L² space (the spectral representation). Consequences used throughout physics: the functional calculus f(A) is well-defined for reasonable f (e^{−itA/ℏ} is the quantum time-evolution unitary; A^{−1} is the resolvent whose kernel is the Green's function of §6); spectrum σ(A) ⊂ ℝ decomposes into point spectrum (eigenvalues), continuous spectrum, and residual spectrum (empty for self-adjoint); the resolvent (A−z)^{−1} is analytic off σ(A) with poles at eigenvalues — *poles of Green's functions are eigenvalues* is the spectral theorem's physical face. Level A [D03-B30], [D03-B31], [D03-B32], [D03-B13].

**Sesquilinear forms and the Lax–Milgram connection.** For elliptic PDEs one avoids specifying operator domains by working with the associated **sesquilinear form** a(u,v) = ∫(∇u·∇v̄ + cuv̄)dx — a closed, coercive form on H¹ defines a self-adjoint operator via the representation theorem (Kato's first representation theorem; Lax–Milgram gives existence for the inhomogeneous problem). This is the rigorous pipeline behind §5B's weak-solution theory: PDE → variational form → Lax–Milgram → weak solution → regularity theory upgrades it to classical when data permit. The form language is also the natural setting for singular perturbations and homogenization (§9.7–9.9). Level A [D03-B27], [D03-B32], [D03-B47].

**Worked example 10.2 — the resolvent as Green's function.** For A = −d²/dx² on [0,π] with Dirichlet BCs, eigenvalues n², eigenfunctions sin(nx). The resolvent (A−z)^{−1}f(x) = Σ_n ⟨sin nx, f⟩ sin(nx)/(n²−z) — its integral kernel is G_z(x,y) = Σ sin(nx)sin(ny)/(n²−z), which solves (−∂²−z)G = δ(x−y) with Dirichlet BCs — *the eigenfunction-expansion Green's function of §6.5 is exactly the resolvent kernel*. Poles at z = n² = eigenvalues ✓; residues give spectral projectors |sin nx⟩⟨sin nx|. The abstract spectral theorem and the concrete Green's-function construction are the same object viewed two ways — the unity of Chapters 6 and 10. Level A [D03-B13], [D03-B30], [D03-B31].

## 10.6 Synthesis: why functional analysis is the native language

Every framework of Part 4 now has its rigorous home: ODE solutions live in C^k or H^k; weak PDE solutions in Sobolev spaces; spectra in spectral theory; sources and idealizations in distributions; symmetry in group representations (Ch. 11). The physicist's rule of thumb: *linear problems live in Hilbert space; the equation is an operator; solutions are vectors; boundary conditions choose the domain; the spectrum is the physics.* Nonlinear problems (Navier–Stokes, Yang–Mills) strain this language — which is precisely why their well-posedness questions (§5B, §12) are the Millennium-level open problems. Level A.

---

# Chapter 11 — Lie Groups, Lie Algebras, and Representations

## 11.1 Smooth manifolds and Lie groups

**Manifolds.** A **smooth manifold** M of dimension n is a Hausdorff, second-countable space covered by charts (U_α, φ_α) with φ_α: U_α → ℝⁿ homeomorphisms whose transition maps φ_β ∘ φ_α^{−1} are C^∞ on overlaps — the formal version of "locally looks like ℝⁿ, globally may not." Tangent spaces T_pM are defined via derivations of germs of functions (the algebraic definition that makes them coordinate-free); tangent bundle TM; cotangent T*M with differential 1-forms; the exterior derivative d and de Rham cohomology H^k_dR(M) — the topology measurable by calculus (Poincaré lemma: closed forms locally exact; global obstructions = cohomology classes). Level A [D03-B38], [D03-B39], [D03-B35], [D03-B36].

**Lie groups.** A **Lie group** G is a group that is also a smooth manifold, with smooth multiplication and inversion — the fusion of algebra and geometry. The matrix groups are the working examples: GL(n,ℝ) invertible n×n matrices, O(n) orthogonal (O(n)ᵀO = I), SO(n) special orthogonal (det = 1), U(n)/SU(n) unitary/special unitary, Sp(n) symplectic, SL(n) special linear, and the Lorentz group O(1,3) of Minkowski isometries (→ D16/D17). Each has dimension n², n(n−1)/2, n², n²−1, n(2n+1), n²−1, 10 respectively — dimensions that recur as numbers of generators/fields throughout physics (10 = gravitational degrees → D17; 8 = gluons → D21). Level A [D03-B33], [D03-B34], [D03-B49], [D03-B50].

**Lie algebra.** The tangent space T_eG at the identity is the **Lie algebra** 𝔤 — a vector space with bracket [X,Y] = XY − YX (matrix commutator) satisfying antisymmetry and Jacobi identity. The **exponential map** exp: 𝔤 → G, exp(X) = Σ Xⁿ/n!, sends Lie algebra elements to one-parameter subgroups: exp(tX) is a 1-parameter subgroup with generator X; every element near e is exp(X) for small X (local surjectivity); the Baker–Campbell–Hausdorff formula exp(X)exp(Y) = exp(X+Y+½[X,Y]+…) expresses the group law infinitesimally. The **adjoint representation** Ad_g: 𝔤 → 𝔤, Ad_g X = gXg^{−1}, is the group's action on its own algebra — for matrix groups it is conjugation, and its kernel/invariants give Casimir operators. Level A [D03-B33], [D03-B34], [D03-B49].

## 11.2 Representations and the classification

**Representations.** A **representation** of G is a homomorphism ρ: G → GL(V) — the group acting as linear operators on a vector space V; a representation of 𝔤 is a Lie-algebra homomorphism ρ: 𝔤 → 𝔤𝔩(V) preserving brackets. Differentiating a group representation gives a Lie-algebra representation (the generators X_i satisfy [ρ(X_i), ρ(X_j)] = ρ([X_i,X_j])); integrating a Lie-algebra rep gives the group rep for simply connected G. Physics lives in representations: angular momentum is a rep of SO(3)/SU(2); particle multiplets are reps of SU(3) (→ D19); gauge fields are connections valued in Lie algebras (→ D21/D17). Level A [D03-B33], [D03-B34], [D03-B49], [D03-B50].

**Compact groups and Peter–Weyl.** For **compact** Lie groups (all the matrix groups above except Lorentz/GL), representation theory is completely tame: finite-dimensional unitary irreps exist, every unitary rep decomposes into irreps, and the **Peter–Weyl theorem** states that matrix elements of irreps form an orthonormal basis of L²(G) — harmonic analysis on the group, the nonabelian generalization of Fourier series (§7.1). For SU(2): irreps labeled by spin j = 0, ½, 1, 3/2,… with dimension 2j+1 — *the angular-momentum algebra of quantum mechanics is literally the representation theory of SU(2)* (→ D20). Level A [D03-B33], [D03-B34].

**Classification of simple Lie algebras.** A Lie algebra is **simple** if it has no nontrivial ideals; the Killing–Cartan classification (Killing 1888–90, Cartan 1894; Weyl's modern treatment) says every complex simple Lie algebra is one of A_n (sl(n+1)), B_n (so(2n+1)), C_n (sp(n)), D_n (so(2n)), or the five exceptional types G₂, F₄, E₆, E₇, E₈ — the "periodic table" of symmetry. The classification proceeds via the Killing form B(X,Y) = tr(ad_X ad_Y) and root systems — the geometry of reflections in hyperplanes that encode the algebra's structure. Level A [D03-B04], [D03-B33], [D03-B34], [D03-B50].

**Invariants and Casimir operators.** The center of the enveloping algebra contains **Casimir operators** — polynomial invariants of the adjoint action; for SU(2) the quadratic Casimir C₂ = J² has eigenvalue j(j+1)ℏ² on spin-j — *the j(j+1) of angular momentum is a Casimir eigenvalue*. Casimirs label irreps and give the physically measurable quantities (mass formulas in particle physics, Laplacian eigenvalues on group manifolds). Noether-type connections (Ch. 12) link continuous symmetries to conserved quantities; the group-theoretic machinery developed here is what makes "symmetry → selection rules/conservation laws" computable. Level A [D03-B33], [D03-B34], [D03-B49].

## 11.3 Symmetry of differential equations: infinitesimal generators

**Lie's program.** Lie's 1888–93 *Theorie der Transformationsgruppen* [D03-B04] asked: which transformations leave a differential equation invariant? The answer is found at the infinitesimal level: a vector field X = ξ(x)∂_x + η(x,u)∂_u whose **prolongation** annihilates the equation generates a one-parameter symmetry group; solving the determining equations for (ξ,η) gives all point symmetries, and each yields a conservation law or reduction (Ovsiannikov's systematic program [D03-B26]; Olver's modern synthesis [D03-B25]). The heat equation u_t = u_xx has the 6-dimensional symmetry algebra sl(2,ℝ)⋉(translations/dilations — the projective group; the Schrödinger equation has the Schrödinger group; the KdV equation's symmetry group underlies its integrability (Ch. 19). Level A [D03-B04], [D03-B25], [D03-B26].

**Worked example 11.1 — rotational invariance selects angular momentum eigenstates.** The free-particle Hamiltonian H = −(ℏ²/2m)∇² on ℝ³ commutes with rotations: [H, L_i] = 0 for L = r×p — the three components of angular momentum generate the SO(3) symmetry. Since [L_i, L_j] = iℏε_{ijk}L_k, the states organize into SO(3) irreps — angular momentum j with 2j+1 states, eigenvalue j(j+1)ℏ² of L² (the Casimir). Separation in spherical coordinates (§8.4) is exactly the decomposition of L²(ℝ³) = ⊕_l (radial) ⊗ (spherical harmonics of degree l) — Peter–Weyl on SO(3) made concrete. *Unit check:* L² eigenvalue j(j+1)ℏ² has units (J·s)² = kg²m⁴/s² ✓ (angular momentum squared). The group theory of §11.2 is not abstraction layered on physics — it *is* the explanation of why spectra come in degenerate multiplets and why selection rules exist. Level A [D03-B33], [D03-B34], [D03-B30].

**Synthesis of Chapter 11.** The two structural pillars of mathematical physics now stand completed: analysis (Ch. 10 — distributions, Sobolev spaces, spectral theory) supplies the *arena* in which equations live; symmetry (Ch. 11 — Lie groups, algebras, representations) supplies the *organizing principle* that decomposes solutions into irreps and generates conservation laws. Chapters 12–13 add the remaining frameworks — variational principles and differential geometry — completing the toolkit of Part 4 before the equation archive of Part 5. Level A.

---

## SESSION CONTINUITY RECORD (Installment 10)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          4 (Mathematical Foundations — Ch. 4–11; Ch. 12–13 remain)
CURRENT CHAPTER:       Ch. 10 complete; Ch. 11 complete
COMPLETED SECTIONS:    Ch.10 §10.1 test functions 𝒟(Ω)=C_c^∞,
                       distributions as continuous linear
                       functionals, tempered distributions 𝒮′,
                       F[δ]=1 F[1]=2πδ plane waves = delta in
                       k-space; §10.2 distribution derivatives
                       ⟨T′,φ⟩=−⟨T,φ′⟩, δ^{(n)} formulas,
                       no-product theorem (Schwartz 1954),
                       products with smooth factors, convolution
                       T*φ smooth + F[T*φ]=F[T]F[φ], principal
                       value p.v.(1/x), finite-part fp(1/x²)
                       (Hadamard/dim-reg descendants →D21);
                       §10.3 weak derivatives, Sobolev H^s
                       (integer + Fourier-defined real s),
                       embedding H^s↪C^k for s>n/2+k,
                       Sobolev inequality H¹↪L^{2n/(n−2)},
                       trace theorem H^s→H^{s−1/2}(∂Ω),
                       Worked 10.1 |x| weak derivative sign(x),
                       H(x)′=δ; §10.4 Banach vs Hilbert, bounded
                       vs unbounded operators, domains,
                       self-adjointness (operator+domain pairs),
                       adjoints, harmonic oscillator self-adjoint
                       on H²∩{x²ψ∈L²}, compact operators →
                       discrete spectrum accumulating at 0;
                       §10.5 spectral theorem statement —
                       projection-valued measure, functional
                       calculus, resolvent poles=eigenvalues,
                       sesquilinear forms/Kato first rep
                       theorem/Lax–Milgram pipeline, Worked
                       10.2 resolvent kernel = eigenfunction
                       Green's function G_z=Σ sin nx sin ny/
                       (n²−z); §10.6 synthesis "linear problems
                       live in Hilbert space". Ch.11 §11.1
                       manifolds (charts/atlases, tangent via
                       derivations, de Rham cohomology), Lie
                       groups (GL/O/SO/U/SU/Sp/SL/Lorentz with
                       dimensions), Lie algebra T_eG, exp map,
                       BCH formula, adjoint rep Ad_g; §11.2
                       representations (group→𝔤𝔩(V)), Peter–Weyl
                       theorem L²(G) basis, SU(2) spin-j
                       irreps dim 2j+1, Killing–Cartan
                       classification A/B/C/D+G₂F₄E₆₇₈, Killing
                       form, Casimir C₂=j(j+1)ℏ²; §11.3 Lie
                       symmetry program — infinitesimal
                       generators/prolongation, determining eqs,
                       Ovsiannikov/Olver, sl(2,ℝ) heat eq,
                       Schrödinger group, KdV→integrability
                       pointer, Worked 11.1 [H,L_i]=0 →
                       angular momentum irreps/Casimir.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Ch.12 calculus of variations (functionals,
                       EL derivation, natural BCs, second
                       variation/sufficiency, isoperimetric +
                       Lagrange multipliers, Tonelli direct
                       methods statement, Noether general form,
                       Hamilton's principle as mathematics);
                       Ch.13 differential geometry (manifolds
                       recap→tangent/cotangent bundles, vector
                       fields, Lie brackets, differential forms,
                       exterior derivative, integration of forms,
                       Stokes' theorem, Riemannian metrics,
                       Levi-Civita connection, curvature tensor
                       definitions, principal bundles/connections
                       intro, de Rham cohomology statement).
                       Part 4 completes after Ch.13 → Part 5
                       Ch.14 equation archive begins.
REMAINING SECTIONS (Part 3 residual): §3.8 special-functions concept
                       entry still optional pending audit
APPROXIMATE WORD COUNT: 4,009 (wc -w); cumulative
                       58,288 of 80,000 target
SOURCES CONSULTED:     Schwartz 1950–51 [B10]; Gel'fand–Shilov [B11];
                       Sobolev 1936 [B09]; Stone [B31]; Kato 1966
                       [B32]; Reed–Simon [B30]; Hörmander [B15];
                       Evans [B27]; John [B28]; Strauss [B29];
                       Titchmarsh [B13]; Varadarajan [B33]; Hall
                       [B34]; Gilmore [B49]; Sternberg [B50];
                       Lie 1888–93 [B04]; Olver Lie [B25];
                       Ovsiannikov [B26]; de Rham [B38];
                       Kobayashi–Nomizu [B39]; Frankel [B35];
                       Nakahara [B36]; Choquet-Bruhat [B37];
                       Dieudonné [B57]; Ladyzhenskaya [B46];
                       Temam [B47]
EQUATIONS DOCUMENTED:  ⟨T′,φ⟩=−⟨T,φ′⟩; ⟨δ^{(n)},φ⟩=(−1)ⁿφ^{(n)}(0);
                       F[δ]=1, F[1]=2πδ, F[e^{ik₀x}]=2πδ(k−k₀);
                       F[T*φ]=F[T]F[φ]; ⟨p.v.1/x,φ⟩=lim∫_{|x|>ε}
                       φ/x; H^s norm Σ|D^αu|² + Fourier form
                       (1+|k|²)^{s/2}û∈L²; embedding s>n/2+k;
                       trace H^s→H^{s−1/2}(∂Ω); resolvent
                       G_z=Σ sin nx sin ny/(n²−z); spectral
                       theorem A=∫λdE(λ); Casimir C₂=j(j+1)ℏ²;
                       [L_i,L_j]=iℏε_{ijk}L_k; [H,L_i]=0;
                       exp(X)=ΣXⁿ/n!; Ad_gX=gXg^{−1}; BCH
                       expX expY=exp(X+Y+½[X,Y]+…).
IMPORTANT CONCEPTS ESTABLISHED: distributions = continuous
                       linear functionals on test functions;
                       differentiation made easier not harder;
                       no-product theorem; tempered distributions
                       as Fourier-natural class; weak derivatives
                       + Sobolev scale H^s; embedding/trace
                       theorems; Hilbert vs Banach; unbounded
                       operators need domains; self-adjoint =
                       real spectrum + complete eigenfunctions;
                       compact operators → discrete spectrum;
                       spectral theorem/projection-valued measure/
                       functional calculus; resolvent=Green's
                       function unity; sesquilinear forms →
                       Lax–Milgram pipeline; manifolds/Lie
                       groups/Lie algebras/exp map/adjoint;
                       representations/Peter–Weyl/SU(2) spin;
                       Killing–Cartan classification; Casimirs;
                       infinitesimal generators of DE symmetry.
UNRESOLVED RESEARCH QUESTIONS: (carried) Navier–Stokes 3D
                       regularity; Calderón stability; inverse
                       spectral problems; low-regularity
                       well-posedness; quantum unique
                       ergodicity; resurgence bibliography gap.
KNOWN ERRORS REQUIRING REVIEW: none in Inst-09/10; Inst-08
                       artifacts corrected pre-finalization
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-11.md —
                       Part 4 Ch. 12 (calculus of variations:
                       functionals J[u]=∫F(x,u,u′)dx, first
                       variation → Euler–Lagrange
                       d/dx F_{u′}−F_u=0 derivation, natural BCs,
                       second variation + Legendre/Weierstrass
                       sufficiency, isoperimetric problems +
                       Lagrange multipliers, direct methods/
                       Tonelli theorem statement, Noether's
                       theorem general form, Hamilton's principle)
                       + Ch. 13 (differential geometry:
                       manifolds/bundles, vector fields + Lie
                       brackets, differential forms + exterior
                       derivative, Stokes' theorem, Riemannian
                       metric + Levi-Civita, curvature tensor
                       definitions only, principal bundles +
                       connections intro →D17/D21, de Rham
                       cohomology statement). Completes Part 4.
                       Worked examples: brachistochrone or
                       catenary EL derivation; geodesic equation
                       on sphere worked; Figure descriptions.
                       Then Part 5 Ch.14 equation archive in
                       Inst-12.
```