---
domain_id: STAT-05-020
title: Complex Surveys and Small-Area Estimation
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p4-6
keywords: [survey weights, calibration, raking, nonresponse adjustment, domain estimation, Fay-Herriot, EBLUP, small area estimation]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/05_DESCRIPTIVE_DATA/CH020_COMPLEX_SURVEYS_SMALL_AREA.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Complex Surveys and Small-Area Estimation

## Abstract

Real surveys are rarely simple random samples: unequal selection probabilities, stratification, clustering, and nonresponse all distort naive estimates. This chapter covers the weighting machinery that restores design consistency — base weights, nonresponse adjustments, calibration/raking, and the model-assisted GREG estimator — and then turns to domain and small-area estimation, where sample sizes are too small for direct estimates and model-based borrowing of strength (Fay–Herriot, empirical best linear unbiased prediction) becomes essential.

## Keywords

Survey weights, calibration, raking, nonresponse adjustment, domain estimation, Fay-Herriot, EBLUP, small area estimation.

## 1. From Design Probabilities to Analysis Weights

**Base weights.** For a probability sample with inclusion probabilities π_i (CH019), the design weight is d_i = 1/π_i: each sampled unit "represents" d_i population units. The Horvitz–Thompson estimator Ŷ_HT = Σᵢ d_i y_i is design-unbiased but often high-variance and operationally awkward: weights may be extreme (a unit with π_i = 0.001 carries weight 1000), and the weights may not match known population totals (age distribution, gender split) that could improve precision.

**Analysis weight** w_i is the final weight applied to unit i in estimation: w_i = d_i × (nonresponse adjustment) × (calibration adjustment). The weighted estimator Ŷ_w = Σᵢ w_i y_i targets the same population total with better precision and reduced bias.

## 2. Nonresponse Adjustment

**Unit nonresponse.** Selected units that do not respond create bias if respondents differ from nonrespondents (they almost always do). The standard adjustment: within adjustment cells g (formed by design variables and auxiliary data correlated with both response and the survey variables), inflate respondent weights so they represent the full cell:

w_i^{nr} = d_i × (N_g/n_g^{resp}) or, in propensity form, w_i^{nr} = d_i / p̂_i where p̂_i estimates P(response | covariates) via logistic regression.

The implicit assumption: within cells, respondents are representative of nonrespondents (MAR given cell variables). Response propensity models extend this: model P(R = 1 | X) with covariates X available for both respondents and nonrespondents (from the frame or paradata); weight by 1/p̂. Extreme weights (small p̂) signal overlap problems — units unlike any respondent get huge weights and dominate estimates; trimming/winsorizing weights trades bias for variance.

**Item nonresponse.** Missing values on individual items are handled by imputation (single, multiple — Part XIX) or by estimating each item from its own respondent set; for totals, item-level weighting cells can differ across variables.

## 3. Calibration and Raking

**Calibration (GREG).** Choose weights w_i minimizing a distance from design weights — typically chi-square distance D(w, d) = Σᵢ (w_i − d_i)²/(d_i q_i) — subject to calibration constraints Σᵢ w_i x_i = T_x, where x_i are auxiliary variables with known population totals T_x (from censuses or administrative records). The solution has the form w_i = d_i g_i with g_i = 1 + λᵀx_i (linear) or exponential g_i = exp(λᵀx_i) (raking/exponential calibration), where λ solves the constraint equations. Calibration simultaneously: (i) corrects residual nonresponse bias on the calibration variables; (ii) reduces variance by exploiting known totals; (iii) ensures weighted estimates match census counts exactly — essential for official statistics.

**Raking (iterative proportional fitting).** When constraints are marginal totals on several categorical variables (age × sex × region), raking alternately scales weights to match each margin until convergence. It is calibration with the chi-square distance on categorical margins; it can produce weights inconsistent with joint distributions (only margins are matched), which is acceptable when only margin-level estimates are published.

**Generalized regression (GREG) estimator.** Ŷ_GREG = Σ_U x_iᵀβ̂ + Σ_s w_i e_i, where β̂ is the weighted regression of y on auxiliary x and e_i = y_i − x_iᵀβ̂ are residuals. The estimator is approximately design-unbiased, design-consistent, and asymptotically equivalent to the model-based regression estimator while retaining design protection — the standard for official statistics.

