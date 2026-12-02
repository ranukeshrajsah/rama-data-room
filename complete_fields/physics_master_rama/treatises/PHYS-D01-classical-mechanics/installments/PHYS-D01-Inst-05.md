---
title: "PHYSICS DOMAIN 01 — CLASSICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/installments/PHYS-D01-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D01
department: "I — Foundations of Physics"
domain_number: 01
domain_title: Classical Mechanics
version: 1.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~8,700 cumulative (this installment ~1,180; corrected 2026-11-24)"
completion_status: IN PROGRESS
academic_level: Graduate-adjacent monograph
prerequisite_knowledge: "Parts 1–5 of this treatise"
primary_subjects: Theoretical frameworks of classical mechanics
related_domains: "PHYS-D02 (full analytical mechanics), PHYS-D16, PHYS-D20, PHYS-D49"
mathematical_requirements: "Variational calculus, canonical equations (introductory)"
experimental_requirements: None
primary_sources: "Newton 1687; Lagrange 1788; Hamilton 1833–34; d'Alembert 1743"
secondary_sources: "Goldstein; Arnold; Landau–Lifshitz; Whittaker; José & Saletan"
known_limitations: "Parts 7–15 pending"
next_installment: "PHYS-D01-Inst-06.md (Part 7 Phenomena & Mechanisms, part A)"
---
# PHYSICS DOMAIN 01 — CLASSICAL MECHANICS

```
DOCUMENT ID:            PHYS-D01
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          01
DOMAIN TITLE:           Classical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~8,700 cumulative (this installment ~1,180; corrected 2026-11-24)
COMPLETION STATUS:      IN PROGRESS
ACADEMIC LEVEL:         Graduate-adjacent monograph
PREREQUISITE KNOWLEDGE: Parts 1–5 of this treatise
PRIMARY SUBJECTS:       Theoretical frameworks of classical mechanics
RELATED DOMAINS:        PHYS-D02 (full analytical mechanics), PHYS-D16, PHYS-D20, PHYS-D49
MATHEMATICAL REQUIREMENTS: Variational calculus, canonical equations (introductory)
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Newton 1687; Lagrange 1788; Hamilton 1833–34; d'Alembert 1743
SECONDARY SOURCES:      Goldstein; Arnold; Landau–Lifshitz; Whittaker; José & Saletan
KNOWN LIMITATIONS:      Parts 7–15 pending
NEXT INSTALLMENT:       PHYS-D01-Inst-06.md (Part 7 Phenomena & Mechanisms, part A)
```

**Installment:** 05 · **Parts covered:** Part 6 (complete) · **Cumulative:** ~8,700 words.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

Classical mechanics can be formulated in several mathematically equivalent but conceptually distinct frameworks. This part compares them systematically: postulates, mathematical structure, computational strengths, and domains of natural applicability.

## 6.1 Newtonian particle mechanics (Framework A)

**Postulates**: three laws + force laws (gravity, springs, friction models).
**Structure**: vector ODEs m**r̈** = **F**(**r**, **v**, t); 3N second-order equations for N particles.
**Strengths**: most intuitive; direct force analysis; handles nonconservative forces naturally; the framework in which all force laws are stated.
**Weaknesses**: constraint forces must be solved for; rotating/non-inertial frames require fictitious forces; no manifest connection to conservation laws or variational structure.
**Status**: Level A, the reference framework — all others must reproduce its predictions.

## 6.2 Newtonian rigid-body mechanics (Framework A′)

**Postulates**: Newton's laws + rigidity constraint (fixed mutual distances).
**Structure**: translation of CM (M**R̈** = **F**_ext) + Euler's equations for rotation:

$$I_1\dot\omega_1 + (I_3 - I_2)\omega_2\omega_3 = \tau_1 \quad \text{(cyclic)}$$

where I_i are principal moments of inertia, ω_i body-frame angular velocity components, τ_i torques.
**Strengths**: exact for genuinely rigid bodies; reveals stability of rotation (intermediate axis unstable — the tennis-racket theorem).
**Weaknesses**: real bodies deform; coupling to elasticity (D09) needed for flexible structures.
**Status**: Level A within rigidity approximation; deformation corrections are Level C models.

## 6.3 Lagrangian mechanics (Framework B)

**Postulates**: d'Alembert's principle → Euler–Lagrange equations with ℒ = T − V.
**Structure**: generalized coordinates q_i (any independent coordinates respecting constraints); equations d/dt(∂ℒ/∂q̇_i) = ∂ℒ/∂q_i. Constraints enter via choice of coordinates or Lagrange multipliers — no constraint-force analysis needed.
**Strengths**: coordinate freedom (any system of generalized coordinates); constraints handled geometrically; natural bridge to field theory, QM, GR; manifest connection to symmetries.
**Weaknesses**: requires identifying T and V (fails for velocity-dependent or dissipative forces without modification — Rayleigh dissipation function); less intuitive for beginners.
**Status**: Level A; mathematically equivalent to Newtonian mechanics for holonomic systems (a theorem, not an assumption).

**Derivation of Newton from Lagrange** (to be shown): for a single particle in Cartesian coordinates with ℒ = ½mv² − V, ∂ℒ/∂x = −∂V/∂x = F_x, ∂ℒ/∂ẋ = mẋ, d/dt(mẋ) = F_x → mẍ = F_x. Newton's second law is the Euler–Lagrange equation in disguise.

