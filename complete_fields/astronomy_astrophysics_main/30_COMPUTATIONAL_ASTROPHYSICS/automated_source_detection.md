---
domain_id: AA-30-518
title: Automated Source Detection
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/automated_source_detection.md
document_type: document
last_reviewed: 2026-11-24
---

# Automated Source Detection

## Abstract

Source detection is the computational task of identifying astronomical
objects — stars, galaxies, asteroids, transients — in images and
catalogs. It is the foundation of nearly all observational astronomy:
every catalog, every statistical analysis, every discovery begins
with finding sources in data. Modern surveys produce terabytes to
petabytes per night, making automated detection essential. This
treatise covers the classical methods (thresholding, connected
components, matched filtering, PSF photometry, SExtractor), the
statistical foundations (detection significance, false-positive rates,
completeness), the modern deep-learning approaches (CNN detection,
U-Net segmentation, transformer detectors), the challenges specific
to astronomy (blending, variable PSF, crowded fields, artifacts), and
the validation methods that determine whether a detection catalog can
be trusted for science.

**Keywords:** source detection, SExtractor, photometry, PSF fitting,
blending, deblending, difference imaging, completeness, false
positives, CNN detection, transient detection

## 1. Definition and Scope

Source detection identifies discrete astronomical objects in
observational data. The task includes:

- **Detection**: deciding whether a pixel region contains a source.
- **Localization**: determining position (RA, Dec) to sub-pixel
  accuracy.
- **Photometry**: measuring flux/magnitude.
- **Morphology**: characterizing shape (point source vs. extended).
- **Deblending**: separating overlapping sources.
- **Classification**: assigning source type (star, galaxy, artifact).

The output is a catalog of sources with positions, fluxes,
uncertainties, and flags — the raw material for all downstream
science.

## 2. Classical Detection Methods

### 2.1 Thresholding and connected components

The simplest approach: threshold the image at some flux level (e.g.,
S/N > 5), then identify connected regions above threshold.

**Problems:** threshold choice trades completeness vs. false
positives; noise fluctuations create spurious detections; extended
sources fragment; faint sources near bright ones are missed.

### 2.2 SExtractor (Source Extractor)

Bertin & Arnouts (1996): the standard optical source-detection code
for 25+ years. Algorithm:

1. Estimate background via mesh filtering.
2. Convolve image with a detection kernel (matched to typical
   source profile).
3. Threshold the convolved image.
4. Identify connected pixels above threshold.
5. Deblend via multi-thresholding or wavelet decomposition.
6. Measure photometry: isophotal, aperture, or model fitting.
7. Classify via morphology parameters (CLASS_STAR, ellipticity,
   concentration).

SExtractor is fast, robust, and well-tested but struggles with:
crowded fields, extended sources, variable PSF, and low surface-
brightness objects.

### 2.3 DAOPHOT and PSF fitting

Stetson (1987): PSF-fitting photometry for crowded fields. Models
the point-spread function (PSF) and fits it to each source;
simultaneously fits overlapping sources. The standard for stellar
photometry in crowded fields (globular clusters, Galactic center).

### 2.4 Matched filtering

Optimal detection of sources with known profile: convolve image with
the expected source template (PSF for point sources, galaxy profile
for extended). Maximizes signal-to-noise for the assumed profile but
misses sources with different morphology.

### 2.5 Wavelet-based detection

Multi-scale wavelet decomposition detects sources at multiple
scales; used in X-ray (CIAO wavdetect) and some optical pipelines.

## 3. Statistical Foundations

### 3.1 Detection significance

For Gaussian noise with σ per pixel, a source of peak flux f_p has
S/N = f_p/σ. Detection threshold typically S/N > 5σ to keep false-
positive rate ~1 per 10⁶ pixels (for a Gaussian, P(|x|>5σ) ≈
3×10⁻⁷).

**Worked example.** For a 4k×4k CCD image (1.6×10⁷ pixels) with
Gaussian noise σ = 10 ADU/pixel, a 5σ threshold gives expected
false positives ~5 per image. For a survey of 10⁵ images, ~5×10⁵
false positives — requiring additional filtering (morphology,
multi-band consistency, machine learning).

### 3.2 Completeness and reliability

- **Completeness**: fraction of true sources detected; depends on
  flux, size, local crowding, background.
- **Reliability**: fraction of detections that are real; depends on
  threshold and filtering.

Both must be characterized via injection-and-recovery tests:
insert artificial sources of known properties, run detection,
measure recovery fraction.

### 3.3 Detection limits

