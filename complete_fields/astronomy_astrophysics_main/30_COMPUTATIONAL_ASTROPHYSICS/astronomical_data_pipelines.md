---
domain_id: AA-30-519
title: Astronomical Data Pipelines
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/astronomical_data_pipelines.md
document_type: document
last_reviewed: 2026-11-24
---

# Astronomical Data Pipelines

## Abstract

Astronomical data pipelines transform raw telescope telemetry into
science-ready data products: calibrated images, source catalogs,
spectra, and time-series. They are among the largest software systems
in astronomy, processing petabytes from surveys like SDSS, DES, HSC,
LSST, Euclid, and JWST. A pipeline orchestrates instrument-specific
calibration, astrometric and photometric calibration, image
processing, source detection, catalog generation, and quality
assurance. This treatise covers the pipeline architecture (data
flow, orchestration, parallelization), the major stages (calibration,
astrometry, photometry, spectroscopy, time-domain), the software
frameworks (Astropy, CASU, NOIRLab pipelines, LSST Science Pipelines,
JWST pipeline, ALMA pipeline), the data-management infrastructure
(archives, databases, cloud computing), and the reproducibility and
provenance challenges that define modern survey astronomy.

**Keywords:** data pipeline, data reduction, calibration, astrometry,
photometry, catalog generation, LSST, JWST, ALMA, archive, database,
provenance, reproducibility

## 1. Definition and Scope

An astronomical data pipeline is an automated software system that
processes raw observational data into science-ready products. The
scope includes:

- **Optical/IR imaging**: bias/dark/flat correction, astrometry,
  photometry, source detection, catalog generation.
- **Spectroscopy**: wavelength calibration, flux calibration, sky
  subtraction, spectral extraction, redshift measurement.
- **Radio interferometry**: calibration, imaging, deconvolution,
  source extraction.
- **Time-domain**: difference imaging, alert generation, transient
  classification.
- **Space missions**: instrument-specific pipelines (JWST, HST,
  Chandra, XMM-Newton, Gaia, Planck).

## 2. Pipeline Architecture

### 2.1 Data flow

```
Raw data → Calibration → Astrometry → Photometry → Source detection
         → Catalog generation → Quality assurance → Archive
```

Each stage consumes the output of the previous; errors propagate
downstream. Pipeline design must balance accuracy, speed, and
robustness.

### 2.2 Orchestration and parallelization

Modern pipelines process millions of images; they require:

- **Workflow engines**: Pegasus, Balsamiq, Airflow, Luigi for
  orchestrating thousands of tasks.
- **Parallelization**: MPI for cluster computing, Spark for big
  data, GPU acceleration for image processing.
- **Data locality**: keeping data near compute to avoid I/O
  bottlenecks.
- **Fault tolerance**: checkpointing, retry logic, idempotent
  tasks.

### 2.3 Provenance and reproducibility

Every data product should carry metadata: software version, input
parameters, calibration files, processing timestamp. Provenance
enables reproducibility and debugging.

## 3. Pipeline Stages

### 3.1 Calibration

- **Bias/dark correction**: subtract instrumental offsets.
- **Flat-fielding**: correct pixel-to-pixel sensitivity variations.
- **Fringe correction**: remove interference patterns (IR).
- **Illumination correction**: correct large-scale sensitivity
  gradients.
- **Cosmic-ray rejection**: identify and mask cosmic-ray hits.
- **Bad pixel masking**: flag dead/hot pixels.

### 3.2 Astrometry

- **WCS solution**: world coordinate system mapping pixel → sky.
- **Reference catalogs**: Gaia DR3 provides the astrometric
  reference frame.
- **Distortion correction**: model optical distortions.
- **Proper motion**: for time-series data.

### 3.3 Photometry

- **Aperture photometry**: flux within circular/elliptical apertures.
- **PSF photometry**: fit point-spread function for crowded fields.
- **Model photometry**: fit parametric models (Sérsic, exponential).
- **Aperture corrections**: correct for finite aperture.
- **Photometric calibration**: convert counts → magnitudes using
  standard stars.

### 3.4 Source detection and cataloging

- **Detection**: thresholding, matched filtering, ML detection.
- **Deblending**: separating overlapping sources.
- **Morphology**: concentration, asymmetry, Gini, M20.
- **Star–galaxy separation**: classify point vs. extended.
- **Photometric redshifts**: estimate z from broadband photometry.

### 3.5 Spectroscopy

- **Wavelength calibration**: pixel → wavelength mapping.
- **Flux calibration**: counts → flux density.
- **Sky subtraction**: remove night-sky emission.
- **Spectral extraction**: optimal extraction of 1D spectra.
- **Redshift measurement**: cross-correlation with templates.

## 4. Major Pipelines and Software

### 4.1 Optical/IR imaging

