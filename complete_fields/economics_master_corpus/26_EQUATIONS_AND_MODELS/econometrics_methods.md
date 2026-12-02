---
title: "Econometric Methods — Equations & Models Archive"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/26_EQUATIONS_AND_MODELS/econometrics_methods.md
document_type: document
last_reviewed: 2026-11-30
formula: "τ̂_DiD = (Ȳ_T,post − Ȳ_T,pre) − (Ȳ_C,post − Ȳ_C,pre), where T = treated group, C = control group, post = after treatment, pre = before treatment."
variables: "Ȳ = mean outcome; T = treatment group indicator; C = control group; post = post-treatment period; pre = pre-treatment period; τ = treatment effect."
units: "Outcome in original units; τ in same units as outcome."
assumptions: "Parallel trends — treated and control groups would have followed same trend absent treatment; no anticipation; no spillovers; stable composition; exogeneity of treatment assignment (conditional on observables in extended versions)."
origin: "Snow (1855) for cholera; modern formalization by Ashenfelter (1978), Card (1990/1999), Angrist–Pischke (2008)."
interpretation: Compares change in outcome for treated vs. control before/after treatment. Difference-in-differences isolates treatment effect by differencing out common time trends.
applications: "Policy evaluation (minimum wage, job training, Medicaid expansion), program evaluation, natural experiments."
limitations: "Parallel trends assumption untestable (can test pre-trends); selection bias if treatment assignment correlated with trends; spillovers violate SUTVA; anticipation effects."
extensions: "Event-study DiD (dynamic effects); staggered adoption (Callaway–Sant'Anna, Sun–Abraham); synthetic control (Abadie–Gardeazabal); triple differences; instrumental variables DiD."
numerical_example: "Treated group: pre-treatment mean wage = $15, post = $17 (change +$2). Control group: pre = $14, post = $14.50 (change +$0.50). DiD estimate = 2.00 − 0.50 = $1.50 — treatment increased wages by $1.50/hour. If parallel trends violated (treated group was already growing faster), DiD overestimates effect."
---
# Econometric Methods — Equations & Models Archive

Scope: causal inference and estimation methods. All formulas assume standard econometric conventions. **Every method is conditional on its assumptions; none is a universal law.**

---

## 1. Difference-in-Differences (DiD)

**Formula:** τ̂_DiD = (Ȳ_T,post − Ȳ_T,pre) − (Ȳ_C,post − Ȳ_C,pre), where T = treated group, C = control group, post = after treatment, pre = before treatment.

**Variables:** Ȳ = mean outcome; T = treatment group indicator; C = control group; post = post-treatment period; pre = pre-treatment period; τ = treatment effect.

**Units:** Outcome in original units; τ in same units as outcome.

**Assumptions:** Parallel trends — treated and control groups would have followed same trend absent treatment; no anticipation; no spillovers; stable composition; exogeneity of treatment assignment (conditional on observables in extended versions).

**Origin:** Snow (1855) for cholera; modern formalization by Ashenfelter (1978), Card (1990/1999), Angrist–Pischke (2008).

**Interpretation:** Compares change in outcome for treated vs. control before/after treatment. Difference-in-differences isolates treatment effect by differencing out common time trends.

**Applications:** Policy evaluation (minimum wage, job training, Medicaid expansion), program evaluation, natural experiments.

**Limitations:** Parallel trends assumption untestable (can test pre-trends); selection bias if treatment assignment correlated with trends; spillovers violate SUTVA; anticipation effects.

