---
domain_id: STAT-28-111
title: Reference Encyclopedia C — Statistical Models and Statistical Estimators
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p28-30
keywords: [encyclopedia, statistical models, regression models, GLM, mixed models, survival models, Bayesian models, estimators, ridge, lasso, Stein, empirical Bayes, UMVUE]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/28_REFERENCE_ENCYCLOPEDIAS/ENCYC_C_MODELS_ESTIMATORS/CH111_ENCYCLOPEDIA_MODELS_ESTIMATORS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Reference Encyclopedia C — Statistical Models and Statistical Estimators

## Abstract

This chapter catalogs statistical *models* — families of distributions indexed by parameters, each with structure, likelihood, assumptions, and failure modes — and *estimators* — the functions that map data to parameter estimates. A model specifies the data-generating process; an estimator is the computational rule applied within it. The two encyclopedias are complementary: Part VI develops estimation theory for models; here each model entry records its canonical reference, standard identifiability conditions, and the estimators typically paired with it.

## Keywords

Linear model, GLM, mixed-effects model, Cox model, hierarchical model, Gaussian process, Dirichlet process, estimator, UMVUE, BLUE, ridge, lasso, M-estimator, empirical Bayes.

## 1. Regression and Linear-Model Families

**Entry 1.1 — Linear regression model.** y = Xβ + ε, ε ~ N(0, σ²I) classically; OLS estimator β̂ = (XᵀX)⁻¹Xᵀy is BLUE under Gauss–Markov (uncorrelated, homoskedastic, mean-zero errors) and MLE under normality. Diagnostics: residual plots, VIF for collinearity, Cook's distance. Canonical references: Seber & Lee (2003); Draper & Smith (1998).

**Entry 1.2 — Generalized linear models (GLM).** Nelder & Wedderburn (1972): y ~ exponential family with canonical link; components — random component (distribution), systematic component (η = Xβ linear predictor), link function g with g(μ) = η. Instances: logistic regression (binomial, logit link; Cox 1958), Poisson regression, gamma regression, inverse-Gaussian. IRLS algorithm for fitting. Canonical references: McCullagh & Nelder (1989); Agresti (2015).

**Entry 1.3 — Generalized additive models (GAM) and semiparametric regression.** Hastie & Tibshirani (1986): replace linear predictor Xβ with sum of smooth functions Σfⱼ(xⱼ); backfitting algorithm; mgcv implementation (Wood 2017) with penalized splines and REML smoothing-parameter selection. Local polynomial regression (Fan & Gijbels 1996) and kernel regression (Nadaraya 1964; Watson 1964) are the pointwise predecessors. Canonical references: Wood (2017); Fan & Gijbels (1996).

**Entry 1.4 — Quantile, expectile, and distributional regression.** Quantile regression (Koenker & Bassett 1978) estimates conditional quantiles via asymmetric absolute loss — robust to outliers and heteroskedasticity; expectile regression (Newey & Powell 1987) the asymmetric-squared analogue; distributional regression/GAMLSS (Rigby & Stasinopoulos 2005) models all distribution parameters as functions of covariates. Canonical references: Koenker (2005); Kneib & Fahrmeir (2007).

**Entry 1.5 — Mixed-effects and hierarchical linear models.** yᵢⱼ = xᵢⱼᵀβ + zᵢⱼᵀbᵢ + εᵢⱼ with random effects bᵢ ~ N(0,G); Laird & Ware (1982) unified the formulation; estimation by ML/REML, PQL (Breslow & Clayton 1993), Laplace/adaptive Gauss–Hermite (Liu & Pierce 1994), or INLA (Rue, Martino & Chopin 2009). Variance components and BLUPs are the inferential products. Canonical references: Laird & Ware (1982); Pinheiro & Bates (2000).

**Entry 1.6 — Multivariate regression and MANOVA.** Y = XB + E with rows of E iid N_p(0,Σ); OLS row-wise = GLS; Wilks' Λ, Pillai's trace, Hotelling–Lawley trace, Roy's largest root for testing B; Box's M for covariance equality. Canonical references: Muirhead (1982); Timm (2002).

## 2. Categorical, Count, and Event-History Models

