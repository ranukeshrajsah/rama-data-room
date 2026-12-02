---
domain_id: STAT-09-035
title: Potential Outcomes and Causal Identification
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p7-9
keywords: [potential outcomes, Rubin causal model, counterfactual, ATE, CATE, confounding, DAG, backdoor criterion, instrumental variable, regression discontinuity]
evidence_labels: [ESTABLISHED, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/09_EXPERIMENTAL_DESIGN_CAUSAL/CH035_POTENTIAL_OUTCOMES_IDENTIFICATION.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Potential Outcomes and Causal Identification

## Abstract

Causal inference asks what would happen if we intervened — not what is associated. This chapter develops the potential outcomes framework (Rubin causal model) that formalizes causal effects, explains why association does not imply causation, and establishes the identification conditions under which causal effects can be estimated from observational data. We develop potential outcomes, the stable unit treatment value assumption (SUTVA), average and conditional treatment effects, the three sources of bias in observational studies (confounding, selection, measurement), directed acyclic graphs (DAGs) and the backdoor criterion for confounding control, and the major identification strategies: regression adjustment, propensity score methods, instrumental variables, regression discontinuity, and difference-in-differences. The chapter establishes the formal framework that makes causal inference rigorous — and reveals precisely when causal claims are justified.

## Keywords

potential outcomes; Rubin causal model; counterfactual; ATE; CATE; confounding; DAG; backdoor criterion; instrumental variable; regression discontinuity; difference-in-differences

## 1. The Potential Outcomes Framework

### 1.1 Potential outcomes and causal effects [ESTABLISHED]

The Rubin causal model (Rubin 1974) defines causal effects through potential outcomes: for each unit $i$ and treatment level $t$, $Y_i(t)$ is the outcome that would be observed if unit $i$ received treatment $t$. The individual treatment effect is $\tau_i = Y_i(1) - Y_i(0)$ — the difference between what would happen under treatment and under control.

The fundamental problem of causal inference: we can never observe both $Y_i(1)$ and $Y_i(0)$ for the same unit — we observe only the factual outcome $Y_i = Y_i(T_i)$ where $T_i$ is the actual treatment received. The counterfactual $Y_i(1 - T_i)$ is unobservable. Causal inference is therefore always about *comparisons across units or across time*, never about individual-level effects for observed units.

### 1.2 Average treatment effects [ESTABLISHED]

Because individual effects are unobservable, we estimate population-level effects:

- **Average treatment effect (ATE)**: $\tau = E[Y(1) - Y(0)] = E[Y(1)] - E[Y(0)]$ — the effect if the entire population were treated versus untreated.
- **Average treatment effect on the treated (ATT)**: $\tau_{ATT} = E[Y(1) - Y(0) \mid T = 1]$ — the effect for those who actually received treatment.
- **Conditional average treatment effect (CATE)**: $\tau(x) = E[Y(1) - Y(0) \mid X = x]$ — the effect for units with covariates $x$; heterogeneity in treatment effects.

The ATE is the most common target; the CATE is increasingly important for personalized medicine and targeted interventions.

### 1.3 SUTVA [ESTABLISHED]

The stable unit treatment value assumption has two parts: (i) **no interference** — one unit's treatment does not affect another's outcome; (ii) **no hidden versions of treatment** — the treatment is well-defined and consistently applied. SUTVA violations (spillovers, network effects, treatment heterogeneity) complicate causal inference and are the subject of frontier research.

## 2. Why Association Is Not Causation

### 2.1 The three sources of bias [ESTABLISHED]

Observational studies suffer from three distinct biases:

1. **Confounding**: a variable $C$ affects both treatment $T$ and outcome $Y$, creating a spurious association. Example: ice cream sales and drowning are both caused by temperature — the association is confounded.
2. **Selection bias**: the sample is not representative of the population of interest. Example: studying only hospital patients misses those who never seek care.
3. **Measurement error**: imperfect measurement of treatment, outcome, or confounders distorts the estimated association.

Confounding is the central problem: it is the only bias that can create a *causal-looking* association from nothing. Selection and measurement bias can also distort causal estimates but through different mechanisms.

### 2.2 Confounding formally [ESTABLISHED]

Confounding exists when $T$ and $Y$ share a common cause. In potential outcomes notation, confounding means $Y(t)$ is not independent of $T$ — the potential outcomes differ between treated and untreated groups for reasons other than treatment. The **ignorability assumption** (also called unconfoundedness or selection on observables) states that conditional on observed covariates $X$, treatment is independent of potential outcomes:

$$Y(t) \perp T \mid X, \quad t = 0, 1.$$

Under ignorability, the ATE is identified by adjusting for $X$: $\tau = E_X[E[Y \mid T=1, X] - E[Y \mid T=0, X]]$. The challenge is that ignorability requires *all* confounders to be measured — an untestable assumption.

## 3. Directed Acyclic Graphs and Identification

### 3.1 DAGs as causal models [ESTABLISHED]

Directed acyclic graphs (DAGs) represent causal assumptions: nodes are variables, directed edges are causal relationships, and the absence of an edge means no direct causal effect. DAGs encode the causal structure that determines which associations are causal and which are spurious.

Key structures: **confounders** (common causes, e.g., $C \to T$, $C \to Y$) must be adjusted for; **colliders** ($T \to C \leftarrow Y$) must *not* be conditioned on — conditioning on a collider opens a spurious path; **mediators** ($T \to M \to Y$) transmit the effect — adjusting for them blocks part of the effect; **instrumental variables** ($Z \to T$, $Z \to Y$ only through $T$) enable identification without ignorability.

### 3.2 The backdoor criterion [ESTABLISHED]

The **backdoor criterion** (Pearl 1995) provides a graphical test for whether a set of covariates $Z$ is sufficient for causal identification: $Z$ satisfies the backdoor criterion if it blocks all backdoor paths from $T$ to $Y$ (paths with arrows into $T$) and contains no descendants of $T$. If such a $Z$ exists, the causal effect is identified by adjusting for $Z$ — regression, stratification, or propensity score methods.

The backdoor criterion makes confounding control systematic: instead of guessing which covariates to adjust for, the DAG tells you exactly which to include and which to exclude. This is a major advance over the "adjust for everything" approach, which can introduce bias by conditioning on colliders or mediators.

### 3.3 Frontdoor criterion and other identification [ESTABLISHED]

When the backdoor criterion fails (unmeasured confounding), other strategies may work: the **frontdoor criterion** uses a mediator to identify effects through indirect paths; instrumental variables use exogenous variation; regression discontinuity uses threshold-based assignment. These are covered in the next chapter.

## 4. Identification Strategies

### 4.1 Randomized experiments [ESTABLISHED]

Randomization satisfies ignorability by design: treatment assignment is independent of potential outcomes. The ATE is simply the difference in mean outcomes between treated and control groups. This is the gold standard — no assumptions needed beyond SUTVA and randomization.

### 4.2 Regression adjustment [ESTABLISHED]

Under ignorability given $X$, regress $Y$ on $T$ and $X$: $Y = \alpha + \tau T + \mathbf{x}'\boldsymbol\beta + \varepsilon$. The coefficient $\tau$ estimates the ATE if the model is correctly specified. The challenge: the model must include all confounders and the functional form must be correct — misspecification biases the estimate. Doubly robust methods (next chapter) combine regression with propensity scores to protect against misspecification.

### 4.3 Propensity score methods [ESTABLISHED]

The propensity score $e(X) = P(T=1 \mid X)$ is the probability of treatment given covariates. Under ignorability, adjusting for the propensity score is sufficient — it balances all observed covariates. Methods: stratification on propensity score, inverse probability weighting, matching. Propensity scores reduce the dimensionality problem (many covariates → one score) but rely on the same ignorability assumption.

### 4.4 Instrumental variables [ESTABLISHED]

When ignorability fails due to unmeasured confounding, an **instrumental variable** $Z$ can identify the effect if: (i) $Z$ affects $T$ (relevance); (ii) $Z$ affects $Y$ only through $T$ (exclusion restriction); (iii) $Z$ is independent of unmeasured confounders (independence). The IV estimand is the **local average treatment effect (LATE)** — the effect for compliers, not the ATE. IV is powerful but requires finding a valid instrument — often the hardest part.

### 4.5 Regression discontinuity [ESTABLISHED]

When treatment is assigned based on a threshold (e.g., scholarship if test score > cutoff), regression discontinuity (RDD) compares units just above and just below the threshold. The assumption: units near the threshold are essentially identical except for treatment — a local randomization. RDD identifies the **local average treatment effect at the cutoff** — highly credible but limited to the threshold population.

### 4.6 Difference-in-differences [ESTABLISHED]

For panel data with treatment and control groups observed before and after treatment, difference-in-differences (DiD) estimates the effect as

$$\tau_{DiD} = (\bar Y_{T,post} - \bar Y_{T,pre}) - (\bar Y_{C,post} - \bar Y_{C,pre}),$$

the difference in changes between treated and control groups. The key assumption: **parallel trends** — in the absence of treatment, the treated and control groups would have followed parallel trajectories. DiD is widely used in economics and policy evaluation but is sensitive to violations of parallel trends.

## 5. Sensitivity Analysis and Bounds

### 5.1 Sensitivity to unmeasured confounding [ESTABLISHED]

Since ignorability is untestable, sensitivity analysis quantifies how strong unmeasured confounding would need to be to change the conclusion. Methods: Rosenbaum bounds (for matched pairs), E-value (for hazard ratios), marginal sensitivity models. The goal: report not just the point estimate but the robustness of the conclusion to plausible confounding.

### 5.2 Partial identification [ESTABLISHED]

When point identification fails, partial identification provides bounds on the causal effect. Manski's bounds use only the observed data to bound the ATE without any confounding assumptions — often wide but assumption-free. These bounds are honest about what the data can and cannot tell us.

## 6. Worked Examples and Common Pitfalls

### 6.1 Confounding in action: the smoking-lung cancer debate [HISTORICAL]

The classic example of confounding: early observational studies found smokers had higher lung cancer rates, but skeptics argued for confounding (perhaps smokers differed in other ways). The potential outcomes framework clarifies: the association is causal only if $Y(t) \perp T \mid X$ — i.e., no unmeasured confounders. Randomized trials are impossible (cannot randomize smoking); the causal claim rests on the plausibility of ignorability given measured covariates. The eventual consensus — that smoking causes lung cancer — rests on converging evidence from multiple designs, not a single definitive study. This illustrates that causal inference is often about weighing evidence across studies, not finding one perfect proof.

### 6.2 Collider bias: the obesity paradox [ESTABLISHED]

The "obesity paradox" — that overweight patients sometimes have better outcomes than normal-weight patients in certain diseases — illustrates collider bias. If the study population is conditioned on a collider (e.g., hospitalized patients, where both obesity and illness affect hospitalization), the association between obesity and mortality can be distorted. In the DAG: $\text{Obesity} \to \text{Hospitalization} \leftarrow \text{Illness}$ — conditioning on hospitalization (a collider) opens a spurious path between obesity and illness. The paradox is largely an artifact of selection on a collider; adjusting for it requires careful causal reasoning about the study population.

### 6.3 Mediator adjustment: the direct effect trap [ESTABLISHED]

Suppose we study the effect of education on income, with occupation as a mediator: $\text{Education} \to \text{Occupation} \to \text{Income}$. The total effect includes the indirect path through occupation. If we adjust for occupation (a mediator), we block part of the effect and estimate only the direct effect — a different estimand. The DAG reveals this: conditioning on a mediator on the causal path blocks the indirect effect. The lesson: adjust for confounders, not mediators; the choice depends on whether you want the total effect or the direct effect.

### 6.4 Common pitfalls [ESTABLISHED]

- **Adjusting for everything**: including colliders and mediators biases estimates; use DAGs to identify the right adjustment set.
- **Ignoring unmeasured confounding**: no amount of covariate adjustment fixes unmeasured confounders; sensitivity analysis is essential.
- **Assuming linearity**: regression adjustment assumes the outcome model is correctly specified; use flexible methods or doubly robust estimators.
- **Confusing ATT and ATE**: the effect on the treated differs from the population effect when treatment effects are heterogeneous; specify which you want.
- **Ignoring interference**: if one unit's treatment affects others (vaccines, pollution policies), SUTVA fails and standard methods are biased.

### 6.5 The role of theory [CONTESTED]

Causal inference requires subject-matter theory to specify the DAG and choose the identification strategy. Purely data-driven approaches (e.g., adjusting for all covariates) can fail when theory is absent. The DAG is not testable from data — it encodes assumptions about the world. This makes causal inference fundamentally different from prediction: prediction can be validated out-of-sample, but causal claims require untestable assumptions about the data-generating process.

## 7. Formal Results: Identification Theorems

### 7.1 The identification formula [ESTABLISHED]

Under ignorability ($Y(t) \perp T \mid X$) and positivity ($0 < P(T=t \mid X) < 1$ for all $t, x$), the ATE is identified by the **g-formula** (Robins 1986):

$$\tau = E_X\left[E[Y \mid T=1, X] - E[Y \mid T=0, X]\right] = \int \left(\mu_1(x) - \mu_0(x)\right) dF_X(x),$$

where $\mu_t(x) = E[Y \mid T=t, X=x]$. This is the formal basis for regression adjustment, propensity score methods, and all standard estimators. The positivity condition ensures every unit has a nonzero chance of receiving each treatment — violations (structural zeros) make effects unidentified for some subgroups.

### 7.2 The role of positivity [ESTABLISHED]

Positivity (also called overlap or common support) requires that for every covariate value $x$, both treatments have nonzero probability. Violations occur when certain subgroups always or never receive treatment (e.g., no control patients with severe disease). In such regions, the treatment effect is unidentified — extrapolation is required, which relies on model assumptions. Diagnostics: propensity score distributions should overlap; lack of overlap indicates positivity violations.

### 7.3 Consistency and the composition assumption [ESTABLISHED]

**Consistency** requires that the observed outcome equals the potential outcome under the actual treatment: $Y = Y(T)$. Violations occur when treatment versions differ (different doses, different implementations) — the "treatment" is not well-defined. This is related to SUTVA but distinct: SUTVA is about interference and versions; consistency is about the observed outcome matching the potential outcome. Both are necessary for identification.

### 7.4 Identification versus estimation [ESTABLISHED]

Identification is a property of the estimand and the assumptions — it says whether the causal effect is a function of the observed data distribution. Estimation is a property of the estimator — it says how to compute it from finite data. A causal effect can be identified but hard to estimate (high variance, complex nuisance functions); or estimable but not identified (no amount of data helps). The distinction is crucial: no estimator can overcome failed identification.

## 8. Software, Implementation, and Common Pitfalls

### 8.1 Software [ESTABLISHED]

- **Propensity scores**: R `MatchIt`, `WeightIt`, `twang`; Python `causalml`, `dowhy`, `econml`; Stata `teffects`, `psmatch2`.
- **Doubly robust**: R `AIPW`, `tmle`; Python `econml.dml`, `causalml`; targeted learning packages.
- **DAGs**: `dagitty` (R/Python), `ggdag` for visualization; `DoWhy` for end-to-end causal analysis.
- **DiD/event study**: R `fixest`, `did`; Python `linearmodels`, `pyfixest`.
- **IV/RDD**: R `ivreg`, `rdrobust`; Stata `ivregress`, `rdrobust`.

### 8.2 Common pitfalls [ESTABLISHED]

- **Using `statsmodels` OLS for causal claims**: regression coefficients are associations unless identification is established.
- **Ignoring positivity**: propensity scores near 0 or 1 indicate lack of overlap; trim or use overlap weights.
- **Over-adjustment**: including colliders or mediators biases estimates; use DAGs.
- **Confusing estimands**: ATE vs ATT vs LATE give different answers; specify which you want.
- **No sensitivity analysis**: unmeasured confounding is always possible; report robustness.

### 8.3 Reporting [ESTABLISHED]

Report: the estimand; the identification strategy and assumptions; the estimation method; diagnostics (balance, overlap, model fit); sensitivity analysis; and limitations. Causal claims require explicit justification of assumptions — they are not established by statistical significance alone.

### 8.4 Choosing among identification strategies [ESTABLISHED]

The choice depends on the data and assumptions: (i) randomized experiment — gold standard, no assumptions needed; (ii) rich covariates, plausible ignorability — regression/propensity scores; (iii) threshold assignment — RDD; (iv) panel data with parallel trends — DiD; (v) exogenous instrument — IV; (vi) single treated unit — synthetic control; (vii) unmeasured confounding with mediator — frontdoor; (viii) none of the above — partial identification bounds. The skilled analyst chooses the strongest feasible strategy and is transparent about its limitations.

## 9. Historical Development

### 9.1 The potential outcomes lineage [HISTORICAL]

The potential outcomes framework descends from Neyman's 1923 work on randomized experiments (in Russian, translated 1990) and was formalized by Rubin (1974, 1978) for observational studies. The Rubin causal model unified experimental and observational inference under one framework. Pearl's DAG approach (1988–2009) provided graphical tools for causal identification; Imbens & Rubin (2015) synthesized the statistical and econometric perspectives. The modern era includes double/debiased ML (Chernozhukov et al. 2018), causal forests (Wager & Athey 2018), and targeted learning (van der Laan & Rose 2011).

### 9.2 The identification revolution [HISTORICAL]

The 1990s–2000s saw a shift from "adjust for covariates" to formal identification: the backdoor criterion (Pearl 1995), propensity score methods (Rosenbaum & Rubin 1983), instrumental variables (Angrist & Imbens 1994), regression discontinuity (Thistlethwaite & Campbell 1960; Hahn, Todd & van der Klaauw 2001), and difference-in-differences (Card & Krueger 1994). Each method provides identification under specific assumptions; the modern analyst chooses among them based on the data structure.

## Conclusion / Synthesis

The potential outcomes framework provides the rigorous foundation for causal inference: causal effects are defined through counterfactuals, estimated through comparisons across units, and identified only under specific assumptions. The three sources of bias — confounding, selection, measurement — explain why association does not imply causation. DAGs and the backdoor criterion make confounding control systematic; instrumental variables, regression discontinuity, and difference-in-differences provide identification strategies when ignorability fails. The central lesson: causal claims require explicit assumptions, and the strength of the claim depends on the plausibility of those assumptions. The next chapter develops the estimation methods that implement these identification strategies.

## Cross-References

- Chapter 33 (Experimental Design Principles; STAT-09-033)
- Chapter 34 (Factorial, RSM, and Adaptive Designs; STAT-09-034)
- Chapter 36 (Causal Estimation Methods; STAT-09-036)
- Chapter 29 (Linear Regression Theory; STAT-08-029)
- Chapters on causal machine learning, transportability, and modern causal inference (Parts XVIII and XX — domain sciences and modern topics)

## References / Further Reading

- Rubin, D. B. (1974). Estimating causal effects of treatments in randomized and nonrandomized studies. *Journal of Educational Psychology*, 66, 688–701.
- Imbens, G. W., & Rubin, D. B. (2015). *Causal Inference for Statistics, Social, and Biomedical Sciences*. Cambridge University Press.
- Hernán, M. A., & Robins, J. M. (2020). *Causal Inference: What If*. Chapman & Hall/CRC.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.
- Angrist, J. D., & Pischke, J.-S. (2009). *Mostly Harmless Econometrics*. Princeton University Press.
- Rosenbaum, P. R. (2002). *Observational Studies* (2nd ed.). Springer.
- Morgan, S. L., & Winship, C. (2015). *Counterfactuals and Causal Inference* (2nd ed.). Cambridge University Press.
- Huntington-Klein, N. (2021). *The Effect: An Introduction to Research Design and Causality*. Chapman & Hall/CRC.
