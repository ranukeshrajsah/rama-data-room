---
domain_id: AA-25-444
title: Transient Detection Algorithms
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-transients-gapfill
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/25_TRANSIENT_ASTRONOMY/transient_detection_algorithms.md
document_type: document
last_reviewed: 2026-11-24
---

# Transient Detection Algorithms

## Abstract

Transient detection algorithms are the computational
machinery that converts streams of astronomical images into
a catalog of variable and explosive sources. Every modern
survey — ZTF, ATLAS, Pan-STARRS, DECam surveys, and the
upcoming Rubin LSST — relies on a layered detection stack:
image calibration, astrometric and photometric
registration, image subtraction (difference imaging),
source detection on the residual images, machine-learned
candidate ranking, and finally alert generation. This
treatise covers each stage in detail: the mathematics of
image subtraction (including the Zackay–Ofek–Gal-Yam ZOGY
algorithm and its Fourier-domain formulation), source
detection on difference images (PSF-fitting photometry,
matched filters), the dominant sources of false positives
(cosmic rays, asteroids, CCD artifacts, subtraction
residuals), and the machine-learning classifiers — from
random forests on engineered features to convolutional
neural networks operating directly on image stamps — that
reduce the false-positive rate by orders of magnitude. The
treatise also covers time-domain detection on non-image
data (time-series change-point detection for light curves
and radio dynamic spectra) and the engineering constraints
that make detection a real-time, petabyte-scale problem.
Detection is the front end of transient astronomy: every
scientific result in this department is downstream of the
algorithms described here.

**Keywords:** image subtraction, difference imaging, ZOGY,
PSF photometry, source detection, false positives, machine
learning, real-bogus classification, transient pipelines,
alert generation, cosmic rays, asteroids, Rubin LSST

## 1. Definition and Scope

A transient detection algorithm is any procedure that
identifies, in a sequence of observations, sources whose
brightness, position, or morphology differs from a
reference state. In imaging surveys the canonical output
is a **candidate**: a position, a difference-flux
measurement, and a significance estimate. Candidates are
then filtered, classified, and — if they survive — issued
as **alerts** to the community.

The detection problem has two regimes:

- **Image-domain detection:** difference imaging on
  survey exposures; the dominant paradigm for optical
  transient surveys.
- **Time-series detection:** change-point and outlier
  detection directly on light curves or dynamic spectra;
  dominant for high-cadence monitoring, radio time-domain
  data, and X-ray/gamma-ray light curves.

Scope boundaries:

- **Included:** image subtraction, source detection,
  artifact rejection, machine-learned candidate
  classification, and the alert-generation interface.
- **Excluded:** the astrophysical classification of
  confirmed transients (see `variability_classification.md`),
  alert distribution infrastructure (see
  `real_time_alert_systems.md`), and spectroscopic
  follow-up.

## 2. Historical Origins

- **1880s–1950s:** Transients found by blinking
  photographic plates; detection was entirely manual.
- **1960s–1980s:** Digitized plate scanning and early
  CCDs enabled computer-assisted detection; the first
  automated transient searches (e.g., for supernovae in
  nearby galaxies) used simple aperture photometry and
  visual inspection of difference images.
- **1990s:** The MACHO, EROS, and OGLE microlensing
  surveys developed automated difference-imaging
  pipelines; DoPHOT, DAOPHOT, and Alard & Lupton's
  image-subtraction kernel method became standard.
- **1997:** Alard & Lupton publish the convolution-kernel
  image subtraction method that underpins most modern
  pipelines.
- **2009–2013:** PTF/iPTF and CRTS introduce fully
  automated real-time pipelines with machine-learned
  false-positive rejection.
- **2011:** Bloom et al. describe the "real-bogus"
  classification problem and machine-learning solutions
  for the Palomar Transient Factory.
- **2016:** Zackay, Ofek & Gal-Yam (ZOGY) introduce a
  statistically optimal image-subtraction algorithm in
  the Fourier domain; adopted by ZTF and later surveys.
- **2018–present:** Convolutional neural networks
  (e.g., for ZTF and LSST) classify candidate image
  stamps directly, superseding feature-based
  classifiers for the highest-performance applications.

## 3. Development of Scientific Understanding

Detection capability has improved along three axes:

1. **Sensitivity:** better subtraction algorithms and
   deeper reference images push detection limits toward
   the photon-noise floor.
2. **Speed:** pipelines must keep up with exposure
   rates; ZTF processes ~1 million alerts/night and LSST
   will process ~10 million.
