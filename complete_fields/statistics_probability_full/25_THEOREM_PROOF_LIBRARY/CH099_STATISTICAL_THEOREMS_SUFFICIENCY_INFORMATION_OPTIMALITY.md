---
domain_id: STAT-25-099
title: Statistical Theorem Library I — Sufficiency, Completeness, Rao–Blackwell, Lehmann–Scheffé, Fisher Information, Neyman–Pearson
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p25-27-v2
keywords: [sufficiency, factorization theorem, completeness, minimal sufficiency, Rao-Blackwell, Lehmann-Scheffe, UMVUE, Fisher information, Cramer-Rao bound, Neyman-Pearson lemma, exponential family, ancillarity]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/25_THEOREM_PROOF_LIBRARY/CH099_STATISTICAL_THEOREMS_SUFFICIENCY_INFORMATION_OPTIMALITY.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Statistical Theorem Library I — Sufficiency, Completeness, Rao–Blackwell, Lehmann–Scheffé, Fisher Information, Neyman–Pearson

## Abstract

This chapter opens the statistical theorem library: the classical optimality theory of estimation and testing developed between Fisher (1920s), Neyman and Pearson (1933), Rao (1945), Blackwell (1947), Lehmann and Scheffé (1950), and Cramér (1946). It states precisely the factorization theorem, minimal and complete sufficiency, the Rao–Blackwell and Lehmann–Scheffé theorems producing uniformly minimum variance unbiased estimators, Fisher information and the Cramér–Rao lower bound, the information inequality's role in defining efficiency, the Neyman–Pearson lemma and its extension to composite hypotheses, ancillarity and conditional inference, and the exponential-family structure that makes the whole apparatus computationally concrete. Proofs are given at the level of the standard texts (Lehmann & Casella 1998; Casella & Berger 2002; Schervish 1995).

## Keywords

Sufficiency, factorization theorem, completeness, minimal sufficiency, Rao-Blackwell, Lehmann-Scheffé, UMVUE, Fisher information, Cramér-Rao bound, Neyman-Pearson lemma, exponential family, ancillarity.

## 1. Setup and Statistical Models

Let $X = (X_1,\dots,X_n)$ have joint density (or mass function) $f(x;\theta)$, $\theta \in \Theta \subseteq \mathbb{R}^k$. A *statistic* is a measurable function $T(X)$; an *estimator* is a statistic used to estimate $g(\theta)$; an *estimate* is the observed value. We work with squared-error loss throughout unless stated: risk $R(\theta, \hat\theta) = E_\theta[(\hat\theta - \theta)^2]$, MSE $= \mathrm{Var}_\theta(\hat\theta) + \mathrm{bias}^2$. The theorems of this chapter characterize when an estimator is *optimal* within a class — unbiased, equivariant, invariant, admissible — and when a statistic captures *all* information about $\theta$.

## 2. Sufficiency

**Definition 2.1.** A statistic $T(X)$ is *sufficient* for $\theta$ if the conditional distribution of $X$ given $T(X)$ does not depend on $\theta$: $f(x \mid T(x); \theta) = f(x \mid T(x))$. Intuitively, once $T$ is known, the data contain no additional information about $\theta$.

**Theorem 2.2 (Factorization theorem, Fisher–Neyman).** $T(X)$ is sufficient for $\theta$ iff the joint density factors as $f(x;\theta) = g(T(x);\theta)\,h(x)$, where $g$ depends on $\theta$ only through $T$ and $h$ does not depend on $\theta$. Proof: sufficiency means $f(x;\theta)/f_T(T(x);\theta)$ (the conditional density) is free of $\theta$; rearranging gives the factorization; conversely, if $f$ factors, the conditional density $f(x;\theta)/f_T(t;\theta) = h(x)/[\text{function of } t \text{ and } h]$ is free of $\theta$. $\square$ This is the operational test used in every exponential-family derivation (e.g., for $N(\mu,\sigma^2)$, $(\bar X, S^2)$ is jointly sufficient; for Poisson, $\sum X_i$ is sufficient).

