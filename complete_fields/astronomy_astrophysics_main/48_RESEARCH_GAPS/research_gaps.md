---
domain_id: AA-48-001
title: Research Gaps — Field Problems and Corpus Coverage Audit
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-research-gaps-specialist
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/48_RESEARCH_GAPS/research_gaps.md
document_type: document
last_reviewed: 2026-11-24
---

# Research Gaps — Field Problems and Corpus Coverage Audit









## Abstract

This register catalogs the open problems of astronomy and astrophysics
(Part A) and audits the coverage gaps inside this master corpus itself
(Part B). Part A treats ~20 major unsolved field problems with, for each:
what is missing, why it matters, which observations or theory could resolve
it, and the current limitations. Part B reports an empirical audit of all
51 departments: file counts against the 542-domain taxonomy, treatise word
counts against the 5,000–12,000-word target, the state of the reference
archives (departments 31–47), equations/datasets coverage, and the
verification passes still owed. All claims carry the evidence labels of
STANDARDS.md §4; companion machine-readable data live in
`research_gaps.csv` and the field-side catalog overlaps
`../44_UNSOLVED_PROBLEMS/unsolved_problems.csv` (UP-001 onward).

## Definition and scope

A "research gap" here is one of two kinds:

1. **Field gap** — a problem in astronomy/astrophysics for which the
   community lacks an established answer or lacks decisive observations.
2. **Corpus gap** — a deficiency in this corpus's coverage, depth, or
   verification relative to the commitments of
   `01_CORPUS_ARCHITECTURE/STANDARDS.md` and `TAXONOMY_MAP.md`.

This file is a register and a synthesis, not an encyclopedia; each field
gap is a pointer to the corpus treatises that cover its surroundings.

---

# PART A — FIELD RESEARCH GAPS

The following problems are genuinely open as of the corpus freeze date
(2026-11-24). For each: **Missing** (what is unknown), **Why it matters**,
**Resolution paths** (observations/theory), **Limitations** (current
blockers). Evidence labels follow STANDARDS.md §4.

## A.1 Dark matter: particle identity

- **Missing:** the particle physics identity of the ~85% of matter that is
  not baryonic [OBSERVATIONALLY INFERRED]. Candidates span WIMPs, axions,
  sterile neutrinos, primordial black holes, and modified-gravity
  alternatives; none has a confirmed detection.
- **Why it matters:** dark matter controls structure formation, sets the
  acoustic-peak heights in the CMB, and is the largest missing piece of the
  Standard Model of cosmology [MULTI-OBSERVATION SUPPORTED].
- **Resolution paths:** direct-detection experiments (LZ, PandaX, DARWIN;
  ADMX/organ haloscopes for axions), indirect detection (Fermi-LAT, CTA,
  IceCube), collider searches at the LHC, 21-cm cosmology probing small-scale
  power, and precision tests of gravity on small scales.
- **Limitations:** decades of null results have pushed WIMP cross-section
  limits into regimes where "WIMP miracle" motivation weakens; axion search
  bandwidth is vast; small-scale structure anomalies (cusp-core, missing
  satellites) may require baryonic feedback or new physics — currently
  [CONTESTED]. See `../22_DARK_MATTER_AND_DARK_ENERGY/` (22 treatises).

## A.2 Dark energy: nature of cosmic acceleration

- **Missing:** whether acceleration is a cosmological constant (w = −1), a
  dynamical field (w(z) ≠ −1), or a breakdown of general relativity on
  cosmic scales [OBSERVATIONALLY INFERRED for acceleration;
  UNKNOWN for mechanism].
- **Why it matters:** dark energy is ~68% of the energy budget and defines
  the fate and age of the universe.
- **Resolution paths:** DESI BAO full sample, Euclid, Rubin/LSST weak
  lensing and supernovae, Roman Space Telescope, 21-cm intensity mapping,
  cluster counts (eROSITA).
- **Limitations:** current constraints hover near w ≈ −1 with percent-level
  errors; distinguishing a cosmological constant from thawing/ranging fields
  requires sub-percent distance measurements to z ≳ 2 [STRONGLY SUPPORTED
  INCOMPLETE]. The recent DESI hint of evolving dark energy is
  [PRELIMINARY]/[CONTESTED] pending confirmation.

## A.3 Hubble tension

- **Missing:** a consistent value of H₀. Early-universe (CMB/Planck,
  ΛCDM-inferred) gives ~67.4 km s⁻¹ Mpc⁻¹; late-universe local ladders
  (SH0ES Cepheid–SN Ia) give ~73 km s⁻¹ Mpc⁻¹ — a >5σ discrepancy
  [DIRECTLY OBSERVED as a tension; cause UNKNOWN].