3. **Purity:** machine learning has reduced false-positive
   rates by 1–2 orders of magnitude relative to
   threshold-based filtering, which is essential because
   the true transient rate is a tiny fraction of all
   detected residuals.

A key conceptual advance was the recognition that
**detection is a statistical inference problem**, not
just a thresholding problem: the optimal algorithm
computes the likelihood that a difference image contains
a real astrophysical source versus noise and artifacts.
ZOGY made this explicit by formulating subtraction and
photometry jointly in Fourier space.

## 4. Fundamental Physical Principles

### 4.1 Why images must be subtracted

A survey image contains the sum of all sources: variable
transients, variable stars, asteroids, plus a static
background of stars and galaxies. To detect *changes*,
one must remove the static component. Image subtraction
exploits the fact that the static sky is (to excellent
approximation) constant between epochs, while transients
appear only in the new image.

### 4.2 The convolution theorem and PSF matching

Two images of the same field have different PSFs due to
seeing, focus, and optics. Subtraction requires
convolving one image so its PSF matches the other. By the
convolution theorem, convolution in image space is
multiplication in Fourier space — the basis of both the
Alard–Lupton kernel method and ZOGY.

### 4.3 Photon noise and detection limits

The fundamental noise floor is set by photon statistics.
For a difference image combining a reference and a new
exposure, the noise in a PSF aperture of area A is:

    σ ≈ sqrt(F_ref + F_new + 2·sky·A) / sqrt(t_exp)   [approximate]

Detection requires the transient flux to exceed ~5σ.
Real pipelines approach but never fully reach this floor
because of PSF-mismatch residuals and artifacts.

### 4.4 The real-bogus problem

The ratio of true astrophysical transients to spurious
detections in a raw difference image is typically ~1:10²–1:10³.
Causes of bogus detections include:

- **Cosmic rays** — single-pixel or short-track events.
- **Asteroids** — moving sources appearing as trailed or
  paired detections.
- **CCD artifacts** — bad columns, hot pixels, bleed trails,
  satellite glints, diffraction spikes.
- **Subtraction residuals** — imperfect PSF matching at
  the cores of bright stars; "dipoles" from astrometric
  jitter.
- **Variable stars** — real astrophysical variables that
  are not the targets of interest but must be separated.

Machine learning classifiers are trained to distinguish
real point sources from these artifacts using image
morphology, multi-epoch context, and catalog cross-matches.

## 5. Mathematical Foundations

### 5.1 Image subtraction as deconvolution

Let I_ref and I_new be the reference and new images. The
model is:

    I_new = (P_new ⋆ S) + T + N
    I_ref = (P_ref ⋆ S) + N_ref

where S is the static sky, T is the transient, P are the
PSFs, ⋆ denotes convolution, and N is noise. Subtraction
requires estimating T given imperfect knowledge of P_new
and P_ref. The Alard–Lupton approach models the kernel K
such that P_new ⋆ K ≈ P_ref and subtracts K ⋆ I_new - I_ref.

### 5.2 ZOGY algorithm

The Zackay–Ofek–Gal-Yam algorithm works in Fourier space
and computes, for each pixel, the optimal estimate of the
difference flux and its uncertainty. It defines:

- A **proper image subtraction** that accounts for the
  different noise properties of the two images.
- **PSF-matched photometry** on the difference image
  with a well-defined noise model.
- A **significance image** (signal-to-noise) that is
  spatially correlated correctly.

The key output is the difference flux D and its variance
σ_D², which feeds directly into detection thresholds.
[DIRECTLY OBSERVED — adopted by ZTF; THEORETICALLY
DERIVED]

### 5.3 Matched filter detection

For a known PSF shape, the optimal detection statistic
is the matched filter: correlate the difference image
with the PSF template. The signal-to-noise at position x
is:

    S/N(x) = Σᵢ Dᵢ Pᵢ / sqrt(Σᵢ Pᵢ² σᵢ²)

where Dᵢ is the difference flux in pixel i, Pᵢ is the PSF
template, and σᵢ is the noise. [EXACT for Gaussian noise
and known PSF]

### 5.4 Machine learning classification

Candidate stamps (small image cutouts centered on the
detection) are classified by convolutional neural
networks. The network learns features like:

- **PSF shape:** real sources match the PSF; artifacts
  do not.
- **Multi-epoch context:** a real transient appears in
  subsequent images; a cosmic ray does not.
- **Negative/positive dipoles:** subtraction residuals
  have characteristic dipole morphology.
- **Cross-epoch motion:** asteroids move between
  exposures.

