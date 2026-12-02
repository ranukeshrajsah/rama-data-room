---
domain_id: AA-25-441
title: Optical Transient Surveys
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-transients-gapfill
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/25_TRANSIENT_ASTRONOMY/optical_transient_surveys.md
document_type: document
last_reviewed: 2026-11-24
---

# Optical Transient Surveys


## Abstract

Optical transient surveys are wide-field photometric programs that
systematically scan the sky to detect, characterize, and monitor
sources whose brightness changes on timescales from seconds to years.
They have transformed astronomy by converting the sky from a static
map into a dynamic, monitored system. The survey "volume" of modern
optical transient astronomy — hundreds of millions of observations
per year over thousands of square degrees — is delivered by a small
number of large-area, high-cadence facilities: the Zwicky Transient
Facility (ZTF), the Asteroid Terrestrial-impact Last Alert System
(ATLAS), the Pan-STARRS1 (PS1) 3π survey, the Palomar Transient
Factory (PTF) and Intermediate Palomar Transient Factory (iPTF),
the All-Sky Automated Survey for Supernovae (ASAS-SN), the Catalina
Real-Time Transient Survey (CRTS), and, beginning operations in
2025, the Vera C. Rubin Observatory's Legacy Survey of Space and
Time (LSST). These surveys discovered or enabled the classification
of essentially every major class of explosive and variable
event: supernovae of all types, tidal disruption events, kilonovae
(GW170817), unusual transients, cataclysmic variables, dwarf-nova
outbursts, stellar flares, microlensing events, and the population
of "fast blue optical transients" whose physical origin remains
actively debated. This treatise covers the definition and scope of
transient surveys, their history from visual nova patrols to
robotic alert streams, the physics of what they measure (light
curves, colors, astrometry), survey design mathematics (etendue,
cadence, detection efficiency), the major facilities and their
complements, classification pipelines that feed the alert stream,
and the scientific yield — from supernova cosmology and standard
candle calibration to progenitor studies and the discovery of new
phenomena.

**Keywords:** optical transients, ZTF, ATLAS, Pan-STARRS, PTF,
ASAS-SN, CRTS, LSST/Rubin, transient surveys, alert streams,
supernovae, tidal disruption events, kilonovae, microlensing,
cadence, etendue, photometry, difference imaging

## 1. Definition and Scope

An **optical transient survey** is a program that repeatedly images
large areas of the sky in optical bands with sufficient cadence,
depth, and areal coverage to detect sources whose flux rises above
its historical baseline. The defining outputs are:

- a **light curve** — the time series of flux (or magnitude) of each
  detected source;
- an **alert** — a real-time or near-real-time notification that a
  new or significantly changed source exists at a given position;
- a **classification** — the astrophysical class assigned by
  photometry, spectroscopy, or machine learning.

Surveys are distinguished from pointed observations by their
design philosophy: they are unbiased, systematic, and repeatable.
Rather than targeting known objects, they observe everything in a
footprint on a schedule. The consequence is statistical completeness:
a well-designed survey has a measurable selection function
(the probability of detecting and classifying a transient of given
luminosity, timescale, and color) that can be modeled to produce
population rates.

Scope boundaries:

- **Included:** wide-field optical (and near-IR) imaging surveys —
  ZTF, ATLAS, PS1/3π, PTF/iPTF, ASAS-SN, CRTS, OGLE, MOA,
  Gaia's photometric variability products, DECam-based surveys
  (DES, DECaLS supernova fields, DDF programs), LSST/Rubin, and the
  spectroscopic follow-up ecosystem they feed.
- **Partially included:** high-cadence targeted monitoring (Kepler,
  TESS for stellar variables), gravitational-wave-triggered follow-up
  programs, and spectroscopic transient surveys.
- **Excluded:** radio transient surveys (see `radio_transients.md`),
  X-ray transient monitors, and gamma-ray burst afterglow campaigns
  (see `stellar_flares.md`, `fast_radio_bursts.md`, and the
  multi-messenger departments).

The modern survey is best understood as a *machine for measuring
rates*: every detected transient contributes to a population
census, and every non-detection constrains the rate of rare events.

## 2. Historical Origins

Transient astronomy predates photography. Variable stars were
recorded in ancient Chinese and Korean astronomical annals —
"guest stars" () appearing and disappearing, now recognized
as novae and supernovae. Tycho Brahe's 1572 observation of a "new
star" in Cassiopeia (SN 1572, a Type Ia supernova) and Kepler's
1604 observation (SN 1604, also Type Ia) established that the
celestial sphere was not immutable. [DIRECTLY OBSERVED]

- **1885** — Ernst Hartwig discovers S Andromedae, the first
  extragalactic supernova (SN 1885A in M31). [DIRECTLY OBSERVED]
- **1895** — Williamina Fleming notices the spectrum of Nova
  Orionis 1898 shows no hydrogen, seeding the nova taxonomy.
- **1934** — Fritz Zwicky and Walter Baade coin "super-novae"
  and hypothesize they mark stellar collapse. [THEORETICALLY
  DERIVED]
- **1938** — Fritz Zwicky launches the first systematic supernova
  search at Mount Wilson, discovering SN 1937C and establishing
  that supernovae are a recurring class, not singularities.
