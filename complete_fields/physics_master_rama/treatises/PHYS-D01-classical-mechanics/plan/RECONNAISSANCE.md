---
title: "PHYS-D01 CLASSICAL MECHANICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D01-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (6–8 installments)"
---
# PHYS-D01 CLASSICAL MECHANICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D01-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (6–8 installments)

## 1. Discipline identity

Classical mechanics is the study of motion, forces, energy, and the structure of space and time for bodies whose speeds are negligible compared with c and whose dimensions are macroscopic. It is the first quantitative physical theory and the template for all of physics: the concepts of state, equation of motion, conservation law, symmetry, and approximation limit are born here.

## 2. Scope

**In scope:** Newtonian particle and rigid-body dynamics; Lagrangian/Hamiltonian mechanics at introductory–intermediate level; gravitation (Newtonian); oscillations; non-inertial frames and fictitious forces; celestial mechanics (Newtonian); continuum mechanics *preliminaries* (stress concept, hydrostatic equilibrium — full continuum mechanics → D09); variational principles (introductory — full treatment → D02); collisions and scattering (classical); dissipative systems (friction, drag — phenomenological level).

**Out of scope (deferred):**
- Full analytical mechanics formalism → **D02** (D01 uses Lagrange/Hamilton equations as tools, does not develop canonical transformations, action-angle variables, or Hamilton–Jacobi theory).
- Relativistic mechanics → **D16**; quantum mechanics → **D20**.
- Turbulence and advanced fluid dynamics → **D08**; elasticity → **D09**; acoustics → **D10**.
- Celestial mechanics precision work (perturbation theory, three-body problem advanced) → **D31/D35** for modern treatments; D01 covers Newtonian two-body and introductory N-body.
- Chaos theory → **D49** (D01 covers damped/driven oscillators and mentions sensitive dependence; full treatment deferred).

## 3. Branch/subdiscipline map

