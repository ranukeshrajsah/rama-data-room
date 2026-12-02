---
domain_id: STAT-06-024
title: Hypothesis Testing
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p4-6
keywords: [hypothesis testing, Neyman-Pearson lemma, likelihood ratio test, Wald test, score test, p-value, Type I error, power, multiple testing, FDR]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/06_STATISTICAL_INFERENCE/CH024_HYPOTHESIS_TESTING.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Hypothesis Testing

## Abstract

Hypothesis testing formalizes the question "is the data consistent with this null hypothesis?" This chapter develops the Neyman–Pearson framework — simple and composite hypotheses, Type I/II errors, power, the likelihood ratio lemma — and the three classical test statistics (LRT, Wald, score), exact and asymptotic tests, permutation and randomization tests, equivalence and non-inferiority testing, sequential testing, and the multiple-testing problem with FWER and FDR control. The chapter is precise about what p-values do and do not mean.

## Keywords

Hypothesis testing, Neyman-Pearson lemma, likelihood ratio test, Wald test, score test, p-value, Type I error, power, multiple testing, FDR.

## 1. The Testing Framework

**Definition 1.1.** A *statistical hypothesis* is a statement about the parameter: H₀: θ ∈ Θ₀ vs H₁: θ ∈ Θ₁ = Θ \ Θ₀. H₀ is the *null* (status quo, no effect, no difference); H₁ the *alternative*. A *test* is a (possibly randomized) function φ(X) ∈ [0,1] giving the probability of rejecting H₀; a *test statistic* T(X) summarizes the data, with rejection region R = {T ≥ c} (or two-sided analogues).

**Error types.** Rejecting a true H₀ is a *Type I error*; failing to reject a false H₀ is a *Type II error*. For a test of size α: sup_{θ∈Θ₀} P_θ(reject) ≤ α (size = maximum Type I error over the null). Power = P_θ(reject | θ ∈ H₁) = 1 − Type II error; the *power function* β(θ) = P_θ(reject) is defined for all θ and equals size on Θ₀.

**The Neyman–Pearson criterion** balances α (controlled) against power (maximized): among all tests of size α, choose the one with maximum power against the alternative — the uniformly most powerful (UMP) test if power is maximized simultaneously for all θ₁ ∈ H₁.

## 2. The Neyman–Pearson Lemma

**Theorem 2.1 (Neyman–Pearson lemma, 1933).** For testing simple H₀: θ = θ₀ vs simple H₁: θ = θ₁, the most powerful test of size α rejects when the likelihood ratio

Λ(x) = f(x; θ₁)/f(x; θ₀) > k,

where k is chosen so P_{θ₀}(Λ > k) = α (with randomization on the boundary for exact size). Proof: for any test φ of size α, power difference β(φ₁) − β(φ) = ∫(φ₁ − φ)(f₁ − k f₀)dx ≥ 0 because the integrand is nonnegative wherever φ₁ ≠ φ (on {f₁ > kf₀} take φ₁ = 1, φ ≤ 1; on complement φ₁ = 0, φ ≥ 0). ∎

The lemma says: the optimal test compares likelihoods — evidence is measured by how much more likely the data are under H₁ than H₀. The likelihood ratio is *the* sufficient statistic for the simple-vs-simple problem.

**Composite hypotheses.** When Θ₀ or Θ₁ has multiple points, no single likelihood ratio exists; UMP tests exist only for special structures (one-parameter exponential families with monotone likelihood ratio — Karlin–Rubin theorem gives UMP tests for H₀: θ ≤ θ₀ vs θ > θ₀). Otherwise seek *similar* tests (size α for all θ₀ ∈ Θ₀) or *unbiased* tests (power ≥ size on H₁ — UMPU), or use asymptotic optimality.

## 3. The Three Classical Test Statistics

For H₀: θ = θ₀ in a regular parametric model with MLE θ̂:

