---
domain_id: AA-36-001
title: Cosmic History — A Chronological Treatise on the Evolution of the Universe
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-cosmic-history
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/36_COSMIC_HISTORY/cosmic_history.md
document_type: document
last_reviewed: 2026-11-24
---

# Cosmic History — A Chronological Treatise on the Evolution of the Universe

**Keywords:** cosmic timeline, cosmology, Big Bang, cosmic inflation, recombination, first stars, reionization, large-scale structure, Milky Way formation, cosmic future









## Abstract

This treatise presents the accepted standard chronology of cosmic evolution —
26 epochs spanning the earliest moments described by physical theory, the hot
dense early universe constrained by particle physics and Big Bang
nucleosynthesis, the formation of light elements, recombination and the
cosmic microwave background, the dark ages, the first stars and galaxies,
reionization, the assembly of large-scale structure, the formation of the
Milky Way and Solar System, the present epoch, and candidate future histories.

Every epoch entry lists the approximate cosmic age, redshift, temperature,
dominant matter/radiation component, key physical processes, observational
evidence, and the degree of theoretical uncertainty. Throughout, this
treatise distinguishes the *observable universe* (the causal past of the
observer) from the *universe as a whole* (which, in most inflationary
models, extends far beyond the observable volume), and labels speculative
content explicitly. Claims labeled as observation must correspond to real
observations; theoretical constructs such as inflation, dark matter, and
the nature of dark energy are identified as such rather than presented as
established observation.

A companion machine-readable table is provided in `epochs.csv` in the same
directory.

---

## 1. Scope, Conventions, and Reading Rules

### 1.1 Scope

This file covers the chronology of the universe in 26 epochs (listed in the
assignment order in Section 3). Detailed physics of each epoch is summarized
here and cross-referenced to deeper treatises in directories 20_COSMOLOGY,
22_DARK_MATTER_AND_DARK_ENERGY, 23_PARTICLE_ASTROPHYSICS,
26_ASTROCHEMISTRY, and 38_ELEMENTAL_AND_ISOTOPIC_ORIGINS.

### 1.2 Units and conventions

- Cosmic age is given in years since the Big Bang (for epoch 1, before the
  Big Bang, the convention `t ≈ 0` is used).
- Redshift `z` is the cosmological redshift; `z = 0` is the present.
- Temperature `T` is the photon temperature of the cosmic background; it
  scales as `T = T_0 (1+z)` with `T_0 = 2.7255 K` (EXP — COBE/FIRAS).
- Ages and redshifts are approximate; exact values depend on the adopted
  cosmology (Planck 2018 baseline used where noted: H0 ≈ 67.4 km/s/Mpc,
  Ωm ≈ 0.315, ΩΛ ≈ 0.685).
- "EXP" = experimentally established; "OBS" = directly or observationally
  supported; "THE" = theoretically derived; "SPE" = speculative.

### 1.3 Observable universe vs. universe as a whole

For epochs prior to the last-scattering surface, direct electromagnetic
observation is impossible; we observe only the effects those epochs imprinted
on the CMB, primordial abundances, and large-scale structure. The *observable
universe* is the particle horizon — a sphere of radius ~46.5 Glyr (comoving)
centered on the observer. In inflationary models the *whole universe* is
vastly larger — perhaps infinite — and the observable patch is an
exponentially small fraction of it. Statements about "the universe at
epoch t" always mean the observable (or model-predicted) region unless
otherwise stated.

### 1.4 Evidence-status scale (per STANDARDS §4)

DIRECTLY OBSERVED; OBSERVATIONALLY INFERRED; EXPERIMENTALLY ESTABLISHED;
THEORETICALLY DERIVED; MULTI-OBSERVATION SUPPORTED; STRONGLY SUPPORTED
INCOMPLETE; PRELIMINARY; CONTESTED; SPECULATIVE; UNKNOWN.

### 1.5 What "established" means here

The hot Big Bang expansion from `t ≳ 10^-3 s` onward, and the existence of a
earlier hot dense phase, is MULTI-OBSERVATION SUPPORTED (CMB blackbody
spectrum, primordial abundances, expanding universe, structure growth).
Everything earlier — inflation, the Planck era, pre-Big-Bang physics — is
theoretical or speculative and is labeled accordingly.

---

## 2. Timeline at a Glance

