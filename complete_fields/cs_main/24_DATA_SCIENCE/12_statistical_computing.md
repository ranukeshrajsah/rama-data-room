---
id: dsci-12-statistics
title: "Statistical Computing"
domain: data-science
subdomain: statistics
description: "Statistical methods and computing for data science: descriptive statistics, probability distributions, hypothesis testing, confidence intervals, correlation and regression, experimental design (A/B testing), Bayesian methods, and their implementation in Python (SciPy, statsmodels) and R."
abstract: "This treatise covers statistical computing for data science. It reviews descriptive statistics (central tendency, dispersion, quantiles, skewness) and probability distributions (normal, binomial, Poisson). It develops inferential statistics: hypothesis testing (z-test, t-test, chi-square, ANOVA), p-values and their interpretation, confidence intervals, Type I/II errors, and statistical power. It covers correlation (Pearson, Spearman) and regression (linear, logistic, assumptions, interpretation). It covers experimental design: A/B testing, randomization, sample size calculation, and common pitfalls (peeking, novelty effects). It surveys Bayesian methods (priors, posterior, credible intervals) and implementation in Python (SciPy, statsmodels) and R."
keywords: [statistics, hypothesis testing, p-value, confidence interval, regression, A/B testing, Bayesian, SciPy, statsmodels]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Casella & Berger — Statistical Inference"
  - "Wasserman — All of Statistics"
  - "SciPy, statsmodels, pingouin documentation"
evidence_class: mathematically_proven
related: [dsci-11-visualization, dsci-13-feature-engineering, dsci-01-foundations]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/12_statistical_computing.md
document_type: document
last_reviewed: 2026-11-25
---

# Statistical Computing

## 1. Descriptive Statistics

Summarize data numerically:

- **Central tendency**: mean, median, mode, trimmed mean.
- **Dispersion**: variance, standard deviation, IQR, range, MAD.
- **Shape**: skewness, kurtosis, quantiles.
- **Counts**: frequency tables, cross-tabulations.

```python
import pandas as pd
df['col'].describe()          # count, mean, std, min, quartiles, max
df['col'].skew()               # skewness
df['col'].kurt()               # kurtosis
```

## 2. Probability Distributions

### 2.1 Discrete

- **Bernoulli**: single trial, success/failure.
- **Binomial**: n trials, k successes.
- **Poisson**: events in fixed interval (rare events).
- **Geometric**: trials until first success.

### 2.2 Continuous

- **Normal**: bell curve; CLT makes it ubiquitous.
- **Uniform**: equal probability over interval.
- **Exponential**: time between events (memoryless).
- **Log-normal**: right-skewed positive data (income, sizes).
- **t-distribution**: like normal but heavier tails; used for small samples.
- **Chi-square**: sum of squared normals; used in tests.
- **F-distribution**: ratio of chi-squares; ANOVA.

```python
from scipy import stats
stats.norm.pdf(x, mu, sigma)     # normal pdf
stats.binom.pmf(k, n, p)         # binomial pmf
stats.poisson.cdf(k, lam)        # poisson cdf
```

## 3. Hypothesis Testing

### 3.1 Framework

1. **Null hypothesis (H₀)**: no effect/difference.
2. **Alternative (H₁)**: effect exists.
3. **Test statistic**: computed from data.
4. **p-value**: probability of data as extreme under H₀.
5. **Decision**: reject H₀ if p < α (typically 0.05).

### 3.2 Common Tests

```python
from scipy import stats

# One-sample t-test: mean differs from value
t, p = stats.ttest_1samp(df['col'], 100)

# Two-sample t-test: means differ
t, p = stats.ttest_ind(group_a, group_b)

# Paired t-test: before/after
t, p = stats.ttest_rel(before, after)

# Chi-square: independence of categoricals
chi2, p, dof, expected = stats.chi2_contingency(crosstab)

# ANOVA: means differ across groups
from statsmodels.formula.api import ols
import statsmodels.api as sm
model = ols('value ~ group', data=df).fit()
anova_table = sm.stats.anova_lm(model, typ=2)

# Mann-Whitney: non-parametric two-sample
u, p = stats.mannwhitneyu(group_a, group_b)
```

### 3.3 Interpretation Pitfalls

- **p-value is not probability H₀ is true**; it's probability of data given H₀.
- **Statistical significance ≠ practical significance**: large samples detect tiny effects.
- **p-hacking**: testing multiple hypotheses without correction inflates false positives.
- **Multiple comparisons**: use Bonferroni, Holm, or FDR (Benjamini-Hochberg) corrections.

