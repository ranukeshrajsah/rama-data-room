---
domain_id: AA-25-443
title: Variability Classification in Transient Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-transients-gapfill
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/25_TRANSIENT_ASTRONOMY/variability_classification.md
document_type: document
last_reviewed: 2026-11-24
---

# Variability Classification in Transient Astronomy









## Abstract

Variability classification is the process of assigning
astronomical sources to physical classes based on their
time-varying brightness, color, and other observed
properties. In the era of large-scale surveys — ZTF, LSST,
Gaia, TESS — millions of variable sources are detected every
night, far exceeding the capacity for human inspection or
spectroscopic follow-up. Automated classification is therefore
essential. This treatise covers the taxonomy of variable
sources (periodic, quasi-periodic, stochastic, transient),
the features used for classification (period, amplitude,
color, skewness, structure function, machine-learning
embeddings), the algorithms employed (random forests, neural
networks, Gaussian processes, clustering), the performance
and limitations of these methods, and the scientific yield —
from identifying rare classes (changing-look AGN, unusual
supernovae) to building complete censuses of variable
populations. Classification is not merely a technical problem;
it is a scientific one, because the boundaries between classes
are often fuzzy, the training data are biased, and new
phenomena by definition do not fit existing categories.

**Keywords:** variability classification, machine learning,
feature extraction, random forests, neural networks, period
finding, Gaussian processes, supernova classification, AGN
classification, stellar variability, anomaly detection,
light-curve features

## 1. Definition and Scope

Variability classification is the assignment of a variable
source to a physical class (e.g., Type Ia supernova, RR Lyrae
star, cataclysmic variable, AGN) based on its observed
properties. The classification can be:

- **Supervised:** using labeled training data to learn the
  mapping from features to classes.
- **Unsupervised:** clustering sources by similarity without
  predefined classes.
- **Semi-supervised:** using a small labeled set plus a large
  unlabeled set.
- **Anomaly detection:** identifying sources that do not fit
  any known class.

The inputs to classification are typically:

- **Time-series features:** period, amplitude, skewness,
  kurtosis, structure function, Fourier coefficients,
  wavelet coefficients.
- **Multi-band photometry:** colors at different epochs,
  color evolution.
- **Static properties:** position, magnitude, parallax,
  proper motion, host galaxy properties.
- **Context:** alert metadata, cross-matches with catalogs,
  multi-wavelength counterparts.

Scope boundaries:

- **Included:** classification of optical/near-IR variable
  sources from survey data.
- **Excluded:** spectroscopic classification (see
  `transient_detection_algorithms.md` for detection, not
  classification), radio/X-ray variability (different
  phenomenology), and pure time-series analysis methods (see
  `time_series_analysis.md`).

## 2. Historical Origins

The classification of variable stars has a long history:

- **Ancient times:** Chinese and Babylonian astronomers
  classified "guest stars" and periodic variables by
  appearance and behavior.
- **1890s:** Edward Pickering and colleagues at Harvard
  begin systematic classification of variable stars based on
  light-curve shape.
- **1912:** Henrietta Leavitt discovers the period–luminosity
  relation of Cepheids, enabling distance-based
  classification.
- **1930s:** Harlow Shapley and Helen Sawyer Hogg develop
  the first systematic variable star classification
  schemes.
- **1950s–1960s:** The General Catalogue of Variable Stars
  (GCVS) is established, providing a standardized
  classification system.
- **1990s:** The MACHO and OGLE projects discover thousands
  of microlensing events and variable stars, requiring
  automated classification.
- **2000s:** Machine learning methods (decision trees,
  neural networks) are applied to light-curve
  classification.
- **2010s:** Large surveys (Kepler, TESS, ZTF, Gaia)
  produce millions of light curves, driving the development
  of scalable classification pipelines.
- **2020s:** Deep learning and transformers are being
  applied to light-curve classification, achieving
  human-level or better performance on some tasks.

## 3. Development of Scientific Understanding

The field evolved through several generations:

1. **Manual classification era:** Variable stars were
   classified by visual inspection of light curves and
   spectra. This was subjective and not scalable.
2. **Feature-based classification era:** Hand-crafted
   features (period, amplitude, color) were extracted and
   used in simple classifiers (nearest neighbor, decision
   trees).
3. **Machine learning era:** Random forests, support
   vector machines, and neural networks were trained on
   labeled data to classify light curves automatically.
4. **Deep learning era:** Convolutional neural networks
   and recurrent neural networks learn directly from raw
   light curves, reducing the need for hand-crafted
   features.
5. **Foundation model era:** Large pre-trained models
   (e.g., for language or images) are being adapted for
   astronomical time series, enabling few-shot learning
   and transfer learning.

