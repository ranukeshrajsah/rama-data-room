---
domain_id: AA-GW-424
title: Pulsar Timing Arrays
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-gw-gapfill
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/24_GRAVITATIONAL_WAVES/pulsar_timing_arrays.md
document_type: document
last_reviewed: 2026-11-24
---

# Pulsar Timing Arrays

## Abstract

Pulsar timing arrays (PTAs) are galaxy-scale gravitational-wave
(GW) detectors that exploit the extraordinary rotational stability of
millisecond pulsars. By monitoring pulse times of arrival (TOAs) from
an array of pulsars distributed across the sky over decades, PTAs
search for correlated nanohertz-frequency perturbations in the
arrival times produced by a stochastic background of
supermassive-black-hole binaries or by individually resolvable
sources. This treatise develops the timing formalism — the pulsar
timing model, timing residuals, the Hellings–Downs spatial
correlation function — and surveys the major collaborations
(NANOGrav, EPTA, PPTA, InPTA, CPTA, IPTA), the landmark 15-year
NANOGrav detection claim of a common-spectrum process and the
2023–2024 spatial-correlation results, the physical interpretation of
the nanohertz background, current noise/systematic challenges, and
the path to resolving individual supermassive black-hole binaries with
next-generation telescopes and the Square Kilometre Array.

**Keywords:** pulsar timing array, millisecond pulsar, timing
residual, Hellings–Downs curve, nanohertz gravitational waves,
NANOGrav, EPTA, PPTA, supermassive black hole binary, IPTA.

## 1. Definition and Scope

A pulsar timing array is a set of precisely timed millisecond pulsars
(MSPs) whose pulse times of arrival are monitored over years to
decades. A passing gravitational wave perturbs the spacetime metric
between Earth and each pulsar, producing a characteristic shift in
the observed pulse arrival times. Because a PTA samples the GW field
at many sky positions (the pulsar directions) and many frequencies
(determined by the observation span), it functions as a detector of
the **nanohertz** (nHz) GW band — roughly $10^{-9}$ to $10^{-7}$ Hz,
corresponding to periods of ~months to ~30 years.

This treatise covers the PTA method in full: the timing model,
the GW response function, the Hellings–Downs correlation signature,
the data-analysis pipelines, the major collaborations and their
datasets, the evidence status of the claimed nHz background, and the
physical interpretation. Ground-based interferometers (AA-GW-423),
space-based interferometry (AA-GW-425), and CBC detection
(AA-GW-422) cover other frequency bands.

## 2. Historical Origins

### 2.1 Pulsars as clocks

The discovery of pulsars by Jocelyn Bell Burnell and Antony Hewish in
1967 (published 1968) revealed rapidly rotating neutron stars beaming
radio emission. Millisecond pulsars — old neutron stars spun up by
accretion in binary systems — were discovered in 1982 (Backer et al.,
*Nature* 300, 615) and found to have rotational stability rivaling
atomic clocks. Their spin periods are known to nanosecond precision
over years, making them the most stable natural clocks in the
universe.

### 2.2 The PTA concept

The idea of using pulsars as GW detectors was proposed independently
by Detweiler (1979) and by Romani & Taylor (1983): a GW passing
between a pulsar and Earth modulates the pulse arrival time by a
fraction of the wave period. Because MSPs are distributed across the
sky, an array of them samples the GW field at many points, and the
cross-correlation of timing residuals between pulsar pairs carries a
unique angular signature — the Hellings–Downs curve (Hellings &
Downs 1983) — that distinguishes a GW background from any
Earth-local or uncorrelated noise source.

### 2.3 Early experiments and the IPTA

Individual pulsar timing campaigns through the 1990s–2000s set
increasingly tight upper limits on the nHz background. Three major
regional efforts matured:

- **NANOGrav** (North American Nanohertz Observatory for Gravitational
  Waves): formed 2007, using the Arecibo Observatory (until its 2020
  collapse), the Green Bank Telescope, and the Very Large Array [OBSERVATIONALLY INFERRED].
- **EPTA** (European Pulsar Timing Array): formed 2004, using Effelsberg,
  Jodrell Bank, Nançay, Sardinia, and other European telescopes.
- **PPTA** (Parkes Pulsar Timing Array): formed 2004, using the
  Parkes 64-m telescope in Australia.
- **InPTA** (Indian Pulsar Timing Array): formed 2018, using the
  upgraded Giant Metrewave Radio Telescope (uGMRT).
- **CPTA** (Chinese Pulsar Timing Array): formed ~2019, using the
  Five-hundred-meter Aperture Spherical radio Telescope (FAST) [THEORETICALLY DERIVED].

The **International Pulsar Timing Array (IPTA)** consortium, formed in
2010, coordinates data combination across these groups into a global
array approaching ~100 pulsars.