- **SDSS pipeline** (Lupton et al. 2001): photometric pipeline for
  Sloan Digital Sky Survey.
- **DES pipeline** (Morganson et al. 2018): Dark Energy Survey
  image processing.
- **HSC pipeline** (Bosch et al. 2018): Hyper Suprime-Cam pipeline
  for Subaru Strategic Program.
- **LSST Science Pipelines** (Ivezic et al. 2019): Rubin
  Observatory's industrial-scale pipeline.
- **Astropy/photutils**: Python-based photometry tools.
- **SExtractor/SEP**: source detection and photometry.
- **ProFound**: R-based source detection.

### 4.2 Spectroscopy

- **SDSS spectroscopic pipeline**: 2D→1D spectral extraction,
  redshift measurement.
- **DESI pipeline**: Dark Energy Spectroscopic Instrument.
- **LAMOST pipeline**: Chinese survey spectroscopic reduction.
- **JWST pipeline**: space-based spectroscopy.
- **PypeIt**: Python spectroscopic reduction.

### 4.3 Radio interferometry

- **CASA**: Common Astronomy Software Applications (NRAO).
- **WSClean**: wide-field imaging.
- **DPPP**: LOFAR pipeline.
- **ALMA pipeline**: ALMA-specific calibration and imaging.

### 4.4 Space missions

- **JWST pipeline**: STScI's calibration and reduction software.
- **HST pipeline**: legacy calibration.
- **Chandra pipeline**: X-ray data reduction.
- **XMM-Newton pipeline**: ESA X-ray pipeline.
- **Gaia pipeline**: astrometric and photometric processing.
- **Planck pipeline**: CMB data reduction.

## 5. Data Management and Archives

### 5.1 Archives

- **MAST**: Mikulski Archive for Space Telescopes (HST, JWST,
  Kepler, TESS).
- **NOIRLab Archive**: Gemini, CTIO, KPNO data.
- **ESO Archive**: VLT, ALMA, VISTA.
- **IRSA**: NASA infrared archive.
- **HEASARC**: NASA high-energy archive.
- **CADC**: Canadian Astronomy Data Centre.
- **SKA archives**: future Square Kilometre Array.

### 5.2 Databases

- **CasJobs/CasJobs**: SDSS catalog database.
- **DES database**: Dark Energy Survey catalog.
- **HSC database**: Subaru Hyper Suprime-Cam.
- **Gaia Archive**: ESA Gaia catalog.
- **VizieR/CDS**: astronomical catalog archive.
- **NED/IPAC**: NASA/IPAC Extragalactic Database.
- **SIMBAD**: CDS astronomical database.

### 5.3 Cloud computing

- **AWS, Google Cloud, Azure**: hosting survey data and
  processing.
- **LSST Data Facility**: Rubin Observatory's data facility.
- **European Open Science Cloud**: EuroHPC/ESA cloud.

## 6. Reproducibility and Provenance

### 6.1 Software versioning

- **Git**: version control for pipeline code.
- **Containers**: Docker/Singularity for reproducible environments.
- **Software releases**: tagged versions with DOI archiving.

### 6.2 Data provenance

- **FITS headers**: metadata embedded in data files.
- **Pipeline logs**: record of all processing steps.
- **Calibration files**: versioned calibration data.
- **Processing parameters**: recorded in headers or databases.

### 6.3 Reproducibility challenges

- **Proprietary software**: some pipelines are closed-source.
- **Hardware dependence**: results may vary with CPU/GPU.
- **Random seeds**: stochastic algorithms need fixed seeds.
- **Data versioning**: ensure consistent data products.

## 7. Quality Assurance

- **Automated checks**: image quality metrics, photometric
  consistency, astrometric residuals.
- **Human inspection**: visual review of problematic images.
- **Cross-validation**: compare overlapping observations.
- **Statistical tests**: number counts, color distributions,
  spatial uniformity.
- **External validation**: compare to independent surveys.

## 8. Major Scientific Contributors

- **Z. Ivezic** — LSST Science Pipelines.
- **R. Lupton** — SDSS photometric pipeline.
- **J. Bosch** — HSC pipeline.
- **E. Bertin** — SExtractor, SWarp.
- **P. Stetson** — DAOPHOT.
- **NRAO CASACORE team** — CASA.
- **STScI** — JWST/HST pipelines.
- **ESO** — ALMA, VLT pipelines.
- **Gaia DPAC** — Gaia data processing.

## 9. Representative Case Studies

- **SDSS DR17** [MULTI-OBSERVATION SUPPORTED]: ~500 million
  sources; photometric calibration to ~1%.
- **DES Year 3** [MULTI-OBSERVATION SUPPORTED]: ~700 million
  sources; weak-lensing shape catalog.
