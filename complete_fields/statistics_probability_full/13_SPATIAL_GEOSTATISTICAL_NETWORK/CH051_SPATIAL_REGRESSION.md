---
domain_id: STAT-13-051
title: Spatial Regression, Gaussian Markov Random Fields, and Bayesian Spatial Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [spatial regression, spatial lag, spatial error, spatial Durbin, GMRF, CAR model, BYM model, spatial confounding, INLA, spatial GLMM]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/13_SPATIAL_GEOSTATISTICAL_NETWORK/CH051_SPATIAL_REGRESSION.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Spatial Regression, Gaussian Markov Random Fields, and Bayesian Spatial Models

## Abstract

When the goal is not interpolation but *explanation* — estimating the effect of covariates while accounting for spatial structure — spatial regression models are the tool. This chapter covers the classical spatial econometrics framework (spatial lag, spatial error, and spatial Durbin models), the lattice-based Gaussian Markov random field (GMRF) approach with the conditional autoregressive (CAR) and Besag–York–Mollié (BYM) models that dominate disease-mapping and small-area estimation, the computational machinery of integrated nested Laplace approximation (INLA) and stochastic partial differential equations (SPDE) that makes large-scale Bayesian spatial modeling feasible, and the critical problem of **spatial confounding** — the bias that arises when covariates are themselves spatially structured. We distinguish model-based spatial dependence (a random effect with spatial covariance) from structural dependence (a lagged dependent variable), and we discuss when each is appropriate.

## Keywords

spatial lag model · spatial error model · spatial Durbin · GMRF · CAR · BYM · ICAR · spatial confounding · INLA · SPDE · spatial GLMM · disease mapping

## 1. Two Kinds of Spatial Dependence in Regression

Suppose we observe $(Y_i, X_i, s_i)$ for $i = 1, \ldots, n$, where $Y_i$ is an outcome, $X_i$ a vector of covariates, and $s_i$ a location. There are two fundamentally different ways spatial dependence enters:

1. **Model-based (random-effect) dependence**: $Y_i = X_i'\beta + u(s_i) + \varepsilon_i$, where $u(s)$ is a spatially correlated random field and $\varepsilon_i$ is independent noise. The spatial structure is in the *residuals*, not in the outcome itself. This is the geostatistical/Bayesian hierarchical view.
2. **Structural (lagged-dependent-variable) dependence**: $Y_i$ depends directly on neighboring $Y_j$ values: $Y_i = \rho \sum_j w_{ij} Y_j + X_i'\beta + \varepsilon_i$. This is the spatial econometrics view, where the spatial dependence is part of the *data-generating mechanism*.

The distinction matters: model-based dependence treats spatial correlation as nuisance to be accounted for; structural dependence treats it as a substantive feature to be estimated. Both can be misspecified; the choice should be guided by the scientific question.

## 2. Classical Spatial Econometrics Models

### 2.1 The spatial lag model (SAR)

$$Y = \rho W Y + X\beta + \varepsilon, \qquad \varepsilon \sim N(0, \sigma^2 I),$$

where $W$ is the row-standardized weights matrix and $\rho \in (-1, 1)$ is the spatial autoregressive parameter. The model says each observation depends on a weighted average of its neighbors' outcomes. The reduced form is $Y = (I - \rho W)^{-1}(X\beta + \varepsilon)$, which exists when $\rho$ is not an eigenvalue of $W$ (for row-standardized $W$, $|\rho| < 1$ ensures this).

**Interpretation of $\rho$**: it measures the strength of spatial dependence in the *outcome* after adjusting for covariates. A positive $\rho$ means neighboring outcomes are similar beyond what covariates explain. However, $\rho$ does not have a simple causal interpretation — it is a reduced-form parameter.

### 2.2 The spatial error model (SEM)

$$Y = X\beta + u, \qquad u = \lambda W u + \varepsilon, \qquad \varepsilon \sim N(0, \sigma^2 I),$$