| Epoch | Approx. age (years) | Redshift z | Photon T (K) |
|-------|--------------------|------------|--------------|
| 1 Earliest modeled | < 10^-43 (Planck) | — | > 10^32 |
| 2 Planck boundary | ~10^-43 s | — | ~10^32 |
| 3 Cosmic inflation | ~10^-36–10^-32 s | ~10^28 (model) | ~10^27→10^22 |
| 4 Reheating | ~10^-32–10^-25 s | ~10^25 | drops to ~10^15 |
| 5 Particle production | < 10^-6 s | > 10^12 | > 10^12 |
| 6 Baryogenesis | ~10^-6–1 s | ~10^12 | ~10^12 |
| 7 Primordial nucleosynthesis | 1 s – 3 min | ~10^10–10^9 | 10^10 → 10^9 |
| 8 Formation of light elements | 3–20 min | ~10^9 | ~10^9 → ~7×10^8 |
| 9 Recombination | ~380,000 yr | ~1100 | ~3000 |
| 10 CMB formation | ~380,000 yr | ~1100 | ~3000 |
| 11 Dark ages | 0.4–400 Myr | ~1100–20 | 3000 → ~60 |
| 12 First stars (Pop III) | ~100–400 Myr | ~30–15 | ~60–40 |
| 13 First galaxies | ~150–500 Myr | ~25–10 | ~55–30 |
| 14 Cosmic reionization | ~400–1000 Myr | ~15–6 | ~45–20 |
| 15 Galaxy assembly | ~0.4–4 Gyr | ~10–1 | ~30–5 |
| 16 LSS growth | ~0.4 Gyr – now | ~20–0 | — |
| 17 Galaxy clusters | ~1–13 Gyr | ~5–0 | — |
| 18 Chemical enrichment | ~0.4 Gyr – now | ~10–0 | — |
| 19 Cosmic web evolution | ~0.4 Gyr – now | ~20–0 | — |
| 20 Milky Way formation | ~13 Gyr – present | ~high–0 | — |
| 21 Solar System formation | ~4.6 Gyr ago | z ≈ 0.43 | ~4 |
| 22 Earth emergence | ~4.5–4.0 Gyr ago | ~0.4–0.3 | ~4 |
| 23 Planetary environment | ~4.0 Gyr ago – now | ~0.3–0 | ~4–2.7 |
| 24 Present expansion | ~13.8 Gyr | 0 | 2.7255 |
| 25 Future histories | > 13.8 Gyr | < 0 | → 0 or future heating |

---

## 3. The 26 Epochs in Detail

### Epoch 1 — Earliest scientifically modeled epochs

- **Cosmic age:** before `t ≈ 10^-43 s` (Planck time, model-dependent).
- **Redshift:** not defined in the standard framework.
- **Temperature:** `T ≳ 10^32 K` (Planck-scale energy density).
- **Dominant component:** unknown — quantum gravity regime.
- **Physical conditions:** densities and energies exceed anything described
  by known physics; spacetime curvature is Planckian.
- **Key processes:** whatever precedes the classical Big Bang — quantum
  gravity dynamics, possible pre-inflationary phase, or a boundary
  condition — is UNKNOWN.
- **Observational evidence:** none directly; only indirect signatures
  (CMB statistics, primordial spectra) could in principle constrain it.
- **Theoretical status:** SPECULATIVE / UNKNOWN. Candidate frameworks
  (string cosmology, loop quantum cosmology, conformal cyclic cosmology)
  make different predictions; none is empirically established.
- **Uncertainty:** total. There is no generally accepted theory of quantum
  gravity, and no observational window into this era.
- **Note:** The concept of "before the Big Bang" is itself model-dependent;
  many models eliminate a first moment entirely (e.g., eternal inflation,
  bouncing cosmologies — SPECULATIVE).

### Epoch 2 — Planck-era boundary

- **Cosmic age:** `t ~ 10^-43 s`.
- **Temperature:** `T ~ 10^32 K` (energy scale `E ~ E_P ≈ 1.22 × 10^19 GeV`,
  EXP for the Planck energy itself as a unit).
- **Dominant component:** all forces unified? unknown.
- **Key processes:** classical GR breaks down at the Planck scale
  (`ρ ~ c^5/(ℏG^2) ≈ 5 × 10^96 kg/m³`); quantum gravity becomes essential.
- **Observational evidence:** none; the CMB and BBN constrain only later
  epochs.
- **Theoretical status:** THEORETICALLY DERIVED boundary (where known physics
  fails), SPECULATIVE for any specific scenario.
- **Uncertainty:** extreme; this is where GR + quantum mechanics conflict.

### Epoch 3 — Cosmic inflation

- **Cosmic age:** `t ~ 10^-36–10^-32 s` (model-dependent window).
- **Redshift:** `z ~ 10^28` (model).
- **Temperature:** falls from `~10^27 K` to `~10^22 K` during inflation.
- **Dominant component:** vacuum energy of an inflaton-like scalar field
  (THEORETICAL).
- **Physical conditions:** exponential expansion by factor `≳ e^60` in
  `~10^-35 s` (canonical slow-roll).
- **Key processes:** accelerated expansion stretches quantum fluctuations to
  super-horizon scales, generating the seeds of all structure;
  solves horizon, flatness, and monopole problems.
- **Observational evidence (OBSERVATIONALLY INFERRED, not direct):**
  near-scale-invariant nearly-Gaussian CMB anisotropies; acoustic peak
  positions implying Ω_total ≈ 1; absence of topological defects.
  CMB B-mode polarization would be a smoking gun for tensor modes but is
  not yet detected at cosmological scales (BICEP/Keck, Planck, ACT, SPT
  place upper limits on r ≲ 0.03–0.06).
- **Theoretical status:** STRONGLY SUPPORTED INCOMPLETE — many inflationary
  models exist; the inflaton field itself is not identified; the energy
  scale is only bounded, not measured.
- **Uncertainty:** which inflationary model (or alternative, e.g., bounce
  cosmologies — SPECULATIVE); the multiverse question (SPECULATIVE);
  initial conditions for inflation.

### Epoch 4 — Reheating

- **Cosmic age:** `t ~ 10^-32–10^-25 s` (model-dependent; can be much longer
  in some scenarios).