- **Why it matters:** if real, it signals new physics (early dark energy,
  decaying dark matter, modified gravity, or unrecognized systematics) in
  either the early or late universe.
- **Resolution paths:** independent distance ladders (TRGB, JAGB, Mira,
  strongly lensed quasars, gravitational-wave standard sirens), improved
  Cepheid calibration (JWST crowding checks), next-gen CMB (CMB-S4, Simons
  Observatory), and 21-cm BAO.
- **Limitations:** both sides have undergone multiple systematic re-checks;
  the leading hypotheses remain unconstrained by current data. The
  S₈ tension (weak-lensing vs CMB clustering amplitude) is related and also
  unresolved.

## A.4 σ₈/S₈ tension and small-scale structure

- **Missing:** whether the ~2–3σ offset between CMB-inferred and
  weak-lensing-measured matter clustering amplitude is physics or
  systematics [CONTESTED].
- **Why it matters:** combined with the Hubble tension it is the strongest
  hint that ΛCDM may be incomplete.
- **Resolution paths:** Rubin/LSST, Euclid, Roman weak lensing; CMB-S4;
  cluster abundance from eROSITA and Simons Observatory.
- **Limitations:** baryonic feedback modeling (AGN, supernovae) currently
  dominates the theoretical error budget on the relevant scales.

## A.5 First stars (Population III)

- **Missing:** direct detection and characterization of the first,
  metal-free stars. Formation theory predicts 10²–10³ M⊙ objects in
  minihalos at z ≳ 20, but no confirmed Pop III spectrum exists
  [SPECULATIVE-to-STRONGLY SUPPORTED INCOMPLETE].
- **Why it matters:** Pop III stars produced the first heavy elements and
  ionizing photons, seeded SMBHs, and set the chemical initial conditions
  for all later structure.
- **Resolution paths:** JWST deep spectroscopy of z > 10 candidates;
  21-cm global/power spectra from EDGES-class, REACH, HERA, SKA (the
  claimed EDGES absorption feature remains [CONTESTED]); theoretical
  radiation-hydrodynamic simulations.
- **Limitations:** the first stars are too faint for direct imaging at z ≳ 20
  even for JWST; 21-cm signal is buried under foregrounds ~10⁵× brighter;
  simulations disagree on the Pop III initial mass function.

## A.6 Reionization history and topology

- **Missing:** which sources (massive stars, AGN, X-ray binaries) drove
  reionization, and the detailed timeline/patchiness of the process
  [OBSERVATIONALLY INFERRED that it completed by z ~ 5–6; sources
  STRONGLY SUPPORTED INCOMPLETE].
- **Why it matters:** reionization is the last major phase transition of the
  intergalactic medium and a key target for 21-cm cosmology.
- **Resolution paths:** JWST spectroscopy of high-z galaxies; Lyα forest
  statistics; 21-cm tomography (HERA, SKA); CMB optical depth τ (Planck).
- **Limitations:** Lyα is heavily attenuated during reionization; 21-cm
  foreground removal is unproven at required fidelity.

## A.7 SMBH formation and early growth

- **Missing:** how billion-solar-mass black holes existed by z ~ 7–8
  (quasars J0313−1806 at z = 7.64, J1120+0641 at z = 7.08) when the universe
  was < 800 Myr old [DIRECTLY OBSERVED quasars; formation mechanism
  UNKNOWN].
- **Why it matters:** challenges stellar-remnant seeding models; probes
  physics in the earliest structures.
- **Resolution paths:** JWST AGN census at z > 6; wide-field X-ray surveys
  for obscured seeds; Lynx-class high-resolution X-ray mission (proposed);
  LISA gravitational waves of high-z seeds; ALMA observations of host
  dynamics.
- **Limitations:** seeds (Pop III remnants vs direct-collapse vs nuclear
  star clusters) are unobserved; current telescopes cannot resolve the
  earliest growth phase.

## A.8 Fast radio bursts: progenitors and emission physics

- **Missing:** the dominant progenitor population(s). Evidence includes a
  Galactic magnetar association for FRB 20200428 [DIRECTLY OBSERVED for
  that event], but whether all FRBs share this origin is [CONTESTED].
- **Why it matters:** FRBs are now precision cosmological probes (dispersion
  measures, scattering, lensing) and probe extreme plasma physics.
