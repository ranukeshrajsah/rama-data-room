---
title: "10 — Information Criteria: AIC, BIC, DIC, WAIC, and Marginal Likelihood"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/10_INFORMATION_CRITERIA_AIC_BIC_DIC_WAIC.md
document_type: document
last_reviewed: 2026-11-30
---
# 10 — Information Criteria: AIC, BIC, DIC, WAIC, and Marginal Likelihood

## 10.1 The model selection problem

Statistical models differ in complexity: more parameters fit the data better in-sample but generalize worse out-of-sample. **Information criteria** formalize the bias-variance tradeoff by penalizing model complexity. Given a fitted model with maximized log-likelihood $\hat\ell = \log L(\hat\theta)$, number of parameters $k$, and sample size $n$:

$$
\mathrm{AIC} = -2\hat\ell + 2k, \qquad
\mathrm{BIC} = -2\hat\ell + k\log n.
$$

Lower is better. AIC estimates the expected Kullback–Leibler divergence to the true distribution (predictive accuracy); BIC approximates the log marginal likelihood (posterior model probability under equal priors).

## 10.2 AIC: predictive accuracy via KL divergence

Akaike (1973, 1974) showed that

$$
\mathrm{AIC} = -2\hat\ell + 2k
$$

is an asymptotically unbiased estimator of $-2\,\mathbb{E}[\log L_{\text{true}}(\hat\theta)] + \text{const}$ — i.e., AIC estimates the expected log predictive density (up to constants). The $2k$ penalty corrects for overfitting: the in-sample maximized likelihood overestimates out-of-sample predictive performance by approximately $k$ (the optimism bias), and $2k$ compensates. AIC is **consistent for prediction** — it selects the model minimizing expected KL divergence — but **inconsistent for truth**: as $n\to\infty$ it may select an over-parameterized model that predicts better than the true one.

### 10.2.1 AICc: small-sample correction

For small $n/k$ ratios, AIC's penalty is biased. The corrected criterion (Hurvich & Tsai 1989):

$$
\mathrm{AICc} = \mathrm{AIC} + \frac{2k(k+1)}{n-k-1},
$$

important when $n < 40k$ — common in finance where daily data gives $n\approx 250$/year but models have many parameters.

### 10.2.2 AIC weights and model averaging

Rather than selecting a single model, AIC weights provide a principled model-average:

$$
w_m = \frac{\exp(-\Delta_m/2)}{\sum_{m'}\exp(-\Delta_{m'}/2)}, \qquad \Delta_m = \mathrm{AIC}_m - \min_{m'}\mathrm{AIC}_{m'}.
$$

Models within $\Delta < 2$ of the best have substantial weight; $\Delta > 10$ negligible. Predictions can be averaged with weights $w_m$ — often outperforming the single best model (Burnham & Anderson 2002).

## 10.3 BIC: consistency for the true model

Schwarz (1978) proposed

$$
\mathrm{BIC} = -2\hat\ell + k\log n,
$$

which approximates $-2\log m(x) + \text{const}$ — twice the negative log marginal likelihood. Under regularity conditions, BIC is **consistent**: as $n\to\infty$ it selects the true model (the smallest model containing the truth) with probability →1, because the $\log n$ penalty dominates any fixed overfitting gain. BIC corresponds to a unit-information prior (Kass & Wasserman 1995) — each parameter costs $\log n/2$ in log-evidence.

### 10.3.1 AIC vs. BIC: when each wins

| Criterion | Target | Consistency | Penalty | Best for |
|---|---|---|---|---|
| AIC | KL divergence / prediction | Not consistent for truth | $2k$ | Forecasting, prediction |
| BIC | Marginal likelihood / truth | Consistent | $k\log n$ | Model identification |

BIC's penalty grows with $n$, so for large $n$ it selects simpler models; AIC's fixed $2k$ allows more complexity. In finance: AIC for forecasting models (GARCH order selection, ARMA lag choice), BIC for identifying the "true" parsimonious specification (regime count in HMM, number of factors).

## 10.4 Deviance information criterion (DIC)

For Bayesian models where the posterior is not a point mass, DIC (Spiegelhalter et al. 2002) uses the posterior mean deviance:

$$
\mathrm{DIC} = \bar D + p_D, \qquad
\bar D = \mathbb{E}_{\theta\mid x}[D(\theta)], \quad
p_D = \bar D - D(\bar\theta),
$$

where $D(\theta) = -2\log L(\theta;x)$ is the deviance and $\bar\theta = \mathbb{E}[\theta\mid x]$. The effective parameter count $p_D$ measures model complexity — it reduces to $k$ for regular models but adapts to hierarchical/latent-variable models where parameter counting is ambiguous. DIC approximates the expected predictive deviance; lower is better. Variants: DIC3 uses $p_D$ corrections for skewed posteriors; Dbar-based plug-in versions exist.

### 10.4.1 Limitations of DIC

DIC can favor over-parameterized models when $p_D$ is underestimated; it's sensitive to parametrization for non-identifiable models; and it's not comparable across models with different data (e.g., different missing-data patterns). For latent variable models it's still widely used.

## 10.5 WAIC: Watanabe–Akaike information criterion

WAIC (Watanabe 2010) improves on DIC by using the log pointwise predictive density (LPPD) — the proper Bayesian predictive score — plus a complexity penalty:

$$
\mathrm{WAIC} = -2\,\mathrm{LPPD} + 2p_{\mathrm{WAIC}},
$$

where

$$
\mathrm{LPPD} = \sum_{i=1}^n \log\left(\frac{1}{S}\sum_{s=1}^S p(y_i\mid\theta^{(s)})\right),
$$

averaged over $S$ posterior draws, and $p_{\mathrm{WAIC}} = \sum_i \mathrm{Var}_{\theta\mid x}[\log p(y_i\mid\theta)]$ is the effective number of parameters (variance of log-likelihood across posterior draws).

WAIC is **asymptotically equivalent to leave-one-out cross-validation (LOO-CV)** and is fully Bayesian — it doesn't require a point estimate of $\theta$. It handles singular models (non-identifiable, hierarchical) where BIC fails, and is the recommended criterion in modern Bayesian workflow (Vehtari, Gelman & Gabry 2017).

### 10.5.1 LOO-CV via Pareto-smoothed importance sampling

Exact LOO-CV requires $n$ model refits — expensive. **PSIS-LOO** (Vehtari, Gelman, Gabry 2017) approximates it from a single fit using importance sampling with Pareto-smoothed weights:

$$
\mathrm{elpd}_{\mathrm{LOO}} = \sum_{i=1}^n \log\left(\frac{1}{S}\sum_s \frac{p(y_i\mid\theta^{(s)})}{r_i^{(s)}}\right),
$$

where $r_i^{(s)} = 1/p(y_i\mid\theta^{(s)})$-weighted importance ratios are smoothed by fitting a generalized Pareto distribution to the largest ratios. Diagnostics: if the estimated shape parameter $\hat k > 0.7$, the importance sampling is unreliable and exact LOO refits are needed for those points. WAIC and PSIS-LOO are asymptotically equivalent; PSIS-LOO is preferred when computable (it detects influential observations WAIC misses).

## 10.6 Marginal likelihood and Bayes factors

The **marginal likelihood** $m(x) = \int L(\theta;x)\pi_0(\theta)d\theta$ is the normalizing constant of the posterior — the gold standard for Bayesian model comparison. Models are compared by Bayes factors $B_{ij} = m_i(x)/m_j(x)$ or posterior model probabilities $P(M_k\mid x)\propto m_k(x)\pi(M_k)$.

Computing $m(x)$ is hard — it's a high-dimensional integral. Methods:

- **Laplace approximation:** Gaussian approximation around the posterior mode — fast but inaccurate for skewed/multimodal posteriors.
- **Bridge sampling / importance sampling:** estimate the ratio of normalizing constants — requires good proposal distributions.
- **Thermodynamic integration:** integrate along a path from prior to posterior — gold standard for moderate dimensions, expensive.
- **Nested sampling:** (Skilling 2006) samples from constrained priors and integrates likelihood — robust for multimodal posteriors, used in cosmology and increasingly in finance.
- **Harmonic mean estimator:** unstable (can have infinite variance) — avoid.

### 10.6.1 The BIC-marginal likelihood connection

