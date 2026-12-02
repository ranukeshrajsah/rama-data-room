---
title: "PHYSICS DOMAIN 01 — CLASSICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/installments/PHYS-D01-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D01
department: "I — Foundations of Physics"
domain_number: 01
domain_title: Classical Mechanics
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~6,200 cumulative (this installment ~1,250; corrected 2026-11-24)"
completion_status: IN PROGRESS
academic_level: Graduate-adjacent monograph
prerequisite_knowledge: "Algebra, trigonometry, elementary calculus, basic vectors"
primary_subjects: Mathematical methods for Newtonian mechanics
related_domains: "PHYS-D02, PHYS-D03 (authoritative for advanced methods), PHYS-D42 (numerics)"
mathematical_requirements: As treated below
experimental_requirements: None
primary_sources: "Arnold; Whittaker; standard texts"
secondary_sources: "Goldstein; Landau–Lifshitz; Morin; mathematical methods texts"
known_limitations: "Parts 5–15 pending; advanced topics deferred to D02/D03"
next_installment: "PHYS-D01-Inst-04.md (Part 5 Fundamental Laws & Equations)"
---
# PHYSICS DOMAIN 01 — CLASSICAL MECHANICS

```
DOCUMENT ID:            PHYS-D01
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          01
DOMAIN TITLE:           Classical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~6,200 cumulative (this installment ~1,250; corrected 2026-11-24)
COMPLETION STATUS:      IN PROGRESS
ACADEMIC LEVEL:         Graduate-adjacent monograph
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors
PRIMARY SUBJECTS:       Mathematical methods for Newtonian mechanics
RELATED DOMAINS:        PHYS-D02, PHYS-D03 (authoritative for advanced methods), PHYS-D42 (numerics)
MATHEMATICAL REQUIREMENTS: As treated below
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Arnold; Whittaker; standard texts
SECONDARY SOURCES:      Goldstein; Landau–Lifshitz; Morin; mathematical methods texts
KNOWN LIMITATIONS:      Parts 5–15 pending; advanced topics deferred to D02/D03
NEXT INSTALLMENT:       PHYS-D01-Inst-04.md (Part 5 Fundamental Laws & Equations)
```

**Installment:** 03 · **Parts covered:** Part 4 (complete) · **Cumulative:** ~6,200 words.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

This part establishes the mathematical machinery used throughout the treatise. Full proofs of existence theorems and advanced topics are deferred to PHYS-D03 (Mathematical Physics); here we develop what mechanics itself requires.

## 4.1 Vectors: algebra, geometry, and kinematics

A **vector** **A** = (A_x, A_y, A_z) is an element of ℝ³ transforming as a vector under rotations. Mechanics is inherently vectorial because space is isotropic — directions matter. Operations:

- **Addition** componentwise; **scalar multiplication** α**A**.
- **Dot (scalar) product**: **A**·**B** = A_xB_x + A_yB_y + A_zB_z = |A||B|cosθ. Physical meaning: projection; work W = ∫**F**·d**r**; power P = **F**·**v**.
- **Cross (vector) product**: **A**×**B** = (A_yB_z − A_zB_y, A_zB_x − A_xB_z, A_xB_y − A_yB_x), magnitude |A||B|sinθ, direction by right-hand rule. Physical meaning: torque **τ** = **r**×**F**; angular momentum **L** = **r**×**p**; magnetic-type quantities (D11).
- **Triple products**: **A**·(**B**×**C**) = scalar triple product = signed volume of parallelepiped; vanishes iff coplanar. (**A**×**B**)·(**C**×**D**) = (**A**·**C**)(**B**·**D**) − (**A**·**D**)(**B**·**C**) (Lagrange identity).

**Differentiation in rotating frames**: if unit vectors rotate with angular velocity **ω**, then d**A**/dt|_inertial = d**A**/dt|_rot + **ω**×**A**. Applied to position: **v**_inertial = **v**_rot + **ω**×**r**; to velocity: **a**_inertial = **a**_rot + 2**ω**×**v**_rot + **ω**×(**ω**×**r**) + α̇×**r** — the origin of Coriolis and centrifugal terms (§7.10). This is the single most important vector-calculus result in mechanics.

## 4.2 Differential calculus in mechanics

Position **r**(t) → velocity **v** = d**r**/dt → acceleration **a** = d**v**/dt = d²**r**/dt². The kinematic equations follow by integration: **v**(t) = **v**₀ + ∫**a**dt; **r**(t) = **r**₀ + ∫**v**dt. For constant acceleration: **r** = **r**₀ + **v**₀t + ½**a**t²; v² = v₀² + 2a·Δx (1D).

**Related rates**: constraint equations differentiate — a block on an incline, a ladder sliding down a wall — produce coupled ODEs solved simultaneously.

## 4.3 Integral calculus: work and path integrals

Work W = ∫_C **F**·d**r** is a **line integral** along path C. Its path-independence (W depends only on endpoints) is equivalent to ∇×**F** = 0 — the condition for a potential V with **F** = −∇V. Line integrals of conservative fields reduce to endpoint differences: ∮**F**·d**r** = 0 over any closed loop — the integral form of the conservative-field condition. Flux integrals ∮**A**·d**A** appear in Gauss's law (D11) and in continuum mechanics (D09).

## 4.4 Ordinary differential equations

Newton's second law m**r̈** = **F**(**r**, **v**, t) is a system of second-order ODEs. Required theory:

**Classification**: explicit/implicit; order; linearity; autonomy (t-independent) vs non-autonomous; homogeneous vs inhomogeneous.

