---
title: "STAT-000019 — Spatial Statistics in Epidemiology and Health Geography"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000019-spatial-statistics.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000006 (Bayesian inference), STAT-000011 (meta-analysis), STAT-000022 (epidemiological measures)"
---
# STAT-000019 — Spatial Statistics in Epidemiology and Health Geography

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000006 (Bayesian inference), STAT-000011 (meta-analysis), STAT-000022 (epidemiological measures)

## 1. Scope and purpose

Spatial statistics analyze data that vary across geographic space — disease incidence by region, hospital utilization by neighborhood, environmental exposures by location. The core insight is **spatial dependence**: nearby locations tend to have similar values (Tobler's first law of geography — "everything is related to everything else, but near things are more related than distant things"). Ignoring spatial correlation violates independence assumptions and can produce misleading significance tests and confidence intervals. This record covers spatial autocorrelation, clustering detection, disease mapping, and spatial regression.

## 2. Spatial data types

- **Geostatistical data:** continuous surfaces measured at points (air pollution, soil contamination) — kriging interpolates between points.
- **Lattice/areal data:** values aggregated to regions (counties, census tracts, hospital catchments) — the dominant format in epidemiology.
- **Point pattern data:** locations of individual events (disease cases, disease vectors) — spatial point process analysis.

## 3. Spatial autocorrelation

- **Moran's I:** global measure of spatial autocorrelation for areal data — analogous to correlation coefficient but for neighboring regions. Values range roughly −1 (perfect negative autocorrelation) to +1 (perfect positive); ~0 indicates random spatial pattern. Statistical significance tested by permutation.
- **Geary's C:** complementary measure sensitive to local differences.
- **Local indicators of spatial association (LISA):** Moran's I computed locally per region — identifies hot spots (high-high clusters), cold spots (low-low), and outliers (high-low, low-high). LISA cluster maps are standard exploratory tools.
- **Join count statistics:** for binary data (e.g., smoking yes/no by region).

**Why it matters:** positively autocorrelated data have effectively fewer independent observations than n suggests → standard errors underestimated → inflated Type I error. Spatial regression or cluster-robust methods are needed.

## 4. Disease cluster detection

- **Spatial scan statistics (Kulldorff):** scans circular/elliptical windows of varying size across the map to find clusters with significantly elevated (or decreased) disease rates; likelihood ratio test with Monte Carlo p-values. Software: SaTScan.
- **Besag–Newell method:** tests for clustering around each case location.
- **Kernel density estimation:** smooths point data into continuous risk surfaces; adaptive bandwidths for varying density.
- **SatScan, spatial scan in R (`spdep`, `spatstat`).**

Cluster detection generates hypotheses, not proof of causation — clusters may reflect population density, healthcare access, diagnostic practices, or environmental exposures.

## 5. Disease mapping and small-area estimation

When regions have small populations, raw rates are unstable (a single case in a small county produces an extreme rate). **Bayesian hierarchical models** (Besag–York–Mollié model) stabilize estimates by borrowing strength from neighboring regions:

log(θᵢ) = α + Xᵢβ + uᵢ + vᵢ

where θᵢ = disease risk in region i, uᵢ = spatially structured random effect (ICAR — intrinsic conditional autoregressive), vᵢ = unstructured random effect. Produces **smoothed relative risk maps** with credible intervals — the standard for cancer registry mapping, environmental health, and health inequality studies.

## 6. Spatial regression

When the outcome or predictors have spatial structure:

- **Spatial lag model:** outcome depends on neighbors' outcomes (diffusion/spillover) — y = ρWy + Xβ + ε.
- **Spatial error model:** spatial correlation in residuals — y = Xβ + u, u = λWu + ε.
- **Spatial Durbin model:** includes neighbors' covariates.
- **Geographically weighted regression (GWR):** local regression allowing coefficients to vary across space — reveals spatial non-stationarity.
- **INLA (Integrated Nested Laplace Approximations):** fast deterministic approximation for Bayesian spatial models — standard for large areal datasets.

## 7. Environmental exposure and health

- **Land use regression (LUR):** models pollution concentrations from geographic predictors (traffic, land use, meteorology) to estimate individual exposures.
- **Buffer analysis:** exposure within radius of point sources (e.g., proximity to highways, industrial sites).
- **Modifiable areal unit problem (MAUP):** results depend on how space is aggregated — analysis at different scales (census tract vs. county) can give different answers; sensitivity analysis across scales is essential.

## 8. Applications in medicine

- Cancer cluster investigations (childhood leukemia, thyroid cancer near nuclear facilities).
- Infectious disease mapping (malaria, dengue, TB hotspots).
- Healthcare access and utilization disparities.
- Environmental epidemiology (air pollution, water quality, heat islands).
- Health inequality and social determinants mapping.

## 9. Pitfalls

- Ignoring spatial autocorrelation → inflated significance.
- Ecological fallacy: region-level associations may not apply to individuals.
- MAUP: results sensitive to aggregation scale.
- Edge effects: boundary regions have fewer neighbors → unstable local estimates.
- Cluster detection without adjustment for population density or confounders → spurious clusters.

## 10. Software

R (`spdep`, `spatstat`, `INLA`, `geoda` via rgeoda, `spBayes`), GeoDa (standalone), ArcGIS Spatial Statistics, SaTScan, Python (`pysal`, `libpysal`).

## 11. Safety note

Spatial clusters are hypotheses about environmental or social determinants, not proof of causation; cluster investigations require epidemiological follow-up.
