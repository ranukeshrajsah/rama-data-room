---
domain_id: 63
title: Instrumental Variables and Natural Experiments
department: Econometrics
status: DRAFT COMPLETE
agent: econometrics-research-agent
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/07_ECONOMETRICS/63_instrumental-variables-natural-experiments.md
document_type: document
last_reviewed: 2026-11-24
---

# Instrumental Variables and Natural Experiments

## 1. Definition, Scope, and Boundaries

Instrumental variables (IV) estimation addresses endogeneity — when regressors are correlated with the error term — by using exogenous variation that affects the endogenous variable but not the outcome directly. This treatise covers the IV framework, its assumptions (relevance, exclusion, independence, monotonicity), estimators (2SLS, LIML, GMM), weak instruments, and the natural experiments that provide valid instruments. It does not cover other causal inference methods (files 62, 64–65) though IV is one of them. The central problem is finding instruments that satisfy the exclusion restriction — a challenge that has generated both methodological innovation and critique.

## 2. Historical Origins

IV methods originated in the simultaneous equations literature of the 1940s–50s (Haavelmo, Koopmans, Tinbergen — Nobel Prize 1969). The formal framework was developed by Theil (1953), Basmann (1957), and Sargan (1958). The credibility revolution (2010s) reframed IV around natural experiments — finding exogenous variation in the real world rather than relying on structural restrictions. Card (1995), Angrist–Krueger (1991), and Angrist–Imbens–Rubin (1996) provided canonical applications. The weak instruments literature (Stock–Yogo, 2005) and the LATE framework (Imbens–Angrist, 1994) transformed practice.

## 3. Core Concepts and Terminology

Endogenous regressor; instrument; relevance (first stage); exclusion restriction (exogeneity); independence; monotonicity; compliers; defiers; LATE; 2SLS (two-stage least squares); LIML (limited information maximum likelihood); GMM; weak instruments; overidentification; Sargan/Hansen J-test; Anderson–Rubin test; natural experiments; regression discontinuity as IV; difference-in-differences as IV; fuzzy RD.

## 4. Philosophical and Methodological Foundations

IV rests on the **exclusion restriction**: the instrument affects the outcome only through the endogenous variable. This is an assumption that cannot be tested from the data — it requires institutional knowledge and economic theory. The **relevance assumption** (instrument affects the endogenous variable) is testable via the first-stage F-statistic.

The **LATE framework** (Imbens–Angrist) interprets IV estimates as local average treatment effects — the effect for compliers, not the population ATE. This is a fundamental reinterpretation: IV does not estimate the average effect but the effect for a specific subpopulation.

The **credibility revolution** emphasized finding natural experiments — lottery-like variation, policy thresholds, weather shocks — that provide plausibly exogenous instruments.

## 5. Mathematical and Statistical Foundations

**Structural model:** y_i = x_i'β + ε_i, where x_i includes endogenous variables correlated with ε_i.

**IV estimand (just-identified):** β_IV = Cov(z,y)/Cov(z,x) — the ratio of reduced-form to first-stage coefficients.

**Two-stage least squares (2SLS):**
1. First stage: x_i = z_i'π + v_i → x̂_i = z_i'π̂
2. Second stage: y_i = x̂_i'β + u_i → β̂_2SLS = (X̂'X̂)⁻¹X̂'y

**Limited information maximum likelihood (LIML):** minimizes the ratio of residual variances — more robust to weak instruments than 2SLS.

**GMM:** generalizes IV to nonlinear models and multiple instruments — β̂_GMM minimizes the quadratic form of moment conditions.

**Weak instruments:** when the first-stage F-statistic is small (<10 rule of thumb; Stock–Yogo critical values), IV estimates are biased toward OLS and have nonstandard distributions. Solutions: LIML, Fuller estimator, Anderson–Rubin tests, conditional likelihood ratio tests.

**Overidentification:** with more instruments than endogenous variables, the Sargan test (2SLS) or Hansen J-test (GMM) tests whether instruments are valid — rejects if instruments affect outcome through channels other than the endogenous variable.