The classifier outputs a probability that the candidate
is real ("real-bogus score"). A typical operating point
achieves ~95–99% completeness on real transients while
rejecting ~99% of artifacts, depending on depth and
cadence. [MULTI-OBSERVATION SUPPORTED — performance varies
by survey and training set]

## 6. Governing Equations

### 6.1 Difference image noise

    σ_diff² = σ_ref² + σ_new² + σ_psf²

**Symbols:** σ_diff = difference image noise, σ_ref and
σ_new = noise in reference and new images, σ_psf = PSF
matching residual.
**Units:** flux or ADU.
**Assumptions:** Gaussian, uncorrelated noise; imperfect
PSF matching adds a systematic term.
**Worked example:** For σ_ref = 1 μJy, σ_new = 3 μJy,
σ_psf = 0.5 μJy, σ_diff = sqrt(1+9+0.25) ≈ 3.2 μJy.
A 5σ detection requires ~16 μJy. [EXACT — error
propagation]

### 6.2 Matched filter S/N

    S/N = Σᵢ Dᵢ Pᵢ / sqrt(Σᵢ Pᵢ² σᵢ²)

**Symbols:** Dᵢ = difference flux, Pᵢ = PSF template,
σᵢ = per-pixel noise.
**Units:** dimensionless.
**Assumptions:** Gaussian noise, known PSF.
**Worked example:** For a point source with flux F and
PSF normalized to ΣPᵢ² = 1/σ², S/N ≈ F/σ. A source at
5σ is detected with ~50% completeness; 7σ gives ~99%.
[EXACT]

### 6.3 False-positive rate vs. threshold

For Gaussian noise, the number of false positives above
threshold τσ in an image with N independent resolution
elements is:

    N_false ≈ N_res × erfc(τ/√2) / 2

For τ = 5 and N_res = 10⁷ (a 47 deg² ZTF image has
~10⁷ resolution elements), N_false ≈ 10⁷ × 3×10⁻⁷ ≈ 3.
But real images have non-Gaussian artifacts, so actual
false positives are 10–100× higher before ML filtering.
[EXACT for Gaussian; observed values are empirical]

### 6.4 Detection completeness

The completeness C(m) is the probability that a source of
magnitude m is detected. For a threshold at S/N = τ:

    C(m) ≈ 0.5 × erfc((τ - S/N_true(m)) / √2)

where S/N_true(m) is the true signal-to-noise. This is
measured empirically by injecting fake sources.
[EXACT for Gaussian noise]

## 7. Physical Mechanisms

### 7.1 Image formation and subtraction artifacts

- **Astrometric jitter:** sub-pixel misregistration
  creates dipole residuals at bright-star positions.
- **PSF variation:** spatially varying PSF across the
  field causes imperfect subtraction, especially for
  extended or saturated sources.
- **Saturation and bleeding:** bright stars saturate the
  CCD, creating bleed trails and non-linear response.
- **Fringing and scattered light:** additive backgrounds
  that vary between exposures.
- **Asteroid trails:** moving objects appear as trailed
  sources or pairs of detections.

### 7.2 Machine learning features

Neural networks learn to recognize:

- **Morphology:** real sources have PSF-like profiles;
  artifacts have anomalous shapes.
- **Temporal consistency:** real transients persist or
  evolve smoothly; cosmic rays are single-epoch.
- **Color:** real transients have consistent colors
  across bands; artifacts may not.
- **Context:** presence in reference images, host
  galaxies, or known variable catalogs.

## 8. Classification Systems

### 8.1 Candidate classes

- **Real astrophysical transient:** supernova, TDE,
  kilonova, flare, microlensing event.
- **Real variable star:** periodic or stochastic
  variable not previously catalogued.
- **Asteroid:** moving solar-system object.
- **Artifact:** cosmic ray, bad pixel, subtraction
  residual, satellite glint.
- **Bogus:** any non-astrophysical detection.

### 8.2 Detection significance categories

- **Alert:** high-confidence real transient, distributed
  to brokers.
- **Candidate:** moderate confidence, requires follow-up.
- **Rejected:** low confidence or known artifact, not
  distributed.

## 9. Observational Evidence

### 9.1 ZTF performance

ZTF processes ~1 million alerts per night with a
real-bogus classifier achieving ~95% completeness on
real transients while rejecting ~99% of artifacts.
Spectroscopic follow-up confirms that ~80–90% of high-
confidence alerts are real astrophysical transients.
[MULTI-OBSERVATION SUPPORTED]

### 9.2 LSST projections