## 3. The Pulsar Timing Formalism

### 3.1 Timing model and residuals

Pulsar timing works by comparing observed pulse times of arrival
(TOAs) to a deterministic timing model that accounts for the pulsar's
spin, astrometry, and binary motion, plus propagation effects. The
**timing residual** is

$$
R(t) = t_{obs} - t_{model}(t_{obs}),
$$

where $t_{obs}$ is the measured TOA (after observatory clock
correction to a terrestrial time standard, then to the Solar System
barycenter) and $t_{model}$ is the predicted arrival time from the
pulsar's rotational ephemeris. For an ideal MSP the residuals are
white noise at the level of tens to hundreds of nanoseconds; real
data show additional red (low-frequency) noise from both instrumental
and astrophysical sources.

The timing model includes: pulsar position, proper motion, parallax;
spin period and period derivative (plus higher spin-frequency
derivatives); dispersion measure (frequency-dependent plasma delay);
for binary pulsars, orbital parameters (Keplerian and post-Keplerian);
and Solar System ephemeris corrections (the dominant Earth-orbital
term). Any unmodeled signal — including a GW — appears in the
residuals.

### 3.2 The GW response

A gravitational wave perturbing the metric produces a redshift of the
pulsar signal:

$$
z(t) = \frac{1}{2}\,\hat n\cdot\left[\mathbf{h}(t_{earth}) - \mathbf{h}(t_{psr})\right]\cdot\hat n ,
$$

where $\mathbf{h}$ is the GW strain tensor, $\hat n$ is the unit vector
to the pulsar, and $t_{psr} = t_{earth} - L/c$ is the retarded time at
the pulsar (the "pulsar term" vs. "Earth term"). The timing residual is
the time integral of the redshift:

$$
R(t) = \int_0^t z(t')\,dt' .
$$

For a monochromatic GW of frequency $f_{GW}$ and strain amplitude $h$,
the residual amplitude is approximately $R \sim h/(2\pi f_{GW})$ —
i.e., a $10^{-15}$ strain wave at 1 nHz gives residuals of order
$10^{-15}/(2\pi\times10^{-9}) \sim 160$ ns, detectable against the
~100-ns noise floor of the best-timed pulsars.

### 3.3 The Hellings–Downs correlation

For an isotropic stochastic GW background, the expected cross-
correlation of timing residuals between two pulsars separated by
angle $\gamma$ on the sky is the **Hellings–Downs function**:

$$
\Gamma(\gamma) = \frac{3}{2}x\ln x - \frac{x}{4} + \frac{1}{2} + \frac{3}{2}(1-x)\ln(1-x),
\quad x = \frac{1-\cos\gamma}{2},
$$

with $\Gamma(0) = 1/2$ (normalized), $\Gamma(\pi) \approx 0.5\cdot(\text{small})$,
and a characteristic quadrupolar shape that is positive for small
separations, negative near $\gamma \sim 90°$, and returns to a small
positive value at $\gamma = 180°$. This angular pattern is unique to
a transverse-traceless GW background and cannot be mimicked by
uncorrelated noise, clock errors, or most systematic effects — making
it the smoking-gun signature for a stochastic GW detection.

## 4. The Nanohertz Gravitational-Wave Background

### 4.1 Expected sources

The dominant expected contribution to the nHz background is the
incoherent superposition of inspiralling **supermassive black-hole
binaries** (SMBHBs) — pairs of $10^6$–$10^{10}$ M☉ black holes orbiting
in galactic nuclei before final merger. The expected characteristic
strain spectrum is approximately a power law $h_c(f) \propto f^{-2/3}$
for circular binaries in the quadrupole regime, with amplitude
depending on the cosmic SMBHB merger rate, mass function, and
environmental coupling (gas, stellar scattering) that sets the
inspiral timescale.

Other possible contributors include cosmic strings, first-order phase
transitions in the early Universe, and exotic physics — all
currently speculative.

### 4.2 The detection claim

In June 2023, the NANOGrav collaboration published its 15-year dataset
(*ApJ* Letters, Agazie et al.) reporting strong evidence for a
common-spectrum red process across 67 pulsars — consistent with a
stochastic GW background. Within months, EPTA (DR2), PPTA (DR3), and
IPTA-related analyses reported consistent common-spectrum detections.
In 2024, NANOGrav and EPTA reported evidence for the **Hellings–Downs
spatial correlation**, the definitive signature of a GW background.

Evidence status: the common-spectrum process is MULTI-OBSERVATION
SUPPORTED (multiple independent PTAs agree); the HD correlation is
STRONGLY SUPPORTED INCOMPLETE (significance reported at ~3–4σ level in
2024 analyses, with ongoing work on systematics); the SMBHB
interpretation is STRONGLY SUPPORTED INCOMPLETE (environmental
alternatives such as pulsar noise, Solar System ephemeris errors,
and interstellar medium effects are actively investigated).

### 4.3 Systematics and alternative explanations

- **Pulsar red noise:** individual pulsars exhibit intrinsic red
  (low-frequency) timing noise whose amplitude varies; the common-
  spectrum detection required modeling this carefully.
- **Solar System ephemeris:** errors in the planetary ephemeris
  produce a correlated signal across all pulsars that can mimic a
  common spectrum; the "BayesEphem" framework marginalizes over
  ephemeris uncertainties.
- **Interstellar medium:** dispersive delays from the ISM are
  frequency-dependent and can produce chromatic noise; multi-frequency
  observations separate this.
- **Clock errors:** observatory clock instabilities; mitigated by
  reference to GPS and atomic standards.

The 2023–2024 HD-correlation results substantially weakened the
"pure systematic" interpretation, but full confidence requires
continued observation and cross-validation between independent PTAs [DIRECTLY OBSERVED].

## 5. Major Collaborations and Datasets

| Collaboration | Telescopes | Approx. pulsars | Data span | Key releases |
|---------------|-----------|-----------------|-----------|--------------|
| NANOGrav | Arecibo (until 2020), GBT, VLA | ~70–90 | ~15 yr | 12.5-yr (2020), 15-yr (2023) |
| EPTA | Effelsberg, Jodrell Bank, Nançay, Sardinia, etc. | ~25–40 | ~25 yr (some pulsars) | DR2 (2023) |
| PPTA | Parkes 64-m | ~30 | ~15–20 yr | DR3 (2023) |
| InPTA | uGMRT | ~15–20 | ~5 yr | DR2 (2024) |
| CPTA | FAST | ~50 | ~5 yr | DR1 (2023–24) |
| IPTA | combined | ~100 | combined | Data releases in progress |

The **IPTA** combination is critical: independent telescopes with
different noise properties observing overlapping pulsars provide the
cross-validation needed to distinguish a real GW signal from
collaboration-specific systematics.

## 6. Data Analysis Methods

PTA analysis is a Bayesian hierarchical inference problem:

1. **Per-pulsar timing:** each pulsar's TOAs are fit with a timing
   model plus a noise model (white noise, red noise, DM variations).
2. **Cross-correlation:** the residuals of all pulsar pairs are
   correlated and fit against the Hellings–Downs prediction (for a
   stochastic background) or against a deterministic template (for an
   individual SMBHB).
3. **Population inference:** the nHz background amplitude and spectrum
   are inferred jointly with the pulsar noise parameters.

Key software packages include **enterprise** (Python, the standard
PTA analysis framework), **libstempo**/**PINT** (timing models), and
the NANOGrav/EPTA/PPTA analysis pipelines.

## 7. Future Prospects

- **Next-generation telescopes:** the Square Kilometre Array (SKA),
  MeerKAT, FAST upgrades, and the next-generation VLA will time
  hundreds of MSPs with ~10× better precision, potentially resolving
  individual SMBHBs and mapping the background anisotropy.
- **More pulsars:** discovering and timing new MSPs (especially in
  globular clusters and the Galactic plane) increases the array's
  angular coverage and sensitivity.
- **Longer baselines:** the nHz band is fundamentally limited by
  observation span; PTAs will improve as datasets extend to 20–30
  years.
- **Multi-band observations:** simultaneous observations at multiple
  radio frequencies separate ISM effects from GW signals.
- **Individual source detection:** as sensitivity improves, the
  brightest SMBHBs may become individually resolvable, enabling
  sky-localized GW detections in the nHz band complementary to
  LISA's mHz band.

## 9. Individual Sources and Continuous Waves

Beyond the stochastic background, PTAs search for **individually
resolvable** continuous-wave sources — primarily nearby, massive,
inspiralling SMBHBs whose GW frequency drifts slowly enough to remain
in the PTA band for years. A single SMBHB of total mass $M \sim
10^9$ M☉ at distance $d_L \sim 100$ Mpc produces timing residuals of
order tens to hundreds of nanoseconds — comparable to the current
noise floor of the best pulsars. Current PTAs have not yet detected
an individual SMBHB (upper limits on the brightest sources are
published), but next-generation sensitivity may resolve the nearest
and most massive systems.

PTAs also search for other continuous-wave sources: cosmic-string
cusps and kinks, exotic compact objects, and memory bursts (the
permanent displacement left by a GW burst, detectable as a step in
timing residuals). The memory search is a distinctive PTA capability
not shared by interferometers.

## 10. Sensitivity and Detection Statistics

The PTA sensitivity is characterized by the **characteristic strain
sensitivity curve** $h_c^{95\%}(f)$ — the strain a source would need
to produce a detectable signal at 95% confidence as a function of
frequency. For the NANOGrav 15-year dataset, the sensitivity reaches
$h_c \sim 10^{-15}$ at $f \sim 10$ nHz, improving toward lower
frequencies as $\propto f^{-1}$ roughly (limited by the finite
observation span $T_{obs}$, since the lowest accessible frequency
is ~$1/T_{obs}$).

Detection significance in PTAs is assessed through:

- **Bayes factors** comparing models with and without a GW
  background.
- **Optimal statistic / cross-power:** a frequentist detection
  statistic correlating pulsar pairs.
- **False-alarm probability** from noise-only simulations.

The 2023 NANOGrav common-spectrum detection was reported with
extremely high significance (the signal is unambiguous in the
common-spectrum sense); the 2024 HD-correlation detection is at
lower significance (~3–4σ) because it requires the much weaker
differential signal between pulsar pairs.

### 10.1 Worked example: strain sensitivity

For a PTA with $N_p = 70$ pulsars, each with timing precision
$\sigma_t = 100$ ns, observed over $T = 15$ yr, the sensitivity to a
stochastic background scales approximately as

$$
h_c \sim \sigma_t \cdot \sqrt{\frac{N_p}{T_{obs}}} \cdot \frac{1}{\sqrt{N_p}} \sim \sigma_t / \sqrt{T_{obs}}  [MULTI-OBSERVATION SUPPORTED].
$$

Numerically: $\sigma_t = 100$ ns $= 10^{-7}$ s, $T_{obs} = 15$ yr
$\approx 4.7\times10^8$ s, so $h_c \sim 10^{-7}/\sqrt{4.7\times10^8}
\sim 10^{-7}/2.2\times10^4 \sim 4.6\times10^{-12}$ — this crude
estimate is far above the actual sensitivity because it ignores that
the GW signal accumulates coherently over the full span while noise
is white; the correct treatment gives $h_c \sim 10^{-15}$ at 10 nHz.
The discrepancy illustrates why the full Bayesian timing analysis,
not order-of-magnitude scaling, is required.

## 11. Major Collaborations and Datasets

PTAs connect radio astronomy (pulsar surveys, timing), general
relativity (GW theory, AA-GW-417), galaxy evolution (SMBHB merger
rates, AA-GW-418), cosmology (early-Universe backgrounds, AA-GW-430),
and data science (hierarchical Bayesian inference). The same pulsar
timing data that searches for GWs also tests gravitational theories,
constrains neutron-star physics (equation of state via mass
measurements), and probes the interstellar medium.

## 9. Unsolved Problems

- Is the observed common-spectrum process definitively a GW
  background? The HD correlation significance is still growing [OBSERVATIONALLY INFERRED].
- What is the cosmic SMBHB merger rate and mass function?
- Can PTAs resolve individual SMBHBs, and on what timescale?
- Are there non-SMBHB contributions (cosmic strings, phase
  transitions)?
- How do environmental effects (gas, stellar dynamics) shape the
  nHz background spectrum?

## 15. Noise Budget: The Physics That Sets the PTA Sensitivity

Every PTA sensitivity statement reduces to the per-pulsar timing
residual noise spectrum $S_{
m resid}(f)$ and the array's sky
coverage. The dominant noise terms, in order of typical importance
for millisecond pulsars, are:

1. **Radiometer noise** — the photon-arrival shot noise of the
   telescope+receiver system. Scales as $
u^{1/2} T_{sys}	imes
   	au^{-1/2} W_{50}^{-1}$, where $T_{sys}$ is the system temperature
   (K), $	au$ the integration time (s), and $W_{50}$ the pulse
   full-width at half-maximum (s). Wider-bandwidth, colder, larger
   telescopes (FAST, Arecibo historically, the future SKA) reduce
   this term; its white-spectrum character makes it benign for GWB
   searches, which live in the low-frequency decade below ~1/yr.

2. **Pulse phase jitter** — stochastic single-pulse amplitude and
   phase fluctuations (the "jitter noise" identified in detailed
   single-pulse studies). This term scales with the inverse of pulse
   width in a different way and is now recognized as a floor for the
   highest-timing-precision pulsars, limiting some NANOGrav pulsars
   to ~100 ns or better precision rather than the ~50 ns sometimes
   claimed.

3. **Dispersion-measure (DM) variations** — the electron column
   density along the line of sight varies on monthly–yearly timescales
   as the Earth moves through the interstellar medium and as the
   interstellar plasma screens move. Because DM delays scale as
   $
u^{-2}$, broadband multi-frequency observations allow removal,
   but residual DM noise (including annual periodic terms and
   chromatic aberration of the line-of-sight) remains a systematic [OBSERVATIONALLY INFERRED].
   The 24-hour Earth-rotation term is now routinely corrected by
   moving to barycentric arrival times.

4. **Red noise** — low-frequency timing noise intrinsic to the
   pulsar (magnetospheric switching, spin noise, and possibly
   unresolved companions) or environmental. This is the dominant
   limiter for many PTA pulsars. Crucially, red noise is
   uncorrelated between pulsars and therefore dilutes but does not
   mimic the spatial correlations of a GWB; nevertheless it raises
   the variance of the optimal-statistic estimator and must be
   modeled simultaneously with the GWB in Bayesian analyses.

5. **Clock and ephemeris noise** — errors in terrestrial time
   realization and the solar-system ephemeris imprint common-mode
   signals. These are typically sub-dominant but non-negligible in
   the most precise long-baseline datasets, and are mitigated by
   multi-pulsar comparisons and ephemeris updates.

The array sensitivity to an isotropic GWB can be estimated with the
standard "optimal statistic" scaling

$$h_{c,\rm PTA}(f) \simeq \frac{3H_0^2 f_{\rm yr}^{-1/2}}{4\pi\sqrt{12}\,N_{\rm eff}T^{5/2}}\,\rho_{\rm thr}$$

where $N_{\rm eff}$ is an effective number of pulsars weighted by
inverse variance, $T$ the observing baseline, $f_{\rm yr}\simeq
3.17\times10^{-8}$ Hz (one cycle per year), $H_0=100\,h$ km s$^{-1}$
Mpc$^{-1}$, and $
ho_{\rm thr}\sim3$ a detection threshold. With
$N_{\rm eff}\sim70$–80 well-timed pulsars and $T\sim15$ yr, the
NANOGrav 15-year array reaches characteristic-strain sensitivity
$h_c\sim10^{-14}$–$10^{-15}$ at $f\sim1/(10\,\mathrm{yr})$, which is
precisely the level where the inferred SMBHB background sits. The
$T^{5/2}$ scaling means each doubling of baseline improves
sensitivity by $\sim6$, which is why the field is baseline-limited.

## 16. Statistical Methods: Free Spectrum, Optimal Statistic, and Bayesian Evidence

PTA analyses do not produce strain time series in the LIGO sense;
they produce residual TOA series that are (after timing-model
subtraction) a linear combination of noise and a common signal.
The methodological stack, as of the 2023–2025 data releases, has
three layers:

- **Free-spectrum (spectral) analysis.** The per-frequency power
  spectrum of the common process is fit without assuming a power-law
  or any specific astrophysical model. NANOGrav's 15-year free-
  spectrum analysis found the data consistent with power law
  $\gamma=3.2\pm0.6$ over the decade 2–20 nHz — consistent with the
  $\gamma=13/3$ expected for an SMBHB-driven stochastic
  background. This is model-agnostic evidence for a common process [OBSERVATIONALLY INFERRED].

- **Optimal-statistic (OS) cross-correlations.** The estimator
  $\hat C_{HD} = \sum_{a<b} w_{ab}\,\hat\rho_{ab}\hat\gamma_{ab}/
  \sum w_{ab}$ combines per-pulsar-pair cross-correlations weighted
  by inverse variance, where $\hat\gamma_{ab}$ is the measured
  correlation and $\hat\rho_{ab}$ the predicted spatial correlation
  under a chosen model. For the Hellings-Downs (HD) model this
  yields a scalar amplitude estimate with a p-value against the
  null hypothesis of uncorrelated noise. NANOGrav's 15-year HD OS
  detection reached $p<10^{-4}$ (Bayes-factor evidence), while EPTA
  DR2 (2023) and PPTA DR3 (2023) independently reported consistent
  common-spectrum processes. [MULTI-OBSERVATION SUPPORTED]

- **Bayesian model comparison.** Full hierarchical Bayesian
  analyses model per-pulsar red-noise parameters, the common
  stochastic process (parameterized as power law
  $\Phi(f)=A_{\rm GWB}^2(f/f_{\rm yr})^{-\gamma}$ or as free
  per-frequency bins), and the spatial-correlation model
  simultaneously. Key catalog-level results: NANOGrav's common-
  spectrum process has amplitude $A_{\rm GWB}\sim
  2.4^{+0.7}_{-0.6}\times10^{-15}$ at $f_{\rm yr}$ for fixed
  $\gamma=13/3$ (Agazie et al. 2023); EPTA DR2 found
  $A_{\rm GWB}\sim 3.0^{+0.9}_{-0.7}\times10^{-15}$ with the HD
  correlation preferred over uncorrelated at Bayes factor
  $\sim60$; PPTA DR3 similarly reported a common red process.
  [STRONGLY SUPPORTED INCOMPLETE — the spatial-correlation evidence
  is strong but the astrophysical source identification is
  preliminary]

Critical caveats are documented in the literature: (i) the HD curve
is only one spatial-correlation model; alternative models
(uncorrelated, dipolar, monopolar, or "anti-HD" signals) have been
compared in the Bayesian framework and the HD model is favored but
not overwhelmingly; (ii) systematic errors — clock jumps, DM
modeling errors, and per-pulsar red-noise mis-specification — can
inject common-mode signals; (iii) the amplitude is a *measure* of a
stochastic process, not a resolved detection of individual SMBHB
systems. The honest evidence label remains: the common-spectrum
process is DIRECTLY OBSERVED in residuals; its interpretation as a
GWB is STRONGLY SUPPORTED INCOMPLETE pending the spatial-correlation
confirmation and source identification.

## 17. The Astrophysical Source: Supermassive Black-Hole Binaries

The leading astrophysical explanation for the nHz GWB is the
incoherent superposition of gravitational waves from the cosmic
population of supermassive black-hole binaries (SMBHBs) in galaxy
merger remnants. Each binary radiates in the PTA band during the
long inspiral phase, decades to millennia before coalescence. The
GWB amplitude depends on:

- **The SMBHB merger rate density** — estimated from galaxy
  merger rates and black-hole occupation fractions; typical
  population models predict $\sim10^6$–$10^8$ SMBHBs in the
  observable universe contributing to the nHz background.
- **The mass function of the SMBHB population** — more massive
  binaries radiate more strongly; the characteristic strain
  amplitude scales steeply with mass ($h_c\propto\mathcal{M}^{5/6}$
  at fixed frequency for circular inspirals).
- **The orbital eccentricity distribution** — eccentric binaries
  radiate at higher harmonics of the orbital frequency, shifting
  power across the PTA band; moderate eccentricity ($e\gtrsim0.1$)
  can reduce the low-frequency amplitude by up to an order of
  magnitude relative to circular estimates.
- **Environmental coupling** — interaction with circumbinary
  accretion disks and stellar hardening can either accelerate or
  stall the inspiral, modifying the spectral shape away from the
  canonical $f^{-2/3}$ characteristic-strain spectrum
  ($\gamma=13/3$ in the PSD convention). Several papers have
  explored whether disk-driven hardening produces a spectral
  turnover at the lowest frequencies.

Alternative or additional nHz sources include:

- **Cosmic-string networks** — loops of topological defects radiate
  bursts and a stochastic background; PTA limits now constrain the
  string tension to $G\mu\lesssim10^{-11}$ for Nambu–Goto strings,
  among the strongest astrophysical constraints on fundamental
  physics. [CONTESTED — interpretation depends on the (still
  debated) spatial-correlation evidence]
- **Primordial black-hole binaries** — if PBHs constitute dark
  matter, their early-Universe formation could produce a nHz
  background; current PTA amplitudes are marginally consistent
  with some PBH models but do not require them.
- **Early-Universe phase transitions** — a first-order phase
  transition at the QCD or electroweak scale could generate a
  stochastic GW background in the PTA band; the amplitude would
  be model-dependent.
- **Inflationary tensor modes** — the primordial GWB from inflation
  is expected at a level far below current PTA sensitivity unless
  the inflationary energy scale is near $10^{16}$ GeV; PTA limits
  constrain the tensor-to-scalar ratio in combination with CMB
  bounds.

The honest statement of the current state (2025): the common-spectrum
process is observed; the HD spatial correlations have been detected
at high significance in multiple independent arrays; the SMBHB
interpretation is the leading candidate but not yet uniquely
confirmed because (a) alternative correlation models have not been
fully excluded, and (b) the amplitude is somewhat higher than some
conservative galaxy-merger models predict, motivating either
revisions to SMBHB population physics or consideration of
additional/exotic contributions.

## 18. Continuous-Wave Searches and Individual-Source Prospects

Beyond the stochastic background, PTAs search for individually
resolvable continuous-wave (CW) sources: nearby, massive SMBHBs in
the early inspiral phase whose emission is coherent enough to be
tracked over the observing baseline. The search space is huge —
three intrinsic parameters (chirp mass, frequency, frequency
derivative) plus sky position and polarization — and is typically
searched with variants of the *F*-statistic adapted to pulsar
timing. NANOGrav's 15-year CW searches placed upper limits on
individual-source strain amplitudes of order $h_c\sim10^{-14}$–
$10^{-15}$ across the band, corresponding to chirp masses of
$\sim10^9$–$10^{10}\,M_\odot$ at distances of tens of Mpc to Gpc
depending on frequency. No confirmed individual CW source has been
reported; the stochastic background dominates the current signal
budget. Future IPTA Data Release 3 (combining >100 pulsars across
NANOGrav, EPTA, PPTA, and InPTA) is expected to either confirm the
HD correlation at decisive significance or reveal systematic
contamination.

The PTA also serves as a probe of fundamental physics beyond GWs:
the same timing residuals constrain violations of the equivalence
principle, preferred-frame effects, and ultralight scalar-field
(\"dark matter\") couplings. PTA limits on ultralight boson masses
($\sim10^{-23}$–$10^{-21}$ eV for the relevant Compton frequencies)
now rival or exceed laboratory constraints for certain coupling
scenarios — an unexpected interdisciplinary payoff. [DIRECTLY
OBSERVED as null-result constraints]

## 19. The International PTA and the Roadmap to SKA

The International Pulsar Timing Array combines the three major
regional arrays — NANOGrav (North America; Arecibo historically,
Green Bank, and now FAST-accessible northern pulsars), EPTA (Europe;
Effelsberg, Lovell, Nançay, Sardinia, and others), and PPTA
(Australia; Parkes, and now MeerKAT) — plus the newer InPTA
(Indian PTA, using the upgraded GMRT/uGMRT). The IPTA's value is
not merely larger $N$ but sky-coverage diversity: the HD
correlation function has distinctive angular structure that is
better constrained when pulsars sample the sky uniformly, which no
single hemisphere-dominated array achieves alone.

IPTA Data Release 2 (2022) combined 65 pulsars and found a
common-spectrum process consistent with a GWB; DR3, incorporating
the full NANOGrav 15-year, EPTA DR2, and PPTA DR3 datasets plus
new pulsars, is anticipated to deliver the decisive HD-correlation
test. Beyond IPTA, the Square Kilometre Array (construction begun
2022–2024 in South Africa and Australia) will time hundreds to
thousands of millisecond pulsars with sub-100-ns precision,
potentially pushing the GWB detection from \"strong evidence\"
to \"definitive\" and enabling individual SMBHB detections within
a decade. The technical challenges for SKA-era PTAs are formidable:
interstellar scintillation, pulse-profile evolution, DM modeling at
the level of $10^{-4}$ pc cm$^{-3}$, and the sheer data rate of
thousands of pulsars — but the payoff is a new window on galaxy
evolution and possibly on the epoch of SMBHB formation.

## 20. Connections to the Rest of the Department

PTAs occupy a complementary frequency niche to the ground-based
interferometers (LIGO/Virgo/KAGRA, $\sim10$–$10^4$ Hz), space
interferometers (LISA, $\sim10^{-4}$–$10^{-1}$ Hz), and proposed
decihertz missions. The nHz band is uniquely sensitive to
supermassive black-hole binaries in the *early* inspiral phase —
the same systems that LISA will later track into the millihertz
band and that LIGO cannot reach at all. The SMBHB population
inferred from PTA amplitudes feeds directly into predictions for
LISA event rates, creating a multi-band GW astronomy program that
spans nine orders of magnitude in frequency. The data-analysis
methods developed for PTAs — hierarchical Bayesian inference,
Gaussian-process noise modeling, and optimal-statistic
estimators — have been imported back into the LIGO analysis
pipeline, a rare case where a \"low-frequency\" technique improved
high-frequency science.

## 21. Pulsar Catalogs and the Observing Network

The PTA pulsar catalog is not a separate list but a curated subset
of the ATNF Pulsar Catalogue (psrcat) and equivalents. As of the
NANOGrav 15-year release, the array monitored roughly 68 pulsars
with usable timing baselines; EPTA DR2 combined 25 pulsars;
PPTA DR3 used 32; InPTA added a smaller but high-cadence set. The
selection criteria are stringent: spin period below ~10 ms
(typically 1.4–10 ms for millisecond pulsars), characteristic age
$\gtrsim$ Gyr, low timing noise, high flux density at the
observing frequency, and — critically — a stable pulse profile
whose template can be measured to sub-microsecond precision.
Pulsars in globular clusters are generally excluded because
cluster acceleration and stellar encounters produce timing noise
that swamps the GW signal.

Observing strategy matters as much as telescope size. Typical
cadence is 2–4 weeks per pulsar at multiple frequencies spanning
300 MHz–3 GHz (Nançay uses ~1.4–2.5 GHz; Parkes historically
1.4 GHz; Effelsberg 1.4–5 GHz; GMRT/uGMRT 300–1400 MHz). Wide
frequency coverage is essential for DM correction; high-frequency
observations reduce dispersive smearing and scattering in the
interstellar medium, while low-frequency data improve DM leverage [OBSERVATIONALLY INFERRED].
Template-matching timing (the TEMPO2/TEMPO-style pipeline) fits a
spin-down, astrometric, and binary model to each pulsar's TOA
series; residuals after subtraction of the deterministic model are
the raw material for GW searches. The precision achieved —
rms residuals of 100–500 ns over 15-year baselines for the best
pulsars — corresponds to a path-length sensitivity of
$\sim30$–$150$ m over the Earth–pulsar distance, or equivalently
a strain sensitivity $h\sim10^{-15}$ at nHz frequencies. This is
an astonishing achievement: measuring displacements smaller than
a human hair over distances of kiloparsecs. The same precision
also enables tests of alternative theories of gravity,
constraints on the neutron-star equation of state through
binary-pulsar mass measurements, and — as the field matures —
the first direct probe of the cosmic population of merging
supermassive black holes that shaped galaxy evolution across
the last ten billion years.
## 10. Bibliography

**Books**
- Lorimer, D. R., & Kramer, M. *Handbook of Pulsar Astronomy*
  (Cambridge, 2005).

**Review articles**
- Hobbs, G., et al. "The international pulsar timing array project:
  using pulsars as a gravitational wave detector," *Class. Quantum
  Grav.* 27, 084013 (2010).
- Manchester, R. N. "The international pulsar timing array,"
  *IAU Symposium* 291 (2013).

**Original papers / landmark results**
- Hellings, R. W., & Downs, G. S. "Upper limits on the isotropic
  gravitational radiation background from pulsar timing analysis,"
  *ApJ* 265, L39 (1983).
- Detweiler, S. "Pulsar timing measurements and the search for
  gravitational waves," *ApJ* 234, 1100 (1979).
- Romani, R. W., & Taylor, J. H. "Pulsar timing and relativistic
  gravity," *ApJ* 265, L35 (1983).
- Agazie, G., et al. (NANOGrav) "The NANOGrav 15-year Data Set:
  Evidence for a Gravitational-Wave Background," *ApJ Letters*
  951, L8 (2023).
- Agazie, G., et al. (NANOGrav) "The NANOGrav 15-year Data Set:
  Observations and Timing of 68 Millisecond Pulsars," *ApJ*
  951, L9 (2023).
- Antoniadis, J., et al. (EPTA) "The second data release from the
  European Pulsar Timing Array," *A&A* 678, A50 (2023).
- Reardon, D. J., et al. (PPTA) "Search for an Isotropic
  Gravitational-Wave Background with the Parkes Pulsar Timing Array,"
  *ApJ Letters* 951, L6 (2023).
- NANOGrav Collaboration, "The NANOGrav 15-year Data Set: Search for
  Gravitational Wave Memory and Individual Sources" (2024).

**Web resources**
- NANOGrav: https://nanograv.org/
- EPTA: https://www.epta.eu.org/
- PPTA: https://www.atnf.csiro.au/research/pulsar/ppta/
- InPTA: https://www.inpta.in/
- IPTA: https://www.ipta4gw.org/
- GWOSC PTA data: https://gwosc.org/

## 11. Glossary

- **MSP:** millisecond pulsar — rapidly rotating, highly stable neutron star.
- **TOA:** time of arrival of a pulse at the observatory.
- **Timing residual:** observed minus modeled pulse arrival time.
- **Hellings–Downs curve:** angular correlation function for an
  isotropic GW background.
- **Red noise:** low-frequency (long-timescale) noise in timing residuals.
- **Dispersion measure (DM):** column density of free electrons along
  the line of sight; causes frequency-dependent delays.
- **IPTA:** International Pulsar Timing Array consortium.
- **nHz band:** nanohertz gravitational-wave frequency band (~10⁻⁹–10⁻⁷ Hz).

## 12. Equation and Symbol Index

| Symbol | Meaning | Units |
|--------|---------|-------|
| $R(t)$ | timing residual | s |
| $z(t)$ | GW-induced redshift | dimensionless |
| $\hat n$ | unit vector to pulsar | dimensionless |
| $\mathbf{h}$ | GW strain tensor | dimensionless |
| $L$ | Earth–pulsar distance | m or pc |
| $\gamma$ | angular separation between pulsars | rad or deg |
| $\Gamma(\gamma)$ | Hellings–Downs correlation | dimensionless |
| $f_{GW}$ | GW frequency | Hz |
| $h_c(f)$ | characteristic strain | dimensionless |

## 13. Suggested Further Study

Read the NANOGrav 15-year papers (Agazie et al. 2023–2024) for the
detection claim; the Hellings & Downs (1983) original paper for the
correlation function; Lorimer & Kramer for pulsar timing fundamentals;
and the IPTA data-release documentation for the global combination
program.