**Extensions:** Event-study DiD (dynamic effects); staggered adoption (Callaway–Sant'Anna, Sun–Abraham); synthetic control (Abadie–Gardeazabal); triple differences; instrumental variables DiD.

**Numerical example:** Treated group: pre-treatment mean wage = $15, post = $17 (change +$2). Control group: pre = $14, post = $14.50 (change +$0.50). DiD estimate = 2.00 − 0.50 = $1.50 — treatment increased wages by $1.50/hour. If parallel trends violated (treated group was already growing faster), DiD overestimates effect.

---









## 2. Instrumental Variables (IV / 2SLS)

**Formula:** β̂_IV = Cov(Z,Y)/Cov(Z,X) (just-identified) or β̂_2SLS = (X'P_Z X)^{-1}X'P_Z Y (two-stage least squares), where Z = instrument, X = endogenous regressor, Y = outcome, P_Z = projection matrix.

**Variables:** β = causal effect; Z = instrument; X = endogenous treatment; Y = outcome; P_Z = Z(Z'Z)^{-1}Z'.

**Units:** β in units of Y per unit X; Z, X, Y in original units.

**Assumptions:** Relevance — Z correlated with X (first stage strong); Exclusion — Z affects Y only through X (no direct effect); Independence — Z uncorrelated with error term; Monotonicity (for LATE interpretation).

**Origin:** Wright (1928) for simultaneity; formalized by Theil (1953), Basmann (1962); Angrist–Imbens–Rubin (1996) LATE.

**Interpretation:** Uses exogenous variation in Z to isolate exogenous variation in X, then estimates effect of X on Y. Solves endogeneity (omitted variables, reverse causality, measurement error, simultaneity).

**Applications:** Returns to education (Angrist–Krueger 1991), price elasticity (instrumental variables for demand), program evaluation, natural experiments.

**Limitations:** Weak instruments (F < 10) bias IV toward OLS; exclusion restriction untestable; LATE interpretation — estimates effect for compliers only, not ATE; heterogeneous effects complicate interpretation.

**Extensions:** LIML (less biased with weak instruments); GMM (over-identified); control function; fuzzy RD as IV; multivariate IV.

**Numerical example:** Returns to education. OLS: β̂_OLS = 0.10 (10% return per year of schooling). But ability biases upward. Instrument: quarter of birth (Angrist–Krueger 1991). First stage: Z → X correlation strong (F > 10). IV estimate: β̂_IV = Cov(Z,Y)/Cov(Z,X) = 0.077 (7.7% return) — lower than OLS, suggesting ability bias. Interpretation: LATE — return to education for individuals induced to get more schooling by quarter of birth (compliers).

---

## 3. Regression Discontinuity Design (RDD)

**Formula:** τ̂_RD = lim_{x↓c} E[Y|X=x] − lim_{x↑c} E[Y|X=x], where c = cutoff, X = running variable, Y = outcome.

**Variables:** τ = treatment effect; c = cutoff; X = running variable (e.g., test score, income); Y = outcome.

**Units:** Outcome in original units; running variable in original units.

**Assumptions:** Continuity of potential outcomes at cutoff; no manipulation of running variable (no sorting); local randomization near cutoff; treatment assignment deterministic at cutoff.

**Origin:** Thistlethwaite–Campbell (1960); modern formalization by Hahn–Todd–van der Klaauw (2001), Lee–Lemieux (2010).

**Interpretation:** Compares outcomes just above and below cutoff where treatment changes discontinuously. Local randomization — units near cutoff are similar except for treatment status.

**Applications:** Class size (class size reduction at enrollment thresholds), scholarship eligibility, minimum wage (county-level), program eligibility (income thresholds), regression kink design.

**Limitations:** Bandwidth selection (bias-variance tradeoff); manipulation of running variable (sorting); external validity — estimates local effect only; discrete running variable issues.

**Extensions:** Fuzzy RD (when treatment not deterministic at cutoff); multi-cutoff RD; geographic RD; regression kink design (RKD); donut RD (exclude observations near cutoff).

**Numerical example:** Class size: class size capped at 30 students. Running variable = enrollment. Just below 30 (29 students): average test score = 75. Just above 30 (31 students, split into two classes of ~15): average score = 78. RD estimate = 78 − 75 = 3 points — smaller classes improve test scores by 3 points. Manipulation check: histogram of enrollment shows no bunching at 30 — no sorting.

---

## 4. Maximum Likelihood Estimation (MLE)

**Formula:** β̂_MLE = argmax_β Σ_i ln f(y_i | x_i, β) (maximize log-likelihood) or β̂_MLE = argmax_β L(β) where L(β) = ∏ f(y_i | x_i, β).

**Variables:** β = parameters; y_i = outcome; x_i = covariates; f = probability density function; L = likelihood function.

**Units:** β in original units; likelihood dimensionless; log-likelihood in logs.

**Assumptions:** Correct specification of likelihood; independent observations (or appropriate dependence structure); regularity conditions (identification, smoothness, interior maximum).

**Origin:** Fisher (1922) *On the Mathematical Foundations of Theoretical Statistics*; Neyman–Pearson hypothesis testing.

**Interpretation:** Chooses parameters that maximize probability of observing the data. Asymptotically consistent, efficient (achieves Cramér–Rao bound), normal distribution.

**Applications:** Discrete choice (logit, probit), count models (Poisson, negative binomial), duration models, structural estimation, maximum likelihood in DSGE.

**Limitations:** Requires correct specification — misspecification leads to inconsistency; computationally intensive for complex models; regularity conditions may fail (boundary parameters, weak identification).

**Extensions:** Quasi-MLE (robust to misspecification); simulated MLE (for intractable likelihoods); Bayesian methods (posterior ∝ likelihood × prior); indirect inference.

**Numerical example:** Coin flip probability. Data: 7 heads, 3 tails in 10 flips. MLE for p (probability of heads): L(p) = p^7(1−p)^3. dL/dp = 7p^6(1−p)^3 − 3p^7(1−p)^2 = p^6(1−p)^2[7(1−p) − 3p] = 0 ⇒ 7 − 7p − 3p = 0 ⇒ 7 = 10p ⇒ p̂ = 0.7. Log-likelihood: ln L = 7ln(0.7) + 3ln(0.3) = 7(−0.357) + 3(−1.204) = −2.499 − 3.612 = −6.11. Compare p = 0.5: ln L = 10ln(0.5) = −6.93 — p̂ = 0.7 has higher likelihood.

---

## 5. Generalized Method of Moments (GMM)

**Formula:** β̂_GMM = argmin_β g(β)'W g(β), where g(β) = (1/n)Σ_i g_i(β) (sample moments), W = weight matrix (optimal: W = S^{-1}, S = asymptotic variance of moments).

**Variables:** β = parameters; g_i(β) = moment conditions for observation i; W = weight matrix; n = sample size.

**Units:** β in original units; moments dimensionless; GMM objective in units of moments squared.

**Assumptions:** Moment conditions valid: E[g_i(β₀)] = 0 at true β₀; moments informative (rank condition); weight matrix consistent; regularity conditions.

**Origin:** Hansen (1982) *Large sample properties of generalized method of moments*; earlier by Rao (1945), Durbin (1954).

**Interpretation:** Estimates parameters by matching sample moments to population moments. More flexible than MLE — only requires moment conditions, not full likelihood. Used for Euler equations in consumption/asset pricing.

**Applications:** Euler equation estimation (consumption CAPM), asset pricing (Fama–French factors), structural estimation, dynamic models.

**Limitations:** Many instruments/moments → weak identification; weight matrix estimation adds noise; two-step GMM may be less efficient than MLE; moment selection important.

**Extensions:** CUE (continuously updated GMM); two-step vs. iterated GMM; panel GMM (Arellano–Bond); system GMM (Blundell–Bond); Bayesian GMM.

**Numerical example:** Estimate mean μ of distribution. Moment condition: E[X − μ] = 0. Sample: X = {2, 4, 6, 8, 10}, n = 5. Sample moment: g(μ) = (1/5)Σ(X_i − μ) = 10 − μ (mean of X = 6, so g(μ) = 6 − μ... wait: (1/5)ΣX_i = 6, so g(μ) = 6 − μ). GMM minimizes g(μ)²W — with one moment and one parameter, μ̂ = 6 (exactly identified). With additional moment E[(X−μ)²] = σ²: two moments, two parameters (μ, σ²) — still exactly identified. Over-identified: three moments, two parameters — GMM finds μ, σ² minimizing weighted sum of squared moment deviations.

---

*End of econometrics methods. See also: `micro_foundations.md`, `macro_models.md`, `trade_finance.md`, `quantitative_applied.md`.*