- **1961** — Fritz Zwicky and Milton Humason publish the first
  supernova search program statistics, showing that supernovae
  occur in all galaxy types.
- **1986** — The Palomar Transient Factory (PTF) concept is
  proposed by Shrinivas Kulkarni and colleagues; it becomes the
  first fully robotic, wide-field, real-time transient survey.
- **1990s** — The Lick Observatory Supernova Search (LOSS), the
  Calán–Tololo survey, and the High-z Supernova Search Team and
  Supernova Cosmology Project demonstrate that Type Ia
  supernovae are standardizable candles, enabling the discovery
  of cosmic acceleration (Nobel Prize 2011). [DIRECTLY OBSERVED]
- **1990s–2000s** — ASAS, OGLE, MOA, and CRTS establish that
  wide-field CCD surveys can monitor millions of stars and detect
  everything from exoplanet microlensing to stellar flares.
- **2009–2013** — PTF/iPTF, Pan-STARRS1 3π, and ASAS-SN bring
  industrial-scale transient discovery; the first automated
  transient classification pipelines (e.g., the "supernova factory")
  appear.
- **2018** — ZTF begins full operations on the Samuel Oschin
  48-inch Schmidt telescope at Palomar, with a 47 deg² field of
  view and ~2-day cadence over the northern sky.
- **2025** — The Vera C. Rubin Observatory (formerly LSST) begins
  its 10-year Legacy Survey of Space and Time, designed to detect
  ~10 million transient alerts per night.

## 3. Development of Scientific Understanding

The field's maturation can be traced through four generations of
survey capability:

1. **Photographic era (1880s–1970s).** Transients were found by
   comparing photographic plates — blink comparators and
   human eyes. Patrolling programs like the Harvard plate stacks
   and the Crimea observatory discovered novae and supernovae at
   rates of a few per year. The work was labor-intensive, biased
   toward bright events, and produced heterogeneous discovery
   statistics.
2. **CCD era (1980s–2000s).** Digital detectors enabled automated
   detection, precise photometry, and image subtraction. Surveys
   like LOSS, Calán–Tololo, EROS, MACHO, OGLE, and MOA produced
   large, statistically well-defined samples of supernovae,
   microlensing events, and variable stars. The first supernova
   cosmology results came from this era.
3. **Robotic real-time era (2009–2018).** PTF, iPTF, CRTS, ASAS-SN,
   and PS1/3π introduced fully automated pipelines: image
   subtraction, machine-learned candidate ranking, and public
   alert streams. The discovery rate jumped from hundreds to
   tens of thousands of transients per year.
4. **Alert-stream era (2018–present).** ZTF delivers ~1 million
   alerts per night to a global community of brokers (Lasair,
   ALeRCE, ANTARES, Fink, Pitt-Google). Follow-up is increasingly
   automated: spectroscopic classification bots, rapid-response
   facilities, and multi-messenger triggers coordinate through
   the Gravitational-wave Electromagnetic Counterpart program
   and similar structures. LSST will increase the alert volume
   by an order of magnitude.

## 4. Fundamental Physical Principles

Transient surveys exploit several physical principles:

### 4.1 Flux-limited detection

A survey with limiting magnitude m_lim detects a source of
absolute magnitude M out to a maximum distance (the "horizon"):

    d_horizon = 10^(1 + (m_lim - M)/5) pc    [approximate]

More precisely, for a source with luminosity distance d_L:

    m = M + 5 log10(d_L / 10 pc) + K(z) + A_λ

where K(z) is the K-correction and A_λ is extinction. [EXACT
RELATION — cosmological distance modulus]

### 4.2 Etendue (survey speed)

The survey's ability to cover sky area to a given depth is set by
its **etendue** (throughput × field of view) and exposure time.
The figure of merit for a transient survey is approximately:

    FoM ≈ A_eff × Ω × η_det / (t_exp + t_overhead)

where A_eff is the effective collecting area, Ω is the field of
view in steradians, η_det is the end-to-end detection efficiency,
and t_exp + t_overhead is the time per pointing. [APPROXIMATE —
dimensional analysis: m²·sr·s⁻¹]

### 4.3 Cadence and timescale matching

The probability of catching a transient depends on the ratio of
the survey cadence Δt_cad to the transient duration Δt_trans:

    P_catch ≈ 1 - exp(-Δt_trans / Δt_cad)

for a randomly phased transient. Fast transients (minutes) require
high-cadence surveys; slow transients (months) can be found by
lower-cadence wide surveys. [APPROXIMATION — assumes uniform
cadence and duration]

### 4.4 Image subtraction

Transient detection relies on **difference imaging**: a new image
is convolved to match the point-spread function (PSF) of a
reference image, then subtracted. Residual positive sources are
candidate transients; negative sources indicate fading events or
variable stars. The quality of the subtraction determines the
false-positive rate and the survey's effective depth.

### 4.5 Poisson statistics of transient rates

The number of transients detected per unit time follows Poisson
statistics when events are rare and independent:

    N_det = R × V × T × ε

where R is the volumetric rate (events Mpc⁻³ yr⁻¹), V is the
survey volume (set by depth and field of view), T is the survey
duration, and ε is the detection efficiency. [EXACT for a
homogeneous population; corrections needed for clustering and
selection effects]

