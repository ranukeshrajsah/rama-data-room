---
domain_id: STAT-06-023
title: Interval Estimation
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p4-6
keywords: [confidence interval, coverage, pivotal quantity, profile likelihood, bootstrap interval, credible interval, prediction interval, tolerance interval, calibration]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/06_STATISTICAL_INFERENCE/CH023_INTERVAL_ESTIMATION.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Interval Estimation

## Abstract

A point estimate alone conveys no uncertainty; interval estimation quantifies it. This chapter develops confidence intervals from first principles — pivotals, exact and asymptotic constructions, profile likelihood intervals — and compares them with Bayesian credible intervals, bootstrap intervals, prediction and tolerance intervals, and simultaneous intervals. The chapter emphasizes coverage as the defining frequentist property, the conditions under which nominal coverage holds, and the calibration of interval procedures.

## Keywords

Confidence interval, coverage, pivotal quantity, profile likelihood, bootstrap interval, credible interval, prediction interval, tolerance interval, calibration.

## 1. The Confidence Interval Concept

**Definition 1.1.** A *confidence interval* for θ is a pair of statistics (L(X), U(X)) such that for a specified confidence level 1−α:

P_θ(L(X) ≤ θ ≤ U(X)) = 1−α   for all θ ∈ Θ

(the probability is over the sampling distribution of X, not over θ — θ is fixed unknown). The interval is *exact* if coverage equals 1−α for all θ; *conservative* if ≥ 1−α; *anticonservative* if <. A 95% CI that actually covers 90% of the time is anticonservative — the nominal level is a property of the procedure, verified over repeated sampling, not of any single interval.

**Two interval interpretations, one procedure.** After observing x, the interval [L(x), U(x)] either contains θ or not — there is no 95% probability that *this* interval contains θ in the frequentist sense (that would require a probability distribution over θ, i.e., Bayes). The correct statement: the *procedure* produces intervals covering θ 95% of the time across hypothetical repetitions. This is the source of persistent misinterpretation; the Bayesian *credible interval* P(θ ∈ [a,b] | x) = 0.95 does license the direct probabilistic statement but requires a prior.

**Neyman's construction.** The general recipe (Neyman 1937): for each candidate θ₀, construct an acceptance region A(θ₀) with P_{θ₀}(X ∈ A(θ₀)) = 1−α; then CI = {θ : X ∈ A(θ)} — invert the family of tests. Every reasonable CI arises this way; the duality between CIs and tests is exact.

## 2. Pivotal Quantities

**Definition 2.1.** A *pivotal quantity* (pivot) is a function Q(X, θ) whose sampling distribution does not depend on θ. If Q's distribution is known (or tabulated), quantiles q_{α/2}, q_{1−α/2} give the CI by inverting Q(X,θ) ≤ q_{1−α/2} and ≥ q_{α/2}.

**Examples.** (i) Normal mean, known σ: Z = (X̄ − μ)/(σ/√n) ~ N(0,1) ⇒ CI μ ∈ X̄ ± z_{1−α/2}σ/√n. (ii) Unknown σ: T = (X̄ − μ)/(s/√n) ~ t_{n−1} ⇒ X̄ ± t_{n−1,1−α/2} s/√n — exact under normality, wider than z-interval to account for estimated σ. (iii) Variance: (n−1)s²/σ² ~ χ²_{n−1} ⇒ CI σ² ∈ [(n−1)s²/χ²_{n−1,1−α/2}, (n−1)s²/χ²_{n−1,α/2}] — note the reversed order of chi-square quantiles because σ² is in the denominator. (iv) Proportion (large n): p̂ ± z√(p̂(1−p̂)/n) — Wilson score interval is better calibrated at small n or extreme p (see §4).

**Conditions for exactness.** Pivot-based intervals are exact only when the pivot's distribution is truly parameter-free — typically requiring normality (or known distribution) of the data. Under non-normality, t-intervals are asymptotically valid by CLT but can undercover in small skewed samples (bootstrap or transformation helps).

## 3. Asymptotic and Likelihood-Based Intervals

