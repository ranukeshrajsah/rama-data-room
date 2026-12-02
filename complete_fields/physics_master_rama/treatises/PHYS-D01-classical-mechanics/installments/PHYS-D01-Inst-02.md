---
title: "PHYSICS DOMAIN 01 — CLASSICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/installments/PHYS-D01-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D01
department: "I — Foundations of Physics"
domain_number: 01
domain_title: Classical Mechanics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~4,800 cumulative (updated per installment)"
completion_status: IN PROGRESS
academic_level: Graduate-adjacent monograph
prerequisite_knowledge: "Algebra, trigonometry, elementary calculus, basic vectors, elementary ODEs"
primary_subjects: "Newtonian mechanics, kinematics, dynamics, rigid bodies, gravitation, oscillations, celestial mechanics"
related_domains: "PHYS-D02, PHYS-D03, PHYS-D08, PHYS-D09, PHYS-D16, PHYS-D20, PHYS-D31, PHYS-D49"
mathematical_requirements: "Vector calculus, ODEs, variational calculus (introductory), curvilinear coordinates"
experimental_requirements: None assumed
primary_sources: "Newton Principia (1687); Kepler (1609/1619); Galileo (1638); Lagrange (1788); Hamilton (1833–34)"
secondary_sources: "Goldstein et al.; Landau–Lifshitz; Arnold; Whittaker; Morin; Greiner"
known_limitations: "Parts 4–15 pending"
next_installment: "PHYS-D01-Inst-03.md (Part 4 Mathematical Foundations)"
---
# PHYSICS DOMAIN 01 — CLASSICAL MECHANICS