or in reduced form $u = (I - \lambda W)^{-1}\varepsilon$. Here the spatial dependence is in the *errors*, not the outcome. The SEM is equivalent to generalized least squares with a spatially structured covariance matrix $\Omega = \sigma^2 (I - \lambda W)^{-1}(I - \lambda W')^{-1}$.

**SEM vs. lag model**: the SEM assumes the spatial dependence is a nuisance (unobserved spatially correlated factors); the lag model assumes it is substantive (direct interaction between units). The choice matters for inference: in the lag model, $\hat\beta$ has different properties than in the SEM, and the spatial multiplier $(I - \rho W)^{-1}$ complicates interpretation of $\beta$ as a direct effect.

### 2.3 The spatial Durbin model (SDM)

$$Y = \rho W Y + X\beta + WX\theta + \varepsilon,$$

which adds spatially lagged covariates $WX$. The SDM nests both the lag and error models as special cases (when $\theta = -\rho\beta$ it reduces to SEM; when $\theta = 0$ it reduces to SAR) and allows covariate effects to spill over to neighbors. It is the most flexible of the classical models but also the most parameter-heavy.

### 2.4 Estimation

Maximum likelihood estimation of these models is standard (see Anselin 1988; LeSage & Pace 2009). The log-likelihood for the lag model is

$$\ell(\rho, \beta, \sigma^2) = \log|I - \rho W| - \frac{n}{2}\log(2\pi\sigma^2) - \frac{1}{2\sigma^2}(Y - \rho WY - X\beta)'(Y - \rho WY - X\beta),$$

where $\log|I - \rho W|$ is the Jacobian term that distinguishes spatial ML from OLS. For large $n$, this determinant is expensive; approximations (e.g., Monte Carlo, or the "approximate" likelihood of Ord) are used. Bayesian estimation via MCMC is also common.

## 3. Gaussian Markov Random Fields on Lattices

For areal data, the dominant modern approach is the **Gaussian Markov random field (GMRF)**: a multivariate normal distribution with a sparse precision matrix $Q = \Sigma^{-1}$, where $Q_{ij} \neq 0$ only for neighbors. Sparsity makes GMRFs computationally tractable for large $n$ because many operations reduce to sparse matrix algebra.

### 3.1 The CAR model

The **conditional autoregressive (CAR)** model specifies the full conditional distribution of each $u_i$ given its neighbors:

$$u_i \mid u_{-i} \sim N\left(\frac{\sum_j w_{ij} u_j}{\sum_j w_{ij}},\ \frac{\sigma^2}{\sum_j w_{ij}}\right).$$

Equivalently, the joint density is $p(u) \propto \exp\left(-\frac{1}{2\sigma^2} u' Q u\right)$ with $Q = D - W$ (the graph Laplacian), where $D = \text{diag}(\sum_j w_{ij})$. The CAR model has an improper prior when $Q$ is singular (which it is for connected graphs, since $Q\mathbf{1} = 0$); this is handled by adding a small ridge or by constraining $\sum_i u_i = 0$.

### 3.2 The BYM model

The **Besag–York–Mollié (BYM)** model combines a spatially structured CAR component with an unstructured iid component:

$$u_i = v_i + e_i, \qquad v \sim \text{CAR}(\sigma_v^2), \qquad e_i \sim N(0, \sigma_e^2).$$

This decomposition separates spatially structured variation ($v$) from unstructured overdispersion ($e$). It is the workhorse of disease mapping: $Y_i \sim \text{Poisson}(E_i \lambda_i)$ with $\log \lambda_i = \alpha + X_i'\beta + u_i$, where $E_i$ is the expected count (e.g., population offset) and $u_i$ is the BYM random effect. The BYM model was introduced by Besag, York, and Mollié (1991) and remains the standard for small-area estimation of disease rates.

### 3.3 The Leroux prior

A modern alternative to BYM is the **Leroux prior**, which interpolates between CAR and iid via a single parameter $\rho \in [0,1]$:

$$Q = \rho D + (1-\rho) I \quad \text{(scaled appropriately)}.$$

When $\rho = 1$ it is CAR; when $\rho = 0$ it is iid. The Leroux prior avoids the BYM model's identifiability issues (the split between $v$ and $e$ is weakly identified) by using a single precision parameter.

## 4. Computation: INLA and SPDE

Bayesian spatial models were historically estimated by MCMC, which is slow for large $n$ (each iteration requires $O(n^3)$ matrix operations for dense covariance). Two computational breakthroughs changed this:

### 4.1 Integrated nested Laplace approximation (INLA)

INLA (Rue, Martino, & Chopin 2009) approximates the posterior marginals of latent Gaussian models — which include all GMRF-based spatial models — by deterministic numerical integration rather than MCMC. It is orders of magnitude faster than MCMC for the models it handles and has become the standard for disease mapping and small-area estimation. The R-INLA package implements it.

### 4.2 Stochastic partial differential equations (SPDE)

For point-referenced (geostatistical) data, the SPDE approach (Lindgren, Rue, & Lindström 2011) approximates a Gaussian process with a Matérn covariance by a GMRF defined on a triangulated mesh over the study region. This reduces the dense $n \times n$ covariance to a sparse precision matrix, enabling fast Bayesian inference for large spatial datasets. The `inlabru` and `INLA` packages implement SPDE models. This is the bridge between the geostatistical (kriging) framework of the previous chapter and the Bayesian hierarchical framework.

## 5. Spatial Confounding

### 5.1 The problem

**Spatial confounding** arises when a covariate $X$ is itself spatially structured and correlated with the spatial random effect $u(s)$. In the model $Y = X\beta + u + \varepsilon$, if $X$ and $u$ are correlated, the estimate $\hat\beta$ can be biased — the covariate "absorbs" some of the spatial effect, or the spatial effect absorbs some of the covariate effect. This is the spatial analog of omitted-variable bias.

Spatial confounding is distinct from classical confounding: it arises even when all confounders are measured, because the spatial random effect is correlated with the covariate by construction. It is a consequence of the model-based dependence assumption.

### 5.2 Consequences and remedies

The bias can be substantial when the spatial range is large relative to the covariate's spatial scale. Remedies include:

- **Restricted spatial regression (RSR)**: project the covariates onto the orthogonal complement of the spatial random effect's space, so that $X$ and $u$ are orthogonal by construction. This eliminates confounding but changes the estimand.
- **Spatial+ / SPDE-based approaches**: use the SPDE framework to separate the spatial effect into a "confounded" component (aligned with $X$) and an "unconfounded" component.
- **Including spatially lagged covariates**: the spatial Durbin model partially addresses confounding by modeling covariate spillovers.
- **Sensitivity analysis**: fit models with and without spatial effects and compare $\hat\beta$; large differences indicate potential confounding.

Spatial confounding is an active research area; the "right" remedy depends on whether the spatial effect is considered nuisance or signal, and on the inferential goal (estimation vs. prediction).

## 6. Spatial GLMMs and Non-Gaussian Outcomes

The GMRF framework extends naturally to non-Gaussian outcomes via **generalized linear mixed models (GLMMs)**: $g(E[Y_i]) = X_i'\beta + u_i$ with $u$ a GMRF. For count data (disease mapping), $Y_i \sim \text{Poisson}(E_i \exp(X_i'\beta + u_i))$; for binary data, $Y_i \sim \text{Bernoulli}(\text{logit}^{-1}(X_i'\beta + u_i))$. INLA handles these models efficiently. The spatial dependence is in the latent Gaussian field $u$, which induces dependence in the observed outcomes through the link function.

## 7. Model Selection and Diagnostics

Choosing among spatial models (lag vs. error vs. Durbin; CAR vs. BYM vs. Leroux; with vs. without confounding correction) is nontrivial. Practical guidance:

- **For explanation with covariates**: prefer model-based (GMRF/GLMM) approaches; check for spatial confounding; report sensitivity.
- **For prediction**: kriging/GPR may be simpler and more accurate; spatial regression models can be used for regression kriging.
- **For areal data**: GMRF models (BYM, Leroux) are standard; check residual spatial autocorrelation (Moran's I on residuals).
- **For point data**: SPDE/GPR for continuous outcomes; log-Gaussian Cox processes for point patterns.
- **Model comparison**: use DIC, WAIC, or cross-validation (spatially blocked CV to avoid leakage); avoid AIC for models with different random-effect structures.

## 8. Worked Example: Disease Mapping with the BYM Model

Consider county-level cancer counts $Y_i$ with population offsets $E_i$ (expected cases). The BYM model is

$$Y_i \sim \text{Poisson}(E_i \lambda_i), \qquad \log \lambda_i = \alpha + X_i'\beta + v_i + e_i,$$

where $v_i$ is the spatially structured CAR component and $e_i$ is the unstructured iid component. Suppose $X_i$ includes median income and smoking prevalence. The fitted model yields:

- $\hat\beta_{\text{income}} = -0.02$: a $10,000 increase in median income is associated with a $e^{-0.2} \approx 0.82$ rate ratio — an 18% reduction in cancer rate, adjusting for spatial effects and smoking.
- The spatial variance $\hat\sigma_v^2$ is large relative to $\hat\sigma_e^2$: most of the residual variation is spatially structured, indicating strong neighborhood effects (shared environmental exposures, healthcare access, migration patterns).
- The posterior for $\lambda_i$ in a high-rate county shows a smoothed estimate pulled toward the neighborhood mean — the BYM model borrows strength across space, which is exactly what is wanted when individual county counts are noisy.

The key inferential output is not just $\hat\beta$ but the **smoothed relative risks** $\hat\lambda_i$ and their posterior credible intervals. Counties with few cases have wide intervals; the spatial smoothing stabilizes estimates that would be unstable under a non-spatial Poisson model.

## 9. The Role of the Weights Matrix in Spatial Regression

Every spatial regression model requires a weights matrix $W$, and its specification is a modeling choice, not a technical detail. The matrix encodes the analyst's theory of which units interact:

- **Contiguity-based $W$** (shared borders) is natural for areal data where interaction occurs across boundaries — disease spread, trade flows, commuting.
- **Distance-based $W$** (inverse distance, Gaussian kernel) is natural when interaction decays smoothly with distance.
- **k-nearest-neighbor $W$** adapts to irregular point patterns but can create asymmetric neighborhoods.

The choice of $W$ affects both the estimate of $\rho$ (or the spatial random effect's covariance) and the substantive interpretation. A large $\rho$ under one $W$ may be small under another. Best practice includes: (i) justifying $W$ from subject-matter knowledge of the interaction mechanism; (ii) reporting sensitivity to alternative $W$ specifications; and (iii) for model-based GMRF approaches, remembering that the CAR/BYM models themselves encode a specific spatial dependence structure — the precision matrix $Q = D - W$ — so the choice of $W$ is still present, just hidden inside the GMRF.

## 10. Space-Time Extensions

Spatial models extend naturally to **spatiotemporal data** — observations indexed by both location $s$ and time $t$. The simplest extension adds a temporal dimension to the spatial random effect: $u(s, t) = u_s(s) + u_t(t) + u_{st}(s,t)$, separating spatial, temporal, and interaction components. More sophisticated models include **spatiotemporal covariance functions** $C(h_s, h_t)$ that decay in both space and time, and **dynamic spatial models** where the spatial effect evolves over time (e.g., a spatially correlated random walk). For areal data observed over time, the **Bayesian spatiotemporal model** with a separable space-time precision matrix is standard and computationally feasible via INLA. For point-referenced data, **stochastic partial differential equation (SPDE)** approaches extend to space-time by treating time as an additional dimension in the mesh.

The key challenge in spatiotemporal modeling is computational: the covariance matrix grows as $n_{space} \times n_{time}$, and naive approaches are infeasible for large panels. The separable covariance assumption — $C((s,t), (s',t')) = C_s(s,s') \cdot C_t(t,t')$ — reduces the problem to manageable size but assumes space and time interactions are multiplicative, which may not hold. Nonseparable models are more flexible but computationally demanding.

## 11. Choosing Among Spatial Modeling Frameworks

The three frameworks covered in this chapter serve different purposes and should not be seen as competitors:

| Framework | Dependence type | Best for | Key limitation |
|-----------|----------------|----------|----------------|
| Spatial lag (SAR) | Structural ($\rho WY$) | Spillover/interdependence of outcomes | $\rho$ hard to interpret causally; $O(n^3)$ ML |
| Spatial error (SEM) | Nuisance (correlated errors) | Efficient $\beta$ estimation under spatial nuisance | Does not model outcome spillovers |
| GMRF/BYM (Bayesian) | Model-based random effect | Disease mapping, small areas, prediction | Requires Bayesian machinery; confounding |
| SPDE/GPR | Continuous spatial process | Point-referenced prediction | $O(n)$ mesh approximation; Matérn assumption |

A useful heuristic: if the scientific question is "what causes $Y$?" and spatial structure is a confounder, use a model-based approach (GMRF/BYM) and check for spatial confounding. If the question is "how do neighbors influence each other?" use a structural model (SAR/SDM). If the goal is prediction at unobserved locations, use kriging/GPR or universal kriging. Many applied papers report results from two frameworks as a sensitivity check.

### 11.1 A note on interpretation

This framework comparison is not merely academic. The choice determines what the spatial parameter means: in the SAR model, $\rho$ measures direct outcome interdependence; in the SEM, $\lambda$ measures error correlation; in the BYM model, the variance components measure how much variation is spatially structured vs. unstructured. Reporting results from only one framework risks missing the substantive story — a covariate effect that is stable across frameworks is more credible than one that appears only under a particular dependence assumption.

## 12. Conclusion / Synthesis

Spatial regression models extend classical regression to account for spatial structure in three complementary ways: structural dependence (spatial lag), nuisance dependence (spatial error), and flexible dependence (spatial Durbin). On lattices, GMRFs — especially the BYM and Leroux models — provide a computationally tractable Bayesian framework for disease mapping and small-area estimation, with INLA and SPDE making large-scale inference practical. The central challenge is spatial confounding: when covariates are spatially structured, the spatial random effect and the covariate effect are entangled, and naive estimation can be biased. The choice between model-based and structural dependence, and the choice of confounding remedy, should be guided by the scientific question and validated by sensitivity analysis. Spatial statistics is ultimately about recognizing that "where" is as much a part of the data as "what" — and that ignoring it can bias both estimation and prediction.

## Cross-References

- Chapter 49 (Spatial Data Structures, Spatial Randomness, and Measures of Spatial Autocorrelation; STAT-13-049)
- Chapter 50 (Spatial Autocorrelation Functions, Variograms, and Kriging; STAT-13-050)
- Chapter 52 (Network Statistics: Random Graphs, ERGM, and Stochastic Block Models; STAT-13-052)
- Part XIII geostatistical and Bayesian spatial chapters
- Part VIII regression chapters (GLM, mixed-effects models, spatial econometrics extensions)
- Part VII Bayesian statistics chapters (hierarchical models, INLA, MCMC)

## References / Further Reading

- Anselin, L. (1988). *Spatial Econometrics: Methods and Models*. Kluwer.
- Besag, J., York, J., & Mollié, A. (1991). Bayesian image restoration, with two applications in spatial statistics. *Annals of the Institute of Statistical Mathematics*, 43, 1–20.
- Cressie, N., & Wikle, C. K. (2011). *Statistics for Spatio-Temporal Data*. Wiley.
- LeSage, J., & Pace, R. K. (2009). *Introduction to Spatial Econometrics*. Chapman & Hall/CRC.
- Lindgren, F., Rue, H., & Lindström, J. (2011). An explicit link between Gaussian fields and Gaussian Markov random fields. *JRSS B*, 73(4), 423–498.
- Rue, H., Martino, S., & Chopin, N. (2009). Approximate Bayesian inference for latent Gaussian models by using integrated nested Laplace approximations. *JRSS B*, 71(2), 319–392.
- Banerjee, S., Carlin, B. P., & Gelfand, A. E. (2014). *Hierarchical Modeling and Analysis for Spatial Data*. Chapman & Hall/CRC.
- Hodges, J. S., & Reich, B. J. (2010). Adding spatially-correlated errors can mess up the fixed effect you love. *The American Statistician*, 64(4), 325–334.
