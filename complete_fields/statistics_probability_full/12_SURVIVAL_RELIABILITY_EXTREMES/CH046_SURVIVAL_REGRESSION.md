---
title: "Survival Analysis II: Regression Models, Competing Risks, and Advanced Extensions"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/12_SURVIVAL_RELIABILITY_EXTREMES/CH046_SURVIVAL_REGRESSION.md
document_type: chapter
last_reviewed: 2026-11-29
domain_id: STAT-12-046
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p12
keywords: "[survival analysis, Cox proportional hazards, partial likelihood, accelerated failure time, competing risks, Fine-Gray, multi-state models, frailty, cure models, Bayesian survival, dynamic prediction, C-index]"
evidence_labels: "[ESTABLISHED, EMERGING]"
---

# Survival Analysis II: Regression Models, Competing Risks, and Advanced Extensions

## Abstract

This chapter develops the regression and advanced machinery of survival analysis on the foundations of Chapter 045 (survival/hazard functions, censoring, Kaplan–Meier, Nelson–Aalen, log-rank). We present the Cox proportional-hazards model with its partial likelihood, variance estimation, and diagnostics; parametric survival models (Weibull, log-normal, Gompertz) and accelerated failure-time models; competing-risks theory with cause-specific hazards, cumulative incidence functions, and the Fine–Gray subdistribution model; multi-state and recurrent-event models; frailty and cure models; interval-censored data methods; Bayesian survival; dynamic prediction with landmarking and joint modeling; and model validation via the concordance index and calibration. Throughout we distinguish the estimand (causal vs. predictive vs. prognostic) and flag where methods rest on assumptions—particularly the proportional-hazards assumption—that are routinely violated.

## Keywords

Cox proportional hazards, partial likelihood, Efron and Breslow tie corrections, Schoenfeld residuals, Weibull model, log-normal model, Gompertz model, accelerated failure time, competing risks, cause-specific hazard, cumulative incidence, Fine–Gray, subdistribution hazard, multi-state models, frailty, cure models, interval censoring, Turnbull estimator, Bayesian survival, dynamic prediction, landmarking, C-index, calibration

## 1. From Nonparametric Curves to Regression

Chapter 045 estimated survival nonparametrically within groups. Real studies need a model linking covariates $oldsymbol{Z} = (Z_1, \dots, Z_p)$ to the event time $T$ and accommodating censoring in the likelihood. Two families dominate: **hazard-based** models, which model $h(t \mid \boldsymbol{Z})$, and **time-scale-based** models (AFT), which model $\log T$ or $S(t\mid\boldsymbol{Z})$ directly. The choice is not cosmetic—it determines what the coefficients mean and which assumptions are testable.

A unifying device is the **counting process** $N_i(t) = \mathbf{1}\{T_i \le t, \delta_i = 1\}$ and the **at-risk indicator** $Y_i(t) = \mathbf{1}\{T_i \wedge C_i \ge t\}$ for subject $i$. Under independent (non-informative) censoring, the likelihood factors into contributions over observed event times—this factorization drives everything that follows.

## 2. The Cox Proportional Hazards Model

### 2.1 Model and partial likelihood

The Cox model [ESTABLISHED] (Cox, 1972) specifies

$$h(t \mid \boldsymbol{Z}) = h_0(t)\,\exp(\boldsymbol{\beta}^\top \boldsymbol{Z}),$$

where $h_0(t)$ is an unspecified baseline hazard and $\boldsymbol{\beta}$ is a $p$-vector of log-hazard-ratio parameters. The **proportional hazards (PH) assumption** says covariates multiply the hazard by a constant factor $\exp(\boldsymbol{\beta}^\top\boldsymbol{Z})$ for all $t$ — hazard curves for different covariate values never cross.

Remarkably, $h_0(t)$ can be profiled out. At each distinct event time $t_j$, let $\mathcal{R}_j$ be the risk set, $d_j$ the number of events, and for the single-event case the contribution is $\exp(\boldsymbol{\beta}^\top\boldsymbol{Z}_j) / \sum_{k \in \mathcal{R}_j} \exp(\boldsymbol{\beta}^\top\boldsymbol{Z}_k)$. The **partial likelihood** is

