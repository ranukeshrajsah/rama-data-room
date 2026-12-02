---
domain_id: STAT-25-097
title: Probability Theorem Library I — Axioms, Conditional Probability, Independence, Expectation and Variance
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p25-27-v2
keywords: [Kolmogorov axioms, conditional probability, independence, law of total probability, Bayes theorem, expectation, variance, covariance, moment identities, inequalities]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/25_THEOREM_PROOF_LIBRARY/CH097_PROBABILITY_THEOREMS_AXIOMS_CONDITIONING_EXPECTATION.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Probability Theorem Library I — Axioms, Conditional Probability, Independence, Expectation and Variance

## Abstract

This chapter is the first installment of the probability theorem library: a curated archive of the foundational theorems, identities, and inequalities of probability theory, each stated precisely with its assumptions, accompanied by a proof sketch or full proof, boundary cases, interpretations, and connections to the rest of the corpus. Topics covered are the Kolmogorov axioms and their immediate consequences, conditional probability and Bayes' theorem, (conditional) independence and exchangeability, the laws of total probability and total expectation, and the algebra of expectation, variance, covariance, and higher moments. This is Part XXV's systematic counterpart to the narrative treatments in Parts II–IV; each entry is tagged so that downstream chapters can cite theorem-level facts rather than re-deriving them.

## Keywords

Kolmogorov axioms, conditional probability, independence, law of total probability, Bayes theorem, expectation, variance, covariance, moment identities, inequalities.

## 1. Scope and Notation

Throughout, $(\Omega, \mathcal{F}, P)$ is a probability space: $\Omega$ the sample space, $\mathcal{F}$ a $\sigma$-algebra of events, $P$ a probability measure (countably additive, nonnegative, $P(\Omega)=1$) [ESTABLISHED]. Random variables $X, Y, Z$ are measurable functions $X:\Omega \to \mathbb{R}$ (or $\mathbb{R}^d$); expectations $E[X] = \int_\Omega X\,dP$ are Lebesgue integrals when defined. We write $X \overset{d}{=} Y$ for equality in distribution and $\Rightarrow$ for convergence in distribution. Measurability is assumed wherever integrals appear; Part IV's measure-theoretic chapter (STAT-04) supplies the technical foundation. [ESTABLISHED]

## 2. The Kolmogorov Axioms and Elementary Identities

**Axioms.** $P$ is a function $\mathcal{F} \to [0,1]$ satisfying (K1) $P(A) \ge 0$ for all $A \in \mathcal{F}$; (K2) $P(\Omega) = 1$; (K3) countable additivity: for pairwise disjoint $A_1, A_2, \dots \in \mathcal{F}$, $P(\bigcup_i A_i) = \sum_i P(A_i)$.

**Theorem 2.1 (Complement, monotonicity, inclusion–exclusion).** [ESTABLISHED]
(i) $P(A^c) = 1 - P(A)$. (ii) If $A \subseteq B$ then $P(A) \le P(B)$ and $P(B \setminus A) = P(B) - P(A)$. (iii) For any $A, B$: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$; the general finite version is $P(\bigcup_{i=1}^n A_i) = \sum_i P(A_i) - \sum_{i<j} P(A_i A_j) + \cdots$.

*Proof.* (i): $A \cup A^c = \Omega$ disjointly, so $P(A)+P(A^c)=1$. (ii): $B = A \cup (B\setminus A)$ disjointly. (iii): write $A \cup B = A \cup (B\setminus A)$, then $B = (A\cap B) \cup (B\setminus A)$ disjointly; additivity gives the result. The $n$-event version follows by induction on $n$ using (iii). $\square$

