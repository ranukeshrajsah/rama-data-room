---
title: Species Distribution Modeling and Habitat Suitability
corpus_id: animals
domain: 27_computational_zoology
subdomain: computational_ecology
subtopic: species_distribution_modeling
document_type: methodology
biological_scale: population
geographic_scope: global
evidence_type: mixed
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/computational_ecology/species_distribution_modeling.md
---

# Species Distribution Modeling and Habitat Suitability

Species distribution models (SDMs) predict where species occur or could occur based on environmental conditions and occurrence records. They are used for conservation planning, climate change impact assessment, invasive species management, and understanding species ecology.

## What SDMs do

- **Correlative**: Learn statistical relationships between occurrence records and environmental variables
- **Predictive**: Project distributions under current and future conditions
- **Explanatory**: Identify environmental factors limiting distributions
- **Not mechanistic**: They describe correlations, not causal relationships

## Data requirements

### Occurrence data

- Presence records: locations where species was observed
- Absence data: locations where species was confirmed absent (hard to obtain)
- Pseudo-absences: randomly selected background points (commonly used)
- Presence-only methods: do not require confirmed absences

### Environmental data

- Climate variables: temperature, precipitation, etc.
- Topographic variables: elevation, slope, aspect
- Vegetation variables: land cover, NDVI
- Soil variables: soil type, moisture
- All variables should be biologically relevant and at appropriate spatial scale

## Common methods

### Presence-only methods

- **MaxEnt**: Maximum entropy modeling; widely used; produces probability maps
- **GARP**: Genetic algorithm for rule-set prediction; produces binary predictions
- **Bioclim**: Bioclimatic envelope; simple but effective for some applications

### Presence–absence methods

- **Generalized linear models (GLMs)**: logistic regression; interpretable
- **Generalized additive models (GAMs)**: flexible nonlinear relationships
- **Random forests**: ensemble method; handles nonlinear relationships and interactions
- **Boosted regression trees (BRT)**: ensemble method; high predictive performance

### Ensemble methods

- Combine multiple models to reduce uncertainty
- BIOMOD2 and similar platforms provide ensemble modeling
- Weighted by model performance

## Model evaluation

### Metrics

- **AUC (Area Under ROC Curve)**: discrimination ability; >0.7 considered good
- **TSS (True Skill Statistic)**: combines sensitivity and specificity; >0.6 considered good
- **Boyce index**: measures prediction success for presence-only data
- **Kappa**: agreement between predicted and observed

### Cross-validation

- Spatial cross-validation: hold out spatial blocks to test transferability
- Temporal cross-validation: hold out time periods
- Random cross-validation: may overestimate performance due to spatial autocorrelation

## Applications

### Conservation planning

- Identifying priority areas for protection
- Predicting species distributions under climate change
- Designing protected area networks
- Assessing habitat connectivity

### Invasive species

- Predicting potential spread of invasive species
- Identifying areas at risk of invasion
- Prioritizing management efforts

### Climate change

- Projecting future distributions under different climate scenarios
- Identifying species at risk of range shifts
- Assessing extinction risk due to climate change

### Disease ecology

- Predicting disease vector distributions
- Identifying risk areas for zoonotic diseases

## Limitations

### Correlation ≠ causation

- SDMs describe correlations, not causal relationships
- Variables may be proxies for unmeasured factors
- Results may not transfer to novel conditions

### Data quality

- Occurrence data may be biased (sampling effort, accessibility)
- Absence data are difficult to obtain
- Pseudo-absences may not be truly absent

### Spatial scale

- Resolution affects model performance and interpretation
- Mismatch between occurrence and environmental data resolution
- Scale-dependent relationships

### Temporal dynamics

- SDMs assume equilibrium between species and environment
- Dispersal limitation, biotic interactions, and time lags are not accounted for
- Future projections are highly uncertain

## Best practices

- Use high-quality occurrence data
- Select biologically relevant environmental variables
- Use appropriate spatial resolution
- Evaluate models with spatially independent data
- Use ensemble methods to reduce uncertainty
- Interpret results cautiously; they are predictions, not certainties

## References

- Elith, J., & Leathwick, J. R. (2009). Species distribution models: ecological explanation and prediction across space and time. *Annual Review of Ecology, Evolution, and Systematics*, 40, 677–697.
- Araújo, M. B., & Peterson, A. T. (2012). Uses and misuses of bioclimatic envelope modeling. *Ecology*, 93(7), 1527–1539.
- Phillips, S. J., Anderson, R. P., & Schapire, R. E. (2006). Maximum entropy modeling of species geographic distributions. *Ecological Modelling*, 190(3-4), 231–259.
- Thuiller, W., et al. (2009). BIOMOD—a platform for ensemble forecasting of species distributions. *Ecography*, 32(3), 369–373.
- GBIF. <https://www.gbif.org>.