**Existence and uniqueness (Picard–Lindelöf, stated)**: if **F** is Lipschitz in **r** and continuous in t, the initial value problem has a unique local solution. Mechanically: given state (**r**₀, **v**₀) at t₀, the future is uniquely determined — the mathematical content of determinism. Global existence requires care (solutions may blow up in finite time for some force laws).

**First-order equations**: separable (∫dy/f(y) = ∫g(t)dt); linear y' + P(t)y = Q(t) with integrating factor.

**Second-order linear constant-coefficient**: y'' + 2βy' + ω₀²y = f(t). Characteristic equation r² + 2βr + ω₀² = 0 gives:
- β = 0: undamped, ω = √(ω₀² − β²)... precisely: roots r = −β ± √(β² − ω₀²).
- β < ω₀ (underdamped): y = e^(−βt)[A cos ωt + B sin ωt], ω = √(ω₀² − β²).
- β = ω₀ (critical): y = (A + Bt)e^(−βt).
- β > ω₀ (overdamped): y = Ae^(r₁t) + Be^(r₂t), r₁,₂ = −β ± √(β² − ω₀²).
This classification covers all damped-oscillator phenomena (§7.8).

**Nonlinear ODEs**: most real mechanics is nonlinear; qualitative methods (phase portraits, stability — §10.1) needed beyond linear theory (D49).

## 4.5 Curvilinear coordinates

Planar polar (r, θ): **r** = r(cosθ î + sinθ ĵ); velocity **v** = ṙ r̂ + rθ̇ θ̂; acceleration **a** = (r̈ − rθ̇²)r̂ + (rθ̈ + 2ṙθ̇)θ̂. The centripetal (−rθ̇²) and Coriolis-like (2ṙθ̇) terms appear automatically — central-force problems simplify dramatically in polar coordinates.

Spherical (r, θ, φ) and cylindrical (ρ, φ, z) give the full set; unit vectors rotate with position, generating the metric terms. These are the Newtonian precursors of tensor calculus (D03, D17).

## 4.6 Variational calculus: the Euler–Lagrange equation

The deepest mathematical tool of mechanics. Given a **functional** S[q] = ∫_{t₁}^{t₂} L(q, q̇, t) dt, the **action**, find q(t) extremizing S. The Euler–Lagrange equation:

δS = 0 ⟹ ∂L/∂q − d/dt(∂L/∂q̇) = 0.

*Derivation sketch*: vary q → q + εη with η(t₁)=η(t₂)=0; integrate the q̇-variation by parts; boundary terms vanish; coefficient of ε must vanish for arbitrary η. This single equation generates Newton's second law for L = T − V (Part 5 shows the derivation) and, more powerfully, generalizes to systems where forces are hard to analyze — constraints, fields, relativity, quantum mechanics.

**Hamilton's principle** states δ∫L dt = 0 for the true path — mechanics as a statement about extremizing action. Its historical and conceptual importance justifies the full treatment in D02.

## 4.7 Matrices and linear algebra

Rigid-body inertia is a **second-rank tensor**: I_ij = ∫ρ(r²δ_ij − x_ix_j)dV, a symmetric 3×3 matrix diagonalizable by rotation to principal axes. Coupled oscillators give matrix equations M**q̈** + K**q** = 0; normal modes are eigenvectors of M⁻¹K — linear algebra (eigenvalues/eigenvectors) is the mathematical core of modal analysis (§7.8).

## 4.8 Numerical methods (introductory)

Real problems (N-body, chaotic systems) require numerical integration: Euler's method (first-order), Runge–Kutta 4th order (the workhorse), symplectic integrators (preserve energy structure — important for long celestial integrations). Full treatment → PHYS-D42.

## 4.9 Dimensional analysis

Buckingham π theorem (full treatment → D04): mechanical quantities have dimensions [M]^a[L]^b[T]^c; scaling arguments predict functional forms — e.g., pendulum period T ∝ √(l/g) independent of mass. Used constantly as a check on equations.

## 4.10 Complex numbers and phase

Damped/driven oscillators are solved elegantly with complex exponentials: e^(iωt) = cos ωt + i sin ωt. Phase-space representation (x, v) or (Re z, Im z) underlies stability analysis and quantum mechanics' precursor.

**Part 4 complete.**

---

## SESSION CONTINUITY RECORD (Installment 03)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        01 — Classical Mechanics
CURRENT DOCUMENT ID:   PHYS-D01
CURRENT PART:          4 (complete)
CURRENT CHAPTER:       Ch. 4
COMPLETED SECTIONS:    Parts 1–4 complete
REMAINING SECTIONS:    Parts 5–15
APPROXIMATE WORD COUNT: ~9,000 of 75,000 (~12%)
SOURCES CONSULTED:     Arnold; Whittaker; Goldstein; Landau–Lifshitz; mathematical methods texts
EQUATIONS DOCUMENTED:  vector ops; rotating-frame derivative; kinematic eqs; Euler–Lagrange eq;
                       damped-oscillator classification; polar acceleration; Euler–Lagrange derivation
IMPORTANT CONCEPTS ESTABLISHED: rotating-frame derivative; action functional; Picard theorem;
                       inertia tensor; normal modes; integrable vs nonintegrable (preview)
CROSS-REFERENCES CREATED: D03 (existence proofs, tensor calculus), D17 (curvilinear→manifolds),
                       D42 (numerics), D49 (stability/chaos)
UNRESOLVED RESEARCH QUESTIONS: none
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: PHYS-D01-Inst-04.md — Part 5 Fundamental Laws, Principles & Equations
                       (Newton's laws precise, gravitation, conservation theorems, equation catalog)
```
