---
title: "PHYSICS DOMAIN 01 — CLASSICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/installments/PHYS-D01-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D01
department: "I — Foundations of Physics"
domain_number: 01
domain_title: Classical Mechanics
version: 1.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~9,700 cumulative (this installment ~1,050; corrected 2026-11-24)"
completion_status: IN PROGRESS
academic_level: Graduate-adjacent monograph
prerequisite_knowledge: "Parts 1–6 of this treatise"
primary_subjects: "Physical phenomena and mechanisms of classical mechanics (Part A)"
related_domains: "PHYS-D08, PHYS-D09, PHYS-D31, PHYS-D49"
mathematical_requirements: "ODEs, energy/momentum methods"
experimental_requirements: None
primary_sources: "Newton 1687; standard texts"
secondary_sources: "Goldstein; Landau–Lifshitz; Morin; Marion & Thornton"
known_limitations: "Parts 7b–15 pending"
next_installment: "PHYS-D01-Inst-07.md (Part 7 continued: central forces, rigid bodies, oscillations)"
---
# PHYSICS DOMAIN 01 — CLASSICAL MECHANICS

```
DOCUMENT ID:            PHYS-D01
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          01
DOMAIN TITLE:           Classical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~9,700 cumulative (this installment ~1,050; corrected 2026-11-24)
COMPLETION STATUS:      IN PROGRESS
ACADEMIC LEVEL:         Graduate-adjacent monograph
PREREQUISITE KNOWLEDGE: Parts 1–6 of this treatise
PRIMARY SUBJECTS:       Physical phenomena and mechanisms of classical mechanics (Part A)
RELATED DOMAINS:        PHYS-D08, PHYS-D09, PHYS-D31, PHYS-D49
MATHEMATICAL REQUIREMENTS: ODEs, energy/momentum methods
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Newton 1687; standard texts
SECONDARY SOURCES:      Goldstein; Landau–Lifshitz; Morin; Marion & Thornton
KNOWN LIMITATIONS:      Parts 7b–15 pending
NEXT INSTALLMENT:       PHYS-D01-Inst-07.md (Part 7 continued: central forces, rigid bodies, oscillations)
```

**Installment:** 06 · **Parts covered:** Part 7 §§7.1–7.5 (partial) · **Cumulative:** ~9,700 words.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS

*(Part A: particle phenomena. Part B — central forces, rigid bodies, oscillations, gravitation, non-inertial frames, celestial mechanics — in Installment 7.)*

## 7.1 Free fall, projectile motion, inclined planes

**Free fall**: near Earth's surface, neglecting air resistance, every body accelerates at g ≈ 9.80665 m/s² downward — independent of mass (Galileo's law, Level A for vacuum). Height fallen: h = ½gt²; velocity v = gt. Air resistance modifies this at high speeds or low densities (§7.11).

**Projectile motion**: launch velocity **v**₀ at angle θ. Components decouple: x(t) = v₀cosθ·t, y(t) = v₀sinθ·t − ½gt². Trajectory is a parabola; range R = v₀²sin2θ/g (maximized at 45°); time of flight T = 2v₀sinθ/g; max height H = v₀²sin²θ/(2g). *Worked example*: a ball thrown at 20 m/s at 30°: R = 400·sin60°/9.81 ≈ 35.3 m; T ≈ 2.04 s; H ≈ 5.1 m.

**Inclined plane**: a block on a frictionless incline at angle θ accelerates at a = g sinθ — the component of gravity along the plane; normal force N = mg cosθ balances the perpendicular component. This is the device that "dilutes" gravity for measurement, the key to Galileo's experiments.

## 7.2 Collisions

A collision is a brief interaction where forces are large and contact time short, so impulse J = ∫**F**dt matters but work/energy details during contact are negligible.

**Elastic collision** (kinetic energy conserved): for two masses m₁, m₂ with initial velocities u₁, u₂ along a line, final velocities:

$$v_1 = \frac{(m_1 - m_2)u_1 + 2m_2 u_2}{m_1 + m_2}, \qquad v_2 = \frac{(m_2 - m_1)u_2 + 2m_1 u_1}{m_1 + m_2}$$

Special cases: equal masses exchange velocities; m₂ → ∞ (wall) reverses u₁; m₁ ≪ m₂ nearly unchanged (bullet into block).

**Inelastic collision**: kinetic energy not conserved (converted to heat/deformation). **Perfectly inelastic**: bodies stick together; final velocity from momentum conservation V = (m₁u₁ + m₂u₂)/(m₁+m₂). Energy lost ΔT = ½μ(u₁−u₂)² where μ = m₁m₂/(m₁+m₂) is reduced mass.