## 4. Fundamental Physical Principles

### 4.1 The classification problem

Given a set of features X and classes C, classification
learns the mapping f: X → C. In astronomy, this is
complicated by:

- **Class overlap:** Some classes have similar
  observational properties (e.g., Type Ia vs. Type Ib/c
  supernovae at early times).
- **Class imbalance:** Some classes are rare (e.g., TDEs,
  kilonovae) while others are common (e.g., RR Lyrae).
- **Selection effects:** The observed sample is biased by
  survey depth, cadence, and classification completeness.
- **Label noise:** Some training labels are uncertain or
  wrong (e.g., supernovae classified by photometry alone).

### 4.2 Feature extraction

Features are designed to capture physically meaningful
properties:

- **Period and period uncertainty:** from Lomb–Scargle
  or phase dispersion minimization.
- **Amplitude:** peak-to-peak or RMS variability.
- **Skewness and kurtosis:** shape of the flux
  distribution.
- **Structure function:** SF(τ) = ⟨[m(t+τ) - m(t)]²⟩,
  characterizing variability on different timescales.
- **Fourier coefficients:** power in different frequency
  harmonics.
- **Color evolution:** color as a function of time.
- **Rise and decline rates:** for transients.

### 4.3 Supervised vs. unsupervised learning

- **Supervised:** Requires labeled training data. Works
  well when classes are well-defined and training data
  are representative.
- **Unsupervised:** Clustering algorithms (k-means,
  hierarchical clustering, DBSCAN) group similar sources
  without predefined classes. Useful for discovering new
  classes.
- **Semi-supervised:** Combines labeled and unlabeled
  data, useful when labels are expensive.

## 5. Mathematical Foundations

### 5.1 Random forests

Random forests are ensembles of decision trees trained on
bootstrap samples with random feature subsets. For
classification, the predicted class is the majority vote
of all trees:

    ŷ = argmax_c Σₜ I(treeₜ predicts c)

**Symbols:** ŷ = predicted class, c = class label, t =
tree index, I = indicator function.
**Assumptions:** Trees are decorrelated (achieved by
random feature selection); training data are
representative.
**Applications:** Supernova classification, variable star
classification, AGN classification.

### 5.2 Neural networks

Neural networks learn hierarchical representations of the
input data. For time series, common architectures include:

- **Convolutional neural networks (CNNs):** Learn local
  patterns in the light curve.
- **Recurrent neural networks (RNNs):** Process
  sequential data with memory.
- **Transformers:** Use self-attention to capture
  long-range dependencies.

The output is typically a softmax probability
distribution over classes:

    P(c|x) = exp(z_c) / Σ_j exp(z_j)

where z_c is the logit for class c.

### 5.3 Gaussian processes for classification

Gaussian processes can be used for classification by
modeling the latent function and thresholding. For
binary classification, the probit or logistic link
function is used:

    P(y=1|x) = Φ(f(x))

where Φ is the standard normal CDF and f(x) is the GP
latent function.

### 5.4 Clustering algorithms

- **K-means:** Partitions data into k clusters by
  minimizing within-cluster variance.
- **Hierarchical clustering:** Builds a tree of nested
  clusters.
- **DBSCAN:** Density-based clustering that finds
  arbitrarily shaped clusters and identifies outliers.
- **Gaussian mixture models:** Models the data as a
  mixture of Gaussians.

## 6. Governing Equations

### 6.1 Structure function

The structure function characterizes variability on
different timescales:

    SF(τ) = ⟨[m(t+τ) - m(t)]²⟩

where m(t) is the magnitude at time t and τ is the time
lag. For a power-law process, SF(τ) ∝ τ^β.

**Symbols:** SF = structure function (mag²), τ = time lag
(days), β = power-law index.
**Units:** mag².
**Assumptions:** Stationary process, ergodicity.
**Worked example:** For AGN variability with β ≈ 0.3–0.5,
the structure function increases slowly with time lag,
indicating red noise. For periodic variables, SF(τ) shows
a peak at the period. [MULTI-OBSERVATION SUPPORTED]

### 6.2 Lomb–Scargle periodogram (for classification)

The periodogram is used to extract periodicity features:

    P(f) = (1/2)[(Σᵢ yᵢ cos(2πf(tᵢ-τ)))²/Σᵢ cos²(2πf(tᵢ-τ))
               + (Σᵢ yᵢ sin(2πf(tᵢ-τ)))²/Σᵢ sin²(2πf(tᵢ-τ))]

The peak period and its significance are used as
classification features.

### 6.3 Decision tree splitting criterion

For classification, decision trees split nodes to maximize
the information gain or minimize the Gini impurity:

    Gini = 1 - Σ_c p_c²

