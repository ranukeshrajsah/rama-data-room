---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "5,158 (wc -w, this installment; cumulative ~21,6xx)"
completion_status: "IN PROGRESS — Installment 4 of ~30 (see continuity record)"
academic_level: Graduate
prerequisite_knowledge: "Advanced calculus, linear algebra, basic ODEs/PDEs, complex analysis"
primary_subjects: "PDE theory, special functions, asymptotics, distributions, operator theory, Lie theory, differential geometry, calculus of variations, integrable systems, inverse problems"
related_domains: "PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D42, PHYS-D49"
mathematical_requirements: "Multivariable calculus, ODE/PDE theory, complex analysis, linear algebra, functional analysis"
experimental_requirements: "None (methods discipline)"
primary_sources: "Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93; Courant–Hilbert 1924–37; Sobolev 1936; Schwartz 1950–51; Hörmander 1983–85; Leray 1934"
secondary_sources: "Arfken–Weber–Harris; Bender–Orszag; Olver 1974; Evans; Reed–Simon; Varadarajan; Frankel; Nakahara; DLMF"
known_limitations: "Installments 5–30 pending; Part 3 residual (§3.8 special functions at concept level if audit requires); Part 4 Ch. 4 at proof level; Ch. 5–13 pending"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      5,158 (wc -w, this installment; cumulative ~21,6xx)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate
PREREQUISITE KNOWLEDGE: Advanced calculus, linear algebra, basic ODEs/PDEs, complex analysis
PRIMARY SUBJECTS:       PDE theory, special functions, asymptotics, distributions, operator theory, Lie theory, differential geometry, calculus of variations, integrable systems, inverse problems
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Multivariable calculus, ODE/PDE theory, complex analysis, linear algebra, functional analysis
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES:        Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93; Courant–Hilbert 1924–37; Sobolev 1936; Schwartz 1950–51; Hörmander 1983–85; Leray 1934
SECONDARY SOURCES:      Arfken–Weber–Harris; Bender–Orszag; Olver 1974; Evans; Reed–Simon; Varadarajan; Frankel; Nakahara; DLMF
KNOWN LIMITATIONS:      Installments 5–30 pending; Part 3 residual (§3.8 special functions at concept level if audit requires); Part 4 Ch. 4 at proof level; Ch. 5–13 pending
NEXT INSTALLMENT:       PHYS-D03-Inst-05.md (continuation of Part 4 Ch. 4: Weyl theory details if needed, unbounded spectral theorem consequences, then transition to Ch. 5 — PDE classification, characteristics, Cauchy problem)
```

**Installment:** 04 · **Parts covered:** Part 4 Ch. 4 (first half) — ODE existence/uniqueness, linear systems, singular points and Frobenius, asymptotic behavior, Sturm–Liouville at proof level, Weyl limit-point/limit-circle, spectral theorem for compact/self-adjoint operators · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7.

**Editorial note on method.** Installment 03 delivered Part 3's formal development at concept level; §3.6 stated the spectral theorem and Sturm–Liouville theory without proofs. This installment opens Part 4 and supplies the proofs that statement-level treatment deferred: Picard iteration and Grönwall estimates, the Liouville/Abel identity, the Frobenius recurrence for the Bessel equation, Lagrange/Green identities, the reality–orthogonality argument for Sturm–Liouville eigenvalues, and the compact-operator spectral theorem. Weyl's limit-point/limit-circle theory and the unbounded self-adjoint spectral theorem are stated at the level needed to read Chapters 5–19; full functional-analytic machinery is deferred to Ch. 10. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

## Chapter 4 — Ordinary Differential Equations, Sturm–Liouville Theory, and the Spectral Theorem

The differential equations of physics fall into two classes by *independent variable count*: equations involving one variable (ordinary differential equations, ODEs) and equations involving several (partial differential equations, PDEs). This chapter treats the ODE class at proof level and extracts from it the spectral theory that every linear PDE problem inherits upon separation of variables. The organizing principle is that an ODE IVP is the simplest instance of a Hadamard well-posed problem (§3.2), and a Sturm–Liouville eigenvalue problem is the simplest instance of the spectral theorem (§3.6).

## 4.1 First-order systems and the Picard–Lindelöf theorem

**Definitions.** An *n-dimensional first-order ODE system* has the form

**y**′(t) = **f**(t, **y**),   **y**(t₀) = **y**₀,   **f**: D ⊂ ℝ × ℝⁿ → ℝⁿ,

where **y** = (y₁, …, y_n). A *solution* on an interval I is a C¹ function **y**: I → ℝⁿ satisfying both the equation and the initial condition at every t ∈ I. The initial condition makes the problem an IVP in the sense of §3.1.1.

**Lipschitz condition.** **f** is *Lipschitz in **y** with constant L* on a set D if

‖**f**(t, **y**₁) − **f**(t, **y**₂)‖ ≤ L ‖**y**₁ − **y**₂‖

for all (t, **y**₁), (t, **y**₂) ∈ D. Lipschitz continuity is weaker than differentiability in **y** (it holds for ‖·‖-Lipschitz but nondifferentiable f) but strong enough for uniqueness. A sufficient condition: f continuous on D and ∂f/∂y bounded on D.

**Theorem 4.1 (Picard–Lindelöf / Cauchy–Lipschitz).** Let D be a closed rectangle |t − t₀| ≤ a, ‖**y** − **y**₀‖ ≤ b, on which **f** is continuous and Lipschitz in **y** with constant L, and suppose ‖**f**‖ ≤ M on D. Then there exists h > 0 with h ≤ min(a, b/M) such that the IVP has a unique solution on |t − t₀| ≤ h, given by the limit of Picard iterates.

*Proof sketch (the standard argument, Level A).* Define the Picard operator

(P**y**)(t) = **y**₀ + ∫_{t₀}^{t} **f**(s, **y**(s)) ds.

A fixed point of P is exactly a solution. On the closed ball of continuous functions with sup norm ≤ b over |t − t₀| ≤ h, P maps into itself (since ‖(P**y**)(t) − **y**₀‖ ≤ Mh ≤ b) and is a contraction:

‖P**y**₁ − P**y**₂‖_∞ ≤ L h ‖**y**₁ − **y**₂‖_∞,

which contracts when Lh < 1. Banach's fixed-point theorem gives existence and uniqueness of the fixed point, hence of the solution. Choosing h < min(a, b/M, 1/L) satisfies all requirements. For uniqueness *without* the contraction interval: if **y**₁, **y**₂ are two solutions on a common interval, their difference satisfies ‖**y**₁(t) − **y**₂(t)‖ ≤ L ∫_{t₀}^t ‖**y**₁ − **y**₂‖ ds, and **Grönwall's inequality** — if u(t) ≤ C + L∫u then u(t) ≤ Ce^{L|t−t₀|} — forces **y**₁ = **y**₂. Grönwall is the engine behind essentially every continuous-dependence estimate in the theory [D03-B17]. ∎

**Maximal interval and continuation.** The local solution extends uniquely to a maximal open interval (α, ω) of existence. If ω < ∞, the solution must leave every compact subset of D — the standard sufficient blow-up criterion: a solution that stays in a compact set where f is bounded extends past any finite time. *Physical meaning:* finite-time blow-up is a property of the equation's maximal interval, not a failure of the theorem — the math correctly predicts that no global solution exists.

**Worked example 4.1 — finite-time blow-up vs. global existence.** (i) *Nonlinear:* y′ = y², y(0) = y₀ > 0. Separation of variables gives −1/y = t + C; with y(0) = 1, y(t) = 1/(1 − t), defined on the maximal interval (−∞, 1): as t → 1⁻, y → ∞ and the solution leaves every compact set — ω = 1 exactly as the criterion predicts. (ii) *Linear:* y′ = λy has f globally Lipschitz (L = λ) and the solution y = y₀ e^{λt} exists for all t. The contrast is structural: linear growth is sub-exponential compared with quadratic self-amplification; nonlinear ODEs can and do have finite-time singularities — a fact that recurs in PDEs (Navier–Stokes regularity is precisely the question of whether solutions stay regular, Ch. 5; → D49 for soliton counterexamples that stay regular forever). (iii) *Dependence on data:* for y′ = λy the solution map y₀ ↦ y₀ e^{λt} has Lipschitz constant e^{λt} — continuous dependence holds on every finite interval but the constant grows exponentially; this is the ODE shadow of the ill-posedness analysis of §3.2.

**Continuous dependence.** More generally, if f is Lipschitz in **y** uniformly in t and in a parameter μ, then solutions depend continuously on initial data and parameters on their common interval of existence — Grönwall applied to the difference of two solutions. This is what makes ODE IVPs Hadamard well-posed (§3.2) *on their maximal intervals*: existence and uniqueness are Theorem 4.1; continuous dependence is the same estimate. Level A.

## 4.2 Linear ODE systems: fundamental matrices and the Liouville formula

Restrict to the linear inhomogeneous system

**y**′ = A(t) **y** + **b**(t),   **y**(t₀) = **y**₀,

with A(t) an n×n matrix and **b**(t) a vector, both continuous on an interval I containing t₀.

**Fundamental matrix.** A *fundamental matrix* Φ(t) is an n×n matrix solution of Φ′ = A(t)Φ with det Φ(t₀) ≠ 0 (equivalently det Φ(t) ≠ 0 for all t). Its columns are n linearly independent solutions; the general solution of the homogeneous equation is **y**(t) = Φ(t)**c**, and variation of parameters gives the inhomogeneous solution **y**(t) = Φ(t)[**y**₀ + ∫_{t₀}^t Φ⁻¹(s)**b**(s) ds]. Existence of Φ on all of I follows from Theorem 4.1 applied column by column with n different initial conditions (the standard basis).

**Liouville's formula (Abel's identity).** For W(t) = det Φ(t),

W′(t) = tr A(t) · W(t),   hence   W(t) = W(t₀) exp( ∫_{t₀}^t tr A(s) ds ).

*Derivation:* Jacobi's formula d/dt det Φ = det Φ · tr(Φ⁻¹ Φ′) = det Φ · tr(Φ⁻¹ A Φ) = det Φ · tr A, using cyclicity of trace. Since W(t₀) = 1 for the normalized fundamental matrix, W never vanishes — a *proof* that linear independence of solutions is preserved, and that the Wronskian of n solutions vanishes identically iff they are dependent. For a scalar nth-order equation reduced to a first-order system, tr A = −p_{n−1} (the coefficient of the (n−1)th derivative), recovering Abel's identity for the scalar Wronskian: W′ + p_{n−1} W = 0. Level A; proofs in [D03-B12], [D03-B17].

**Constant coefficients.** When A is constant, the fundamental matrix is the matrix exponential e^{A(t−t₀)} = Σ_k A^k (t−t₀)^k/k! — the series converges absolutely for all t because ‖A^k‖ ≤ ‖A‖^k. In a basis putting A in Jordan form, solutions are exponentials e^{λt} times polynomials in t for each eigenvalue λ; the *asymptotic stability* of **y**′ = A**y** is governed by the spectrum: all Re λ < 0 ⇒ **y**(t) → 0 exponentially; any Re λ > 0 ⇒ generically unbounded; purely imaginary eigenvalues give oscillation or secular growth from Jordan blocks. This eigenvalue criterion is the finite-dimensional shadow of the spectral theory of §4.7 — and of normal-mode analysis everywhere in physics.

## 4.3 Singular points and the Frobenius method

**Ordinary vs. singular points.** Write a second-order linear ODE in normalized form

w″(z) + P(z) w′(z) + Q(z) w(z) = 0.

A point z₀ is *ordinary* if P and Q are analytic at z₀; there the Cauchy–Kovalevskaya theorem for ODEs guarantees a unique pair of analytic solutions with prescribed w(z₀), w′(z₀) — power series converge in the largest disk free of singularities. A point where P or Q fails to be analytic is *singular*.

**Regular (Fuchsian) singular points.** z₀ is a *regular singular point* if (z − z₀)P(z) and (z − z₀)²Q(z) are analytic at z₀ — equivalently the equation can be written

(z − z₀)² w″ + (z − z₀) p(z) w′ + q(z) w = 0,   p, q analytic at z₀.

The order of the pole is *exactly one less* than the order of the derivative it multiplies: the singularity is mild enough that solutions have at worst algebraic (power-law) or logarithmic behavior. Points where the pole order is higher are *irregular singular points*; there solutions can have essential singularities and the theory of §4.4 (asymptotics) replaces series methods. Ince [D03-B12] and Whittaker–Watson [D03-B07] give the classical taxonomy.

**Indicial equation and Frobenius solutions.** Seek solutions of the form

w(z) = (z − z₀)^r Σ_{k=0}^∞ a_k (z − z₀)^k,   a₀ ≠ 0.

Substitution into the normalized equation and matching the lowest power of (z − z₀) gives the *indicial equation*

r(r − 1) + p(z₀) r + q(z₀) = 0,

whose two roots r₁, r₂ determine the leading behavior. When the roots do not differ by an integer, each yields a convergent Frobenius series; the recurrence for the coefficients follows by matching powers of (z − z₀). When r₁ − r₂ ∈ ℤ, the smaller root may fail to produce an independent series solution, and a logarithmic term appears — the second solution has the form w₂ = C w₁ ln(z − z₀) + (z − z₀)^{r₂} Σ b_k (z − z₀)^k, with C possibly zero. This is the algebraic origin of the logarithms that populate special-function theory (Bessel Y_ν, Legendre Q_ℓ, etc.).

**Worked example 4.2 — the Bessel equation.** The equation

z² w″ + z w′ + (z² − ν²) w = 0

has a regular singular point at z = 0 (p = 1, q = z² − ν² in the canonical form) and an irregular singular point at z = ∞. Indicial equation: r² − ν² = 0, so r = ±ν. For r = ν the recurrence obtained by matching coefficients of z^{ν+k} is

[(ν + k)² − ν²] a_k + a_{k−2} = 0   ⟹   a_{2m} = −a_{2m−2} / [4m(m + ν)],  a_{odd} = 0,

starting from a₀ = 1/(2^ν Γ(ν+1)) for normalization. Iterating,

w(z) = J_ν(z) = (z/2)^ν Σ_{m=0}^∞ (−1)^m (z²/4)^m / [m! Γ(m + ν + 1)],

the Bessel function of the first kind — an *entire* function for every ν (the series converges for all z by the ratio test, Level A; [D03-B51]). The second solution for noninteger ν is J_{−ν}; for integer ν the roots differ by 2ν ∈ ℤ and the second solution is Y_ν, containing a ln z term — the logarithmic case in action. For ν = 0 explicitly, reduction of order on w₂ = w₁ ∫ dz/(z w₁²) generates the ln z term since w₁² has a double zero in the denominator of the integrand. *Physical meaning:* z = 0 is where cylindrical symmetry degenerates — the singular point encodes the coordinate singularity of polar coordinates, and the two solutions correspond to finite (J_ν) and singular (Y_ν) behavior at the axis; physical problems on domains containing the axis select J_ν by regularity — boundary conditions doing spectral work again (§3.4, §4.5). *Connection:* the Bessel equation is the radial part of the Helmholtz/Laplace equation in cylindrical coordinates — separation of variables in Ch. 5 produces exactly such equations.

## 4.4 Asymptotic behavior of ODE solutions

Near a singular point, *asymptotic* (rather than convergent) methods take over. For the Liouville normal form w″ + Q(z) w = 0 with Q large or slowly varying, the WKB ansatz w ~ exp(±i∫√Q dz) was derived at statement level in §3.11.2; the ODE theorems now available (Olver [D03-B24], Bender–Orszag [D03-B23]) make it precise:

- On intervals where Q(z) > 0 and |Q′/Q^{3/2}| ≪ 1 (slow variation relative to local wavelength), the WKB solutions approximate the true solutions with *relative* error O(ε) — controlled, not merely formal.
- Near a *turning point* where Q(z₀) = 0, the WKB approximation diverges; the uniform approximation replaces it by Airy functions Ai, Bi — the local model w″ = z w whose solutions have the essential asymptotics e^{±(2/3)z^{3/2}}. This is why Airy functions appear wherever a classically forbidden region meets an allowed one (tunneling, rainbow caustics, whispering-gallery modes → D14, D20).
- In the complex plane, solutions are recessive (exponentially small) in some sectors and dominant in others; the *Stokes phenomenon* (§3.11.3) governs where the recessive solution is uniquely determined by its asymptotic condition and where exponentially small ambiguities switch on.

The ODE-level summary: *regular singular points* → Frobenius/power methods (convergent, global connection via monodromy §3.11.4); *irregular singular points and turning points* → asymptotic methods (local, sector-dependent, Stokes data required). This dichotomy reappears verbatim in special-function theory (Ch. 8) and in the semiclassical limit of quantum mechanics (→ D20).

## 4.5 Sturm–Liouville theory: the eigenvalue problem at proof level

§3.6 stated the spectral picture; here are the proofs.

**The operator.** On a bounded interval [a, b], let p, q, w be real-valued with p, w > 0 and q continuous (p continuously differentiable suffices for the classical form). The Sturm–Liouville expression is

Lu = − d/dx [ p(x) du/dx ] + q(x) u,

acting on functions u satisfying *separated self-adjoint boundary conditions*

α₁ u(a) + β₁ u′(a) = 0,   α₂ u(b) + β₂ u′(b) = 0,   (α_j, β_j) ≠ (0, 0).

The eigenvalue problem is Lu = λ w(x) u, where λ is the spectral parameter and w(x) > 0 the weight (usually w ≡ 1). *Physical meaning:* p is stiffness/tension, q the potential, w the mass density, λ the squared frequency or energy — the normal-mode equation of every one-dimensional wave, vibration, or quantum problem.

**Lagrange's identity.** For smooth u, v,

v Lu − u Lv = − d/dx [ p (v u′ − u v′) ],

verified by expanding the derivatives and canceling. Integrating over [a, b] gives *Green's identity*

∫_a^b (v Lu − u Lv) dx = [ p (v u′ − u v′) ]_a^b.

For separated self-adjoint boundary conditions the boundary form vanishes (Dirichlet kills u; Neumann kills u′; Robin combinations cancel by the condition itself), so

∫_a^b v̄ Lu dx = ∫_a^b (Lv̄) u dx —
the operator is *symmetric* on its domain. Level A; [D03-B13], [D03-B17].

**Reality and orthogonality of eigenvalues.** Suppose Lu = λ w(x) u and Lv = μ w(x) v, with eigenfunctions u, v. Since the coefficients are real, L v̄ = μ̄ w v̄. Apply Green's identity to the pair (u, v̄):

∫_a^b v̄ Lu dx = λ ∫_a^b w u v̄ dx,   and   ∫_a^b (Lv̄) u dx = μ̄ ∫_a^b w v̄ u dx.

Symmetry of L equates the left-hand sides, so (λ − μ̄) ∫_a^b w u v̄ dx = 0.

Taking u = v: (λ − λ̄) ∫ w |u|² dx = 0; since w > 0 and u ≠ 0, the integral is positive, hence λ = λ̄ — **all eigenvalues are real**. Taking u ≠ v: ∫ w u v̄ = 0 — **eigenfunctions for distinct eigenvalues are orthogonal** in L²_w(a, b). Both results are Level A theorems, and they are exactly the physics statement that normal-mode frequencies are real and modes are independent.

**Existence, simplicity, and ordering.** On a bounded interval with separated self-adjoint conditions there is an infinite sequence λ₁ < λ₂ < ⋯ → ∞ of simple eigenvalues with eigenfunctions φ_n forming a complete orthonormal set in L²_w. The clean modern proof routes through §4.7: the resolvent (L − z)⁻¹ is a compact self-adjoint operator on L²_w, so its eigenvalues μ_n = 1/(λ_n − z) accumulate only at 0, forcing λ_n → ∞; simplicity follows because a second independent solution of (L − λ)u = 0 cannot satisfy two separated boundary conditions simultaneously (its boundary values are linked by a 2×2 determinant condition — the Wronskian argument). Completeness is then the spectral theorem of §4.7 applied to the self-adjoint realization. Classical proofs via oscillation theory (Sturm, Liouville) predate functional analysis [D03-B13].

**Oscillation theorems.** Two statements organize the nodal structure:

- **Sturm comparison theorem:** if q₁ ≤ q₂ and u₁, u₂ solve (Lu₁) = λ₁ w u₁, (Lu₂) = λ₂ w u₂ with λ₂ > λ₁, then between any two zeros of u₁ there is a zero of u₂ — higher eigenvalues oscillate faster.
- **Sturm–Liouville oscillation theorem:** the nth eigenfunction φ_n has exactly n − 1 zeros in (a, b), and zeros of consecutive eigenfunctions interlace.

*Physical meaning:* the number of interior nodes counts the overtone — the fundamental has none, the first overtone one, etc. This is the mathematical content of why a vibrating string's harmonics have n − 1 nodes. Level A.

**Eigenfunction expansions.** Completeness means every f ∈ L²_w expands as f = Σ_n c_n φ_n with c_n = ∫_a^b w f φ̄_n dx / ∫_a^b w |φ_n|² dx, convergent in norm with Parseval's identity ‖f‖² = Σ |c_n|²‖φ_n‖². Convergence is in L²_w; pointwise convergence requires additional smoothness (Dini conditions) — a distinction that matters when eigenfunction expansions are differentiated term by term (justified only under hypotheses, → D42 numerics).

**Worked example 4.3 — the vibrating string, end to end.** Take u_tt = c² u_xx on 0 < x < L, fixed ends u(0,t) = u(L,t) = 0, c = √(T/μ) the wave speed (T tension in newtons, μ mass per unit length in kg/m). Separation u = X(x)T(t) gives X″ + λX = 0, T̈ + c²λT = 0 — a Sturm–Liouville problem with p = 1, q = 0, w = 1. Dirichlet conditions at both ends: X(0) = X(L) = 0 forces λ = (nπ/L)², n = 1, 2, …, and X_n = sin(nπx/L). The temporal equation gives T_n = A_n cos(ω_n t) + B_n sin(ω_n t) with ω_n = c nπ/L — the harmonic series, equally spaced in frequency because the spectrum of −d²/dx² on [0,L] is quadratic in n. General solution:

u(x, t) = Σ_{n=1}^∞ sin(nπx/L) [A_n cos(nπct/L) + B_n sin(nπct/L)],

with A_n = (2/L)∫_0^L u(x,0) sin(nπx/L) dx, B_n = (2L/(nπc))∫_0^L u_t(x,0) sin(nπx/L) dx — the Fourier sine series, i.e., the Sturm–Liouville eigenfunction expansion applied to initial data. *Checks:* φ_n has n − 1 interior zeros ✓; orthogonality ∫_0^L sin(mπx/L) sin(nπx/L) dx = (L/2)δ_{mn} is the orthogonality theorem in action; Parseval gives energy conservation Σ |coefficients|² conserved in time because each mode's energy is constant. *Reconciliation with §3.6:* this is the same operator −d²/dx² with Dirichlet conditions whose spectrum was stated in Inst-03; here the spectrum, eigenfunctions, expansion coefficients, and node counts are *derived*, and the physics interpretation (string harmonics) is attached. Level A throughout.

## 4.6 Weyl's limit-point / limit-circle theory (statement level)

On a bounded interval the spectral problem is settled. On a *half-line* or the whole line — the generic situation for scattering and bound-state problems — an endpoint may be *singular* (the interval is unbounded, or p or w degenerates). Weyl's alternative [D03-B13], [D03-B30] classifies each singular endpoint:

- **Limit-circle (LC) case:** for some (equivalently every) nonreal λ, *all* solutions of (L − λw)u = 0 lie in L²_w near the endpoint. The endpoint behaves like a finite interval: a boundary condition must be imposed there, and the choice produces a one-parameter family of self-adjoint extensions with different spectra.
- **Limit-point (LP) case:** exactly one solution (up to scale) is in L²_w near the endpoint. No boundary condition can or need be imposed — the decay condition is already built in; the minimal operator is essentially self-adjoint at that end.

Consequences (Level A statements; proofs in [D03-B13], [D03-B30]): if both endpoints are LP, the Sturm–Liouville operator on the maximal domain is essentially self-adjoint with no boundary conditions at the singular ends; if an endpoint is LC, a boundary condition there is spectral data. **Discreteness criterion:** LP at both ends *plus* a confining potential (the resolvent compact) gives purely discrete spectrum — this is why the harmonic oscillator on ℝ has discrete levels while the free particle on ℝ has continuous spectrum: same operator −d²/dx², different potential, different Weyl classification at infinity. The *Friedrichs extension* selects a distinguished self-adjoint realization in the LC case, corresponding to the finite-energy (Dirichlet-like) boundary condition. *Physical meaning:* "what boundary condition at infinity?" is not a convention — it is forced by normalizability in the LP case and by the energy space in the LC case; quantum mechanics' decay-at-infinity condition is precisely the LP requirement (→ D20). For Bessel-type equations −u″ + (ν² − 1/4)/x² u on (0, ∞), the endpoint 0 is LC for |ν| < 1 and LP otherwise — the mathematical reason half-integer Bessel indices appear wherever regularity at the origin is imposed.

## 4.7 The spectral theorem: compact and self-adjoint operators

§3.6 stated the spectral theorem for unbounded self-adjoint operators. The proof architecture begins with the bounded case, where everything is elementary.

**Setup.** A *Hilbert space* H is a complete inner-product space (for L² spaces, completeness is the Riesz–Fischer theorem). For a bounded linear operator A: H → H, the *adjoint* A* is defined by ⟨Ax, y⟩ = ⟨x, A*y⟩; A is *self-adjoint* if A = A* (for unbounded operators the definition is A ⊆ A* with domain conditions — deferred to Ch. 10). A is *compact* if it maps bounded sets to sets with compact closure.

**Theorem 4.2 (spectral theorem for compact self-adjoint operators).** Let A: H → H be compact and self-adjoint. Then σ(A) ⊂ ℝ; every nonzero eigenvalue has finite multiplicity; eigenvalues can accumulate only at 0; and there is an orthonormal basis {e_n} of (ker A)⊥ with

A x = Σ_n λ_n ⟨x, e_n⟩ e_n,   the series converging in norm.

*Proof sketch (Level A).* Since ‖A‖ = sup_{‖x‖=1} |⟨Ax, x⟩| (self-adjointness makes the numerical range real and attains its sup), ±‖A‖ are eigenvalues whenever A ≠ 0 — the Rayleigh quotient attains its maximum on the unit sphere because compactness makes the unit sphere's image precompact. Deflating: restrict A to (ker(A ∓ ‖A‖))⊥ and repeat; the eigenvalues decrease in modulus, each with finite multiplicity (an infinite orthonormal set in the range of a compact operator would have no convergent subsequence — contradiction), accumulating only at 0. Completeness of {e_n} in (ker A)⊥ follows because the residual A − Σλ_n⟨·,e_n⟩e_n is compact, self-adjoint, and has no eigenvalues, hence is zero. ∎ [D03-B30], [D03-B31]

**Unbounded self-adjoint operators.** For an unbounded self-adjoint operator A (e.g., −d²/dx² on L²), the spectral theorem takes the projection-valued-measure form stated in §3.6: A = ∫_ℝ λ dE(λ) with E a resolution of the identity. The consequences used throughout physics: the spectrum σ(A) is real; eigenvectors for distinct eigenvalues are orthogonal; and by **Stone's theorem**, −iA generates a strongly continuous unitary group U(t) = e^{−itA} — the rigorous content of "quantum time evolution is unitary" and of energy conservation in wave problems (the wave equation's energy is the quadratic form of a self-adjoint operator). The resolvent (A − z)⁻¹ exists and is bounded on the resolvent set ℂ ∖ σ(A); for Sturm–Liouville operators it is an integral operator with the Green's function as kernel — the operator-theoretic origin of Green's functions (§3.5) [D03-B30].

**Min-max principle (statement).** The nth eigenvalue of a lower-semibounded self-adjoint operator bounded below is

λ_n = min over n-dimensional subspaces F ⊂ dom(A) of max_{x ∈ F, ‖x‖=1} ⟨Ax, x⟩ —

the Rayleigh–Ritz variational characterization. It is the rigorous foundation of every numerical eigenvalue method (finite elements, basis-set quantum chemistry → D26, D42) and of perturbation estimates (Kato [D03-B32]).

**Worked example 4.4 — Sturm–Liouville completeness via compactness.** Return to L = −d²/dx² on [0, π] with Dirichlet conditions. Its resolvent R_z = (L − z)⁻¹ for z ∉ σ(L) is given by the Green's function

G_z(x, ξ) = [sin(√z x_<) sin(√z(π − x_>))] / [√z sin(√z π)],   x_</x_> = min/max(x, ξ),

an explicit continuous kernel on the compact square [0,π]² — hence a *compact* operator on L²[0,π] by the standard theorem that continuous kernels on compact domains define compact operators. Self-adjointness of R_z (it is the resolvent of a self-adjoint operator) plus Theorem 4.2 gives: eigenvalues of R_z are 1/(λ_n − z), real, accumulating only at 0 — so the λ_n are real, → ∞, finite multiplicity — and the eigenfunctions {sin(nx)} form a complete orthonormal basis of L²[0,π]. This is the *proof* of Fourier-series completeness as a spectral theorem — the deepest justification of the most-used expansion in physics. The same argument works verbatim for every regular Sturm–Liouville problem (Level A; Titchmarsh [D03-B13], Reed–Simon [D03-B30]).

## 4.8 Synthesis: what Chapter 4 establishes

The ODE chapter supplies the three pillars on which all of Part 4 rests: (i) **well-posedness** — Picard–Lindelöf + Grönwall prove ODE IVPs are Hadamard well-posed on their maximal intervals, with blow-up criteria and continuous dependence; (ii) **solution structure** — fundamental matrices, Liouville's formula, matrix exponentials organize linear systems, while Frobenius theory and asymptotics organize solutions near singular points; (iii) **spectral theory** — Sturm–Liouville problems at proof level, Weyl's classification of singular endpoints, and the compact/self-adjoint spectral theorem together prove reality, orthogonality, completeness, and node-counting for every separated self-adjoint eigenvalue problem, with the min-max principle and resolvent-as-Green's-function connecting to numerics and to Ch. 6.

**Figure 4.1 (described).** Nodal structure of the Sturm–Liouville eigenfunctions on [0, π]: three panels showing φ₁(x) = sin x, φ₂(x) = sin 2x, φ₃(x) = sin 3x as curves over the interval, with interior zeros marked by dots — φ₁ has none, φ₂ one at x = π/2, φ₃ two at x = π/3 and 2π/3. Caption: "Sturm's oscillation theorem in action — the nth eigenfunction has exactly n − 1 interior zeros, and zeros of consecutive eigenfunctions interlace; the node count is the overtone index of the vibrating string of §4.5."

**Connections forward.** Chapter 5 lifts the same classification (elliptic/hyperbolic/parabolic) and well-posedness questions to PDEs; separation of variables turns every PDE problem into the ODE spectral problems treated here (Bessel, Legendre, Mathieu equations — Ch. 8); Ch. 10 supplies the full functional-analytic proofs deferred here; Ch. 19 develops inverse spectral problems, where the eigenvalues themselves are the data.

---

## SESSION CONTINUITY RECORD (Installment 04)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          4 (Mathematical Foundations — Ch. 4 first half)
CURRENT CHAPTER:       Ch. 4 — ODEs, Sturm–Liouville, spectral theorem
COMPLETED SECTIONS:    §4.1 Picard–Lindelöf (statement + proof sketch),
                       Lipschitz condition, maximal interval, blow-up
                       criterion, continuous dependence, Grönwall;
                       Worked 4.1 (y′=y² blow-up vs y′=λy global);
                       §4.2 linear systems — fundamental matrix,
                       variation of parameters, Liouville/Abel formula
                       with Jacobi-formula derivation, matrix
                       exponential, stability criterion; §4.3 ordinary/
                       singular/regular-singular points, indicial
                       equation, Frobenius recurrence incl. integer-
                       difference log case; Worked 4.2 full Bessel
                       derivation J_ν series + Y_ν log case;
                       §4.4 asymptotic behavior — WKB error control,
                       Airy turning-point uniform approx, Stokes/
                       recessive-dominant; §4.5 Sturm–Liouville at
                       proof level — Lagrange/Green identities,
                       reality+orthogonality proofs, existence/
                       simplicity/completeness via resolvent,
                       Sturm comparison + oscillation theorems,
                       eigenfunction expansions + Parseval;
                       Worked 4.3 vibrating string end-to-end
                       (spectrum, harmonics, Fourier coefficients);
                       §4.6 Weyl limit-point/limit-circle, Friedrichs
                       extension, discreteness criterion, Bessel
                       endpoint classification; §4.7 compact
                       self-adjoint spectral theorem (proof sketch),
                       unbounded PVM form + Stone, resolvent,
                       min-max/Rayleigh–Ritz; Worked 4.4 Dirichlet
                       resolvent compactness ⇒ Fourier completeness;
                       §4.8 synthesis + Figure 4.1 nodal-structure
                       description + forward connections
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 Ch. 4 tail if needed (higher-order ODE
                       systems at depth, connection formulas detail);
                       Ch. 5–13 per TOC (PDE classification/
                       characteristics/well-posedness; Green's
                       functions; integral transforms; special
                       functions; asymptotics; distributions/
                       functional analysis; Lie groups; calculus of
                       variations; differential geometry) — TOC maps
                       Ch. 5–8 across Inst-08..11, Ch. 10–13 at Inst-12
REMAINING SECTIONS (Part 3 residual): §3.8 special-functions concept
                       entry still optional pending audit
APPROXIMATE WORD COUNT: 5,158 of 80,000 target; cumulative ~21,6xx
SOURCES CONSULTED:     Ince 1926 [B12]; Coddington–Levinson 1955
                       [B17]; Titchmarsh 1937/46 [B13]; Whittaker–
                       Watson 1927 [B07]; Reed–Simon [B30]; Stone
                       [B31]; Kato 1966 [B32]; Bender–Orszag [B23];
                       Olver 1974 [B24]; Bateman project [B14];
                       DLMF [B51]; Evans [B27] (context)
EQUATIONS DOCUMENTED:  Picard operator (Py)(t)=y0+∫f ds; Grönwall
                       u≤Ce^{L|t−t0|}; blow-up example y=1/(1−t);
                       Liouville W′=tr(A)W, W(t)=exp∫trA;
                       e^{At} series; Bessel indicial r²−ν²=0 and
                       recurrence a_{2m}=−a_{2m−2}/[4m(m+ν)] →
                       J_ν series; Lagrange identity + Green boundary
                       form; Sturm–Liouville eigenproblem
                       −(pu′)′+qu=λwu; reality proof (λ−μ̄)∫wuv̄=0;
                       oscillation theorem (n−1 zeros); string
                       spectrum λ_n=(nπ/L)², ω_n=nπc/L, Fourier
                       coefficients; Weyl LC/LP definitions;
                       min-max λ_n formula; Dirichlet Green's
                       function kernel G_z(x,ξ)
IMPORTANT CONCEPTS ESTABLISHED: Lipschitz ⇒ existence+uniqueness+
                       continuous dependence on maximal interval;
                       finite-time blow-up as maximal-interval
                       property; fundamental matrix + Liouville
                       formula; Frobenius/indicial equation +
                       log case; regular vs irregular singular
                       dichotomy; Sturm–Liouville proofs (reality,
                       orthogonality, completeness, oscillation);
                       Weyl LC/LP + discreteness criterion;
                       compact self-adjoint spectral theorem;
                       unbounded spectral theorem consequences
                       (real spectrum, Stone unitary group);
                       min-max/Rayleigh–Ritz; resolvent = Green's
                       function as integral operator
UNRESOLVED RESEARCH QUESTIONS: Navier–Stokes regularity; Calderón
                       stability; inverse spectral problems (carried
                       forward)
KNOWN ERRORS REQUIRING REVIEW: none flagged; §4.4 asymptotic-error
                       statements are theorem-level citations to
                       Olver/Bender–Orszag rather than re-proved
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-05.md — continue
                       Part 4 Ch. 4 tail if the audit requires
                       (higher-order systems, connection formulas,
                       remaining Sturm–Liouville details), then
                       transition to Part 4 Ch. 5A: PDE
                       classification (elliptic/hyperbolic/parabolic
                       via principal symbol), first-order systems and
                       hyperbolicity, characteristics and
                       characteristic surfaces, the Cauchy problem,
                       and the Cauchy–Kovalevskaya theorem
                       (statement + proof sketch) — reconcile with
                       §3.3 characteristics already delivered.
```