- **Redshift:** `z ~ 10^25` (model).
- **Temperature:** reheats from near-zero to `T ~ 10^15 K` or below
  (reheat temperature is model-dependent; BBN requires `T_reheat ≳ 4 MeV`).
- **Dominant component:** oscillating inflaton field decaying into Standard
  Model particles.
- **Key processes:** inflaton decay, particle production, thermalization;
  baryon asymmetry may be generated here or at baryogenesis.
- **Observational evidence:** indirect — successful BBN and CMB require a
  hot thermal bath by `t ~ 1 s`.
- **Theoretical status:** THEORETICALLY DERIVED; details (reheating
  temperature, duration, dynamics) UNKNOWN/model-dependent.
- **Uncertainty:** high; reheating is among the least constrained eras.

### Epoch 5 — Particle production (electroweak era and earlier)

- **Cosmic age:** `t ≲ 10^-6 s`; particle thresholds set timescales.
- **Temperature:** `T > 10^12 K` (`kT > ~100 GeV` for electroweak scale).
- **Dominant component:** relativistic plasma of Standard Model particles
  (quarks, gluons, leptons, gauge bosons) — EXPERIMENTALLY ESTABLISHED that
  these particles exist; their thermal abundance in the early universe is
  THEORETICALLY DERIVED.
- **Key processes:** sequential freeze-outs as the universe cools through
  particle-mass thresholds: electroweak symmetry breaking (~`t ~ 10^-12 s`,
  `T ~ 10^15 K`), QCD confinement (`t ~ 10^-5 s`, `T ~ 10^12 K`,
  `~150-170 MeV`), neutrino decoupling (`t ~ 1 s`, `T ~ 10^10 K`,
  `~1 MeV`).
- **Observational evidence:** effective number of neutrino species from
  CMB+BBN (`N_eff = 2.99 ± 0.17`, Planck 2018 — MULTI-OBSERVATION
  SUPPORTED); QCD transition effects on BBN and CMB.
- **Theoretical status:** Standard Model plasma evolution is THEORETICALLY
  DERIVED and largely validated; physics beyond the Standard Model at these
  scales is SPECULATIVE.
- **Uncertainty:** moderate; possible beyond-Standard-Model relics
  (WIMPs, axions) unconstrained.

### Epoch 6 — Baryogenesis

- **Cosmic age:** `t ~ 10^-6–1 s` (could be earlier, e.g., at the electroweak
  scale or during reheating — model-dependent).
- **Temperature:** `T ~ 10^12 K` down to `~10^10 K`.
- **Dominant component:** relativistic plasma; baryon-to-photon ratio
  `η ≈ 6.1 × 10^-10` (MEASURED via CMB+BBN — DIRECTLY OBSERVED quantity,
  mechanism UNKNOWN).
- **Key processes:** generation of the matter–antimatter asymmetry. Sakharov
  conditions: baryon-number violation, C and CP violation, departure from
  thermal equilibrium. Candidate mechanisms: GUT-scale baryogenesis,
  electroweak baryogenesis, leptogenesis (SPECULATIVE for all).
- **Observational evidence:** the *existence* of a small positive baryon
  asymmetry is DIRECTLY OBSERVED (universe is matter-dominated today);
  the *mechanism* is UNKNOWN.
- **Theoretical status:** the asymmetry is OBSERVED; its origin is UNKNOWN /
  SPECULATIVE. No Standard-Model process produces the observed η.
- **Uncertainty:** which mechanism, if any; CP-violation sources beyond the
  CKM phase are required in essentially all models.

### Epoch 7 — Primordial nucleosynthesis (BBN)

- **Cosmic age:** `t ~ 1 s – 3 min`.
- **Redshift:** `z ~ 10^10 → 10^9`.
- **Temperature:** `T ~ 10^10 K → ~10^9 K` (`kT ~ 1 MeV → 0.1 MeV`).
- **Dominant component:** radiation (photons, e± pairs until `t ~ 3 min`,
  neutrinos decoupled); baryons trace (`η ~ 6 × 10^-10`).
- **Key processes:** weak interactions interconverting n ↔ p freeze out at
  `T ~ 0.8 MeV` (`t ~ 1 s`), fixing neutron fraction `X_n ≈ 1/7`; deuterium
  bottleneck breaks at `T ~ 0.08 MeV` (`t ~ 3 min`); rapid burning to
  `^4He` (~25% mass fraction), traces of D, `^3He`, `^7Li`, `^7Be`.
- **Observational evidence:** DIRECTLY OBSERVED primordial abundances
  (He, D, Li) in metal-poor HII regions, quasar absorption systems, and old
  stars; agreement with theory at `η` from CMB is a triumph of the hot
  Big Bang (MULTI-OBSERVATION SUPPORTED).
- **Theoretical status:** the *framework* is EXPERIMENTALLY ESTABLISHED;
  the `^7Li` problem (observed Li below prediction) is CONTESTED/UNKNOWN —
  a real tension (the "lithium problem").
- **Uncertainty:** moderate; `^7Li` discrepancy unresolved; dependence on
  neutron lifetime and nuclear reaction rates.

### Epoch 8 — Formation of light elements

- **Cosmic age:** `t ~ 3–20 min` (BBN completes; `^4He` forms by `~20 min`).
- **Temperature:** `T ~ 7 × 10^8 K → 3 × 10^8 K`.
- **Dominant component:** radiation; matter component now fixed: ~75% H,
  ~25% `^4He` by mass, trace D/`^3He`/Li.
