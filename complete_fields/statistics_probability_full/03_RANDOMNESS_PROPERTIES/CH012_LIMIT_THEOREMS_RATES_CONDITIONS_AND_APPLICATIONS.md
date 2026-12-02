---
domain_id: STAT-03-012
title: Limit Theorems in Practice — Rates, Conditions, and Statistical Applications
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p03
keywords: [Lindeberg-Feller condition, Lyapunov condition, Berry-Esseen bound, infinite divisibility, stable laws, Kolmogorov three-series theorem, domains of attraction, Wilks theorem, chi-square approximation, Wald test, asymptotic inference, Edgeworth expansion]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/03_RANDOMNESS_PROPERTIES/CH012_LIMIT_THEOREMS_RATES_CONDITIONS_AND_APPLICATIONS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Limit Theorems in Practice — Rates, Conditions, and Statistical Applications

## Abstract

Chapters CH010 and CH011 established the classical limit theorems — the weak and strong laws of large numbers, the central limit theorem, and the functional and extreme-value extensions. This chapter turns from *statement* to *use*: it examines the precise conditions under which the CLT holds (the Lindeberg–Feller and Lyapunov conditions for triangular arrays and non-identically distributed summands), quantifies the *rate* at which the Gaussian approximation takes hold (the Berry–Esseen bound and its refinements), and develops the theory of infinite divisibility and stable laws that describes what replaces the Gaussian limit when finite variance fails. It then treats the applications that make these theorems the engine of statistical inference: the asymptotic normality of maximum likelihood estimators, Wald statistics, likelihood-ratio and score tests via Wilks' theorem, the chi-square limits underlying goodness-of-fit and categorical-data inference, and the delta method's role in each. Throughout, the emphasis is on the gap between theorem and practice — when the conditions hold, how fast convergence is, and what to do when they do not. [ESTABLISHED]

## Keywords

Lindeberg–Feller condition, Lyapunov condition, triangular array, Berry–Esseen theorem, infinite divisibility, stable distribution, domain of attraction, Kolmogorov three-series theorem, Wilks theorem, Wald statistic, chi-square approximation, asymptotic normality, MLE, score test.

## 1. The CLT as a Triangular-Array Theorem: Sufficient Conditions

Chapter CH010 stated the CLT for i.i.d. summands. The general theorem — and the one actually used in statistics — concerns triangular arrays $\{X_{n,i} : i = 1,\dots,n;\ n \ge 1\}$ of independent (or row-wise independent) random variables, normalized partial sums

$$S_n = b_n^{-1} \sum_{i=1}^n (X_{n,i} - E X_{n,i}),$$

with normalizing constants $b_n > 0$. Two conditions suffice for $S_n \to_d N(0,1)$:

**Condition L (Lindeberg).** For every $\varepsilon > 0$,

$$\lim_{n\to\infty} \frac{1}{b_n^2} \sum_{i=1}^n E\left[(X_{n,i} - E X_{n,i})^2 \mathbf{1}\{|X_{n,i} - E X_{n,i}| > \varepsilon b_n\}\right] = 0.$$

The condition says no single summand contributes a non-negligible share of the variance in the limit — the "no dominant term" requirement. **Condition L is also necessary** for convergence to a normal limit when the summands are independent (the Lindeberg–Feller theorem; Feller 1935–37). This necessity is profound: Gaussian limits arise *if and only if* the Lindeberg condition holds; any failure produces either a non-Gaussian stable limit or no limit at all.

**Condition Ly (Lyapunov).** If for some $\delta > 0$,

$$\frac{1}{b_n^{2+\delta}} \sum_{i=1}^n E|X_{n,i} - E X_{n,i}|^{2+\delta} \to 0,$$

then Condition L holds. Lyapunov is easier to verify (a moment condition rather than a tail condition) but stronger; it fails for heavy-tailed distributions with finite variance but infinite third moment.

**Worked example (non-identically distributed summands).** Let $X_i$ be independent with $X_i \sim N(0, \sigma_i^2)$, $\sigma_i^2 = i^{-1}$ for $i = 1,\dots,n$. Then $b_n^2 = \sum \sigma_i^2 \approx \log n$. The Lindeberg condition holds because each variance is $O(1/n)$ of the total, so the Gaussian limit applies even though the summands are wildly heterogeneous — this is why CLT-based inference works for averages of bounded, non-identically distributed measurements.

**Connection to the i.i.d. case.** For i.i.d. summands with finite variance, Condition L reduces to the statement that the tail contribution vanishes — automatic when $E X^2 < \infty$. The i.i.d. CLT is the special case where all rows are copies of one distribution.