- **Resolution paths:** CHIME/Outriggers and DSA-110 localizations, FAST and
  MeerKAT follow-up, Rubin host-galaxy identification, real-time
  multi-messenger coincidences, X-ray/γ-ray counterpart searches.
- **Limitations:** most FRBs are one-off events with arcsecond-to-degree
  localization uncertainties; the emission mechanism (coherent curvature
  radiation vs synchrotron maser vs others) remains debated; the repeating
  vs non-repeating dichotomy is unexplained.

## A.9 Ultra-high-energy cosmic rays

- **Missing:** the sources of particles above ~10¹⁸ eV and the origin of the
  observed dipole anisotropy [DIRECTLY OBSERVED fluxes and anisotropy;
  sources UNKNOWN].
- **Why it matters:** UHECRs probe the most extreme accelerators in the
  universe and interact with the CMB (GZK suppression, DIRECTLY OBSERVED
  as a spectral feature).
- **Resolution paths:** AugerPrime upgrade, IceCube-Gen2 neutrino
  coincidences (source identification via multimessenger), TAx4, CTA,
  POEMMA balloon concept.
- **Limitations:** UHECR arrival directions are smeared by magnetic fields
  and statistics are sparse above the ankle; no compelling multimessenger
  counterpart has been confirmed.

## A.10 Neutron-star equation of state

- **Missing:** the cold, catalyzed-matter EOS above nuclear saturation
  density. NICER mass–radius measurements (PSR J0030+0451, J0740+6620) and
  GW170817 tidal deformability constrain it but allow a family of models
  [OBSERVATIONALLY INFERRED constraints; EOS form UNKNOWN].
- **Why it matters:** the EOS determines maximum NS mass, merger dynamics,
  and r-process ejecta; it connects nuclear physics to astrophysics.
- **Resolution paths:** more NICER targets, next-generation X-ray timing
  (STROBE-X, eXTP), third-generation GW detectors (Einstein Telescope,
  Cosmic Explorer) for tidal deformability, PREX-II/CREX-type parity-violation
  experiments for symmetry-energy constraints.
- **Limitations:** radius measurements have ~±1 km systematic floors;
  nuclear theory at 2–5× saturation density is extrapolation.

## A.11 Neutron-star mergers and r-process sites

- **Missing:** the full division of r-process production between
  neutron-star mergers and rare core-collapse channels (collapsars,
  magnetorotational SNe). GW170817/AT2017gfo confirmed mergers produce
  r-process material [DIRECTLY OBSERVED for that event], but the cosmic
  inventory contribution is [STRONGLY SUPPORTED INCOMPLETE].
- **Why it matters:** explains the origin of roughly half of elements
  heavier than iron.
- **Resolution paths:** more BNS/NSBH detections with kilonova counterparts;
  abundance tomography in old halo stars; Rubin wide-field transient
  census.
- **Limitations:** event rates are low (~tens per year at design
  sensitivity); kilonova yields are model-dependent.

## A.12 Black hole information paradox

- **Missing:** a consistent quantum description of black-hole evaporation
  and the mechanism by which information escapes [CONTESTED; the
  Page-curve/island calculations of the 2020s strongly suggest unitarity
  is preserved but lack a complete theory].
- **Why it matters:** the deepest problem at the interface of quantum
  mechanics, gravity, and thermodynamics.
- **Resolution paths:** theoretical (holography, quantum extremal surfaces,
  replica wormholes), observational probes are essentially absent —
  possible signatures in Hawking-radiation-like spectra or ringdown
  overtones are [SPECULATIVE].
- **Limitations:** no direct experimental handle; resolution likely awaits
  a theory of quantum gravity.

## A.13 Inflation and the early universe

- **Missing:** the inflaton field/particle, the energy scale of inflation,
  and whether inflation is even the correct paradigm for the horizon and
  flatness problems [inflation strongly supported by CMB observations;
  mechanism UNKNOWN].
- **Why it matters:** sets initial conditions for all structure and
  determines whether the universe is typical or fine-tuned.
- **Resolution paths:** primordial B-mode searches (LiteBIRD, CMB-S4,
  Simons Observatory), non-Gaussianity constraints, spectral index running,
  21-cm probes of small-scale power.
- **Limitations:** tensor-to-scalar ratio r is only bounded (r ≲ 0.03–0.036
  at 95%); many inflation models remain viable; reheating is unconstrained.

## A.14 Origin of life / biosignatures

- **Missing:** any confirmed detection of life beyond Earth; no consensus
  framework exists for interpreting ambiguous biosignatures
  [UNKNOWN — no detection exists].