**Likelihood ratio test (LRT).** W = 2[ℓ(θ̂) − ℓ(θ₀)] ⇒ χ²₁ under H₀ asymptotically; reject for large W. The LRT is invariant to reparameterization and is the basis of likelihood-based inference throughout (GLMs, survival, mixed models). For composite H₀: θ ∈ Θ₀, use the profile likelihood: W = 2[sup_{Θ} ℓ − sup_{Θ₀} ℓ] ⇒ χ²_{dim Θ − dim Θ₀}.

**Wald test.** W_W = (θ̂ − θ₀)²/Var̂(θ̂) = (θ̂−θ₀)²·I(θ̂) ⇒ χ²₁. Equivalent to testing whether θ₀ lies in the Wald CI. Simple but: not invariant, can behave badly near boundaries, and depends on the variance estimate at θ̂ rather than θ₀.

**Score (Rao) test.** W_S = U(θ₀)²/I(θ₀) ⇒ χ²₁, where U(θ₀) = ∂ℓ/∂θ|_{θ₀} is the score evaluated under H₀ and I(θ₀) the information there. The score test needs only the null fit — computationally cheapest when fitting the full model is expensive, and often better calibrated than Wald in small samples.

**Asymptotic equivalence.** Under regularity, all three statistics are asymptotically equivalent (same χ² limit, same local power); they differ in finite samples — score tests don't need the alternative fit, Wald tests don't need derivatives under H₀, LRT needs both but is most invariant. In GLMs all three are standard output.

## 4. The p-Value

**Definition 4.1.** The *p-value* is the probability, under H₀, of obtaining a test statistic at least as extreme as observed: p = sup_{θ∈Θ₀} P_θ(T ≥ T_obs) for upper-tailed tests (or the appropriate tail). Small p indicates data unlikely under H₀.

