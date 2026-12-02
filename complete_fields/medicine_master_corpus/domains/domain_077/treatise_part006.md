---
title: "TREATISE — PART 006: CONFOUNDING CONTROL, CAUSAL MACHINE LEARNING, EXPLAINABLE AI, AND MODEL CLASSES"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_077/treatise_part006.md
document_type: treatise
last_reviewed: 2026-11-30
---

## TREATISE — PART 006: CONFOUNDING CONTROL, CAUSAL MACHINE LEARNING, EXPLAINABLE AI, AND MODEL CLASSES

### 37. CONFOUNDING CONTROL: THE PROPENSITY SCORE MACHINERY IN DEPTH

Chapter 26 introduced propensity scores at a survey level; this chapter details the machinery. The **propensity score** e(X) = P(A=1 | X) is the probability of receiving the exposure given measured covariates. Its central property — the **balancing property** — is that within levels of the propensity score, exposure is independent of measured covariates: X ⊥ A | e(X). This reduces the high-dimensional confounding problem to a one-dimensional one.

#### 37.1 Propensity score estimation

The propensity score is estimated by a model — typically logistic regression, but increasingly **machine learning methods** (gradient boosting, random forests, neural networks) that can capture non-linear and interaction effects without pre-specification. The trade-off is the bias-variance dilemma: a correctly specified parametric model is efficient but vulnerable to misspecification; a flexible ML model reduces misspecification bias but increases variance and can overfit, producing extreme propensity scores. **Super Learner** — an ensemble that selects or combines candidate learners by cross-validation — has become the standard for propensity score estimation in high-dimensional settings. The estimated propensity scores should be checked for **positivity violations** (scores near 0 or 1 indicate near-certain treatment assignment, making causal effects non-identifiable for those covariate patterns) and **model fit** (calibration plots, overlap diagnostics).

#### 37.2 Matching

**Propensity score matching** pairs each treated individual with one or more untreated individuals with similar propensity scores. The matching algorithm determines the estimand: **nearest-neighbour matching** pairs each treated with the closest untreated; **greedy matching** processes treated units in order of best available match; **optimal matching** minimises the total distance across all pairs, producing the best global match set but at greater computational cost. Matching can be **with or without replacement** — without replacement each control is used once (cleaner but less efficient); with replacement controls can match multiple treated (more efficient but requires robust variance estimation).

Matching estimates the effect in the **matched population** — the overlap region where treated and untreated are comparable. This is a **population-average treatment effect (PATE)** restricted to the region of common support, not the effect in the full population. If treated and untreated populations differ substantially, matching may exclude many individuals (poor overlap), limiting generalisability. Matching does not adjust for unmeasured confounding — it only balances measured covariates.

#### 37.3 Stratification and subclassification

**Stratification** divides the population into propensity score strata (typically quintiles or deciles) and estimates the treatment effect within each stratum, then combines across strata (weighted by stratum size). Stratification is simple, transparent, and robust — it does not require modelling the outcome — but it is less efficient than matching or weighting when the propensity score model is correct. **Subclassifications** on the propensity score can also be used to assess effect heterogeneity across the propensity distribution.

#### 37.4 Weighting: IPW, stabilised IPW, trimming and calipers

**Inverse probability weighting (IPW)** creates a pseudo-population in which exposure is independent of measured confounders by weighting each observation by the inverse of the probability of receiving the observed exposure: w = A/e(X) + (1−A)/(1−e(X)). IPW estimates the **average treatment effect (ATE)** in the total population — the marginal effect had everyone been treated vs. untreated. The weights can be extreme when propensity scores are near 0 or 1, inflating variance and producing unstable estimates.

**Stabilised IPW** multiplies the weights by the marginal probability of exposure: w_stab = P(A=1)/e(X) for treated, (1−P(A=1))/(1−e(X)) for untreated. Stabilisation reduces variance without changing the estimand — the weights have mean 1 and smaller range.

**Trimming** excludes observations with extreme propensity scores (e.g., outside [0.05, 0.95] or [0.1, 0.9]) from the analysis — a pragmatic response to positivity violations. Trimming changes the target population to the region of adequate overlap; the effect estimate applies to the trimmed population, not the original. **Calipers** in matching restrict matches to pairs within a maximum propensity score distance (e.g., 0.2 standard deviations) — an alternative to trimming that preserves pairs but may leave some treated unmatched.

**Overlap weights** and **entropy balancing** are modern alternatives: overlap weights (w = e(X)(1−e(X))) emphasise the population with the most overlap, estimating a variance-minimising weighted effect; entropy balancing reweights covariates to achieve exact balance on specified moments without modelling the propensity score.

#### 37.5 Doubly robust estimation: AIPW and TMLE

**Doubly robust (DR) estimators** combine outcome regression with propensity score weighting such that the estimate is consistent if *either* the outcome model or the propensity score model is correctly specified — protection against single-model misspecification. The canonical DR estimator is **augmented inverse probability weighting (AIPW)**:

AIPW = (1/n) Σ [ μ₁(Xᵢ) − μ₀(Xᵢ) + Aᵢ(Yᵢ − μ₁(Xᵢ))/e(Xᵢ) − (1−Aᵢ)(Yᵢ − μ₀(Xᵢ))/(1−e(Xᵢ)) ]

where μₐ(X) is the outcome model prediction under treatment a. The first term is the g-computation estimate (outcome regression); the second and third are IPW corrections for residual confounding. If the outcome model is correct, the IPW terms have mean zero; if the propensity model is correct, the outcome model terms have mean zero — either way, the estimate is consistent.

**Targeted maximum likelihood estimation (TMLE)** is a DR estimator that updates an initial outcome model estimate using a fluctuation model targeting the parameter of interest, then applies IPW-like corrections. TMLE is asymptotically efficient, respects parameter bounds (e.g., probabilities stay in [0,1]), and accommodates complex longitudinal and survival settings. It has become the standard DR method in pharmacoepidemiology and comparative effectiveness research.

**Super Learner** for nuisance parameters: both the outcome model and propensity score model in DR estimation can be fit by Super Learner ensembles, providing additional robustness. The DR property holds if *either* nuisance model is consistent — Super Learner improves the chance that at least one is.

#### 37.6 Propensity score diagnostics and balance assessment

After estimating propensity scores and applying a weighting or matching method, the analyst must verify that **covariate balance** has been achieved. The standard diagnostic is the **standardised mean difference (SMD)** — the difference in means between treated and untreated divided by the pooled standard deviation — computed before and after weighting/matching for each covariate. An SMD < 0.1 (or < 0.05 for strict balance) indicates adequate balance; SMDs > 0.25 indicate residual confounding. Balance should be assessed on the **weighted** sample (for IPW) or the **matched** sample (for matching), not the original.

Additional diagnostics: **propensity score distribution plots** (overlap between treated and untreated — poor overlap indicates positivity violations); **weight distribution plots** (extreme weights indicate influential observations); **effective sample size** (ESS = (Σw)²/Σw² — a weighted sample with ESS much smaller than n indicates unstable weights); and **calibration plots** (predicted vs. observed treatment probability across propensity score deciles). These diagnostics are not optional — they determine whether the causal estimate is trustworthy.

#### 37.7 Marginal structural models and time-varying confounding

**Marginal structural models (MSMs)** extend IPW to time-varying exposures and confounders. The problem: when a time-varying confounder (e.g., CD4 count) is affected by prior exposure (e.g., prior treatment), standard regression adjusting for it blocks part of the causal effect. MSMs solve this by fitting a weighted pooled logistic or Cox model where each observation is weighted by the inverse probability of the observed treatment history given past covariates — creating a pseudo-population in which treatment at each time is independent of measured confounders. MSMs estimate the **marginal** (population-averaged) effect of a treatment regime, and they are the standard for longitudinal causal inference in HIV, pharmacoepidemiology, and health-services research.

**G-computation for time-varying confounding** (the "g-formula" or "iterated conditional expectations") provides an alternative: model the outcome and each time-varying confounder sequentially, then simulate forward under different treatment regimes. G-computation is more flexible (handles continuous outcomes, complex regimes) but more vulnerable to model misspecification; doubly robust versions combine it with IPW.

#### 37.8 A worked propensity score example

Suppose we compare SGLT2 inhibitors vs. DPP-4 inhibitors for cardiovascular mortality in a claims database of 50,000 new users. We estimate propensity scores via gradient boosting on 40 covariates (demographics, comorbidities, prior medications, healthcare utilisation). Diagnostics reveal: (1) propensity score distributions overlap well except for a small tail of SGLT2 users with scores >0.95 (near-certain prescription — likely patients with very high cardiovascular risk); (2) stabilised IPW weights range from 0.3 to 8.2, with ESS = 38,000 (76% of original — acceptable); (3) after weighting, all SMDs < 0.08. We fit a weighted Cox model: HR = 0.78 (95% CI 0.71–0.86). AIPW gives HR = 0.80 (0.73–0.88) — similar, suggesting robustness. Causal forest analysis reveals the effect is strongest in patients with prior myocardial infarction (CATE ≈ −0.08 absolute risk reduction) and weakest in those without (CATE ≈ −0.02). Negative control outcome (unrelated fracture) shows HR = 1.01 (0.94–1.09) — no residual confounding detected. E-value for the primary estimate is 2.3 — moderately robust. This integrated analysis — PS weighting + DR + heterogeneity + negative controls + E-values — provides a more credible causal estimate than any single method.

#### 37.9 Causal forests and heterogeneous treatment effects

**Causal forests** (Wager & Athey) extend random forests to estimate heterogeneous treatment effects — the Conditional Average Treatment Effect (CATE): τ(x) = E[Y(1) − Y(0) | X = x]. Causal forests use a modified splitting criterion that maximises treatment-effect heterogeneity rather than outcome prediction, and they provide valid confidence intervals for the CATE. They are the state of the art for estimating which subgroups benefit most from a treatment — precision medicine's statistical foundation.

