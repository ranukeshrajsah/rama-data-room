---
domain_id: STAT-28-110
title: Reference Encyclopedia B — Statistical Methods and Statistical Tests
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p28-30
keywords: [encyclopedia, statistical methods, hypothesis tests, resampling, GMM, M-estimation, ANOVA, regression, permutation test, exact test]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/28_REFERENCE_ENCYCLOPEDIAS/ENCYC_B_METHODS_TESTS/CH110_ENCYCLOPEDIA_METHODS_TESTS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Reference Encyclopedia B — Statistical Methods and Statistical Tests

## Abstract

This chapter catalogs the canonical statistical methods and hypothesis tests that recur throughout the corpus. Each entry states what the method computes, the assumptions it requires, the canonical reference, and the chapter range where it is developed in depth. It complements the estimator catalogue in Chapter 111: here the emphasis is on *procedures* — algorithms for computing answers and tests — rather than on the estimators they produce.

## Keywords

Method of moments, maximum likelihood, least squares, GMM, M-estimation, resampling methods, hypothesis testing, ANOVA, regression analysis, permutation tests.

## 1. Core Estimation Procedures

**Entry 1.1 — Method of moments (MoM).** Pearson (1894/1900): choose as many sample moments as parameters and solve sample moments = population moments. Moment equations are often closed-form for low-order models; consistency follows from LLN, but efficiency is generally below MLE and higher-order moments are noisy. Canonical references: Pearson (1900); Casella & Berger, *Statistical Inference* (2002), §7.1.

**Entry 1.2 — Maximum likelihood estimation (MLE).** Maximize L(θ;x) = Πf(xᵢ;θ), equivalently solve the score equations ∂ℓ/∂θ = 0. Asymptotic normality √n(θ̂−θ) ⇒ N(0,I(θ)⁻¹) under regularity (Cramér 1946; Wald; see Part VI chapter on point estimation). Failure modes: boundary maxima, flat likelihoods, support depending on θ (uniform(0,θ) gives n-consistency), and non-identifiability. Canonical references: Fisher (1925); Lehmann & Casella (1998).

**Entry 1.3 — Least squares and weighted least squares.** Gauss (1809) / Legendre (1805): minimize Σ(yᵢ−xᵢᵀβ)²; BLUE under Gauss–Markov assumptions (spherical errors); WLS with known heteroskedastic weights; feasible GLS with estimated covariance (Prais–Winsten, Cochrane–Orcutt for autocorrelation). Canonical references: Seber & Lee, *Linear Regression Analysis* (2003); Greene, *Econometric Analysis*.

**Entry 1.4 — Generalized method of moments (GMM).** Hansen (1982): minimize a quadratic form in sample moments using an optimal weight matrix; nests IV/2SLS and many semiparametric estimators; requires only moment conditions, not a full likelihood. Canonical references: Hansen (1982, *Econometrica*); Hayashi, *Econometrics* (2000).

**Entry 1.5 — M-estimation.** Huber (1964/1967): minimize Σρ(rᵢ) for a robust loss ρ — Huber, Tukey biweight, absolute deviation, skipped mean. M-estimators are defined implicitly by Σψ(rᵢ)xᵢ = 0 for ψ = ρ′; asymptotic normality via influence functions; the bridge between likelihood and robustness (Part XI). Canonical references: Huber (1981, *Robust Statistics*); Maronna, Martin & Yohai (2006).

**Entry 1.6 — Minimum distance estimation.** Minimize a distance (Cramér–von Mises, Anderson–Darling, Kolmogorov) between empirical and model distributions or between sample and model moments; close relative of minimum chi-square (Pearson) estimation; robust to some misspecification. Canonical reference: Ferguson (1982).

**Entry 1.7 — Empirical likelihood.** Owen (1988/1990): nonparametric likelihood for means/parameters via constrained maximization of Πpᵢ subject to Σpᵢ = 1 and moment constraints; Wilks-type χ² limits for ratio statistics; bridges parametric and nonparametric inference (Part XI). Canonical reference: Owen, *Empirical Likelihood* (2001).

**Entry 1.8 — Composite and pseudo-likelihood.** Pairwise composite likelihood (Varin, Reid & Firth 2005) sums bivariate log-likelihoods for intractable high-dimensional models; Besag's (1974) auto-logistic/pseudo-likelihood handles spatial dependence; useful when the full likelihood is computationally or analytically intractable (spatial stats, Part XIII). Canonical references: Varin, Reid & Firth (2005, *Statistica Sinica*); Besag (1974).