## 4. Variance Estimation for Complex Designs

Design-based variance formulas for stratified/clustered/multistage designs involve joint inclusion probabilities π_{ij} that are usually intractable. Practical solutions: (i) *ultimate cluster* approximation — treat PSUs as sampling units, ignoring second-stage variance contributions (conservative); (ii) *Taylor linearization* — linearize the estimator and apply stratified cluster formulas to the linearized variable (standard in survey software: Stata svy, R survey package); (iii) *replication methods* — delete-a-group jackknife (JK1/JK2), balanced repeated replication (BRR), bootstrap weights — recompute the estimate on replicate subsamples and combine. Software must be told the design (strata, PSU, weights); running standard errors on weighted data as if SRS understates uncertainty by the design effect (often 1.5–3× in household surveys).

## 5. Domain Estimation

A *domain* is a subgroup of the population (region, age group, employment status). Domain estimates are needed for small domains where direct estimates are noisy or impossible (zero sample in domain).

**Direct estimation.** For domain d with N_d population units and sample n_d: ȳ_d = Σ_{i∈s_d} w_i y_i / Σ_{i∈s_d} w_i (ratio estimator — weights normalized within domain). Design-unbiased if domain membership is known for all sampled units. When n_d = 0, no direct estimate exists.

**The small-area problem.** Official statistics publish estimates for hundreds of small areas (counties, districts, age-sex cells) where sample counts n_d may be 0–30 — direct estimates are too imprecise or undefined. The model-based solution borrows strength across areas.

## 6. Fay–Herriot Model and EBLUP

**Fay–Herriot model (1979).** For area d = 1,…,D with direct estimate θ̂_d (design-unbiased for true area mean θ_d with known sampling variance D_d):

θ̂_d = θ_d + e_d,   e_d ~ N(0, D_d)   (sampling error)
θ_d = x_dᵀβ + v_d,  v_d ~ N(0, A)     (area random effect)

Equivalently θ̂_d ~ N(x_dᵀβ, A + D_d). The *best linear unbiased predictor* of θ_d under known A is
θ̃_d = γ_d θ̂_d + (1 − γ_d) x_dᵀβ̂,   γ_d = A/(A + D_d),
which shrinks the direct estimate toward the regression synthetic estimate x_dᵀβ̂; γ_d → 1 when sampling variance is small (trust the data), γ_d → 0 when A is small relative to D_d (trust the model). This is *empirical Bayes*: β and A are estimated from the D areas (method of moments: Â solves Σ(θ̂_d − x_dᵀβ̂)² = Σ(D_d + A), or ML/REML), then plugged in — the EBLUP θ̂_d^EB.

**Worked example.** Suppose D = 50 counties, direct poverty-rate estimates θ̂_d with sampling variances D_d ranging 0.0004–0.0025 (small counties have larger D_d). Fit Fay–Herriot with county covariates (median income, unemployment). Estimate Â ≈ 0.0012 (between-county variance). For a small county with θ̂_d = 0.22, D_d = 0.0025, x_dᵀβ̂ = 0.15: γ_d = 0.0012/(0.0012+0.0025) ≈ 0.32 ⇒ EBLUP = 0.32·0.22 + 0.68·0.15 = 0.0704 + 0.102 = 0.172 — shrunk 68% toward the regression prediction because the direct estimate is noisy. For a large county with D_d = 0.0004: γ_d ≈ 0.75 ⇒ EBLUP ≈ 0.75·θ̂_d + 0.25·x_dᵀβ̂ — mostly data. The shrinkage is *differential*: noisy small areas borrow more from the model, precisely where direct estimates are least reliable.

**Properties.** EBLUP is approximately design-unbiased and has MSE smaller than the direct estimator when the model holds: MSE(θ̂_d^EB) ≈ g_{1d} + g_{2d} + g_{3d} (Prasad–Rao decomposition: g₁ = γ_d D_d from sampling, g₂ = (1−γ_d)² x_dᵀ(Σ x xᵀ/(A+D))⁻¹x_d from estimating β, g₃ from estimating A). MSE estimation for EBLUP is itself nontrivial (second-order unbiased MSE estimators exist — Datta–Lahiri). The Fay–Herriot model underlies U.S. Census SAIPE poverty estimates, small-area unemployment rates, and many official statistics programs.

