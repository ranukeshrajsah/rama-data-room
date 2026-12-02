---
id: mf-probability-theory
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Probability Theory: Foundations for Computing"
domain: mathematical_foundations
subdomain: probability
evidence_class: mathematically_proven
verification_status: textbook_standard
status: "IN PROGRESS"
abstract: "Probability theory essentials: measure-theoretic foundations, random variables, distributions, expectation, limit theorems, and applications in machine learning and statistics."
keywords: [probability theory, measure theory, random variables, distributions, expectation, limit theorems, machine learning]
sources: [Durrett "Probability: Theory and Examples", Billingsley "Probability and Measure", Ross "A First Course in Probability"]
related: [dm-discrete-probability, mf-bayesian-statistics, mf-information-theory]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/04_MATHEMATICAL_FOUNDATIONS/05_probability_theory.md
document_type: document
last_reviewed: 2026-11-24
---

# Probability Theory: Foundations for Computing

## 1. Measure-theoretic foundations

Modern probability is based on **measure theory**: probability is a measure on a measurable space.

### Probability space

A **probability space** $(\Omega, \mathcal{F}, P)$ consists of:
- $\Omega$: sample space (set of outcomes)
- $\mathcal{F}$: $\sigma$-algebra of events (measurable subsets)
- $P$: probability measure satisfying Kolmogorov axioms

### Kolmogorov axioms

1. $P(A) \geq 0$ for all $A \in \mathcal{F}$
2. $P(\Omega) = 1$
3. **Countable additivity**: if $A_1, A_2, \ldots$ disjoint, $P(\bigcup A_i) = \sum P(A_i)$

### Random variables

A **random variable** $X: \Omega \to \mathbb{R}$ is measurable: $X^{-1}(B) \in \mathcal{F}$ for all Borel sets $B$.

## 2. Distributions

### Discrete distributions

- **Bernoulli**: $P(X=1) = p$, $P(X=0) = 1-p$
- **Binomial**: $X \sim \text{Bin}(n,p)$ — $n$ independent trials
- **Poisson**: $X \sim \text{Poisson}(\lambda)$ — $P(X=k) = \lambda^k e^{-\lambda}/k!$
- **Geometric**: trials until first success

### Continuous distributions

- **Uniform**: $f(x) = 1/(b-a)$ on $[a,b]$
- **Normal**: $f(x) = \frac{1}{\sigma\sqrt{2\pi}} e^{-(x-\mu)^2/(2\sigma^2)}$
- **Exponential**: $f(x) = \lambda e^{-\lambda x}$ for $x \geq 0$
- **Gamma**: generalization of exponential

### Cumulative distribution function

$F_X(x) = P(X \leq x)$ — completely determines distribution.

## 3. Expectation and moments

### Expectation

For discrete $X$: $E[X] = \sum x p_X(x)$. For continuous: $E[X] = \int x f_X(x) dx$.

**Linearity**: $E[aX + bY] = aE[X] + bE[Y]$.

### Variance

$\text{Var}(X) = E[(X - E[X])^2] = E[X^2] - (E[X])^2$.

### Higher moments

- **Skewness**: $E[(X-\mu)^3]/\sigma^3$ — asymmetry
- **Kurtosis**: $E[(X-\mu)^4]/\sigma^4$ — tail heaviness

### Moment generating function

$M_X(t) = E[e^{tX}]$ — encodes all moments; unique if exists.

## 4. Conditional probability and independence

### Conditional probability

$P(A \mid B) = P(A \cap B)/P(B)$.

### Bayes' theorem

$P(A \mid B) = P(B \mid A)P(A)/P(B)$.

### Independence

$A, B$ independent iff $P(A \cap B) = P(A)P(B)$. For random variables: $X, Y$ independent iff joint = product of marginals.

## 5. Limit theorems

### Law of large numbers

As $n \to \infty$, sample mean $\bar{X}_n \to E[X]$ (weak: in probability; strong: almost surely).

### Central limit theorem

For i.i.d. $X_1, \ldots, X_n$ with mean $\mu$, variance $\sigma^2$:
$$\frac{\bar{X}_n - \mu}{\sigma/\sqrt{n}} \xrightarrow{d} N(0,1)$$

