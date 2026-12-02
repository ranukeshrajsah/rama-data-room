---
domain_id: STAT-11-044
title: Targeted Learning, Double Robustness, and Orthogonal Estimation
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p10-12
keywords: [targeted learning, TMLE, double robustness, orthogonal estimation, debiased estimation, influence function, efficient influence function, AIPW, one-step estimator, causal inference, nuisance parameters, rate conditions]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/11_NONPARAMETRIC_ROBUST_SEMIPARAMETRIC/CH044_TARGETED_LEARNING_DOUBLE_ROBUST.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Targeted Learning, Double Robustness, and Orthogonal Estimation

## Abstract

This chapter develops the modern semiparametric estimation methods that deliver valid inference when nuisance parameters are estimated by flexible machine-learning algorithms. We introduce double robustness—the property that an estimator remains consistent if *either* of two nuisance models is correctly specified—and orthogonal (Neyman-orthogonal) estimating equations, which make the target parameter insensitive to first-order errors in nuisance estimation. We derive the augmented inverse-probability-weighted (AIPW) estimator and TMLE (targeted maximum likelihood estimation), explain the $o_p(n^{-1/4})$ nuisance rate condition, and show how these methods apply to average treatment effects, missing data, and longitudinal settings. Worked examples illustrate AIPW and TMLE on a binary-treatment problem, and the chapter connects to the causal-inference machinery of Part IX.

## Keywords

targeted learning, TMLE, double robustness, orthogonal estimation, debiased estimation, influence function, efficient influence function, AIPW, one-step estimator, causal inference, nuisance parameters, rate conditions

## 1. The Problem: Nuisance Parameters and Machine Learning

Chapter 043 established that semiparametric estimators of $\theta$ are $\sqrt{n}$-consistent when nuisance functions $\eta$ are known or estimated at rate $o_p(n^{-1/4})$. Classical parametric nuisance models (logistic regression for propensity scores, linear models for outcome regression) achieve this but may be misspecified. Modern machine learning (random forests, gradient boosting, neural networks—Part XV/XX) fits nuisances flexibly but often converges slower than $n^{-1/4}$ and without valid inference.

The modern solution has two ingredients:

1. **Orthogonal (Neyman-orthogonal) estimating equations**: equations whose solution is insensitive, to first order, to perturbations of the nuisance parameter.
2. **One-step / targeted updates**: plug-in the ML nuisance estimates, then update the target parameter with a correction term driven by the efficient influence function, restoring $\sqrt{n}$-inference under $o_p(n^{-1/4})$ nuisance rates.

## 2. Double Robustness

Consider estimating the **average treatment effect (ATE)** $\psi_0 = E[Y(1) - Y(0)]$ from observational data with treatment $A \in \{0,1\}$, covariates $X$, outcome $Y$. Two nuisance functions:

- **Propensity score**: $\pi(x) = P(A=1|X=x)$.
- **Outcome regression**: $\mu_a(x) = E[Y|A=a, X=x]$ for $a=0,1$.

The **AIPW (augmented inverse probability weighted) estimator** is

$$\hat\psi_{AIPW} = \frac1n\sum_i \left[ \hat\mu_1(X_i) - \hat\mu_0(X_i) + \frac{A_i(Y_i - \hat\mu_1(X_i))}{\hat\pi(X_i)} - \frac{(1-A_i)(Y_i - \hat\mu_0(X_i))}{1-\hat\pi(X_i)} \right].$$

Its **double robustness** property: $\hat\psi_{AIPW}$ is consistent if *either* $\hat\pi$ is correctly specified *or* both $\hat\mu_0, \hat\mu_1$ are correctly specified (the outcome regressions may share one correct model). Intuitively, the augmentation term corrects IPW bias when the outcome model is right, and the outcome-regression term corrects outcome-model bias when the propensity is right. Neither alone suffices; together they protect against single-model misspecification.