**Extensions.** Unit-level models (Battese–Harter–Fuller): model y_{di} = x_{di}ᵀβ + v_d + e_{di} on unit-level data, predicting area means including nonsampled units — needed when area covariates are available for the whole population but outcomes only for samples. Nested-error regression is the workhorse; spatial Fay–Herriot adds spatial random effects for neighboring areas; multinomial/EB extensions handle non-Gaussian outcomes.

## 7. Model-Based vs Design-Based Reconciliation

The modern view (Särndal–Swensson–Wretman; Rao & Molina 2015) treats them as complementary: design-based inference protects against model misspecification (weights encode the design), while model-based small-area estimation accepts model risk in exchange for feasibility. Diagnostics for small-area models: residual checks on θ̂_d − x_dᵀβ̂, normality of random effects, comparison of direct vs synthetic estimates, and sensitivity to Â. When the model fails, EBLUP can be worse than direct estimation — the MSE estimates should be reported with the estimates.

## 8. Derivations and Technical Details

**Calibration weight derivation.** Minimize D(w,d) = Σᵢ (wᵢ − dᵢ)²/(2dᵢqᵢ) subject to Σᵢ wᵢxᵢ = T_x. Lagrangian: L = D − λᵀ(Σwᵢxᵢ − T_x). FOC: (wᵢ − dᵢ)/(dᵢqᵢ) − λᵀxᵢ = 0 ⇒ wᵢ = dᵢ(1 + qᵢλᵀxᵢ). Substituting into the constraint gives the linear system Σᵢ dᵢqᵢxᵢxᵢᵀλ = T_x − Σᵢdᵢxᵢ, solved for λ — a p×p linear system regardless of sample size. The exponential (raking) version minimizes Σ wᵢlog(wᵢ/dᵢ) − wᵢ + dᵢ giving wᵢ = dᵢexp(λᵀxᵢ); the constraint equations become nonlinear and are solved iteratively. Choice of distance function matters: chi-square penalizes large relative deviations linearly, entropy/raking penalizes multiplicatively — entropy calibration is more robust to extreme weights.

**GREG decomposition.** Ŷ_GREG = Σ_U xᵀβ̂ + Σ_s dᵢeᵢ = [Σ_U xᵀβ̂ − Σ_s dᵢxᵢᵀβ̂] + Σ_s dᵢyᵢ. The first bracket estimates the population total of the regression fit; the second is the HT estimator of the residual total. Since residuals eᵢ have smaller variance than yᵢ (the regression explains part of the variation), the estimator's variance is reduced — this is the same variance-reduction logic as regression estimation in sampling theory (Cochran ch. 7). GREG is asymptotically equivalent to the model-based regression estimator but remains design-consistent under mild conditions.

**Replication variance methods.** Delete-a-group jackknife: partition sample into g groups, recompute estimate g times omitting each group, combine replicate estimates. JK1/JK2 weights depend on the design; BRR (balanced repeated replication) uses Hadamard matrices to create replicate weights ±1/√g for stratified two-PSU designs — the historical standard for Census Bureau surveys. Bootstrap: resample PSUs within strata with replacement; must resample clusters, not individuals, to preserve within-cluster dependence. Each method approximates the design variance without requiring π_{ij}.

## 9. Unit-Level Small-Area Models

The Fay–Herriot model (§6) works with *area-level* direct estimates. When unit-level microdata are available plus population covariates for all areas, the *nested-error regression* (Battese–Harter–Fuller) is more efficient:

y_{di} = x_{di}ᵀβ + v_d + e_{di},   v_d ~ N(0, A),  e_{di} ~ N(0, σ²_e),

for sampled units i in area d. The area mean is X̄_dᵀβ + v_d + ē_d where X̄_d is the population mean of covariates in area d and ē_d averages over *all* N_d units (including nonsampled). The BLUP/EBLUP of the area mean combines sampled-unit residuals with the random effect v_d estimated by shrinkage: γ_d = σ²_v-related weight on the area mean residual. Advantages over Fay–Herriot: uses unit-level covariates (more information), handles nonsampled units explicitly, allows unit-level variance modeling. Costs: stronger modeling assumptions (linear mixed model on unit data), computational complexity, sensitivity to the normality of v_d and e_{di}.