Related learners: **T-learner** fits separate outcome models for treated and untreated and takes the difference; **S-learner** fits a single model with treatment as a feature; **X-learner** imputes individual treatment effects and models them; **R-learner** uses Robinson's residualisation to isolate the treatment effect from confounding. Each has strengths in different settings; causal forests and R-learners are generally preferred for heterogeneous effects in observational data.

**Uplift modelling** (from marketing) estimates the incremental effect of a treatment on an individual's behaviour — mathematically equivalent to CATE estimation but framed for targeting rather than causal inference. The methods transfer directly: uplift models identify who will respond to an intervention, enabling targeted deployment.

#### 37.7 Negative controls and falsification endpoints

**Negative control outcomes** are outcomes known not to be caused by the exposure — if the exposure appears associated with them, unmeasured confounding or bias is likely. **Negative control exposures** are exposures known not to cause the outcome — if they appear associated, confounding is likely. Negative controls can be used for **bias calibration**: the observed association in negative controls estimates the magnitude of residual confounding, which can be subtracted from the treatment effect estimate.

**Falsification endpoints** are pre-specified analyses that should produce null results if the study's methods are valid — e.g., testing the exposure-outcome association in a population where the exposure is not present, or testing a known null association. Falsification endpoints are a form of internal validation: if they produce non-null results, the methods are suspect.

**E-values** (introduced in Part 002) quantify robustness to unmeasured confounding: the minimum strength of association an unmeasured confounder would need with both exposure and outcome to explain away the observed effect. E-values are not a test of causation but a sensitivity analysis — they quantify how much confounding would be needed to overturn the conclusion.

### 38. EXPLAINABLE AI AND INTERPRETABLE MACHINE LEARNING

As machine learning methods (random forests, gradient boosting, neural networks, causal forests) become standard in epidemiology, the need to explain their predictions and causal estimates has driven the development of **explainable AI (XAI)**. XAI methods fall into two categories: **ante-hoc** (interpretable by design — linear models, decision trees, GAMs) and **post-hoc** (explaining a black-box model after training — SHAP, LIME, PDP, ICE, ALE).

#### 38.1 Model-agnostic explanation methods

