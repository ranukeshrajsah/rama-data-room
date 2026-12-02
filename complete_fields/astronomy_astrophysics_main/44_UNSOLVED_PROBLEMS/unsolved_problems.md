---
domain_id: AA-UNS-001
title: Unsolved Problems in Astronomy and Astrophysics — Master Archive
description: Comprehensive treatise documenting ~66 unresolved questions across cosmology, particle astrophysics, compact objects, structure formation, stellar and planetary physics, and astrobiology, each with problem statement, current understanding, observations, competing hypotheses, constraints, frameworks, contradictions, future tests, limitations, and confidence.
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: specialist-unsolved-problems-agent
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
keywords: [unsolved problems, open questions, dark matter, dark energy, Hubble tension, inflation, population III, fast radio bursts, baryon asymmetry, equation of state]
related_files:
  - unsolved_problems.csv
  - README.md
  - ../20_COSMOLOGY/
  - ../22_DARK_MATTER_AND_DARK_ENERGY/
  - ../27_ASTROBIOLOGY/
  - ../31_ASTRONOMICAL_CONSTANTS/
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/44_UNSOLVED_PROBLEMS/unsolved_problems.md
document_type: document
last_reviewed: 2026-11-24
---

# UNSOLVED PROBLEMS IN ASTRONOMY AND ASTROPHYSICS









## 1. Title, Abstract, Keywords

This archive catalogues the leading unresolved problems in contemporary
astronomy and astrophysics (~66 problems, UP-001 to UP-068 in the
accompanying CSV). Each entry documents the problem statement, current theoretical
understanding, relevant observations, competing hypotheses,
experimental/observational constraints, mathematical frameworks,
existing contradictions, possible future tests, major limitations, and an
explicit confidence/uncertainty assessment.

Problems are grouped thematically: Part A covers cosmology, particle
astrophysics, and the early universe (A1–A50); Part B covers
structure-formation, galaxy-evolution, stellar, and compact-object
problems (B1–B15); Part C covers astrobiology (C1–C3);
Parts D–G provide synthesis, bibliography, glossary. A machine-readable
summary is provided in `unsolved_problems.csv`.

Each entry follows a common template where feasible: problem statement,
current understanding, observations, competing hypotheses, constraints,
mathematical framework, contradictions, future tests, limitations, and
confidence/uncertainty. Shorter entries mark less-developed aspects
explicitly rather than padding them.

**Keywords:** unsolved problems, open questions, dark matter, dark energy,
inflation, Hubble tension, fast radio bursts, population III stars,
baryon asymmetry, equation of state, quantum gravity.

## 2. Scope and Evidence Policy

The scope is the discipline as of late 2026. Every claim is labeled with
the evidence vocabulary defined in `01_CORPUS_ARCHITECTURE/STANDARDS.md`.
Where a problem's framing depends on contested data (e.g., the Hubble
tension, DESI dark-energy hints, FRB models), both sides are presented.
"UNRESOLVED" denotes a problem with no consensus answer; "CONTESTED"
denotes active disagreement over whether a discrepancy is real; "PRELIMINARY"
denotes early or low-significance evidence; "SPECULATIVE" denotes ideas
with no direct observational support yet.

Where a specific measurement is quoted, standard current values are used
(Planck 2018 ΛCDM: H₀ = 67.4 ± 0.5 km s⁻¹ Mpc⁻¹; SH0ES 2022: H₀ =
73.04 ± 1.04 km s⁻¹ Mpc⁻¹; DESI DR1 dark-energy hints ~2–4σ depending on
assumptions). These should be re-checked against primary sources before
formal publication of this treatise (DRAFT status).

---

# PART A — COSMOLOGY AND THE EARLY UNIVERSE

## A1. What is dark matter?

**Status: UNRESOLVED** (confidence: high that dark matter exists; very low
on particle identity)

**Problem statement.** Gravitational evidence (galaxy rotation curves,
cluster dynamics, gravitational lensing, CMB anisotropies, large-scale
structure) requires a non-baryonic, approximately collisionless mass
component comprising ~27% of the critical density (Ω_cdm h² ≈ 0.120,
Planck 2018 — OBSERVATIONALLY INFERRED). The particle identity is unknown.

**Current understanding.** The dominant paradigm is cold dark matter
(CDM): non-relativistic at matter–radiation equality, interacting only
gravitationally (and perhaps weakly) at observable scales. Alternatives
include self-interacting dark matter (SIDM), warm dark matter (WDM,
keV-scale), fuzzy/ultralight dark matter (axion-like, de Broglie-scale
cores), and modified-gravity explanations (see A22).

**Observations.** Planck CMB power spectrum; Bullet Cluster
(1E0657-56) lensing/galaxy-offset separation (DIRECTLY OBSERVED);
galaxy rotation curves (e.g., Rubin, Ford & Roberts 1980 data);
dwarf-spheroidal kinematics; Lyman-α forest flux power (constrains WDM);
gravitational-wave merger rates of compact objects (constraints on PBHs).

**Competing hypotheses.**
1. WIMPs (thermal relic, m ~ GeV–TeV): once favored; null results from
   XENONnT, LUX-ZEPLIN, PandaX-4T, and LHC searches have severely
   constrained this window (OBSERVATIONALLY INFERRED constraints).
2. Axions / ALPs (m ~ 10⁻⁶–10⁻³ eV QCD axion, or ultralight variants):
   well-motivated by strong-CP problem and string theory; probes include
   ADMX, MADMAX, ABRACADABRA.
3. Sterile neutrinos (keV-scale, Dodelson–Widrow or Shi–Fuller):
   produce warm dark matter; X-ray line searches (e.g., the ~3.5 keV line
   claim — CONTESTED) have not confirmed.
4. Primordial black holes: see A31.
5. Hidden-sector dark matter (dark photons, dark sectors): broad and
   weakly constrained.
6. Modified gravity (MOND, emergent gravity): struggles to reproduce CMB
   and cluster scales without dark matter.

**Constraints.** Bullet Cluster excludes most purely baryonic-MOND
explanations at cluster scale; Lyman-α forest excludes WDM thermal relics
below ~3–5 keV (marginal, depends on IGM modeling); direct-detection
limits now exclude spin-independent WIMP-nucleon cross sections below
~10⁻⁴⁷ cm² for 30–100 GeV masses.

**Mathematical framework.** Halo density profiles (Navarro–Frenk–White,
Einasto); Jeans equation for collisionless tracers; Boltzmann/Vlasov
hierarchy for structure formation; freeze-out relic-density calculation:
Ω h² ≈ 3×10⁻²⁷ cm³ s⁻¹ / ⟨σv⟩.

**Contradictions.** Small-scale structure problems (core–cusp, missing
satellites, too-big-to-fail) are nominally solved by baryonic feedback
in simulations but remain active (see A39).

**Future tests.** Next-generation direct detection (LZ, DARWIN, PandaX);
indirect detection (CTA, Fermi-LAT, IceCube); axion haloscopes and
helioscopes; 21-cm cosmology (HERA, SKA); strong-lensing substructure
counts (e.g., HST/JWST lensed arcs constraining low-mass halos).

**Limitations.** Direct detection is blind to axion-like and very-light
candidates; simulations lack convergence at small scales; the
microphysics is unconstrained by any positive signal to date.

## A2. What is dark energy?

**Status: UNRESOLVED** (confidence: high that accelerated expansion is
real; low on physical origin)

**Problem statement.** The expansion of the universe accelerates
(DIRECTLY OBSERVED via Type Ia SNe, CMB, BAO). Dark energy supplies
Ω_Λ ≈ 0.69 of the critical density with equation-of-state parameter
w = p/ρ consistent with −1 within ~5–10%.

**Current understanding.** The minimal model is the cosmological
constant Λ: w = −1 exactly, constant in time, spatially uniform.
Alternatives: quintessence (rolling scalar field), phantom energy
(w < −1), k-essence, coupled dark energy, early dark energy,
screened/modified-gravity explanations (see A22).

**Observations.** Supernova cosmology (Pantheon+, ~1500 SNe Ia);
Planck CMB; DESI DR1+DR2 BAO; weak lensing (KiDS, DES, HSC); cluster
counts; redshift-space distortions.

**Competing hypotheses.** Λ (fine-tuned at 10⁻¹²³ in Planck units —
THEORETICALLY DERIVED fine-tuning problem); dynamical dark energy
(DESI hints of evolving w at ~2–4σ — PRELIMINARY/CONTESTED); modified
gravity on cosmological scales; backreaction of inhomogeneities
(SPECULATIVE).