The limiting magnitude (e.g., 5σ point-source detection) depends on:
exposure time, seeing, sky brightness, detector noise. For a survey,
the detection limit varies across the field due to varying depth,
extinction, and crowding.

## 4. Modern Deep-Learning Detection

### 4.1 CNN-based detection

Convolutional neural networks detect sources directly from images:

- **Object detection**: YOLO, Faster R-CNN, RetinaNet predict
  bounding boxes + classes.
- **Keypoint detection**: predict source positions as heatmaps.
- **Segmentation**: U-Nets predict pixel-level source masks.

**Advantages over classical methods:** learns complex source
profiles, handles variable PSF, detects faint sources near bright
ones, classifies sources simultaneously.

**Challenges:** requires large labeled training sets; simulation-
reality gap; interpretability.

### 4.2 U-Net segmentation

U-Nets produce pixel-level segmentation masks: each pixel labeled
as background, star, galaxy, or artifact. Enables precise deblending
and photometry in crowded fields. Used in:

- **Star cluster photometry** (e.g., in M31, LMC).
- **Galaxy deblending** in LSST/Rubin.
- **Solar physics** (sunspot detection, filament segmentation).

### 4.3 Transformer-based detection

Vision transformers (DETR, ViT) detect objects via attention
mechanisms; handle long-range dependencies; increasingly competitive
with CNNs.

### 4.4 Real/bogus classification

For transient detection, CNNs classify difference-image candidates
as real (astrophysical) or bogus (artifact). Critical for ZTF,
LSST alert streams where ~99% of candidates are bogus.

## 5. Astronomical Applications

### 5.1 Imaging surveys

- **SDSS, DES, HSC, KiDS, LSST**: optical source detection and
  photometry.
- **WISE, Spitzer, Herschel**: infrared source detection.
- **Chandra, XMM-Newton**: X-ray source detection.
- **ALMA, VLA, LOFAR**: radio source detection in interferometric
  images.
- **Gaia**: space-based astrometry + photometry.

### 5.2 Time-domain astronomy

- **Difference imaging**: detect transients by subtracting
  reference images.
- **Alert brokers**: classify candidates in real time (ZTF, LSST).
- **Solar physics**: flare detection, CME identification.

### 5.3 Specialized applications

- **Crowded-field photometry**: globular clusters, Galactic
  center, M31.
- **Strong lensing**: detecting lensed arcs and Einstein rings.
- **Planetary transits**: detecting periodic dimming in light
  curves.
- **Asteroid detection**: moving-object detection in difference
  images.

## 6. Deblending

Blending — overlapping sources — is a major challenge:

- **Classical**: SExtractor's multi-thresholding, DAOPHOT's
  simultaneous PSF fitting.
- **Model-based**: fit parametric models (Sérsic profiles) to
  blended sources.
- **Deep learning**: U-Net segmentation, CNN deblending.

**Worked example.** Two galaxies separated by 1 FWHM: classical
photometry overestimates fluxes by ~50%; U-Net segmentation
recovers ~90% accuracy if trained on simulated blends.

## 7. Validation Methods

- **Injection-and-recovery**: insert artificial sources, measure
  completeness/reliability.
- **Cross-matching**: compare detections across bands/surveys.
- **Visual inspection**: human verification of subsamples.
- **Statistical tests**: number counts vs. expected, angular
  correlation functions.
- **Simulation comparison**: compare detection catalogs to mock
  catalogs.

## 8. Major Codes and Software

- **SExtractor**: optical source detection.
- **DAOPHOT/ALLSTAR**: PSF photometry.
- **Source Extractor Python (SEP)**: Python wrapper.
- **photutils**: Astropy-affiliated photometry package.
- **ProFound**: R package for source detection.
- **CIAO wavdetect**: X-ray source detection.
- **Aperture photometry**: simple flux measurement.
- **Deep-learning pipelines**: custom CNN/U-Net codes.
- **Rubin/LSST Science Pipelines**: industrial-scale detection.

## 9. Major Scientific Contributors

- **E. Bertin, S. Arnouts** — SExtractor.
- **P. Stetson** — DAOPHOT.
- **R. Lupton** — SDSS photometry.
- **Z. Ivezic** — LSST pipelines.
- **M. Walmsley** — Galaxy Zoo ML.
- **A. Bolton** — strong lensing.
- **T. Collett** — lens detection ML.

## 10. Representative Case Studies

- **SDSS DR17** [MULTI-OBSERVATION SUPPORTED]: ~500 million sources
  detected; star–galaxy separation >95% accurate.
