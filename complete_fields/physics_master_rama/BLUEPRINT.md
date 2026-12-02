---
title: MASTER PHYSICS CORPUS BLUEPRINT
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/BLUEPRINT.md
document_type: meta
last_reviewed: 2026-11-24
document_id: CORPUS-BLUEPRINT-001
version: 1.0
date_created: 2026-11-24
research_cutoff_date: "2026-11-24 (literature cutoff per-domain; refreshed at each treatise's Part 15)"
status: "Active — governs all treatise generation"
---
# MASTER PHYSICS CORPUS BLUEPRINT

**DOCUMENT ID:** CORPUS-BLUEPRINT-001
**DOCUMENT TYPE:** Corpus-level architectural blueprint
**VERSION:** 1.0
**DATE CREATED:** 2026-11-24
**RESEARCH CUTOFF DATE:** 2026-11-24 (literature cutoff per-domain; refreshed at each treatise's Part 15)
**STATUS:** Active — governs all treatise generation

---

## 1. CORPUS IDENTITY AND SCOPE

The Universal Physics Knowledge Corpus (UPKC) is a permanent, versioned scientific knowledge archive covering the entirety of physics as organized into 50 primary domains across 10 departments, plus supplementary archives for fields outside the 50 (e.g., physics education research, history of physics proper, physics outreach — see §9).

- **Scale target:** ~3.75M words minimum (50 domains × 75,000 preferred words).
- **Unit of work:** the *domain treatise*, delivered in consecutively numbered *installments* (files) under `treatises/`.
- **Unit of truth:** each treatise is independently authoritative; cross-domain material lives in exactly one authoritative treatise and is referenced elsewhere.

## 2. THE 50-DOMAIN CLASSIFICATION (authoritative list)

| # | Domain | Dept | Primary ID prefix |
|---|--------|------|-------------------|
| 01 | Classical Mechanics | I | `PHYS-D01` |
| 02 | Analytical Mechanics | I | `PHYS-D02` |
| 03 | Mathematical Physics | I | `PHYS-D03` |
| 04 | Dimensional Analysis and Physical Measurement | I | `PHYS-D04` |
| 05 | Foundations and Philosophy of Physics | I | `PHYS-D05` |
| 06 | Thermodynamics | II | `PHYS-D06` |
| 07 | Statistical Mechanics | II | `PHYS-D07` |
| 08 | Fluid Mechanics and Hydrodynamics | II | `PHYS-D08` |
| 09 | Continuum Mechanics and Elasticity | II | `PHYS-D09` |
| 10 | Acoustics and Wave Mechanics | II | `PHYS-D10` |
| 11 | Electromagnetism | III | `PHYS-D11` |
| 12 | Electrodynamics | III | `PHYS-D12` |
| 13 | Electronics and Circuit Physics | III | `PHYS-D13` |
| 14 | Classical Optics | III | `PHYS-D14` |
| 15 | Modern and Quantum Optics | III | `PHYS-D15` |
| 16 | Special Relativity | IV | `PHYS-D16` |
| 17 | General Relativity | IV | `PHYS-D17` |
| 18 | Atomic Physics | IV | `PHYS-D18` |
| 19 | Molecular Physics | IV | `PHYS-D19` |
| 20 | Quantum Mechanics | IV | `PHYS-D20` |
| 21 | Quantum Field Theory | V | `PHYS-D21` |
| 22 | Particle Physics | V | `PHYS-D22` |
| 23 | Nuclear Physics | V | `PHYS-D23` |
| 24 | Quantum Information Physics | V | `PHYS-D24` |
| 25 | Foundations of Quantum Theory | V | `PHYS-D25` |
| 26 | Condensed Matter Physics | VI | `PHYS-D26` |
| 27 | Solid State Physics | VI | `PHYS-D27` |
| 28 | Materials Physics | VI | `PHYS-D28` |
| 29 | Superconductivity and Superfluidity | VI | `PHYS-D29` |
| 30 | Nanophysics and Mesoscopic Physics | VI | `PHYS-D30` |
| 31 | Astrophysics | VII | `PHYS-D31` |
| 32 | Stellar Physics | VII | `PHYS-D32` |
| 33 | Cosmology | VII | `PHYS-D33` |
| 34 | Black Hole Physics and Relativistic Astrophysics | VII | `PHYS-D34` |
| 35 | Gravitational Physics and Gravitational Waves | VII | `PHYS-D35` |
| 36 | Plasma Physics | VIII | `PHYS-D36` |
| 37 | Geophysics | VIII | `PHYS-D37` |
| 38 | Biophysics | VIII | `PHYS-D38` |
| 39 | Chemical Physics | VIII | `PHYS-D39` |
| 40 | Medical Physics | VIII | `PHYS-D40` |
| 41 | Experimental Physics | IX | `PHYS-D41` |
| 42 | Computational Physics | IX | `PHYS-D42` |
| 43 | Applied Physics | IX | `PHYS-D43` |
| 44 | Atomic, Molecular and Optical Experimental Physics | IX | `PHYS-D44` |
| 45 | Accelerator Physics and Beam Physics | IX | `PHYS-D45` |
| 46 | Quantum Gravity | X | `PHYS-D46` |
| 47 | String Theory and Higher-Dimensional Physics | X | `PHYS-D47` |
| 48 | Dark Matter and Dark Energy Physics | X | `PHYS-D48` |
| 49 | Nonlinear Dynamics and Chaos Theory | X | `PHYS-D49` |
| 50 | Emergent Physics and Complex Systems | X | `PHYS-D50` |

## 3. SUBDISCIPLINE MAPS (summary per domain; detailed maps are produced in each domain's Stage-1 reconnaissance file)

- **D01 Classical Mechanics:** Newtonian mechanics; kinematics; dynamics; systems of particles; rigid body dynamics; gravitation (Newtonian); oscillations; non-inertial frames; continuum preliminaries; historical development (Galileo→Newton→Euler→Lagrange's precursor formulations→Hamilton's precursor); celestial mechanics (Newtonian); mechanics of deformable media (introductory, deferring to D09).
- **D02 Analytical Mechanics:** Lagrangian mechanics; Hamiltonian mechanics; canonical transformations; Hamilton–Jacobi theory; Poisson brackets; action principles; Noether's theorem; Routhian mechanics; perturbation methods (introductory); constrained systems; integrable systems.
- **D03 Mathematical Physics:** PDE theory; Green's functions; special functions; asymptotics; distribution theory; operator methods; Lie groups in physics; symmetry methods; inverse problems (introductory); mathematical methods shared across domains (authoritative treatment; others reference it).
- **D04 Dimensional Analysis & Measurement:** dimensional homogeneity; Buckingham π; SI system; measurement theory; uncertainty; metrology; significant figures; error propagation; calibration chains.
- **D05 Foundations & Philosophy:** realism vs. instrumentalism; underdetermination; theory-ladenness; scientific realism; emergence; reductionism; interpretation of theories (deferring quantum interpretations to D25); parsimony; demarcation; role of symmetry; ontological status of fields/particles.
- **D06 Thermodynamics:** equilibrium thermodynamics; thermodynamic potentials; phase transitions (phenomenological); thermodynamic cycles; transport (introductory); irreversible thermodynamics (introductory, deferring to D07/others); information thermodynamics (introductory).
- **D07 Statistical Mechanics:** ensembles; partition functions; Boltzmann transport; kinetic theory; critical phenomena (introductory, deferring to D26); fluctuation theory; information-theoretic approaches; nonequilibrium statistical mechanics.
- **D08 Fluid Mechanics:** Euler and Navier–Stokes equations; boundary layers; turbulence (introductory, deferring advanced to D49/D50); compressible flow; potential flow; hydrodynamic stability; geophysical fluid dynamics (introductory).
- **D09 Continuum Mechanics & Elasticity:** stress/strain tensors; linear elasticity; plasticity; viscoelasticity; fracture mechanics; thin-shell theory; micromechanics.
- **D10 Acoustics & Wave Mechanics:** linear acoustics; nonlinear acoustics; underwater acoustics; architectural acoustics; elastic waves; waveguides; dispersion; seismology-adjacent wave phenomena (deferring to D37).
- **D11 Electromagnetism:** electrostatics; magnetostatics; quasistatics; electromagnetic induction; Maxwell's equations in matter; boundary conditions; multipoles; electromagnetic energy and momentum.
- **D12 Electrodynamics:** relativistic electrodynamics (pre-SR intro); radiation; antennas (introductory); scattering (introductory); waveguides; lasers (introductory, deferring to D15); plasma waves (introductory, deferring to D36).
- **D13 Electronics & Circuit Physics:** circuit theory; semiconductor device physics (introductory); analog/digital electronics physics; signal processing foundations; noise; power electronics physics.
- **D14 Classical Optics:** geometrical optics; wave optics; interference; diffraction; polarization; optical instruments; fiber optics (classical); radiometry.
- **D15 Modern & Quantum Optics:** lasers; nonlinear optics; quantum optics formalism (introductory, deferring foundations to D20/D25); squeezed states; cavity QED; ultrafast optics; attosecond science; optical metrology.
- **D16 Special Relativity:** kinematics; Lorentz transformations; relativistic dynamics; energy-momentum; electrodynamics in SR; experimental tests; relativistic hydrodynamics (introductory).
- **D17 General Relativity:** Riemannian geometry; Einstein field equations; Schwarzschild/Kerr solutions; cosmological solutions (introductory, deferring to D33); gravitational waves (introductory, deferring to D35); tests of GR.
- **D18 Atomic Physics:** atomic structure; spectra; fine/hyperfine structure; multi-electron atoms; atomic collisions; Rydberg atoms; plasma atoms (introductory).
- **D19 Molecular Physics:** molecular structure; molecular spectra; chemical bonding physics; reaction dynamics; photochemistry physics; van der Waals forces.
- **D20 Quantum Mechanics:** Hilbert space; operators; Schrödinger/Heisenberg pictures; spin; identical particles; scattering; relativistic QM (introductory, deferring to D21/D25).
- **D21 Quantum Field Theory:** canonical quantization; path integrals; gauge theories; renormalization; QED; electroweak theory; QCD (introductory, deferring to D22); effective field theories; anomalies.
- **D22 Particle Physics:** Standard Model; hadrons; leptons; gauge bosons; Higgs; flavor physics; CP violation; neutrino physics; beyond-SM searches.
- **D23 Nuclear Physics:** nuclear structure; shell model; collective model; reactions; fission/fusion; nuclear astrophyics (cross-ref D32); applications.
- **D24 Quantum Information Physics:** qubits; entanglement; quantum gates; quantum algorithms (physical layer); quantum error correction (physical layer); quantum communication; quantum sensing/metrology.
- **D25 Foundations of Quantum Theory:** measurement problem; Bell inequalities; decoherence; interpretations (Copenhagen, many-worlds, Bohmian, QBism, objective collapse); quantum Darwinism; emergence of classicality.
- **D26 Condensed Matter Physics:** magnetism; electron liquids; Fermi liquid theory; phase transitions; topological phases; strongly correlated systems; heavy fermions; quantum Hall effects (introductory, deferring details).
- **D27 Solid State Physics:** crystal structure; band theory; phonons; defects; surfaces; semiconductor physics; magnetic materials; transport in solids.
- **D28 Materials Physics:** materials characterization; structure–property relations; functional materials; ceramics; polymers; composites; high-entropy materials; materials databases.
- **D29 Superconductivity & Superfluidity:** BCS theory; unconventional superconductivity; cuprates; iron pnictides; superfluid helium-3/4; ultracold Fermi gases; applications.
- **D30 Nanophysics & Mesoscopic Physics:** quantum dots; nanowires; molecular electronics; mesoscopic transport; Coulomb blockade; quantum chaos in nanostructures.
- **D31 Astrophysics:** celestial mechanics (modern); solar system; ISM; galaxies; AGN; high-energy astrophysics; multi-messenger astronomy.
- **D32 Stellar Physics:** stellar structure; stellar evolution; nucleosynthesis; stellar atmospheres; stellar variability; compact objects (introductory, deferring to D34); star formation.
- **D33 Cosmology:** FLRW metric; Big Bang nucleosynthesis; CMB; inflation; large-scale structure; dark energy (cross-ref D48); cosmological parameters; observational cosmology.
- **D34 Black Hole Physics & Relativistic Astrophysics:** black hole solutions; horizons; singularities; Hawking radiation; black hole thermodynamics; AGN; relativistic jets; accretion.
- **D35 Gravitational Physics & Gravitational Waves:** Newtonian gravity; post-Newtonian theory; LIGO/Virgo/KAGRA results; pulsar timing; LISA prospects; alternative gravity theories.
- **D36 Plasma Physics:** plasma kinetic theory; MHD; waves and instabilities; magnetic confinement; inertial confinement; space plasmas; plasma astrophysics.
- **D37 Geophysics:** seismology; Earth's interior; geomagnetism; gravity field; atmospheric physics; ocean physics; hydrology; tectonics physics.
- **D38 Biophysics:** molecular biophysics; membrane physics; protein dynamics; biomechanics; neural physics; single-molecule techniques; biological physics of evolution.
- **D39 Chemical Physics:** reaction dynamics; spectroscopy; statistical mechanics of reactions; solvation; catalysis physics; atmospheric chemistry physics; combustion physics.
- **D40 Medical Physics:** radiation therapy physics; medical imaging physics; dosimetry; MRI physics; nuclear medicine; radiation protection; health physics.
- **D41 Experimental Physics:** experimental methods; detectors; accelerators (introductory); vacuum technology; cryogenics; signal processing; statistics of experiments; systematic uncertainty.
- **D42 Computational Physics:** numerical methods; simulation techniques; HPC; multiscale modeling; computational fluid dynamics; molecular dynamics; Monte Carlo; verification & validation.
- **D43 Applied Physics:** physics-based engineering; photonics applications; sensor physics; NDE; tribology; biomechanics-adjacent applications; technology physics.
- **D44 AMO Experimental Physics:** laser cooling; atom interferometry; trapped ions; optical clocks; precision measurement; frequency combs; quantum simulation with atoms.
- **D45 Accelerator Physics & Beam Physics:** beam dynamics; RF systems; magnets; beam diagnostics; colliders; synchrotron radiation; free-electron lasers.
- **D46 Quantum Gravity:** canonical quantum gravity; loop quantum gravity; asymptotic safety; causal dynamical triangulation; quantum gravity phenomenology.
- **D47 String Theory & Higher-Dimensional Physics:** string theory; branes; dualities; compactification; M-theory; extra dimensions phenomenology; AdS/CFT.
- **D48 Dark Matter & Dark Energy Physics:** dark matter evidence; candidates; detection methods; dark energy; modified gravity; cosmological tensions.
- **D49 Nonlinear Dynamics & Chaos Theory:** dynamical systems; bifurcations; chaos; strange attractors; fractals; solitons; pattern formation; control of chaos.
- **D50 Emergent Physics & Complex Systems:** self-organization; criticality; complexity; network physics; active matter; soft matter physics; econophysics; quantum complexity.

## 4. BOUNDARIES AND OVERLAPS

### 4.1 Deliberate separations (authoritative-home rule)

- **D01 vs D02:** D01 covers Newtonian vectorial mechanics and elementary Lagrangian/Hamiltonian *usage*; D02 owns the full analytical-mechanics formalism (canonical transformations, action-angle variables, Hamilton–Jacobi). Cross-references both ways; no duplicated derivations.
- **D10 vs D11/D12:** acoustics stays in D10; electromagnetism owns Maxwell theory; D12 owns radiation and wave phenomena in EM.
- **D14 vs D15:** D14 ends at semiclassical/linear wave optics; lasers, nonlinear optics, quantum optics live in D15.
- **D17 vs D33/D34:** GR owns the field equations and exact solutions; cosmology owns FLRW applications; BH physics owns horizon/thermodynamic phenomena. Shared material (Schwarzschild metric) lives in D17; D34 references it.
- **D20 vs D21/D25:** D20 ends at nonrelativistic single-particle QM and basic scattering; QFT formalism in D21; interpretational questions in D25.
- **D26 vs D27:** D27 owns band theory and crystal-specific phenomena; D26 owns general many-body theory, magnetism, topology, correlations. Band theory is treated in D27 with D26 referencing it; many-body formalism lives in D26.
- **D41 vs domain treatises:** D41 owns *generic* experimental method; domain-specific experiments stay in their domain treatises.

### 4.2 Known soft boundaries (handled per-case with cross-references)

- Quantum chaos: formal chaos theory → D49; quantum manifestations → D26/D49 jointly (authoritative: D49 for classical foundations, D26 for physical systems).
- Gravitoelectromagnetism and weak-field gravity: D35 authoritative; D17 references.
- Special-relativistic hydrodynamics: D16 owns kinematics/dynamics; D08 owns the fluid equations' Newtonian form; overlap resolved by D08 treating SR corrections briefly and citing D16.
- Seismology: wave physics → D10; Earth's interior → D37.
- Atmospheric physics: fluid dynamics → D08; climate as a system → D37/D48; radiation → D11/D14.
- Biophysics vs chemical physics: molecular dynamics methods → D42; physical mechanisms of biomolecules → D38; reaction dynamics → D39.

### 4.3 Supplementary archives (outside the 50)

- **SUP-01 History of Physics** (chronological narrative; domain treatises own their internal histories).
- **SUP-02 Physics Education Research**.
- **SUP-03 Metrology and Standards** deep archive (D04 owns fundamentals).
- **SUP-04 Reference Data Compendium** (curated constants, tables — lives at corpus level, see `reference/`).
- **SUP-05 Interdisciplinary Physics** catch-all (econophysics deep treatment may sit in D50 with cross-refs).

## 5. PREREQUISITE RELATIONSHIPS

```
D04 (measurement/dimensions) ──► everything (light prerequisite)
D01 Classical Mechanics ──► D02, D06, D08, D09, D10, D11, D16, D31, D35
D02 Analytical Mechanics ──► D20, D21, D26, D42
D03 Mathematical Physics ──► supports ALL; authored early, consumed everywhere
D11 Electromagnetism ──► D12, D13, D14, D15, D16, D36
D16 Special Relativity ──► D17, D21, D22, D34
D17 General Relativity ──► D33, D34, D35, D46, D47
D20 Quantum Mechanics ──► D18, D19, D21, D24, D25, D26, D29, D30, D44
D07 Statistical Mechanics ──► D06 (back-ref), D26, D27, D32, D36, D39, D50
D26 Condensed Matter ──► D27, D28, D29, D30
D33 Cosmology ──► D48 (dark sector evidence base)
D42 Computational Physics ──► consulted by every domain with modeling needs
```

Rule: a treatise may assume prerequisites at the level of *statements* ("by Gauss's law, ∮E·dA = Q/ε₀") with citation, not re-derivation.

## 6. PROPOSED GENERATION ORDER

Order optimizes prerequisite availability while keeping momentum:

1. **D01 Classical Mechanics** — foundation; no physics prerequisites.
2. **D03 Mathematical Physics** — the toolkit everything else consumes. (Placed second so its notation/definitions are stable before heavy use.)
3. **D04 Dimensional Analysis & Measurement** — units/errors conventions used corpus-wide.
4. **D02 Analytical Mechanics** — needs D01; its notation feeds D20/D21.
5. **D11 Electromagnetism** — needs D01, D16-light (defers SR to D16), D03.
6. **D16 Special Relativity** — needs D01, D11.
7. **D06 Thermodynamics** — needs D01, D03, D04.
8. **D07 Statistical Mechanics** — needs D06, D03.
9. **D20 Quantum Mechanics** — needs D02, D16, D03.
10. **D14 Classical Optics** — needs D11, D03.
11. **D10 Acoustics & Wave Mechanics** — needs D01, D03, D08-light (defers full fluids).
12. **D08 Fluid Mechanics** — needs D01, D03.
13. **D09 Continuum Mechanics** — needs D01, D03, D08-light.
14. **D17 General Relativity** — needs D16, D03, D09-light (manifolds).
15. **D15 Modern & Quantum Optics** — needs D20, D11, D14.
16. **D12 Electrodynamics** — needs D11, D16.
17. **D18 Atomic Physics** — needs D20, D11.
18. **D19 Molecular Physics** — needs D18, D20.
19. **D25 Foundations of Quantum Theory** — needs D20.
20. **D21 Quantum Field Theory** — needs D20, D16, D17-light.
21. **D13 Electronics & Circuit Physics** — needs D11, D20-light.
22. **D22 Particle Physics** — needs D21, D16.
23. **D23 Nuclear Physics** — needs D20, D22-light, D07.
24. **D24 Quantum Information Physics** — needs D20, D25.
25. **D26 Condensed Matter Physics** — needs D20, D07.
26. **D27 Solid State Physics** — needs D26, D20.
27. **D29 Superconductivity & Superfluidity** — needs D26, D20.
28. **D30 Nanophysics & Mesoscopic Physics** — needs D26, D27, D20.
29. **D28 Materials Physics** — needs D27, D26.
30. **D31 Astrophysics** — needs D01, D06, D07, D11, D16, D17-light.
31. **D32 Stellar Physics** — needs D31, D23, D07.
32. **D33 Cosmology** — needs D17, D16, D07, D31-light.
33. **D35 Gravitational Physics & GW** — needs D17, D01.
34. **D34 Black Hole Physics** — needs D17, D33-light, D35-light.
35. **D36 Plasma Physics** — needs D11, D08, D07.
36. **D37 Geophysics** — needs D08, D10, D17-light, D35-light.
37. **D38 Biophysics** — needs D20, D39-light, D08-light, D42-light.
38. **D39 Chemical Physics** — needs D20, D19, D07.
39. **D40 Medical Physics** — needs D11, D23, D41-light, D15-light.
40. **D41 Experimental Physics** — needs D04, broad physics literacy; authored after core domains so it can reference them.
41. **D44 AMO Experimental Physics** — needs D20, D15, D41.
42. **D45 Accelerator Physics** — needs D11, D22, D41, D42.
43. **D42 Computational Physics** — placed late deliberately: needs enough domain knowledge to be concrete; many earlier domains cite it prospectively.
44. **D43 Applied Physics** — needs broad coverage; late placement gives maximum cross-reference material.
45. **D05 Foundations & Philosophy of Physics** — deliberately late: needs mature technical knowledge of all domains to discuss interpretations/foundations accurately.
46. **D49 Nonlinear Dynamics & Chaos Theory** — needs D01, D08, D20, D26-light.
47. **D50 Emergent Physics & Complex Systems** — needs D07, D26, D49.
48. **D46 Quantum Gravity** — needs D17, D20, D21, D33.
49. **D47 String Theory** — needs D21, D17, D46-light.
50. **D48 Dark Matter & Dark Energy Physics** — needs D33, D22, D26, D35, D46-light; placed last among numbered domains because it synthesizes evidence from nearly all of physics.

Supplementary archives (SUP-01..05) interleave after their parent domains or at corpus end.

## 7. CHAPTER ARCHITECTURE (universal)

Every treatise follows the 15-part structure of the Master Directive §5, instantiated as:

```
installment files:  NN-slug.md  (NN = 01..)
Each installment carries:
  - metadata block (corpus template, §12 of directive)
  - running header: DOCUMENT ID, PART, CHAPTER, INSTALLMENT n/N
  - content at monograph depth
  - SESSION CONTINUITY RECORD at end of last installment of a session
```

Parts→chapters mapping is per-domain (defined in each domain's `plan/` file). Typical treatise: 8–14 chapters across 6–10 installments.

## 8. MATHEMATICAL PREREQUISITE MAP

- **D01:** algebra, trig, elementary calculus, basic vectors.
- **D03 introduces/authoritatively treats:** vector & tensor calculus, ODE/PDE classification, Fourier series/transforms, special functions, complex analysis (as needed), distributions, Lie groups, functional analysis basics, numerical analysis.
- **D02 adds:** variational calculus, canonical transformations, symplectic geometry (intro).
- **D16 adds:** 4-vector notation, rapidity, Lorentz group.
- **D17 adds:** Riemannian geometry, tensor calculus on manifolds, differential forms (intro).
- **D20 adds:** Hilbert spaces, operator theory, spectral theory.
- **D21 adds:** Fock space, renormalization group (intro), gauge theory math.
- **D26/D27 add:** second quantization, Green's functions at many-body level.
- **D33/D34 add:** cosmological perturbation theory.
- **D42 consolidates:** all numerical methods used across domains.

Notation conventions (fixed corpus-wide, defined in D03):
- Vectors bold lowercase (**r**, **v**, **F**); tensors sans-serif caps or bold Greek where needed.
- Quantum states |ψ⟩; operators Â with hat; classical observables f(q,p).
- Units: SI throughout; c and ℏ retained explicitly in formulas where their presence carries meaning; natural units only inside QFT strings where stated.
- Constants cited to CODATA 2022 (exact where applicable: c, h, e, k_B, N_A post-2019 SI).

## 9. SOURCE-RESEARCH STRATEGY

Per-domain bibliography tiers:

- **Tier 1 (primary):** original papers for landmark results (Einstein 1905, etc.), experimental collaboration papers (LIGO, Planck, etc.).
- **Tier 2 (authoritative texts):** canonical graduate texts (Goldstein, Landau–Lifshitz, Jackson, Sakurai, Altland–Simons, Weinberg, Carroll, etc.) — chosen per domain.
- **Tier 3 (reviews/databases):** arXiv review articles, PDG, NIST, IAU/IUPAC, NASA ADS.
- **Tier 4 (historical):** original treatises (Newton's Principia, Hamilton's papers) via archive.org/sacred-texts where stable.

Rules: no fabricated citations; every bibliography entry verified against a real source; unstable URLs avoided in favor of DOI/ISBN; historical claims cross-checked against at least two sources where contested.

## 10. CROSS-REFERENCE ARCHITECTURE

- Stable IDs: `PHYS-Dnn` domain, `PHYS-Dnn-Cm` chapter, `PHYS-Dnn-Ss` section, equations `Eq. Dnn-m.k`, figures `Fig. Dnn-m.k`.
- Every treatise's Part 11 contains an explicit cross-reference table mapping to neighbor domains' sections.
- Corpus-level index files: `index/DOMAIN_INDEX.md` (updated as domains complete), `index/EQUATION_INDEX.md`, `index/GLOSSARY.md` (per-domain glossaries feed it).
- Authoritative-home rule (§4.1) is enforced at Stage-2 outline review: if a topic appears in two outlines, one becomes primary and the other cross-references.

## 11. CORPUS-WIDE QUALITY-CONTROL FRAMEWORK

- **Per-installment check:** metadata complete; headings stable; notation consistent; equations dimensionally consistent (spot-check); no fabricated numbers.
- **Per-treatise audit (Stage 9):** checklist in Master Directive §13, executed as `audit/Dnn_AUDIT.md`.
- **Cross-domain consistency audit:** after each department completes, verify shared concepts (e.g., "action", "entropy", "field") are defined consistently; conflicts logged and resolved with explicit correction notes.
- **Evidence classification:** Level A–E tags applied to major claims in Parts 6–7 and 12.
- **Honesty rule:** completion status values are `PLANNED | IN PROGRESS | INSTALLMENTS COMPLETE — AUDIT PENDING | COMPLETE (audited) | NEEDS REVISION`. A treatise is never marked COMPLETE without the §13 audit file.

## 12. DOCUMENT IDENTIFICATION AND VERSIONING

- Directory: `treatises/PHYS-Dnn-slug/` containing `plan/`, `installments/`, `audit/`, `metadata.yaml`.
- Installment filenames: `PHYS-Dnn-Inst-k.md`.
- Versioning: `vMAJOR.MINOR` per treatise; minor bump per installment, major bump on audited completion or substantive revision. Change log in `metadata.yaml`.
- Continuity: `SESSION_CONTINUITY_RECORD.md` appended at corpus root after every working session, plus per-domain `continuity.md`.

## 13. WORD ALLOCATION

Per-domain target 75,000 words (range 50k–100k). Part-level allocation (percent of target):

| Part | % | ~Words @75k |
|------|---|-------------|
| 1 Introduction/Scope | 5 | 3,750 |
| 2 History | 9 | 6,750 |
| 3 Concepts/Terminology | 11 | 8,250 |
| 4 Mathematical Foundations | 11 | 8,250 |
| 5 Laws/Equations | 11 | 8,250 |
| 6 Theoretical Frameworks | 9 | 6,750 |
| 7 Phenomena/Mechanisms | 9 | 6,750 |
| 8 Experimental Foundations | 7 | 5,250 |
| 9 Applications | 6 | 4,500 |
| 10 Advanced Topics | 7 | 5,250 |
| 11 Comparative Analysis | 2 | 1,500 |
| 12 Open Problems | 2 | 1,500 |
| 13 Reference Archive | 3 | 2,250 |
| 14 Critical Synthesis | 1.5 | 1,125 |
| 15 Bibliography | 1.5 | 1,125 |

*(Corrected 2026-11-24: prior table summed to 110%; this version sums to 100%. Domain plans may deviate with documented justification — e.g., D03 reduces Parts 7–9 since a methods discipline has no direct experiments.)*

Adjustments per domain justified in its plan file (e.g., D49 chaos gets +2% to Part 10; D04 gets +3% to Part 13).

Domain-specific allocations (total targets):
- Standard 75k: D01–D10, D12–D16, D18–D20, D24–D28, D30–D33, D36–D43, D45, D49, D50.
- Elevated 80k: D11 (EM, foundational), D17 (GR), D21 (QFT), D22 (particle), D26 (condensed matter breadth).
- Maximum 100k multi-volume: **D20 Quantum Mechanics** (Part 10 enormous), **D33 Cosmology**, **D35 GW physics** (rapidly evolving).
- Compact 60k permitted where domain is narrow: **D04**, **D45** may consolidate; final decision at Stage 2.

## 14. SESSION PROTOCOL

Each session: (a) read `SESSION_CONTINUITY_RECORD.md`; (b) resume at `EXACT NEXT GENERATION TASK`; (c) produce one installment or one planning artifact per step; (d) end with updated continuity record. Never restart completed sections; corrections are appended with dated correction notes.

---

*Blueprint v1.0 — next artifact: Domain 01 Stage-1 reconnaissance.*
