---
title: "Economics × Statistics — Method Transfer Notes"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/38_INTERDISCIPLINARY_STUDIES/econ_and_statistics.md
document_type: document
last_reviewed: 2026-11-30
scope: "Statistical inference as the empirical backbone of economics; where statistical methods transfer cleanly and where economic data violate their assumptions."
---
# Economics × Statistics — Method Transfer Notes

**Scope:** Statistical inference as the empirical backbone of economics; where statistical methods transfer cleanly and where economic data violate their assumptions.

## Productive Connections

**Econometrics as a statistical field.** Modern econometrics *is* statistics applied to economic data: time-series analysis (ARIMA, state-space, cointegration), panel methods (fixed/random effects), and causal inference. Haavelmo's *Probability Approach in Econometrics* (1944) explicitly framed econometrics as statistical inference.

**Causal inference frameworks.** Rubin's potential-outcomes model and Pearl's do-calculus give economics its identification toolkit: difference-in-differences, regression discontinuity, instrumental variables, synthetic control. These moved econometrics from "model the data" to "identify the causal effect" — arguably the field's biggest methodological advance since 1990.

**Bayesian methods.** Bayesian updating formalizes how agents revise beliefs (Bayesian learning in macro and finance). Smets-Wouters and other DSGE estimation exercises are Bayesian. Bayesian nonparametrics handle high-dimensional heterogeneity.

**Machine learning for prediction and heterogeneity.** LASSO, random forests, and causal forests estimate heterogeneous treatment effects and high-dimensional predictors — increasingly standard in applied micro and program evaluation.

**Sampling and survey methodology.** Labor force surveys, consumer expenditure surveys, and household panels are statistical infrastructure; measurement error models correct for them.

**Extreme value theory.** Tail-risk modeling in finance and catastrophe modeling in insurance/actuarial work.

## Limits of Method Transfer

**The Lucas critique cuts both ways.** Statistical relationships estimated under one policy regime break when policy changes — because agents' behavior, not just parameters, responds. A purely statistical model without a behavioral model is vulnerable to regime shifts in a way physical-system statistics is not.

**Spurious regression and nonstationarity.** Economic time series are often nonstationary, trend-stationary, or subject to structural breaks. Granger-Newbold spurious regression results show high R² can arise from unrelated trending series. Unit-root and cointegration tests are necessary precisely because naive OLS fails.

**Endogeneity is endemic.** Unlike many scientific fields, nearly every economic variable is simultaneously determined (price and quantity, income and consumption). Omitted-variable bias is the norm, not the exception — the "error term" almost always correlates with regressors.

**Measurement error is systematic, not random.** GDP revisions, survey nonresponse, informal-economy omission, and index-number problems mean economic "data" are constructed artifacts. Statistical precision cannot fix conceptual mismeasurement.

**Stable DGP assumption is weak.** Statistics assumes a data-generating process that can be learned. Economies innovate, learn, and respond strategically — the DGP itself shifts with policy and technology (Goodhart's law: any stable statistical relationship becomes unstable once targeted for control).

## Guidance for Interdisciplinary Work

- Pair every statistical model with an explicit behavioral/institutional model of why the relationship exists — otherwise it is a correlation machine, not a causal tool.
- Report robustness to functional form, sample period, and instrument choice; single-specification results in economics are rarely credible.
- Treat measurement as a first-class problem, not preprocessing — index numbers, revisions, and coverage errors shape conclusions as much as estimator choice.
- Prefer design-based identification (randomized or quasi-experimental variation) over model-based extrapolation wherever feasible.

## Deeper Examples & Case Studies

**The credibility revolution (Angrist-Imbens).** The shift from "model the data" to "identify the causal effect" was driven by quasi-experimental designs: Angrist and Krueger's returns-to-education IV (quarter of birth), Card's geographic instruments, and the difference-in-differences workhorse. These transferred Rubin's potential-outcomes framework into practice — arguably statistics' largest contribution to economics.

**The Lucas critique in econometrics.** Lucas (1976) argued that reduced-form regressions break down under policy change because agents' expectations respond. This means the statistical relationship itself is policy-dependent — a problem with no pure statistical fix; you need a structural model of behavior. This is why macroeconometrics remains distinct from applied microeconometrics.

**Spurious regression and unit roots.** Nelson-Plosser (1982) argued macro series are difference-stationary, undermining classical inference; Granger-Newbold showed unrelated trending series produce high R². Engle-Granger cointegration and Johansen's framework became essential tools. These results matter because they show when high correlation is meaningless.

**Machine learning's limits in causal inference.** Chernozhukov's double machine learning uses ML for nuisance estimation but requires the researcher to specify the causal structure — ML can't discover it. Similarly, LASSO variable selection is not a causal discovery method; it selects predictors, not causes.

**Nowcasting and nowcasting models.** Mixed-frequency data (GDP quarterly, indicators monthly/daily) require state-space methods; the New York Fed's nowcasting model is a pure statistical inference exercise — and its failure during COVID showed the limits of stable-DGP assumptions.

## Methodological Checklist

- State the identifying assumption (unconfoundedness, exclusion, monotonicity) explicitly — statistics alone cannot validate it.
- Check for nonstationarity, structural breaks, and regime dependence before trusting estimates.
- Distinguish prediction targets from causal parameters — different estimators, different validation.
- Report sensitivity to specification; a single coefficient in economics is rarely credible.
- Treat official statistics (GDP, CPI) as constructed measures with revisions — measurement is part of the inference problem.

![Inflation (CPI index) & interest-rate cycle](assets/inflation.png) <!-- asset:economics_master_corpus-inflation.png -->

## Cross-References

See `econ_and_mathematics.md` (inference as math), `econ_and_econometrics` topics under 07_ECONOMETRICS, `econ_and_machine_learning` under `econ_and_artificial_intelligence.md`, `econ_and_operations_research.md` (stochastic optimization). Survey coverage: `interdisciplinary_integration.md` §2.