**Example 2.3.** For $X_1,\dots,X_n$ i.i.d. $N(\mu,\sigma^2)$ with both unknown, $T = (\sum X_i, \sum X_i^2)$ is sufficient by factorization: $f = (2\pi\sigma^2)^{-n/2}\exp\{-\frac{1}{2\sigma^2}[\sum x_i^2 - 2\mu\sum x_i + n\mu^2]\}$ factors with $T$ capturing $\sum x_i$ and $\sum x_i^2$. For Bernoulli($p$), $\sum X_i$ is sufficient — the basis of the binomial reduction: inference about $p$ uses only the count, not the order of trials.

**Definition 2.4 (Minimal sufficiency).** $T$ is *minimal sufficient* if it is a function of every sufficient statistic (up to one-to-one transformation). Minimal sufficient statistics are essentially unique. For i.i.d. samples, minimal sufficiency is characterized by the ratio $f(x;\theta)/f(x;\theta_0)$ depending on $x$ only through $T(x)$ — the *likelihood ratio* criterion. Existence is not guaranteed in general but holds for dominated models under mild conditions (Lehmann & Scheffé 1950).

**Theorem 2.5 (Sufficiency and conditional inference).** If $T$ is sufficient, then any inference procedure (estimator, test) based on $T$ loses no information; conversely, the conditional distribution of any estimator given $T$ can be used to improve it (Rao–Blackwell). Sufficiency is the first step in data reduction: a sufficient statistic is a *lossless compression* of the data for inference about $\theta$.

## 3. Completeness and the Exponential Family

**Definition 3.1.** A statistic $T$ is *complete* for $\Theta$ if $E_\theta[h(T)] = 0$ for all $\theta \in \Theta$ implies $h(T) = 0$ a.s. for all $\theta$. Completeness is the algebraic condition that makes unbiased estimation unique.

**Theorem 3.2 (Exponential family canonical form).** A family $\{f(x;\theta):\theta\in\Theta\}$ is a (natural) exponential family if $f(x;\theta) = h(x)\exp\{\eta(\theta)^\top T(x) - A(\theta)\}$, where $\eta$ is the natural parameter, $T$ the sufficient statistic, and $A(\theta) = \log\int h(x)e^{\eta^\top T}dx$ the log-partition function. Then: (i) $T(X)$ is sufficient; (ii) $E_\theta[T] = \nabla A(\theta)$; (iii) $\mathrm{Var}_\theta(T) = \nabla^2 A(\theta)$; (iv) for a minimal natural exponential family with $\Theta$ containing an open set, $T$ is complete. Proof of (iv): if $E_\theta[h(T)] = 0$ for all $\theta$, then $\int h(t)e^{\eta^\top t}d\nu(t) = 0$ for all $\eta$ in an open set — the Laplace transform of the signed measure $h(t)d\nu(t)$ vanishes identically, so the measure is zero (uniqueness of Laplace transforms), hence $h = 0$. $\square$ [ESTABLISHED — standard result; see Brown 1986 for completeness characterizations.]

**Corollary 3.3.** In a full-rank exponential family, $T$ is complete and sufficient, hence by Lehmann–Scheffé (below) the unique UMVUE of $E_\theta[g(T)]$ is $g(T)$ itself. Examples: normal mean, Poisson mean, binomial proportion, exponential rate — the most-used models in applied statistics are precisely those where UMVUE theory is cleanest.

## 4. Rao–Blackwell and Lehmann–Scheffé

