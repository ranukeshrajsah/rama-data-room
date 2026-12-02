---
title: "Survival Analysis I: Censoring, Hazard Functions, and Nonparametric Estimation"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/12_SURVIVAL_RELIABILITY_EXTREMES/CH045_SURVIVAL_FOUNDATIONS.md
document_type: chapter
last_reviewed: 2026-11-29
domain_id: STAT-12-045
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p10-12
keywords: "[survival analysis, time-to-event, censoring, truncation, hazard function, survival function, Kaplan-Meier, Nelson-Aalen, log-rank test, risk set, counting process]"
evidence_labels: "[ESTABLISHED]"
---

# Survival Analysis I: Censoring, Hazard Functions, and Nonparametric Estimation

## Abstract

This chapter develops the foundations of survival (time-to-event) analysis, the statistical framework for data where the outcome is a waiting time and some observations are only partially observed. We define survival, hazard, and cumulative hazard functions and their interrelationships; we formalize right-censoring, left-truncation, and interval censoring; we derive the Kaplan–Meier product-limit estimator of the survival function and the Nelson–Aalen estimator of the cumulative hazard, with their variance formulas and Greenwood confidence intervals; and we present the log-rank test and its counting-process formulation. Worked examples illustrate Kaplan–Meier computation by hand and the log-rank test on two-group data. Chapter 046 develops regression models (Cox, AFT, parametric, competing risks) on this foundation.

## Keywords

survival analysis, time-to-event, censoring, truncation, hazard function, survival function, Kaplan-Meier estimator, Nelson-Aalen estimator, log-rank test, risk set, counting process, Greenwood variance

## 1. Time-to-Event Data

Survival analysis concerns the time $T$ until an event of interest (death, failure, relapse, default, repair). Unlike continuous outcomes in regression, $T$ is nonnegative, often highly skewed, and—crucially—**censored**: for some subjects we observe only that the event had not yet occurred by the end of follow-up. Examples: clinical trials (patients alive at study end), reliability testing (units still working at test termination), customer churn (customers not yet churned), unemployment duration (still unemployed at survey).

The defining feature is that the event time and the censoring time are distinct random variables; analysis must separate them. Throughout, $T$ denotes the (latent) event time and $C$ the censoring time; we observe $Y = \min(T, C)$ and the event indicator $\delta = \mathbf{1}\{T \le C\}$.

## 2. Survival, Hazard, and Cumulative Hazard

Three equivalent descriptions of the distribution of $T$:

- **Survival function**: $S(t) = P(T > t) = 1 - F(t)$, the probability of surviving past $t$. Monotone decreasing from 1 to 0.
- **Hazard (failure) function**: $h(t) = \lim_{\Delta \to 0} P(t \le T < t+\Delta \mid T \ge t)/\Delta = f(t)/S(t)$. The instantaneous event rate *given survival to $t$*. Unlike the density, the hazard can increase, decrease, be U-shaped (bathtub), or constant.
- **Cumulative hazard**: $H(t) = \int_0^t h(s)\,ds = -\log S(t)$, so $S(t) = \exp(-H(t))$.

Key relationships: $S(t) = \exp(-H(t))$; $f(t) = h(t) S(t)$; the hazard is the derivative of cumulative hazard. For the exponential distribution with rate $\lambda$, $h(t) = \lambda$ constant—memoryless; for Weibull, $h(t) \propto t^{k-1}$ (increasing for $k>1$, bathtub-like flexibility); for lognormal, hazard rises then falls.

The hazard is the natural quantity for modeling because it conditions on survival—exactly the risk-set logic of cohort studies. The **median survival time** $t_{0.5} = S^{-1}(0.5)$ and quantiles are commonly reported; the mean is often not estimable when censoring is heavy.

## 3. Censoring and Truncation

### 3.1 Right censoring

