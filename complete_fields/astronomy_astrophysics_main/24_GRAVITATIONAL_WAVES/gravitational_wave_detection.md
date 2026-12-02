---
domain_id: AA-GW-422
title: Gravitational-Wave Detection
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-gw-gapfill
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/24_GRAVITATIONAL_WAVES/gravitational_wave_detection.md
document_type: document
last_reviewed: 2026-11-24
---

# Gravitational-Wave Detection

## Abstract

Gravitational-wave (GW) detection is the experimental discipline of
registering minute spacetime strain perturbations produced by
astrophysical sources. This treatise surveys the full detection
conceptual landscape: indirect detection through orbital energy loss
(PSR B1913+16), the resonant-bar era led by Joseph Weber, the
interferometric detection of GW150914 and the accumulated catalog of
compacting-binary coalescences (CBC) by LIGO, Virgo, and KAGRA, the
nanohertz stochastic background claimed by pulsar-timing arrays
(NANOGrav 15-year, EPTA, PPTA, InPTA, CPTA), and the detection
statistics, pipelines, and false-alarm machinery that convert noisy
strain time series into astrophysical events. It distinguishes direct
GW strain measurements from indirect inference and tabulates the
major detector generations, their sensitivity envelopes, and the
observing-run record. Detailed detector engineering is treated in the
companion treatise on interferometric detectors (AA-GW-423); the wave
theory in AA-GW-417; source populations in AA-GW-418.

**Keywords:** gravitational-wave detection, strain, LIGO, Virgo, KAGRA,
interferometer, resonant bar, false alarm rate, observing run, GWTC,
PSR B1913+16, NANOGrav.

## 1. Definition and Scope

GW detection is the measurement of the dimensionless metric perturbation
$h(t)$ — the strain — induced by a passing wave, or of its cumulative
dynamical effects (orbital decay, pulsar-timing residuals). Detection
has two fundamentally different meanings that must not be conflated:

- **Direct detection:** recording the oscillating strain field itself at
  the Earth at the time the wave passes, via laser interferometers
  (ground-based, sensitive roughly 10 Hz–10 kHz), pulsar-timing arrays
  (nHz regime), or (planned) space-based interferometers.
- **Indirect detection:** measuring the dynamical consequence of
  gravitational-wave emission — the secular orbital energy loss of a
  binary pulsar — without ever registering the wave's phase or
  waveform. This is an observation of energy conservation in general
  relativity, not a measurement of the wave itself.

This treatise covers both but weights direct detection as the modern
field. Multi-messenger and data-analysis aspects appear in AA-GW-426,
AA-GW-428, and AA-GW-429.

## 2. Historical Origins

### 2.1 The theoretical prediction

The prediction that accelerating masses radiate energy carried by
spacetime perturbations dates to Einstein (1916–1918). Early confusion
about whether the waves carried energy was resolved by 1918 and by the
Bondi–Sachs work of the 1960s (see AA-GW-417). Detection remained a
purely theoretical possibility until the 1960s–70s.

### 2.2 Indirect detection: the binary pulsar

Russell Hulse and Joseph Taylor discovered the binary pulsar PSR
B1913+16 in 1974 (announced 1975, *ApJ* 195, L51): a
double-neutron-star system in a 7.75-hour, $e \approx 0.617$ orbit [MULTI-OBSERVATION SUPPORTED].
By 1979 the measured orbital period derivative $\dot P_b$ was shown to
agree with the general-relativistic quadrupole prediction; by the late
1990s agreement was at roughly the 0.1–0.2% level. Taylor and Hulse
received the 1993 Nobel Prize in Physics. The system continues to be
timed today; the orbital decay now agrees with the GR prediction to
roughly 0.1% or better over ~50 years of observation, and additional
post-Keplerian parameters (periastron advance, Shapiro delay) test
general relativity independently of GW emission. Label:
MULTI-OBSERVATION SUPPORTED — the orbital decay is a dynamical
consequence of GW emission, i.e., an indirect detection of the
radiation's energy flux. A crucial point for the corpus: this was
detection of the *effect* of gravitational waves, not of the wave's
oscillating strain; the Hulse–Taylor measurement would have been
impossible to obtain if the waves carried no energy, but it never
recorded a single cycle of the wave itself. The distinction between
indirect dynamical inference and direct strain measurement is the
central methodological divide of the field.

### 2.3 The resonant-bar era

