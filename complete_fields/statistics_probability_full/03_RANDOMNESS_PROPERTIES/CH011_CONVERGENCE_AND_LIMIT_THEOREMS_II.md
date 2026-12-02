---
domain_id: STAT-03-011
title: Convergence and Limit Theorems II — Delta Method, Functional CLT, Extreme Values
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p03
keywords: [delta method, functional central limit theorem, Donsker theorem, invariance principle, Brownian motion, extreme value theorem, generalized extreme value distribution, domains of attraction, Fisher-Tippett, tail index, applications in statistics]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/03_RANDOMNESS_PROPERTIES/CH011_CONVERGENCE_AND_LIMIT_THEOREMS_II.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Convergence and Limit Theorems II — Delta Method, Functional CLT, Extreme Values

## Abstract

This chapter completes the treatment of convergence and limit theorems. It develops the delta method — the linearization that turns joint asymptotic normality of estimators into asymptotic normality of smooth functions of them — including its multivariate form and second-order refinements; the functional central limit theorem and invariance principle, which upgrade convergence of random vectors to convergence of entire stochastic processes; and the extreme-value theory that describes the limiting laws of maxima and exceedances, including the three domains of attraction of the generalized extreme value distribution and their tail-index characterization. Throughout, the focus is on the exact conditions under which each theorem applies and on the statistical applications — confidence intervals, tests, resampling justification, and extreme-event modeling — that make these theorems indispensable.

## Keywords

Delta method, functional CLT, Donsker invariance principle, Skorokhod space, extreme value theorem, GEV distribution, Fréchet/Weibull/Gumbel domains, tail index, Hill estimator, applications.

## 1. The Delta Method

The CLT gives asymptotic normality of √n(θ̂ₙ − θ). Statistics rarely wants θ̂ₙ itself but a smooth function g(θ̂ₙ) — a variance-stabilized statistic, a predicted probability, a ratio of means. The delta method linearizes g.

