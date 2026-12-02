---
domain_id: STAT-14-055
title: Poisson and Negative Binomial Regression — Modeling Count Data
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [Poisson regression, negative binomial, overdispersion, offset, exposure, count data, rate ratio, quasi-Poisson]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/14_CATEGORICAL_COUNT_DATA/CH055_POISSON_NEGBIN_REGRESSION.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Poisson and Negative Binomial Regression — Modeling Count Data

## Abstract

Count data — nonnegative integers representing events, items, or occurrences — require regression models distinct from both linear regression (which can produce negative predictions) and logistic regression (which is for binary outcomes). This chapter covers the two workhorse models: **Poisson regression**, which models counts as Poisson with mean $\mu_i = \exp(X_i'\beta)$; and **negative binomial regression**, which relaxes the Poisson's mean–variance equality by introducing a dispersion parameter. We derive the likelihoods, interpret coefficients (rate ratios), handle exposure offsets, diagnose overdispersion and underdispersion, and discuss quasi-Poisson and robust alternatives. We emphasize that the Poisson model is often a starting point, not a final answer — real count data are frequently overdispersed, and the negative binomial is the standard remedy. The chapter sets up the zero-inflated and hurdle models of the next chapter.

## Keywords

Poisson regression · negative binomial · overdispersion · offset · exposure · rate ratio · quasi-Poisson · count data · dispersion parameter

## 1. Count Data and the Poisson Model

### 1.1 The Poisson distribution

A count $Y$ follows a Poisson distribution with mean $\lambda$ if

$$P(Y = k) = \frac{e^{-\lambda} \lambda^k}{k!}, \qquad k = 0, 1, 2, \ldots,$$

with $E[Y] = \text{Var}(Y) = \lambda$. The Poisson is the canonical model for counts arising from rare, independent events in continuous time (the Poisson process limit). Its key property — mean equals variance — is both its strength (parsimony) and its weakness (real data often violate it).

### 1.2 The Poisson regression model

For count outcome $Y_i$ and predictors $X_i$, the Poisson regression model is

$$Y_i \sim \text{Poisson}(\mu_i), \qquad \log \mu_i = X_i'\beta.$$

The **log link** ensures $\mu_i > 0$ and gives a multiplicative interpretation: $e^{\beta_j}$ is the **rate ratio** (or incidence rate ratio, IRR) for a one-unit increase in $X_j$.

### 1.3 Offsets and exposure

When counts are observed over different exposure times or population sizes, the model must account for exposure. The standard approach is an **offset**:

$$\log \mu_i = \log(E_i) + X_i'\beta,$$

where $E_i$ is the exposure (e.g., person-years, population at risk, area). Equivalently, $\mu_i = E_i \exp(X_i'\beta)$, so the model predicts a *rate* $\mu_i / E_i = \exp(X_i'\beta)$. The coefficient $\beta_j$ is then the log rate ratio per unit increase in $X_j$.

**Example**: if $Y_i$ is the number of disease cases in county $i$ and $E_i$ is the population, the model estimates disease *rates* per capita, not raw counts. Without the offset, the model would predict that larger counties have more cases — trivially true but uninformative.

### 1.4 The likelihood

The Poisson log-likelihood is

$$\ell(\beta) = \sum_i \left[ Y_i \log \mu_i - \mu_i - \log(Y_i!) \right] = \sum_i \left[ Y_i (X_i'\beta + \log E_i) - E_i e^{X_i'\beta} - \log(Y_i!) \right].$$

The log-likelihood is concave in $\beta$, so MLE is well-behaved. Estimation uses IRLS or Newton–Raphson. Standard software: `glm(family = poisson)` in R, `statsmodels` in Python.

### 1.5 Worked example: hospital admissions

Suppose we model the number of hospital admissions ($Y$) as a function of age ($X_1$) and comorbidity score ($X_2$), with offset $\log(\text{person-years})$. The fitted model might give $\hat\beta_0 = -2.0$, $\hat\beta_{\text{age}} = 0.03$, $\hat\beta_{\text{comorb}} = 0.15$. Then:

- The IRR for a 10-year increase in age is $e^{0.3} \approx 1.35$ — each decade of age multiplies the admission rate by ~35%.
- The IRR for a one-unit increase in comorbidity score is $e^{0.15} \approx 1.16$.
- For a 70-year-old with comorbidity score 3 and 1 person-year exposure, the predicted rate is $\exp(-2.0 + 2.1 + 0.45) = \exp(0.55) \approx 1.73$ admissions per person-year.

## 2. Overdispersion and Underdispersion

### 2.1 The problem

The Poisson model assumes $\text{Var}(Y_i) = E[Y_i] = \mu_i$. Real count data often have $\text{Var}(Y_i) > E[Y_i]$ (**overdispersion**) or $\text{Var}(Y_i) < E[Y_i]$ (**underdispersion**). Overdispersion arises from:

- **Unobserved heterogeneity**: omitted covariates that affect the rate.
- **Clustering**: events occur in clusters (e.g., disease outbreaks, repeated admissions by the same patient).
- **Contagion**: events are not independent (e.g., infectious disease transmission).
- **Extra-Poisson variation**: the underlying process is not Poisson (e.g., negative binomial, gamma-Poisson mixture).

Underdispersion is rarer but can occur with bounded counts or regulatory constraints.

### 2.2 Detecting overdispersion

The standard diagnostic is the **Pearson chi-square dispersion statistic**:

$$\hat\phi = \frac{1}{n-p} \sum_i \frac{(Y_i - \hat\mu_i)^2}{\hat\mu_i},$$

where $\hat\mu_i = \exp(X_i'\hat\beta)$. Under the Poisson model, $\hat\phi \approx 1$. Values substantially greater than 1 indicate overdispersion. A formal test compares $\hat\phi$ to a chi-square distribution with $n-p$ degrees of freedom.

### 2.3 Consequences of ignoring overdispersion

If the Poisson model is fit to overdispersed data:

- **Standard errors are underestimated** — the Poisson model assumes variance equals mean, so it underestimates the true variance.
- **P-values are too small** — tests of $\beta = 0$ are anti-conservative.
- **Confidence intervals are too narrow** — coverage is below nominal.

The point estimates $\hat\beta$ remain consistent (they are still MLEs for the mean), but inference is invalid.

## 3. The Negative Binomial Model

### 3.1 The negative binomial distribution

The negative binomial (NB) distribution arises as a **gamma-Poisson mixture**: if $Y \mid \lambda \sim \text{Poisson}(\lambda)$ and $\lambda \sim \text{Gamma}(r, r/\mu)$, then marginally $Y \sim \text{NB}(r, \mu)$ with

$$P(Y = k) = \frac{\Gamma(k+r)}{\Gamma(r) k!} \left(\frac{r}{r+\mu}\right)^r \left(\frac{\mu}{r+\mu}\right)^k,$$

with $E[Y] = \mu$ and $\text{Var}(Y) = \mu + \mu^2/r$. The parameter $r$ controls overdispersion: as $r \to \infty$, the NB approaches Poisson; as $r \to 0$, it becomes very overdispersed. The **dispersion parameter** is often written as $\alpha = 1/r$, so $\text{Var}(Y) = \mu + \alpha \mu^2$.

### 3.2 The NB regression model

$$Y_i \sim \text{NB}(\mu_i, r), \qquad \log \mu_i = X_i'\beta + \log E_i,$$

with the same log link and offset structure as Poisson. The coefficients $\beta$ have the same interpretation (rate ratios); the additional parameter $r$ (or $\alpha$) is estimated jointly with $\beta$.

### 3.3 When to use NB vs. Poisson

- **Poisson**: when the data are truly Poisson (or underdispersed, though this is rare) and the mean–variance equality holds.
- **NB**: when the data are overdispersed and the overdispersion is proportional to $\mu^2$ (the NB's variance function $V(\mu) = \mu + \alpha\mu^2$).
- **Quasi-Poisson**: when the overdispersion is proportional to $\mu$ (the variance function is $V(\mu) = \phi\mu$) — see below.
- **Zero-inflated / hurdle**: when there is excess zero counts — see next chapter.

### 3.4 Worked example: continuing the hospital admissions

If the Pearson dispersion statistic for the Poisson model is $\hat\phi = 2.3$ (significant overdispersion), we refit with NB. The NB model might estimate $\hat\alpha = 0.5$, meaning $\text{Var}(Y) = \mu + 0.5\mu^2$. For a predicted $\mu = 2$, the Poisson variance would be 2, but the NB variance is $2 + 0.5 \cdot 4 = 4$ — twice as large. The standard errors for $\hat\beta$ increase accordingly, and the $p$-values become less significant.

## 4. Quasi-Poisson and Robust Alternatives

### 4.1 Quasi-Poisson

The **quasi-Poisson** model keeps the Poisson mean structure $\log \mu_i = X_i'\beta$ but replaces the variance assumption with $\text{Var}(Y_i) = \phi \mu_i$, estimating $\phi$ by the Pearson statistic. It is appropriate when overdispersion is proportional to $\mu$ (not $\mu^2$). Quasi-Poisson gives the same point estimates as Poisson but corrects the standard errors.

### 4.2 Robust standard errors

An alternative is to keep the Poisson mean structure and use **robust (sandwich) standard errors** that are consistent under misspecification of the variance. This is the "Poisson with robust SE" approach — it estimates the mean correctly even if the variance is wrong.

### 4.3 Comparing Poisson, NB, and quasi-Poisson

| Model | Mean | Variance | When to use |
|-------|------|----------|-------------|
| Poisson | $\mu$ | $\mu$ | True Poisson, no overdispersion |
| NB | $\mu$ | $\mu + \alpha\mu^2$ | Overdispersion proportional to $\mu^2$ |
| Quasi-Poisson | $\mu$ | $\phi\mu$ | Overdispersion proportional to $\mu$ |
| Poisson + robust SE | $\mu$ | Any | Robustness to variance misspecification |

## 5. Worked Example: Estimating Overdispersion and Choosing a Model

Suppose we fit a Poisson model of daily emergency department visits as a function of temperature, day of week, and a holiday indicator, with offset $\log(\text{population})$. The Pearson dispersion statistic is $\hat\phi = 1.8$ with 200 residual degrees of freedom — significantly greater than 1 ($p < 0.001$), indicating overdispersion.

We then fit a negative binomial model. The estimated dispersion is $\hat\alpha = 0.4$, so $\text{Var}(Y) = \mu + 0.4\mu^2$. For a predicted mean of $\mu = 5$ visits per 1,000 population, the Poisson variance would be 5, but the NB variance is $5 + 0.4 \times 25 = 15$ — three times larger. The standard errors for the temperature coefficient increase by a factor of about $\sqrt{3} \approx 1.7$, and a coefficient that was marginally significant under Poisson becomes clearly non-significant under NB.

A Vuong test comparing Poisson and NB (non-nested models) gives $p < 0.001$, confirming NB is preferred. The AIC also favors NB despite the extra parameter.

### 5.1 The offset is not optional

A common error is to omit the offset when counts have different exposures. Without $\log E_i$, the model predicts raw counts, which conflates exposure with rate. For example, modeling county-level disease counts without a population offset would find that populous counties have "higher risk" — a trivial artifact of population size, not a real epidemiological finding. Always include the offset when exposure varies; the offset is a fixed term, not a parameter to be estimated.

### 5.2 Rates vs. counts: interpretation matters

With an offset, $\beta_j$ is a **rate ratio** — the multiplicative change in the rate per unit $X_j$. Without an offset, it is a **count ratio** — the multiplicative change in the expected count. The two are different estimands. Rate ratios are generally the scientifically meaningful quantity; count ratios are only meaningful when exposure is constant or irrelevant.

## 6. Diagnostics for Count Models

### 6.1 Residuals

- **Deviance residuals**: $d_i = \text{sign}(Y_i - \hat\mu_i)\sqrt{2[Y_i \log(Y_i/\hat\mu_i) - (Y_i - \hat\mu_i)]}$.
- **Pearson residuals**: $(Y_i - \hat\mu_i)/\sqrt{\hat\mu_i}$ for Poisson; $(Y_i - \hat\mu_i)/\sqrt{\hat\mu_i + \hat\alpha\hat\mu_i^2}$ for NB.
- **Quantile residuals**: randomized quantile residuals are preferred for count data because the discrete distribution makes standard residuals non-normal.

### 6.2 Goodness of fit

- **Deviance test**: compares the fitted model to the saturated model.
- **Score test for overdispersion**: tests $H_0: \alpha = 0$ in the NB model.
- **Vuong test**: compares non-nested models (e.g., Poisson vs. NB) using the likelihood ratio statistic adjusted for the number of parameters.

### 6.3 Influence and outliers

Count data are prone to outliers (very large counts). Cook's distance and DFBetas identify influential observations. Robust count models (e.g., Poisson with robust SE, or quantile regression for counts) are alternatives when outliers are problematic.

## 7. Extensions and Related Models

### 7.1 Conway–Maxwell–Poisson (CMP)

The CMP distribution generalizes Poisson to handle both overdispersion and underdispersion via a dispersion parameter $\nu$: $P(Y=k) \propto \lambda^k / (k!)^\nu$. When $\nu = 1$ it is Poisson; $\nu > 1$ is underdispersed; $\nu < 1$ is overdispersed. The CMP regression model is a flexible alternative to NB.

### 7.2 Generalized Poisson

The generalized Poisson (GP) distribution adds a second parameter to model overdispersion differently from NB. It is less commonly used but can be more flexible in some settings.

### 7.3 Zero-truncated and zero-inflated

When zeros are impossible (e.g., number of children among mothers, number of hospitalizations among patients) or excess zeros are present, zero-truncated and zero-inflated models are needed — see the next chapter.

## 8. Extensions: Panel Data, Mixed Models, and Semiparametric Approaches

Real count data often have additional structure that the basic Poisson/NB model ignores:

**Panel and longitudinal counts**: when the same units are observed repeatedly, counts within units are correlated. **Poisson fixed-effects models** and **Poisson mixed-effects models** (GLMMs) handle this by including unit-specific effects. Fixed effects control for time-invariant unobserved heterogeneity; random effects model it as a distribution.

**Zero-inflated and hurdle extensions**: when excess zeros are present, ZIP/ZINB or hurdle models are needed — see the next chapter.

**Semiparametric count models**: when the log-link is too restrictive, **single-index models** or **generalized additive models (GAMs)** allow flexible mean structures. GAMs with Poisson or NB families are widely used for environmental count data (e.g., species counts vs. temperature with smooth terms).

**Bayesian count models**: placing priors on $\beta$ and the dispersion parameter provides regularization and full uncertainty quantification. Bayesian NB models are straightforward in Stan or JAGS and are particularly useful for small samples or complex hierarchical structures.

### 8.2 Choosing the variance function empirically

When the correct variance function is unclear, several diagnostics help:

- **Plot squared Pearson residuals vs. fitted values**: if the spread increases proportionally to $\hat\mu$, quasi-Poisson ($V \propto \mu$) is appropriate; if it increases proportionally to $\hat\mu^2$, NB ($V \propto \mu + \alpha\mu^2$) is appropriate.
- **Compare AIC/BIC** across Poisson, quasi-Poisson (via quasi-likelihood), and NB. NB usually wins when overdispersion is substantial.
- **Vuong test**: for non-nested models (Poisson vs. NB), the Vuong test compares log-likelihoods adjusted for parameter count.
- **Score test for overdispersion**: tests $H_0: \alpha = 0$ in the NB model; a significant result rejects Poisson.

In practice, when in doubt, NB is the safer choice — it nests Poisson as a limiting case ($\alpha \to 0$) and provides valid inference under overdispersion. The cost is one extra parameter and slightly less efficient estimation when data are truly Poisson.

## 9. Marginal Effects and Interpretation

Poisson and NB coefficients are rate ratios, but their interpretation requires care:

**Rate ratios vs. risk ratios**: a rate ratio of 1.5 means the *rate* is 50% higher, not that the *risk* is 50% higher. For rare events over short periods, rate ratio ≈ risk ratio; for common events or long follow-up, they diverge.

**Marginal vs. conditional effects**: in models with random effects (GLMMs), the fixed-effect coefficients are conditional on the random effects. The marginal (population-averaged) effect is attenuated toward zero. For Poisson GLMMs, the marginal rate ratio is approximately $\exp(\beta / \sqrt{1 + \sigma_u^2})$ where $\sigma_u^2$ is the random-effect variance — a useful approximation for interpretation.

**Offset interpretation**: with an offset, the model predicts rates per unit exposure. A rate ratio of 2 means the rate doubles, not that the expected count doubles — unless exposure is held constant.

**Zero counts**: Poisson/NB models can predict zero counts ($P(Y=0) = e^{-\mu}$ for Poisson). If zeros are structurally impossible or excess, see the next chapter.

### 9.1 Robustness to outliers and misspecification

Count data are prone to outliers — a single very large count can dominate the likelihood. Remedies include: (i) **robust standard errors** (sandwich estimators) which remain valid under variance misspecification; (ii) **trimmed or winsorized counts** for extreme values; (iii) **quantile regression for counts** (e.g., Poisson quantile regression) which models conditional quantiles rather than the mean and is robust to outliers; (iv) **Bayesian models with heavy-tailed priors** on coefficients. For most applied work, NB with robust SEs is a reasonable default when outliers are a concern.

### 9.2 Reporting count model results

When reporting Poisson/NB results, include: (i) the rate ratios with confidence intervals (not just p-values); (ii) the dispersion estimate and evidence of overdispersion; (iii) predicted rates at meaningful covariate values (e.g., the rate for a reference individual); (iv) model diagnostics (residual plots, overdispersion test). Avoid reporting only coefficients — the rate ratios and predicted rates are what matter substantively. For comparing models, report AIC/BIC and Vuong test results for non-nested comparisons.

### 9.3 Hurdle and zero-inflated extensions

When excess zeros are present, Poisson/NB alone is inadequate — see the next chapter for ZIP, ZINB, and hurdle models. Briefly: ZIP mixes a structural zero process with a Poisson count; ZINB does the same with NB; hurdle models separate the zero decision from the positive counts entirely. The choice depends on whether zeros are structural or sampling, and whether the zero and count processes are distinct.

### 9.4 Interpretation checklist

Before interpreting count model results, verify: (i) the offset is correctly specified; (ii) overdispersion has been checked and addressed; (iii) zero inflation has been ruled out or modeled; (iv) residuals show no systematic patterns; (v) the model converged (no warnings, reasonable parameter estimates); (vi) predictions are within the range of the data. Count models are powerful but assumption-sensitive — the diagnostics are not optional.

## 10. Conclusion / Synthesis

Poisson regression is the starting point for count data, providing rate ratios with a clean multiplicative interpretation. The Poisson's mean–variance equality is its Achilles heel: real count data are frequently overdispersed, and ignoring this leads to underestimated standard errors and invalid inference. The negative binomial model relaxes the variance assumption by introducing a dispersion parameter, while quasi-Poisson and robust SEs offer simpler alternatives. The choice among Poisson, NB, quasi-Poisson, and robust methods depends on the variance function and the degree of overdispersion. The chapter's central lesson is that count data require models that respect their discrete, nonnegative nature, and that the Poisson model — while elegant — is often a first approximation rather than a final answer.

## Cross-References

- Chapter 53 (Contingency Tables, Categorical Association, and Log-Linear Models; STAT-14-053)
- Chapter 54 (Logistic, Multinomial, and Ordinal Regression; STAT-14-054)
- Chapter 56 (Zero-Inflated, Hurdle, and Advanced Count Models; STAT-14-056)
- Part XIV remaining chapters (spatial count models, recurrent event processes)
- Part VIII regression chapters (GLM theory, quasi-likelihood, robust regression)
- Part II probability chapters (Poisson distribution, gamma-Poisson mixture)

## References / Further Reading

- Cameron, A. C., & Trivedi, P. K. (2013). *Regression Analysis of Count Data* (2nd ed.). Cambridge.
- Hilbe, J. M. (2011). *Negative Binomial Regression* (2nd ed.). Cambridge.
- McCullagh, P., & Nelder, J. A. (1989). *Generalized Linear Models* (2nd ed.). Chapman & Hall.
- Long, J. S., & Freese, J. (2014). *Regression Models for Categorical Dependent Variables Using Stata* (3rd ed.). Stata Press.
- Sellers, K. F., & Shmueli, G. (2010). A simulation study of alternative Poisson regression models. *Biometrical Journal*, 52, 453–465.
- Lambert, D. (1992). Zero-inflated Poisson regression, with an application to defects in manufacturing. *Technometrics*, 34, 1–14.