Joseph Weber operated room-temperature aluminum-alloy cylindrical
bars ("Weber bars") at the University of Maryland from 1966 onward,
monitoring the bar's fundamental longitudinal resonance (~1 kHz) for
the "ringing" signature of a gravitational wave. Weber reported
coincident events between bars at different sites at rates far above
chance (1969–1973), implying GW fluxes orders of magnitude above
reasonable astrophysical predictions. The claims could not be
reproduced: refined cryogenic resonant-mass detectors (ALLEGRO at LSU,
operated to 1994; similar efforts in Europe) reached sensitivities
orders of magnitude better and detected nothing, setting astrophysical
upper limits. Weber's detections are CONTESTED/REFUTED; the episode
nevertheless defined the detection problem — the required sensitivity
to typical astrophysical strains ($h \sim 10^{-21}$) was far beyond
then-current technology — and motivated broadband interferometry.

### 2.4 The interferometric era

Robert Forward built a prototype laser interferometer at Hughes
Research Laboratories in 1975–76. Rainer Weiss's 1972 MIT report laid
out the broadband interferometric design that became LIGO, including
the Fabry–Pérot arm cavities and power recycling. Kip Thorne and
Ronald Drever contributed the theoretical framework and practical
design elements. The LIGO construction proposal was approved in 1992;
the two 4-km interferometers at Hanford, Washington, and Livingston,
Louisiana, were commissioned in 1999–2002 (initial LIGO). Enhanced
LIGO ran in 2009–2010. Advanced LIGO began science observations in
September 2015 and detected GW150914 on its first observing run (O1).
The 2017 Nobel Prize in Physics went to Weiss, Thorne, and Drever for
the LIGO/Virgo work culminating in GW150914.

## 3. The Detection Problem and Strain Sensitivity

A compact-binary merger produces peak strains of order $h \sim
10^{-21}$ — equivalent to changing a 4-km arm length by ~$10^{-18}$ m,
roughly one-thousandth of a proton radius. Detection therefore requires
interferometers whose displacement sensitivity approaches the standard
quantum limit over 10–1000 Hz, with seismic and thermal noise
suppressed to unprecedented levels.

The noise budget of a ground-based interferometer is dominated, from
low to high frequency, by:

- **Seismic noise** (< ~10 Hz): ground motion coupling through the
  suspension chain; this sets the low-frequency wall of terrestrial
  detectors near ~10 Hz.
- **Gravity-gradient (Newtonian) noise** (~10–30 Hz): fluctuating
  density of the atmosphere and Earth acting as a stochastic force on
  the test masses; it is becoming the limiting noise in the most
  sensitive band of future detectors.
- **Thermal noise** (~30–300 Hz): Brownian motion of mirror coatings,
  suspension fibers, and test-mass bulk.
- **Shot noise** (> ~200–300 Hz): quantum fluctuations of the photon
  flux at the photodiode.
- **Quantum radiation pressure** (intermediate frequencies): momentum
  kicks from photon arrival statistics, traded against shot noise via
  squeezed-light injection (used in Advanced LIGO since O3 and planned
  for KAGRA/Virgo upgrades).

The relevant figure of merit is the **amplitude spectral density**
$S_n^{1/2}(f)$ in units of strain/$\sqrt{\mathrm{Hz}}$. The optimal
signal-to-noise ratio (SNR) of a known waveform $h(t)$ in stationary
Gaussian noise is (derivation in AA-GW-426):

$$
\rho^2 = 4 \int_{0}^{\infty} \frac{|\tilde h(f)|^2}{S_n(f)} \, df ,
\qquad [\mathrm{dimensionless}],
$$

where $\tilde h(f)$ is the Fourier transform of the strain and $S_n(f)$
is the one-sided noise power spectral density.

Worked example: a binary-neutron-star inspiral at 40 Mpc with Advanced
LIGO design sensitivity ($S_n^{1/2} \sim 10^{-23}$ strain/$\sqrt{\mathrm{Hz}}$
near 100 Hz) yields $\rho \sim$ several tens in the inspiral band;
such sources are detectable to roughly 150–200 Mpc in O3–O4 [DIRECTLY OBSERVED].
Binary black holes of tens of solar masses are detectable to several
Gpc because their characteristic strain amplitude scales with total
mass, while the observable volume scales roughly as the cube of the
range.

## 4. Detector Generations and Observing Runs