- **HSC-SSP PDR3** [MULTI-OBSERVATION SUPPORTED]: ~300 million
  sources; deep optical imaging.
- **JWST ERS** [MULTI-OBSERVATION SUPPORTED]: first deep
  images; pipeline calibration validated.
- **Gaia DR3** [MULTI-OBSERVATION SUPPORTED]: ~1.8 billion
  sources; astrometry to ~0.02 mas.
- **LSST first light** [PRELIMINARY]: pipeline commissioning
  ongoing.

## 10. Current Research Frontiers

- **Real-time processing**: LSST alert stream within 60 seconds.
- **Machine learning pipelines**: ML-based source detection,
  classification, anomaly detection.
- **Cloud-native pipelines**: serverless computing for survey
  processing.
- **Multi-messenger pipelines**: combining GW, EM, neutrino data.
- **Provenance standards**: W3C PROV, FAIR data principles.

## 11. Uncertainties and Limitations

- Pipeline systematics can propagate to science results;
  calibration errors are often underestimated.
- Different pipelines produce different catalogs; cross-survey
  comparisons require careful matching.
- Deblending and crowded-field photometry remain challenging.
- Pipeline software is complex; bugs can affect entire surveys.
- Reproducibility is limited by proprietary software and
  hardware dependence.

## 12. Unsolved Problems

- Unified pipelines across all wavelengths and surveys.
- Real-time processing at exascale data rates.
- Automated quality assurance for billion-object catalogs.
- Standardized provenance and reproducibility frameworks.
- Pipeline validation for next-generation surveys.

## Appendix A — Pipeline Architecture Deep Dive

### A.1 The Staged-Pipeline Model

Most production astronomical pipelines are organized as a directed acyclic
graph (DAG) of tasks, not as a linear script. Each task consumes one or
more upstream data products, applies a well-defined transformation, and
writes a versioned output. The DAG model matters for three reasons:

1. **Incremental reruns.** When a calibration file is revised, only the
   downstream subgraph that depends on it must be re-executed. A linear
   script forces a full re-reduction.
2. **Provenance.** Because every edge is an explicit dependency, the
   pipeline can record exactly which versions of which inputs produced
   each output — the foundation of reproducibility.
3. **Parallelism.** Independent branches of the DAG can be scheduled
   concurrently across a cluster.

In the LSST Science Pipelines, this DAG is materialized by the "Butler"
data-repository abstraction: tasks declare required dataset types and
produce named outputs; the orchestrator (the `PipelineExecutor`, later
`BatchedPipelineExecutor`) resolves dependencies automatically. A typical
visit-level processing chain for one sky patch might look like:

```
raw_visit_image
  → IsrTask            (instrument signature removal: bias, dark, flat,
                        crosstalk, brighter-fatter, CTI)
  → CalibrateTask      (photometric + astrometric calibration via refcat)
  → AssembleCoaddTask  (warping, background matching, coaddition)
  → DetectionTask      (source detection on coadd)
  → MeasureTask        (forced + PSF + aperture photometry, shape)
  → WriteCatalogTask   (Parquet/SQLite catalog)
```

Each arrow is a data product persisted through the Butler, so a failed
coaddition does not invalidate the (expensive) ISR stage.

### A.2 Chunking and embarrassingly-parallel decomposition

Surveys are partitioned spatially into tract/patch/tensor cells (LSST:
tract = ~1.6° region of sky; patch = ~0.7 arcmin working cell; visit = one
telescope exposure). Processing at patch scale converts a monolithic job
into thousands of independent ~10-minute tasks — the granularity at which
cluster schedulers operate best. Two subtleties are worth noting:

- **Halo regions.** Operations like background estimation, PSF
  determination, and deblending require context beyond the patch border.
  Pipelines solve this by processing an expanded "bbox with halo" and
  discarding edge pixels, trading ~30–50% redundant computation for
  correctness at boundaries.
- **Memory ceilings.** Coadded images at LSST depth are ~10k×10k pixels
  per band; intermediate float32 images consume ~400 MB each. Pipelines
  use tile-based (streaming) algorithms — e.g., coaddition is performed in
  4k×4k tiles with a small overlap — to keep resident memory under a few
  GB per task.

### A.3 Failure Handling and Idempotence

Production pipelines process billions of images over a decade; hardware
and software failures are routine, not exceptional. Design rules that
emerged empirically:

- **Idempotent tasks.** Re-running a task on the same inputs must produce
  byte-identical outputs (or at least scientifically identical results).
  Random number generators are seeded deterministically from a hash of
  the input dataset identifier.
- **Checkpointing at task boundaries.** Because tasks are the unit of
  persistence, a crashed job loses at most one task of work.
- **Quarantine and retry.** Pathological inputs (cosmic-ray storms,
  satellite trails, guide-star failures) are flagged and quarantined
  rather than allowed to poison a batch. The LSST pipeline maintains a
  "butler quarantine" table linking bad dataset IDs to human-readable
  reasons.