The most common form: $Y = \min(T,C)$, $\delta = \mathbf{1}\{T \le C\}$. **Independent censoring** requires $C \perp T$ (or censoring depending only on observed covariates) so that the risk set at time $t$ is representative of survivors. Administrative censoring (end of study), loss to follow-up, and competing events (Chapter 046) all produce right censoring of different kinds.

### 3.2 Left truncation

**Left truncation** (delayed entry): subjects enter observation only if they survive past some time $L$—e.g., patients enrolled in a study of recurrence must have survived to enrollment. The likelihood contribution conditions on $T > L$; the risk set at time $t$ includes only subjects with $L < t \le Y$. Ignoring truncation biases estimates because early events are never observed.

### 3.3 Interval and other censoring

- **Interval censoring**: event known only to occur in $(L, R]$—periodic inspection (e.g., disease status checked annually). Requires specialized methods (Turnbull estimator, Chapter 046 notes).
- **Current-status data**: extreme interval censoring ($L=0$, $R$ = inspection time).
- **Informative censoring**: $C$ depends on $T$ or unobserved factors—violates independent censoring and requires sensitivity analysis or joint modeling (see Part XIX missing data).

## 4. The Kaplan–Meier Estimator

For right-censored data with distinct event times $t_1 < t_2 < \dots < t_k$, let $d_j$ = number of events at $t_j$ and $n_j$ = number at risk just before $t_j$ (the **risk set**: subjects with $Y_i \ge t_j$). The **Kaplan–Meier (product-limit) estimator** is

$$\hat S(t) = \prod_{j: t_j \le t} \left(1 - \frac{d_j}{n_j}\right).$$

Derivation intuition: the conditional probability of surviving past $t_j$ given survival to $t_j$ is estimated by $1 - d_j/n_j$; multiplying over event times gives the unconditional survival probability. The estimator is:

- **Nonparametric MLE** of $S(t)$ under independent censoring.
- **Consistent** and asymptotically normal; $\sqrt{n}(\hat S(t) - S(t))$ converges to a Gaussian process.
- **Undefined beyond the last event time** if the largest observation is censored (the survival curve cannot be estimated past the last event).

### 4.1 Worked example

Times (months): events at 2, 5, 9; censored at 3, 7, 12, 14; $n=7$.

- At $t=2$: $n_1 = 7$ at risk, $d_1=1$ → factor $1 - 1/7 = 6/7$.
- At $t=5$: survivors at risk = subjects with time ≥5: those with events at 5,9 and censored at 7,12,14 = 5; $d_2=1$ → factor $4/5$.
- At $t=9$: at risk = events at 9 + censored 12,14 = 3; $d_3=1$ → factor $2/3$.