- **DES Year 3** [MULTI-OBSERVATION SUPPORTED]: ~700 million sources;
  photometric redshifts for weak lensing.
- **LSST alert stream** [PRELIMINARY]: ~10 million alerts/night;
  real/bogus classification critical.
- **Gaia DR3** [MULTI-OBSERVATION SUPPORTED]: ~1.8 billion sources
  with astrometry + photometry.
- **HST Frontier Fields** [MULTI-OBSERVATION SUPPORTED]: deep
  detection of high-z galaxies.

## 11. Current Research Frontiers
n
- **Real-time detection**: ML inference within seconds for LSST
  alerts.
- **Crowded-field deblending**: U-Nets for extreme crowding.
- **Multi-wavelength detection**: combining optical, IR, radio,
  X-ray.
- **Anomaly detection**: finding rare objects via unsupervised
  methods.
- **Self-supervised detection**: learning from unlabeled images.

## 12. Uncertainties and Limitations

- Detection completeness is never 100%; depends on flux, size,
  crowding.
- False positives require filtering; some real sources are lost.
- Deblending is imperfect for severely overlapping sources.
- ML detectors may fail on unusual sources (e.g., diffuse emission,
  strongly lensed arcs).
- Photometric uncertainties are often underestimated in crowded
  fields.

## 13. Unsolved Problems

- Detection of extremely low surface-brightness objects.
- Deblending in the confusion limit (e.g., deep radio surveys).
- Real-time classification of transients with minimal latency.
- Unified detection across all wavelengths.
- Quantifying selection functions for statistical analyses.

## Appendix A — Detection Theory Foundations

### A.1 The Hypothesis-Testing Framework

Source detection is formally a composite hypothesis test. For each
resolution element (pixel or beam), we test

$$H_0: \; I(x,y) = B(x,y) + n(x,y), \qquad
  H_1: \; I(x,y) = B(x,y) + s(x,y) + n(x,y),$$

where $B$ is the background model, $s$ is a source of known or unknown
morphology and amplitude, and $n$ is noise. The Neyman–Pearson lemma
guarantees that for a *simple* hypothesis (known $s$), the likelihood
ratio test is optimal; for the composite case (unknown amplitude,
position, morphology), the matched filter is optimal only when the
source profile is known exactly. Real sources vary in size, ellipticity,
and profile, so practical detectors approximate optimality with a bank
of filters or parametric models.

Two error types matter: **false positives** (noise or artifacts counted
as sources) degrade catalog purity; **false negatives** (missed sources)
degrade completeness. Survey pipelines report both via completeness
curves and purity estimates measured on injected fake sources.

### A.2 Signal-to-Noise in Practice

For aperture photometry of an isolated source, the standard S/N
expression is

$$\frac{S}{N} = \frac{F}{\sqrt{F + n_{\rm pix}\,(B + \sigma_{\rm rn}^2 + \sigma_{\rm dc}^2)}}$$

where $F$ is the source flux in electrons, $n_{\rm pix}$ the number of
aperture pixels, $B$ the sky background per pixel, $\sigma_{\rm rn}$ the
read noise, and $\sigma_{\rm dc}$ the dark-current shot noise. The three
noise regimes:

- **Background-dominated** ($n_{\rm pix} B \gg F$): typical of deep
  optical imaging; S/N scales as $\sqrt{t_{\rm exp}}$ and inversely
  with seeing (fewer pixels per source).
- **Source-shot-noise dominated** ($F \gg n_{\rm pix} B$): bright
  sources; S/N $\propto \sqrt{F}$ regardless of exposure.
- **Read-noise dominated**: short exposures or faint sources in
  low-background regimes (space-based UV/optical, sub-mm).

A detection threshold of $5\sigma$ corresponds roughly to a
false-positive rate of one per $10^6$–$10^7$ resolution elements — the
origin of the canonical "5σ detection" convention in astronomy.

### A.3 Crowding and Confusion

In crowded fields, the relevant limit is not the pixel noise but the
density of overlapping sources — the **confusion limit**. When the
surface density of sources exceeds roughly one per beam area
($\Sigma > 1/\Omega_{\rm beam}$), individual sources cannot be reliably
separated and catalogs become incomplete above a flux threshold set by
crowding rather than sensitivity. The classical treatment (Scheuer 1957;
Hogg 2001) models this statistically: the observed flux distribution is
a convolution of the true counts with a confusion "noise" field. Modern
deblending algorithms (discussed below) push the practical limit below
the naive beam criterion, but at the cost of correlated flux errors.