**Wald intervals.** For a regular parametric model with MLE θ̂ and observed information J(θ̂) = −∇²ℓ(θ̂): θ̂ ± z_{1−α/2}/√J(θ̂) (scalar) or θ̂ ± z·SE via the inverse Fisher information matrix (vector). Wald intervals are simple and universally implemented but: (i) rely on asymptotic normality — poor in small samples or skewed likelihoods; (ii) can extend outside the parameter space (e.g., negative variance, p > 1); (iii) are not invariant to reparameterization — the interval for log θ differs from exponentiating the interval for θ. For bounded parameters, transform first (logit for proportions, log for positive parameters) or use likelihood-based intervals.

**Score (Rao) intervals.** Invert the score test: {θ : |U(θ)|/√I(θ) ≤ z_{1−α/2}} where U(θ) = ∂ℓ/∂θ is the score evaluated at fixed θ. Score intervals are invariant, respect parameter bounds, and often outperform Wald in small samples — they use the curvature at the hypothesized θ rather than at θ̂.

**Profile likelihood intervals.** For scalar interest ψ = g(θ) with nuisance parameters λ, define the profile log-likelihood ℓ_p(ψ) = max_{λ: g(θ)=ψ} ℓ(θ, λ). The LR statistic W(ψ) = 2[ℓ(θ̂) − ℓ_p(ψ)] is asymptotically χ²₁; the CI is {ψ : W(ψ) ≤ χ²₁,1−α}. Profile intervals are invariant to reparameterization of the nuisance parameters, respect bounds, and are the likelihood-based standard for complex models (regression coefficients with many nuisance parameters, Part VIII). For vector parameters, profile likelihood regions use χ²_k.

**When likelihood intervals beat Wald.** Small samples, skewed likelihoods (variance parameters, odds ratios, count models), parameters near boundaries, and models where observed information is unstable. The deviance/profile approach also extends naturally to GLMs and mixed models.

## 4. Exact Intervals for Common Problems

**Proportion.** The Clopper–Pearson interval inverts the binomial test exactly: lower = Beta(α/2; x, n−x+1), upper = Beta(1−α/2; x+1, n−x) — conservative (coverage ≥ nominal) because discrete data prevent exact 1−α coverage. The Wilson score interval [ (p̂ + z²/2n ± z√(p̂(1−p̂)/n + z²/4n²))/(1 + z²/n) ] is shorter with coverage close to nominal even for small n — preferred in practice. The Wald interval p̂ ± z√(p̂(1−p̂)/n) fails badly for extreme p or small n (can produce [−0.05, 0.10]).

**Poisson rate.** For count x ~ Poisson(λT): exact CI via chi-square: [χ²_{α/2,2x}/(2T), χ²_{1−α/2,2(x+1)}/(2T)] — the standard for rare events (adverse events, defect counts).

**Ratio of Poisson rates / two proportions.** Exact methods exist (Koopman, Miettinen–Nurminen) but are computationally heavier; score-based intervals preferred for speed.

## 5. Bootstrap Intervals

The bootstrap (Part XVI in depth) resamples data with replacement to approximate the sampling distribution nonparametrically.

**Percentile interval.** θ*_(α/2), θ*_(1−α/2) — the α/2 and 1−α/2 quantiles of B bootstrap replicates θ̂*_b. Simple but assumes pivotality approximately.

**Basic (pivotal) interval.** 2θ̂ − quantiles reversed — corrects bias in the bootstrap distribution.

**BCa (bias-corrected and accelerated).** Adjusts percentile endpoints using the proportion of bootstrap estimates below θ̂ (bias correction z₀) and an acceleration estimate a from jackknife influence — second-order accurate, the recommended default.

**Bootstrap-t.** Studentize each replicate: t*_b = (θ̂* − θ̂)/SE(θ̂*); CI from t* quantiles — second-order accurate but requires SE estimators nested inside bootstrap (expensive).

**Validity.** Bootstrap intervals are asymptotically valid under smoothness conditions (consistency of bootstrap distribution); they fail for non-smooth statistics (max, median at kinks), extreme order statistics, dependent data without block bootstrap, and small n in heavy-tailed distributions. The bootstrap estimates the sampling distribution, not the posterior — it is a frequentist device.

## 6. Prediction, Tolerance, and Simultaneous Intervals

**Prediction interval.** For a *future* observation Y_new given training data: PI must cover Y_new, not θ — wider than a CI by the irreducible noise. Normal model: x̄ ± t_{n−1,1−α/2}·s·√(1 + 1/n) — the √(1+1/n) factor reflects both estimation uncertainty (1/n) and individual noise (1). Prediction intervals are essential for forecasting (Part X) and quality control.