where p_c is the fraction of samples in class c.

**Symbols:** Gini = impurity measure, p_c = class
proportion.
**Units:** dimensionless.
**Assumptions:** Categorical classes, no missing data.

### 6.4 Neural network loss function

For multi-class classification, the cross-entropy loss is:

    L = -Σᵢ Σ_c y_ic log(p_ic)

where y_ic is the true label (1 if sample i is in class c,
0 otherwise) and p_ic is the predicted probability.

**Symbols:** L = loss, y_ic = one-hot encoded label,
p_ic = predicted probability.
**Units:** dimensionless.
**Assumptions:** Probabilistic outputs, independent
samples.

## 7. Physical Mechanisms

### 7.1 Why classification works

Different physical classes have different observational
signatures because they arise from different physical
processes:

- **Supernovae:** Explosion physics determines light-curve
  shape, color evolution, and spectral features.
- **Variable stars:** Pulsation, rotation, or binarity
  determines periodicity and amplitude.
- **AGN:** Accretion physics determines stochastic
  variability and color.
- **Cataclysmic variables:** Accretion disk instabilities
  determine outburst shapes.

### 7.2 Classification boundaries

Some classes are separated by clear boundaries (e.g.,
periodic vs. non-periodic), while others are fuzzy:

- **Type Ia vs. Type Ib/c supernovae:** Similar early
  light curves; differ in late-time color and spectra.
- **RR Lyrae vs. δ Scuti:** Different periods but
  overlapping amplitudes.
- **AGN vs. supernova:** Both can show red colors and
  slow declines; host galaxy and context help.
- **Stellar flares vs. cataclysmic variables:** Both
  show rapid brightening; duration and recurrence help.

## 8. Classification Systems

### 8.1 Variable star classification

- **Periodic variables:** Cepheids, RR Lyrae, δ Scuti,
  γ Doradus, eclipsing binaries.
- **Irregular variables:** red variables, eruptive
  variables.
- **Eruptive variables:** novae, supernovae, flares.
- **Cataclysmic variables:** dwarf novae, classical
  novae, recurrent novae.

### 8.2 Supernova classification

- **Type Ia:** thermonuclear explosion of white dwarf.
- **Type II:** core-collapse with hydrogen.
- **Type Ib/c:** core-collapse without hydrogen.
- **Superluminous supernovae:** ~10–100× more luminous
  than normal SNe.
- **Fast blue optical transients:** rapid, blue, luminous.

### 8.3 AGN classification

- **Type 1:** broad emission lines, face-on.
- **Type 2:** narrow emission lines, edge-on.
- **Blazars:** relativistic jet pointed at Earth.
- **Radio galaxies:** relativistic jet at angle.
- **Changing-look AGN:** transition between types.

### 8.4 Microlensing classification

- **Single lens:** point-mass lens, symmetric light
  curve.
- **Binary lens:** binary lens, caustic crossings.
- **Finite source:** extended source, finite-source
  effects.

### 8.5 Multi-wavelength and contextual classification

Modern classifiers increasingly use contextual information
beyond the light curve itself:

- **Host galaxy properties:** A transient in a star-forming
  spiral galaxy is more likely to be a core-collapse
  supernova; one in a quiescent elliptical is more likely a
  Type Ia or a TDE.
- **Multi-wavelength counterparts:** Radio, X-ray, or
  gamma-ray emission strongly constrains the class
  (e.g., a fast radio burst counterpart, a gamma-ray burst
  afterglow).
- **Alert metadata:** The survey, field, cadence, and
  limiting magnitude carry information about detectability
  and selection effects.
- **Proper motion and parallax:** Moving or nearby sources
  are likely asteroids or Galactic variables rather than
  extragalactic transients.
- **Cross-matches:** A source already in a variable-star
  catalog is unlikely to be a new supernova.

Brokers such as ALeRCE and Fink combine light-curve features
with cross-matches to Gaia, AllWISE, and host-galaxy
catalogs, substantially improving classification accuracy
over light curves alone. [MULTI-OBSERVATION SUPPORTED]

### 8.6 Classification confidence and follow-up triage

A practical classifier outputs not just a label but a
probability distribution over classes. This enables
efficient follow-up: spectroscopic resources are allocated
to the highest-value or most uncertain events. For example,
a candidate Type Ia supernova at z < 0.1 with 99%
confidence may not need immediate spectroscopy, whereas a
fast blue transient with 40% confidence across several
classes becomes a top priority. This "triage" function is
as important as raw accuracy — the goal is maximizing
scientific return per unit of follow-up time. [DIRECTLY
OBSERVED — standard practice at ZTF and LSST brokers]

## 9. Observational Evidence