## 2. Rates of Convergence: The Berry–Esseen Bound

The CLT asserts convergence; it does not say *how fast*. The **Berry–Esseen theorem** supplies the rate for i.i.d. summands with finite third moment:

$$\sup_{x \in \mathbb{R}} \left| P\left(\frac{\sqrt{n}(\bar X_n - \mu)}{\sigma} \le x\right) - \Phi(x) \right| \le \frac{C \, E|X - \mu|^3}{\sigma^3 \sqrt{n}},$$

where $C$ is a universal constant (best known bounds place $C \approx 0.47$–$0.56$; the classical Berry (1941) and Esseen (1942) bounds had larger constants). The bound is *uniform in $x$* — the Kolmogorov distance between the sampling distribution and the Gaussian — and the rate $n^{-1/2}$ is optimal in general. For symmetric distributions the third moment may be replaced by $E|X-\mu|^3$ bounds with better constants; for lattice distributions an additional $O(1/\sqrt{n})$ discontinuity correction appears.

**Practical reading.** With skewed data (exponential, chi-square with low df), the $E|X-\mu|^3/\sigma^3$ factor can be large — for exponential distributions the standardized third absolute moment is $\approx 2.4$, so the bound is loose until $n$ is several hundred. This quantifies the folk wisdom that "CLT needs large $n$" mainly when the underlying distribution is skewed or heavy-tailed; for symmetric, light-tailed data the Gaussian approximation is excellent at $n = 30$.

**Lattice distributions and continuity corrections.** For integer-valued or lattice data (counts, rounded measurements), the normalized sum has a discrete distribution while the Gaussian is continuous, so the Kolmogorov distance cannot fall below the maximal jump size — of order $1/\sqrt{n}$. This is why chi-square and Poisson approximations, not raw normal approximations, are preferred for count data, and why continuity corrections (adding $\tfrac12$ to counts) improve moderate-$n$ accuracy.

**Refinements.** Edgeworth expansions (Chapter CH011, §4) improve the *shape* of the approximation — correcting skewness at order $n^{-1/2}$ — while saddlepoint approximations (Lugannani–Rice) achieve relative-error accuracy uniformly in the tails, which is essential for computing small tail probabilities where the CLT's absolute error bound is useless. The bootstrap (Part XVI) implicitly estimates these corrections nonparametrically.

**Beyond third moments.** For distributions with only finite variance, the Berry–Esseen rate degrades: the best uniform bounds are $O(n^{-1/2})$ only under third moments; under weaker moment conditions the rate involves the truncated variance and can be arbitrarily slow. This is the quantitative face of the Lindeberg condition: convergence is guaranteed, but its speed is not.

## 3. Infinite Divisibility and Stable Laws

When the Lindeberg condition fails — typically because summands have infinite variance — the CLT has a replacement. A distribution $F$ is **infinitely divisible** if for every $n$ it is the $n$-fold convolution of some distribution: $F = F_n^{*n}$. All Gaussian, Poisson, gamma, and stable laws are infinitely divisible; infinitely divisible laws are exactly those arising as limits of sums of independent infinitesimal contributions — they are the natural habitat of limit theorems for sums.

**Stable laws.** A distribution $S$ is **stable** if for i.i.d. copies $X_1, X_2 \sim S$, the sum $aX_1 + bX_2$ has the same distribution as $cX + d$ for some $a,b,c,d$ — sums of stable variables are stable (up to location/scale). The **generalized central limit theorem** (Gnedenko–Kolmogorov 1954) states: a nondegenerate limit for normalized sums $b_n^{-1}\sum_{i=1}^n X_i$ exists *if and only if* $X$ belongs to the **domain of attraction** of a stable law, and the possible limits are exactly the stable distributions with index $\alpha \in (0,2]$. The Gaussian is the boundary case $\alpha = 2$ (finite variance); for $1 < \alpha < 2$ the limit is a non-Gaussian stable law with finite mean but infinite variance; for $\alpha \le 1$ the mean may not exist and centering requires care.

**Domains of attraction.** Membership is characterized by the tail behavior: $X$ is in the domain of attraction of the $\alpha$-stable law iff its tails are regularly varying with index $-\alpha$ (i.e., $P(|X| > x) \sim x^{-\alpha} L(x)$ for slowly varying $L$). For $\alpha = 2$ the condition is weaker — finite variance suffices, and even some infinite-variance distributions with truncated second moments can be in the Gaussian domain (the "domain of normal attraction" vs. "domain of attraction" distinction matters: normal attraction requires the norming $b_n \propto \sqrt{n}$, while the general Gaussian domain allows $b_n$ growing faster when variance is infinite but tails are still light enough). [ESTABLISHED]