### 2.1 Worked example: AIPW for ATE

Suppose $n=1000$, true ATE $= 2.0$. True $\pi(x) = \mathrm{logit}^{-1}(0.5x_1 - 0.3x_2)$, true $\mu_a(x) = 1 + a + 0.5x_1$. Estimate $\hat\pi$ by logistic regression (correctly specified) and $\hat\mu_a$ by a *misspecified* linear model omitting $x_2$. The IPW part is consistent (propensity correct); the outcome-regression part is biased but the augmentation term $\frac{A(Y-\hat\mu_1)}{\hat\pi}$ has mean zero when $\pi$ is correct, so the bias does not propagate. Result: $\hat\psi_{AIPW} \approx 2.0$ despite the outcome-model misspecification—double robustness in action.

## 3. Orthogonal Estimating Equations

A estimating equation $E[\psi(W; \theta, \eta)] = 0$ is **orthogonal** (Neyman-orthogonal) in $\eta$ if its Gateaux derivative with respect to $\eta$ vanishes at the truth:

$$\left.\frac{d}{dt} E[\psi(W; \theta_0, \eta_0 + t(\eta - \eta_0))]\right|_{t=0} = 0.$$

Consequence: if $\hat\eta$ converges at rate $o_p(n^{-1/4})$, the estimator $\hat\theta$ solving the equation is $\sqrt{n}$-consistent and asymptotically normal with variance equal to that of the oracle estimator using the true $\eta$—the first-order effect of nuisance error cancels. This is the key that unlocks ML-based nuisance estimation.

The efficient influence function (EIF) of Chapter 043 is automatically orthogonal; estimating equations built from it inherit orthogonality. AIPW's estimating function is the EIF for the ATE; TMLE uses the same EIF for its targeting step.

## 4. TMLE: Targeted Maximum Likelihood Estimation

**TMLE** (van der Laan & Rubin, 2006; van der Laan & Rose, 2011) is a one-step estimator that updates an initial ML fit to solve the EIF equation while staying within the model (a "targeted" fluctuation). For the ATE:

1. **Initial estimates**: fit $\hat\pi(x)$ and $\hat\mu_a(x)$ by any method (e.g., Super Learner, an ensemble of ML algorithms).
2. **Targeting step**: fit a fluctuation model, e.g., logistic regression of $Y$ on clever covariates $H_a = A/\hat\pi - (1-A)/(1-\hat\pi)$ added to the outcome model, updating $\hat\mu_a^*$ so that the EIF estimating equation is solved.
3. **Estimate**: $\hat\psi_{TMLE} = \frac1n\sum_i [\hat\mu_1^*(X_i) - \hat\mu_0^*(X_i)]$.