**Tolerance interval.** Covers a *proportion* p of the population with confidence 1−α: e.g., "95% of batteries last ≥ L with 95% confidence." Normal tolerance factors exceed prediction factors (they must cover many future observations); tables exist (Odeh–Owen). Nonparametric tolerance intervals use order statistics: for a sample of n from a continuous distribution, [x_(1), x_(n)] covers at least proportion p of the population with confidence 1 − pⁿ.

**Simultaneous intervals.** For k parameters or k comparisons, individual 95% CIs have family-wise coverage < 95% (Bonferroni: use α/k per interval ⇒ simultaneous ≥ 95%). Scheffé intervals handle all linear contrasts; Tukey HSD for pairwise means (studentized range); Šidák for independent tests. The multiple-comparisons correction trades width for simultaneous coverage — essential whenever several intervals are reported together.

## 7. Bayesian Credible Intervals

Under prior π(θ) and posterior π(θ|x) ∝ L(θ;x)π(θ): a *credible interval* [a,b] satisfies P(θ ∈ [a,b]|x) = 1−α — the direct probability statement frequentist CIs cannot make. *Highest posterior density* (HPD) intervals are shortest for unimodal posteriors; equal-tailed intervals are standard but can be suboptimal for skewed posteriors.

**Prior sensitivity.** Credible intervals depend on the prior; for large n the likelihood dominates (Bernstein–von Mises: posterior is asymptotically normal centered at MLE with covariance I⁻¹/n — Bayesian and frequentist intervals agree asymptotically). For small n or weakly identified parameters, prior choice matters materially — report sensitivity or use reference/weakly informative priors (Part VII Bayesian chapters).

## 8. Calibration and Checking

An interval procedure's nominal level is a long-run frequency claim; verify it: (i) simulation under plausible models (does coverage match nominal across θ?); (ii) bootstrap calibration; (iii) compare observed interval widths to expected; (iv) for Bayesian intervals, prior/posterior predictive checks. Miscalibration sources: non-normality in small samples, variance estimation error, dependence ignored (clustered data need cluster-robust or design-based intervals), and selection (reporting only significant results' CIs induces conditional coverage bias).

**Width vs coverage tradeoff.** Shorter intervals at fixed coverage are better; efficiency comparisons of interval procedures use expected length subject to coverage. The Cramér–Rao bound on variance translates to an asymptotic lower bound on expected interval length — efficient estimators give shorter intervals.

## 9. Worked Examples

**Example 9.1 (Normal CI vs t-CI).** Sample n = 25, x̄ = 10.2, s = 2.0, 95% CI for μ under normality: 10.2 ± t_{24,0.975}·2/5 = 10.2 ± 2.064·0.4 = 10.2 ± 0.826 = [9.37, 11.03]. Using z = 1.96 instead gives ±0.784 → [9.42, 10.98] — slightly narrow because s is estimated from only 24 df. For n = 100, t_{99} ≈ 1.984 ≈ z — the distinction vanishes asymptotically.

**Example 9.2 (Variance CI).** Same sample: s² = 4, (n−1)s² = 96. χ²_{24} quantiles: χ²_{0.025} = 12.40, χ²_{0.975} = 39.36. CI for σ²: [96/39.36, 96/12.40] = [2.44, 7.74] — asymmetric because the chi-square distribution is skewed; the interval extends farther above s² than below. Taking square roots: σ ∈ [1.56, 2.78].

**Example 9.3 (Regression coefficient CI).** In y = Xβ + ε with known σ² or estimated: β̂_j ± t_{n−p,1−α/2}·SE(β̂_j) where SE(β̂_j) = √(σ̂²(XᵀX)⁻¹_jj). The CI conditions on X — it covers β_j for the *observed* design; for a *new* x₀ the prediction interval is wider by the leverage term. This distinction (CI for parameter vs PI for outcome) is routinely confused in applied reporting.

**Example 9.4 (Poisson rate CI).** Observed x = 3 events in T = 10 exposure-years. Exact 95% CI for rate λ: [χ²_{0.025,6}/20, χ²_{0.975,8}/20] = [1.237/20, 17.53/20] = [0.062, 0.877] events/year. The point estimate 0.3 sits inside; the upper bound is ~3× the estimate — rare-event estimates are intrinsically imprecise. Reporting "0.3 ± something" hides this asymmetry.

