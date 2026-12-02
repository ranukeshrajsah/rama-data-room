---
title: "PHYSICS DOMAIN 01 — CLASSICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/installments/PHYS-D01-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D01
department: "I — Foundations of Physics"
domain_number: 01
domain_title: Classical Mechanics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "2,058 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (of variable count; see continuity record)"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, elementary calculus, basic vectors, elementary differential equations"
primary_subjects: "Newtonian mechanics, kinematics, dynamics, rigid bodies, gravitation, oscillations, celestial mechanics"
related_domains: "PHYS-D02 (Analytical Mechanics), PHYS-D03 (Mathematical Physics), PHYS-D08, PHYS-D09, PHYS-D16, PHYS-D20, PHYS-D31, PHYS-D49"
mathematical_requirements: "Vector calculus, ODEs, variational calculus (introductory), curvilinear coordinates"
experimental_requirements: "None assumed; experiments documented in Part 8"
primary_sources: "Newton Principia (1687); Kepler Astronomia Nova (1609); Galileo Discorsi (1638); Lagrange (1788); Hamilton papers (1833–34)"
secondary_sources: "Goldstein et al.; Landau–Lifshitz Mechanics; Arnold; Whittaker; Morin; Greiner"
known_limitations: "Installments 2–8 pending; Parts 2–15 incomplete"
next_installment: "PHYS-D01-Inst-02.md (Part 2 continued + Part 3)"
---
# PHYSICS DOMAIN 01 — CLASSICAL MECHANICS