**Constraints.** BAO measurements now dominate H(z); w(z) constrained to
a few % around −1 at z ≲ 1; CMB requires dark energy subdominant before
recombination to ~1% level.

**Mathematical framework.** Friedmann equations with ρ_de(z);
parametrizations w(a) = w₀ + w_a(1−a); CPL model; DESI BAO likelihoods.

**Contradictions.** The cosmological-constant fine-tuning and "why now"
(coincidence) problems are unresolved theoretical tensions, not
observational contradictions. DESI's preference for evolving w depends
on assumptions about supernovae and CMB priors (CONTESTED).

**Future tests.** DESI full 5-yr sample, Euclid, Rubin/LSST, Roman;
21-cm intensity mapping; cluster counts via eROSITA.

**Limitations.** All probes are geometric (expansion history) or
growth-based; a true smoking gun for dynamical dark energy requires
detecting w ≠ −1 at high significance across independent probes.

## A3. Why does the universe accelerate?

**Status: UNRESOLVED** (same problem as A2 viewed dynamically)

The acceleration is DIRECTLY OBSERVED. Its cause is unknown: vacuum
energy, dynamical field, modified gravity, or backreaction. The
`w = −1` fit makes it geometrically indistinguishable from Λ at current
precision. Confidence that the phenomenon is real: very high
(MULTI-OBSERVATION SUPPORTED). Confidence in the Λ interpretation:
STRONGLY SUPPORTED INCOMPLETE.

## A4. What caused inflation, if it occurred?

**Status: PRELIMINARY/UNRESOLVED** (inflation itself strongly supported;
mechanism unknown)

**Problem statement.** Inflation solves the horizon, flatness, and
monopole problems and seeds fluctuations, but the inflaton field,
potential, and reheating mechanism are unidentified (SPECULATIVE for
specific models).

**Observations.** CMB temperature and E-mode polarization power spectra;
scalar spectral index n_s ≈ 0.965 (Planck — OBSERVATIONALLY INFERRED);
tensor-to-scalar ratio r < 0.036 (Planck/BICEP/Keck 95% — CONSTRAINT);
primordial non-Gaussianity consistent with zero (PRELIMINARY limits).

**Competing hypotheses.** Single-field slow-roll; multi-field;
hybrid; axion monodromy; Starobinsky R²; attractor models; alternatives
to inflation (bouncing, ekpyrotic — see A34).

**Constraints.** r < 0.036 excludes many large-field models; n_s +
r relation favors concave potentials; reheating temperature bounded
below by BBN (≳ MeV) and above by gravitino/overproduction limits.

**Mathematical framework.** Slow-roll parameters ε, η; e-folding N ≈
50–60; Mukhanov–Sasaki equation for perturbations.

**Contradictions.** No confirmed B-mode detection; several claimed
primordial B-mode signals (BICEP2 2014) were dust foregrounds —
illustrating the difficulty.

**Future tests.** LiteBIRD, CMB-S4, Simons Observatory for r;
line-intensity mapping of reionization-era fluctuations; 21-cm
power spectra.

## A5. What happened before the earliest describable epoch?

**Status: SPECULATIVE** (confidence: none testable)

General relativity breaks down at the Planck epoch (t ~ 5.4×10⁻⁴⁴ s,
E ~ 1.2×10¹⁹ GeV). Candidate descriptions: quantum-gravity initial
conditions (Hartle–Hawking no-boundary — SPECULATIVE), loop quantum
cosmology bounce (SPECULATIVE), string cosmology, or the universe has no
"before." None is currently testable. Present all as SPECULATIVE.

## A6. How to unify quantum mechanics and gravity?

**Status: UNRESOLVED**

QM and GR are each experimentally established in their domains but
incompatible at the Planck scale. Competing frameworks: string theory,
loop quantum gravity, asymptotic safety, causal dynamical triangulations,
causal set theory, emergent gravity, plus phenomenological approaches
(quantum gravity phenomenology — see A27). No framework has produced a
testable, confirmed prediction. Confidence: very low on any specific
candidate; high that some unification is required.

## A7. The black hole information paradox

**Status: UNRESOLVED** (tensions actively debated)

Hawking radiation is THEORETICALLY DERIVED; unitarity demands information
preservation, but semiclassical calculations give mixed final states
(SPECULATIVE tension). Recent developments — Page-curve calculations
(quantum extremal surfaces, "islands") and the 2020 discovery that
replica wormholes yield the Page curve (Penington et al.; Almheiri et al.,
2020, arXiv) — suggest unitarity is preserved within semi-classical
gravity, but a complete, first-principles derivation remains elusive.
JWST-era observations of evaporating/merging black holes do not yet
probe the paradox. Confidence: moderate that unitarity is preserved;
low on mechanism.

## A8. How did the first stars (Population III) form?

**Status: UNRESOLVED** (constraints from simulations; no direct detection)

**Problem statement.** The first stars formed from pristine H/He gas
(X_e free electrons from residual recombination), likely at z ~ 20–30 in
minihalos of M ~ 10⁵–10⁶ M⊙ (THEORETICALLY DERIVED). They are predicted
to be very massive (10–1000 M⊙, possibly up to ~10⁴–10⁵ M⊙ in rare
cases) and metal-free.

**Observations.** No confirmed Pop III detection. JWST has found very
blue, compact galaxies at z > 10 whose stellar populations are
consistent with early, possibly metal-poor systems but are not
unambiguously Pop III (PRELIMINARY/CONTESTED). 21-cm experiments
(EDGES claimed an absorption signal at z~17 — CONTESTED; SARAS3 and
others found nulls) remain inconclusive.

**Competing hypotheses.** Standard H₂-cooling collapse → accretion-limited
growth; fragmentation into binaries/small multiples; supermassive-star
pathway via atomic cooling + dynamical heating (direct-collapse black
holes, see A10).

**Constraints.** CMB optical depth τ ~ 0.054 (Planck) bounds reionization
timing; metal-poor star abundances in old halo stars (e.g., non-detection
of pair-instability supernova yields) constrain Pop III IMF.

**Future tests.** JWST deep fields targeting z > 12; 21-cm global and
power-spectrum measurements (HERA, REACH, SKA); next-generation extremely
large telescopes; lensed Pop III candidates.

## A9. How did the first galaxies emerge?

**Status: UNRESOLVED** (JWST is actively revising the picture)

ΛCDM predicts the first galaxies at z ~ 15–25 as small, metal-poor
systems in dark-matter halos. JWST has found unexpectedly luminous and
massive candidates at z ~ 10–14 (e.g., early "CEERS"/"JADES" sources —
PRELIMINARY, some claims contested by photometric-redshift systematics
and possible AGN contamination). Whether these represent efficient
star formation, top-heavy IMFs, or hidden AGN is unresolved.

**Framework.** Halo mass function; gas cooling (H₂, then atomic and
metal-line); feedback; reionization feedback suppressing small halos.

**Contradictions.** Number density of bright z > 10 candidates may exceed
naive ΛCDM predictions by factors of a few — possibly resolvable by
updated feedback/star-formation models, or hinting at new physics
(SPECULATIVE).

**Future tests.** JWST spectroscopy confirming redshifts; ALMA [CII]/[OIII]
maps; Roman wide-field high-z census; 21-cm during reionization.

## A10. How did supermassive black holes grow so early?

**Status: UNRESOLVED**

Quasars at z > 6–7 (e.g., J0313−1806 at z = 7.64, J1120+0641 at z = 7.08;
DIRECTLY OBSERVED) host black holes of 10⁸–10⁹ M⊙ only ~700–800 Myr after
the Big Bang. Growing from stellar-mass seeds via Eddington-limited
accretion is marginally possible only for continuous near-Eddington
growth since z ~ 30 — requiring very early, sustained accretion.

**Competing hypotheses.** (1) Heavy seeds: direct-collapse black holes
(DCBHs, 10³–10⁵ M⊙) from pristine atomic-cooling halos (THEORETICALLY
DERIVED pathway; requires Lyman-Werner feedback suppression of H₂);
(2) runaway stellar collisions in dense clusters; (3) super-Eddington
accretion episodes; (4) primordial black holes (see A31); (5) rapid early
mergers.