## 6.4 Hamiltonian mechanics (Framework C, introductory)

**Postulates**: Legendre transform ℒ → H = Σp_iq̇_i − ℒ, with p_i = ∂ℒ/∂q̇_i.
**Structure**: canonical equations q̇_i = ∂H/∂p_i, ṗ_i = −∂H/∂q_i — 2N first-order equations in phase space (q,p).
**Strengths**: symmetric canonical structure; phase-space picture (essential for stability, statistical mechanics D07, and quantum mechanics D20); Liouville's theorem (phase-volume conservation); direct connection to quantum commutators [q,p] = iℏ.
**Weaknesses**: requires ℒ quadratic in velocities (fails for singular Lagrangians — constrained systems need Dirac's treatment, D02); less intuitive.
**Status**: Level A; developed fully in D02.

## 6.5 The variational principles and their equivalence

- **Principle of least action (Hamilton)**: δ∫ℒ dt = 0. The true path extremizes action S = ∫ℒ dt.
- **d'Alembert's principle**: Σ(**F**_i − m_i**a**_i)·δ**r**_i = 0 for virtual displacements consistent with constraints — recasts dynamics as statics.
- **Gauss's principle of least constraint**: minimizes Σm_i|**a**_i − **a**_i^(constraint)|².
- **Maupertuis' principle**: δ∫p dq = 0 for fixed energy — a different extremal ( Jacobi's formulation).

All are equivalent for holonomic systems (theorem). Their value is not computational but conceptual: they reveal mechanics as a geometry of extremal paths — the ancestor of all variational physics (field theory D21, GR D17, quantum path integrals).

## 6.6 Central-force problem and integrability

For central forces **F** = f(r)**r̂**, angular momentum conservation confines motion to a plane; energy + angular momentum reduce the problem to quadrature:

$$\frac{dr}{dt} = \sqrt{\frac{2}{m}(E - V_{\text{eff}}(r))}, \quad V_{\text{eff}} = V(r) + \frac{L^2}{2mr^2}$$

Bound orbits exist where E < 0 and V_eff has a minimum; the orbit equation d²u/dθ² + u = −mf(1/u)/(L²u²) (u = 1/r) is integrable for power-law forces — Kepler (1/r²), Hooke (∝r), and a few others. Most central forces are **not** integrable in closed form — the boundary of exact solvability.

## 6.7 Celestial mechanics frameworks

- **Two-body problem**: exactly integrable — conic sections, Kepler's laws derived (Part 7).
- **Osculating orbital elements**: at each instant the orbit is approximated by a conic whose elements vary slowly under perturbations — the working framework of mission design.
- **Patched-conic approximation**: treat multi-body encounters as sequences of two-body problems joined at sphere-of-influence boundaries — the engineering approximation for interplanetary trajectories (D31 for modern mission design).
- **N-body problem**: generally non-integrable (Poincaré); solved numerically (D42) or perturbatively (D35 for post-Newtonian precision).

## 6.8 Model hierarchy: when each description fails

```
Point particle ──► system of particles ──► rigid body ──► deformable body ──► continuum ──► field
     │                    │                    │                  │                │            │
  fails when         fails when           fails when        fails when       fails when   quantum/
  size matters       collisions/          rotation+         elasticity       atomic       relativity
                     internal DOF        deformation       matters          discreteness needed
                     matter                                        
                     matters                                       
```

Each level is a controlled approximation of the next, justified by scale separation — the central methodological principle of theoretical physics (elaborated in D05).

## 6.9 Relativistic and quantum corrections (preview)

Classical mechanics is recovered as: (i) v ≪ c → Newtonian mechanics from special relativity (D16); (ii) S ≫ ℏ → classical mechanics from quantum mechanics (D20, via Ehrenfest theorem and decoherence D25); (iii) weak gravity → Newtonian gravity from GR (D17). These correspondences are *theorems* within the successor theories, not assumptions — the deepest validation of classical mechanics is that it emerges correctly as a limit.

**Part 6 complete.**

---

## SESSION CONTINUITY RECORD (Installment 05)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        01 — Classical Mechanics
CURRENT DOCUMENT ID:   PHYS-D01
CURRENT PART:          6 (complete)
COMPLETED SECTIONS:    Parts 1–6 complete
REMAINING SECTIONS:    Parts 7–15
APPROXIMATE WORD COUNT: ~12,800 of 75,000 (~17%)
SOURCES CONSULTED:     Lagrange 1788; Hamilton 1833–34; d'Alembert 1743; Poincaré 1892–99
EQUATIONS DOCUMENTED:  Euler rigid-body equations; V_eff central force; orbit equation;
                       action S=∫ℒdt; Hamilton's equations; Legendre transform
IMPORTANT CONCEPTS ESTABLISHED: 5 frameworks compared; equivalence theorems;
                       integrability boundary; model hierarchy; correspondence limits
CROSS-REFERENCES CREATED: D02 (canonical mechanics), D07 (Liouville/stat mech), D16/D17/D20 (limits), D42 (N-body numerics), D49 (integrability)
UNRESOLVED RESEARCH QUESTIONS: none
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: PHYS-D01-Inst-06.md — Part 7 Phenomena & Mechanisms (part A:
                       kinematics applications, collisions, systems of particles, variable mass)
```