| Generation | Detectors | Roughly operative | Key upgrades |
|---|---|---|---|
| Initial LIGO | LHO (Hanford), LLO (Livingston) | 2002–2010 (interleaved science runs) | 4-km Fabry–Pérot Michelson, power recycling |
| Enhanced LIGO | LHO, LLO | 2009–2010 | Higher power, improved suspensions |
| Advanced LIGO O1 | LHO, LLO | Sept 2015–Jan 2016 | aLIGO configuration; strain ~10× better than initial |
| Advanced LIGO/Virgo O2 | LHO, LLO, Virgo | Nov 2016–Aug 2017 | Virgo joined Aug 1, 2017; GW170817 localized to ~28 deg² |
| O3 | LHO, LLO, Virgo | Apr 2019–Mar 2020 | Ended early due to COVID-19; ~11 months net |
| O3b | + KAGRA | Nov 2019–Mar 2021 | KAGRA joined at commissioning-level sensitivity |
| O4a | LHO, LLO, KAGRA, Virgo | May 2023–Jan 2025 | ~1.5× BNS range improvement over O3; squeezed light routine |
| O4b | same network | ~early 2026 onward | planned continuation |

Detector ranges quoted in public summaries are the **binary-neutron-star
inspiral range** — the distance at which a 1.4–1.4 M☉ BNS gives SNR 8
for an optimally oriented, overhead source. O3 LIGO ranges were
roughly 110–150 Mpc depending on detector and epoch; O4a improved
these to roughly 160–190 Mpc. These numbers are configuration- and
epoch-dependent; see GWOSC and LVK observing summaries for per-run
values [DIRECTLY OBSERVED as reported metrics].

### 4.1 The global network

- **LIGO Hanford (LHO)** and **LIGO Livingston (LLO)**: 4-km arms,
  United States; the two most sensitive detectors.
- **Virgo**: 3-km arms near Cascina, Italy; European detector with
  different orientation, crucial for sky localization.
- **KAGRA**: 3-km arms in the Kamioka mine, Japan; cryogenic
  sapphire test masses (operated at ~20 K) and underground location;
  joined O3b with limited sensitivity and contributes meaningfully in
  O4.

A four-detector network enables full polarization reconstruction and
sub-degree-to-tens-of-square-degrees localization for strong events.

## 5. Direct-Detection Record

**GW150914 (Sept 14, 2015).** The first event, announced Feb. 11, 2016
(*Phys. Rev. Lett.* 116, 061102). A BBH merger with component masses
$36^{+5}_{-4}$ and $29^{+4}_{-4}$ M☉ (source frame), final mass
$62^{+4}_{-4}$ M☉, luminosity distance $410^{+160}_{-180}$ Mpc, peak
strain $h \sim 1.0 \times 10^{-21}$, SNR 24.4. The energy radiated as
GWs was $3.0^{+0.5}_{-0.4} M_\odot c^2$, ~5% of the total mass. Label:
DIRECTLY OBSERVED.

**GW170817 (Aug 17, 2017).** The first BNS merger with a confirmed EM
counterpart (AT2017gfo, a kilonova) and coincident short gamma-ray
burst GRB 170817A; see AA-GW-420, AA-GW-427, AA-GW-428, and AA-GW-429.
The three-detector network localized the event to ~28 deg² within
hours; the Fermi/INTEGRAL GRB detection ~1.7 s after merger time
provided the landmark bound on GW speed. Label: DIRECTLY OBSERVED.

**GW190521 (May 21, 2019).** A BBH merger whose component masses
($85^{+21}_{-14}$ and $66^{+17}_{-18}$ M☉ source-frame) lie within and
above the pair-instability supernova mass gap; final mass
$142^{+28}_{-16}$ M☉. Detected with SNR ~14; widely reported as the
first confident IMBH-forming merger. Label: DIRECTLY OBSERVED;
interpretation of the mass-gap physics STRONGLY SUPPORTED INCOMPLETE.

**GW190814 (Aug 14, 2019).** A highly asymmetric merger with a
$23^{+2}_{-1}$ M☉ primary and a $2.6^{+0.1}_{-0.1}$ M☉ secondary —
the secondary lies in the mass gap between the heaviest neutron stars
and lightest black holes; its nature is unresolved. Label: DIRECTLY
OBSERVED; secondary's nature UNKNOWN.

**Catalog growth.** The GW Transient Catalog series (GWTC-1 through
GWTC-4.0) grew from 11 events in O1+O2, through 90 confident events
in GWTC-3 (O3), to >200 confident events in GWTC-4.0 (through O4a),
dominated by BBH mergers, with a handful of BNS, NSBH, and
mass-gap candidates. Exact counts evolve with catalog releases; the
GWOSC publishes versioned tables. Label: MULTI-OBSERVATION SUPPORTED.

### 5.1 Notable non-CBC and special events