- **Why it matters:** the highest-stakes question in the field.
- **Resolution paths:** JWST atmospheric characterization of temperate
  terrestrial planets (K2-18 b claims remain [CONTESTED]), next-gen
  extremely large telescopes, Habitable Worlds Observatory (proposed),
  technosignature surveys (Breakthrough Listen, UAP), in-situ missions.
- **Limitations:** no confirmed terrestrial exoplanet atmosphere detection
  at biosignature precision; false positives (e.g., abiotic O₂ from water
  photolysis) are poorly calibrated; instrument contrast requirements are
  extreme.

## A.15 Flares, space weather, and stellar activity

- **Missing:** reliable prediction of extreme solar/stellar flares and CMEs
  and their stellar-environment consequences; the mechanism of superflare
  production on Sun-like stars [PARTIALLY OBSERVED; prediction capability
  LIMITED].
- **Why it matters:** space-weather risk to infrastructure and crewed
  missions; habitability of exoplanets orbiting active M dwarfs.
- **Resolution paths:** Parker Solar Probe and Solar Orbiter in-situ
  measurements; synoptic magnetic-field monitoring; stellar activity
  surveys (TESS, PLATO, Rubin).
- **Limitations:** flare trigger mechanisms are not understood well enough
  for deterministic forecasting; stellar CME detection is difficult.

## A.16 Solar/stellar interior dynamics and dynamos

- **Missing:** a predictive theory of the solar dynamo (cycle amplitude,
  timing, hemispheric asymmetries) and of differential rotation/meridional
  circulation coupling [STRONGLY SUPPORTED INCOMPLETE].
- **Why it matters:** underlies space weather, stellar spin-down, and
  angular-momentum transport in all stars.
- **Resolution paths:** helioseismology (SDO/HMI, GONG), Parker Solar Probe
  polar measurements, 3-D MHD global dynamo simulations, asteroseismology
  of Sun-like stars.
- **Limitations:** simulation resolution cannot reach kinetic scales;
  tachocline physics is parameterized, not derived.

## A.17 Galaxy formation and the baryon cycle

- **Missing:** the quantitative regulation of star formation by feedback
  (supernovae, AGN, stellar winds) and the missing-baryons problem in
  halos; the detailed mapping of cold gas accretion [STRONGLY SUPPORTED
  INCOMPLETE].
- **Why it matters:** galaxy properties span orders of magnitude and are
  set by this feedback loop.
- **Resolution paths:** ALMA and ngVLA cold-gas maps, JWST resolved stellar
  populations, cosmological simulations (IllustrisTNG, EAGLE, FIRE,
  Auriga) converging with observations.
- **Limitations:** subgrid feedback prescriptions are calibrated, not
  predictive; resolution limits prevent direct simulation of the
  multiphase ISM.

## A.18 Galactic center and nuclear star cluster

- **Missing:** the dynamics of the Sgr A* environment, the origin of the
  young, massive stars within ~0.5 pc of the SMBH, and the population of
  faint compact objects near the center [OBSERVATIONALLY INFERRED for the
  population; origins UNKNOWN].
- **Why it matters:** a unique laboratory for extreme gravity and star
  formation in tidal fields.
- **Resolution paths:** GRAVITY/VLTI interferometry, JWST deep imaging,
  next-gen 30-m-class telescopes, pulsar timing near Sgr A*, LISA for
  stellar-mass inspirals.
- **Limitations:** crowding and extinction; sensitivity to faint sources
  near the SMBH remains limited.

## A.19 Magnetic fields across cosmic scales

- **Missing:** the origin of the first (primordial) magnetic fields and the
  amplification chain to observed μG–mG fields in galaxies and clusters
  [SPECULATIVE for primordial origin; mechanism INCOMPLETE].
- **Why it matters:** magnetic fields affect star formation, cosmic-ray
  propagation, and cluster physics.
- **Resolution paths:** SKA rotation-measure surveys, LOFAR low-frequency
  maps, Faraday tomography, numerical MHD dynamo models.
- **Limitations:** Faraday rotation is a line-of-sight integral; degeneracy
  between field strength, ordering, and electron density.

## A.20 Exoplanet demographics and habitability boundaries

- **Missing:** the occurrence rate and composition of terrestrial planets
  in habitable zones; the inner edge of the habitable zone for M dwarfs;
  atmospheric retention under stellar activity [PARTIALLY OBSERVED; key
  rates UNKNOWN].
- **Why it matters:** directly sets the prior for biosignature searches.
- **Resolution paths:** Rubin/LSST microlensing census, PLATO transit
  survey, Roman microlensing, JWST/ELT atmospheric characterization,
  TESS extended mission.