The Rubin LSST Science Pipeline is designed to process
~10 million alerts per night with similar or better
performance, using more sophisticated ML models and
larger training sets. [PRELIMINARY — pre-commissioning]

### 9.3 Historical surveys

PTF/iPTF achieved ~80% completeness with ~90% purity;
CRTS achieved ~70% completeness with ~80% purity;
ASAS-SN achieved ~90% completeness for bright
supernovae. [MULTI-OBSERVATION SUPPORTED]

## 10. Experimental Methods

### 10.1 Image processing pipeline

1. **Instrument signature removal:** bias, dark,
   flat-field, fringe correction.
2. **Astrometric calibration:** match to Gaia DR3.
3. **Photometric calibration:** standard stars.
4. **PSF modeling:** measure PSF across the field.
5. **Image subtraction:** Alard–Lupton or ZOGY.
6. **Source detection:** SExtractor, DAOPHOT, or PSF
   fitting.
7. **Machine-learned classification:** real-bogus
   score.
8. **Alert generation:** package and distribute.

### 10.2 Training data for ML classifiers

- **Real transients:** spectroscopically confirmed
  supernovae, TDEs, etc.
- **Simulated transients:** injected into real images.
- **Artifacts:** cosmic rays, asteroids, subtraction
  residuals from real data.
- **Human labels:** expert vetting of candidates.

### 10.3 Evaluation

- **Completeness:** fraction of real transients
  detected.
- **Purity:** fraction of detections that are real.
- **False-positive rate:** fraction of artifacts
  classified as real.
- **Latency:** time from exposure to alert.

## 11. Instrumentation and Measurement

### 11.1 Survey cameras

- **ZTF:** 16 CCDs of 6k×6k pixels, 47 deg² field of
  view.
- **LSST:** 189 CCDs of 4k×4k pixels, 3.2 gigapixels,
  9.6 deg² field of view.
- **ATLAS:** two 10k×10k CCDs per unit, ~30 deg² field
  of view.
- **Pan-STARRS1:** 1.4 gigapixel camera, 7 deg² field of
  view.

### 11.2 Processing hardware

- **ZTF:** IPAC processing cluster, ~1000 CPU cores.
- **LSST:** NCSA and IN2P3 computing centers, ~100,000
  CPU cores equivalent.
- **Real-time requirement:** Process each exposure in
  <60 seconds for ZTF, <30 seconds for LSST.

### 11.3 Data rates

- **ZTF:** ~1.4 TB/night raw, ~100 GB/night processed.
- **LSST:** ~20 TB/night raw, ~1 TB/night processed.

### 11.4 Detection latency budget

Survey pipelines operate under a hard real-time
constraint: each exposure must be processed, classified,
and alerted before the next exposure of the same field
(or before follow-up windows close). For ZTF the target
is roughly 60–90 seconds end-to-end; for LSST the
requirement is tighter relative to the ~30-second
readout cadence, pushing processing toward GPU-accelerated
inference and streaming architectures. The latency budget
is typically allocated as: calibration and astrometry
~40%, image subtraction ~25%, source detection ~15%,
ML classification ~15%, packaging and publish ~5%.
Exceeding the budget does not lose the data — it delays
the alert, which can cost follow-up time on fast
transients. [DIRECTLY OBSERVED — ZTF/LSST pipeline
documentation; allocations approximate]

### 11.5 Reference-image management

Difference imaging quality depends critically on the
reference image. Surveys build deep references by
coadding many early-epoch images, reaching typically
1–2 magnitudes deeper than a single exposure. Building
and maintaining references is itself an algorithmic
problem: proper-motion stars, variable sources, and
cosmic rays must be rejected during coaddition, and the
reference PSF must be well characterized across the
field. ZTF and LSST maintain multiple reference
products (deep coadds, per-epoch PSF models) and update
them as better data accumulate. A poor reference
degrades subtraction and directly raises the false-
positive rate. [MULTI-OBSERVATION SUPPORTED]

## 12. Theoretical Models

### 12.1 Detection theory

The detection problem is a hypothesis testing problem:
H₀ (no transient) vs. H₁ (transient present). The optimal
detector is the likelihood ratio test:

    Λ = L(data|H₁) / L(data|H₀)

For Gaussian noise and known PSF, this reduces to the
matched filter. For unknown PSF or non-Gaussian noise,
more sophisticated methods (e.g., Bayesian model
comparison) are needed.

### 12.2 Machine learning models

- **Convolutional neural networks:** Learn spatial
  features from image stamps.
- **Recurrent neural networks:** Process time-series
  of stamps for multi-epoch classification.
