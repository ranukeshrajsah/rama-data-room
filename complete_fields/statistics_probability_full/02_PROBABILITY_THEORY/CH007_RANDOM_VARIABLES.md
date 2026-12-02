---
domain_id: STAT-02-007
title: Random Variables — Distributions, Transformations, and Multivariate Structure
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p1-3
keywords: [random variable, CDF, PMF, PDF, quantile function, transformation of random variables, order statistics, random vector, joint distribution, marginal distribution, conditional distribution]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/02_PROBABILITY_THEORY/CH007_RANDOM_VARIABLES.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Random Variables

## Abstract

A random variable is a measurable function from a sample space to the real line — the bridge between the event-based probability of Chapter 5 and the distribution-based probability used in all of statistics. This chapter develops the three faces of a univariate random variable (CDF, PMF, PDF), the quantile function, the transformation theory for functions of random variables, order statistics, and the multivariate extension: random vectors, joint/marginal/conditional distributions, and independence. Moments and expectation are deferred to Chapter 9; specific distributions are cataloged in Chapter 8. [ESTABLISHED]

## Keywords

random variable, cumulative distribution function, probability mass function, probability density function, quantile function, support, transformation, Jacobian, order statistics, random vector, joint distribution, marginal distribution, conditional distribution, independence

## 1. From Events to Numbers

### 1.1 Definition

Let $(\Omega, \mathcal{F}, P)$ be a probability space. A **random variable** is a measurable function $X: \Omega \to \mathbb{R}$ — measurability means $\{\omega : X(\omega) \le x\} \in \mathcal{F}$ for all $x$, i.e., every event defined by $X$ is a legitimate event. The random variable compresses the sample space into numbers: instead of tracking which outcome $\omega$ occurred, we track the value $X(\omega)$. A **random vector** $\mathbf{X} = (X_1, \dots, X_n)$ is a measurable map to $\mathbb{R}^n$.

The random variable is *not* the outcome — it is a function, hence a random object. Writing "$X = 3$" is shorthand for the event $\{\omega : X(\omega) = 3\}$, which has a probability but is not certain. This distinction — function versus value — is the source of much beginner confusion and is resolved by always remembering that $X$ is defined on $\Omega$, not on $\mathbb{R}$.

### 1.2 Discrete, continuous, and mixed

- **Discrete**: $X$ takes countably many values; described by a **probability mass function** (pmf) $p_X(x) = P(X = x)$ with $\sum_x p_X(x) = 1$.
- **Continuous**: $X$ has a **probability density function** (pdf) $f_X$ with $P(X \in A) = \int_A f_X(x)\,dx$; singletons have probability zero.
- **Mixed**: combinations — e.g., a measurement censored at a detection limit has an atom at the limit plus a continuous part. Handled uniformly by the CDF.

The **support** of $X$ is the closure of the set where the pmf is positive (discrete) or the density is positive (continuous): the smallest closed set carrying all probability.

## 2. The Cumulative Distribution Function

### 2.1 Definition and properties

The **cumulative distribution function** (CDF) of $X$ is
$$F_X(x) = P(X \le x), \quad x \in \mathbb{R}.$$
Every CDF satisfies:

1. $F$ is **nondecreasing**: $x \le y \Rightarrow F(x) \le F(y)$.
2. $F(-\infty) = 0$, $F(+\infty) = 1$.
3. $F$ is **right-continuous**: $F(x) = \lim_{h \downarrow 0} F(x+h)$ — with left limits existing (cadlag).
4. $P(a < X \le b) = F(b) - F(a)$.

Conversely, any function satisfying 1–3 is the CDF of some random variable (on a suitable probability space) — the CDF *is* the distribution. Two random variables have the same distribution iff they have the same CDF.

### 2.2 Recovering pmf and pdf

- **Discrete**: $p_X(x) = F_X(x) - F_X(x-)$ where $F_X(x-) = \lim_{t \uparrow x} F(t)$ is the left limit; atoms appear as jumps of $F$.
- **Continuous**: if $F$ is absolutely continuous, $f_X(x) = F_X'(x)$ wherever the derivative exists; $P(X = x) = 0$.
- **Mixed**: $F$ decomposes into jump part (atoms) plus continuous part (density) plus possibly a singular continuous part (Cantor-like).

### 2.3 Quantile function

The **quantile function** (inverse CDF) is
$$Q(u) = \inf\{x : F(x) \ge u\}, \quad u \in (0,1).$$
$Q$ is nondecreasing, left-continuous, and satisfies $F(Q(u)) = u$ at continuity points. Quantiles generalize percentiles: the median is $Q(1/2)$, quartiles $Q(1/4), Q(3/4)$. The quantile function is the key to **inverse-transform sampling** (Part XVI): if $U \sim \mathrm{Uniform}(0,1)$, then $X = Q(U)$ has CDF $F$ — generating any distribution from uniforms.