## Appendix B — Algorithm Details

### B.1 Matched Filtering with a Filter Bank

The optimal linear detector convolves the image with the PSF:

$$(I * P)(x,y) = \int\!\!\int I(x',y')\,P(x-x', y-y')\,dx'\,dy'$$

Implementation notes:

- For a Gaussian PSF of FWHM $\theta$, the matched filter is a Gaussian
  of the same width. SExtractor's `FILTER_NAME gauss_3.0_7x7.conv`
  approximates this when seeing ≈ 3 pixels.
- Edge handling matters: convolution near image borders uses
  zero-padding or reflected boundaries, biasing detection at edges;
  production pipelines mask edge regions or use FFT-based convolution
  with apodization.
- The convolution theorem makes this an FFT operation: $O(N\log N)$ per
  image rather than $O(N \cdot k^2)$ for a $k\times k$ kernel. For
  space-varying PSFs (wide-field cameras), the image is partitioned into
  cells each convolved with its local PSF — the LSST pipeline builds a
  per-patch PSF model and evaluates detection on the PSF-convolved
  "detection image".

### B.2 Connected-Component Labeling

After thresholding, contiguous above-threshold pixels must be grouped
into candidate objects. This is a classical image-processing problem
solved by union-find (two-pass algorithm) or more modern approaches:

- **Union-find**: first pass assigns provisional labels and records
  equivalences between neighboring labels; second pass resolves
  equivalences. $O(N\,\alpha(N))$ where $\alpha$ is the inverse Ackermann
  function — effectively linear.
- **Run-length encoding**: compress each row into runs of foreground
  pixels; equivalence resolution operates on runs, reducing memory for
  sparse detections.
- **GPU implementations**: label-equivalence algorithms parallelize
  poorly due to global union operations, but block-based approaches
  (Komura-equivalence, Playne & Hawick) achieve near-linear speedup on
  GPUs and are used in modern survey pipelines.

A subtlety: the choice of connectivity (4- vs 8-connected) affects
whether diagonal chains of pixels form one object. SExtractor uses
8-connectivity by default.

### B.3 Deblending Algorithms Compared

**Multi-threshold deblending (SExtractor).** The parent segment is
re-thresholded at increasing levels; at each level connected components
are found and those splitting into multiple children define the final
sub-segments. Flux is apportioned by counting pixels per child at the
lowest level where they separate. Limitation: fails when two sources
have similar brightness and are barely resolved — they merge into one
child at all levels.

**Watershed segmentation.** Treat the flux image as a height map; local
maxima seed basins that grow downhill until meeting at watershed lines.
Robust for irregular morphologies (galaxies, nebulae) but sensitive to
noise peaks — requires prior smoothing or h-maxima suppression.

**Simultaneous PSF fitting (DAOPHOT/ALLSTAR).** All sources in a frame
are fit simultaneously: the model is a linear combination of shifted
PSFs, solved by least squares or maximum likelihood. Handles severe
blending correctly in principle; cost scales as $O(N_{\rm src}^3)$ for
dense groups, motivating cell-based decomposition (divide frame into
subframes with overlap).

**Machine-learned deblending.** Deep networks trained on simulated
blends (e.g., scarlet — spectro-photometric deblending using
monotonicity constraints; or fully learned approaches) recover fluxes
and morphologies where classical methods fail. Scarlet enforces that
each galaxy's light profile is monotonic and symmetric — physically
motivated regularization that dramatically improves deblending fidelity
for extended sources.

### B.4 Star/Galaxy Classification

A special case of detection: separating point sources (stars) from
extended sources (galaxies). Classical discriminants:

- **Concentration index** $C = r_{80}/r_{20}$ or magnitude difference
  between apertures: point sources have $C \approx 2.3$–2.5; galaxies
  are more extended.
- **PSF residual**: fit a PSF model; stars leave no structured
  residuals, galaxies do.
- **Morphological parameters**: SExtractor's `SPREAD_MODEL`,
  `CLASS_STAR` (a neural-network classifier trained on shape
  parameters).

Modern approaches use deep CNNs on cutouts, reaching >99% accuracy for
bright sources; faint sources near the PSF limit remain ambiguous.

## Appendix C — Evaluation Methodology

### C.1 Injected-Source Completeness Tests

The gold standard for measuring detection performance is artificial
source injection: copy PSF-shaped sources of known flux onto blank
regions (or onto the real image, avoiding real sources), run the full
detection pipeline, and measure recovery fraction as a function of
input magnitude. This yields:

- **Completeness curve** $C(m)$: fraction recovered vs. magnitude.
- **Purity estimate**: $P = N_{\rm recovered\&real}/N_{\rm recovered}$,
  estimated by comparing detections at injected positions vs.
  detections elsewhere.
- **Flux bias**: systematic offset between injected and measured
  magnitudes — detection pipelines typically show a "flux boosting"
  bias at the detection threshold (Eddington bias) of 0.1–0.3 mag.

### C.2 Cross-Matching and Catalog Validation

Detection catalogs are validated by cross-matching against deeper or
space-based reference catalogs. Metrics: match fraction within a
search radius (typically 1–2 arcsec), magnitude-difference distribution
(should peak at zero with width = combined photometric error), and
spatial uniformity of unmatched sources (clusters of unmatched
sources indicate pipeline artifacts, e.g., scattered light regions).

### C.3 Performance Benchmarks

Detection throughput is reported in sources/sec/core or images/sec on
reference hardware. A modern CPU implementation (SEP + SExtractor)
processes a 4k×4k image in ~1–5 s single-threaded depending on source
density; GPU implementations (e.g., CUDA-accelerated SEP variants,
Deep-HiTS) achieve 10–50× speedups on detection+photometry, which
matters for Rubin's 2-second-per-visit alert requirement.

## Appendix D — Code Example: Complete Detection Pipeline

```python
import numpy as np
import sep
from astropy.io import fits
from astropy.wcs import WCS

def full_detection(img_path, catalog_path):
    data = fits.getdata(img_path).astype(np.float32)
    hdr  = fits.getheader(img_path)
    wcs  = WCS(hdr)

    # 1. Background estimate (mesh 64x64, filter 3x3)
    bkg = sep.Background(data, bw=64, bh=64, fw=3, fh=3)
    sub = data - bkg.back()

    # 2. Detection at 5 sigma, analysis at 3 sigma
    objs, seg = sep.extract(sub, 5.0, err=bkg.globalrms,
                            minarea=5, segmentation_map=True)

    # 3. Aperture photometry
    flux, fluxerr, flag = sep.sum_circle(sub, objs['x'], objs['y'],
                                       3.0, bkg.globalrms)

    # 4. World coordinates
    ra, dec = wcs.all_pix2world(objs['x'], objs['y'], 0)

    # 5. Write catalog
    import pandas as pd
    cat = pd.DataFrame({
        'ra': ra, 'dec': dec,
        'flux': flux, 'fluxerr': fluxerr,
        'flags': flag,
    })
    cat.to_csv(catalog_path, index=False)
    return cat
```

This minimal pipeline omits deblending, PSF photometry, and star/galaxy
classification — each covered above — but demonstrates the core
structure every production detector shares.

## Appendix E — Domain-Specific Detection Problems

### E.1 Time-Domain and Difference Imaging

Transient detection cannot rely on single-epoch source finding because
the sky is full of sources; it requires detecting *changes*. The
standard approach is image subtraction:

1. Build a deep reference image (stack of prior epochs).
2. Convolve the reference to match the seeing of the new image
   (Alard & Lupton 1990; Bramich 2008; ZOGY — Zackay, Ofek & Gal-Yam
   2016 — is the statistically optimal variant, performing the
   subtraction in Fourier space with proper noise propagation).
3. Subtract; significant positive residuals are transient candidates.
4. Reject artifacts via shape cuts (real transients are PSF-shaped;
   cosmic rays, satellites, and subtraction residuals are not).

ZOGY is notable because it is the only subtraction method that is
strictly optimal under the assumption of known PSFs and Gaussian
noise: it computes the difference image and its variance image
simultaneously, producing a proper significance map rather than a
residual image requiring ad-hoc thresholding.

### E.2 Radio Interferometric Detection
n
Radio images have fundamentally different noise properties: the dirty
beam (point-spread function) has strong sidelobes, and noise is
correlated on the scale of the synthesized beam. Detection therefore
operates on *cleaned* images or directly on visibilities. Algorithms
include:

- **CLEAN-based detection**: iterative peak-finding and subtraction in
  the image plane; sources are the components above a threshold.
- **Source-finding in visibility space**: for faint sources below the
  confusion limit, matched filtering in uv-space (e.g., stacking
  visibilities at known positions) achieves better sensitivity.
- **Multi-scale CLEAN** (Cornwell 2008): models sources as sums of
  Gaussians at multiple scales, essential for extended emission.
- **AEGEAN / PyBDSF**: standard source finders for radio surveys
  (GLEAM, EMU, VLASS) that fit Gaussians to islands of emission and
  decompose them into Gaussian components.