**Score interval detail.** For a scalar parameter, the score CI is the set of θ satisfying |U(θ)| ≤ z_{1−α/2}·√I(θ), where U(θ) = ∂ℓ/∂θ is the score and I(θ) the (expected or observed) information evaluated at the trial value θ. Because both sides are evaluated at θ (not θ̂), the interval respects parameter bounds and is invariant to monotone reparameterization — properties Wald lacks. For the binomial proportion it yields the Wilson interval of §4.

## 10. Calibration in Practice

**Simulation-based calibration.** To verify a CI procedure: simulate datasets from a known model across a grid of θ values, compute intervals, and check empirical coverage — it should match nominal (or exceed it for conservative methods). Coverage as a function of θ reveals where procedures fail: t-intervals undercover for skewed small samples; bootstrap percentile intervals undercover for heavy tails; Clopper–Pearson overcovers (conservative) at the cost of width. Report the *expected length* alongside coverage — a 95% CI of width 10 and one of width 0.1 are both "95%" but differ enormously in information.

**Bernstein–von Mises and Bernstein–von Mises-type agreement.** Under regularity, the posterior π(θ|x) is asymptotically N(θ̂_ML, I(θ̂)⁻¹/n) — Bayesian credible intervals and frequentist CIs coincide to first order. This is why the choice between frameworks matters mainly for small samples, weak identification, or informative priors — not for large-n routine problems. It also explains why "Bayesian CIs are just CIs with extra steps" is wrong: the prior can dominate when data are weak.

**Selective inference caveat.** When the parameter or interval was chosen after inspecting data (reporting CIs only for "significant" results, choosing the model that gave the nicest interval), nominal coverage fails — the reported intervals are conditioned on selection. This is the interval-estimation analogue of selective inference in testing (CH024 §8); corrections exist but are complex.

## 11. Intervals for Complex and Nonstandard Models

The constructions above extend beyond simple parametric models, with caveats:

**Regression and GLMs.** Coefficient CIs use β̂_j ± t_{n−p}·SE_j with SE from the inverse information matrix — exact under normal linear models, asymptotic for GLMs. For GLMs (logistic, Poisson), profile likelihood intervals are preferred when coefficients are large (Wald intervals for odds ratios can be badly calibrated when |β| > 2 — the likelihood is skewed). Variance components and random effects require profile or bootstrap intervals because their sampling distributions are non-normal (variance estimates are chi-square-like, bounded below at 0).

