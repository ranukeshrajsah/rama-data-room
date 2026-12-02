---
title: "Nonparametric Inference I: Empirical Distributions, Ranks, Order Statistics, and Permutation Tests"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/11_NONPARAMETRIC_ROBUST_SEMIPARAMETRIC/CH041_NONPARAMETRIC_INFERENCE.md
document_type: chapter
last_reviewed: 2026-11-29
domain_id: STAT-11-041
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p10-12
keywords: "[nonparametric inference, empirical distribution function, order statistics, ranks, Wilcoxon, Mann-Whitney, Kruskal-Wallis, permutation test, sign test, Kolmogorov-Smirnov, goodness of fit]"
evidence_labels: "[ESTABLISHED]"
---

# Nonparametric Inference I: Empirical Distributions, Ranks, Order Statistics, and Permutation Tests

## Abstract

This chapter develops the foundations of distribution-free inference: the empirical distribution function as the nonparametric maximum-likelihood estimate of a distribution, its uniform probability-integral transform, order statistics and their distributions, rank-based tests (sign, Wilcoxon signed-rank, Mann–Whitney–Wilcoxon, Kruskal–Wallis, Friedman), the Kolmogorov–Smirnov and related goodness-of-fit tests, and permutation/randomization tests as a general framework that requires no distributional assumptions at all. Worked examples illustrate rank computation, the Mann–Whitney statistic, and a permutation test for a correlation. The chapter establishes the key trade-off of nonparametric methods—robustness and broad applicability versus efficiency loss under the very parametric model they replace—and sets up kernel density estimation (Chapter 041's successor material in this part) and robust/semiparametric extensions in Chapters 042–044.

## Keywords

nonparametric inference, empirical distribution function, order statistics, ranks, Wilcoxon test, Mann–Whitney test, Kruskal–Wallis test, permutation test, Kolmogorov–Smirnov test, goodness of fit, distribution-free

## 1. The Nonparametric Idea

Parametric inference (Parts VI–VIII) assumes the data come from a family $\{F_\theta : \theta \in \Theta\}$ indexed by a finite-dimensional parameter. **Nonparametric inference** drops this: the distribution $F$ itself is an infinite-dimensional parameter, and inference proceeds by estimating $F$ (or functionals of it) directly from the data without assuming a parametric form. The motivation is robustness—parametric methods can fail badly under misspecification, heavy tails, or outliers—at the cost of slower convergence rates ($n^{-1/3}$ or worse versus $n^{-1/2}$ for parametric problems) and wider confidence intervals.

"Distribution-free" is the stronger property that a test's null distribution does not depend on $F$ at all; it holds for rank tests under continuity assumptions.

## 2. The Empirical Distribution Function

Given iid observations $X_1, \dots, X_n$ from $F$, the **empirical distribution function** is

$$\hat F_n(x) = \frac{1}{n} \sum_{i=1}^n \mathbf{1}\{X_i \le x\}.$$

Properties:

- $\hat F_n$ is the nonparametric maximum-likelihood estimator of $F$ (the likelihood is maximized by putting mass $1/n$ at each observation).
- By the Glivenko–Cantelli theorem, $\sup_x |\hat F_n(x) - F(x)| \xrightarrow{a.s.} 0$.
- The **Kolmogorov–Smirnov statistic** $D_n = \sup_x |\hat F_n(x) - F(x)|$ (for a fully specified $F$) or $D_n = \sup_x |\hat F_n(x) - F_0(x)|$ (for testing $H_0: F = F_0$) measures the largest discrepancy. Under $H_0$, $\sqrt{n} D_n$ converges to the distribution of $\sup_{0\le u\le1}|B(u)|$ where $B$ is a Brownian bridge—free of $F$ (distribution-free). Critical values are tabulated (e.g., $D_n > 1.36/\sqrt{n}$ at $\alpha=0.05$).
- The **probability integral transform** $U_i = F(X_i) \sim \mathrm{Uniform}(0,1)$ when $F$ is continuous; hence $\hat F_n(X_i)$-type quantities and rank-based statistics have parameter-free null distributions.

Worked example: for $n=100$ observations, the 95% KS critical value is $1.36/\sqrt{100} = 0.136$; if $\sup|\hat F_n - F_0| = 0.18$, reject $F_0$ at 5%. The Anderson–Darling test weights discrepancies by $1/[F_0(1-F_0)]$, making it more sensitive to tail departures than KS.

## 3. Order Statistics

Let $X_{(1)} \le X_{(2)} \le \dots \le X_{(n)}$ be the sorted observations. Key results:

- The $k$-th order statistic $X_{(k)}$ has density $f_{(k)}(x) = \frac{n!}{(k-1)!(n-k)!} F(x)^{k-1}[1-F(x)]^{n-k} f(x)$.
- $X_{(k)}$ is a consistent estimator of the quantile $F^{-1}(k/(n+1))$; the sample median is $X_{(\lceil n/2\rceil)}$.
- **Sample quantiles**: various conventions exist (type 7 in R, Hazen, Weibull); the choice matters little for large $n$.
- **Extremes**: $X_{(n)}$ (maximum) and $X_{(1)}$ (minimum) converge, after normalization, to extreme-value distributions under regularity conditions—this is the foundation of Chapter 048's extreme value theory.
- **Spacings** $X_{(k+1)} - X_{(k)}$ and **record values** have their own distribution theory used in reliability and environmental extremes.

Nonparametric confidence intervals for quantiles use order statistics directly: the interval $[X_{(r)}, X_{(s)}]$ covers the population $p$-quantile with probability $\sum_{j=r}^{s-1} \binom{n}{j} p^j (1-p)^{n-j}$, computable exactly.

## 4. Rank Tests for Location and Scale

Ranks replace values by their order positions $R_i = \mathrm{rank}(X_i)$, discarding magnitude information but gaining distribution-free inference. Under the null of identical distributions and continuity (no ties), ranks are a random permutation of $1..n$.

### 4.1 Sign test

For paired or one-sample location: count signs of $X_i - \theta_0$; under $H_0$ the signs are iid Bernoulli(1/2). Exact binomial test; crude but fully robust (needs only symmetry).

### 4.2 Wilcoxon signed-rank test

For symmetric differences $D_i = X_i - Y_i$: rank $|D_i|$, then sum ranks of positive differences $W^+$. Under $H_0$ (symmetric differences about 0), the null distribution is parameter-free (tabulated or normal approximation $W^+ \approx N(n(n+1)/4, n(n+1)(2n+1)/24)$). Asymptotic relative efficiency vs. the $t$-test is $3/\pi \approx 0.955$ under normality—nearly as efficient, and far more robust under heavy tails or outliers.

### 4.3 Mann–Whitney–Wilcoxon (MWW)

For two independent samples of sizes $n_1, n_2$: rank all $n_1+n_2$ observations; $U = $ number of pairs where an $X$ exceeds a $Y$ (plus half-ties). Under $H_0: F_X = F_Y$, $U$ has a known null distribution (mean $n_1 n_2/2$, variance $n_1 n_2 (n_1+n_2+1)/12$). Equivalent to the Wilcoxon rank-sum test. The MWW tests stochastic ordering $P(X>Y) > 1/2$—a statement about distributions, not just means, which is both a strength (works without moment assumptions) and a subtlety (the estimand is $P(X>Y)$, related to but not identical to a mean difference; see Chapter 014's categorical-data treatment of the Mann–Whitney estimand).

Worked example: sample A ($n_1=8$): 12, 15, 18, 20, 22, 25, 30, 35; sample B ($n_2=7$): 10, 14, 16, 19, 21, 24, 28. Pooled ranks: A gets ranks {4,6,8,10,11,13,15,16} → $W_A = 83$; $U = W_A - n_1(n_1+1)/2 = 83 - 36 = 47$. With $n_1 n_2 = 56$ pairs, $U=47$ is close to the null mean 28... (compute: mean $=28$, sd $=\sqrt{56\cdot16/12}\approx 8.6$; $U=47$ gives $z\approx 2.2$, $p\approx0.03$—A stochastically larger). This illustrates both computation and interpretation.

### 4.4 Kruskal–Wallis and Friedman

- **Kruskal–Wallis**: one-way ANOVA on ranks for $k$ independent groups; $H = \frac{12}{N(N+1)}\sum_j n_j (\bar R_j - (N+1)/2)^2$, asymptotically $\chi^2_{k-1}$.
- **Friedman**: repeated-measures (blocked) nonparametric ANOVA; ranks within each block, then compares treatment rank sums; asymptotic $\chi^2_{k-1}$.
- **Jonckheere–Terpstra**: ordered-alternative trend test.

## 5. Permutation and Randomization Tests

The most general distribution-free approach: under $H_0$, some aspect of the data (e.g., group labels) is exchangeable. The **permutation test** computes the test statistic on the observed labeling, then on all (or a random sample of) relabelings; the $p$-value is the fraction of permutations with statistic at least as extreme. This requires only exchangeability under $H_0$—no distributional form, no moments—at the cost of computation (feasible for moderate $n$; for large $n$ use Monte Carlo permutations, e.g., 10,000 random permutations).

Worked example: test whether a new teaching method improves scores. 10 students, 5 taught by method A, 5 by method B; observed mean difference $\bar x_A - \bar x_B = 4.2$ points. Under $H_0$ (no method effect), the 10 labels are exchangeable: there are $\binom{10}{5}=252$ assignments; compute the mean difference for each; if only 6 of 252 give $|diff| \ge 4.2$, $p = 6/252 \approx 0.024$. Exact, assumption-light, and directly interpretable.

Permutation tests also handle complex statistics (correlations, regression coefficients, clustering indices) where no rank theory exists; they are the workhorse of modern nonparametric inference and connect to bootstrap methods (Part XVI computational statistics).

## 6. Nonparametric Confidence Intervals and Regression

Distribution-free confidence intervals use order statistics directly (§3) or rank-based pivot constructions. Nonparametric regression—estimating $m(x) = E[Y|X=x]$ without a parametric form—is developed via **kernel smoothing** in the next section's companion material and in Chapter 042's robust methods; local polynomial regression (Nadaraya–Watson, local linear) is the standard estimator.

## 7. Kernel Density Estimation

The EDF is a step function; smoothing it yields a density estimate. The **kernel density estimator** is

$$\hat f_h(x) = \frac{1}{nh}\sum_{i=1}^n K\left(\frac{x - X_i}{h}\right),$$

where $K$ is a symmetric kernel (Gaussian, Epanechnikov, uniform) and $h>0$ the bandwidth. Properties:

- $E[\hat f_h(x)] \approx f(x) + \frac{h^2}{2}\mu_2(K) f''(x)$ (bias) and $\mathrm{Var}(\hat f_h(x)) \approx \frac{f(x)R(K)}{nh}$, where $R(K) = \int K^2$.
- **Bandwidth selection is the central problem**: too small $h$ → wiggly, high variance; too large → oversmoothed, biased. Rules: plug-in (Sheather–Jones), cross-validation (likelihood or least-squares), or reference rules ($h \approx 1.06\hat\sigma n^{-1/5}$ for Gaussian $K$). Bandwidth choice matters more than kernel choice—kernel choice is second-order.
- Boundary bias occurs near the edge of the support; boundary kernels or reflection fix it.

Worked example: $n=200$ draws from $N(0,1)$; reference bandwidth $h \approx 1.06(1)(200)^{-1/5} \approx 0.46$; the estimate closely tracks the true density except in tails where data are sparse. For a bimodal distribution, small $h$ resolves modes that large $h$ merges—bandwidth selection determines which features are "real."

## 8. Efficiency Comparisons

Rank tests sacrifice some efficiency under exact parametric assumptions to gain robustness. Asymptotic relative efficiencies (ARE) vs. the parametric optimum: sign test vs. $t$ is $2/\pi \approx 0.64$; Wilcoxon vs. $t$ is $3/\pi \approx 0.955$; MWW vs. two-sample $t$ is $3/\pi$ under normality but can exceed 1 under heavy-tailed or logistic distributions. For density estimation, kernel estimators achieve minimax rates $n^{-2/5}$ for twice-differentiable densities versus parametric $n^{-1/2}$—the price of generality.

## 9. Practical Pitfalls

- **Ties**: discrete or rounded data break the no-ties assumption; use tie-corrected variances or midranks.
- **Multiple comparisons**: running many rank tests inflates Type I error; apply FDR/FWER control (Part VI).
- **Interpreting MWW**: $P(X>Y)\neq1/2$ is stochastic ordering, not a mean difference; for a mean difference with outliers, use robust location estimators (Chapter 042) or quantile regression.
- **Permutation test validity**: requires exchangeability; clustered or dependent data need cluster-level permutation or block methods.
- **Bandwidth sensitivity**: KDE conclusions can flip with $h$; always examine sensitivity across a range of bandwidths.
- **Small samples**: asymptotic rank-test approximations need $n$'s of at least ~20 per group; use exact tables for small samples.

## 10. Asymptotic Efficiency: Worked Comparisons

Rank tests are often dismissed as "less powerful than parametric tests," but the asymptotic relative efficiency (ARE) tells a more precise story. For the Wilcoxon signed-rank test versus the one-sample $t$-test under a normal distribution, the ARE is $3/\pi \approx 0.955$ — the rank test needs only about 5% more observations to match the $t$-test. Under heavier-tailed distributions the ordering reverses dramatically: for a Laplace (double-exponential) distribution the ARE of Wilcoxon versus $t$ is approximately $1.5$, and for a $t$-distribution with 3 degrees of freedom it exceeds $1.9$. For the Mann–Whitney test versus the two-sample $t$-test, Hodges and Lehmann (1956) computed the ARE under normality as $3/\pi \approx 0.955$ as well, rising above $1$ for any distribution with heavier-than-normal tails. The practical reading: the efficiency loss under perfect normality is small, while the insurance against heavy tails, outliers, skewness, and unknown scale is substantial — which is why the Wilcoxon test is the default two-sample comparison in much of biostatistics and why the $t$-test's nominal advantage rarely justifies its fragility.

**The Hodges–Lehmann estimator.** The location shift estimated by the Mann–Whitney framework has a natural nonparametric point estimator: the Hodges–Lehmann estimator $\hat\Delta = \text{median}\{(X_i + Y_j)/2 : i,j\}$, the median of all cross-sample Walsh averages (for the paired case, the median of the Walsh averages of the differences). It is the nonparametric analogue of the difference in means, is consistent for the shift parameter under symmetry, has high ARE relative to the mean-difference estimator, and inherits the robustness of the median. In R, `wilcox.test(..., conf.int=TRUE)` reports an interval based on this estimator. Comparing the Hodges–Lehmann estimate with the mean difference is itself a diagnostic: large discrepancies flag skew, heavy tails, or outliers that the mean is chasing.

**Efficiency under unequal variances.** A subtlety often missed: the ARE comparisons above assume identical distributions up to a location shift (the Behrens–Fisher-type assumption for rank tests is weaker than it looks). When variances differ, the Mann–Whitney test no longer tests a pure location shift — it tests stochastic ordering $P(X > Y) = 0.5$, which confounds location and scale. For genuinely different distributions, permutation tests on the mean difference or studentized statistics are preferable because they remain exact under exchangeability without assuming equal shapes. The choice between Wilcoxon and permutation is thus a choice between testing stochastic dominance (robust, interpretable) versus testing a specific functional of the distribution (aligned with the estimand but requiring care).

## 11. Software Implementation and Practical Computation

**Exact versus asymptotic inference.** For small samples, asymptotic normal approximations to rank statistics can be inaccurate, particularly with ties. R's `wilcox.test` switches to exact enumeration below a sample-size threshold (controlled internally) and reports which method was used; `coin` provides a unified framework with exact, asymptotic, and Monte Carlo variants for the entire rank-test family. For the sign test and Wilcoxon signed-rank, exact enumeration counts the $2^n$ sign assignments; for Mann–Whitney, the U-statistic null distribution can be enumerated or approximated by its saddlepoint expansion, which is more accurate than the normal approximation at moderate $n$. The practical rule: check which method the software used, and for borderline sample sizes compare exact and asymptotic $p$-values.

**Handling ties and midranks.** Ties are ubiquitous in practice — Likert scales, rounded measurements, censored survival times. The standard correction assigns average (mid)ranks to tied observations and reduces the variance of the rank statistic by a factor computed from the tie structure: $\text{Var}(U) = \frac{nm(n+m+1)}{12} \cdot \frac{1}{1 - \sum (t_g^3 - t_g)/(N^3 - N)}$ in the large-sample form. Software handles this automatically, but analysts should report tie prevalence because heavy tying (e.g., >20% of values tied) can erode the test's efficiency toward that of a sign-type test and can make asymptotic approximations unreliable. For ordinal data with massive ties, ordinal regression or permutation tests on a meaningful statistic often beat rank tests.

**Permutation implementation details.** Permutation tests require care in three places. First, the number of permutations $B$ must be large enough: Monte Carlo error in the $p$-value is $\sqrt{p(1-p)/B}$, so $B = 10{,}000$ gives standard error ≈ 0.005 at $p = 0.05$ — adequate for most purposes, inadequate for genome-wide thresholds ($\alpha = 5\times10^{-8}$ requires exact enumeration or millions of permutations). Second, the choice of test statistic matters: studentizing (dividing by a permutation-consistent scale estimate) dramatically improves finite-sample accuracy; unstudentized statistics can have poor permutation behavior. Third, permutation tests assume exchangeability under $H_0$ — clustered, longitudinal, or dependent data violate this unless the permutation scheme respects the dependence structure (e.g., permuting cluster-level summaries rather than individual observations). Modern packages (`permuco`, `flip`) implement these refinements.

**Bandwidth selection for KDE in practice.** The kernel density estimator's behavior is governed by the bandwidth $h$; the default rules (Silverman's rule, Scott's rule) assume approximate normality and undersmooth heavy-tailed or multimodal data. In practice, compute the estimate over a grid of bandwidths, inspect for spurious modes (undersmoothing) and over-smoothing that merges real features, and use likelihood cross-validation or the solve-the-equation plug-in method when an automatic choice is needed. Boundary bias is a second issue: near the edge of the support, symmetric kernels leak probability outside the domain — reflection or boundary-corrected kernels fix this for densities on $[0,\infty)$ or intervals. For bounded data (proportions, angles), a logit or log transformation before estimation often stabilizes both boundary and tail behavior.

## 12. Limitations and Open Problems

**Where rank tests lose efficiency.** Rank tests are inefficient for estimating *parameters* — they test hypotheses and estimate shifts, but do not estimate means, variances, or tail probabilities directly. For functional parameters of the distribution (quantiles beyond the median, tail indices, variance components), nonparametric estimators exist but their efficiency relative to correctly specified parametric models can be poor; the semiparametric framework of Chapter 043 addresses this by combining nonparametric nuisance estimation with parametric targets. Rank tests also assume exchangeability under $H_0$ and can be badly miscalibrated under dependence (clustered trials, family data, spatial correlation) unless the permutation or variance estimation accounts for it.

**The curse of bandwidth and dimension.** Kernel density estimation is a univariate tool; in dimensions $d \geq 2$ the required sample size grows exponentially with $d$ (the bandwidth must shrink like $n^{-1/(d+4)}$, and the effective number of observations per kernel neighborhood collapses). Practical multivariate density estimation uses structural assumptions — additive models, copulas, projection pursuit — rather than raw kernels. Similarly, the EDF-based goodness-of-fit tests lose power against specific alternatives as $n$ grows unless the statistic is chosen to target them; omnibus tests like KS are notoriously insensitive to tail behavior and multimodality, and specialized tests (e.g., Anderson–Darling, Cramér–von Mises, or EDF tests weighted toward tails) often dominate.

**Modern extensions.** Three directions extend the nonparametric toolkit. First, *nonparametric Bayesian methods* — Dirichlet process mixtures, Polya-tree priors, and Bayesian bootstrap — provide full posterior distributions over unknown densities, connecting rank-based ideas to coherent uncertainty quantification; Chapter 079 develops this. Second, *conformal prediction* (Chapter 081) converts nonparametric residuals or ranks into distribution-free prediction sets with finite-sample coverage guarantees — arguably the most consequential recent development in distribution-free inference. Third, *high-dimensional nonparametrics* — sparse additive models, single-index models, and neural density estimators — attempt to escape the curse of dimensionality by imposing structure; their theoretical guarantees remain partial, which is an active research frontier.

## 13. Extensions: Quantile Tests, EDF Tests, and Modern Variants

**Quantile-based nonparametric inference.** Beyond the median (sign and Wilcoxon tests), inference on arbitrary quantiles uses order statistics directly: the $k$-th order statistic $X_{(k)}$ is a natural estimator of the $p$-th quantile with a binomial-based confidence interval — the probability that the true quantile lies between $X_{(j)}$ and $X_{(k)}$ is $\sum_{i=j}^{k-1} \binom{n}{i} p^i (1-p)^{n-i}$. For comparing distributions across quantiles, the Kolmogorov–Smirnov test detects any difference; the Cramér–von Mises and Anderson–Darling tests weight differences by the variance of the EDF, making them more sensitive to tail departures; the Kuiper test is sensitive to differences near the boundaries. Choosing among them is choosing which alternative you fear: KS for general differences, AD for tail-sensitive alternatives, CvM for middle-weighted alternatives.

**Two-sample EDF tests and the Behrens–Fisher problem.** The two-sample KS test compares empirical CDFs $F_n$ and $G_m$ via $D_{n,m} = \sup_x |F_n(x) - G_m(x)|$; under $H_0: F = G$ its null distribution is distribution-free and tabulated. For unequal sample sizes the statistic scales by $\sqrt{nm/(n+m)}$. The test detects any distributional difference — location, scale, shape — which makes it omnibus but non-specific: a significant result does not say *how* the distributions differ. Pairing KS with quantile-specific tests (e.g., Mood's median test, Ansari–Bradley scale test) localizes the difference.

**Modern computational variants.** Permutation-based versions of EDF statistics handle ties and complex designs; the "maxT" permutation framework controls FWER across multiple comparisons by permuting the maximum test statistic across all hypotheses. For high-dimensional data, nonparametric screening methods (sure independence screening, distance correlation) rank variables by dependence without distributional assumptions — Chapter 077 covers the theory. The frontier is nonparametric inference under dependence: block bootstrap for time series, spatial permutation for geostatistics, and network-aware permutation schemes extend the toolkit beyond iid settings.

## 14. Conclusion / Synthesis

Nonparametric inference replaces distributional assumptions with the empirical distribution function, order statistics, and ranks. The EDF and KS/AD tests assess distributional fit; rank tests (sign, Wilcoxon, MWW, Kruskal–Wallis, Friedman) provide distribution-free location and scale inference with high efficiency under normality and superior robustness under heavy tails; permutation tests offer a universal exact framework; kernel density estimation smooths the EDF into a flexible density estimator with bandwidth as the key tuning parameter. These tools form the first pillar of Part XI; Chapter 042 develops robust estimation (bounded influence, breakdown points), Chapter 043 the semiparametric estimating-equation framework, and Chapter 044 targeted learning and double robustness.

## Cross-References

- Chapter 042 (Robust Estimation and Robust Regression; STAT-11-042)
- Chapter 043 (Semiparametric Models and Estimating Equations; STAT-11-043)
- Chapter 044 (Targeted Learning, Double Robustness, and Orthogonal Estimation; STAT-11-044)
- Part VI Statistical Inference: hypothesis testing foundations and multiple comparisons
- Part XVI Computational Statistics: bootstrap and Monte Carlo permutation implementation
- Part XII Survival (CH045–CH046): rank-based log-rank tests for censored data

## References / Further Reading

- Lehmann, E. L., & Romano, J. P. (2005). *Testing Statistical Hypotheses* (3rd ed.). Springer.
- van der Vaart, A. W. (1998). *Asymptotic Statistics*. Cambridge University Press.
- Hettmansperger, T. P., & McKean, J. W. (2011). *Robust Nonparametric Statistical Methods* (2nd ed.). CRC Press.
- Wasserman, L. (2006). *All of Nonparametric Statistics*. Springer.
- Hollander, M., Wolfe, D. A., & Chicken, E. (2014). *Nonparametric Statistical Methods* (3rd ed.). Wiley.
- Silverman, B. W. (1986). *Density Estimation for Statistics and Data Analysis*. Chapman & Hall.
- Fisher, R. A. (1935). *The Design of Experiments*. Oliver & Boyd (permutation/randomization tests).
- Mann, H. B., & Whitney, D. R. (1947). On a test of whether one of two random variables is stochastically larger than the other. *Annals of Mathematical Statistics*, 18(1), 50–60.