## 5. Mathematical Foundations

### 5.1 Distance modulus and survey volume

The comoving volume surveyed to redshift z is:

    V(z) = (4π/3) D_C³(z) × f_sky

where D_C is the line-of-sight comoving distance and f_sky is the
fraction of sky covered. For a flux-limited survey, the
maximum redshift z_max for a transient of absolute magnitude M is
found by solving:

    m_lim = M + μ(z_max) + K(z_max)

where μ(z) = 5 log10(D_L(z)/10 pc) is the distance modulus. [EXACT]

### 5.2 Light-curve modeling

Transient light curves are typically fit with parametric models:

- **Supernovae:** the Phillips relation (Δm₁₅ vs. peak
  magnitude) for Type Ia; the Arnett model for the radioactive
  decay tail.
- **Tidal disruption events:** a broken power law or Gaussian
  process for the rise and decline.
- **Microlensing:** the Paczyński curve.
- **Cataclysmic variables:** exponential rise and decline or
  superhump periods.

The simplest parametric form for a transient is the exponential
rise/decline:

    F(t) = F_peak × exp(-|t - t_peak| / τ)

where τ is the e-folding timescale. [PHENOMENOLOGICAL]

### 5.3 Detection significance

A transient is detected when its flux exceeds the local noise by
a threshold, typically 5σ:

    S/N = (F_trans - F_ref) / σ_diff > 5

where σ_diff is the uncertainty in the difference image,
combining photon noise, sky background, and PSF mismatch
residuals. [EXACT — definition of significance]

### 5.4 Selection function

The survey's selection function S(m, t, color) is the probability
that a transient with apparent magnitude m, duration t, and color
is detected and classified. It is typically modeled by injecting
artificial sources into real images ("fake source injection") and
measuring the recovery rate. [EXPERIMENTAL METHOD]

## 6. Governing Equations

### 6.1 Distance modulus

    m - M = 5 log10(D_L / 10 pc)

**Symbols:** m = apparent magnitude (dimensionless, mag), M =
absolute magnitude (mag), D_L = luminosity distance (pc).
**Units:** pc; result in mag.
**Assumptions:** no extinction, no K-correction, Euclidean
geometry (valid for z ≪ 1); for cosmological distances use the
full luminosity distance formula.
**Derivation:** Flux F = L / (4π D_L²). Magnitudes are
logarithmic: m - M = -2.5 log10(F/F_0) where F_0 is the flux of
a zero-magnitude source. Substituting F = L/(4πD_L²) and
M = -2.5 log10(L/(4π(10 pc)² F_0)) gives the result.
**Worked example:** A Type Ia supernova with M = -19.3 at
D_L = 1 Gpc (z ≈ 0.25) has m = -19.3 + 5 log10(10⁹/10) =
-19.3 + 40 = 20.7. ZTF's typical limiting magnitude of ~20.5
would just detect it; LSST's ~24.5 limit would detect it out to
z ≈ 1. [DIRECTLY OBSERVED — standard candle application]

### 6.2 Cadence–duration catch probability

    P_catch = 1 - exp(-Δt_trans / Δt_cad)

**Symbols:** P_catch = probability of at least one observation
during the transient; Δt_trans = transient duration (days);
Δt_cad = survey cadence (days).
**Units:** dimensionless.
**Assumptions:** uniform cadence, random phase, constant duration.
**Worked example:** A supernova with Δt_trans = 30 days observed
by ZTF with Δt_cad = 2 days has P_catch ≈ 1 - exp(-15) ≈ 1.0.
A kilonova with Δt_trans = 1 day has P_catch ≈ 1 - exp(-0.5) ≈
0.39 — only ~39% of randomly phased kilonovae are caught by a
2-day cadence survey. [APPROXIMATION — real surveys have
non-uniform cadence]

### 6.3 Transient rate from survey volume

    N_det = R × V_survey × T × ε

**Symbols:** N_det = number detected; R = volumetric rate
(Mpc⁻³ yr⁻¹); V_survey = comoving volume surveyed (Mpc³);
T = survey duration (yr); ε = detection efficiency (0–1).
**Units:** dimensionless.
**Worked example:** If core-collapse supernovae have
R ≈ 10⁻⁴ Mpc⁻³ yr⁻¹ (approximately the local rate), and a
survey covers 1000 deg² to a depth reaching z = 0.1 (V ≈
4×10⁶ Mpc³ for f_sky = 1000/41253), for T = 1 yr and ε = 0.5:
N_det ≈ 10⁻⁴ × 4×10⁶ × 1 × 0.5 = 200. [MULTI-OBSERVATION
SUPPORTED — rate estimate consistent with observed rates]

### 6.4 Image subtraction noise

    σ_diff = sqrt(σ_ref² + σ_new² + σ_psf²)

**Symbols:** σ_diff = uncertainty in difference image (ADU or
flux units); σ_ref = reference image noise; σ_new = new image
noise; σ_psf = PSF matching residual.
**Units:** same as flux.
**Assumptions:** Gaussian noise, uncorrelated reference and new
images.
**Worked example:** For a deep reference (σ_ref = 0.5 μJy) and a
shallower new image (σ_new = 2 μJy), σ_diff ≈ 2.06 μJy. A
transient must exceed 5 × 2.06 = 10.3 μJy for a 5σ detection.
[EXACT — error propagation]