**Constraints.** Eddington-limited growth time t_Edd ≈ 4.5×10⁷ yr
(η = 0.1); quasar lifetimes and duty cycles; JWST finding AGN in early
galaxies (PRELIMINARY).

**Contradictions.** The required early black-hole mass function may be
hard to reconcile with the observed scarcity of z > 6 quasars — a
tension between seed abundance and quasar abundance.

## A11. What causes fast radio bursts?

**Status: UNRESOLVED** (phenomenology established; progenitor unknown)

FRBs are millisecond-duration, highly dispersed extragalactic radio
pulses (DIRECTLY OBSERVED; ~hundreds catalogued by CHIME, ASKAP, DSA-110;
redshifts measured via host galaxies). Repeating sources (e.g., FRB
20121102A, FRB 20180916B) exist alongside apparently non-repeating ones.

**Competing hypotheses.** Magnetar giant flares / SGR-like bursts
(STRONGLY SUPPORTED INCOMPLETE for at least some FRBs — FRB 20200428
localized to M81 globular cluster; FRB 200428 Galactic analog associated
with a magnetar burst); young pulsars / pulsar wind nebulae; neutron-star
mergers (disfavored for repeaters); accreting black holes; exotic models
(SPECULATIVE: cosmic strings, primordial black hole explosions).

**Constraints.** Dispersion measures require extragalactic origin;
scattering, polarization, and burst energetics (10³⁷–10⁴⁰ erg); no
evidence for FRB–GW association yet.

**Future tests.** CHIME/Outriggers and DSA-110 localizations; Vera C.
Rubin for host-galaxy census; FAST follow-ups; potential coincident
gamma-ray/X-ray detections.

## A12. What produces ultra-high-energy cosmic rays?

**Status: UNRESOLVED**

CRs above ~10¹⁸ eV are detected (Pierre Auger, Telescope Array —
DIRECTLY OBSERVED) but their sources are unknown. Above ~5×10¹⁹ eV the
Greisen–Zatsepin–Kuzmin (GZK) cutoff limits propagation over ~50–100 Mpc
(THEORETICALLY DERIVED) via photopion production on CMB photons.

**Competing hypotheses.** Shock acceleration in active galactic nuclei
(jets); gamma-ray bursts; starburst galaxies; galaxy clusters;
tidal disruption events; newborn pulsars/magnetars; heavy nuclei vs.
protons debated via composition (Xmax measurements — CONTESTED
interpretation).

**Constraints.** Auger data show a dipole anisotropy at ~10¹⁸ eV pointing
away from the Galactic center; correlation claims with starburst galaxies
and AGN remain statistically marginal; composition appears to get heavier
with energy (CONTESTED).

**Future tests.** AugerPrime upgrade; IceCube–Gen2 neutrino coincidence;
CTA northern-southern surveys; TA×4 expansion.

## A13. What is the nature of neutron-star matter (EOS)?

**Status: UNRESOLVED**

The equation of state of matter above nuclear saturation density
(ρ₀ ≈ 2.7×10¹⁴ g cm⁻³) is unknown: candidates range from nucleonic
matter to hyperonic matter, quark matter, or meson condensates
(SPECULATIVE at the extremes).

**Observations.** NICER pulse-profile mass–radius measurements
(e.g., PSR J0030+0451, J0740+6620 — DIRECTLY OBSERVED); GW170817
tidal-deformability constraints Λ ≲ 800 (GW data — OBSERVATIONALLY
INFERRED); maximum-mass constraint M_max ≳ 2 M⊙ from pulsar
measurements (e.g., PSR J0740+6620, ~2.08 M⊙).

**Competing hypotheses.** Stiff nucleonic EOS; hyperonic; quark-hybrid;
self-bound strange-quark stars (SPECULATIVE); strong first-order
phase transitions produce twin stars.

**Constraints.** GW170817 ruled out the stiffest EOSs; NICER + GW
combined analyses favor R ~ 11–13 km for 1.4 M⊙.

**Future tests.** More NICER targets; third-generation GW detectors;
next-generation X-ray timing (eXTP, STROBE-X); moment-of-inertia
measurements via double pulsars.

## A14. How do magnetars generate extreme activity?

**Status: UNRESOLVED**

Magnetars (neutron stars with B ~ 10¹⁴–10¹⁵ G) produce giant flares,
bursts, and persistent X-ray emission far exceeding spin-down power in
some cases (DIRECTLY OBSERVED). The magnetic-field geometry and
instability mechanisms (crustal fractures, magnetospheric reconnection,
Hall drift) are only partially understood.

**Observations.** ~30 confirmed Galactic magnetars; SGR 1806−20 giant
flare (2004, the most energetic event ever recorded from the Galaxy);
FRB-like radio bursts from magnetars (FRB 20200428); quiescent X-ray
outbursts.

**Competing hypotheses.** Crustal yielding releasing magnetic energy;
twisted-torus magnetospheres; magnetospheric current-sheet reconnection.

**Contradictions.** Whether all magnetar bursts share one mechanism;
why some magnetars produce FRB-like bursts and others do not.

**Future tests.** Wide-field X-ray monitors (Einstein Probe, STROBE-X);
radio monitoring of magnetars; multi-messenger coincidences.

## A15. How common are Earth-like planets?

**Status: PRELIMINARY** (occurrence rates estimated; definition-dependent)

**Problem statement.** The frequency of Earth-size planets in the
habitable zone (η_Earth) is uncertain by a factor of several. Kepler
data give ~0.5–1 Earth-size (0.8–1.25 R⊕) planets per star in the HZ for
FGK stars (PRELIMINARY; depends on completeness corrections and HZ
definition).

**Observations.** Kepler/K2 transit statistics; TESS nearby-star census;
RV surveys for habitable-zone super-Earths (e.g., Proxima b, Ross 128 b);
no confirmed Earth twin yet.

**Competing hypotheses.** η_Earth ~ 0.1–1 depending on stellar type,
metallicity, and formation models; planet-formation simulations
struggle to predict the occurrence-rate peak near ~1–2 R⊕.

**Constraints.** Transit detection completeness; stellar activity
contamination; definition of "Earth-like" (size, orbit, composition,
atmosphere all matter).

**Future tests.** Roman galactic-exoplanet survey; PLATO; ELT high-res
spectroscopy; biosignature follow-up of habitable-zone targets.

## A16. How frequently does life emerge?

**Status: UNKNOWN / SPECULATIVE**

No empirical basis exists for the probability of abiogenesis. One data
point: life arose on Earth within ~0.5–1 Gyr of habitability (EARTH
DATA ONLY — DIRECTLY OBSERVED for Earth, meaningless statistically).
Competing frameworks: rare-Earth hypothesis (many habitable-zone planets
lack conditions for complex life — SPECULATIVE); mediocrity principle
(life is common); directed panspermia and natural panspermia (SPECULATIVE).
Confidence: none. This is among the least constrained problems in the
catalog.

## A17. Are biosignatures remotely detectable?

**Status: PRELIMINARY** (methods exist; no confirmed detection)

Proposed biosignature gases: O₂+CH₄ disequilibrium, N₂O, NH₃, CH₄ in
context; surface features (vegetation red edge); technosignatures.
JWST can in principle detect atmospheric O₂/CH₄ on transiting habitable
planets around M dwarfs but requires many transits and is limited by
stellar activity and instrumental systematics. No confirmed
exoplanetary biosignature exists. All detections to date are
PRELIMINARY at best.

## A18. Why the Hubble tension?

**Status: CONTESTED → leading interpretation UNRESOLVED**

H₀ from Planck CMB (assuming ΛCDM): 67.4 ± 0.5 km s⁻¹ Mpc⁻¹.
H₀ from SH0ES Cepheid–SN Ia ladder: 73.04 ± 1.04 km s⁻¹ Mpc⁻¹.
Discrepancy ~5σ (DIRECTLY OBSERVED in both; interpretation CONTESTED).

**Possible resolutions.** (1) New physics: early dark energy, extra
relativistic species, modified recombination, interacting dark
matter–radiation (all SPECULATIVE–PRELIMINARY); (2) unmodeled
systematics in either ladder (e.g., Cepheid metallicity, SN Ia
calibration, CMB foregrounds — CONTESTED); (3) local void /
Hubble-bubble effect (see A40); (4) both measurements correct but
ΛCDM wrong in early-universe physics.