**Coefficient of restitution** e = relative velocity after / before (−1 elastic, 0 perfectly inelastic). Real collisions: 0 < e < 1, material-dependent (Level C model).

**Center-of-mass frame**: collisions are simplest in the CM frame — total momentum zero, objects approach and separate symmetrically. Galilean invariance of mechanics means results transform simply between frames.

*Application — DART (2022)*: NASA's Double Asteroid Redirection Test transferred momentum to asteroid Dimorphos by kinetic impact; the deflection was measured by orbital period change — a direct macroscopic application of momentum conservation (Level A physics, mission-specific details Level B).

## 7.3 Systems of particles

For N particles: total momentum **P** = Σm_i**v**_i; total energy E = Σ(½m_iv_i²) + Σ_{i<j}V_ij (internal potentials). Internal forces obey Newton's third law → cannot change **P** or accelerate the CM. **König's theorem**: T = ½MV² + Σ½m_iv_i′² where primed velocities are relative to CM — kinetic energy splits into CM motion + internal (relative) motion. This decomposition underlies scattering theory (§7.5), nuclear physics (D23), and molecular dynamics (D39/D42).

## 7.4 Variable mass and the rocket equation

A rocket ejects mass at rate μ = −dm/dt > 0 with exhaust velocity **u** relative to the rocket. Momentum conservation for the system (rocket + expelled fuel) gives the **Tsiolkovsky rocket equation**:

$$\Delta v = u \ln\frac{m_0}{m_f}$$

Derivation: for the rocket+fuel system, d**P**/dt = 0 (no external force); separating rocket momentum m**v** from exhaust gives m dv = −u dm → integrate. The logarithmic form is why rockets need large mass ratios — the tyranny of the rocket equation (Level A physics; engineering applications D43/D45).

*Worked example*: Saturn V first stage: u ≈ 2600 m/s (vacuum Isp ~304 s × g), m₀/m_f ≈ 12.6 → Δv ≈ 2600·ln(12.6) ≈ 6,600 m/s ≈ orbital velocity — consistent with design.

## 7.5 Central forces: effective potential and scattering preview

For **F** = f(r)**r̂** (central, spherically symmetric): angular momentum **L** conserved → planar motion; energy E conserved → radial motion determined by V_eff(r) = V(r) + L²/(2mr²). Bound states exist where E < 0 and V_eff has a minimum; turning points where E = V_eff. Kepler problem (V = −GMm/r) gives ellipses; Hooke (V = ½kr²) gives ellipses centered at origin; other power laws give precessing orbits (Rosetta orbits — the basis of Mercury's perihelion anomaly → GR, D17).

**Scattering**: for unbound trajectories (E > 0), the deflection angle χ is determined by impact parameter b and the force law. Rutherford scattering (Coulomb repulsion between α-particles and nuclei) gives dσ/dΩ = (k/4E)²csc⁴(θ/2) — the formula that revealed the atomic nucleus (1911; cross-ref D18/D22). Classical scattering theory is the ancestor of quantum scattering (D20/D22).

---

## SESSION CONTINUITY RECORD (Installment 06)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        01 — Classical Mechanics
CURRENT DOCUMENT ID:   PHYS-D01
CURRENT PART:          7 (partial — §§7.1–7.5)
COMPLETED SECTIONS:    Parts 1–6; Part 7 §§7.1–7.5
REMAINING SECTIONS:    Part 7 §§7.6–7.12; Parts 8–15
APPROXIMATE WORD COUNT: ~14,800 of 75,000 (~19.7%)
SOURCES CONSULTED:     Newton 1687; standard texts; DART mission public data
EQUATIONS DOCUMENTED:  projectile equations; elastic collision formulas; König's theorem;
                       Tsiolkovsky rocket equation (with derivation); V_eff; Rutherford dσ/dΩ
IMPORTANT CONCEPTS ESTABLISHED: impulse vs work in collisions; CM frame; restitution;
                       variable-mass dynamics; effective potential; scattering cross-section
CROSS-REFERENCES CREATED: D17 (Mercury precession), D18/D22 (Rutherford→atom), D31 (DART),
                       D39/D42 (molecular dynamics), D45 (rockets)
UNRESOLVED RESEARCH QUESTIONS: none
KNOWN ERRORS REQUIRING REVIEW: Saturn V numbers are approximate — flag as illustrative in Part 9
EXACT NEXT GENERATION TASK: PHYS-D01-Inst-07.md — Part 7 continued (§§7.6–7.12):
                       rigid bodies, oscillations, gravitation, non-inertial frames, celestial mechanics
```
