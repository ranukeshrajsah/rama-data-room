---
title: Statistical Methods and Reproducibility in Zoological Research
corpus_id: animals
domain: 26_research_methods
subdomain: experimental_design
topic: statistics-reproducibility
document_type: methodology
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/26_research_methods/experimental_design/statistical_methods_and_reproducibility.md
---

# Statistical Methods and Reproducibility in Zoological Research

Zoological data are rarely simple: they are often non-normal, hierarchically structured, spatially autocorrelated, and collected at multiple levels (individuals within groups within populations). Appropriate statistical methods are essential for valid inference, and reproducibility — the ability of others to repeat and verify analyses — is increasingly demanded by funders and journals.

## Types of data in zoology

- **Count data**: number of individuals, nests, calls, prey items. Often Poisson or negative binomial distributed; variance often increases with mean.
- **Proportion data**: sex ratios, survival rates, proportion of time spent in behaviour. Beta-binomial or logistic models.
- **Continuous data**: body size, mass, distance, duration. Often log-normal or skewed; may require transformation.
- **Time-to-event data**: survival times, latency to response, duration of behaviour. Survival analysis (Cox proportional hazards, Kaplan-Meier).
- **Categorical data**: species, sex, habitat type, behaviour category. Chi-square, logistic regression, multinomial models.
- **Spatial data**: locations, home ranges, distribution. Spatial autocorrelation must be accounted for.
- **Temporal data**: activity patterns, seasonal cycles, migration timing. Time-series analysis, circular statistics for periodic data.
- **Genetic data**: allele frequencies, heterozygosity, sequence variation. Population genetics statistics, phylogenetic methods.

## Choosing the right model

### Generalized linear models (GLMs)

GLMs extend linear regression to non-normal data via a link function and error distribution:

- **Poisson regression**: count data with mean = variance.
- **Negative binomial regression**: count data with overdispersion (variance > mean).
- **Binomial/logistic regression**: proportion data, presence/absence.
- **Gamma regression**: positive continuous data with constant coefficient of variation.

### Mixed-effects models

Mixed-effects models include both fixed effects (treatment, sex, season) and random effects (individual, group, site, observer). They correctly handle non-independence when observations are clustered. Linear mixed models (LMMs) for continuous data; generalized linear mixed models (GLMMs) for non-normal data.

Random effects should match the experimental design: if individuals are measured repeatedly, individual is a random effect; if sites are sampled within regions, site and region may both be random effects.

### Bayesian methods

Bayesian methods provide posterior distributions for parameters, naturally incorporate prior knowledge, and handle complex hierarchical models. Tools include Stan, JAGS, BUGS, and PyMC. Bayesian methods are increasingly used in ecology and evolution for their flexibility.

### Phylogenetic comparative methods

When species are compared, shared ancestry violates independence. Phylogenetic generalized least squares (PGLS), phylogenetic ANOVA, and independent contrasts account for phylogenetic non-independence.

### Spatial and temporal autocorrelation

Observations close in space or time are correlated. Spatial autoregressive models, generalized estimating equations (GEEs), and mixed models with spatial or temporal correlation structures account for this.

## Common statistical pitfalls

- **Pseudoreplication**: treating repeated measures on the same individual as independent samples.
- **Multiple testing**: testing many hypotheses without correction inflates false positives; use Bonferroni, FDR, or hierarchical models.
- **Model selection bias**: selecting the model with the lowest AICc from many candidates without accounting for selection uncertainty.
- **Overfitting**: including too many predictors relative to sample size; cross-validation or information criteria help.
- **Ignoring random effects**: treating clustered data as independent inflates significance.
- **Transforming data unnecessarily**: modern methods (GLMMs) handle non-normal data directly; transformations can distort interpretation.
- **Publication bias**: negative results are less likely to be published, distorting the literature.

## Reproducibility

### What reproducibility means

- **Repeatability**: same data, same analysis → same result.
- **Replicability**: new data, same methods → consistent result.
- **Robustness**: result holds under reasonable variations in analysis.

### Practices for reproducible research

- **Pre-registration**: register hypotheses and analysis plans before data collection (e.g., OSF, AsPredicted).
- **Open data**: deposit raw data in public repositories (Dryad, Figshare, Zenodo, institutional repositories).
- **Open code**: share analysis scripts and workflows (GitHub, GitLab, Code Ocean).
- **Version control**: use version control for code and data to track changes.
- **Documentation**: document data collection, cleaning, and analysis steps in detail.
- **Containerization**: use Docker or similar to ensure software environments are reproducible.

### Reporting standards

- Report sample sizes, effect sizes, and confidence intervals, not just p-values.
- Report all analyses performed, including negative results.
- Report model diagnostics and assumptions.
- Report data exclusions and reasons.
- Follow reporting guidelines (e.g., ARRIVE for animal research, CONSORT for clinical trials).

## Software and tools

- **R**: comprehensive statistical computing environment; packages include `lme4`, `glmmTMB`, `brms`, `ape`, `phytools`.
- **Python**: `statsmodels`, `pymc`, `scikit-learn`, `numpy`, `pandas`.
- **Program MARK**: capture-recapture and survival analysis.
- **Bugs/JAGS/Stan**: Bayesian modeling.
- **QGIS/R**: spatial analysis.

## References

- Bolker, B. M. (2008). *Ecological Models and Data in R*. Princeton University Press.
- Gelman, A., & Hill, J. (2006). *Data Analysis Using Regression and Multilevel/Hierarchical Models*. Cambridge University Press.
- Crawley, M. J. (2012). *The R Book* (2nd ed.). Wiley.
- Nakagawa, S., & Cuthill, I. C. (2007). Effect size, confidence interval and statistical significance: a practical guide for biologists. *Biological Reviews*, 82(4), 591–605.
- Open Science Collaboration. (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251), aac4716.