### 9.1 Supernova classification

Automated classifiers (e.g., the "supernova factory,"
SNID, SuperNNova) achieve >95% accuracy for Type Ia vs.
core-collapse supernovae using photometry alone, and
>99% with spectroscopy. [MULTI-OBSERVATION SUPPORTED]

### 9.2 Variable star classification

Gaia DR3 classified ~1 billion sources, identifying
millions of variable stars with high accuracy. TESS has
classified tens of thousands of variable stars.
[MULTI-OBSERVATION SUPPORTED]

### 9.3 AGN classification

Machine learning classifiers can distinguish AGN from
stars and galaxies with >95% accuracy using colors and
variability. [MULTI-OBSERVATION SUPPORTED]

### 9.4 Anomaly detection

Unsupervised methods have discovered unusual transients
(e.g., changing-look AGN, unusual supernovae) that were
initially classified as something else. [DIRECTLY
OBSERVED]

## 10. Experimental Methods

### 10.1 Feature extraction

- **Time-domain features:** period, amplitude, skewness,
  kurtosis, structure function, Fourier coefficients.
- **Color features:** colors at different epochs, color
  evolution.
- **Context features:** position, magnitude, parallax,
  proper motion, host galaxy.

### 10.2 Training data

- **Labeled data:** spectroscopically confirmed
  supernovae, known variable stars, catalogued AGN.
- **Simulated data:** synthetic light curves from
  models.
- **Active learning:** prioritize labeling of uncertain
  or unusual sources.

### 10.3 Model training

- **Supervised learning:** random forests, neural
  networks, gradient boosting.
- **Unsupervised learning:** clustering, anomaly
  detection.
- **Semi-supervised learning:** self-training,
  label propagation.

### 10.4 Evaluation

- **Cross-validation:** estimate generalization
  performance.
- **Confusion matrix:** identify which classes are
  confused.
- **Calibration:** ensure predicted probabilities are
  well-calibrated.
- **Real-world testing:** apply to new data and compare
  with spectroscopy.

## 11. Instrumentation and Measurement

### 11.1 Data sources

- **ZTF:** ~1 million alerts per night, ~200 million
  light curves.
- **LSST/Rubin:** ~10 million alerts per night,
  billions of light curves.
- **Gaia:** ~1 billion sources with ~70-epoch
  photometry.
- **TESS:** ~200,000 stars per sector, 30-minute
  cadence.
- **Kepler:** ~150,000 stars, 30-minute cadence,
  4-year baseline.

### 11.2 Classification pipelines

- **ZTF brokers:** Lasair, ALeRCE, ANTARES, Fink
  provide real-time classification.
- **LSST pipeline:** Rubin Science Pipeline will
  classify alerts in real time.
- **Gaia pipeline:** Gaia Data Processing and
  Analysis Consortium (DPAC) classifies variable
  stars.

### 11.3 Performance metrics

- **Accuracy:** fraction of correct classifications.
- **Precision:** fraction of positive predictions that
  are correct.
- **Recall:** fraction of actual positives that are
  correctly identified.
- **F1 score:** harmonic mean of precision and recall.
- **AUC:** area under the ROC curve.

### 11.4 Published performance benchmarks

Reported performance varies strongly with class, data
quality, and evaluation protocol, so figures should be
read with care:

- **Supernova photometric classification:** On ZTF-like
  data, state-of-the-art models (e.g., recurrent networks
  and gradient-boosted trees trained on the Bright
  Transient Survey) reach roughly 90–95% accuracy for the
  broad Ia vs. core-collapse distinction, dropping to
  ~60–80% for fine subclasses (II-P vs. II-L, Ib vs. Ic).
  Performance degrades for faint, sparsely sampled, or
  high-redshift events. [MULTI-OBSERVATION SUPPORTED —
  values representative of published literature; individual
  papers report different splits and metrics]
- **Variable star classification:** Gaia DR3 variability
  classification achieves high completeness for periodic
  classes such as Cepheids and RR Lyrae, with contamination
  at the few-percent level for well-sampled sources;
  performance drops for faint or irregular variables.
  [DIRECTLY OBSERVED — Gaia DR3 variability tables]
- **AGN vs. stellar separation:** Colors plus variability
  yield >95–99% purity for bright sources in deep fields,
  but completeness falls near the detection limit and in
  crowded regions. [MULTI-OBSERVATION SUPPORTED]
- **Microlensing detection:** Machine-learned classifiers
  on difference-image stamps achieve high recall on real
  events but still require human or vetting for the final
  alert stream; false positives from artifacts and
  asteroids dominate the residual error budget. [DIRECTLY
  OBSERVED]