- **Transformers:** Capture long-range dependencies
  across epochs.
- **Ensemble methods:** Combine multiple models for
  robustness.

## 13. Important Discoveries

### 13.1 First automated transient searches (1990s)

The MACHO, EROS, and OGLE projects developed the first
automated difference-imaging pipelines, discovering
thousands of microlensing events and variable stars.
[DIRECTLY OBSERVED]

### 13.2 Machine-learned real-bogus classification (2010s)

Bloom et al. (2012) demonstrated that machine learning
could reduce false positives by orders of magnitude,
enabling real-time transient alerts. [DIRECTLY OBSERVED]

### 13.3 ZOGY algorithm (2016)

Zackay, Ofek & Gal-Yam introduced a statistically
optimal image-subtraction algorithm that improved
sensitivity and reduced systematics. [THEORETICALLY
DERIVED — validated on real data]

### 13.4 Deep learning for transient detection (2020s)

Convolutional neural networks now classify candidate
image stamps directly, achieving state-of-the-art
performance on ZTF and other surveys. [MULTI-
OBSERVATION SUPPORTED]

## 14. Major Scientific Contributors

- **Alard & Lupton** — convolution-kernel image
  subtraction.
- **Zackay, Ofek, Gal-Yam** — ZOGY algorithm.
- **Joshua Bloom** — machine-learned real-bogus
  classification.
- **Shrinivas Kulkarni** — PTF/iPTF and ZTF surveys.
- **Matthew Graham** — ZTF data systems and pipelines.
- **Frank Masci** — ZTF image processing.
- **Zeljko Ivezić** — LSST science pipelines.
- **R. Lynne Jones** — LSST image processing.
- **Peter Nugent** — supernova classification and
  follow-up.

## 15. Important Objects and Systems

- **Zwicky Transient Facility (ZTF)** — 47 deg² field of
  view, ~1 million alerts per night.
- **Vera C. Rubin Observatory** — 8.4-m telescope, 3.2
  gigapixel camera, ~10 million alerts per night.
- **Palomar Transient Factory (PTF/iPTF)** — precursor
  to ZTF, demonstrated the robotic survey model.
- **Catalina Real-Time Transient Survey (CRTS)** —
  three telescopes, high-cadence monitoring.
- **Asteroid Terrestrial-impact Last Alert System
  (ATLAS)** — two 0.5-m telescopes, ~1-day cadence.
- **Pan-STARRS1** — 1.8-m telescope, 1.4 gigapixel
  camera.

## 16. Representative Case Studies

### 16.1 SN 2011fe detection
- **Survey:** PTF.
- **Detection:** Difference imaging identified a new
  source in M101.
- **Classification:** Spectroscopy confirmed Type Ia
  supernova.
- **Significance:** Closest Type Ia in decades;
  enabled detailed studies.

### 16.2 AT2018cow detection
- **Survey:** ATLAS.
- **Detection:** Difference imaging identified an
  unusual blue transient.
- **Classification:** Fast blue optical transient;
  origin still debated.
- **Significance:** Discovered a new class of
  transients.

### 16.3 GW170817 follow-up
- **Survey:** Multiple (Swope, DECam, etc.).
- **Detection:** Targeted follow-up of GW trigger.
- **Classification:** Kilonova AT2017gfo.
- **Significance:** First multi-messenger detection
  with electromagnetic counterpart.

### 16.4 ZTF real-bogus classifier
- **Survey:** ZTF.
- **Method:** Convolutional neural network on image
  stamps.
- **Performance:** ~95% completeness, ~99% purity.
- **Significance:** Enabled real-time alert stream.

## 17. Current Research

- **Deep learning:** CNNs and transformers are being
  developed for real-time classification.
- **Streaming analysis:** Real-time analysis of alert
  streams for rapid follow-up.
- **Multi-modal learning:** Combining image stamps,
  time series, and catalog data.
- **Active learning:** Prioritizing labeling of
  uncertain or unusual sources.
- **Federated learning:** Training models across
  multiple surveys without sharing data.

## 18. Competing Theories

- **Image subtraction algorithms:** Alard–Lupton vs.
  ZOGY vs. newer methods; each has advantages for
  different conditions.
- **Machine learning architectures:** CNNs vs. RNNs
  vs. transformers; each has strengths for different
  data types.
- **Feature-based vs. end-to-end:** Hand-crafted
  features are interpretable but may miss information;
  end-to-end learning is more accurate but less
  interpretable.

## 19. Uncertainties and Observational Limitations