## 6. Core Principles

1. **Exclusion is untestable:** the instrument must affect the outcome only through the endogenous variable — this requires economic theory and institutional knowledge.
2. **Relevance is testable:** the first-stage F-statistic measures instrument strength; weak instruments bias estimates toward OLS.
3. **LATE ≠ ATE:** IV estimates the effect for compliers, not the population — interpretation matters.
4. **More instruments ≠ better:** many weak instruments can be worse than few strong ones; instrument proliferation bias.
5. **Natural experiments are the gold standard:** lottery-like variation, policy thresholds, and weather shocks provide the most credible instruments.

## 7. Foundational Theories

- **Exclusion restriction:** z affects y only through x — the fundamental assumption.
- **Relevance:** Cov(z,x) ≠ 0 — the instrument must predict the endogenous variable.
- **Independence:** z uncorrelated with the error term — the instrument is as good as random.
- **Monotonicity:** the instrument shifts all units in the same direction — no defiers.
- **LATE theorem (Imbens–Angrist):** under the above assumptions, IV identifies the LATE for compliers.
- **Weak instruments asymptotics (Stock–Yogo):** IV estimators have nonstandard distributions when instruments are weak — t-tests are invalid.

## 8. Advanced and Contemporary Developments

- **Many weak instruments:** methods for settings with many instruments (Bun–Kelejian, Chao–Swanson).
- **JIVE (jackknife IV):** reduces bias from many instruments.
- **LIML and Fuller estimators:** more robust to weak instruments than 2SLS.
- **Anderson–Rubin tests:** valid inference under weak instruments.
- **Conditional likelihood ratio tests:** more powerful tests for weak instruments.
- **IV with ML:** combining IV with machine learning for high-dimensional controls (DML-IV).
- **Natural experiments catalog:** lotteries, policy thresholds, weather shocks, institutional quirks — the credibility revolution's toolkit.

## 9. Models, Assumptions, and Frameworks

The **just-identified IV model** (one instrument, one endogenous variable) assumes: relevance; exclusion; independence; monotonicity (for LATE). The **over-identified model** (more instruments than endogenous variables) adds the testable implication that instruments affect outcome only through the endogenous variable.

The **weak instruments framework** relaxes the strong instrument assumption — instruments can be weak, requiring modified inference (LIML, Fuller, Anderson–Rubin).

The **LATE framework** interprets IV estimates as local average treatment effects — the effect for compliers, not the population ATE.

The **natural experiments framework** seeks exogenous variation in the real world — lottery-like assignment, policy thresholds, weather shocks — that provides plausibly valid instruments.

## 10. Formal Derivations

**IV estimand:** β_IV = Cov(z,y)/Cov(z,x) = [Cov(z,x)β + Cov(z,ε)]/Cov(z,x) = β + Cov(z,ε)/Cov(z,x). Under exclusion (Cov(z,ε)=0), β_IV = β.