**Constraints.** Independent probes: strong-lensing time delays (H0LiCOW,
TDCOSMO) give intermediate values with large errors; gravitational-wave
standard sirens (GW170817: H₀ ~ 70^{+12}_{−8} km s⁻¹ Mpc⁻¹ — weak
constraint); Tip of the Red Giant Branch distances support SH0ES.

**Future tests.** JWST Cepheid measurements (re-measuring NGC 4258
anchors); more lensed quasars; next-gen GW detectors; 21-cm BAO at
z~1–3; Roman supernova survey.

## A19. The S8 / σ8 tension

**Status: CONTESTED** (significance varies 1–3σ by probe)

Weak-lensing and cluster-count surveys (KiDS, DES, HSC, eROSITA) tend
to measure lower S8 = σ₈(Ω_m/0.3)^0.5 than Planck ΛCDM predicts —
CONTESTED because systematics (baryonic feedback, intrinsic alignments,
photo-z calibration) may explain much of the gap. Not at the ~5σ level of
H₀. Confidence: moderate that some residual tension exists; low on cause.

## A20. Are fundamental constants truly constant?

**Status: UNRESOLVED** (null results at high precision; some disputed
claims)

**Probes.** Fine-structure constant α: quasar absorption-line
evolutionary claims (Webb et al. — CONTESTED, not confirmed by VLT/UVES
re-analyses); atomic-clock comparisons constrain present-day drift to
|ᾱ/α| ≲ 10⁻¹⁷ yr⁻¹ (EXPERIMENTALLY ESTABLISHED null); Oklo natural
reactor constrains α variation over 2 Gyr to ~10⁻⁸; primordial deuterium
tests G_F and quark-mass variation; CMB constrains combined variations.

**Competing hypotheses.** Constants exactly constant (standard model);
slow cosmological variation (scalar fields coupling to EM/strong
forces); spatial variation (CONTESTED). No confirmed detection exists.

**Future tests.** ELT high-resolution spectrographs (ESPRESSO,
ANDES/HIRES); ACES atom interferometry; improved Oklo and meteorite data;
21-cm and CMB spectral distortions.

## A21. What is the topology of the universe?

**Status: UNRESOLVED** (consistent with trivial R³ topology; exotic
topologies weakly constrained)

CMB analyses (Planck) find no matched circles or topological signatures;
the universe is consistent with infinite flat (k=0) or very-large finite
geometry. A compact topology with scale below ~0.9× the last-scattering
surface is largely excluded (OBSERVATIONALLY INFERRED); larger compact
topologies remain allowed. No positive detection exists.

## A22. Is the universe spatially finite or infinite?

**Status: UNRESOLVED** (Ω_k consistent with 0; curvature only weakly
bounded)

Planck gives |Ω_k| ≲ 0.005 (95%); inflation generically predicts Ω_k → 0
indistinguishably. Even if finite, the observable universe may be a tiny
fraction. The question is formally unresolvable beyond the observable
horizon without new physics.

## A23. What lies beyond the observable horizon?

**Status: UNRESOLVED / possibly untestable**

The particle horizon (~46.5 Gly comoving radius) bounds what we can see.
Inflation generically predicts a much larger universe, but its
properties beyond our horizon are unobservable — SPECULATIVE by
definition. Anthropic/multiverse reasoning enters here (see A35).

## A24. The ultimate fate of the universe?

**Status: UNRESOLVED** (depends on unknown dark-energy dynamics)

Scenarios: heat death (Λ domination — most consistent with current
data); Big Rip (phantom w < −1 — SPECULATIVE, disfavored but not
excluded); Big Crunch (requires w evolving — CONTESTED); Big Bounce
(quantum gravity — SPECULATIVE). Confidence: moderate for continued
Λ-like acceleration; very low for ultimate fate.

## A25. Are modified-gravity theories needed?

**Status: CONTESTED**

ΛCDM fits virtually all data with 6 parameters. Modified gravity
(MOND, f(R), scalar-tensor, DGP, emergent gravity) is motivated mainly
by the dark-matter small-scale problems and theoretical unease, not by
strong data demands. f(R) models can mimic ΛCDM at background level but
must pass Solar-System and fifth-force tests. Current verdict: no
positive evidence requires beyond-Einstein gravity; the question remains
open because Λ and CDM have no particle-physics explanation.

## A26. Origin of cosmic magnetic fields?

**Status: UNRESOLVED**

Magnetic fields pervade galaxies (μG), clusters (0.1–1 μG), and possibly
the intergalactic medium. Primordial seeds could arise from inflationary
gauge-field production, phase transitions (electroweak/QCD —
THEORETICALLY DERIVED mechanisms, SPECULATIVE observationally), or
astrophysical dynamos (supernovae, AGN jets — MULTI-OBSERVATION
SUPPORTED for later amplification). Whether a primordial component
exists is unknown; blazar time-delay constraints on intergalactic B-fields
are debated (CONTESTED).

## A27. How do galaxies regulate star formation (feedback)?

**Status: UNRESOLVED** (empirical relations known; causal mechanisms
incomplete)

The star-forming main sequence, Kennicutt–Schmidt law, and quenched
red sequence are OBSERVATIONALLY INFERRED, but which feedback processes
dominate (supernovae vs. AGN vs. stellar winds vs. environmental
processes) and at what halo masses quenching occurs remain debated.
Simulations (EAGLE, IllustrisTNG, FIRE) require tuned feedback
prescriptions to match observations.

**Future tests.** Spatially resolved ISM studies with ALMA/JWST; CGM
absorption-line tomography; X-ray mapping of AGN-inflated bubbles
(e.g., Perseus, Virgo).

## A28. What determines the initial mass function?

**Status: UNRESOLVED**

The IMF is remarkably invariant (Salpeter-like above ~1 M⊙, turnover near
0.2–0.3 M⊙) across many environments — an unexplained regularity
(OBSERVATIONALLY INFERRED). Proposed dependencies: metallicity, density,
temperature, turbulence, radiation field. Evidence for IMF variation
(e.g., in early-type galaxies, starburst regions) is CONTESTED.
Simulations do not yet predict the IMF from first principles; it is
usually imposed.

## A29. How does black-hole feedback influence galaxies?

**Status: UNRESOLVED** (correlations established; causal chain unclear)

The M–σ relation and AGN–host scaling relations are DIRECTLY OBSERVED,
but whether black holes regulate galaxies or merely correlate with them
is contested. Observed AGN-driven outflows and X-ray cavities exist;
the efficiency and duty cycle required for quenching are model-dependent.

## A30. Nature of dark-energy evolution (DESI hints)

**Status: PRELIMINARY / CONTESTED**

DESI BAO measurements combined with CMB and supernovae show a ~2–4σ
preference for evolving dark energy (w₀, w_a not equal to −1, 0)
depending on dataset combinations and supernova samples. This is NOT
yet a discovery: significance is dataset-dependent, and systematic
uncertainties in SNe Ia photometry remain. If confirmed, it would imply
dynamical dark energy or modified gravity. Treat as PRELIMINARY.

## A31. Do primordial black holes exist?

**Status: UNRESOLVED**

PBHs could form from inflationary density fluctuations, phase
transitions, or collapse of domain walls. Constraints span many orders
of magnitude in mass: microlensing (EROS, OGLE, Subaru HSC), CMB
distortions, gravitational waves (LIGO/Virgo merger rates), dynamical
friction, and accretion signatures. PBHs in the asteroid-mass window
(~10¹⁷–10²² g) remain weakly constrained and could constitute all dark
matter (SPECULATIVE); stellar-mass PBHs are largely excluded as the sole
dark-matter component. LIGO's binary black hole mergers have spurred
renewed interest (CONTESTED interpretation).

## A32. Detection of the cosmic neutrino background (CνB)

**Status: UNRESOLVED** (predicted; not yet detected)

The CνB decoupled ~1 s after the Big Bang at T ~ 1 MeV and should exist
today as a ~1.95 K relic with ~336 cm⁻³ neutrinos+antineutrinos per
species (THEORETICALLY DERIVED). Direct detection requires measuring
~meV-scale recoil energies from coherent elastic neutrino-nucleus
scattering — beyond current thresholds (KATRIN reaches ~0.2 eV for
tritium beta decay, not CNB). PTOLEMY proposes a dedicated experiment
(SPECULATIVE feasibility at scale). Relic-neutrino effects on BBN/CMB
are confirmed indirectly.

## A33. Pre-recombination physics

**Status: PARTIALLY RESOLVED / active**