**Entry 2.1 — Logistic and probit regression.** Binary outcome with P(Y=1|x) = logistic(xᵀβ) or Φ(xᵀβ); logit is the canonical GLM link; odds ratios e^βⱼ interpret effects; conditional logistic regression for matched case-control (Cox 1972 logistic model for matched data). Extensions: complementary log-log for asymmetric binary data. Canonical references: Hosmer, Lemeshow & Sturdivant (2013); Agresti (2013).

**Entry 2.2 — Ordinal and multinomial models.** Proportional-odds cumulative logit (McCullagh 1980); partial proportional odds; adjacent-categories and continuation-ratio models; multinomial logit (Begg & Gray 1984) and conditional logit; mixed logit for panel/choice data. Canonical reference: Agresti (2010).

**Entry 2.3 — Count-data models.** Poisson regression (log link); negative binomial for overdispersion (variance μ + μ²/k); zero-inflated Poisson/NB (Lambert 1992) and hurdle models (Mullahy 1986); Conway–Maxwell–Poisson (Shmueli et al. 2005) for underdispersion; generalized Poisson; Tweedie family for continuous-with-mass-at-zero; beta-binomial for clustered proportions. Diagnostics: overdispersion tests, Vuong test for non-nested models. Canonical references: Hilbe, *Negative Binomial Regression* (2011); Cameron & Trivedi (2013).

**Entry 2.4 — Cox proportional hazards model.** h(t|x) = h₀(t)exp(xᵀβ): semiparametric — baseline hazard unspecified, estimated by Breslow/Efron partial likelihood (Cox 1972/1975). Partial likelihood drops baseline nuisance; ties handled by Efron's method; Schoenfeld residuals test PH assumption; time-dependent covariates and strata extend it. Alternatives: AFT models (Kalbfleisch & Prentice 2002), parametric PH (Weibull), accelerated failure time, and fully parametric survival models. Canonical references: Cox & Oakes (1984); Collett (2015).

**Entry 2.5 — Competing risks, multi-state, and recurrent-event models.** Cause-specific hazards and cumulative incidence functions (Fine & Gray 1997 subdistribution hazard model); multi-state Markov models (Andersen & Keiding 2002); recurrent-event models with Anderson–Gill (1982) and Prentice–Williams–Peterson formulations; joint longitudinal–survival models (Wulfsohn & Tsiatis 1997; Rizopoulos 2012). Canonical references: Putter, Fiocco & Geskus (2007).

**Entry 2.6 — Frailty and cure models.** Shared frailty: random effect inducing within-cluster dependence in survival (Vaupel, Manton & Stallard 1979); gamma/log-normal frailty; cure-fraction models for populations where some subjects never experience the event (mixture cure models, Farewell 1982; promotion-time cure models). Canonical reference: Duchateau & Janssen (2008).

## 3. Bayesian, Hierarchical, and Nonparametric Models

**Entry 3.1 — Bayesian hierarchical models.** Parameters θ = (θ₁,…,θₖ) with prior π(θ) and likelihood L(θ;x); posterior π(θ|x) ∝ L(θ;x)π(θ); hierarchical models place hyperpriors on group-level parameters producing partial pooling (Gelman et al. 2013). Noninformative/reference priors (Jeffreys 1946; Bernardo 1979; Berger & Bernardo 1992), empirical Bayes (Robbins 1951; Efron & Morris 1973), and robust Bayes (Berger 1994) handle prior specification. Canonical references: Gelman et al. (2013); Bernardo & Smith (2009).

**Entry 3.2 — Bayesian model averaging and stacking.** BMA averages predictions over models weighted by marginal likelihood (Hoeting et al. 1999); Bayesian stacking (Yao, Vehtari, Simpson & Gelman 2018) weights models by predictive performance; Occam's razor emerges from marginal-likelihood Occam factors. Canonical references: Hoeting, Madigan, Raftery & Volinsky (1999, *Stat. Sci.*).

**Entry 3.3 — Gaussian process models.** f ~ GP(m, k): prior over functions with mean and covariance kernel; posterior is analytic for Gaussian likelihood; universal approximator and Bayesian nonparametric regression (Rasmussen & Williams 2006). Extensions: sparse/variational GPs, deep GPs, GP state-space models, GP classification via Laplace/EP. Canonical references: Rasmussen & Williams (2006); Rasmussen & Williams is the standard monograph.

