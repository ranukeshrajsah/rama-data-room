---
domain_id: 58
title: Regression and Linear Econometrics
department: Econometrics
status: DRAFT COMPLETE
agent: econometrics-research-agent
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/07_ECONOMETRICS/58_regression-linear-econometrics.md
document_type: document
last_reviewed: 2026-11-24
---

# Regression and Linear Econometrics








## 1. Definition, Scope, and Boundaries

Regression analysis estimates the relationship between a dependent variable and one or more explanatory variables. This treatise covers the linear regression model in depth: specification, estimation via OLS and its variants, diagnostics for assumption violations, and the bias-variance trade-off of regularization. It does not cover instrumental variables (file 63), panel methods (file 60), or time-series methods (file 59), though it introduces the endogeneity problem that motivates them. Nonlinear models (logit, probit, Poisson) are treated only insofar as they extend the linear framework.

## 2. Historical Origins

The regression line was introduced by Galton (1886) studying heredity — "regression toward the mean." Legendre (1805) and Gauss (1809) formalized least squares for orbit determination. In economics, regression became the workhorse after Frisch coined "econometrics" (1926) and the Econometric Society was founded (1933). The 1940s–50s produced the modern theory: Aitken's generalized least squares (1948), the Gauss–Markov theorem's formal proofs, and the foundational textbooks of Klein, Tintner, and Goldberger. The 1980s brought heteroskedasticity-robust inference (White, 1980) and the specification-test literature (RESET, Hausman). The 2000s–2010s saw regularization (Lasso, Tibshirani 1996; Ridge, Hoerl–Kennard 1970) and double/debiased machine learning (Chernozhukov et al., 2018) transform practice.

## 3. Core Concepts and Terminology

Key terms: dependent/independent variables; linear model y = Xβ + ε; OLS estimator; residuals e = y − Xβ̂; fitted values ŷ; R² and adjusted R²; standard errors; t-tests and F-tests; heteroskedasticity; autocorrelation; endogeneity; omitted variable bias; multicollinearity; dummy variables; interaction terms; polynomial regression; log-log, log-level, level-log specifications; robust standard errors; clustered standard errors; Lasso, Ridge, Elastic Net; cross-validation.

## 4. Philosophical and Methodological Foundations

Regression embodies the **ceteris paribus** logic of economics: holding other factors constant, how does y vary with x? The estimand is a **partial effect** — the coefficient on x_j measures the effect of x_j on y holding all other regressors fixed. This connects regression to economic theory: theory specifies which variables belong (the "long regression" vs. "short regression" debate), and coefficients are interpreted through the lens of structural or reduced-form models.

Two philosophical frames organize regression practice:
- **Structural interpretation:** coefficients represent deep parameters of economic behavior (preferences, technology) — the Cowles Commission tradition.
- **Reduced-form/description:** coefficients summarize predictive relationships without claiming structural meaning — dominant in applied work and policy evaluation.

The **credibility revolution** (Angrist & Pischke, 2010) shifted emphasis from structural interpretation toward design-based identification — regression as a tool for estimating causal effects under explicit assumptions.

## 5. Mathematical and Statistical Foundations

**Linear model:** y = Xβ + ε, where y is n×1, X is n×k, β is k×1, ε is n×1 with E[ε|X] = 0 and Var(ε|X) = σ²I (homoskedasticity, no autocorrelation).