**Statistical consequence.** Sample means of heavy-tailed data (financial returns, insurance claims, network traffic, rainfall) do *not* converge to Gaussians at rate $\sqrt{n}$; they converge to stable laws at rate $n^{1/\alpha}$, and the sample mean remains a poor estimator (its variance is infinite). This is the theoretical basis for robust estimation (Chapter CH042), self-normalized limit theorems (which restore Gaussian limits without moment assumptions by studentizing with the sample variance), and extreme-value methods (Part XII).

## 4. Kolmogorov's Three-Series Theorem

For *convergence* (rather than distributional limits) of sums $\sum X_i$ of independent random variables, the **Kolmogorov three-series theorem** gives necessary and sufficient conditions: $\sum X_i$ converges almost surely iff for some (equivalently every) $c > 0$, the three series

$$\sum_i P(|X_i| > c), \qquad \sum_i E[X_i \mathbf{1}\{|X_i| \le c\}], \qquad \sum_i \mathrm{Var}(X_i \mathbf{1}\{|X_i| \le c\})$$

all converge. This is the sharpest classical result on when infinite sums of independent variables converge; it underlies the convergence theory of series, the strong law's proof machinery, and modern martingale convergence (Chapter CH014). For identically distributed summands it reduces to $E|X| < \infty$ — recovering the strong law's moment condition.

## 5. Limit Theorems for Dependent Data

The i.i.d. theorems extend to dependent summands under conditions that quantify the decay of dependence:

- **Mixing conditions.** For stationary sequences satisfying $\alpha$-mixing (strong mixing) or $\phi$-mixing with summable rates, the CLT holds with the *long-run variance* $\sigma^2 = \mathrm{Var}(X_0) + 2\sum_{k=1}^\infty \mathrm{Cov}(X_0, X_k)$ replacing the marginal variance (Ibragimov 1962; Philipp–Stout 1975). This is the theoretical basis of HAC (heteroskedasticity- and autocorrelation-consistent) standard errors in time-series econometrics (Part X).
- **Martingale differences.** If $X_i$ is a martingale difference sequence with conditional variance converging to a constant, the martingale CLT gives $S_n/\sqrt{n} \to_d N(0, \sigma^2)$ (Brown 1971; Hall–Heyde 1980) — the engine of stochastic approximation, GARCH asymptotics, and adaptive algorithms.
- **Stationary ergodic sequences.** Birkhoff's ergodic theorem gives the strong law under ergodicity alone (no independence); the CLT requires additional moment and dependence conditions. The invariance principle for dependent data (Philipp–Stout; Merlevède–Peligrad) gives functional limits under weak dependence — the foundation of unit-root and cointegration asymptotics.

The recurring theme: dependence inflates the asymptotic variance through autocovariances; ignoring it (using the i.i.d. variance) understates uncertainty — the most common error in applied time-series inference.

## 6. Applications of Limit Theorems in Statistical Inference I: MLE and Wald Tests

The limit theorems are not merely asymptotic curiosities; they *are* the justification for the default inferential machinery of Part VI.

**Asymptotic normality of the MLE.** Under regularity conditions (identifiability, smooth likelihood, interior parameter, finite Fisher information), the MLE satisfies

$$\sqrt{n}(\hat\theta_{MLE} - \theta_0) \xrightarrow{d} N\left(0, I(\theta_0)^{-1}\right),$$

where $I(\theta_0)$ is the per-observation Fisher information. The proof applies the CLT to the score function $\sum_i \nabla \log f(X_i;\theta_0)$ — a sum of i.i.d. mean-zero variables with variance $I(\theta_0)$ — and Slutsky's theorem to the information equality. This single result justifies standard errors, Wald tests, and likelihood-ratio tests for the vast majority of parametric models. [ESTABLISHED]

**Wald tests and intervals.** For a null hypothesis $H_0: g(\theta) = 0$, the Wald statistic $W = n\, g(\hat\theta)'[\nabla g\, I^{-1} \nabla g']^{-1} g(\hat\theta) \to_d \chi^2_q$ follows from the delta method (CH011 §1) applied to the asymptotic normality of $\hat\theta$. The chi-square limit is itself a CLT consequence: a squared Gaussian is chi-square.

**Wilks' theorem and likelihood-ratio tests.** For $H_0: \theta \in \Theta_0$ (dimension $p - q$) vs. $H_1: \theta \in \Theta$ (dimension $p$), the likelihood-ratio statistic satisfies

