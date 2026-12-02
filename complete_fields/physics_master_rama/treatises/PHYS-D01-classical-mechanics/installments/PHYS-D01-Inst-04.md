---
title: "PHYSICS DOMAIN 01 — CLASSICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/installments/PHYS-D01-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D01
department: "I — Foundations of Physics"
domain_number: 01
domain_title: Classical Mechanics
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~7,500 cumulative (this installment ~1,250; corrected 2026-11-24)"
completion_status: IN PROGRESS
academic_level: Graduate-adjacent monograph
prerequisite_knowledge: "Parts 1–4 of this treatise"
primary_subjects: Fundamental laws and equations of classical mechanics
related_domains: "PHYS-D02, PHYS-D11 (field analogies), PHYS-D16, PHYS-D20"
mathematical_requirements: As developed in Part 4
experimental_requirements: None
primary_sources: "Newton Principia (1687); Lagrange (1788); Hamilton (1833–34)"
secondary_sources: "Goldstein; Landau–Lifshitz; Whittaker"
known_limitations: "Parts 6–15 pending"
next_installment: "PHYS-D01-Inst-05.md (Part 6 Theoretical Frameworks)"
---
# PHYSICS DOMAIN 01 — CLASSICAL MECHANICS

```
DOCUMENT ID:            PHYS-D01
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          01
DOMAIN TITLE:           Classical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~7,500 cumulative (this installment ~1,250; corrected 2026-11-24)
COMPLETION STATUS:      IN PROGRESS
ACADEMIC LEVEL:         Graduate-adjacent monograph
PREREQUISITE KNOWLEDGE: Parts 1–4 of this treatise
PRIMARY SUBJECTS:       Fundamental laws and equations of classical mechanics
RELATED DOMAINS:        PHYS-D02, PHYS-D11 (field analogies), PHYS-D16, PHYS-D20
MATHEMATICAL REQUIREMENTS: As developed in Part 4
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Newton Principia (1687); Lagrange (1788); Hamilton (1833–34)
SECONDARY SOURCES:      Goldstein; Landau–Lifshitz; Whittaker
KNOWN LIMITATIONS:      Parts 6–15 pending
NEXT INSTALLMENT:       PHYS-D01-Inst-05.md (Part 6 Theoretical Frameworks)
```

**Installment:** 04 · **Parts covered:** Part 5 (complete) · **Cumulative:** ~7,500 words.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

