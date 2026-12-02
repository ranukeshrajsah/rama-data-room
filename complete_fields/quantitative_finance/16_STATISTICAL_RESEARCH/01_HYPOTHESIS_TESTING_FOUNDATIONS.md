---
title: "01 — Hypothesis Testing Foundations"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/01_HYPOTHESIS_TESTING_FOUNDATIONS.md
document_type: document
last_reviewed: 2026-11-30
---
# 01 — Hypothesis Testing Foundations

## 1.1 Purpose and scope

Hypothesis testing is the formal machinery by which statistical evidence is converted into a decision about a population parameter or a data-generating process. In quantitative finance it underpins almost every empirical claim: whether a trading signal has positive expected return, whether a risk model is miscalibrated, whether two portfolio construction rules differ in performance, whether a structural break has occurred. This document develops the foundations from first principles: the Neyman–Pearson framework, the likelihood-ratio construction, exact and asymptotic tests, p-values and their correct interpretation, power analysis, and the design issues that dominate applied work (multiple testing, optional stopping, selection bias, and data snooping).

## 1.2 The Neyman–Pearson framework

Let $X_1,\dots,X_n$ be i.i.d. (or more generally independent) observations drawn from a family $\{P_\theta : \theta \in \Theta\}$. A **simple hypothesis test** compares two point hypotheses $H_0: \theta=\theta_0$ versus $H_1: \theta=\theta_1$. A **test** is a measurable function $\phi(x)$ taking values in $[0,1]$, where $\phi(x)=1$ means reject $H_0$, $\phi(x)=0$ means accept, and intermediate values randomize. Its **size** (or level) is

$$
\alpha = \mathbb{E}_{\theta_0}[\phi(X)],
$$

and its **power** against $\theta_1$ is $\beta = \mathbb{E}_{\theta_1}[\phi(X)]$. The **Neyman–Pearson lemma** states that among all tests of level $\alpha$, the most powerful test of $H_0$ vs. $H_1$ rejects when the likelihood ratio

$$
\Lambda(x) = \frac{L(\theta_1;x)}{L(\theta_0;x)}
$$

exceeds a threshold $k$ chosen so that $P_{\theta_0}(\Lambda > k) = \alpha$. For composite hypotheses, uniformly most powerful (UMP) tests exist only in special cases — exponential families with monotone likelihood ratio (MLR) being the canonical one.

### 1.2.1 Example: one-sided normal mean test

Let $X_i \sim N(\mu,\sigma^2)$ with $\sigma^2$ known, testing $H_0:\mu=\mu_0$ vs. $H_1:\mu>\mu_0$. The likelihood ratio is monotone in $\bar X$, so the UMP test rejects when

$$
\bar X - \mu_0 > z_{1-\alpha}\,\frac{\sigma}{\sqrt n},
$$

where $z_{1-\alpha}$ is the $(1-\alpha)$ quantile of $N(0,1)$. When $\sigma^2$ is unknown, the statistic $T=(\bar X-\mu_0)/(S/\sqrt n)$ follows a $t_{n-1}$ distribution under $H_0$ (Student 1908), and the test rejects when $T > t_{n-1,1-\alpha}$. This is the template for nearly every significance test in finance: a standardized estimator divided by its standard error, compared to a critical value.

## 1.3 Likelihood-ratio tests

For general composite hypotheses, Wilks' theorem provides the asymptotic foundation. Let $\ell(\theta) = \log L(\theta;x)$ be the log-likelihood, $\hat\theta$ the unrestricted MLE, and $\hat\theta_0$ the MLE restricted to $H_0$. Define

$$
\Lambda_n = 2\bigl[\ell(\hat\theta) - \ell(\hat\theta_0)\bigr].
$$

Under regularity conditions (identifiability, interior parameter values, sufficient smoothness of the likelihood, and a nonsingular Fisher information matrix), Wilks (1938) showed

$$
\Lambda_n \xrightarrow{d} \chi^2_q,
\qquad q = \dim(\Theta) - \dim(\Theta_0),
$$