**Entry 3.4 — Dirichlet process and Bayesian nonparametric priors.** Ferguson (1973/1974): DP(α, H₀) is a prior over distributions; Chinese restaurant process representation (Blackwell & MacQueen 1973) gives cluster assignments; stick-breaking construction (Sethuraman 1994); Pitman–Yor process generalization. Applications: clustering, density estimation, mixture modeling with unknown number of components. Canonical references: Hjort, Holmes & Müller (2010); Ghosal & van der Vaart (2017).

**Entry 3.5 — Tree ensembles and additive models.** Bayesian additive regression trees — BART (Chipman, George & McCulloch 2010): sum of regression trees with regularizing prior; random forests (Breiman 2001): bagged decorrelated trees; gradient boosting (Friedman 2001; Friedman, Hastie & Tibshirani 2000): sequential weak learners; these are the workhorse predictive models of applied machine learning (Part XV). Canonical references: Hastie, Tibshirani & Friedman (2009); Chipman et al. (2010, *Annals of Applied Statistics*).

**Entry 3.6 — Latent-variable and graphical models.** Factor analysis and item-response models; latent class analysis (Lazarsfeld 1950); structural equation models (Jöreskog 1970s); hidden Markov models (Baum & Petrie 1966; Rabiner 1989); Markov random fields (Kinderman & Snell 1980) and conditional autoregressive models (Besag 1974); graphical models — Bayesian networks (Pearl 1988) and Markov networks. Canonical references: Bollen, *Structural Equations with Latent Variables* (1989); Lauritzen, *Graphical Models* (1996).

## 4. Time-Series, Spatial, Point-Process, and Specialized Models

**Entry 4.1 — Time-series models.** ARMA/ARIMA family (Box & Jenkins 1970): AR(p) autoregression, MA(q) moving average, ARMA(p,q) combination; seasonal SARIMA; ARIMAX with exogenous regressors; state-space/Kalman models (Harvey 1989) unifying trends and seasonality; VAR/VECM for multivariate systems (Sims 1980; Johansen 1991); GARCH/stochastic-volatility for heteroskedasticity (Engle 1982; Harvey, Ruiz & Shephard 1994); long-memory ARFIMA/FARIMA; regime-switching and nonlinear models (TAR, Markov-switching Hamilton 1989); functional and high-frequency time series; deep probabilistic forecasters (DeepAR Salinas et al. 2020; Temporal Fusion Transformer Lim et al. 2021) — an [EMERGING] frontier treated in Part XXX. Canonical references: Box et al. (2015); Hamilton (1994); Hyndman & Athanasopoulos (2018).

**Entry 4.2 — Spatial and geostatistical models.** Gaussian random field (kriging) model: Z(s) = μ(s) + ε(s) with covariance from variogram (Matheron 1963); intrinsic and universal kriging; multivariate cokriging; lattice models — CAR (Besag 1974), BYM disease-mapping model, Leroux CAR, simultaneous autoregression; SPDE/GMRF representations enabling INLA computation (Lindgren, Rue & Lindström 2011); point-process models — Poisson, Cox, Neyman–Scott, Hawkes self-exciting processes (Hawkes 1971; Daley & Vere-Jones 2003). Canonical references: Cressie (1993); Rue & Held (2005); Baddeley et al. (2008).

**Entry 4.3 — Network and relational models.** Erdos–Rényi random graphs; configuration model; stochastic blockmodels (Holland, Laskey & Leinhardt 1983); exponential random graph models (Frank & Strauss 1986; Wasserman & Pattison 1996); latent space models (Hoff, Raftery & Handcock 2002); temporal/dynamic network models (Snijders, Koskinen & Schweinberger 2010); relational event models (Butts 2008). Canonical references: Kolaczyk (2009); Block, Baseball & Social Networks literature; see Part XIII.

**Entry 4.4 — Reliability and extreme-value models.** Parametric lifetime families — exponential, Weibull, lognormal, gamma, generalized extreme value, generalized Pareto; accelerated failure time models; proportional hazards with parametric baselines; extreme-value models for block maxima and peaks-over-threshold (Coles 2001); spatial extremes (max-stable processes, Brown-Resnick). Canonical references: Lawless (2011); Coles (2001); Embrechts, Klüppelberg & Mikosch (1997).