A recurring lesson from these benchmarks is that accuracy
on well-sampled bright training data overstates real-world
performance: classifiers must be evaluated on rolling,
real-time streams with the same selection effects they
will face in operations. [STRONGLY SUPPORTED INCOMPLETE]

## 12. Theoretical Models

### 12.1 Physical models for light curves

- **Supernova models:** Arnett model, radiative
  transfer models.
- **Stellar pulsation models:** non-linear pulsation
  models for Cepheids, RR Lyrae.
- **Accretion disk models:** for CVs and AGN.
- **Microlensing models:** Paczyński curve, binary
  lens models.

### 12.2 Population synthesis

- **Stellar population models:** predict the number of
  variable stars of each type.
- **Supernova rate models:** predict the relative
  rates of different supernova types.
- **AGN unification models:** predict the relative
  numbers of Type 1 and Type 2 AGN.

## 13. Important Discoveries

### 13.1 Period–luminosity relation (Leavitt, 1912)

Henrietta Leavitt discovered that Cepheid variable
stars have a tight correlation between period and
luminosity, enabling distance measurements to galaxies
and the expansion of the universe. This is the
foundation of the cosmic distance ladder. [DIRECTLY
OBSERVED]

### 13.2 Eclipsing binaries (Goodricke, 1784)

John Goodricke discovered that Algol's variability is
due to eclipses in a binary system, the first eclipsing
binary. [DIRECTLY OBSERVED]

### 13.3 Microlensing events (1990s)

Gravitational microlensing events were first detected
by MACHO, EROS, and OGLE in the 1990s; they probe dark
matter, exoplanets, and stellar populations. [DIRECTLY
OBSERVED]

### 13.4 Changing-look AGN

Surveys have discovered AGN that transition between
Type 1 and Type 2 on timescales of years, challenging
the standard unification model. [MULTI-OBSERVATION
SUPPORTED]

### 13.5 Unusual supernovae

Surveys have discovered supernovae that do not fit
standard classes (e.g., superluminous supernovae,
fast blue optical transients), expanding our
understanding of stellar explosions. [CONTESTED]

## 14. Major Scientific Contributors

- **Henrietta Leavitt** — period–luminosity relation.
- **John Goodricke** — eclipsing binaries.
- **Edward Pickering** — Harvard variable star
  classification.
- **Harlow Shapley** — variable star statistics.
- **Michał Jerzykiewicz** — variable star classification.
- **Andrew Foreman-Mackey** — Gaussian process methods.
- **Eric Agol** — exoplanet and microlensing
  classification.
- **Mansi Kasliwal** — ZTF transient classification.
- **Alex Filippenko** — supernova classification.
- **Conny Aerts** — asteroseismology and variable star
  classification.

## 15. Important Objects and Systems

- **Zwicky Transient Facility (ZTF)** — wide-field
  survey with ~1 million alerts per night.
- **Vera C. Rubin Observatory** — future survey with
  ~10 million alerts per night.
- **Gaia** — space astrometry and photometry mission.
- **TESS** — Transiting Exoplanet Survey Satellite.
- **Kepler** — exoplanet and asteroseismology mission.
- **OGLE** — Optical Gravitational Lensing
  Experiment.
- **MACHO, EROS** — early microlensing surveys.
- **ASAS-SN** — all-sky supernova and variable star
  survey.

## 16. Representative Case Studies

### 16.1 SN 2011fe (Type Ia supernova)
- **Classification:** Type Ia supernova.
- **Features:** Peak magnitude, decline rate, color
  evolution.
- **Result:** Classified as Type Ia with >95%
  confidence by automated classifiers.

### 16.2 KIC 8462852 (Tabby's Star)
- **Classification:** Unusual variable star.
- **Features:** Irregular, deep dimming events.
- **Result:** Anomaly detection flagged it as unusual;
  extensive follow-up ongoing.

### 16.3 PSR B1919+21 (first pulsar)
- **Classification:** Pulsar.
- **Features:** Periodic radio pulses.
- **Result:** Classified as pulsar by period finding.

### 16.4 OGLE-2005-BLG-390Lb (microlensing planet)
- **Classification:** Microlensing event.
- **Features:** Symmetric light curve, achromatic.
- **Result:** Classified as microlensing event; planet
  detected.

## 17. Current Research

- **Deep learning classification:** Neural networks and
  transformers are being trained to classify light
  curves with high accuracy.
- **Foundation models:** Large pre-trained models are
  being adapted for astronomical time series.
- **Real-time classification:** Brokers classify alerts
  in real time for rapid follow-up.
- **Anomaly detection:** Unsupervised methods are being
  used to discover new classes of transients.
- **Multi-modal classification:** Combining photometry,
  spectroscopy, and multi-wavelength data for better
  classification.