BIC approximates $-2\log m(x)$ via Laplace expansion: $rac12\mathrm{BIC} = -\hat\ell + \frac{k}{2}\log n$ approximates $-\log m(x)$ when the posterior is approximately Gaussian and the prior is flat. For informative priors or non-Gaussian posteriors, BIC can be badly wrong — marginal likelihood methods are preferred for Bayesian model comparison.

## 10.7 Cross-validation as the gold standard

Information criteria are approximations to cross-validation. **K-fold CV** partitions data into $K$ folds, fits on $K-1$, evaluates log predictive density on the held-out fold, sums across folds — asymptotically equivalent to AIC for large $n$ but more robust to model misspecification. For time series, use **time-series CV** (rolling-origin / walk-forward) — random K-fold leaks future information into training, invalidating evaluation for forecasting models.

### 10.7.1 Information criteria vs. CV in practice

- ICs are fast (single fit), closed-form, and work for comparing many models; CV is more accurate but $K$ fits required.
- For nested models, likelihood-ratio tests are exact (chi-square) — more powerful than IC comparisons.
- For non-nested models (GARCH vs. EGARCH), ICs or CV required.
- In finance: use AIC/BIC for quick model screening, PSIS-LOO or walk-forward CV for final model validation.

## 10.8 Application: model selection in financial time series

- **GARCH order selection:** AIC/BIC over $(p,q)$ grid — BIC typically selects more parsimonious models; AICc for short series.
- **ARMA/ARIMA lag selection:** standard AIC/BIC grid search.
- **Regime-switching HMM:** BIC penalizes the large parameter count of $K$ regimes — selects parsimonious regime counts; BIC is known to underestimate regime count in some settings (use bootstrap LRT).
- **Factor models:** number of factors via information criteria or cross-validation of out-of-sample fit.
- **Bayesian stochastic volatility:** WAIC/PSIS-LOO for comparing SV vs. GARCH vs. realized-volatility models.

## 10.9 Summary

Information criteria trade fit against complexity: AIC for prediction (KL-optimal), BIC for truth (consistent), DIC for Bayesian point-estimate models, WAIC/PSIS-LOO for full Bayesian posteriors. Marginal likelihood/Bayes factors are the Bayesian gold standard but computationally demanding. In finance, use AIC-family for forecasting model selection, BIC for parsimony, WAIC/LOO for Bayesian model comparison, and time-series cross-validation for final validation — never random K-fold on dependent data.

### Canonical references

- Akaike, H. (1973). "Information Theory and an Extension of the Maximum Likelihood Principle." *2nd Int. Symp. Information Theory*, 267–281.
- Akaike, H. (1974). "A New Look at the Statistical Model Identification." *IEEE Trans. Autom. Control* 19, 716–723.
- Schwarz, G. (1978). "Estimating the Dimension of a Model." *Ann. Statist.* 6, 461–464.
- Hurvich, C. M. & Tsai, C.-L. (1989). "Regression and Time Series Model Selection in Small Samples." *Biometrika* 76, 297–307.
- Burnham, K. P. & Anderson, D. R. (2002). *Model Selection and Multimodel Inference*, 2nd ed. Springer.
- Spiegelhalter, D. J., Best, N. G., Carlin, B. P., & van der Linde, A. (2002). "Bayesian Measures of Model Complexity and Fit." *J. R. Statist. Soc. B* 64, 583–639.
- Watanabe, S. (2010). "Asymptotic Equivalence of Bayes Cross Validation and Widely Applicable Information Criterion in Singular Learning Theory." *J. Mach. Learn. Res.* 11, 3571–3594.
- Vehtari, A., Gelman, A., & Gabry, J. (2017). "Practical Bayesian Model Evaluation Using Leave-One-Out Cross-Validation and WAIC." *Statistics and Computing* 27, 1413–1432.
- Kass, R. E. & Wasserman, L. (1995). "A Reference Bayesian Test for Nested Hypotheses and Its Relationship to the Schwarz Criterion." *J. Am. Statist. Assoc.* 90, 928–934.
- Skilling, J. (2006). "Nested Sampling for General Bayesian Computation." *Bayesian Analysis* 1, 833–859.