**Entry 4.5 — Latent-trait, item-response, and psychometric models.** Classical test theory (true score = observed − error); item response theory — Rasch model, 2PL, 3PL, graded response (Samejima 1969); factor-analytic and SEM measurement models; mixture IRT for differential item functioning. Canonical references: Embretson & Reise (2000); Bollen (1989).

**Entry 4.6 — Specialized frontier model classes.** Matrix/tensor factorization models; topic models (LDA Blei, Ng & Jordan 2003); hidden Markov and state-space models for sequential data; copula models separating marginals from dependence (Sklar 1959; Nelsen 2006); vine copulas (Bedford & Cooke 2001); distributional/energy-based models; normalizing flows (Rezende & Mohamed 2015); diffusion models [EMERGING]; foundation-model-based statistical pipelines [EMERGING]. Canonical references: Blei, Ng & Jordan (2003); Nelsen (2006); Papamakarios et al. (2021) for flows.

## 6. Estimator Catalogue

**Entry 4.1 — Classical efficiency benchmarks.** BLUE (Gauss–Markov; best linear unbiased), UMVUE (Rao–Blackwell + Lehmann–Scheffé via complete sufficient statistics), MLE (asymptotically efficient under regularity), admissibility (an estimator is admissible if no other estimator dominates it everywhere under the loss). Stein's paradox shows sample mean inadmissible for p≥3 normal means. Canonical references: Lehmann & Casella (1998); Lehmann & Romano (2005).

**Entry 4.2 — Robust estimators.** Location: median, trimmed mean, Hodges–Lehmann estimator, Huber M-estimator, Tukey biweight, median-of-means (Nemirovsky et al. 1983; Lugosi & Mendelson 2019), Catoni's estimator (2012). Scale: MAD, Qn, Sn, τ estimators (Rousseeuw & Croux 1993). Regression: LTS (Rousseeuw 1984), S-estimators, MM-estimators (Yohai 1987), least absolute deviations, quantile regression. Multivariate: MCD (Rousseeuw & Van Driessen 1999), MVE, Tyler's M-estimator (1987), spatial-sign covariance, robust PCA (Hubert, Rousseeuw & Verboven 2005). Influenced-function theory unifies their asymptotics (Hampel et al. 1986). Canonical references: Maronna, Martin & Yohai (2006); Huber & Ronchetti (2009).

**Entry 4.3 — Regularized and high-dimensional estimators.** Ridge (Hoerl & Kennard 1970), lasso (Tibshirani 1996), elastic net (Zou & Hastie 2005), adaptive lasso (Zou 2006), SCAD (Fan & Li 2001), MCP (Zhang 2010), group lasso (Yuan & Lin 2006), fused lasso (Tibshirani et al. 2005), Dantzig selector (Candès & Tao 2007), square-root lasso (Belloni, Chernozhukov & Wang 2011), SLOPE (Bogdan et al. 2015). Selection consistency under irrepresentability-type conditions; oracle inequalities under restricted eigenvalue/sparse eigenvalue assumptions. Canonical references: Buhlmann & van de Geer (2011); Wainwright (2019).

**Entry 4.4 — Bayesian and empirical-Bayes estimators.** Posterior mean/median/mode under squared/absolute/0-1 loss; Bayes estimators minimize posterior expected loss (complete class theorem, Wald 1950); empirical Bayes estimates hyperparameters from data (Robbins 1951; Efron & Morris 1973); nonparametric empirical Bayes (Kiefer–Wolfowitz NPMLE, 1956); James–Stein and positive-part estimators; hierarchical Bayes with partial pooling. Canonical references: Berger (1985); Efron & Hastie (2016).

**Entry 4.5 — Semiparametric and M-estimators.** M-estimators defined by Σψ(rᵢ)xᵢ = 0 (Huber 1964); Z-estimators for general estimating equations; GMM (Hansen 1982); semiparametric efficient estimators via influence functions and tangent spaces (Bickel, Klaassen, Ritov & Wellner 1993); augmented IPW (Robins, Rotnitzky & Zhao 1994); targeted minimum-loss estimation (van der Laan & Rubin 2006); debiased/desparsified lasso (Zhang & Zhang 2014; van de Geer et al. 2014). Canonical references: van der Vaart (1998); Tsiatis (2006).