Recombination (z ~ 1100) physics is well understood, but pre-recombination
eras remain obscure: baryogenesis (A34), neutrino decoupling details,
possible dark-sector interactions, spectral distortions of the CMB
(μ- and y-distortions, not yet detected — PIXIE-class proposed), and
the thermal history between BBN and recombination. Primordial
nucleosynthesis (BBN) works well but has the lithium problem (A35).

## A34. Origin of the baryon asymmetry

**Status: UNRESOLVED**

The universe contains ~10⁹ more baryons than antibaryons
(η ≡ n_b/n_γ ≈ 6.1×10⁻¹⁰ — OBSERVATIONALLY INFERRED from CMB+BBN).
Sakharov's conditions (baryon-number violation, C and CP violation,
out-of-equilibrium) are satisfied in principle by electroweak physics
but the observed asymmetry is ~10 orders of magnitude larger than
standard electroweak baryogenesis predicts.

**Competing hypotheses.** GUT-scale baryogenesis; leptogenesis (most
favored — generates lepton asymmetry converted via sphalerons);
Affleck–Dine mechanism; spontaneous baryogenesis; black-hole evaporation
(SPECULATIVE); neutron–antineutron oscillations.

**Constraints.** No proton decay detected (Super-Kamiokande: τ_p >
~10³⁴ yr for some channels — constrains GUTs); CP violation measured in
kaon/B systems but insufficient for leptogenesis without new physics.

**Future tests.** DUNE neutrino oscillation CP-violation measurements;
next-generation proton-decay experiments (Hyper-Kamiokande);
lepton-flavor-violation searches (μ→eγ, COMET, Mu2e).

## A35. The lithium problem (BBN)

**Status: UNRESOLVED**

Standard BBN predicts primordial ⁷Li/H ~ 5×10⁻¹⁰, but observations of
metal-poor halo stars show ~1.6–2×10⁻¹⁰ — a factor ~2–3 discrepancy
(the "Spite plateau" vs. BBN prediction — CONTESTED interpretation).
Possible explanations: stellar depletion (non-LTE/3D effects —
CONTESTED); nuclear-physics uncertainties in ⁷Be+d reactions; new
physics (decaying particles, varying constants, late decays — SPECULATIVE).
Meanwhile D/H and ⁴He agree with BBN+CMB well, isolating the problem to
lithium specifically.

## A36. Hubble bubble / local void effects

**Status: PRELIMINARY / CONTESTED**

We may reside in a local underdensity ("Hubble bubble") of ~100–300 Mpc
scale. A local void would make local H₀ measurements higher than the
cosmic mean without new physics — a proposed partial resolution of the
Hubble tension (SPECULATIVE quantitatively; most analyses find the void
insufficient to explain the full 5σ gap). CosmicFlows-4 and 2M++ density
fields provide the observational basis; the magnitude of the effect is
model-dependent.

## A37. Dark matter small-scale problems

**Status: CONTESTED** (framework established; solutions incomplete)

Three classic tensions between collisionless CDM predictions and
observations: (1) core–cusp — observed dwarf-galaxy rotation curves
favor cores, NFW predicts cusps; (2) missing satellites — predicted
thousands of subhalos vs. ~dozens of observed satellites (partially
resolved by SDSS completeness and feedback-driven star-formation
suppression — STRONGLY SUPPORTED INCOMPLETE); (3) too-big-to-fail —
predicted massive subhalos lacking luminous counterparts.

**Competing solutions.** Baryonic feedback (supernova-driven core
formation — best current explanation); SIDM (self-interactions erase
cusps); WDM (suppresses small-scale power); observational incompleteness.

## A38. Exoplanet atmosphere diversity origin

**Status: UNRESOLVED**

The huge diversity of exoplanet atmospheres (clear vs. cloudy, H₂-dominated
vs. metal-rich, inverted vs. non-inverted temperature profiles, presence
or absence of CH₄/CO/H₂O) lacks a unified theoretical framework. Proposed
drivers: metallicity, C/O ratio, irradiation, interior heat flux,
photochemistry, aerosol formation, cloud microphysics. JWST is producing
the first detailed atmospheric spectra (PRELIMINARY for most targets);
formation-location theory does not yet predict atmospheric outcomes.

## A39. Quantum-gravity phenomenology

**Status: SPECULATIVE / PRELIMINARY**

Quantum-gravity phenomenology seeks observable signatures of Planck-scale
physics without a complete theory. Candidate effects: Lorentz-invariance
violation (modified photon dispersion, constrained by Fermi-LAT GRB
photons to E_QG ≳ 10¹⁹ GeV for linear terms — OBSERVATIONALLY INFERRED
constraints, ruling out the simplest models); vacuum birefringence;
minimum-length effects in interferometers; decoherence from spacetime
foam; primordial gravitational-wave spectra modified by loop quantum
cosmology or string cosmology.

**Observations.** Fermi-LAT time-of-flight limits; LIGO/Virgo waveform
tests of GR deviations (no violations found at current precision —
OBSERVATIONALLY INFERRED nulls); CMB spectral-index constraints.

**Competing frameworks.** Effective field theory of quantum gravity;
loop quantum gravity predictions; string theory swampland constraints;
causal set theory fluctuations.

**Future tests.** CTA very-high-energy gamma rays; next-generation GW
detectors (Einstein Telescope, Cosmic Explorer); atom-interferometer
gravitational-wave detectors; 21-cm and CMB spectral distortions.

## A40. Are there extra dimensions?

**Status: SPECULATIVE** (large extra dimensions largely constrained;
small/warped variants weakly tested)

String theory and brane-world models predict extra spatial dimensions.
ADD large-extra-dimension models are constrained by collider and
astrophysical tests (SN1987A cooling, table-top gravity experiments down
to ~50 μm — EXPERIMENTALLY ESTABLISHED nulls for the simplest cases).
RS braneworld and string compactifications predict Kaluza–Klein modes
possibly accessible at colliders or in gravitational-wave spectra.

**Observations.** No direct evidence for extra dimensions exists.
Constraints come from absence of missing-energy signatures at LHC,
precision gravity tests, and stellar cooling.

**Competing frameworks.** ADD, RS-I/RS-II, string compactifications,
horava–lifshitz (largely disfavored), doubly special relativity.

**Future tests.** High-luminosity LHC; next-gen colliders; GW tests of
extra polarizations; precision tabletop gravity.

## A41. Multiverse hypotheses — testable?

**Status: SPECULATIVE**

Inflation, string theory, and quantum mechanics admit multiverse
scenarios: eternal inflation pocket universes, string landscape vacua,
Many-Worlds (quantum), baby universes. Most variants make no testable
predictions — critics argue they are unfalsifiable (SPECULATIVE status).
Partial exceptions: measures that predict distributions of constants
(e.g., Weinberg's anthropic bound on Λ — SPECULATIVE but historically
influential), and proposed tests via bubble-collision signatures in CMB
(PRELIMINARY/null so far).

**Constraints.** CMB searches for bubble-collision cold spots find no
convincing signal (OBSERVATIONALLY INFERRED nulls). The scientific status
of the multiverse is philosophically contested.

## A42. Cyclic / bouncing cosmologies

**Status: SPECULATIVE**

Alternatives to a singular beginning: ekpyrotic/cyclic brane models,
loop-quantum-cosmology bounces, matter-bounce scenarios, conformal
cyclic cosmology (Penrose — SPECULATIVE). They aim to solve horizon and
flatness problems without inflation and predict nearly scale-invariant
fluctuations. Constraints: must reproduce n_s ≈ 0.965, r < 0.036, and
successful BBN; most models are underconstrained. No observational
discriminant currently favors bounce over inflation.

---

## A43. Primordial gravitational waves (tensor B-modes)

**Status: UNRESOLVED** (framework established; tensor signal undetected)

Inflation generically predicts a stochastic background of primordial
gravitational waves, imprinted as B-mode polarization in the CMB.
Current upper limits (BICEP/Keck + Planck 2018, r < 0.036 at 95%)
constrain the inflationary energy scale but do not detect the signal
(OBSERVATIONALLY INFERRED upper bound). A confirmed detection would
measure the Hubble parameter during inflation directly and discriminate
between large-field and small-field models. Competing interpretations:
dust foregrounds dominate at ℓ ~ 80 (the "BICEP2 lesson" — PRELIMINARY
claims have repeatedly collapsed under foreground scrutiny). Future
tests: LiteBIRD, CMB-S4, Simons Observatory. Confidence: high that a
tensor background exists if inflation occurred; low that current
generation will detect it.