- **Limitations:** Earth-size HZ planets are at/below detection thresholds
  for most methods; occurrence-rate extrapolations rely on model-dependent
  completeness corrections.

### Field-gap summary

The recurring pattern: **observations exist but interpretations are
model-limited** (Hubble/S₈ tension, reionization, galaxy feedback) or
**the required measurements do not yet exist** (Pop III spectra, UHECR
sources, SMBH seeds, biosignatures). The single highest-leverage future
facilities named across gaps are JWST (deep spectroscopy), Rubin/LSST and
Euclid (statistics), SKA/LOFAR (radio), LISA/3G-GW detectors (gravitational
waves), and 21-cm arrays (cosmology). Cross-references: the companion
treatise `../44_UNSOLVED_PROBLEMS/unsolved_problems.md` and CSV provide a
parallel, problem-oriented catalog (UP-001–UP-068).

---

# PART B — CORPUS COVERAGE GAPS

This audit was performed on 2026-11-24 against the file tree of
`astronomy_astrophysics_main/`. Counts exclude `README.md` index files
unless noted. Word counts were measured with `wc -w` on Markdown bodies.

## B.1 Department coverage vs the 542-domain taxonomy

The taxonomy assigns **542 numbered domains** across departments 02–30
(TAXONOMY_MAP.md). Coverage status measured as treatise files present:

| Dept | Domains | Treatise files | Coverage | Avg words/file |
|------|---------|---------------|----------|----------------|
| 02 Foundations | 12 | 12 | complete | ~2,500 |
| 03 History & Philosophy | 18 | 18 | complete | ~3,180 |
| 04 Mathematics | 18 | 18 | complete | ~2,920 |
| 05 Physical Foundations | 20 | 20 | complete | ~3,550 |
| 06 Celestial Mechanics | 18 | **9** | **50% — 9 domains missing** | ~2,410 |
| 07 Observational Astronomy | 22 | 22 | complete | ~2,470 |
| 08 Telescopes & Instrumentation | 18 | 18 | complete | ~3,540 |
| 09 Solar Physics | 18 | 18 | complete | ~3,580 |
| 10 Planetary Science | 18 | 18 | complete | ~3,370 |
| 11 Solar System | 26 | 26 | complete | ~3,190 |
| 12 Exoplanets | 18 | 18 | complete | ~3,070 |
| 13 Stellar Astrophysics | 24 | 24 | complete | ~2,690 |
| 14 Stellar Death | 16 | 16 | complete | ~4,360 |
| 15 Compact Objects | 18 | 18 | complete | ~4,060 |
| 16 ISM & IGM | 18 | 18 | complete | ~3,820 |
| 17 Star Formation | 18 | 18 | complete | ~3,350 |
| 18 Galaxies | 20 | 20 | complete | ~2,675 |
| 19 Large-Scale Structure | 16 | 16 | complete | ~4,700 |
| 20 Cosmology | 24 | 24 | complete | ~2,270 |
| 21 Relativistic Astrophysics | 18 | **14** | **78% — 4 domains missing** | ~4,240 |
| 22 Dark Matter & Dark Energy | 22 | 22 | complete | ~2,170 |
| 23 Particle Astrophysics | 16 | 16 | complete | ~2,460 |
| 24 Gravitational Waves | 14 | **8** | **57% — 6 domains missing** | ~3,790 |
| 25 Transient Astronomy | 15 | **5** | **33% — 10 domains missing** | ~4,020 |
| 26 Astrochemistry | 15 | 15 | complete | ~4,480 |
| 27 Astrobiology | 18 | 18 | complete | ~2,450 |
| 28 Planetary Environments | 12 | 12 | complete | ~4,560 |
| 29 Space Missions | 15 | 15 | complete | ~4,370 |
| 30 Computational Astrophysics | 17 | 17 | complete | ~2,170 |
| **Total** | **542** | **508** | **~94%** | |

**Coverage gaps (domains with no treatise):**

- **06_CELESTIAL_MECHANICS (9 missing of 18):** only two-body, three-body,
  restricted three-body, Keplerian orbits, perturbation theory, resonance,
  orbital elements, n-body dynamics, and Lagrangian/Hamiltonian mechanics
  exist. Missing topics include (per taxonomy): chaos and Lyapunov
  exponents in celestial mechanics, secular perturbation theory, Hill-sphere
  and Roche-lobe dynamics, tidal evolution of orbits, spin–orbit coupling,
  radiation pressure and Poynting–Robertson drag, and solar-system-specific
  applications. *Priority: HIGH — foundational department at 50%.*