- **Partial-result toleration.** Survey-level products (e.g., the annual
  data release) must be publishable even if a small fraction of visits
  failed; the pipeline tracks completeness statistics per tract.

### A.4 Worked Example: DAG Scheduling in Snakemake

A minimal reduction DAG for a single instrument, expressed in Snakemake,
illustrates the pattern (illustrative pseudo-rules, not a drop-in
pipeline):

```python
rule bias:
    input:  "raw/{visit}.fits"
    output: "cal/{visit}_biassub.fits"
    shell:  "reduce.py bias {input} {output}"

rule flat_correct:
    input:  bias="cal/{visit}_biassub.fits",
            flat="cal/flat_{filter}.fits"
    output: "cal/{visit}_flat.fits"
    shell:  "reduce.py flat {input.bias} {input.flat} {output}"

rule photometry:
    input:  img="cal/{visit}_flat.fits",
            cat="cal/refcat_{filter}.csv"
    output: "cat/{visit}_phot.csv"
    shell:  "phot.py {input.img} {input.cat} {output}"
```

Running `snakemake --cores 64 cat/` schedules only the tasks required for
the requested outputs, retries transient failures, and produces a
provenance graph from the rule dependencies.

## Appendix B — Calibration Mathematics

### B.1 The Master Calibration Equation

For a raw pixel value $D$ (in ADU or DN), the calibrated flux $F$ is

$$F = \frac{D - B - D_{\rm dark}}{G \cdot F_{\rm flat}} \cdot ZP \cdot t_{\rm exp}$$

where $B$ is the bias frame (zero-second exposure), $D_{\rm dark}$ is the
dark current (electrons/s × exposure time), $G$ is the gain
(e⁻/ADU), $F_{\rm flat}$ is the normalized flat-field response, $ZP$ is
the photometric zeropoint, and $t_{\rm exp}$ is the exposure time. Each
term addresses a distinct instrumental effect:

- **Bias** is the electronic offset of the readout chain; it is stable on
  hour timescales and is usually measured with a stack of zero-second
  exposures.
- **Dark current** is thermally generated charge; it scales linearly
  with exposure time and exponentially with detector temperature
  ($\propto e^{-E_g/2kT}$ for the dominant generation mechanism).
- **Flat-fielding** corrects pixel-to-pixel quantum-efficiency
  variations, vignetting, and dust shadows on optical surfaces. Flats are
  normalized so that the median response is unity.
- **Zeropoint** converts detector units to physical flux; it is derived
  by observing photometric standard stars of known magnitude.

### B.2 Photometric Calibration Chains

Two regimes exist. In **relative (differential) photometry**, the target
is compared against comparison stars in the same field; atmospheric
extinction and airmass cancel to first order. In **absolute
photometry**, the instrumental magnitude

$$m_{\rm inst} = -2.5\log_{10}(F) + C$$

is tied to a standard system (e.g., AB or Vega) through observations of
flux standards. The extinction correction uses the plane-parallel
atmosphere approximation:

$$m_0 = m_{\rm inst} - k_\lambda \cdot X,$$

where $X = \sec z$ is the airmass (zenith distance $z$) and $k_\lambda$
is the extinction coefficient in magnitudes per airmass, typically
0.1–0.4 mag in optical bands and much smaller in the near-infrared
except within telluric absorption bands. For wide-field surveys, a
per-CCD or per-amplifier zeropoint map is fit nightly because atmospheric
transparency and detector response drift.

### B.3 Astrometric Calibration

Astrometry maps detector $(x, y)$ to sky $(\alpha, \delta)$. Modern
pipelines solve a World Coordinate System (WCS) of the form

$$\alpha = f_\alpha(x, y; \theta), \qquad \delta = f_\delta(x, y; \theta)$$

where $f$ is typically a degree-3 polynomial plus a scale/rotation
(SIP distortion terms) or a full TPV (tangent-plane with polynomial
velocity) projection. The fit is performed against a reference catalog
(Gaia DR3 for optical, 2MASS for near-IR, ICRF for radio) using
iterative sigma-clipped least squares. The quality metric is the
scatter of residuals: Gaia-based calibrations routinely achieve
<10 mas RMS per coordinate for ground-based imaging, and space missions
achieve sub-milliarcsecond absolute astrometry.

### B.4 Worked Numerical Example: Zeropoint Determination

Suppose a standard star of known AB magnitude $m_{AB} = 15.00$ is
observed through a filter with effective width giving a reference flux
$f_\nu = 3631\ \mathrm{Jy} \times 10^{-0.4 m_{AB}}$.

For $m_{AB}=15$: $f_\nu = 3631 \times 10^{-6} = 3.631\times10^{-3}$ Jy
$= 3.631$ mJy.

