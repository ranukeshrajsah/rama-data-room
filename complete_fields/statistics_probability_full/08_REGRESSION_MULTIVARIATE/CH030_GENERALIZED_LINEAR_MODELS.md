---
domain_id: STAT-08-030
title: Generalized Linear Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p7-9
keywords: [GLM, generalized linear model, logistic regression, Poisson regression, exponential family, link function, iteratively reweighted least squares, deviance, dispersion]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/08_REGRESSION_MULTIVARIATE/CH030_GENERALIZED_LINEAR_MODELS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Generalized Linear Models

## Abstract

Generalized linear models (GLMs), introduced by Nelder and Wedderburn (1972), unify regression for non-Gaussian responses under a single framework. A GLM consists of three components: a response distribution from the exponential family, a linear predictor $\eta = \mathbf{x}'\boldsymbol\beta$, and a link function connecting them. This chapter develops the theory — exponential family structure, canonical and non-canonical links, the score equations, iteratively reweighted least squares (IRLS) estimation, deviance and its interpretation as lack of fit, overdispersion and quasi-likelihood, and the major members: logistic regression for binary/multinomial outcomes, Poisson and negative binomial regression for counts, and models for ordinal and continuous positive responses. GLMs are the statistical backbone of categorical and count data analysis (Part XIV) and the foundation for the semiparametric extensions treated later.

## Keywords

GLM; generalized linear model; exponential family; link function; logistic regression; Poisson regression; deviance; IRLS; overdispersion

## 1. The GLM Framework

### 1.1 Three components [ESTABLISHED]

A GLM for response $Y$ with mean $\mu = E[Y]$ and linear predictor $\eta = \mathbf{x}'\boldsymbol\beta$ consists of:

1. **Random component**: $Y$ has a distribution in the exponential family:

$$f(y; \theta, \phi) = \exp\left\{\frac{y\theta - b(\theta)}{a(\phi)} + c(y,\phi)\right\},$$

where $\theta$ is the canonical parameter, $\phi$ the dispersion, $a(\phi)$ typically $\phi$ or $\phi/w$ for prior weights $w$. The mean is $\mu = b'(\theta)$ and variance $V(\mu) = b''(\theta)$.

2. **Systematic component**: $\eta = \mathbf{x}'\boldsymbol\beta$ is linear in the parameters.