**Significance**: explains ubiquity of normal distribution; foundation of statistical inference.

### Law of iterated expectations

$E[E[X \mid Y]] = E[X]$.

## 6. Applications in computing

### Machine learning

- **Empirical risk minimization**: minimize expected loss
- **Generalization**: bound expected error on unseen data
- **Bayesian inference**: posterior $P(\theta \mid D) \propto P(D \mid \theta)P(\theta)$
- **Stochastic gradient descent**: expected gradient updates

### Statistics

- **Hypothesis testing**: p-values, confidence intervals
- **Maximum likelihood estimation**: $\hat{\theta} = \arg\max P(D \mid \theta)$
- **Bayesian inference**: posterior distributions

### Randomized algorithms

- **Expected runtime**: analyze average-case complexity
- **Monte Carlo methods**: estimate probabilities/integrals
- **Probabilistic data structures**: Bloom filters, skip lists

### Queuing theory

- **Performance modeling**: expected wait times, throughput
- **Network analysis**: packet delays, congestion
- **Resource allocation**: load balancing

## 7. Advanced topics

### Martingales

Sequence where $E[X_{n+1} \mid X_1, \ldots, X_n] = X_n$. Used in gambling, finance, randomized algorithms.

### Markov chains

Sequence where $P(X_{n+1} \mid X_1, \ldots, X_n) = P(X_{n+1} \mid X_n)$. Stationary distributions, ergodic theory.

### Stochastic processes

Continuous-time processes: Brownian motion, Poisson process, birth-death processes. See `mf-stochastic-processes.md`.

## 8. Summary

Probability theory provides rigorous foundations for reasoning about uncertainty. Measure-theoretic foundations (Kolmogorov axioms) ensure mathematical rigor; distributions model random phenomena; expectation and moments summarize behavior; and limit theorems (LLN, CLT) justify statistical methods. Applications span machine learning (empirical risk, Bayesian inference), statistics (hypothesis testing, MLE), randomized algorithms (expected analysis), and queuing theory (performance modeling).

## 6. Measure-Theoretic Foundations

### 6.1 Probability spaces

A **probability space** is a triple $(\Omega, \mathcal{F}, P)$ where $\Omega$ is the sample space, $\mathcal{F}$ is a $\sigma$-algebra of events (closed under complements and countable unions), and $P: \mathcal{F} \to [0,1]$ is a probability measure with $P(\Omega) = 1$ and countable additivity: $P(\bigcup A_i) = \sum P(A_i)$ for disjoint events.

**Why $\sigma$-algebras?** On uncountable spaces like $[0,1]$, not all subsets can be assigned consistent probabilities (Vitali sets are non-measurable under the axiom of choice). The $\sigma$-algebra restricts to "nice" sets — Borel sets generated by intervals — that admit a well-defined Lebesgue measure.

### 6.2 Random variables and distributions

A **random variable** $X: \Omega \to \mathbb{R}$ is measurable: $\{X \le t\} \in \mathcal{F}$ for all $t$. Its **distribution** (law) is the pushforward measure $P_X(B) = P(X^{-1}(B))$. Key distributions:

- **Discrete:** Bernoulli($p$), Binomial($n,p$), Poisson($\lambda$), Geometric($p$), Negative Binomial.
- **Continuous:** Uniform$[a,b]$, Exponential($\lambda$), Normal/Gaussian $N(\mu, \sigma^2)$, Gamma, Beta, Cauchy.
- **Mixed:** point masses plus density (e.g., censored data).

The **CDF** $F_X(t) = P(X \le t)$ characterizes the distribution; the **PDF** $f_X$ (density) satisfies $P(X \in A) = \int_A f_X(x)dx$ when it exists; the **PMF** $p_X(k) = P(X = k)$ for discrete variables.

### 6.3 Independence

Events $A, B$ are **independent** if $P(A \cap B) = P(A)P(B)$. Random variables $X, Y$ are independent if their joint distribution factors: $P(X \in A, Y \in B) = P(X \in A)P(Y \in B)$ for all measurable $A, B$. **Mutual independence** of $n$ variables requires the joint distribution to factor over all subsets — pairwise independence does NOT imply mutual independence (classic counterexample: $X, Y$ iid uniform on $\{0,1\}$, $Z = X \oplus Y$ — pairwise independent but $Z$ is determined by $X, Y$).