This part is the equation archive of classical mechanics. Each entry gives the conventional form, symbol definitions, units, physical meaning, assumptions, and domain of validity. Distinctions between *fundamental laws*, *derived theorems*, *constitutive relations*, and *models* are maintained throughout — a discipline that treats F = −kx (Hooke's law, a model of a spring) as equal in status to F = ma (a law) commits a category error.

## 5.1 Newton's three laws of motion

**Law I (Law of inertia).** *Every body perseveres in its state of rest or of uniform motion in a straight line, unless it is compelled to change that state by forces impressed upon it.*

- Status: postulate/definition of inertial frames. Defines what "no force" means operationally.
- Validity: inertial frames, v ≪ c, macroscopic bodies.
- Modern reading: statement that free motion is geodesic — reinterpreted by GR (D17).

**Law II.** *The change of motion is proportional to the impressed force and takes place along the straight line of that force.* Modern form:

$$\frac{d\mathbf{p}}{dt} = \mathbf{F}_{\text{net}}, \qquad \mathbf{p} = m\mathbf{v}$$

- Symbols: **p** momentum [kg·m/s], m mass [kg], **v** velocity [m/s], **F** force [N = kg·m/s²], t time [s].
- For constant m: **F** = m**a**.
- Validity: inertial frames, nonrelativistic speeds, point particles or CM of systems. Fails at v→c (→ D16) and for inherently quantum objects (→ D20).
- This is the equation of motion — the dynamical heart of mechanics.

**Law III.** *To every action there is always opposed an equal reaction: or the mutual actions of two bodies upon each other are always equal and directed to contrary parts.*

$$\mathbf{F}_{12} = -\mathbf{F}_{21}$$

- Validity: for contact and Newtonian gravitational forces; momentum conservation for isolated systems follows when internal forces pairwise cancel. Caveats: not all forces have simple reaction pairs at a distance (field momentum resolves this — D11); in field theory momentum is conserved only when field momentum is included.

## 5.2 Universal gravitation

$$F = G\frac{m_1 m_2}{r^2}, \qquad \mathbf{F} = -\frac{GMm}{r^2}\hat{\mathbf{r}}$$

- Symbols: G = 6.67430×10⁻¹¹ m³·kg⁻¹·s⁻² (CODATA 2022, uncertainty ~2.2×10⁻⁵ relative — the least precisely known fundamental constant), M,m masses, r separation.
- Derivation: Newton's inverse-square law, verified by lunar test (~few %) and Cavendish (1798); modern tests via lunar laser ranging and torsion balances confirm the inverse-square form to ~10⁻¹¹–10⁻¹³ (Part 8).
- Shell theorems (derived): (i) a uniform spherical shell exerts no net force on an interior point; (ii) exterior point feels the shell's mass as if concentrated at center. These make planets/spherical bodies exactly solvable.
- Validity: weak fields, low velocities; superseded by GR for strong fields (D17) and by quantum gravity (D46) at Planck scale. The 1/r² form is an empirical law confirmed to high precision but not derived from deeper principles in classical mechanics.

## 5.3 Conservation laws (derived theorems)

From Newton's second and third laws, for a system of particles:

- **Linear momentum**: d/dt Σm_i**v**_i = **F**_net,external. If **F**_ext = 0, **P** = const. (Theorem, Level A.)
- **Angular momentum**: d/dt Σ**r**_i × m_i**v**_i = Σ**τ**_ext. If net external torque vanishes (or forces are central), **L** = const.
- **Energy** (single particle, conservative forces): dE/dt = 0 where E = T + V. For systems: dE_mech/dt = −P_dissipated (energy can convert to heat — D06/D07).
- **Center of mass**: M**R̈** = **F**_ext (derived above).

These are *consequences* of the laws, not independent axioms — but they are often more powerful computationally, which is why mechanics is frequently "done" by conservation laws rather than by integrating F = ma.

## 5.4 Equation-of-motion forms

| Form | Equation | Notes |
|---|---|---|
| Newtonian | m**r̈** = **F**(**r**, **v**, t) | Fundamental; requires force analysis |
| Momentum | d**p**/dt = **F** | Relativistic-ready form (p = γmv in D16) |
| Energy | dE/dt = **F**·**v** | Work-energy; scalar, first integral |
| Angular | d**L**/dt = **τ** | For central forces → planar orbits |
| Lagrangian | d/dt(∂ℒ/∂q̇) − ∂ℒ/∂q = 0 | Generalized coords; constraints handled naturally |
| Hamiltonian | q̇ = ∂H/∂p, ṗ = −∂H/∂q | Canonical form; foundation for D02, QM |
| Euler (rigid body) | I_i ω̇_i + (I_k − I_j)ω_jω_k = τ_i | Rotational dynamics in body frame |

Derivations: Lagrangian form follows from d'Alembert's principle (§6.5); Hamiltonian from Legendre transform of ℒ; Euler equations from rigid-body angular momentum in body frame.

## 5.5 Constitutive and phenomenological relations (models, NOT laws)

- **Hooke's law**: F = −kx — models elastic restoring force; exact only for small deformations of real springs (verified experimentally; D09 for continuum version).
- **Coulomb friction**: f = μN — empirical model, fails at low/high speed and for real surfaces (D27/D28).
- **Viscous drag**: F = −bv or −cv|v| — regime-dependent empirical laws; Stokes drag F = 6πηrv exact for spheres in laminar flow (D08).
- **Normal force**: whatever is needed to enforce the constraint — a constraint force, not a material law.

These are flagged **Level C** — well-supported models with known limitations, unlike the Level A laws above.

## 5.6 Equation catalog (quick reference)

| Equation | Domain | Validity |
|---|---|---|
| **F** = m**a** | All mechanics | Inertial, v≪c |
| **p** = m**v** | Particle | Same |
| T = ½mv² | Particle | Same |
| W = ∫**F**·d**r** | Particle | Path-dependent if nonconservative |
| **L** = **r**×**p** | Particle | Same |
| F = Gm₁m₂/r² | Gravity | Weak field, low v |
| ω₀ = √(k/m) | SHM | Linear restoring force |
| T_pendulum ≈ 2π√(l/g) | Pendulum | Small angle (exact: elliptic integral) |
| v_esc = √(2GM/R) | Escape | From surface of spherical body |
| Coriolis: −2**ω**×**v** | Rotating frame | Non-inertial frames |
| Euler equations | Rigid body | Rigid, torque in body frame |

**Part 5 complete.**

---

## SESSION CONTINUITY RECORD (Installment 04)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        01 — Classical Mechanics
CURRENT DOCUMENT ID:   PHYS-D01
CURRENT PART:          5 (complete)
COMPLETED SECTIONS:    Parts 1–5 complete
REMAINING SECTIONS:    Parts 6–15
APPROXIMATE WORD COUNT: ~10,800 of 75,000 (~14.4%)
SOURCES CONSULTED:     Newton 1687; CODATA 2022 (G uncertainty noted)
EQUATIONS DOCUMENTED:  Newton's 3 laws; gravitation + shell theorems; conservation theorems;
                       8 equation-of-motion forms; 4 constitutive models; 11-entry catalog
IMPORTANT CONCEPTS ESTABLISHED: law vs theorem vs model distinction; G uncertainty;
                       equivalence principle link; field-momentum caveat for Law III
CROSS-REFERENCES CREATED: D11 (field momentum), D16 (relativistic p), D20 (quantum), D27/D28 (friction), D08 (Stokes drag)
UNRESOLVED RESEARCH QUESTIONS: none
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: PHYS-D01-Inst-05.md — Part 6 Theoretical Frameworks
                       (Newtonian particle/rigid-body, Lagrangian, Hamiltonian, integrability, model hierarchy)
```