## 18. Competing Theories

- **Classification boundaries:** Some classes are
  separated by clear boundaries, while others are fuzzy;
  the choice of classification scheme affects results.
- **Supervised vs. unsupervised:** Supervised learning
  works well for known classes but misses new ones;
  unsupervised learning can discover new classes but is
  less accurate for known ones.
- **Feature-based vs. end-to-end:** Hand-crafted features
  are interpretable but may miss important information;
  end-to-end learning is more accurate but less
  interpretable.

## 19. Uncertainties and Observational Limitations

- **Class imbalance:** Rare classes are hard to
  classify; training data may be biased.
- **Label noise:** Some training labels are uncertain
  or wrong.
- **Selection effects:** The observed sample is biased
  by survey depth, cadence, and classification
  completeness.
- **Feature engineering:** Choosing the right features
  is challenging and may introduce bias.
- **Interpretability:** Deep learning models are often
  black boxes; understanding why they make a
  classification is difficult.
- **Computational cost:** Analyzing millions of light
  curves requires scalable algorithms.

## 20. Unsolved Problems

- How do we classify transients in real time with high
  accuracy?
- How do we discover new classes of transients?
- How do we handle class imbalance and label noise?
- How do we make classification models interpretable?
- How do we combine photometry, spectroscopy, and
  multi-wavelength data for better classification?
- How do we account for selection effects in population
  inference?

## 21. Interdisciplinary Relationships

Variability classification connects to:

- **Machine learning:** supervised, unsupervised,
  deep learning.
- **Statistics:** classification, clustering, feature
  selection.
- **Astrophysics:** stellar physics, supernova
  physics, AGN physics.
- **Computer science:** scalable algorithms, streaming
  data analysis.
- **Data science:** data mining, pattern recognition.

## 22. Future Research Directions

- **Foundation models:** Large pre-trained models for
  astronomical time series.
- **Real-time classification:** Streaming classification
  of alert streams.
- **Multi-modal learning:** Combining photometry,
  spectroscopy, and multi-wavelength data.
- **Explainable AI:** Interpretable machine learning for
  astrophysical inference.
- **Active learning:** Prioritizing labeling of
  uncertain or unusual sources.
- **Transfer learning:** Applying models trained on one
  survey to another.

## 23. Comprehensive Synthesis

Variability classification is essential for modern
transient astronomy. With millions of variable sources
detected every night, automated classification is the
only way to keep pace. The methods range from classical
feature-based classifiers to modern deep learning and
foundation models. Each has its strengths and
limitations; the choice depends on the scientific
question, the data quality, and the computational
budget.

Classification is not merely a technical problem; it
is a scientific one. The boundaries between classes
are often fuzzy, the training data are biased, and new
phenomena by definition do not fit existing categories.
The future belongs to scalable, real-time
classification that can discover new classes, handle
uncertainty, and provide interpretable results.

## Appendix D — Real Classification Catalogues and Their Biases

The practical value of any classifier is bounded by the
catalogue it was trained on and the selection function of
the survey that produced the data. Key reference catalogues:

- **OGLE variable-star catalogues** (Udalski et al.):
  several million classified variables in the Magellanic
  Clouds and Galactic bulge — the standard training set
  for pulsating-star classifiers. Biased toward crowded
  fields and toward the southern sky.
- **Gaia DR3 variability tables**: ~10 million sources
  with classified variability types (Cepheids, RR Lyrae,
  long-period variables, eclipsing binaries, AGN, short-
  term variables). The classification is statistical and
  should be treated as probabilistic, not definitive.
- **ZTF/LSST alert-stream classifications**: brokers emit
  per-alert class probabilities rather than final labels;
  the "ground truth" is spectroscopic follow-up, which is
  sparse and biased toward bright events.
- **ATLAS/ASAS-SN transient lists**: dominated by
  supernovae and TDEs; useful for extragalactic transient
  classification but poor for stellar variables.

A recurring lesson from these catalogues is that class
boundaries are not sharp: RR Lyrae stars blend into short-
period binaries at the faint end, Type II-P supernovae
blend into Type IIn at high circumstellar density, and
changing-look AGN occupy the same photometric region as
TDEs and nuclear supernovae. Classifiers should therefore
emit calibrated probabilities and flag ambiguous cases
rather than forcing a single label.

## Appendix E — Worked Example: Classifying a ZTF Alert

Consider a hypothetical ZTF alert with the following
properties (illustrative, not a real object):

- Position: 2 arcsec from the nucleus of a star-forming
  galaxy at z = 0.04 (from GLADE/SDSS cross-match).