3. **Link function**: $g(\mu) = \eta$, connecting mean to linear predictor. The **canonical link** satisfies $g = (b')^{-1}$, i.e., $\eta = \theta$.

### 1.2 Why exponential family? [ESTABLISHED]

The exponential family is privileged because (i) it has finite sufficient statistics, (ii) the score equations take a unified form, (iii) IRLS converges reliably, and (iv) the deviance has a likelihood-ratio interpretation. Members: normal (identity link), binomial (logit), Poisson (log), gamma (inverse or log), inverse Gaussian.

### 1.3 Variance functions [ESTABLISHED]

Each family has a variance function $V(\mu)$: normal $V = 1$, Poisson $V = \mu$, binomial $V = \mu(1-\mu)/m$, gamma $V = \mu^2$, inverse Gaussian $V = \mu^3$. The variance function determines the weighting in IRLS and the form of heteroscedasticity implied by the model — the mean-variance relationship is a model assumption, not a free choice.

## 2. Estimation: Score Equations and IRLS

### 2.1 Score equations [ESTABLISHED]

The log-likelihood is $\ell(\boldsymbol\beta) = \sum_i \frac{y_i \theta_i - b(\theta_i)}{a(\phi)} + c(y_i, \phi)$ with $\theta_i = \theta(\eta_i)$, $\eta_i = \mathbf{x}_i'\boldsymbol\beta$. The score is

$$\frac{\partial \ell}{\partial \boldsymbol\beta} = \sum_i \frac{(y_i - \mu_i)}{a(\phi) V(\mu_i)} \cdot \frac{\partial \mu_i}{\partial \eta_i} \cdot \mathbf{x}_i.$$

For canonical links, $\partial\mu/\partial\eta = V(\mu)$ and the score simplifies to $\sum_i (y_i - \mu_i)\mathbf{x}_i / a(\phi) = 0$ — a weighted least-squares-like system.

### 2.2 IRLS algorithm [ESTABLISHED]

Because the likelihood is generally not quadratic, estimation uses iteratively reweighted least squares: at each iteration, form working weights $w_i = (d\mu_i/d\eta_i)^2 / V(\mu_i)$ and working response $z_i = \eta_i + (y_i - \mu_i)/(d\mu_i/d\eta_i)$, then update $\hat{\boldsymbol\beta}$ by weighted least squares on $z$. This is exactly Fisher scoring (Newton's method with expected information) and converges rapidly for canonical links.

### 2.3 Asymptotic inference [ESTABLISHED]

Under standard regularity, $\hat{\boldsymbol\beta} \xrightarrow{d} N(\boldsymbol\beta, \phi(\mathbf{X}'\mathbf{W}\mathbf{X})^{-1})$ where $\mathbf{W} = \mathrm{diag}(w_i)$. Wald tests and likelihood-ratio tests apply; for GLMs, deviance-based tests are preferred because Wald tests can be anticonservative for small samples or large effects (e.g., logistic regression with separation).

## 3. Deviance and Model Assessment

### 3.1 Deviance [ESTABLISHED]

The deviance measures lack of fit relative to the saturated model:

$$D = 2\sum_i \left[ y_i \log\frac{y_i}{\hat\mu_i} - (y_i - \hat\mu_i) \right]$$

for Poisson (with appropriate modifications per family). Under the model, $D/\phi \approx \chi^2_{n-p}$ asymptotically; large deviance indicates lack of fit. Deviance is the GLM analogue of residual sum of squares.

### 3.2 Overdispersion [ESTABLISHED]

When $\mathrm{Var}(Y) > E[Y]$ (Poisson) or $\mathrm{Var}(Y) > \mu(1-\mu)/m$ (binomial), the model is overdispersed. Remedies: quasi-likelihood (estimate $\phi$ from Pearson statistic $\chi^2/(n-p)$), negative binomial regression, or random-effects models. Ignoring overdispersion understates standard errors — a serious error.

### 3.3 Diagnostics [ESTABLISHED]

GLM diagnostics parallel linear regression: deviance residuals vs fitted (check link and variance function), Q–Q plots, leverage via hat matrix $\mathbf{H} = \mathbf{W}^{1/2}\mathbf{X}(\mathbf{X}'\mathbf{W}\mathbf{X})^{-1}\mathbf{X}'\mathbf{W}^{1/2}$, Cook's distance analogues. Separation in logistic regression (perfect prediction) produces infinite MLEs — a nonregular case handled by Firth's penalized likelihood or Bayesian priors.

## 4. Major GLM Members

### 4.1 Logistic regression [ESTABLISHED]

For binary $Y \in \{0,1\}$ with $P(Y=1) = \pi$, the logit link gives

$$\log\frac{\pi}{1-\pi} = \mathbf{x}'\boldsymbol\beta \quad\Longrightarrow\quad \pi = \frac{1}{1 + e^{-\mathbf{x}'\boldsymbol\beta}}.$$

Coefficients are log-odds ratios: $e^{\beta_j}$ is the odds ratio for a one-unit increase in $X_j$. For multinomial responses (Chapter on categorical data), the multinomial logit generalizes with $K-1$ linear predictors; for ordinal responses, proportional-odds models are preferred. Logistic regression is the most widely used GLM — its coefficients are interpretable, the model is robust, and the logit link has the desirable property that $\pi$ stays in $(0,1)$.

### 4.2 Poisson regression [ESTABLISHED]

For counts $Y \sim \mathrm{Poisson}(\mu)$ with $\log\mu = \mathbf{x}'\boldsymbol\beta$, coefficients are log-rate ratios: $e^{\beta_j}$ is the multiplicative change in the rate for a one-unit increase. An offset term $\log(t_i)$ handles exposure (rates per unit time). Overdispersion is common; negative binomial regression adds a dispersion parameter $\alpha$ with $\mathrm{Var}(Y) = \mu + \alpha\mu^2$.

### 4.3 Gamma and inverse Gaussian regression [ESTABLISHED]

For positive continuous responses (wait times, costs, sizes), gamma regression with log or inverse link models $\log\mu = \mathbf{x}'\boldsymbol\beta$; the coefficient interpretation is similar to log-linear models. Inverse Gaussian handles right-skewed positive data with variance $\propto \mu^3$.

### 4.4 Gaussian regression as GLM [ESTABLISHED]

Ordinary least squares is the Gaussian GLM with identity link — the GLM framework nests linear regression as a special case, confirming its unifying power.

## 5. Worked Example: Logistic Regression [ESTABLISHED]

Suppose we model the probability of default on a loan: $\mathrm{logit}(\pi) = \beta_0 + \beta_1 \cdot \text{income} + \beta_2 \cdot \text{debt ratio}$. With $\hat\beta_2 = 2.1$ (SE 0.4), the odds ratio for debt ratio is $e^{2.1} \approx 8.2$ — each unit increase in debt ratio multiplies the odds of default by 8.2, holding income constant. The deviance test compares this model to the intercept-only model; a significant drop indicates predictive value. Diagnostics check for separation (some covariate patterns perfectly predict default) and influential observations.

## 6. Extensions and Limitations

GLMs assume the mean-variance relationship is correctly specified and the link is appropriate. When these fail, extensions include: generalized additive models (GAMs, nonparametric smooth terms — see Chapter 31), robust GLMs, zero-inflated and hurdle models for excess zeros (Part XIV), and Bayesian GLMs with priors on coefficients. The GLM remains the first-line tool for non-Gaussian regression because of its interpretability, computational reliability, and well-understood diagnostics — its limitations are addressed by the semiparametric and machine-learning methods treated elsewhere.

## 7. Worked Examples Across GLM Families

### 7.1 Logistic regression: credit default [ESTABLISHED]

Model the probability of loan default: $\mathrm{logit}(\pi) = \beta_0 + \beta_1 \cdot \text{income} + \beta_2 \cdot \text{debt}$, with $n = 1000$ applicants, 120 defaults. Suppose $\hat\beta_1 = -0.03$ (SE 0.01), $\hat\beta_2 = 0.04$ (SE 0.005). Interpretation: each $1,000 increase in income multiplies the odds of default by $e^{-0.03} \approx 0.97$ (3% lower odds); each unit increase in debt ratio multiplies odds by $e^{0.04} \approx 1.04$ (4% higher). The deviance test against the null model is highly significant. Diagnostics: check for separation (no covariate pattern perfectly predicts default), influential observations (Cook's distance analogues), and calibration (predicted vs observed default rates across deciles).

### 7.2 Poisson regression: hospital admissions [ESTABLISHED]

Model weekly admissions: $\log \mu = \beta_0 + \beta_1 \cdot \text{flu cases} + \log(\text{population})$, where $\log(\text{population})$ is an offset. Suppose $\hat\beta_1 = 0.002$ — each additional flu case is associated with a 0.2% increase in admission rate. Overdispersion check: Pearson chi-square $= 450$ on $n - p = 95$ df gives dispersion $\hat\phi = 4.7$ — substantial overdispersion. Standard errors must be scaled by $\sqrt{\hat\phi} \approx 2.2$, or use negative binomial regression. Ignoring overdispersion would understate uncertainty by more than a factor of two — a serious error.

### 7.3 Gamma regression: hospital costs [ESTABLISHED]

Model positive continuous costs with gamma regression and log link: $\log\mu = \beta_0 + \beta_1 \cdot \text{age} + \beta_2 \cdot \text{surgery}$. Coefficients are interpreted as percentage changes: $e^{\beta_2} - 1$ is the proportional cost increase for surgery vs no surgery. The variance function $V(\mu) = \mu^2$ implies constant coefficient of variation — appropriate for costs which are often right-skewed with variance proportional to mean squared.

## 8. Advanced GLM Topics

### 8.1 Beta regression [ESTABLISHED]

For responses bounded in $(0,1)$ — proportions, rates, scores — beta regression models $Y \sim \text{Beta}(\mu\phi, (1-\mu)\phi)$ with $\text{logit}(\mu) = \mathbf{x}'\boldsymbol\beta$. It handles the mean-variance relationship naturally (variance depends on both mean and precision $\phi$) and is standard for analysis of proportions, compliance rates, and bounded outcomes.

### 8.2 Ordinal and multinomial models [ESTABLISHED]

For ordinal responses (mild/moderate/severe), proportional-odds models assume the log-odds of being in category $j$ or below is linear in predictors — parsimonious but assumes proportional odds across thresholds. Multinomial logit for nominal responses estimates $K-1$ sets of coefficients — flexible but high-dimensional. These are covered in the categorical data chapter; here we note they are GLMs with specific link structures.

### 8.3 GEE and marginal models [ESTABLISHED]

Generalized estimating equations (Liang & Zeger 1986) extend GLMs to clustered/longitudinal data by modeling the marginal mean and a working correlation structure. GEE is robust to correlation misspecification (consistent if the mean model is correct) and is the standard tool for population-averaged effects in clustered data — complementing the subject-specific random-effects models of Chapter 31.

## 9. Model Selection and Diagnostics

### 9.1 Comparing GLMs [ESTABLISHED]

GLMs are compared by deviance, information criteria (AIC, BIC), and cross-validation. For nested models, the deviance difference $D_{reduced} - D_{full}$ is approximately chi-square with degrees of freedom equal to the difference in parameters — a likelihood-ratio test. For non-nested models, AIC/BIC or LOO-CV. Important: GLMs with different response distributions (e.g., Poisson vs negative binomial) cannot be compared by raw likelihood — use AIC on the same response scale or quasi-likelihood.

### 9.2 Checking the link function [ESTABLISHED]

The link function is a modeling choice; misspecification biases estimates. Diagnostics: added-variable plots (component-plus-residual plots), comparing deviance across link choices (logit vs probit vs complementary log-log for binary), and nonparametric checks. For logistic regression, the logit link is standard but probit or complementary log-log may fit better for extreme probabilities.

### 9.3 Checking the variance function [ESTABLISHED]

The variance function $V(\mu)$ is determined by the family; misspecification leads to incorrect standard errors. Diagnostics: Pearson residuals vs fitted (should show constant variance on the standardized scale), deviance residuals vs fitted, and comparing dispersion estimates. Overdispersion is the most common violation — check $\hat\phi = \chi^2_{Pearson}/(n-p)$; if significantly > 1, use quasi-likelihood or a more flexible family.

### 9.4 Influence and outliers [ESTABLISHED]

GLM diagnostics parallel linear regression: hat matrix $\mathbf{H} = \mathbf{W}^{1/2}\mathbf{X}(\mathbf{X}'\mathbf{W}\mathbf{X})^{-1}\mathbf{X}'\mathbf{W}^{1/2}$ for leverage; Cook's distance analogues for influence; deviance residuals for outliers. In logistic regression, separation (perfect prediction) produces infinite coefficients — detected by large standard errors and fitted values near 0 or 1; handled by Firth's penalized likelihood or Bayesian priors.

## 10. Limitations and When to Use Alternatives

### 10.1 What GLMs assume [ESTABLISHED]

GLMs assume: (i) the response distribution is in the exponential family (or approximated by quasi-likelihood); (ii) the mean-variance relationship is correct; (iii) the link function is appropriate; (iv) observations are independent (or appropriately modeled); (v) the linear predictor captures the systematic component. Violations are common — overdispersion, zero inflation, nonlinearity, clustering — and each has known remedies (quasi-likelihood, zero-inflated models, GAMs, mixed models, GEE).

### 10.2 When GLMs are not enough [ESTABLISHED]

GLMs are parametric and assume a specific mean-variance relationship. When data are more complex — high-dimensional predictors, complex nonlinearities, nonstandard distributions — extensions include GAMs (nonparametric smooth terms), robust GLMs, Bayesian GLMs with flexible priors, and machine learning methods (gradient boosting, random forests) that make fewer distributional assumptions. The choice depends on the data structure and inferential goals; GLMs remain the first-line tool because of their interpretability and well-understood properties.

## 11. Software, Implementation, and Common Pitfalls

### 11.1 Software [ESTABLISHED]

GLMs are implemented in all major packages: R (`glm`, `MASS::glm.nb` for negative binomial, `ordinal` for ordinal models), Python (`statsmodels.GLM`, `scikit-learn` for logistic), SAS (`PROC GENMOD`, `PROC LOGISTIC`), Stata (`glm`, `logit`, `poisson`, `nbreg`). The IRLS algorithm is standard; convergence is usually fast for canonical links.

### 11.2 Common pitfalls [ESTABLISHED]

- **Ignoring overdispersion**: Poisson/binomial models with overdispersion understate standard errors; check Pearson dispersion.
- **Separation in logistic regression**: perfect prediction produces infinite coefficients; use Firth's method or Bayesian priors.
- **Wrong link function**: logit vs probit vs complementary log-log give different interpretations and fits; check.
- **Treating counts as continuous**: Poisson/negative binomial for counts, not linear regression.
- **Ignoring clustering**: GLMs assume independence; clustered data need GEE or mixed models.
- **Zero inflation**: excess zeros need zero-inflated or hurdle models, not standard Poisson.

### 11.3 Reporting [ESTABLISHED]

Report: the model family and link; coefficient estimates with standard errors and interpretation (odds ratios, rate ratios); deviance and dispersion; residual diagnostics; and model comparison (AIC/BIC or cross-validation). For prediction, report predicted probabilities or rates with intervals.

### 11.4 Diagnostics checklist [ESTABLISHED]

Before trusting a GLM, verify: (i) dispersion — Pearson $\chi^2/(n-p) \approx 1$; if > 1.5, use quasi-likelihood or negative binomial; (ii) residuals — deviance residuals vs fitted shows no pattern; (iii) link function — compare fits across links; (iv) influence — no single observation dominates; (v) separation — check for perfect prediction in binary outcomes; (vi) zeros — if excess zeros, consider zero-inflated models; (vii) clustering — if data are clustered, use GEE or mixed models. GLMs are robust but not assumption-free; diagnostics are essential.

## 12. Historical Development

### 12.1 The lineage [HISTORICAL]

GLMs were formalized by Nelder & Wedderburn (1972), unifying earlier work on probit analysis (Bliss 1934), log-linear models for contingency tables (Berkson 1944), and Poisson regression for rates. The IRLS algorithm generalized Fisher's scoring method; the deviance generalized residual sum of squares. McCullagh & Nelder's 1983 monograph (2nd ed. 1989) became the definitive reference. Extensions include quasi-likelihood (Wedderburn 1974), generalized additive models (Hastie & Tibshirani 1986), and generalized estimating equations (Liang & Zeger 1986) for clustered data.

### 12.2 From GLMs to modern methods [HISTORICAL]

GLMs were the bridge between classical linear models and modern machine learning: they showed that regression could handle non-Gaussian responses within a unified framework, inspiring GAMs (nonparametric terms), mixed models (random effects), and Bayesian GLMs (priors on coefficients). Modern gradient boosting and neural networks make fewer distributional assumptions but lose interpretability; GLMs remain the standard for inference where interpretability matters.

## 13. Extensions and Frontier Topics

### 13.1 Double generalized linear models [EMERGING]

Standard GLMs model only the mean; the variance is determined by the family. Double GLMs (Dunn & Smyth 1996) model both mean and dispersion as functions of covariates — useful when heterogeneity in precision is of interest (e.g., some patients have more variable outcomes).

### 13.2 Bayesian GLMs [ESTABLISHED]

Bayesian GLMs place priors on coefficients, enabling regularization, hierarchical structure, and full posterior inference. They are the standard in applied Bayesian statistics — implemented in Stan, PyMC, brms. The posterior predictive distribution provides natural prediction intervals; model comparison uses LOO-CV or Bayes factors.

### 13.3 Semiparametric GLMs [EMERGING]

Generalized additive models (GAMs) extend GLMs by replacing linear terms with smooth functions $f_j(x_j)$ estimated nonparametrically — capturing nonlinearities without specifying their form. GAMs retain GLM interpretability while relaxing linearity; they are standard in ecology, epidemiology, and social science.

### 13.4 The GLM as a unifying framework [ESTABLISHED]

The GLM's greatest contribution is conceptual: it shows that linear regression, logistic regression, Poisson regression, and many other models are instances of a single framework with three components (random, systematic, link). This unification means that estimation (IRLS), inference (deviance, Wald, score), and diagnostics (residuals, leverage, influence) are shared across all members — learning GLM theory once applies to all of them. The GLM is the statistical equivalent of object-oriented programming: define the framework once, instantiate many models. This is why GLM theory is taught before specialized methods — mastery of the exponential family, link functions, IRLS, and deviance provides the foundation for virtually all applied statistical modeling, from clinical trials to econometrics to machine learning. When the GLM assumptions fail — overdispersion, zero inflation, clustering, nonlinearity — the extensions in §8–§13 provide principled remedies rather than ad hoc fixes, preserving the interpretability and inferential rigor that make GLMs the default choice for non-Gaussian regression.

## Conclusion / Synthesis

GLMs extend regression to the full exponential family, unifying logistic, Poisson, gamma, and Gaussian regression under one estimation framework (IRLS) and one inference framework (deviance, Wald, score tests). Their interpretability — coefficients as log-odds or log-rate ratios — and their robust computational properties make them the default for categorical and count data. The mean-variance relationship is a modeling assumption that must be checked; overdispersion and separation are common failure modes with known remedies. GLMs are the bridge between classical linear regression and the more flexible models (GAMs, mixed models, Bayesian GLMs) that follow.

## Cross-References

- Chapter 29 (Linear Regression Theory; STAT-08-029)
- Chapter 31 (Regularization, Mixed Models, and Bayesian Regression; STAT-08-031)
- Chapter 32 (Multivariate Analysis and ANOVA; STAT-08-032)
- Chapters on categorical and count data analysis: contingency tables, logistic/ordinal models, zero-inflated counts (Part XIV — categorical and count data)
- Chapters on semiparametric methods: estimating equations, GEE, double robustness (Part XI — nonparametric, robust, and semiparametric methods)

## References / Further Reading

- Nelder, J. A., & Wedderburn, R. W. M. (1972). Generalized linear models. *JRSS A*, 135, 370–384.
- McCullagh, P., & Nelder, J. A. (1989). *Generalized Linear Models* (2nd ed.). Chapman & Hall.
- Agresti, A. (2015). *Foundations of Linear and Generalized Linear Models*. Wiley.
- Agresti, A. (2013). *Categorical Data Analysis* (3rd ed.). Wiley.
- Dobson, A. J., & Barnett, A. G. (2018). *An Introduction to Generalized Linear Models* (4th ed.). CRC Press.
- Fahrmeir, L., Kneib, T., Lang, S., & Marx, B. (2013). *Regression: Models, Methods and Applications*. Springer.
- Wedderburn, R. W. M. (1974). Quasi-likelihood functions, generalized linear models, and the Gauss–Newton method. *Biometrika*, 61, 439–447.