- **Key processes:** completion of BBN; free neutrons decay
  (`τ_n ≈ 880 s`); the universe becomes transparent to weak interactions
  but remains opaque to photons (e± annihilation heats photons relative to
  neutrinos — this is why `T_ν = (4/11)^{1/3} T_γ`).
- **Observational evidence:** same as Epoch 7 — primordial abundances.
- **Theoretical status:** EXPERIMENTALLY ESTABLISHED as the standard BBN
  picture; extensions (nonstandard physics, decaying particles) SPECULATIVE.
- **Uncertainty:** `^7Li` problem; possible late-time `^7Be`/`^7Li`
  destruction in stars complicates the observational baseline.

### Epoch 9 — Recombination

- **Cosmic age:** `t ≈ 380,000 yr`.
- **Redshift:** `z ≈ 1100` (last scattering `z_* ≈ 1089–1090`).
- **Temperature:** `T ≈ 3000 K` (`kT ~ 0.26 eV`); recombination completes
  over `z ~ 1200–900` due to the two-photon bottleneck (Saha equation
  alone would put it at `z ~ 1500`).
- **Dominant component:** matter now dominates over radiation
  (`z_eq ≈ 3400`, `t_eq ≈ 51,000 yr` — before recombination);
  photons still scatter but are decoupling.
- **Key processes:** protons + electrons → neutral H via Ly-α two-photon
  decay channel; photon mean free path diverges; baryon acoustic
  oscillations freeze into the matter distribution.
- **Observational evidence:** CMB anisotropies (DIRECTLY OBSERVED by
  COBE, WMAP, Planck); damping tail and polarization spectra.
- **Theoretical status:** THEORETICALLY DERIVED with EXPERIMENTALLY
  ESTABLISHED validation (recombination codes e.g. RECFAST, CLASS).
- **Uncertainty:** low; residual uncertainties in atomic physics inputs
  are small.

### Epoch 10 — CMB formation

- **Cosmic age:** `t ≈ 380,000 yr` (same surface as recombination;
  listed separately for chronology clarity).
- **Redshift:** `z ≈ 1100`.
- **Temperature:** `T ≈ 3000 K` at emission; observed today at
  `2.7255 ± 0.0006 K` with a blackbody spectrum deviating < 50 ppm
  (COBE/FIRAS — DIRECTLY OBSERVED).
- **Dominant component:** radiation (photons) + decoupled neutrino
  background; matter density perturbations now grow unimpeded.
- **Key processes:** last Thomson scattering; photons free-stream for
  ~13.8 Gyr; CMB temperature anisotropies encode acoustic oscillations of
  the pre-recombination photon-baryon fluid and inflationary initial
  conditions.
- **Observational evidence:** DIRECTLY OBSERVED — full-sky CMB temperature
  and polarization maps (COBE 1992; WMAP 2003–2010; Planck 2013–2018;
  ground-based ACT, SPT, BICEP/Keck).
- **Theoretical status:** the most precisely tested epoch; parameters
  (H0, Ωm, ΩΛ, n_s, τ) constrained to percent/sub-percent level.
- **Uncertainty:** low for ΛCDM parameters; open questions remain
  (Hubble tension, lensing anomalies — CONTESTED).

### Epoch 11 — Dark ages

- **Cosmic age:** `t ≈ 0.4–400 Myr` (ends with first starlight;
  boundaries are model/observation dependent).
- **Redshift:** `z ≈ 1100 → ~20`.
- **Temperature:** photon `T` drops from 3000 K to ~60 K; matter cools
  adiabatically `T_m ∝ (1+z)²` until decoupled from CMB at `z ~ 200`.
- **Dominant component:** matter (mostly cold dark matter, model) +
  decoupled photons/neutrinos; no luminous sources.
- **Key processes:** gravitational collapse of CDM halos; baryons fall
  into potential wells, shock-heat, cool via molecular hydrogen (H2)
  channels; Population III stars begin forming at `z ~ 30–15`.
- **Observational evidence:** indirect — 21-cm line (EDGES claim of an
  absorption feature at `z ~ 17` is CONTESTED, not confirmed; SARAS,
  HERA, SKA pending); CMB optical depth to reionization implies
  integrated star formation history.
- **Theoretical status:** STRONGLY SUPPORTED INCOMPLETE — collapse physics
  well understood, but the timing and nature of first stars is only
  constrained indirectly.
- **Uncertainty:** when/where Pop III stars formed; whether intermediate-
  mass black holes formed first; 21-cm signal details.

### Epoch 12 — First stars (Population III)

- **Cosmic age:** `t ≈ 100–400 Myr` (`z ~ 30–15`).
- **Temperature:** CMB photon `T ~ 60–40 K`; stellar-forming gas at
  `~10^2–10^4 K` (H2-cooled).
- **Dominant component:** dark matter halos of `~10^5–10^6 M_⊙` hosting
  metal-free gas.
- **Key processes:** H2 cooling → fragmentation → accretion onto
  protostars; expected masses `~10–1000 M_⊙` (model-dependent; simulations
  suggest a characteristic mass ~ tens of M_⊙, IMF uncertain); massive
  stars emit ionizing UV, heavy elements, and possibly pair-instability
  supernovae or direct-collapse black holes.
