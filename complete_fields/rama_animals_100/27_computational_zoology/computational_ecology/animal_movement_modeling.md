---
title: "Animal Movement Modeling: Step Selection, Hidden Markov Models, and Migration Analysis"
corpus_id: animals
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/computational_ecology/animal_movement_modeling.md
document_type: document
last_reviewed: 2026-11-30
domain: 27_computational_zoology
subdomain: computational_ecology
topic: animal-movement-modeling
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
sources: see References section
---

# Animal Movement Modeling: Step Selection, Hidden Markov Models, and Migration Analysis

Telemetry data — GPS tracks, accelerometer records, acoustic detections — are high-volume, noisy, and behaviourally rich. Movement modelling converts raw locations into behavioural states, habitat-selection estimates, and migration parameters. This document covers the principal modelling frameworks.

## The movement data problem

A telemetry track is a time series of locations with measurement error, missing fixes, and irregular sampling. The analytical questions are: where did the animal go, why did it go there, and what was it doing? Answering them requires models that separate the signal (true movement and behaviour) from the noise (location error, sampling gaps).

## Step selection functions (SSF)

### Concept

SSF compares observed movement steps (successive locations) against available but unchosen steps. The "available" steps represent what the animal could have done; the "chosen" steps are what it actually did. The ratio of selection probabilities across covariates (distance to water, vegetation type, elevation) estimates habitat selection while accounting for movement constraints.

### Implementation

- **Conditional logistic regression**: each observed step is matched to random available steps; covariates are compared between chosen and available.
- **Stratified Cox models**: survival-analysis formulation of the same comparison.
- **Continuous-time variants**: handle irregular fix intervals.

### Applications

- Resource selection at the step scale (finer than home-range analysis).
- Testing effects of roads, development, and human disturbance.
- Designing wildlife corridors and protected areas.

## Hidden Markov models (HMM) and state-space models

### Behavioural state classification

HMMs infer latent behavioural states (e.g., resting, foraging, travelling) from observed movement metrics (step length, turning angle, acceleration). The model estimates:

- **Emission probabilities**: how likely each state is to produce observed movements.
- **Transition probabilities**: probability of switching states.

Movement metrics derived from GPS or accelerometry serve as observations. Models are fitted with maximum likelihood or Bayesian methods (e.g., `momentuHMM`, `moveHMM`, `crawl` in R).

### State-space models for location error

State-space models treat true position as a latent state and observations as noisy measurements, filtering locations in real time. They are essential for Argos satellite data and for interpolating gaps in GPS tracks.

### Change-point detection

Some analyses segment tracks at behavioural or environmental change points (e.g., migration departure, stopover arrival) rather than assuming a fixed number of states.

## Migration analysis

### Phenology estimation

- **Departure/arrival dates**: estimated from track data using state classification or threshold crossing.
- **Migration duration and distance**: calculated from classified travelling states.
- **Stopover sites**: identified as prolonged stationary periods during migration.

### Route fidelity and connectivity

- Network analysis of migration routes across individuals and years.
- Identifying bottlenecks and corridors for conservation.

### Environmental drivers

- Correlating migration timing with environmental cues (photoperiod, temperature, food availability).
- Climate change effects on migration phenology.

## Home-range estimation

- **Minimum convex polygon (MCP)**: simple but biased by outliers; largely superseded.
- **Kernel density estimation (KDE)**: probability surface; bandwidth choice matters.
- **Autocorrelated KDE (AKDE)**: accounts for temporal autocorrelation in fixes; recommended for modern GPS data.
- **Brownian bridge**: models movement as a random process between fixes; useful for infrequent locations.

## Accelerometry analysis

- **Behaviour classification**: machine learning classifiers map acceleration signatures to behaviours (see `behavior_recognition_and_video.md`).
- **Energy expenditure**: accelerometry-derived metrics (overall dynamic body acceleration, ODBA) proxy for energy expenditure when calibrated.
- **Posture and gait**: tri-axial data resolve body orientation and movement mode.

## Marine telemetry specifics

- **State-space models** are standard for Argos data due to large location errors.
- **Dive analysis**: time-depth recorders yield dive profiles; hidden Markov models classify dive types (foraging, transit, resting).
- **Acoustic telemetry**: receiver arrays produce detection histories, not continuous tracks; analysed with presence-only models or hidden Markov models on a discrete space.

## Best practices

- Report tag type, duty cycle, fix interval, and location error.
- Validate behavioural classifications against direct observation or video where possible.
- Account for irregular sampling and missing data explicitly.
- Use model selection (AIC, cross-validation) for number of states.
- Share processed tracks and code for reproducibility.

## References

- Nathan, R., et al. (2008). A movement ecology paradigm for unifying organismal movement research. *PNAS*, 105(49), 19052–19059.
- Forester, J. D., et al. (2016). Inferring animal behaviour from location and accelerometer data. *Oikos*, 125(2), 229–241.
- Patterson, T. A., et al. (2017). Statistical identification of behavioural states from animal movement. *Methods in Ecology and Evolution*, 8(3), 347–359.
- Fleming, C. H., et al. (2015). A new, fast, and exact kernel density estimator for animal movement analysis. *Methods in Ecology and Evolution*, 6(10), 1184–1187.
- Kays, R., et al. (2015). Terrestrial animal tracking as an eye on life and planet. *Science*, 348(6240), aaa2478.