**Theorem 2.2 (Union bound / Boole's inequality).** For any finite or countable collection, $P(\bigcup_i A_i) \le \sum_i P(A_i)$, with equality iff the events are pairwise disjoint (a.e.). This is the single most used bound in applied probability — union bounds underlie Bonferroni corrections in multiple testing (Part VI) and failure-probability budgets in reliability (Part XII).

**Theorem 2.3 (Countable subadditivity consequence).** If $A_n \downarrow \emptyset$ (decreasing to empty), then $P(A_n) \downarrow 0$. Proof: apply countable additivity to the disjoint differences $A_1 \setminus A_2, A_2 \setminus A_3, \dots$. $\square$ This "continuity from above" is what makes limits of probabilities behave.

## 3. Conditional Probability, Independence, and Bayes

**Definition 3.1.** For $P(B) > 0$, the conditional probability is $P(A \mid B) = P(A \cap B)/P(B)$. The triple $(\Omega, \mathcal{F}, P(\cdot \mid B))$ is again a probability space.

**Theorem 3.2 (Multiplication rule).** $P(A_1 \cap \cdots \cap A_n) = \prod_{k=1}^n P(A_k \mid A_1 \cap \cdots \cap A_{k-1})$ whenever the denominators are positive. Direct telescoping of the definition. $\square$

**Definition 3.3 (Independence).** Events $A_1, \dots, A_n$ are (mutually) independent if $P(\bigcap_{i \in I} A_i) = \prod_{i \in I} P(A_i)$ for every subset $I$. Random variables are independent if their generated $\sigma$-algebras are independent. Independence is *not* implied by pairwise independence for $n \ge 3$ — the classic counterexample: toss two fair coins; let $A$ = first coin heads, $B$ = second coin heads, $C$ = the two coins agree. Then $P(A)=P(B)=P(C)=1/2$, all pairwise intersections have probability $1/4$, but $P(A\cap B\cap C) = 1/4 \ne 1/8$. [ESTABLISHED — standard counterexample]

**Definition 3.4 (Conditional independence).** $A$ and $B$ are conditionally independent given $C$ if $P(A \cap B \mid C) = P(A \mid C)P(B \mid C)$ — written $A \perp B \mid C$. Conditional independence does not imply marginal independence and vice versa; the canonical example is $X = Z + \varepsilon_1$, $Y = Z + \varepsilon_2$ with $Z,\varepsilon_i$ independent: marginally $X,Y$ are dependent through $Z$, but conditionally independent given $Z$. This fact is the engine of graphical models (Part XIII/XXVI) and latent-variable reasoning.

**Theorem 3.5 (Law of total probability).** If $\{B_1, B_2, \dots\}$ partitions $\Omega$ (pairwise disjoint, union $\Omega$) with $P(B_j) > 0$, then $P(A) = \sum_j P(A \mid B_j) P(B_j)$. Proof: $A = \bigcup_j (A \cap B_j)$ disjointly; apply additivity and Definition 3.1. $\square$ The uncountable analogue is the *disintegration* formula via regular conditional distributions (Part IV).

**Theorem 3.6 (Bayes' theorem).** With the same partition, $P(B_j \mid A) = P(A \mid B_j)P(B_j) / \sum_k P(A \mid B_k)P(B_k)$ for $P(A)>0$. Proof: substitute Definition 3.1 and Theorem 3.5 into $P(B_j \mid A) = P(A \cap B_j)/P(A)$. $\square$ Bayes' theorem is pure probability — it does not require a Bayesian interpretation of $P$ as belief; the subjective reading (priors/posteriors) is developed in Parts VII and XXIII.

**Exchangeability.** A sequence $X_1, X_2, \dots$ is *exchangeable* if its joint distribution is invariant under finite permutations. De Finetti's theorem (Part IV, measure-theoretic probability) states that infinite exchangeable sequences are mixtures of i.i.d. sequences: there exists a random variable $\Theta$ such that, conditionally on $\Theta$, the $X_i$ are i.i.d. This is the mathematical bridge between subjective probability and empirical frequencies.

## 4. Expectation: Definition and Linear Identities

**Definition 4.1.** For discrete $X$, $E[X] = \sum_x x\, P(X=x)$; for continuous $X$ with density $f$, $E[X] = \int x f(x)\,dx$; in general $E[X] = \int_\Omega X\,dP$ (possibly $+\infty$ for nonnegative $X$). $X$ is *integrable* if $E|X| < \infty$.

**Theorem 4.2 (Linearity of expectation — no independence needed).** If $X, Y$ are integrable, $E[aX + bY] = aE[X] + bE[Y]$ for constants $a,b$. Proof (discrete case; the general case is identical via the integral's linearity): $E[aX+bY] = \sum_{x,y}(ax+by)P(X=x,Y=y) = a\sum_x x\sum_y P(x,y) + b\sum_y y\sum_x P(x,y) = aE[X]+bE[Y]$ by marginalization. $\square$ This is the most powerful elementary fact in probability: expectations add regardless of dependence, which is why $E[\bar X] = \mu$ always while $\mathrm{Var}(\bar X)$ depends on dependence structure.

**Theorem 4.3 (Law of the unconscious statistician).** $E[g(X)] = \sum_x g(x)P(X=x)$ (discrete) or $\int g(x)f(x)dx$ (continuous) — the expectation of a function of $X$ is computed from the distribution of $X$ alone, without constructing $g(X)$ as a random variable on $\Omega$. Proof is Tonelli's theorem applied to $|g(X)|$ then $g(X)$. $\square$

**Theorem 4.4 (Expectation of functions of independent variables).** If $X \perp Y$ then $E[g(X)h(Y)] = E[g(X)]E[h(Y)]$ for integrable $g,h$. Proof: factor the joint pmf/pdf as $f_X(x)f_Y(y)$ and split the double sum/integral (Tonelli justifies the swap). $\square$ The converse fails: uncorrelated does not imply independent, and even $E[XY]=E[X]E[Y]$ for all bounded functions does characterize independence, but the single identity does not.

**Theorem 4.5 (Moments and tail probabilities — Markov).** For $X \ge 0$ and $a > 0$, $P(X \ge a) \le E[X]/a$. Proof: $E[X] = E[X\mathbf{1}_{X\ge a}] + E[X\mathbf{1}_{X<a}] \ge aP(X\ge a)$. $\square$ Markov's inequality is the seed of all exponential tail bounds (Chernoff method, Part III).

## 5. Variance, Covariance, and Correlation

**Definition 5.1.** For integrable $X$ with finite second moment, $\mathrm{Var}(X) = E[(X - E[X])^2] = E[X^2] - (E[X])^2$; $\mathrm{Cov}(X,Y) = E[(X-E[X])(Y-E[Y])] = E[XY] - E[X]E[Y]$; $\mathrm{Corr}(X,Y) = \mathrm{Cov}(X,Y)/\sqrt{\mathrm{Var}(X)\mathrm{Var}(Y)}$ when variances are positive.

**Theorem 5.2 (Variance identities).** (i) $\mathrm{Var}(aX+b) = a^2\mathrm{Var}(X)$. (ii) $ig|\mathrm{Cov}(X,Y)\big| \le \sqrt{\mathrm{Var}(X)\mathrm{Var}(Y)}$ — the Cauchy–Schwarz inequality applied to centered variables; equality iff $X - EX$ and $Y - EY$ are linearly dependent a.s. (iii) $\mathrm{Corr}(X,Y) \in [-1,1]$, with $\pm 1$ iff perfect linear relation a.s. Proof of (ii): apply Cauchy–Schwarz to the inner product $\langle U,V\rangle = E[UV]$ on centered $L^2$ variables; the inner product is positive semidefinite because $E[(U+tV)^2] \ge 0$ for all $t$. $\square$

**Theorem 5.3 (Variance of a sum).** $\mathrm{Var}(X+Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X,Y)$; for $n$ variables, $\mathrm{Var}(\sum_i X_i) = \sum_i \mathrm{Var}(X_i) + \sum_{i\ne j}\mathrm{Cov}(X_i,X_j)$. If the $X_i$ are pairwise uncorrelated (weaker than independent), $\mathrm{Var}(\sum X_i) = \sum \mathrm{Var}(X_i)$. This is the formula that makes the variance of a sample mean depend on dependence: for an i.i.d. sample, $\mathrm{Var}(\bar X_n) = \sigma^2/n$; for a stationary series with autocorrelation, the effective sample size is reduced (Part X).

**Theorem 5.4 (Conditional expectation and total variance).** Let $E[X\mid Y]$ denote the conditional expectation (defined rigorously in Part IV as the $L^2$ projection onto $\sigma(Y)$-measurable functions). Then:
(i) *Tower property:* $E[E[X\mid Y]] = E[X]$.
(ii) *Total variance (law of total variance):* $\mathrm{Var}(X) = E[\mathrm{Var}(X\mid Y)] + \mathrm{Var}(E[X\mid Y])$.
(iii) If $X \perp Y$ then $E[X \mid Y] = E[X]$.
(iv) $E[X \mid Y]$ is the best $L^2$ predictor of $X$ given $Y$: $E[(X - g(Y))^2] \ge E[(X - E[X\mid Y])^2]$ for any measurable $g$.
Proof sketch: (i) and (ii) follow by writing expectations as integrals over the joint distribution and using Fubini/Tonelli; (iv) expands the squared error and uses orthogonality of the residual to $\sigma(Y)$. $\square$ These identities are the algebraic core of hierarchical models, random effects, and the Rao–Blackwell theorem (CH099).

**Theorem 5.5 (Jensen's inequality).** If $\varphi$ is convex and $X$ integrable with $\varphi(X)$ integrable, $\varphi(E[X]) \le E[\varphi(X)]$; strict if $\varphi$ strictly convex and $X$ non-degenerate. Proof: convexity gives $\varphi(x) \ge \varphi(\mu) + \varphi'(\mu)(x-\mu)$ (supporting line); take expectations — the linear term vanishes. $\square$ Consequences: $E|X| \ge |E[X]|$, $(E|X|)^2 \le E[X^2]$, $E[X^2] \ge (E[X])^2$ (variance nonnegative), and $-E[\log X] \ge -\log E[X]$ — the basis of the entropy inequality $E[\log f(X)]$ bounds in information theory (Part XVII).

**Theorem 5.6 (Higher moments and standardized cumulants).** The $k$-th moment is $\mu_k' = E[X^k]$; central moments $\mu_k = E[(X-\mu)^k]$. Skewness $\gamma_1 = \mu_3/\sigma^3$ and kurtosis $\gamma_2 = \mu_4/\sigma^4 - 3$ (excess) summarize asymmetry and tail weight. Moments may not exist for heavy-tailed distributions — the Cauchy distribution has no moments at all; the Pareto has moments only below its tail index. Moment existence conditions are a recurring source of theorem hypotheses throughout Parts III–IV.

## 6. Additional Moment Identities and Factorial Moments

**Definition 6.1.** The *factorial moments* are $E[(X)_k] = E[X(X-1)\cdots(X-k+1)]$ for integer-valued $X$. They arise naturally because falling factorials count ordered $k$-tuples of distinct objects: for an occupancy or sampling problem, $E[(X)_k]/k!$ is the expected number of unordered $k$-subsets contained in $X$. Factorial moments determine the probability generating function $G_X(s) = E[s^X] = \sum_k E[(X)_k](s-1)^k/k!$ and hence the whole distribution when it converges.

**Theorem 6.2 (Variance of a sample mean under dependence — effective sample size).** Let $X_1,\dots,X_n$ be stationary with mean $\mu$, variance $\sigma^2$, and autocorrelations $\rho_k$. Then
$$\mathrm{Var}(\bar X_n) = \frac{\sigma^2}{n}\left[1 + 2\sum_{k=1}^{n-1}\left(1 - \tfrac{k}{n}\right)\rho_k\right].$$
The bracket is the *integrated autocorrelation time*; positive autocorrelation inflates the variance (the effective sample size $n_{\mathrm{eff}} = n / [1 + 2\sum_k \rho_k]$ is smaller than $n$), negative autocorrelation deflates it. This single identity explains why i.i.d.-based standard errors are anti-conservative for positively autocorrelated data — time series, spatial data, clustered surveys (Parts X, XIII) — and it is the quantitative content of "design effects" in survey sampling (Part V). [ESTABLISHED]

**Theorem 6.3 (Efron's identity / Stein-type first-order identity).** If $X$ has density $f$ differentiable with $xf(x) \to 0$ at the boundary, then $E[X g(X)] = \int x g(x) f(x) dx = -\int g(x)\,[x f(x)]' / f(x) \cdot f(x) dx$; integration by parts gives $E[X g(X)] = E[g'(X) + X g(X)(-f'(X)/f(X))]$, i.e., $E[(X - \mu)g(X)] = \sigma^2 E[g'(X)]$ for $\mu=0$, $\sigma^2=1$ standard normal: $E[Xg(X)] = E[g'(X)]$. This is Stein's lemma, the engine of Stein's method for distributional approximation (used in proving CLTs and in modern goodness-of-fit tests). Proof: $\int x g(x)\varphi(x)dx = -\int g(x)\varphi'(x)dx = \int g'(x)\varphi(x)dx$ since $\varphi'(x) = -x\varphi(x)$. $\square$ The identity generalizes: for any density with score function $\rho(x) = f'(x)/f(x)$, $E[(X-\mu)g(X)] = -E[g'(X)/\rho(X) \cdot \ldots]$ — the general Stein characterization underlies zero-bias and size-bias transforms in probability (Barbour, Holst, Janson 1992).

**Worked entry: covariance of order statistics.** For $X_1,\dots,X_n$ i.i.d. with finite variance, the sample mean $\bar X$ and sample variance $S^2 = \frac{1}{n-1}\sum_i (X_i - \bar X)^2$ are uncorrelated (and jointly independent under normality): $\mathrm{Cov}(\bar X, S^2) = 0$ follows from Theorem 5.3 applied to the symmetric third-order structure; independence under normality follows because $\bar X$ and the residuals are jointly normal and uncorrelated. This decomposition — location orthogonal to scale — is why $\bar X$ and $S^2$ can be treated independently in normal-theory inference (Part VI).

**Worked entry: minimum-variance unbiased linear combination.** For estimating $\mu = E[X]$ from $n$ i.i.d. observations, the BLUE under finite second moments is $\bar X$ with variance $\sigma^2/n$, by Gauss–Markov (proved in CH099, Theorem on sufficiency). The Rao–Blackwell and Lehmann–Scheffé theorems then upgrade this to UMVUE status using completeness of $\sum X_i$ in exponential families.

## 6A. Worked Entry: The Second-Moment Method in Action

**Problem (classical).** Show that the probability a random graph $G(n,p)$ is connected tends to 1 when $p = c\log n/n$ with $c > 1$. Proof skeleton: a vertex is isolated with probability $(1-p)^{n-1} \approx n^{-c}$; expected number of isolated vertices $\approx n^{1-c} \to 0$; Markov's inequality gives $P(\text{isolated vertex exists}) \le n^{1-c} \to 0$. This illustrates how Markov + expectation linearity solve problems where full distributions are intractable — the template for the probabilistic method (Part III/IV).

## 7. Boundary Cases and Counterexamples

- **Independence vs uncorrelatedness:** $X \sim N(0,1)$, $Y = X^2$ has $\mathrm{Cov}(X,Y) = E[X^3] - E[X]E[X^2] = 0$ yet $X,Y$ are dependent. Uncorrelatedness is second-order only.
- **$E[XY] = E[X]E[Y]$ without independence:** possible for specific pairs (e.g., symmetric constructions); independence requires the product rule for all (sufficiently rich) functions.
- **Conditional probability undefined:** $P(A\mid B)$ requires $P(B)>0$; regular conditional probabilities resolve the $P(B)=0$ case (Part IV).
- **Infinite expectations:** St. Petersburg-type variables have $E[X] = \infty$; laws like "expectation of sum = sum of expectations" survive for nonnegative variables via Tonelli even when individual expectations are infinite.

## 8. Dependencies and Cross-References

These theorems are prerequisites for nearly everything downstream: conditional expectation underlies martingales (CH098, Part IV); the total variance decomposition underlies random-effects models (CH103); Jensen underlies information inequalities (Part XVII); Markov's inequality seeds Chernoff bounds and concentration inequalities (CH098). Narrative treatment of these topics appears in Part II (CH005–CH013) and Part III (CH014–CH016).

## 9. Conclusion / Synthesis

The Kolmogorov axioms generate, through finite additivity and the definition of conditional probability, an entire calculus of events and random variables. Theorems 2.1–5.6 constitute the working toolkit: complement and union rules for events; total probability and Bayes for conditioning; linearity of expectation as the workhorse identity; variance/covariance algebra for dependence; Jensen and Markov as the first inequalities. Every entry here is [ESTABLISHED] — they are proved in every measure-theoretic probability text (Billingsley 1995; Durrett 2019) — and each is cited by name throughout the corpus.

## Cross-References

- Chapter 5 (Axiomatic Probability; STAT-02-005)
- Chapter 6 (Combinatorial and Conditional Probability; STAT-02-006)
- Chapter 8 (Expectations and Moments; STAT-03-008)
- Chapter 98 (Probability Theorem Library II: Inequalities, Convergence, Limit Theorems; STAT-25-098)
- Chapter 103 (Statistical Model Encyclopedia I; STAT-26-103)

## References / Further Reading

- Billingsley, P. (1995). *Probability and Measure*, 3rd ed. Wiley.
- Durrett, R. (2019). *Probability: Theory and Examples*, 5th ed. Cambridge University Press.
- Kolmogorov, A. N. (1933). *Grundbegriffe der Wahrscheinlichkeitsrechnung*. Springer.
- Feller, W. (1968). *An Introduction to Probability Theory and Its Applications*, Vol. I, 3rd ed. Wiley.
- Durrett, R. (2010). *Probability: Theory and Examples*, 4th ed., §1.5 (conditional expectation).
- Grimmett, G. and Stirzaker, D. (2001). *Probability and Random Processes*, 3rd ed. Oxford University Press.