**Entry 1.9 — Expectation–maximization (EM).** Dempster, Laird & Rubin (1977): iterate E-step (expected complete-data log-likelihood) and M-step (maximization); monotone likelihood ascent; handles missing data and latent variables; local maxima and slow linear convergence are the price. Canonical reference: Dempster, Laird & Rubin (1977, *JRSS-B*); McLachlan & Krishnan (2008).

**Entry 1.10 — Resampling procedures.** The bootstrap (Efron 1979; Efron & Tibshirani 1993): resample with replacement to approximate sampling distributions; variants: percentile, BCa (Efron 1987), bootstrap-t, wild bootstrap for regression (Liu 1988), cluster bootstrap, block bootstrap for dependent data (Künsch 1989; Politis & Romano 1994). Jackknife (Quenouille 1949; Tukey 1958): leave-one-out bias/variance estimation; delete-d jackknife (Wu 1986); subsampling (Politis, Romano & Wolf 1999) for nonstandard problems. Canonical references: Efron & Tibshirani (1993); Davison & Hinkley (1997).

**Entry 1.11 — Bayesian estimation and computation.** Prior × likelihood → posterior (Part VII); computation via conjugate updating, grid/Laplace approximation, importance sampling, MCMC (Metropolis–Hastings 1953/1970; Gibbs 1984), Hamiltonian Monte Carlo (Duane et al. 1987; Neal 2011), NUTS (Hoffman & Gelman 2014), and variational inference (Jordan et al. 1999). Canonical references: Gelman et al., *Bayesian Data Analysis* (2013); Robert & Casella (2004).

**Entry 1.12 — Regularized and penalized estimation.** Ridge regression (Hoerl & Kennard 1970), lasso (Tibshirani 1996), elastic net (Zou & Hastie 2005), SCAD (Fan & Li 2001), MCP (Zhang 2010), group lasso (Yuan & Lin 2006), fused lasso for ordered parameters, total-variation penalties. Penalties encode structure; tuning via CV or information criteria; the high-dimensional programme of Part XX builds on these. Canonical references: Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning* (2009).

**Entry 1.13 — Shrinkage and empirical Bayes.** Stein's paradox (Stein 1956): in dimension ≥3 the sample mean is inadmissible; James–Stein estimator (James & Stein 1961) dominates it; Efron & Morris (1975/1977) empirical-Bayes interpretation; Robbins' nonparametric empirical Bayes (1951/1964). Shrinkage trades tiny bias for large variance reduction — the statistical justification for pooling and partial pooling in hierarchical models (Part VII/Part XX). Canonical references: Efron & Morris (1977); Berger (1985).

## 2. Hypothesis Tests — Classical and Exact

**Entry 2.1 — z-test and t-test.** The one-sample and two-sample t-test (Student 1908); Welch's unequal-variance variant (Welch 1947); paired t-test on differences; the t-distribution replaces z when σ unknown. Assumes approximate normality for small n; robust to moderate violation at moderate n (central-limit protection). Canonical references: Student (1908); Welch (1947); Lehmann & Romano (2005).

**Entry 2.2 — Pearson's chi-square tests.** Pearson (1900): goodness-of-fit Σ(O−E)²/E ~ χ²_{k−1−p} and independence in contingency tables Σ(O−E)²/E ~ χ²_{(r−1)(c−1)}. Requires adequate expected cell counts (rule of thumb ≥5); Fisher's exact test is the small-sample gold standard for 2×2 tables. Canonical references: Pearson (1900); Agresti, *Categorical Data Analysis* (2010).

**Entry 2.3 — ANOVA and F-tests.** Fisher's analysis of variance decomposes total variation into treatment and residual components; the F-ratio tests equality of means under normal homoskedastic errors. Extensions: two-way/factorial ANOVA, repeated-measures ANOVA, MANOVA (multivariate), ANCOVA with covariates, random-effects ANOVA for variance components. Canonical references: Fisher (1925); Scheffé (1959); Maxwell & Delaney (2004).