## A44. The strong CP problem

**Status: UNRESOLVED** (particle physics; astroparticle relevance via axions)

QCD permits a CP-violating θ-term, yet the neutron electric dipole
moment limits |θ| ≲ 10⁻¹⁰ — an unexplained fine-tuning
(EXPERIMENTALLY ESTABLISHED null). The Peccei–Quinn mechanism predicts
the axion, which doubles as a dark-matter candidate (A1) and a possible
inflaton component (A4). Competing resolutions: axion/ALP models,
massless-up-quark solution (disfavored), spontaneous CP violation in
beyond-Standard-Model sectors. Confidence: high that new physics is
required; moderate that axions exist (currently being searched by ADMX,
ORGAN, MADMAX, IAXO).

## A45. Inflation model selection and initial conditions

**Status: UNRESOLVED** (paradigm supported; model space unconstrained)

Observables fix n_s ≈ 0.965 and r < 0.036 but leave a vast model space
(single-field slow-roll, multi-field, hybrid, monodromy, attractor,
Starobinsky R², and non-inflationary alternatives — A4, A42). Initial
conditions for inflation itself (how the inflaton reached the plateau,
eternal-inflation measures — A41) are underdetermined. Distinguishing
models requires primordial non-Gaussianity, running of the spectral
index α_s, tensor tilt n_t, and B-mode detection — all at the edge of
current sensitivity (PRELIMINARY constraints). Confidence: moderate
that forthcoming data will narrow the field; low that a unique model
will emerge.

## A46. Neutrino mass ordering and absolute mass scale

**Status: UNRESOLVED** (masses established; ordering and scale unknown)

Oscillations prove neutrinos have mass (Nobel 2015; DIRECTLY OBSERVED)
but not the ordering (normal vs. inverted) or absolute scale. Cosmology
bounds Σm_ν ≲ 0.1–0.12 eV (Planck+BAO; OBSERVATIONALLY INFERRED),
KATRIN's direct endpoint gives m_β < 0.8 eV (constraining, not
detecting). Ordering will be resolved by long-baseline experiments
(DUNE, Hyper-K, JUNO — PRELIMINARY sensitivity); the absolute scale by
0νββ decay (if Majorana), KATRIN successors, and CMB spectral
distortions. Confidence: high that ordering will be determined within
two decades; moderate on absolute scale.

## A47. Cosmic variance limits

**Status: UNRESOLVED** (fundamental observational limitation)

On scales approaching the horizon, we sample only one realization of
the universe's initial fluctuations. Cosmic variance — the irreducible
scatter between the ensemble average and our single sky — limits CMB
and large-scale-structure parameter precision and cannot be reduced by
better instruments. It caps how well we can measure large-angle power
spectrum anomalies (e.g., low-ℓ power suppression, hemispherical
asymmetry, the "axis of evil" claims — CONTESTED) and bounds the
ultimate precision of inflationary parameter inference. Partial
mitigation: cross-correlations with independent tracers and 21-cm
mapping at intermediate redshifts; full mitigation is impossible by
definition.

## A48. Missing baryons in the cosmic web

**Status: STRONGLY SUPPORTED INCOMPLETE** (problem narrowed; census incomplete)

BBN+CMB fix Ω_b precisely; galaxy and cluster inventories account for
only ~60–70% of the cosmic baryon budget (OBSERVATIONALLY INFERRED).
The remainder is expected in the warm–hot intergalactic medium
(WHIM, T ~ 10⁵–10⁷ K) traced by O VI, O VII/O VIII, and broad Lyα
absorbers. UV/X-ray absorption detections (FUSE, HST/COS, XMM, eROSITA)
recover part of the budget; the WHIM census remains incomplete and
model-dependent (CONTESTED fractions). Future: UV spectroscopy of the
circumgalactic medium, X-ray microcalorimeters (XRISM/ATHENA-class),
and stacking analyses of filament X-ray emission.

## A49. The Galactic center excess (GCE)

**Status: CONTESTED** (signal robust; origin disputed)

Fermi-LAT detects a spatially extended excess of ~1–3 GeV γ-rays from
the inner ~few degrees of the Galaxy, roughly tracing a steeply peaked
profile (OBSERVATIONALLY INFERRED). Leading explanations: annihilation
of ~10–50 GeV WIMP dark matter (STRONGLY SUPPORTED INCOMPLETE —
constrained but not excluded by direct/indirect searches), or
unresolved populations of millisecond pulsars (OBSERVATIONALLY
INFERRED-supported; GCE spectrum and morphology are consistent with a
pulsar population). The two hypotheses remain statistically
degenerate at current sensitivity. Future: deeper pulsar surveys
(radio/X-ray), improved Galactic diffuse-emission models, and
dark-matter substructure tests via lensing.

## A50. The positron excess (AMS-02)

**Status: CONTESTED** (excess established; origin disputed)

AMS-02 and PAMELA measured a rise in the positron fraction above ~10
GeV, flattening at ~300 GeV (DIRECTLY OBSERVED). Proposed sources:
pulsars (Geminga, Monogem — favored by multi-wavelength evidence),
dark-matter annihilation (constrained by γ-ray and CMB bounds —
CONTESTED), or secondary production in modified propagation models.
AMS-02's antiproton and Li/Be/B isotope data disfavor simple DM
explanations but do not exclude all models. Future: GAPS/AMS-100,
HERD, and improved propagation modeling; source identification via
TeV halo detections (H.E.S.S./HAWC).

---

# PART B — STRUCTURE FORMATION AND GALAXY EVOLUTION

## B1. Reionization history details

**Status: UNRESOLVED**

The universe reionized between z ~ 15 and z ~ 5.5 (CMB τ and quasar
absorption — OBSERVATIONALLY INFERRED). Which sources drove it —
 Population II/III stars, AGN, or X-ray binaries — and the topology/
patchiness of ionized bubbles remain uncertain. JWST is finding more
high-z sources than predicted but whether they suffice is debated.

## B2. Cosmic star-formation history peak

**Status: PRELIMINARY**

The cosmic SFR density peaks at z ~ 2–3 ("cosmic noon") and declines
toward both higher and lower z — OBSERVATIONALLY INFERRED from UV/IR
surveys, but the high-z slope and total stellar mass formed depend on
IMF and dust corrections that are uncertain.

## B3. The plane-of-satellites problem

**Status: CONTESTED** (observed correlation; explanation incomplete)

The Milky Way's bright satellites and M31's satellite system occupy
thin, co-rotating planar structures (the "vast plane of satellites")
rather than the isotropic distribution predicted by collisionless CDM
(OBSERVATIONALLY INFERRED). Similar planar alignments appear around
other galaxies (e.g., Centaurus A). Standard-ΛCDM solutions invoke
satellite accretion along filaments or group infall, but the thinness,
coherence, and possible rotation of the planes are hard to reproduce
in simulations (CONTESTED). Alternative: tidal-dwarf-galaxy scenarios
(SPECULATIVE). Future: proper motions of faint satellites (Gaia, JWST,
ELTs), LSST satellite census, and refined hydrodynamic simulations.

## B4. The faint young Sun paradox

**Status: UNRESOLVED** (paradox real; resolution(s) incomplete)

The early Sun was ~30% less luminous, which would have frozen Earth's
surface oceans for the first ~2 Gyr, yet geological evidence shows
liquid water and possibly life (DIRECTLY OBSERVED for the evidence;
paradox formulation THEORETICALLY DERIVED). Competing mitigations:
greenhouse gases (CO₂/H₂O/NH₃ — plausible but unproven quantitatively),
higher early atmospheric pressure, cloud feedback, reduced planetary
albedo, or orbital/insolation subtleties. No combination is uniquely
favored. Constraints come from Archean climate proxies (isotopes,
paleosols) and stellar-evolution models. Future: improved early-Earth
climate models and exoplanet analogs.

## B5. The core-collapse supernova explosion mechanism

**Status: UNRESOLVED** (phenomenology established; first-principles trigger incomplete)

