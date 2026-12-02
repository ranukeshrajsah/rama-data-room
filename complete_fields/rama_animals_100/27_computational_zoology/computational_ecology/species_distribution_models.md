---
title: Species Distribution Models and Habitat Suitability Analysis
corpus_id: animals
domain: 27_computational_zoology
subdomain: computational_ecology
topic: species-distribution-models
document_type: methodology
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/computational_ecology/species_distribution_models.md
---

# Species Distribution Models and Habitat Suitability Analysis

Species distribution models (SDMs) predict where species occur or could occur based on environmental conditions and occurrence records. They are used for conservation planning, climate change impact assessment, invasive species management, and understanding niche evolution. However, SDMs are models of environmental association, not direct measures of habitat suitability or physiological tolerance.

## Data requirements

### Occurrence data

SDMs require georeferenced occurrence records: species presence points (and ideally absences or background points). Sources include:

- **Museum and herbarium records**: historical and contemporary specimens with coordinates.
- **Citizen science**: eBird, iNaturalist, GBIF, national biodiversity databases.
- **Systematic surveys**: standardized presence/absence or abundance data.
- **Literature**: published locality records.

Data quality is critical: errors in identification, georeferencing, and taxonomic assignment propagate into model predictions. Data should be filtered for coordinate uncertainty, temporal relevance, and taxonomic validity.

### Environmental data

Predictor variables describe the environment at each occurrence location:

- **Climate**: temperature, precipitation, seasonality (WorldClim, CHELSA, PRISM).
- **Topography**: elevation, slope, aspect (SRTM, ASTER).
- **Land cover**: vegetation type, land use, urbanization (MODIS, Landsat, national datasets).
- **Soil**: soil type, pH, moisture (SoilGrids, national soil surveys).
- **Hydrology**: distance to water, river networks, wetlands.

Predictors should be biologically relevant to the species and not overly correlated (multicollinearity). Variable selection should be guided by species ecology, not just statistical criteria.

### Absence or background data

Most SDMs use presence-only data with background (pseudo-absence) points sampled from the study region. True absences are rare because non-detection does not equal absence. Presence-background methods (e.g., MaxEnt) compare presence to background; presence-absence methods (e.g., GLMs, random forests) require reliable absence data.

## Model types

### Presence-background methods

- **MaxEnt (maximum entropy)**: finds the distribution of maximum entropy (closest to uniform) subject to constraints from presence data and environmental variables. Widely used, performs well with presence-only data, but can overfit and may produce unrealistic predictions in novel environments.
- **ENFA (Ecological Niche Factor Analysis)**: compares presence to background in multivariate environmental space; identifies marginality (how different presence is from background) and specialization.

### Presence-absence methods

- **Generalized linear models (GLMs)**: logistic regression relating presence/absence to environmental predictors.
- **Generalized additive models (GAMs)**: flexible non-linear relationships.
- **Random forests**: ensemble of decision trees; handles non-linear relationships and interactions; provides variable importance.
- **Boosted regression trees (BRTs)**: gradient boosting of trees; often outperforms other methods.
- **Support vector machines (SVMs)**: classify presence/absence in environmental space.

### Ensemble methods

Ensemble models combine predictions from multiple SDM algorithms, weighted by performance. They reduce model-specific biases and provide more robust predictions. The `biomod2` and `sdm` R packages implement ensemble workflows.

## Model evaluation

### Data partitioning

Models are evaluated on held-out data (cross-validation or temporal/spatial splits). Random partitioning can overestimate performance because nearby points are correlated; spatial or temporal partitioning is more conservative.

### Evaluation metrics

- **AUC (area under ROC curve)**: discrimination ability; 0.5 = random, 1.0 = perfect. AUC >0.8 is generally considered good, but AUC can be misleading with presence-only data.
- **TSS (True Skill Statistic)**: sensitivity + specificity - 1; ranges from -1 to 1; 0 = random, 1 = perfect.
- **Boyce index**: measures how well predictions rank suitability across the range; useful for presence-only data.
- **Kappa**: agreement between predicted and observed; criticized for dependence on prevalence.

### Variable importance

Permutation importance or model-specific measures identify which predictors contribute most to predictions. Interpretation requires ecological knowledge.

## Applications and limitations

### Applications

- **Conservation**: identifying priority areas for protection, assessing habitat loss, planning corridors.
- **Climate change**: projecting future distributions under climate scenarios.
- **Invasive species**: predicting potential invasion ranges.
- **Disease ecology**: modeling vector distributions and disease risk.
- **Fossil and paleoecology**: reconstructing past distributions.

### Limitations

- **Correlation ≠ causation**: SDMs model environmental association, not physiological tolerance or biotic interactions.
- **Non-equilibrium**: species may not be at equilibrium with their environment (e.g., recently introduced, still expanding range).
- **Dispersal limitation**: SDMs assume species can reach all suitable habitat; dispersal barriers may prevent this.
- **Novel environments**: projections to future climates may involve environmental conditions outside the training range (extrapolation).
- **Scale dependence**: predictions depend on spatial resolution and extent.
- **Presence-only bias**: sampling bias in occurrence data (e.g., roads, population centers) propagates into predictions.

## Best practices

- Use high-quality, spatially and temporally relevant occurrence data.
- Select ecologically meaningful predictors and check for multicollinearity.
- Use ensemble models and multiple algorithms.
- Evaluate with spatially or temporally independent data.
- Interpret predictions as habitat suitability, not guaranteed occurrence.
- Account for sampling bias and dispersal limitation.
- Report uncertainty and model assumptions.

## References

- Elith, J., & Leathwick, J. R. (2009). Species distribution models: ecological explanation and prediction across space and time. *Annual Review of Ecology, Evolution, and Systematics*, 40, 677–697.
- Thuiller, W., Lafourcade, B., Engler, R., & Araújo, M. B. (2009). BIOMOD – a platform for ensemble forecasting of species distributions. *Ecography*, 32(3), 369–373.
- Phillips, S. J., Anderson, R. P., & Schapire, R. E. (2006). Maximum entropy modeling of species geographic distributions. *Ecological Modelling*, 190(3–4), 231–259.
- Hijmans, R. J., Phillips, S., Leathwick, J., & Elith, J. (2023). *dismo: Species Distribution Modeling*. R package.
- Guisan, A., & Thuiller, W. (2005). Predicting species distribution: offering more than simple habitat models. *Ecology Letters*, 8(9), 993–1009.