### 3.4 Confidence Intervals

```python
ci = stats.t.interval(0.95, df=n-1, loc=mean, scale=sem)
```

95% CI: if we repeated sampling, 95% of intervals contain true value. Prefer CIs over p-values for effect size.

## 4. Correlation and Regression

### 4.1 Correlation

```python
corr = df.corr()                    # Pearson (linear)
spearman = df.corr(method='spearman') # rank-based (monotonic)
```

- **Pearson**: linear relationship; sensitive to outliers.
- **Spearman**: monotonic; robust to outliers.
- **Kendall's tau**: another rank correlation.

Correlation ≠ causation.

### 4.2 Linear Regression

```python
import statsmodels.formula.api as smf
model = smf.ols('y ~ x1 + x2 + x3', data=df).fit()
print(model.summary())
```

Assumptions: linearity, independence, homoscedasticity, normality of residuals, no multicollinearity.

### 4.3 Logistic Regression

For binary outcomes:

```python
model = smf.logit('converted ~ age + income + channel', data=df).fit()
print(model.summary())
```

Interprets log-odds; exponentiate coefficients for odds ratios.

## 5. Experimental Design: A/B Testing

### 5.1 Framework

1. **Hypothesis**: what effect do we expect?
2. **Randomization**: assign units to control/treatment randomly.
3. **Sample size**: calculate required n for desired power.
4. **Run experiment**: fixed duration; no peeking.
5. **Analyze**: compare metrics; check significance.

### 5.2 Sample Size

```python
from statsmodels.stats.power import TTestIndPower
analysis = TTestIndPower()
n = analysis.solve_power(effect_size=0.2, alpha=0.05, power=0.8, ratio=1)
```

### 5.3 Pitfalls

- **Peeking**: checking results early inflates false positives.
- **Novelty effect**: initial reaction differs from steady state.
- **Sample ratio mismatch**: check randomization worked.
- **Multiple metrics**: correct for multiple testing.
- **Segment analysis**: beware of Simpson's paradox.

## 6. Bayesian Methods

Bayesian inference updates beliefs with evidence:

- **Prior**: belief before data.
- **Likelihood**: probability of data given parameter.
- **Posterior**: updated belief after data.

```python
import pymc as pm

with pm.Model() as model:
    mu = pm.Normal('mu', mu=0, sigma=10)  # prior
    obs = pm.Normal('obs', mu=mu, sigma=1, observed=data)
    trace = pm.sample()
```

Advantages: natural uncertainty quantification, incorporate prior knowledge, work with small samples. Tools: PyMC, Stan, NumPyro, BUGS.

## 7. Summary

Statistical computing provides the inferential foundation for data-driven decisions. Descriptive statistics summarize data; probability distributions model uncertainty; hypothesis testing evaluates claims; confidence intervals quantify uncertainty; regression models relationships; A/B testing enables causal inference; Bayesian methods offer an alternative framework. Python (SciPy, statsmodels) and R provide comprehensive implementations. Understanding statistics prevents misinterpretation and enables sound conclusions from data.

## 8. Core Theorems and Derivations

### 8.1 The Central Limit Theorem

**Theorem (Lindeberg–Lévy CLT).** Let `X₁, X₂, …, Xₙ` be independent and identically distributed random variables with finite mean `μ` and finite variance `σ²`. Then as `n → ∞`,

```
√n (X̄ₙ − μ) / σ  →d  N(0, 1)
```

i.e., the standardized sample mean converges in distribution to a standard normal.

**Proof sketch.** The rigorous proof uses characteristic functions: the characteristic function of `(X̄ₙ − μ)/(σ/√n)` converges pointwise to `exp(−t²/2)`, the characteristic function of `N(0,1)`, and Lévy's continuity theorem converts pointwise convergence of characteristic functions into convergence in distribution. The key algebraic step is the expansion `E[e^{itX/σ√n}] = 1 − t²/(2n) + o(1/n)`, which requires finite variance. What matters practically: the CLT justifies treating sample means as approximately normal for `n ≳ 30` even when the underlying data are skewed — but it says nothing about the *rate* of convergence, which can be slow for heavy-tailed distributions.

**Worked consequence.** Suppose daily order counts have mean `μ = 500` and standard deviation `σ = 80`, `n = 365` days. The standard error of the annual mean is `σ/√n = 80/√365 ≈ 4.19`. A 95% confidence interval for the true daily mean is `500 ± 1.96 × 4.19 ≈ [491.8, 508.2]`. Without the CLT, computing this interval would require knowing the exact distribution of daily counts; with it, normal approximations suffice.