**Theorem 1.1 (Univariate delta method).** Let √n(θ̂ₙ − θ) →ᵈ N(0, σ²) and let g: ℝ → ℝ be differentiable at θ with g'(θ) ≠ 0. Then

  √n( g(θ̂ₙ) − g(θ) ) →ᵈ N(0, [g'(θ)]² σ²).

Proof: write g(θ̂ₙ) − g(θ) = g'(θ)(θ̂ₙ − θ) + Rₙ where Rₙ = o(|θ̂ₙ − θ|) by differentiability (Taylor with remainder: Rₙ/(θ̂ₙ − θ) → 0 whenever θ̂ₙ → θ, which holds in probability since θ̂ₙ − θ = O_p(n^{−1/2})). Then √n·Rₙ = o_p(1)·O_p(1)·... more precisely √n Rₙ = (Rₙ/(θ̂ₙ−θ))·√n(θ̂ₙ−θ) →ᵖ 0 since the first factor →ᵖ 0 and the second is O_p(1). By Slutsky, √n(g(θ̂ₙ)−g(θ)) = g'(θ)·√n(θ̂ₙ−θ) + o_p(1) →ᵈ N(0, g'(θ)²σ²). ∎

If g'(θ) = 0 the first-order term vanishes and the limit is typically non-normal (chi-square-type or higher-order); second-order delta methods give the correct limit.

**Theorem 1.2 (Multivariate delta method).** Let √n(θ̂ₙ − θ) →ᵈ N_d(0, Σ) with θ ∈ ℝᵈ, and let g: ℝᵈ → ℝᵏ be differentiable at θ with Jacobian matrix G = ∂g/∂θᵀ|_θ (k × d). Then

  √n( g(θ̂ₙ) − g(θ) ) →ᵈ N_k(0, GΣGᵀ).

Proof identical: g(θ̂ₙ) − g(θ) = G(θ̂ₙ − θ) + o_p(n^{−1/2}) by the multivariate Taylor theorem (mean value form), multiply by √n and apply Slutsky + CMT. ∎

**Example 1.3 (Ratio of means).** For i.i.d. pairs (Xᵢ, Yᵢ) with means (μ_X, μ_Y), the sample means satisfy joint CLT with covariance matrix of (X, Y). For R = Ȳ/X̄ estimating r = μ_Y/μ_X (μ_X ≠ 0): g(x, y) = y/x has gradient (∂g/∂x, ∂g/∂y) = (−y/x², 1/x), so at the means G = (−μ_Y/μ_X², 1/μ_X) = (−r/μ_X, 1/μ_X). Then √n(R − r) →ᵈ N(0, (σ_X² r² − 2rσ_{XY} + σ_Y²)/μ_X²) — the standard delta-method variance for a ratio, used throughout survey sampling and epidemiology (risk ratios).

**Example 1.4 (Log transform / variance stabilization).** For θ > 0 estimated by θ̂ with asymptotic variance σ²/n, log θ̂ has asymptotic variance σ²/(nθ²) — the log transform stabilizes variance when the relative error is constant. This is why log-transformed confidence intervals (θ̂·exp(±z_{α/2}·SE(θ̂)/θ̂)) are preferred for positive parameters: they respect positivity and improve coverage for skewed sampling distributions.

**Second-order delta method.** When g'(θ) = 0 or when refining Edgeworth-type expansions, include the quadratic term: g(θ̂) − g(θ) ≈ g'(θ)(θ̂−θ) + ½g''(θ)(θ̂−θ)²; if g'(θ) = 0 and g''(θ) ≠ 0, n(g(θ̂)−g(θ)) →ᵈ (σ²/2)g''(θ)·χ²₁ — a scaled chi-square limit. This arises for variance estimation (g = square) and degenerate cases in testing.

## 2. The Functional Central Limit Theorem

Classical CLT concerns a single sum; many statistical problems involve entire sample paths — empirical distribution functions, partial sums, sample paths of Markov chains, survival curves.

**Setup.** Let X₁, X₂,… be i.i.d. with E[X] = 0, Var = σ², and define the partial-sum process

  Sₙ(t) = (1/(σ√n)) Σᵢ₌₁^{⌊nt⌋} Xᵢ,   t ∈ [0, 1].

This is a random element of the space D[0,1] of right-continuous functions with left limits (cadlag), equipped with the Skorokhod J₁ topology — the standard topology for convergence of processes with jumps. The space D[0,1] is Polish under J₁ (complete separable metric space), so the portmanteau theorem and Prohorov's theorem apply in full generality.

**Theorem 2.1 (Donsker's invariance principle / functional CLT).** The processes Sₙ(·) converge weakly in D[0,1] to standard Brownian motion B(·):

  Sₙ ⇒ B   in D[0,1] with J₁ topology.

"Weak convergence" of processes means convergence of all finite-dimensional distributions plus tightness (equicontinuity in probability): for each fixed t₁<…<tₖ, (Sₙ(t₁),…,Sₙ(tₖ)) →ᵈ (B(t₁),…,B(tₖ)) — which is just the multivariate CLT applied to block sums — and the sequence is tight because increments over small intervals have small variance uniformly in n. The fidi convergence is CLT; tightness upgrades it to process convergence.

**Proof sketch.** Finite-dimensional convergence follows from the multivariate CLT (increments over disjoint intervals are independent sums). Tightness in D[0,1]: use the criterion of Billingsley — it suffices to control the modulus of continuity w''(δ) = sup over partitions of max |increment|; for partial sums, E[max increment over intervals of length δ] ≤ C√δ by Kolmogorov-type maximal inequalities (the same maximal inequality underlying the Hartman–Wintner LIL). Since Brownian motion is uniformly continuous, tightness + fidi convergence ⇒ weak convergence. ∎

**Consequences via continuous mapping.** Once Sₙ ⇒ B, every continuous functional of the path converges: sup_t |Sₙ(t)| ⇒ sup_t |B(t)| (the distribution of the Kolmogorov–Smirnov statistic!), ∫Sₙ² ⇒ ∫B², and Sₙ(1) ⇒ B(1) ~ N(0,1) recovers the ordinary CLT. The CMT on path space turns the functional CLT into concrete distributional limits for complicated statistics — this is the theoretical foundation of the bootstrap and of goodness-of-fit tests.

**Extensions.** For non-i.i.d. data, the invariance principle holds under Lindeberg-type conditions on the summands or under mixing/weak-dependence conditions (e.g., α-mixing with summable rates — Philipp–Stout). For random vectors, Sₙ converges to Brownian motion in ℝᵈ with covariance Σ. For martingale difference arrays, the martingale FCLT (Hall–Heyde) gives Brownian limits under conditional variance conditions — the basis of asymptotics for stochastic approximation and GARCH-type models.

## 3. Applications of the Delta Method and FCLT

**Delta method applications.** (i) Confidence intervals for functions of parameters: if √n(θ̂−θ) →ᵈ N(0,σ²), then g(θ) has CI g(θ̂) ± z_{α/2}|g'(θ̂)|σ̂/√n by Slutsky. (ii) Variance stabilization: arcsin transform for proportions, Fisher's z for correlations. (iii) Standard errors for ratios, products, and predicted values via the Jacobian — the computational heart of the "delta method" in statsmodels/Stata `nlcom`. (iv) Hypothesis tests on nonlinear restrictions via Wald statistics with GΣGᵀ.

**FCLT applications.** (i) Empirical process theory: the empirical CDF process √n(Fₙ(x) − F(x)) converges weakly to a Brownian bridge — the basis of the Kolmogorov–Smirnov test, Anderson–Darling test, and bootstrap validity for empirical processes (Part XI). (ii) Sequential analysis: partial-sum processes crossing boundaries give sequential tests and confidence sequences (Part XX). (iii) Time series: partial sums of stationary ergodic sequences converge to Brownian motion under weak dependence — the basis of unit-root asymptotics, cointegration tests, and HAC standard errors (Part X). (iv) The bootstrap: consistency of the bootstrap for smooth functionals follows from weak convergence in D[0,1] plus the continuous mapping theorem.

**Worked example (delta method for a probability).** Suppose a classifier's accuracy p is estimated by p̂ from n test points with p̂ ~ asymptotically N(p, p(1−p)/n). The log-odds transform g(p) = log(p/(1−p)) has g'(p) = 1/(p(1−p)), so √n(logit(p̂) − logit(p)) →ᵈ N(0, 1/(p(1−p))) — variance *increases* near the boundaries, correctly reflecting that p̂ is hardest to pin down when p is near 0 or 1. This is exactly why logistic-regression Wald intervals on the logit scale outperform naive intervals on the probability scale.

**Stronger forms of the invariance principle.** The FCLT can be strengthened to *almost-sure* (strong) invariance: the partial-sum process can be *re-embedded* on the same probability space as a Brownian motion so that sup_t |Sₙ(t) − B(t)| = o(n^{−1/4+ε}) a.s. (the Hungarian construction / KMT approximation, Komlós–Major–Tusnády 1975/76). This strong approximation yields the law of the iterated logarithm (LIL): limsup Sₙ/(√(2n log log n)) = σ a.s., and it powers change-point detection, sequential change detection (CUSUM procedures), and the analysis of algorithms on random inputs where one needs pathwise, not just distributional, control.

**Martingale and dependent extensions.** For martingale difference arrays the martingale FCLT (Hall–Heyde 1980, *Martingale Limit Theory*) gives Brownian limits under conditional Lindeberg and conditional variance conditions; for stationary ergodic sequences with summable covariances the FCLT holds with long-run variance σ² = Var(X₀) + 2Σ Cov(X₀,Xₖ). These extensions are what make the invariance principle applicable to GARCH models, Markov chains, and mixing time series — the dependent-data versions underpin HAC inference in econometrics (Part X).

## 4. Second-Order Refinements: Edgeworth Expansions

The delta method is first-order; when the CLT approximation is too crude — moderate n, large skewness — Edgeworth expansions refine it. For i.i.d. standardized summands with finite third moment, the CDF of the normalized sum admits

  F_n(x) = Φ(x) − (κ₃/(6σ³√n))(x² − 1)φ(x) + O(1/n),

where κ₃ is the third cumulant (skewness) of X − μ. The correction term is a Hermite-polynomial-weighted Gaussian density — it shifts probability mass according to the sign of skewness. Edgeworth expansions justify *bootstrap-t* intervals, Cornish–Fisher quantile corrections (used to invert CLT for better small-sample confidence intervals), and saddlepoint approximations — all built on cumulant expansions of the mgf. The same expansion applied to g(θ̂ₙ) via the delta method gives second-order accurate confidence intervals (Hall, *The Bootstrap and Edgeworth Expansion*).

## 5. Extreme Value Theory

Where the CLT describes sums, extreme value theory (EVT) describes *maxima and exceedances* — the statistics of rare events.

**Theorem 4.1 (Fisher–Tippett–Gnedenko).** Let X₁, X₂,… be i.i.d. with CDF F. There exist normalizing constants aₙ > 0, bₙ such that

  (Mₙ − bₙ)/aₙ →ᵈ G,

where Mₙ = max(X₁,…,Xₙ), if and only if F belongs to the *domain of attraction* of a nondegenerate G. The only possible limits G are the *generalized extreme value* (GEV) distributions:

  G_ξ(x) = exp( −(1 + ξx)^{−1/ξ} ),   1 + ξx > 0,

with the case ξ = 0 interpreted as the limit G₀(x) = exp(−e^{−x}) (Gumbel). The three families:

- **Fréchet (ξ > 0):** heavy-tailed, G_ξ(x) = exp(−x^{−1/ξ}) for x > 0. Domain: distributions with regularly varying tails, P(X > x) ~ x^{−1/ξ}L(x) — Pareto-type tails. Includes all distributions with finite 1/ξ moment... precisely: tail index γ = 1/ξ.
- **Weibull (ξ < 0):** bounded above (finite endpoint x*), G_ξ(x) = exp(−(−x)^{−1/ξ}) for x < 0. Domain: distributions with finite right endpoint and tail P(X* − X > t) ~ t^{−1/ξ}L(t) near the endpoint — e.g., Beta, uniform-type boundaries.
- **Gumbel (ξ = 0):** exp(−e^{−x}) on ℝ. Domain: exponential-type tails — normal, exponential, gamma, lognormal (the "medium-tailed" case where P(X > x) decays faster than any power but slower than exponential in log scale... precisely where −log(−log F) is von Mises / self-neglecting).

The theorem is an exact analogue of the CLT: just as sums have Gaussian (and stable) limits, maxima have only the GEV family as possible nondegenerate limits — *the* extreme value theorem.

**Proof idea (Gumbel case).** For exponential-type tails, choose bₙ = F⁻¹(1 − 1/n) and aₙ = mean residual life at bₙ; the exceedances over bₙ converge to exponential, and the number of exceedances is asymptotically Poisson; the maximum is the largest exceedance, giving Gumbel. The general proof uses the *tail quantile function* U(t) = F⁻¹(1 − 1/t) and Karamata's theory of regular variation: F is in a GEV domain iff U is regularly varying (Fréchet/Weibull) or self-neglecting (Gumbel), with the extreme-value index γ = lim tU'(t)/U(t) determining ξ = γ.

**Peaks-over-threshold and exceedances.** The GPD (generalized Pareto distribution) describes excesses over a high threshold u: P(X − u > y | X > u) ≈ (1 + ξy/β)^{−1/ξ} — the same ξ appears, linking maxima and exceedances (Pickands–Balkema–de Haan theorem). This is the basis of POT estimation in practice.

**Applications.** (i) *Finance and insurance:* Value-at-Risk and Expected Shortfall at extreme quantiles use GEV/GPD fits; the Fréchet domain (ξ > 0) models heavy-tailed returns — precisely where Gaussian VaR fails. (ii) *Hydrology:* flood return levels — the 100-year flood is the 0.99 quantile of the annual-max GEV fit. (iii) *Climate science:* extreme temperature/precipitation attribution. (iv) *Engineering:* material strength, fatigue life, structural loads. (v) *Reliability:* failure-time extremes (Part XII). (vi) Estimation: maximum likelihood for GEV, Hill estimator for the tail index γ in the Fréchet domain (γ̂ = (1/k)Σ log(X_{(n−i+1)}/X_{(n−k)}) over top k order statistics), Pickands estimator — with asymptotic normality of estimators studied via the delta method and MLE theory.

**Connection to sums.** Both CLT and EVT are "only these limits are possible" theorems: normalized sums → stable laws (Gaussian when variance finite); normalized maxima → GEV. The tail index ξ governs both the domain of attraction and the finiteness of moments: for Fréchet with index γ, moments of order ≥ 1/γ are infinite — the same heavy tail that produces non-Gaussian maxima produces infinite-variance sums.

**Point process of exceedances.** Beyond the single maximum, the exceedances over a high threshold u, properly normalized, converge to a *Poisson point process* on (0, ∞) with intensity measure Λ(dx) = ξ⁻¹x^{−1/ξ−1}dx in the Fréchet domain (de Haan–Resnick). This gives the full extremal process: the number of exceedances is asymptotically Poisson, their sizes are i.i.d. GPD, and the largest is GEV — unifying maxima, exceedances, and counts of extremes into one limit object. It is the rigorous basis of peaks-over-threshold modeling and of extreme-value copulas for multivariate tails.

**Worked example (return levels).** Suppose annual flood maxima follow a fitted GEV with parameters (ξ = 0.2, μ = 40, σ = 8) (discharge units). The T-year return level z_T solves P(M ≤ z_T) = 1 − 1/T: G(z_T) = 1 − 1/T ⇒ z_T = μ + (σ/ξ)[(−log(1−1/T))^{−ξ} − 1]. For T = 100: −log(0.99) ≈ 0.01005, raised to −0.2 gives ≈ 2.51, so z₁₀₀ ≈ 40 + 40·(2.51 − 1) ≈ 100.4. The 100-year flood is thus ~100 units — a quantity computable only because the GEV limit theorem guarantees the fitted GEV is the correct asymptotic model regardless of the underlying daily-flow distribution.

**Multivariate extremes.** For d-dimensional observations, componentwise maxima converge to *multivariate extreme value distributions* characterized by an exponent measure and *extremal dependence coefficients* — the max-stable laws. Unlike the Gaussian copula (asymptotically independent in the tails), extreme-value copulas capture tail dependence: the probability that two variables are simultaneously extreme does not vanish. This distinction is critical in portfolio risk, where assuming asymptotic independence understates joint crash risk — a well-documented failure in Gaussian copula models during 2008 (Embrechts et al.).

## 6. Conclusion / Synthesis

The delta method converts asymptotic normality through smooth transformations via the Jacobian — the computational engine of applied asymptotics. The functional CLT lifts convergence from vectors to paths in D[0,1], making possible the analysis of empirical processes, sequential methods, and resampling. Extreme value theory completes the picture: maxima have only the GEV family as possible limits, classified by the tail index into Fréchet (heavy), Weibull (bounded), and Gumbel (exponential-type) domains. Together with CH010, these theorems form the complete toolkit of classical asymptotic probability: LLN for averages, CLT for fluctuations, delta method for functions of estimators, FCLT for processes, EVT for extremes — each with precise conditions and rates, each indispensable in modern statistical practice.

## Cross-References

- Chapter CH010 (Convergence and Limit Theorems I; STAT-03-010) — convergence modes, LLN, CLT, Berry–Esseen
- Chapter CH008 (Expectation and Moments; STAT-03-008) — moments, mgf, cumulants used in proofs
- Chapters CH014 (Conditional Expectation and Martingales; STAT-04-014) and CH015 (Stochastic Processes; STAT-04-015) — Brownian motion, martingale FCLT, dependent-data extensions
- Part VI statistical inference (STAT-06) — delta-method standard errors, MLE asymptotics
- Part X time series (STAT-10) — unit roots, HAC, functional CLT in dependent data
- Part XI nonparametric (STAT-11) — empirical process, bootstrap
- Part XII survival/reliability/extremes (STAT-12) — EVT applications, tail estimation

## References / Further Reading

- van der Vaart, A. W. (1998). *Asymptotic Statistics*. Cambridge. — delta method, M-estimators, empirical processes.
- Billingsley, P. (1999). *Convergence of Probability Measures*, 2nd ed. Wiley. — D[0,1], Skorokhod topology, weak convergence.
- Durrett, R. (2019). *Probability: Theory and Examples*, 5th ed. Cambridge. — FCLT and invariance principle.
- Hall, P. and Heyde, C. C. (1980). *Martingale Limit Theory and Its Application*. Academic Press. — martingale FCLT.
- Resnick, S. I. (2007). *Heavy-Tail Phenomena: Probabilistic and Statistical Modeling*. Springer. — extreme value theory.
- Embrechts, P., Klüppelberg, C., and Mikosch, T. (1997). *Modelling Extremal Events for Insurance and Finance*. Springer. — EVT applications.
- de Haan, L. and Ferreira, A. (2006). *Extreme Value Theory: An Introduction*. Springer. — rigorous EVT treatment.
- Leadbetter, M. R., Lindgren, G., and Rootzén, H. (1983). *Extremes and Related Properties of Random Sequences and Processes*. Springer.