If the pipeline measures $F = 2.50\times10^5$ electrons in the aperture
over $t_{\rm exp} = 60$ s, the count rate is $r = 4167$ e⁻/s. With a
discrete bandpass, converting to flux requires the band-averaged
zeropoint; the pipeline instead reports the instrumental magnitude and
solves for the nightly zeropoint $ZP$ such that

$$m_{AB} = -2.5\log_{10}(r/t_{\rm norm}) + ZP,$$

yielding a single anchor point per exposure; dozens of standards per
field constrain $ZP$ spatially and temporally.

## Appendix C — Orchestration, Provenance, and Quality Assurance

### C.1 Workflow Engines in Production

Beyond DAG libraries, observatories operate workflow engines that handle
dependencies across data releases: Pegasus (used for LIGO/Virgo and
NASA missions), HTCondor (OSG), Kubernetes-based job runners (Rubin's
USDF deployment uses a Kubernetes control plane for the prompt
processing cluster), and bespoke systems (the JWST pipeline runs inside
the STScI operational archive infrastructure). The choice criteria are:
hidden parallelism extraction, data-locality awareness, fault tolerance,
and audit trails.

### C.2 Provenance Capture

Every published data product should carry, at minimum: software version
(container digest or git commit), configuration parameters, input dataset
IDs with checksums, calibration reference versions, and the wall-clock
and environment of execution. Standards now emerging: the W3C PROV data
model, RO-Crate for packaging research objects, and the FAIR
principles' emphasis on persistent identifiers. In practice, survey
pipelines stamp FITS headers with `SOFTVER`, `CALIBVER`, and dataset UUIDs;
science archives expose provenance through TAP services.

### C.3 Quality Assurance Metrics

Pipelines monitor both per-image and ensemble statistics:

- **Image quality**: seeing FWHM, sky background level and its RMS,
  photometric zeropoint scatter vs. airmass, astrometric residual RMS,
  cosmic-ray and satellite-trail contamination fraction.
- **Catalog quality**: number counts vs. expectation, stellar locus
  width in color–color space, PSF magnitude residuals, forced-photometry
  outlier rates.
- **Operational quality**: task failure rate, queue depth, data-ingest
  lag, storage headroom.

Anomalies trigger alerts rather than silent corruption — e.g., a sudden
increase in background RMS may indicate scattered moonlight or a cryostat
fault upstream.

## Appendix D — Advanced Topics

### D.1 Time-Domain Pipelines

Time-domain surveys (ZTF, Rubin LSST, GOTO) add alert-broker
requirements: difference imaging must run within minutes of exposure to
enable rapid follow-up of transients. The image-subtraction pipeline
(alantools/alert pipelines) performs PSF-matched subtraction of a deep
reference image, detects significant positive/negative residuals, and
publishes alerts to brokers (ALeRCE, Lasair, ANTARES). Latency budgets
dominate design: the entire chain from shutter close to alert
publication is engineered to <60 s for Rubin.

### D.2 Multi-Messenger and Cross-Survey Pipelines

Gravitational-wave and neutrino events trigger Target-of-Opportunity
observations; pipelines must ingest external notices (GCN notices),
rapidly query archives (TNS, CDS), and schedule follow-up — a
cross-facility orchestration problem rather than a single-instrument one.

### D.3 Machine-Learning Integration

Modern pipelines embed learned components: artifact rejection
(cosmic rays, satellite trails, ghosts), PSF reconstruction, and
photometric redshift estimation. The architectural challenge is
versioning models alongside code and propagating model provenance into
data products — a problem analogous to software provenance but with
learned parameters as the artifact.

### D.4 Cloud-Native Survey Processing

Rubin's US Data Facility processes LSST data on commercial cloud
infrastructure; pipelines were redesigned around object storage
(S3-compatible) and serverless/container execution. Key adaptations:
idempotent task design, elimination of shared-filesystem assumptions,
and cost-aware scheduling (spot instances for reprocessable bulk work).

## Appendix E — Detailed Algorithms and Worked Examples

### E.1 Background Estimation: The Two-Pass Mesh Method

Sky-background estimation is the most consequential "boring" step in
image reduction because every downstream flux depends on it. The standard
approach (used in SExtractor, the LSST `BackgroundTask`, and most survey
pipelines) is a mesh-based estimator:

1. Divide the image into a grid of cells (typically 64×64 or 128×128
   pixels).
2. In each cell, collect unmasked pixel values and compute a robust
   statistic — usually the median or a sigma-clipped mean.
3. Reject cells whose values deviate strongly from their neighbors
   (these contain sources or artifacts).
4. Interpolate the surviving cell values onto the full image grid —
   typically with a low-order polynomial or a 2D spline — producing a
   smooth background map $B(x,y)$.