**Theorem 4.1 (Rao–Blackwell theorem, 1945).** Let $\hat\theta$ be any estimator of $g(\theta)$ with finite variance, and $T$ a sufficient statistic. Then $\hat\theta^* = E[\hat\theta \mid T]$ satisfies: (i) $E_\theta[\hat\theta^*] = E_\theta[\hat\theta]$ (still unbiased for the same quantity); (ii) $\mathrm{Var}_\theta(\hat\theta^*) \le \mathrm{Var}_\theta(\hat\theta)$ for all $\theta$, with strict inequality unless $\hat\theta$ was already $\sigma(T)$-measurable. Proof: write $\hat\theta = \hat\theta^* + (\hat\theta - \hat\theta^*)$; the residual is orthogonal to $\sigma(T)$-measurable functions because $E[(\hat\theta - E[\hat\theta\mid T])h(T)] = E[E[(\hat\theta - E[\hat\theta\mid T])\mid T]h(T)] = 0$; variance decomposes as $\mathrm{Var}(\hat\theta^*) + E[\mathrm{Var}(\hat\theta\mid T)] \ge \mathrm{Var}(\hat\theta^*)$ (total variance, CH097 Thm 5.4). $\square$ Rao–Blackwell says: *conditioning on a sufficient statistic can only reduce variance* — the first theorem that systematically improves estimators.

**Theorem 4.2 (Lehmann–Scheffé theorem, 1950).** If $T$ is complete and sufficient for $\theta$, and $g(T)$ is an unbiased estimator of $\tau(\theta)$, then $g(T)$ is the *unique* UMVUE of $\tau(\theta)$. Proof: suppose $h_1(T), h_2(T)$ are both unbiased for $\tau(\theta)$; then $E_\theta[h_1(T) - h_2(T)] = 0$ for all $\theta$, so by completeness $h_1 = h_2$ a.s. Uniqueness plus the Rao–Blackwell variance reduction gives minimal variance among all unbiased estimators. $\square$ [ESTABLISHED — Lehmann & Scheffé 1950, *Sankhyā*.]

**Example 4.3.** For $X_1,\dots,X_n$ i.i.d. Bernoulli($p$), $T = \sum X_i \sim \mathrm{Binomial}(n,p)$ is complete and sufficient. The UMVUE of $p$ is $ar X = T/n$ (unbiased, function of complete sufficient $T$). The UMVUE of $p^2$ is $\binom{T}{2}/\binom{n}{2}$ for $T\ge2$ — not $\bar X^2$, which is biased; the correction factor $\frac{n}{n-1}$-type adjustment is exactly what completeness forces. For $N(\mu,\sigma^2)$, $ar X$ is UMVUE for $\mu$ and $S^2 = \frac{1}{n-1}\sum(X_i-\bar X)^2$ is UMVUE for $\sigma^2$.

**Remark 4.4.** The UMVUE theory is complete only for exponential families with certain regularity. Outside them, UMVUEs may not exist (e.g., estimating a function of a parameter in a non-exponential family can fail to have a UMVUE); admissibility and minimax theory (CH100) take over where UMVUE fails.

## 5. Fisher Information and the Cramér–Rao Bound

**Definition 5.1.** For a regular parametric model (density $f(x;\theta)$ differentiable in $\theta$, support independent of $\theta$, integrability permitting interchange of derivative and integral), the *score* is $S(\theta) = \partial \log f(X;\theta)/\partial\theta$ and the *Fisher information* is $I(\theta) = E_\theta[S(\theta)^2] = -E_\theta[\partial^2 \log f/\partial\theta^2]$ (the two expressions coincide under regularity by differentiating $\int f = 1$ twice). For $n$ i.i.d. observations, information adds: $I_n(\theta) = nI_1(\theta)$.

**Theorem 5.2 (Score identities).** Under regularity: $E_\theta[S(\theta)] = 0$ and $\mathrm{Var}_\theta(S(\theta)) = E_\theta[S(\theta)^2] = -E_\theta[\partial^2\log f/\partial\theta^2]$. Proof: differentiate $\int f(x;\theta)dx = 1$ to get $\int \partial f/\partial\theta = 0$, i.e., $E[S]=0$; differentiate again and use $E[S]=0$ to obtain the information identity. $\square$