1. Kinematics (1D, 2D, 3D; curvilinear coordinates; relative motion)
2. Newtonian dynamics (forces, free-body analysis, systems of particles, momentum, energy, angular momentum, work-energy, impulse)
3. Central forces and orbital motion (Kepler problem, effective potential, scattering)
4. Rigid body mechanics (rotation, moments of inertia, Euler equations, top dynamics, rolling)
5. Oscillations and waves (SHM, damped/driven oscillators, coupled oscillators intro, normal modes intro)
6. Gravitation (Newton's law, shell theorems, tidal forces, orbital mechanics)
7. Non-inertial frames (rotating frames, Coriolis, centrifugal, Foucault pendulum)
8. Variational/Lagrangian/Hamiltonian mechanics (introductory level)
9. Dissipative and nonequilibrium classical systems (friction, drag, energy methods)
10. Celestial mechanics (two-body problem, orbital elements, transfer orbits, intro N-body)
11. Historical development (Babylonian→Greek→Islamic→Renaissance→Galileo→Newton→Euler→Lagrange→Hamilton→20th c. formalization)
12. Continuum preliminaries (hydrostatics, continuum hypothesis)

## 4. Mathematical prerequisites

Algebra, trigonometry, plane & solid geometry, differential & integral calculus of one variable, vectors (dot/cross products), elementary ODEs (separable, linear first-order, second-order linear constant-coefficient), basic complex numbers (for damped oscillators). D03 supplies: curvilinear coordinate formalism, tensor notation, variational calculus, ODE existence/uniqueness, stability theory.

## 5. Notation conventions (fixed for this treatise)

- Inertial frame: standard Cartesian **r** = (x, y, z); unit vectors î, ĵ, k̂.
- Time derivatives: ṙ = dr/dt; r̈ = d²r/dt².
- Force **F**, mass m, momentum **p** = m**v**, kinetic energy T = ½mv², work W, potential energy V, total E = T + V.
- Angular quantities: **L** = **r** × **p**, torque **τ** = **r** × **F**, moment of inertia I, angular velocity **ω**.
- Lagrangian ℒ = T − V; Hamiltonian H = T + V (natural systems).
- SI units throughout; g = 9.80665 m/s² standard gravity (exact, conventional); G = 6.67430×10⁻¹¹ m³kg⁻¹s⁻² (CODATA 2022).

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D02 Analytical Mechanics | D01 derives Newton's laws from d'Alembert/Gauss minimally; Lagrange/Hamilton used as calculational tools. Canonical transformations, Poisson brackets (beyond elementary), Hamilton–Jacobi, action-angle → D02. |
| D03 Mathematical Physics | D01 uses ODE/variational results as stated tools; proofs of existence/uniqueness, Green's functions → D03. |
| D04 Measurement | D01 defines physical quantities; metrological detail → D04. |
| D05 Foundations | Interpretational questions (determinism, absolute space, Mach's principle) → D05; D01 presents physics as practiced. |
| D08 Fluids | Hydrostatics in D01 (Part 7); Navier–Stokes, turbulence → D08. |
| D09 Continuum | Stress tensor, elasticity → D09; D01 covers rigid bodies and point-particle continuum limit only. |
| D16 SR | Relativistic corrections to mechanics → D16; D01 notes where classical fails (v→c). |
| D20 QM | Correspondence limit noted; full QM → D20. |
| D49 Chaos | D01 covers linear oscillators; nonlinear dynamics, bifurcations, chaos → D49. |
| D31 Astrophysics | Orbital mechanics applications (planetary orbits, spacecraft) stay in D01; modern celestial mechanics, exoplanets, N-body simulations → D31/D42. |

## 7. Key figures and their canonical contributions (verified)

- Ancient: Babylonian astronomy; Aristotelian physics (impetus-like ideas); Archimedes (buoyancy, levers, center of gravity); Hipparchus/Ptolemy (epicycles); medieval: Ibn al-Haytham, Jean Buridan (impetus theory), Nicole Oresme.
- Renaissance: Copernicus (1543), Kepler (1609/1619 laws), Galileo (1604 falling bodies, 1638 Two New Sciences), Descartes (inertia, conservation of motion).
- Newton: Principia 1687 — three laws, universal gravitation, laws of motion, corpuscular optics aside.
- 18th c.: Huygens (centrifugal force, pendulum clocks, collision laws), Leibniz (vis viva, calculus), Euler (Mechanica 1736, rigid body equations), d'Alembert principle 1743, Lagrange (Mécanique analytique 1788).
- 19th c.: Hamilton (1833/1834 reformulation), Jacobi, Poisson, Coriolis (1844, Coriolis force), Foucault pendulum 1851, Maxwell (kinetic theory of gases — statistical side → D07), Hertz (contact mechanics), Mach (critique of Newton, Mechanics 1883).
- 20th c.: Poincaré (three-body problem, recurrence), Noether (1918, though conservation laws earlier), chaos seeds (Lorenz 1963 → D49), computer-era celestial mechanics.
- Living frontier: precision tests of equivalence principle, LISA/pathfinder, solar-system ephemerides.

## 8. Landmark experiments/evidence

- Galileo's inclined-plane and falling-body arguments (thought + semi-quantitative).
- Kepler's laws from Tycho Brahe's data (1600s).
- Newton's lunar test / Cavendish experiment 1797–98 (G measurement).
- Foucault pendulum 1851 (Earth's rotation).
- Eötvös torsion balance experiments (1900–1922; modern MICROSCOPE 2017, σ(η)~10⁻¹⁵).
- Millikan oil drop (charge quantization — borderline D04/D18 but mechanics of droplets relevant).
- Modern: lunar laser ranging (tests of equivalence principle & G), torsion balances, atom interferometry gravimeters.

## 9. Research literature (primary anchors)

Tier-1 primary: Newton Principia (1687); Kepler Astronomia Nova (1609); Galileo Discorsi (1638); Euler Mechanica (1736); Lagrange Mécanique analytique (1788); Hamilton papers (1833–34); Mach Mechanics (1883); Poincaré Les méthodes nouvelles (1892–99).
Tier-2 texts (candidate set, verified real): Goldstein, Poole & Safko *Classical Mechanics* (3rd ed., 2002); Landau & Lifshitz *Mechanics* (Course of Theoretical Physics vol. 1); Arnold *Mathematical Methods of Classical Mechanics*; Marion & Thornton *Classical Dynamics of Particles and Systems*; Taylor *Classical Mechanics*; Fowles & Cassiday *Analytical Mechanics*; Morin *Introduction to Classical Mechanics*; Greiner *Classical Mechanics: Systems of Particles and Hamiltonian Dynamics*; José & Saletan *Classical Dynamics*; Hand & Finch *Analytical Mechanics*; Routh; Whittaker *A Treatise on the Analytical Dynamics of Particles and Rigid Bodies* (historical anchor); Synge & Griffith *Principles of Mechanics*; Corben & Stehle; Kibble & Berkshire *Classical Mechanics*; Greenwood *Classical Dynamics*; Gregory *Classical Mechanics*; Doughty *Lagrangian Interaction*; Fasano & Marmi.
Tier-3: IAU resolutions, CODATA, JPL Horizons documentation, IERS Conventions.

## 10. Known pitfalls to avoid

- Centrifugal/Coriolis sign errors — standardize conventions early.
- Coriolis "causes" hurricanes myth — present correctly (needs latitude, pressure gradients; Coriolis organizes but doesn't drive).
- Effective potential misuse for non-central forces.
- Confusing work-energy with momentum conservation domains.
- Presenting Lagrangian mechanics as merely "energy minus potential" — action principle is primary.
- Inertia vs. mass conflation; distinguish inertial/passive/gravitational mass experimentally.
- "Forces" in general relativity are coordinate artifacts — flag domain boundary.
- Historical misattribution: impetus ≠ inertia; vis viva debates; Hamilton's priority vs. Jacobi.

## 11. Completion criteria for this treatise

All 15 parts developed; ≥50k words (target 75k); audit file `audit/PHYS-D01_AUDIT.md` signed off before COMPLETE status.
