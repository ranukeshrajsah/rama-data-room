---
title: Identification Strategies in Economics
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/38_INTERDISCIPLINARY_STUDIES/methodology/identification_strategies.md
document_type: document
last_reviewed: 2026-11-30
---
# Identification Strategies in Economics

*Methodology note — Economics Master Corpus, section 38_INTERDISCIPLINARY_STUDIES/methodology*

## 1. The identification problem

Economics observes equilibrium outcomes, not causal responses. For any treatment $D$ (policy, program, price, shock) and outcome $Y$, the naive association $E[Y|D=1]-E[Y|D=0]$ equals the average treatment effect (ATE) plus the "selection bias" term $E[Y(0)|D=1]-E[Y(0)|D=0]$, where $Y(d)$ denotes the potential outcome under treatment state $d$ (the Neyman–Rubin potential-outcomes framework; Rubin 1974; Imbens & Rubin 2015). All identification strategies are, at bottom, restrictions on the data-generating process that allow that bias term to be removed, bounded, or sign-determined.

The potential-outcomes notation clarifies what each method assumes. Let $D_i \in \{0,1\}$ and $Y_i(d)$ be the outcome individual $i$ would exhibit under $d$. The unit-level effect is $\tau_i = Y_i(1)-Y_i(0)$; the ATE is $E[\tau_i]$. Because we never observe both potential outcomes for the same unit, identification requires either (a) unconfoundedness/selection-on-observables, (b) an instrument that shifts $D$ without shifting $Y$ except through $D$, (c) a discontinuity or boundary in assignment, or (d) a correctly specified structural model that pins down counterfactuals.



## 2. DAGs and the backdoor criterion

Directed acyclic graphs (DAGs), formalized by Pearl (2000) and popularized in economics through Angrist, Imbens & Rubin (1996) and Hernán & Robins' causal-inference literature, provide a graphical language for confounding. A confounder is a common cause of $D$ and $Y$; it opens a "backdoor path" from $D$ to $Y$ that produces spurious association.

The **backdoor criterion** (Pearl 1995): a set of variables $Z$ satisfies the criterion relative to $(D,Y)$ if no node in $Z$ is a descendant of $D$, and $Z$ blocks every path between $D$ and $Y$ that has an arrow into $D$. When such a set exists and is measured, conditioning on $Z$ identifies the causal effect:

$$E[Y(d)] = \sum_z E[Y|D=d, Z=z]\,P(Z=z).$$

DAGs also discipline over-control: adjusting for a collider (a common effect of $D$ and $Y$) or a mediator opens paths that create bias where none existed. The classic "bad controls" problem in applied work is a failure to respect this. Practical guidance: draw the DAG before choosing covariates, and treat robustness to plausible alternative DAGs as part of the identification argument.

## 3. Selection on observables

Selection on observables (or "conditional independence assumption," CIA) assumes $\{Y(0),Y(1)\} \perp D \mid X$. Identification then proceeds by matching, inverse-probability weighting (Horvitz–Thompson style weights $w_i = D_i/e(X_i) - (1-D_i)/(1-e(X_i))$), or regression on flexible $X$. Key references: Rosenbaum & Rubin (1983) on propensity scores; Imbens & Wooldridge (2009) survey.

Failure modes:
- **Unmeasured confounding**: the CIA is untestable by construction. Sensitivity analyses (Rosenbaum bounds; Cinelli & Hazlett 2020) quantify how strong an unobserved confounder would need to be to overturn results.
- **Limited overlap/common support**: when $e(X) \approx 0$ or $1$, some treated units have no comparable controls. Trimming changes the estimand from ATE to ATT on the overlapping region.
- **High-dimensional covariates**: with many $X$, propensity models overfit; regularization (LASSO, BART) or double-robust estimators help (Section 4).

## 4. Instrumental variables

An instrument $Z$ satisfies relevance ($Cov(Z,D)\neq0$) and exclusion ($Z$ affects $Y$ only through $D$). The Wald estimand $\beta_{IV} = Cov(Z,Y)/Cov(Z,D)$ identifies the LATE — the effect for compliers, units whose treatment status is shifted by $Z$ (Angrist, Imbens & Rubin 1996; Imbens & Angrist 1994).

Designs: random assignment as its own instrument, policy discontinuities, supply shifters (weather, distances, historical accidents — Card 1993 on the Mariel boatlift; Angrist & Krueger 1991 on quarter-of-birth). With multiple instruments, overidentification tests (Sargan–Hansen $J$) provide a check of exclusion jointly, though they cannot validate each instrument.

Failure modes:
- **Weak instruments**: when $Z$ barely predicts $D$, IV estimates are biased toward OLS and confidence intervals undercover. First-stage $F<10$ is the classic warning (Stock & Yogo 2005); modern practice uses Anderson–Rubin confidence sets that remain valid under weak identification.
- **Violation of exclusion**: direct effects of $Z$ on $Y$ (e.g., quarter-of-birth affecting education *and* earnings directly) bias the LATE.
- **Heterogeneous effects**: IV identifies a weighted average of LATEs across compliers, not the ATE; with heterogeneous effects different instruments can yield different answers — this is a feature (revealing effect heterogeneity) but complicates interpretation.

## 5. Regression discontinuity