**Entry 2.4 — Likelihood-ratio, Wald, and score tests.** The three asymptotic tests (Wilks 1938; Wald 1943; Rao's score test 1948): LRT compares maximized likelihoods (2(logL₁−logL₀) ~ χ²), Wald uses θ̂/SE(θ̂), score uses gradient at null. Asymptotically equivalent under regularity; differ in finite samples and under misspecification — Wald can behave badly when information is near-singular. Canonical references: Neyman & Pearson (1933); Lehmann & Romano (2005).

**Entry 2.5 — Nonparametric rank tests.** Wilcoxon signed-rank (1945) and Mann–Whitney U (1947) for location; Kruskal–Wallis (1952) for k-sample location; Friedman (1937) for randomized blocks; Mood's median test; Siegel–Tukey for scale; Kolmogorov–Smirnov (1933) for distributional equality. Distribution-free under symmetry/continuity assumptions; lose efficiency under normality but robust to outliers and non-normality (Part XI). Canonical references: Hollander, Wolfe & Chicken, *Nonparametric Statistical Methods* (2013).

**Entry 2.6 — Goodness-of-fit and diagnostic tests.** Kolmogorov–Smirnov, Cramér–von Mises, Anderson–Darling (1952) EDF tests for distributional fit; Shapiro–Wilk (1965) and Jarque–Bera (1980) for normality; Durbin–Watson (1950/51) for AR(1) residuals; Ljung–Box (1978) for residual autocorrelation; Breusch–Pagan (1979) and White (1980) for heteroskedasticity; Engle's ARCH test (1982); RESET (Ramsey 1969) for functional form; Cook's distance and DFBETAS for influence (Cook 1977). Canonical references: D'Agostino & Stephens (1986); Wooldridge (2010).

**Entry 2.7 — Tests for dependence and time-series structure.** Granger causality test (Granger 1969/1980); cointegration tests — Engle–Granger two-step (1987), Johansen (1991); unit-root tests — Dickey–Fuller (1979), augmented DF, KPSS (1992, stationarity null); variance-ratio tests (Lo & MacKinlay 1988); cross-correlation significance under HAC standard errors (Newey–West 1987). Canonical references: Hamilton, *Time Series Analysis* (1994); Hayashi (2000).

**Entry 2.8 — Permutation and randomization tests.** Fisher (1935; *Design of Experiments*, 1966): under the sharp null, labels are exchangeable, so permuting treatment labels generates the exact null distribution — assumption-light and exact at any n. Extensions: permutation t-tests, permutation ANOVA, Freedman–Lane procedures for covariates, and the modern literature connecting permutation tests to conformal prediction. Canonical references: Fisher (1966); Good, *Permutation, Parametric and Bootstrap Tests* (2005).

**Entry 2.9 — Bootstrap and Monte Carlo tests.** Bootstrap p-values and confidence intervals by resampling under a null-imposing transformation (Hall & Wilson 1991; Davison & Hinkley 1997); parametric bootstrap for complex models; Monte Carlo p-value adjustment (Davison & Hinkley 1997, §4); importance of nested bootstrap for bootstrap-CI calibration. Canonical references: Efron & Tibshirani (1993).

**Entry 2.10 — Bayesian hypothesis testing.** Bayes factors (Jeffreys 1939; Kass & Raftery 1995 scale of evidence); Savage–Dickey density ratio for nested models; posterior model probabilities via BIC approximation (Schwarz 1978) or exact marginal likelihoods; posterior predictive checks (Rubin 1984; Gelman, Meng & Stern 1996) as a Bayesian diagnostic rather than a classical test. Interprets evidence on a continuous scale — contrasted with binary p-value decisions throughout Part VII and the philosophy parts. Canonical references: Kass & Raftery (1995, *JASA*); Gelman et al. (2013).

**Entry 2.11 — Multiple-comparison procedures.** Familywise error: Bonferroni, Šidák, Holm step-down (1979), Hochberg step-up (1988), Hommel (1988), Tukey's honestly significant difference (1953), Dunnett (1955), Scheffé's method for all contrasts (1953). FDR control: Benjamini–Hochberg (1995) and Storey's q-value (2002). The multiple-testing problem motivates selective inference and the replication crisis literature (Part XX/Part XXIV). Canonical references: Hochberg & Tamhane, *Multiple Comparison Procedures* (1987); Benjamini & Hochberg (1995).

**Entry 2.12 — Sequential and group-sequential tests.** Wald's sequential probability ratio test (SPRT; Wald 1945/1947); repeated significance testing and alpha-spending functions (Lan & DeMets 1983); O'Brien–Fleming (1979) and Pocock (1977) boundaries; always-valid p-values and e-values (Ramdas, Grünwald, Vovk & Shafer 2023). The sequential analysis tradition begins with Wald and resurges in modern anytime-valid inference (Part XX). Canonical references: Wald (1947); Jennison & Turnbull, *Group Sequential Methods* (2000).

## 3. Analysis Procedures and Design Methods

**Entry 3.1 — Analysis of covariance (ANCOVA).** Regression within experimental design: model outcome ~ treatment + covariate(s); increases precision by removing covariate variation; requires the covariate not be affected by treatment (the "no post-treatment covariate" rule). Canonical references: Fisher (1971); Maxwell & Delaney (2004).

**Entry 3.2 — Factorial and response-surface designs.** Full and fractional factorial designs (Box, Hunter & Hunter 2005); two-level screening designs with defining relations and resolution; central composite and Box–Behnken response-surface designs; optimal design theory — D-, A-, E-optimality (Kiefer & Wolfowitz 1959; Fedorov 1972). Canonical references: Box, Hunter & Hunter, *Statistics for Experimenters* (2005); Pukelsheim, *Optimal Design of Experiments* (2006).

**Entry 3.3 — Survival-analysis procedures.** Kaplan–Meier product-limit estimator (Kaplan & Meier 1958); Nelson–Aalen cumulative hazard (1972); log-rank test (Mantel 1966; Cox 1972); Cox proportional-hazards regression (Cox 1972); parametric survival models; competing-risks and multi-state analyses; frailty models. Canonical references: Kalbfleisch & Prentice (2002); Collett, *Modelling Survival Data in Medical Research* (2015).

**Entry 3.4 — Survey and complex-sample methods.** Design-based estimation with stratification, clustering, and unequal-probability weighting; Taylor-series linearization variance (Wolter 2007); replicate-weight methods (JK1/JK2, BRR, Fay's method); calibration and raking; post-stratification; small-area estimation (Fay–Herriot model, Battese–Harter–Fuller). Canonical references: Lohr, *Sampling: Design and Analysis* (2021); Särndal, Swensson & Wretman, *Model Assisted Survey Sampling* (1992).

**Entry 3.5 — Missing-data procedures.** Complete-case analysis; single imputation (mean, regression, hot-deck); multiple imputation by chained equations (Rubin 1987; van Buuren 2018) and joint-model imputation; inverse-probability weighting; maximum-likelihood methods under MAR (EM, direct likelihood); sensitivity analysis for MNAR via pattern-mixture and selection models. Canonical references: Little & Rubin, *Statistical Analysis with Missing Data* (2019); Part XIX chapters (Chapter 73–76).

**Entry 3.6 — Meta-analysis and evidence synthesis.** Fixed-effect and random-effects meta-analysis (DerSimonian–Laird 1986; Paule–Mandel); heterogeneity measures I², τ², Q; funnel plots and Egger's test for publication bias; network meta-analysis; individual-participant-data meta-analysis. Canonical references: Borenstein, Hedges, Higgins & Rothstein, *Introduction to Meta-Analysis* (2009); Part XVIII biostatistics chapters.

**Entry 3.7 — Multivariate procedures.** PCA (Pearson 1901; Hotelling 1933), factor analysis (Spearman 1904; Jöreskog 1970s), canonical correlation analysis (Hotelling 1936), discriminant analysis (Fisher 1936), cluster analysis (k-means Lloyd 1957; hierarchical agglomerative; DBSCAN Ester et al. 1996; model-based clustering Banfield & Raftery 1993), multidimensional scaling (Torgerson 1952), correspondence analysis (Benzécri 1973). Canonical references: Mardia, Kent & Bibby, *Multivariate Analysis* (1979); Everitt & Hothorn, *A Handbook of Multivariate Analysis* (2011).

**Entry 3.8 — Time-series model estimation and forecasting.** ARIMA/ARMA/ARIMA estimation by exact maximum likelihood, conditional least squares, and the innovations algorithm; state-space/Kalman filtering and smoothing (Kalman 1960); exponential smoothing and state-space ETS (Hyndman et al. 2008); VAR/VECM estimation by OLS/ML (Sims 1980; Johansen 1991); GARCH-family quasi-maximum likelihood (Engle 1982; Bollerslev 1986); long-memory ARFIMA (Granger & Joyeux 1980; Hosking 1981); forecast combination and evaluation via proper scoring rules. Canonical references: Box, Jenkins, Reinsel & Ljung (2015); Hamilton (1994); Hyndman & Athanasopoulos, *Forecasting: Principles and Practice* (2018).

**Entry 3.9 — Spatial and network statistical procedures.** Variogram estimation and kriging (Matheron 1963; Cressie 1993); lattice methods — conditional autoregressive (Besag 1974), simultaneous autoregressive (Whittle 1954), BYM model for disease mapping; point-process methods — Ripley's K, pair-correlation, nearest-neighbor functions; network statistics — ERGM estimation (Wasserman & Pattison 1996; Snijders 2002), stochastic blockmodel fitting (Nowicki & Snijders 2001), latent-space models (Hoff, Raftery & Handcock 2002). Canonical references: Cressie, *Statistics for Spatial Data* (1993); Baddeley, Møller & Waagepetersen (2008); Kolaczyk, *Statistical Analysis of Network Data* (2009).

**Entry 3.10 — Simulation-based and likelihood-free procedures.** Approximate Bayesian computation (Beaumont, Zhang & Balding 2002); indirect inference (Gourieroux, Monfort & Renault 1993); simulated method of moments (McFadden 1989); synthetic likelihood (Wood 2010); neural posterior/likelihood estimation (Papamakarios & Murray 2016; Lueckmann et al. 2017) — the simulation-based inference frontier developed in Part XXX. These procedures trade model likelihood for simulation fidelity and are essential when the likelihood is intractable. Canonical references: Marin, Pudlo, Robert & Ryder (2012, *Stat. Comput.*); Cranmer, Brehmer & Louppe (2020, *PNAS*) on simulation-based inference.

## 4. Decision Procedures and Reporting

**Entry 4.1 — Equivalence and non-inferiority testing.** TOST procedure (Schuirmann 1987) for equivalence within margins ±Δ; non-inferiority one-sided tests; reversed null hypothesis framing — essential in regulatory biostatistics and biosimilar trials. Canonical reference: Chow, Shao & Wang, *Sample Size Calculations in Clinical Research* (2008).

**Entry 4.2 — Power analysis and sample-size determination.** Power = P(reject H₀ | H₁ true); for t-tests, ANOVA, chi-square, logistic regression, survival (Freedman 1982; Schoenfeld 1983); software implementations; the distinction between statistical significance and practical importance (effect sizes: Cohen's d, odds ratios, risk differences; Cohen 1988). Canonical references: Cohen, *Statistical Power Analysis* (1988); Part XXIV communication chapter.

**Entry 4.3 — Model diagnostics and specification tests.** Residual analysis (normal Q–Q plots, scale–location, Cook's distance); RESET; information criteria AIC (Akaike 1973/1974), AICc, BIC/Schwarz (1978), DIC (Spiegelhalter et al. 2002), WAIC (Watanabe 2010), cross-validation; likelihood-based model comparison; posterior predictive checking for Bayesian models. Canonical references: Burnham & Anderson, *Model Selection and Multimodel Inference* (2002); Gelman et al. (2013).

## Conclusion / Synthesis

The statistical method and test catalogue is the operational layer of the corpus: each entry is a named, citable procedure with explicit assumptions, a canonical reference, and a development path through the chapters. Method choice is assumption choice — the catalogue makes the assumptions visible.

## Cross-References

- Chapter 110 (Reference Encyclopedia B — Methods and Tests; STAT-28-110)
- Chapter 22 (Point Estimation; STAT-06-022), Chapter 24 (Hypothesis Testing; STAT-06-024)
- Chapter 73–76 (Missing Data; STAT-19-073 … 076)
- Chapter 63 (Monte Carlo and MCMC; STAT-16-063)

## References / Further Reading

- Lehmann, E. L., Romano, J. P. (2005). *Testing Statistical Hypotheses*, 3rd ed. Springer.
- Casella, G., Berger, R. L. (2002). *Statistical Inference*, 2nd ed. Duxbury.
- Huber, P. J. (1981). *Robust Statistics*. Wiley.
- Efron, B., Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.
- Hollander, M., Wolfe, D. A., Chicken, E. (2013). *Nonparametric Statistical Methods*, 3rd ed. Wiley.
- Little, R. J. A., Rubin, D. B. (2019). *Statistical Analysis with Missing Data*, 3rd ed. Wiley.
- Hastie, T., Tibshirani, R., Friedman, J. (2009). *The Elements of Statistical Learning*, 2nd ed. Springer.
- Good, P. I. (2005). *Permutation, Parametric and Bootstrap Tests of Hypotheses*, 3rd ed. Springer.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton.
- Box, G. E. P., Hunter, J. S., Hunter, W. G. (2005). *Statistics for Experimenters*, 2nd ed. Wiley.