5. Subtract $B(x,y)$ from the image and propagate its uncertainty.

A subtlety: the mesh size must be larger than the largest background
structures of interest but small enough to track real gradients. For
wide-field cameras with scattered light, a single mesh pass is
insufficient; pipelines iterate (estimate → mask sources → re-estimate)
typically 2–3 times. The LSST pipeline uses a `BackgroundAlgorithm`
pluggable interface supporting constant, grid, and vignette-aware
modes.

**Worked example.** For a 4k×4k image with 128-pixel cells there are
32×32 = 1024 cells, each with 16,384 pixels. Computing per-cell medians
via `numpy.median` on masked arrays costs ~10–30 ms per cell in pure
NumPy; vectorizing with `numpy.partition` along axes reduces total time
to ~100 ms. For 200,000 LSST visits × 6 bands this is ~33 billion cell
statistics — the reason production pipelines implement the estimator in
C++/Rust with SIMD and process cells in parallel.

### E.2 Source Detection as Matched Filtering

Detection theory frames source finding as a hypothesis test: under
$H_0$ the pixel values are pure noise $n \sim \mathcal{N}(0, \sigma^2)$;
under $H_1$ a source adds a known profile $s(x,y)$. The optimal
(NEP — Neyman–Pearson) detector is the matched filter: convolve the
image with the PSF and threshold the result at the desired false-alarm
rate. In practice:

$$\mathrm{SNR}(x,y) = \frac{(I * P)(x,y)}{\sigma_{\rm local} \sqrt{\sum P^2}}$$

where $P$ is the normalized PSF kernel and $I$ the background-subtracted
image. SExtractor approximates this by convolving with a small Gaussian
("filter" of FWHM ≈ seeing) rather than the full PSF, then finding
connected regions above `DETECT_THRESH` (typically 1.5–5σ) and
re-measuring them at a higher `ANALYSIS_THRESH`. The two-threshold
scheme prevents noise spikes from creating spurious faint objects while
preserving faint flux in the wings of bright objects.

**False-alarm calibration.** For Gaussian noise, a threshold of $n\sigma$
on $N$ independent resolution elements gives an expected false count
$N \cdot \Phi(-n)$, where $\Phi$ is the normal CDF. With $N \approx
10^7$ beams per image and $n = 5$, $\Phi(-5) \approx 2.9\times10^{-7}$,
so ~3 false positives per image — matching observed SExtractor behavior.
Correlated noise (resampling, compression) invalidates the Gaussian
assumption; pipelines calibrate thresholds empirically on blank fields.

### E.3 Deblending and Segmentation

When two sources overlap, a single connected region above threshold
contains multiple objects. The classical approach (SExtractor `DEBLEND_*`
parameters) uses multi-thresholding: re-threshold the segment at a
sequence of higher levels; each level may split the parent into children
by watershed-like partitioning, with flux assigned proportionally. The
LSST pipeline instead uses a footprint-based approach: detect on a
significance map, then solve for fluxes of overlapping sources
simultaneously via least-squares template fitting — closer in spirit to
DAOPHOT's all-at-once PSF photometry and far more robust in crowded
fields (globular clusters, Galactic plane).

### E.4 Astrometric Refinement via Reference Matching

Initial WCS solutions from the telescope pointing model are typically
off by arcseconds. Refinement proceeds by:

1. Extracting bright sources from the science image.
2. Querying a reference catalog (Gaia DR3, 2MASS, or a survey-specific
   refcat) within the image footprint.
3. Matching sources by nearest-neighbor in a trial transformation
   (using triangle matching or a simple translation+rotation search).
4. Fitting a refined WCS (usually TPV or SIP) with iterative
   sigma-clipping at 3σ.
5. Writing the refined WCS into the image header (`A_0_2`, `B_0_2`,
   `AP_0_2` SIP terms or `PV`/`TPV` coefficients).

Convergence is declared when the residual RMS stops improving; typical
LSST single-visit astrometric precision is ~50–100 mas in good
conditions.

### E.5 Photometry: Aperture vs. PSF vs. Forced

- **Aperture photometry** sums pixels within a fixed radius (e.g.,
  2×FWHM) after local background subtraction; the aperture correction is
  derived from bright isolated stars. Simple, robust, but biased for
  blended sources.
- **PSF photometry** fits the known PSF model to each source, often
  simultaneously for all overlapping sources in a cell. More accurate
  in crowded fields; requires a good PSF model per exposure.
- **Forced photometry** measures flux at positions known from a deep
  reference catalog (e.g., coadd positions) on every visit — the
  standard for time-domain work because it removes detection
  nondeterminism and enables consistent light curves.

The LSST pipeline performs all three: `SdssCentroidAlgorithm`,
`PsfAlgorithm`, and forced-measurement tasks, storing results in the
same catalog schema for uniform access.