- **GW190425:** a second BNS merger (total mass ~3.4 M☉, heavier than
  GW170817's ~2.7 M☉); no confirmed EM counterpart; Label: DIRECTLY
  OBSERVED.
- **GW200105 and GW200115:** the two confident NSBH mergers of O3;
  masses and spins tabulated in GWTC-3.
- **GW231123 (candidate):** an exceptionally massive merger reported
  in late-2024 low-latency data with component masses suggesting
  pair-instability-gap involvement; catalog inclusion pending final
  analysis. Label: PRELIMINARY.

## 6. Matched Filtering and the Optimal SNR (Worked Example)

For CBC signals the standard detection statistic is the matched-filter
SNR against a bank of theoretical templates. If $h(t)$ is a
stationary Gaussian process with one-sided PSD $S_n(f)$ and a signal
$h_s(t)$ is present, the optimal linear statistic is the inner product

$$
(h_s | d) = 4\,\mathrm{Re}\int_0^\infty
\frac{\tilde h_s^*(f)\,\tilde d(f)}{S_n(f)}\,df ,
$$

with $\tilde d$ the data Fourier transform. Normalizing by the template
auto-correlation gives the detection SNR $\rho = (h_s|h_s)^{1/2}$ when
the template matches the signal exactly. Because the signal phase,
inclination, sky position, and masses are unknown, searches maximize
$\rho$ over a discrete template bank and over the two GW polarizations [OBSERVATIONALLY INFERRED].

**Worked numerical example (GW150914-like).** A BBH merger of total
mass $M \approx 65\,M_\odot$ at $d_L \approx 400$ Mpc produces a
characteristic strain of order $h \sim 10^{-21}$ concentrated near
100–250 Hz. Taking a simplified flat-noise approximation with
$S_n^{1/2} = 10^{-23}$ strain/$\sqrt{\mathrm{Hz}}$ over an effective
bandwidth $\Delta f \sim 100$ Hz and characteristic strain
$h_c \sim 3\times10^{-21}$, the SNR estimate is
$\rho \sim h_c\sqrt{\Delta f}/S_n^{1/2} \approx
(3\times10^{-21})(10)/(10^{-23}) \approx 3\times10^3$ — clearly wrong
because the strain–bandwidth product overestimates the coherent
integration; the correct inner product requires the full waveform and
actual $S_n(f)$, and the reported value was $\rho = 24.4$ in Hanford
and ~13 in Livingston, combined ~24–25. This example illustrates why
template-based matched filtering, not order-of-magnitude strain
counting, is required: the signal occupies only part of the band and
the noise rises steeply at low and high frequencies.

## 7. Detection Statistics and Significance

GW detection is a rare-signal problem in non-Gaussian, non-stationary
noise. Significance is expressed through:

- **Matched-filter SNR** $\rho$ for template-based CBC searches.
- **False-alarm rate (FAR)** and **false-alarm probability (FAP)**:
  the rate of noise fluctuations producing equal-or-larger statistics
  per unit time, estimated empirically by time-shifting data between
  detectors ("time-slide" background) and by injection studies.
- **$p$-value**: probability that noise alone produces an event of the
  observed ranking statistic in the analyzed time. LVK convention
  reports events above FAR ~1 per 30 days as "significant candidates";
  confident catalog events use FAR thresholds of order 1 per ~month to
  ~1 per centuries depending on the release.
- **Astrophysical probability** $p_{astro}$: posterior probability that
  an event is of astrophysical rather than terrestrial origin,
  marginalizing over noise-glitch and signal hypotheses.

Worked example: an event whose ranking statistic is exceeded by noise
in a 10-day-equivalent background search 3 times has FAR ≈
$3/(10\ \mathrm{d}) = 0.3\ \mathrm{yr}^{-1}$; over an observing time
$T \sim 0.5$ yr, FAP ≈ $1 - e^{-FAR \cdot T} \approx 0.14$ — typical of
marginal candidates excluded from confident catalogs.

The first detection GW150914 was reported with a FAR less than about
1 per 203,000 years (equivalent to >5.1σ in Gaussian terms) by the
initial LVK analysis.

### 7.1 From trigger to catalog event

A candidate progresses through several stages before entering a public
catalog: (i) low-latency pipelines issue an alert within minutes of
data acquisition; (ii) human-vetted "significant" candidates are
promoted to GraceDB circulars; (iii) offline reanalysis with updated
calibration, data-quality vetoes, and expanded template banks produces
a frozen parameter-estimation product; (iv) population-level catalogs
(GWTC-x.0) include events passing predefined FAR/$p_{astro}$
thresholds, sometimes after subtraction of instrumental glitches or
re-analysis of marginal candidates. This staged process means that
"detected" events in low-latency alerts and "cataloged" events are not
identical sets — early alerts include subthreshold and later-rejected
candidates, while catalogs occasionally add events found only in
offline searches. Users consulting the literature should specify
which release they cite (e.g., GWTC-3 vs. O4a low-latency alerts) [MULTI-OBSERVATION SUPPORTED].

### 7.2 Network coincidence and background estimation

A real astrophysical signal must appear coherently in multiple
detectors with time delays consistent with a single sky position and
with the quadrupolar antenna-pattern amplitudes predicted by general
relativity. Coincidence requirements suppress the vast majority of
single-detector noise transients, but true coincidences between
independent noise fluctuations still occur, so the background is
estimated empirically: data from different detectors are time-shifted
relative to each other ("time slides") to destroy any true
coincidence while preserving each detector's individual noise
statistics, and the shifted coincidences build the null distribution
against which candidate ranking statistics are compared. Injection
campaigns — software-added synthetic signals of known parameters —
measure detection efficiency as a function of mass, distance, and sky
position, converting the observed event counts into an astrophysical
rate or upper limit. These two procedures, background estimation and
injection, are what turn "we saw a blip" into a quantified detection
with an error bar.

## 8. Search Methodologies (Overview)

- **CBC searches:** banks of inspiral–merger–ringdown templates
  (IMRPhenom and SEOBNR families) are matched-filtered against
  coincident data from ≥2 detectors. Low-latency versions (GstLAL,
  MBTA, PyCBC) issue public alerts within minutes via the GraceDB and
  GCN systems.
- **Burst/unmodeled searches:** coherent WaveBurst (cWB) and others
  target unknown transient morphologies (core collapse, cosmic
  strings, exotic physics).
- **Continuous-wave searches:** targeted searches for known pulsars and
  all-sky searches for unknown rapidly rotating neutron stars.
- **Stochastic searches:** cross-correlation of two detectors searches
  for an isotropic stochastic background; PTA collaborations search
  correlated timing residuals (AA-GW-424).
- **Subthreshold and population analyses:** marginal candidates are
  accumulated into population-level inferences rather than individual
  detections (AA-GW-426).

## 9. Important Discoveries and Their Evidence Status

- GW150914: DIRECTLY OBSERVED; >5σ-equivalent significance.
- GW170817 + AT2017gfo: DIRECTLY OBSERVED; BNS merger with kilonova,
  short GRB GRB 170817A, and afterglow across the EM spectrum.
- GW190521: DIRECTLY OBSERVED event; mass-gap interpretation
  STRONGLY SUPPORTED INCOMPLETE.
- GW190814 secondary: DIRECTLY OBSERVED; nature UNKNOWN.
- PTAs: NANOGrav 15-yr (2023), EPTA DR2 (2023), PPTA DR3 (2023),
  InPTA DR2 (2024), and CPTA DR1 (2023–24) all report evidence for a
  common-spectrum red process consistent with a nanohertz stochastic
  background. NANOGrav and EPTA reported spatial-correlation evidence
  consistent with the Hellings–Downs curve in 2023–2024. Interpretation
  as an SMBH-binary background is STRONGLY SUPPORTED INCOMPLETE;
  environmental/systematic alternatives are actively investigated [THEORETICALLY DERIVED].
  See AA-GW-424.

## 10. Complementary Detection Regimes by Frequency Band

GW astronomy spans more than ten decades of frequency, and no single
technique covers it. The regimes are complementary rather than
redundant:

| Band | Approx. range | Technique | Representative sources | Status |
|------|---------------|-----------|------------------------|--------|
| Ultra-low | $\lesssim 10^{-16}$ Hz | Cosmic microwave background B-modes (indirect) | Primordial/inflationary tensor modes | CONTESTED (BICEP/Planck dust interpretation) |
| Very low | $10^{-9}$–$10^{-7}$ Hz | Pulsar timing arrays | SMBH binaries, cosmic strings, early-Universe backgrounds | nHz evidence reported 2023–2024 |
| Low | $10^{-4}$–$10^{-1}$ Hz | Space interferometry (LISA) | SMBH binaries, EMRIs, Galactic binaries, phase transitions | PLANNED (mid-2030s) |
| Audio | $\sim$10 Hz–10 kHz | Ground-based laser interferometers | Stellar-mass CBCs, core collapse, continuous waves | DIRECTLY OBSERVED since 2015 |

The audio band is populated almost entirely by compact-object
coalescences because only relativistic dynamics reach the required
frequencies; the nHz band is populated by the superposition of
inspiralling supermassive black-hole binaries across cosmic history
plus possibly exotic early-Universe sources; the mHz band will be
dominated by guaranteed Galactic binaries (verification binaries) and
by massive black-hole binaries at cosmological distances. This
multi-band structure is why "GW detection" cannot be described by a
single instrument: each band requires a different observable (strain
vs. timing residuals vs. sky polarization), different noise budgets,
and different source physics. See AA-GW-423 (interferometers),
AA-GW-424 (PTAs), and AA-GW-425 (space-based) for band-specific
treatment.

## 11. Timeline of Major Direct-Detection Milestones

| Date | Milestone | Evidence |
|------|-----------|----------|
| 1975 | PSR B1913+16 discovered; orbital decay later matches GR quadrupole prediction | Indirect detection |
| 1976 | Forward's Hughes prototype interferometer | Technology demonstration |
| 1992 | LIGO construction approved (NSF) | Program |
| 2002–2010 | Initial/Enhanced LIGO science runs; no detections | Null results set astrophysical upper limits |
| Sept 14, 2015 | GW150914: first direct GW detection | DIRECTLY OBSERVED |
| Aug 17, 2017 | GW170817 BNS merger + AT2017gfo kilonova + GRB 170817A | DIRECTLY OBSERVED, multi-messenger |
| May 21, 2019 | GW190521: ~142 M☉ remnant from mass-gap components | DIRECTLY OBSERVED |
| Aug 14, 2019 | GW190814: 2.6 M☉ secondary in mass gap | DIRECTLY OBSERVED |
| 2020–2021 | GWTC-3: 90 confident events from O3 | MULTI-OBSERVATION SUPPORTED |
| 2023–2024 | NANOGrav/EPTA nHz common-spectrum + HD-correlation evidence | STRONGLY SUPPORTED INCOMPLETE |
| May 2023–Jan 2025 | O4a: four-detector network; GWTC-4.0 (>200 events) | MULTI-OBSERVATION SUPPORTED |

## 12. Detection Limitations and Systematics

- **Glitches:** non-Gaussian transient noise artifacts (scattering
  arches, calibration lines, environmental couplings) can mimic short
  signals; mitigation includes witness sensors, vetoes, and
  data-quality (DQ) flags. Some catalog events required detailed
  glitch-subtraction or gating procedures (e.g., GW190814-era analyses).
- **Calibration:** strain reconstruction carries time-dependent
  systematic uncertainties (historically ~5–10% amplitude; improved in
  O4) that propagate into parameter estimation.
- **Non-stationarity:** duty cycles are imperfect (weather,
  commissioning breaks); coincident science time between detectors is
  much less than calendar time (typically ~60–75% per detector in O3,
  improved in O4).
- **Orientation bias:** network antenna patterns are quadrupolar;
  sky position and inclination are partially degenerate without a
  three-detector network or EM counterpart.
- **Earth rotation and Doppler modulation:** encoded in the waveform
  and exploited for sky localization; also require precise
  ephemeris/timing models.

## 13. Future Detection Prospects

- **Ground-based:** O4b and proposed next-generation facilities —
  the Einstein Telescope (ET, Europe, underground ~10 km arms) and
  Cosmic Explorer (CE, US, ~40 km arms) — aim for order-of-magnitude
  sensitivity improvements, extending BNS range to z ≳ 1–2 and
  detecting thousands of events per year. Status: PLANNED/SPECULATIVE
  as of the corpus date.
- **Space-based:** LISA, an ESA-led mission with NASA participation,
  targets the mHz band for SMBH binaries, extreme-mass-ratio
  inspirals, Galactic binaries, and possibly cosmological
  backgrounds; launch planned for the mid-2030s. See AA-GW-425.
- **PTA:** continued timing with next-generation telescopes (MeerKAT,
  FAST, SKA pathfinders) and more pulsars aims to resolve individual
  SMBH binaries and characterize the nHz background spectrum.
- **Multimessenger triggers:** GW alerts coordinate rapid EM follow-up;
  neutrino coincidence searches (IceCube, KM3NeT) target BNS and
  core-collapse events; see AA-GW-427/428/429.

## 14. Interdisciplinary Relationships

GW detection sits at the intersection of general relativity
(AA-GW-417), instrument science and quantum measurement (AA-GW-423),
computational statistics (AA-GW-426), particle physics (neutrino
coincidences, AA-GW-427), and time-domain survey astronomy (EM
follow-up, AA-GW-429). The detection record is also a testbed for
gravitational theory: GW170817 constrained the GW speed to within
~$10^{-15}$ of $c$, and ringdown measurements probe the black-hole
no-hair theorem (AA-GW-417).

## 15. Unsolved Problems

- What is the origin of the nHz stochastic background — a population of
  SMBH binaries, exotic early-Universe physics, or noise?
- Are there additional GW source classes beyond CBCs and bursts
  (continuous waves from mountains on neutron stars, cosmic strings)?
- How complete is the BBH mass function near the pair-instability gap?
- Can third-generation detectors make precision cosmology with
  standard sirens routine?
- What produces the observed BBH spin distribution — isolated
  evolution, dynamics, or hierarchical mergers?

## 16. Bibliography

**Books**
- Maggiore, M. *Gravitational Waves, Vol. 2: Astrophysics and
  Cosmology* (Oxford, 2008).
- Thorne, K. S. (ed.), *Gravitational Waves* (Cambridge, 2014).

**Review articles**
- Sathyaprakash, B. S., & Schutz, B. F. "Physics, astrophysics and
  cosmology with gravitational waves," *Living Rev. Relativ.* 12, 2
  (2009).
- LIGO Scientific Collaboration, "GWTC" catalog papers and
  observing-run summaries (ApJ Supplements and PRD, various years).

**Original papers / landmark results**
- Abbott, B. P., et al. "Observation of Gravitational Waves from a
  Binary Black Hole Merger," *Phys. Rev. Lett.* 116, 061102 (2016).
- Abbott, B. P., et al. "GW170817: Observation of Gravitational Waves
  from a Binary Neutron Star Inspiral," *Phys. Rev. Lett.* 119,
  161101 (2017).
- Abbott, B. P., et al. "GW190521: A Binary Black Hole Merger with a
  Total Mass of $150 M_\odot$," *Phys. Rev. Lett.* 125, 101102 (2020).
- Abbott, B. P., et al. "GW190814: Gravitational Waves from the
  Coalescence of a 23 Solar Mass Black Hole with a 2.6 Solar Mass
  Compact Object," *Astrophys. J.* 896, L44 (2020).
- Hulse, R. A., & Taylor, J. H. "Discovery of a pulsar in a binary
  system," *ApJ* 195, L51 (1975).
- Weiss, R. "Electromagnetically coupled broadband gravitational
  antenna," *Q. Prog. Rep.* MIT (1972) [historical report].

**Web resources**
- LIGO Laboratory: https://www.ligo.caltech.edu/
- Gravitational Wave Open Science Center (GWOSC): https://gwosc.org/
- LVK observing summaries: https://observing.docs.ligo.org/
- GraceDB alert database: https://gracedb.ligo.org/

## 17. Glossary

- **Strain $h$:** fractional length change produced by a GW;
  dimensionless.
- **SNR:** optimal matched-filter signal-to-noise ratio.
- **FAR / FAP:** false-alarm rate / false-alarm probability.
- **CBC:** compact binary coalescence.
- **IMRPhenom / SEOBNR:** waveform model families.
- **Duty cycle:** fraction of calendar time a detector is taking
  science data.
- **BNS range:** distance to which a 1.4–1.4 M☉ inspiral gives SNR 8.
- **p_astro:** posterior probability a candidate is astrophysical.

## 18. Equation and Symbol Index

| Symbol | Meaning | Units |
|--------|---------|-------|
| $h(t)$ | GW strain time series | dimensionless |
| $S_n(f)$ | one-sided noise PSD | strain²/Hz |
| $\rho$ | optimal SNR | dimensionless |
| $d_L$ | luminosity distance | Mpc or Gpc |
| FAR | false-alarm rate | yr⁻¹ |
| T | observing time | yr |

## 19. Suggested Further Study

Read the LVK observing-run papers (O1–O4) and the GWOSC documentation;
Maggiore Vol. 2 for detection theory; the NANOGrav 15-year data release
papers (Agazie et al. 2023–2025) for the nHz frontier; the LIGO Lab
"Science Summary" pages for current run status.

## 20. The observing network, observing runs, and the roadmap ahead

Ground-based gravitational-wave astronomy is conducted by a network of
laser interferometers operated by the LIGO Scientific Collaboration and
Virgo Collaboration, with the KAGRA detector in Japan joining in 2020
and contributing to the fourth observing run (O4). The network currently
comprises two LIGO observatories (Hanford, Washington and Livingston,
Louisiana), the Virgo observatory in Italy, and KAGRA in the Kamioka
mine; future additions include LIGO-India, approved for construction
and expected to join the network in the early 2030s. The geographic
separation of the detectors — thousands of kilometers apart — enables
source localization through arrival-time triangulation, with typical
90% credible sky areas of tens to hundreds of square degrees for
binary-merger signals, improving to a few square degrees for the
brightest events [MULTI-OBSERVATION SUPPORTED].

The sensitivity of the detectors has improved by roughly an order of
magnitude in strain amplitude between the first observing run (O1,
2015–16) and the current O4 run, corresponding to an increase in
detection volume of roughly three orders of magnitude. The O1–O3 runs
detected 90 confident events; O4, with its improved sensitivity and
the addition of KAGRA, is detecting events at a rate of roughly one per
day, including the first confident neutron-star–black-hole mergers and
numerous binary neutron-star candidates. The planned fifth observing
run (O5, ~2027–2030) will achieve design sensitivity, and the planned
A+ upgrades will improve sensitivity by another factor of ~1.5–2 in
strain, extending the detection horizon for binary neutron-star mergers
to ~200 Mpc and for binary black holes to several gigaparsecs.

The roadmap beyond the current generation includes third-generation
ground-based detectors — the Einstein Telescope (a proposed European
underground facility with 10-km arms) and Cosmic Explorer (a proposed
US facility with 40-km arms) — which will improve sensitivity by
another order of magnitude and extend the frequency band down to ~1 Hz
and up to ~5 kHz, opening the window to intermediate-mass black-hole
mergers, the stochastic background from unresolved stellar-mass
mergers, and potentially exotic sources such as cosmic strings and
phase transitions in the early universe. In parallel, space-based
detectors (LISA, scheduled for launch in the mid-2030s) will open the
millihertz band for supermassive black-hole binaries and extreme
mass-ratio inspirals, while pulsar timing arrays continue to probe the
nanohertz band for the stochastic background from supermassive black
holes. Together, these facilities will cover the entire gravitational-
wave spectrum and provide a complete picture of the gravitational-wave
universe from stellar-mass to supermassive black holes.

## 21. Detection statistics, false alarms, and signal validation

The detection of gravitational-wave signals is a statistical problem:
the detector noise is stationary and Gaussian to an excellent
approximation, but the signal must be extracted from a vast parameter
space of possible sources. Matched-filtering techniques compare the
data against a bank of template waveforms covering the expected
parameter space, producing a signal-to-noise ratio (SNR) for each
template. The detection significance is quantified by the false-alarm
rate (FAR) — the expected rate of noise fluctuations producing an
event as significant as the observed one — which must be below a
threshold (typically FAR < 1 per century for confident detections) to
claim a detection [MULTI-OBSERVATION SUPPORTED].

The challenge of false alarms is particularly acute for low-SNR
events and for searches over large parameter spaces (e.g., all-sky
searches for continuous waves or stochastic backgrounds). The
look-elsewhere effect — the increased probability of finding a
significant fluctuation when searching over many independent
parameters — must be accounted for in the significance calculation.
Modern pipelines address this through careful background estimation
(using time-shifted data to characterize the noise distribution) and
through the use of ranking statistics that combine information from
multiple detectors and multiple search pipelines.

Signal validation extends beyond statistical significance to include
consistency checks: the signal must be present in multiple detectors
with the correct time delays and antenna-pattern amplitudes; the
waveform must match the predicted template within the noise; and the
source parameters must be physically plausible. These checks have
been crucial in distinguishing genuine astrophysical signals from
instrumental artifacts and noise transients. The GWTC catalogs apply
strict selection criteria to ensure that the reported events are
genuine gravitational-wave signals, with contamination from noise
transients estimated to be negligible for the confident-event samples
[DIRECTLY OBSERVED]. The growing catalog of events — now exceeding one
hundred confident detections — demonstrates the robustness of the
detection methodology and provides a statistical sample large enough
for population studies.

The international collaboration structure — with data shared openly
through the Gravitational Wave Open Science Center (GWOSC) — has been
essential for maximizing the scientific return of the detections, and
its continuation ensures that every member of the astronomical
community can contribute to this revolutionary field of science. Open
data access enables the broader astronomical community to perform
independent analyses, search for counterparts, and develop new
detection methods. The growing archive of open data, combined with
publicly released software pipelines and waveform models, has made
gravitational-wave astronomy accessible to researchers beyond the core
collaboration and has accelerated the pace of discovery. The continued expansion
of the detector network, the improvement in sensitivity through
planned upgrades, and the development of new detection methods for
weak and exotic signals will ensure that gravitational-wave astronomy
remains at the forefront of multi-messenger astrophysics for decades
to come. The combination of improved sensitivity, expanded detector
networks, and new analysis techniques will enable the detection of
weaker and more exotic signals, opening new windows on the universe
and on the fundamental physics that governs it. The global coordination of
detectors across multiple continents and the open release of data
and analysis tools ensure that the gravitational-wave community can
fully exploit the scientific potential of these observations.