- **21_RELATIVISTIC_ASTROPHYSICS (4 missing of 18):** missing treatises are
  concentrated in specialized topics (see directory listing; e.g.,
  black-hole thermodynamics details, wormholes/chronology protections, and
  related edge topics — verify against the directive's domain list before
  assigning IDs).
- **24_GRAVITATIONAL_WAVES (6 missing of 14):** covers detection, theory,
  BHBH/BNS/NSBH mergers, detectors, PTA — but lacks continuous-wave
  searches, stochastic background characterization details, standard-siren
  cosmology, lensing of GWs, and extreme-mass-ratio inspirals.
- **25_TRANSIENT_ASTRONOMY (10 missing of 15 — worst department):** only
  FRBs, pulsar astronomy, radio transients, radio source populations, and
  synchrotron sources exist. Missing: supernovae taxonomy and light-curve
  physics, tidal disruption events, gamma-ray bursts, kilonovae,
  novae/recurrent novae, superluminous supernovae, stellar flares as a
  class, gravitational-wave-triggered transients, transient surveys and
  alert brokers (ZTF, Rubin/LSST alert streams), and multi-messenger
  transient coordination. *Priority: HIGHEST — this department covers the
  field's fastest-growing area and is 33% complete.*
- **Department 40_SCIENTIFIC_DISCOVERIES: 0 files** (directory empty; no
  README). The department-level registry row still says IN PROGRESS — now
  effectively NOT STARTED. *Priority: HIGH.*

## B.2 Depth gaps — thin treatises

STANDARDS.md §9 targets 8,000–25,000 words for major domains (5,000–12,000
per the assignment directive). Measured department totals and thin-file
counts (files < 4,000 words):

| Dept | Files | Total words | Files <4k | Avg words/file | Assessment |
|------|-------|------------|-----------|----------------|------------|
| 02 Foundations | 12 | ~29,900 | 12 | ~2,490 | all thin — expansion needed |
| 03 History | 18 | ~57,200 | 18 | ~3,180 | all thin |
| 04 Mathematics | 18 | ~52,500 | 17 | ~2,920 | nearly all thin |
| 05 Physical Foundations | 20 | ~71,000 | 10 | ~3,550 | mixed |
| 06 Celestial Mechanics | 9 | ~21,700 | 8 | ~2,410 | thin + incomplete |
| 07 Observational Astronomy | 22 | ~54,400 | 19 | ~2,470 | mostly thin |
| 08 Telescopes | 18 | ~63,700 | 15 | ~3,540 | mostly thin |
| 09 Solar Physics | 18 | ~64,400 | 17 | ~3,580 | mostly thin |
| 10 Planetary Science | 18 | ~60,700 | 16 | ~3,370 | mostly thin |
| 11 Solar System | 26 | ~82,900 | 26 | ~3,190 | all thin (registry already flags) |
| 12 Exoplanets | 18 | ~55,300 | 14 | ~3,070 | mostly thin |
| 13 Stellar Astrophysics | 24 | ~64,700 | 24 | ~2,690 | **all thin — largest all-thin dept** |
| 14 Stellar Death | 16 | ~69,700 | 4 | ~4,360 | good |
| 15 Compact Objects | 18 | ~73,100 | 6 | ~4,060 | good |
| 16 ISM | 18 | ~68,700 | 7 | ~3,820 | mostly adequate |
| 17 Star Formation | 18 | ~60,300 | 14 | ~3,350 | mostly thin |
| 18 Galaxies | 20 | ~53,500 | 20 | ~2,675 | **all thin** |
| 19 LSS | 16 | ~75,100 | 0 | ~4,700 | best-in-class |
| 20 Cosmology | 24 | ~54,500 | 24 | ~2,270 | **all thin — lowest avg** |
| 21 Relativistic Astro | 14 | ~59,400 | 2 | ~4,240 | good where present |
| 22 Dark Sector | 22 | ~47,700 | 20 | ~2,170 | **all thin — lowest total** |
| 23 Particle Astro | 16 | ~39,300 | 15 | ~2,460 | nearly all thin (registry flags each file) |
| 24 Gravitational Waves | 8 | ~30,400 | 4 | ~3,790 | thin + incomplete |
| 25 Transients | 5 | ~20,100 | 3 | ~4,020 | thin + most incomplete |
| 26 Astrochemistry | 15 | ~67,200 | 0 | ~4,480 | good |
| 27 Astrobiology | 18 | ~44,200 | 16 | ~2,450 | nearly all thin |
| 28 Planetary Environments | 12 | ~54,700 | 0 | ~4,560 | good |
| 29 Space Missions | 15 | ~65,500 | 3 | ~4,370 | good |
| 30 Computational | 17 | ~36,900 | 17 | ~2,170 | **all thin (registry already flags)** |