**SHAP (SHapley Additive exPlanations)** assigns each feature an importance value for a specific prediction, based on Shapley values from cooperative game theory. SHAP values satisfy local accuracy (the sum of SHAP values equals the prediction minus the baseline), missingness (features with no effect get zero), and consistency (if a feature's effect increases, its SHAP value does not decrease). SHAP provides both global explanations (mean |SHAP| across the population = feature importance) and local explanations (SHAP values for individual predictions). SHAP is the most widely used XAI method and has theoretical foundations in game theory.

**LIME (Local Interpretable Model-agnostic Explanations)** approximates the black-box model locally with an interpretable model (typically linear) around a specific prediction. LIME is faster than SHAP but less theoretically grounded — its explanations can be unstable across runs and may not reflect the model's global behaviour.

**Partial dependence plots (PDP)** show the marginal effect of a feature on the prediction, averaging over the distribution of other features. PDPs are intuitive but can be misleading when features are correlated (the averaged effect may not reflect any real observation). **Individual conditional expectation (ICE) plots** show the prediction as a function of one feature for individual observations — revealing heterogeneity that PDPs hide. **Accumulated local effects (ALE)** plots address PDP's correlation problem by accumulating local effects rather than averaging predictions — more reliable when features are correlated.

**Surrogate models** train an interpretable model (decision tree, linear model) to approximate the black-box model's predictions — a global explanation that trades fidelity for interpretability. **Counterfactual explanations** identify the minimal changes to an individual's features that would change the prediction — answering "what would need to change for a different outcome?" **Contrastive explanations** explain why an individual received a prediction relative to a reference group — "why was this patient predicted high-risk while similar patients were not?" **Example-based explanations** cite similar training examples that received different predictions. **Prototype explanations** identify representative examples that typify each prediction class. **Concept-based explanations** explain predictions in terms of human-understandable concepts (e.g., "high inflammation" rather than "IL-6 > 5 pg/mL") — bridging the gap between statistical features and clinical reasoning.

#### 38.2 Model-specific explanation methods

**Tree-based models** have built-in explanation methods: **feature importance** (mean decrease in impurity or permutation importance) and **partial dependence** within trees. **Linear models** are inherently interpretable — coefficients represent the change in outcome per unit change in predictor, adjusted for other predictors. **Logistic regression** coefficients represent log-odds ratios; **odds ratios** are obtained by exponentiation. **Generalised linear models (GLMs)** extend linear models to non-Gaussian outcomes via link functions — logistic (binomial), Poisson (counts), gamma (positive continuous), inverse Gaussian. **Generalised additive models (GAMs)** extend GLMs by allowing smooth non-linear functions of predictors (splines, kernels) — retaining interpretability while capturing non-linearity. GAMs have become popular in environmental epidemiology (exposure-response curves) and clinical prediction (risk scores with non-linear terms).

**Rule-based explanations** extract human-readable rules from complex models: **decision tree explanations** (the tree itself, or a pruned version), **rule list explanations** (ordered if-then rules, e.g., "if age > 65 and creatinine > 1.5 then high risk"), and **decision set explanations** (unordered rules covering the feature space). These methods trade completeness for interpretability — a shallow tree may miss important interactions but is fully transparent.

**Interpretable ML** (also called **transparent ML** or **glass-box ML**) designs models to be interpretable by construction: sparse linear models (LASSO), shallow decision trees, GAMs, monotonic models (guaranteeing that higher exposure → higher risk), and physics-informed models. The goal is not post-hoc explanation but inherent interpretability — the model's structure mirrors human reasoning.

#### 38.3 XAI in epidemiology: applications and limitations

XAI methods are increasingly used in epidemiologic risk prediction (explaining why a patient was predicted high-risk), causal inference (explaining heterogeneous treatment effects from causal forests), and policy analysis (explaining which factors drive population health outcomes). SHAP values have been used to identify the most important predictors in clinical risk models; counterfactual explanations have been used to suggest modifiable risk factors; and concept-based explanations have been used to translate statistical models into clinically meaningful insights.

The limitations are substantial: XAI explanations are **model-specific** (SHAP values for one model may not transfer to another), **local** (they explain individual predictions, not global causal effects), and **associational** (they explain the model's associations, not causal relationships). An explanation of a predictive model is not an explanation of causation — a feature may be important for prediction because it proxies for a confounder, not because it causes the outcome. XAI methods must be interpreted with the same causal caution as the models they explain.

#### 38.4 A worked XAI example: explaining a clinical risk model

Consider a gradient-boosting model predicting 5-year cardiovascular risk from EHR data. SHAP analysis reveals that age, systolic blood pressure, and LDL cholesterol dominate predictions — but also that **zip code** has substantial SHAP importance, likely proxying for socioeconomic status, healthcare access, and environmental exposures. This is a classic XAI finding: the model has learned a social determinant through a geographic proxy. The SHAP values quantify this contribution, but they do not tell us whether zip code *causes* cardiovascular risk or merely correlates with it — the explanation is associational, and the causal interpretation requires the epidemiologic methods of Parts 005–006. A counterfactual explanation might show that a patient could reduce predicted risk by moving to a different zip code — technically true for the model, but clinically meaningless and potentially discriminatory. This illustrates why XAI must be paired with causal reasoning: explanations describe the model's behaviour, not the world's causal structure.

### 39. MODEL CLASSES IN EPIDEMIOLOGY

Epidemiologic data require models that respect the data structure: counts need Poisson/negative binomial; binary outcomes need logistic; time-to-event needs survival models; clustered data need mixed models or GEE; ordinal outcomes need ordinal models; correlated repeated measures need longitudinal models. This section catalogues the model classes and their epidemiologic applications.

#### 39.1 Regression models for epidemiologic data

**Linear regression** models continuous outcomes as a linear function of predictors; **logistic regression** models binary outcomes via the logit link; **Poisson regression** models counts via the log link; **negative binomial regression** extends Poisson to handle overdispersion (variance > mean); **zero-inflated models** handle excess zeros (e.g., healthcare utilisation). **Generalised estimating equations (GEE)** extend GLMs to clustered/longitudinal data by modelling the marginal mean and specifying a working correlation structure — they are robust to misspecification of the correlation structure and provide population-averaged effects. **Generalised linear mixed models (GLMMs)** and **linear mixed models (LMMs)** model cluster-specific effects via random effects — they provide cluster-specific (conditional) effects and are more efficient when the random-effects structure is correct.

**Random effects vs fixed effects**: fixed effects are parameters of interest estimated directly; random effects are nuisance parameters modelling the distribution of cluster-level variation. **Random intercepts** allow each cluster its own baseline; **random slopes** allow the effect of a predictor to vary across clusters; **random coefficients** generalise to multiple varying slopes. **Variance components** decompose the total variance into within-cluster and between-cluster components; **intraclass correlation (ICC)** is the proportion of total variance due to clustering — ICC = σ²_between / (σ²_between + σ²_within). ICC determines the **design effect** DEFF = 1 + (m−1)·ICC, which inflates the required sample size for clustered data — the same formula as in cluster RCTs, applied to observational clustered data.

**Hierarchical/multilevel models** explicitly model the nesting structure (patients within clinics within regions) via multiple levels of random effects — the standard for multilevel epidemiologic data. **Crossed random effects** handle non-hierarchical clustering (patients seen by multiple doctors).

#### 39.2 Survival models: parametric, semiparametric, and flexible

**Cox proportional hazards (PH)** is the semiparametric standard: the hazard h(t|X) = h₀(t)·exp(Xβ) — the baseline hazard h₀(t) is unspecified (semiparametric), and the covariate effects β are estimated by partial likelihood. Cox PH assumes proportional hazards (the hazard ratio is constant over time) — testable via Schoenfeld residuals and log-log plots. When PH is violated, **time-varying coefficients** or **stratified Cox** (stratifying on the violating variable) are used.

**Parametric survival models** specify the baseline hazard distribution: **Weibull** (h(t) = λγt^(γ−1), flexible monotone hazard), **exponential** (constant hazard, γ=1), **Gompertz** (h(t) = λe^(γt), increasing hazard — used for adult mortality), **log-logistic** and **log-normal** (accelerated failure time models where log-time is linear in covariates), **piecewise exponential** (constant hazard within intervals — flexible, no smoothness assumption). Parametric models are more efficient than Cox when the distributional assumption is correct, and they permit extrapolation beyond the observed follow-up (crucial for cost-effectiveness and lifetime risk estimation).

**Flexible parametric survival models (Royston-Parmar)** model the log cumulative hazard as a restricted cubic spline in time: log H(t|X) = s(log t; γ) + Xβ. This provides the flexibility of non-parametric estimation with the smoothness and extrapolation of parametric models — the modern standard for survival analysis when PH is questionable. Royston-Parmar models can accommodate time-varying effects by interacting covariates with the spline basis.

**Accelerated failure time (AFT) models** model log-time as a linear function of covariates: log T = Xβ + σε — covariates accelerate or decelerate time to event. AFT models have a direct interpretation (time ratios) and accommodate non-PH naturally. **Proportional odds (PO) models** (ordinal logistic regression) model cumulative probabilities for ordinal outcomes — the proportional-odds assumption parallels PH. **Multinomial logit** models nominal outcomes with K−1 sets of coefficients; **ordinal probit** uses a probit link for ordinal outcomes; **conditional logit** models matched case-control data by conditioning on the matched sets.

**Competing risks** occur when individuals can experience multiple mutually exclusive events (e.g., death from cancer vs. death from cardiovascular disease); standard survival methods that censor competing events are biased — **cause-specific hazard models** and **cumulative incidence functions** are the correct approaches.

#### 39.3 Longitudinal and repeated-measures models

**Longitudinal data** (repeated measurements on the same individuals) require models that account for within-person correlation: LMMs with random intercepts/slopes, GEE with appropriate working correlation, and generalised linear mixed models for non-Gaussian outcomes. **Joint models** combine longitudinal and survival data — modelling the longitudinal trajectory and its association with the hazard of an event — used when the longitudinal outcome is a time-varying confounder or mediator (e.g., CD4 count and AIDS progression). **Latent growth models** model individual trajectories as random effects on intercept and slope — useful for studying developmental trajectories and treatment effects on change over time.

#### 39.4 Model selection and validation

Model selection balances fit and parsimony: **AIC/BIC** for likelihood-based models, **cross-validation** for prediction, **calibration plots** and **discrimination** (AUC, C-statistic) for risk models. **Internal validation** (bootstrap, cross-validation) estimates optimism; **external validation** on independent data assesses transportability. **Net benefit** and **decision curve analysis** evaluate clinical utility beyond discrimination — a model with high AUC but poor calibration or net benefit may not improve decisions.

#### 39.5 Model diagnostics and assumption checking

Every model class has diagnostic checks that must be performed: **residual plots** for linear models (heteroscedasticity, non-linearity, outliers); **calibration plots** for risk models (predicted vs. observed across deciles — the Hosmer-Lemeshow test is a formal check but has known limitations); **Schoenfeld residuals** for Cox PH (testing the proportional hazards assumption); **Martingale residuals** for survival models (checking functional form); **ICC estimates** for clustered data (informing design-effect calculations); and **overdispersion tests** for Poisson models (variance/mean ratio, Pearson chi-square). Violations of assumptions do not invalidate the analysis but require either model modification (transformation, robust variance, different link function) or explicit acknowledgment of the limitation.

**Missing data** is a pervasive problem: **complete-case analysis** is unbiased only under missing completely at random (MCAR); **multiple imputation** (MICE — multivariate imputation by chained equations) is the standard for missing at random (MAR); **inverse probability weighting** for missingness handles non-ignorable missingness under assumptions; **full-information maximum likelihood** for longitudinal data uses all available data under MAR. The choice of method depends on the missingness mechanism, which is itself untestable — sensitivity analyses (pattern-mixture models, selection models) assess robustness to non-ignorable missingness.

#### 39.6 Bayesian hierarchical models

**Bayesian hierarchical models** provide a unified framework for multilevel data, partial pooling, and uncertainty quantification. They specify priors for all parameters (including variance components and random effects), compute posteriors via Markov chain Monte Carlo (MCMC) or variational inference, and propagate uncertainty through all levels. Hierarchical models naturally handle sparse data (borrowing strength across groups), complex dependence structures (crossed random effects, spatial correlation), and prior information (informative priors from historical data or expert knowledge). They are increasingly used in epidemiology for small-area estimation, disease mapping, and adaptive trials — but they require careful prior specification and convergence diagnostics (R-hat, effective sample size, trace plots).

#### 39.7 Mediation, interaction and effect decomposition

**Mediation analysis** decomposes a total treatment effect into direct and indirect (mediated) pathways: the exposure affects a mediator, which affects the outcome; the direct effect is the exposure's effect on the outcome not through the mediator. The **natural direct and indirect effects** (Pearl's framework) require sequential ignorability — no unmeasured confounding of the exposure-mediator, mediator-outcome, and exposure-outcome relationships. Mediation methods include the product-of-coefficients approach, the difference method, and causal mediation analysis via counterfactuals. Epidemiologic applications include decomposing the effect of socioeconomic status on health through health behaviours, or the effect of air pollution on mortality through inflammation.

**Interaction (effect modification)** occurs when the treatment effect varies across levels of a third variable — the effect of exposure on outcome differs between subgroups. Interaction is distinct from confounding (which is a distortion of the marginal effect) and from mediation (which is a causal pathway). Epidemiologists distinguish **biologic interaction** (synergism — two exposures together produce more than the sum of their parts) from **statistical interaction** (non-additivity on a chosen scale). The choice of scale (risk difference, risk ratio, odds ratio) affects whether interaction is present — a well-known ambiguity. **Marginal structural interaction models** extend MSMs to estimate effect modification in longitudinal settings.

#### 39.8 Measurement error and misclassification

**Measurement error** in exposure or outcome biases effect estimates toward the null (for classical, non-differential error) or in unpredictable directions (for differential error). **Regression dilution bias** attenuates continuous exposure-outcome associations; **Berkson error** (error in the assigned value) does not bias the slope but reduces precision. **Instrumental variables** can correct for measurement error in the exposure — the IV is correlated with the true exposure but not the measurement error.

**Outcome misclassification** in disease registries and surveillance systems biases incidence and association estimates: **non-differential misclassification** (sensitivity/specificity equal across exposure groups) biases toward the null; **differential misclassification** (detection differs by exposure — e.g., exposed individuals more likely to be screened) can bias in either direction. **Exposure misclassification** in case-control studies (recall bias) is a special case of differential misclassification. Validation studies using a gold standard quantify sensitivity and specificity, enabling correction via probabilistic bias analysis or quantitative bias analysis.

**Quantitative bias analysis** (also called probabilistic bias analysis or Monte Carlo sensitivity analysis) propagates uncertainty about bias parameters (sensitivity, specificity, confounding strength) through the analysis to produce bias-adjusted estimates with intervals that reflect both random and systematic uncertainty — the modern standard for sensitivity analysis in observational epidemiology.

#### 39.9 Double/debiased machine learning and targeted learning

**Double/debiased machine learning (DML)** combines flexible ML nuisance estimation with orthogonal (Neyman-orthogonal) score functions to achieve root-n inference for low-dimensional causal parameters despite high-dimensional nuisance functions. The procedure: (1) estimate nuisance functions (propensity score, outcome regression) using ML with cross-fitting (splitting data to avoid overfitting bias); (2) construct orthogonal scores that are insensitive to nuisance estimation error; (3) estimate the causal parameter from the orthogonal scores. DML is the modern standard for causal inference with high-dimensional covariates — it allows the analyst to use gradient boosting or neural networks for nuisance estimation without sacrificing valid inference for the treatment effect.

**Targeted learning** is the broader framework: specify a statistical model, define the target parameter (e.g., ATE, CATE), construct a one-step or TMLE estimator that is asymptotically efficient and doubly robust, and use cross-validation for nuisance estimation. TMLE (detailed above) is the most common targeted learner. The framework unifies causal inference, prediction, and semiparametric efficiency theory.

#### 39.10 Causal discovery and structure learning

**Causal discovery** aims to learn the causal DAG from observational data, not just adjust for confounding. Methods include **constraint-based** (PC algorithm — tests conditional independencies to identify the DAG up to Markov equivalence), **score-based** (GES — searches for the DAG maximising a penalised likelihood), and **functional** (LiNGAM — exploits non-Gaussianity to identify directionality). Causal discovery is appealing because it could automate confounder selection, but it requires strong assumptions (faithfulness, causal sufficiency — no unmeasured confounding) that are rarely satisfied in epidemiologic data, and the learned DAGs are often ambiguous (Markov equivalence classes). In practice, causal discovery is used for hypothesis generation and sensitivity analysis, not definitive causal inference.

#### 39.11 Ensemble methods and stacking

**Ensemble methods** combine multiple models to improve prediction: **bagging** (bootstrap aggregating — random forests), **boosting** (sequential models correcting prior errors — gradient boosting, XGBoost, LightGBM, CatBoost), and **stacking** (combining model predictions via a meta-model). **Super Learner** is the epidemiologic standard for ensemble prediction — it uses cross-validation to select or weight candidate learners, providing a prediction that is asymptotically as good as the best candidate. Ensembles are powerful predictors but are typically black boxes — XAI methods (Part 006) are needed to explain them. For causal inference, ensembles are used for nuisance estimation (propensity scores, outcome regressions) in DR and DML methods — where prediction accuracy matters more than interpretability.

**XGBoost, LightGBM and CatBoost** are the dominant gradient-boosting implementations: XGBoost uses second-order gradients and regularisation; LightGBM uses histogram-based splitting and leaf-wise growth for speed; CatBoost handles categorical features natively and reduces prediction shift. They dominate tabular-data prediction tasks — including epidemiologic risk prediction — but require careful tuning (learning rate, depth, regularisation) and are prone to overfitting without cross-validation.

#### 39.12 Spatial, network and multistate models

**Spatial epidemiology** models disease patterns across geographic space: **spatial regression** (simultaneous autoregressive, conditional autoregressive models) accounts for spatial autocorrelation — nearby areas have similar disease rates due to shared exposures; **geostatistical models** (kriging) interpolate disease risk to unsampled locations; **spatial scan statistics** (SaTScan) detect disease clusters; **spatially varying coefficient models** allow exposure effects to vary geographically. Spatial methods are essential for environmental epidemiology (air pollution, water quality), disease mapping (small-area estimation), and outbreak detection.

**Network epidemiology** models disease transmission through contact networks: **exponential random graph models (ERGMs)** model network structure; **agent-based models** simulate individual-level transmission dynamics; **network autocorrelation** measures whether connected individuals have similar outcomes. Network methods are crucial for infectious disease epidemiology (who to vaccinate, how to interrupt transmission) and for social epidemiology (how social networks shape health behaviours).

**Multistate models** extend survival analysis to multiple states (e.g., healthy → diseased → recovered → dead) with transitions between states. **Markov multistate models** assume the transition hazards depend only on the current state; **semi-Markov models** allow dependence on time-in-state; **illness-death models** are a special case for chronic diseases with an absorbing death state. Multistate models are used for disease progression (cancer staging), treatment sequences (HIV care cascade), and recurrent events.

### 40. SYNTHESIS: THE MODERN EPIDEMIOLOGIC TOOLKIT

The methods in Parts 005–006 represent the maturation of epidemiology from a discipline of counting to a discipline of causal inference under explicit assumptions. The design taxonomy (Part 005) determines what causal questions can be answered; the analysis methods (Part 006) determine how confounding, heterogeneity, and complexity are handled; the explanation methods determine whether the results can be understood and acted upon.

The common thread is **explicitness**: every method requires assumptions to be stated, tested, and sensitivity-analysed. Randomisation eliminates confounding by design but cannot eliminate all biases; observational methods adjust for measured confounding but cannot eliminate unmeasured confounding; causal ML methods capture heterogeneity but require careful validation; XAI methods explain predictions but not causation. The epidemiologist's task is not to find the "right" method but to choose the method whose assumptions are most defensible for the question at hand, and to report the assumptions and their violations transparently.

#### Table 40.1: Causal inference methods — comparison

| Method | Confounding control | Heterogeneity | Key assumption | Best for |
|--------|--------------------|---------------|----------------|----------|
| Propensity matching | Measured confounders | No | Positivity, no unmeasured confounding | ATE in matched population |
| IPW | Measured confounders | No | Positivity, no unmeasured confounding | ATE in total population |
| Stratification | Measured confounders | Across strata | Positivity | Simple, transparent adjustment |
| AIPW | Measured confounders (doubly robust) | No | Either outcome or PS model correct | Robust ATE estimation |
| TMLE | Measured confounders (doubly robust) | No | Either outcome or PS model correct | Efficient, bounded DR estimation |
| Causal forests | Measured confounders | Yes (CATE) | Unconfoundedness, overlap | Heterogeneous treatment effects |
| T/S/X/R-learners | Measured confounders | Yes | Unconfoundedness | CATE estimation variants |
| IV/MR | Unmeasured confounders | No | Exclusion restriction, relevance | When unmeasured confounding suspected |
| Negative controls | Detect residual bias | No | Negative controls truly null | Bias detection and calibration |
| Falsification endpoints | Internal validation | No | Methods should produce null | Method validation |
| E-values | Sensitivity to unmeasured confounding | No | None (sensitivity analysis) | Robustness assessment |

#### Table 40.2: Model classes — comparison

| Model class | Outcome type | Correlation structure | Key feature | Epidemiologic application |
|-------------|-------------|----------------------|-------------|--------------------------|
| Linear regression | Continuous | Independent | Gaussian errors | Biomarker levels, continuous outcomes |
| Logistic regression | Binary | Independent | Logit link | Disease risk, case-control |
| Poisson/NegBin | Counts | Independent | Log link, overdispersion | Incidence rates, utilisation |
| GEE | Any GLM | Working correlation | Population-averaged | Clustered/longitudinal data |
| LMM/GLMM | Continuous/binary | Random effects | Cluster-specific | Nested data, repeated measures |
| Cox PH | Time-to-event | Independent | Semiparametric, PH assumption | Survival analysis |
| Parametric survival | Time-to-event | Independent | Specified baseline hazard | Extrapolation, cost-effectiveness |
| Royston-Parmar | Time-to-event | Independent | Flexible spline baseline | Non-PH, smooth hazard |
| AFT | Time-to-event | Independent | Log-time linear | Time ratios, non-PH |
| Ordinal/multinomial | Ordinal/nominal | Independent | Cumulative/softmax | Disease severity, categories |
| Joint models | Longitudinal + survival | Shared random effects | Trajectory + hazard | Time-varying confounding |
| Causal forests | Any | Tree-based | CATE estimation | Heterogeneous treatment effects |

#### Table 40.3: XAI methods — comparison

| Method | Type | Scope | Output | Best for |
|--------|------|-------|--------|----------|
| SHAP | Post-hoc, model-agnostic | Local + global | Feature attributions | Feature importance, individual explanations |
| LIME | Post-hoc, model-agnostic | Local | Linear approximation | Fast local explanations |
| PDP | Post-hoc, model-agnostic | Global | Marginal feature effect | Average feature effects |
| ICE | Post-hoc, model-agnostic | Individual | Prediction vs feature | Heterogeneity detection |
| ALE | Post-hoc, model-agnostic | Global | Accumulated local effects | Correlated features |
| Surrogate models | Post-hoc | Global | Interpretable approximation | Global transparency |
| Counterfactual | Post-hoc | Local | Minimal feature changes | "What would change the outcome?" |
| Contrastive | Post-hoc | Local | Difference from reference | "Why different from similar cases?" |
| Prototype | Post-hoc | Global | Representative examples | Typical case identification |
| Concept-based | Post-hoc | Global | Human concepts | Clinical translation |
| Linear/GLM | Ante-hoc | Global | Coefficients | Interpretable prediction |
| GAM | Ante-hoc | Global | Smooth functions | Non-linear interpretable prediction |
| Decision trees/rules | Ante-hoc | Global | Rules | Transparent classification |

### 41. UNRESOLVED QUESTIONS AND FRONTIER DIRECTIONS

The methods catalogued in Parts 005–006 are powerful but not omnipotent. Several frontier questions remain open:

**Unmeasured confounding** remains the central threat to observational causal inference. Negative controls, E-values, and sensitivity analyses quantify but cannot eliminate it. The only definitive solution is randomisation — which is why the push toward pragmatic trials, registry-based randomised trials, and N-of-1 trials is so important. Until randomisation is feasible for more questions, causal inference will remain provisional.

**Heterogeneous treatment effects** are increasingly estimable (causal forests, DML) but translating them into clinical practice requires that the heterogeneity be **actionable** — that clinicians can identify which patients benefit from which treatments using measurable characteristics. Most estimated heterogeneity may be noise or non-actionable; distinguishing real, actionable heterogeneity from statistical artefact is an open problem.

**Explainability vs. causality** is an unresolved tension. XAI methods explain what models predict, not what causes outcomes. A model may be perfectly explainable yet causally misleading (if it relies on proxies), or causally valid yet opaque (if it uses complex interactions). The integration of causal inference and explainable AI — explaining *causal* effects rather than *predictive* associations — is a frontier direction.

**Generalisation across populations** remains challenging. Models trained in one population (e.g., European ancestry, high-income settings) may not transport to others due to different confounding structures, effect modifiers, and measurement properties. **Transportability** methods (extending causal inference to new populations) and **domain adaptation** (transferring predictive models) are active research areas.

**Real-world data quality** is a persistent constraint. EHRs, claims data, and registries have missing data, measurement error, coding inconsistencies, and selection biases that no amount of statistical sophistication can fully correct. The quality of causal inference is ultimately bounded by the quality of the data.

**The replication crisis in epidemiology** — high-profile findings that fail to replicate (e.g., vitamin D and cancer, certain dietary associations) — has led to calls for pre-registration, larger samples, and more rigorous methods. The methods in this treatise (negative controls, falsification endpoints, E-values, DML) are responses to this crisis, but they cannot substitute for scientific humility: most epidemiologic findings are provisional, and the strength of evidence should be communicated accordingly.

---

## CLOSING NOTE ON PART 006

This installment completed the deepening of epidemiologic methods: propensity score machinery in depth (estimation, matching, stratification, IPW/stabilised IPW/trimming/calipers/overlap weights, doubly robust AIPW/TMLE, causal forests and heterogeneous treatment effects, negative controls and falsification endpoints, E-values); explainable AI (SHAP, LIME, PDP/ICE/ALE, surrogate models, counterfactual/contrastive/prototype/concept-based explanations, rule-based and interpretable ML); model classes (GLM/GAM, GEE/GLMM/LMM with variance components and ICC/design effects, parametric/semiparametric/flexible survival models including Cox PH, Weibull/Gompertz/exponential/log-logistic/log-normal/piecewise exponential, Royston-Parmar splines, AFT/PH/PO models, competing risks, longitudinal/joint models, model selection and validation); and the synthesis of the modern epidemiologic toolkit. Together with Parts 001–005, this treatise establishes epidemiology as a unified scientific discipline: a method of measuring, comparing, inferring, and acting on population health data — with its own history, its own logic of evidence, and its own unresolved challenges.