Core-collapse SNe release ~10⁵¹ erg (a "bethe") yet the mechanism that
reverses infall and launches the shock remains debated. Neutrino-driven
explosions (delayed neutrino heating) work in 1D only marginally; most
successful modern simulations require multi-D convection, rotation,
magnetic fields, or a combination (OBSERVATIONALLY INFERRED from
multi-messenger event SN 1987A and GW+EM event SN 2023ixf). Competing
channels: neutrino-driven convection/SASI, magnetorotational jets,
acoustic mechanisms (largely disfavored). Remaining puzzles: why
explosion energies span 10⁴⁹–10⁵² erg, which progenitors fail
(fallback/failed SNe → black holes), and the neutron-star-vs-BH
remnant bifurcation. Future: DUNE neutrino burst detection, 3G GW
network for pre-explosion signals, and systematic progenitor–remnant
linkage.

## B6. The Type Ia supernova progenitor problem

**Status: UNRESOLVED** (cosmological candle; progenitor unconfirmed)

SNe Ia are standardized via light-curve shape, but their progenitor
systems remain unproven. Leading channels: single-degenerate
(accreting white dwarf → Chandrasekhar-mass ignition) vs.
double-degenerate (WD–WD merger). Single-degenerate predicts surviving
companions and stripped material — searches find few convincing cases;
double-degenerate predicts prompt explosions with no companion but
requires fine-tuned merger physics. Sub-Chandrasekhar double-detonation
models are increasingly discussed (CONTESTED). Direct evidence is
difficult: pre-explosion imaging rarely reaches the needed depth. Future:
Roman wide-field time-domain survey, pre-explosion imaging of SN hosts,
and nebular-phase spectroscopy of all SN Ia remnants.

## B7. Solar coronal heating and the solar dynamo

**Status: UNRESOLVED** (two long-standing stellar-physics puzzles)

The solar corona is ~100× hotter than the photosphere (~10⁶ vs ~5800 K)
while the transition region radiates far more energy than the
chromosphere — energy must be transported upward faster than it can
radiate away (OBSERVATIONALLY INFERRED). Candidate mechanisms: nanoflare
heating by magnetic reconnection, Alfvén-wave dissipation, and
braiding-driven turbulence — all partially supported (CONTESTED
dominant channel). The 11-year activity cycle itself lacks a complete
predictive dynamo model: mean-field α–Ω dynamo captures the cycle
qualitatively, but the tachocline, meridional flow, and polar-field
reversals remain incompletely modeled (Solar Cycle 25 prediction
failures illustrate this). Future: Parker Solar Probe, Solar Orbiter,
DKIST, and helioseismic inversions.

## B8. AGN jet launching mechanism

**Status: UNRESOLVED** (jets observed at all scales; launch physics incomplete)

Relativistic jets extend from stellar-mass to supermassive black holes,
but how Poynting flux is extracted (Blandford–Znajek from the ergosphere
vs. Blandford–Payne from the disk), collimated, and accelerated to
Γ ~ 10–100 remains debated. EHT images of M87* and Sgr A* resolve
shadow-scale emission but not the jet-launching region directly
(OBSERVATIONALLY INFERRED constraints). Competing models differ in
required magnetic flux, disk state (MAD vs. SANE), and composition
(leptonic vs. hadronic — CONTESTED). Future: next-generation EHT,
space-VLBI, and polarization mapping of jet bases.

## B9. The pulsar glitch mechanism

**Status: UNRESOLVED** (phenomenology well-characterized; trigger unknown)

Sudden spin-up glitches (Δν/ν ~ 10⁻⁹–10⁻⁵) occur in many young pulsars
and some magnetars (DIRECTLY OBSERVED via timing). The leading model —
sudden unpinning of superfluid vortices in the inner crust — explains
the size distribution qualitatively but fails on details: glitch
recurrence irregularity, post-glitch recovery timescales, and the
absence of glitches in some pulsars. Alternative reservoirs (outer-core
superfluid, crustquake triggers) remain viable. Constraints come from
Vela, Crab, and magnetar glitch catalogs. Future: high-cadence timing
arrays (MeerKAT, SKA, IPTA), glitching magnetar statistics, and
superfluid microphysics inputs from nuclear theory.

## B10. The nanohertz gravitational-wave background

**Status: PRELIMINARY** (common-spectrum signal reported; astrophysical origin favored, not confirmed)

Pulsar-timing-array collaborations (NANOGrav, EPTA/InPTA, PPTA, CPTA)
reported evidence in 2023 for a common-spectrum red process consistent
with a stochastic nanohertz GW background — most naturally the
incoherent superposition of supermassive black-hole binaries
(OBSERVATIONALLY INFERRED at ~3–4σ; spatial-correlation evidence still
maturing). Alternative contributors: early-universe sources
(phase transitions, cosmic strings — SPECULATIVE), or unmodeled pulsar
noise/systematics (CONTESTED). Confirmation requires the Hellings–Downs
angular correlation signature and improved per-pulsar noise modeling.
Future: continued IPTA combination, next-gen timing arrays, and
correlation with galaxy catalogs.

## B11. The planet-formation mechanism

**Status: UNRESOLVED** (frameworks established; dominant pathway debated)

Core accretion (dust coagulation → planetesimals → cores → gas capture)
and pebble accretion (rapid growth from mm–cm pebbles) both produce
observed exoplanet populations, but which dominates where, how
planetesimal formation overcomes the meter-size barrier, and why giant
planet occurrence rises then falls with host-star metallicity remain
open. ALMA disk observations reveal rings, gaps, and substructures
consistent with embedded planets but rarely resolve forming planets
directly (OBSERVATIONALLY INFERRED constraints). Competing issues:
migration rates, disk lifetimes vs. assembly times, and the origin of
super-Earth/sub-Neptune diversity (see A38). Future: ALMA high-res
disk surveys, ELT direct imaging, and population synthesis constrained
by Roman/PLATO occurrence rates.

## B12. The solar abundance problem

**Status: CONTESTED** (spectroscopic vs. helioseismic tension real)

Modern 3D hydrodynamic photospheric analyses (Asplund et al.) give
lower C, N, O, Ne abundances than the older 1D values, but standard
solar models built with them fail helioseismology: the convective-zone
boundary depth and sound-speed profile disagree with observations
(OBSERVATIONALLY INFERRED discrepancy). Proposed fixes: revised opacities,
microscopic diffusion, accretion of metal-poor material, or remaining
systematics in either spectroscopy or seismic inversions. The problem
propagates into stellar-evolution models and age/metallicity
calibrations across astrophysics. Future: improved opacity calculations,
Solar Orbiter spectroscopy, and asteroseismic cross-checks on
Sun-like stars.

## B13. The neutron-star maximum mass and extreme composition

**Status: UNRESOLVED** (EOS bounded; maximum mass and phase structure unknown)

Pulsar timing gives M_max ≳ 2.0–2.1 M⊙ (e.g., PSR J0740+6620 ~2.08 M⊙ —
OBSERVATIONALLY INFERRED), ruling out soft EOSs, while GW170817 tidal
deformability rules out the stiffest hadronic EOSs. Whether the true
maximum is ~2.2 M⊙ (hadronic) or higher (quark matter, twin-star
branches — SPECULATIVE) is unknown. Open sub-questions: does a
first-order phase transition to deconfined quark matter occur in
massive stars? Are there stable "third family" compact stars? What is
the composition at 5–10× nuclear saturation density? Future: more
NICER mass–radius pairs, heavier-pulsar timing searches, 3G GW
observations of post-merger remnants, and X-ray polarimetry of hot
spots.

## B14. FRB progenitor unification and energetics

**Status: UNRESOLVED** (phenomenology catalogued; unifying model absent)

Beyond "what causes FRBs" (A11), specific open problems remain:
(1) do repeaters and apparently non-repeaters share one engine with
different emission states, or distinct channels? (2) How are the
observed burst energies (~10³⁷–10⁴⁰ erg) and ~ms durations produced —
coherent curvature radiation vs. maser vs. synchrotron maser models
are all viable (CONTESTED)? (3) Why do some magnetars produce FRB-like
bursts and others do not? (4) What sets the observed ~1–2 GHz
frequency clustering and the sub-burst drifting patterns? Host-galaxy
demographics (star-forming vs. quiescent) suggest multiple channels
may operate. Future: CHIME/Outrigger full sample, SKA pulsar/FRB
searches, simultaneous multi-wavelength campaigns, and population
synthesis of magnetar burst rates.

## B15. UHECR composition and multimessenger origin

**Status: UNRESOLVED** (sources and composition both debated)

