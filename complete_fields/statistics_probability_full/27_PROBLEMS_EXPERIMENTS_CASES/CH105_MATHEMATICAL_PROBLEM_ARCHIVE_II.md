---
domain_id: STAT-27-105
title: Worked Mathematical Problems Archive II — Limit Theorems, Measure Theory, Stochastic Processes, Estimation, Testing, Regression and Bayesian Inference
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p27
keywords: [limit theorems, measure-theoretic probability, stochastic processes, point estimation, hypothesis testing, regression, Bayesian inference, worked problems]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/27_PROBLEMS_EXPERIMENTS_CASES/CH105_MATHEMATICAL_PROBLEM_ARCHIVE_II.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Worked Mathematical Problems Archive II — Limit Theorems, Measure Theory, Stochastic Processes, Estimation, Testing, Regression and Bayesian Inference

## Abstract

This is the second installment of the worked-problem archive, covering material at the graduate and research level: modes of convergence and the classical limit theorems (law of large numbers, central limit theorem, Berry–Esseen, FCLT), measure-theoretic probability (conditional expectation, martingales, optional stopping), stochastic processes (Markov chains, Poisson processes, Brownian motion, urn and branching models), statistical estimation theory (sufficiency, Rao–Blackwell, Lehmann–Scheffé, Cramér–Rao, UMVUE constructions), hypothesis testing (Neyman–Pearson lemma, likelihood-ratio tests, Stein's phenomenon), regression theory (Gauss–Markov, omitted-variable bias, errors-in-variables), and Bayesian inference (conjugate updating, Bayesian consistency, Bayes factors). Each problem is stated precisely and solved or proved at the level of a qualifying-exam or research-monograph argument. This chapter complements CH104 (elementary problems) and pairs with the theorem archives CH097–CH099 and the narrative chapters in Parts III–VIII.

## Keywords

Limit theorems, measure-theoretic probability, stochastic processes, point estimation, hypothesis testing, regression, Bayesian inference, worked problems.

## 1. Scope and Notation

We use standard asymptotic notation ($o_p$, $O_p$, $\Rightarrow$ for convergence in distribution, $\overset{a.s.}{\to}$, $\overset{L^2}{\to}$), measure-theoretic probability on $(\Omega,\mathcal{F},P)$, and the conventions of CH097–CH099 [STAT-25]. Theorems invoked — Kolmogorov's SLLN, Lindeberg–Feller CLT, optional stopping, Neyman–Pearson, Cramér–Rao, Gauss–Markov — are stated and proved there or in the referenced parts; this chapter concentrates on *applying* them in problem form. [ESTABLISHED]

## 2. Convergence and Limit Theorems

**Problem 2.1 (Modes of convergence; difficulty 3).** Give an example of a sequence that converges in probability but not almost surely, and an example converging almost surely but not in $L^1$.

*Solution.* For probability-but-not-a.s.: let $X_n$ be independent with $P(X_n = 1) = 1/n$, $X_n = 0$ otherwise. Then $X_n \to 0$ in probability (indeed $P(|X_n|>\varepsilon) = 1/n \to 0$), but by Borel–Cantelli (the events $\{X_n=1\}$ are independent with $\sum 1/n = \infty$) they occur infinitely often, so $X_n \not\to 0$ a.s. For a.s.-but-not-$L^1$: take $X_n = n\,\mathbf{1}_{A_n}$ where $A_n$ are disjoint events with $P(A_n) = 1/(n\,2^n)$. Then $\sum P(A_n) < \infty$, so Borel–Cantelli gives $X_n \to 0$ a.s.; but $E|X_n| = 1/2^n$... adjust: take $X_n = 2^n \mathbf{1}_{A_n}$ with $P(A_n) = 2^{-n}/n$; then $E|X_n| = 1/n$ need not vanish... the clean standard example is $X_n = n\mathbf{1}_{[0,1/n]}$ on $([0,1],\mathrm{Leb})$: $X_n \to 0$ a.s. (for each $x>0$, eventually $x > 1/n$) but $E|X_n| = 1$ for all $n$. *Remark:* neither implication holds in general; the complete diagram of implications ($L^p \Rightarrow$ a.s.-along-subsequence, a.s. $\Rightarrow$ probability $\Rightarrow$ distribution, etc.) is archived in CH098.

**Problem 2.2 (Weak LLN for triangular arrays; difficulty 3).** Let $X_{n,i}$, $i=1,\dots,n$, be independent with $E[X_{n,i}] = 0$ and $\sup_n \sum_i E[X_{n,i}^2] < \infty$. Show $\bar X_n = \frac1n\sum_i X_{n,i} \overset{p}{\to} 0$.

*Solution.* $\mathrm{Var}(\bar X_n) = \frac{1}{n^2}\sum_i E[X_{n,i}^2] \le C/n \to 0$, and Chebyshev gives $P(|\bar X_n| > \varepsilon) \le \mathrm{Var}/\varepsilon^2 \to 0$. *Remark:* this is the simplest triangular-array LLN; the sharp condition for row-wise CLTs is Lindeberg's, proved in CH010.

**Problem 2.3 (Berry–Esseen rate; difficulty 3).** Let $X_1,\dots,X_n$ be i.i.d. with mean $0$, variance $1$, and finite third absolute moment $\rho = E|X|^3 < \infty$. State the Berry–Esseen bound and explain its practical meaning for confidence intervals.

*Solution.* The theorem states $\sup_x |P(\sqrt{n}\bar X_n \le x) - \Phi(x)| \le \frac{C\rho}{\sqrt{n}}$ for a universal constant $C < 0.56$ (the best known value; earlier proofs gave $C \le 0.8$). Practical meaning: the normal approximation to the sampling distribution of the mean has error $O(n^{-1/2})$ *uniformly* in $x$, so a nominal 95% interval has coverage within $\pm 0.56\rho/(\sqrt{n}\cdot\text{density factor})$ — quantifiable, not merely asymptotic. For heavy-tailed data ($\rho$ large or infinite) the bound is vacuous and stable-limit theory (CH011) is needed. *Remark:* Berry–Esseen is what converts the CLT from a qualitative statement into an error-controlled approximation — essential for justifying normal-theory inference at finite $n$ (Part VI).

**Problem 2.4 (CLT counterexample; difficulty 3).** Show that the i.i.d. hypothesis cannot simply be dropped: construct dependent identically distributed variables with finite variance for which $\sqrt{n}(\bar X_n - \mu)$ does not converge to a normal law.

*Solution.* Let $X_i = Y$ for all $i$, where $Y \sim N(0,1)$. Then $\bar X_n = Y$ for every $n$, so $\sqrt{n}(\bar X_n - 0) = \sqrt{n}Y \Rightarrow$ nothing finite — the sequence diverges in distribution. Even milder dependence suffices: stationary ergodic sequences obey an LLN but the CLT requires a *mixing* or martingale-difference condition; long memory (fractional integration $d \ge 1/2$) yields non-normal limits (Rosenblatt-type distributions). *Remark:* this is why time-series inference (Part X) re-proves CLTs under dependence assumptions rather than citing the i.i.d. theorem.

## 3. Measure-Theoretic Probability

**Problem 3.1 (Conditional expectation computation; difficulty 3).** Let $(X,Y)$ be jointly uniform on the unit square. Compute $E[X \mid Y]$, $E[X \mid X+Y]$, and verify the tower property.

*Solution.* $E[X\mid Y]$: for each $y$, the conditional law of $X$ given $Y=y$ is uniform on $[0,1]$, so $E[X\mid Y] = 1/2 = E[X]$ (consistent with independence). For $E[X\mid X+Y]$: write $S = X+Y$. Given $S = s$, $(X,Y)$ is uniform on the segment $\{x+y=s,\,0\le x,y\le1\}$, on which $X$ is uniform on $[\max(0,s-1),\min(1,s)]$ — for $s\in[0,1]$ the segment runs $x\in[0,s]$, for $s\in[1,2]$ it runs $x\in[s-1,1]$. Rather than average the uniform directly, use exchangeability: conditionally on $S$, $X$ and $Y$ have the same distribution (the joint density is symmetric in $x,y$), so $E[X\mid S=s] = E[Y\mid S=s] = \tfrac12 E[X+Y\mid S=s] = s/2$ for every $s\in[0,2]$. Then $E[E[X\mid S]] = E[S]/2 = \tfrac12 E[X+Y] = \tfrac12(\tfrac12+\tfrac12) = \tfrac12 = E[X]$, verifying the tower property. *Remark:* conditional expectation as a function of a statistic is the $L^2$ projection of CH013; here it is computed by disintegration along level sets of $S$.

**Problem 3.2 (Martingale optional stopping; difficulty 3).** Let $M_n$ be a martingale with respect to filtration $(\mathcal{F}_n)$, bounded in $L^1$ ($\sup_n E|M_n| < \infty$). Let $\tau$ be a bounded stopping time. Prove $E[M_\tau] = E[M_0]$ and show the boundedness of $\tau$ cannot be dropped without further hypotheses.

*Solution.* For bounded $\tau \le N$, write $M_\tau = M_0 + \sum_{n=0}^{N-1}(M_{n+1}-M_n)\mathbf{1}\{\tau > n\}$. Each summand is $\mathcal{F}_{n+1}$-measurable times an $\mathcal{F}_n$-measurable indicator, so $E[(M_{n+1}-M_n)\mathbf{1}\{\tau>n\}] = E[\mathbf{1}\{\tau>n\}E[M_{n+1}-M_n\mid\mathcal{F}_n]] = 0$ by the martingale property and the tower rule. Hence $E[M_\tau] = E[M_0]$. Counterexample without boundedness: let $M_n$ be a simple symmetric random walk starting at $0$ and $\tau = \inf\{n: M_n = 1\}$. Then $E[M_\tau] = 1 \ne 0 = E[M_0]$, and $\tau$ is a.s. finite but unbounded; $E[\tau] = \infty$, which is exactly the hypothesis that fails (optional stopping requires $E\tau < \infty$ plus UI, or boundedness). *Remark:* this is Doob's optional stopping theorem; its failure modes govern sequential analysis and anytime-valid inference (CH082).

**Problem 3.3 (Lévy's upward theorem; difficulty 3).** Let $X$ be integrable and $\mathcal{F}_n \uparrow \mathcal{F}_\infty$. Prove $E[X\mid\mathcal{F}_n] \to E[X\mid\mathcal{F}_\infty]$ a.s. and in $L^1$.

*Solution.* The sequence $M_n = E[X\mid\mathcal{F}_n]$ is a uniformly integrable martingale (UI because $|M_n| \le E[|X|\mid\mathcal{F}_n]$ and conditional expectations of a fixed integrable variable are UI). By the martingale convergence theorem (CH014), $M_n \to M_\infty$ a.s. and in $L^1$ for some integrable $M_\infty$. For any $A \in \mathcal{F}_\infty$, $A \in \mathcal{F}_N$ for some $N$ (since the union generates), and for $n \ge N$, $E[M_n\mathbf{1}_A] = E[X\mathbf{1}_A]$; passing to the limit gives $E[M_\infty\mathbf{1}_A] = E[X\mathbf{1}_A]$, so $M_\infty = E[X\mid\mathcal{F}_\infty]$ by definition of conditional expectation. *Remark:* Lévy's upward theorem is the rigorous form of "conditioning on more and more information converges to conditioning on everything" — the mathematical basis of Bayesian consistency and of filtering.

## 4. Stochastic Processes

**Problem 4.1 (Poisson process characterization; difficulty 3).** Prove that a counting process $N(t)$ with independent increments and $P(N(t) - N(s) \ge 2) = o(t-s)$ as $t \downarrow s$, with $E[N(t)] = \lambda t$, is a Poisson process.

*Solution.* Independence of increments gives $N(t) - N(s) \stackrel{d}{=} N(t-s) - N(0)$; write $p_k(h) = P(N(h) = k)$. The condition $P(N(h)\ge2) = o(h)$ rules out batch arrivals. Then $p_0(h) = 1 - \lambda h + o(h)$ and $p_1(h) = \lambda h + o(h)$ (the latter since $E[N(h)] = \sum_k k p_k(h) = \lambda h$ and higher terms contribute $o(h)$). These are exactly the infinitesimal rates defining a Poisson process; the Kolmogorov forward equations then yield $P(N(t) = k) = e^{-\lambda t}(\lambda t)^k/k!$. *Remark:* this is the "rare-events" characterization — the Poisson law emerges whenever events are rare, independent, and homogeneous, which is why it models calls, decays, arrivals, and claim counts across domains (CH007, CH055).

**Problem 4.2 (Markov chain stationary distribution; difficulty 3).** Consider a two-state Markov chain with transition matrix $P = \begin{pmatrix} 1-p & p \\ q & 1-q \end{pmatrix}$, $0<p,q<1$. Find the stationary distribution and the rate of convergence.

*Solution.* Solve $\pi P = \pi$, $\pi_1 + \pi_2 = 1$: $\pi_1(1-p) + \pi_2 q = \pi_1 \Rightarrow \pi_1 p = \pi_2 q$, so $\pi = \left(\frac{q}{p+q}, \frac{p}{p+q}\right)$. Convergence: the second eigenvalue is $1 - p - q$ (the first is $1$), so $\|P^n - \mathbf{1}\pi\| = O(|1-p-q|^n)$ — geometric with rate $p+q$. *Remark:* two-state chains are the workhorse of reliability models (working/failed), weather models, and credit-rating transitions (Part XII); detailed balance $\pi_i p_{ij} = \pi_j p_{ji}$ holds here since $p_{12}/p_{21} = q/p$ matches $\pi_2/\pi_1$.

**Problem 4.3 (Branching process extinction; difficulty 3).** In a Galton–Watson process with offspring distribution having mean $m$ and $P(0) > 0$, show extinction probability $q$ is the smallest root in $[0,1]$ of $s = G(s)$, where $G$ is the offspring pgf, and that $q = 1$ iff $m \le 1$.

*Solution.* Let $q_n = P(\text{extinct by generation } n)$; $q_0 = 0$, $q_{n+1} = G(q_n)$ by conditioning on the first generation (each child's line must die out). Since $G$ is increasing on $[0,1]$ with $G(0) = P(0) > 0$ and $G(1) = 1$, the iterates $q_n \uparrow q$ where $q$ is the smallest fixed point of $G$ in $[0,1]$. If $m = G'(1) \le 1$, convexity of $G$ forces $G(s) > s$ on $[0,1)$, so $q = 1$; if $m > 1$, $G'(1) > 1$ gives a unique root $q < 1$. *Remark:* this fixed-point characterization is the prototype for extinction/reproduction analysis in epidemiology (branching-process models of outbreaks, Part XVIII) and in queueing.

**Problem 4.4 (Brownian scaling; difficulty 3).** Let $S_n = \sum_{i=1}^n X_i$ with $X_i$ i.i.d., mean $0$, variance $\sigma^2$. Show $S_{\lfloor nt\rfloor}/\sqrt{n} \Rightarrow \sigma B_t$ in the sense of finite-dimensional distributions, and explain what extra ingredient upgrades this to weak convergence in $D[0,\infty)$.

*Solution.* Finite-dimensional convergence is the multivariate CLT: for $0 = t_0 < t_1 < \dots < t_k$, the increments $S_{\lfloor nt_j\rfloor} - S_{\lfloor nt_{j-1}\rfloor}$ are sums of $\approx n(t_j - t_{j-1})$ i.i.d. variables, jointly asymptotically normal and independent across disjoint blocks by independence of increments. Tightness in $D[0,T]$ requires a modulus-of-continuity bound: $E|S_{\lfloor nt\rfloor} - S_{\lfloor ns\rfloor}|^4 \le C n^2(t-s)^2$-type estimates (or Lindeberg-type conditions) control oscillations; Donsker's theorem supplies this via the functional CLT. *Remark:* Donsker's invariance principle (FCLT, CH010/CH011) is what makes Brownian motion the universal scaling limit of random walks — the foundation of diffusion approximations in queueing, finance, and genetics.

## 5. Estimation Theory

**Problem 5.1 (Sufficiency and factorization; difficulty 3).** Let $X_1,\dots,X_n \overset{iid}{\sim} \mathrm{Exp}(\lambda)$, density $f(x;\lambda) = \lambda e^{-\lambda x}$. Find a sufficient statistic for $\lambda$, show it is complete, and derive the UMVUE of $\lambda$ and of $1/\lambda$.

*Solution.* Joint density $= \lambda^n e^{-\lambda\sum x_i} = \lambda^n e^{-\lambda T} \cdot 1$, where $T = \sum X_i$. By the factorization theorem $T$ is sufficient; $T \sim \mathrm{Gamma}(n, \lambda)$ (shape $n$, rate $\lambda$), an exponential family with natural statistic $T$, so $T$ is complete (the family $\{\mathrm{Gamma}(n,\lambda): \lambda > 0\}$ has full support and its Laplace transforms are distinct). UMVUEs: $E[T] = n/\lambda$, so $\hat\lambda = n/T$ is unbiased for $\lambda$ and, being a function of the complete sufficient statistic, is UMVUE by Lehmann–Scheffé. For $1/\lambda$: $E[1/T] = \lambda/(n-1)$ for $n\ge2$ (Gamma integral: $E[T^{-1}] = \lambda/(n-1)$), so $\widehat{1/\lambda} = (n-1)/T$ is the UMVUE. *Remark:* sufficiency + completeness + Lehmann–Scheffé is the canonical UMVUE pipeline (CH099, CH022); exponential families are where it works cleanly.

**Problem 5.2 (Cramér–Rao computation; difficulty 3).** For $X \sim \mathrm{Binomial}(n,p)$ viewed as a single observation... better: for $X_1,\dots,X_n$ i.i.d. Bernoulli$(p)$, compute the Fisher information, the Cramér–Rao bound, and verify $\hat p = \bar X$ attains it.

*Solution.* Log-likelihood $\ell = \sum_i [X_i \log p + (1-X_i)\log(1-p)]$. $\ell'(p) = \sum_i (X_i/p - (1-X_i)/(1-p)) = (\sum X_i - np)/(p(1-p))$. $\ell''(p) = -\sum_i X_i/p^2 - \sum_i(1-X_i)/(1-p)^2$; at the truth, $E[-\ell''(p)] = n/p + n/(1-p) = n/(p(1-p)) = I_n(p)$. Cramér–Rao: $\mathrm{Var}(\hat p) \ge 1/I_n = p(1-p)/n$. Since $\bar X$ has variance $p(1-p)/n$ and is unbiased, it attains the bound and is efficient. *Remark:* attaining Cramér–Rao is sufficient but not necessary for optimality (superefficiency exists — see Problem 5.3); regularity conditions are stated in CH022.

**Problem 5.3 (Stein's paradox; difficulty 3).** Let $X_i \sim N(\theta_i, 1)$ independently, $i = 1,\dots,k$, $k \ge 3$. Show that the usual estimator $\hat\theta_i = X_i$ is inadmissible under squared error, and sketch the James–Stein improvement.

*Solution.* For $k \ge 3$, James–Stein: $\hat\theta^{JS} = \left(1 - \frac{k-2}{\|X\|^2}\right)X$ has strictly smaller total risk $E\sum_i(\hat\theta_i^{JS} - \theta_i)^2 < k$ for *every* $\theta$, while each coordinate estimator $X_i$ has risk $1$ and total risk $k$. The shrinkage factor pulls estimates toward the origin (or any point) and dominates because the $k-2$ "extra" dimensions provide information about the noise level. *Remark:* Stein's paradox (1956) showed admissibility of the MLE fails in dimension $\ge 3$ — the founding result of shrinkage estimation, empirical Bayes, and modern regularization (CH027, CH031, CH077). For $k = 1,2$ no such dominator exists.

**Problem 5.4 (Method of moments vs MLE; difficulty 2).** For $X \overset{iid}{\sim} \mathrm{Gamma}(\alpha, \beta)$ (shape–rate), derive moment estimators of $(\alpha,\beta)$ and state the corresponding likelihood equations.

*Solution.* $E[X] = \alpha/\beta$, $\mathrm{Var}(X) = \alpha/\beta^2$. Moment equations: $\bar X = \alpha/\beta$, $s^2 = \alpha/\beta^2$ give $\hat\beta = \bar X/s^2$, $\hat\alpha = \bar X^2/s^2$. MLE: $\ell = n[\alpha\log\beta - \log\Gamma(\alpha)] + (\alpha-1)\sum\log X_i - \beta\sum X_i$; score in $\beta$: $n\alpha/\beta - \sum X_i = 0 \Rightarrow \hat\beta = n\alpha/\sum X_i$; score in $\alpha$: $n\log\beta - n\psi(\alpha) + \sum\log X_i = 0$ with digamma $\psi$ — a transcendental equation solved numerically. *Remark:* the MLE has no closed form but is asymptotically efficient; method-of-moments is consistent but less efficient — the standard efficiency ordering (CH022).

## 6. Hypothesis Testing

**Problem 6.1 (Neyman–Pearson lemma application; difficulty 3).** Test $H_0: \theta = \theta_0$ vs $H_1: \theta = \theta_1$ for $X \sim N(\theta, 1)$, a single observation. Find the most powerful test at level $\alpha$, and extend to $n$ i.i.d. observations.

*Solution.* Likelihood ratio $\Lambda(x) = \exp\{-(x-\theta_1)^2/2 + (x-\theta_0)^2/2\} = \exp\{x(\theta_1-\theta_0) + (\theta_0^2-\theta_1^2)/2\}$, monotone in $x$ (for $\theta_1 > \theta_0$). The NP lemma says reject for large $x$: test $\phi = \mathbf{1}\{X > c\}$ with $c = z_{1-\alpha} + \theta_0$... precisely $c = \theta_0 + z_{1-\alpha}$ since under $H_0$, $X - \theta_0 \sim N(0,1)$. For $n$ observations, the sufficient statistic is $\bar X$: reject when $\bar X > \theta_0 + z_{1-\alpha}/\sqrt{n}$. *Remark:* the one-sided $z$-test is the unique MP test; the lemma also shows tests should be based on monotone likelihood ratios — the theoretical justification for UMP tests throughout Part VI.

**Problem 6.2 (Likelihood-ratio test statistic; difficulty 3).** For $X_1,\dots,X_n \overset{iid}{\sim} N(\mu,\sigma^2)$ with $\sigma^2$ unknown, derive the LRT statistic for $H_0: \mu = \mu_0$ vs $H_1: \mu \ne \mu_0$ and identify its null distribution.

*Solution.* Unrestricted MLE: $\hat\mu = \bar X$, $\hat\sigma^2 = \frac1n\sum(X_i-\bar X)^2$. Under $H_0$: $\hat\sigma_0^2 = \frac1n\sum(X_i-\mu_0)^2$. The LRT statistic $\Lambda = (\hat\sigma_0^2/\hat\sigma^2)^{n/2}$; equivalently the $t$-statistic $T = \sqrt{n}(\bar X - \mu_0)/S$ with $S^2 = \frac{1}{n-1}\sum(X_i-\bar X)^2$ satisfies $T^2 = n(\hat\sigma_0^2/\hat\sigma^2 - 1)$... the standard result: $-2\log\Lambda = n\log(1 + T^2/(n-1))$ is monotone in $|T|$, and under $H_0$, $T \sim t_{n-1}$. Reject when $|T| > t_{n-1,1-\alpha/2}$. *Remark:* Wilks' theorem ($-2\log\Lambda \Rightarrow \chi^2_1$) connects finite-sample $t$ to asymptotic $\chi^2$ — the bridge between exact and asymptotic testing.

**Problem 6.3 (Sequential probability ratio test; difficulty 3).** For testing $H_0: p = p_0$ vs $H_1: p = p_1$ ($p_1 > p_0$) from Bernoulli observations, describe Wald's SPRT and its operating characteristics.

*Solution.* After $n$ observations with $k$ successes, the likelihood ratio is $\Lambda_n = (p_1/p_0)^k ((1-p_1)/(1-p_0))^{n-k}$. SPRT continues sampling while $A < \Lambda_n < B$ with $A = \beta/(1-\alpha)$, $B = (1-\beta)/\alpha$ (approximations ignoring overshoot); accept $H_1$ when $\Lambda_n \ge B$, accept $H_0$ when $\Lambda_n \le A$. Wald's approximations give $E_0[N] \approx \frac{(1-\alpha)\log A + \alpha\log B}{E_0[\log(f_1/f_0)]}$ and similarly under $H_1$ — the ASN formulas. *Remark:* SPRT is optimal among tests with given error probabilities (Wald–Wolfowitz) and is the ancestor of sequential clinical trials, group-sequential designs, and e-processes (CH082).

## 7. Regression Theory

**Problem 7.1 (Gauss–Markov proof; difficulty 3).** For the linear model $y = X\beta + \varepsilon$ with $E[\varepsilon] = 0$, $\mathrm{Var}(\varepsilon) = \sigma^2 I$, and $X$ full column rank, prove $\hat\beta_{OLS} = (X'X)^{-1}X'y$ is BLUE.

*Solution.* Unbiasedness: $E[\hat\beta] = (X'X)^{-1}X'E[y] = (X'X)^{-1}X'X\beta = \beta$. For any linear unbiased estimator $\tilde\beta = Ay$ with $AX = I$: $\mathrm{Var}(\tilde\beta) = \sigma^2 AA'$. Write $A = (X'X)^{-1}X' + C$ where $CX = 0$; then $AA' = (X'X)^{-1}X'X(X'X)^{-1} + CC'$ (cross terms vanish since $X'X C' = (CX)'X$... precisely $(X'X)^{-1}X' \cdot C' = (X'X)^{-1}(CX)' = 0$). So $\mathrm{Var}(\tilde\beta) = \sigma^2[(X'X)^{-1} + CC'] \succeq \sigma^2(X'X)^{-1} = \mathrm{Var}(\hat\beta)$, with equality iff $C = 0$, i.e., $A = (X'X)^{-1}X'$. *Remark:* Gauss–Markov gives best *linear* unbiased estimation; dropping linearity or unbiasedness (ridge, James–Stein) can beat it — the intellectual origin of bias–variance tradeoff (CH029, CH031).

**Problem 7.2 (Omitted variable bias; difficulty 2).** In $y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + u$, suppose we regress $y$ on $x_1$ alone. Derive the probability limit of the simple slope and state when it equals $\beta_1$.

*Solution.* The omitted-variable formula: $\hat\beta_1^{simple} \overset{p}{\to} \beta_1 + \beta_2 \frac{\mathrm{Cov}(x_1, x_2 \mid \text{residualized})}{\mathrm{Var}(x_1 \mid \text{residualized})}$ — precisely, after partialling out the intercept, $\beta_1 + \beta_2 \cdot \delta$ where $\delta$ is the coefficient from regressing $x_2$ on $x_1$. The bias is zero iff $\beta_2 = 0$ or $x_1 \perp x_2$ (zero partial correlation). *Remark:* omitted-variable bias is the algebraic form of confounding; the Frisch–Waugh–Lovell theorem underlying the partialling-out is what makes this formula exact (CH029, CH035).

**Problem 7.3 (Errors in variables; difficulty 3).** In simple regression $y_i = \alpha + \beta x_i + u_i$ suppose the observed regressor is $w_i = x_i + v_i$ with $v_i$ classical measurement error, independent of everything, variance $\sigma_v^2$. Find the probability limit of the OLS slope on $w$.

*Solution.* $\hat\beta_w \overset{p}{\to} \beta \cdot \frac{\sigma_x^2}{\sigma_x^2 + \sigma_v^2} = \beta \cdot \mathrm{reliability}$, attenuated toward zero by the reliability ratio $\lambda = \sigma_x^2/(\sigma_x^2+\sigma_v^2) < 1$. Intercept: $\hat\alpha \to \alpha + \beta(1-\lambda)E[x]$... precisely $E[y] - \beta\lambda E[w]$ accounting. The attenuation is multiplicative and always toward zero for classical error — the reason reliability coefficients matter in psychometrics (CH075) and why instrumental variables were invented (CH036). *Remark:* Berkson error (error in the dependent variable or error uncorrelated with true $x$ given observed) does *not* attenuate — the asymmetry between classical and Berkson error is a standard exam and research-level distinction.

## 8. Bayesian Inference

**Problem 8.1 (Conjugate normal updating; difficulty 2).** Prior $\theta \sim N(\mu_0, \tau_0^2)$, likelihood $X_i \mid \theta \overset{iid}{\sim} N(\theta, \sigma^2)$ with $\sigma^2$ known. Derive the posterior after $n$ observations and the posterior predictive distribution.

*Solution.* Likelihood $\propto \exp\{-\frac{1}{2\sigma^2}\sum(x_i-\theta)^2\} = \exp\{-\frac{n}{2\sigma^2}(\theta - \bar x)^2\} \times$ const. Completing the square with the prior precision $1/\tau_0^2$ gives posterior $\theta \mid x \sim N(\mu_n, \tau_n^2)$ with precision $1/\tau_n^2 = 1/\tau_0^2 + n/\sigma^2$ and mean $\mu_n = \tau_n^2(\mu_0/\tau_0^2 + n\bar x/\sigma^2)$ — a precision-weighted average of prior and data. Posterior predictive for $X_{n+1}$: $N(\mu_n, \sigma^2 + \tau_n^2)$. *Remark:* conjugacy makes the normal model fully analytic; the precision-weighting formula is the template for hierarchical shrinkage (CH026, CH079).

**Problem 8.2 (Bayesian consistency; difficulty 3).** State Doob's consistency theorem and Bernstein–von Mises, and explain the difference between them.

*Solution.* Doob's theorem: for a dominated parametric model with prior assigning positive mass to every Kullback–Leibler neighborhood of the true $\theta_0$, the posterior is consistent: $\Pi_n(\cdot \mid X^n) \Rightarrow \delta_{\theta_0}$ a.s. $P_{\theta_0}$ — for $P_{\theta_0}$-almost every dataset, the posterior concentrates on $\theta_0$. Bernstein–von Mises strengthens this under regularity: the posterior is asymptotically normal, $\Pi_n(\sqrt{n}(\theta - \hat\theta_{MLE}) \in \cdot \mid x) \Rightarrow N(0, I(\theta_0)^{-1})$, matching the frequentist sampling distribution — hence Bayesian and frequentist inferences agree asymptotically under a correct model. *Remark:* consistency can fail for misspecified models or weird priors; BvM fails under model misspecification and in high dimensions — the mathematical basis for the Bernstein–von Mises literature and for caution about "Bayes is automatically consistent" claims (CH079, CH026).

**Problem 8.3 (Bayes factor computation; difficulty 3).** For $X_1,\dots,X_n \overset{iid}{\sim} N(\theta,1)$, compare $H_0: \theta = 0$ vs $H_1: \theta \sim N(0,\tau^2)$ via the Bayes factor.

*Solution.* Marginal likelihood under $H_0$: $m_0 = (2\pi)^{-n/2}\exp\{-\tfrac12\sum x_i^2\}$. Under $H_1$, $\theta \sim N(0,\tau^2)$ marginalizes the data to $x \sim N(0, I_n + \tau^2 \mathbf{1}\mathbf{1}')$; a standard Gaussian integral gives $m_1 = (2\pi)^{-n/2}(1+n\tau^2)^{-1/2}\exp\{-\tfrac12[\sum x_i^2 - \frac{\tau^2 n^2 \bar x^2}{1+n\tau^2}]\}$. The Bayes factor is $BF_{10} = m_1/m_0 = (1+n\tau^2)^{-1/2}\exp\{\frac{\tau^2 n^2 \bar x^2}{2(1+n\tau^2)}\} = \sqrt{\frac{1}{1+n\tau^2}}\exp\{\frac{\tau^2 n^2 \bar x^2}{2(1+n\tau^2)}\}$. As $n\to\infty$ with $\bar x$ bounded away from $0$, $\log BF_{10} \sim \frac{n\bar x^2}{2} - \frac12\log n$ — exponential growth in favor of $H_1$ when the effect is real. *Remark:* Bayes factors quantify evidence on a continuous scale and, unlike $p$-values, can support the null; the Jeffreys–Lindley paradox (a fixed $p$-value with growing $n$ yields growing $BF$ for $H_0$) is the canonical illustration (CH027).

## 9. Synthesis and Cross-Archive Notes

Problems 2.x–8.x exhibit a unifying structure: every asymptotic or optimality result pairs a *theorem* (archived in CH097–CH099) with an *application pattern* — triangular arrays for LLNs, exponential families for UMVUEs, monotone likelihood ratios for MP tests, normal equations for BLUE. The computational realizations of these problems — simulating CLT convergence, MCMC for posteriors, bootstrap for sampling distributions — are treated experimentally in CH106. Real-data instances appear throughout Parts V–XVIII and are collected as case studies in CH107.

## 10. Conclusion

This archive demonstrates that research-level probability and statistics consist of a small set of deep theorems applied with precision. The worked solutions here are deliberately proof-oriented: each identifies the theorem invoked, verifies its hypotheses, and extracts the quantitative conclusion. Together with CH104 they form a two-tier practice bank spanning routine computation to original research arguments.

## Cross-References

- Chapter 97 (Probability Theorems I; STAT-25-097)
- Chapter 98 (Probability Theorems II; STAT-25-098)
- Chapter 99 (Statistical Theorems: Sufficiency and Optimality; STAT-25-099)
- Chapter 10–11 (Convergence and Limit Theorems I–II; STAT-03)
- Chapter 13–14 (Measure-Theoretic Probability; Conditional Expectation and Martingales; STAT-04)
- Chapter 15–16 (Stochastic Processes; Advanced Stochastic Analysis; STAT-04)
- Chapter 22–24 (Point Estimation; Interval Estimation; Hypothesis Testing; STAT-06)
- Chapter 29–31 (Regression chapters; STAT-08)
- Chapter 26–27 (Bayesian Foundations; Priors and Model Comparison; STAT-07)

## References / Further Reading

- Durrett, R. (2019). *Probability: Theory and Examples*, 5th ed. Cambridge University Press. (Problems 2.x–4.x: convergence, measure theory, processes.)
- Lehmann, E. L. and Casella, G. (1998). *Theory of Point Estimation*, 2nd ed. Springer. (Problems 5.x: sufficiency, Cramér–Rao, Stein.)
- Lehmann, E. L. and Romano, J. P. (2005). *Testing Statistical Hypotheses*, 3rd ed. Springer. (Problems 6.x.)
- Casella, G. and Berger, R. L. (2002). *Statistical Inference*, 2nd ed. Duxbury. (Comprehensive source for estimation and testing problems.)
- Robert, C. P. (2007). *The Bayesian Choice*, 2nd ed. Springer. (Problems 8.x.)
- Schervish, M. J. (1995). *Theory of Statistics*. Springer. (Asymptotic theory, BvM, contiguity.)
- Billingsley, P. (1999). *Convergence of Probability Measures*, 2nd ed. Wiley. (Weak convergence, Donsker, tightness.)