```
DOCUMENT ID:            PHYS-D01
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          01
DOMAIN TITLE:           Classical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~4,800 cumulative (updated per installment)
COMPLETION STATUS:      IN PROGRESS
ACADEMIC LEVEL:         Graduate-adjacent monograph
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors, elementary ODEs
PRIMARY SUBJECTS:       Newtonian mechanics, kinematics, dynamics, rigid bodies, gravitation, oscillations, celestial mechanics
RELATED DOMAINS:        PHYS-D02, PHYS-D03, PHYS-D08, PHYS-D09, PHYS-D16, PHYS-D20, PHYS-D31, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, ODEs, variational calculus (introductory), curvilinear coordinates
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Newton Principia (1687); Kepler (1609/1619); Galileo (1638); Lagrange (1788); Hamilton (1833–34)
SECONDARY SOURCES:      Goldstein et al.; Landau–Lifshitz; Arnold; Whittaker; Morin; Greiner
KNOWN LIMITATIONS:      Parts 4–15 pending
NEXT INSTALLMENT:       PHYS-D01-Inst-03.md (Part 4 Mathematical Foundations)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.6–2.11 (complete), Part 3 (complete) · **Cumulative word count:** ~4,800.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)


![PHYS-D01 Classical Mechanics: Projectile range vs drag coefficient](assets/plots/projectile_drag.png) <!-- asset:PHYS-D01-projectile_drag.png -->
## 2.6 Descartes, Gassendi, and the mechanical philosophy

René Descartes (1596–1650) supplied two enduring contributions. First, a **principle of inertia** in *Principia Philosophiae* (1644): a body in motion continues in a straight line unless deflected — though for Descartes "motion" meant scalar quantity of motion mv conserved in collisions, a different (and wrong) conservation law. Second, he articulated the **mechanical philosophy**: the world is matter in motion governed by contact actions and laws of collision; no action at a distance, no occult qualities. Pierre Gassendi (1592–1655) transmitted and corrected Epicurean atomism into the mechanical philosophy and defended the reality of the void against Cartesian plenum.

Descartes' error is instructive: his conservation of mv fails in inelastic collisions and was experimentally refuted by Huygens and others; the correct conserved quantity — momentum in Newton's sense — had to wait for Newton's operational definition of mass. The Cartesian program also demanded all physics be reduced to matter and motion — a reductionist ambition echoed in D05's discussion of emergence.

## 2.7 Newton's Principia (1687): the synthesis

Isaac Newton (1643–1727) did not invent mechanics ex nihilo; he synthesized Galileo's terrestrial dynamics, Kepler's celestial laws, and the mechanical philosophy into a single mathematical framework, and added the one ingredient none had: **universal gravitation** — a force acting at a distance between all masses.

The *Principia*'s structure matters:

- **Axioms/Leges** (Book I opening): three laws of motion stated as axioms, with the famous *Hypotheses non fingo* ("I frame no hypotheses") closing the *General Scholium* — an assertion of methodological restraint, though Newton himself assumed absolute space and time.
- **Book I**: mathematical theory of central forces — proves that inverse-square forces produce conic sections, thereby *deriving* Kepler's first law and deducing the inverse-square law from Kepler's third.
- **Book II**: motion in resisting media — correct treatment of drag, refuting Cartesian vortex theories of planetary motion.
- **Book III**: *System of the World* — applies the theory to the Moon, tides, comets, and the precession of the equinoxes.

Newton's Laws as stated (paraphrased, Level A):
1. Every body perseveres in its state of rest or uniform motion unless compelled by an impressed force.
2. The change of motion is proportional to the impressed force and takes place along the straight line of that force. (*F* = d**p**/dt, with p = m**v**.)
3. To every action there is an equal and opposite reaction.

Newton also defined mass operationally ("quantity of matter" measured by density × volume, or by the ratio of forces to accelerations — the inertial definition) and introduced the absolute space/time framework later attacked by Leibniz, Berkeley, and Mach.

Newton's lunar test — comparing the Moon's centripetal acceleration with g at Earth's surface — verified the inverse-square law to ~few percent, the first quantitative link between terrestrial and celestial physics. The publication of the *Principia* marks the conventional birthdate of classical mechanics as a complete theory.

## 2.8 The eighteenth century: Euler, d'Alembert, Lagrange

The 18th century turned Newton's geometric reasoning into analysis.

**Leonhard Euler** (1707–1783), in *Mechanica* (1736), gave mechanics its first fully analytical treatment — expressing dynamics in differential equations rather than geometric constructions. He derived the equations for rigid body rotation (Euler's equations, §5.4), systematized mechanics notation, and proved that a rigid body has three principal moments of inertia. His *Theoria motus corporum solidorum* (1765) is the founding text of rigid-body dynamics.

**Jean le Rond d'Alembert** (1717–1783) supplied the **principle** bearing his name: the motions of a system of particles with the constraint forces removed equal those produced by the applied forces alone — recasting dynamics as statics of "lost forces." This principle underlies Lagrange's formulation.

**Joseph-Louis Lagrange** (1736–1813), in *Mécanique Analytique* (1788), achieved the theory's first great unification: a single variational principle — the **principle of least action** — from which all equations of motion follow, eliminating the need to analyze constraint forces explicitly. Lagrange's equations of motion in generalized coordinates became the working language of theoretical physics for two centuries. (He reportedly boasted the book contained no diagrams — true in spirit, if not literally.)

Meanwhile **Christian Huygens** (1629–1695) — Newton's rival — had already derived the correct collision laws for elastic bodies and introduced the concept of the center of percussion and of centrifugal force in *Horologium Oscillatorium* (1673). His pendulum-clock work is also the origin of precision time measurement (Part 9).

**Gottfried Wilhelm Leibniz** (1646–1716) contested Newton's momentum conservation with his *vis viva* ("living force", mv²) principle, launching the vis-viva controversy (vis viva vs. momentum) that occupied mechanics until the energy concept resolved it in the 19th century (§2.9).

## 2.9 The nineteenth century: energy, Hamilton, and the critique of foundations

The 19th century's decisive developments:

- **Energy concept formalized**: Helmholtz (1847, "Über die Erhaltung der Kraft") and Mayer independently established conservation of energy as a universal principle, resolving the vis-viva debate — both mv (momentum) and mv² (vis viva) are conserved in different senses; energy is the deeper invariant.
- **William Rowan Hamilton** (1805–1865) reformulated mechanics (1833–34) in terms of **canonical coordinates and momenta**, producing Hamilton's equations — a symmetric first-order system that made mechanics look like optics (Hamilton's analogy between mechanics and wave theory, a hint later fulfilled by quantum mechanics).
- **Simeon Poisson**, **Carl Jacobi** (who made Hamilton's principle rigorous and developed Hamilton–Jacobi theory), **Louis Poinsot** (rotation theory), and **Gaspard Coriolis** (1844, *Théorie mathématique des effets du moment de rotation*) formalized rotating-frame mechanics — the Coriolis force enters physics permanently.
- **Léon Foucault's pendulum** (1851) gave the first public, dramatic experimental demonstration of Earth's rotation, vindicating the Copernican picture dynamically.
- **Ernst Mach** (*Mechanik*, 1883) wrote the first critical history of mechanics and attacked Newton's absolute space — arguing that only *relative* motion is observable and that inertia might originate in interaction with distant matter ("Mach's principle"). Mach's critique, though never fully accepted, profoundly influenced Einstein and is discussed in D05 and D17.
- **Heinrich Hertz** (*Die Prinzipien der Mechanik*, 1894) attempted to reduce mechanics to a geometry of hidden constraints — a program foreshadowing gauge-theoretic and geometric formulations.

## 2.10 The twentieth and twenty-first centuries

- **Henri Poincaré** (*Les méthodes nouvelles de la mécanique céleste*, 1892–99) proved the non-integrability of the general three-body problem and discovered homoclinic tangles — the mathematical seed of chaos theory (developed by Lorenz 1963; full treatment in D49).
- **Emmy Noether** (1918) proved that every continuous symmetry of the action implies a conservation law — placing the conservation laws of mechanics on a symmetry foundation (§10.4).
- **Computer era**: numerical integration (starting with ENIAC lunar ephemerides, 1960s) made high-precision N-body mechanics routine; modern ephemerides (JPL DE440/441) integrate Newtonian + post-Newtonian equations for the whole solar system.
- **Precision era**: torsion balances, lunar laser ranging, MICROSCOPE (2017) test the foundations — equivalence principle to ~10⁻¹⁵ — keeping classical mechanics itself an experimental science.
- **Frontier applications**: LISA Pathfinder technology demonstration, space debris dynamics, asteroid deflection missions (DART 2022 — a direct application of momentum conservation), and gravitational-wave astronomy's use of classical mechanics for detector modeling (D35, D45).

## 2.11 Historical controversies and corrected myths

- **Impetus vs. inertia**: Buridan's dissipating impetus is not inertia — it is an internal causal account; Newton's first law is kinematic and requires no cause for continued motion. Commonly conflated in popular accounts.
- **Vis viva**: Leibniz's mv² vs. Descartes'/Newton's mv — resolved by the energy concept; both are meaningful but energy is conserved more generally (vis viva fails for dissipative systems).
- **Absolute space**: Newton's bucket argument vs. Mach's relational critique — unresolved philosophically until GR (D17), which replaced absolute space with a dynamical metric. Mach's principle survives only in modified forms.
- **Priority disputes**: calculus (Newton/Leibniz), energy conservation (Mayer/Helmholtz/Joule), and the inverse-square law's partial anticipation by Hooke, Wren, and Halley — Newton acknowledged these "guesses" in the *Principia*'s Scholium but rightly claimed the synthesis and proof.
- **The Leaning Tower myth**: Galileo's dropping-bodies experiment is likely apocryphal; the inclined-plane argument is the real evidence — a case study in separating legend from history.
- **"Newton invented calculus for the Principia"**: he used geometric limits-fluxions; Leibniz's notation, not Newton's, became the working language — an instructive lesson in notation's role in theory propagation.

**Part 2 complete.**

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

## 3.1 Space, time, matter, motion

Newtonian mechanics posits a **three-dimensional Euclidean space** and a **one-dimensional absolute time**. Space is homogeneous and isotropic; time flows uniformly and identically for all observers. *Matter* is idealized as point masses or extended bodies with mass and (for rigid bodies) shape. *Motion* is change of position with time: position **r**(t), velocity **v** = d**r**/dt, acceleration **a** = d²**r**/dt². These are the kinematic primitives; everything else is defined from them.

## 3.2 Inertial frame

A **reference frame** is a coordinate system with a clock. An **inertial frame** is one in which a body free of forces moves with constant velocity — equivalently, where Newton's first law holds literally. All inertial frames are related by Galilean transformations (uniform relative velocity, possibly rotated). The existence of inertial frames is an empirical postulate of mechanics, verified to extraordinary precision (Part 8); whether "the" inertial frame is absolute or merely a convenient fiction is a foundational question deferred to D05/D17.

## 3.3 Mass

**Mass** m appears in three conceptually distinct roles that experiment shows are proportional:

- **Inertial mass**: resistance to acceleration, m = F/a.
- **Passive gravitational mass**: response to gravity, F_g = m_g g.
- **Active gravitational mass**: source strength of gravitational field.

Newton treated them as identical; Eötvös experiments (1900–1922) and modern MICROSCOPE (2017, η ≈ (0.5±1.3)×10⁻¹⁵... reported bound |η| < 2.7×10⁻¹⁵) confirm equality to ~15 decimal places. This equality is the **equivalence principle** — the deepest experimental fact of classical mechanics, and the seed of general relativity (D17). Distinguishing these masses is a common source of confusion; they are operationally different measurements of the same quantity.

## 3.4 Force

A **force** **F** is the cause of change of motion: it is defined operationally through its effect (acceleration produced) or through a force law (gravity, spring, friction). Forces are vectors, obey superposition (**F**_net = Σ**F**_i), and are classified as:

- **Contact forces**: normal, friction, tension, spring — mediated by microscopic EM interactions (D27/D39).
- **Field forces**: gravity — acts at a distance through a field (or, in Newton's original view, instantaneously).
- **Constraint forces**: forces enforcing geometric constraints (normal on a surface, tension in a string) — idealized as whatever is needed to maintain the constraint.

A force is not a substance or a property of a body alone; it is a relation between bodies (or body and field). "Force" as a vague push/pull is inadequate — every force in mechanics has a mathematical law (Part 5).

## 3.5 Momentum

**Linear momentum** **p** = m**v** (for a particle; Σm_i**v**_i for systems). Newton's second law is dp/dt = **F**_net. **Impulse** **J** = ∫**F**dt = Δ**p**. **Conservation of momentum**: for an isolated system (net external force zero), total momentum is constant — a theorem following from the second law, elevated to a principle for systems where internal forces cancel by Newton's third law. Momentum conservation is the most general and useful conservation law in mechanics — it holds even in inelastic collisions where energy does not.

## 3.6 Energy

**Kinetic energy** T = ½mv² (particle); **potential energy** V(**r**) defined (for conservative forces) by **F** = −∇V; **work** W = ∫**F**·d**r**. For a single particle under conservative forces, E = T + V is constant — conservation of mechanical energy. Work–energy theorem: W_net = ΔT always holds (conservative or not); only for conservative forces does W decompose into −ΔV.

Energy is scalar and frame-dependent (T depends on the frame's velocity), unlike momentum which is conserved under Galilean boosts in a specific way. The distinction energy-vs-momentum is a frequent source of confusion: a ball at rest in a moving train has zero KE in the train frame but nonzero in the ground frame — while momentum conservation applies to the *system*, not to individual bodies in arbitrary frames.

## 3.7 Angular momentum

**Angular momentum** **L** = **r** × **p**; **torque** **τ** = **r** × **F**; d**L**/dt = **τ**_net. For central forces (∝ radial), torque vanishes and **L** is conserved — the deep reason orbits are planar and sweep equal areas. For extended bodies, **L** = **I**·**ω** and Euler's equations govern rotation (Part 5).

## 3.8 Center of mass

The **center of mass** **R** = Σm_i**r**_i / M obeys M**R̈** = **F**_net,external — the whole system moves as a particle of mass M located at **R**, regardless of internal forces. This theorem reduces every isolated two-body problem to a one-body problem plus relative-coordinate motion. Internal forces cannot accelerate the CM — the reason a person cannot lift themselves by their bootstraps.

## 3.9 Oscillation concepts

An **equilibrium** is a state with zero net force; **stable** if small displacements produce restoring forces. A **restoring force** proportional to displacement (F = −kx) gives **simple harmonic motion**; the natural frequency ω₀ = √(k/m). **Damping** dissipates energy; **driving** adds energy; **resonance** is the large-amplitude response when drive frequency ≈ natural frequency. These concepts recur in every wave/field theory (D10, D12, D49).

## 3.10 Continuum concepts (introductory)

A **continuum** treats matter as a continuous distribution; **pressure** p is isotropic normal stress; **hydrostatic equilibrium** requires ∇p = ρ**g**. Full stress-tensor mechanics → D09. Classical mechanics' point-particle limit is recovered as the continuum's atomic-scale limit — a bridge to D27/D39.

## 3.11 Terminology distinctions (critical pairs)

| Pair | Distinction |
|---|---|
| Mass vs weight | Mass is intrinsic (kg); weight is gravitational force (N), varies with location/planet. |
| Speed vs velocity | Speed is scalar |v|; velocity is vector **v**. |
| Momentum vs kinetic energy | p = mv (vector, conserved in collisions); T = ½mv² (scalar, not conserved in inelastic collisions). |
| Impulse vs work | J = ∫F dt = Δp; W = ∫F·dr = ΔT. Different physical dimensions, different conservation partners. |
| Torque vs moment of force | Same quantity; "moment of force" is the engineering synonym for torque. |
| Action vs energy | Action S = ∫L dt (or ∫p dq) has units of angular momentum; energy has units of work. Hamilton's principle uses action, not energy. |
| Inertial vs gravitational mass | Operationally distinct measurements, experimentally equal (§3.3). |
| Conservative vs nonconservative force | Conservative: work path-independent, ∇×**F** = 0; nonconservative: friction, drag, magnetic (on moving charges — though magnetic forces do no work). |

## 3.12 Common misconceptions catalog

- "Force causes velocity" — force causes *change* of velocity (acceleration). Uniform motion needs no force.
- "Heavier objects fall faster" — false absent air resistance; a product of Aristotelian intuition corrected by Galileo.
- "Centrifugal force is real" — it is a fictitious force appearing only in rotating frames (§7.10); in inertial frames the object simply tends to move straight.
- "Newton's third law pairs act on the same body" — they act on *different* bodies; they cannot cancel on a single object.
- "Energy is always conserved" — only for isolated systems with conservative forces; friction converts mechanical energy to heat (D06/D07).
- "The heavier truck and lighter car in a collision exchange the same momentum" — they exchange the same *impulse* (momentum change is equal and opposite); energies differ.

**Part 3 complete.**

---

## SESSION CONTINUITY RECORD (Installment 02)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        01 — Classical Mechanics
CURRENT DOCUMENT ID:   PHYS-D01
CURRENT PART:          3 (complete)
CURRENT CHAPTER:       Ch. 2–3 (Parts 2–3 complete)
COMPLETED SECTIONS:    Parts 1, 2, 3 in full (all 11 history subsections; all 12 concept subsections)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 4–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~4,800 of 75,000 (~6.4%)
SOURCES CONSULTED:     Same tier set as Inst-01; Whittaker; Dijksterhuis; Koyré; Cohen; MICROSCOPE PRL 2017
EQUATIONS DOCUMENTED:  dp/dt=F stated; F=ma implicit; ω₀=√(k/m); s=½at² stated
IMPORTANT CONCEPTS ESTABLISHED: inertial frame; three masses & equivalence principle;
                       force taxonomy; momentum/energy/angular momentum; CM theorem;
                       SHM/oscillation vocabulary; 11 terminology distinctions; 6 misconceptions
CROSS-REFERENCES CREATED: D02 (action principle), D05 (Mach/absolute space), D07 (heat),
                       D16/D17 (relativistic/GR limits), D27/D39 (contact forces), D49 (Poincaré/chaos)
UNRESOLVED RESEARCH QUESTIONS: none
KNOWN ERRORS REQUIRING REVIEW: MICROSCOPE η bound — verify exact reported value at Part 8
EXACT NEXT GENERATION TASK: PHYS-D01-Inst-03.md — Part 4 Mathematical Foundations
                       (vectors, ODEs, curvilinear coords, variational calculus)
                       followed by Part 5 Laws/Equations if space permits.
```