$$2\left(\ell(\hat\theta_{unrestricted}) - \ell(\hat\theta_{restricted})\right) \xrightarrow{d} \chi^2_{p-q}$$

under $H_0$ — Wilks' theorem (1938). The proof is a second-order Taylor expansion of the log-likelihood around the truth plus the CLT for the score; the chi-square degrees of freedom equal the number of restrictions. This is why likelihood-ratio tests, score tests, and Wald tests are asymptotically equivalent — all three are different linearizations of the same Gaussian limit experiment.

**Score tests.** The score (Rao) test uses only the restricted MLE: $S = U(\hat\theta_0)' I(\hat\theta_0)^{-1} U(\hat\theta_0) \to_d \chi^2_q$, where $U$ is the score. Its advantage — no unrestricted fit required — makes it the basis of efficient score tests in semiparametric models (Chapter CH043).

## 7. Applications of Limit Theorems in Statistical Inference II: Categorical Data and Goodness of Fit

**Multinomial CLT.** For counts $(N_1,\dots,N_k) \sim \mathrm{Multinomial}(n; p_1,\dots,p_k)$, the normalized count vector satisfies

$$\sqrt{n}\left(\frac{N_i}{n} - p_i\right)_{i=1}^k \xrightarrow{d} N_k(0, \Sigma), \quad \Sigma = \mathrm{diag}(p) - pp',$$

which is the multivariate CLT applied to the indicator vectors of each observation's category. This limit underlies the chi-square goodness-of-fit test ($\sum (O_i - E_i)^2/E_i \to_d \chi^2_{k-1}$ — Pearson 1900), tests of independence in contingency tables, and logistic/multinomial regression inference (Part XIV). The chi-square statistic is a quadratic form in the asymptotically Gaussian count vector; the $k-1$ degrees of freedom reflect the constraint $\sum p_i = 1$.