**2SLS variance:** Var(β̂_2SLS) = σ²_ε (X̂'X̂)⁻¹ — uses predicted values, not actual values. Heteroskedasticity-robust and clustered SEs are standard.

**First-stage F-statistic:** F = (SSR_restricted − SSR_unrestricted)/q / (SSR_unrestricted/(n−k)) — tests whether instruments predict the endogenous variable. Stock–Yogo critical values provide thresholds for weak instruments.

**LATE formula:** LATE = E[Y(1)−Y(0) | compliers] = Cov(Y,Z)/Cov(T,Z), where compliers are units whose treatment status is shifted by the instrument.

**Sargan test:** J = n·R² from regressing 2SLS residuals on instruments ~ χ²_{q} under H₀: instruments are valid. Hansen J-test generalizes to GMM.

**Anderson–Rubin test:** tests H₀: β = β₀ by regressing y − xβ₀ on instruments — valid under weak instruments. The AR test inverts to a confidence set that can be unbounded when instruments are very weak — an honest reflection of identification failure.

**LIML:** minimizes the ratio of residual variances — more robust to weak instruments than 2SLS because it does not rely on the first stage being strong. Fuller (1977) modified LIML to reduce its median bias.

**GMM with many instruments:** when the number of instruments grows, 2SLS/GMM become biased toward OLS (the "many instruments" problem); JIVE (jackknife IV) and regularized GMM mitigate this.

**Weak-instrument robust inference:** Anderson–Rubin confidence sets, conditional likelihood ratio (CLR) tests (Moreira), and tF adjustment procedures provide valid inference when first-stage F is small — the Stock–Yogo critical values (approximately 10 for 2SLS, lower for LIML) are the rule of thumb.

**Overidentification testing:** with more instruments than endogenous variables, the Sargan test (for 2SLS) or Hansen J-test (for GMM) tests the exclusion restriction — rejection suggests at least one instrument is invalid. The test has power only against certain alternatives and can fail to reject even with invalid instruments.

**LATE interpretation details:** under monotonicity, compliers are units whose treatment status is shifted by the instrument — always-takers and never-takers are unaffected. The LATE is a weighted average of treatment effects for compliers, with weights depending on the instrument's strength.

## 11. Empirical Evidence

IV methods are validated through: (i) simulations showing 2SLS is consistent under valid instruments and biased under weak instruments; (ii) natural experiments providing exogenous variation; (iii) overidentification tests checking instrument validity. The credibility revolution's evidence shows that IV estimates from natural experiments are more credible than OLS but still vulnerable to exclusion violations. Nobel Prizes (2021) recognized the framework's impact.

A sobering empirical pattern: published IV estimates often have large standard errors and are sensitive to instrument choice — the "weak instruments" problem is pervasive in practice. Simulation evidence (Bound–Jaeger–Baker 1995) showed that OLS and IV estimates of returns to education diverge sharply once measurement error in schooling is accounted for — a cautionary tale about instrument strength. More recent work on many weak instruments (Kolesár, Mikusheva) shows that standard errors from conventional 2SLS are badly understated when instruments are numerous and weak, motivating the use of robust inference procedures in applied work.

## 12. Research Methods and Measurement

IV analysis requires: (i) clear identification of the endogenous variable; (ii) credible instruments with economic justification; (iii) first-stage diagnostics (F-statistic); (iv) overidentification tests when possible; (v) robustness checks (alternative instruments, weak-instrument-robust inference). Data sources: administrative data, survey data, and natural experiments. Key challenges: finding valid instruments, weak instruments, and the LATE interpretation. A useful diagnostic hierarchy: report the first-stage F-statistic, the reduced-form coefficient, the 2SLS estimate, and LIML — divergence between estimators signals weak instruments; and always report the implied complier population, since LATE is only as relevant as the compliers are representative.

## 13. Historical Case Studies

- **Haavelmo's simultaneous equations (1944):** foundational IV framework for macroeconomics.
- **Angrist–Krueger quarter-of-birth (1991):** IV using compulsory schooling laws — landmark natural experiment.
- **Card's college proximity (1995):** IV estimating returns to schooling — canonical application.
- **Angrist–Imbens–Rubin LATE (1996):** formalized the complier interpretation of IV.
- **Stock–Yogo weak instruments (2005):** established critical values for weak-instrument bias.
- **Imbens–Angrist–Rubin Nobel Prize (2021):** recognized the credibility revolution's impact.

## 14. Contemporary Applications

IV methods are ubiquitous in applied economics: returns to education (compulsory schooling, college proximity), labor supply (lotteries, policy changes), health economics (insurance mandates, provider density), development economics (RCTs with noncompliance), and macroeconomics (monetary policy shocks, fiscal policy). Modern extensions: weak-instrument-robust inference, many-instrument methods, and the integration with machine learning. The search for instruments has itself become a research industry — "instrumental variable shopping" is a recognized concern, with best-practice guidance (pre-specification of instruments, reporting first-stage strength, and sensitivity analysis for exclusion violations) now standard in top journals. The returns-to-education literature illustrates both the power and the fragility: different instruments (quarter of birth, college proximity, compulsory schooling laws) yield different estimates, and the choice of instrument is often the most consequential researcher decision.

## 15. Institutions, Policies, and Real-World Systems

IV methods inform policy: natural experiments evaluate policy changes (minimum wage, tax reform, education reforms), lotteries evaluate programs (school choice, housing vouchers), and policy thresholds provide regression discontinuity designs. International organizations (World Bank, J-PAL) use IV methods for program evaluation. Regulatory agencies use IV for causal inference in market analysis.

## 16. Competing Schools and Disagreements

- **LATE vs. ATE:** whether IV estimates should be interpreted as local or average effects — the Imbens–Angrist framework vs. structural interpretations.
- **Structural vs. reduced-form IV:** whether to use IV within a structural model or as a reduced-form causal method.
- **Weak instruments:** whether to use 2SLS, LIML, or other estimators — the Stock–Yogo framework vs. alternatives.
- **Natural experiments vs. structural instruments:** whether to rely on real-world exogenous variation or structural restrictions.
- **LATE generalizability:** whether LATE estimates for compliers can be extrapolated to the population — the external validity of IV estimates is limited by complier composition.
- **Weak-instrument robust methods:** whether to use LIML, Fuller, or Anderson–Rubin procedures — different methods have different size/power trade-offs under weak identification.

## 17. Limitations, Criticisms, and Open Problems

- **Exclusion violations:** the instrument may affect the outcome through channels other than the endogenous variable — untestable from data.
- **Weak instruments:** small first-stage F-statistics bias estimates toward OLS and invalidate inference.
- **LATE interpretation:** IV estimates the effect for compliers, not the population — may not be the relevant parameter.
- **Many instruments:** instrument proliferation bias; weak instruments combined with many instruments is particularly problematic.
- **Open problems:** valid inference under weak instruments; many-instrument methods; combining IV with ML (DML-IV); causal inference with multiple endogenous variables; inference for LATE under covariate-dependent compliance; and the growing literature on "instrument-free" identification via auxiliary data (e.g., negative controls, proxy variables).

## 18. Interdisciplinary Connections

IV methods connect to statistics (instrumental variables, GMM), econometrics (simultaneous equations, weak instruments), and causal inference (LATE, natural experiments). The natural experiments framework connects to experimental design and quasi-experimental methods in epidemiology and political science. Weak-instrument asymptotics connects to asymptotic theory, finite-sample inference, and the statistics of weak identification. The LATE framework connects to principal stratification and complier-average causal effects in the potential-outcomes literature.

## 19. Future Research

Frontiers: weak-instrument-robust inference; many-instrument methods; combining IV with machine learning; causal inference with multiple endogenous variables; and the integration with structural models. The credibility revolution continues to evolve — "design-based IV" and "natural experiments" remain active areas.

A further frontier concerns the **economics of instrument validity**: the exclusion restriction is not merely a statistical assumption but an economic claim about behavior — it asserts that agents do not respond to the instrument through channels other than the treatment. This makes instrument validity a question about economic theory and institutional detail, not just data. Recent work on "instrumental variable sensitivity analysis" quantifies how large an exclusion violation would need to be to overturn conclusions, and on "multiple instruments" uses overidentification tests plus economic reasoning to triangulate validity. The search for instruments has also become more systematic: researchers now catalog natural experiments (policy discontinuities, lottery designs, weather shocks, institutional quirks) as a shared resource, much as datasets are shared.

## Extended Analysis — Identification Strategies in Depth

### The Exclusion Restriction and Its Fragility

The instrumental-variables estimator requires three conditions: relevance (the instrument predicts the endogenous regressor), independence (the instrument is uncorrelated with the error term), and exclusion (the instrument affects the outcome only through the endogenous variable). Relevance is testable — first-stage F-statistics below 10 indicate weak instruments (Staiger-Stock rule of thumb). Independence and exclusion are fundamentally untestable and constitute the credibility burden of every IV design. The modern literature has developed sensitivity analyses: Conley, Hansen, and Rossi's (2012) Bayesian approach treats the exclusion restriction as a distribution rather than a point assumption; Oster (2019) bounds the degree of selection on unobservables consistent with the estimate; and Imbens and Rosenbaum's sensitivity analysis for matched designs bounds the impact of hidden bias. The practical standard is now to report estimates under a range of exclusion-restriction violations rather than a single point estimate.

### Natural Experiments as Instruments

The credibility revolution of the 1990s shifted IV from lottery-based instruments (Angrist's draft-lottery studies of Vietnam-era conscription) to naturally occurring quasi-experiments: rainfall shocks for agricultural outcomes, distance to coast or rivers for trade costs, historical boundaries for institutional persistence, and policy discontinuities for program eligibility. Card's (1995) study of the Mariel boatlift — the sudden influx of Cuban immigrants to Miami — is the canonical example: the immigrant inflow was plausibly exogenous to Miami's labor-market conditions, providing a natural experiment for wage and employment effects. These designs work because the instrument's assignment mechanism is credibly unrelated to potential outcomes; the burden is on the researcher to argue why the natural experiment is as-good-as-random, not merely convenient.

### Shift-Share and Bartik Instruments

The Bartik (1991) instrument — predicting local industry growth from national industry trends interacted with local industry shares — has become ubiquitous in regional and trade economics. Its appeal is mechanical: national trends are plausibly exogenous to local conditions, and local shares provide the cross-sectional variation needed for identification. But recent critiques (Goldsmith-Pinkham, Sorkin, and Swift, 2020) show that Bartik instruments can fail when local shares are themselves endogenous — regions with declining industries may have other characteristics affecting outcomes. The modern practice is to use the "rotating" Bartik design (leave-one-out national shares) and to test for correlation between local shares and pre-trends. Autor, Dorn, and Hanson's China shock studies are the canonical application: they instrument local manufacturing employment changes with national industry-level import exposure, finding substantial and persistent effects on wages, employment, and transfer-program participation.

### LATE and the Limits of External Validity

The IV estimand is a local average treatment effect (LATE) — the effect for compliers, those whose treatment status is changed by the instrument. This is narrower than the ATE and cannot be assumed to generalize. When instruments shift marginal agents (e.g., a small wage subsidy affects only low-wage workers), the LATE may differ substantially from the population average. The modern literature addresses this through marginal-treatment-effect (MTE) models that trace effects across the distribution of treatment propensity, and through multiple instruments that identify different LATEs — if estimates agree across instruments, confidence in external validity increases; if they diverge, the heterogeneity is itself informative. The empirical regularity that different instruments often yield different estimates is now treated as a feature (revealing heterogeneity) rather than a bug (indicating misspecification).

### Weak Instruments and Modern Fixes

Weak instruments — those with first-stage F-statistics below 10 — bias IV estimates toward OLS and distort inference, with coverage far below nominal levels in some designs. The modern response includes: Anderson-Rubin confidence sets (robust to weak instruments, though potentially unbounded), conditional likelihood ratio (CLR) tests, Fuller modification of LIML, and the use of many weak instruments with regularization (post-LASSO IV, Belloni-Chernozhukov-Hansen). In practice, applied papers now report first-stage F-statistics, use Anderson-Rubin or CLR inference when instruments are weak, and prefer LIML over 2SLS when many instruments are available. The shift from "is the instrument strong enough?" to "how do we infer correctly under weak identification?" reflects the maturity of the modern IV toolkit.
## 20. Synthesis

Instrumental variables is the econometrician's tool for addressing endogeneity — the problem that regressors may be correlated with unobserved factors affecting the outcome. Its central contribution is the recognition that exogenous variation — whether from natural experiments or structural restrictions — can identify causal effects even when the endogenous variable is correlated with the error. Its central limitation is the exclusion restriction — the instrument must affect the outcome only through the endogenous variable, an assumption that cannot be tested from the data. The modern IV practitioner's craft lies in finding credible instruments, checking their strength, interpreting LATE correctly, and conducting rigorous robustness checks — recognizing that no instrument is perfect and all causal claims rest on assumptions.
