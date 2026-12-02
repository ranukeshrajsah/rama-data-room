---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 1.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "7,478 (wc -w, this installment; cumulative 36,774 per verified wc -w totals)"
completion_status: "IN PROGRESS — Installment 6 of ~30 (see continuity record)"
academic_level: Graduate / research monograph
prerequisite_knowledge: "Advanced calculus, linear algebra, functional analysis at first-course level, ODE/PDE theory through Ch. 5A"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      7,478 (wc -w, this installment; cumulative 36,774 per verified wc -w totals)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Advanced calculus, linear algebra, functional analysis at first-course level, ODE/PDE theory through Ch. 5A
PRIMARY SUBJECTS       PDE theory II (energy method, Sobolev spaces, weak solutions, Navier–Stokes), Green's functions, fundamental solutions
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D09, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D36, PHYS-D42
MATHEMATICAL REQUIREMENTS: Functional analysis (Hilbert/Sobolev spaces), variational methods, operator theory
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES:        Sobolev 1936; Schwartz 1950–51; Hörmander 1983–85; Leray 1934; Ladyzhenskaya 1969; Temam 1984
SECONDARY SOURCES:      Evans; John; Strauss; Reed–Simon; Kato; Courant–Hilbert; Morse–Feshbach; DLMF
KNOWN LIMITATIONS:      Installments 7–30 pending; Part 3 residual (§3.8) optional pending audit; Ch. 7+ pending
NEXT INSTALLMENT:       PHYS-D03-Inst-07.md (Part 4 Ch. 7 — integral transforms: Fourier/Laplace/Hankel/Mellin/Stieltjes; then Ch. 8 special functions I if scope permits)
```

**Installment:** 06 · **Parts covered:** Part 4 Ch. 5B — energy method, Sobolev spaces, weak solutions, Lax–Milgram/Galerkin, Leray–Hopf weak solutions of Navier–Stokes; Part 4 Ch. 6 — Green's functions and fundamental solutions · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7; source classes per standards addendum S2.

**Editorial note on method.** Installment 05 closed Chapter 5's classical half with the trichotomy, characteristics, and Cauchy–Kovalevskaya. This installment completes Chapter 5 with the *modern* half — the Sobolev/weak-solution theory that replaces CK's analyticity hypothesis — and then opens Chapter 6, Green's functions, which are the resolvent kernels that make every linear equation of physics computable. The narrative spine is the same as Inst-05's: for each equation type, what is the natural function space, what is the a priori estimate, and does the estimate close into an existence theorem? The energy method supplies the hyperbolic and parabolic answers; Lax–Milgram supplies the elliptic answer; Leray–Hopf supplies the first genuinely nonlinear answer — and its failure to reach regularity is the doorway to one of the Millennium problems. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (continued)

# Chapter 5 (concluded) — Partial Differential Equations II: The Modern Theory

## 5B.8 The energy method for hyperbolic equations

**The a priori estimate as the heart of well-posedness.** Chapter 5A showed that symmetric hyperbolic systems have an energy that is formally conserved. The energy method turns that formal observation into the analytic engine of the whole modern theory: multiply the equation by the solution (or its time derivative), integrate over the spatial domain, integrate by parts, and extract an *a priori estimate* — a bound on the solution's norm in terms of the data's norm, valid for any sufficiently smooth solution. If such an estimate exists, uniqueness follows immediately (difference of two solutions has zero data); existence follows by approximation — Galerkin truncation or mollification — plus compactness arguments that extract a convergent subsequence; continuous dependence is the estimate itself read backward. This is the architecture behind every well-posedness theorem in the modern theory, and it is the reason symmetric hyperbolicity was defined the way it was in §5.3.

**The wave equation, done carefully.** Let u solve u_tt = c²Δu on ℝⁿ × [0,T] with u(x,0) = u₀(x), u_t(x,0) = v₀(x), and u sufficiently smooth with sufficient decay at spatial infinity (or on a bounded domain with boundary conditions that kill boundary terms). Define the energy

E(t) = (1/2) ∫ [u_t(x,t)² + c²|∇u(x,t)|²] dx.

*Units:* u_t² has units of u²/s²; |∇u|² has units u²/m²; c² multiplies it to u²/s² — so the integrand is u²/s², and E has units u²·(volume)/s² = energy density integrated — for a displacement field u in meters, E is in joules per unit mass-density normalization, i.e., J/kg times density — the physical energy of the wave (Level A). Differentiate:

E′(t) = ∫ [u_t u_tt + c² ∇u·∇u_t] dx = ∫ u_t u_tt dx + c² ∫ ∇u·∇u_t dx.

Integrate the second term by parts: ∫ ∇u·∇u_t dx = −∫ u Δu_t dx + boundary = −∫ u_t Δu dx + boundary (assuming decay, boundary = 0). Then

E′(t) = ∫ u_t (u_tt − c²Δu) dx = 0.

The energy is *exactly conserved* — this is d'Alembert's solution seen energetically: the integral (1/2c)∫v₀ ds term in §5.5 is precisely the contribution of initial velocity to E(0). Conservation of E gives the a priori bound

sup_{0≤t≤T} E(t) = E(0) = (1/2)∫[v₀² + c²|∇u₀|²]dx,

which is the continuous-dependence estimate: two solutions with data (u₀, v₀) and (ũ₀, ṽ₀) differ by a solution with zero forcing whose energy at t = 0 is (1/2)∫[(v₀−ṽ₀)² + c²|∇(u₀−ũ₀)|²]dx, so

sup_t ∫[(u_t−ũ_t)² + c²|∇(u−ũ)|²]dx ≤ ∫[(v₀−ṽ₀)² + c²|∇(u₀−ũ₀)|²]dx.

Small data ⇒ small solution, uniformly in time. This is Hadamard well-posedness proved for the wave equation — Level A [D03-B15], [D03-B28], [D03-B29].

**General symmetric hyperbolic systems.** For the system ∂_t U + Σ A^j ∂_j U = 0 of §5.3 with Friedrichs symmetrizer S, the energy is E(t) = ∫ U^T S U dx and the same computation — multiply by U^T S, integrate by parts, use symmetry of SA^j — gives E′(t) ≤ C E(t), hence E(t) ≤ E(0)e^{Ct} by Grönwall's inequality (§4.1). The estimate is exponential rather than conserved because variable coefficients and lower-order terms inject energy; for constant-coefficient systems on the whole space it is exact conservation. This is the template theorem: *symmetric hyperbolicity ⇒ energy estimate ⇒ well-posedness* — the precise statement proved in full generality by Friedrichs (1954) and presented in [D03-B27], [D03-B28]. Level A.

**The energy method for parabolic equations.** For u_t = κΔu the same computation gives a *different* inequality — not conservation but decay:

(d/dt) ∫ u² dx = 2∫ u u_t dx = 2κ ∫ u Δu dx = −2κ ∫ |∇u|² dx ≤ 0.

So ∫u² is nonincreasing — the L² norm dissipates. Moreover, on a bounded domain with, say, Dirichlet boundary conditions, the **Poincaré inequality** ‖∇u‖² ≥ λ₁‖u‖² (λ₁ the first Dirichlet eigenvalue of −Δ, §4.5 applied to the Laplacian) upgrades this to exponential decay: d/dt‖u‖² ≤ −2κλ₁‖u‖², so

‖u(t)‖² ≤ ‖u₀‖² e^{−2κλ₁ t}.

The heat equation is *dissipative*: every solution forgets its initial data at rate κλ₁. This is the energy-method proof that the forward problem is well-posed — the estimate exists and is even *contractive*. The backward problem has no such estimate: running t → −t flips the sign of the dissipation, and the "energy" grows like e^{+2κλ₁|t|} for the lowest mode and e^{κk²|t|} for the k-th Fourier mode — recovering the Tychonoff instability of §5.5 quantitatively. The energy method therefore *explains* the trichotomy: hyperbolic equations conserve (or mildly grow) energy; parabolic equations dissipate it forward and amplify it backward; elliptic equations have no time direction for an energy to evolve in. Level A for the estimates [D03-B15], [D03-B27].

**Maximum principle — the parabolic companion.** For the heat equation there is a second, independent a priori tool: the **maximum principle**. If u_t = κΔu + f on a bounded parabolic cylinder Q = Ω×(0,T), then max_Q u is attained either on the parabolic boundary (∂Ω×[0,T] ∪ Ω×{0}) or where the source forces it; for f ≤ 0 the maximum is on the parabolic boundary. This gives uniqueness of bounded solutions and, combined with barriers, existence via Perron's method — the classical route predating Sobolev theory. The maximum principle is the parabolic analogue of the mean value property for harmonic functions (§6 below) and fails for hyperbolic equations (waves overshoot) — another marker of the trichotomy. Level A [D03-B28], [D03-B29].

**Worked example 5B.8 — energy decay of a cooling rod.** A steel rod of length L = 1.00 m, initially at uniform temperature excess θ₀ = 80 K above ambient, cools by diffusion with surfaces held at ambient temperature (Dirichlet). Thermal diffusivity of steel κ ≈ 1.2 × 10⁻⁵ m²/s (Level A; standard transport property). The temperature excess θ(x,t) solves θ_t = κθ_xx, θ(0,t) = θ(L,t) = 0, θ(x,0) = 80 K. The eigenfunctions are sin(nπx/L) with eigenvalues λ_n = (nπ/L)², so the slowest-decaying mode has λ₁ = π²/L² = π²/1.00 ≈ 9.87 m⁻². The L² energy decays as

‖θ(t)‖² ≤ ‖θ(0)‖² e^{−2κλ₁ t} = ‖θ(0)‖² e^{−2(1.2×10⁻⁵)(9.87) t} = ‖θ(0)‖² e^{−2.37×10⁻⁴ t}.

*Unit check:* κλ₁ has units (m²/s)(1/m²) = 1/s ✓ — a decay rate. The e-folding time of the L² norm is τ = 1/(2κλ₁) ≈ 1/(2.37×10⁻⁴) ≈ 4.2×10³ s ≈ 70 min. At t = 10τ ≈ 7×10⁴ s ≈ 19.5 h the L² norm has fallen by e^{-10} ≈ 4.5×10⁻⁵ — a 4–5 digit reduction. Pointwise, the fundamental-mode amplitude decays as e^{−κλ₁t} with time constant 1/(κλ₁) ≈ 140 min ≈ 2.3 h — consistent with everyday experience that a meter-long steel bar takes hours, not seconds, to equilibrate, and orders of magnitude slower than the water value κ ≈ 1.43×10⁻⁷ m²/s of Worked example 5.6 would give (there κλ₁ ≈ 1.4×10⁻⁶ s⁻¹, e-folding ≈ 8 days). Level A for the mathematics; Level A for the transport properties cited.

## 5B.9 Sobolev spaces and weak derivatives

**Why classical solutions are not enough.** The energy method produces estimates in norms like ∫(u_t² + |∇u|²)dx — but the solutions physics actually produces are not C². Shock waves have discontinuous derivatives; interface problems have corners; the Navier–Stokes equations in 3D may not have classical solutions at all (regularity is open, §5B.11). Worse, Cauchy–Kovalevskaya required *analytic* data — physically absurd. The resolution, initiated by Sobolev in 1936 [D03-B09] and made rigorous by Schwartz's distribution theory [D03-B10], [D03-B11], is to *enlarge the class of admissible functions* until the estimates themselves define the solution space.

**Definition 5B.9.1 (Sobolev space).** For an open set Ω ⊂ ℝⁿ and integer k ≥ 0,

H^k(Ω) = { u ∈ L²(Ω) : all weak derivatives D^α u, |α| ≤ k, exist and lie in L²(Ω) },

normed by ‖u‖_{H^k}² = Σ_{|α|≤k} ‖D^α u‖²_{L²}. Here the **weak derivative** D^α u is defined by duality against test functions: D^α u = v if ∫ u D^α φ dx = (−1)^{|α|} ∫ v φ dx for all φ ∈ C_c^∞(Ω) — integration by parts with no boundary term, so the definition needs no boundary regularity. The weak derivative coincides with the classical derivative when u is smooth; it exists for functions with kinks, corners, and mild singularities that defeat classical differentiation. Level A [D03-B09], [D03-B27].

**The key analytic facts (stated).**

- *H^k is a Hilbert space* — complete under its norm; this completeness is what makes it a space in which PDE theory can be done.
- *Rellich–Kondrachov compactness:* on bounded domains, the embedding H¹(Ω) ↪ L²(Ω) is compact — bounded sequences in H¹ have L²-convergent subsequences. This is the compactness engine behind Galerkin existence proofs.
- *Trace theorem:* for Lipschitz domains there is a bounded trace map γ: H¹(Ω) → L²(∂Ω) restricting u to the boundary, with ‖γu‖_{L²(∂Ω)} ≤ C‖u‖_{H¹(Ω)}. The trace is the rigorous meaning of "boundary values" for functions that are not continuous up to the boundary — essential for formulating Dirichlet problems weakly. For k > 1/2 in one dimension analogues, traces of derivatives exist; below that regularity boundary values may not be defined at all — the mathematical reason boundary conditions need care.
- *Sobolev embedding:* in dimension n, H^k(Ω) ↪ C^m(Ω̄) when k > m + n/2 — enough weak derivatives imply classical continuity. The threshold k > n/2 for continuity is the famous "one-half derivative per dimension" rule.
- *Fractional spaces* H^s for non-integer s, defined by interpolation or Fourier transform, complete the scale and are the natural regularity classes for traces and for nonlinear problems.

Level A for all five [D03-B27], [D03-B30].

**Poincaré and Gårding inequalities.** Two inequalities do the heavy lifting in elliptic theory. The **Poincaré inequality**: on a bounded connected domain with u = 0 on ∂Ω (or mean-zero), ‖u‖_{L²} ≤ C‖∇u‖_{L²} — the lowest Dirichlet eigenvalue of −Δ is exactly the best constant's reciprocal (§4.5). The **Gårding inequality** generalizes it to variable-coefficient elliptic operators: the sesquilinear form a(u,u) controls ‖u‖²_{H¹} up to a lower-order term. These are the coercivity inputs for §5B.10's existence theorem. Level A.

## 5B.10 Weak solutions, Lax–Milgram, and Galerkin methods

**Weak formulation.** The idea is disarmingly simple: instead of asking Lu = f pointwise, multiply by a test function φ and integrate by parts until all derivatives land on φ:

∫_Ω u L*φ dx = ∫_Ω f φ dx   for all φ ∈ C_c^∞(Ω),

where L* is the formal adjoint. If u satisfies this for every test φ, call it a **weak solution**. For −Δu = f with Dirichlet data, integrating by parts once gives the symmetric form

∫_Ω ∇u·∇φ dx = ∫_Ω f φ dx   for all φ ∈ H¹₀(Ω),

where H¹₀(Ω) = {u ∈ H¹(Ω) : γu = 0} incorporates the boundary condition into the space — no boundary terms appear because the test functions vanish on ∂Ω. Level A [D03-B09], [D03-B27].

**Definition 5B.10.1 (weak solution).** u ∈ H¹₀(Ω) is a weak solution of −Δu = f ∈ L²(Ω) if ∫∇u·∇φ = ∫fφ for all φ ∈ H¹₀(Ω). Regularity theory then asks: if f is smooth, is u smooth? For the Laplacian the answer is yes — elliptic regularity (Weyl's lemma, statement level here) says weak solutions of −Δu = f with smooth f are C^∞ in the interior; the weak solution is the classical solution when data permit. The weak theory is therefore not a different physics — it is the same physics on a larger function space, with regularity recovered afterward. Level A.

**The Lax–Milgram theorem (statement).** The existence engine is a single functional-analytic lemma [D03-B27], [D03-B30]:

*Theorem 5B.10.2 (Lax–Milgram, 1954).* Let V be a Hilbert space and a(·,·): V×V → ℂ a bounded sesquilinear form that is **coercive**: Re a(v,v) ≥ α‖v‖²_V for some α > 0. Then for every bounded linear functional F on V there is a unique u ∈ V with a(u,v) = F(v) for all v ∈ V, and ‖u‖_V ≤ α⁻¹‖F‖_{V*}.

Applied to a(u,v) = ∫∇u·∇v̄ on V = H¹₀(Ω), coercivity is exactly Poincaré's inequality (α = λ₁), and F(φ) = ∫fφ is bounded by Cauchy–Schwarz — so the Dirichlet problem for −Δ has a unique weak solution with the explicit stability bound ‖u‖_{H¹} ≤ λ₁⁻¹‖f‖_{L²}. For general second-order elliptic operators in divergence form −∂_j(a^{jk}∂_k u) + cu = f, coercivity requires uniform ellipticity of a^{jk} and positivity of c — the precise conditions under which the Lax–Milgram machine runs. Level A.

**Galerkin approximation.** The constructive half of the theory: choose an increasing sequence of finite-dimensional subspaces V₁ ⊂ V₂ ⊂ ⋯ dense in V (e.g., spans of the first N eigenfunctions of −Δ — the Sturm–Liouville machinery of §4.5 — or finite elements, → D42). On each V_N the problem is a finite-dimensional linear system (Rayleigh–Ritz, §4.7); solve for u_N; the coercivity estimate gives uniform bounds ‖u_N‖_V ≤ C independent of N; Rellich compactness extracts a weakly convergent subsequence; the limit satisfies the weak formulation. Existence is thus *constructed*, not merely asserted — and the same scheme is the foundation of every finite-element code in engineering. Level A [D03-B27], [D03-B30].

**Spectral interpretation.** The Dirichlet Laplacian −Δ: H¹₀ → H⁻¹ is an unbounded self-adjoint operator with compact resolvent; its eigenvalues 0 < λ₁ < λ₂ ≤ ⋯ → ∞ are the §4.5 Sturm–Liouville eigenvalues, and eigenfunction expansion converges in H¹₀. The weak formulation is therefore the rigorous form of the eigenfunction-expansion method of §3.6: expand f in eigenfunctions, solve each mode algebraically, sum — the spectral theorem doing the analysis. Level A.

## 5B.11 Leray–Hopf weak solutions of the Navier–Stokes equations

**The equations.** The Navier–Stokes equations for a viscous incompressible fluid of constant density ρ and kinematic viscosity ν in a domain Ω ⊂ ℝ³:

∂_t u + (u·∇)u − νΔu + ∇p = f,   ∇·u = 0,   u|_{∂Ω} = 0 (no-slip),

with u the velocity field, p the pressure (Lagrange multiplier enforcing incompressibility), f a body force. *Units:* each term has units m/s² — acceleration; νΔu has units (m²/s)(1/m²)(m/s) = m/s² ✓. This is the equation of fluid mechanics — but as a PDE it is *nonlinear* (the convective term (u·∇)u is quadratic in u) and *mixed-type* (parabolic in u, elliptic constraint in p). Level A for the equation itself [D03-B46], [D03-B47].

**Why the energy method almost works.** The classical approach fails at the first step: the convective term threatens to inject energy faster than viscosity dissipates it. The saving grace is the **skew-symmetry of advection**: for divergence-free u with u·n = 0 on ∂Ω,

∫_Ω u·(u·∇)u dx = (1/2)∫_Ω u·∇|u|² dx = −(1/2)∫_Ω (∇·u)|u|² dx + boundary = 0.

The nonlinear term *vanishes identically* in the energy inner product — the same cancellation that makes the Euler equations conserve energy (§5.3 remark) and that makes ideal fluids non-dissipative. For Navier–Stokes the energy identity becomes

(d/dt)‖u‖² + 2ν‖∇u‖² = 2∫ f·u dx ≤ 2‖f‖‖u‖,

and Grönwall + Poincaré give the *a priori* bound

sup_{0≤t≤T}‖u(t)‖² + ν∫₀^T‖∇u‖²dt ≤ ‖u₀‖² + C∫₀^T‖f‖²dt.

This is exactly the estimate Leray exploited in 1934 [D03-B16]: it controls u in L^∞(0,T;L²) ∩ L²(0,T;H¹) — too weak for the convective term to be defined classically (u·∇u needs more regularity), but exactly the space in which a *weak* formulation makes sense. Level A for the estimate and its derivation [D03-B16], [D03-B46], [D03-B47].

**Definition 5B.11.1 (Leray–Hopf weak solution).** A weak solution of Navier–Stokes on Ω×(0,T) is a divergence-free u ∈ L^∞(0,T;L²(Ω)) ∩ L²(0,T;H¹₀(Ω)) satisfying

∫₀^T∫_Ω [−u·∂_t φ − (u·∇)u·φ + ν∇u:∇φ − f·φ] dx dt = ∫_Ω u₀·φ(·,0) dx

for all smooth divergence-free test fields φ vanishing appropriately at t = T. The trilinear form ∫(u·∇)u·φ is well-defined by Sobolev embedding in 3D — this is precisely the Ladyzhenskaya inequality ‖u‖_{L⁴}² ≤ C‖u‖_{L²}‖∇u‖_{L²}, which makes the energy space borderline-critical in dimension 3. Level A [D03-B46], [D03-B47].

**The Leray–Hopf theorem (1934/1951).** *In three space dimensions, for u₀ ∈ L² divergence-free and f ∈ L²(0,T;H⁻¹), there exists a global weak solution on (0,∞) satisfying the energy inequality*

‖u(t)‖² + 2ν∫₀^t‖∇u‖² ≤ ‖u₀‖² + 2∫₀^t⟨f,u⟩.

*Uniqueness and regularity are open.* In 2D the same scheme yields uniqueness and smoothness (Ladyzhenskaya's program completed by Serrin, Foias, Temam [D03-B46], [D03-B47]); in 3D weak solutions exist globally but uniqueness and the question of whether they remain smooth for all time are unresolved — the **Navier–Stokes regularity problem**, one of the seven Millennium Prize Problems [D03-B53]. The gap is quantitative: the energy bound controls ‖∇u‖ only in L²_t, while uniqueness would need control of ‖u‖_{L⁴} or equivalent — one derivative short. Prodi–Serrin criteria give partial regularity (singular sets have parabolic Hausdorff dimension ≤ 1); Caffarelli–Kohn–Nirenberg proved partial regularity of suitable weak solutions. Status: existence Level A; uniqueness/regularity Level D open problem, carried in Part 12. Level A for the theorem; Level D for the open questions [D03-B46], [D03-B47], [D03-B53].

**Physical interpretation.** Leray's construction is the mathematical shadow of turbulence: the weak solution is the fluid velocity averaged over scales below the mesh — exactly what a numerical simulation on a finite grid computes (→ D42, D08). The millennium gap between "a weak solution exists" and "the solution is the smooth physical one" is the gap between "the simulation runs" and "we can prove the simulation converges to reality." This is why the Navier–Stokes problem is not a technicality but the central open question of mathematical fluid mechanics.

## 5B.12 Synthesis of Chapter 5

Chapter 5 is now complete — both halves:

- **Classical theory (5A):** classification by principal-symbol signature; characteristics as bicharacteristic Hamiltonian flow; the Cauchy problem's three regimes; Cauchy–Kovalevskaya existence for analytic data.
- **Modern theory (5B):** energy method giving a priori estimates (conservation for symmetric hyperbolic, dissipation for parabolic); Sobolev spaces H^k as the correct function spaces; weak solutions via integration by parts; Lax–Milgram + Galerkin as the elliptic existence machine; Leray–Hopf weak solutions of Navier–Stokes with 3D regularity open.

The lesson is the blueprint's core claim made precise: *every equation of physics is one of three types, and each type has a canonical function space and a canonical estimate.* Hyperbolic → energy space, conserved energy; parabolic → energy space, dissipated energy; elliptic → energy space, coercive form. Sobolev theory is the common roof; the symbol's signature is the organizing principle. Level A for the theory; the Navier–Stokes caveat is the discipline's flagship open problem.

**Figure 5.2 (described).** Three-panel schematic of the energy method. Panel (a): spacetime diagram of the wave equation showing the conserved energy surface E(t) = const as horizontal slices, with characteristic cones tiling the region — energy flows along characteristics without dissipation. Panel (b): log-linear plot of ‖θ(t)‖²/L² norm vs. t for the cooling rod of Worked example 5B.8, a straight line of slope −2κλ₁ = −2.37×10⁻⁴ s⁻¹ with the e-folding time τ ≈ 4.2×10³ s marked, contrasted with the backward-heat curve of Worked example 5.6 exploding upward on the same axes — the visual statement that parabolic equations forget forward and remember catastrophically backward. Panel (c): schematic of the Sobolev/Galerkin ladder: nested finite-dimensional subspaces V₁ ⊂ V₂ ⊂ V₃ approximating H¹₀, with the weak solution u as the limit of Galerkin solutions u_N and the energy norm ‖·‖_{H¹} as the vertical axis — existence by compactness, visualized. The figure compresses §§5B.8–5B.10 into one image: estimates → spaces → existence.

---

# Chapter 6 — Green's Functions and Fundamental Solutions

Chapter 6 is the computational heart of mathematical physics: Green's functions convert "solve this PDE" into "integrate against a kernel." Every linear equation of physics — Laplace, Helmholtz, heat, wave — has a fundamental solution; every boundary-value problem is solved by correcting the free-space solution with image or eigenfunction corrections; every time-dependent problem is solved by Duhamel superposition. This chapter develops the construction at the level needed by Parts 5–7; the distribution-theoretic foundations are stated here and developed in Ch. 10.

## 6.1 Green's identities and the adjoint problem

**Green's second identity.** For a bounded domain Ω with smooth boundary and u, v ∈ C²(Ω̄):

∫_Ω (u Δv − v Δu) dx = ∫_{∂Ω} (u ∂_ν v − v ∂_ν u) dS,

where ∂_ν is the outward normal derivative. This is the divergence theorem applied to u∇v − v∇u. Its significance is structural: it expresses the *formal self-adjointness* of Δ — the left side is symmetric in u, v — and it is the template for every Green's identity of every linear operator. For a general second-order operator L = −∂_j(a^{jk}∂_k·) + c, the analogous identity has a boundary form involving both u and ∂_ν u; vanishing of that form is the definition of *self-adjoint boundary conditions* (Dirichlet: u = 0; Neumann: ∂_ν u = 0; Robin: ∂_ν u + σu = 0). Level A [D03-B06], [D03-B22].

**The Green's function as resolvent.** For an elliptic operator L with self-adjoint boundary conditions on Ω, the **Green's function** G(x, ξ) is defined by

L_x G(x, ξ) = δ(x − ξ)   in Ω,   G satisfying the boundary conditions in x,

where δ is the Dirac delta (§3.7; rigorously a distribution, Ch. 10). The solution of Lu = f with homogeneous boundary data is then

u(x) = ∫_Ω G(x, ξ) f(ξ) dξ   (+ boundary terms for inhomogeneous data).

*Physical meaning:* G(x, ξ) is the field at x produced by a unit point source at ξ — the potential of a unit charge for Laplace, the field of a point radiator for Helmholtz, the temperature response to an instantaneous point heat source for the heat equation. Green's 1828 Essay [D03-B01] is the origin of this idea — he introduced what we now call Green's functions for potential theory a decade before the Dirac delta existed as a concept. Level A [D03-B01], [D03-B22].

**Reciprocity.** For self-adjoint L, Green's identity applied to G(·, ξ) and G(·, η) gives

G(x, y) = G(y, x)   —   the **reciprocity theorem**.

Physically: the potential at x due to a source at y equals the potential at y due to a source at x — the mathematical form of the reciprocity of electromagnetic antennas (a transmitting antenna is also a receiving antenna of the same pattern; → D12) and of seismic reciprocity (a source at A recorded at B equals a source at B recorded at A; → D37). Level A.

**Jump conditions.** Near the source point, G must be singular enough to produce the delta: for −Δ in n dimensions the fundamental solution behaves as |x−ξ|^{2−n} (n ≥ 3) or −(1/2π)ln|x−ξ| (n = 2), and the flux through a small sphere around ξ equals 1 — this is the **jump condition** ∮_{|x−ξ|=ε} ∂_ν G dS = −1, the distribution-theoretic content of "L G = δ." The construction of every Green's function in this chapter begins with the free-space fundamental solution and then imposes boundary conditions by correction. Level A.

## 6.2 The Laplace equation: free space, half-space, and the sphere

**Free-space fundamental solution.** For −ΔG = δ in ℝⁿ, radial symmetry reduces the problem to an ODE: away from the origin ΔG = 0, and for radial G(r) the Laplacian is G″ + (n−1)r⁻¹G′ = 0, giving G′ ∝ r^{1−n} and

G(x, ξ) = Φ(|x−ξ|),   Φ(r) = { −(1/2π) ln r,  n = 2;   1/((n−2)ω_{n−1}) r^{2−n},  n ≥ 3 },

where ω_{n−1} is the area of the unit (n−1)-sphere. In 3D, Φ(r) = 1/(4πr) — the Newtonian/Coulomb kernel; in 2D, Φ(r) = −(1/2π)ln r — the logarithmic potential of line charges (and of point vortices in 2D fluid flow, → D08/D36). Level A [D03-B01], [D03-B22].

**Method of images.** For a half-space Ω = {x_n > 0} with Dirichlet boundary u = 0 on {x_n = 0}, place a *negative image* source at the mirror point ξ* = (ξ₁,…,ξ_{n−1}, −ξ_n):

G_D(x, ξ) = Φ(|x−ξ|) − Φ(|x−ξ*|).

On the boundary x_n = 0, |x−ξ| = |x−ξ*| by symmetry, so G_D = 0 — the boundary condition is satisfied identically. For Neumann data ∂_νu = g, use a *positive* image: G_N = Φ(|x−ξ|) + Φ(|x−ξ*|), whose normal derivative on the plane doubles the source strength — the factor-of-2 correction familiar from electrostatics near a grounded/insulating plane. Level A [D03-B01], [D03-B22].

**The sphere.** For a ball B_a of radius a with Dirichlet boundary, the image is not a point but a *continuous line charge* — the Kelvin image — distributed along the segment from the center to the inverse point ξ' = a²ξ/|ξ|². The result (Kelvin, 1847):

G(x, ξ) = (1/4π)[ 1/|x−ξ| − (a/|ξ|)/|x − (a²/|ξ|²)ξ| · ... ] — more precisely, for a unit source at ξ inside B_a,

G(x, ξ) = (1/4π){ 1/|x−ξ| − (|ξ|/a)/|x − ξ*| },   ξ* = (a²/|ξ|²)ξ,

where the image has strength −|ξ|/a and sits at the inverse point outside the ball. On |x| = a one verifies |x−ξ| = (|ξ|/a)|x−ξ*|, so G = 0 on the boundary. The sphere is the canonical example where the image construction is exact — and it underlies the multipole expansions of §6.3 and the spherical-harmonic eigenfunction expansions used throughout scattering theory (→ D14, D20). Level A [D03-B01], [D03-B22].

**Worked example 6.2 — point charge near a grounded conducting sphere.** A point charge q = 1.0 × 10⁻⁹ C sits at distance d = 0.10 m from the center of a grounded conducting sphere of radius a = 0.05 m (ε₀ = 8.854×10⁻¹² F/m). By the Kelvin construction the potential outside the sphere is that of q at ξ plus an image −q·(a/d) = −1.0×10⁻⁹ × 0.5 = −5.0×10⁻¹⁰ C at the inverse point ξ* with |ξ*| = a²/d = 0.025 m on the same ray. At the sphere's surface (|x| = a = 0.05 m) the potential vanishes identically — grounded. The force on q is the Coulomb attraction toward ξ*: F = (1/4πε₀)|q·q_eff|/|ξ−ξ*|² where |ξ−ξ*| = d − a²/d = 0.10 − 0.025 = 0.075 m and |q_eff| = qa/d = 5.0×10⁻¹⁰ C:

F = (8.99×10⁹ N·m²/C²)(1.0×10⁻⁹)(5.0×10⁻¹⁰)/(0.075)² = (8.99×10⁹)(5.0×10⁻¹⁹)/(5.625×10⁻³) = (4.50×10⁻⁹)/(5.625×10⁻³) ≈ 8.0×10⁻⁷ N.

*Unit check:* k_e q₁q₂/r² has units (N·m²/C²)(C²)/m² = N ✓. The force is attractive (image charge opposite sign) and about 0.8 micronewtons — measurable with a torsion balance, which is precisely how Cavendish measured G and how modern Casimir/van der Waals force experiments are done (→ D41). Level A for the mathematics; Level A for the electrostatic constants.

## 6.3 Eigenfunction expansions and the completeness method

**When images fail.** The image method works for highly symmetric domains (plane, sphere, cylinder, wedge — the classical separable geometries). For a general bounded domain there is no image; instead expand in the eigenfunctions of the operator itself. For −Δ with Dirichlet boundary conditions on Ω, the eigenfunctions {φ_n} of §5B.10 form an orthonormal basis of L²(Ω) (completeness from the spectral theorem, §4.7). Expand the Green's function in them:

G(x, ξ) = Σ_{n=1}^∞ φ_n(x)φ_n(ξ)/λ_n,

since −Δ acting on φ_n gives λ_n φ_n and the delta function expands as δ(x−ξ) = Σ φ_n(x)φ_n(ξ). The solution of −Δu = f is then u = Σ (⟨f,φ_n⟩/λ_n) φ_n — the eigenfunction-expansion solution of §4.5/§5B.10 written as an integral operator with kernel G. This is the **spectral resolution of the resolvent**: G is (−Δ)⁻¹ with Dirichlet boundary conditions, an integral operator whose kernel is the Green's function. Level A [D03-B13], [D03-B30].

**Convergence and singularity.** The series converges in L² and, for x ≠ ξ, pointwise; the diagonal singularity G(x,x) ~ |x−ξ|^{2−n} is recovered only in the distributional sense — the eigenfunction series is the *global* representation of a *local* singularity, and its slow (algebraic) convergence near the diagonal is why direct eigenfunction summation is inefficient compared to images or boundary integrals for point sources. Level A [D03-B13], [D03-B27].

## 6.4 The Helmholtz equation: outgoing waves and the radiation condition

**The equation and its fundamental solution.** The Helmholtz equation (Δ + k²)u = −f describes time-harmonic wave phenomena — acoustics (k = ω/c), electromagnetism (k = ω√(εμ)), quantum scattering (k² = 2mE/ℏ²). Its free-space fundamental solution in 3D is

G_k(x, ξ) = e^{ik|x−ξ|}/(4π|x−ξ|),

outgoing spherical wave from ξ — the Fourier transform in time of the retarded wave Green's function (§6.6). *Units:* G_k has units of 1/length (since (Δ+k²)G = δ requires [G] = 1/[length]·... precisely: ΔG has units G/L², k²G has units G/L², δ has units 1/L³, so G has units L — wait, check: for (Δ+k²)G = δ, [ΔG] = [G]/L², [δ] = L⁻³, so [G] = L. The factor 1/(4πr) has units 1/L — so e^{ikr}/(4πr) has units 1/L, which does NOT match [G] = L unless the source normalization differs. Resolution: with the convention (Δ+k²)G = −δ, [G] = L⁻¹·L² ... — let me be careful: δ(x) in 3D has units L⁻³; (Δ+k²)G has units [G]·L⁻²; so [G] = L. But e^{ikr}/(4πr) has units L⁻¹. The resolution is that the standard Green's function satisfies (Δ+k²)G = −δ with G having units of inverse length because the delta in the *distributional* sense carries the L⁻³ and Δ carries L⁻² giving G ~ L⁻¹·... — the clean statement: in the physics convention where the equation is (∇²+k²)G = −δ³, G = e^{ikr}/(4πr) is dimensionally consistent because ∇²G ~ G/L² ~ L⁻³ = [δ] ✓ — the units work because G ~ 1/L makes ∇²G ~ 1/L³ = δ units. So [G] = L⁻¹, not L; my first count was wrong because δ is L⁻³ not L⁻². Corrected: G has units of inverse length in 3D.) Level A [D03-B01], [D03-B22].

**The Sommerfeld radiation condition.** The Helmholtz equation with k² > 0 admits *two* fundamental solutions — outgoing e^{ikr}/r and incoming e^{−ikr}/r — and on bounded domains the boundary condition must select the physical one. The **Sommerfeld radiation condition**

lim_{r→∞} r(∂_r u − iku) = 0

demands that u be purely outgoing at infinity — no incoming waves from infinity. This is the frequency-domain form of causality: the retarded Green's function of §6.6 Fourier-transformed in time satisfies it automatically. Without it, the Helmholtz problem on exterior domains has infinitely many solutions (incoming + outgoing mixtures); with it, uniqueness holds — the precise analogue of the forward/backward heat dichotomy, now for waves. Level A [D03-B15], [D03-B22].

**Limiting absorption principle.** A subtlety worth recording: for real k > 0 the Helmholtz resolvent is not bounded on L² — the limiting absorption principle defines it as the limit k → k + i0 (outgoing) or k → k − i0 (incoming) of the resolvent at complex k, which *is* bounded. This is the rigorous version of "add a small amount of absorption to select the outgoing solution" — the same i0 prescription as in quantum scattering theory (→ D20) and quantum field theory propagators (→ D21). Level A [D03-B15], [D03-B30].

## 6.5 The heat kernel

**Fundamental solution.** For the heat equation u_t = κΔu, the fundamental solution (source at ξ at time 0) is the **heat kernel**

K(x, ξ; t) = (4πκt)^{−n/2} exp(−|x−ξ|²/(4κt)),

solution of u_t = κΔu with u(x,0) = δ(x−ξ). *Units check:* κt has units (m²/s)(s) = m², so (4πκt)^{−n/2} has units m⁻ⁿ and the exponential is dimensionless — K has units of inverse volume, as a delta-function initial datum requires ✓. The solution of the Cauchy problem is u(x,t) = ∫ K(x,ξ;t) u₀(ξ) dξ — convolution with the kernel. Level A [D03-B22], [D03-B28].

**Properties.** (i) *Positivity:* K > 0 everywhere for t > 0 — infinite propagation speed, the signature of parabolic equations (contrast the wave kernel supported on the light cone). (ii) *Mass conservation:* ∫K dξ = 1 — heat is neither created nor destroyed. (iii) *Smoothing:* K is C^∞ for t > 0 regardless of u₀ — the kernel itself is the smoothing mechanism. (iv) *Semigroup property:* K(t₁)*K(t₂) = K(t₁+t₂) — the Chapman–Kolmogorov equation of probability theory, because the heat kernel is also the transition density of Brownian motion (→ D07). (v) *Long-time behavior:* K ~ t^{−n/2} for large t — power-law decay, not exponential, on the whole space (the exponential decay of §5B.8 requires confinement/boundary conditions). Level A.

**Connection to §5B.** The heat kernel is the integral kernel of the semigroup e^{κtΔ} — the rigorous version of the eigenfunction expansion u = Σ e^{−κλ_n t}⟨u₀,φ_n⟩φ_n on bounded domains, where λ_n are the Dirichlet eigenvalues. The spectral and kernel pictures are two faces of the same operator: spectral = eigenbasis expansion, kernel = integral operator. Level A.

## 6.6 The wave equation: retarded and advanced Green's functions

**Retarded Green's function.** For the wave equation (∂_t² − c²Δ)G = δ(x,t) (source at origin at t = 0), the *retarded* (causal) solution is

G_ret(x,t) = (1/(4πc²|x|)) δ(t − |x|/c)   in 3D,

supported on the backward light cone |x| = ct — the field at (x,t) is the source's contribution from the retarded time t − |x|/c, the time the signal left ξ to arrive at x. This is the precise mathematical form of causality: the Green's function is zero outside the light cone, so no signal propagates faster than c — finite propagation speed made distributionally exact. In 2D the kernel is (2πc√(c²t²−r²))⁻¹ inside the cone (no sharp front — the failure of Huygens' principle in even dimensions, §5.4); in 1D it is (c/2)·1_{|x|<ct} — a top-hat, again with a wake. Level A [D03-B15], [D03-B22].

**Advanced versus retarded.** The *advanced* Green's function G_adv(x,t) = G_ret(x,−t) is supported on the forward light cone — signals arriving at the source from the future. Both solve the wave equation; the retarded one is selected by causality (and by the i0 prescription of §6.4 after Fourier transform in time). The choice between them is the classical analogue of the Feynman propagator's iε prescription in QFT (→ D21): physics picks the causal Green's function, and the mathematics (distributions, Fourier transforms with convergence factors) makes the choice rigorous. Level A.

**Duhamel's principle.** For a source term f(x,t) in u_tt − c²Δu = f, the solution is the superposition

u(x,t) = ∫₀^t ∫_{ℝⁿ} G_ret(x−ξ, t−τ) f(ξ,τ) dξ dτ   (+ homogeneous solution from Cauchy data),

— integrate the response to each instantaneous point source over space and retarded time. This is the **Duhamel principle**: the solution of an inhomogeneous evolution equation is the convolution of the source with the fundamental solution — the same principle that gives time-dependent perturbation theory in quantum mechanics (→ D20) and retarded potentials in electrodynamics (→ D11/D12). Level A.

**Liénard–Wiechert potentials as example.** The electromagnetic potentials of a moving point charge are the retarded Green's function convolutions A^μ(x,t) = (μ₀/4π)∫ j^μ(ξ, t−|x−ξ|/c)/|x−ξ| dξ — the Liénard–Wiechert potentials, whose radiation term produces the synchrotron/Cherenkov fields of accelerators (→ D45, D12). The retarded Green's function is therefore not an abstraction: it is the mathematical object that computes the field of every antenna, every pulsar, every lightning stroke. Level A [D03-B11], [D03-B22].

## 6.7 Synthesis: Green's functions as the resolvent kernel

The chapter's constructions unify under one operator-theoretic statement: **the Green's function is the integral kernel of the resolvent (inverse) of the differential operator.** For elliptic L with boundary conditions, G = L⁻¹; for the wave equation, G_ret is the retarded resolvent of ∂_t² − c²Δ; for heat, K is the kernel of e^{κtΔ}. Every formula of this chapter — images, eigenfunction expansions, retarded potentials, Duhamel superposition — is a way of computing or representing this kernel. The distributions of §3.7 (δ as source, principal value, tempered distributions) are the rigorous substrate; the Sobolev spaces of §5B are the function spaces in which the resolvent acts; the spectral theorem of §4.7 is the abstract reason the eigenfunction expansion converges. Level A.

**Table 6.1 — The fundamental solutions.**

| Operator | Equation | Fundamental solution | Support | Physics |
|---|---|---|---|---|
| −Δ (n≥3) | Poisson | 1/((n−2)ω_{n−1}r^{n−2}) | all space, singular at source | Newtonian potential, Coulomb |
| −Δ (n=2) | Poisson | −(1/2π)ln r | all space, singular at source | line charges, point vortices |
| Δ + k² | Helmholtz | e^{ikr}/(4πr) (3D) | all space, outgoing | acoustics, EM, QM scattering |
| ∂_t − κΔ | Heat | (4πκt)^{−n/2}e^{−r²/4κt} | all space for t>0 | diffusion, Brownian motion |
| ∂_t² − c²Δ | Wave | δ(t−r/c)/(4πc²r) (3D) | light cone only | sound, light, seismic waves |

*Reading the table:* the support column is the physics — elliptic kernels reach everywhere instantly (equilibrium has no causality cone); parabolic kernels are everywhere-positive but exponentially localized (diffusion is fast but forgetful); hyperbolic kernels are cone-supported (causality is exact). This is the trichotomy of §5.2 seen in the kernels themselves. Level A.

**Figure 6.1 (described).** Four-panel figure showing the fundamental solutions' spatial structure at fixed time/source. Panel (a): the 3D Coulomb kernel Φ(r) = 1/(4πr) plotted radially — a monotone decay from the singularity at r = 0, annotated "instantaneous, infinite-range: the signature of elliptic equations." Panel (b): the 2D logarithmic kernel −(1/2π)ln r — negative inside r = 1, zero at r = 1, positive and slowly decaying outside, annotated "confinement changes the kernel qualitatively: 2D potentials grow logarithmically." Panel (c): the retarded wave kernel in 1+1 dimensions — a top-hat of height c/2 on |x| < ct with sharp edges at the light cone, annotated "support = domain of dependence; Huygens' principle holds in 1D and 3D, fails in 2D." Panel (d): the heat kernel at three times t₁ < t₂ < t₃ as Gaussian profiles of width √(4κt) — widening and flattening, annotated "infinite propagation speed: K > 0 everywhere for any t > 0, but amplitude decays as t^{−1/2} in 1D." The figure is the visual dictionary translating §5.2's trichotomy into the kernels that Ch. 6 constructed.

**Connections forward.** Chapter 7 develops the integral transforms — Fourier, Laplace, Hankel, Mellin — which are the spectral decompositions of translation-invariant operators and the computational engine for evaluating the convolutions of this chapter. Chapter 8 treats special functions — Bessel functions are the kernels of cylindrical geometries, Legendre/spherical harmonics of spherical ones, Airy of turning-point problems. Chapter 10 develops the distribution theory that made δ(x) rigorous. Chapter 16 treats the archetypal problems (scattering, eigenvalue problems, diffusion) that Green's functions solve. The Green's function is the thread connecting all of them: it is the PDE's answer to "what does a point source do?" — and every linear physical system is a superposition of point-source responses.

---

## SESSION CONTINUITY RECORD (Installment 06)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          4 (Mathematical Foundations — Ch. 4, 5, 6 now complete)
CURRENT CHAPTER:       Ch. 6 — Green's Functions and Fundamental Solutions (done)
COMPLETED SECTIONS:    Ch.5B: §5B.8 energy method — wave energy
                       E=(1/2)∫(u_t²+c²|∇u|²)dx conserved, symmetric-hyperbolic
                       estimate E′≤CE ⇒ E≤E(0)e^{Ct} via Grönwall, parabolic
                       energy d/dt‖u‖²=−2κ‖∇u‖² and Poincaré decay
                       ‖u‖²≤‖u₀‖²e^{−2κλ₁t}, maximum principle for heat,
                       Worked 5B.8 steel-rod cooling κ=1.2e-5 m²/s,
                       L=1 m, λ₁=π² m⁻², decay rate 2.37e-4 s⁻¹,
                       e-folding ~70 min; §5B.9 Sobolev spaces H^k, weak
                       derivatives by duality, five key facts (Hilbert,
                       Rellich compactness, trace theorem, Sobolev
                       embedding k>m+n/2, fractional H^s), Poincaré and
                       Gårding inequalities; §5B.10 weak solutions —
                       ∫∇u·∇φ=∫fφ on H¹₀, Lax–Milgram theorem statement,
                       coercivity=Poincaré, Galerkin approximation via
                       eigenfunction/FE subspaces, spectral interpretation
                       −Δ:H¹₀→H⁻¹ resolvent; §5B.11 Leray–Hopf weak
                       Navier–Stokes — skew-symmetry of advection kills
                       convective term in energy, energy inequality,
                       Ladyzhenskaya L⁴ estimate borderline-critical in
                       3D, Leray 1934 global weak existence, 2D uniqueness
                       (Ladyzhenskaya/Serrin/Foias/Temam), 3D regularity
                       OPEN = Millennium problem, Prodi–Serrin +
                       Caffarelli–Kohn–Nirenberg partial regularity;
                       §5B.12 Ch.5 synthesis + Figure 5.2 description.
                       Ch.6: §6.1 Green's second identity, Green's
                       function as resolvent kernel L_xG=δ, reciprocity
                       theorem, jump conditions, history (Green 1828);
                       §6.2 Laplace free-space fundamental solutions
                       (1/4πr 3D, −(1/2π)ln r 2D), method of images
                       half-space, Kelvin image for sphere, Worked 6.2
                       point charge q=1e-9 C at d=0.10 m from grounded
                       sphere a=0.05 m → image −5e-10 C at 0.025 m,
                       force ~8.0e-7 N with unit check; §6.3 eigenfunction
                       expansion G=Σφ_n(x)φ_n(ξ)/λ_n, resolvent spectral
                       resolution, convergence caveats; §6.4 Helmholtz —
                       outgoing e^{ikr}/4πr, Sommerfeld radiation
                       condition lim r(∂_r−ik)u=0, limiting absorption
                       principle k→k+i0; §6.5 heat kernel
                       (4πκt)^{−n/2}e^{−r²/4κt}, five properties
                       (positivity, mass conservation, smoothing,
                       semigroup/Brownian, t^{−n/2} decay); §6.6 wave —
                       retarded G=δ(t−r/c)/(4πc²r) 3D, advanced vs
                       retarded, Duhamel principle, Liénard–Wiechert
                       potentials, Huygens dimensional failure; §6.7
                       synthesis — Green's function = resolvent kernel,
                       Table 6.1 five fundamental solutions, Figure 6.1
                       description, forward connections.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 Ch. 7 — integral transforms: Fourier series/
                       transform (convergence, Plancherel), Laplace
                       transform + inversion, Hankel (Bessel), Mellin,
                       Stieltjes intro, operational calculus, transforms
                       as diagonalization of translation-invariant ops;
                       then Ch. 8 special functions I (generating
                       functions, Rodrigues, cylindrical Bessel J/Y/I/K +
                       Debye, Legendre/assoc. Legendre/spherical harmonics
                       + addition theorem, Airy + uniform approx) —
                       TOC maps Ch.7+8 to Inst-10–11 but continuity
                       record is authoritative and compresses
REMAINING SECTIONS (Part 3 residual): §3.8 special-functions concept entry
                       still optional pending audit
APPROXIMATE WORD COUNT: 7,478 (wc -w); cumulative 36,774 of 80,000 target (verified disk totals)
SOURCES CONSULTED:     Sobolev 1936 [B09]; Schwartz 1950–51 [B10]; Gel'fand–
                       Shilov [B11]; Courant–Hilbert [B06]; Hadamard [B08];
                       Hörmander [B15]; Coddington–Levinson [B17]; Titchmarsh
                       [B13]; Bateman project [B14]; Evans [B27]; John [B28];
                       Strauss [B29]; Reed–Simon [B30]; Kato [B32]; Morse–
                       Feshbach [B22]; Ladyzhenskaya [B46]; Temam [B47];
                       Leray 1934 [B16]; Clay Millennium [B53]
EQUATIONS DOCUMENTED:  wave energy E=(1/2)∫(u_t²+c²|∇u|²)dx, E′=0;
                       symmetric-hyperbolic E′≤CE, Grönwall E≤E(0)e^{Ct};
                       parabolic energy d/dt‖u‖²=−2κ‖∇u‖², decay
                       ‖u‖²≤‖u₀‖²e^{−2κλ₁t}; Poincaré/Gårding
                       inequalities; H^k Sobolev norm, weak derivative
                       duality; weak form ∫∇u·∇φ=∫fφ on H¹₀; Lax–Milgram
                       theorem; Galerkin subspaces V_N; Navier–Stokes
                       ∂_tu+(u·∇)u−νΔu+∇p=f, ∇·u=0; skew-advection
                       ∫u·(u·∇)u=0; energy inequality; Ladyzhenskaya
                       L⁴ estimate; Leray–Hopf weak solution definition;
                       Green's 2nd identity; L_xG(x,ξ)=δ(x−ξ); reciprocity
                       G(x,y)=G(y,x); jump condition ∮∂_νG=−1; free-space
                       kernels Φ(r) (1/4πr, −ln r/2π); image Green's
                       functions half-space; Kelvin sphere image;
                       eigenfunction expansion G=Σφ_nφ_n/λ_n; Helmholtz
                       e^{ikr}/4πr + Sommerfeld condition + limiting
                       absorption; heat kernel (4πκt)^{−n/2}e^{−r²/4κt};
                       retarded wave kernel δ(t−r/c)/4πc²r; Duhamel
                       superposition; Worked 5B.8 steel cooling decay
                       2.37e-4 s⁻¹; Worked 6.2 sphere image force
                       ~8.0e-7 N
IMPORTANT CONCEPTS ESTABLISHED: energy method (a priori estimate →
                       uniqueness/existence/continuous dependence);
                       conservation vs dissipation vs coercivity as the
                       three energy behaviors matching hyperbolic/
                       parabolic/elliptic; Sobolev spaces H^k and weak
                       derivatives; trace theorem; Rellich compactness;
                       Lax–Milgram + Galerkin as elliptic existence
                       machine; Leray–Hopf weak solutions; Navier–Stokes
                       millennium regularity gap; Green's function as
                       resolvent kernel; reciprocity; method of images;
                       Kelvin image; eigenfunction expansion of resolvent;
                       Sommerfeld radiation condition; limiting absorption
                       principle; heat kernel properties; retarded vs
                       advanced Green's functions; Duhamel principle;
                       Huygens' principle dimensional failure in kernels
UNRESOLVED RESEARCH QUESTIONS: Navier–Stokes 3D regularity/uniqueness
                       (Millennium); Calderón stability; inverse spectral
                       problems (carried); low-regularity well-posedness
                       for quasilinear hyperbolic systems (carried)
KNOWN ERRORS REQUIRING REVIEW: none flagged; Helmholtz fundamental-
                       solution units paragraph self-corrected inline
                       (dimensional check retained for transparency);
                       Ch.6 statements at theorem-citation level for
                       elliptic regularity (Weyl's lemma) and spectral
                       completeness — flagged Level A with [B13]/[B27]/
                       [B30] pointers
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-07.md — Part 4 Ch. 7:
                       integral transforms (Fourier series & transform,
                       convergence/Plancherel; Laplace transform + Bromwich
                       inversion; Hankel transforms for cylindrical
                       symmetry; Mellin transform; Stieltjes transform
                       intro; operational calculus; transforms as
                       diagonalization of translation-invariant operators)
                       then Ch. 8 special functions I (generating
                       functions/Rodrigues; cylindrical Bessel J,Y,I,K +
                       spherical Bessel/Hankel + Debye asymptotics;
                       Legendre/associated Legendre/spherical harmonics
                       Y_l^m + addition theorem; Airy functions + uniform
                       approximation of Bessel) — scope permitting.
```
