---
title: Species Distribution Modeling
corpus_id: plants
domain: 18_plant_geography
subdomain: global_phytogeography
topic: species_distribution_modeling
document_type: methodology
biological_scale: population
geographic_scope: global — methods for predicting plant distributions
evidence_type: review
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/18_plant_geography/global_phytogeography/species_distribution_modeling.md
---

**Species distribution modeling** (SDM), also called ecological niche modeling (ENM), predicts the geographic range of a species from occurrence records and environmental variables. SDMs are among the most widely used tools in phytogeography, applied to conservation prioritization, climate-change impact assessment, invasion biology, and phylogeography.

## Conceptual basis

### The fundamental niche

A species' **fundamental niche** is the set of environmental conditions (combinations of temperature, precipitation, soil, etc.) in which it can persist. The **realized niche** is the subset actually occupied, constrained by biotic interactions and dispersal. SDMs estimate the realized niche from observed presences and project it spatially.

### The climate envelope

Most SDMs assume the species' climate niche is conservative — that it persists through time and space. The **climate envelope** is the bounded region in environmental space containing all observed occurrences. Whether niches are conserved over evolutionary time is debated; many studies find significant phylogenetic niche conservatism, while others show substantial niche evolution.

## Data requirements

### Occurrence records

- **Presence data**: georeferenced records of where the species occurs. Sources: herbarium specimens (e.g. GBIF, iDigBio, national herbaria), citizen science (iNaturalist), literature, field surveys.
- **Presence-absence data**: both presences and confirmed absences; rarer but better for some models.
- **Pseudo-absences**: background points assumed to be unoccupied; standard practice when true absences are unavailable.

### Environmental variables

- **Bioclimatic variables**: WorldClim (19 variables), CHELSA, and similar global datasets provide interpolated temperature and precipitation surfaces at 1 km or finer resolution.
- **Soil variables**: SoilGrids (ISRIC) provides global soil property layers.
- **Topographic variables**: elevation, slope, aspect derived from digital elevation models.
- **Land cover/vegetation**: MODIS land-cover, vegetation indices.
- **Future scenarios**: CMIP5/CMIP6 climate projections (e.g. WorldClim future layers, CHELSA-future) provide analogous variables for future climates under different emissions pathways (SSPs/RCPs).

## Major modeling algorithms

### Presence-only methods

- **MaxEnt** (maximum entropy): the most widely used SDM. Estimates the distribution that is most uniform (maximum entropy) subject to matching the observed environmental means; produces a suitability surface from 0 to 1.
- **Bioclim**: envelope-style methods; identifies the bounding box of observed conditions.
- **Domain**: similar envelope approach.
- **GARP** (genetic algorithm for rule-set prediction): machine-learning rule sets.

### Presence-background methods

- **MaxEnt** (in its common configuration) uses presence-background.
- **Random forests**: ensemble of classification trees trained on presence vs. pseudo-absence.
- **Boosted regression trees (BRT)**: sequential models correcting prior errors.
- **Generalized additive models (GAM)**: flexible nonlinear smooth functions.
- **GLM**: generalized linear models with polynomial/spline terms.

### Presence-absence methods

- **GLM**, **GAM**, **MaxEnt** (with true absences), **random forests**, **BRT**, **support vector machines** — when reliable absence data exist.

### Ensemble approaches

- **Ensemble forecasting**: averaging predictions from multiple algorithms to reduce model-specific bias (e.g. biomod2 in R, sdm package).
- **Ensemble across GCMs**: averaging across multiple climate models to reduce climate-scenario uncertainty.

## Evaluation

- **AUC (area under the ROC curve)**: threshold-independent measure of discrimination; widely used but criticized for prevalence dependence.
- **True Skill Statistic (TSS)**: sensitivity + specificity − 1; prevalence-independent.
- **Kappa**: agreement between predicted and observed; criticized.
- **Boyce index**: measures how well predictions match observed presences.
- **Cross-validation**: spatial blocking is essential — random splits overestimate performance because nearby points share environment.

## Applications

### Conservation planning

- Identifying areas suitable for species persistence under future climates.
- Gap analysis: finding unprotected areas of suitable habitat.
- Assessing extinction risk for narrow endemics.

### Climate-change impact assessment

- Projecting range shifts under CMIP5/CMIP6 scenarios.
- Identifying species at risk of losing all suitable habitat.
- Prioritizing climate refugia.

### Invasive species

- Predicting invasion risk areas from native-range models.
- Assessing establishment potential in new regions.

### Phylogeography and historical biogeography

- Projecting past distributions (e.g. Last Glacial Maximum ~21 ka) using paleoclimate reconstructions (CCSM3, MIROC-ESM).
- Testing hypotheses about refugia and recolonization.

## Limitations and criticisms

- **Niche conservatism assumption**: species may adapt or have evolved niche differences.
- **Dispersal limitation**: models predict suitable habitat, not actual colonization; many species cannot disperse fast enough.
- **Biotic interactions**: models ignore competitors, predators, mutualists.
- **Equilibrium assumption**: presumes species occupy all suitable habitat — often false for recently arrived or declining species.
- **Sampling bias**: occurrence data cluster near roads, cities, and research stations; models inherit this bias unless corrected.
- **Transferability**: models calibrated in one region often fail when transferred to another (the "transferability problem").
- **Algorithm sensitivity**: different algorithms produce different predictions; ensemble approaches help but do not eliminate uncertainty.

## Best practices

1. Use multiple algorithms and ensemble.
2. Spatially thin occurrence data to reduce autocorrelation.
3. Use spatially blocked cross-validation.
4. Include relevant non-climatic variables (soil, topography) where data permit.
5. Assess variable importance and multicollinearity.
6. Project to multiple climate scenarios and report uncertainty.
7. Compare predictions with independent data (e.g. held-out regions, herbarium time series).

## Software and platforms

- **R packages**: *dismo* (MaxEnt, bioclim, domain), *biomod2*, *sdm*, *ENMeval*, *blockCV.
- **MaxEnt software**: standalone Java application by Steven Phillips.
- **Python**: *elapid*, *scikit-bio, custom pipelines.
- **Online platforms**: Wallace (web-based MaxEnt/SDM platform), AquaMaps, BioMod.
- **Data sources**: GBIF, POWO, iNaturalist, herbarium portals; WorldClim, CHELSA, SoilGrids, ASTER GDEM.

## References

- Elith, J. & Leathwick, J. R. "Species distribution models: ecological explanation and prediction across space and time." *Annual Review of Ecology, Evolution, and Systematics* 40:677–697, 2009.
- Peterson, A. T. et al. *Ecological Niches and Geographic Distributions*. Princeton University Press, 2011.
- Phillips, S. J. et al. "Maximum entropy modeling of species geographic distributions." *Ecological Modelling* 190:231–259, 2006.
- Araújo, M. B. & Guisan, A. "Five (or so) challenges in species distribution modelling." *Journal of Biogeography* 33:1677–1688, 2006.
- Merow, C. et al. "What do we gain from simplicity versus complexity in species distribution models?" *Ecography* 37:1267–1281, 2014.
- Thuiller, W. et al. "Climate change threats to plant diversity in Europe." *PNAS* 102:8245–8250, 2005.
- Hijmans, R. J. et al. "Very high resolution interpolated climate surfaces for global land areas." *International Journal of Climatology* 25:1965–1978, 2005.