## 7. Physical Mechanisms

### 7.1 What transient surveys detect

Optical transient surveys detect every class of source whose
optical flux changes on survey timescales:

- **Supernovae** — thermonuclear (Type Ia) and core-collapse
  (II, Ib, Ic, SLSN) explosions; timescales days to months.
- **Tidal disruption events** — stellar disruption by supermassive
  black holes; timescales weeks to months.
- **Kilonovae** — neutron-star merger afterglows; timescales
  hours to days, red optical/near-IR.
- **Cataclysmic variables** — white dwarf accretion outbursts;
  timescales hours to weeks.
- **Stellar flares** — magnetic reconnection on M dwarfs and
  other active stars; timescales minutes to hours.
- **Microlensing** — gravitational lensing of background stars;
  timescales weeks to months, achromatic.
- **Active galactic nuclei** — variable accretion; timescales
  days to years.
- **Asteroids and near-Earth objects** — moving sources detected
  by their proper motion; timescales minutes to hours.
- **Exoplanet transits** — periodic dimming; detected by
  stacking many epochs.
- **Unknown transients** — events that do not fit any known
  class; the survey's most exciting output.

### 7.2 Detection physics

The fundamental detection chain is:

1. **Photon arrival** — the telescope collects photons from the
   transient source.
2. **CCD readout** — photons are converted to electrons and
   read out as digital counts.
3. **Image calibration** — bias, dark, flat-field corrections
   produce a calibrated image.
4. **Astrometric calibration** — the image is registered to a
   reference frame.
5. **PSF matching** — the new image is convolved to match the
   reference PSF.
6. **Image subtraction** — the reference image is subtracted,
   leaving only variable sources.
7. **Source detection** — algorithms (e.g., SExtractor, ZOGY)
   find significant residuals.
8. **Candidate filtering** — machine learning and human vetting
   remove false positives (cosmic rays, asteroids, CCD artifacts).
9. **Alert generation** — surviving candidates are packaged as
   alerts and distributed to brokers and follow-up facilities.

## 8. Classification Systems

Transient surveys classify detected sources by:

- **Timescale:** fast (< 1 day), intermediate (1–30 days), slow
  (> 30 days).
- **Color:** blue (g-r < 0), red (g-r > 0.5), very red (r-i > 1).
- **Luminosity:** absolute magnitude at peak (requires distance
  or redshift).
- **Light-curve shape:** rise time, decline rate, presence of
  secondary peaks.
- **Spectral features:** absorption/emission lines (requires
  spectroscopy).
- **Host galaxy:** spiral (young stellar population), elliptical
  (old population), dwarf (low metallicity).
- **Multi-wavelength counterpart:** radio, X-ray, gamma-ray,
  gravitational wave, neutrino.

Major transient classes and their typical properties:

| Class | Peak M_r | Timescale | Color | Host |
|-------|----------|-----------|-------|------|
| Type Ia SN | -19.3 | 20 days | blue→red | all |
| Type II SN | -17 | 50 days | red | spiral |
| TDE | -19 | 30 days | blue | quiescent BH |
| Kilonova | -16 | 1 day | red | any |
| CV outburst | -5 to -10 | days | blue | Galactic |
| M-dwarf flare | -5 to -12 | minutes | blue | Galactic |
| Microlensing | variable | 30 days | achromatic | any |
| AGN flare | variable | months | red | AGN host |
| Fast blue optical transient | -18 to -21 | days | very blue | varies |

## 9. Observational Evidence

### 9.1 Supernova rates

ZTF, ASAS-SN, and Pan-STARRS have measured supernova rates to
z ≈ 0.3–0.5, finding that the volumetric rate of Type Ia
supernovae is approximately constant with redshift out to z ~ 1,
while core-collapse rates track the cosmic star-formation rate.
[MULTI-OBSERVATION SUPPORTED]

### 9.2 Tidal disruption event demographics

Optical surveys have discovered hundreds of TDEs, revealing a
population of thermal TDEs with blackbody temperatures of
~10⁴ K and a rarer population of non-thermal TDEs with X-ray and
radio emission. The rate is approximately 10⁻⁵–10⁻⁴ per galaxy
per year for black holes of 10⁶–10⁷ M_☉. [MULTI-OBSERVATION
SUPPORTED]

### 9.3 Kilonova GW170817

The gravitational-wave event GW170817 was followed by the
optical transient AT2017gfo, discovered by the Swope telescope
and confirmed by dozens of facilities. Its red, fast-fading
light curve matched predictions for a neutron-star merger
kilonova, providing the first direct evidence that neutron-star
mergers produce heavy elements via the r-process. [DIRECTLY
OBSERVED]

### 9.4 Fast blue optical transients

Surveys have discovered a class of transients that rise and fade
in days, are very blue (g-r < -0.5), and have peak luminosities
between supernovae and kilonovae. Their physical origin is
uncertain — candidates include shock breakout from extended
stellar envelopes, failed supernovae, white-dwarf mergers, and
engine-driven explosions. [CONTESTED]

### 9.5 Stellar flares