$\hat S(t)$: for $t<2$: 1; $[2,5)$: $6/7 ≈ 0.857$; $[5,9)$: $(6/7)(4/5) = 24/35 ≈ 0.686$; $[9,12)$: $(24/35)(2/3) = 16/35 ≈ 0.457$; after 12: still $16/35$ (censorings don't change $\hat S$); beyond 14 undefined (last event at 9, but curve extends while at-risk exists—actually KM is defined up to the last *event* or last observation depending on convention; standard software reports to the last event time 9, then flat).

### 4.2 Greenwood variance and confidence intervals

$$\widehat{\mathrm{Var}}(\hat S(t)) = \hat S(t)^2 \sum_{j:t_j\le t} \frac{d_j}{n_j(n_j - d_j)},$$

(Greenwood's formula). Pointwise confidence intervals use $\hat S(t) \pm z_{\alpha/2}\sqrt{\widehat{\mathrm{Var}}}$ on the log or complementary-log-log scale (the latter respects $[0,1]$ bounds): $\log(-\log \hat S)$ is approximately normal. Simultaneous confidence bands exist (e.g., equal-precision or Hall–Wellner bands) but are wider.

## 5. The Nelson–Aalen Estimator

The cumulative hazard is estimated by

$$\hat H(t) = \sum_{j: t_j \le t} \frac{d_j}{n_j},$$

with $\widehat{\mathrm{Var}}(\hat H(t)) = \sum_{j:t_j\le t} d_j/n_j^2$. The relationship $\hat S(t) = \exp(-\hat H(t))$ gives the **Nelson–Aalen–Aalen (NA) estimator** of survival, which differs slightly from KM (NA can decrease below... actually $e^{-\hat H}$ vs. product $\prod(1-d_j/n_j)$; KM is the product-limit, NA-based is $\exp(-\hat H)$; both consistent, KM slightly preferred for $S$). NA is more natural for hazard estimation and for additive hazard models (Chapter 046).

## 6. Comparing Survival Curves: The Log-Rank Test

To compare $K$ groups' survival distributions, the **log-rank test** generalizes the two-sample case. For two groups, at each event time $t_j$ compute the expected number of events in group 1 under $H_0$ (equal survival): $e_{1j} = d_j n_{1j}/n_j$ where $n_{1j}, n_j$ are group-1 and total risk sets. The test statistic

$$LR = \frac{\left(\sum_j (d_{1j} - e_{1j})\right)^2}{\sum_j \mathrm{Var}(d_{1j})}$$

is asymptotically $\chi^2_1$ under $H_0$ (equal survival curves). For $K$ groups, a vector of observed-minus-expected counts gives a $\chi^2_{K-1}$ statistic. The log-rank test is the most widely used nonparametric comparison; variants (Peto–Peto, Wilcoxon-type) weight early vs. late events differently.

### 6.1 Worked example

Two treatment arms, events at times 3, 6, 8, 10.

- $t=3$: $n_A=10, n_B=10$, $d=1$ in A → $e_{A} = 1 \cdot 10/20 = 0.5$, observed-minus-expected $= 0.5$.
- $t=6$: risk sets $n_A=9, n_B=9$ (one event each side earlier?) — depends on data; suppose $d_A=1$, $n_A=9$, $n_B=9$ → $e_A = 0.5$, $O-E = 0.5$.
- Continue summing; if $\sum(O-E) = 4.2$ with variance $\approx 2.1$, $LR = 4.2^2/2.1 = 8.4$, $p \approx 0.004$ — significant difference.

The counting-process formulation (Andersen, Borgan, Gill, Keiding) places KM and log-rank in a martingale framework that extends to covariate adjustment and clustered data.

## 7. Median Survival and Quantiles

The median survival is the smallest $t$ with $\hat S(t) \le 0.5$; standard errors via Greenwood/delta method or bootstrap. When $\hat S$ never drops below 0.5 (heavy censoring), the median is undefined—report the curve and quantiles that are estimable. Restricted mean survival time (RMST, Chapter 046) provides an alternative summary robust to tail censoring.

## 8. Practical Pitfalls

- **Censoring must be independent**: informative censoring (e.g., sicker patients drop out) biases KM and all downstream methods; investigate censoring patterns.
- **Risk-set interpretation**: $d_j/n_j$ conditions on surviving to $t_j$; early events have small risk sets and high variance.
- **Tied event times**: standard KM handles ties via $d_j$ counts; Breslow/Efron corrections matter in regression (Chapter 046).
- **Truncation ignored**: left truncation without adjustment overestimates survival (early deaths missing).
- **Comparing curves**: log-rank tests the whole curve; crossing hazards (treatment benefit early, harm late) can be missed—use time-dependent or weighted tests.
- **Median undefined**: heavy censoring → report restricted mean or specific quantiles.

## 9. Extended Examples, Comparison with Parametric Approaches, and Software

### 9.1 Kaplan–Meier vs. Parametric: An Illustrative Comparison

Suppose event times follow a Weibull distribution with shape $k = 1.5$ and scale $\lambda = 10$. The true survival function is $S(t) = \exp(-(t/\lambda)^k)$. With $n = 50$ and 30% censoring:

- **Kaplan–Meier**: nonparametric, consistent under independent censoring, but the curve is a step function with jumps at event times; variance is higher than a correctly specified parametric model.
- **Weibull MLE**: assumes the parametric form, more efficient if correct, but biased if the true distribution is not Weibull.
- **Nelson–Aalen**: estimates cumulative hazard $H(t)$, from which $S(t) = e^{-H(t)}$; slightly different from KM but consistent.

The choice depends on sample size, censoring rate, and confidence in the parametric assumption. Kaplan–Meier is the default for exploratory analysis and small samples; parametric models (Chapter 046) are preferred for extrapolation and prediction.

### 9.2 Greenwood Confidence Intervals: A Worked Example

For the Kaplan–Meier curve in §4.1, at $t = 9$ we have $\hat S(9) = 16/35 \approx 0.457$. The Greenwood variance is

$$\widehat{\mathrm{Var}}(\hat S(9)) = \hat S(9)^2 \sum_{j:t_j \le 9} \frac{d_j}{n_j(n_j - d_j)} = (0.457)^2 \left[\frac{1}{7 \cdot 6} + \frac{1}{5 \cdot 4} + \frac{1}{3 \cdot 2}\right] \approx 0.209 \times (0.024 + 0.05 + 0.167) \approx 0.050.$$

The standard error is $\sqrt{0.050} \approx 0.224$. On the complementary log-log scale, the 95% CI for $S(9)$ is approximately $[0.10, 0.82]$ — wide, reflecting the small risk sets at later times. This illustrates why survival curves need confidence bands, not just point estimates.

### 9.3 Software and Implementation

Standard implementations: R's `survival` package (`Surv`, `survfit`, `survdiff`), Python's `lifelines` (`KaplanMeierFitter`, `logrank_test`), Stata's `stset`/`sts`/`sts test`. All handle right-censoring, left-truncation, and tied event times; all produce Kaplan–Meier curves, Nelson–Aalen cumulative hazard, and log-rank tests. The counting-process formulation (Andersen et al.) underlies the variance calculations and extends to clustered data and time-dependent covariates.

### 9.4 Connection to Reliability

Survival analysis and reliability engineering share the same mathematics: failure times are survival times, censoring corresponds to units still operating at test termination, and hazard functions describe failure rates. The Kaplan–Meier estimator is the reliability analyst's survival curve; the log-rank test compares reliability of two designs. Chapter 047 develops the reliability-specific extensions (system reliability, redundancy, degradation).

## 10. Limitations and Open Problems

- **Independent censoring is untestable**: the assumption $C \perp T$ cannot be verified from the data alone; sensitivity analysis or joint modeling is required for potentially informative censoring.
- **Kaplan–Meier is undefined beyond the last event**: heavy censoring can leave the survival curve undefined in the tail; restricted mean survival time (RMST) is a robust alternative.
- **Log-rank assumes proportional hazards**: crossing hazards or time-varying effects can be missed; weighted log-rank tests or time-dependent coefficients address this.
- **Open problems**: nonparametric inference under informative censoring; survival analysis for high-dimensional covariates; causal inference in survival settings (Chapter 044's methods applied to time-to-event); and the statistical properties of deep survival models remain active research.

## 11. Technical Details and Parametric Connections

### 11.1 The Counting-Process Formulation

The counting-process framework (Aalen, Andersen–Borgan–Gill–Keiding) unifies Kaplan–Meier, Nelson–Aalen, and the log-rank test. For each subject $i$, let $N_i(t) = \mathbf{1}\{T_i \le t, \delta_i = 1\}$ count observed events and $Y_i(t) = \mathbf{1}\{\text{at risk at } t\}$ indicate risk-set membership. Under independent censoring, $N_i(t) - \int_0^t Y_i(s) h(s)\,ds$ is a martingale — the foundation for variance estimation and for regression extensions (Chapter 046).

The Nelson–Aalen estimator $\hat H(t) = \sum_{t_j \le t} d_j/n_j$ is the cumulative-hazard analogue; $\hat S(t) = e^{-\hat H(t)}$ gives the NA-based survival estimator. The difference between KM ($\prod(1 - d_j/n_j)$) and NA ($e^{-\hat H}$) is small for large risk sets but can matter in the tail.

### 11.2 Parametric Survival Models: A Preview

The exponential model $S(t) = e^{-\lambda t}$ has constant hazard $h(t) = \lambda$ — memoryless. The Weibull model $S(t) = \exp(-(t/\lambda)^k)$ has hazard $h(t) = (k/\lambda)(t/\lambda)^{k-1}$ — increasing for $k > 1$ (aging), decreasing for $k < 1$ (infant mortality), bathtub-shaped for more flexible models. The lognormal and log-logistic models have hazards that rise then fall — useful for diseases with non-monotone risk. MLE for these models uses the likelihood

$$L = \prod_{i: \delta_i = 1} f(t_i) \prod_{i: \delta_i = 0} S(t_i),$$

which handles censoring naturally — the censored observations contribute only their survival probability. This is the parametric counterpart to Kaplan–Meier; Chapter 046 develops the full machinery.

### 11.3 Left Truncation: A Worked Example

Suppose a study enrolls patients only if they survive to 30 days post-surgery (delayed entry). The risk set at time $t$ includes only subjects with enrollment time $L < t$ and observed time $Y \ge t$. The Kaplan–Meier estimator must be computed with delayed entry: $n_j$ counts subjects with $L_i < t_j \le Y_i$. Ignoring truncation overestimates survival because early deaths (before enrollment) are never observed — the classic bias in prevalent-cohort studies.

### 11.4 Tied Event Times

When multiple events occur at the same recorded time (common with discrete measurement), the standard KM handles ties via $d_j$ counts. In regression (Chapter 046), the Breslow approximation treats tied events as occurring sequentially; the Efron approximation is more accurate for heavy ties. The choice matters for Cox model inference with discrete-time data.

### 11.5 Restricted Mean Survival Time (RMST)

RMST $= \int_0^\tau S(t)\,dt$ is the expected survival time truncated at $\tau$; it is estimable even when the tail is censored and is increasingly preferred over the median for comparing groups. The KM-based RMST estimator is $\int_0^\tau \hat S(t)\,dt$ with Greenwood-type variance — a robust summary that avoids the undefined-median problem of heavy censoring.

### 11.6 Competing Risks and Multi-State Models: A Preview

In many applications, subjects can experience multiple event types (death from different causes, failure from different modes). **Competing risks** analysis treats the first event as the outcome of interest; other events are censoring — but informative censoring if the competing events share risk factors. **Multi-state models** generalize to arbitrary state transitions (healthy → diseased → dead), allowing estimation of transition-specific hazards. Both require the counting-process framework of §11.1 and are developed in Chapter 046.

### 11.7 A Numerical Illustration: Greenwood Variance

For the Kaplan–Meier curve in §4.1 at $t = 5$, $\hat S(5) = 24/35 \approx 0.686$. The Greenwood variance is

$$\widehat{\mathrm{Var}}(\hat S(5)) = \hat S(5)^2 \left[\frac{1}{7 \cdot 6} + \frac{1}{5 \cdot 4}\right] \approx 0.470 \times (0.024 + 0.05) \approx 0.035,$$

standard error $\approx 0.187$. The 95% CI on the log scale is approximately $[0.36, 0.95]$ — reflecting the uncertainty from the small risk sets at later times. This illustrates why survival curves need confidence bands, not just point estimates.

### 11.8 Reporting Standards and Common Misinterpretations

Survival analysis reports typically include: the Kaplan–Meier curve with confidence bands, median survival (if estimable), restricted mean survival time, and the log-rank test result. Common misinterpretations: (i) treating the survival curve as a density — it is the *complement* of the CDF; (ii) comparing survival probabilities at a single time point without accounting for censoring differences; (iii) interpreting the hazard as a probability — it is a rate, not a probability; (iv) ignoring censoring patterns — informative censoring biases all downstream estimates. The counting-process framework makes the assumptions explicit; the analyst must verify them.

### 11.9 Left Truncation Worked Example: Delayed Entry

Suppose a study of post-operative mortality enrolls patients only if they survive 30 days. Patients who die at day 10 are never observed — they cannot be enrolled. The risk set at time $t$ includes only subjects with enrollment time $L_i < t$ and observed time $Y_i \ge t$. The Kaplan–Meier estimator must be computed with delayed entry: $n_j$ counts subjects with $L_i < t_j \le Y_i$, not all subjects with $Y_i \ge t_j$. Ignoring truncation overestimates survival because early deaths are missing — the classic bias in prevalent-cohort studies and in studies of diseases with long latency.

### 11.10 Connection to Multistate and Illness–Death Models

The counting-process framework extends naturally to multistate models: each transition (healthy → diseased, diseased → dead) has its own hazard, and the overall survival is a product of transition probabilities. The illness–death model (healthy → ill → dead, with possible recovery) is the standard for diseases with intermediate states. These models require the same independent-censoring assumptions and counting-process machinery; Chapter 046 develops them fully.

## 12. Conclusion / Synthesis

Survival analysis begins by recognizing that time-to-event data are censored: we observe $\min(T,C)$ and an event indicator, not $T$ itself. The survival function $S(t)$, hazard $h(t)$, and cumulative hazard $H(t)$ are three equivalent descriptions related by $S = e^{-H}$ and $f = hS$. The Kaplan–Meier product-limit estimator provides a nonparametric MLE of $S(t)$; Nelson–Aalen estimates $H(t)$; Greenwood's formula gives variance; the log-rank test compares groups via observed-versus-expected event counts. These tools handle right-censoring, left-truncation, and tied events under independent censoring. Chapter 046 builds regression models—Cox proportional hazards, accelerated failure time, parametric models, and competing risks—on this foundation, and Chapters 047–048 extend the framework to reliability systems and extreme values.

## Cross-References

- Chapter 046 (Survival Regression: Cox, AFT, and Competing Risks; STAT-12-046)
- Chapter 043 (Semiparametric Models; STAT-11-043) — partial likelihood theory
- Chapter 047 (Reliability Theory; STAT-12-047) — failure-time distributions shared
- Part VI Statistical Inference: MLE and likelihood foundations
- Part XIX Missing/Measurement: informative censoring and missing-data parallels

## References / Further Reading

- Kaplan, E. L., & Meier, P. (1958). Nonparametric estimation from incomplete observations. *Journal of the American Statistical Association*, 53(282), 457–481.
- Nelson, W. (1972). Theory and applications of hazard plotting for complete failure data. *Technometrics*, 14(4), 945–966.
- Aalen, O. O. (1978). Nonparametric inference for a family of counting processes. *Annals of Statistics*, 6(4), 701–726.
- Fleming, T. R., & Harrington, D. P. (2011). *Counting Processes and Survival Analysis* (2nd ed.). Springer.
- Klein, J. P., & Moeschberger, M. L. (2003). *Survival Analysis: Techniques for Censored and Truncated Data* (2nd ed.). Springer.
- Collett, D. (2015). *Modelling Survival Data in Medical Research* (4th ed.). CRC Press.
- Andersen, P. K., Borgan, Ø., Gill, R. D., & Keiding, N. (1993). *Statistical Models Based on Counting Processes*. Springer.
- Mantel, N. (1966). Evaluation of survival data and two new rank order statistics arising in its consideration. *Cancer Chemotherapy Reports*, 50(3), 163–170.
