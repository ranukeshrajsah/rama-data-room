---
domain_id: STAT-14-054
title: Logistic, Multinomial, and Ordinal Regression for Categorical Outcomes
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [logistic regression, odds ratio, multinomial logit, ordinal regression, proportional odds, conditional logistic, separation, Firth correction]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/14_CATEGORICAL_COUNT_DATA/CH054_LOGISTIC_ORDINAL_REGRESSION.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Logistic, Multinomial, and Ordinal Regression for Categorical Outcomes

## Abstract

Regression models for categorical outcomes extend the linear model to settings where the response is binary, nominal, or ordinal. This chapter covers the three main families: **binary logistic regression**, which models the log-odds of a binary outcome as a linear function of predictors; **multinomial logistic regression**, which extends this to unordered multi-category outcomes via the softmax link; and **ordinal regression**, which exploits the ordering of categories through cumulative link models (proportional odds, adjacent categories, continuation ratio). We derive the likelihoods, interpret the coefficients (odds ratios for logistic, log-odds ratios for multinomial, cumulative odds ratios for ordinal), discuss estimation (MLE, IRLS, Firth's correction for separation), diagnostics (Hosmer–Lemeshow, residuals, calibration), and the connection to contingency-table log-linear models. We emphasize that logistic regression models *association*, not causation, and that odds ratios must be interpreted in the context of the outcome's prevalence.

## Keywords

logistic regression · odds ratio · multinomial logit · ordinal regression · proportional odds · cumulative link · separation · Firth correction · calibration · conditional logistic

## 1. Binary Logistic Regression

### 1.1 The model

For a binary outcome $Y_i \in \{0, 1\}$ and predictors $X_i \in \mathbb{R}^p$, the logistic regression model is

$$P(Y_i = 1 \mid X_i) = \frac{\exp(X_i'\beta)}{1 + \exp(X_i'\beta)} = \frac{1}{1 + \exp(-X_i'\beta)}.$$

The **logit link** models the log-odds:

$$\log\left(\frac{P(Y_i = 1 \mid X_i)}{1 - P(Y_i = 1 \mid X_i)}\right) = X_i'\beta.$$

The logit is the natural link for binary data because it maps $\mathbb{R}$ to $(0,1)$ and has a clean interpretation: $\beta_j$ is the change in log-odds of $Y=1$ per unit increase in $X_j$, holding other predictors fixed.

### 1.2 The likelihood and estimation

The likelihood is $L(\beta) = \prod_i p_i^{Y_i} (1-p_i)^{1-Y_i}$ where $p_i = \text{logit}^{-1}(X_i'\beta)$. The log-likelihood is concave in $\beta$, so MLE is well-behaved when the data are not separated. Estimation uses **iteratively reweighted least squares (IRLS)**, equivalent to Newton–Raphson for this model. Standard software (`glm` in R, `statsmodels` in Python) implements this.

### 1.3 Interpreting coefficients

The coefficient $\beta_j$ has the interpretation

$$\frac{P(Y=1 \mid X_j + 1, X_{-j})}{P(Y=0 \mid X_j + 1, X_{-j})} = \frac{P(Y=1 \mid X_j, X_{-j})}{P(Y=0 \mid X_j, X_{-j})} \cdot e^{\beta_j}.$$

That is, $e^{\beta_j}$ is the **odds ratio** for a one-unit increase in $X_j$. For a binary predictor, $e^{\beta_j}$ is the OR comparing $X_j = 1$ to $X_j = 0$. For a continuous predictor, $e^{\beta_j}$ is the OR per unit increase; for a $k$-unit increase, the OR is $e^{k\beta_j}$.

**Odds ratio vs. risk ratio**: as in the contingency table chapter, the OR approximates the RR only when the outcome is rare. For common outcomes, the OR overstates the risk ratio. To get risk ratios, one can use a **log-binomial model** (which can fail to converge) or a **Poisson regression with robust standard errors** (which estimates risk ratios directly).

### 1.4 Worked example: smoking and lung cancer

Suppose we fit a logistic regression of lung cancer ($Y$) on smoking ($X$, binary) and age ($Z$, continuous). The estimated coefficients might be $\hat\beta_0 = -6.0$, $\hat\beta_{\text{smoke}} = 1.5$, $\hat\beta_{\text{age}} = 0.05$. Then:

- The OR for smoking is $e^{1.5} \approx 4.48$ — smokers have ~4.5× the odds of lung cancer compared to non-smokers, adjusting for age.
- The OR for a 10-year increase in age is $e^{0.5} \approx 1.65$ — each decade of age multiplies the odds by ~1.65.
- For a 60-year-old smoker, the predicted probability is $\text{logit}^{-1}(-6.0 + 1.5 + 3.0) = \text{logit}^{-1}(-1.5) \approx 0.18$.
- For a 60-year-old non-smoker, it is $\text{logit}^{-1}(-6.0 + 3.0) = \text{logit}^{-1}(-3.0) \approx 0.047$.

The OR (4.48) exceeds the risk ratio because the baseline risk is not tiny.

### 1.5 Separation and Firth's correction

**Complete separation** occurs when a predictor perfectly predicts the outcome (e.g., all smokers get cancer, no non-smokers do). In this case, the MLE does not exist — $\hat\beta \to \infty$. **Quasi-complete separation** is similar but less extreme. Remedies:

- **Firth's bias-reduced logistic regression**: adds a Jeffreys-prior penalty to the likelihood, producing finite estimates even under separation. This is the recommended default for small samples or rare outcomes.
- **Exact logistic regression**: computes exact conditional likelihood; feasible for small samples.
- **Bayesian logistic regression**: place a prior on $\beta$; the posterior is always proper.

## 2. Multinomial Logistic Regression

### 2.1 The model

For an unordered categorical outcome $Y_i \in \{1, \ldots, K\}$ with $K > 2$, the **multinomial logit model** (also called the **conditional logit model** when the categories are choice sets) is

$$P(Y_i = k \mid X_i) = \frac{\exp(X_i'\beta_k)}{\sum_{l=1}^{K} \exp(X_i'\beta_l)}, \qquad k = 1, \ldots, K,$$

with the constraint $\beta_K = 0$ for identifiability (or $\sum_k \beta_k = 0$). This is the **softmax** (multinomial logit) link.

### 2.2 Interpretation

The coefficient $\beta_{jk}$ is the change in log-odds of category $k$ vs. the reference category $K$ per unit increase in $X_j$. The odds ratio for category $k$ vs. $K$ is $e^{\beta_{jk}}$. For comparing two non-reference categories $k$ and $l$, the log-odds ratio is $(\beta_{jk} - \beta_{jl})$.

### 2.3 The independence of irrelevant alternatives (IIA) assumption

The multinomial logit model assumes **IIA**: the odds of choosing category $k$ over $l$ are independent of the other categories. This is a strong assumption that is often violated (e.g., "red bus" vs. "blue bus" — adding a blue bus should not halve the odds of red bus vs. car, but IIA says it does). Alternatives that relax IIA include the **nested logit model** and the **mixed logit model**.

### 2.4 Worked example: voting choice

Suppose $Y$ is vote choice among three parties (A, B, C) and $X$ is income. The model estimates $\beta_A$ and $\beta_B$ (C is reference). If $\hat\beta_{\text{income},A} = 0.02$ and $\hat\beta_{\text{income},B} = -0.01$, then a $1,000 increase in income multiplies the odds of voting A vs. C by $e^{20} \approx 4.85 \times 10^8$ — a huge effect, suggesting income strongly predicts party A. The odds of B vs. C decrease slightly. The IIA assumption means the odds of A vs. B are also affected by income, but the model does not allow for correlation in unobserved factors across parties.

## 3. Ordinal Regression

### 3.1 Cumulative link models

For an ordinal outcome $Y_i \in \{1, \ldots, K\}$ with ordered categories, the **cumulative link model** (McCullagh 1980) models the cumulative probabilities:

$$P(Y_i \le k \mid X_i) = g^{-1}\left(\alpha_k - X_i'\beta\right), \qquad k = 1, \ldots, K-1,$$

where $\alpha_1 < \alpha_2 < \cdots < \alpha_{K-1}$ are threshold parameters and $g$ is a link function (logit, probit, or complementary log-log). The most common is the **proportional odds model** with logit link:

$$\text{logit}\, P(Y_i \le k \mid X_i) = \alpha_k - X_i'\beta.$$

The proportional odds model assumes that the effect of $X$ is the same across all cumulative cutpoints — the **proportional odds assumption**. This is a strong assumption that should be tested (e.g., Brant test, or by fitting separate binary logits for each cutpoint).

### 3.2 Interpretation

The coefficient $\beta_j$ has the interpretation that a one-unit increase in $X_j$ multiplies the odds of being in a *lower* category vs. *higher* categories by $e^{-\beta_j}$ (or $e^{\beta_j}$, depending on sign convention). The **cumulative odds ratio** is constant across cutpoints under the proportional odds assumption.

### 3.3 Alternatives to proportional odds

When the proportional odds assumption is violated, alternatives include:

- **Adjacent categories model**: models $P(Y = k+1 \mid Y \in \{k, k+1\}, X)$ — local odds ratios.
- **Continuation ratio model**: models $P(Y > k \mid Y \ge k, X)$ — sequential decisions.
- **Partial proportional odds**: relaxes the assumption for specific predictors.
- **Multinomial logit**: ignores ordering but is more flexible.

### 3.4 Worked example: disease severity

Suppose $Y$ is disease severity (mild=1, moderate=2, severe=3) and $X$ is treatment (1=treated, 0=control). The proportional odds model might give $\hat\beta = -1.2$. Then the OR for being in a *higher* severity category is $e^{-1.2} \approx 0.30$ — treated patients have ~70% lower odds of higher severity, holding the proportional odds assumption. The thresholds $\alpha_1, \alpha_2$ determine the baseline probabilities.

## 4. Worked Example: Multinomial Logit in Detail

Suppose we model transportation mode choice ($Y \in \{\text{car}, \text{bus}, \text{train}\}$) as a function of travel time ($T$) and cost ($C$), with car as the reference category. The model estimates $\beta_{\text{bus}}$ and $\beta_{\text{train}}$ coefficient vectors. If $\hat\beta_{T,\text{bus}} = -0.15$ and $\hat\beta_{T,\text{train}} = -0.25$, then a 10-minute increase in travel time multiplies the odds of bus vs. car by $e^{-1.5} \approx 0.22$ and the odds of train vs. car by $e^{-2.5} \approx 0.08$. The implied odds of train vs. bus change by $e^{(-0.25+0.15) \times 10} = e^{-1} \approx 0.37$ — train becomes relatively less attractive than bus as time increases, because its time coefficient is more negative.

The predicted probabilities for a commuter with $T = 30$, $C = 5$ are computed via softmax: $p_k = \exp(\eta_k)/\sum_l \exp(\eta_l)$ where $\eta_{\text{car}} = 0$ (reference), $\eta_{\text{bus}} = \beta_{0,\text{bus}} + \beta_{T,\text{bus}} \cdot 30 + \beta_{C,\text{bus}} \cdot 5$, etc. The probabilities sum to 1 by construction, and the model can be used to predict choice shares for policy scenarios (e.g., a new transit line reducing train time).

### 4.1 The IIA assumption in practice

The IIA assumption implies that the ratio of probabilities of any two alternatives is independent of the other alternatives. This is violated when alternatives are similar (red bus vs. blue bus) or when there are nests of similar choices (commuter rail vs. light rail vs. bus). The **nested logit model** relaxes IIA by grouping alternatives into nests with correlation within nests; the **mixed logit model** allows random coefficients to capture unobserved heterogeneity. For most applied work with well-separated categories, the multinomial logit is adequate; for choice data with similar alternatives, the more flexible models are preferred.

## 5. Conditional Logistic Regression

**Conditional logistic regression** is used for **matched case-control studies** and **choice experiments**. In matched case-control, each case is matched to one or more controls on confounders; the conditional likelihood conditions on the matching strata and models the probability that the case is the "case" within each stratum. This automatically controls for matched confounders without estimating their effects. In choice experiments, it models the probability of choosing one alternative from a choice set, conditional on the choice set.

## 6. Diagnostics and Model Assessment

### 6.1 Goodness of fit

- **Hosmer–Lemeshow test**: groups observations by predicted probability and compares observed vs. expected events; a significant result indicates poor calibration. However, the test has low power and is sensitive to grouping.
- **Calibration plots**: plot observed vs. predicted probabilities; a well-calibrated model lies on the 45-degree line.
- **Discrimination**: AUC (area under ROC curve) measures the ability to distinguish cases from non-cases; AUC = 0.5 is chance, 1.0 is perfect. High AUC does not imply good calibration.
- **Brier score**: mean squared error of predicted probabilities; lower is better.

### 6.2 Residuals

- **Deviance residuals**: $d_i = \text{sign}(Y_i - p_i)\sqrt{2[Y_i \log(Y_i/p_i) + (1-Y_i)\log((1-Y_i)/(1-p_i))]}$.
- **Pearson residuals**: $(Y_i - p_i)/\sqrt{p_i(1-p_i)}$.
- **Cook's distance**: identifies influential observations.

### 6.3 Overdispersion and clustering

For binary data, overdispersion is less common than for counts, but **clustering** (e.g., repeated measures, clustered data) requires **generalized estimating equations (GEE)** or **mixed-effects logistic regression** to account for within-cluster correlation. Ignoring clustering underestimates standard errors.

## 7. Connection to Log-Linear Models

Logistic regression is a special case of the log-linear model for a 2×2 table: the log-odds ratio is the interaction parameter. For a single binary predictor, logistic regression and the log-linear model give identical odds ratios. For multiple predictors, logistic regression conditions on the covariates (treats them as fixed), while log-linear models treat all variables as random. The choice depends on whether the predictors are fixed by design (logistic) or sampled (log-linear).

## 8. Penalized and Exact Methods for Small Samples

For small samples or rare outcomes, maximum likelihood logistic regression can be biased and its standard errors unreliable. Two remedies are standard:

**Firth's penalized likelihood** adds the Jeffreys prior $|I(\beta)|^{1/2}$ to the likelihood, where $I(\beta)$ is the Fisher information matrix. The resulting estimates are bias-reduced and always finite, even under separation. Firth's method is the recommended default for small samples, rare outcomes, and case-control studies with many covariates.

**Exact logistic regression** conditions on the sufficient statistics for the nuisance parameters and computes exact $p$-values by enumerating the conditional distribution. It is feasible for small samples (up to ~20-30 covariate patterns) and provides valid inference without asymptotic approximations. For larger problems, Monte Carlo exact methods or mid-$p$ values are used.

Both methods are implemented in standard software (R's `logistf`, `elrm`, `brglm2`; Stata's `firthlogit`, `exlogistic`).

## 9. Interpretation Pitfalls and Marginal Effects

Categorical regression coefficients are among the most misinterpreted quantities in applied statistics. Three pitfalls recur:

**Odds ratios are not risk ratios.** For common outcomes, the odds ratio substantially exceeds the risk ratio. Reporting an OR of 3.0 when the actual risk ratio is 1.5 is misleading. When absolute risk matters, compute predicted probabilities at representative covariate values, or use a log-binomial or Poisson model to estimate risk ratios directly.

**Conditional vs. marginal effects.** Logistic regression coefficients are conditional on the other covariates. If covariates are correlated, the marginal (population-averaged) effect can differ substantially from the conditional effect. For clustered data, GEE gives marginal effects while mixed models give conditional effects — the distinction matters for interpretation.

**Non-collapsibility.** The odds ratio is non-collapsible: even if a covariate has no effect on the outcome, adjusting for it can change the odds ratio for another covariate. This is a property of the odds ratio, not a bug — but it means odds ratios from models with different covariate sets are not directly comparable.

To communicate results clearly, report both the odds ratios (for multiplicative interpretation) and predicted probabilities at meaningful covariate values (for absolute interpretation). The `margins` command in Stata and `margins`/`predict` in R facilitate this.

### 9.1 A note on link functions

The logit link is canonical for binary data, but other links are possible: **probit** (normal CDF) gives similar results but slightly different tail behavior; **complementary log-log** (cloglog) is asymmetric and appropriate when the outcome is rare or when the underlying process is extreme-value; **log** link (Poisson-like) gives risk ratios directly but can fail to converge. The logit is the default because of its interpretability (odds ratios) and numerical stability. For ordinal data, the choice of link (logit vs. probit vs. cloglog) affects the shape of the cumulative response curves; the proportional odds assumption should be checked for whichever link is chosen.

## 10. Longitudinal and Panel Categorical Data

When categorical outcomes are measured repeatedly on the same units (e.g., patient health status at each visit, voter party identification across elections), the observations within units are correlated. Three approaches handle this:

- **Marginal models (GEE)**: model the marginal (population-averaged) probability $P(Y_{it} = 1 \mid X_{it})$ with a working correlation structure for within-unit dependence. GEE gives consistent estimates of $\beta$ even if the correlation structure is misspecified, but requires large numbers of clusters.
- **Random-effects logistic regression**: includes a unit-specific random intercept $u_i$ in the linear predictor, $\text{logit}\, P(Y_{it} = 1) = X_{it}'\beta + u_i$. This gives subject-specific (conditional) effects, which differ from marginal effects — the conditional odds ratio is larger in magnitude than the marginal one.
- **Transition models**: model $P(Y_{it} \mid Y_{i,t-1}, X_{it})$, explicitly conditioning on the previous outcome. Useful for studying state dependence (does last period's outcome affect this period's?).

The choice between marginal and conditional models depends on the scientific question: marginal models estimate population-averaged effects; conditional models estimate individual-level effects. Both are valid but answer different questions.

## 11. Variable Selection and Regularization

With many predictors, variable selection is essential. **Stepwise selection** (forward, backward, bidirectional) is simple but can overfit; **LASSO-penalized logistic regression** performs selection and estimation simultaneously by shrinking coefficients toward zero; **elastic net** combines L1 and L2 penalties for correlated predictors. **Bayesian logistic regression** with shrinkage priors (e.g., horseshoe, spike-and-slab) provides a principled alternative. For high-dimensional categorical data ($p > n$), penalized methods are essential — standard MLE is undefined when $p > n$.

### 11.1 A note on software

All three model families are available in standard software: R's `glm` (binomial family for logistic), `nnet::multinom` or `VGAM` (multinomial), `MASS::polr` or `ordinal::clm` (ordinal); Stata's `logit`, `mlogit`, `ologit`; SAS's `PROC LOGISTIC`, `PROC GENMOD`; Python's `statsmodels` (`Logit`, `MNLogit`, `OrderedModel`). Firth's correction is in `logistf`/`brglm2` (R) and `firthlogit` (Stata); exact methods in `elrm`/`LogXact`. The choice of software matters less than the choice of model and the care taken in diagnostics.

## 12. Conclusion / Synthesis

Logistic regression is the workhorse for binary outcomes, providing odds ratios with a clean log-odds interpretation. Multinomial logit extends this to unordered categories via the softmax link, with the IIA assumption as its key limitation. Ordinal regression exploits ordering through cumulative link models, with the proportional odds assumption as its key constraint. All three are GLMs with canonical links, estimated by IRLS/MLE, and subject to the same issues as other GLMs: separation, overdispersion, clustering, and calibration. The chapter's central lesson is that categorical regression models the *log-odds* (or log-probability) as a linear function of predictors — a powerful but assumption-laden framework that requires careful diagnostics and interpretation.

## Cross-References

- Chapter 53 (Contingency Tables, Categorical Association, and Log-Linear Models; STAT-14-053)
- Chapter 55 (Poisson and Negative Binomial Regression; STAT-14-055)
- Chapter 56 (Zero-Inflated, Hurdle, and Advanced Count Models; STAT-14-056)
- Part VIII regression chapters (GLM theory, mixed-effects models, robust regression)
- Part XI nonparametric chapters (nonparametric logistic regression, GAMs)

## References / Further Reading

- Agresti, A. (2013). *Categorical Data Analysis* (3rd ed.). Wiley.
- Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). *Applied Logistic Regression* (3rd ed.). Wiley.
- McCullagh, P. (1980). Regression models for ordinal data. *JRSS B*, 42, 109–142.
- McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In *Frontiers in Econometrics*.
- Firth, D. (1993). Bias reduction of maximum likelihood estimates. *Biometrika*, 80, 27–38.
- Fahrmeir, L., & Tutz, G. (2001). *Multivariate Statistical Modelling Based on Generalized Linear Models* (2nd ed.). Springer.
- Long, J. S. (1997). *Regression Models for Categorical and Limited Dependent Variables*. Sage.
