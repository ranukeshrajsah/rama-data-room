---
domain_id: STAT-25-098
title: Probability Theorem Library II — Inequalities, Convergence, Limit Theorems, Martingales and Stochastic Calculus
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p25-27-v2
keywords: [Chebyshev, Cantelli, Chernoff, Hoeffding, Bernstein, McDiarmid, Azuma, Markov inequality, laws of large numbers, central limit theorem, Berry-Esseen, martingale convergence, optional stopping, Ito lemma, Girsanov, ergodic theorem]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/25_THEOREM_PROOF_LIBRARY/CH098_PROBABILITY_THEOREMS_INEQUALITIES_LIMIT_THEOREMS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Probability Theorem Library II — Inequalities, Convergence, Limit Theorems, Martingales and Stochastic Calculus

## Abstract

The second probability theorem library installment archives the inequality families, convergence modes, and limit theorems that convert probability axioms into quantitative guarantees. It states Markov, Chebyshev, Cantelli, Cauchy–Schwarz, Hölder, Minkowski, and the Chernoff–Hoeffding–Bernstein–McDiarmid–Azuma concentration bounds with proofs or proof sketches; the four modes of convergence with their relationships; the weak and strong laws of large numbers; the classical, Lindeberg–Feller, Lyapunov, and martingale central limit theorems with Berry–Esseen rates; the multivariate CLT; the delta method; the functional CLT; martingale convergence, optional stopping, and Doob's inequalities; and the stochastic-calculus results — Itô's lemma, quadratic variation, Girsanov's theorem, Feynman–Kac, and ergodic theorems. Each entry records assumptions, boundary cases, and where the result is used elsewhere in the corpus.

## Keywords

Chebyshev, Cantelli, Chernoff, Hoeffding, Bernstein, McDiarmid, Azuma, laws of large numbers, central limit theorem, Berry-Esseen, martingale convergence, optional stopping, Itô lemma, Girsanov, ergodic theorem.

## 1. Moment Inequalities

