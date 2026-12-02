---
title: Species Distribution Modeling
corpus_id: plants
domain: 20_research_methods
subdomain: computational_methods
topic: species_distribution_modeling
document_type: method
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/20_research_methods/computational_methods/species_distribution_modeling.md
---

Species distribution modeling (SDM) predicts the geographic distribution of species — where they occur now and where they may occur under future climates — using occurrence records and environmental data. SDM is central to ecology, conservation, invasion biology, and climate change impact assessment for plants (see `plant_bioinformatics.md`; see `remote_sensing_and_vegetation_monitoring.md`, `gis_in_botany.md`).

## Core concept

- **Input**: species occurrence records (presence-only or presence-absence) + environmental variables (climate, soil, topography).
- **Model**: statistical/machine-learning algorithm learns the relationship between environment and occurrence.
- **Output**: suitability map predicting where the species could occur — current and future distributions.

## Data requirements

- **Occurrence data**: georeferenced records from herbaria, GBIF, field surveys, citizen science (iNaturalist). Presence-only data is common for plants; presence-absence requires systematic surveys.
- **Environmental data**: climate variables (temperature, precipitation — WorldClim, CHELSA), soil (SoilGrids), topography (SRTM, ASTER), land cover.
- **Background/pseudo-absence**: sample environmental space where species is absent — randomly selected points or targeted absences.

## Modeling algorithms

- **MaxEnt (Maximum Entropy)**: most widely used for presence-only data; estimates probability distribution maximizing entropy subject to environmental constraints — robust, handles complex relationships.
- **Bioclim**: envelope method — defines climate space occupied by species; simple but limited.
- **GAM/GLM**: generalized additive models — interpretable, handles nonlinear relationships.
- **Random forest**: machine learning — high accuracy, captures interactions; less interpretable.
- **Boosted regression trees (BRT)**: ensemble method — good for complex relationships.
- **Ensemble models**: combine multiple algorithms — improves robustness (e.g., biomod2 package).

## Model evaluation

- **AUC (area under ROC curve)**: discrimination ability — values >0.7 acceptable, >0.9 excellent.
- **True Skill Statistic (TSS)**: sensitivity + specificity − 1 — threshold-independent.
- **Kappa**: agreement between predicted and observed — threshold-dependent.
- **Cross-validation**: spatial or random splits — spatial CV avoids overestimating performance due to spatial autocorrelation.
- **Independent test data**: validation on held-out occurrences.

## Applications

- **Conservation**: identifying suitable habitat for threatened species; designing protected areas.
- **Invasion biology**: predicting where invasive species may spread — e.g., predicting kudzu, cheatgrass, or tree-of-heaven ranges.
- **Climate change**: projecting future distributions under climate scenarios — identifies species at risk, range shifts, novel climates.
- **Restoration**: identifying suitable sites for reintroduction or habitat restoration.
- **Agriculture**: predicting crop pest/disease distributions, weed ranges.

## Plant-specific challenges

- **Presence-only data**: most plant occurrence data is presence-only — requires methods like MaxEnt that handle this.
- **Sampling bias**: occurrence records cluster near roads, cities, herbaria — spatial bias must be corrected.
- **Dispersal limitation**: SDM predicts suitable habitat, not actual distribution — species may not reach suitable areas due to dispersal barriers.
- **Biotic interactions**: competitors, predators, mutualists affect distribution — not captured by environmental-only models.
- **Human influence**: land use, agriculture, urbanization override climate suitability.

## Future climate projections

- **Downscaling**: global climate models (GCMs) → regional climate models (RCMs) → local projections.
- **Emission scenarios**: RCPs (Representative Concentration Pathways) → SSPs (Shared Socioeconomic Pathways).
- **Uncertainty**: model uncertainty, climate scenario uncertainty, dispersal uncertainty — ensemble approaches quantify this.

## Software

- **MaxEnt**: maximum entropy modeling — standalone or via dismo/enmSdmX R packages.
- **biomod2**: ensemble modeling platform — multiple algorithms.
- **ENMeval**: tuning MaxEnt parameters.
- **SDMtoolbox**: ArcGIS toolbox.
- **R packages**: dismo, ENMeval, sdm, MaxentVariableImportance.

## Model types in detail

### Presence-only methods

Most plant occurrence databases (GBIF, herbarium records) contain presence-only data — we know where species was observed, not where it was searched and absent. MaxEnt handles this by contrasting occurrence sites against a sample of the background environment; it estimates the probability distribution that is closest to uniform while matching the environmental conditions at occurrence sites. This makes it the default choice for most plant SDM work, though it assumes that absence of records does not mean absence of the species — reasonable for widespread species, problematic for rare or under-surveyed taxa.

### Presence-absence methods

When systematic surveys provide true absences (e.g., vegetation plots where species was searched for but not found), methods like random forest, boosted regression trees, and logistic regression can exploit the contrast directly. These typically outperform presence-only methods when absences are reliable, but absences are hard to confirm — a species may be present but undetected.

### Ensemble approaches

The `biomod2` platform and similar tools run multiple algorithms and combine predictions weighted by evaluation scores. Ensembles are more robust than single models because different algorithms capture different aspects of the environment–occurrence relationship; disagreement among models also flags areas of uncertainty.

## Feature selection and multicollinearity

Environmental predictors are often highly correlated (e.g., annual mean temperature and temperature of warmest month). Including correlated predictors inflates variance and produces unstable models. Common remedies:

- Variance inflation factor (VIF) screening to remove redundant variables.
- Principal components analysis on environmental layers.
- Biological reasoning — choose variables known to limit the species (e.g., minimum temperature for frost-sensitive species).

## Transferability and extrapolation

Models trained on current climates may fail when projected to future climates outside the training range — a problem called **non-analog climates** or extrapolation. MaxEnt clamps predictions to the training range, which can underestimate risk; other methods may extrapolate wildly. Best practice: report where future climates fall outside the training envelope (multivariate environmental similarity surfaces, Mess) and interpret those regions cautiously.

## References

- Elith, J. & Leathwick, J.R. (2009). "Species distribution models: ecological explanation and prediction across space and time." *Annual Review of Ecology, Evolution, and Systematics* 40: 677–697.
- Phillips, S.J. et al. (2006). "Maximum entropy modeling of species geographic distributions." *Ecological Modelling* 190: 231–259.
- Araújo, M.B. et al. (2019). "Standards for distribution models in biodiversity assessments." *Science Advances* 5: eaat4858.
- Guisan, A. et al. (2017). "Predicting species distributions for conservation decisions." *Ecology Letters* 20: 1424–1435.
- Hijmans, R.J. et al. (2005). "Very high resolution interpolated climate surfaces for global land areas." *International Journal of Climatology* 25: 1965–1978 — WorldClim.