**EBLUP MSE estimation.** The Prasad–Rao MSE decomposition has three terms: g₁ (sampling variance of direct estimator, leading order), g₂ (variance from estimating β), g₃ (variance from estimating A — smaller order). Datta–Lahiri (2000) derived second-order unbiased MSE estimators; parametric bootstrap MSE is an alternative. Underestimating MSE is a real risk: reported intervals that ignore g₂ + g₃ are overconfident — official statistics agencies publish MSE estimates alongside SAE point estimates for exactly this reason.

## 10. Extensions and Diagnostics

**Beyond Gaussian Fay–Herriot.** Area-level models extend to: *spatial* Fay–Herriot (add spatial random effects — Besag–York–Mollié priors for Bayesian versions); *multinomial/EB* for proportions (logistic-normal models); *time-series* SAE (area means over years with temporal correlation); *unit-level* with nonnormal errors (GLMMs). Bayesian SAE (Hobert–Ghosh) puts priors on A and β, producing full posteriors — increasingly used because MCMC handles complex extensions naturally.

**Diagnostic checks.** (i) Compare direct vs EBLUP estimates: large discrepancies flag model misfit or extreme shrinkage. (ii) Residual diagnostics on θ̂_d − x_dᵀβ̂: normality, homoscedasticity vs D_d, outliers. (iii) Sensitivity to Â: if Â ≈ 0 all estimates collapse to synthetic — check whether that's plausible. (iv) Cross-validation: hold out areas, predict, compare to direct estimates. (v) Benchmarking: ensure weighted estimates still match control totals after SAE adjustment — SAE estimates may violate known population totals and need benchmarking/raking afterward.

## 11. Weight Diagnostics and Quality Checks

Before trusting weighted estimates, examine the weights themselves:

**Weight distribution.** Report min, median, max, and effective sample size n_eff = (Σwᵢ)²/Σwᵢ² — the ESS measures how many SRS observations the weighted sample is worth. n_eff << n signals extreme weights (small response propensities, rare domains) that inflate variance and make estimates fragile. Common rules: n_eff/n > 0.5 acceptable, < 0.3 problematic; trim weights at percentiles (1st/99th) as a bias-variance tradeoff.

**Weight variability by domain.** Extreme weights concentrated in specific domains (rare regions, hard-to-reach groups) mean those domains dominate estimates — check whether trimming changes substantive conclusions.

**Balance diagnostics.** After calibration, weighted totals should match known population totals exactly for calibration variables — verify. For non-calibration variables, compare weighted vs unweighted distributions: large shifts indicate the weights are correcting real selection bias; verify the direction makes substantive sense.

**Design effect reporting.** Report deff = Var_complex/Var_SRS for key estimates — the ratio quantifies how much the complex design costs relative to SRS at the same n. deff values of 1.5–3 are typical for household surveys; values > 5 signal problems (extreme clustering, weight instability, or small PSUs).

**Sensitivity analysis.** Recompute key estimates under alternative weighting schemes (different response models, trimmed vs untrimmed weights, with/without calibration). If conclusions are stable, the weighting choices are not driving results; if they flip, the analysis depends on untestable assumptions — disclose this.

## 12. Choosing Calibration Variables and Models

Calibration is only as good as its auxiliary variables. Guidelines:

**Relevance.** Calibration variables must correlate with both the survey outcome and the selection/response mechanism — otherwise they correct nothing. Age, sex, education, geography are standard because they predict both response and most survey variables; including irrelevant variables adds noise and can inflate variance (overfitting the weights to noise).

**Availability.** Population totals must be known from independent sources (census, administrative records, previous surveys) — calibration to totals from the same survey is circular. Paradata (interview duration, call attempts, device type) can proxy for hard-to-reach units.

**Dimension.** The number of calibration constraints should be modest relative to sample size — each constraint consumes a degree of freedom; hundreds of fine-grained constraints on n = 1,000 can produce unstable weights. Regularization (ridge calibration, penalized calibration) helps when many constraints are needed.

