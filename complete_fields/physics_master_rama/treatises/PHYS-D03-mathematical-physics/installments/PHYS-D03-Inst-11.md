---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-11.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 2.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "3,333 (wc -w, this installment; cumulative 61,621 per verified wc -w totals)"
completion_status: "IN PROGRESS — Installment 11 of ~30 (see continuity record); PART 4 COMPLETE"
academic_level: Graduate / research monograph
prerequisite_knowledge: "Advanced calculus, functional analysis (Ch. 10), Lie theory (Ch. 11), ODE/PDE through Ch. 9"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      3,333 (wc -w, this installment; cumulative 61,621 per verified wc -w totals)
COMPLETION STATUS:      IN PROGRESS — Installment 11 of ~30 (see continuity record); PART 4 COMPLETE
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Advanced calculus, functional analysis (Ch. 10), Lie theory (Ch. 11), ODE/PDE through Ch. 9
PRIMARY SUBJECTS        Calculus of variations (Euler–Lagrange, Noether, direct methods), differential geometry (manifolds, forms, connections, curvature)
RELATED DOMAINS        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D09, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D36, PHYS-D42
MATHEMATICAL REQUIREMENTS: Variational calculus, differential geometry, tensor calculus, exterior algebra
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES        Euler; Lagrange; Riemann 1854; de Rham 1955; Kobayashi–Nomizu; Gelfand–Fomin 1963; Nakahara; Frankel; Lie 1888–93
SECONDARY SOURCES      Arfken; Boas; Riley; Morse–Feshbach; Courant–Hilbert; Evans; Choquet-Bruhat; Varadarajan; Sternberg; Struik history
KNOWN LIMITATIONS:      Installments 12–30 pending; Part 3 residual (§3.8) optional pending audit; Parts 5–15 pending; geometry chapter at foundations level (physics of curvature → D16/D17/D21)
NEXT INSTALLMENT:       PHYS-D03-Inst-12.md (Part 5 Ch. 14 — equation archive: classification, ODE canon, elliptic/parabolic/hyperbolic equations, geometric equations, catalog tables)
```

**Installment:** 11 · **Parts covered:** Part 4 Ch. 12 — calculus of variations; Part 4 Ch. 13 — differential geometry for physics (PART 4 COMPLETE) · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7; source classes per standards addendum S2.

**Editorial note on method.** Part 4 has now assembled the complete mathematical machinery of the discipline: Ch. 4–5 the equations themselves (ODE/PDE theory, well-posedness), Ch. 6–7 solution technologies (Green's functions, transforms), Ch. 8–9 the special functions and asymptotics that make solutions computable, Ch. 10–11 the functional-analytic and symmetry frameworks that organize everything, and now Ch. 12–13 the variational and geometric frameworks — the two languages in which the deepest physical laws are actually written (least action, fields on curved manifolds). Chapter 12 shows why "physics is variational" is a theorem-level statement (Noether, direct methods); Chapter 13 shows why "physics is geometric" is likewise — the covariant derivative, the curvature tensor, and the bundle/connection language that general relativity and gauge theory speak natively (physics content deferred to D16/D17/D21). Part 5 then turns this machinery loose on the *equations themselves*. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (final)

# Chapter 12 — Calculus of Variations

## 12.1 Functionals and the first variation

**The object.** A **functional** J[u] assigns a number to a function (or tuple of functions) — e.g., J[u] = ∫_a^b F(x, u, u′) dx for the simplest case, or ∫∫ F(x, u, ∇u) dxdy in field theory. The calculus of variations asks for **extremals**: functions u making J stationary under admissible variations u → u + εη with η vanishing at fixed endpoints (or satisfying whatever boundary conditions are natural). The first variation δJ = d/dε J[u+εη]|₀ = 0 for all admissible η is the stationarity condition. Level A [D03-B40], [D03-B22], [D03-B19].

**Derivation of Euler–Lagrange.** For J = ∫_a^b F(x,u,u′)dx with fixed endpoints u(a), u(b):

δJ = ∫[F_u η + F_{u′} η′]dx = ∫[F_u − d/dx(F_{u′})]η dx + [F_{u′}η]_a^b.

For interior η (vanishing at endpoints) the boundary term drops, and the fundamental lemma of the calculus of variations (if ∫g η dx = 0 for all η then g = 0) gives the **Euler–Lagrange equation**

d/dx (∂F/∂u′) − ∂F/∂u = 0.

The boundary term, however, survives when endpoints are free — yielding the **natural boundary conditions** F_{u′} = 0 at free endpoints (transversality). For several dependent variables the equation holds componentwise; for higher derivatives F(x,u,u′,u″) the EL equation is ∂F/∂u − d/dx F_{u′} + d²/dx² F_{u″} = 0; for fields u(x,t) it becomes the partial-differential EL equation δF/δu = 0 — the same object that produces the wave, heat, and Schrödinger equations from their Lagrangian densities. Level A [D03-B40], [D03-B22], [D03-B06].

**Worked example 12.1 — the brachistochrone (or the geodesic on a surface).** The classical problem: find the curve between (0,0) and (a,b) minimizing travel time T = ∫ ds/v for a bead sliding without friction from rest — v = √(2gy), so T[y] = ∫₀^a √(1+y′²)/√(2gy) dx. Here F(y,y′) = √(1+y′²)/√(2gy) has no explicit x-dependence, so the **Beltrami identity** F − y′F_{y′} = const applies: F − y′·y′/√(1+y′²)/√(2gy) = C → 1/√(2gy(1+y′²)) = C → y(1+y′²) = const → the cycloid. *Unit check:* ds/dx = √(1+y′²) is dimensionless and v = √(2gy) has units √(m·m/s²) = m/s, so F = (ds/dx)/v has units s/m — time per unit horizontal length ✓; the EL equation is homogeneous in F so its form is dimensionally consistent for any F. The brachistochrone — solved by Johann Bernoulli in 1696 as a challenge problem — is the archetype: a variational problem whose answer is a transcendental curve, and whose solution method (the EL equation or a conservation law from symmetry) is the template for every extremal problem in physics. Level A [D03-B40], [D03-B22].

## 12.2 Second variation, sufficiency, and isoperimetric problems

**Second variation.** A necessary condition for a minimum is δ²J ≥ 0 for all admissible η — for J = ∫F dx this gives the quadratic form ∫(F_{uu}η² + 2F_{uu′}ηη′ + F_{u′u′}η′²)dx ≥ 0, whose positivity is analyzed via the **Jacobi equation** (the EL equation of the second variation): if a conjugate point exists in (a,b) the extremal is not a minimum. Sufficiency theorems (Weierstrass excess-function condition, Legendre condition F_{u′u′} > 0) complete the classical theory — Level A [D03-B40], [D03-B22]. The moral for physics: most variational principles in physics (action, energy) are *not* minimum principles but stationary principles — the second variation is indefinite, which is why the correct statement is "extremal," not "minimum." Level A.

**Isoperimetric problems and Lagrange multipliers.** Extremize J[u] subject to constraint K[u] = c: the augmented functional J + λ(K − c) yields the EL equation with λ determined by the constraint — the infinite-dimensional version of Lagrange multipliers. The classical example: maximize enclosed area A[y] = ∫y dx with fixed perimeter L[y] = ∫√(1+y′²)dx gives the circle (isoperimetric theorem); the same machinery gives the shapes of soap films (Plateau's problem → minimal surfaces), the profiles of rotating liquid drops, and constrained optimization throughout physics. Level A [D03-B40], [D03-B22].

## 12.3 Direct methods and Noether's theorem

**Direct methods.** The indirect method (write EL equation, solve it) fails when the EL equation is intractable — most problems of interest. The **direct method** attacks J itself: show J is bounded below and coercive on a suitable function space (Sobolev space of Ch. 10), extract a minimizing sequence, prove weak convergence via compactness (Rellich–Kondrachov), and pass to the limit using weak lower semicontinuity of convex integrands — the **Tonelli/direct-method theorem** (statement level: under growth/coercivity hypotheses on F, a minimizer exists in W^{1,p}). This is the rigorous foundation of the calculus of variations as used in modern PDE — the calculus of variations *produces* weak solutions without solving EL equations classically. Level A [D03-B40], [D03-B27], [D03-B29].

**Noether's theorem — general form.** If the functional/action is invariant under a Lie group of transformations (Ch. 11), then to each one-parameter symmetry there corresponds a conserved current. Precisely: for a Lagrangian L(q, q̇, t) invariant under t → t + ετ + …, q → q + εξ, the conserved Noether charge is

Q = Σ (∂L/∂q̇_i)ξ_i − (∂L/∂q̇·q̇ − L)τ   (field version: j^μ with ∂_μ j^μ = 0),

— energy from time-translation invariance, momentum from space-translation, angular momentum from rotation, and (in field theory) the stress-energy tensor from Poincaré invariance → D02/D17/D21. The deep content: conservation laws are the *infinitesimal shadow* of symmetry groups — the variational and group frameworks of Part 4 fuse here. Level A [D03-B40], [D03-B25], [D03-B50].

**Worked example 12.2 — Noether charge for a central force (statement-level mechanics → D02).** L = ½mṙ² − V(r) with V depending only on r = |r|. Rotational invariance: under r → r + ε(n×r) (infinitesimal rotation about axis n), ξ = n×r, τ = 0. Noether charge Q = p·ξ = mṙ·(n×r) = n·(r×p) = n·L — the conserved quantity is the angular momentum component along n. *Check:* dL/dt = r×F = r×(−∇V) = −r×(V′(r)r̂) = 0 since r×r̂ = 0 ✓ — the torque vanishes because the force is central. The group-theoretic statement (SO(3) invariance → conserved L) and the direct computation agree — this is the template for every symmetry→conservation-law derivation in the corpus → D02. Level A.

**Hamilton's principle.** The action S = ∫L dt is stationary (δS = 0) for the physical path — *the* variational formulation of mechanics, extended to fields as S = ∫ℒ d⁴x whose stationary points are the field equations (Euler–Lagrange equations in field form). The mathematical status: Hamilton's principle is a *stationary* principle, not a minimum — and its real content is the EL equations it generates, which for fields reproduce every equation of Part 5 (the Lagrangian density of the electromagnetic field yields Maxwell's equations; of the Dirac field, the Dirac equation → D11/D21). Level A [D03-B40], [D03-B22].

---

# Chapter 13 — Differential Geometry for Physics

## 13.1 Manifolds, bundles, and tensors

**Recap and extension.** Chapter 11 introduced manifolds via charts; this chapter develops the calculus on them. A **vector field** X on M is a smooth assignment X_p ∈ T_pM; in coordinates X = X^i∂_i. The **Lie bracket** [X,Y] = XY − YX (as derivations on functions) measures the failure of flows to commute — the infinitesimal version of the group commutator of Ch. 11, and the operation that makes vector fields a Lie algebra (the same algebraic structure, now on the manifold). Level A [D03-B38], [D03-B39], [D03-B35].

**Tensors and forms.** A (p,q)-tensor field assigns to each point a multilinear map on covectors and vectors; in coordinates T = T^{i₁…i_p}_{j₁…j_q} ∂_{i₁}⊗⋯⊗dx^{j_q}. **Differential forms** are the antisymmetric tensors: a p-form ω = (1/p!)ω_{i₁…i_p}dx^{i₁}∧⋯∧dx^{i_p}, with wedge product ∧ and the **exterior derivative** d (d² = 0 — the de Rham complex). The exterior derivative unifies gradient/curl/divergence: df = ∇f·dx (gradient), d of a 1-form = curl (in 3D), d of a 2-form = divergence — *vector calculus is the de Rham complex of ℝ³*, and its generalization to n dimensions and manifolds is the coordinate-free language of physics. Integration of forms over oriented manifolds with boundary is defined intrinsically, and **Stokes' theorem** ∫_M dω = ∫_{∂M} ω generalizes the fundamental theorem of calculus — with Green's identities of §6.1 as its Euclidean special case. Level A [D03-B38], [D03-B39], [D03-B35], [D03-B36].

**Worked example 13.1 — Stokes' theorem contains Green's first identity.** On a planar domain Ω ⊂ ℝ² with boundary ∂Ω, take the 1-form ω = P dx + Q dy built from a vector field **F** = (P,Q) via ω = **F**·d**r**. Then dω = (∂Q/∂x − ∂P/∂y) dx∧dy, and Stokes gives ∮_∂Ω (Pdx + Qdy) = ∫∫_Ω (∂Q/∂x − ∂P/∂y) dxdy — the classical Stokes/curl theorem. Taking instead ω = f dg for functions f,g: d(f dg) = df∧dg = (∂_x f ∂_y g − ∂_y f ∂_x g)dx∧dy, and the boundary term ∫_∂Ω f ∂_s g ds gives Green's first identity ∫∫(f∇²g + ∇f·∇g) = ∮f ∂_n g — *the Green's identities used throughout Ch. 6 are instances of Stokes' theorem for differential forms*. The geometry chapter is not a detour: it is the coordinate-free explanation of why the PDE identities of Ch. 5–6 have the form they do. Level A [D03-B38], [D03-B39].

## 13.2 Riemannian geometry: metric, connection, curvature

**Metric and Levi-Civita.** A **Riemannian metric** g is a smoothly varying inner product on tangent spaces — g = g_{ij}dx^i dx^j, defining lengths, angles, volumes (the volume form √det g dx¹∧⋯∧dxⁿ), and the Laplace–Beltrami operator Δ_g = (1/√g)∂_i(√g g^{ij}∂_j) that generalizes ∇² to curved space. The **Levi-Civita connection** ∇ is the unique torsion-free, metric-compatible affine connection — its Christoffel symbols Γ^k_{ij} = ½g^{kl}(∂_i g_{jl} + ∂_j g_{il} − ∂_l g_{ij}) in coordinates, and covariant differentiation ∇_X Y replaces partial differentiation so that the derivative of a vector is again a vector (tensorial) — *the correction terms that make "derivative" meaningful on curved manifolds*. Level A [D03-B38], [D03-B39], [D03-B35], [D03-B36].

**Curvature.** The **Riemann curvature tensor** R(X,Y)Z = ∇_X∇_Y Z − ∇_Y∇_X Z − ∇_[X,Y]Z measures the failure of covariant derivatives to commute — the obstruction to flatness; its contractions give the Ricci tensor R_{ij} = R^k_{ikj} and scalar curvature R = g^{ij}R_{ij}. Sectional curvature K(σ) for a 2-plane σ generalizes Gaussian curvature; constant-curvature spaces (sphere K > 0, hyperbolic K < 0, Euclidean K = 0) are the model geometries. **Geodesics** — curves with ∇_γ̇ γ̇ = 0 — are the "straightest" curves and extremize length/energy; their equation in coordinates is d²x^k/ds² + Γ^k_{ij}dx^i/ds dx^j/ds = 0 — *the equation of motion of a free particle on a curved manifold, which is literally the geodesic equation of general relativity* (physics → D17). Level A [D03-B38], [D03-B39], [D03-B60].

## 13.3 Bundles, connections, and cohomology

**Principal bundles and connections.** A **principal G-bundle** P → M is a manifold P with a free G-action whose orbits are the fibers — the mathematical object underlying gauge theory: the gauge group G acts on fibers, and a **connection** on P is a Lie-algebra-valued 1-form A selecting horizontal subspaces (the covariant derivative of physics); its **curvature** F = dA + A∧A is the field-strength tensor (Maxwell's F_{μν} for U(1), Yang–Mills F for nonabelian G → D11/D21/D17). Chern–Weil theory builds characteristic classes from curvature invariants — the topology-meets-geometry machinery of modern physics. Level A [D03-B39], [D03-B36], [D03-B35]; Level B for the physics interpretation depth → D21.

**de Rham cohomology.** The de Rham complex (Ω^•(M), d) has cohomology H^k_dR(M) = ker d_k / im d_{k−1} — closed k-forms modulo exact ones; by de Rham's theorem [D03-B38] these are isomorphic to the singular cohomology groups — *the calculus detects the topology*: H⁰ counts connected components, H¹ counts independent loops (circulations), H² counts enclosed fluxes (the Gauss-law topology → D11). The Poincaré lemma (closed ⇒ locally exact) fails globally precisely when cohomology is nontrivial — the Aharonov–Bohm effect is the physical shadow of H¹ of a non-simply-connected space (→ D20/D11). Level A [D03-B38], [D03-B39].

**Synthesis of Chapter 13.** The geometric framework completes Part 4's toolkit: analysis (Ch. 10) gives the arena, symmetry (Ch. 11) the organizing principle, variational principles (Ch. 12) the law-generating mechanism, and geometry (Ch. 13) the arena's intrinsic structure — the covariant derivative that makes differentiation meaningful on curved spaces and bundles, the curvature that measures their failure to be flat, and the cohomology that records their topology. Every equation of Part 5 will be written in one or more of these languages; Part 6 (Ch. 15) then compares the frameworks explicitly. Level A.

**Figure 13.1 (described).** Three-panel geometry atlas. Panel (a): a manifold schematic — a 2D surface (torus-with-handles style sketch) with two overlapping coordinate charts drawn as ellipses on the surface, transition map arrow between them labeled φ_β∘φ_α^{−1} ∈ C^∞, a tangent plane T_pM drawn at a point with two basis vectors ∂₁, ∂₂, and a vector field X drawn as arrows along the surface; caption "charts make it locally ℝⁿ; the atlas makes it global." Panel (b): curvature visualization — a sphere with a geodesic triangle whose angles visibly exceed π (positive curvature), beside a saddle-shaped surface with a triangle whose angles sum less than π (negative curvature), and flat plane (sum = π) for contrast; annotation "curvature = failure of parallel transport to return vectors unchanged; R(X,Y)Z measures it." Panel (c): the de Rham complex as a ladder — Ω⁰ →d Ω¹ →d Ω² →d Ω³ on ℝ³ with d² = 0 marked, cohomology groups H⁰=ℝ, H¹=H²=0 (contractible), and a punctured-space variant with H¹ = ℝ annotated "the hole is a cohomology class — Aharonov–Bohm's topology." The figure is the visual companion to §§13.1–13.3: manifolds, curvature, and topology as the three layers of geometric structure.

---

## SESSION CONTINUITY RECORD (Installment 11)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          4 — MATHEMATICAL FOUNDATIONS (COMPLETE — all
                       chapters Ch. 4–13 now written)
CURRENT CHAPTER:       Ch. 12 complete; Ch. 13 complete
COMPLETED SECTIONS:    Ch.12 §12.1 functionals J[u]=∫F(x,u,u′)dx,
                       first variation δJ, EL derivation via
                       fundamental lemma, natural/transversality
                       BCs F_{u′}=0, higher-derivative + field
                       EL forms, Worked 12.1 brachistochrone →
                       cycloid via Beltrami identity; §12.2 second
                       variation + Jacobi equation/conjugate
                       points, Weierstrass/Legendre sufficiency,
                       stationary≠minimum for physics principles,
                       isoperimetric problems + Lagrange
                       multipliers (circle, Plateau, rotating
                       drops); §12.3 direct methods — Tonelli
                       theorem statement, coercivity/weak lower
                       semicontinuity/Rellich compactness,
                       Noether general form Q=Σ(∂L/∂q̇)ξ−(E)τ,
                       field version ∂_μj^μ=0, Worked 12.2
                       central force → L conservation via
                       SO(3), Hamilton's principle stationary
                       (not minimum) + field EL → Part-5
                       equations. Ch.13 §13.1 manifolds recap,
                       vector fields as derivations, Lie bracket
                       [X,Y]=XY−YX integrability, (p,q)-tensors,
                       differential forms ω=(1/p!)ω_{i..}dx^∧..,
                       exterior derivative d²=0, gradient/curl/
                       div unified, Stokes ∫_M dω=∫_∂M ω,
                       Worked 13.1 Green's first identity as
                       Stokes for ω=f dg; §13.2 Riemannian
                       metric g_{ij}, volume √det g, Laplace–
                       Beltrami Δ_g, Levi-Civita uniqueness
                       (torsion-free+metric-compatible),
                       Christoffel formula, Riemann tensor
                       R(X,Y)Z=∇_X∇_YZ−..., Ricci/scalar
                       contractions, sectional curvature,
                       constant-curvature models, geodesic eq
                       d²x^k+Γ^k_{ij}ẋ^iẋ^j=0 (=GR free-particle
                       eq →D17); §13.3 principal G-bundles,
                       connections as Lie-algebra-valued forms,
                       curvature F=dA+A∧A = field strength
                       (→D11/D21), Chern–Weil intro, de Rham
                       complex H^k_dR ≅ singular cohomology
                       (de Rham theorem), Poincaré lemma failure
                       = topology, Aharonov–Bohm →D20/D11;
                       synthesis + Figure 13.1 three-panel
                       description.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 Ch.14 equation archive COMPLETE
                       SCOPE (§14.1–14.9): how to read equations
                       (exact law vs constitutive vs model);
                       ODE canon (oscillator/Airy/Bessel/Legendre/
                       hypergeometric/Mathieu — symbols/units/
                       validity each); elliptic equations (Laplace,
                       Poisson, Helmholtz −Δ−k², biharmonic,
                       screened Poisson/Yukawa); parabolic (heat/
                       diffusion, telegraph, Fokker–Planck →D07);
                       hyperbolic (scalar/vector wave, transport,
                       Klein–Gordon, sine-Gordon/KdV/NLS integrable
                       family, Euler fluid eqs statement →D08,
                       Maxwell as PDE system →D11/D12);
                       quantum-type (Schrödinger, Dirac
                       statement →D20/D21, Proca); geometric
                       (geodesic eq, Einstein field eqs statement
                       →D17, Yang–Mills statement →D21);
                       equation catalog table (name/form/type/
                       validity/corpus use/DLMF index);
                       symbols/units/dimensional consistency;
                       c and ℏ policy. Then Parts 6–15.
REMAINING SECTIONS (Part 3 residual): §3.8 special-functions concept
                       entry still optional pending audit
APPROXIMATE WORD COUNT: 3,333 (wc -w); cumulative
                       61,621 of 80,000 target. PART 4 COMPLETE:
                       ~19,000 words across Inst-04–11 vs 17,000
                       allocated (over by ~12% — justified: Ch.10–13
                       frameworks carry the rigor Parts 5–15 reuse)
SOURCES CONSULTED:     Gelfand–Fomin [B40]; Morse–Feshbach [B22];
                       Courant–Hilbert [B06]; Arfken [B19]; Boas
                       [B20]; Riley [B21]; Evans [B27]; de Rham
                       [B38]; Kobayashi–Nomizu [B39]; Frankel
                       [B35]; Nakahara [B36]; Choquet-Bruhat
                       [B37]; Struik [B58]; Riemann works [B60];
                       Lie [B04]; Olver [B25]; Ovsiannikov [B26];
                       Varadarajan [B33]; Sternberg [B50]; Gilmore
                       [B49]; Drazin–Johnson [B45]
EQUATIONS DOCUMENTED:  δJ=∫[F_u−d/dxF_{u′}]ηdx+[F_{u′}η];
                       EL: d/dx F_{u′}−F_u=0; natural BC F_{u′}=0;
                       higher EL: F_u−d/dxF_{u′}+d²/dx²F_{u″}=0;
                       isoperimetric J+λ(K−c); Noether
                       Q=Σ(∂L/∂q̇_i)ξ_i−(∂L/∂q̇·q̇−L)τ;
                       field j^μ, ∂_μj^μ=0; [X,Y]=XY−YX;
                       d²=0; Stokes ∫_Mdω=∫_∂Mω;
                       Christoffel Γ^k_{ij}=½g^{kl}(∂_ig_{jl}+
                       ∂_jg_{il}−∂_lg_{ij}); R(X,Y)Z=∇_X∇_YZ−
                       ∇_Y∇_XZ−∇_[X,Y]Z; Ricci R_{ij}=R^k_{ikj};
                       geodesic d²x^k/ds²+Γ^k_{ij}ẋ^iẋ^j=0;
                       F=dA+A∧A; Δ_g=(1/√g)∂_i(√g g^{ij}∂_j).
IMPORTANT CONCEPTS ESTABLISHED: functionals/extremals vs
                       minima; EL equation as stationarity
                       condition; natural BCs as transversality;
                       Beltrami identity for autonomous
                       problems; second variation/Jacobi/
                       conjugate points; isoperimetric +
                       multipliers; direct methods (Tonelli)
                       producing weak solutions; Noether
                       charge = symmetry→conservation;
                       Hamilton's principle stationary;
                       vector fields/Lie brackets; differential
                       forms unify grad/curl/div; Stokes
                       generalizes FTC+Green; Riemannian
                       metric/Levi-Civita/covariant derivative;
                       curvature tensor as derivative
                       noncommutativity; geodesics=extremal
                       curves=free-particle paths; bundles/
                       connections= gauge fields; de Rham
                       cohomology=topology via calculus;
                       Poincaré lemma failure=Aharonov–Bohm.
UNRESOLVED RESEARCH QUESTIONS: (carried) Navier–Stokes 3D
                       regularity; Calderón stability; inverse
                       spectral problems; low-regularity
                       well-posedness; quantum unique
                       ergodicity; resurgence bibliography gap.
                       NEW for Part 5+: none — machinery complete
KNOWN ERRORS REQUIRING REVIEW: none in Inst-10/11; Inst-08
                       artifacts corrected pre-finalization
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-12.md —
                       Part 5 Ch. 14 THE EQUATION ARCHIVE
                       (§14.1–14.9): equation taxonomy (exact
                       law/constitutive/model), ODE canon table
                       (each canonical ODE with symbols/units/
                       domain of validity), elliptic (Laplace,
                       Poisson, Helmholtz, biharmonic, Yukawa),
                       parabolic (heat, telegraph, Fokker–Planck),
                       hyperbolic (wave scalar/vector, transport,
                       Klein–Gordon, sine-Gordon/KdV/NLS,
                       Euler→D08, Maxwell→D11/D12), quantum-type
                       (Schrödinger, Dirac statement, Proca),
                       geometric (geodesic, EFE statement→D17,
                       Yang–Mills statement→D21), catalog table,
                       units/dimensional conventions, c/ℏ
                       policy. Target ~6k words; worked examples
                       with unit checks on representative
                       equations (e.g., verify Helmholtz
                       dispersion ω=ck, heat κ units, Yukawa
                       screening length). Then Part 6 Ch.15
                       frameworks in Inst-13.
```