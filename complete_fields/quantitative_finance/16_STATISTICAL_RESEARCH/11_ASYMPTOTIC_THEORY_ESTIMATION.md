---
title: "11 — Asymptotic Theory for Estimation and Inference"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/11_ASYMPTOTIC_THEORY_ESTIMATION.md
document_type: document
last_reviewed: 2026-11-30
---
# 11 — Asymptotic Theory for Estimation and Inference

## 11.1 Why asymptotics matter

Exact finite-sample distributions are rarely available for realistic models; statistical practice relies on **asymptotic approximations** — results that hold as $n\to\infty$ or in local neighborhoods of the truth. These justify normal approximations for confidence intervals, chi-square approximations for likelihood-ratio tests, and consistency claims for estimators. Understanding the regularity conditions and failure modes is essential for applied work.

## 11.2 Modes of convergence

Four convergence modes underpin asymptotic theory:

- **Convergence in probability:** $X_n \xrightarrow{P} X$ if $P(|X_n - X|>\epsilon)\to0$ for all $\epsilon>0$.
- **Almost sure convergence:** $X_n \xrightarrow{a.s.} X$ if $P(\lim X_n = X)=1$ — stronger than in probability.
- **Convergence in distribution:** $X_n \xrightarrow{d} X$ if $F_{X_n}(t)\to F_X(t)$ at continuity points — the mode for CLT-type results and test statistics.
- **Convergence in $L^p$:** $\mathbb{E}|X_n-X|^p\to0$.

Implications: a.s. ⇒ in probability; in probability ⇒ in distribution; $L^2$ ⇒ in probability. Slutsky's theorem: if $X_n\xrightarrow{d}X$ and $Y_n\xrightarrow{P}c$, then $X_n+Y_n\xrightarrow{d}X+c$ and $X_nY_n\xrightarrow{d}cX$ — the workhorse for deriving test statistic distributions.

## 11.3 The Central Limit Theorem and its finance variants

The classical CLT: for iid $X_i$ with mean $\mu$ and finite variance $\sigma^2$,

$$
\sqrt n\,(\bar X_n - \mu) \xrightarrow{d} N(0,\sigma^2).
$$

For **dependent** data (time series), the CLT generalizes under mixing conditions: if $\{X_t\}$ is stationary and strongly mixing with summable autocovariances, $\sqrt n(\bar X_n-\mu)\xrightarrow{d}N(0,\sigma^2_{\text{LR}})$ where the **long-run variance** $\sigma^2_{\text{LR}} = \gamma_0 + 2\sum_{k=1}^\infty\gamma_k$ accounts for autocorrelation — the variance of $\sqrt n\bar X$ is inflated by positive autocorrelation and deflated by negative. Estimating $\sigma^2_{\text{LR}}$ (Newey–West HAC, Andrews kernel) is essential for valid inference on time-series means.

### 11.3.1 Stable limits for heavy tails

For iid data with infinite variance but regularly varying tails ($P(|X|>x)\sim x^{-\alpha}$, $\alpha\in(1,2)$), the CLT fails and the normalized sum converges to a **stable distribution**:

$$
\frac{S_n - nb_n}{a_n} \xrightarrow{d} S_\alpha,
$$

with $a_n \sim n^{1/\alpha}$ and $S_\alpha$ an $\alpha$-stable law (non-Gaussian, heavy-tailed, skewed). Financial returns with tail indices $\alpha\approx 3$–$4$ are borderline — variance exists but fourth moments may not, affecting standard errors of variance estimates and Sharpe ratios. For $\alpha<2$ (infinite variance), stable-limit inference or robust/subsampling methods are required.

### 11.3.2 Mixing and dependence conditions

The key conditions for LLN/CLT on dependent data: **strong mixing** ($\alpha$-mixing: $\sup|P(A\cap B)-P(A)P(B)|\to0$ for events separated by $k$ lags), **geometric ergodicity** of Markov chains, and **near-epoch dependence**. Financial returns typically satisfy these under volatility models (GARCH is geometrically ergodic under standard conditions); long-memory processes (fractionally integrated) violate summable autocovariance and need different limit theory.

## 11.4 Consistency of estimators