**Survival analysis.** Kaplan–Meier survival curves come with pointwise CIs (Greenwood's formula for variance, log-log transform for better calibration) and simultaneous bands (Hall–Wellner). Median survival CIs invert the KM curve; Cox model hazard ratios use Wald or profile LR intervals on the log-hazard scale.

**Dependent data.** Clustered/longitudinal data need cluster-robust (sandwich) SEs or design-based intervals — treating correlated observations as independent understates uncertainty. Spatial data need spatially-adjusted intervals. Time series need HAC (Newey–West) SEs or ARIMA-model-based intervals.

**Nonparametric intervals.** Distribution-free CIs exist for medians (sign test inversion), quantiles (order statistics), and proportions (Clopper–Pearson) — wider than parametric intervals but assumption-free. Bootstrap percentile/BCa intervals adapt to any smooth statistic but require checking bootstrap validity conditions.

**Decision-theoretic intervals.** For bounded parameters (probabilities, variances), intervals should respect the bounds — score/profile intervals do, Wald often doesn't. For decision problems, *credible* intervals minimizing posterior expected length subject to coverage are the Bayesian answer; *minimax* intervals minimize worst-case length over the parameter space (rarely used in practice).

## 12. Intervals for Functions of Parameters

Often the estimand is a function g(θ) rather than θ itself — a ratio, a difference, a predicted probability. Two approaches:

**Delta method.** For smooth g: ĝ ± z·|∇g(θ̂)ᵀ Σ̂ ∇g(θ̂)|^{1/2} — first-order approximation using the gradient of g. Fast and standard but fails for nonlinear g in small samples (ratio estimators, when g is near a singularity) — the interval for a ratio of estimates can be badly calibrated.

**Fieller's theorem.** For ratios g(θ) = θ₁/θ₂, exact intervals exist by inverting the test on the linear combination — Fieller intervals can be unbounded or empty when the denominator is not significantly different from 0, correctly reflecting genuine uncertainty that delta-method intervals hide.

**Profile likelihood for functions.** Reparameterize so g(θ) is a parameter, then profile over the rest — invariant and respects bounds; the standard for complex estimands in GLMs and mixed models.

**Reporting standards.** Report the interval *with* the point estimate and the method used — "12.3 [9.8, 14.9], profile-likelihood 95% CI" is interpretable; a bare "12.3 ± 1.3" is not (which ±? Wald? t? bootstrap?). For asymmetric intervals report both endpoints explicitly; for bounded parameters use transformed intervals. The interval's width is itself information: a wide interval signals imprecision that a point estimate alone conceals — the ASA's guidance on estimation (estimating with uncertainty) applies directly.

## 13. Intervals for High-Dimensional and Modern Problems

When the number of parameters p grows with n, classical intervals fail: unregularized Wald intervals are too wide (variance inflation), and post-selection intervals (after lasso/variable selection) are biased because selection and estimation use the same data. Modern solutions: *debiased/desparsified estimators* (Part XX) restore asymptotic normality for selected coefficients; *conformal prediction* (Part XX) gives distribution-free prediction intervals with finite-sample coverage guarantees under exchangeability — the interval [q̂_{α/2}, q̂_{1−α/2}] of conformity scores adjusted by a quantile. These methods trade parametric assumptions for computational or coverage guarantees and represent the current frontier of interval estimation.

**Length-optimal and invariant intervals.** Among equal-coverage intervals, shorter is better. Length-optimal procedures minimize expected length subject to coverage — rare in practice because they require knowing the parameter. *Invariant* intervals (unchanged under natural group transformations, e.g., location-scale) are often preferred for objectivity — the Pitman estimator gives shortest invariant confidence intervals for location problems. These refinements matter in metrology and official statistics where interval width is the deliverable.

**Intervals vs tests vs estimates.** The three inferential outputs answer different questions: the point estimate says "best guess," the interval says "plausible range with quantified confidence," the test says "is this specific hypothesis consistent." Reporting only the test ("p < 0.05") discards the magnitude and precision that intervals and estimates convey; reporting only the estimate discards uncertainty. Modern practice (ASA guidance, estimation-focused reporting) recommends intervals and effect sizes as primary outputs, with tests reserved for explicit decision contexts.

## 14. Conclusion / Synthesis

Interval estimation quantifies uncertainty through procedures with guaranteed (frequentist) or assumed (Bayesian) coverage: exact pivots when distributions are known, asymptotic Wald/score/profile-likelihood intervals for regular models, bootstrap for nonparametric flexibility, Bayesian credible intervals when priors are defensible. Prediction and tolerance intervals answer different questions (future observation vs population proportion). The interval is a statement about a procedure, not a probability about a fixed unknown — unless Bayes supplies the missing probability.

## Cross-References

- Chapter CH021 (Inference Foundations; STAT-06-021) — Fisher information, likelihood foundations
- Chapter CH022 (Point Estimation; STAT-06-022) — estimators feeding intervals, standard errors
- Chapter CH024 (Hypothesis Testing; STAT-06-024) — CI–test duality, inversion
- Part VII Bayesian statistics (STAT-07) — credible intervals, priors
- Part XVI computational statistics (STAT-16) — bootstrap implementation
- Part XX conformal prediction (STAT-20) — distribution-free prediction intervals

## References / Further Reading

- Casella, G. & Berger, R. L. (2002). *Statistical Inference*, 2nd ed. — confidence interval chapters.
- Cox, D. R. & Hinkley, D. V. (1974). *Theoretical Statistics*. Chapman & Hall — pivotals and likelihood intervals.
- Efron, B. & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.
- Brown, L. D., Cai, T. T. & DasGupta, A. (2001). Interval estimation for a binomial proportion. *Statistical Science* 16, 101–133 — Wilson vs Clopper–Pearson.
- Berger, J. O. (1985). *Statistical Decision Theory and Bayesian Analysis*, 2nd ed. Springer — credible intervals.
- Mood, A. M., Graybill, F. A. & Boes, D. C. (1974). *Introduction to the Theory of Statistics*, 3rd ed. McGraw-Hill — tolerance intervals.
- Young, L. J. & Smith, R. L. (2005). *Essentials of Statistical Inference*. Cambridge.