**Goodness-of-fit via empirical processes.** The empirical CDF process $\sqrt{n}(F_n - F_0)$ converges weakly to a Brownian bridge (CH011 §2, Donsker's theorem), which justifies the Kolmogorov–Smirnov, Cramér–von Mises, and Anderson–Darling tests. These are CLT-type results in function space: the limit is Gaussian, but the geometry is infinite-dimensional, and the choice of test corresponds to choosing a different norm on the limiting Gaussian process.

**Delta method applications.** Every delta-method confidence interval — for ratios, odds ratios, predicted probabilities, variance components — is a direct application of the CLT plus Slutsky. The method's ubiquity in applied statistics (Chapter CH011 §1) is the single most common use of limit theorems in practice.

## 8. When Limit Theorems Fail: Diagnostics and Alternatives

Limit theorems fail in predictable ways, and recognizing the failure mode dictates the remedy:

- **Heavy tails (infinite variance).** Sample means converge to stable laws, not Gaussians; standard errors based on the sample variance are unreliable (self-normalized statistics restore Gaussian limits — Logan–Mallows–Rice–Shepp / Giné–Götze–Mason). Remedy: robust estimators (CH042), trimmed means, median-based inference, or explicit stable-law modeling.
- **Dependence too strong.** If autocorrelations are not summable (long memory, $1/f$ noise), the CLT fails or the variance is infinite; the normalization rate changes (fractional Gaussian noise has rate $n^{H}$ for Hurst $H > 1/2$). Remedy: long-memory models (ARFIMA, Chapter CH040), HAC with appropriate bandwidth, or subsampling/bootstrap methods that do not require the CLT.
- **Lindeberg failure via one dominant observation.** A single observation contributing a fixed fraction of the variance (e.g., one enormous claim in an insurance portfolio) breaks the CLT; the sum is dominated by that observation. Remedy: winsorization, robust estimation, or explicit modeling of the extremes (Part XII).
- **Small samples with skewness.** Berry–Esseen bounds are worst exactly where applied statistics operates: skewed, moderate-$n$ data. Remedies: Edgeworth/Cornish–Fisher corrections, bootstrap-$t$, saddlepoint approximations, permutation/randomization tests (distribution-free, Chapter CH041), or exact methods for exponential families.
- **Model misspecification.** The theorems justify inference *under the model*; if the model is wrong, the "parameter" being estimated may not be the target. Sandwich variance estimators (Chapter CH043) restore valid inference under working-model misspecification.

## 9. Limitations and Open Problems

Three honest limitations deserve emphasis. First, **all classical limit theorems are asymptotic**: they describe $n \to \infty$ behavior, and the Berry–Esseen bound is the only quantitative bridge to finite $n$ — for many distributions it is too conservative to be useful. Second, **the rate conditions are sharp but unverifiable**: the Lindeberg condition is a property of the true data-generating process, not of the observed sample; diagnostics (Q–Q plots, tail-index estimates) are suggestive, not conclusive. Third, **modern high-dimensional and dependent-data problems strain the classical theorems**: when $p$ grows with $n$, triangular-array CLTs for M-estimators require entropy conditions on the function class (van der Vaart–Wellner empirical process theory); when data are dependent, the long-run variance must be estimated, and its estimation error can dominate. Open problems include sharp non-asymptotic bounds for dependent data, self-normalized limit theorems under minimal assumptions, and the precise finite-sample behavior of bootstrap and conformal procedures (Part XX).

## 10. Conclusion / Synthesis

The classical limit theorems form a complete asymptotic theory: the LLN (CH010) governs averages, the CLT governs fluctuations, the Lindeberg–Feller condition characterizes exactly when Gaussian limits arise, the Berry–Esseen bound quantifies the rate, infinite divisibility and stable laws describe the non-Gaussian alternatives, and Kolmogorov's three-series theorem gives the sharpest convergence criterion for independent sums. The applications are the foundation of statistical inference: MLE asymptotic normality, Wald tests, Wilks' chi-square limits, multinomial and categorical-data inference, and goodness-of-fit tests are all CLT consequences. The practical lesson is that limit theorems are conditional — they hold under specific moment, dependence, and sample-size conditions — and the statistician's job is to verify those conditions, quantify the approximation error, and choose methods (robust, nonparametric, exact, or bootstrap) appropriate to when they fail. Together with CH010 and CH011, this chapter completes the classical asymptotic toolkit.

## Cross-References

- Chapter CH010 (Convergence and Limit Theorems I; STAT-03-010) — modes of convergence, LLN, CLT statement
- Chapter CH011 (Convergence and Limit Theorems II; STAT-03-011) — delta method, FCLT, Edgeworth, extreme values
- Chapter CH042 (Robust Estimation; STAT-11-042) — heavy-tail remedies
- Chapter CH043 (Semiparametric Models; STAT-11-043) — efficient score, sandwich variance
- Chapter CH041 (Nonparametric Inference; STAT-11-041) — distribution-free alternatives
- Part VI Statistical Inference (STAT-06) — MLE, Wald, likelihood-ratio theory
- Part X Time Series (STAT-10) — dependent-data CLTs, HAC, long memory
- Part XIV Categorical/Count (STAT-14) — multinomial CLT applications
- Part XII Survival/Reliability/Extremes (STAT-12) — extreme-value and heavy-tail inference

## References / Further Reading

- Feller, W. (1971). *An Introduction to Probability Theory and Its Applications*, Vol. II (2nd ed.). Wiley. — triangular arrays, Lindeberg–Feller, domains of attraction.
- Gnedenko, B. V., & Kolmogorov, A. N. (1954). *Limit Distributions for Sums of Independent Random Variables*. Addison-Wesley.
- Berry, A. C. (1941). The accuracy of the Gaussian approximation to the sum of independent variates. *Transactions of the AMS*, 49(1), 122–136.
- Esseen, C.-G. (1942). On the Liapounoff limit of error in the theory of probability. *Arkiv för Matematik*, 28A(9).
- Kolmogorov, A. N. (1929/1933). Sur la loi des grands nombres et le « critère de convergence ». — three-series theorem.
- van der Vaart, A. W. (1998). *Asymptotic Statistics*. Cambridge University Press. — M-estimation, empirical processes, LAN.
- Hall, P., & Heyde, C. C. (1980). *Martingale Limit Theory and Its Application*. Academic Press.
- Ibragimov, I. A. (1962). Some limit theorems for stationary processes. *Theory of Probability and Its Applications*, 7(4), 349–382.
- Philipp, W., & Stout, W. F. (1975). *Almost Sure Invariance Principles for Partial Sums of Weakly Dependent Random Variables*. AMS Memoirs.
- Wilks, S. S. (1938). The large-sample distribution of the likelihood ratio for testing composite hypotheses. *Annals of Mathematical Statistics*, 9(1), 60–62.
- Cramér, H. (1946). *Mathematical Methods of Statistics*. Princeton. — Wilks' theorem proof.
- Logan, B. F., Mallows, C. L., Rice, S. O., & Shepp, L. A. (1973). Limit distributions of self-normalized sums. *Annals of Probability*, 1(5), 788–809.