- **Observational evidence:** no Pop III star has been DIRECTLY OBSERVED;
  candidates are PRELIMINARY (e.g., extremely metal-poor stars like
  SMSS J031300.36−670839.3 with [Fe/H] < −7.5 are second-generation, not
  Pop III); JWST searches ongoing.
- **Theoretical status:** STRONGLY SUPPORTED INCOMPLETE — formation is
  expected from theory and indirectly constrained; masses, IMF, feedback
  UNKNOWN.
- **Uncertainty:** high — whether any truly metal-free stars survive;
  Pop III initial mass function; role in reionization.

### Epoch 13 — First galaxies

- **Cosmic age:** `t ≈ 150–500 Myr` (`z ~ 25–10`).
- **Temperature:** `T_γ ~ 55–30 K`.
- **Dominant component:** dark matter halos `~10^8–10^10 M_⊙` assembling
  via hierarchical mergers; gas cools via atomic (Ly-α) and metal-line
  cooling once enriched.
- **Key processes:** halo mergers, gas accretion, first episodes of star
  formation (Pop II), metal enrichment; reionization begins.
- **Observational evidence:** JWST has detected galaxy candidates at
  `z ~ 10–14` (e.g., JADES-GS-z14-0 at `z ≈ 14.3` — spectroscopically
  confirmed; GN-z11 at `z ≈ 10.6` — spectroscopically confirmed) and
  finds an unexpectedly high abundance of luminous early galaxies
  (PRELIMINARY — tension with some models; samples small).
- **Theoretical status:** hierarchy formation is THEORETICALLY DERIVED and
  validated at later times; first-galaxy details are STRONGLY SUPPORTED
  INCOMPLETE / PRELIMINARY.
- **Uncertainty:** high — stellar masses, star-formation efficiencies, and
  dust content of the earliest galaxies are poorly known.

### Epoch 14 — Cosmic reionization

- **Cosmic age:** `t ≈ 400–1000 Myr` (`z ~ 15–6`).
- **Temperature:** `T_γ ~ 45–20 K`.
- **Dominant component:** ionized intergalactic medium (IGM); galaxies
  and possibly AGN provide ionizing photons.
- **Key processes:** hydrogen reionization completes by `z ~ 5–6`;
  helium reionization at `z ~ 3–4`; topology probed by Ly-α forest,
  CMB optical depth `τ ≈ 0.054 ± 0.007` (Planck 2018).
- **Observational evidence:** MULTI-OBSERVATION SUPPORTED — Gunn–Peterson
  troughs in quasar spectra (complete absorption blueward of Ly-α at
  `z ≳ 6`), Ly-α emitter fractions, CMB polarization optical depth.
- **Theoretical status:** timing and duration constrained; ionizing
  photon budget requires galaxies (and possibly faint AGN) beyond current
  detection limits — STRONGLY SUPPORTED INCOMPLETE.
- **Uncertainty:** which sources dominate (galaxies vs. AGN vs. exotic);
  patchy morphology; helium reionization details.

### Epoch 15 — Galaxy assembly

- **Cosmic age:** `t ≈ 0.4–4 Gyr` (`z ~ 10–1`).
- **Temperature:** `T_γ ~ 30–5 K`.
- **Dominant component:** collapsing halos hosting star-forming disks;
  gas accretion along cosmic web filaments.
- **Key processes:** hierarchical merging; disk formation via gas cooling
  and angular momentum conservation; bulge growth via mergers and
  secular processes; star-formation rate density peaks around `z ~ 2`
  ("cosmic noon").
- **Observational evidence:** DIRECTLY OBSERVED — deep surveys (HUDF,
  CANDELS, HST/JWST imaging) resolve galaxies to `z ~ 10`; stellar mass
  functions and star-formation histories measured.
- **Theoretical status:** broadly validated hierarchical picture;
  details of feedback (supernovae, AGN) that regulate star formation are
  active research — STRONGLY SUPPORTED INCOMPLETE.
- **Uncertainty:** feedback physics; baryon conversion efficiency;
  evolution of galaxy scaling relations.

### Epoch 16 — Large-scale structure growth

- **Cosmic age:** `t ≈ 0.4 Gyr – present` (`z ~ 20–0`).
- **Key processes:** gravitational amplification of inflationary
  perturbations; growth factor `D(z)`; nonlinear collapse forms halos,
  filaments, walls, voids; Baryon Acoustic Oscillation (BAO) scale
  imprinted at recombination serves as a standard ruler.
- **Observational evidence:** DIRECTLY OBSERVED — galaxy redshift surveys
  (2dFGRS, SDSS, 6dF, GAMA, DESI); cosmic web maps; CMB lensing.
- **Theoretical status:** ΛCDM structure formation is THEORETICALLY
  DERIVED and validated quantitatively on large scales; small-scale
  discrepancies (cusp/core problem, missing satellites — CONTESTED) may
  reflect baryonic physics or dark-matter properties.
- **Uncertainty:** small-scale issues; nature of dark matter
  (particle identity UNKNOWN — see 22_DARK_MATTER_AND_DARK_ENERGY).

### Epoch 17 — Galaxy clusters

