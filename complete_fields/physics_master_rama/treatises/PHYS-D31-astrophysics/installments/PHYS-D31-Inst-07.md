---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D31
department: "VII — Astrophysics and Cosmology"
domain_number: 31
domain_title: Astrophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "<this installment; cumulative updated in 00_metadata.json and continuity record>"
completion_status: "IN PROGRESS — Installment 7 (of 30 planned)"
academic_level: "Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level"
related_domains: "PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49"
experimental_requirements: "None assumed; astronomical instrumentation documented at survey level in Part 8"
primary_sources: "Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md"
known_limitations: "Installments 8–30 pending; Parts 7–15 incomplete"
next_installment: "PHYS-D31-Inst-08.md (Part 7 §7.1–7.8: solar system, small bodies, exoplanets, ISM, IGM, galaxies — first half of the phenomena core)"
---
# PHYSICS DOMAIN 31 — ASTROPHYSICS

```
DOCUMENT ID:            PHYS-D31
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          31
DOMAIN TITLE:           Astrophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      <this installment; cumulative updated in 00_metadata.json and continuity record>
COMPLETION STATUS:      IN PROGRESS — Installment 7 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Shu [D31-B02]; Binney & Tremaine [D31-B05]; Binney & Merrifield [D31-B06]; Mo, van den Bosch & White [D31-B08]; Draine [D31-B09]; Frank, King & Raine [D31-B11]; Krolik [D31-B10]; Longair [D31-B03]; Gaisser et al. [D31-B17]
KNOWN LIMITATIONS:      Installments 8–30 pending; Parts 7–15 incomplete
NEXT INSTALLMENT:       PHYS-D31-Inst-08.md (Part 7 §7.1–7.8: solar system, small bodies, exoplanets, ISM, IGM, galaxies — first half of the phenomena core)
```