TMLE is doubly robust (inherits AIPW's robustness), respects parameter bounds (estimates stay in $[0,1]$ for probabilities), has good finite-sample behavior, and its variance is estimated by the empirical variance of the EIF. The targeting step is what distinguishes TMLE from plug-in estimation: the initial ML estimates are *updated* to enforce the efficient estimating equation rather than used directly.

## 5. One-Step Estimators and the Debiased Literature

The **one-step estimator** updates a pilot estimate $\hat\theta_{pilot}$ by

$$\hat\theta_{1step} = \hat\theta_{pilot} + \frac{1}{n}\sum_i \mathrm{EIF}(W_i; \hat\theta_{pilot}, \hat\eta),$$

where AIF is the efficient influence function evaluated at the pilot. This is asymptotically equivalent to TMLE and simpler to implement, but can produce out-of-range estimates (e.g., probabilities outside $[0,1]$) that TMLE's fluctuation avoids. Both require the $o_p(n^{-1/4})$ nuisance rate.

This machinery connects to the **debiased/double/debiased machine learning (DML)** literature (Chernozhukov et al.): partialling-out and orthogonal scores allow ML nuisance estimation in partially linear and IV models, enabling valid inference on low-dimensional parameters in high-dimensional settings (Part XX).

## 6. Extensions and Related Targets

- **Missing data**: AIPW/TMLE apply to missing outcomes with missingness mechanism $P(R=1|X,Y)$—the propensity becomes the missingness model; double robustness protects against outcome-model or missingness-model misspecification.
- **Longitudinal data**: longitudinal TMLE and sequential targeted learning handle time-varying treatments and confounding (Part IX causal inference, Part XVIII biostatistics).
- **Other estimands**: ATE is the simplest; TMLE extends to risk ratios, odds ratios, survival curves, and dynamic treatment regimes by choosing the appropriate EIF.
- **Super Learner**: the ensemble nuisance estimator (van der Laan, Polley, Hubbard) that combines ML algorithms by cross-validated risk minimization—standard practice for nuisance estimation in targeted learning.

## 7. The Rate Condition in Practice

The $o_p(n^{-1/4})$ condition is the practical dividing line. Parametric nuisances (logistic regression) easily achieve it. Flexible ML (random forests, boosting) often achieves it in moderate dimensions but can fail in high dimensions or with very rough functions; in those cases, TMLE still gives a consistent point estimate but inference requires sample splitting (cross-fitting) and possibly relaxed rates. **Cross-fitting**—estimating nuisances on one fold and evaluating the EIF on another—removes overfitting bias from the empirical-process term and is standard in DML implementations.

## 8. Practical Pitfalls

- **Positivity violations**: if $\pi(x) \approx 0$ or 1, IPW weights explode; TMLE's bounded update is more stable but positivity is still required for identification.
- **Nuisance rate failures**: very high-dimensional or complex nuisances may violate $o_p(n^{-1/4})$; diagnostics include comparing TMLE estimates across nuisance learners.
- **Clustering dependence**: standard errors must account for clustered data (cluster-level influence functions); iid EIF variance underestimates uncertainty.
- **Model selection for nuisances**: Super Learner mitigates but does not eliminate the risk of a bad library; include simple parametric models alongside ML.
- **Interpretation**: double robustness does not mean "assumption-free"; it requires correct specification of *at least one* nuisance model plus the identifying assumptions (consistency, positivity, no unmeasured confounding).

## 9. Comparative Estimators, Diagnostics, and Implementation

### 9.1 AIPW vs. TMLE vs. One-Step: A Worked Comparison

For the ATE example of §2.1, the three estimators differ in finite-sample behavior:

- **AIPW** is transparent — a weighted sum with augmentation — and doubly robust, but can produce estimates outside the parameter space (e.g., an ATE outside the observed outcome range) and has higher variance when propensity scores are extreme.
- **TMLE** constrains the update to the model (a logistic fluctuation for bounded outcomes), giving estimates that respect bounds and typically smaller finite-sample bias; its targeting step solves the EIF equation exactly, making inference clean.
- **One-step** is the simplest — plug in the EIF correction — but shares AIPW's unboundedness and can be unstable when the EIF is large.

In practice, TMLE is preferred when the outcome is bounded (binary, proportions) or when positivity is borderline; AIPW is preferred for its simplicity and interpretability; one-step is a useful diagnostic — large disagreement between one-step and TMLE signals nuisance-rate or positivity problems.

### 9.2 Diagnostics for Doubly Robust Estimators

Practical diagnostics before trusting a TMLE/AIPW estimate:

1. **Propensity overlap**: plot the distribution of $\hat\pi(X)$; mass near 0 or 1 signals positivity violations. Trimming extreme weights or using overlap weights is a pragmatic (but estimand-changing) remedy.
2. **Nuisance convergence**: compare estimates across different nuisance learners (e.g., logistic regression vs. gradient boosting vs. Super Learner). Stability across learners suggests the $o_p(n^{-1/4})$ condition is met; instability flags a problem.
3. **Cross-fitting residuals**: verify that nuisance predictions on held-out folds are not overfit — the empirical-process term in the EIF variance depends on it.
4. **EIF diagnostics**: the empirical variance of the EIF estimates the asymptotic variance; extremely large EIF values identify influential observations (analogous to influence-function diagnostics in Chapter 042).
5. **Double-robustness check**: refit with one nuisance deliberately misspecified; the estimate should remain stable if the other is correct — a practical, if crude, robustness audit.

### 9.3 Implementation Notes

Standard implementations: R's `tmle`, `DoubleML`, `AIPW` packages; Python's `econml` (DoubleML), `causalml`, `zEpid`. The workflow is consistent across packages: split data (or cross-fit), estimate nuisances on training folds, compute the EIF on test folds, aggregate. Super Learner (van der Laan, Polley, Hubbard 2007) is the recommended nuisance ensemble — it selects among candidate learners by cross-validated risk, protecting against a single bad model choice.

## 10. Limitations and Open Problems

- **The $o_p(n^{-1/4})$ condition is the binding constraint.** In high dimensions or with very complex nuisances, even flexible ML may not achieve this rate; inference then requires either stronger assumptions or alternative methods (e.g., minimax-optimal rates under sparsity, Chapter 020).
- **Positivity is not testable.** The requirement $0 < \pi(x) < 1$ is an assumption about the data-generating process, not a testable hypothesis; observed overlap does not guarantee positivity in unobserved regions of covariate space.
- **Double robustness is not assumption-free.** It protects against *one* model being wrong, not against both being wrong, and not against violation of the identifying assumptions (consistency, no unmeasured confounding, correct missingness mechanism).
- **Clustering and dependence.** Standard iid EIF variance underestimates uncertainty for clustered or longitudinal data; cluster-robust influence functions are required but can be unstable with few clusters.
- **Open problems.** Sharp conditions for valid inference under unknown nuisance rates; TMLE for non-regular functionals; integration with conformal prediction for distribution-free uncertainty (Part XX); and the statistical properties of nuisance estimation by deep neural networks in high dimensions remain active research.

## 11. Technical Derivations and Further Applications

### 11.1 Derivation of the Efficient Influence Function for the ATE

The EIF for the ATE $\psi_0 = E[Y(1) - Y(0)]$ is the key object underlying both AIPW and TMLE. Under sequential ignorability ($Y(a) \perp A \mid X$), consistency, and positivity, the EIF is

$$\mathrm{EIF}(W) = \frac{A(Y - \mu_1(X))}{\pi(X)} - \frac{(1-A)(Y - \mu_0(X))}{1-\pi(X)} + \mu_1(X) - \mu_0(X) - \psi_0,$$

where $\mu_a(X) = E[Y \mid A=a, X]$ and $\pi(X) = P(A=1 \mid X)$. The derivation proceeds by computing the pathwise derivative of the ATE functional along a one-dimensional submodel and projecting onto the tangent space — the same tangent-space machinery as Chapter 043 §5. The EIF has mean zero at the truth and variance equal to the semiparametric efficiency bound; any regular asymptotically linear estimator of the ATE has asymptotic variance at least $E[\mathrm{EIF}^2]/n$.

The EIF's structure reveals the double robustness: the augmentation terms $A(Y-\mu_1)/\pi$ and $(1-A)(Y-\mu_0)/(1-\pi)$ are mean-zero when the propensity is correct (regardless of outcome model), while the outcome-regression terms $\mu_1 - \mu_0$ are correct when the outcome models are correct (regardless of propensity). The EIF is the unique function in the tangent space orthogonal to all nuisance directions — this is why solving the EIF equation is both efficient and doubly robust.

### 11.2 The TMLE Fluctuation Model in Detail

For the ATE with bounded outcome $Y \in [0,1]$, the targeting step fits a fluctuation model for the outcome regression. The clever covariate is

$$H_A = \frac{A}{\hat\pi(X)} - \frac{1-A}{1-\hat\pi(X)},$$

and the fluctuation is a logistic regression of $Y$ on $H_A$ added to the initial outcome model: $\mathrm{logit}\, \hat\mu_A^*(X) = \mathrm{logit}\, \hat\mu_A(X) + \epsilon H_A$, where $\epsilon$ is estimated by maximum likelihood. The updated predictions $\hat\mu_A^*$ solve the EIF equation exactly, giving $\hat\psi_{TMLE} = \frac1n \sum_i [\hat\mu_1^*(X_i) - \hat\mu_0^*(X_i)]$. The logistic fluctuation respects the $[0,1]$ bound; for unbounded outcomes a linear fluctuation is used instead. The targeting step is what distinguishes TMLE from plug-in estimation: the initial ML estimates are *updated* to enforce the efficient estimating equation rather than used directly.

### 11.3 Cross-Fitting: Removing Overfitting Bias

When nuisances are estimated by flexible ML on the same data used for the EIF, overfitting bias enters through the empirical-process term. **Cross-fitting** solves this: split the data into $K$ folds, estimate nuisances on $K-1$ folds, and evaluate the EIF on the held-out fold; rotate and average. This ensures the EIF is evaluated on data independent of the nuisance estimates, restoring the $o_p(n^{-1/4})$ rate condition under weaker assumptions. Cross-fitting is standard in DML implementations and is essential when nuisance learners are highly adaptive (deep networks, boosting with many iterations).

### 11.4 Extensions: Survival, Longitudinal, and Dynamic Regimes

- **Survival TMLE**: estimates survival curves or restricted mean survival time under censoring, using the EIF for the survival functional; the nuisance includes the censoring mechanism and the outcome regression.
- **Longitudinal TMLE**: handles time-varying treatments and confounding via sequential targeting — each time point's treatment effect is targeted conditional on the history, building up to the longitudinal intervention effect.
- **Dynamic treatment regimes**: TMLE estimates optimal dynamic regimes (treatment rules that adapt to evolving covariates) by targeting the regime's value; the EIF involves the regime's propensity and outcome models.
- **Missing data**: AIPW/TMLE for missing outcomes use the missingness indicator $R$ in place of treatment $A$; the propensity becomes $P(R=1 \mid X,Y)$ and double robustness protects against outcome-model or missingness-model misspecification.

### 11.5 Worked Example: AIPW vs. IPW vs. Outcome Regression

Return to the ATE example of §2.1 with $n = 1000$, true ATE $= 2.0$. Three estimators:

- **IPW alone**: $\hat\psi_{IPW} = \frac1n \sum_i \frac{A_i Y_i}{\hat\pi(X_i)} - \frac{(1-A_i)Y_i}{1-\hat\pi(X_i)}$. Consistent if $\hat\pi$ is correct; high variance when $\hat\pi$ is near 0 or 1; biased if $\hat\pi$ is misspecified.
- **Outcome regression alone**: $\hat\psi_{OR} = \frac1n \sum_i [\hat\mu_1(X_i) - \hat\mu_0(X_i)]$. Consistent if both $\hat\mu_a$ are correct; biased if either is misspecified; lower variance than IPW when the outcome model is good.
- **AIPW**: combines both; consistent if *either* is correct; variance between the two extremes.

Numerically, suppose the outcome model is misspecified (omits $x_2$) but the propensity is correct. IPW gives $\hat\psi \approx 2.0$; OR gives $\hat\psi \approx 1.7$ (biased); AIPW gives $\hat\psi \approx 2.0$ — the augmentation term corrects the OR bias. If instead the propensity is misspecified but the outcome model is correct, IPW is biased, OR is consistent, and AIPW remains consistent. This is the double-robustness guarantee in action.

### 11.6 Sensitivity to Positivity Violations

When $\pi(x) \approx 0$ or 1, IPW weights explode and AIPW variance inflates. Practical remedies: (i) trim observations with extreme propensity scores (changes the estimand to the overlap population); (ii) use overlap weights $h(x) = \pi(x)(1-\pi(x))$ which target a different but well-defined estimand; (iii) TMLE's bounded update is more stable but cannot overcome fundamental positivity violations. The key point: positivity is an *identification* assumption, not a statistical one — no estimator can recover the ATE for covariate regions with no treated or no control units.

### 11.7 Software, Reproducibility, and Reporting

Standard implementations: R's `tmle`, `DoubleML`, `AIPW`, `sl3` (Super Learner); Python's `econml` (DoubleML, CausalML), `causalml`, `zEpid`. The workflow is consistent: specify the estimand, choose the EIF, estimate nuisances (preferably with Super Learner or cross-fitted ML), compute the EIF-based estimate and variance. Reporting should include: the estimand definition, the identifying assumptions (consistency, positivity, no unmeasured confounding), the nuisance learners used, cross-fitting folds, the EIF variance estimate, and diagnostics (propensity overlap, nuisance stability). The `estimatr` R package and `DoubleML` Python package produce publication-ready output with these diagnostics built in.

### 11.8 When Targeted Learning Is Not the Right Tool

TMLE/AIPW are not always appropriate: (i) when the estimand is not pathwise differentiable (non-regular functionals); (ii) when positivity is severely violated and no overlap population is acceptable; (iii) when the sample is too small for reliable nuisance estimation; (iv) when the goal is prediction rather than causal inference — standard ML methods may suffice. The method is a tool for valid inference under flexible nuisance estimation, not a universal solution.

## 12. Conclusion / Synthesis

Double robustness and orthogonal estimation solve the modern problem of combining flexible machine learning with valid parametric inference. AIPW provides the transparent estimating-equation form; TMLE adds targeted fluctuation for boundedness and finite-sample stability; one-step estimators offer simplicity; cross-fitting and Super Learner handle practical nuisance estimation. These methods—rooted in Chapter 043's semiparametric efficiency theory—are the current standard for causal inference with high-dimensional confounding, missing data, and longitudinal treatments, connecting the classical estimating-equation framework to the machine-learning era. The survival-analysis chapters (045–046) apply the same partial-likelihood and estimating-equation machinery to time-to-event data.

## Cross-References

- Chapter 043 (Semiparametric Models and Estimating Equations; STAT-11-043)
- Chapter 042 (Robust Estimation; STAT-11-042)
- Chapter 045–046 (Survival Analysis; STAT-12-045/046)
- Part IX DOE/Causal: potential outcomes, confounding, and identification assumptions
- Part XX High-Dimensional/Modern: DML, orthogonalization, high-dimensional inference
- Part XV Statistical Learning: Super Learner and ML nuisance estimation

## References / Further Reading

- van der Laan, M. J., & Rose, S. (2011). *Targeted Learning: Causal Inference for Observational and Experimental Data*. Springer.
- van der Laan, M. J., & Rubin, D. (2006). Targeted maximum likelihood learning. *International Journal of Biostatistics*, 2(1), Article 11.
- Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W., & Robins, J. (2018). Double/debiased machine learning for treatment and structural parameters. *Econometrics Journal*, 21(1), C1–C68.
- Tsiatis, A. A. (2006). *Semiparametric Theory and Missing Data*. Springer.
- Kennedy, E. H. (2023). Towards optimal doubly robust estimation of heterogeneous causal effects. *arXiv:2004.14497* (and related work on one-step estimators).
- Bang, H., & Robins, J. M. (2005). Doubly robust estimation in missing data and causal inference models. *Biometrics*, 61(4), 962–973.
- Scharfstein, D. O., Rotnitzky, A., & Robins, J. M. (1999). Adjusting for nonignorable drop-out using semiparametric nonresponse models. *Journal of the American Statistical Association*, 94(448), 1096–1120.