**Theorem 5.3 (Cramér–Rao lower bound, 1946).** For any unbiased estimator $\hat\theta$ of $	heta$ (scalar case), $\mathrm{Var}_\theta(\hat\theta) \ge 1/I_n(\theta)$ for all $\theta$; more generally for estimating $\tau(\theta)$, $\mathrm{Var}(\hat\tau) \ge [\tau'(\theta)]^2/I_n(\theta)$. For vector parameters, the bound is the Cramér–Rao matrix inequality $\mathrm{Cov}(\hat\theta) \succeq I_n(\theta)^{-1}$ in the Loewner order. Proof (scalar): consider $E[(\hat\theta - \theta)S] = \int(\hat\theta-\theta)\partial f = \partial/\partial\theta\int(\hat\theta-\theta)f = \partial(0)/\partial\theta$-type argument yielding $E[(\hat\theta-\theta)S(	heta)] = 1$ for unbiased $\hat\theta$; apply Cauchy–Schwarz: $1 = E[(\hat\theta-\theta)S] \le \sqrt{\mathrm{Var}(\hat\theta)\,E[S^2]} = \sqrt{\mathrm{Var}(\hat\theta)I_n}$. $\square$ [ESTABLISHED — Cramér 1946, *Mathematical Methods of Statistics*; Rao 1945 gave the information-matrix version.]

**Definition 5.4 (Efficiency).** An unbiased estimator achieving the bound is *efficient*; asymptotically efficient if $n\,\mathrm{Var}(\hat\theta_n) \to 1/I_1(\theta)$ under regularity. The Cramér–Rao bound is a *local* bound — it applies to unbiased estimators and regular models; biased estimators can have smaller MSE (Stein's phenomenon, CH100).

**Theorem 5.5 (Information additivity and sufficiency connection).** For i.i.d. data, $I_n = nI_1$; a sufficient statistic preserves all information: if $T$ is sufficient then $I(T;\theta) = I(X;\theta)$. Under regularity, the Fisher information of the minimal sufficient statistic equals that of the full sample — information is a *reduction-invariant* quantity, paralleling sufficiency as lossless compression.

## 6. The Neyman–Pearson Lemma and Testing Optimality

**Theorem 6.1 (Neyman–Pearson lemma, 1933).** For testing simple $H_0:\theta=\theta_0$ vs simple $H_1:\theta=\theta_1$ based on i.i.d. data with densities $f_0, f_1$, among all tests of size $\alpha = P_{\theta_0}(\text{reject})$, the most powerful test rejects when the likelihood ratio
$$\Lambda(X) = \prod_{i=1}^n \frac{f_1(X_i)}{f_0(X_i)} > k,$$
with $k$ chosen so $P_{\theta_0}(\Lambda > k) = \alpha$ (randomize on the boundary if needed). Proof: for any competing test $\phi$ of size $\alpha$, the power difference is $\int(\phi^* - \phi)(f_1^{(n)} - k f_0^{(n)})dx \ge 0$ because the NP test puts rejection probability 1 where $f_1 > kf_0$ and 0 elsewhere, and the integrand is nonnegative pointwise. $\square$ [ESTABLISHED — Neyman & Pearson 1933, *Philosophical Transactions*.]

**Corollary 6.2.** The likelihood ratio is a sufficient statistic for the simple-vs-simple problem — the data reduction of §2 is exactly the optimal test. The lemma is the mathematical justification for likelihood-ratio tests throughout statistics.

**Composite hypotheses.** For $H_0:\theta \in \Theta_0$ vs $H_1:\theta \in \Theta_1$, no single LR exists; the LRT uses $\Lambda = \sup_{\Theta_1}L/\sup_{\Theta_0}L$. Uniformly most powerful tests exist only under monotone likelihood ratio (MLR) structure: for a one-parameter exponential family, tests of $H_0:\theta\le\theta_0$ vs $\theta>\theta_0$ based on $T(X)$ have UMP form $\phi = \mathbf{1}\{T > c\}$ when the family has MLR in $T$ (Karlin–Rubin theorem). UMPU (uniformly most powerful unbiased) tests exist more generally via conditioning on complete sufficient statistics for nuisance parameters — the basis of Fisher's exact test and permutation tests.

**Theorem 6.3 (Similar tests and ancillary conditioning).** A test is *similar* if its size is $\alpha$ for every $\theta_0 \in \Theta_0$. When nuisance parameters are present, unconditional tests may have size depending on the nuisance parameter; conditioning on an ancillary statistic — one whose distribution does not depend on $\theta$ — restores valid size. This is Fisher's conditional inference program: ancillary statistics carry no information about $\theta$ but determine the *precision* of the experiment (e.g., in a binomial experiment the number of trials is ancillary to $p$; in a two-sample problem with random sample sizes, the sizes are ancillary). The conditionality principle and its conflict with the sufficiency and likelihood principles is a foundational controversy treated in Part XXIII. [ESTABLISHED — Fisher 1935; Birnbaum 1962 showed the three principles are inconsistent.]

**Definition 6.4 (Ancillary statistic).** $A(X)$ is ancillary for $\theta$ if its distribution $f_A(a;\theta)$ does not depend on $\theta$. Examples: sample size in binomial; the configuration (pattern of distinct values) in i.i.d. continuous sampling — Basu's theorem (1955) states that a complete sufficient statistic is independent of every ancillary statistic, a deep result connecting §3 and §6.

## 7. Exponential Families: The Unifying Structure

The natural exponential family (Def. 3.2) deserves emphasis because it unifies most classical inference:

- **Sufficient statistic:** $T(X) = \sum_i T(X_i)$ for i.i.d. data; $\bar X$ or $(\bar X, S^2)$ in normal models.
- **MLE in closed form:** solves $\nabla A(\hat\eta) = \bar T$ — the sample mean of the sufficient statistic equals its expectation under the fitted model (the "moment-matching" property).
- **UMVUE:** complete sufficient $T$ yields UMVUEs for estimable functions.
- **UMP tests:** MLR gives UMP tests for one-parameter subfamilies.
- **Asymptotics:** regularity is automatic on the interior of the natural parameter space.

Canonical members: normal ($\eta = (\mu/\sigma^2, -1/2\sigma^2)$), Poisson, binomial, gamma, beta, exponential, multinomial, Dirichlet, Wishart. Non-members — uniform, shifted distributions, mixture models — lack complete sufficient statistics and require the asymptotic and Bayesian machinery of CH100.

## 8. Worked Entries

**Entry 8.1 (Cramér–Rao for the normal mean).** $X_i \sim N(\mu,\sigma^2)$, $\sigma$ known. Score $S = \sum_i (X_i-\mu)/\sigma^2$, $I_n = n/\sigma^2$. Bound: $\mathrm{Var}(\hat\mu) \ge \sigma^2/n$; $\bar X$ achieves it — efficient. For $\sigma^2$ unknown, $S^2$ achieves $\mathrm{Var}(S^2) = 2\sigma^4/(n-1)$ vs bound $2\sigma^4/n$ — the $n-1$ vs $n$ denominator is exactly the efficiency loss from estimating $\mu$ (the information spent on the nuisance parameter).

**Entry 8.2 (UMVUE of $1/\lambda$ for exponential).** $X_i \sim \mathrm{Exp}(\lambda)$ i.i.d. $T = \sum X_i \sim \mathrm{Gamma}(n,\lambda)$ complete sufficient. $E[1/T] = \lambda/(n-1)$, so UMVUE of $1/\lambda$ is $(n-1)/T$, not $1/\bar X$. The Bessel-correction-type factor is forced by unbiasedness — a concrete illustration of why "plug-in" estimators are biased and completeness corrects them.

**Entry 8.3 (Neyman–Pearson for normal mean).** Test $H_0:\mu=\mu_0$ vs $H_1:\mu=\mu_1>\mu_0$, $\sigma$ known. LR $= \exp\{n(\mu_1-\mu_0)\bar X/\sigma^2 + n(\mu_0^2-\mu_1^2)/2\sigma^2\}$ is monotone in $\bar X$; NP test rejects for $\bar X > c$ — recovers the one-sample z-test as the UMP test. This is the prototype: every classical test is an NP test for a specific simple alternative.

## 9. Boundary Cases and Limitations

- **Regularity failures:** uniform distribution on $[0,\theta]$ has support depending on $\theta$; Fisher information is not defined in the usual way, the MLE is the sample maximum (non-normal asymptotics, $n(\theta-\hat\theta) \Rightarrow \mathrm{Exp}$), and Cramér–Rao does not apply. Nonregular models are treated asymptotically in CH100 and frontier topics in Part XXX.
- **Biased estimators can beat unbiased ones:** James–Stein (1956) shows that for $d \ge 3$, shrinking $\bar X$ toward 0 dominates $\bar X$ in *total* MSE — the unbiased restriction is sometimes the wrong constraint (CH100, minimax).
- **Sufficiency is model-relative:** a statistic sufficient for one parametrization need not be for another; sufficiency is defined relative to the model, not the data.
- **Ancillarity controversies:** whether to condition on ancillaries is disputed (Birnbaum's paradox; the conditionality principle); Fisher's conditional inference vs unconditional frequentist inference remains philosophically contested (Part XXIII).

## 10. Dependencies and Cross-References

These theorems underpin CH024 (hypothesis testing machinery), CH022–023 (estimation and intervals — Cramér–Rao motivates efficiency), CH029–031 (regression — Gauss–Markov and exponential-family GLMs), CH100 (asymptotic efficiency of MLE, Wald tests as approximate NP tests, Bayesian consistency), and the model encyclopedia CH103–104. Narrative treatments appear in Parts VI–VII (CH021–CH028).

## 11. Conclusion / Synthesis

The classical optimality theory gives estimation a precise meaning of "best": sufficient statistics compress data without loss; complete sufficiency yields uniqueness; Rao–Blackwell improves by conditioning; Lehmann–Scheffé certifies UMVUEs; Fisher information quantifies the information content of a sample and Cramér–Rao bounds the precision of unbiased estimation; Neyman–Pearson identifies the optimal test as a likelihood ratio. The exponential family is the stage on which all these results perform cleanly — which is why it dominates applied statistics and why departures from it (nonregular models, nuisance parameters, model misspecification) drive modern research. Every theorem here is [ESTABLISHED] and proved in the standard texts.

## Cross-References

- Chapter 21–24 (Inference foundations, estimation, intervals, testing; STAT-06)
- Chapter 27 (Priors and Model Comparison; STAT-07-027)
- Chapter 100 (Statistical Theorems II: Asymptotics and Modern Theory; STAT-25-100)
- Chapter 103 (Statistical Model Encyclopedia I; STAT-26-103)

## References / Further Reading

- Lehmann, E. L. and Casella, G. (1998). *Theory of Point Estimation*, 2nd ed. Springer.
- Lehmann, E. L. and Romano, J. P. (2005). *Testing Statistical Hypotheses*, 3rd ed. Springer.
- Casella, G. and Berger, R. L. (2002). *Statistical Inference*, 2nd ed. Duxbury.
- Schervish, M. J. (1995). *Theory of Statistics*. Springer.
- Rao, C. R. (1945). "Information and the accuracy attainable in the estimation of statistical parameters." *Bull. Calcutta Math. Soc.* 37:81–91.
- Blackwell, D. (1947). "Conditional expectation and unbiased sequential estimation." *Annals of Mathematical Statistics* 18:105–110.
- Lehmann, E. L. and Scheffé, H. (1950). "Completeness, similar regions, and unbiased estimation." *Sankhyā* 10:305–340.
- Neyman, J. and Pearson, E. S. (1933). "On the problem of the most efficient tests of statistical hypotheses." *Phil. Trans. R. Soc. A* 231:289–337.
- Cramér, H. (1946). *Mathematical Methods of Statistics*. Princeton UP.
- Fisher, R. A. (1922). "On the mathematical foundations of theoretical statistics." *Phil. Trans. R. Soc. A* 222:309–368.
- Birnbaum, A. (1962). "On the foundations of statistical inference." *JASA* 57:269–306.
- Basu, D. (1955). "On statistics independent of a complete sufficient statistic." *Sankhyā* 15:377–380.
- Brown, L. D. (1986). *Fundamentals of Statistical Exponential Families*. IMS.