when $H_0$ is true. The test rejects when $\Lambda_n > \chi^2_{q,1-\alpha}$.

**Regularity conditions in detail.** The standard sufficient conditions are: (i) the parameter space contains an open neighborhood of the true value; (ii) the density is three times continuously differentiable in $\theta$ and the derivatives may be interchanged with integration; (iii) the Fisher information $I(\theta) = -\mathbb{E}[\partial^2 \ell/\partial\theta\partial\theta']$ is positive definite and finite; (iv) the MLE is consistent and asymptotically normal. These fail for parameters on the boundary (e.g., testing $H_0:\sigma^2=0$ in a variance component model — see Self & Liang 1987), for non-identifiable models (mixture models, neural networks with symmetries), and for unit-root settings in time series where standard $\chi^2$ limits fail (see 01.11 and cointegration literature).

### 1.3.1 Worked example: testing a GARCH variance parameter

Consider $X_t = \sigma_t z_t$, $\sigma_t^2 = \omega + \alpha X_{t-1}^2 + \beta \sigma_{t-1}^2$, testing $H_0:\alpha+\beta=1$ (integrated GARCH, IGARCH) against the stationary alternative. The constrained MLE imposes the restriction; $\Lambda_n$ is computed from the two maximized log-likelihoods. Because $\alpha+\beta=1$ lies on the boundary of the admissible parameter space ($\alpha,\beta\ge0$, $\alpha+\beta\le 1$ for covariance stationarity), the asymptotic null distribution is **not** $\chi^2_1$ but a mixture involving point masses at zero — boundary issues documented by Andrews (2001) and in the GARCH literature. This example illustrates that Wilks' theorem must be applied with care in exactly the models where hypothesis testing is most common.

## 1.4 P-values: definition and correct interpretation

For a test statistic $T(x)$ with sampling distribution $F_{\theta_0}$ under $H_0$, the **p-value** is

$$
p = P_{\theta_0}\bigl(|T(X)| \ge |T(x_{\text{obs}})|\bigr)
$$

for a two-sided test, or the appropriate one-sided tail probability otherwise. Crucially, the p-value is a property of the **procedure and the data**, not of the hypothesis: it is the probability, under $H_0$, of obtaining a result at least as extreme as observed. It is *not* the probability that $H_0$ is true, nor the probability that the result is a fluke in the colloquial sense, nor a measure of effect size or economic significance.

Misinterpretations are pervasive in applied finance: "$p<0.05$ means 95% confidence the alpha is real" is wrong; "$p=0.04$ vs $p=0.06$ is a meaningful difference" is wrong; "replicating with $p=0.2$ means no effect" is wrong (absence of evidence is not evidence of absence — see power analysis below). The American Statistical Association's 2016 statement (Wasserstein & Lazar) formalized these cautions.

## 1.5 Type I error, Type II error, and power

The error structure of a test is fully described by its **power function**

$$
\pi(\theta) = P_\theta(\text{reject } H_0),
$$

with $\pi(\theta_0) \le \alpha$ (size constraint) and $\pi(\theta_1) = 1-\beta$ (power). The **type II error** $\beta(\theta)=1-\pi(\theta)$ is the probability of failing to reject a false $H_0$.

For the normal-mean test of §1.2.1 with known variance, the power against alternative $\mu_1$ is

$$
\pi(\mu_1) = \Phi\left(\frac{\mu_1-\mu_0}{\sigma/\sqrt n} - z_{1-\alpha}\right)
$$

for the one-sided test. Two design consequences follow: (i) power increases with $\sqrt n$ — doubling the sample size increases the noncentrality parameter by $\sqrt 2$; (ii) power increases with effect size $|\mu_1-\mu_0|/\sigma$ — the signal-to-noise ratio, which in finance is typically small (monthly Sharpe ratios of 0.5 correspond to effect sizes around $0.5/\sqrt{12}\approx 0.14$ per month in standardized units).

### 1.5.1 Sample size and detectable effects

Inverting the power formula gives the sample size required to detect an effect of size $\delta = (\mu_1-\mu_0)/\sigma$ at level $\alpha$ and power $1-\beta$:

$$
n \approx \frac{(z_{1-\alpha} + z_{1-\beta})^2}{\delta^2}.
\qquad \text{(two-sided normal, known variance)}
$$

For $\alpha=0.05$ (two-sided, $z\approx1.96$) and power $0.80$ ($z_{0.8}\approx0.84$), $n \approx 7.85/\delta^2$. A monthly strategy Sharpe of 0.5 implies per-month effect $\delta\approx 0.5/\sqrt{12}\approx0.144$, requiring $n\approx 7.85/0.0207 \approx 380$ months ≈ 32 years of data for 80% power at the 5% level. This calculation — and its sobering conclusion that most published backtests are underpowered — is a central lesson of quantitative research methodology (see Harvey, Liu & Zhu 2016 on multiple testing in factor research).

## 1.6 Composite hypotheses and uniformly most powerful tests

When $H_0:\theta\in\Theta_0$ and $H_1:\theta\in\Theta_1$ are both sets, no single test is uniformly most powerful in general. Three standard constructions exist:

1. **Likelihood-ratio tests (LRT):** reject when $\Lambda_n > c$, with $c$ set by the asymptotic $\chi^2_q$ distribution. Most general; asymptotically optimal under local alternatives (Pitman efficiency).
2. **Wald tests:** reject when $(\hat\theta - \theta_0)'[\widehat{\mathrm{Var}}(\hat\theta)]^{-1}(\hat\theta-\theta_0) > \chi^2_{q,1-\alpha}$, using the unrestricted MLE and its estimated covariance matrix. Algebraically equivalent to the LRT to first order; slightly easier to compute and the standard output of regression software.
3. **Score (Rao) tests:** reject when $U(\hat\theta_0)' I(\hat\theta_0)^{-1} U(\hat\theta_0) > \chi^2_{q,1-\alpha}$, using only the restricted MLE and the score vector $U=\partial\ell/\partial\theta$. Do not require fitting the unrestricted model; used for overidentification tests in GMM (Hansen's $J$) and in score tests for added regressors.