### 8.2 The t-Statistic and Its Distribution

**Setup.** For a one-sample test of `H₀: μ = μ₀` with unknown variance, define

```
t = (X̄ − μ₀) / (s/√n)
```

where `s²` is the sample variance. Under `H₀` and normality of the data, `t ~ t_{n−1}` (Student's t with `n−1` degrees of freedom).

**Why not normal?** `X̄` is normal (CLT), but `s` is a random variable correlated with `X̄`; dividing by a random denominator fattens the tails. The t-distribution has variance `ν/(ν−2)` for `ν > 2` degrees of freedom, approaching 1 as `ν → ∞` — which is why the normal approximation is fine for `n > ~50` but dangerous for small samples.

**Derivation of degrees of freedom.** `s²` is computed from `n` deviations that satisfy one linear constraint (they sum to zero), leaving `n − 1` free pieces of information — hence `ν = n − 1`. More generally, in regression with `p` parameters fitted, residual degrees of freedom are `n − p`.

**Worked example.** A/B test: control mean `x̄_c = 0.102`, treatment `x̄_t = 0.118`, pooled `s = 0.30`, `n_c = n_t = 10,000`. The standard error of the difference is `s·√(2/n) = 0.30 × √(2/10000) ≈ 0.00424`. The observed difference is `0.016`, giving `z ≈ 3.77`, `p ≈ 8×10⁻⁵` — statistically significant. But the *effect size* is 1.6 percentage points on a 10% base rate; whether that matters is a business question statistics cannot answer.

### 8.3 p-Values: Definition and Misinterpretations

**Definition.** The p-value is `P(T ≥ t_obs | H₀)` for a one-sided test (or the two-sided analog). It is a probability *about the data-generating process under H₀*, computed *before* seeing how extreme the data are.

**What it is not:**
- Not `P(H₀ | data)` — that would require Bayesian inversion with a prior.
- Not the probability the result is a fluke in the colloquial sense — it conditions on H₀ being true.
- Not a measure of effect size — with `n → ∞`, any nonzero effect yields `p → 0`.

**A concrete demonstration of the p-value's dependence on n.** Suppose true conversion rates are control `0.10`, treatment `0.105` (a 0.5-point lift). The required sample size for 80% power at α = 0.05 is roughly `n ≈ 2·(z_α + z_β)²·σ²/δ² ≈ 2·(1.96+0.84)²·0.09/(0.005)² ≈ 63,000` per arm. If you run with `n = 5,000` per arm, the same true effect yields `p ≈ 0.16` — "not significant" purely because the experiment was underpowered. This is why reporting p without n and effect size is malpractice.

### 8.4 Type I/II Errors and Power

The two error types are defined relative to a fixed decision threshold α:

| | H₀ true | H₀ false |
|---|---|---|
| Reject H₀ | **Type I error** (false positive), prob α | Correct rejection (power = 1 − β) |
| Fail to reject | Correct (prob 1 − α) | **Type II error** (false negative), prob β |

Power `= P(reject H₀ | H₁)` depends on effect size `δ`, sample size `n`, and α: `power = Φ(δ√n/σ − z_{1−α/2})` for a two-sided z-test. The standard targets — α = 0.05, power = 0.80 — are conventions, not laws; in safety-critical screening you might want power 0.99 and accept α = 0.01, while in exploratory analysis you might accept α = 0.10 to avoid missing leads.

**Sample size formula (two-sample, equal n, known σ):**

```
n per arm = 2σ²(z_{1−α/2} + z_{1−β})² / δ²
```

This is the formula behind `TTestIndPower.solve_power` shown earlier; solve for whichever variable is unknown.

### 8.5 Confidence Intervals vs. Hypothesis Tests

A 95% CI `[L, U]` and a two-sided test at α = 0.05 are mathematically dual: `H₀: μ = μ₀` is rejected iff `μ₀ ∉ [L, U]`. But they answer different questions. The test asks "is there evidence of *any* difference?"; the interval asks "what range of effects is plausible?" For decision-making, intervals are strictly more informative: `[0.001, 0.003]` and `[−0.05, 0.08]` both "fail to reject zero" at the boundary differently and imply very different actions. Modern practice (e.g., the American Statistical Association's 2016 statement on p-values) recommends leading with effect sizes and intervals.

## 9. Worked Examples

### 9.1 Chi-Square Test of Independence

A survey of 400 customers cross-tabulates `plan` (Basic/Pro) vs `renewed` (yes/no):

| | Renewed | Churned | Total |
|---|---|---|---|
| Basic | 120 | 80 | 200 |
| Pro | 150 | 50 | 200 |

Expected counts under independence: `E_ij = row_total × col_total / N`. For Basic/Renewed: `200 × 270 / 400 = 135`. The chi-square statistic is `Σ (O−E)²/E`:

```
(120−135)²/135 + (80−65)²/65 + (150−135)²/135 + (50−65)²/65
= 225/135 + 225/65 + 225/135 + 225/65 ≈ 1.67 + 3.46 + 1.67 + 3.46 ≈ 10.26
```

With `df = (2−1)(2−1) = 1`, `χ² = 10.26` gives `p ≈ 0.0014` — strong evidence plan and renewal are associated. Note the expected counts must be ≥ ~5 for the chi-square approximation; for sparse tables use Fisher's exact test.

### 9.2 Linear Regression Interpretation

Fitting `revenue ~ ad_spend + price + competitor_price` with statsmodels yields coefficients like `ad_spend: 2.35`. Interpretation: holding other predictors fixed, a $1 increase in ad spend is associated with $2.35 higher revenue — *association*, not causation. The coefficient's standard error gives a t-statistic `β̂/SE(β̂)` tested against `t_{n−p}`; the 95% CI `β̂ ± t_{0.975,n−p}·SE` is the primary inferential output. Check `R²` for explanatory power, residual plots for assumption violations, and VIF for multicollinearity (`VIF_j = 1/(1−R_j²)` where `R_j²` is from regressing predictor j on the others; VIF > 10 is concerning, > 5 worth noting).

### 9.3 Simpson's Paradox in A/B Tests

A treatment appears to win overall but loses within every segment — or vice versa — when a confounder (e.g., device type) correlates with both assignment and outcome and the mix differs between arms. Always check segment-level results before shipping; the aggregate p-value can be entirely driven by a composition shift, which is also detectable via a **sample ratio mismatch** check (observed vs. expected allocation proportions via chi-square).

## 10. Bayesian Inference: A Minimal Worked Example

For a coin-flip problem: prior `θ ~ Beta(1,1)` (uniform), observe `k` heads in `n` flips. The posterior is `θ | data ~ Beta(1+k, 1+n−k)` — conjugacy makes this exact.

- Prior mean 0.5, "effective sample size" 2.
- Observe `k = 7` heads in `n = 10`: posterior `Beta(8, 4)`, mean `8/12 ≈ 0.667`, 95% credible interval ≈ `[0.35, 0.90]` (via `scipy.stats.beta.ppf`).
- Compare with the frequentist result: `p̂ = 0.7`, 95% CI ≈ `[0.40, 0.90]` via the normal approximation — similar here, but the Bayesian interval is a statement about `θ` directly ("95% probability θ lies in this range") while the frequentist interval is about the procedure ("95% of such intervals contain θ").

The choice of prior matters most for small `n`: with `Beta(10,10)` (informative prior toward 0.5), the same data give posterior `Beta(17,13)`, mean ≈ 0.567 — visibly shrunk toward the prior. Sensitivity analysis (trying multiple priors) is standard practice; if conclusions flip with reasonable priors, the data are too weak to support a strong claim.

## 11. Statistical Computing in Practice: A Checklist

Before reporting any inferential result:

1. **State the estimand**: what population parameter or causal effect are you estimating?
2. **Check assumptions**: normality (QQ plot, Shapiro–Wilk for small n), homoscedasticity (residual vs fitted plot), independence (clustering? time series autocorrelation?).
3. **Report effect size and interval**, not just p.
4. **Correct for multiplicity** if you tested multiple hypotheses.
5. **Check power retrospectively**: was the null result a true null or an underpowered test?
6. **Reproduce**: seed RNGs, version packages, archive the exact data snapshot.

## 12. Exercises

1. **CLT application**: Returns of a stock have mean 8% and standard deviation 40% annually. What is the approximate probability that the *average* annual return over 25 years exceeds 12%? State which CLT assumptions you need and whether they plausibly hold.
2. **t vs z**: For `n = 15`, compute the critical value for a two-sided 95% test using both z (1.96) and t (`t_{0.975,14} ≈ 2.145`). Explain why using z would inflate the Type I error rate.
3. **Power calculation**: A product team wants to detect a 2% lift in conversion from a 5% baseline. Using the formula in §8.4, compute required `n` per arm for α = 0.05, power = 0.8. Then explain what happens to required n if the baseline is 0.5% instead.
4. **Chi-square by hand**: Complete the §9.1 calculation and verify against `scipy.stats.chi2_contingency`.
5. **Bayesian update**: Starting from `Beta(2,2)`, observe 3 successes in 5 trials. Write the posterior, its mean, and a 90% credible interval using scipy.
6. **Misinterpretation hunt**: Find a published claim of the form "p < 0.05 therefore the effect is real/important" and critique it using the framework above.

## 13. Further Reading

- Wasserman, *All of Statistics* — concise graduate-level coverage of the core results above.
- Casella & Berger, *Statistical Inference* — the standard reference for the derivations sketched here.
- American Statistical Association (2016), "Statement on Statistical Significance and P-Values" — the official guidance on p-value interpretation.
- Gelman et al., *Bayesian Data Analysis* — for the Bayesian workflow beyond the Beta-Binomial example.
- Kohavi, Tang, and Xu, *Trustworthy Online Controlled Experiments* — the definitive practical text on A/B testing pitfalls.

## 14. Additional Inferential Tools

### 14.1 Non-Parametric Tests

When normality assumptions fail or data are ordinal/ranked, non-parametric tests make fewer distributional assumptions at the cost of some power:

- **Mann–Whitney U**: the rank-based analog of the two-sample t-test. It tests whether one group's values tend to be larger, without assuming normality. For heavily skewed data (revenue, latency), prefer it over the t-test.
- **Wilcoxon signed-rank**: paired version for before/after comparisons.
- **Kruskal–Wallis**: one-way ANOVA analog for >2 groups.
- **Permutation tests**: the most assumption-light approach — shuffle group labels many times, recompute the statistic, and build an empirical null distribution. With modern computing, permutation tests are cheap and often preferable to named tests; they require only exchangeability under H₀.

```python
from scipy import stats
# Permutation test: difference in means
obs = group_b.mean() - group_a.mean()
def stat(a, b): return b.mean() - a.mean()
# permute labels, recompute, p = fraction of permutations >= obs
```

### 14.2 Survival Analysis Basics

Time-to-event data (churn, time-to-purchase, equipment failure) is censored — for churned customers you know when they left; for active customers you only know they haven't left *yet*. Standard means and t-tests are biased on censored data. The **Kaplan–Meier estimator** handles right-censoring:

```
S(t) = Π_{t_i ≤ t} (1 − d_i / n_i)
```

where `d_i` is the number of events at time `t_i` and `n_i` the number at risk. The **log-rank test** compares survival curves between groups. For covariates, the **Cox proportional hazards model** estimates hazard ratios: `h(t|x) = h₀(t)·exp(β·x)`, where `exp(β)` is interpretable as a multiplicative effect on the hazard rate. `lifelines` and `scikit-survival` implement these in Python.

### 14.3 Time Series Considerations

Standard i.i.d. inference fails on autocorrelated data. Key adjustments:

- **Effective sample size**: autocorrelation means `n_eff < n`; confidence intervals widen accordingly.
- **Newey–West (HAC) standard errors**: regression with autocorrelation-robust SEs.
- **ARIMA/ETS models**: classical forecasting; statsmodels provides `ARIMA`, `ExponentialSmoothing`, and `UnobservedComponents`.
- **Prophet**: Facebook's additive regression model for business time series with trend, seasonality, and holiday effects — robust defaults, less statistical rigor.
- **Caution on differencing**: many spurious regressions arise from regressing non-stationary series; always check stationarity (ADF test) before modeling levels.

## 15. Common Statistical Traps in Data Science

- **The table 2 fallacy**: adjusting for a collider or mediator in regression can *create* spurious associations. Before adding covariates, draw the causal DAG — not every available column should be a control variable.
- **Multiple looks / peeking**: sequential monitoring without alpha-spending inflates Type I error; use group-sequential designs (e.g., O'Brien–Fleming boundaries) or always-valid p-values.
- **Base rate neglect**: a test with 99% sensitivity and 95% specificity applied to a disease with 0.1% prevalence yields ~2% PPV — most positives are false. Always compute PPV/NPV from prevalence, sensitivity, and specificity.
- **Regression to the mean**: extreme performers tend to regress toward average on re-measurement; "this quarter's top sellers will do worse next quarter" is often pure RTM, not a real effect.
- **Survivorship bias**: analyzing only entities that survived (funds, companies, users) overstates performance; the missing failures are the data you need.