**Installment:** 07 · **Parts covered:** Part 6 §6.1–6.9 complete (theoretical frameworks — the connective tissue between Part 5's equations and Part 7's phenomena) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`. Only bibliography entries without verification flags are cited in this installment.

**Conventions fixed for the treatise** (unchanged): distances in pc; M☉ = 1.9885×10³⁰ kg; L☉ = 3.828×10²⁶ W; H₀ quoted per result; magnitudes on the Pogson scale; flux densities in Jy; c = 2.9979×10⁸ m s⁻¹; G = 6.674×10⁻¹¹ m³ kg⁻¹ s⁻². Epistemic tags appear inline as (Level X; src: ...).

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

Part 5 supplied the governing equations; Part 6 assembles them into the **frameworks** — the structured chains of assumptions and approximations that convert equations into astrophysical models. Each framework is stated at the level at which it is *used* in Parts 7–10, with boundary conditions noted.

## 6.1 Newtonian celestial mechanics framework

### 6.1.1 Newtonian celestial mechanics framework: two-body → N-body → perturbations

The celestial-mechanics framework has three nested levels (Level A; src: [D31-B22], [D31-B23], [D31-B24]):

1. **Two-body problem**: exact Keplerian solution — the orbit is a conic section, all motion reduces to the six orbital elements of §3.8; applies whenever one mass dominates and perturbations are negligible on the timescale of interest (planetary orbits to first approximation, binary stars, satellite orbits).
2. **Perturbed two-body problem**: the osculating elements evolve under disturbing forces; secular perturbations (orbit-averaged) dominate long-term evolution — precession, node regression, eccentricity/inclination cycles (§5.4); this level handles the solar system, satellite dynamics, and most asteroid/comet evolution.
3. **N-body problem**: no closed form; solved numerically by direct summation, tree codes, or particle-mesh methods (§5.5.1); required for star clusters, galaxy dynamics, and cosmological structure formation. Chaos is generic — the solar system is chaotic on ~10⁷-yr timescales, and most N-body systems are exponentially sensitive to initial conditions (Level A; src: [D31-B23]).

The framework's domain of validity: Newtonian gravity (v ≪ c, Φ ≪ c²), point-mass or rigid-body approximations, and timescales short of relativistic or dissipative effects; each level's corrections are handled by the perturbation machinery or deferred to D17/D49 (Level A; src: [D31-B22]).

## 6.2 Stellar populations framework

### 6.2.1 Stellar populations framework: IMF → SFR → chemical evolution → integrated light

The stellar-populations framework connects microscopic star formation to integrated galaxy light through a chain of four links (Level A; src: [D31-B14], [D31-B171], [D31-B458]):

1. **IMF** (§4.12): the mass distribution of newly formed stars — sets the number of massive stars per unit mass formed.
2. **Star formation rate (SFR)**: the mass of stars formed per unit time; the **star-formation law** (Part 7 §7.10) relates SFR to gas surface density.
3. **Chemical evolution**: massive stars synthesize and expel metals via winds and supernovae; the metallicity Z(t) of the ISM evolves with the cumulative yield — the framework that explains the mass–metallicity relation and the alpha-element enhancements of old populations (Level A; src: [D31-B14], [D31-B170]).
4. **Integrated light**: population synthesis (§4.13) convolves the IMF × SFH × Z(t) with stellar isochrones to predict the galaxy's spectrum, colors, and line indices — the forward model used to infer SFH from observations.

The framework's power is its *invertibility*: observed spectra constrain SFH and Z(t) only through the synthesis model, so the degeneracies of §4.13 (age–metallicity–dust) are the framework's fundamental limitation (Level A; src: [D31-B458]).

## 6.3 Galaxy formation framework

### 6.3.1 Galaxy formation framework: hierarchical merging, gas accretion, feedback — statement level

The galaxy-formation framework organizes structure growth into (Level A for the paradigm; Level B for specific implementations; src: [D31-B8], [D31-B47], [D31-B197]–[D31-B213]):

- **Hierarchical merging**: dark-matter halos grow by accretion and mergers (Press–Schechter [D31-B48], extended by merger trees [D31-B196]); galaxies form inside halos and grow by gas accretion plus mergers.
- **Gas accretion**: cold streams along filaments feed star formation at high z; hot-mode accretion dominates at low z (Level B; src: [D31-B219], [D31-B8]).
- **Feedback**: supernovae and AGN inject energy and momentum that regulate star formation — the mechanism invoked to resolve the "overcooling" problem (simulations without feedback produce too many stars) and to explain quenching (Level B; src: [D31-B103], [D31-B213], [D31-B222]).
- **Semi-analytic models (SAMs)** vs **hydrodynamic simulations**: SAMs compute galaxy properties on merger trees with analytic recipes; hydro sims (IllustrisTNG [D31-B198], EAGLE [D31-B200], SIMBA [D31-B201]) solve the fluid equations directly — complementary approaches whose agreement on scaling relations is a consistency check (Level A; src: [D31-B197], [D31-B198]–[D31-B201], [D31-B210]–[D31-B212]).

The framework is **statement-level** here: the simulation machinery is → D42, the dark-matter physics → D48, and the detailed galaxy-formation physics is the subject of Part 7 §7.14 and Part 10 §10.5; this framework supplies the vocabulary and the testable predictions (Level A; src: [D31-B8]).

## 6.4 ISM framework

### 6.4.1 ISM framework: multiphase model, thermal balance, pressure equilibrium

The interstellar medium is a **multiphase** system in rough pressure equilibrium, with phases distinguished by temperature and density (Level A; src: [D31-B9], [D31-B34], [D31-B224]):

| Phase | T (K) | n (cm⁻³) | Tracers |
|-------|-------|----------|---------|
| Cold neutral (CNM) | ~100 | ~10–100 | 21-cm absorption, CO |
| Warm neutral (WNM) | ~8000 | ~0.2–0.5 | 21-cm emission |
| Warm ionized (WIM) | ~8000 | ~0.1–1 | Hα, pulsar DM |
| Hot ionized (HIM) | ~10⁶ | ~10⁻³–10⁻² | soft X-rays, O VI |
| Molecular (MC) | ~10–20 | ~10²–10⁶ | CO, dust |

The **thermal balance**: heating by photoelectric effect on dust grains, cosmic-ray ionization, and photoionization; cooling by fine-structure lines ([C II] 158 μm, [O I] 63 μm), recombination, and dust continuum — the balance determines the phase structure (Level A; src: [D31-B33], [D31-B34], [D31-B224]). The **McKee–Ostriker three-phase model** [D31-B34] adds supernova blast waves as the driver that creates and destroys the hot phase — the conceptual ancestor of all modern ISM models (Level A; src: [D31-B34]).

The framework's observational anchors are the 21-cm sky (HI phases), Hα (WIM), far-IR fine-structure lines (cooling), and soft X-rays (HIM) — each phase has its own tracer and its own selection effects (Level A; src: [D31-B9], [D31-B242]).

## 6.5 Radiative transfer framework

### 6.5.1 Radiative transfer framework: LTE/non-LTE, escape probability, atmosphere models (D32 boundary)

The radiative-transfer framework connects microscopic emission/absorption to observed intensity through the RTE of Part 4 §4.5 (Level A; src: [D31-B01], [D31-B09]):

- **LTE** (local thermodynamic equilibrium): level populations set by the Boltzmann/Saha equations at the local temperature; source function = Planck function; valid in dense stellar interiors and photospheres.
- **Non-LTE**: level populations solved from statistical equilibrium including radiative rates; required for low-density nebulae, winds, and spectral lines (Level A; src: [D31-B01], [D31-B9]).
- **Escape probability**: the probability that a line photon escapes the medium without reabsorption, β ≈ (1−e^{−τ})/τ; it converts the formal RTE solution into a local rate equation — the workhorse of nebular modeling (Level A; src: [D31-B9]).
- **Atmosphere models**: plane-parallel or spherical model atmospheres solve the RTE + hydrostatic equilibrium + statistical equilibrium self-consistently to predict spectra — the machinery of stellar spectroscopy (→ D32 boundary; used here only through the resulting spectral classification and synthetic photometry of Part 3) (Level A; src: [D31-B14], [D31-B9]).

## 6.6 Accretion and AGN framework

### 6.6.1 Accretion/AGN framework: thin disk, Eddington limit, jet launching (phenomenological; theory → D34)

The accretion framework converts gravitational potential energy into radiation and outflows (Level A for the energetics; Level B for the detailed mechanisms; src: [D31-B11], [D31-B10]):

- **Accretion efficiency**: matter spiraling from infinity to radius r releases energy with efficiency ε = GM/(2r c²) for Newtonian orbits; for a Schwarzschild black hole the ISCO is at 3R_s giving ε ≈ 0.057, for a maximally spinning Kerr hole ε ≈ 0.42 — the engine efficiency that makes AGN the most luminous steady sources (Level A; src: [D31-B11]; BH physics → D34).
- **Eddington limit**: radiation pressure on electrons balances gravity when L_Edd = 4πGMm_p c/σ_T ≈ 1.26×10³¹ (M/M☉) W — the maximum luminosity for spherical accretion; super-Eddington sources exist via beaming or advection (Level A; src: [D31-B11], [D31-B10]).
- **Thin disk**: gas in a rotationally supported disk radiates as a multi-temperature blackbody; the standard α-disk model predicts L ∝ Ṁ and a characteristic T(r) profile — the basis of AGN continuum fitting (Level B; src: [D31-B11], [D31-B10]).
- **Jet launching**: magnetic fields extract rotational energy (Blandford–Znajek [D31-B96]) or tap disk power (Blandford–Payne [D31-B97]) — the mechanisms are → D34/MHD (D36), but the observed jet phenomenology (FR I/II, superluminal motion, blazar beaming) is owned here (Level A; src: [D31-B96]–[D31-B98]).

**Worked example.** The Eddington luminosity of Sgr A* (M = 4.3e6 M☉): L_Edd = 1.26e31×4.3e6 = 5.4e37 W ≈ 1.4e11 L☉ — yet Sgr A*'s quiescent luminosity is ~10⁻⁹ L_Edd ≈ 10²⁸ W, making it the most under-luminous AGN known relative to its mass — the "missing accretion" problem that motivates radiatively inefficient accretion flows (Level A; src: [D31-B257], [D31-B266], [D31-B267]; arithmetic: 1.26e31×4.3e6 = 5.42e37 W; /3.828e26 = 1.42e11 L☉ ✓; unit check: W per M☉ × M☉ = W ✓).

## 6.7 Cosmic-ray framework

### 6.7.1 Cosmic-ray framework: source → acceleration → propagation → detection; leaky-box/diffusion models

The cosmic-ray framework chains four stages (Level A; src: [D31-B17], [D31-B3], [D31-B75]–[D31-B84]):

1. **Sources**: supernova remnants (the canonical Galactic sources — the pion-decay γ-ray detection [D31-B126] confirms hadronic acceleration), pulsar wind nebulae, AGN, and possibly gamma-ray bursts for the highest energies.
2. **Acceleration**: diffusive shock acceleration (Fermi mechanism) at supernova blast waves produces power-law spectra E^{−p} with p ≈ 2; the maximum energy is set by the Hillas criterion E_max ≈ ZeBR — requiring B×R large enough (Level A; src: [D31-B77]–[D31-B83]).
3. **Propagation**: cosmic rays diffuse through the Galactic magnetic field, losing energy by synchrotron, inverse Compton, and adiabatic expansion; secondary-to-primary ratios (B/C, sub-Fe/Fe) measure the grammage ~10 g cm⁻² traversed — the leaky-box and diffusion models fit these ratios (Level A; src: [D31-B84], [D31-B17]).
4. **Detection**: direct detection above the atmosphere (balloons, satellites — AMS-02 [D31-B149], PAMELA [D31-B151], DAMPE [D31-B152]) and extensive air showers for UHECRs (Auger [D31-B475], TA [D31-B477]) — the detection physics is Part 8 §8.8 (Level A; src: [D31-B475]–[D31-B477]).

## 6.8 Neutrino astronomy frameworks

### 6.8.1 Neutrino astronomy frameworks: production channels, flavor ratios, detection channels

Neutrino astronomy uses three frameworks corresponding to production site (Level A; src: [D31-B136]–[D31-B158]):

- **Solar neutrinos**: pp-chain and CNO-cycle fusion products; the flux and spectrum test both solar models and neutrino oscillations (Borexino [D31-B142], SNO [D31-B140], Super-K [D31-B141]).
- **Atmospheric neutrinos**: cosmic-ray collisions in Earth's atmosphere produce ν_μ and ν_e; the flux and flavor ratio test oscillation physics (Level A; src: [D31-B138], [D31-B140]).
- **Astrophysical neutrinos**: produced by pp/pγ interactions in cosmic accelerators — supernovae (SN1987A [D31-B138], [D31-B139]), AGN (TXS 0506+056 [D31-B145], NGC 1068 [D31-B146]), and the Galactic plane [D31-B147]; detected by IceCube [D31-B143]–[D31-B148], ANTARES [D31-B154], KM3NeT [D31-B155] via Cherenkov emission from secondary muons/electrons (Level A; src: [D31-B153], [D31-B148]).

The flavor-ratio framework: at production the flavor ratio is typically (ν_e:ν_μ:ν_τ) = (1:2:0) for pion decay; oscillations over astronomical baselines drive it toward (1:1:1) — the observed ratio tests both production and oscillation physics (Level A; src: [D31-B153], [D31-B157]).

## 6.9 Survey methodology framework

### 6.9.1 Survey methodology framework: selection functions, completeness, data pipelines, statistical inference

The survey methodology framework converts raw photons into statistical samples (Level A; src: [D31-B12], [D31-B14], [D31-B483]–[D31-B494]):

1. **Selection function** S(m, color, position, time): the probability that a source of given properties enters the catalog — the master correction for all population inference (§4.15).
2. **Completeness**: the fraction of true sources recovered, measured by injection-recovery or comparison with deeper data (§4.4.2).
3. **Data pipelines**: image reduction (bias/flat/dark), source detection (SExtractor [D31-B483]), astrometric/photometric calibration (standard stars, zero points — §8.10), and catalog cross-matching — the industrial chain that turns pixels into catalogs.
4. **Statistical inference**: the likelihood framework of §4.4.1 applied with the selection function — the Bayesian hierarchical models of §4.15 that produce published cosmological and demographic constraints.

The framework's characteristic failure mode is **systematic-dominated inference**: at the precision of modern surveys, statistical errors are subdominant to calibration, selection, and modeling systematics — the theme that organizes Parts 8–10 and the open problems of Part 12 (Level A; src: [D31-B14]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          6 (theoretical frameworks — COMPLETE)
CURRENT CHAPTER:       Ch. 6 (Part 6 complete)
COMPLETED SECTIONS:    Part 6 §6.1–6.9 complete: celestial mechanics
                       framework (two-body → perturbed → N-body);
                       stellar populations chain (IMF→SFR→chemistry→
                       light); galaxy formation paradigm (hierarchical
                       merging, accretion, feedback, SAM vs hydro);
                       ISM multiphase framework + thermal balance;
                       radiative transfer framework (LTE/non-LTE,
                       escape probability, atmospheres → D32);
                       accretion/AGN energetics (efficiency, Eddington,
                       thin disk, jets → D34); cosmic-ray chain
                       (source→acceleration→propagation→detection);
                       neutrino astronomy (solar/atmospheric/
                       astrophysical, flavor ratios); survey
                       methodology (selection, completeness, pipelines,
                       inference)
SECTIONS IN PROGRESS:  none (Part 6 complete)
REMAINING SECTIONS:    Part 7 (§§7.1–7.22 — the largest part,
                       phenomena), Parts 8–15 per TOC plan
APPROXIMATE WORD COUNT: <wc -w result> of 80,000 target (cumulative
                       32,916 + this installment)
SOURCES CONSULTED:     [D31-B02], [D31-B03], [D31-B05], [D31-B06],
                       [D31-B08]–[D31-B11], [D31-B17], [D31-B22]–[D31-B24],
                       [D31-B30], [D31-B33], [D31-B34], [D31-B47],
                       [D31-B48], [D31-B96]–[D31-B98], [D31-B103],
                       [D31-B126], [D31-B136]–[D31-B158], [D31-B170],
                       [D31-B171], [D31-B196]–[D31-B213], [D31-B219],
                       [D31-B222], [D31-B224], [D31-B242],
                       [D31-B257], [D31-B266], [D31-B267],
                       [D31-B458], [D31-B483]–[D31-B494]
EQUATIONS DOCUMENTED:  ISM phase table (T, n, tracers); L_Edd =
                       4πGMm_pc/σ_T; ε = GM/(2rc²); ISCO ε ≈ 0.057/0.42;
                       accretion efficiency; Eddington worked example
                       for Sgr A*; framework-level statements only (all
                       detailed equations in Parts 4–5)
FIGURES DOCUMENTED:    ISM multiphase table (Phase/T/n/Tracers)
IMPORTANT CONCEPTS ESTABLISHED: three-level celestial mechanics
                       hierarchy; IMF→SFR→chemistry→light chain;
                       galaxy-formation paradigm components; ISM
                       multiphase structure + thermal balance; RT
                       framework (LTE/non-LTE/escape probability);
                       accretion energetics + Eddington limit; cosmic-
                       ray four-stage chain; neutrino three-channel
                       framework + flavor ratios; survey methodology
                       four-stage pipeline
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 7 §7.1 (solar system
                       overview) through §7.8 (galaxies) per TOC plan —
                       the phenomenological core
NEXT INSTALLMENT:      PHYS-D31-Inst-08.md — Part 7 §7.1–7.8
                       (solar system, small bodies, exoplanets, ISM,
                       IGM, galaxy classification/structure/populations)
```