All three are asymptotically equivalent (same $\chi^2_q$ limit under the null) but differ in finite samples; LRT is generally recommended for its invariance properties.

## 1.7 Exact tests and small-sample considerations

When regularity conditions fail, exact tests may still exist via pivotal quantities: the $t$-test, $F$-test, chi-square tests for variances, and permutation/randomization tests (see 09 on bootstrap). Randomization tests are especially valuable in finance: under the sharp null that treatment has no effect on any unit, the assignment of labels is exchangeable, so permuting labels generates the exact null distribution without distributional assumptions. This connects hypothesis testing to the potential-outcomes framework of causal inference (file 15).

## 1.8 One-sided vs. two-sided tests and directional hypotheses

A two-sided test allocates $\alpha/2$ to each tail; a one-sided test allocates all $\alpha$ to one tail and has higher power against alternatives in that direction. Pre-specification of direction is essential: choosing the direction after seeing the data doubles the effective size. In factor research, two-sided tests are the norm; directional claims ("momentum is positive") require either a one-sided test declared in advance or a two-sided test at the corresponding level.

## 1.9 Composite nulls, nuisance parameters, and conditional inference

When $H_0$ involves nuisance parameters (e.g., testing $\rho=0$ in an AR(1) with unknown innovation variance, or testing a variance ratio with unknown drift), the null distribution of the test statistic may depend on the nuisance parameters. Solutions include: (i) conditioning on a sufficient statistic for the nuisance parameter (Fisher's exact test); (ii) using pivotal statistics whose null distribution is parameter-free (the $t$ and $F$ statistics); (iii) bootstrap calibration; (iv) conservative bounds via stochastic ordering (e.g., the sign test bounds the binomial probability uniformly over $p=0.5$).

## 1.10 Sequential testing and optional stopping

A test's size guarantee is valid only if the sample size (or stopping rule) is fixed in advance. **Optional stopping** — continuing to collect data until significance is achieved — inflates the type I error rate dramatically. If at each of $k$ looks one tests at level $\alpha$, the probability of at least one rejection under $H_0$ approaches $1-(1-\alpha)^k$. For continuous monitoring, the probability of ever crossing a boundary is governed by **boundary-crossing / law-of-the-iterated-logarithm** results: for a standardized partial sum $S_t/\sqrt t$, almost surely $\limsup S_t/\sqrt{2t\log\log t}=\sigma$, so naive repeated testing at fixed $\alpha$ eventually rejects with probability one under $H_0$.

Valid alternatives: (i) **sequential probability ratio test (SPRT)** of Wald (1945), which sequentially compares $\Lambda_n$ to thresholds $A,B$ and achieves prescribed type I/II errors with minimal expected sample size; (ii) **alpha spending functions** (Lan & DeMets 1983) in group-sequential trials, which allocate the total $\alpha$ across interim looks via e.g. O'Brien–Fleming or Pocock boundaries; (iii) **always-valid p-values** based on e-values and martingale methods (see §1.12 below).

### 1.10.1 Example: monitoring a backtest live

A desk runs a strategy and checks the t-statistic of its cumulative PnL each week. Under the null of zero true Sharpe, weekly t-stats are approximately independent standard normals; checking 52 times at $|t|>1.96$ yields family-wise rejection probability $1-(0.95)^{52}\approx 0.93$ — the test is essentially meaningless. Proper approaches: pre-specify an alpha-spending schedule, use an e-process for always-valid inference, or commit to a fixed evaluation horizon.

## 1.11 Nonstandard asymptotics in finance

Several canonical finance settings violate Wilks-type regularity:

- **Unit roots:** testing $H_0:\rho=1$ in $y_t=\rho y_{t-1}+\varepsilon_t$ yields a Dickey–Fuller distribution (nonstandard, left-skewed, no moments), not $\chi^2$ or $t$. Critical values must be simulated or taken from Dickey–Fuller tables; the test is consistent against stationary alternatives but has nonstandard power against local alternatives $\rho=1+c/T$.
- **Cointegration:** Johansen's trace and maximum-eigenvalue tests for the number of cointegrating relations among $I(1)$ variables use the asymptotic distribution of the smallest eigenvalues of a canonical-correlation problem; critical values depend on the dimension of the system (Johansen 1991, 1995).
- **Predictive regressions:** testing $\beta=0$ in $r_{t+1}=\alpha+\beta x_t+\varepsilon_{t+1}$ when $x_t$ is highly persistent (Stambaugh bias) requires methods robust to the correlation between $\varepsilon$ and innovations in $x$ — the Stambaugh (1999) bias correction or unit-root-robust tests.
- **Structural breaks:** testing for a break in mean or variance (sup-LM, sup-Wald, sup-LR statistics of Andrews 1993) requires simulating the supremum of a Gaussian process; standard chi-square critical values are invalid.

## 1.12 E-values and always-valid inference

An **e-value** for $H_0$ is a nonnegative random variable $E$ with $\mathbb{E}_{H_0}[E]\le 1$. By Markov's inequality, $P_{H_0}(E\ge 1/\alpha)\le\alpha$ for any stopping time, so thresholding an e-value at $1/\alpha$ yields a test valid under **arbitrary optional stopping and continuous monitoring** — no alpha spending required. E-values arise naturally from likelihood ratios (if $E = L_1/L_0$ under simple hypotheses, $\mathbb{E}_{H_0}E=1$ exactly) and are composable: products of independent e-values are e-values. The connection to testing-by-betting and game-theoretic statistics (Ramdas, Ruf, Larsson, Koolen 2023) makes them increasingly relevant for monitoring trading strategies, where any fixed-sample-size guarantee is operationally untenable.

## 1.13 Permutation and randomization tests

Given exchangeability under $H_0$, the permutation distribution of a test statistic is generated by enumerating or sampling relabelings. For $n$ observations there are $n!$ permutations; Monte Carlo permutation (e.g., 10,000 random permutations) approximates the exact p-value with error $O(1/\sqrt B)$. Permutation tests control size exactly under the sharp null regardless of distributional shape — valuable for heavy-tailed financial returns where CLT approximations may be poor at moderate $n$.

## 1.14 Effect sizes, confidence intervals, and estimation

Hypothesis testing answers "is the effect distinguishable from zero?"; estimation answers "how large is it?" Reporting should always include point estimates with confidence intervals:

$$
\hat\theta \pm z_{1-\alpha/2}\,\widehat{\mathrm{se}}(\hat\theta),
\qquad \text{or bootstrap percentile intervals (file 09).}
$$

The **minimum detectable effect** (MDE) — the smallest effect the design can detect at given $\alpha$, power, and $n$ — should be reported alongside results. A "significant" result whose confidence interval includes economically trivial effects (e.g., a Sharpe of 0.05 with CI [0.01, 0.4]) is statistically significant but economically meaningless; conversely, an insignificant result with a wide CI that includes large effects reflects low power, not evidence of absence.

## 1.15 Design of experiments in quant research

Applied testing discipline requires: (i) a written pre-analysis plan fixing hypotheses, test statistics, and decision rules before inspecting results; (ii) separation of **exploration** (data mining, hypothesis generation) from **confirmation** (testing on held-out data); (iii) cross-validation or deflated Sharpe ratio adjustments when strategies are selected on the same data used for evaluation; (iv) multiple-testing control (file 02); (v) sensitivity analysis to specification choices. The Harvey–Liu–Zhu critique of factor proliferation (2016) argues the effective number of independent tests in asset-pricing research is large enough that conventional 5% thresholds produce many false discoveries — motivating both stricter thresholds ($t>3$) and FDR methods.

## 1.16 Summary

Hypothesis testing is the decision layer of statistical inference. Its foundations — Neyman–Pearson optimality, likelihood-ratio asymptotics, exact pivotal tests, power analysis, sequential methods, and e-values — provide the machinery; its correct application requires respecting the design assumptions (fixed $n$, pre-specified direction, multiplicity control) under which size guarantees hold. In finance, where effects are small, samples are limited by history, and searches are vast, the gap between nominal and actual error rates is the central methodological hazard.

### Canonical references

- Neyman, J. & Pearson, E. S. (1933). "On the Problem of the Most Efficient Tests of Statistical Hypotheses." *Phil. Trans. R. Soc. A* 231, 289–337.
- Wilks, S. S. (1938). "The Large-Sample Distribution of the Likelihood Ratio for Testing Composite Hypotheses." *Ann. Math. Statist.* 9, 60–62.
- Lehmann, E. L. & Romano, J. P. (2005). *Testing Statistical Hypotheses*, 3rd ed. Springer.
- Casella, G. & Berger, R. L. (2002). *Statistical Inference*, 2nd ed. Duxbury.
- Andrews, D. W. K. (1993). "Tests for Parameter Instability and Structural Change with Unknown Change Point." *Econometrica* 61, 821–856.
- Andrews, D. W. K. (2001). "Testing When a Parameter is on the Boundary of the Maintained Hypothesis." *Econometrica* 69, 683–734.
- Johansen, S. (1995). *Likelihood-Based Inference in Cointegrated Vector Autoregressive Models*. Oxford UP.
- Stambaugh, R. F. (1999). "Predictive Regressions." *J. Financial Economics* 54, 375–421.
- Lan, K. K. G. & DeMets, D. L. (1983). "Discrete Sequential Boundaries for Clinical Trials." *Biometrika* 70, 659–663.
- Ramdas, A., Ruf, L., Larsson, M., & Koolen, W. M. (2023). "Testing by Betting: A Strategy for Statistical and Scientific Communication." *Royal Statistical Society*.
- Wasserstein, R. L. & Lazar, N. A. (2016). "The ASA's Statement on p-Values." *Am. Statist.* 70, 129–133.