- **Selection effects:** Detection probability depends
  on magnitude, timescale, and local conditions.
- **Artifact contamination:** Cosmic rays, asteroids,
  and CCD artifacts can mimic transients.
- **Classification uncertainty:** Machine learning
  classifiers have finite accuracy; some transients
  are misclassified.
- **Latency:** Real-time processing has time
  constraints; some detections may be delayed.
- **Data volume:** Modern surveys produce enormous
  data volumes; processing all of it is challenging.

## 20. Unsolved Problems

- How do we achieve >99% completeness and purity for
  all transient classes?
- How do we detect and classify transients in real
  time with minimal latency?
- How do we handle rare or unusual transients that
  do not fit training data?
- How do we account for selection effects in
  population inference?
- How do we make classifiers interpretable?
- How do we scale to LSST's ~10 million alerts per
  night?
- How do we detect transients embedded in crowded
  fields or on top of bright hosts without being
  swamped by subtraction residuals?
- Can we detect and classify transients from
  difference-image data alone, or is multi-epoch
  context always required?

## 21. Interdisciplinary Relationships

Transient detection algorithms connect to:

- **Image processing:** convolution, deconvolution,
  PSF modeling.
- **Signal processing:** Fourier analysis, wavelets,
  filtering.
- **Machine learning:** supervised, unsupervised,
  deep learning.
- **Statistics:** hypothesis testing, Bayesian
  inference.
- **Computer science:** scalable algorithms, streaming
  data analysis.
- **Astrophysics:** transient phenomena, survey
  design.

## 22. Future Research Directions

- **Real-time deep learning:** Streaming CNNs and
  transformers for real-time classification.
- **Multi-modal fusion:** Combining image, time-
  series, and catalog data.
- **Uncertainty quantification:** Better methods for
  propagating uncertainties through detection
  pipelines.
- **Explainable AI:** Interpretable models for
  transient classification.
- **Edge computing:** Processing on telescope
  sites to reduce latency.
- **Quantum computing:** Potential speedups for
  large-scale inference.

## 23. Comprehensive Synthesis

Transient detection algorithms are the foundation of
modern transient astronomy. From manual plate
blinking to real-time machine-learned classification,
the field has progressed through four generations of
capability. The current state-of-the-art combines
statistically optimal image subtraction (ZOGY),
matched-filter detection, and deep learning
classification to achieve ~95% completeness and ~99%
purity on real survey data.

The future belongs to even larger surveys (LSST),
faster processing (real-time deep learning), and
better classification (foundation models). The
challenge is not just detection but interpretation:
with millions of alerts per night, the bottleneck is
spectroscopic follow-up and theoretical understanding.
Detection algorithms are not just a technical problem;
they are a scientific one, because the boundaries
between classes are often fuzzy and new phenomena by
definition do not fit existing categories.

## Expanded Material — Detection Algorithms Beyond Imaging

### Time-series detection for periodic and quasi-periodic signals

For pulsars, rotating radio transients, and some classes
of stellar variables, detection is a time-series problem
rather than an imaging problem. The standard approach is
the Fast Folding Algorithm (FFA) or its modern variants,
which efficiently search for periodic signals in unevenly
sampled data. For quasi-periodic oscillations (QPOs) in
X-ray binaries and AGN, Lomb-Scargle periodograms and
wavelet methods are used. For FRBs and single-pulse
transients, matched-filter searches over trial
dispersion measures are used.

### Machine-learning detection

Modern detection pipelines increasingly use machine
learning for artifact rejection and candidate ranking:

- **Convolutional neural networks (CNNs)** trained on
  difference-image stamps to distinguish real transients
  from artifacts.
- **Gradient-boosted trees** on extracted features
  (S/N, shape, color, context) for candidate ranking.
- **Anomaly detection** methods that flag events that do
  not match any known class, useful for discovering new
  types of transients.

The trade-off is that ML methods can achieve higher
purity than hand-tuned cuts but are harder to interpret
and can fail catastrophically on out-of-distribution
data (e.g., a new type of artifact or a genuinely new
class of transient).

### Multi-messenger detection

Some transients are detected not by their electromagnetic
emission but by their gravitational-wave or neutrino
signatures. The detection problem then becomes one of
correlating a sparse, noisy signal (a GW trigger or a
neutrino event) with electromagnetic follow-up. The
LIGO/Virgo/KAGRA alert system distributes sky maps and
the false-alarm rate; electromagnetic follow-up
pipelines must search the localization region for
counterparts on timescales of hours to days.

### Detection completeness and selection effects