### E.6 Minimal Worked Pipeline in Python (Astropy + SEP)

```python
import numpy as np
from astropy.io import fits
from astropy.stats import sigma_clipped_stats
import sep

def reduce_image(raw_path, flat_path):
    raw  = fits.getdata(raw_path).astype(np.float32)
    flat = fits.getdata(flat_path).astype(np.float32)
    flat /= np.median(flat)          # normalize flat to unity
    img  = (raw - np.median(raw)) / flat
    return img

def detect_sources(img, thresh=3.0):
    bkg = sep.Background(img, bw=64, bh=64, fw=3, fh=3)
    sub = img - bkg.back()
    objs, seg = sep.extract(sub, thresh, err=bkg.globalrms,
                            minarea=5, segmentation_map=True)
    return sub, objs, seg
```

This ~15-line skeleton captures the essential pipeline: calibrate →
estimate background → detect. Production systems add masking,
astrometry, PSF modeling, deblending, and catalog persistence — each a
specialized subsystem covered above.

### E.7 HPC Considerations for Pipeline Execution

- **I/O dominates.** Survey archives move 10–100 GB/s; pipelines are
  designed around streaming reads, parallel prefetch, and avoiding
  redundant passes over the same dataset. FITS files are often split
  into per-amplifier or per-extension files precisely to enable
  parallel ingestion.
- **Vectorization over pixels.** Inner loops operate on images, so SIMD
  (AVX-512), multi-threading per task, and cache-friendly tiling matter
  more than scalar optimization.
- **GPU acceleration** is emerging for convolution-heavy steps
  (background estimation, PSF matching, image subtraction); early
  adopters use CuPy/Numba CUDA kernels inside otherwise CPU pipelines.
- **Scheduler efficiency.** At 200k tasks per data release, even a 5%
  straggler rate wastes significant wall-clock time; work-stealing
  schedulers and task-size homogenization (splitting large coadds into
  tiles) are standard countermeasures.

### E.8 Data-Product Formats

Modern pipelines emit FITS for images (with extensive header metadata)
and columnar formats for catalogs — Parquet or Apache Arrow in LSST,
SQLite/FITS binary tables in smaller surveys. Columnar formats enable
predicate pushdown (query only needed columns) and compression ratios
of ~10:1 on sparse catalogs, critical when catalogs reach billions of
rows.

## Appendix F — Cross-Pipeline Comparison and Failure Modes

### F.1 Survey Pipeline Comparison

| Pipeline | Survey | Scale | Key design feature |
|----------|--------|-------|--------------------|
| LSST Science Pipelines | Rubin/LSST | 200k visits/yr, 37B objects | Butler data repo, tract/patch decomposition, containerized USDF |
| JWST pipeline | JWST | ~1M exposures/yr | Stage-based calibration, association pipeline for spectroscopy |
| DES/DECam pipeline | DES | ~600k exposures | Community pipeline (DESDM), object-store catalogs |
| HSC/SSP pipeline | Subaru HSC | ~1500 sq deg deep | Camcom-based reduction, forced photometry catalogs |
| Gaia pipeline | Gaia | 1.8B sources | Global iterative astrometric solution (AGIS), non-standard data model |
| ALMA pipeline | ALMA | ~50 TB/yr | CASA-based interferometric calibration + imaging |
| ZTF pipeline | ZTF | 1M alerts/night | Real-time difference imaging, <60 s latency budget |

The diversity is instructive: optical surveys share a common backbone
(calibrate → astrometry → photometry → catalog) while interferometers
replace imaging with visibility calibration and deconvolution-based
image synthesis, and time-domain surveys optimize for latency rather
than depth.

### F.2 Common Failure Modes and Diagnostics

- **Saturation and nonlinearity:** bright stars exceed the detector's
  linear range; pipelines flag and exclude saturated pixels, but wings
  of saturated sources contaminate neighbors — handled by masking
  regions several FWHM wide around saturated cores.
- **Fringing and interference:** narrow-band fringing in thick
  near-IR detectors is removed by fitting a fringe model derived from
  night-sky lines, not by flat-fielding.