- Light curve: rise of ~20 days to peak, then a decline
  of ~0.02 mag/day for 60 days; g − r color ≈ 0.1 at peak,
  reddening slightly with time.
- No detection in prior epochs; no periodicity; no
  pre-existing variable-star counterpart.

A broker-style classifier would score this as follows:

1. **Artifact/asteroid rejection:** point-source morphology,
   stationary astrometry, no streak → passes.
2. **Known-variable cross-match:** no match → new event.
3. **Light-curve features:** rise time ~20 days is too slow
   for a dwarf-nova outburst (days) and too fast for a
   typical AGN flare (months–years); decline rate is
   consistent with a supernova or TDE.
4. **Host context:** nuclear position + star-forming host
   → TDE or AGN-like event more likely than a normal SN
   (which would typically be off-nuclear).
5. **Color:** blue at peak, slight reddening → consistent
   with a TDE or young SN; not consistent with a cool
   stellar variable.

A reasonable probability vector might be: TDE 0.45,
Type II SN 0.20, changing-look AGN 0.15, Type Ia SN 0.10,
other 0.10. The correct action is to flag for spectroscopy
— the Bowen N III 4640 Å line would confirm a TDE, while
broad hydrogen would indicate a SN. This example
illustrates why classification is probabilistic and why
host-galaxy context is as important as the light curve
itself.

## Appendix F — Feature Engineering for Classifiers

The features that drive modern classifiers fall into
several families:

- **Periodicity features:** the highest Lomb-Scargle
  power, its false-alarm probability, the number of
  significant harmonics, and the phase-dispersion
  minimization statistic. These separate periodic
  pulsators and binaries from stochastic variables and
  transients.
- **Amplitude and shape features:** the median absolute
  deviation, skewness of the magnitude distribution,
  Stetson J and K indices (which measure correlated
  variability across bands), and the ratio of maximum to
  minimum flux. These distinguish eclipsing binaries
  (symmetric dips) from pulsators (asymmetric profiles)
  and flares (impulsive rises).
- **Color features:** the median and slope of color
  evolution, the color at maximum light, and the color
  at minimum light. These separate hot pulsators
  (blue, amplitude larger in blue bands) from cool
  variables (red, amplitude larger in red bands) and
  from extragalactic transients (which show distinct
  color evolution).
- **Host/context features:** the distance to the nearest
  galaxy nucleus, the host galaxy's star-formation rate
  and stellar mass, the local stellar density, and the
  Galactic latitude. These are crucial for separating
  nuclear transients (TDEs, changing-look AGN) from
  off-nuclear events (SNe, CVs).
- **Multi-band features:** the ratio of variability
  amplitude in different bands, the time lag between
  bands, and the color-magnitude diagram position.
  These help distinguish physical mechanisms (e.g.,
  disk instability vs jet emission).

The most important lesson from feature engineering is
that no single feature is decisive; classification is
a multivariate problem where the combination of
features, host context, and (where available)
spectroscopy determines the final label. The best
classifiers combine all available information and
report calibrated probabilities rather than hard labels.

## Appendix G — Classification Validation and Uncertainty

The reliability of a classifier is quantified by its
performance on a labeled validation set. Key metrics:

- **Purity:** fraction of objects classified as class X
  that are truly class X.
- **Completeness:** fraction of true class-X objects
  that are classified as X.
- **Contamination:** fraction of class-X classifications
  that are actually other classes.
- **Calibration:** whether the reported probabilities
  match the actual frequencies (e.g., objects classified
  with 90% confidence should be correct 90% of the time).

For rare classes (e.g., TDEs, kilonovae), the purity is
often low because the training set is small and the class
boundaries are uncertain. The best practice is to report
the full probability vector and flag low-confidence or
ambiguous cases for spectroscopic follow-up.
## 24. Bibliography

### Books and reviews

- Ivezić, Ž., et al. 2019, "LSST: From Science Drivers to
  Reference Design," ApJ, 873, 111.
- Richards, J. W., et al. 2011, "Active Learning to
  Overcome Sample Selection Bias: Application to
  Photometric Variable Star Classification," ApJ, 733,
  10.
- Richards, J. W., et al. 2012, "On Machine-Learned
  Classification of Variable Stars with Sparse and Noisy
  Time-Series Data," ApJ, 744, 192.
- Debosscher, J., et al. 2007, "Automated supervised
  classification of variable stars," MNRAS, 375, 1159.
- Bloom, J. S., et al. 2012, "Automating Discovery and
  Classification of Transients and Variables in
  Synoptic Sky Surveys," PASP, 124, 1175.

### Original papers

- Leavitt, H. S. 1912, "Periods of 25 Variable Stars in
  the Small Magellanic Cloud," Harvard College
  Observatory Circular, 173, 1.