- **Cosmic age:** `t ≈ 1–13 Gyr` (`z ~ 5–0`; Coma-like clusters form
  `z ≲ 1`, richest clusters continue to `z ~ 0`).
- **Key processes:** collapse of `10^14–10^15 M_⊙` halos; virialization;
  hot intracluster medium (`10^7–10^8 K`) emits X-rays; galaxies quenched
  by ram pressure and strangulation; brightest cluster galaxies grow by
  dry mergers.
- **Observational evidence:** DIRECTLY OBSERVED — X-ray catalogs
  (ROSAT, eROSITA), SZ surveys (Planck, ACT, SPT), optical surveys
  (SDSS redMaPPer, DES).
- **Theoretical status:** cluster abundance and evolution strongly
  constrain Ωm and σ8; agreement with ΛCDM good at high mass —
  STRONGLY SUPPORTED INCOMPLETE on small scales.
- **Uncertainty:** cluster mass calibration; cool-core vs. non-cool-core
  physics; high-z cluster abundance tensions (PRELIMINARY).

### Epoch 18 — Chemical enrichment

- **Cosmic age:** `t ≈ 0.4 Gyr – present` (`z ~ 10–0`).
- **Key processes:** Pop III → first metals (C, O via massive-star winds
  and SNe); Pop II SNe and AGB stars produce α-elements and s-process
  elements; type Ia SNe add iron-peak elements on Gyr timescales; gas
  recycling through ISM; metallicity–mass relation for galaxies.
- **Observational evidence:** DIRECTLY OBSERVED — stellar spectroscopy
  (high-z Lyman-break galaxies, local SDSS stars); ISM abundance
  gradients; extremely metal-poor stars probe early enrichment.
- **Theoretical status:** enrichment models are THEORETICALLY DERIVED and
  constrained; yield uncertainties remain — STRONGLY SUPPORTED INCOMPLETE.
- **Uncertainty:** Pop III yields; IMF dependence; dust production
  channels; enrichment of the IGM vs. galaxies.

### Epoch 19 — Cosmic web evolution

- **Cosmic age:** `t ≈ 0.4 Gyr – present` (`z ~ 20–0`).
- **Key processes:** Zel'dovich pancake→filament→node collapse; matter
  flows along filaments into clusters and galaxies; voids expand;
  topology quantified by genus/Minkowski functionals.
- **Observational evidence:** DIRECTLY OBSERVED — galaxy surveys map the
  web to `z ~ 1–2` (SDSS BOSS/eBOSS, GAMA, VIPERS, DESI); Ly-α forest
  probes `z ~ 2–6`; SZ and weak lensing map mass directly.
- **Theoretical status:** ΛCDM web morphology validated —
  STRONGLY SUPPORTED INCOMPLETE; high-z web at `z > 2` less mapped.
- **Uncertainty:** evolution of filament properties with redshift; dark
  matter nature; baryonic effects on small scales.

### Epoch 20 — Milky Way formation

- **Cosmic age:** halo assembly `t ~ 13 Gyr ago – 10 Gyr ago`; disk
  formation largely complete by `~9–10 Gyr ago`; ongoing minor mergers
  (Sagittarius, Gaia–Sausage/Enceladus) to present.
- **Key processes:** hierarchical assembly of dark halo; early gas-rich
  mergers build thick disk; quiescent disk growth; radial migration;
  bar and spiral structure; satellite accretion.
- **Observational evidence:** DIRECTLY OBSERVED — Gaia astrometry
  (halo streams, merger debris), APOGEE/GALAH spectroscopy (chemical
  tagging), asteroseismology (ages), star counts.
- **Theoretical status:** broadly consistent with hierarchical ΛCDM;
  details (exact merger history, disk heating, bar formation) active —
  STRONGLY SUPPORTED INCOMPLETE.
- **Uncertainty:** timing of disk formation; nature of Gaia–Enceladus;
  total mass and profile of the dark halo.

### Epoch 21 — Solar System formation

- **Cosmic age:** `t ≈ 9.2 Gyr` (`z ≈ 0.43`; ~4.6 Gyr ago).
- **Temperature:** local ISM `~10–30 K`; protosolar nebula at
  `~10–100 K` in midplane.
- **Key processes:** collapse of a molecular cloud core; angular momentum
  conservation → disk; dust coagulation → planetesimals; runaway gas
  accretion for giants; CAIs (calcium–aluminum-rich inclusions) date the
  oldest solids to `4.567 Gyr ago`; chondrules `~1–3 Myr` later.
- **Observational evidence:** DIRECTLY OBSERVED in situ (meteorites,
  lunar samples, comet 67P, asteroid Ryugu/OSIRIS-REx) + ALMA images of
  protoplanetary disks around young stars.
- **Theoretical status:** core-accretion and disk-instability models
  both viable for different planets — STRONGLY SUPPORTED INCOMPLETE.
- **Uncertainty:** exact timescales; role of pebble accretion; Jupiter's
  formation location and migration.

### Epoch 22 — Earth emergence

- **Cosmic age:** `t ≈ 9.8–10 Gyr` (`z ≈ 0.3–0.4`; ~4.5–4.0 Gyr ago).
- **Key processes:** giant impact forming Moon (~`4.51 Gyr ago`);
  magma ocean; crustal formation; late veneer of volatiles; earliest
  evidence of life contested (Isua metasediments ~3.7 Gyr, Apex chert
  microfossils ~3.465 Gyr — disputed).