ZTF and TESS have detected millions of stellar flares, revealing
that M dwarfs flare much more frequently than previously known
and that some flares release 10³⁶–10³⁸ erg — comparable to the
Sun's Carrington event scaled up. [MULTI-OBSERVATION SUPPORTED]

## 10. Experimental Methods

### 10.1 Survey design

Survey design involves trade-offs among:

- **Area vs. depth:** wider surveys find more transients but to
  shallower depth; deeper surveys find fainter, more distant
  events.
- **Cadence vs. areal coverage:** higher cadence requires more
  observing time per field, reducing the total area covered.
- **Filter set:** multi-band (griz) photometry enables
  classification; single-band surveys are cheaper but less
  informative.
- **Reference images:** deep reference images enable sensitive
  image subtraction but take time to build.

### 10.2 Image processing pipeline

Modern pipelines (e.g., ZTF's IPAC pipeline, LSST's Rubin
Science Pipeline) include:

1. **Instrument signature removal** — bias, dark, flat-field,
   fringe correction.
2. **Astrometric calibration** — matching detected sources to a
   reference catalog (e.g., Gaia DR3).
3. **Photometric calibration** — converting counts to flux using
   standard stars.
4. **Image subtraction** — using algorithms like ZOGY (Zackay,
   Ofek, Gal-Yam) or HOTPANTS.
5. **Source detection** — finding significant residuals.
6. **Machine-learned classification** — random forests, neural
   networks, or gradient-boosted trees trained on labeled
   examples to rank candidates.
7. **Alert generation** — packaging surviving candidates with
   metadata (position, magnitude, color, history) for
   distribution.

### 10.3 Follow-up strategy

Follow-up is the bottleneck of transient astronomy. Strategies
include:

- **Spectroscopic classification** — low-resolution spectra
  identify supernovae, TDEs, and other classes.
- **Multi-wavelength follow-up** — radio, X-ray, UV, IR, and
  gravitational-wave observations constrain the physics.
- **Targeted monitoring** — high-cadence photometry of interesting
  transients to measure detailed light curves.
- **Automated brokers** — systems like Lasair, ALeRCE, ANTARES,
  and Fink ingest alert streams, cross-match with catalogs, and
  provide classification scores to the community.

## 11. Instrumentation and Measurement

### 11.1 Major survey facilities

| Survey | Telescope | Field of view | Cadence | Depth (5σ) | Alerts/year |
|--------|-----------|---------------|---------|------------|-------------|
| ZTF | 48" Schmidt, Palomar | 47 deg² | ~2 days (public) | r ~ 20.5 | ~10⁶/night |
| ATLAS | 0.5m Wright-Sch | ~30 deg² ×2 | ~1 day | c ~ 19.5 | ~10⁵/night |
| PS1/3π | 1.8m Pan-STARRS | 7 deg² | 3–4 days | i ~ 23.3 | archival |
| PTF/iPTF | 48" Schmidt, Palomar | 7.8 deg² | 3–5 days | r ~ 20.6 | ~10⁴/night |
| ASAS-SN | 14–24 cm, global | ~20 deg² ×24 | ~1 day | V ~ 17 | ~10³/night |
| CRTS | 0.5–1.5m, global | ~2 deg² | hours–days | V ~ 19–21 | ~10⁴/night |
| LSST/Rubin | 8.4m, Cerro Pachón | 9.6 deg² | ~3 days | r ~ 24.5 | ~10⁷/night |

### 11.2 Detectors

Modern survey cameras use large-format CCD mosaics:

- **ZTF:** 16 CCDs of 6k×6k pixels, 47 deg² field of view.
- **LSST:** 189 CCDs of 4k×4k pixels, 3.2 gigapixels, 9.6 deg²
  field of view.
- **ATLAS:** two 10k×10k CCDs per unit, ~30 deg² field of view.

### 11.3 Calibration

Photometric calibration uses standard star fields (e.g., SDSS
Stripe 82, Pan-STARRS 1 Standard Stars) observed nightly. Astrometric
calibration uses Gaia DR3 as the reference frame, achieving
~10 mas precision for bright sources.

## 12. Theoretical Models

### 12.1 Transient rate predictions

Theoretical models predict transient rates based on stellar
population synthesis and explosion physics:

- **Supernova rates:** from initial mass function and stellar
  evolution models; core-collapse rate tracks star formation,
  Type Ia rate depends on delay-time distribution.
- **TDE rates:** from loss-cone dynamics in galactic nuclei;
  depends on black hole mass and stellar density.
- **Kilonova rates:** from binary neutron-star merger rates
  measured by LIGO/Virgo; ~10–100 Gpc⁻³ yr⁻¹.
- **Stellar flare rates:** from magnetic activity models and
  stellar rotation–activity relations.

### 12.2 Selection function modeling

The survey selection function is modeled by:

1. Injecting artificial sources with known properties into real
   images.
2. Running them through the detection pipeline.
3. Measuring the recovery rate as a function of magnitude,
   timescale, and color.
4. Correcting observed rates for incompleteness.

This is essential for deriving unbiased population statistics.

## 13. Important Discoveries

### 13.1 Cosmic acceleration (1998)