RD exploits deterministic assignment rules: units just above a cutoff receive treatment, just below do not. Under continuity of potential outcomes at the cutoff, the discontinuity in $E[Y|X]$ at $c$ identifies the local average treatment effect at the cutoff (Lee & Lemieux 2010 survey; Imbens & Lemieux 2008). Sharp RD has perfect compliance; fuzzy RD combines RD with IV logic (units near the cutoff are "as good as randomly assigned" to treatment propensity).

Variants: multi-cutoff designs, geographic RD, and RD with manipulation checks (McCrary density test). Failure modes: sorting/manipulation around the cutoff (units gaming the threshold), differential trends confounded with the cutoff, and limited external validity — RD estimates apply only to units near the threshold ("local" in both senses).

## 6. Difference-in-differences

DiD compares outcome changes for treated vs. control groups before and after treatment: $\hat\tau = (\bar Y_{T,post}-\bar Y_{T,pre}) - (\bar Y_{C,post}-\bar Y_{C,pre})$. Identification requires **parallel trends** — absent treatment, treated and control groups would have evolved identically (Ashenfelter & Card 1985; Bertrand, Duflo & Mullainathan 2004).

Modern extensions:
- **Event-study specification**: leads and lags of treatment reveal pre-trends and dynamic effects; pre-trend coefficients should be zero.
- **Staggered adoption**: with treatment timing varying across units, the two-way fixed-effects estimator is contaminated by already-treated units serving as controls (Goodman-Bacon 2021 decomposition). Solutions: Callaway & Sant'Anna (2021) group-time ATTs; Sun & Abraham (2021) interaction-weighted estimators; Wooldridge's imputation estimator.
- **Doubly robust / synthetic DiD**: Arkhangelsky, Athey, Hirshberg, Imbens & Wager (2021) combine DiD with weights that balance covariates.

Failure modes: anticipation effects, Ashenfelter's dip (selection on transitory shocks), and violations of parallel trends when groups differ in levels or composition (the "Ashenfelter dip" problem; Heckman, Ichimura & Todd 1997).

## 7. Synthetic control

Synthetic control (Abadie, Diamond & Hainmueller 2010) constructs a weighted average of donor units that best reproduces the treated unit's pre-treatment outcome trajectory. The gap post-treatment estimates the effect. Strengths: transparent, data-driven counterfactual, no functional-form assumption on the outcome model; inference via placebo permutations across donors. Limitations: requires a long pre-treatment period and a donor pool unaffected by the treatment's spillovers; a single treated unit limits power (hence inference is permutation-based). Extensions include **synthetic DiD** (Arkhangelsky et al. 2021) and **generalized synthetic control** (Xu 2017), which imputes untreated outcomes via interactive fixed effects rather than convex weights.

## 8. Structural estimation

Structural estimation posits a fully specified economic model — household optimization, firm production, auction rules, dynamic discrete choice — and estimates deep parameters by matching model-implied moments to data. Canonical references: Rust (1987) on dynamic discrete choice (bus engine replacement); Berry, Levinsohn & Pakes (1995) on demand estimation (BLP); Aguirregabiria & Mira (2007) on dynamic programming estimators; Arcidiacono & Miller (2011) handbook chapter.

Advantages: counterfactuals outside the observed support (policy simulation, welfare analysis), interpretable parameters, and coherent aggregation of micro behavior into macro outcomes. Costs: functional-form dependence, computational burden, and the "Lucas critique" in reverse — the model must be taken seriously enough that its counterfactuals are credible, yet flexible enough not to be rejected by overidentification tests. The literature debates whether structural or reduced-form methods answer policy questions better; the honest answer is that they answer different questions (Wolpin 2013 survey).

## 9. Bayesian methods

Bayesian identification places priors over parameters and updates with likelihood. Advantages for causal work: natural handling of partial identification (posterior over identified sets rather than point estimates), hierarchical pooling across units (partial pooling in synthetic-control-style or panel models), and formal propagation of model uncertainty into counterfactual predictions. Examples: Bayesian structural time series (Brodersen et al. 2015) for causal impact estimation; Bayesian nonparametric approaches to heterogeneous effects; and the potential-outcomes Bayesian literature (Imbens & Rubin 1995 on Bayesian inference for causal effects). Failure modes: prior sensitivity in weakly identified models, and the temptation to let priors do identification work that the data cannot support — a Bayesian estimate is only as credible as its prior's justification.

## 10. Summary: when does each identify?

| Strategy | Key assumption | Estimand | Typical failure |
|---|---|---|---|
| OLS/selection on $X$ | CIA given $X$ | ATE/ATT | Unobserved confounders; bad controls |
| IV | Exclusion + relevance | LATE (compliers) | Weak instruments; exclusion violations |
| RD | Continuity at cutoff | LATE at cutoff | Manipulation; limited external validity |
| DiD | Parallel trends | ATT under staggered timing | Pre-trend violations; TWFE bias |
| Synthetic control | Donor pool unaffected; pre-fit | Unit-level effect | Spillovers; few donors |
| Structural | Correct model specification | Model-consistent counterfactual | Misspecification; computational cost |
| Bayesian | Prior + likelihood | Posterior over effects | Prior sensitivity; weak identification |

The unifying lesson from Imbens & Rubin (2015) and Angrist & Pischke (2009, *Mostly Harmless Econometrics*): identification is a property of the research design, not the estimator. No estimator repairs a design that lacks exogenous variation; conversely, a credible design makes even simple estimators unbiased for a well-defined causal estimand.