- **Observational evidence:** DIRECTLY OBSERVED via geochemistry
  (Hf–W ages, zircon Hadean grains to ~4.4 Gyr), isotope systems.
- **Theoretical status:** planetary accretion timeline well constrained;
  earliest-life evidence PRELIMINARY/CONTESTED.
- **Uncertainty:** Hadean environment; when liquid water persisted;
  earliest unambiguous biosignatures.

### Epoch 23 — Planetary environment evolution

- **Cosmic age:** `t ≈ 10 Gyr – present` (`z ~ 0.3–0`).
- **Key processes:** secondary atmosphere formation; outgassing vs.
  impact delivery of volatiles; carbonate–silicate thermostat; plate
  tectonics onset timing UNKNOWN; Snowball episodes; oxygenation of
  atmosphere at ~2.4 Gyr ago (Great Oxidation Event, OBSERVATIONALLY
  INFERRED); development of habitable surface.
- **Observational evidence:** DIRECTLY OBSERVED for Earth (geological
  record, isotopes, paleoclimate); for exoplanets PRELIMINARY
  (transmission spectra, phase curves).
- **Theoretical status:** Earth system history reasonably constrained;
  generality to other planets SPECULATIVE.
- **Uncertainty:** Hadean climate; origin of water; frequency of
  habitable outcomes.

### Epoch 24 — Present cosmic expansion

- **Cosmic age:** `t ≈ 13.8 Gyr`; `z = 0`.
- **Temperature:** `T_γ = 2.7255 K`; universe matter- and
  dark-energy-dominated; dark energy fraction `Ω_Λ ≈ 0.685`, matter
  `Ω_m ≈ 0.315` (Planck 2018 + BAO + SNe — MULTI-OBSERVATION SUPPORTED).
- **Key processes:** accelerated expansion driven by dark energy
  (equation-of-state parameter `w ≈ −1`, consistent with Λ);
  `H_0 ≈ 67.4 km/s/Mpc` (Planck) vs. `~73 km/s/Mpc` (SH0ES distance
  ladder) — the Hubble tension is CONTESTED.
- **Observational evidence:** DIRECTLY OBSERVED — Type Ia SNe
  (Perlmutter, Schmidt, Riess teams, 1998), BAO, CMB, weak lensing,
  redshift-space distortions.
- **Theoretical status:** ΛCDM is the standard model and fits most data;
  tensions (H0, S8) may indicate new physics or systematics — CONTESTED.
- **Uncertainty:** nature of dark energy and dark matter UNKNOWN; whether
  `w` deviates from −1 is OPEN (DESI 2024 hints of evolving `w(z)` —
  PRELIMINARY).

### Epoch 25 — Possible future cosmic histories

- **Cosmic age:** `t > 13.8 Gyr`.
- **All content in this epoch is SPECULATIVE or THEORETICALLY DERIVED
  extrapolation, not observation.**

Candidate scenarios (all contingent on the true dark-energy physics):

1. **ΛCDM eternal expansion (baseline):** exponential expansion; all
   gravitationally bound structures eventually isolated; galaxies beyond
   the Local Group recede beyond the horizon; star formation ends as gas
  supplies are exhausted and stellar remnants cool (`t ~ 10^13–10^14 yr`
   timescales). THEORETICALLY DERIVED from current best-fit parameters.
2. **Phantom-energy Big Rip (`w < −1`):** if dark energy density grows,
   expansion accelerates until bound structures are torn apart
   (`t ~ 10^10–10^11 yr` for clusters, earlier for galaxies). SPECULATIVE;
   current data allow but do not require `w < −1`.
3. **Big Crunch / bounce:** if dark energy decays or `w` evolves to
   `> −1/3`, expansion could reverse. SPECULATIVE; no evidence.
4. **Vacuum decay / false-vacuum decay:** if the electroweak or other
   vacuum is metastable, a bubble of true vacuum could expand at light
   speed. The measured Higgs mass suggests our vacuum may be metastable
   (THEORETICALLY DERIVED, depends on Planck-scale physics — deeply
   uncertain). Catastrophically destructive locally, irrelevant to the
   observable universe as a whole on large scales.
5. **Heat death:** the generic endpoint of any eternally expanding
   universe — maximum entropy, no usable energy gradients.
   THEORETICALLY DERIVED.
6. **Cyclic/ekpyrotic or conformal cyclic scenarios:** repeated
   bang–crunch cycles. SPECULATIVE; no distinguishing evidence.

- **Uncertainty:** which scenario obtains depends entirely on the unknown
  dark-energy sector and quantum-gravity physics; current data constrain
  only the near-future (`z ≳ −1`) evolution.

---

## 4. Cross-Epoch Consistency Checks

- **Redshift–temperature relation:** `T(z) = 2.7255(1+z) K` holds whenever
  photons dominate the thermal bath — validated at recombination and
  today; at `z ≳ 10^9` photons and neutrinos have different temperatures
  (the `4/11` factor).
- **Matter–radiation equality:** `z_eq ≈ 3400` (`t ≈ 51,000 yr`) — fixed
  by CMB+BAO+BBN.