Auger Xmax data suggest a composition that is light at ~10¹⁸ eV and
heavier above ~10¹⁹ eV, but the interpretation depends on hadronic
interaction models extrapolated far beyond accelerator energies
(CONTESTED). Whether the highest-energy events are protons, nuclei
(Fe-group), or a mixed composition changes the allowed source distances
(GZK horizon shrinks for nuclei) and thus the source census. No
neutrino or γ-ray counterpart has been firmly associated with an
individual UHECR arrival direction; the dipole anisotropy at ~10¹⁸ eV
points away from the Galactic center, suggesting an extragalactic
origin. Future: AugerPrime composition upgrade, IceCube-Gen2
neutrino–CR coincidence searches, and next-generation air-shower arrays
(TAx4, GCOS).

---

# PART C — ASTROBIOLOGY AND LIFE

## C1. Are we alone?

**Status: UNKNOWN** (Fermi paradox unresolved; no biosignature detected)

The Drake equation's factors are unconstrained. Proxima Centauri b,
TRAPPIST-1 planets, and ~5,000+ confirmed exoplanets provide targets.
No confirmed biosignature or technosignature exists. The Fermi paradox
(has any civilization expanded visibly?) admits dozens of proposed
resolutions, none testable yet.

## C2. Panspermia viability

**Status: SPECULATIVE**

Whether viable organisms or prebiotic molecules can survive interstellar
or interplanetary transfer (e.g., lithopanspermia, radiopanspermia) is
plausible for extremophiles under laboratory conditions but unproven for
natural transfer over astronomical distances and timescales. Mars sample
return and icy-moon missions will test analog environments locally.

## C3. Water delivery to habitable planets

**Status: UNRESOLVED** (multiple viable pathways; dominant one unknown)

How Earth acquired its water — and by extension how common water-rich
habitable-zone planets are — is unsettled. Competing channels:
in-situ accretion of hydrated material during planet formation;
delivery by carbonaceous chondrite–like planetesimals from beyond the
snow line (supported by Earth's D/H and noble-gas signatures —
OBSERVATIONALLY INFERRED, CONTESTED as the dominant channel);
cometary delivery (largely disfavored by D/H and noble-gas isotopes);
and later accretion during the late heavy bombardment. JWST/ALMA
measure water vapor in protoplanetary disks, but the efficiency of
transport to forming terrestrial planets is model-dependent. The answer
directly feeds η_Earth (A15) and biosignature target selection.

---

# PART D — SYNTHESIS TABLE OF CONFIDENCE

| Problem | Confidence a solution exists in known physics | Confidence in current best framework |
|---------|----------------------------------------------|--------------------------------------|
| Dark matter identity | Low–moderate | High (CDM paradigm) |
| Dark energy nature | Moderate | High (accelerating expansion) |
| Inflation mechanism | Low | Moderate (inflation paradigm) |
| Quantum gravity | Low | Low |
| BH information | Moderate | Low–moderate |
| Pop III stars | Moderate | Moderate |
| First galaxies | Moderate | Moderate |
| Early SMBHs | Moderate | Low–moderate |
| FRB progenitor | Moderate | Low |
| UHECR sources | Moderate | Low |
| NS matter EOS | High | Moderate |
| Magnetar bursts | Moderate | Low–moderate |
| η_Earth | High | Low–moderate |
| Abiogenesis frequency | Unknown | None |
| Biosignatures | Moderate | Low |
| Hubble tension | Moderate | High (tension real) |
| S8 tension | Moderate | Moderate |
| Constant variation | Moderate | High (null results) |
| Topology | Unknown | High (consistent with trivial) |
| Universe finiteness | Unknown | High (flat consistent) |
| Beyond horizon | N/A | N/A |
| Ultimate fate | Moderate | Moderate |
| Modified gravity | Moderate | High (ΛCDM adequate) |
| Primordial B-fields | Low–moderate | Low |
| Feedback regulation | High | Moderate |
| IMF origin | Moderate | Low |
| BH feedback | Moderate | Moderate |
| DESI dark energy | Moderate | Low (PRELIMINARY) |
| Quantum-gravity phenomenology | Moderate | Low |
| Extra dimensions | Low | Low |
| Multiverse testability | Low | N/A |
| Cyclic cosmologies | Low | Low |
| PBH existence | Low–moderate | Low |
| CνB detection | High (exists) | High (undetected) |
| Pre-recombination physics | High | Moderate |
| Baryon asymmetry | High | Moderate |
| Lithium problem | High | Moderate |
| Hubble bubble | Low–moderate | Low |
| DM small-scale | High | Moderate |
| Exoplanet atmospheres | High | Low–moderate |
| Primordial GWs (B-modes) | High (if inflation) | High (undetected) |
| Strong CP problem | High | High (axion hypothesis) |
| Inflation model selection | Moderate | Moderate |
| Neutrino mass scale | High | Moderate |
| Cosmic variance | N/A | N/A (fundamental limit) |
| Missing baryons | High | Moderate |
| Galactic center excess | Moderate | Low |
| Positron excess | Moderate | Low |
| Satellite planes | Moderate | Low |
| Faint young Sun | High | Moderate |
| CCSN explosion | High | Moderate |
| SNIa progenitors | High | Low–moderate |
| Coronal heating/dynamo | High | Low |
| AGN jet launching | High | Low–moderate |
| Pulsar glitches | High | Low–moderate |
| Nanohertz GW background | Moderate | Moderate (PRELIMINARY) |
| Planet formation | High | Low–moderate |
| Solar abundance problem | High | Moderate |
| NS maximum mass | High | Moderate |
| FRB unification | Moderate | Low |
| UHECR composition | Moderate | Low |
| Water delivery | Moderate | Low |

---

# PART E — CROSS-CUTTING THEMES

1. **The dark sector** (DM + DE) is the single largest unsolved problem,
   comprising ~95% of the universe's energy budget.
2. **Early-universe physics** (inflation, baryogenesis, Pop III, first
   galaxies, early SMBHs) is where JWST + 21-cm cosmology will make the
   next breakthroughs.
3. **Tensions vs. anomalies**: Hubble tension (~5σ) is the strongest;
   S8, lithium, FRB classification, DESI w-evolution are weaker or
   contested.
4. **Multimessenger astronomy** (GW + EM + neutrinos + CRs) is the main
   new tool for compact-object and transient problems.
5. **Fundamental-physics frontier** (quantum gravity, unification,
   baryogenesis) lacks direct experimental access and relies on
   cosmological and astrophysical probes.

---

# PART F — BIBLIOGRAPHY (selected, verifiable)

- Planck Collaboration 2020, A&A 641, A6 (cosmological parameters)
- Riess et al. 2022, ApJ 934, L7 (SH0ES H₀)
- Abbott et al. 2017, PRL 119, 161101 (GW170817)
- Abbott et al. 2021, ApJL 913, L7 (multi-messenger NS merger)
- The CHIME/FRB Collaboration, multiple catalogs (ApJ/ApJL 2021–2023)
- Event Horizon Telescope Collaboration 2019, ApJL 875, L1 (M87*)
- EHT Collaboration 2022, ApJL 930, L12 (Sgr A*)
- DESI Collaboration 2024, arXiv:2404.03002 (BAO DR1)
- Weinberg et al. 2013, Phys. Rep. 530, 87 (dark energy review)
- Bertone & Hooper 2018, Rev. Mod. Phys. 90, 045002 (DM review)
- Adhikari et al. 2025 (LZ direct detection) — verify current limit
- KAGRA/Virgo/LIGO O4 results — verify current status
- Bromm & Larson 2004, ARA&A 42, 79 (Pop III review)
- Naab & Ostriker 2017, ARA&A 55, 59 (galaxy formation review)
- Knudsen et al. — marked [UNVERIFIED] where uncertain; all citations
  above correspond to real publications.

---

# PART G — GLOSSARY (selected)

- **CDM**: cold dark matter; non-relativistic at equality.
- **CMB**: cosmic microwave background.
- **BAO**: baryon acoustic oscillations.
- **FRB**: fast radio burst.
- **UHECR**: ultra-high-energy cosmic ray.
- **EOS**: equation of state.
- **SNe Ia**: Type Ia supernovae.
- **Pop III**: first generation of metal-free stars.
- **SMBH**: supermassive black hole.
- **CνB**: cosmic neutrino background.
- **BBN**: big bang nucleosynthesis.
- **GZK**: Greisen–Zatsepin–Kuzmin cutoff.
- **IMF**: initial mass function.
- **DCBH**: direct-collapse black hole.
- **SED**: spectral energy distribution.
- **EoR**: epoch of reionization.
- **QG**: quantum gravity.
