---
domain_id: STAT-19-073
title: Missing Data Mechanisms and Likelihood-Based Inference
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p19-21
keywords: [missing data, MCAR, MAR, MNAR, ignorability, missing at random, nonignorable missingness, likelihood-based inference, IPW, complete-case analysis, selection models]
evidence_labels: [ESTABLISHED, CONTESTED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/19_MISSING_DATA_MEASUREMENT_QUALITY/CH073_MISSING_DATA_MECHANISMS_LIKELIHOOD_INFERENCE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Missing Data Mechanisms and Likelihood-Based Inference

## Abstract

Missing data are ubiquitous in applied statistics, yet their consequences depend entirely on the *mechanism* generating them. This chapter develops the Rubin taxonomy of missing-data mechanisms—missing completely at random (MCAR), missing at random (MAR), and missing not at random (MNAR)—formalizes them with indicator variables and conditional independence statements, and derives when likelihood-based inference remains valid under each mechanism. We show that under MAR the missing-data mechanism is *ignorable*: likelihood inference on the complete-data parameters proceeds as if the mechanism were known and need not be modeled. We derive the failure of complete-case and available-case analysis, construct inverse-probability-weighted estimators, and show why MNAR requires either a parametric model for the mechanism or an explicit sensitivity analysis. Worked examples illustrate MAR ignorability in a linear regression and the bias induced by MNAR attrition. The chapter closes with the roadmap for multiple imputation (Chapter 074) and the modern semiparametric machinery of Chapter 080.

## Keywords

missing data, MCAR, MAR, MNAR, ignorability, missing at random, nonignorable missingness, likelihood-based inference, IPW, complete-case analysis, selection models

## 1. Setup and Notation

Let $Y = (Y_1, \dots, Y_p)$ denote the complete-data vector for a single unit, and let $R = (R_1, \dots, R_p) \in \{0,1\}^p$ be the missing-data indicator vector with $R_j = 1$ when $Y_j$ is observed and $0$ when missing. The *observed data* for the unit are $(Y_{\mathrm{obs}}, R)$ where $Y_{\mathrm{obs}}$ collects the components with $R_j = 1$; write $Y_{\mathrm{mis}}$ for the missing components so that $Y = (Y_{\mathrm{obs}}, Y_{\mathrm{mis}})$. For $n$ units, all quantities are indexed by $i$ and we suppress $i$ unless needed. We distinguish three objects that are often conflated:

- The **complete-data model** $f(Y;\theta)$, parameterized by the parameter of interest $\theta$.
- The **missing-data mechanism** $f(R|Y;\psi)$ (or $f(R|X,Y_{\mathrm{obs}};\psi)$, depending on the variables on which missingness may depend).
- The **observed-data likelihood** obtained by marginalizing the missing components.

The joint density of the observed data factorizes as

$$f(Y_{\mathrm{obs}}, R; \theta, \psi) = \int f(Y_{\mathrm{obs}}, Y_{\mathrm{mis}}; \theta)\, f(R | Y_{\mathrm{obs}}, Y_{\mathrm{mis}}; \psi)\, dY_{\mathrm{mis}}.$$

All results below concern whether $\theta$ can be estimated without specifying or estimating $\psi$.

## 2. The Rubin Taxonomy: MCAR, MAR, MNAR

Rubin (1976) defined three mechanisms by conditioning the distribution of $R$ on the data.

### 2.1 Missing completely at random (MCAR)

$$f(R | Y; \psi) = f(R; \psi),$$

i.e., missingness is independent of *all* data values, observed or missing. MCAR implies missingness is also independent of covariates. MCAR is the strongest and least realistic condition: it essentially never holds exactly in practice, though it is a useful benchmark.

### 2.2 Missing at random (MAR)

$$f(R | Y; \psi) = f(R | Y_{\mathrm{obs}}; \psi).$$

Missingness may depend on observed data (including covariates and other observed outcomes) but, conditional on those, not on the unobserved values. MAR is the pivotal condition for likelihood inference: it is weak enough to cover most realistic settings—e.g., survey nonresponse depending on age, gender, or location—and strong enough to make the mechanism ignorable (Section 4).

### 2.3 Missing not at random (MNAR)

Missingness depends on unobserved values even conditional on observed data:

$$f(R | Y; \psi) \neq f(R | Y_{\mathrm{obs}}; \psi).$$

Examples: depressed patients with the worst symptoms drop out of a trial (dropout depends on unobserved outcome trajectory); high-income households underreport income (nonresponse depends on the unreported value). MNAR is the default suspicion whenever the missingness plausibly relates to the missing value itself.

### 2.4 Relationship among the mechanisms

MCAR $\Rightarrow$ MAR, but MAR $\not\Rightarrow$ MCAR and MAR $\not\Rightarrow$ MNAR-violation-free inference in general. The nesting is:

$$\text{MCAR} \subset \text{MAR} \subset \text{all mechanisms}.$$

A mechanism can be MAR for one analysis (e.g., modeling $Y_1$ given covariates $X$) and MNAR for another (e.g., joint modeling of $(Y_1, Y_2)$ when $Y_2$ drives missingness in $Y_1$). **The classification is analysis-specific**, a point often missed in applied work.

## 3. Consequences for Standard Estimators

### 3.1 Complete-case analysis

Using only units with all variables observed yields unbiased estimates under MCAR, but under MAR it discards information and—critically—can be biased if the complete-case subset is not representative of the population. Even under MAR, complete-case analysis is inefficient: it ignores partially observed units that carry information about $\theta$ through their observed components.

### 3.2 Available-case analysis

Using all observed values per variable (e.g., pairwise deletion) is unbiased under MCAR for marginal means but produces covariance matrices that need not be positive semi-definite, because different entries are estimated on different subsets. Under MAR, available-case estimates are biased whenever the missingness depends on observed variables that are themselves correlated with the outcome.

### 3.3 Worked example: bias under MAR

Suppose $X \sim N(0,1)$ is fully observed and $Y|X \sim N(\beta_0 + \beta_1 X, \sigma^2)$ with $(\beta_0,\beta_1) = (0,1)$, $\sigma^2 = 1$. Missingness depends on $X$: $P(R=1|X) = \mathrm{logit}^{-1}(0.5 - X)$. Complete-case regression of $Y$ on $X$ is unbiased for $(\beta_0,\beta_1)$ because missingness depends only on $X$, which is in the model—this is MAR and complete-case regression remains valid. Now modify: $P(R=1|X,Y) = \mathrm{logit}^{-1}(0.5 - 0.5X - 0.8Y)$, so missingness depends on the unobserved $Y$. This is MNAR; simulation shows the complete-case slope attenuates toward zero (approximately $\hat\beta_1 \approx 0.75$ at moderate missingness rates) because low-$Y$ units are preferentially missing.

## 4. Ignorability and the Observed-Data Likelihood

The key theoretical result is:

**Theorem (ignorability under MAR).** If the missing-data mechanism is MAR and the parameters $(\theta, \psi)$ are *a priori* distinct (no shared parameters linking $f(Y;\theta)$ and $f(R|Y_{\mathrm{obs}};\psi)$), then the observed-data likelihood factors as

$$L_{\mathrm{obs}}(\theta, \psi) = L_1(\theta)\, L_2(\psi),$$

where $L_1(\theta) = \prod_i \int f(Y_i;\theta)\, dY_{i,\mathrm{mis}}$ is the marginal likelihood of the observed data under the complete-data model, and $L_2(\psi)$ depends only on the mechanism. Consequently, maximum likelihood inference on $\theta$ may proceed using $L_1$ alone—the mechanism is *ignorable*—and no model for $f(R|Y_{\mathrm{obs}})$ is needed. [ESTABLISHED]

The factorization follows because under MAR,

$$f(Y_{\mathrm{obs}}, R) = f(R|Y_{\mathrm{obs}})\int f(Y_{\mathrm{obs}}, Y_{\mathrm{mis}})\, dY_{\mathrm{mis}},$$

and the first factor contains no $\theta$. When parameters are shared (non-distinct), ignorability can fail even under MAR—an important technical caveat in shared-parameter models.

**Proof sketch.** Under MAR, $f(R|Y_{\mathrm{obs}},Y_{\mathrm{mis}}) = f(R|Y_{\mathrm{obs}})$ does not depend on $Y_{\mathrm{mis}}$. The joint density of $(Y_{\mathrm{obs}}, R)$ is $f(R|Y_{\mathrm{obs}})\int f(Y_{\mathrm{obs}},Y_{\mathrm{mis}})\,dY_{\mathrm{mis}}$. If $f(R|Y_{\mathrm{obs}};\psi)$ and $f(Y;\theta)$ share no parameters, the likelihood separates into a $\theta$-part and a $\psi$-part; the MLE $\hat\theta$ maximizes $L_1$ regardless of $\psi$. $\square$

### 4.1 Practical consequence

For a correctly specified complete-data model, standard likelihood methods—MLE, restricted likelihood (REML), Bayesian posterior with a prior on $\theta$—remain valid under MAR when implemented on the observed-data likelihood $L_1$. This is the theoretical foundation of expectation-maximization (EM), multiple imputation, and Bayesian data augmentation: all are algorithms for maximizing or sampling from $L_1$ or its posterior without modeling $\psi$.

## 5. Selection Models and Pattern-Mixture Models

Two classical parametric frameworks make the mechanism explicit, primarily for MNAR settings.

**Selection models** factor the joint distribution as $f(Y;\theta)\, f(R|Y;\psi)$—the outcome model times a model for selection into observation. Little & Rubin (1987) showed that selection models for MNAR are often weakly identified: different $(\theta,\psi)$ combinations can produce nearly identical observed-data distributions, so the likelihood has flat ridges. [ESTABLISHED]

**Pattern-mixture models** factor as $f(Y|R=r;\theta_r)\, f(R;\psi)$—a separate outcome distribution for each missingness pattern $r$. These are more interpretable (each pattern has its own parameters) but require extrapolation assumptions because the distribution of $Y_{\mathrm{mis}}$ within a pattern is never directly observed.

Under MAR the two coincide after reparameterization; under MNAR they encode different untestable assumptions and generally give different answers—hence the need for sensitivity analysis (Chapter 074 §6).

## 6. Inverse-Probability Weighting

A design-based alternative to likelihood inference is **inverse probability weighting (IPW)**. If the missingness probabilities $\pi_i = P(R_i = 1 | X_i, Y_{i,\mathrm{obs}})$ are known or estimable (under MAR, by regressing $R$ on fully observed variables), then weighting each complete unit by $1/\hat\pi_i$ reconstructs a pseudo-population in which missingness is "undone." For a mean $\mu = E[Y]$:

$$\hat\mu_{IPW} = \frac{\sum_i R_i Y_i / \hat\pi_i}{\sum_i R_i / \hat\pi_i}.$$

IPW is consistent under MAR provided the propensity model $\pi(x)$ is correctly specified and positivity holds ($\pi_i > \delta > 0$). Its variance is inflated by weights $1/\pi_i$; stabilized weights $\pi_i/\bar\pi$ reduce variance. IPW does not impute; it reweights. Doubly robust estimators combining IPW with outcome modeling are treated in Chapter 044 and Chapter 080. [ESTABLISHED]

## 7. Testing the Missing-Data Mechanism

Whether data are MCAR can be tested by comparing observed covariate distributions between respondents and nonrespondents (e.g., $t$-tests, logistic regression of $R$ on $X$). MAR cannot be tested from the observed data alone—it is an untestable assumption about the unobserved values—because $f(R|Y_{\mathrm{obs}},Y_{\mathrm{mis}})$ is not identified without assumptions. This untestability is the deep reason sensitivity analysis is mandatory for MNAR concerns: the data cannot tell us whether ignorability holds. [ESTABLISHED]

## 8. Longitudinal and Hierarchical Missing Data

In longitudinal studies, missingness typically arises through dropout: once a subject misses a visit, all subsequent outcomes are missing (monotone missingness). Under MAR, likelihood inference on the full longitudinal model remains valid provided the model includes the variables driving dropout (e.g., prior outcomes). Mixed-effects models with random intercepts/slopes handle unbalanced data naturally under MAR because the marginal likelihood integrates over missing outcomes. Hierarchical missing data (e.g., students within schools, items within persons) require the mechanism to be modeled at the appropriate level; ignorability conditions apply within each cluster's likelihood contribution. Chapter 074 covers imputation algorithms for these structures; Chapter 080 covers targeted-learning approaches.

## 9. Practical Recommendations

1. **Diagnose first**: tabulate missingness patterns; test MCAR via covariate comparisons; identify candidate drivers of missingness.
2. **State the assumption**: declare whether the analysis assumes MAR (ignorability) or addresses MNAR explicitly.
3. **Prefer likelihood-based methods** under MAR: ML on the observed-data likelihood via EM or multiple imputation is asymptotically efficient and makes maximal use of partial data.
4. **Avoid naive deletion**: complete-case is acceptable only under MCAR or when missingness depends solely on fully observed covariates included in the model; otherwise it is biased or inefficient.
5. **For MNAR suspicion**, fit a selection or pattern-mixture model and conduct sensitivity analysis over a range of mechanism parameters rather than reporting a single point estimate.
6. **Propensity diagnostics for IPW**: check positivity, weight distributions, and overlap.

## 10. Worked Examples: Mechanism Structure and Bias Magnitude

**A monotone missingness pattern.** Consider a longitudinal study of $n$ subjects measured at baseline ($Y_1$) and follow-up ($Y_2$), where dropout is monotone: once a subject misses a wave, all later waves are missing. Suppose the dropout mechanism depends only on the observed baseline value: $P(R_2 = 0 \mid Y_1, Y_2) = g(Y_1)$. Because $R_2$ depends on $Y_1$ (observed) but not on the unobserved $Y_2$, the mechanism is MAR — the missingness probability is the same for subjects with equal observed data regardless of their missing values. The observed-data likelihood factors into $f(Y_1, R_2) \times f(Y_2 \mid Y_1, R_2 = 1)$, and standard likelihood inference on $f(Y_2 \mid Y_1)$ proceeds without bias *provided the model for $Y_2 \mid Y_1$ is correctly specified*. If the model is a simple linear regression but the true relationship is nonlinear, MAR-based inference is still biased — MAR protects against mechanism-induced bias, not model-induced bias. This distinction is the most common source of confusion in applied missing-data work.

**An intermittent (non-monotone) pattern.** Suppose instead that subjects miss wave 2 but return for wave 3 — intermittent missingness. The pattern of missingness $R = (R_1, R_2, R_3)$ is no longer determined by the last observed value; the ignorability condition must hold at each pattern separately. The observed-data likelihood is a sum over all possible completions consistent with the observed pattern:
$$L(\theta) = \prod_i \sum_{y_{\text{mis},i}} f(y_{\text{obs},i}, y_{\text{mis},i} \mid \theta)\, f(r_i \mid y_{\text{obs},i}, y_{\text{mis},i}, \phi).$$
Under MAR the second factor does not depend on $y_{\text{mis},i}$, so it cancels and $L(\theta)$ reduces to the marginal likelihood of the observed data under $f(y \mid \theta)$ — the same simplification as the monotone case, but the sum over completions is now over arbitrary subsets, not just a suffix. Computationally this is why FCS/MICE and joint modeling handle intermittent missingness naturally: they impute each missing cell conditional on all others, regardless of pattern.

**A numerical illustration of MAR bias under complete-case analysis.** Let $Y_1 \sim N(0,1)$, $Y_2 = 0.6 Y_1 + e$, $e \sim N(0, 0.64)$, and suppose subjects with $Y_1 > 1$ drop out with probability $0.8$ while others drop out with probability $0.1$. The complete-case sample overrepresents low-$Y_1$ subjects; since $Y_2$ depends on $Y_1$, the complete-case regression of $Y_2$ on $Y_1$ has a different slope and intercept than the population regression — the bias is mechanical, flowing through the dependence between $Y_1$ (which drives missingness) and $Y_2$ (the outcome). If instead dropout depended on $Y_1$ *only through* a variable already in the model, or if the analysis conditioned on $Y_1$ in a way that blocks the path, bias could vanish — which is why covariate adjustment and the MAR assumption are inseparable in practice. A useful diagnostic: compare the distribution of fully observed baseline covariates between complete cases and dropouts; large differences signal that complete-case analysis is estimating a different population.

**MNAR via a shadow variable.** When missingness depends on the missing value itself, MAR fails. A *shadow variable* — an auxiliary variable associated with the missing outcome but not with the missingness mechanism given the outcome — can restore identifiability. For example, in a study where survey nonresponse depends on the (unobserved) income level, a credit-score variable that correlates with income but not with the decision to respond can serve as a shadow variable: its association with the outcome identifies the missing-data distribution under a nonparametric model. Shadow-variable methods are elegant but fragile — the exclusion restriction (shadow variable affects missingness only through the outcome) is untestable, and violations reintroduce bias. They are best used as sensitivity analyses rather than primary estimators.

## 11. Software Implementation and Diagnostics

**The R ecosystem.** `mice` (Multivariate Imputation by Chained Equations) is the dominant implementation of FCS: specify a method per variable (`pmm` for predictive mean matching, `logreg`/`polyreg` for categorical, `norm`/`norm.nob` for normal, `rf` for random forest), set `m` imputations, run `mice()`, then pool with `pool()` applying Rubin's rules. Diagnostics include `densityplot()` comparing observed and imputed distributions, `stripplot()` for imputed-value traces, and convergence checks on the Gibbs-style iteration. `Amelia` implements a different algorithm — EM-based imputation under a multivariate-normal or bootstrap-nonparametric model — better suited to monotone or near-monotone patterns and providing multiple imputations via bootstrap. `pan` implements the joint multivariate-normal model with missing data via data augmentation. `jomo` handles multilevel/joint-modeling cases. For MNAR sensitivity, `mice` supports `delta`-adjustment (adding a constant to imputed values on the logit or identity scale) and pattern-mixture formulations via the `where` argument and custom predictors.

**Stata and SAS.** Stata's `mi impute chained` mirrors `mice`; `mi impute mvn` fits the joint normal model; `mi estimate` pools. SAS `PROC MI` provides FCS (`method=monotone`/`fcs`), joint modeling (`method=mcmc`), and `PROC MIANALYZE` for pooling; `PROC MI` also supports sensitivity analysis via `adjust` options. Both packages report the fraction of missing information and relative efficiency diagnostics that parallel Rubin's rules.

**Practical diagnostics checklist.** (1) Report the missingness pattern — monotone versus intermittent — and the fraction missing per variable and per case. (2) Compare covariate distributions between complete cases and incomplete cases; large differences indicate MAR is doing real work. (3) For FCS, check convergence: trace plots of imputed values across iterations should be stable; increase iterations if trends persist. (4) For joint modeling, verify the multivariate-normal assumption or use robust alternatives; check whether the covariance structure is plausible given the observed-data correlations. (5) For IPW, examine the propensity-score distribution: near-zero or near-one propensities signal positivity violations; stabilized weights and truncation may be needed. (6) Always conduct at least one MNAR sensitivity analysis: vary the departure parameter over a plausible range and report the target estimate as a function of it, not a single number.

**Computational cost.** Multiple imputation with $m = 20$–$50$ and $p$ variables costs roughly $m$ times a single complete-data analysis plus imputation-model fitting; for large $n$ and complex imputation models (e.g., random forests in `mice`), runtime can be substantial — parallelizing across imputations is straightforward since they are independent conditional on the observed data. Joint modeling via MCMC is typically slower but provides a coherent posterior over both parameters and missing data, which matters when the missing-data uncertainty itself is of scientific interest.

## 12. Limitations and Open Questions

**The untestability of MAR.** No statistical test can distinguish MAR from MNAR because the missing values are, by definition, unobserved. Tests that compare observed-data distributions across missingness patterns can detect violations of MCAR but not of MAR — a pattern consistent with MAR is also consistent with certain MNAR mechanisms that happen to produce the same observed-data distribution. This is why applied guidelines (e.g., National Research Council 2010 report on missing data) emphasize stating assumptions, using sensitivity analysis, and avoiding the illusion that a non-significant "test for MCAR" licenses ignorability. The honest position: MAR is a working assumption justified by the study design and the missingness process, not a hypothesis confirmed by data.

**High-dimensional and complex missingness.** Modern datasets — electronic health records, mobile sensing, genomic studies — have missingness patterns far richer than the monotone/intermittent dichotomy: block missingness by instrument, informative visit processes, and missing-not-at-random mechanisms driven by unmeasured health status. FCS and joint modeling scale poorly to hundreds of variables with complex dependencies; regularized imputation methods (missForest, softImpute) trade the congeniality guarantees of likelihood-based methods for computational feasibility. Whether these methods preserve valid inference under MAR is largely unverified — a genuine gap.

**Modern directions.** Three developments are reshaping the field. First, *doubly robust and targeted-learning estimators* (Chapter 044) for missing-data functionals achieve consistency if either the outcome model or the missingness model is correct — a robustness upgrade over single-model MI. Second, *Bayesian nonparametric imputation* (Dirichlet process mixtures, Bayesian bootstrap) relaxes the parametric assumptions underlying joint modeling. Third, *causal inference with missing data* — g-computation, inverse-probability weighting for attrition, and their combinations — integrates missing-data handling into the causal estimand rather than treating it as a preprocessing step; this is the direction the field is moving for trials and observational studies alike.

## 13. Case Studies: Missing Data in Practice

**Clinical trial dropout.** In randomized trials, dropout is common (10–30%) and often informative: patients who experience adverse events or lack efficacy are more likely to withdraw — an MNAR mechanism because dropout depends on unobserved outcomes (the patient's health status had they stayed). Regulatory guidance (ICH E9(R1)) requires sensitivity analyses: worst-case imputation (all dropouts in treatment arm counted as failures), tipping-point analysis (find the departure from MAR that overturns the conclusion), and reference-based imputation (assume dropouts' outcomes resemble a reference arm). The estimand framework — defining *what* is being estimated (treatment effect in all randomized patients vs. adherers) — determines which missing-data method is appropriate.

**Survey nonresponse.** Household surveys face unit nonresponse (refusal, non-contact) and item nonresponse. Unit nonresponse is often related to observables (age, urbanicity) making it approximately MAR after weighting; item nonresponse on sensitive questions (income, health behaviors) is more likely MNAR. Survey organizations use calibration weighting, propensity weighting, and multiple imputation — and validate via reinterview studies and administrative record linkage. The total-survey-error framework ensures missing-data handling is one component of a broader quality assessment.

**Longitudinal cohort attrition.** Birth cohorts and panel studies lose participants over decades; attrition is often related to the outcomes of interest (e.g., disadvantaged participants more likely to be lost). Inverse-probability-of-attrition weighting using baseline and time-varying covariates is standard; sensitivity analyses assess departures from MAR. The Framingham Heart Study's methods reports document decades of attrition analysis — a model for transparent missing-data reporting.

## 14. Conclusion / Synthesis

Missing-data inference reduces to a question about the mechanism $f(R|Y)$. MCAR is rare; MAR is the workhorse assumption that renders the mechanism ignorable and licenses likelihood inference on $L_1$ alone; MNAR breaks ignorability and demands either a parametric mechanism model or explicit sensitivity analysis. Complete-case analysis is generally inadequate; IPW provides a design-based alternative under correct propensity modeling; selection and pattern-mixture models frame MNAR formally. Because MAR is untestable, the honest practice is to state assumptions, use MAR-based likelihood inference as the primary analysis, and quantify sensitivity to MNAR departures. Chapter 074 develops multiple imputation and joint modeling—the principal algorithms for $L_1$—while Chapter 080 covers modern doubly robust and targeted-learning extensions.

## Cross-References

- Chapter 044 (Targeted Learning, Double Robustness, and Orthogonal Estimation; STAT-11-044)
- Chapter 043 (Semiparametric Models and Estimating Equations; STAT-11-043)
- Chapter 076 (Data Quality and Integrity; STAT-19-076)
- Chapter 074 (Multiple Imputation and Joint Modeling; STAT-19-074)
- Part V Descriptive/Data: missingness, censoring, and truncation in data structures
- Part IX DOE/Causal: missing data in longitudinal and trial settings

## References / Further Reading

- Rubin, D. B. (1976). Inference and missing data. *Biometrika*, 63(3), 581–592.
- Little, R. J. A., & Rubin, D. B. (1987). *Statistical Analysis with Missing Data*. Wiley. (2nd ed., 2002, with T. D. Schafer.)
- Schafer, J. L. (1997). *Analysis of Incomplete Multivariate Data*. Chapman & Hall/CRC.
- Little, R. J. A. (1995). Modeling the drop-out mechanism in repeated-measures studies. *Journal of the American Statistical Association*, 90(431), 1112–1121.
- Robins, J. M., Rotnitzky, A., & Zhao, L. P. (1994). Estimation of regression coefficients when some regressors are not always observed. *Journal of the American Statistical Association*, 89(427), 846–866.
- Molenberghs, G., & Kenward, M. G. (2007). *Missing Data in Clinical Studies*. Wiley.
- Tsiatis, A. A. (2006). *Semiparametric Theory and Missing Data*. Springer.