```
DOCUMENT ID:            PHYS-D01
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          01
DOMAIN TITLE:           Classical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      2,058 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (of variable count; see continuity record)
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors, elementary differential equations
PRIMARY SUBJECTS:       Newtonian mechanics, kinematics, dynamics, rigid bodies, gravitation, oscillations, celestial mechanics
RELATED DOMAINS:        PHYS-D02 (Analytical Mechanics), PHYS-D03 (Mathematical Physics), PHYS-D08, PHYS-D09, PHYS-D16, PHYS-D20, PHYS-D31, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, ODEs, variational calculus (introductory), curvilinear coordinates
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Newton Principia (1687); Kepler Astronomia Nova (1609); Galileo Discorsi (1638); Lagrange (1788); Hamilton papers (1833–34)
SECONDARY SOURCES:      Goldstein et al.; Landau–Lifshitz Mechanics; Arnold; Whittaker; Morin; Greiner
KNOWN LIMITATIONS:      Installments 2–8 pending; Parts 2–15 incomplete
NEXT INSTALLMENT:       PHYS-D01-Inst-02.md (Part 2 continued + Part 3)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 §§2.1–2.5 · **Evidence classification:** Level A claims marked where relevant.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D01 Classical Mechanics: Projectile range vs drag coefficient](assets/plots/projectile_drag.png) <!-- asset:PHYS-D01-projectile_drag.png -->
## 1.1 Formal definition

**Classical mechanics** is the branch of physics that describes the motion of material bodies and the action of forces upon them, using the concepts of continuous space, continuous time, definite position and velocity, and forces that depend on positions, velocities, and time — within the domain of validity in which velocities are small compared with the speed of light and the systems considered are not in the regime where quantum effects dominate.

The word *mechanics* derives from the Greek *mēkhanē* (μηχανή), originally meaning a device or contrivance for producing motion — a lever, a pulley, a siege engine — and by extension the art of designing such devices. The term entered scientific Latin as *mechanica* and was used by Galileo, Huygens, and Newton to denote the mathematical science of motion and force. *Classical* is the retrospective qualifier distinguishing the theory from its quantum (D20–D25) and relativistic (D16–D17) successors; it was not part of Newton's own title, since for him the theory simply *was* the mechanics of nature.

At its core, classical mechanics answers three questions about any system: **where is it** (state), **how does it move** (equation of motion), and **what is conserved** (invariants). Every subsequent physical theory inherits this triad.

## 1.2 Objects of investigation

The discipline studies, in order of increasing complexity:

1. **Point particles** — idealized bodies with mass but negligible extent. The workhorse model: planets as points, electrons *not* (they require quantum mechanics), baseballs approximately.
2. **Systems of particles** — collections interacting through forces; the center-of-mass theorem reduces many problems to an effective single particle plus internal (relative) motion.
3. **Rigid bodies** — extended bodies whose internal distances are fixed; the relevant generalization when rotation matters (flywheels, tops, spacecraft, molecules in the rigid-rotor approximation).
4. **Deformable bodies** — mentioned only as the boundary of the theory; elasticity and continuum mechanics are treated in D09.
5. **Newtonian gravitational fields** — the one "field" classical mechanics owns; treated both as action-at-a-distance (Newton's original formulation) and as a field with potential (the modern reading, bridging to D11 and D16).

Explicitly *not* objects of classical mechanics: electromagnetic fields as dynamical entities (D11–D12), quantum fields (D21), spacetime geometry as dynamical (D17).

## 1.3 Central questions

- Given the forces on a body and its state at one instant, what is its state at all later times? (Deterministic prediction — Cauchy problem for ODEs.)
- Which quantities remain constant during the motion, and why? (Conservation laws.)
- How do systems of many bodies behave — can they be reduced, and when does reduction fail? (Integrability, chaos — preview of D49.)
- How does motion appear from different reference frames, including accelerating and rotating ones? (Frame theory.)
- What are the precise limits of validity of the theory — where does it fail, and what replaces it? (Correspondence with D16 and D20.)

## 1.4 Boundaries of the discipline

Classical mechanics fails, and successor theories are required, in three regimes:

- **High velocity** (v ≲ c): Newtonian momentum and energy are approximations; relativistic mechanics (D16) is required. The classical formulas remain accurate to order (v/c)² — for Earth's orbital motion v/c ≈ 10⁻⁴, corrections ~10⁻⁸, measurable only with modern precision.
- **Small action** (S ≲ ℏ): quantum mechanics (D20) governs; classical mechanics emerges as the ℏ→0 limit.
- **Strong gravity** (GM/rc² ≲ 1): general relativity (D17) required.

Within its domain, classical mechanics is not an approximation to be improved but an *exact* self-consistent theory — Level A (established) within its domain of validity. Its domain boundary is itself a quantitative question answered by experiment (Part 12).

## 1.5 Relationship to neighboring fields

Classical mechanics is the **first physical theory** and the **template of physical theorizing**: the concepts of state space, equation of motion, symmetry→conservation, variational principle, and controlled approximation are invented here and reappear in every later domain. It is also the **workhorse of engineering and celestial mechanics** — orbital prediction, structural dynamics, robotics, and virtually all macroscopic technology presuppose it. Philosophically, it is the arena where debates over determinism, absolute space, and the nature of force were first fought (see D05).

## 1.6 Major branches and subdisciplines

As mapped in the plan: Newtonian particle dynamics; rigid-body dynamics; gravitation and celestial mechanics; oscillation theory; non-inertial frame mechanics; variational/Lagrangian/Hamiltonian formulations (developed fully in D02); continuum preliminaries; and the statistical/nonequilibrium extensions (D07, D49, D50).

## 1.7 Contemporary relevance

Classical mechanics remains the daily computational engine of: astrodynamics and spacecraft navigation (JPL ephemerides integrate Newtonian + post-Newtonian equations); structural and mechanical engineering; molecular dynamics (the classical limit of quantum chemistry — D39/D42); robotics and vehicle dynamics; and precision tests of fundamental physics, where deviations *from* classical predictions are the signal (equivalence principle tests, MICROSCOPE 2017; see Part 8).

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Sections 2.1–2.5 in this installment; 2.6–2.11 in Installment 2.)*

## 2.1 Prehistory: Babylonian and Chinese astronomy

Long before a mathematical theory of motion existed, astronomy produced the first quantitative kinematics. Babylonian astronomers (c. 1800–500 BCE) developed arithmetic schemes — epicycles and zigzag functions — that predicted planetary positions to within a few arcminutes. Their aim was predictive, not causal: they described *where* bodies appear to move, not *why*. The Chinese tradition (Shi Shen, Zhang Heng, c. 2nd century BCE–2nd century CE) independently produced eclipse prediction and star catalogs; the *Kaifeng* star map of 1092 and Su Song's 11th-century escapement show sophisticated instrumental kinematics, though no dynamical theory comparable to later mechanics emerged.

The crucial pre-mechanical achievement was **kinematics without dynamics**: accurate description of motion decoupled from its causes. This separation — geometry of motion vs. physics of force — is the conceptual seed of mechanics itself.

## 2.2 Greek natural philosophy and the failure of the qualitative tradition

Greek physics, from the Presocratics through Aristotle (384–322 BCE), asked the right questions but answered them qualitatively. Aristotle's *Physics* distinguished natural motion (toward or away from the natural place) from violent motion (requiring a mover); his dynamics implied, among other things, that a projectile should fall straight down the instant it leaves the thrower — an idea empirically false but never tested in his framework because the framework admitted no quantitative test.

The quantitative failure is instructive: Aristotle's system lacked (i) a concept of inertial motion, (ii) a mathematical law of motion, and (iii) an experimental methodology. It dominated European physics for ~2,000 years precisely because it was philosophically coherent — a warning that coherence is not evidence.

## 2.3 Hellenistic and Islamic mechanics: Archimedes to Buridan

**Archimedes** (c. 287–212 BCE) is the first mathematical physicist: *On the Equilibrium of Planes* treats the lever law quantitatively; *On Floating Bodies* derives buoyancy and centers of gravity with effectively modern rigor. His mechanics is statics — equilibrium, not motion — but it establishes the paradigm: idealize, axiomatize, prove.

**Hero of Alexandria** (1st century CE) described the aeolipile (steam sphere) and mechanical linkages; **Pappus** and others extended statics. In the Islamic golden age, **al-Bīrūnī**, **Ibn Sīnā** (Avicenna), and **al-Battānī** advanced kinematics and impetus-like ideas; **Jean Buridan** (c. 1295–1358, Paris) developed the **theory of impetus** — a projectile continues moving because the thrower impresses upon it a *vis impressa* that gradually dissipates. This is historically the closest medieval anticipation of inertia: Buridan even used impetus to explain why a stone continues farther when thrown harder, and why heavenly bodies need no continuous mover — anticipating, without quite reaching, Newton's first law.

**Nicole Oresme** (c. 1323–1382) analyzed uniformly accelerated motion graphically (the "Merton rule" of the Oxford calculators, c. 1330–1350): distance covered under constant acceleration equals that of uniform motion at the mean velocity — a theorem later rediscovered as the kinematic equation s = v₀t + ½at².

## 2.4 The Copernican revolution and Kepler's laws

**Copernicus** (*De revolutionibus*, 1543) relocated the center of planetary motion from Earth to the Sun. The move was initially kinematic — epicycles remained — but it transformed the problem: if planets orbit the Sun, their motions become a *dynamical* question about one central body rather than a bookkeeping problem about a displaced observer.

**Tycho Brahe** (1546–1601) supplied the data: pre-telescopic instruments (quadrants up to ~2 m) measured planetary positions to ~1–2 arcminutes — an order of magnitude better than Ptolemy. His student **Johannes Kepler** spent a decade reducing Mars data.

Kepler's achievement (1609, *Astronomia Nova*; 1619, *Harmonices Mundi*) was to discover that the orbit is an **ellipse with the Sun at a focus**, that equal areas are swept in equal times (a statement of angular-momentum conservation, though Kepler did not frame it so), and that T² ∝ a³ for planetary periods and semimajor axes. These are the first quantitative *dynamical* laws in physics: not descriptions of where planets appear, but constraints on how they must move. Kepler's physics was wrong in detail — he proposed magnetic forces from the Sun — but the laws themselves are exact consequences of Newtonian gravity, as Part 7 will show.

## 2.5 Galileo: the birth of dynamics

Galileo Galilei (1564–1642) supplied the missing concept: **inertia**. In *Dialogo* (1632) and *Discorsi* (1638) he argued, against both Aristotle and Buridan, that a body in motion persists in uniform motion unless acted upon — the qualitative first law. His quantitative contributions:

- **Law of falling bodies**: all bodies fall with the same acceleration regardless of mass or composition (neglecting air resistance). Established by inclined-plane experiments — dilute gravity by the incline, dilute time by water clocks and pulse counts.
- **Projectile motion**: horizontal uniform motion + vertical accelerated motion compose independently — the first correct vector decomposition of motion.
- **Parabolic trajectory** of projectiles; the principle of relativity of uniform motion (the famous ship-cabin argument).
- **Time-squared law** for acceleration: distance ∝ t², the kinematic core of s = ½at².

Galileo's method is as important as his results: idealization (frictionless planes, no air), mathematical formulation, and experimental test — the modern scientific method in mechanics. His famous (probably apocryphal) Leaning Tower experiment symbolizes, but does not establish, the claim; the inclined-plane argument is the real evidence. His work deliberately stopped at terrestrial mechanics; the connection to celestial motion was Newton's synthesis.

---

*Installment 1 ends at §2.5. Installment 2 continues Part 2 (§§2.6–2.11: Descartes through 20th-century formalization) and completes Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        01 — Classical Mechanics
CURRENT DOCUMENT ID:   PHYS-D01
CURRENT PART:          2 (historical development, through §2.5)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2)
COMPLETED SECTIONS:    Blueprint; D01 reconnaissance; TOC/allocation; bibliography (45 entries);
                       Part 1 complete; Part 2 §§2.1–2.5
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.6–2.11; Parts 3–15 (see TOC)
APPROXIMATE WORD COUNT: ~2,060 of 75,000 target (~3%)
SOURCES CONSULTED:     Newton 1687; Kepler 1609/1619; Galileo 1638; standard histories
                       (Dijksterhuis, Koyré, Cohen); CODATA 2022 constants
EQUATIONS DOCUMENTED:  none yet (Part 5 pending); s=½at² previewed verbally
IMPORTANT CONCEPTS ESTABLISHED: inertia; kinematics vs dynamics; epicycles;
                       impetus theory; vis viva (previewed); ellipse+focus; equal areas; T²∝a³
CROSS-REFERENCES CREATED: D02 (analytical mechanics), D05 (philosophy), D16/D20 (limits), D49 (chaos preview)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D01-Inst-02.md — Part 2 §§2.6–2.11
                       (Descartes→Newton→Euler→Lagrange→Hamilton→20th c., incl. controversies)
                       then Part 3 complete. NOTE: realized installment size is ~2,000 words;
                       TOC installment count revised upward accordingly (target ~35–40 installments
                       or larger consolidated writes; plan file to be updated).
```