**OLS estimator:** β̂ = (X'X)⁻¹X'y. Properties under Gauss–Markov: unbiased (E[β̂] = β) and efficient among linear unbiased estimators.

**Variance:** Var(β̂) = σ²(X'X)⁻¹, estimated by s²(X'X)⁻¹ where s² = SSR/(n−k).

**Heteroskedasticity-consistent variance (HC0/HC1):** Var_HC(β̂) = (X'X)⁻¹(Σ e_i² x_i x_i')(X'X)⁻¹ — the "sandwich" estimator.

**Clustered variance:** Var_cl(β̂) = (X'X)⁻¹[Σ_g (Σ_{i∈g} x_i e_i)(Σ_{i∈g} x_i e_i)'](X'X)⁻¹, where g indexes clusters.

**R²:** R² = 1 − SSR/SST = 1 − Σe_i²/Σ(y_i−ȳ)². Adjusted R² penalizes for k: R²_adj = 1 − (1−R²)(n−1)/(n−k−1).

**F-test for joint restrictions:** F = [(SSR_r − SSR_u)/q] / [SSR_u/(n−k)] ~ F(q, n−k) under the null that q restrictions hold.

## 6. Core Principles

1. **The coefficient is a partial derivative.** In a linear model, β_j = ∂E[y|X]/∂x_j — the ceteris paribus effect.
2. **Omitted variable bias:** omitting a variable z correlated with both x_j and y biases β̂_j by the product of (effect of z on y) and (regression of z on x_j).
3. **Endogeneity violates exogeneity:** if E[ε|X] ≠ 0, OLS is biased and inconsistent; the bias does not vanish with n.
4. **Goodness of fit ≠ causal identification:** high R² does not imply causation; low R² does not imply uselessness.
5. **Robustness over elegance:** modern practice prioritizes robust SEs, specification checks, and transparent assumptions over textbook-perfect conditions.

## 7. Foundational Theories

- **Gauss–Markov theorem:** OLS is BLUE under linearity, exogeneity, homoskedasticity, no perfect collinearity.
- **Frisch–Waugh–Lovell theorem:** the coefficient on x_j in a multiple regression equals the coefficient from regressing y on the residual of x_j after partialling out all other regressors — the basis of "partialling out" and of many causal interpretations.
- **Omitted variable bias formula:** plim β̂_j = β_j + γ·δ where γ is the effect of omitted z on y and δ is the coefficient from regressing z on x_j.
- **Errors-in-variables:** classical measurement error in x attenuates β toward zero; in y it inflates residual variance but leaves β unbiased.

## 8. Advanced and Contemporary Developments

- **Regularization:** Ridge (L2 penalty) shrinks coefficients toward zero, handling multicollinearity; Lasso (L1) performs variable selection; Elastic Net combines both. Cross-validation selects penalty parameters.
- **Double/Debiased Machine Learning (DML):** uses ML to estimate nuisance functions (propensity scores, outcome models) while preserving √n-consistent inference on target parameters — the modern solution to high-dimensional controls.
- **Post-selection inference:** methods (Lee et al., 2016) provide valid inference after Lasso selection, addressing the "winner's curse" of data-driven model choice.
- **Heterogeneous treatment effects:** random forests, causal forests, and BART estimate conditional average treatment effects beyond constant-coefficient linear models.
- **Synthetic control and matrix completion** extend regression to comparative case studies.

## 9. Models, Assumptions, and Frameworks

The **linear regression model** assumes: (i) linearity in parameters; (ii) exogeneity E[ε|X]=0; (iii) homoskedasticity Var(ε|X)=σ²; (iv) no perfect multicollinearity; (v) correct specification (no omitted relevant variables, no included irrelevant ones that induce bias). Violations are diagnosed via: residual plots (heteroskedasticity, nonlinearity), Breusch–Godfrey/Durbin–Watson (autocorrelation), RESET test (functional form), White test (heteroskedasticity), VIF (multicollinearity), and Hausman test (endogeneity vs. fixed effects).

A sixth, often unstated assumption is **independence of errors across observations** — violated by clustering (firms within industries, students within schools) and requires cluster-robust inference. A seventh is **correct measurement** — classical measurement error attenuates coefficients, while nonclassical error (e.g., systematic underreporting of income) can bias in either direction.

The **log-linear model** (log y on log x) interprets coefficients as elasticities; the **semi-log** (log y on level x) interprets as semi-elasticities (percentage change per unit). The choice among these functional forms is itself a specification decision with substantive implications — log specifications impose constant elasticities, while level specifications impose constant marginal effects.

## 10. Formal Derivations

**OLS derivation:** minimize S(β) = Σ(y_i − x_i'β)². FOC: Σ x_i(y_i − x_i'β̂) = 0 → X'(y − Xβ̂) = 0 → X'y = X'Xβ̂ → β̂ = (X'X)⁻¹X'y.

**Variance derivation:** β̂ − β = (X'X)⁻¹X'ε → Var(β̂) = (X'X)⁻¹X' Var(ε) X(X'X)⁻¹. Under homoskedasticity Var(ε)=σ²I → σ²(X'X)⁻¹. Under heteroskedasticity Var(ε)=Ω → (X'X)⁻¹X'ΩX(X'X)⁻¹, estimated by the sandwich formula.

**Omitted variable bias:** suppose true model is y = xβ + zγ + u but z is omitted. Then β̂ → β + γ·(X'X)⁻¹X'z — the bias is γ times the coefficient from regressing z on x.

**Ridge regression:** minimize Σ(y_i−x_i'β)² + λΣβ_j² → β̂_ridge = (X'X + λI)⁻¹X'y. Shrinks coefficients, handles multicollinearity, introduces bias but reduces variance.

**Lasso:** minimize Σ(y_i−x_i'β)² + λΣ|β_j| → sparse solution, performs variable selection. Solution via coordinate descent or LARS. The LARS algorithm traces the entire regularization path efficiently, and information criteria (BIC, extended BIC) or cross-validation select λ.

**Elastic Net:** combines L1 and L2 penalties — handles correlated predictors better than Lasso alone, which tends to select only one variable from a correlated group.

**Post-Lasso OLS (relaxed Lasso):** after Lasso selects variables, refit OLS on the selected set — reduces the shrinkage bias of Lasso while retaining variable selection.

**Generalized method of moments connection:** OLS is a special case of GMM with moment conditions E[x_i ε_i] = 0; IV and system estimators extend this framework.

## 11. Empirical Evidence

Regression is the most widely used tool in empirical economics — millions of papers apply it. Evidence on its performance: simulation studies show OLS is unbiased and efficient under correct specification; under endogeneity, bias can be severe and does not diminish with n. The credibility revolution's evidence (Angrist & Pischke) shows that design-based identification (IV, DiD, RDD) produces more credible causal estimates than OLS alone. Regularization methods show improved out-of-sample prediction in high-dimensional settings (genomics, nowcasting) but can underperform OLS in low-dimensional, well-specified models. Simulation evidence on post-selection inference shows that naive inference after Lasso selection is invalid — selected coefficients are biased away from zero and standard errors are wrong; methods like Lee et al. (2016) conditioning on the selection event restore validity but at the cost of wider intervals. Evidence on DML (Chernozhukov et al.) demonstrates √n-consistent estimation of low-dimensional parameters with high-dimensional ML first stages under approximate sparsity — a result that has rapidly become standard practice in applied causal inference.

## 12. Research Methods and Measurement

Regression analysis in practice involves: (i) data collection and cleaning; (ii) exploratory analysis and visualization; (iii) model specification guided by theory; (iv) estimation and inference; (v) robustness checks (alternative specifications, samples, estimators); (vi) interpretation. Measurement issues — errors in variables, sample selection, nonresponse — must be addressed explicitly. Modern workflows add: pre-registration of specifications, multiple-testing correction, and transparent reporting of all tried specifications. A typical applied paper now reports a "main specification" plus a battery of robustness checks — alternative controls, samples, estimators, and specifications — and increasingly uses specification-curve or multiverse analysis to show the distribution of estimates across reasonable choices.

## 13. Historical Case Studies

- **Galton's heredity study (1886):** regression line for height — the origin of the term and the concept of regression to the mean.
- **Klein's macroeconomic models (1950s):** large-scale simultaneous equations estimated by OLS — the foundation of macroeconometric modeling.
- **Mincer earnings equation (1958):** log wage on education and experience — the canonical human-capital regression still used today.
- **Card's college proximity study (1995):** regression with IV to estimate returns to schooling — landmark in the credibility revolution.

## 14. Contemporary Applications

Regression remains the workhorse of applied economics: wage equations, production functions, demand estimation, policy evaluation, forecasting. Modern extensions: LASSO for variable selection in high-dimensional data; DML for causal inference with ML controls; quantile regression for distributional effects; and regression-based nowcasting for GDP. In finance, factor models (Fama–French) are regressions of returns on risk factors. In development, regression discontinuity designs exploit threshold-based treatment assignment.

## 15. Institutions, Policies, and Real-World Systems

Regression analysis informs policy: cost-benefit analysis, program evaluation, tax incidence estimation, and regulatory impact assessment all rely on regression estimates. Central banks use regression models for forecasting and policy analysis. International organizations (World Bank, IMF) use cross-country regressions to study growth determinants — though the "growth regression" literature has faced serious critiques about endogeneity and measurement.

## 16. Competing Schools and Disagreements

- **Structural vs. reduced-form:** whether regression coefficients should be interpreted as deep parameters or mere predictive associations.
- **Parsimony vs. richness:** the "long regression" debate — include all controls vs. risk of overfitting and bad controls.
- **Classical vs. Bayesian regression:** point estimates with standard errors vs. posterior distributions over coefficients.
- **Frequentist vs. machine-learning approaches:** parametric linear models vs. flexible ML predictors — the "double/debiased ML" literature attempts to combine both.
- **Credibility revolution critique:** some argue the focus on design-based identification has neglected structural questions and general equilibrium effects.
- **Bad controls debate:** whether to include variables that are themselves outcomes of the treatment — including them can introduce bias ("conditioning on colliders"); the causal DAG literature (Pearl) formalizes this.
- **Kitchen sink vs. theory-driven specification:** the "long regression" debate — Angrist–Pischke argue for parsimonious, theory-motivated controls; others argue for rich controls to reduce omitted-variable bias.
- **Pre-registration vs. specification search:** whether to commit to specifications ex ante or explore alternatives ex post — the literature increasingly favors transparent reporting of all specifications tried.

## 17. Limitations, Criticisms, and Open Problems

- **Endogeneity is pervasive:** omitted variables, reverse causality, and measurement error bias OLS in ways that are often untestable.
- **Linearity is a strong assumption:** many economic relationships are nonlinear; log transformations help but don't solve the problem.
- **External validity:** estimates from one context may not generalize; the Lucas critique warns that policy changes alter the very relationships being estimated.
- **Multiple testing and specification search:** researchers' degrees of freedom can produce spurious findings; pre-registration and specification curves are partial remedies.
- **Open problems:** valid inference after variable selection; causal interpretation of high-dimensional ML predictions; combining structural and reduced-form approaches.

## 18. Interdisciplinary Connections

Regression connects econometrics to statistics (estimation theory), machine learning (predictive modeling), and causal inference (potential outcomes framework). It links to biology (dose-response curves), psychology (learning curves), and engineering (response surface methodology). The Frisch–Waugh–Lovell theorem connects to projection theory in functional analysis. Regularization connects to statistical learning theory (VC dimension, Rademacher complexity). The omitted-variable bias formula connects to path analysis and structural equation modeling; the errors-in-variables problem connects to measurement-error models in psychometrics; and quantile regression connects to risk measurement in finance and distributional analysis in labor economics.

## 19. Future Research

Frontiers: automated specification search with valid inference; causal forests and heterogeneous treatment effects at scale; combining regression with structural models (structural ML); inference under weak identification; post-selection inference after adaptive procedures; and the integration of regression with causal discovery algorithms. A further frontier is **uncertainty-aware regression reporting** — publishing full coefficient distributions (Bayesian posteriors or bootstrap distributions) rather than point estimates with single standard errors, reflecting genuine uncertainty about both parameters and model choice.

Two further frontiers deserve mention. First, **inference under approximate sparsity**: when the true model has few nonzero coefficients among many candidates, methods like the Dantzig selector, SCAD, and MCP achieve selection consistency, and post-selection inference (Lee et al.; Taylor–Tibshirani) provides valid confidence intervals for selected coefficients — resolving, at least partially, the tension between variable selection and honest inference. Second, **regression as a causal tool vs. predictive tool**: the same fitted model serves both purposes, but the optimal specification differs — prediction favors low bias (flexible models, regularization), while causal inference favors low variance and correct specification of confounders. The emerging practice of "targeted learning" (van der Laan) formalizes this by estimating the parameter of interest directly rather than the full regression surface. Finally, the integration of regression with experimental design — regression adjustment in RCTs (Lin's estimator) — shows how the linear model remains central even in the most design-based paradigm.

## 20. Synthesis

Regression is the most versatile and widely used tool in econometrics — a simple linear algebra operation that encodes the ceteris paribus logic of economic theory. Its power lies in transparency: coefficients are interpretable partial effects, assumptions are explicit, and diagnostics are well-developed. Its fragility lies in those same assumptions: endogeneity, nonlinearity, and measurement error can invalidate conclusions in ways that are often undetectable from the data alone. The modern econometrician's craft lies not in running regressions but in knowing which regressions can be trusted — a judgment that requires theory, institutional knowledge, and humility about what the data can and cannot reveal. The credibility revolution has sharpened this craft: the question is no longer "what does the regression say" but "what assumption makes this regression credible."

## Extended Analysis

### The Gauss–Markov Theorem and What It Actually Guarantees

The Gauss–Markov theorem is the foundation on which all classical regression inference rests: under the assumptions of linearity, exogeneity (E[u|X]=0), homoskedasticity, and no autocorrelation, the OLS estimator is the best linear unbiased estimator (BLUE) — minimum variance among all linear unbiased estimators. The theorem's practical significance is often overstated: BLUE is a property within the class of linear estimators under specific assumptions, not a guarantee of good performance in general. When assumptions fail, OLS can be biased (endogeneity), inefficient (heteroskedasticity — solvable by feasible GLS or robust standard errors), or inconsistent (omitted variables). The modern response has been to relax the theorem's requirements rather than abandon it: heteroskedasticity-robust (White) and cluster-robust standard errors provide valid inference without knowing the error structure; generalized least squares handles known heteroskedasticity or autocorrelation; and instrumental variables address endogeneity by finding exogenous variation. The theorem remains the benchmark against which all alternatives are measured — but the modern econometrician's craft is knowing which assumption violations matter for which estimand and which fixes are appropriate.

### Omitted-Variable Bias: The Formula and Its Applications

The omitted-variable bias formula — bias = γ·δ, where γ is the effect of the omitted variable on the outcome and δ is the coefficient from regressing the omitted variable on the included ones — is the most useful diagnostic in applied work. Its power lies in making bias sign and magnitude explicit: if the omitted variable positively affects the outcome (γ>0) and is positively correlated with an included regressor (δ>0), the coefficient is biased upward. This formula explains why seemingly obvious controls matter so much: omitting ability from a wage equation biases education's return upward (more educated workers are more able); omitting ability from an ability proxy problem; omitting motivation from a productivity regression biases management-practice coefficients. The formula also clarifies when bias is small: if the omitted variable is uncorrelated with included regressors (δ≈0), omission causes little bias even if it matters for the outcome. This is why "bad controls" — variables affected by treatment — are dangerous: controlling for them blocks part of the causal pathway and introduces collider bias, a subtler failure mode than simple omission.

### From Prediction to Causal Inference: The Same Tool, Different Goals

Linear regression serves two fundamentally different purposes that are often conflated. For prediction — forecasting y given x — the goal is minimizing out-of-sample error, which favors flexible specifications, regularization (ridge, lasso, elastic net), and machine-learning methods that sacrifice interpretability for accuracy. For causal inference — estimating the effect of x on y — the goal is unbiased estimation of a structural parameter, which requires correct specification of confounders, exogeneity, and careful handling of selection — favoring parsimonious models grounded in theory. The tension is real: a model that predicts well may be causally misleading (it may capture correlations driven by confounding), while a causally identified model may predict poorly out-of-sample. The modern synthesis recognizes that the same regression framework serves both, but the specification, diagnostics, and interpretation differ fundamentally — which is why "causal regression" and "predictive regression" are increasingly treated as distinct methodological traditions within the same mathematical apparatus.