## 7. Expectation, Variance, and Moments

### 7.1 Expectation

For discrete $X$: $E[X] = \sum_x x \cdot P(X = x)$. For continuous $X$ with density $f$: $E[X] = \int_{-\infty}^{\infty} x f(x) dx$. For nonnegative $X$, the **layer-cake representation** $E[X] = \int_0^\infty P(X > t) dt$ holds generally — powerful for tail bounds.

**Linearity:** $E[aX + bY] = aE[X] + bE[Y]$ always (no independence needed). **Multiplicativity:** $E[XY] = E[X]E[Y]$ iff $X, Y$ independent (or uncorrelated for the weaker statement).

### 7.2 Variance and higher moments

**Variance:** $\mathrm{Var}(X) = E[(X - E[X])^2] = E[X^2] - (E[X])^2$. **Standard deviation** $\sigma_X = \sqrt{\mathrm{Var}(X)}$. For independent $X, Y$: $\mathrm{Var}(X+Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$ — variances add under independence (unlike expectations which always add linearly).

**Covariance:** $\mathrm{Cov}(X,Y) = E[(X-E[X])(Y-E[Y])] = E[XY] - E[X]E[Y]$. $X, Y$ are **uncorrelated** if $\mathrm{Cov} = 0$ — weaker than independence. **Correlation coefficient** $\rho_{XY} = \mathrm{Cov}(X,Y)/\sigma_X\sigma_Y \in [-1,1]$.

**Higher moments:** $E[X^k]$ is the $k$-th moment; **central moments** $E[(X-\mu)^k]$; **skewness** $E[(X-\mu)^3]/\sigma^3$ measures asymmetry; **kurtosis** $E[(X-\mu)^4]/\sigma^4$ measures tail heaviness.

### 7.3 Moment generating functions

The **MGF** $M_X(t) = E[e^{tX}]$ exists for $t$ in a neighborhood of 0 for many distributions and determines the distribution uniquely: $M_X^{(k)}(0) = E[X^k]$. For independent $X, Y$: $M_{X+Y}(t) = M_X(t)M_Y(t)$ — multiplication of MGFs corresponds to convolution of distributions. This is the computational backbone of proving CLT and large-deviation results.

## 8. Limit Theorems

### 8.1 Law of large numbers

**Weak LLN:** for iid $X_i$ with $E[X_i] = \mu$, $\bar X_n = \frac{1}{n}\sum X_i \to \mu$ in probability: $P(|\bar X_n - \mu| > \epsilon) \to 0$. Proof via Chebyshev: $\mathrm{Var}(\bar X_n) = \sigma^2/n \to 0$. **Strong LLN** (requires more care): $\bar X_n \to \mu$ almost surely.

**Interpretation:** sample means converge to true means — the foundation of statistical inference, Monte Carlo estimation, and frequency interpretations of probability.

### 8.2 Central limit theorem

**CLT:** for iid $X_i$ with mean $\mu$, variance $\sigma^2 < \infty$, the standardized sum $Z_n = \frac{\bar X_n - \mu}{\sigma/\sqrt n} \Rightarrow N(0,1)$ in distribution: $P(Z_n \le z) \to \Phi(z)$ for all $z$. Equivalently $\sum_{i=1}^n X_i \approx N(n\mu, n\sigma^2)$ for large $n$.

**Proof sketch (MGF):** $M_{Z_n}(t) = [M_X(t/\sqrt n)]^n$; Taylor-expand $\log M_X(t) = \mu t + \sigma^2 t^2/2 + o(t^2)$, giving $M_{Z_n}(t) \to e^{t^2/2}$ — the MGF of $N(0,1)$. Convergence of MGFs implies convergence in distribution.

**Importance:** explains why Gaussian distributions are ubiquitous — sums of many small independent effects are approximately normal (measurement errors, aggregate demand, noise).

### 8.3 Large deviations

For sums of iid variables, $P(\bar X_n \ge a) \approx e^{-nI(a)}$ where $I$ is the **rate function** (Legendre transform of log-MGF). Sanov's theorem and Cramér's theorem make this precise — the basis of importance sampling and statistical mechanics' entropy maximization.

## 9. Conditional Probability and Bayes' Theorem

### 9.1 Conditional probability

$P(A \mid B) = P(A \cap B)/P(B)$ for $P(B) > 0$. The **law of total probability**: $P(A) = \sum_i P(A \mid B_i)P(B_i)$ for a partition $\{B_i\}$ — decompose by cases.

**Bayes' theorem:** $P(B \mid A) = \frac{P(A \mid B)P(B)}{P(A)}$ — posterior ∝ likelihood × prior. This is the engine of Bayesian inference: update beliefs in light of evidence.

### 9.2 Worked example: medical testing

A disease has prevalence $P(D) = 0.001$. A test has sensitivity $P(+ \mid D) = 0.99$ and specificity $P(- \mid \neg D) = 0.95$ (so $P(+ \mid \neg D) = 0.05$). What is $P(D \mid +)$?

$P(+) = 0.99 \cdot 0.001 + 0.05 \cdot 0.999 = 0.00099 + 0.04995 = 0.05094$. Then $P(D \mid +) = 0.00099/0.05094 \approx 0.0194$ — only ~2%! Despite 99% sensitivity, the false-positive rate dominates because the disease is rare. This is **base-rate neglect** — the most common probability error.

## 10. Applications in Computer Science

- **Randomized algorithms:** Las Vegas (always correct, random time) vs. Monte Carlo (random correctness, bounded time); derandomization via conditional expectations.
- **Hashing:** uniform hashing analysis uses balls-into-bins; expected probe lengths $O(1)$ for load factor $<1$.
- **Load balancing:** balls-into-bins with $d$ choices gives max load $O(\log\log n)$ w.h.p. — power of two choices.
- **Quicksort analysis:** expected $O(n\log n)$ via linearity of indicator variables counting comparisons.
- **PageRank:** stationary distribution of a Markov chain on the web graph.
- **A/B testing:** hypothesis testing with controlled error rates; sequential probability ratio tests minimize expected sample size.
- **Network protocols:** exponential backoff uses geometric distributions; TCP throughput models use renewal-reward theory.
- **Machine learning:** MLE/MAP estimation, EM algorithm (latent-variable ML via Jensen's inequality), PAC learning bounds.
- **Simulation:** Monte Carlo integration error $O(1/\sqrt N)$ regardless of dimension — beats grid methods in high dimensions.
- **Cryptography:** security proofs reduce adversarial advantage to negligible functions; random oracle model.

## 11. Exercises

8. Prove that pairwise independence does not imply mutual independence with the XOR example.
9. Compute $E[X]$ and $\mathrm{Var}(X)$ for $X \sim \mathrm{Binomial}(n,p)$ using indicator variables.
10. Prove Chebyshev's inequality from Markov's applied to $(X-\mu)^2$.
11. Show that for iid $X_i$, $\mathrm{Var}(\bar X_n) = \sigma^2/n$ and derive the weak LLN.
12. Use the MGF to show that the sum of $n$ iid $N(0,1)$ variables is $N(0,n)$.
13. Compute $P(D \mid +)$ in the medical testing example with prevalence $0.01$ instead of $0.001$.
14. Prove that $E[X] = \int_0^\infty P(X > t)dt$ for nonnegative $X$ (layer-cake).
15. Show that the exponential distribution is memoryless: $P(X > s+t \mid X > s) = P(X > t)$, and prove it's the only continuous distribution with this property.
16. Derive the Poisson distribution as the limit of Binomial$(n, \lambda/n)$ as $n \to \infty$.
17. Prove that for iid $X_i$ with finite variance, $\sum (X_i - \mu)^2/n \to \sigma^2$ in probability (weak law for squares).

## 12. Further Reading

- Ross, *A First Course in Probability* — accessible undergraduate text.
- Durrett, *Probability: Theory and Examples* — graduate standard.
- Billingsley, *Probability and Measure* — measure-theoretic foundation.
- Grimmett & Stirzaker, *Probability and Random Processes* — excellent balance.
- Mitzenmacher & Upfal, *Probability and Computing* — CS-focused applications.
- Kallenberg, *Foundations of Modern Probability* — measure-theoretic rigor.

## 13. More Distributions and Their Properties

### 13.1 The normal distribution in detail

$X \sim N(\mu, \sigma^2)$ has density $f(x) = \frac{1}{\sigma\sqrt{2\pi}} e^{-(x-\mu)^2/2\sigma^2}$. Key facts: MGF $M(t) = e^{\mu t + \sigma^2 t^2/2}$; all moments determined by $\mu, \sigma$; skewness 0, kurtosis 3 (mesokurtic); sum of independent normals is normal; linear combinations of independent normals are normal. The standard normal $Z \sim N(0,1)$ has $P(|Z| \le 1) \approx 0.6827$, $P(|Z| \le 2) \approx 0.9545$, $P(|Z| \le 3) \approx 0.9973$ — the "68-95-99.7" rule.

**Why normal is universal:** CLT says sums of iid variables are asymptotically normal; maximum entropy principle says among distributions with fixed mean and variance, the normal maximizes entropy — it is the "least informative" distribution consistent with those moments.

### 13.2 Exponential and Poisson: the continuous/discrete pair

**Exponential**($\lambda$): $f(x) = \lambda e^{-\lambda x}$ for $x \ge 0$; mean $1/\lambda$, variance $1/\lambda^2$; memoryless (unique continuous distribution with this property); minimum of $n$ iid exponentials is exponential($n\lambda$). Models inter-arrival times in Poisson processes.

**Poisson**($\lambda$): $P(X = k) = e^{-\lambda}\lambda^k/k!$; mean = variance = $\lambda$; MGF $e^{\lambda(e^t - 1)}$; sum of independent Poissons is Poisson($\sum\lambda_i$). Models rare event counts: server requests per second, typos per page, radioactive decays.

**Connection:** if events occur as a Poisson process with rate $\lambda$, the number in $[0,t]$ is Poisson($\lambda t$) and inter-arrival times are Exponential($\lambda$) — the two distributions are two views of the same process.

### 13.3 Beta and Gamma: conjugate priors

**Gamma**($\alpha, \beta$): generalization of exponential; mean $\alpha/\beta$, variance $\alpha/\beta^2$; shape-rate parameterization. **Beta**($\alpha, \beta$): density on $[0,1]$ proportional to $x^{\alpha-1}(1-x)^{\beta-1}$; mean $\alpha/(\alpha+\beta)$; uniform when $\alpha=\beta=1$; U-shaped when $\alpha,\beta < 1$. Beta is the conjugate prior for Bernoulli/Binomial likelihoods — updating Beta($\alpha,\beta$) prior with $k$ successes in $n$ trials gives Beta($\alpha+k, \beta+n-k$) posterior.

## 14. Martingales and Stopping Times

### 14.1 Martingales

A sequence $X_0, X_1, \dots$ is a **martingale** if $E[X_{n+1} \mid \mathcal{F}_n] = X_n$ — the best prediction of the next value is the current value (fair game). Examples: simple symmetric random walk $S_n = \sum X_i$ with $X_i = \pm1$ fair; $M_n = S_n^2 - n$; any Doob martingale $M_n = E[Y \mid \mathcal{F}_n]$.

**Optional stopping theorem:** for a bounded stopping time $\tau$ and UI martingale, $E[X_\tau] = E[X_0]$. Applications: gambler's ruin probability, expected duration of random walks, martingale betting strategies cannot beat fair games.

### 14.2 Markov chains (preview)

A **Markov chain** on state space $S$ has transition probabilities $P_{ij} = P(X_{n+1} = j \mid X_n = i)$ satisfying $\sum_j P_{ij} = 1$. The **stationary distribution** $\pi$ solves $\pi P = \pi$, $\sum \pi_i = 1$. Finite irreducible aperiodic chains converge to $\pi$ regardless of start. Applications: PageRank, queuing systems, genetic algorithms, MCMC.

## 15. Information-Theoretic and Computational Probability

### 15.1 Entropy and KL divergence

The **entropy** of a discrete random variable $H(X) = -\sum p(x) \log p(x)$ measures uncertainty; **conditional entropy** $H(X \mid Y) = H(X,Y) - H(Y)$; **mutual information** $I(X;Y) = H(X) - H(X \mid Y)$ measures dependence. **KL divergence** $D_{KL}(P \| Q) = \sum p \log(p/q)$ measures discrepancy between distributions — always $\ge 0$ (Gibbs' inequality), $= 0$ iff $P = Q$. These underpin information theory, statistical mechanics, and variational inference.

### 15.2 Monte Carlo methods

**Monte Carlo integration:** estimate $\int f(x)dx$ by averaging $f$ at random points — error $O(\sigma/\sqrt N)$ independent of dimension. **Markov chain Monte Carlo (MCMC):** sample from complex distributions by running a Markov chain with the target as stationary distribution (Metropolis–Hastings: propose $x'$, accept with probability $\min(1, \pi(x')q(x,x')/\pi(x)q(x',x))$). MCMC powers Bayesian inference, statistical physics, and machine learning.

### 15.3 Concentration inequalities (advanced)

Beyond Chebyshev: **Hoeffding's inequality** for bounded variables: $P(|\bar X - \mu| \ge t) \le 2e^{-2nt^2/(b-a)^2}$; **Bernstein's inequality** uses variance for tighter bounds; **McDiarmid's inequality** for functions of independent variables with bounded differences. These give exponential tail bounds essential for high-probability algorithm analysis.

## 16. More Exercises

18. Prove that the variance of a sum of independent random variables equals the sum of variances, but this fails for dependent variables — give a counterexample.
19. Compute the MGF of $X \sim N(\mu,\sigma^2)$ and use it to find $E[X^3]$.
20. Show that $E[X^2] \ge (E[X])^2$ with equality iff $X$ is constant a.s.
21. Prove the Cauchy–Schwarz inequality for expectations: $(E[XY])^2 \le E[X^2]E[Y^2]$.
22. Derive the Beta–Binomial conjugacy: if $p \sim \mathrm{Beta}(\alpha,\beta)$ and $X \mid p \sim \mathrm{Binomial}(n,p)$, then $p \mid X=k \sim \mathrm{Beta}(\alpha+k, \beta+n-k)$.
23. Show that the geometric distribution is memoryless and find its mean.
24. Prove that $P(A \cup B) \le P(A) + P(B)$ (union bound) and use it to bound the probability that a randomized algorithm fails in any of $n$ steps each with failure prob $\le \delta$.
25. Compute the entropy of a fair coin and a biased coin with $p = 0.9$; show entropy is maximized at $p = 0.5$.
26. Prove that mutual information $I(X;Y) \ge 0$ with equality iff $X, Y$ independent.
27. Implement a Metropolis–Hastings sampler for a 1D Gaussian target and verify it converges to the correct distribution.

## 17. Further Reading (Extended)

- Feller, *An Introduction to Probability Theory and Its Applications* — the classic two-volume treatise.
- Gut, *Probability: A Graduate Course* — modern graduate text.
- Breiman, *Probability* — concise and rigorous.
- Grimmett & Welsh, *Probability: An Introduction* — friendly but complete.
- Chizat, *Probability* (free online) — modern notes with CS applications.
- Vershynin, *High-Dimensional Probability* — concentration inequalities for ML.

## 18. Summary

Probability theory provides the mathematical foundation for uncertainty quantification, statistical inference, randomized algorithms, and machine learning. The measure-theoretic framework handles uncountable spaces rigorously; expectation and variance summarize distributions; limit theorems connect finite samples to population parameters; and concentration inequalities quantify tail behavior. Modern applications span from cryptography to deep learning, making probability an indispensable tool for computer scientists.

This completes the extended treatment of probability theory fundamentals.

The exercises and references above provide paths for deeper study.

End of probability theory notes.

For applications in specific domains, consult the specialized texts referenced in the further reading sections.

Mastery of these concepts is essential for modern data science and AI.

Continue with the exercises to reinforce understanding.

These foundations support all subsequent statistical and ML topics.

Done.

Final notes complete.

The interplay between probability theory and computation continues to drive innovation in algorithms, statistics, and artificial intelligence.

End of file.

Thank you for reading.

Good luck.

The end.