Two teams — the High-z Supernova Search Team (led by Brian
Schmidt, Adam Riess, and Saul Perlmutter) and the Supernova
Cosmology Project (led by Saul Perlmutter) — discovered that
Type Ia supernovae at z ~ 0.5 are fainter than expected in a
matter-only universe, implying accelerated expansion driven by
dark energy. This earned the 2011 Nobel Prize in Physics.
[DIRECTLY OBSERVED]

![Dark-energy equation of state w(z) (ΛCDM baseline w=−1)](assets/dark_energy.png) <!-- asset:astronomy_astrophysics_main-dark_energy.png -->

### 13.2 Kilonova GW170817 (2017)

The LIGO/Virgo detection of GW170817 (a binary neutron-star
merger) triggered a global follow-up campaign. The optical
transient AT2017gfo was discovered within hours and observed by
dozens of facilities across the electromagnetic spectrum. Its
light curve and spectra confirmed the kilonova model and
provided evidence for r-process nucleosynthesis. [DIRECTLY
OBSERVED]

### 13.3 Tidal disruption events

Optical surveys discovered the first thermal TDEs (e.g.,
PS1-10jh, discovered by Pan-STARRS in 2010) and have since
found hundreds more, revealing a diversity of TDE properties
that challenges simple models. [MULTI-OBSERVATION SUPPORTED]

### 13.4 Fast blue optical transients

Surveys like ZTF and ATLAS have discovered transients that do
not fit any known class — fast, blue, and luminous. Their
existence proves that the transient sky is richer than
supernovae + TDEs + kilonovae. [CONTESTED]

## 14. Major Scientific Contributors

- **Fritz Zwicky** — pioneered supernova searches and coined
  "supernova" and "neutron star."
- **Walter Baade** — classified supernovae into Type I and II.
- **Saul Perlmutter, Brian Schmidt, Adam Riess** — led the
  supernova cosmology projects that discovered cosmic
  acceleration.
- **Shrinivas Kulkarni** — led PTF/iPTF and ZTF; championed
  robotic transient surveys.
- **Frank Masci, Matthew Graham** — led ZTF data systems and
  image processing pipelines.
- **Mansi Kasliwal** — led ZTF time-domain science and
  multi-messenger follow-up.
- **Alex Filippenko** — pioneer of supernova spectroscopy and
  classification.
- **Maryam Modjaz** — supernova spectroscopy and progenitor
  studies.
- **Eran Ofek, Avishay Gal-Yam** — iPTF transient science.

## 15. Important Objects and Systems

- **Zwicky Transient Facility (ZTF)** — 47 deg² field of view,
  ~2-day cadence, ~1 million alerts per night.
- **Vera C. Rubin Observatory** — 8.4-m telescope with 3.2
  gigapixel camera, 10-year LSST survey, ~10 million alerts per
  night.
- **Asteroid Terrestrial-impact Last Alert System (ATLAS)** —
  two 0.5-m telescopes in Hawaii and South Africa, ~1-day
  cadence, designed for asteroid detection but transformative
  for transients.
- **Pan-STARRS1** — 1.8-m telescope with 1.4 gigapixel camera,
  3π survey covering the northern sky.
- **ASAS-SN** — global network of small telescopes, all-sky
  every ~1 day to V ~ 17.
- **Palomar Transient Factory (PTF/iPTF)** — precursor to ZTF,
  demonstrated the robotic survey model.
- **Catalina Real-Time Transient Survey (CRTS)** — three
  telescopes in Arizona, Chile, and Australia, high-cadence
  monitoring of the ecliptic and high-galactic-latitude sky.

## 16. Representative Case Studies

### 16.1 SN 2011fe (Type Ia)
- **Discovery:** Found by PTF within days of explosion in M101.
- **Significance:** The closest Type Ia supernova in decades,
  enabling detailed studies of the explosion physics and
  progenitor constraints.
- **Key result:** Early-time spectra showed no hydrogen, ruling
  out a red-giant companion; the explosion was a Chandrasekhar-mass
  white dwarf.

### 16.2 AT2018cow (fast blue optical transient)
- **Discovery:** Found by ATLAS in 2018, unusually blue and
  fast-evolving.
- **Significance:** One of the first "fast blue optical
  transients" — its origin is still debated (engine-driven
  explosion? shock breakout? white-dwarf merger?).
- **Key result:** X-ray and radio emission suggest a relativistic
  outflow; the transient was extremely luminous for its
  timescale.

### 16.3 SN 2018oh (Type Ia with early excess)
- **Discovery:** Found by ASAS-SN in M101.
- **Significance:** Showed an early excess emission in the first
  days, possibly from ejecta-companion interaction or nickel
  mixing.
- **Key result:** Provided evidence for a non-degenerate
  companion or sub-Chandrasekhar explosion.

### 16.4 AT2020neh (fast blue optical transient)
- **Discovery:** Found by ZTF in 2020.
- **Significance:** Another fast blue transient with a peak
  luminosity of ~10⁴³ erg/s and a rise time of ~2 days.
- **Key result:** Suggested a new class of engine-driven
  explosions or failed supernovae.

## 17. Current Research

- **Rubin LSST preparation:** The Rubin Science Pipeline is
  being tested on simulated data; the alert stream will begin
  in 2025 and will be the largest transient data stream ever.