**Model choice for response.** Propensity models should include variables predictive of response available for nonrespondents (from the frame or paradata); including post-response variables (only known for respondents) biases the propensity estimates. Logistic regression is standard; more flexible ML methods risk overfitting the response model — cross-validation on response status helps.

**Benchmarking and raking after SAE.** Small-area estimates are model-based and may not aggregate to known population totals — a county's EBLUP poverty rate weighted by population may not sum to the state direct estimate. Benchmarking adjusts SAE estimates to match control totals (typically the direct estimates for larger areas or census counts) while preserving the small-area model's relative pattern — usually via raking or constrained optimization. This is standard practice in official statistics: publish benchmarked estimates that are both model-efficient and aggregate-consistent.

## 13. Implementation Notes

Standard software implements the full pipeline: R's `survey` package (svydesign → calibrate → svymean with correct SEs), Stata's `svy` prefix, SUDAAN, WesVar, and Westat's WinCross for raking. Bayesian SAE uses Stan/JAGS/INLA. The critical implementation detail is declaring the *full* design — strata, PSU, weights, FPC — to the software; treating weighted data as SRS understates SEs. Replicate weights (BRR/JK) can be supplied directly for variance estimation without specifying the design analytically. For SAE, Fay–Herriot is implemented in R (`sae` package: eblupFH), SAS (PROC MIXED with appropriate covariance), and Stata — but the MSE estimation method should be specified (Prasad–Rao vs parametric bootstrap vs Datta–Lahiri).

**When SAE fails.** Small-area estimation is not a panacea: if the linking model is wrong (covariates don't predict the outcome, random effects are non-normal or heteroskedastic), EBLUP can be *worse* than direct estimation — the model imports bias from areas with good data into areas with bad data. The Prasad–Rao MSE estimator partially accounts for this but assumes the model. Diagnostics (comparing direct and EBLUP estimates, residual checks) are essential; when they disagree materially, report both or use design-based direct estimates with wide intervals — honest uncertainty beats false precision.

## 14. Conclusion / Synthesis

Complex survey analysis is a pipeline: base weights from inclusion probabilities, nonresponse adjustment within response-propensity cells, calibration to known totals for efficiency and official consistency, replication-based variance estimation that respects clustering, and — for domains too small to estimate directly — model-assisted small-area estimators that shrink direct estimates toward regression predictions. Each stage trades assumptions for precision; understanding which assumptions each stage requires is what separates competent survey analysis from mechanical weighting.

## Cross-References

- Chapter CH019 (Sampling Designs and Survey Surveys; STAT-05-019) — inclusion probabilities, design effects
- Chapter CH017 (Data Structures and Measurement; STAT-05-017) — missing data mechanisms, nonresponse
- Chapter CH021 (Inference Foundations; STAT-06-021) — likelihood and empirical Bayes foundations
- Chapter CH022 (Point Estimation; STAT-06-022) — shrinkage estimators, MSE theory
- Part VIII regression (STAT-08) — regression estimators, mixed models
- Part XVIII domain sciences (STAT-18) — official statistics, census applications

## References / Further Reading

- Särndal, C.-E., Swensson, B. & Wretman, J. (1992). *Model Assisted Survey Sampling*. Springer.
- Rao, J. N. K. & Molina, I. (2015). *Small Area Estimation*, 2nd ed. Wiley. — the standard reference.
- Fay, R. E. & Herriot, R. A. (1979). Estimates of income for small places: an application of James–Stein procedures to census data. *JASA* 74, 269–277.
- Lohr, S. L. (2021). *Sampling: Design and Analysis*, 3rd ed. — weighting and calibration chapters.
- Valliant, R., Dever, J. A. & Kreuter, F. (2013). *Practical Tools for Designing and Weighting Survey Samples*, 2nd ed. Springer.
- Battese, G. E., Harter, R. M. & Fuller, W. A. (1988). An error-components model for prediction of county crop areas using survey and satellite data. *JASA* 83, 28–36.
- Kalton, G. & Flores-Cervantes, I. (2003). Weighting methods. *Journal of Official Statistics* 19, 81–97.