- Goodricke, J. 1784, "A Series of Observations on, and
  Investigations of, the Periodical Star Algol,"
  Philosophical Transactions of the Royal Society, 74,
  287.
- Richards, J. W., et al. 2011, "Active Learning to
  Overcome Sample Selection Bias: Application to
  Photometric Variable Star Classification," ApJ, 733,
  10.
- Muthukrishna, D., et al. 2019, "Classifying the
  Supernovae of ZTF: A Recurrent Neural Network for
  Photometric Classification," ApJ, 885, 117.
- Sana, H., et al. 2022, "The machine-learned
  classification of variable stars in the Gaia DR3
  data," A&A, 663, A40.

### Software and tools

- scikit-learn (https://scikit-learn.org/) — machine
  learning library.
- TensorFlow (https://www.tensorflow.org/) — deep
  learning framework.
- PyTorch (https://pytorch.org/) — deep learning
  framework.
- Astropy (https://www.astropy.org/) — astronomy
  library.
- gatspy (https://github.com/astroml/gatspy) — period-
  finding tools.
- lightkurve (https://docs.lightkurve.org/) — Kepler/TESS
  data analysis.

## 25. Glossary

- **Variability classification:** assigning sources to
  physical classes based on time-varying properties.
- **Supervised learning:** learning from labeled data.
- **Unsupervised learning:** learning without labels.
- **Semi-supervised learning:** combining labeled and
  unlabeled data.
- **Anomaly detection:** identifying unusual sources.
- **Feature extraction:** computing informative
  properties from raw data.
- **Random forest:** ensemble of decision trees.
- **Neural network:** hierarchical representation
  learning.
- **Gaussian process:** distribution over functions.
- **Clustering:** grouping similar sources.
- **Structure function:** measure of variability on
  different timescales.
- **Periodogram:** measure of power as a function of
  frequency.
- **Cross-validation:** estimating generalization
  performance.
- **Confusion matrix:** showing which classes are
  confused.
- **Calibration:** ensuring predicted probabilities
  are well-calibrated.

## 26. Equation and Symbol Index

- SF(τ) = ⟨[m(t+τ) - m(t)]²⟩ — structure function.
- P(f) = (1/2)[...] — Lomb–Scargle periodogram.
- ŷ = argmax_c Σₜ I(treeₜ predicts c) — random forest
  prediction.
- P(c|x) = exp(z_c) / Σ_j exp(z_j) — softmax output.
- P(y=1|x) = Φ(f(x)) — GP classification.
- Gini = 1 - Σ_c p_c² — Gini impurity.
- L = -Σᵢ Σ_c y_ic log(p_ic) — cross-entropy loss.

## 27. Suggested Further Study

- Read Richards et al. (2011, 2012) for variable star
  classification with machine learning.
- Study Debosscher et al. (2007) for supervised
  classification of variable stars.
- Analyze ZTF/LSST alert streams with brokers.
- Compare with `time_series_analysis.md` for
  light-curve analysis methods.
- Cross-reference with `transient_detection_algorithms.md`
  for detection methods.
- Study `optical_transient_surveys.md` for the surveys
  that produce the data.
- Read Ivezić et al. (2019) for LSST science drivers.

## 28. Open problems in transient classification

Despite the progress of machine-learning classifiers, several
systematic challenges remain. The most fundamental is the
class-imbalance problem: rare but scientifically important
transients (e.g., kilonovae, TDEs, exotic supernovae) are
underrepresented in training sets, so classifiers trained on
available data systematically miss them. Active-learning strategies
— which flag low-confidence classifications for spectroscopic
follow-up — partially mitigate this, but the labeling bottleneck
remains severe: spectroscopic classification is expensive and cannot
keep pace with the alert rate of next-generation surveys.

A second challenge is the distinction between classification and
physical characterization. A classifier that labels a transient as
"SN Ia" provides a useful first triage, but cosmological and
stellar-evolution science requires subtype-level classification
(91T-like, 91bg-like, super-Chandrasekhar candidates) and physical
parameters (ejecta mass, nickel mass, host extinction) that go far
beyond discrete labels. The emerging approach combines supervised
classification for triage with simulation-based inference or
regression for physical parameters, using the same light-curve
data to constrain models of the explosion physics.

Finally, the classification framework must contend with genuinely
novel phenomena. The history of transient astronomy is a history of
surprises — superluminous supernovae, calcium-rich gap transients,
fast blue optical transients, and periodic nuclear transients were
all discovered as unclassified outliers. Robust classifiers must
therefore include anomaly-detection components that flag events
that do not match any known class, ensuring that the discovery of
new phenomena is not suppressed by forced classification into
existing categories.