**What p-values are not.** (i) Not P(H₀ true | data) — that requires Bayes and a prior (the prosecutor's fallacy). (ii) Not the probability the result is a fluke in the sense of false discovery — that depends on the prior odds of H₀ and the power. (iii) Not a measure of effect size — a trivially small effect is significant with large n. (iv) Not proof — a small p can arise from assumption violations, multiple testing, or chance.

**Decision vs evidence.** The Neyman–Pearson framework treats α as a long-run error budget: choose α before seeing data, reject if p ≤ α. The p-value itself is a continuous measure of evidence against H₀ — Fisher's evidential interpretation vs Neyman–Pearson's decision-theoretic one are historically distinct and still debated (see Part XXIII philosophy and Part XXIV ethics).

## 5. Exact, Permutation, and Randomization Tests

**Exact tests.** When the null distribution of T is known exactly (binomial test, Fisher's exact test for 2×2 tables, t-test under normality), the test achieves exact size α without asymptotic approximation. Fisher's exact test conditions on both margins of a contingency table; it is conservative but valid for small counts where χ² approximations fail.

**Permutation tests.** For testing independence or equality of distributions without distributional assumptions: compute T_obs on the data, then repeatedly permute group labels (or residuals under a null model), recompute T*, and the p-value is the proportion of permutations with |T*| ≥ |T_obs|. Valid because under the sharp null (exchangeability), permuted datasets are equally likely — the permutation distribution is the exact null distribution. Permutation tests handle any test statistic (means, correlations, complex statistics) and small samples; they test the *sharp* null (identical distributions), not merely equal means.

**Randomization tests** are the experimental-design analogue: in randomized experiments, the randomization itself generates the null distribution by re-randomizing treatment assignments — Fisher's justification for causal inference from experiments (Part IX).

## 6. Equivalence and Non-Inferiority Testing

**The problem.** Failing to reject H₀: θ = θ₀ does not show θ ≈ θ₀ — it may reflect low power. When the goal is demonstrating *sameness* (generic drug vs brand, new treatment not worse than standard by margin δ), the hypotheses invert: H₀: |θ − θ_ref| ≥ δ vs H₁: |θ − θ_ref| < δ. Rejection of H₀ establishes equivalence within margin δ.

**Two one-sided tests (TOST).** Equivalence to within ±δ is tested by two one-sided tests at level α/2 each (or α each for the intersection-union formulation): reject H₀: θ ≤ θ_ref − δ and H₀: θ ≥ θ_ref + δ. The CI approach: equivalence is shown if the entire (1−2α) CI for θ − θ_ref lies within (−δ, δ). Non-inferiority is one-sided (H₀: θ ≤ θ_ref − δ vs H₁: θ > θ_ref − δ) — requires pre-specifying the margin δ on clinical/practical grounds, not data-snooping it.

## 7. Sequential and Group-Sequential Testing

**The problem.** Fixed-sample tests require committing n in advance; sequential designs monitor data and stop early for efficacy or futility. Naive repeated testing inflates Type I error: peeking at p-values after each observation and stopping when p < 0.05 makes the actual size ≫ 0.05 (optional stopping theorem: with unbounded sampling, a martingale argument shows Type I error can approach 1).

**Sequential probability ratio test (SPRT, Wald 1945).** For simple H₀ vs H₁, continue sampling while the likelihood ratio stays between boundaries A < LR < B; stop and reject H₀ when LR > B, accept when LR < A. The boundaries give approximate error rates α ≈ (B−1)/(B−A)-type formulas; SPRT is optimal (minimizes expected sample size among tests with given error rates).

**Group-sequential designs.** Interim analyses at fixed looks with alpha-spending functions (O'Brien–Fleming conservative early, Pocock uniform, Lan–DeMets flexible) preserve overall Type I error while allowing early stopping. Modern *anytime-valid* inference uses e-values and confidence sequences (Part XX frontier) that remain valid under arbitrary optional stopping — a major recent development.

## 8. Multiple Testing

**The problem.** Testing k hypotheses at level α each yields family-wise error rate (FWER) = P(any Type I error) up to kα under independence (Bonferroni bound; Šidák exact: 1 − (1−α)^k). With k = 20 tests at α = 0.05, FWER ≈ 64%.

**FWER control.** *Bonferroni*: reject H_(i) if p_(i) ≤ α/k — simple, conservative. *Šidák*: α* = 1 − (1−α)^{1/k} — exact under independence. *Holm step-down*: order p-values, compare p_(i) to α/(k−i+1) — uniformly more powerful than Bonferroni, no independence needed. *Hochberg step-up*: more powerful but needs positive dependence (PRDS). *Hommel*, *Rom*: further refinements. For correlated tests (genomics, neuroimaging), permutation-based maxT procedures respect the correlation structure.

**FDR control.** When many hypotheses are tested and some false positives are tolerable, control the *false discovery rate*: FDR = E[V/R | R > 0]P(R > 0) where V = # false rejections, R = # rejections. *Benjamini–Hochberg (1995)*: reject all p_(i) ≤ (i/k)q — controls FDR ≤ q under independence or positive dependence; dramatically more powerful than FWER procedures when many signals exist. *Storey–Bühlmann* and *q-value* methods estimate π₀ (proportion of true nulls) for adaptive FDR. FDR is the standard in genomics, neuroimaging, and large-scale screening.

**Selective inference.** When hypotheses are chosen *after* seeing data (the data-selected genes, the significant subset), standard p-values are invalid — conditioning on the selection event is required (Lee et al. 2016 for lasso; Fithian et al. for selective inference generally). This is an active research area (Part XX frontiers).

## 9. Power Analysis and Test Quality

**Power calculation.** Before data collection, determine n for desired power: for a two-sample z-test, n per group = 2σ²(z_{1−α/2} + z_{1−β})²/Δ² where Δ is the minimally important difference. Underpowered studies (power < 80%) waste resources and produce unreliable results; *observed power* computed post hoc from the achieved effect is circular and not recommended — report the CI for the effect instead.

**Effect size vs significance.** Statistical significance (p < α) says the effect is unlikely under H₀; practical significance requires effect size (Cohen's d, odds ratio, correlation) and its CI. With large n, trivial effects become significant; with small n, important effects are missed. The American Statistical Association's 2016 statement on p-values recommends reporting effect sizes, CIs, and full context alongside p-values.

**Assumption sensitivity.** All tests assume their model: normality for t-tests, independence for most, correct variance specification for regression tests. Violations inflate or deflate actual size — robust/permutation/nonparametric alternatives exist for common violations (Part XI).

## 10. Worked Examples and Computations

**Example 10.1 (UMP test for normal mean).** X₁,…,Xₙ iid N(μ, σ²) known σ², test H₀: μ ≤ 0 vs H₁: μ > 0. Likelihood ratio for μ₁ > 0 vs boundary: LR = exp{(nμ₁/σ²)(x̄ − μ₁/2)} is monotone increasing in x̄ — by Karlin–Rubin, the UMP test rejects when x̄ > z_α σ/√n. The test statistic T = x̄√n/σ ~ N(√nμ/σ, 1) under μ; power at μ₁: P(T > z_α | μ₁) = Φ(√nμ₁/σ − z_α). For μ₁ = 0.5, σ = 1, n = 100, α = 0.05: power = Φ(5 − 1.645) = Φ(3.355) ≈ 0.9996. For μ₁ = 0.2: power = Φ(2 − 1.645) = Φ(0.355) ≈ 0.64 — showing how effect size drives required n.

**Example 10.2 (LRT for normal variance).** Test H₀: σ² = σ₀² vs two-sided. LRT statistic W = n[log(σ̂²/σ₀²) + σ₀²/σ̂² − 1] where σ̂² = (1/n)Σ(xᵢ−x̄)² (MLE divisor n). Under H₀, W ⇒ χ²₁ asymptotically; equivalently the score test gives the same. For n = 50, σ̂² = 1.3σ₀²: W ≈ 50[log 1.3 + 1/1.3 − 1] ≈ 50[0.262 + 0.769 − 1] ≈ 50(0.0315) ≈ 1.57 < 3.84 — fail to reject.

**Example 10.3 (TOST for equivalence).** New treatment vs reference, margin δ = 5 points on a 0–100 scale. Difference in means d̂ = 1.2, SE = 1.5, n large. TOST at α = 0.05: test H₀: Δ ≤ −5 vs Δ > −5 (t = (1.2+5)/1.5 = 4.13 > 1.645 reject) and H₀: Δ ≥ 5 vs Δ < 5 (t = (1.2−5)/1.5 = −2.53 < −1.645 reject). Both rejected ⇒ equivalence within ±5 established at 95%. Equivalently the 90% CI [−1.27, 3.67] lies inside (−5, 5). Note the CI level is 90%, not 95% — TOST's two one-sided tests at α each correspond to a 1−2α CI.

**Example 10.4 (SPRT boundaries).** Simple H₀: p = 0.5 vs H₁: p = 0.7 for Bernoulli trials. Continue while A < LR < B with A ≈ (1−β)/α, B ≈ (1−α)/β (Wald's approximations): for α = β = 0.05, A ≈ 0.05/0.95 ≈ 0.053, B ≈ 0.95/0.05 = 19. Expected sample size under H₀ ≈ [(1−α)log A + α log B]/E₀[log LR] ≈ small — SPRT typically needs far fewer observations than fixed-n tests when effects are clear.

**Example 10.5 (BH procedure).** 20 p-values sorted: p_(1) = 0.001, p_(2) = 0.008, p_(3) = 0.02, … p_(20) = 0.9. At q = 0.10, find largest i with p_(i) ≤ 0.10·i/20: i = 8 gives threshold 0.04 — if p_(8) = 0.03 ≤ 0.04 and p_(9) = 0.05 > 0.045, reject the 8 smallest. The procedure adapts to the number of true signals: if all nulls, few rejections; if many signals, more power than Bonferroni.

**Power analysis example.** Two-sample comparison of means, σ = 10 known, want to detect Δ = 3 with α = 0.05 two-sided, power 0.80: n per group = 2σ²(z_{0.975} + z_{0.80})²/Δ² = 2·100·(1.96 + 0.84)²/9 = 200·7.84/9 ≈ 174 per group. If only n = 50 is feasible, power = Φ(Δ√n/(σ√2) − z_{α/2}) ≈ Φ(3·√50/(10·1.414) − 1.96) = Φ(1.5 − 1.96) = Φ(−0.46) ≈ 0.32 — underpowered; the study should be redesigned or the effect-size target revised.

## 11. Assumption Checking and Test Selection

Every test has operating characteristics that depend on assumptions; violating them changes the actual size and power, not just efficiency:

**Normality for t-tests.** t-tests are robust to moderate non-normality at n ≥ ~30 (CLT), but heavy tails or strong skew at small n inflate Type I error — use permutation tests, Wilcoxon rank-sum (Part XI), or bootstrap-t intervals. Variance homogeneity matters for two-sample tests (Behrens–Fisher problem — Welch's t-test is the standard fix).

**Independence.** Most tests assume independent observations; clustered, longitudinal, or spatial data violate this — use cluster-robust SEs, mixed models, or design-based tests (survey-weighted tests for complex samples, CH020). Pseudoreplication (treating repeated measures as independent) is a pervasive error.

**Variance specification.** Regression F-tests and Wald tests assume correct error variance; heteroskedasticity inflates/deflates size — HC/HAC robust covariance fixes this. Underestimated clustering is the most common cause of spurious significance in applied work.

**Test selection checklist.** (i) What's the estimand — difference in means, proportions, distributions, independence? (ii) What are the data types (CH017 scales)? (iii) What are n and the design? (iv) Which assumptions are checkable and which hold? (v) Is the test exact, asymptotic, or approximate — and is n large enough for the approximation? (vi) What's the cost of each error type — should α be smaller or FWER/FDR controlled? (vii) Is the effect size reported alongside the p-value?

**Bayesian hypothesis testing.** The Bayesian alternative computes posterior probabilities P(H₀|x) or Bayes factors B₁₀ = marginal likelihood ratio — evidence *for* H₀, which p-values cannot provide (absence of evidence ≠ evidence of absence). Bayes factors depend on priors under both hypotheses; posterior model probabilities require prior model odds. This is treated in Part VII; the frequentist framework here remains the default for regulatory and design-based settings.

## 12. Conclusion / Synthesis

Hypothesis testing is decision-making under a controlled error budget: the Neyman–Pearson lemma makes likelihood ratios optimal for simple hypotheses; the LRT/Wald/score trinity covers composite regular models asymptotically; exact and permutation tests serve small or nonstandard problems; equivalence testing inverts the null when sameness is the claim; sequential designs require alpha-spending to preserve error rates; and multiple testing demands FWER or FDR control proportional to the cost of false positives. The p-value is evidence, not proof; power analysis belongs before data collection; and the test's operating characteristics — size and power — are the real deliverable.

## Cross-References

- Chapter CH021 (Inference Foundations; STAT-06-021) — likelihood, sufficiency, information
- Chapter CH022 (Point Estimation; STAT-06-022) — estimators whose sampling distributions tests use
- Chapter CH023 (Interval Estimation; STAT-06-023) — CI–test duality
- Part VII paradigms (STAT-07) — Bayesian hypothesis testing, Bayes factors
- Part XI nonparametric methods (STAT-11) — distribution-free tests
- Part XX frontiers (STAT-20) — e-values, anytime-valid inference, selective inference
- Part XXIV ethics (STAT-24) — p-hacking, multiple testing in practice

## References / Further Reading

- Neyman, J. & Pearson, E. S. (1933). On the problem of the most efficient tests of statistical hypotheses. *Phil. Trans. R. Soc. A* 231, 289–337.
- Lehmann, E. L. & Romano, J. P. (2005). *Testing Statistical Hypotheses*, 3rd ed. Springer.
- Casella, G. & Berger, R. L. (2002). *Statistical Inference*, 2nd ed. — testing chapters.
- Benjamini, Y. & Hochberg, Y. (1995). Controlling the false discovery rate. *J. Royal Stat. Soc. B* 57, 289–300.
- Wald, A. (1945). Sequential tests of statistical hypotheses. *Annals of Mathematical Statistics* 16, 117–186.
- Wasserstein, R. L. & Lazar, N. A. (2016). The ASA's statement on p-values. *Am. Statistician* 70, 129–133.
- Lehmann, E. L. (1986). *Testing Statistical Hypotheses*, 2nd ed. Wiley — classic treatment.
- Rom, D. M. (1990). A sequentially rejective test procedure based on a modified Bonferroni inequality. *Biometrika* 77, 663–665.