### E.3 Submillimeter and Far-Infrared Detection

Sub-mm surveys (SPT, ACT, Planck, Herschel) detect sources in maps
with large, correlated noise from atmospheric emission and detector
1/f noise. Techniques include:

- **Matched filtering with the beam**: the telescope beam is the PSF;
  convolution with the beam profile optimizes detection of point
  sources.
- **Multi-frequency extraction**: combining bands (e.g., 95/150/220 GHz
  for SPT) improves detection significance and enables spectral
  classification.
- **Cluster detection via matched filters**: galaxy clusters appear as
  extended decrements (Sunyaev–Zel'dovich effect) or increments
  (thermal dust emission); dedicated multi-scale matched filters
  (e.g., the MMF method) detect them optimally.

### E.4 X-ray and High-Energy Detection

X-ray detection differs because events are individual photons, not
pixels: a "source" is an overdensity of photon arrival positions.
Detection proceeds by:

1. Binning events into an image (or working in event space directly).
2. Convolving with the PSF (which varies with energy and off-axis
   angle — Chandra's PSF degrades from ~0.5" on-axis to ~10" at the
   field edge).
3. Wavelet-based detection (e.g., `wavdetect` in CIAO) for sources of
   varying extent.
4. Maximum-likelihood source characterization for faint sources
   (Bayesian blocks, Poisson likelihood ratios).

### E.5 Spectroscopic Detection

Spectral line detection is a 1D problem with the same formal structure:
test whether a pixel/voxel contains a line above continuum noise.
Challenges include variable spectral resolution, telluric absorption,
and the need to detect lines of unknown width. Algorithms include
matched filtering with Gaussian/Lorentzian kernels of varying width,
Bayesian line-fitting with reversible-jump MCMC for unknown line
count, and deep-learning classifiers for emission-line galaxies in
survey spectra (e.g., DeepHα, SPOC).

## Appendix F — Machine-Learning Detection Methods

### F.1 CNN-Based Source Detection

Convolutional neural networks applied to image cutouts can detect
sources at lower significance thresholds than classical methods because
they learn the full PSF morphology and local background context rather
than assuming a parametric model. Architectures:

- **YOLO/RetinaNet-style detectors**: single-stage detectors that
  predict bounding boxes and class probabilities in one pass; adapted
  for astronomical source detection in crowded fields.
- **U-Net segmentation**: pixel-level classification of "source vs.
  background"; naturally handles irregular morphologies and produces
  segmentation maps directly usable for photometry.
- **Vision Transformers**: emerging for catalog-level tasks but
  computationally expensive for full-survey images.

### F.2 Training Data and Domain Shift

The critical challenge is training data: real labeled examples are
scarce, so networks are trained on simulations (image simulators like
GalSim, PhoSim) with domain adaptation to bridge the sim-to-real gap.
Techniques include:

- **Domain randomization**: vary simulation parameters widely so the
  network learns invariances.
- **Self-supervised pretraining** on unlabeled survey images.
- **Active learning**: human labelers annotate the most uncertain
  network predictions, iteratively improving the model.

### F.3 Hybrid Classical+Learned Pipelines

Production systems increasingly combine both: classical detection for
completeness (guaranteed to find all above-threshold sources), learned
classification for purity (rejecting false positives and artifacts),
and learned photometry for accuracy on blends. The LSST Science
Pipelines already integrate machine-learned components for artifact
rejection and PSF reconstruction, with classical algorithms retained as
the backbone for interpretability and provenance.

## Appendix G — Detection in the Presence of Artifacts

### G.1 Artifact Taxonomy

False detections cluster around instrumental and environmental
artifacts:

- **Cosmic rays**: high-energy particles create sharp, PSF-unlike
  tracks; removed by multi-epoch comparison, shape cuts, or dedicated
  CNN classifiers.
- **Satellite trails**: linear features crossing the field; detected by
  Hough-transform-like line finders or morphological filters.
- **Bleeding and charge transfer**: bright sources saturate pixels
  causing trails along readout direction; masked regions exclude them.
- **Scattered light**: bright stars outside the field create diffuse
  glows and ghosts; modeled and subtracted during calibration.
- **Fringing**: thin-film interference in near-IR detectors creates
  quasi-periodic patterns; removed by fringe-frame subtraction.
- **Diffraction spikes**: bright stars produce cross-shaped spikes;
  masked via geometric models of the telescope spider.

### G.2 Masking Strategy

Rather than attempting to detect and remove every artifact, production
pipelines maintain explicit mask images: pixels flagged as unusable
(saturation, cosmic rays, bad columns, scattered light) are excluded
from detection and photometry. Masks are propagated through the pipeline
so that catalog quality flags reflect the masking decisions — a source
near a masked region has degraded photometry and should carry a flag.

### G.3 Detection Threshold Optimization

The optimal threshold balances completeness vs. purity for the science
goal. For rare-object searches (high-z quasars, strong lenses), a lower
threshold with aggressive false-positive rejection downstream may be
preferred; for statistical samples (galaxy luminosity functions),
high purity matters more. Pipelines expose threshold parameters and
report completeness/purity curves so users can choose operating points
post-hoc rather than re-running detection.

## Appendix H — HPC and Scaling Considerations

### H.1 Parallelization Strategies

Source detection parallelizes naturally across images (embarrassingly
parallel) and, within an image, across spatial tiles with halo regions
for boundary effects. Production pipelines use:

- **Task-level parallelism**: each image or image cutout is an
  independent task on a cluster node.
- **Within-image parallelism**: convolution and labeling operations
  are parallelized with OpenMP or GPU kernels.
- **Streaming pipelines**: for real-time surveys (ZTF, Rubin alerts),
  detection runs on GPU as images arrive, with sub-second latency
  requirements.

### H.2 Memory and I/O

Detection is memory-bound: a 4k×4k float32 image is 64 MB, and
intermediate products (background, filtered, segmentation maps) multiply
that. Production pipelines use:

- **Memory-mapped I/O** for large images.
- **Chunked processing** for images larger than RAM.
- **Compressed intermediate formats** (FITS with compression, or
  in-memory float16 where precision allows).

### H.3 GPU Acceleration

Modern detection pipelines increasingly use GPUs for:

- **Convolution**: matched filtering and PSF convolution via cuDNN or
  custom CUDA kernels.
- **Connected-component labeling**: parallel union-find on GPU.
- **Neural-network detection**: CNN inference is naturally GPU-bound.

The Rubin/LSST alert pipeline requires processing each 3.2-gigapixel
image in under 60 seconds, achievable only with GPU-accelerated
detection and subtraction — a driving force behind the field's GPU
adoption.

## Appendix I — Detection Metrics and Statistical Properties

### I.1 Completeness and Purity Definitions

For a detection catalog $D$ and truth catalog $T$:

- **Completeness**: $C = |D \cap T| / |T|$ — fraction of true sources
  detected.
- **Purity** (or reliability): $P = |D \cap T| / |D|$ — fraction of
  detections that are real.
- **False discovery rate**: $\mathrm{FDR} = 1 - P$.

In practice, completeness is measured via injected sources (Section C.1)
and purity via cross-matching to deeper reference data or via the
number of unmatched detections in blank fields. Both are functions of
flux: completeness rises from 0 to 1 over ~2 magnitudes around the
survey limit; purity is high at bright magnitudes and degrades near
the detection threshold.

### I.2 Flux Bias and Eddington Bias

Detected sources near the threshold are preferentially those with
upward noise fluctuations — a selection effect called **Eddington
bias**. The measured flux distribution is biased high by approximately

$$\Delta m \approx -1.25 \log_{10}\left(1 + \frac{\sigma_{\rm noise}^2}{F^2}\right)$$

for Gaussian noise, reaching ~0.2–0.4 mag at the 5σ limit. Corrections
are applied statistically (e.g., Bayesian flux de-biasing) or by
reporting completeness-corrected number counts rather than individual
fluxes.

### I.3 Astrometric Accuracy of Detections

Detection positions have uncertainties dominated by photon noise for
faint sources and by centroiding algorithm for bright ones. The
centroid uncertainty scales as

$$\sigma_x \approx \frac{\theta}{\mathrm{S/N}}$$

where $\theta$ is the seeing/FWHM. For a 5σ detection with 1" seeing,
$\sigma_x \approx 0.2"$ — adequate for catalog cross-matching but
insufficient for precision astrometry (which requires PSF fitting or
centroiding on unsaturated, high-S/N sources). Production pipelines
report both detection positions and refined astrometric positions from
separate tasks.

### I.4 Catalog Quality Flags

Every detection should carry flags indicating measurement quality:

- **Blending flag**: source overlaps with neighbor(s) within some
  radius; photometry may be biased.
- **Saturation flag**: source exceeds linear range; flux is lower limit.
- **Edge flag**: source near image boundary; photometry incomplete.
- **Artifact flag**: source coincides with known artifact (cosmic ray,
  satellite trail, diffraction spike).
- **Low-S/N flag**: detection significance below some threshold;
  completeness unreliable.

These flags propagate through downstream analysis; catalog users must
filter on them for statistical samples. The LSST Science Pipelines
catalog schema includes dozens of such flags per source, reflecting the
maturity of this aspect of pipeline design.

### I.5 Future Directions in Detection

Detection remains an active research area. Promising directions
include:

- **End-to-end learned detection**: training networks directly on
  raw images to produce catalogs, bypassing explicit background
  estimation and detection steps.
- **Uncertainty-aware detection**: producing probabilistic catalogs
  with per-source detection probabilities rather than binary
  detections.
- **Multi-epoch joint detection**: detecting sources that are
  individually below threshold but significant when combined across
  epochs (stacked detection).
- **Foundation models**: large pretrained models on astronomical
  images that can be fine-tuned for detection tasks with minimal
  labeled data.

The overarching theme across all detection methods is the trade-off
between completeness and purity, mediated by threshold choice, algorithm
complexity, and computational cost. Classical methods offer
interpretability and guaranteed completeness above a known threshold;
learned methods offer higher purity and better performance on complex
morphologies at the cost of opacity and potential biases from training
data. The field's trajectory is toward hybrid systems that combine the
strengths of both, with rigorous injected-source testing to quantify
performance on every survey. As survey volumes grow to billions of
sources per release, even small improvements in detection efficiency —
a few percent more completeness at fixed purity, or a factor of two
reduction in false positives — translate into millions of correctly
classified objects and correspondingly cleaner science samples.
Detection is no longer a preprocessing step but a core scientific
instrument whose systematic errors directly shape the statistical
properties of every downstream measurement. Every catalog ever
published inherits the detection choices — threshold, deblending
algorithm, artifact masking, star/galaxy separation — made by the
pipeline authors; understanding those choices is therefore prerequisite
to interpreting any statistical result derived from the catalog.

## 14. Bibliography

### Books
- Ivezic, Z., et al. (2014). *Statistics, Data Mining, and Machine
  Learning in Astronomy*. Princeton University Press.
- Bertin, E., & Arnouts, S. (1996). SExtractor. *A&AS*, 117, 393.

### Original papers
- Bertin, E., & Arnouts, S. (1996). SExtractor. *A&AS*, 117, 393.
- Stetson, P. B. (1987). DAOPHOT. *PASP*, 99, 191.
- Stetson, P. B. (1992). ALLSTAR. *JRASC*, 86, 19.
- Bertin, E., et al. (2002). SExtractor updates. *ASP Conf. Ser.*,
  281, 228.
- Lupton, R., et al. (2001). SDSS photometric pipeline. *AJ*, 121,
  1216.
- Ivezic, Z., et al. (2019). LSST Science Pipelines. *ApJ*, 873,
  111.
- Irwin, M., et al. (2004). SExtractor for wide-field surveys.
  *SPIE*, 5489, 411.
- Melchior, P., et al. (2018). Deep learning for deblending.
  *A&A*, 616, A73.
- Lanusse, F., et al. (2018). Deep learning for weak lensing
  shape measurement. *A&A*, 619, A77.

### Web resources
- sep.readthedocs.io; astropy.org (photutils); sExtractor
  documentation; LSST Science Pipelines.

## 15. Glossary

- **Source detection** — identifying discrete objects in images.
- **SExtractor** — Source Extractor software.
- **DAOPHOT** — PSF-fitting photometry code.
- **PSF** — point-spread function.
- **Deblending** — separating overlapping sources.
- **Completeness** — fraction of true sources detected.
- **Reliability** — fraction of detections that are real.
- **Matched filter** — optimal detection kernel.
- **Difference imaging** — transient detection via image subtraction.
- **Real/bogus** — classification of transient candidates.
- **Injection-and-recovery** — validation via artificial sources.
- **Crowded field** — high source density region.

## 16. Equation and Symbol Index

- Detection threshold: S/N > 5σ.
- Gaussian false-positive: P(|x|>5σ) ≈ 3×10⁻⁷.
- SExtractor detection: background → convolve → threshold →
  connected components → deblend → photometry.
- DAOPHOT: PSF model + simultaneous fitting.
- Completeness = N_detected/N_true.
- Reliability = N_true/N_detected.

## 17. Suggested Further Study

- Bertin & Arnouts (1996) for SExtractor.
- Stetson (1987) for DAOPHOT.
- The LSST Science Pipelines papers for industrial-scale detection.
- The deep-learning detection papers for modern methods.