No survey detects all transients. The detection
probability depends on:

- **Flux:** brighter transients are easier to detect.
- **Duration:** longer-lived transients are easier to
  detect with sparse cadence.
- **Location:** transients in crowded fields or near
  bright stars are harder to detect.
- **Host galaxy:** transients in low-surface-brightness
  galaxies or in the Galactic plane are harder to detect.

These selection effects must be modeled to derive
physical rates from observed samples; see
`optical_transient_surveys.md` for the survey-specific
treatment and `variability_classification.md` for the
classification side.

## Expanded Material — Detection Algorithms in Other Wavelengths

### X-ray transient detection

X-ray transients are detected by photon-counting
instruments (Swift-XRT, Chandra, XMM-Newton, eROSITA).
The detection problem is to identify a new source or a
significant flux increase in an event list. Methods
include:

- **Source detection:** sliding-cell or wavelet
  algorithms identify excess counts above the background.
- **Temporal triggers:** count-rate monitors (e.g.,
  Swift-BAT, MAXI) trigger on sudden increases.
- **Image differencing:** for monitoring observations,
  difference images identify new or fading sources.

The main challenges are background subtraction (particle
background, diffuse emission) and source confusion in
crowded fields.

### Gamma-ray transient detection

Gamma-ray transients (GRBs, magnetar bursts, solar flares)
are detected by instruments that measure the arrival
times and energies of individual photons. The detection
is a likelihood analysis: the data are compared to a
model of the background plus a point source, and a
significance is computed. The Fermi-GBM and Swift-BAT
instruments use onboard triggering to detect GRBs in
real time; Fermi-LAT uses ground-based analysis for
fainter, longer-duration events.

### Radio transient detection

Radio transient detection uses either imaging (for slow
transients) or beam-forming (for fast transients). The
detection problem is complicated by radio frequency
interference (RFI), which is often brighter than the
target signal. Methods include:

- **Single-pulse search:** matched-filter searches over
  trial dispersion measures for pulsars, FRBs, and
  magnetar bursts.
- **Image differencing:** for slow transients
  (supernovae, TDEs, AGN flares), difference images
  identify new or fading sources.
- **Variability searches:** for AGN and X-ray binaries,
  repeated observations identify sources with significant
  flux changes.

The CHIME/FRB pipeline processes ~400–800 MHz of
bandwidth in real time and produces hundreds of burst
candidates per day; the false-positive rate is dominated
by RFI and requires aggressive filtering.

### Multi-messenger detection

Some transients are detected not by their electromagnetic
emission but by their gravitational-wave or neutrino
signatures. The detection problem then becomes one of
correlating a sparse, noisy signal (a GW trigger or a
neutrino event) with electromagnetic follow-up. The
LIGO/Virgo/KAGRA alert system distributes sky maps and
the false-alarm rate; electromagnetic follow-up
pipelines must search the localization region for
counterparts on timescales of hours to days.

### Detection completeness and selection effects

No survey detects all transients. The detection
probability depends on:

- **Flux:** brighter transients are easier to detect.
- **Duration:** longer-lived transients are easier to
  detect with sparse cadence.
- **Location:** transients in crowded fields or near
  bright stars are harder to detect.
- **Host galaxy:** transients in low-surface-brightness
  galaxies or in the Galactic plane are harder to detect.

These selection effects must be modeled to derive
physical rates from observed samples; see
`optical_transient_surveys.md` for the survey-specific
treatment and `variability_classification.md` for the
classification side.

## Expanded Material — Detection Algorithms for Specific Transient Classes

### Supernova detection