**Highest-priority expansion targets** (all-thin departments with large
domain counts): 13 Stellar Astrophysics (24 files), 20 Cosmology (24),
18 Galaxies (20), 22 Dark Sector (22, lowest total words despite covering
Hubble tension, dark energy, and inflation), 27 Astrobiology (18), 30
Computational Astrophysics (17, registry already recommends expansion).

## B.3 Reference-archive gaps (departments 31–47)

| Archive | Files | State | Gap |
|---------|-------|-------|-----|
| 31 Constants | CONSTANTS.md (4.2k w) + constants.csv | DRAFT | Verify constants against CODATA 2018/2022 exact values; flag any stellar/solar constants needing epoch specification. |
| 32 Object Database | schema.sql + 4 CSVs | DRAFT | Check row counts and identifier provenance; add missing object classes (exoplanets, GW events, FRBs, pulsars are unevenly covered). |
| 33 Catalogues | catalogues.md (9.5k w) + CSV | DRAFT | CSV coverage vs .md list needs reconciliation; add recent data releases (Gaia DR3 already?, DESI, Rubin preview). |
| 34 Observatories | observatories.md (14k w) + CSV (~45 facilities) | DRAFT | Good coverage; verify statuses (several facilities change state); add next-gen facilities announced after freeze. |
| 35 Mission Archive | missions.md (11.5k w) + CSV | DRAFT | Verify mission lists against official archives; flag proposed vs flown. |
| 36 Cosmic History | cosmic_history.md (5.2k w) + epochs.csv | DRAFT | Adequate skeleton; needs cross-check of epoch boundaries vs literature. |
| 37 Milky Way | milky_way.md (8.8k w) only — **no CSV** | DRAFT | Missing structured component data (stellar populations, gas phases, halo parameters) as CSV. |
| 38 Elements | nucleosynthesis.md (7.6k w) + element_origins.csv | IN PROGRESS per registry | Confirm file completeness vs 18-domain? (Note: 38 is an archive, not a domain dept — verify scope with directive.) |
| 39 Equations | equations.md (**24.2k w — largest file**) + equations.csv (183 eqs) | DRAFT | CSV ↔ .md cross-check needed; check every equation has symbol definitions, units, worked example per STANDARDS §3. |
| 40 Discoveries | **EMPTY — 0 files** | NOT STARTED | Critical gap; should catalog landmark discoveries with dates, observers, evidence. |
| 41 Scientists | scientists.md (16.9k w) only | DRAFT | No CSV/structured records; check for missing thinkers and accurate dates. |
| 42 Literature | literature.md (4.7k w) + CSV | DRAFT | Bibliography likely thin for 542 domains; needs systematic expansion and [UNVERIFIED] audits. |
| 43 Institutions | institutions.md (10.3k w) + CSV | DRAFT | Verify institution list completeness. |
| 44 Unsolved Problems | unsolved_problems.md (5.9k w) + CSV (46 problems) | DRAFT | Good; cross-reference IDs into research_gaps.csv for deduplication. |
| 45 Interdisciplinary | interdisciplinary.md (11.2k w) | DRAFT | Adequate. |
| 46 Knowledge Graph | ontology.md (1.4k w) + entities.json + relations.csv | DRAFT | Verify graph coverage — 542 domains should map to entities; relations.csv row count vs expectations unknown. |
| 47 Datasets | datasets.md (6.7k w) + datasets.csv (37 datasets) | DRAFT | Likely incomplete vs real survey inventory (SDSS, Gaia, LSST, SKA, ALMA, JWST archives, etc.); expand. |

## B.4 Structural and verification gaps

1. **No README.md in 48_RESEARCH_GAPS prior to this assignment** (now
   created alongside this file).
2. **Department 40 empty;** registry row stale.
3. **Registry domain-level table is incomplete:** only ~60 domain rows are
   populated (AA-10, AA-11, AA-12, AA-23, AA-26, AA-30, AA-34 shown); the
   other ~480 domains lack per-domain registry entries with word counts.
   A registry-completion pass is needed.
4. **Status inflation risk:** most departments are marked DRAFT COMPLETE in
   the department table while individual treatises sit at DRAFT and several
   registries already note "below word target." No department has undergone
   the independent verification pass required for AUDITED (STANDARDS §10).