$$L_{\text{part}}(\boldsymbol{\beta}) = \prod_{j} \frac{\exp(\boldsymbol{\beta}^\top \boldsymbol{Z}_j)}{\sum_{k \in \mathcal{R}_j} \exp(\boldsymbol{\beta}^\top \boldsymbol{Z}_k)},$$

and the full likelihood is $L = L_{\text{part}} \times L_{\text{base}}$ where $L_{\text{base}}$ involves only $h_0$ at event times (a product of terms $h_0(t_j)^{d_j}\exp(-h_0(t_j)\sum_k Y_k(t_j))$, maximized separately by Breslow's estimator $\hat h_0(t_j) = d_j / \sum_{k\in\mathcal{R}_j} e^{\hat{\boldsymbol{\beta}}^\top\boldsymbol{Z}_k}$). Because the partial likelihood discards information about $h_0$'s shape, Cox is **semiparametric**: $\boldsymbol{\beta}$ is estimated at the parametric rate $\sqrt{n}$ without specifying $h_0$.

### 2.2 Tied event times

With discrete measurement times, ties occur. The **Breslow approximation** treats tied events as sequential risk-set reductions; the **Efron approximation** is more accurate and standard in most software, effectively weighting the risk-set denominator for tied events. For heavy ties (interval-scale times), the **exact partial likelihood** (discrete-time / conditional logistic formulation) is preferred; discreteness also motivates complementary log-log links in grouped-time models.

### 2.3 Inference

The score function $U(\boldsymbol{\beta}) = \partial \log L_{\text{part}}/\partial\boldsymbol{\beta} = \sum_j \left[\boldsymbol{Z}_j - \bar{\boldsymbol{Z}}(\boldsymbol{\beta}, t_j)\right]$ (where $\bar{\boldsymbol{Z}}$ is the risk-set weighted mean covariate) is a martingale, and the observed information $\mathcal{I} = -\partial^2\log L_{\text{part}}/\partial\boldsymbol{\beta}\partial\boldsymbol{\beta}^\top = \sum_j \mathrm{Var}_{\boldsymbol{\beta}}(\boldsymbol{Z} \mid \mathcal{R}_j)$ is consistently estimated by its negative Hessian. Standard errors come from $\mathcal{I}^{-1}$; Wald, score, and likelihood-ratio tests apply. Under regularity, $\hat{\boldsymbol{\beta}}$ is consistent and asymptotically normal with sandwich-robust variants available for clustering and model misspecification.

### 2.4 Diagnostics: testing proportional hazards

The PH assumption is the model's Achilles heel. Diagnostics [ESTABLISHED]:

- **Schoenfeld residuals**: for each event time $t_j$, $r_j = \boldsymbol{Z}_j - \bar{\boldsymbol{Z}}(\hat{\boldsymbol{\beta}}, t_j)$; under PH, scaled Schoenfeld residuals $+\hat{\boldsymbol{\beta}}$ are constant in $t$. Plot against event time or test correlation (Grambsch–Therneau test).
- **Log–log survival plots**: $\log(-\log \hat S(t\mid\boldsymbol{Z}))$ vs. $\log t$ should be parallel across groups.
- **Time-dependent coefficients**: fit $\beta(t) = \beta + \gamma g(t)$ and test $\gamma=0$.

When PH fails, remedies include stratification (§3.4), time-dependent covariates, splitting follow-up, or switching to AFT/parametric models that allow non-PH hazard shapes.

### 2.5 Interpretation

$\exp(\hat\beta_k)$ is the hazard ratio for a one-unit increase in $Z_k$, holding others fixed—under PH, constant over time. This is a **relative-risk** estimand, not a causal effect unless exchangeability holds (see Part IX causal inference). Confounding adjustment via covariates is regression adjustment, valid under no unmeasured confounding given measured covariates; Cox models routinely support propensity-style adjustment but cannot rescue unmeasured confounding.

## 3. Parametric Survival Models

When the hazard shape matters or PH is implausible, parametric models specify $h(t;\boldsymbol{\theta})$ fully.

### 3.1 Weibull

$h(t) = (k/\lambda)(t/\lambda)^{k-1}$, $S(t) = \exp(-(t/\lambda)^k)$, with shape $k$ and scale $\lambda$. $k>1$ gives increasing hazard, $k<1$ decreasing (defective), $k=1$ exponential. The Weibull is both a PH model (log-hazard linear in $\log t$) and, via $\log T = \mu + \sigma W$ with $W$ extreme-value, an AFT model—a rare dual interpretation. The **Weibull PH regression** $h(t\mid\boldsymbol{Z}) = k\lambda^{-k} t^{k-1}\exp(\boldsymbol{\beta}^\top\boldsymbol{Z})$ is the workhorse of reliability; likelihood is standard right-censoring form $\prod_i h(t_i)^{\delta_i}S(t_i)$.

### 3.2 Log-normal and log-logistic

If $\log T \sim N(\mu,\sigma^2)$ (log-normal), the hazard rises then falls—classic for diseases with long latency. The **log-logistic** has closed-form $S(t) = 1/(1+(t/\lambda)^k)$ and is an AFT model but not PH. Both are AFT models: $\log T = \boldsymbol{\beta}^\top\boldsymbol{Z} + \sigma\epsilon$, where the coefficient sign on $\beta$ is *positive* for longer survival (opposite convention to Cox hazard ratios).

### 3.3 Gompertz

$h(t) = a\,e^{bt}$, exponential hazard growth—dominant in adult human mortality and actuarial science. Gompertz with covariates ($a_i = \exp(\boldsymbol{\beta}^\top\boldsymbol{Z})$ on the level) is PH; as an AFT it produces ever-increasing hazards unsuitable for most engineering failures but excellent for senescent mortality.

### 3.4 Stratified Cox

$h(t\mid\boldsymbol{Z},s) = h_{0s}(t)e^{\boldsymbol{\beta}^\top\boldsymbol{Z}}$ with stratum $s$: separate baseline hazards per stratum (sex, site, era) sharing common $\boldsymbol{\beta}$. Handles non-PH that operates through the baseline (e.g., different baseline hazard shapes across groups) without multiplying parameters. Stratification on a covariate precludes estimating its effect.

## 4. Accelerated Failure Time Models

The AFT model writes

$$\log T = \boldsymbol{\beta}^\top \boldsymbol{Z} + \sigma\,\epsilon,$$

with $\epsilon$ from a specified distribution (extreme-value → Weibull; logistic → log-logistic; normal → log-normal). Interpretation: covariates **accelerate or decelerate** the clock—$\exp(\boldsymbol{\beta}^\top\boldsymbol{Z})$ is a time ratio: a unit increase multiplies the survival time by $e^{\beta_k}$, equivalently $S(t\mid\boldsymbol{Z}) = S_0(t\,e^{-\boldsymbol{\beta}^\top\boldsymbol{Z}})$. AFT models naturally produce non-PH hazards (except Weibull, which is both). Diagnostics differ: residuals $\hat\epsilon_i = (\log t_i - \hat{\boldsymbol{\beta}}^\top\boldsymbol{Z}_i)/\hat\sigma$ should follow the assumed distribution; censored observations contribute via the survival function in the likelihood. AFT is often more interpretable for engineers ("stress accelerates life by factor X") and is the natural bridge to accelerated life testing in reliability (Chapter 047).

## 5. Competing Risks

### 5.1 Setup and the fundamental problem

In many studies the event of interest competes with other events that preclude it: death from cancer vs. death from other causes; job exit vs. death; machine failure by mode A vs. mode B. For subject $i$, let $T_i$ be the time to the *first* event and $\epsilon_i \in \{1,\dots,K\}$ its cause. The **cause-specific hazard** for cause $k$ is

$$h_k(t) = \lim_{\Delta\to0} P(t \le T < t+\Delta,\ \epsilon = k \mid T \ge t)/\Delta,$$

and the **overall hazard** is $h(t) = \sum_k h_k(t)$. The cause-specific cumulative hazard $H_k(t) = \int_0^t h_k(s)ds$ relates to cause-specific survival via $S(t) = \exp(-\sum_k H_k(t))$.

### 5.2 The cumulative incidence function

The probability of failing from cause $k$ by time $t$, *in the presence of competing risks*, is the **cumulative incidence function** (CIF):

$$F_k(t) = P(T \le t,\ \epsilon = k) = \int_0^t S(u^-)\,h_k(u)\,du,$$

where $S(u^-)$ is the overall survival just before $u$ — i.e., the CIF weights the cause-specific hazard by the probability of surviving *all* causes to $u$. This is the key formula: $1 - F_k$ is not $\exp(-H_k)$; that expression would only hold in a hypothetical world where other causes are eliminated. **Estimating $1-\exp(-H_k)$ and calling it the marginal failure probability is a classic error**—it answers a different (hypothetical/eliminable-cause) question.

Nonparametric estimation: Aalen–Johansen estimator generalizes Kaplan–Meier to CIFs, using cause-specific Nelson–Aalen hazards and the overall KM-type product for $S$. Cause-specific Cox models estimate $h_k(t\mid\boldsymbol{Z}) = h_{0k}(t)e^{\boldsymbol{\beta}_k^\top\boldsymbol{Z}}$ — one Cox model per cause, treating other-cause events as censoring. This estimates **cause-specific hazard ratios**: the effect on the hazard of cause $k$ among those still event-free. Note a hazard ratio can be >1 while the CIF ratio is <1 (the cause-specific hazard increases but overall survival drops faster) — cause-specific and subdistribution effects can diverge.

### 5.3 Fine–Gray subdistribution model

The **Fine–Gray model** [ESTABLISHED] (Fine & Gray, 1999) models the **subdistribution hazard**

$$\tilde h_k(t) = \lim_{\Delta\to0} P(t\le T < t+\Delta,\ \epsilon = k \mid T \ge t \text{ or } (T < t, \epsilon \neq k))/\Delta,$$

whose risk set keeps subjects who already failed from *other* causes in the denominator (they remain "at risk" for the subdistribution of cause $k$). The model $\tilde h_k(t\mid\boldsymbol{Z}) = \tilde h_{0k}(t)e^{\boldsymbol{\gamma}^\top\boldsymbol{Z}}$ targets the **subdistribution hazard ratio**, which maps directly to CIF contrasts: a covariate increasing $\tilde h_k$ increases $F_k(t)$. Fine–Gray is the standard when the estimand is the cumulative incidence itself (e.g., "does treatment reduce 5-year cancer death incidence?"), but it is not a hazard in the usual sense and has attracted methodological debate about its causal interpretation [CONTESTED] — it describes association with the CIF, and its coefficients should not be read as effects on the underlying failure mechanism.

### 5.4 Choosing between them

- Etiologic question ("effect on cause-$k$ biology?") → cause-specific hazard / Cox per cause.
- Prognostic/prediction question ("effect on observed incidence?") → Fine–Gray or direct CIF modeling.
- Report both when they disagree; they answer different questions.

## 6. Multi-State and Recurrent Event Models

### 6.1 Multi-state models

When subjects move through states (healthy → ill → dead; cancer remission → relapse → death), the **multi-state model** [ESTABLISHED] represents the process as a continuous-time Markov (or semi-Markov) chain with transition-specific hazards $\alpha_{gh}(t)$ from state $g$ to $h$. The likelihood is a product over observed transitions of hazard contributions and survival contributions (Andersen–Keiding 2002). Occupation probabilities $P_{gh}(s,t)$ solve the Kolmogorov forward equations $\partial \mathbf{P}/\partial t = \mathbf{P}\mathbf{A}(t)$ where $\mathbf{A}$ is the intensity matrix. Cox-type regression can be fitted per transition (the "Cox multi-state model"). This framework unifies competing risks (states = causes, absorbing) with illness–death models and is the standard for disease-progression studies.

### 6.2 Recurrent events

For repeated events (hospitalizations, infections, machine repairs), the counting process $N_i(t)$ has multiple jumps per subject. Models include Andersen–Gill (Cox-type intensity model $\lambda_i(t) = Y_i(t)\lambda_0(t)e^{\boldsymbol{\beta}^\top\boldsymbol{Z}_i}$, robust SEs for within-subject correlation), Prentice–Williams–Peterson (stratified by event number), and Lin–Wei–Yang semiparametric models with dependence on the gap time or cumulative count. Choice affects interpretation: Andersen–Gill treats the process as conditionally independent given covariates; gap-time models allow the history of prior events to change the hazard. Marginal mean/rate models via GEE-style estimating equations are an alternative.

## 7. Frailty and Cure Models

### 7.1 Frailty

Unobserved heterogeneity that makes some subjects intrinsically frailer is modeled by a **frailty** random effect $U_i > 0$: $h_i(t\mid\boldsymbol{Z}_i, U_i) = U_i h_0(t)e^{\boldsymbol{\beta}^\top\boldsymbol{Z}_i}$, with $E[U]=1$ (gamma, log-normal, or positive stable frailty are standard). Marginally, heterogeneity produces non-PH hazards even if conditional hazards are PH — the population hazard declines relative to individual hazards (a key insight: **frailty models rationalize decreasing population hazards**). Frailty also induces within-cluster dependence (shared frailty for families, clinics, machines). The marginal likelihood integrates out $U$; gamma frailty gives closed-form marginal likelihood for some models (Hougaard 1995).

### 7.2 Cure models

When a fraction of subjects is **insusceptible** (cured) and will never experience the event—common in cancer (long-term survivors) and some reliability contexts (infant mortality) — **cure models** [ESTABLISHED] write $S(t) = \pi + (1-\pi)S_u(t\mid\text{uncured})$, where $\pi$ is the cure probability (possibly covariate-dependent via logistic model) and $S_u$ is a proper survival distribution. Mixture (cure) models and **promotion-time (bounded cumulative hazard)** models (Yakovlev) are the two main families. Identifiability is delicate: cure fraction and tail behavior trade off; heavy censoring makes $\pi$ hard to estimate. The KM curve leveling off at a positive value is suggestive but not proof.

## 8. Interval-Censored and Other Censoring Schemes

### 8.1 Interval censoring

Events known only to occur in $(L_i, R_i]$ arise from periodic inspection or current-status data. The likelihood contribution is $S(L_i) - S(R_i)$ (for an event known in the interval) or $S(L_i)$ (right-censored at $L_i$) or $1 - S(R_i)$ (left-censored). The **Turnbull estimator** (nonparametric MLE for interval-censored data) maximizes the likelihood over a discrete support set; the EM algorithm (self-consistency) is standard. Parametric models fit by direct likelihood maximization. Interval censoring loses information relative to exact times and can substantially widen intervals for small samples.

### 8.2 Left truncation and left censoring

Delayed entry (Chapter 045) requires the risk-set adjustment in all likelihoods above: contributions are conditioned on $T > L_i$. **Left censoring** (event occurred before observation start but exact time unknown) uses $F(R_i)$-type contributions. Both arise in HIV cohorts (infection before study entry), warranty data, and prevalent-cohort studies.

### 8.3 Informative censoring

When $C$ depends on $T$ or unmeasured frailty, independent-censoring likelihoods are biased. Sensitivity analyses (e.g., copula models linking $T$ and $C$, pattern-mixture models, inverse-probability-of-censoring weights) are essential; see Part XIX missing-data methods for the parallel framework.

## 9. Bayesian Survival Analysis

Bayesian survival analysis [ESTABLISHED] specifies priors on $(h_0,\boldsymbol{\beta})$ and computes the posterior via MCMC. Advantages: natural uncertainty quantification for $S(t)$ and derived quantities (median survival, restricted mean), coherent handling of small samples and complex models (cure, frailty, multi-state), and easy incorporation of prior information (historical controls, expert elicitation). Standard noninformative choices: independent gamma process or piecewise-constant baseline hazard with gamma priors (conjugate-ish), or spline-based baseline hazards with penalized priors. Diagnostics: posterior predictive checks on observed vs. simulated KM curves; prior sensitivity analysis is mandatory for cure fractions and tail parameters where likelihood is weak. Software: Stan, BUGS/JAGS, NIMBLE, and the `spBayesSurv`/`survHE` ecosystems.

## 10. Dynamic Prediction and Landmarking

### 10.1 Landmarking

For prediction at a landmark time $s$ using covariate history up to $s$ ("given the patient survived to 6 months and has marker value $Z(s)$, what is 2-year survival?"), **landmarking** [ESTABLISHED] (van Houwelingen) restricts analysis to subjects at risk at $s$ and fits a Cox model for $T - s$ among them, using covariates updated to $s$. Simple, robust, avoids modeling the full longitudinal process; repeated landmarks give dynamic predictions over time.

### 10.2 Joint modeling

Alternatively, **joint models** [ESTABLISHED/EMERGING] couple a longitudinal model for the marker trajectory (e.g., LME: $Y_i(t) = \boldsymbol{X}_i(t)\boldsymbol{\alpha} + b_i(t) + \epsilon_i$) with a survival model whose hazard depends on the marker's current value or latent trajectory: $h_i(t) = h_0(t)\exp(\boldsymbol{\beta}^\top\boldsymbol{Z}_i + \gamma m_i(t))$. The shared random effects induce dependence; the survival likelihood requires integrating the marker over its conditional distribution given history. Joint models are the state of the art for biomarker-driven prediction but are computationally demanding and sensitive to longitudinal model specification.

### 10.3 Time-dependent covariates

The counting-process Cox model with time-varying covariates $\boldsymbol{Z}_i(t)$ handles covariates measured repeatedly: the risk-set mean $\bar{\boldsymbol{Z}}(t)$ uses $\boldsymbol{Z}_k(t)$ at each event time. Must respect temporal ordering (only use information available at $t$) and beware immortal-time bias—defining exposure groups by future events.

## 11. Model Validation

### 11.1 Discrimination: the C-index

Harrell's **concordance index** [ESTABLISHED] extends AUC to censored data: $C = P(\hat T_i > \hat T_j \mid T_i < T_j,\ \text{comparable})$, where a pair is usable if the shorter time is an observed event. $C = 0.5$ is chance; clinical models typically achieve 0.65–0.80. The **time-dependent AUC** and cumulative/dynamic AUC generalize to a specific horizon $t$: $\mathrm{AUC}(t)$ evaluates discrimination for the binary outcome $T > t$ among those at risk. Cross-validation is essential—apparent $C$ overstates performance with many predictors.

### 11.2 Calibration

A model is calibrated if predicted survival probabilities match observed frequencies. Assess via **calibration plots** (predicted $\hat S(t)$ deciles vs. Kaplan–Meier-observed survival within each), the **calibration slope/intercept** (logistic recalibration of $-\log(-\log \hat S)$ or linear predictor), and the **Brier score** at horizon $t$: $\mathrm{BS}(t) = n(t)^{-1}\sum_i \{ \hat S_i(t) - \mathbf{1}(T_i > t)\}^2$ with IPCW weights for censoring. Well-calibrated probabilities matter more than discrimination for individual risk communication and decision-making.

### 11.3 Internal and external validation

Internal validation uses bootstrap or cross-validation to estimate optimism-corrected $C$ and calibration. External validation on independent cohorts—different centers, eras, populations—is the real test; transportability failures are common and should be reported, not assumed away. Reporting guidelines (TRIPOD, see Part XVIII biostatistics) require discrimination, calibration, and a clear statement of the intended use.

## 12. Software and Practical Notes

- **R**: `survival` (Cox, parametric, `survfit`, Schoenfeld tests), `cmprsk`/`riskRegression` (Fine–Gray, CIFs), `mstate`/`etm` (multi-state), `frailtyEM`, `flexsurv` (parametric/AFT), `joineRML`/`JMbayes` (joint models), `landmark`/`dynpred`.
- **Python**: `lifelines` (KM, Cox, Weibull, AFT), `scikit-survival` (Cox PH, RSF, gradient boosting), `PyMC`/`Stan` (Bayesian).
- **SAS/Stata**: `PHREG`, `NLMIXED` (frailty/cure), `STRCS` (multi-state), `MI` (interval censoring).

Practical cautions: verify risk-set definitions; check ties; use Efron for ties; test PH; report median *and* RMST when censoring is heavy; never interpret Fine–Gray coefficients as causal; distinguish hazard ratios (relative, conditional on survival) from absolute risk differences.

## 13. Conclusion / Synthesis

Survival regression transforms Chapter 045's nonparametric toolkit into covariate-adjusted inference. The Cox partial likelihood estimates hazard ratios semiparametrically; parametric (Weibull, log-normal, Gompertz) and AFT models trade flexibility for efficiency and extrapolation; competing risks require the CIF and the cause-specific vs. subdistribution distinction; multi-state and recurrent-event models handle richer event structures; frailty and cure models encode unobserved heterogeneity and immunity; interval censoring and informative censoring require specialized likelihoods; Bayesian methods provide coherent uncertainty; landmarking and joint models enable dynamic prediction. Validation via C-index and calibration, with external checking, separates prognostic models from validated clinical tools. Chapter 047 applies these failure-time ideas to engineered systems; Chapter 048 treats the tail behavior that all these models assume away when extrapolating to rare events.

## Cross-References

- Chapter 045 (Survival Foundations: Censoring, Hazard, KM/Nelson–Aalen; STAT-12-045)
- Chapter 043 (Semiparametric Models; STAT-11-043) — partial likelihood and profile likelihood theory
- Chapter 047 (Reliability and Lifetime Statistics; STAT-12-047) — Weibull/AFT as failure-time models for systems
- Part VI Statistical Inference: MLE, partial likelihood, model comparison
- Part IX Causal Inference: covariate adjustment, confounding, transportability
- Part XIX Missing Data: informative censoring parallels
- Part XVIII Biostatistics: clinical prediction model reporting (TRIPOD)

## References / Further Reading

- Cox, D. R. (1972). Regression models and life-tables. *Journal of the Royal Statistical Society, Series B*, 34(2), 187–220.
- Kalbfleisch, J. D., & Prentice, R. L. (2002). *The Statistical Analysis of Failure Time Data* (2nd ed.). Wiley.
- Therneau, T. M., & Grambsch, P. M. (2000). *Modeling Survival Data: Extending the Cox Model*. Springer.
- Klein, J. P., & Moeschberger, M. L. (2003). *Survival Analysis: Techniques for Censored and Truncated Data* (2nd ed.). Springer.
- Fine, J. P., & Gray, R. J. (1999). A proportional hazards model for the subdistribution of a competing risk. *Journal of the American Statistical Association*, 94(446), 496–509.
- Andersen, P. K., & Keiding, N. (2002). Multi-state models. In *Statistical Methods for Reliability Data* (pp. 91–119). Wiley.
- Hougaard, P. (1995). *Frailty Models for Survival Data*. Springer.
- Maller, R. A., & Zhou, X. (1996). *Survival Analysis with Long-Term Survivors*. Wiley.
- Turnbull, B. W. (1976). The empirical distribution function with arbitrarily grouped, censored and truncated data. *Journal of the Royal Statistical Society, Series B*, 38(3), 290–295.
- Ibrahim, J. G., Chen, M.-H., & Sinha, D. (2001). *Bayesian Survival Analysis*. Springer.
- van Houwelingen, H. C. (2007). Dynamic prediction by landmarking in event history analysis. *Scandinavian Journal of Statistics*, 34(1), 70–85.
- Rizopoulos, D. (2012). *Joint Models for Longitudinal and Time-to-Event Data*. CRC Press.
- Harrell, F. E., et al. (1996). Multivariable prognostic models. *Statistics in Medicine*, 15(4), 361–387.
- Ishwaran, H., & Blackstone, E. H. (2014). Dynamic risk prediction using landmarking. In *Dynamic Prediction in Clinical Survival Analysis* (pp. 63–88). Springer.