**Theorem 1.1 (Chebyshev's inequality).** For $X$ with mean $\mu$ and finite variance, $P(|X - \mu| \ge k\sigma) \le 1/k^2$ for $k > 0$, where $\sigma^2 = \mathrm{Var}(X)$. Proof: apply Markov's inequality (CH097, Thm 4.5) to $(X-\mu)^2 \ge 0$ with $a = k^2\sigma^2$. $\square$ Chebyshev needs only two moments and gives a *distribution-free* bound — the reason it is quoted constantly in textbooks — but the bound is weak: $P(|X-\mu| \ge \sigma) \le 1$, vacuous for $k=1$.

**Theorem 1.2 (Cantelli's one-sided inequality).** $P(X - \mu \ge k\sigma) \le 1/(1+k^2)$ for $k > 0$. Proof: apply Markov to $(X-\mu + t)^2$ and optimize over $t \ge 0$, or the standard exponential-moment-free argument via $P(X-\mu \ge a) \le P((X-\mu+t)^2 \ge (a+t)^2)$ and minimize over $t$. $\square$ The one-sided bound is roughly twice as good as Chebyshev's two-sided bound and is the prototype of one-sided deviation inequalities.

**Theorem 1.3 (Cauchy–Schwarz and Hölder).** For $p,q > 1$ with $1/p + 1/q = 1$: $E|XY| \le (E|X|^p)^{1/p}(E|Y|^q)^{1/q}$ (Hölder); $E|XY| \le \sqrt{E[X^2]E[Y^2]}$ (Cauchy–Schwarz, the case $p=q=2$); and Minkowski's inequality $(E|X+Y|^p)^{1/p} \le (E|X|^p)^{1/p} + (E|Y|^p)^{1/p}$ makes $\|X\|_p = (E|X|^p)^{1/p}$ a norm on $L^p$. Proofs are standard: Hölder follows from Young's inequality $ab \le a^p/p + b^q/q$ after normalizing; Minkowski follows from Hölder applied to the expansion of $|X+Y|^p$. $\square$ These are the metric structure of $L^p$ spaces used throughout measure-theoretic probability and functional analysis (Part IV, Part XXIX).

**Theorem 1.4 (Lyapunov's inequality).** For $0 < r < s$, $(E|X|^r)^{1/r} \le (E|X|^s)^{1/s}$ — moments are nondecreasing in their order, by Jensen applied to $x \mapsto x^{s/r}$. $\square$

## 2. Exponential and Concentration Inequalities

The Chernoff method: bound a tail probability by an exponential Markov inequality, $P(X \ge a) = P(e^{tX} \ge e^{ta}) \le e^{-ta}E[e^{tX}]$ for $t>0$, then optimize over $t$. All results below are [ESTABLISHED]; they are the workhorses of high-dimensional probability, learning theory (Part XV), and sequential analysis (Part XX).

**Theorem 2.1 (Chernoff/Hoeffding for bounded variables).** Let $X_1,\dots,X_n$ be independent with $X_i \in [a_i, b_i]$, $S_n = \sum_i (X_i - E[X_i])$. Then for $t > 0$,
$$P(S_n \ge t) \le \exp\left(-\frac{2t^2}{\sum_i (b_i-a_i)^2}\right).$$
Proof: for each $X_i$, Hoeffding's lemma gives $E[e^{s(X_i - EX_i)}] \le \exp(s^2(b_i-a_i)^2/8)$ (convexity of $e^{sx}$ bounds the mgf by that of a two-point variable on $\{a_i,b_i\}$ with the same mean; then optimize). Independence multiplies mgfs; Chernoff with optimal $s = 4t/\sum(b_i-a_i)^2$ yields the bound. $\square$ For Bernoulli($p$) variables this gives $P(\bar X_n - p \ge \varepsilon) \le e^{-2n\varepsilon^2}$ — the inequality underlying Hoeffding's (1963) treatment of sampling without replacement and the classic "30 samples per stratum" heuristics.

**Theorem 2.2 (Bernstein's inequality).** If $|X_i| \le M$ a.s., $E[X_i]=0$, $\sum_i E[X_i^2] = v$, then $P(S_n \ge t) \le \exp\left(-\frac{t^2/2}{v + Mt/3}\right)$. Bernstein interpolates between sub-Gaussian ($t \ll v/M$) and sub-exponential ($t \gg v/M$) regimes; it is the correct tool when variables are bounded but variances vary — used in matrix concentration (Vershynin 2018) and empirical-process theory.

**Theorem 2.3 (McDiarmid's bounded-differences inequality).** Let $X = f(X_1,\dots,X_n)$ with independent inputs and suppose changing coordinate $i$ changes $f$ by at most $c_i$: $|f(x) - f(x')| \le c_i$ when $x,x'$ differ only in coordinate $i$. Then $P(f - Ef \ge t) \le \exp(-2t^2/\sum_i c_i^2)$. Proof: martingale decomposition — expose coordinates one at a time, $Z_i = E[f\mid X_1,\dots,X_i] - E[f\mid X_1,\dots,X_{i-1}]$ forms a martingale difference sequence with $|Z_i| \le c_i$; apply Azuma. $\square$ McDiarmid's inequality is the foundation of generalization bounds for algorithms (Part XV): if a learning algorithm's output changes by at most $c_i$ when training point $i$ is replaced, its expected risk concentrates — the method-of-bounded-differences technique.

**Theorem 2.4 (Azuma–Hoeffding for martingales).** If $M_n$ is a martingale with differences $|M_i - M_{i-1}| \le c_i$ a.s., then $P(M_n - M_0 \ge t) \le \exp(-2t^2/\sum c_i^2)$. Proof identical to McDiarmid via the martingale structure — Azuma is the special case where bounded differences are assumed pathwise. Applications: Doob's maximal inequality dual, sequential testing boundaries (Part XX), and the analysis of stochastic approximation algorithms.

**Remark 2.5 (Sub-Gaussianity and Orlicz norms).** The modern formulation: a centered variable $X$ is sub-Gaussian with parameter $\sigma$ if $E[e^{tX}] \le e^{\sigma^2t^2/2}$; sums of independent sub-Gaussians are sub-Gaussian with $\sigma^2 = \sum\sigma_i^2$; Hoeffding, Bernstein, and matrix Bernstein (Tropp 2015) are all instances. The Orlicz-$\psi_2$/$\psi_1$ norms formalize "sub-Gaussian tail" and "sub-exponential tail"; [ESTABLISHED] in Vershynin (2018) *High-Dimensional Probability*.

## 3. Convergence of Random Variables

**Definition 3.1.** Four modes for $X_n \to X$: (a.s.) $X_n(\omega) \to X(\omega)$ for a.e. $\omega$; in probability $P(|X_n - X| > \varepsilon) \to 0$ for all $\varepsilon > 0$; in $L^p$, $E|X_n - X|^p \to 0$; in distribution $F_{X_n}(x) \to F_X(x)$ at all continuity points of $F_X$.

**Theorem 3.2 (Relationships).** a.s. $\Rightarrow$ in probability $\Rightarrow$ in distribution; $L^p \Rightarrow$ in probability; convergence in distribution does not imply convergence in probability (take $X_n = X$ on an event of probability 1/2 and $X_n = -X$ otherwise — converges in distribution to a symmetric limit but not in probability unless $X$ symmetric-degenerate). Proofs are standard; the counterexample is the canonical illustration that distributional convergence is the weakest useful mode. $\square$ [ESTABLISHED]

**Theorem 3.3 (Slutsky's theorem).** If $X_n \Rightarrow X$ and $Y_n \to c$ in probability (constant $c$), then $X_n + Y_n \Rightarrow X + c$, $X_n Y_n \Rightarrow cX$, and $X_n/Y_n \Rightarrow X/c$ for $c \ne 0$. More generally, if $(X_n, Y_n) \Rightarrow (X,Y)$ jointly then continuous maps preserve convergence (continuous mapping theorem). Proof: use the characterization of weak convergence via bounded continuous test functions and uniform continuity on compacts. $\square$ Slutsky is invoked in essentially every asymptotic argument — it is why $\sqrt{n}(\hat\theta - \theta)/\hat\sigma$ has the same limit as the version with true $\sigma$ (CH099, Wald asymptotics).

**Theorem 3.4 (Portmanteau theorem).** $X_n \Rightarrow X$ iff $E[g(X_n)] \to E[g(X)]$ for all bounded continuous $g$, iff $\limsup P(X_n \in F) \le P(X \in F)$ for all closed $F$, iff $P(X_n \in G) \to P(X \in G)$ for all continuity sets $G$. This equivalence is the working definition of weak convergence used in empirical-process theory.

**Theorem 3.5 (Fatou, monotone, dominated convergence).** For nonnegative $X_n$: $E[\liminf X_n] \le \liminf E[X_n]$ (Fatou). If $X_n \uparrow X$ a.s. then $E[X_n] \uparrow E[X]$ (monotone convergence — permits infinite limits). If $X_n \to X$ a.s., $|X_n| \le Y$ with $E[Y]<\infty$, then $E[X_n] \to E[X]$ (dominated convergence). These three are the entire toolkit for exchanging limits and expectations; they are why integrability hypotheses appear in every convergence theorem below.

## 4. Laws of Large Numbers

**Theorem 4.1 (Weak LLN — Khinchin).** For i.i.d. $X_i$ with finite mean $\mu$, $\bar X_n \to \mu$ in probability. Proof via characteristic functions: $\varphi_{\bar X_n}(t) = \varphi_X(t/n)^n \to e^{it\mu}$ using $\varphi_X(t) = 1 + it\mu + o(t)$. $\square$ [ESTABLISHED — Khinchin 1929]

**Theorem 4.2 (Strong LLN — Kolmogorov).** Under the same hypotheses, $\bar X_n \to \mu$ almost surely. Proof strategy: truncate at level $n$ ($Y_i = X_i\mathbf{1}_{|X_i|\le n}$), apply Borel–Cantelli to the truncation error using $\sum_n P(|X_n| > n) \le E|X| < \infty$ and Kronecker's lemma $\sum_n Y_i/n$ converges a.s., then $\bar X_n \to \mu$ follows. $\square$ [ESTABLISHED — Kolmogorov 1933]

**Theorem 4.3 (LLN for dependent/heterogeneous data).** (i) *Chebyshev LLN*: uncorrelated $X_i$ with $\frac{1}{n^2}\sum_i \mathrm{Var}(X_i) \to 0$ gives $\bar X_n - \overline{EX}_n \to 0$ in probability. (ii) *Ergodic theorem*: for a stationary ergodic process, time averages converge a.s. to the space expectation — the foundation of statistical mechanics and of ergodic theory in stochastic processes (Part IV). (iii) *Weak LLN under only first moments* holds for i.i.d. and more generally under uniform integrability conditions (Eagleson 1976). Boundary: the strong LLN requires $E|X|<\infty$; without it, $\bar X_n$ can diverge or oscillate (Cauchy sample means are Cauchy-distributed for all $n$ — the sample mean of Cauchy data never stabilizes).

## 5. Central Limit Theorems

**Theorem 5.1 (Classical CLT).** For i.i.d. $X_i$ with mean $\mu$ and finite variance $\sigma^2$, $\sqrt{n}(\bar X_n - \mu)/\sigma \Rightarrow N(0,1)$. Proof (Lindeberg's swapping/characteristic-function method): the standardized sum has mgf/characteristic function $[\varphi((t/\sqrt{n}\sigma))]^n$; expand $\log\varphi$ to second order using $E[X]=\mu$, $\mathrm{Var}=\sigma^2$; the limit is $e^{-t^2/2}$. $\square$ [ESTABLISHED — de Moivre–Laplace for Bernoulli (1733/1812), Lyapunov (1901) for general i.i.d., Lindeberg (1922) and Feller (1946) for triangular arrays.]

**Theorem 5.2 (Lindeberg–Feller CLT for triangular arrays).** Let $X_{ni}$, $i=1,\dots,k_n$ be row-wise independent with $E[X_{ni}]=0$, $\sum_i \mathrm{Var}(X_{ni}) = 1$. If the Lindeberg condition holds — for every $\varepsilon>0$, $\sum_i E[X_{ni}^2\mathbf{1}_{|X_{ni}|>\varepsilon}] \to 0$ — then $\sum_i X_{ni} \Rightarrow N(0,1)$. The condition says no single summand contributes a nonvanishing share of the variance; it is essentially necessary (Feller). Lyapunov's condition $\sum_i E|X_{ni}|^{2+\delta} \to 0$ for some $\delta>0$ is a simpler sufficient condition. [ESTABLISHED]

**Theorem 5.3 (Berry–Esseen bound).** Under i.i.d. hypotheses with finite third moment $\rho = E|X-\mu|^3 < \infty$, $\sup_x |F_n(x) - \Phi(x)| \le C\rho/(\sigma^3\sqrt{n})$ with universal $C \le 0.4748$ (best current constants ~0.45–0.56; Shevtsova 2010). The bound is uniform in $x$ and gives the *rate* $O(n^{-1/2})$ for the normal approximation — crucial for justifying normal approximations in finite samples and for Edgeworth expansions. [ESTABLISHED]

**Theorem 5.4 (Multivariate CLT).** For i.i.d. random vectors $X_i \in \mathbb{R}^d$ with mean $\mu$ and covariance $\Sigma$ positive definite, $\sqrt{n}(\bar X_n - \mu) \Rightarrow N_d(0,\Sigma)$. Proof via Cramér–Wold: a random vector converges in distribution iff every linear combination does; apply the univariate CLT to $a^\top X_i$. $\square$ This is the theorem behind all asymptotic normality of M-estimators (CH099).

**Theorem 5.5 (Delta method).** If $\sqrt{n}(\hat\theta_n - \theta) \Rightarrow N(0,\sigma^2)$ and $g$ is differentiable at $\theta$ with $g'(\theta) \ne 0$, then $\sqrt{n}(g(\hat\theta_n) - g(\theta)) \Rightarrow N(0, g'(\theta)^2\sigma^2)$. Proof: Taylor expand $g(\hat\theta_n) = g(\theta) + g'(\theta)(\hat\theta_n - \theta) + o_p(|\hat\theta_n-\theta|)$; the remainder is $o_p(1)$ after scaling by $\sqrt{n}$; apply Slutsky. $\square$ The delta method converts asymptotic normality of estimators into asymptotic normality of functions of them — used for log-odds ratios, relative risks, transformations in GLMs (CH103), and the standard errors of predicted probabilities. For vector-valued $g$, the gradient replaces $g'$ giving covariance $\nabla g^\top \Sigma \nabla g$.

**Theorem 5.6 (Martingale CLT).** For a martingale difference sequence $D_{ni}$ with conditional variance $\sum_i E[D_{ni}^2 \mid \mathcal{F}_{i-1}] \xrightarrow{p} \sigma^2$ and a conditional Lindeberg condition, $\sum_i D_{ni}/\sigma \Rightarrow N(0,1)$. This is the CLT that drives stochastic approximation, M-estimation with dependent data, and the analysis of adaptive algorithms (Hall & Heyde 1980). [ESTABLISHED]

**Theorem 5.7 (Functional CLT / Donsker's theorem).** For i.i.d. $X_i$ with mean 0, variance $\sigma^2$, the partial-sum process $W_n(t) = \frac{1}{\sigma\sqrt{n}}\sum_{i=1}^{\lfloor nt\rfloor} X_i$, $t\in[0,1]$, converges weakly in $D[0,1]$ to standard Brownian motion $W(t)$. Proof requires tightness plus finite-dimensional convergence (the CLT applied at each $t$); tightness is the substantive step (Billingsley 1999, §14). The FCLT is the bridge from discrete sums to continuous-path stochastic processes and underlies Brownian-motion approximations in sequential analysis and queueing (Part IV, Part X).

**Theorem 5.8 (Laws of iterated logarithm).** For i.i.d. with mean 0, variance $\sigma^2$, finite $(2+\delta)$ moment: $\limsup_{n} \frac{S_n}{\sqrt{2n\log\log n}} = \sigma$ a.s. and $\liminf = -\sigma$ a.s. (Hartman–Wintner LIL). The fluctuations of $S_n$ are asymptotically exactly of order $\sqrt{n\log\log n}$ — the precise boundary between convergence and divergence for sequential schemes; it is why naive repeated significance testing fails (the "law of the iterated logarithm" boundary for confidence sequences, Part XX).

## 6. Martingales

**Definition 6.1.** A sequence $M_n$ adapted to filtration $\{\mathcal{F}_n\}$ is a *martingale* if $E[M_n \mid \mathcal{F}_{n-1}] = M_{n-1}$; a *submartingale* if $\ge$; a *supermartingale* if $\le$. Martingale differences $D_n = M_n - M_{n-1}$ satisfy $E[D_n \mid \mathcal{F}_{n-1}] = 0$. Canonical examples: partial sums of centered independent variables; $M_n = \prod_{i\le n} f_i(X_i)/E[f_i(X_i)]$ likelihood-ratio processes; $M_n = E[X \mid \mathcal{F}_n]$ for integrable $X$ (Doob martingale).

**Theorem 6.2 (Martingale convergence theorems).** (i) *L¹-bounded martingales converge a.s. and in L¹:* if $\sup_n E|M_n| < \infty$ then $M_n \to M_\infty$ a.s. (Doob 1953). (ii) *L²-bounded martingales converge in L²* if $\sup E[M_n^2]<\infty$. (iii) *Reverse martingales* converge under the analogous conditions. These theorems are the rigorous foundation of Bayesian consistency: the posterior-mean process is a martingale under the true distribution, so posterior means converge a.s. (Diaconis & Freedman 1986; Ghosal & van der Vaart 2017). [ESTABLISHED]

**Theorem 6.3 (Doob's maximal inequalities).** For a nonnegative submartingale, $P(\max_{k\le n} M_k \ge a) \le E[M_n]/a$; for L² martingales, $E[\max_{k\le n} M_k^2] \le 4E[M_n^2]$. Proof of the first is a stopping-time decomposition: let $\tau$ be the first time $M_k \ge a$; on $\{\max M_k \ge a\}$, $M_n \ge M_\tau \ge a$ by the submartingale property, so $aP(\max \ge a) \le E[M_n\mathbf{1}_{\max\ge a}] \le E[M_n]$. $\square$ Doob's inequality converts pointwise control into uniform control — the mechanism behind anytime-valid inference (confidence sequences, Part XX).

**Theorem 6.4 (Optional stopping theorem).** If $M_n$ is a martingale and $\tau$ a stopping time with $E[\tau] < \infty$ and bounded increments (or UI conditions), then $E[M_\tau] = M_0$. Without the conditions, $E[M_\tau]$ can differ — the classic counterexample is the "double-or-nothing" martingale stopped at first success: $E[M_\tau]$ can exceed $M_0$ arbitrarily. This is why sequential tests need explicit boundaries (SPRT, group-sequential, e-processes) rather than informal peeking. [ESTABLISHED — Wald 1945]

**Theorem 6.5 (Martingale SLLN and SCLT).** For martingale differences $D_i$ with $\sum_i E[D_i^2 \mid \mathcal{F}_{i-1}]/i^2 < \infty$ a.s., $\frac{1}{n}\sum_{i\le n}D_i \to 0$ a.s.; the martingale CLT (Thm 5.6) gives asymptotic normality under conditional Lindeberg + conditional variance conditions. These are the theorems that validate inference in adaptive/online settings where data are not i.i.d. (Part XX, sequential analysis).

## 7. Stochastic Calculus and Ergodic Theory

**Theorem 7.1 (Quadratic variation of Brownian motion).** For standard Brownian motion $W(t)$, the quadratic variation $[W]_t = t$ a.s. — more precisely, for any partition with mesh $\to 0$, $\sum_j (W(t_{j+1}) - W(t_j))^2 \to t$ in probability/a.s. Unlike smooth paths, Brownian paths have infinite variation but finite quadratic variation; this is the algebraic fact that makes Itô calculus work. [ESTABLISHED — Lévy 1940]

**Theorem 7.2 (Itô's lemma).** If $X_t$ is an Itô process $dX_t = \mu_t dt + \sigma_t dW_t$ and $f \in C^{1,2}$, then
$$df(X_t) = f'(X_t)dX_t + \tfrac{1}{2}f''(X_t)d[X]_t = \left(f'\mu_t + \tfrac{1}{2}f''\sigma_t^2\right)dt + f'\sigma_t dW_t.$$
The correction term $\frac{1}{2}f''\sigma^2 dt$ — absent in ordinary calculus — is the quadratic-variation contribution and encodes Jensen's inequality in continuous time: $E[f(X_t)] \ne f(E[X_t])$ even for martingale $X_t$ (the Itô correction is the "cost of convexity"). Proof: Taylor expand $f(X_{t+h}) - f(X_t)$ to second order; first-order terms give the Itô integral, second-order terms converge to $rac{1}{2}f''[X]_t$; cross terms vanish because $dt\cdot dW = 0$ and $dt^2 = 0$ in the Itô table. $\square$ [ESTABLISHED — Itô 1944, 1951]

**Theorem 7.3 (Itô isometry and stochastic integral).** For adapted, square-integrable integrands $H$, $E[(\int_0^T H_s dW_s)^2] = E[\int_0^T H_s^2 ds]$; the Itô integral is a martingale with quadratic variation $[\int H dW]_T = \int H_s^2 ds$. This isometry is the analogue of Plancherel's theorem and is the basis of all $L^2$ stochastic analysis.

**Theorem 7.4 (Girsanov's theorem).** Let $W$ be Brownian motion under $P$ and $\theta_t$ an adapted process with $E[\exp(\frac{1}{2}\int_0^T\theta_s^2ds)] < \infty$. Define the likelihood ratio $Z_T = \exp(\int_0^T \theta_s dW_s - \frac{1}{2}\int_0^T\theta_s^2 ds)$; under the measure $Q$ with $dQ/dP = Z_T$, the process $W_t^Q = W_t - \int_0^t \theta_s ds$ is a $Q$-Brownian motion. Equivalently, drift can be removed (or added) by an equivalent change of measure. Proof idea: show $Z_t$ is a positive martingale with $E[Z_T]=1$ (Novikov's condition suffices), define $Q$, and verify the martingale problem for $W^Q$. $\square$ Girsanov is the rigorous engine of risk-neutral pricing in mathematical finance (Part XVIII), of importance sampling for diffusion simulation, and of the martingale representation theorem that underlies hedging and filtering (Part IV).

**Theorem 7.5 (Feynman–Kac formula).** For the diffusion $dX_t = \mu(X_t)dt + \sigma(X_t)dW_t$ and $u(t,x) = E[g(X_T)\mid X_t = x]$ with discount rate $r$, $u$ solves $\partial_t u + \mathcal{L}u - ru = 0$ with terminal condition $u(T,x)=g(x)$, where $\mathcal{L}$ is the generator. Conversely, solutions of the PDE have stochastic representations. This PDE–SDE duality converts expectation computations into PDE problems and back — the basis of Monte Carlo methods in finance and of the forward/backward Kolmogorov equations (Fokker–Planck) for transition densities.

**Theorem 7.6 (Ergodic theorem for stationary processes).** For a stationary ergodic process $\{X_t\}$ with $E|X_0|<\infty$, $\frac{1}{T}\int_0^T X_t dt \to E[X_0]$ a.s. (continuous time) and $\frac{1}{n}\sum_{i=1}^n X_i \to E[X_0]$ a.s. (discrete). Ergodicity — no nontrivial invariant sets — is the condition ensuring time averages equal ensemble averages; it is what licenses estimating population quantities from a single long realization, used throughout time series (Part X), Markov chains (Part IV), and statistical mechanics (Part XVIII/XXIX).

**Theorem 7.7 (Kolmogorov forward/backward equations).** For a diffusion with drift $\mu$ and diffusion coefficient $\sigma$, the transition density $p(t,x;y)$ satisfies the forward (Fokker–Planck) equation $\partial_t p = -\partial_y(\mu p) + \frac{1}{2}\partial_{yy}(\sigma^2 p)$ and the backward equation $\partial_t p + \mu(x)\partial_x p + \frac{1}{2}\sigma^2(x)\partial_{xx}p = 0$. These are the PDE formulations of diffusion dynamics, dual to the martingale problem formulation.

## 8. Boundary Cases, Counterexamples, and Dependencies

- **CLT failure:** i.i.d. Cauchy variables — the sum is Cauchy for all $n$; infinite variance destroys the CLT. Stable distributions are the correct limits (Part III, extreme values).
- **LLN without CLT:** finite mean but infinite variance gives LLN but non-normal fluctuations; the norming must be $n^{1/\alpha}$ for stable index $\alpha < 2$.
- **Convergence in distribution ≠ convergence of moments:** $X_n = n$ w.p. $1/n$, 0 otherwise converges to 0 in probability but $E[X_n] = 1 \not\to 0$ — uniform integrability is required for moment convergence.
- **Optional stopping pitfalls:** unbounded stopping times applied to unbounded martingales can produce arbitrary expectations — the formalization of "peeking" bias.
- **Itô vs Stratonovich:** the two calculi differ by a correction $\frac{1}{2}d[X,Y]$-type term; Stratonovich obeys ordinary chain rule but its integral is not a martingale in general; the choice matters physically (Part IV).

**Dependencies:** These results are used by CH099 (Wald asymptotics rest on CLT + Slutsky; bootstrap consistency on LLN for empirical processes), CH107 (simulation experiments verify CLT/LLN numerically), and throughout Parts IV (martingales, stochastic calculus), X (FCLT for Brownian approximations of partial sums), XV (concentration for generalization bounds), and XX (sequential inference).

## 9. Conclusion / Synthesis

The probability theorem library now spans the full arc from axioms to stochastic calculus. Part I (CH097) established the event algebra and moment calculus; this chapter supplies the asymptotic and martingale machinery: inequalities that convert moments into tail control; four convergence modes with precise relationships; LLNs that justify frequency interpretations; CLTs — classical, triangular-array, multivariate, martingale, functional — that generate the normal approximations on which classical inference rests; and the stochastic-calculus theorems (Itô, Girsanov, Feynman–Kac, ergodic) that extend probability to continuous time and dependent dynamics. Every statement carries explicit hypotheses; the counterexamples (Cauchy means, optional-stopping gambles, convergence-without-moments) mark the boundaries where the theorems stop applying — exactly the boundaries practitioners must respect.

## Cross-References

- Chapter 97 (Probability Theorems I: Axioms, Conditioning, Expectation; STAT-25-097)
- Chapter 14–16 (Convergence and Limit Theorems; STAT-03)
- Chapter 99 (Statistical Theorems I: Sufficiency, Information, Optimality; STAT-25-099)
- Chapter 100 (Statistical Theorems II: Asymptotics, Bootstrap, Bayes, Minimax; STAT-25-100)
- Chapter 63 (Monte Carlo and MCMC; STAT-16-063)

## References / Further Reading

- Billingsley, P. (1995). *Probability and Measure*, 3rd ed. Wiley.
- Billingsley, P. (1999). *Convergence of Probability Measures*, 2nd ed. Wiley.
- Durrett, R. (2019). *Probability: Theory and Examples*, 5th ed. Cambridge UP.
- Hall, P. and Heyde, C. C. (1980). *Martingale Limit Theory and Its Application*. Academic Press.
- Shevtsova, I. G. (2010). "An improvement of convergence rate estimates in the Lyapunov theorem." *Doklady Mathematics* 82:862–864.
- McDiarmid, C. (1989). "On the method of bounded differences." In *Surveys in Combinatorics*.
- Vershynin, R. (2018). *High-Dimensional Probability*. Cambridge UP.
- Tropp, J. A. (2015). "An introduction to matrix concentration inequalities." *Foundations and Trends in Machine Learning* 8:1–230.
- Itô, K. (1944). "Stochastic integral." *Proc. Imp. Acad. Tokyo* 20:519–524.
- Girsanov, I. V. (1960). "On transforming a certain class of stochastic processes by absolutely continuous substitution of measures." *Theory of Probability and Its Applications* 5:285–301.
- Karatzas, I. and Shreve, S. E. (1991). *Brownian Motion and Stochastic Calculus*, 2nd ed. Springer.
- Diaconis, P. and Freedman, D. (1986). "On the consistency of Bayes estimates." *Annals of Statistics* 14:1–26.