## 3. Transformations of Random Variables

### 3.1 Univariate transformations

For $Y = g(X)$:

- **Discrete $X$**: $p_Y(y) = \sum_{x : g(x) = y} p_X(x)$.
- **Continuous $X$, monotone $g$**: if $g$ is strictly increasing,
$$f_Y(y) = f_X(g^{-1}(y)) \left| \frac{d}{dy} g^{-1}(y) \right| = \frac{f_X(g^{-1}(y))}{|g'(g^{-1}(y))|};$$
if $g$ is strictly decreasing, use $|g'|$ with the appropriate orientation — the absolute value of the Jacobian handles both cases.
- **General $g$**: sum over all preimages; for non-monotone $g$, multiple branches contribute.

**Worked example.** If $X \sim \mathrm{Uniform}(0,1)$ and $Y = -\ln X$, then $g^{-1}(y) = e^{-y}$, $|dg^{-1}/dy| = e^{-y}$, so $f_Y(y) = 1 \cdot e^{-y}$ for $y > 0$ — the exponential distribution with rate 1. This is the memoryless property in action and the basis of inverse-transform sampling.

**Standardization**: for $X$ with mean $\mu$ and standard deviation $\sigma$, $Z = (X - \mu)/\sigma$ has mean 0 and variance 1 — the affine transformation used throughout inference.

### 3.2 Multivariate transformations and the Jacobian

For $\mathbf{Y} = g(\mathbf{X})$ with $g: \mathbb{R}^n \to \mathbb{R}^n$ continuously differentiable and injective, the density transforms as
$$f_{\mathbf{Y}}(\mathbf{y}) = f_{\mathbf{X}}(g^{-1}(\mathbf{y})) \left| \det J_{g^{-1}}(\mathbf{y}) \right|,$$
where $J$ is the Jacobian matrix $[\partial g_i / \partial x_j]$. The absolute determinant accounts for volume distortion — stretching by factor $|\det J|$ dilutes density by the same factor.

**Worked example.** If $(X_1, X_2)$ are iid $\mathrm{Uniform}(0,1)$ and $R = \sqrt{X_1^2 + X_2^2}$, $\Theta = \arctan(X_2/X_1)$ (polar coordinates), the Jacobian of $(x_1, x_2) \mapsto (r, \theta)$ is $r$, so $f_{R,\Theta}(r,\theta) = r$ on the quarter-disc — $R$ and $\Theta$ are not independent here because the domain is restricted; the transformation machinery reveals exactly where independence holds.

### 3.3 Probability integral transform

For continuous $X$ with CDF $F$, $U = F(X)$ is $\mathrm{Uniform}(0,1)$ — the **probability integral transform**. Conversely $X = F^{-1}(U)$ recovers $X$ from $U$. This duality underlies goodness-of-fit tests (Kolmogorov–Smirnov uses $\sup_x |F_n(x) - F(x)|$ on the uniform scale), simulation, and the probability-probability plot. For discrete $X$, $F(X)$ is only approximately uniform (randomized PIT fixes this).

## 4. Order Statistics

Given iid $X_1, \dots, X_n$, the **order statistics** are the sorted values $X_{(1)} \le X_{(2)} \le \cdots \le X_{(n)}$. Their joint density for continuous $X$ with pdf $f$ and CDF $F$ is
$$f_{(1),\dots,(n)}(x_1,\dots,x_n) = n! \prod_{i=1}^n f(x_i), \quad x_1 < x_2 < \cdots < x_n.$$
The minimum $X_{(1)}$ has CDF $P(X_{(1)} > x) = (1 - F(x))^n$; the maximum $X_{(n)}$ has CDF $F(x)^n$. Order statistics underpin extreme-value theory (Part XII), rank-based nonparametric tests (Part XI), and the distribution of sample ranges.

## 5. Random Vectors and Joint Distributions

### 5.1 Joint, marginal, conditional distributions

For a random vector $(X, Y)$:

- **Joint pmf/pdf**: $p(x,y) = P(X=x, Y=y)$ or $f(x,y)$ with $P((X,Y) \in A) = \iint_A f(x,y)\,dx\,dy$.
- **Marginal**: $p_X(x) = \sum_y p(x,y)$; $f_X(x) = \int f(x,y)\,dy$.
- **Conditional**: $p(y \mid x) = p(x,y)/p_X(x)$ (discrete); $f(y \mid x) = f(x,y)/f_X(x)$ (continuous, where $f_X(x) > 0$).
- **Bayes for densities**: $f(x \mid y) = f(y \mid x) f_X(x) / f_Y(y)$.

The marginal is obtained by "integrating out" the other variable — summing/integrating the joint over it. The conditional is the joint renormalized by the marginal — the same operation as Chapter 5's conditional probability lifted to densities.

### 5.2 Independence of random variables

$X$ and $Y$ are independent iff the joint factorizes: $p(x,y) = p_X(x) p_Y(y)$ for all $x,y$ (discrete) or $f(x,y) = f_X(x) f_Y(y)$ a.e. (continuous). Independence implies the conditional equals the marginal: $f(y \mid x) = f_Y(y)$ — "knowing $X$ tells you nothing about $Y$." For $n$ variables, mutual independence requires the $n$-fold factorization; pairwise independence is weaker (Chapter 6's counterexample carries over).

### 5.3 Functions of random vectors

Given $(X_1, \dots, X_n)$ and $g: \mathbb{R}^n \to \mathbb{R}$, $Y = g(\mathbf{X})$ is a random variable. Its distribution is the **pushforward** of the joint distribution under $g$ — computed by transformation (Jacobian) when $g$ is invertible, or by integrating the joint over level sets $\{g = y\}$ otherwise. The **law of the unconscious statistician** (Chapter 9) states $E[g(\mathbf{X})] = \int g(\mathbf{x}) f(\mathbf{x})\,d\mathbf{x}$ — expectations of functions need no new machinery beyond integrating against the joint density.

## 6. Summary of Notation

| Object | Discrete | Continuous | Mixed |
|--------|----------|------------|-------|
| Outcomes | countable set | $\mathbb{R}$ (or subset) | both |
| Descriptor | pmf $p_X(x) = P(X=x)$ | pdf $f_X(x)$, $P(A)=\int_A f$ | CDF $F$ with atoms+density |
| CDF | $F(x) = \sum_{t \le x} p(t)$ | $F(x) = \int_{-\infty}^x f$ | general nondecreasing right-cont |
| Quantile | $Q(u) = \inf\{x: F(x) \ge u\}$ | same | same |
| Independence | pmf factorization | density factorization | CDF factorization |

## 7. Extended Worked Examples: Transformations, Order Statistics, and Mixtures

The machinery of §3–5 is best absorbed through additional worked examples that recur throughout statistics.

### 7.1 Sum of independent uniforms and the Irwin–Hall connection

If $X_1,\dots,X_n \sim \mathrm{Uniform}(0,1)$ iid and $S_n = \sum X_i$, the Irwin–Hall distribution gives $f_{S_n}(s) = \frac{1}{(n-1)!}\sum_{k=0}^{\lfloor s \rfloor} (-1)^k \binom{n}{k}(s-k)^{n-1}$ for $0 \le s \le n$. As $n$ grows, the CLT (Chapter 10) yields $S_n \approx N(n/2, n/12)$ — the sum of uniforms converges to a Gaussian despite each component being bounded and non-Gaussian. This is the simplest illustration of why the CLT is so powerful: no matter how non-normal the ingredients, sums become Gaussian.

### 7.2 Order statistics of uniforms

For $X_1,\dots,X_n \sim \mathrm{Uniform}(0,1)$, the $k$-th order statistic $X_{(k)} \sim \mathrm{Beta}(k, n-k+1)$ — a result used constantly in nonparametric inference (the uniform order statistics are the "spacings" of the empirical process). The joint density of $(U_{(1)},\dots,U_{(n)})$ is $n!$ on the simplex $0 < u_1 < \dots < u_n < 1$ — uniform over ordered configurations. The **probability integral transform** (§3.3) then implies that the order statistics of *any* continuous distribution are the quantile-transformed uniforms: $X_{(k)} = F^{-1}(U_{(k)})$.

### 7.3 Mixed distributions: censoring and detection limits

Real measurements often produce mixed distributions. If an assay has detection limit $d$, the recorded value $Y = \max(X, d)$ has an atom at $d$ (all values below $d$ pile up) plus a continuous part above $d$ — a mixed random variable with $P(Y = d) = F_X(d) > 0$ and density $f_X$ on $(d, \infty)$. The CDF handles this uniformly: $F_Y$ has a jump at $d$ and is continuous elsewhere. This is the simplest example of a **censored** random variable; survival analysis (Part XII) and missing-data methods (Part XIX) generalize it.

### 7.4 Functions of random vectors: sufficient structure

For $(X_1, X_2)$ jointly normal with correlation $\rho$, the transformation to $(\bar X, D = X_1 - X_2)$ yields independent components when $\rho = 1/2$ — a special structure exploited in paired-comparison designs. More generally, the **conditional distribution** $f(y \mid x)$ for jointly normal $(X,Y)$ is itself normal with mean $\mu_Y + \rho\sigma_Y(x - \mu_X)/\sigma_X$ and variance $\sigma_Y^2(1-\rho^2)$ — the basis of regression and of the multivariate normal's closure properties used throughout Part VIII.

### 7.5 A cautionary example: the Cantor distribution

The Cantor distribution (the distribution of $\sum_{k=1}^\infty 2B_k 3^{-k}$ for iid Bernoulli $B_k$) is continuous — its CDF is continuous — yet singular: it assigns probability 1 to a set of Lebesgue measure 0 (the Cantor set), and has no density. It demonstrates that "continuous" (no atoms) does not imply "has a pdf"; the CDF is the universal description, and absolutely continuous distributions are the special case where $F$ is an integral. Such singular distributions are rare in applications but clarify the measure-theoretic foundations of Chapter CH013.

## 8. Pitfalls, Mixed Variables, and Connections to Inference

Several practical pitfalls deserve emphasis:

- **CDF vs. pdf confusion**: the CDF is always defined and nondecreasing; the pdf exists only for absolutely continuous distributions. Working with the CDF avoids the singular-distribution pathology.
- **Support matters**: the support of a distribution affects which transformations are valid and which moments exist. A random variable on $(0,1)$ cannot have a negative mean; a lognormal cannot take value 0.
- **Independence is fragile**: functions of independent variables are not necessarily independent (e.g., $X$ and $X^2$ for symmetric $X$ are uncorrelated but dependent); joint independence requires the full factorization, not just pairwise.
- **Order statistics and extremes**: the distribution of $X_{(n)}$ depends on the tail behavior of $F$; extreme-value theory (Part XII) studies the limiting laws of normalized maxima — the same order-statistic machinery developed here.
- **Mixed variables in practice**: censoring, truncation, and rounding produce mixed distributions; treating them as purely continuous or purely discrete introduces bias.

## 9. The Empirical Distribution Function and Simulation

### 9.1 From population to sample: the empirical CDF

Given iid observations $X_1, \dots, X_n$ from $F$, the **empirical distribution function** is

$$F_n(x) = \frac{1}{n} \sum_{i=1}^n \mathbf{1}\{X_i \le x\},$$

a random function that estimates $F$. By the LLN, $F_n(x) \to F(x)$ for each fixed $x$; by the functional CLT (Chapter 11), the process $\sqrt{n}(F_n - F)$ converges weakly to a Brownian bridge — the theoretical foundation of the Kolmogorov–Smirnov test and the bootstrap. The empirical CDF is the nonparametric MLE of $F$ and the starting point of nonparametric inference (Part XI).

### 9.2 Inverse-transform sampling: a worked example

To generate $X \sim \mathrm{Exponential}(\lambda)$ from $U \sim \mathrm{Uniform}(0,1)$: the CDF is $F(x) = 1 - e^{-\lambda x}$, so $F^{-1}(u) = -\log(1-u)/\lambda$. Setting $X = -\log(1-U)/\lambda$ yields exponential variates. For $X \sim N(0,1)$, no closed-form inverse exists, but the probability integral transform still applies: $X = \Phi^{-1}(U)$ where $\Phi^{-1}$ is computed numerically (e.g., `qnorm` in R). This is the basis of all Monte Carlo simulation (Part XVI): every distribution can be generated from uniforms via its quantile function.

### 9.3 Order statistics and extremes: a worked example

For $n$ iid $\mathrm{Uniform}(0,1)$ variables, the expected range is $E[X_{(n)} - X_{(1)}] = (n-1)/(n+1) \to 1$ — the extremes converge to the boundary. The expected $k$-th order statistic is $E[U_{(k)}] = k/(n+1)$. These simple formulas underpin the distribution of sample quantiles, the basis of nonparametric confidence intervals (Part XI) and extreme-value theory (Part XII).

### 9.4 Multivariate normal: a worked example

For $(X, Y) \sim N_2(\mu, \Sigma)$ with correlation $\rho$, the conditional distribution $Y \mid X = x$ is $N(\mu_Y + \rho\sigma_Y(x-\mu_X)/\sigma_X, \sigma_Y^2(1-\rho^2))$ — the basis of regression. The marginal distributions are univariate normal; the joint is determined by the mean vector and covariance matrix. The multivariate normal is closed under linear transformations, marginalization, and conditioning — the properties that make it the default multivariate model (Part VIII).

### 9.5 Mixture and compound distributions

A **mixture distribution** arises when the underlying distribution is itself random: $X \mid \Theta \sim F_\theta$ and $\Theta$ has distribution $G$, giving $P(X \le x) = \int F_\theta(x)\,dG(\theta)$. Mixtures produce heavy tails, multimodality, and overdispersion not present in any component — the basis of mixture models (Chapter 15) and of robust heavy-tailed modeling. A **compound distribution** arises when a random sum of random variables is observed: $S = \sum_{i=1}^N X_i$ with $N$ random — the basis of aggregate claims in insurance and of batch-size models in queueing.

### 9.6 Transformation summary table

| Transformation | Result | Method |
|----------------|--------|--------|
| $Y = aX + b$ ($a>0$) | $F_Y(y) = F_X((y-b)/a)$ | CDF shift/scale |
| $Y = aX + b$ ($a<0$) | $F_Y(y) = 1 - F_X((y-b)/a)$ | CDF with flip |
| $Y = g(X)$ monotone | $f_Y(y) = f_X(g^{-1}(y)) |(g^{-1})'(y)|$ | Jacobian |
| $Y = g(X)$ non-monotone | sum over preimages | multiple branches |
| $Y = F(X)$ continuous | $Y \sim U(0,1)$ | PIT |
| $Y = F^{-1}(U)$ | $Y \sim F$ | inverse transform |
| $(X,Y) \to (U,V)$ multivariate | $f_{U,V} = f_{X,Y} |\det J|$ | Jacobian determinant |

This table summarizes the transformation calculus; each entry is a special case of the pushforward measure — the distribution of $g(X)$ is the image of the distribution of $X$ under $g$.

### 9.7 The empirical process and the bootstrap

The empirical CDF $F_n$ is not just a pointwise estimator — the *process* $\sqrt{n}(F_n(x) - F(x))$ converges weakly to a Brownian bridge (Chapter 11), which is the theoretical foundation of goodness-of-fit tests and of the **bootstrap**: resampling from $F_n$ mimics resampling from $F$ because the empirical process approximates the true process. This connection — between the random-variable machinery of this chapter and the asymptotic theory of later chapters — is what makes nonparametric inference possible without distributional assumptions.

### 9.8 Random vectors: a worked example

For $(X_1, X_2)$ iid $N(0,1)$, the joint density is $f(x_1,x_2) = (2\pi)^{-1}e^{-(x_1^2+x_2^2)/2}$; the transformation to polar coordinates $(R,\Theta)$ has Jacobian $r$, giving $f_{R,\Theta}(r,\theta) = r e^{-r^2/2}/(2\pi)$ on $r>0, \theta \in [0,2\pi)$ — $R$ and $\Theta$ are independent, with $R^2 \sim \chi^2_2$ (exponential) and $\Theta$ uniform. This example illustrates how the Jacobian reveals independence structure invisible in Cartesian coordinates — a recurring theme in multivariate analysis (Part VIII).

## 10. Conclusion

The random variable is the bridge from events to numbers; its distribution — CDF, pmf, pdf, quantile — is the complete description; transformations propagate through Jacobians; order statistics extract extremes; joint distributions decompose into marginals and conditionals; independence is factorization; mixed variables unify the discrete and continuous cases through the CDF. Chapter 8 catalogs the standard distributions; Chapter 9 develops moments and expectation.

## Cross-References

- Chapter 5 (Axiomatic Probability; STAT-02-005) — events, measures
- Chapter 6 (Combinatorial Probability and Conditional Probability; STAT-02-006) — independence, conditioning
- Chapter 8 (Probability Distributions; STAT-02-008) — standard families
- Chapter 9 (Expectation and Moments; STAT-03-009) — moments, MGF/CF
- Chapter 11 (Convergence and Limit Theorems I; STAT-03-011) — convergence in distribution
- Later parts (by topic): multivariate distributions and transformations (Part VIII); order statistics and extremes (Part XII); nonparametric estimation via empirical CDF (Part XI).

## References / Further Reading

- Grimmett, G., & Stirzaker, D. (2001). *Probability and Random Processes* (3rd ed.). Oxford University Press.
- Durrett, R. (2019). *Probability: Theory and Examples* (5th ed.). Cambridge University Press.
- Feller, W. (1968). *An Introduction to Probability Theory and Its Applications*, Vol. 1 (3rd ed.). Wiley.
- Casella, G., & Berger, R. L. (2002). *Statistical Inference* (2nd ed.). Duxbury.
- Billingsley, P. (1995). *Probability and Measure* (3rd ed.). Wiley.