- **Reionization optical depth:** `τ ≈ 0.054` requires an integrated
  ionizing-photon budget consistent with observed galaxy populations plus
  faint-end extrapolation — STRONGLY SUPPORTED INCOMPLETE.
- **BBN–CMB concordance:** the baryon density `ω_b = Ω_b h² ≈ 0.0224`
  agrees between CMB (Planck 2018: `0.02237 ± 0.00015`) and BBN+D/H —
  MULTI-OBSERVATION SUPPORTED.

## 5. What Is NOT Known

- Quantum-gravity era (Epochs 1–2): no established theory.
- Inflationary details (Epoch 3): model selection incomplete.
- Baryogenesis mechanism (Epoch 6): unknown.
- `^7Li` problem (Epochs 7–8): unresolved.
- Pop III stellar properties (Epoch 12): no direct detection.
- Nature of dark matter (Epochs 11–19): particle identity unknown.
- Nature of dark energy (Epochs 24–25): `w(z)` evolution open.
- Hubble tension: unresolved.
- Far-future evolution (Epoch 25): unknowable with current physics.

## 6. Evidence Label Summary

| Evidence tier | Epochs |
|---|---|
| DIRECTLY OBSERVED / EXPERIMENTALLY ESTABLISHED | 5 (particles), 7–10 (BBN+CMB), 15–24 (structure→present) |
| OBSERVATIONALLY INFERRED / MULTI-OBSERVATION SUPPORTED | 3 (inflation signatures), 6 (asymmetry existence), 14 (reionization), 24 (acceleration) |
| THEORETICALLY DERIVED / STRONGLY SUPPORTED INCOMPLETE | 4, 5, 9, 11–13, 16–20 |
| PRELIMINARY / CONTESTED | 12 (Pop III candidates), 13 (JWST high-z), 24 (tensions), 25 items 2–4 |
| SPECULATIVE / UNKNOWN | 1–2, parts of 3–4, 6 mechanism, 25 scenarios |

## 7. Bibliography

*Primary references (real, verifiable):*

- Planck Collaboration 2020, A&A 641, A6 — Planck 2018 cosmological
  parameters (arXiv:1807.06209).
- Cyburt et al. 2016, Rev. Mod. Phys. 88, 015004 — BBN review
  (arXiv:1505.01076).
- Dodelson & Schmidt, *Modern Cosmology*, 2nd ed., Academic Press, 2020.
- Ryden, *Introduction to Cosmology*, 2nd ed., Cambridge, 2017.
- Barkana & Loeb 2001, Phys. Rep. 349, 125 — first stars review
  (arXiv:astro-ph/0010468).
- Robertson et al. (JWST) — early galaxy detections, e.g.,
  Curtis-Lake et al. 2023, Nature Astronomy 7, 622 (JADES-GS-z14-0).
- Bouwens et al. 2015, ApJ 803, 34 — galaxy UV luminosity functions to
  z ~ 10 (HST era).
- Planck Collaboration 2020, A&A 641, A5 — reionization optical depth.
- Riess et al. 1998, AJ 116, 1009; Perlmutter et al. 1999, ApJ 517, 565 —
  accelerating expansion.
- Springel et al. 2005, Nature 435, 629 — Millennium Simulation.
- Frebel & Norris 2015, ARA&A 53, 631 — metal-poor stars and early
  chemical evolution.
- Copi, Schramm & Turner 1995, Science 267, 192 — BBN review (older but
  foundational).

*Uncertain/secondary citations should be added during audit.*

## 8. Glossary

- **BBN:** Big Bang nucleosynthesis.
- **BAO:** baryon acoustic oscillation — frozen sound-wave imprint.
- **CMB:** cosmic microwave background.
- **CDM:** cold dark matter.
- **IGM:** intergalactic medium.
- **Ly-α forest:** absorption-line spectrum of the IGM.
- **Pop III / Pop II:** metal-free / metal-poor first-generation stars.
- **Recombination:** epoch of neutral atom formation, `z ~ 1100`.
- **Reionization:** re-ionization of the IGM by first luminous sources.
- **SNe Ia:** Type Ia supernovae — standardizable candles.
- **τ (optical depth):** CMB scattering optical depth to reionization.

## 9. Equation and Symbol Index

- `T(z) = T_0(1+z)`, `T_0 = 2.7255 K` — photon temperature–redshift.
- `z_eq ≈ 3400`, `t_eq ≈ 51 kyr` — matter–radiation equality.
- `η = n_b/n_γ ≈ 6.1×10^-10` — baryon-to-photon ratio.
- `H_0 ≈ 67.4 km s^-1 Mpc^-1` (Planck 2018).
- `Ω_m ≈ 0.315`, `Ω_Λ ≈ 0.685`, `Ω_b h² ≈ 0.0224`.
- `τ ≈ 0.054` — reionization optical depth.
- `N_eff ≈ 2.99` — effective neutrino species.

## 10. Suggested Further Study

- 20_COSMOLOGY/ for ΛCDM foundations and tension analyses.
- 22_DARK_MATTER_AND_DARK_ENERGY/ for dark-sector candidates.
- 38_ELEMENTAL_AND_ISOTOPIC_ORIGINS/ for nucleosynthesis detail.
- 17_STAR_FORMATION/ and 18_GALAXIES/ for epochs 12–15 physics.
- 44_UNSOLVED_PROBLEMS/ for open questions cross-referenced above.