Supernovae are detected by image differencing plus
light-curve classification. The key features are the
rise time (days to weeks), peak magnitude, decline rate,
and color evolution. Type Ia supernovae have a
characteristic light-curve shape (the "Phillips
relation" between peak luminosity and decline rate);
core-collapse supernovae have longer rise times and
different color evolution.

### Tidal disruption event detection

TDEs are detected by their nuclear position, blue colors,
and characteristic light-curve shape (fast rise, slow
decline). The key challenge is distinguishing TDEs from
changing-look AGN and nuclear supernovae, which have
similar photometric properties. Spectroscopy (especially
the Bowen N III 4640 Å line) is usually required for
confirmation.

### Kilonova detection

Kilonovae are detected by their rapid evolution (hours
to days), red colors (due to r-process opacity), and
association with a gravitational-wave trigger. The key
challenge is the short timescale — kilonovae fade
below detection thresholds within days, requiring
rapid follow-up.

### Fast radio burst detection

FRBs are detected by single-pulse searches in radio
time series. The key features are the dispersion measure
(excess DM indicating extragalactic origin), the burst
width (milliseconds to seconds), and the burst fluence.
Detection pipelines such as CHIME/FRB and ASKAP CRAFT
process the data stream in real time and produce burst
candidates within seconds of the event.
## 24. Bibliography

### Books and reviews

- Alard, C., & Lupton, R. H. 1998, "A Method for Optimal
  Image Subtraction," ApJ, 503, 325.
- Zackay, B., Ofek, E. O., & Gal-Yam, A. 2016,
  "Proper Image Subtraction: A Solution for the
  Transient and Variable Sky," ApJ, 830, 27.
- Bloom, J. S., et al. 2012, "Automating Discovery and
  Classification of Transients and Variables in
  Synoptic Sky Surveys," PASP, 124, 1175.
- Masci, F. J., et al. 2019, "The Zwicky Transient
  Facility: Science Objectives," PASP, 131, 018003.
- Ivezić, Ž., et al. 2019, "LSST: From Science Drivers
  to Reference Design," ApJ, 873, 111.

### Original papers

- Zackay, B., Ofek, E. O., & Gal-Yam, A. 2016,
  "Proper Image Subtraction: A Solution for the
  Transient and Variable Sky," ApJ, 830, 27.
- Alard, C., & Lupton, R. H. 1998, "A Method for
  Optimal Image Subtraction," ApJ, 503, 325.
- Bloom, J. S., et al. 2012, "Automating Discovery and
  Classification of Transients and Variables in
  Synoptic Sky Surveys," PASP, 124, 1175.
- Duev, D. A., et al. 2019, "DeepStreaks: Identifying
  Asteroid Streaks in Survey Data with Deep Learning,"
  MNRAS, 486, 4158.
- Mahabal, A., et al. 2019, "Machine-learned Real-Bogus
  Classification for the Zwicky Transient Facility,"
  PASP, 131, 038002.
- Förster, F., et al. 2021, "The Automatic Learning for
  the Rapid Classification of Events (ALeRCE) Broker,"
  AJ, 161, 242.

### Software and tools

- ZOGY (https://github.com/barakzackay/ZOGY) — image
  subtraction code.
- HOTPANTS — image subtraction software.
- SExtractor (https://www.astromatic.net/software/sextractor)
  — source detection.
- scikit-learn — machine learning library.
- TensorFlow, PyTorch — deep learning frameworks.
- Rubin Science Pipeline — LSST data processing.

## 25. Glossary

- **Image subtraction:** removing a reference image
  from a new image to isolate variable sources.
- **Difference imaging:** another name for image
  subtraction.
- **ZOGY:** Zackay–Ofek–Gal-Yam image subtraction
  algorithm.
- **PSF:** point-spread function.
- **Matched filter:** optimal detection statistic for
  known signal shape.
- **Real-bogus classification:** distinguishing real
  transients from artifacts.
- **False positive:** spurious detection.
- **Completeness:** fraction of real transients
  detected.
- **Purity:** fraction of detections that are real.
- **Alert:** notification of a detected transient.
- **Candidate:** potential transient requiring
  follow-up.
- **Artifact:** non-astrophysical detection (cosmic
  ray, bad pixel, etc.).
- **Asteroid:** moving solar-system object.
- **Subtraction residual:** imperfect removal of
  static sources.
- **Convolution:** mathematical operation for PSF
  matching.

## 26. Equation and Symbol Index

- σ_diff² = σ_ref² + σ_new² + σ_psf² — difference
  image noise.
- S/N = Σᵢ Dᵢ Pᵢ / sqrt(Σᵢ Pᵢ² σᵢ²) — matched filter.
- N_false ≈ N_res × erfc(τ/√2) / 2 — false positives.
- C(m) ≈ 0.5 × erfc((τ - S/N_true(m)) / √2) —
  completeness.
- Λ = L(data|H₁) / L(data|H₀) — likelihood ratio.
- I_new = (P_new ⋆ S) + T + N — image model.

## 27. Suggested Further Study

- Read Zackay et al. (2016) for ZOGY algorithm.
- Study Alard & Lupton (1998) for convolution-kernel
  subtraction.
- Analyze ZTF alert stream with brokers.
- Compare with `time_series_analysis.md` for light-
  curve analysis.
- Cross-reference with `variability_classification.md`
  for classification methods.
- Study `real_time_alert_systems.md` for alert
  distribution.
- Read Ivević et al. (2019) for LSST science
  pipelines.