An estimator $\hat\theta_n$ is **consistent** if $\hat\theta_n\xrightarrow{P}\theta_0$. Standard proof route: the objective function (log-likelihood, GMM criterion) converges uniformly to a limit uniquely maximized at $\theta_0$ — the **uniform law of large numbers (ULLN)** plus **identification** ($\theta_0$ is the unique maximizer). Consistency is the minimal requirement; it says nothing about the rate or distribution of errors.

## 11.5 Asymptotic normality and efficiency

### 11.5.1 The standard expansion

For a regular parametric model, the MLE admits the expansion

$$
\sqrt n\,(\hat\theta_n - \theta_0) = \frac{1}{\sqrt n}\sum_{i=1}^n I(\theta_0)^{-1} s_i(\theta_0) + o_p(1) \xrightarrow{d} N\bigl(0, I(\theta_0)^{-1}\bigr),
$$

where $s_i = \partial\log p(x_i\mid\theta)/\partial\theta$ is the score and $I(\theta_0) = \mathbb{E}[ss']$ is the Fisher information per observation. The MLE is **asymptotically efficient** — achieves the Cramér–Rao lower bound $I(	heta_0)^{-1}/n$ among regular estimators.

### 11.5.2 The information matrix equality and its failures

Under correct specification, the **information matrix equality** holds: $I(\theta) = J(\theta) = \mathbb{E}[-\partial^2\log L/\partial\theta^2]$ — expected outer product of scores equals expected negative Hessian. Under **misspecification**, this fails: the sandwich covariance matrix

$$
\widehat{\mathrm{Var}}(\hat\theta) = \frac1n \hat J^{-1} \hat I \hat J^{-1}
$$

(Huber–White / robust standard errors) is required — the model-based $I^{-1}/n$ is invalid. This is the foundation of heteroskedasticity-robust and cluster-robust inference in finance regressions.

### 11.5.3 Regularity conditions

Asymptotic normality requires: identifiable model, interior true parameter, thrice-differentiable likelihood, finite Fisher information, and uniform convergence of sample averages. Violations occur in: mixture models (non-identifiability), parameters on boundaries (GARCH persistence $=1$), unit roots (nonstandard limits), and neural networks (nonconvex likelihoods).

## 11.6 Delta method and functional asymptotics

For a smooth function $g$ of an asymptotically normal estimator,

$$
\sqrt n\,(g(\hat\theta_n) - g(\theta_0)) \xrightarrow{d} N\bigl(0, \nabla g(\theta_0)' I^{-1} \nabla g(\theta_0)\bigr).
$$

This gives standard errors for derived quantities: Sharpe ratio ($g=\mu/\sigma$), risk measures, elasticity estimates. The delta method fails when $\nabla g$ is large or $g$ is non-smooth (e.g., max/min functions) — bootstrap or influence-function methods are alternatives.

## 11.7 Empirical process theory and M-estimation

Modern asymptotics treats estimators as **M-estimators** — minimizers of empirical criterion functions $\hat M_n(\theta) = \frac1n\sum_i m(x_i,\theta)$. The general theory (van der Vaart & Wellner 1996) establishes: consistency via uniform LLN over the function class; asymptotic normality via linearization $\sqrt n(\hat\theta-\theta_0) = -M''^{-1}\frac{1}{\sqrt n}\sum_i \dot m(x_i,\theta_0) + o_p(1)$; and efficiency via semiparametric theory.

Key tools: **Donsker classes** (function classes for which the empirical process converges to a Gaussian process), **bracketing entropy** (complexity measure), and **Hadamard differentiability** (for delta-method-type results on functionals). These underpin modern high-dimensional inference (LASSO, debiased estimators) where classical $p<n$ assumptions fail.

## 11.8 Semiparametric efficiency and influence functions

The **semiparametric efficiency bound** gives the minimum asymptotic variance for regular estimators of a parameter in a semiparametric model. The **efficient influence function (EIF)** characterizes the optimal estimator: any regular asymptotically linear estimator has influence function $\psi$ with $\mathbb{E}\psi=0$, and efficiency requires $\psi = \mathrm{EIF}$. The EIF for the mean is $(x_i - \mu)$; for more complex parameters (treatment effects, quantiles), it's derived from the tangent space of the model. Debiased/double machine learning (Chernozhukov et al. 2018) uses the EIF to construct valid inference when nuisance parameters are estimated by ML — critical for modern causal inference (file 15).

## 11.9 Local asymptotic alternatives and Pitman efficiency

**Pitman drift:** consider alternatives $\theta_n = \theta_0 + h/\sqrt n$ — "local" alternatives approaching the null at rate $1/\sqrt n$. Test statistics have noncentral limiting distributions ($N(h'I^{1/2}, I)$ for the score), and tests are ranked by **Pitman asymptotic relative efficiency (ARE)** — the ratio of sample sizes needed for equal power. The score test is Pitman-optimal; LRT and Wald are asymptotically equivalent. This framework justifies comparing tests by their local power and underlies power analysis for alternatives "close" to the null — the relevant regime in finance where effects are small.

## 11.10 Edgeworth expansions and refined asymptotics

The CLT gives first-order normal approximation with error $O(n^{-1/2})$. **Edgeworth expansions** refine this by adding correction terms involving skewness and kurtosis:

$$
P\left(\frac{S_n - n\mu}{\sigma\sqrt n} \le x\right) = \Phi(x) - \frac{\kappa_3}{6\sigma^3\sqrt n}(x^2-1)\phi(x) + O(n^{-1}),
$$

showing that skewness slows convergence — financial returns are skewed, so Edgeworth corrections matter for moderate $n$. **Saddlepoint approximations** (Lugannani–Rice) achieve $O(n^{-1})$ accuracy uniformly in $x$ — particularly good for tail probabilities and small samples; used in insurance and extreme value applications.

## 11.11 Failure modes and remedies in finance

| Failure | Symptom | Remedy |
|---|---|---|
| Heavy tails (infinite variance) | Non-normal limits, unstable SEs | Stable-limit inference, robust estimators, subsampling |
| Autocorrelation | Underestimated SEs | HAC/Newey–West, block bootstrap |
| Heteroskedasticity | Invalid OLS SEs | Robust/cluster-robust SEs, GARCH modeling |
| Structural breaks | Nonstationarity, spurious regression | Break tests, regime-switching models |
| Unit roots | Nonstandard distributions | Cointegration/unit-root-specific inference |
| High dimension ($p\sim n$) | Classical asymptotics fail | Regularization, debiased ML, random matrix theory |
| Weak instruments | Biased IV, nonnormal limits | Anderson–Rubin tests, LIML, weak-IV robust inference |

## 11.12 Summary

Asymptotic theory provides the approximations underlying most statistical inference: CLT and its dependent/heavy-tailed variants justify normal approximations; M-estimation theory gives consistency and asymptotic normality under empirical-process conditions; semiparametric efficiency bounds guide optimal estimation; local alternatives formalize power analysis; Edgeworth expansions quantify convergence rates. In finance, the central challenges are dependence (long-run variance), heavy tails (stable limits), nonstationarity (breaks, unit roots), and high dimensionality — each requiring specialized asymptotic tools rather than textbook formulas.

### Canonical references

- van der Vaart, A. W. (1998). *Asymptotic Statistics*. Cambridge UP.
- van der Vaart, A. W. & Wellner, J. A. (1996). *Weak Convergence and Empirical Processes*. Springer.
- Newey, W. K. & McFadden, D. (1994). "Large Sample Estimation and Hypothesis Testing." In *Handbook of Econometrics* Vol. 4.
- White, H. (1980). "A Heteroskedasticity-Consistent Covariance Matrix Estimator and a Direct Test for Heteroskedasticity." *Econometrica* 48, 817–838.
- Newey, W. K. & West, K. D. (1987). "A Simple, Positive Semi-Definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix." *Econometrica* 55, 703–708.
- Hall, P. (1992). *The Bootstrap and Edgeworth Expansion*. Springer.
- Lugannani, R. & Rice, S. (1980). "Saddlepoint Approximation for the Distribution of the Sum of Independent Random Variables." *Adv. Appl. Probab.* 12, 475–490.
- Chernozhukov, V. et al. (2018). "Double/Debiased Machine Learning for Treatment and Structural Parameters." *Econometrics Journal* 21, C1–C68.
- Andrews, D. W. K. (1994). "Empirical Process Methods in Econometrics." In *Handbook of Econometrics* Vol. 4.
