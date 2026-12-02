---
domain_id: STAT-14-056
title: Zero-Inflated, Hurdle, and Advanced Count Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [zero-inflated Poisson, zero-inflated negative binomial, hurdle model, two-part model, excess zeros, truncated count, spatial count, recurrent event]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/14_CATEGORICAL_COUNT_DATA/CH056_ZERO_INFLATED_ADVANCED.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Zero-Inflated, Hurdle, and Advanced Count Models

## Abstract

Many count datasets exhibit **excess zeros** — far more zeros than a Poisson or negative binomial model predicts. This arises when zeros come from two distinct processes: a "structural" process that always produces zeros (e.g., non-smokers cannot have smoking-related cancers) and a "counting" process that produces zeros occasionally (e.g., smokers who didn't get cancer this year). This chapter covers the two-part models designed for this situation: **zero-inflated models** (ZIP, ZINB), which mix a point mass at zero with a count distribution; and **hurdle models**, which model the zero vs. positive decision separately from the positive counts. We compare their assumptions and interpretations, discuss estimation (EM algorithm, direct MLE), and cover advanced count models: truncated counts, spatial count models, recurrent event processes, and the Conway–Maxwell–Poisson distribution for underdispersion. The chapter emphasizes that the choice between zero-inflated and hurdle is not merely statistical but substantive — it reflects different theories about how zeros arise.

## Keywords

zero-inflated Poisson · zero-inflated negative binomial · hurdle model · two-part model · excess zeros · structural zeros · truncated count · spatial count · recurrent events · ZIP · ZINB

## 1. The Excess Zeros Problem

### 1.1 Why zeros are special

In a Poisson model, $P(Y = 0) = e^{-\mu}$. For small $\mu$, this can be substantial (e.g., $\mu = 0.5$ gives $P(Y=0) \approx 0.61$). But real count data often have *even more* zeros than the Poisson predicts. The **zero-inflation** phenomenon is diagnosed by comparing the observed proportion of zeros to the model-predicted proportion.

### 1.2 Sources of excess zeros

Excess zeros arise from two mechanisms:

1. **Structural zeros**: some observations are *impossible* to have a positive count by design. Examples: number of miscarriages among women who have never been pregnant; number of DUI arrests among people who don't drive; number of hospitalizations among people with no health insurance access.
2. **Sampling zeros**: the count process can produce zeros, but they occur more often than expected. Examples: number of doctor visits in a year (most people have zero, but some have many); number of insurance claims.

The distinction matters: structural zeros require a two-part model; sampling zeros can sometimes be handled by a single distribution with the right variance (e.g., NB).

### 1.3 Diagnosing excess zeros

Compare the observed zero proportion $\hat p_0 = \frac{1}{n}\sum_i \mathbf{1}\{Y_i = 0\}$ to the model-predicted $\hat p_0^{model} = \frac{1}{n}\sum_i \hat P(Y_i = 0 \mid X_i)$. A large discrepancy indicates zero inflation. Formal tests exist (Vuong test for non-nested models; score tests for zero inflation).

## 2. Zero-Inflated Models

### 2.1 The ZIP model

The **zero-inflated Poisson (ZIP)** model (Lambert 1992) assumes

$$Y_i = \begin{cases} 0 & \text{with probability } \pi_i \\ \text{Poisson}(\mu_i) & \text{with probability } 1 - \pi_i \end{cases},$$

where $\pi_i = \text{logit}^{-1}(Z_i'\gamma)$ is the probability of a structural zero and $\mu_i = \exp(X_i'\beta + \log E_i)$ is the Poisson mean for the "at-risk" subpopulation. The marginal distribution is

$$P(Y_i = 0) = \pi_i + (1 - \pi_i)e^{-\mu_i}, \qquad P(Y_i = k) = (1 - \pi_i)\frac{e^{-\mu_i}\mu_i^k}{k!}, \ k \ge 1.$$

The ZIP has two components: a **zero-inflation model** (logistic regression for $\pi_i$) and a **count model** (Poisson regression for $\mu_i$). Both can have different predictors.

### 2.2 The ZINB model

The **zero-inflated negative binomial (ZINB)** replaces the Poisson with NB to handle overdispersion in the positive counts:

$$P(Y_i = k) = \begin{cases} \pi_i + (1-\pi_i)P_{NB}(0 \mid \mu_i, r) & k = 0 \\ (1-\pi_i)P_{NB}(k \mid \mu_i, r) & k \ge 1 \end{cases}.$$

The ZINB is the most flexible standard count model: it handles excess zeros, overdispersion, and covariate effects on both the zero and count processes.

### 2.3 Interpretation

In the ZIP, the coefficients $\beta$ in the count model are **rate ratios conditional on being in the "at-risk" subpopulation** — they do not describe the marginal effect on the count. The coefficients $\gamma$ in the zero model are **odds ratios for being a structural zero**. To get marginal effects, one must average over both components.

**Example**: in a model of hospital readmissions, $\beta$ might show that older patients have higher readmission rates *among those who are readmitted at all*, while $\gamma$ shows that older patients are *less likely* to be in the "never readmitted" group. The net effect on the marginal count depends on both.

### 2.4 Estimation

ZIP/ZINB are typically estimated by **maximum likelihood** using the EM algorithm or direct numerical optimization. The likelihood is a mixture, so standard IRLS does not apply. Software: `pscl::zeroinfl` in R, `statsmodels` in Python.

## 3. Hurdle Models

### 3.1 The hurdle model

The **hurdle model** (Mullahy 1986) is an alternative two-part model. It assumes

$$P(Y_i = 0) = \pi_i, \qquad P(Y_i = k \mid Y_i > 0) = \frac{f(k \mid \mu_i)}{1 - f(0 \mid \mu_i)}, \ k \ge 1,$$

where $f$ is a count distribution (Poisson, NB, etc.) and $\pi_i$ is the probability of zero. The key difference from ZIP: in the hurdle model, the zero process and the positive-count process are **completely separate** — the positive counts are modeled by a *truncated* count distribution (conditioned on $Y > 0$), not by the original count distribution.

### 3.2 Hurdle vs. ZIP

| Feature | Zero-inflated | Hurdle |
|---------|---------------|--------|
| Zero process | Structural zeros mixed with count zeros | All zeros from a separate process |
| Positive counts | From the count distribution (untruncated) | From a truncated count distribution |
| Interpretation | Two subpopulations | Two sequential decisions |
| Flexibility | Count distribution must accommodate zeros | Any count distribution can be truncated |
| When zeros are "extra" | ZIP is natural | Hurdle is natural when zeros are a separate decision |

**Example**: number of doctor visits. The hurdle model says: first decide whether to visit a doctor at all (zero vs. positive), then decide how many times. The ZIP says: some people are "never-users" (structural zeros), others use the healthcare system with a Poisson/NB process. Both are plausible; the choice depends on the substantive theory.

### 3.3 Estimation

Hurdle models are estimated by **two separate regressions**: a binary model (logistic or probit) for $P(Y = 0)$ and a truncated count model for $P(Y = k \mid Y > 0)$. This is simpler than ZIP estimation because the likelihood factorizes. Software: `pscl::hurdle` in R, `countreg::hurdle` in Stata.

## 4. Truncated Count Models

### 4.1 Zero-truncated models

When zeros are **impossible** (structural zeros only, no sampling zeros), the appropriate model is **zero-truncated**: the count distribution is conditioned on $Y > 0$:

$$P(Y = k \mid Y > 0) = \frac{P(Y = k)}{1 - P(Y = 0)}, \ k \ge 1.$$

Zero-truncated Poisson and NB are standard. Examples: number of hospitalizations among patients who were hospitalized at least once; number of claims among policyholders who filed at least one claim.

### 4.2 Left-truncated and right-truncated

More general truncation: **left-truncation** means counts below a threshold are unobserved (e.g., only counts $\ge 2$ are recorded); **right-truncation** means counts above a threshold are unobserved (e.g., top-coded data). Truncated models adjust the likelihood by conditioning on the observed range.

## 5. Spatial Count Models

When count data have spatial structure (e.g., disease counts by region), spatial count models extend Poisson/NB regression with spatial random effects. The standard approach is the **Poisson-lognormal model** or the **BYM model** (see the spatial regression chapter):

$$Y_i \sim \text{Poisson}(E_i \exp(X_i'\beta + u_i)),$$

where $u_i$ is a spatially structured random effect (CAR or BYM). This is the standard for disease mapping and small-area estimation.

## 6. Recurrent Event Processes

For data on recurrent events (hospitalizations, disease episodes, accidents), the count in a fixed window is often modeled, but the **timing** of events carries additional information. **Recurrent event models** — including Andersen–Gill, Prentice–Williams–Peterson, and joint frailty models — model the event times directly using counting processes. These are covered in the survival analysis part of the corpus but are mentioned here because they are the natural extension of count models to event-time data.

## 7. Advanced Count Distributions

### 7.1 Conway–Maxwell–Poisson (CMP)

The CMP distribution handles both overdispersion and underdispersion via a dispersion parameter $\nu$:

$$P(Y = k) = \frac{1}{Z(\lambda, \nu)} \frac{\lambda^k}{(k!)^\nu},$$

where $Z$ is a normalizing constant. When $\nu = 1$ it is Poisson; $\nu > 1$ is underdispersed; $\nu < 1$ is overdispersed. The CMP regression model is a flexible alternative to NB, especially when underdispersion is present.

### 7.2 Generalized Poisson

The generalized Poisson adds a parameter to model overdispersion differently from NB. It is less commonly used but can be more flexible in some settings.

### 7.3 COM-Poisson regression

The Conway–Maxwell–Poisson regression model (Sellers & Shmueli 2010) extends the CMP distribution to regression, allowing covariates to affect both the mean and the dispersion.

## 8. Worked Example: Choosing Between ZIP and Hurdle

Suppose we model the number of emergency department visits per year for a sample of adults. The data show 60% zeros — far more than a Poisson model predicts. Two candidate models:

**ZIP interpretation**: some adults are "never-users" of emergency care (structural zeros — e.g., healthy individuals with no access issues), while users have a Poisson/NB process. The zero-inflation probability $\pi_i$ depends on insurance status and distance to hospital; the count mean $\mu_i$ depends on age and chronic conditions.

**Hurdle interpretation**: all adults first decide whether to visit the ED at all (a binary decision modeled by logistic regression), then those who visit decide how many times (a truncated count model). The hurdle probability depends on insurance and distance; the positive counts depend on age and chronic conditions.

Both models fit the data similarly (Vuong test may be non-significant). The choice is substantive: if "never-users" are a distinct subpopulation, ZIP is natural; if the zero vs. positive decision is a behavioral choice for everyone, hurdle is natural. In practice, the hurdle model is often preferred because it separates the two processes cleanly and allows any count distribution for the positives; the ZIP is preferred when the zero process is truly a mixture.

### 8.1 Marginal effects in two-part models

In both ZIP and hurdle models, the coefficients in the count component are **conditional** on being in the positive-count process. The marginal effect of a covariate on the expected count is

$$\frac{\partial E[Y \mid X]}{\partial X_j} = (1 - \pi_i) \cdot \frac{\partial \mu_i}{\partial X_j} \cdot \frac{1}{1 - f(0 \mid \mu_i)} \quad \text{(hurdle)}$$

or a similar expression for ZIP. The marginal effect depends on both components — a covariate can increase the count rate among users while decreasing the probability of being a user, leading to an ambiguous net effect. Marginal effects should be computed by simulation or numerical differentiation, not by reading off coefficients.

## 9. Model Selection and Diagnostics

### 8.1 Choosing among count models

The choice among Poisson, NB, ZIP, ZINB, hurdle, and truncated models depends on:

1. **The pattern of zeros**: excess zeros → ZIP/ZINB/hurdle; impossible zeros → truncated.
2. **The variance structure**: Poisson (equidispersion), NB (overdispersion $\propto \mu^2$), quasi-Poisson (overdispersion $\propto \mu$), CMP (any dispersion).
3. **The substantive theory**: are zeros structural or sampling? Are the zero and count processes separate?
4. **Model fit**: compare AIC/BIC, Vuong test for non-nested models, residual diagnostics.

### 8.2 Diagnostics

- **Zero proportion**: compare observed vs. predicted zeros.
- **Residual plots**: deviance residuals vs. fitted values; look for patterns.
- **Overdispersion test**: Pearson chi-square or score test.
- **Influence diagnostics**: Cook's distance, DFBetas.

### 9.2 Diagnostics specific to two-part models

For ZIP/ZINB and hurdle models, standard count-model diagnostics must be adapted:

- **Zero-component fit**: compare observed vs. predicted zero proportions across covariate strata; a misfit indicates the zero model is wrong.
- **Positive-count fit**: examine residuals only for $Y > 0$; the truncated distribution should fit the positive counts.
- **Overall fit**: compare observed vs. predicted distribution of counts (0, 1, 2, ..., max); a histogram comparison is often more informative than residual plots for count data.
- **Vuong test**: compares ZIP vs. hurdle (non-nested) using the log-likelihood ratio adjusted for parameter count.

A model that fits the zero proportion but misses the tail of the count distribution is inadequate — the two parts must both be checked.

### 9.3 Reporting two-part model results

When reporting ZIP/ZINB or hurdle results, include: (i) the zero-component coefficients (odds ratios for being a structural zero or for the hurdle); (ii) the count-component rate ratios (conditional on being in the positive process); (iii) the marginal predicted counts at meaningful covariate values; (iv) model comparison statistics (AIC/BIC, Vuong test for ZIP vs. hurdle). The conditional rate ratios are often misinterpreted as marginal effects — always clarify which is being reported.

## 10. A Practical Decision Guide for Count Models

The choice among count models can be organized as a sequence of questions:

1. **Are zeros impossible?** If yes (structural zeros only), use a truncated model.
2. **Are there excess zeros?** Compare observed vs. Poisson-predicted zero proportion. If excess, proceed to step 3.
3. **Is the overdispersion in positive counts proportional to $\mu$ or $\mu^2$?** Use quasi-Poisson or NB accordingly; for ZIP/ZINB, use Poisson or NB in the count component.
4. **Are zeros structural or behavioral?** Structural → ZIP; behavioral/sequential → hurdle.
5. **Is there spatial or temporal structure?** Add spatial random effects (BYM) or use recurrent event models.
6. **Is there underdispersion?** Use CMP or generalized Poisson.

This guide is not a substitute for model comparison (AIC/BIC, Vuong test, residual diagnostics), but it provides a principled starting point. In practice, fit at least two candidate models and compare them formally.

## 11. Bayesian and Semiparametric Count Models

**Bayesian count models** place priors on $\beta$, the dispersion parameter, and (for ZIP/ZINB) the zero-inflation parameters. The posterior provides full uncertainty quantification and naturally handles small samples and complex hierarchical structures. Bayesian ZIP/ZINB models are straightforward in Stan or JAGS. The prior on the dispersion parameter is important — a weakly informative prior (e.g., $\alpha \sim \text{Gamma}(0.01, 0.01)$ or a half-Cauchy on $\sqrt{\alpha}$) prevents the dispersion from collapsing to zero.

**Semiparametric count models** relax the log-link: **single-index models** assume $\log \mu_i = g(X_i'\beta)$ for an unknown link $g$; **generalized additive models (GAMs)** allow $\log \mu_i = \sum_j f_j(X_{ij})$ for smooth functions $f_j$. GAMs with Poisson or NB families are widely used for environmental count data (e.g., species counts vs. temperature with smooth terms). These models trade interpretability for flexibility.

### 11.1 A note on software

Zero-inflated and hurdle models are available in R (`pscl::zeroinfl`, `pscl::hurdle`, `countreg::hurdle`, `VGAM::zipoissonff`), Stata (`zinb`, `zip`, `hnblogit`, `tnb`), SAS (`PROC COUNTREG`, `PROC GENMOD` with ZEROINFLATION), and Python (`statsmodels` `ZeroInflatedPoisson`, `ZeroInflatedNegativeBinomialP`, `GeneralizedPoisson`). The choice of software matters less than the choice of model and the care taken in comparing zero-inflated vs. hurdle vs. single-distribution alternatives.

## 12. Worked Example: Fitting a Hurdle Model

Suppose we model the number of speeding tickets per year for a sample of drivers. The data show 70% zeros. We fit a hurdle model with two components:

**Zero component** (logistic regression): $P(Y = 0) = \text{logit}^{-1}(Z'\gamma)$. Predictors: age, gender, prior tickets. The coefficient for prior tickets is $\hat\gamma = -0.8$: drivers with prior tickets have lower odds of zero tickets this year — makes sense, they're riskier drivers.

**Positive component** (truncated NB): $P(Y = k \mid Y > 0) = \text{NB}(k \mid \mu, r)/(1 - P_{NB}(0))$ for $k \ge 1$, with $\log \mu = X'\beta + \log(\text{exposure})$. Predictors: age, mileage, vehicle type. The coefficient for mileage is $\hat\beta = 0.001$: each additional 1,000 miles per year multiplies the ticket rate by $e^{1} \approx 2.7$ — a strong effect.

The marginal predicted count for a 30-year-old male with 15,000 miles/year and one prior ticket combines both components: first compute $P(Y=0)$ from the zero model, then compute $E[Y \mid Y>0]$ from the truncated NB, and combine as $E[Y] = (1 - P(Y=0)) \cdot E[Y \mid Y>0]$. This two-part structure allows different predictors to affect the zero and positive processes differently — a flexibility that single-distribution models lack.

## 13. Conclusion / Synthesis

Count data with excess zeros require two-part models: zero-inflated models (ZIP, ZINB) mix a structural zero process with a count process, while hurdle models separate the zero decision from the positive counts entirely. The choice between them is substantive, not just statistical — it reflects different theories about how zeros arise. Truncated models handle impossible zeros; spatial count models handle spatial dependence; recurrent event models handle event timing. The Conway–Maxwell–Poisson distribution extends the toolkit to underdispersion. The chapter's central lesson is that count data are rarely simple Poisson — the zeros, the variance, and the dependence structure all matter, and the right model depends on the data-generating process, not just on fit statistics.

## Cross-References

- Chapter 53 (Contingency Tables, Categorical Association, and Log-Linear Models; STAT-14-053)
- Chapter 54 (Logistic, Multinomial, and Ordinal Regression; STAT-14-054)
- Chapter 55 (Poisson and Negative Binomial Regression; STAT-14-055)
- Part XIV remaining chapters (spatial count models, recurrent event processes)
- Part XII survival chapters (recurrent events, counting processes)
- Part XIII spatial chapters (spatial count models, disease mapping)

## References / Further Reading

- Lambert, D. (1992). Zero-inflated Poisson regression, with an application to defects in manufacturing. *Technometrics*, 34, 1–14.
- Mullahy, J. (1986). Specification and testing of some modified count data models. *Journal of Econometrics*, 33, 341–365.
- Cameron, A. C., & Trivedi, P. K. (2013). *Regression Analysis of Count Data* (2nd ed.). Cambridge.
- Hilbe, J. M. (2011). *Negative Binomial Regression* (2nd ed.). Cambridge.
- Sellers, K. F., & Shmueli, G. (2010). A simulation study of alternative Poisson regression models. *Biometrical Journal*, 52, 453–465.
- Greene, W. H. (2012). *Econometric Analysis* (7th ed.). Prentice Hall.
- Ridout, M., Demétrio, C., & Hinde, J. (1998). Models for count data with many zeros. In *Modelling Binary Data*.