5. **Evidence-label audit pending:** spot-checks should verify that claims
   in thin treatises carry correct labels (e.g., Pop III, Oort cloud,
   Hubble tension) and that no invented parameters slipped in
   (STANDARDS §5).
6. **Citation audit pending:** bibliographies across ~500 treatises were
   written by different agents; systematic [UNVERIFIED] marking and
   deduplication needed. Prefer ADS-verifiable references.
7. **Equation coverage:** 39_EQUATIONS_AND_MODELS holds 183 equations, but
   per-department equations should be cross-linked; departments 02–06
   (foundations, math, celestial mechanics) have the fewest worked-example
   equations relative to their scope.
8. **Duplicate/overlap risk:** departments 16/17/26/38 (ISM, star formation,
   astrochemistry, nucleosynthesis) and 20/22/19 (cosmology, dark sector,
   LSS) overlap heavily; a cross-reference consistency pass would help.
9. **Constants propagation:** STANDARDS §3 requires constants from
   31_ASTRONOMICAL_CONSTANTS once available — it now exists; departments
   drafted before it should be checked for hard-coded outdated values.
10. **Multilingual/metadata consistency:** verify every treatise has the
    required metadata block (domain_id, status, evidence_labels).

## B.5 Recommended remediation order

1. Fill 25_TRANSIENT_ASTRONOMY (10 missing treatises) and 06/24 gaps.
2. Create 40_SCIENTIFIC_DISCOVERIES content; fix registry row.
3. Depth-expansion pass on all-thin departments: 13, 20, 18, 22, 27, 30.
4. Complete registry domain-level table for all 542 domains.
5. Independent verification pass per department → AUDITED status.
6. Expand reference archives: 37 (add CSV), 47 datasets, 42 literature,
   46 knowledge-graph entity coverage.
7. Equation and constants consistency audit (39 ↔ all departments).

## Comprehensive synthesis

The corpus has achieved breadth-first coverage of ~94% of the 542-domain
taxonomy with ~1.0 M words across departments 02–30, and solid reference
archives in most of departments 31–47. The binding constraints are now
**depth** (the median treatise is ~3,000 words vs the 5–12k target),
**completeness** (34 missing treatises, worst in Transients and Celestial
Mechanics; Discoveries empty), and **verification** (no department has been
independently audited; the registry's domain-level table is ~10% populated).
On the field side, the dominant open problems are the dark sector
(identity of dark matter and dark energy), early-universe observations
(Pop III, reionization, SMBH seeds), multi-messenger source identification
(FRBs, UHECRs), nuclear astrophysics (NS EOS, r-process), and the
Hubble/S₈ tensions; the corpus's own Part-A register and the UP catalog in
44_UNSOLVED_PROBLEMS track these in parallel.

## Bibliography

Primary standards: `01_CORPUS_ARCHITECTURE/STANDARDS.md` v1.0;
`01_CORPUS_ARCHITECTURE/TAXONOMY_MAP.md`; `50_PROGRESS_REGISTRY/REGISTRY.md`;
`44_UNSOLVED_PROBLEMS/unsolved_problems.md/.csv`.

For field-gap factual background, standard reviews (not exhaustively
cited; verify before reuse in treatises): Planck Collaboration cosmology
papers (A&A 641, 2020); NICER mass–radius results (Riley et al. 2019;
Miller et al. 2019, 2021); GW170817 multi-messenger papers (Abbott et al.
2017, ApJL 848); SH0ES (Riess et al. 2022, ApJL 934); DESI 2024 BAO results
(arXiv:2404.03002); CHIME FRB catalog papers; Auger spectrum papers
(Phys. Rev. D). All references here are review-level pointers — individual
treatises must cite primary sources per STANDARDS §6.

## Glossary

- **Field gap:** unsolved problem in astronomy/astrophysics.
- **Corpus gap:** deficiency of coverage, depth, or verification in this corpus.
- **DRAFT COMPLETE:** full first draft exists, not yet audited (STANDARDS §8).
- **AUDITED:** passed independent verification pass (STANDARDS §10).

## Equation and symbol index

None — this is a register, not a derivation treatise.

## Suggested further study

1. `44_UNSOLVED_PROBLEMS/unsolved_problems.md` — parallel problem catalog.
2. `01_CORPUS_ARCHITECTURE/STANDARDS.md` — rules governing all artifacts.
3. `50_PROGRESS_REGISTRY/REGISTRY.md` — live status of all departments.
4. Annual Reviews of Astronomy and Astrophysics "unsolved problems"
   surveys for updating Part A at each corpus revision.