- **Intermittent amplifier noise:** correlated noise patterns ("picture
  frame" artifacts) are detected via autocorrelation of residuals and
  masked per-amplifier.
- **Reference-catalog mismatches:** using a reference epoch inconsistent
  with the observation epoch introduces systematic proper-motion
  errors; pipelines propagate catalog epochs explicitly.
- **Storage exhaustion:** mid-pipeline failures from full disks are
  among the most common operational faults at scale; quotas,
  nearline-tiering, and garbage collection of superseded products are
  operational requirements, not afterthoughts.

### F.3 Metrics That Define Pipeline Success

A pipeline is "done" not when images are reduced but when the science
metrics meet requirements: astrometric RMS below threshold, photometric
repeatability <1% for bright stars, completeness >90% at the survey's
design magnitude, and catalog-level systematics (stellar locus width,
number-count slope) within specification. These metrics are computed
continuously during operations and reported in data-release quality
assurance documents — the pipeline's real deliverable is a quantified
statement of what the data can and cannot support scientifically.

### F.4 Emerging Directions

Three trends will shape the next decade of pipeline design. First,
**real-time and edge processing**: Rubin's alert brokers and space
missions' onboard processing push reduction closer to the detector,
requiring pipelines that run on spacecraft-grade compute with strict
power budgets. Second, **learned calibration**: neural networks now
predict fringe patterns, scattered-light backgrounds, and PSF models
more accurately than classical fits in some regimes; integrating them
requires the provenance machinery of Appendix C applied to model
weights. Third, **federated archives**: as surveys multiply, science
ready to query heterogeneous data products through unified protocols
(TAP, ObsCore, IVOA standards) rather than downloading raw files —
pipelines increasingly emit services, not just files. Finally,
**sustainability**: exabyte-scale archives and GPU clusters carry
substantial energy and carbon costs; pipeline efficiency (algorithmic,
hardware-aware, and scheduling-aware) is becoming an explicit design
requirement reported alongside scientific performance metrics. A
pipeline that wastes 30% of cluster time on redundant I/O is not merely
slow — it is a measurable contributor to the observatory's operating
budget and environmental footprint, and modern observatory operations
treats computational efficiency as a first-class engineering metric
alongside throughput and data quality. The cumulative lesson of two
decades of survey pipelines is that the hardest problems are rarely the
algorithms — source detection and photometry have been solved for thirty
years — but the unglamorous systems work: consistent versioning,
provenance, fault tolerance at scale, and the discipline to quantify
exactly what each data product does and does not guarantee.

## 13. Bibliography

### Books
- Ivezic, Z., et al. (2014). *Statistics, Data Mining, and Machine
  Learning in Astronomy*. Princeton University Press.
- Berry, D. S., & Gore, J. E. (2006). *Astronomical Data Analysis
  Software and Systems*. ASP Conference Series.

### Original papers
- Lupton, R. H., et al. (2001). The SDSS imaging pipelines.
  *AJ*, 121, 1216.
- Bertin, E., & Arnouts, S. (1996). SExtractor. *A&AS*, 117, 393.
- Stetson, P. B. (1987). DAOPHOT. *PASP*, 99, 191.
- Bosch, J., et al. (2018). The HSC pipeline. *PASJ*, 70, 5.
- Morganson, E., et al. (2018). The DES image processing pipeline.
  *PASP*, 130, 015001.
- Ivezic, Z., et al. (2019). LSST Science Pipelines. *ApJ*, 873,
  111.
- Butler, N., et al. (2012). The Keystone pipeline. *SPIE*, 8451,
  84511A.
- CASA Team (2022). CASA: Common Astronomy Software Applications.
  *PASJ*, 74, 1113.
- STScI (2023). JWST Calibration Pipeline Documentation.
- Planck Collaboration (2020). Planck 2018 results. *A&A*, 641, A1.
- Gaia Collaboration (2023). Gaia DR3. *A&A*, 674, A1.

### Web resources
- astropy.org; sep.readthedocs.io; casa.nrao.edu; jwst
  pipeline documentation; LSST Science Pipelines; NOIRLab
  archive; MAST archive.

## 14. Glossary

- **Pipeline** — automated data-processing system.
- **Calibration** — correcting instrumental effects.
- **Astrometry** — precise positional measurement.
- **Photometry** — flux/magnitude measurement.
- **WCS** — world coordinate system.
- **PSF** — point-spread function.
- **Deblending** — separating overlapping sources.
- **Provenance** — record of data processing history.
- **Reproducibility** — ability to reproduce results.
- **Archive** — long-term data storage facility.
- **Database** — structured catalog storage.
- **Workflow engine** — orchestrates pipeline tasks.
- **Container** — reproducible software environment.

## 15. Equation and Symbol Index

- Calibration: I_cal = (I_raw − bias − dark)/flat.
- Astrometry: pixel (x,y) → sky (RA,Dec) via WCS.
- Photometry: m = −2.5 log₁₀(F/F₀).
- Magnitude zeropoint: m = −2.5 log₁₀(counts) + ZP.
- Signal-to-noise: S/N = F/√(F + n_pix·σ²).
- Completeness: fraction of sources detected.

## 16. Suggested Further Study

- Ivezic et al. (2014) for data-analysis foundations.
- The LSST Science Pipelines papers for industrial-scale practice.
- The JWST and Gaia pipeline documentation for space missions.
- The CASA and ALMA documentation for radio interferometry.