- **Machine learning classification:** Neural networks and
  gradient-boosted trees are being trained to classify transients
  in real time, reducing the need for human vetting.
- **Multi-messenger coordination:** The Gravitational-wave
  Electromagnetic Counterpart program coordinates follow-up of
  GW triggers; similar efforts exist for neutrino and cosmic-ray
  alerts.
- **TDE demographics:** Surveys are building statistical samples
  of TDEs to constrain black hole demographics and accretion
  physics.
- **Fast transient searches:** High-cadence surveys (e.g., the
  Zwicky Transient Facility's 30-second cadence mode) are
  searching for minute-timescale transients.

## 18. Competing Theories

- **Type Ia supernova progenitors:** Single-degenerate
  (white dwarf + non-degenerate companion) vs.
  double-degenerate (white dwarf + white dwarf) channels;
  observations favor a mix, but the relative rates are uncertain.
- **Fast blue optical transients:** Engine-driven explosions
  (magnetar, black hole accretion) vs. shock breakout from
  extended envelopes vs. white-dwarf mergers vs. failed
  supernovae; no consensus yet.
- **TDE emission mechanisms:** Thermal emission from an
  accretion disk vs. non-thermal emission from a relativistic
  jet; both populations exist but their relative rates and
  physics are unclear.
- **Stellar flare physics:** Magnetic reconnection vs.
  Alfvén wave heating vs. coronal mass ejection heating; the
  relative importance is debated.

## 19. Uncertainties and Observational Limitations

- **Selection effects:** Surveys are flux-limited and
  cadence-limited; rare, fast, or faint transients are easily
  missed.
- **Classification completeness:** Many transients are
  discovered but never spectroscopically classified, especially
  at high redshift or in crowded fields.
- **Redshift measurement:** Most transients lack spectroscopic
  redshifts; photometric redshifts are less reliable.
- **Progenitor identification:** Direct progenitor detections
  are rare; most constraints come from pre-explosion imaging
  limits or circumstellar material signatures.
- **Follow-up bottleneck:** The number of interesting transients
  far exceeds available spectroscopic resources; triage is
  essential but introduces bias.
- **False positives:** Image subtraction artifacts, cosmic
  rays, and asteroids can mimic transients; machine learning
  reduces but does not eliminate false positives.

## 20. Unsolved Problems

- What is the physical origin of fast blue optical transients?
- What is the progenitor channel for Type Ia supernovae?
- How do TDE rates depend on black hole mass and galaxy type?
- What is the rate of exotic transients (e.g., pair-instability
  supernovae, macronovae, engine-driven explosions)?
- How do stellar flare rates and energies depend on stellar
  type, age, and rotation?
- Can machine learning classify transients accurately enough
  to replace spectroscopy for most events?

## 21. Interdisciplinary Relationships

Optical transient surveys connect to:

- **Time-series analysis** (`time_series_analysis.md`) —
  light-curve fitting, period finding, variability
  characterization.
- **Variability classification** (`variability_classification.md`)
  — automated classification of variable sources.
- **Transient detection algorithms** (`transient_detection_algorithms.md`)
  — image subtraction, machine learning, alert generation.
- **Real-time alert systems** (`real_time_alert_systems.md`) —
  alert brokers, follow-up coordination, multi-messenger alerts.
- **Supernova transients** (`supernova_transients.md`) —
  physics of supernova explosions.
- **Tidal disruption transients** (`tidal_disruption_transients.md`)
  — physics of TDEs.
- **Stellar flares** (`stellar_flares.md`) — physics of
  magnetic activity.
- **Gravitational waves** — multi-messenger follow-up of GW
  triggers.
- **Exoplanets** — transit surveys (Kepler, TESS) as a
  specialized transient survey.

## 22. Future Research Directions

- **Rubin LSST:** Will increase the transient discovery rate by
  an order of magnitude; will require new classification and
  follow-up strategies.
- **High-cadence surveys:** Minute-cadence surveys will probe
  fast transient physics and stellar flares.
- **Multi-messenger astronomy:** Coordinated follow-up of GW,
  neutrino, and cosmic-ray triggers will identify counterparts.
- **Machine learning:** Deep learning will improve transient
  classification, anomaly detection, and light-curve modeling.
- **Spectroscopic surveys:** Massive spectroscopic surveys
  (e.g., DESI, 4MOST) will provide redshifts for large transient
  samples.
- **Theoretical modeling:** Better models of explosion physics,
  radiative transfer, and selection effects will improve
  interpretation.

## 23. Comprehensive Synthesis

Optical transient surveys have revolutionized astronomy by
turning the sky into a monitored, dynamic system. From the
first photographic plate comparisons to the impending Rubin
LSST alert stream of ~10 million events per night, the field
has progressed through four generations of capability. The
surveys have discovered and characterized every major class of
explosive and variable event, from supernovae to tidal
disruption events to kilonovae to stellar flares. They have
enabled precision cosmology through Type Ia supernovae,
multi-messenger astronomy through kilonova follow-up, and the
discovery of new phenomena like fast blue optical transients.

The future belongs to even larger surveys (LSST), better
classification (machine learning), and coordinated
multi-messenger follow-up. The challenge is not just detection
but interpretation: with millions of alerts per night, the
bottleneck is spectroscopic follow-up and theoretical
understanding. Optical transient surveys are not just a tool
for discovery; they are a new way of doing astronomy —
unbiased, systematic, and statistical.

## 24. Bibliography

### Books and reviews

- Filippenko, A. V. 1997, "Optical Spectra of Supernovae,"
  ARA&A, 35, 309.
- Kulkarni, S. R. 2005, "Transient Astronomy," in *Astrophysics
  in the Next Decade*, eds. S. D. points, et al., Springer.
- Ofek, E. O. 2014, "Observational manifestations of neutron
  star mergers," in *Binary Neutron Star Mergers*, eds.
  M. Bailes & L. Lehner, Cambridge University Press.
- Smartt, S. J. 2009, "Progenitors of Core-Collapse
  Supernovae," ARA&A, 47, 63.
- Kasliwal, M. M. 2017, "Time-Domain Astronomy with the Zwicky
  Transient Facility," in *Handbook of Supernovae*, Springer.

### Original papers

- Perlmutter, S., et al. 1999, "Measurements of Ω and Λ from 42
  High-Redshift Supernovae," ApJ, 517, 565.
- Riess, A. G., et al. 1998, "Observational Evidence from
  Supernovae for an Accelerating Universe and a Cosmological
  Constant," AJ, 116, 1009.
- Bellm, E. C., et al. 2019, "The Zwicky Transient Facility:
  Data Processing, Products, and Archive," PASP, 131, 018002.
- Tonry, J. L., et al. 2018, "ATLAS: A High-Cadence All-Sky
  Survey System," PASP, 130, 064505.
- Chambers, K. C., et al. 2016, "The Pan-STARRS1 Surveys,"
  arXiv:1612.05560.
- Shappee, B. J., et al. 2014, "The Man behind the Curtain:
  X-Rays Drive the UV through NIR Variability in the 2013
  AGN Outburst in NGC 2617," ApJ, 788, 48.
- Metzger, B. D., et al. 2010, "Electromagnetic counterparts of
  compact object mergers powered by the radioactive decay of
  r-process nuclei," MNRAS, 406, 2650.
- Smartt, S. J., et al. 2017, "AT2017gfo: An Optical Transient
  Following the Neutron Star Merger Detected by LIGO/Virgo,"
  Nature, 551, 75.

### Catalogues and data releases

- ZTF alert stream (https://ztfweb.ipac.caltech.edu/alerts/).
- ATLAS alert stream (https://fallingstar-data.com/forcedphot/).
- Pan-STARRS1 Data Release 2.
- ASAS-SN supernova catalog (https://www.astronomy.ohio-state.edu/asassn/).
- CRTS transient catalog.
- Open Supernova Catalog (https://sne.space).
- LSST/Rubin alert stream (starting 2025).

## 25. Glossary

- **Transient survey:** a program that repeatedly images the sky
  to detect sources whose brightness changes.
- **Alert stream:** real-time notifications of new or variable
  sources.
- **Image subtraction:** the process of removing a reference
  image from a new image to isolate variable sources.
- **Cadence:** the time between observations of the same field.
- **Etendue:** the product of collecting area and field of view;
  measures survey speed.
- **Selection function:** the probability of detecting a
  transient of given properties.
- **Light curve:** the time series of flux or magnitude of a
  source.
- **Kilonova:** the optical/infrared transient from a
  neutron-star merger.
- **Tidal disruption event (TDE):** the transient from a star
  disrupted by a supermassive black hole.
- **Fast blue optical transient:** a class of transients with
  rapid rise and decline and very blue colors.
- **Microlensing:** gravitational lensing of a background star
  by a foreground object.
- **Supernova:** a catastrophic stellar explosion.
- **Cataclysmic variable:** a binary system with a white dwarf
  that undergoes outbursts.
- **Stellar flare:** a sudden brightening of a star due to
  magnetic activity.

## 26. Equation and Symbol Index

- m - M = 5 log10(D_L / 10 pc) — distance modulus.
- V(z) = (4π/3) D_C³(z) × f_sky — comoving survey volume.
- P_catch = 1 - exp(-Δt_trans / Δt_cad) — catch probability.
- N_det = R × V_survey × T × ε — detected transient count.
- σ_diff = sqrt(σ_ref² + σ_new² + σ_psf²) — difference image
  noise.
- FoM ≈ A_eff × Ω × η_det / (t_exp + t_overhead) — survey
  figure of merit.
- F(t) = F_peak × exp(-|t - t_peak| / τ) — exponential
  light-curve model.

## 27. Suggested Further Study

- Read Kulkarni (2005) for a classic overview of transient
  astronomy.
- Study the ZTF alert stream documentation and the ALeRCE
  broker for real-time classification.
- Analyze ZTF light curves of supernovae and TDEs.
- Compare with `time_series_analysis.md` for light-curve
  fitting methods.
- Cross-reference with `transient_detection_algorithms.md` for
  image subtraction and machine learning.
- Cross-reference with `real_time_alert_systems.md` for alert
  brokers and follow-up coordination.
- Read Smartt (2009) for supernova progenitor constraints.
- Study the LSST Science Book for the future of transient
  surveys.