**Entry 4.6 — Model-averaged, ensemble, and post-selection estimators.** Bayesian model averaging (Hoeting et al. 1999); stacking (Wolpert 1992; Yao et al. 2018); super learner (van der Laan, Polley & Hubbard 2007); post-selection inference (Leeb & Pötscher 2005; Berk et al. 2013; Lee et al. 2016) — valid inference after data-driven selection, an active research area (Part XXX). Canonical references: van der Laan & Rose (2011).

## 7. Comparison Axes and Failure Modes

Every model–estimator pair has four axes: (i) **assumptions** — distributional, independence, correct specification; (ii) **efficiency** — variance relative to the Cramér–Rao/semiparametric bound; (iii) **robustness** — sensitivity to outliers, heavy tails, misspecification; (iv) **computability** — closed form, convex optimization, or iterative Monte Carlo. The canonical failure modes: OLS under heteroskedasticity/autocorrelation (fix: WLS, HAC SEs — White 1980; Newey–West 1987); MLE at parameter boundaries; Cox model under non-PH (fix: time-dependent effects, stratification); GMM under weak instruments; lasso under correlated design (fix: elastic net, stability selection); bootstrap under dependence (fix: block bootstrap); Bayesian posteriors under misspecified priors (fix: robust Bayes, prior sensitivity analysis — Berger 1994). Cross-references: Part VI for estimation theory; Part XI for robustness; Part XX for high-dimensional theory.

## 8. Quick Reference: Model–Estimator Pairings

For rapid orientation, the most common model–estimator pairs are: linear regression ↔ OLS/WLS/GLS with robust sandwich SEs (White 1980; Liang & Zeger 1986); GLM ↔ IRLS with Pearson/deviance residuals; mixed models ↔ ML/REML with Laplace or AGHQ; Cox PH ↔ partial likelihood with Efron ties; count data ↔ Poisson/NB ML with robust SEs; high-dimensional regression ↔ lasso/elastic net/MCP with cross-validation; causal inference ↔ IPW/AIPW/double ML (Chernozhukov et al. 2018); time series ↔ state-space/Kalman or ARIMA ML; spatial data ↔ kriging or CAR/INLA; Bayesian models ↔ MCMC (NUTS) or variational inference; survival ↔ Cox/parametric/AFT/frailty; network data ↔ ERGM/SBM/latent space. Each pairing is a commitment to a likelihood (or estimating-equation system), an inferential paradigm, and a computational algorithm; the entries above give the canonical reference for each.

## 9. Conclusion / Synthesis

The model and estimator encyclopedias are the vocabulary layer between probability theory and applied analysis: a model names a family of data-generating processes; an estimator names a rule for extracting parameters from data. Choosing a model–estimator pair is choosing a set of assumptions — and every entry above documents which assumptions buy which guarantees.

## Cross-References

- Chapter 111 (Reference Encyclopedia C — Models and Estimators; STAT-28-111)
- Chapter 22 (Point Estimation; STAT-06-022), Chapter 29 (Linear Regression; STAT-08-029)
- Chapter 110 (Methods and Tests; STAT-28-110)

## References / Further Reading

- McCullagh, P., Nelder, J. A. (1989). *Generalized Linear Models*, 2nd ed. Chapman & Hall.
- Laird, N. M., Ware, J. H. (1982). Random-effects models for longitudinal data. *Biometrics* 38, 963–974.
- Cox, D. R. (1972). Regression models and life-tables. *JRSS-B* 34, 187–220.
- Rasmussen, C. E., Williams, C. K. I. (2006). *Gaussian Processes for Machine Learning*. MIT Press.
- Hjort, N. L., Holmes, C., Müller, P., Walker, S. G. (eds.) (2010). *Bayesian Nonparametrics*. Cambridge.
- Maronna, R. A., Martin, R. D., Yohai, V. J. (2006). *Robust Statistics: Theory and Methods*. Wiley.
- Buhlmann, P., van de Geer, S. (2011). *Statistics for High-Dimensional Data*. Springer.
- van der Laan, M. J., Rose, S. (2011). *Targeted Learning*. Springer.
- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., Rubin, D. B. (2013). *Bayesian Data Analysis*, 3rd ed. CRC.
- Hastie, T., Tibshirani, R., Friedman, J. (2009). *The Elements of Statistical Learning*, 2nd ed. Springer.
