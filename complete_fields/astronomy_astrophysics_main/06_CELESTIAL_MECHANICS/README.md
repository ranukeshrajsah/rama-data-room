---
title: "06_CELESTIAL_MECHANICS — Department Index"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/06_CELESTIAL_MECHANICS/README.md
document_type: index
last_reviewed: 2026-11-30
---
# 06_CELESTIAL_MECHANICS — Department Index

Celestial mechanics: orbital dynamics, perturbation theory, resonances,
stability, tides, spin–orbit coupling, rotation, scattering, migration,
chaos, galactic dynamics, and relativistic orbital motion. All files
follow `01_CORPUS_ARCHITECTURE/STANDARDS.md` (metadata block, evidence
labels, bibliography, glossary, equation index).

Status legend: DRAFT COMPLETE = full first draft, not yet audited.

| # | File | Title | Status | Words |
|---|------|-------|--------|-------|
| 69 | `two_body_orbital_mechanics.md` | Two-Body Orbital Mechanics — reduced mass, vis-viva, conic sections | DRAFT COMPLETE | ~1,985 |
| 70 | `three_body_problem.md` | Three-Body Problem — Euler/Lagrange solutions, Poincaré, numerical methods | DRAFT COMPLETE | ~2,470 |
| 71 | `n_body_dynamics.md` | N-Body Dynamics — Newtonian gravity, integrators, star clusters | DRAFT COMPLETE | ~1,550 |
| 72 | `orbital_elements_determination.md` | Orbital Elements — six Keplerian elements, determination from observations | DRAFT COMPLETE | ~1,819 |
| 73 | `keplerian_orbits.md` | Keplerian Orbits — Kepler's laws, conic sections, orbital mechanics | DRAFT COMPLETE | ~1,355 |
| 74 | `perturbation_theory.md` | Perturbation Theory — secular, resonant, averaging methods | DRAFT COMPLETE | ~1,701 |
| 75 | `resonances_and_orbital_stability.md` | Resonances & Orbital Stability — mean-motion, secular, Kirkwood gaps | DRAFT COMPLETE | ~4,016 |
| 76 | `lagrangian_hamiltonian_mechanics.md` | Lagrangian/Hamiltonian Mechanics — variational principles, canonical formalism | DRAFT COMPLETE | ~3,972 |
| 77 | `restricted_three_body_problem.md` | Restricted Three-Body Problem — CR3BP, effective potential, Jacobi integral | DRAFT COMPLETE | ~2,843 |
| 78 | `lagrange_points.md` | Lagrange Points — five equilibrium points, Hill radius, Trojans, halo orbits | DRAFT COMPLETE | ~4,016 |
| 79 | `tidal_forces_and_evolution.md` | Tidal Forces & Evolution — tidal potential, Darwin equations, Roche limit | DRAFT COMPLETE | ~4,120 |
| 80 | `spin_orbit_coupling.md` | Spin–Orbit Coupling — resonances, obliquity, Cassini states, tidal locking | DRAFT COMPLETE | ~3,816 |
| 81 | `rotational_dynamics.md` | Rotational Dynamics — Euler equations, Chandler wobble, YORP, tumbling | DRAFT COMPLETE | ~3,614 |
| 82 | `gravitational_scattering.md` | Gravitational Scattering — hyperbolic encounters, focusing, dynamical friction | DRAFT COMPLETE | ~3,867 |
| 83 | `orbital_migration.md` | Orbital Migration — Type I/II/III disk migration, Kozai, scattering | DRAFT COMPLETE | ~3,910 |
| 84 | `dynamical_chaos.md` | Dynamical Chaos — Lyapunov exponents, KAM, Solar System stability | DRAFT COMPLETE | ~3,697 |
| 85 | `galactic_dynamics.md` | Galactic Dynamics — rotation curves, dark matter, streams, Galactic center | DRAFT COMPLETE | ~3,785 |
| 86 | `relativistic_orbital_dynamics.md` | Relativistic Orbital Dynamics — perihelion precession, Shapiro, GW decay | DRAFT COMPLETE | ~3,926 |

## Department notes

- **Core equations covered in full**: vis-viva and orbital energy (69);
  reduced-mass two-body reduction (69); CR3BP effective potential and
  Lagrange-point quintics (77/78); Hill radius and Roche limit (78/79);
  tidal potential expansion, Darwin equations, tidal heating (79);
  Euler rigid-body equations, free nutation, YORP scaling (81); exact
  scattering angle, gravitational focusing, Chandrasekhar friction (82);
  Type I/II migration timescales, gap-opening, Kozai timescale (83);
  Lyapunov exponents, KAM theorem, Chirikov overlap (84); rotation curve,
  epicyclic frequency, Oort constants, Jeans equation (85); Schwarzschild
  orbit equation, periapsis advance, Shapiro delay, GW decay (86).
- **Worked numerical examples**: Earth–Moon recession (79), Mercury
  perihelion (86), Sun–Earth L1/L2 (78), hot-Jupiter circularization
  (79/86), Milky Way mass (85), asteroid spin barrier (81), spacecraft
  gravity assist (82), Lyapunov predictability (84).
- **Requested content check**: all 18 assigned domains (69–86) present;
  each has metadata block, abstract, evidence labels, worked examples,
  bibliography, glossary, equation index.
- **Word-count note**: files range ~1,355–4,120 words (wc -w; prose counts
  somewhat higher). Below the 4,000–7,000 aspiration for the earliest
  files (69–74) and the mid-range files (80–86); each is structurally
  complete and dense. A second-pass expansion wave could deepen all
  files toward 5k+.
- **Cross-department links**: 12_EXOPLANETS (migration, tides, obliquity),
  15_COMPACT_OBJECTS (black holes, neutron stars), 18_GALAXIES (formation,
  structure), 20_COSMOLOGY (large-scale dynamics), 22_DARK_MATTER_AND_DARK_ENERGY
  (halo physics), 24_GRAVITATIONAL_WAVES (compact-binary inspiral),
  29_SPACE_MISSIONS (Lagrange-point observatories, gravity assists),
  31_ASTRONOMICAL_CONSTANTS (pending — CODATA/IUGG values used).
- **Constants**: used CODATA/IUGG standard values (G = 6.674e-11 SI,
  c = 2.998e8 m/s, M_sun = 1.989e30 kg, M_earth = 5.972e24 kg,
  R_earth = 6.371e6 m, AU = 1.496e11 m, 1 pc = 3.086e16 m) pending
  `31_ASTRONOMICAL_CONSTANTS/`.
- **Evidence discipline**: claims tagged DIRECTLY OBSERVED /
  MULTI-OBSERVATION SUPPORTED / THEORETICALLY DERIVED / PRELIMINARY /
  CONTESTED / SPECULATIVE per STANDARDS.md §4. Notable contested items:
  exoplanet tidal decay (WASP-12b), GD-1 stream gap interpretation,
  inner-core superrotation, hot-Jupiter formation channel, dark-matter
  nature (core–cusp, MOND), 'Oumuamua acceleration.
