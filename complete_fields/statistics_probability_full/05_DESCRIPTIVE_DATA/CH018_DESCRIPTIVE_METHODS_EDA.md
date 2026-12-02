---
domain_id: STAT-05-018
title: Descriptive Methods and Exploratory Data Analysis
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p4-6
keywords: [descriptive statistics, exploratory data analysis, quantiles, ECDF, robustness, skewness, kurtosis, boxplot, data visualization]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/05_DESCRIPTIVE_DATA/CH018_DESCRIPTIVE_METHODS_EDA.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Descriptive Methods and Exploratory Data Analysis

## Abstract

Before any model is fit, the data must be summarized and interrogated. This chapter covers frequency distributions, measures of central tendency, dispersion, quantiles, and shape; the empirical distribution function and its role as the fundamental descriptive object; measures of association for bivariate and multivariate data; robust alternatives that resist outliers; the principles of exploratory data analysis (Tukey); and the design of honest statistical graphics.

## Keywords

Descriptive statistics, exploratory data analysis, quantiles, ECDF, robustness, skewness, kurtosis, boxplot, data visualization.

## 1. Frequency Distributions and Summary Statistics

For a sample x₁,…,xₙ of a quantitative variable, the *frequency distribution* partitions the range into bins and counts observations per bin — the tabular form of the histogram. Choice of bin width involves the bias–variance tradeoff: narrow bins give noisy heights, wide bins obscure structure. Rules of thumb (Sturges: k = ⌈log₂n⌉ + 1; Freedman–Diaconis: k = range/(2·IQR·n^{-1/3}); Scott's normal-optimal k ≈ 3.5σn^{-1/3}) are starting points; modern practice uses density estimation with cross-validated bandwidths (Part XI nonparametrics).

**Measures of central tendency.**
- *Mean*: x̄ = (1/n)Σxᵢ — the L²-optimal center: minimizes Σ(xᵢ − c)². Efficient under approximate normality; sensitive to outliers and skew.
- *Median*: m̃ = middle order statistic (average of two middle for even n) — the L¹-optimal center: minimizes Σ|xᵢ − c|. 50% breakdown point; for skewed data it estimates a different population quantity than the mean.
- *Mode* and *midrange* are rarely used alone; *trimmed means* and *winsorized means* interpolate between mean and median.

**Measures of dispersion.**
- *Variance*: s² = (1/(n−1))Σ(xᵢ − x̄)², *standard deviation* s; the n−1 denominator makes s² unbiased for σ² under i.i.d. sampling.
- *Mean absolute deviation*: (1/n)Σ|xᵢ − x̄|.
- *Interquartile range*: IQR = Q₃ − Q₁; *range* = max − min (maximally sensitive); *median absolute deviation* MAD = median|xᵢ − m̃|, typically scaled by 1.4826 to estimate σ under normality.

**Quantiles.** The sample quantile x̂₍ₚ₎ estimates the population p-quantile ξₚ = F⁻¹(p). Conventions differ (type 7 in R: linear interpolation, h = (n−1)p + 1). Order statistics x₍₁₎ ≤ … ≤ x₍ₙ₎ carry exact distributions (e.g., for Uniform(0,1), x₍ₖ₎ ~ Beta(k, n−k+1)) and underlie nonparametric inference (Part XI).

**Shape.** *Skewness* γ₁ = μ₃/σ³ (sample version with bias corrections); *excess kurtosis* γ₂ = μ₄/σ⁴ − 3 (normal = 0). Positive skew (income, waiting times) signals mean > median and invalidates symmetric-interval intuition; heavy tails (γ₂ > 0) invalidate variance-based methods. Quantile-based skew measures (Bowley skewness (Q₃+Q₁−2m̃)/(Q₃−Q₁), Galton skewness) are robust.

## 2. The Empirical Distribution Function

**Definition 2.1.** The *empirical CDF* (ECDF) F̂ₙ(x) = (1/n)Σᵢ 1{xᵢ ≤ x} is the proportion of observations ≤ x — a step function jumping 1/n at each order statistic. It is the nonparametric maximum likelihood estimator of F under i.i.d. sampling and the *fundamental descriptive object*: every quantile, tail probability, and goodness-of-fit comparison can be read from it. The *probability plot* (QQ plot) compares F̂ₙ against a hypothesized or fitted distribution F₀: plot F̂ₙ⁻¹(u) vs F₀⁻¹(u); systematic curvature diagnoses shape mismatches (heavy tails, skew, boundedness).

**QQ plots in practice.** For normality: plot ordered x₍ᵢ₎ vs Φ⁻¹((i − 0.5)/n). S-shaped departures indicate skew; heavier-than-linear tails indicate kurtosis. QQ plots against exponential, lognormal, or fitted distributions diagnose families before modeling (Part XI diagnostics).

## 3. Bivariate and Multivariate Description

**Covariance and correlation.** For paired (xᵢ, yᵢ): sample covariance s_xy = (1/(n−1))Σ(xᵢ − x̄)(yᵢ − ȳ); Pearson correlation r = s_xy/(s_x s_y) ∈ [−1,1]. r measures *linear* association only — it misses nonlinear dependence (e.g., Y = X² on symmetric X gives r ≈ 0) and is inflated by outliers. Spearman's ρ is Pearson r on ranks (monotone association); Kendall's τ counts concordant/discordant pairs (robust, interpretable probabilistically: τ = P(concordant) − P(discordant)).

**Scatterplots and smoothing.** The scatterplot is the primary bivariate tool; overplotting at large n is solved by alpha blending, hexbinning, or 2-D density contours. LOWESS/local polynomial smoothing reveals conditional means without parametric commitment; residual plots (after fitting) expose heteroskedasticity, nonlinearity, and outliers.

**Multivariate summaries.** For p variables: the correlation matrix (p(p−1)/2 distinct entries — multiple-comparison issues arise when scanning it), pairwise scatterplot matrices (SPLOMs), and dimension-reduction displays. *Principal components* (Part VIII) provide ordered linear summaries maximizing retained variance; *parallel coordinates* and *radar plots* display high-dimensional points; *heatmaps* of distance/correlation matrices reveal cluster structure. For compositional data (parts of a whole summing to 1), log-ratio methods are required (Aitchison geometry) — means and correlations of raw proportions are misleading.

## 4. Robust Descriptive Statistics

**Breakdown point.** The *finite-sample breakdown point* of an estimator is the smallest fraction of contaminated observations that can drive it arbitrarily far. Mean and standard deviation have breakdown 0 or 1/n (a single infinite value destroys them); median and MAD have 50%; trimmed means interpolate. High-breakdown descriptive statistics are the default in contaminated or heavy-tailed settings (income surveys, sensor data, financial returns).

**Influence functions.** The influence function IF(x; T, F) = lim_{ε→0} [T((1−ε)F + εδ_x) − T(F)]/ε measures the effect of an infinitesimal contamination at x. For the mean IF(x) = x − μ (unbounded — explains non-robustness); for the median IF(x) = sign(x − m)/(2f(m)) (bounded where density f(m) > 0). Influence functions connect descriptive robustness to the M-estimation theory of inference (Part VI/VII).

**Robust location–scale pairs.** Median + MAD, Huber's M-estimators (ψ bounded: Huber ψ_c(x) = x for |x| ≤ c, c·sign(x) otherwise; ~95% efficiency at normality with bounded influence), and the median polish for two-way tables. Report both classical and robust summaries when they disagree — disagreement is itself a finding (outliers, skew, contamination).

## 5. Exploratory Data Analysis (Tukey)

Tukey's *Exploratory Data Analysis* (1977) reframed data analysis as an iterative, graphical, resistant (robust) process: "detective work" preceding confirmatory inference. Key devices:

- **Five-number summary**: min, Q₁, median, Q₃, max — the boxplot's backbone.
- **Boxplots**: box from Q₁ to Q₃ with median line; whiskers to most extreme points within 1.5·IQR; points beyond are plotted individually as suspected outliers. Side-by-side boxplots compare groups; notched boxplots give approximate CI overlap tests.
- **Stem-and-leaf plots**: preserve individual values while showing shape; largely superseded by histograms/density plots at large n.
- **Letter-value plots**: extend boxplots to display tail behavior beyond quartiles.
- **Re-expression**: transform (log, square root, reciprocal) to symmetrize, stabilize variance, or linearize — "choose the scale on which the data behave simply."

EDA principles: plot before modeling; use resistant summaries; look for anomalies, clusters, trends, gaps; iterate between display and summary; keep exploratory findings distinct from confirmatory claims (multiple comparisons inflate when EDA and testing are mixed carelessly — Part VI covers selective inference).

## 6. Principles of Honest Graphics

**Graphical integrity** (Tufte; see Part XXII visualization): the data-ink ratio — maximize ink devoted to data, minimize decoration; avoid chartjunk, 3-D distortions, truncated axes without disclosure, area exaggeration. **Perceptual accuracy**: position along a common scale is the most accurately judged encoding; length/angle next; color/hue least precise for quantitative values — reserve color for categories. **Uncertainty display**: error bars, interval bands, fan charts, and violin/bean plots communicate spread; a bare line plot of means hides everything that matters.

**Distribution displays.** Histogram (count or density), kernel density estimate (bandwidth sensitivity — always check robustness to bandwidth), ECDF (no smoothing choices — the honest default), violin plot (density mirrored), strip/bee-swarm plots (raw data + jitter), and quantile–quantile plots. For time series: line plots with appropriate axis scaling, seasonal subseries plots, and ACF/PACF displays.

**Comparative displays.** Small multiples (trellis/facet plots) beat overlaid spaghetti plots; Cleveland dot plots for ranked comparisons; forest plots for estimates with intervals (see Part VIII meta-analytic displays).

## 7. Descriptive Statistics for Categorical and Count Data

Quantitative summaries above assume numeric variables; categorical data need their own descriptive toolkit.

**Univariate categorical.** Mode and its relative frequency; *entropy* H = −Σ p_k log p_k measures diversity (uniform distribution maximizes entropy; a single category gives 0); *effective number of categories* = exp(H) (the perplexity) gives an interpretable "how many categories effectively" count; concentration ratios (top-k share) measure dominance.

**Bivariate categorical.** The contingency table is the fundamental display; measures of association: Pearson's chi-square statistic X² = Σ (O−E)²/E (with Yates correction for 2×2 small samples); *Cramér's V* = √(X²/(n·min(r−1,c−1))) ∈ [0,1] standardizes chi-square for table size; *uncertainty coefficient* U = (H(Y) − H(Y|X))/H(Y) measures proportional reduction in entropy; odds ratios for 2×2 tables with Woolf/log CIs; relative risk for cohort designs; Cohen's κ for inter-rater agreement (beyond-chance agreement, correcting for marginal prevalence).

**Ordinal data.** Descriptives must respect ordering: median and quartiles are meaningful, means are not (unless interval spacing is defensible); Spearman correlation and ordinal association measures (Somers' D, Kendall's τ-b for ties) are the appropriate tools.

**Count data.** Mean–variance relationship is diagnostic: Poisson ⇒ Var ≈ mean; overdispersion (Var > mean) suggests negative binomial, heterogeneity, or clustering; zero-inflation shows as excess zeros vs Poisson prediction — all detectable from descriptive moments before modeling (Part XIV).

## 8. Robust Covariance, Correlation, and Regression Displays

**Robust correlation.** Pearson r inherits the non-robustness of the mean; Spearman ρ and Kendall τ resist outliers and capture monotone (not just linear) association. For elliptical distributions the *Kendall–Spearman relation* τ = (2/π)arcsin(ρ) links rank and Pearson correlations; for non-elliptical data they diverge — another reason to report multiple measures.

**Robust covariance.** The sample covariance matrix inherits outlier sensitivity; MCD (minimum covariance determinant) estimators find the h-subset with smallest covariance determinant — 50% breakdown, used for robust Mahalanobis distances and outlier detection in multivariate data (Part VIII robust PCA/chemometrics).

**Resistant line fitting.** The least-squares line is non-robust; Theil–Sen estimator (median of pairwise slopes) has ~29% breakdown and 95% efficiency; repeated median and LMS regression extend this to multiple regression. Residual diagnostics from resistant fits are more trustworthy when contamination is suspected.

**Influence diagnostics.** Beyond outliers: *leverage* (h_ii = x_iᵀ(XᵀX)⁻¹x_i, extreme x-positions), *studentized residuals* (outlying y given x), *Cook's distance* (combined influence on all coefficients), *DFBETA* per-coefficient influence. These are descriptive tools for model checking — formalized in Part VIII regression diagnostics.

## 9. Descriptives Under Missingness and Complex Designs

Descriptive statistics must respect the data structure (CH017): complete-case descriptives are biased under MAR/MNAR — report missingness patterns alongside summaries. Survey-weighted descriptives use analysis weights (CH020): weighted means x̄_w = Σw_i x_i/Σw_i with design-consistent SEs — an unweighted mean of a clustered/stratified sample can differ materially from the population mean. For time series, descriptives must respect dependence: naive SEs treating observations as independent understate uncertainty by the long-run variance factor (CH015 §4) — report Newey–West-type adjusted intervals or model-based summaries.

Small-sample caution: with n < ~30, sample skewness/kurtosis are extremely noisy; QQ-plot judgment beats moment-based tests; avoid over-interpreting descriptive statistics computed on tiny subsamples — pool or model instead.

## 10. A Worked Descriptive Analysis

Consider income data for n = 500 survey respondents, with variables: income (ratio), education (ordinal), region (nominal), age (ratio). A disciplined descriptive pass:

1. **Structure check**: income is ratio-scale but strictly positive and right-skewed — log transform candidate; region is nominal (no ordering); education ordinal (high school < college < grad); age ratio but bounded below at ~18. Missingness: income missing for 8% — check whether missingness correlates with region/education (MAR check).

2. **Univariate**: income mean $72k but median $51k, skewness γ₁ ≈ 2.8 — mean exceeds median by 40%, typical of right-skewed income; report median and IQR as primary summaries, mean with caveat; check top-coding (income capped at survey max — affects tail estimates). Age: roughly symmetric, mean ≈ median. Education: mode = college; entropy shows effective ~2.5 categories.

3. **Bivariate**: income vs education — boxplots by education level show monotone increase; Spearman ρ ≈ 0.45; Pearson r on raw income inflated by outliers, on log-income more stable. Income vs age — scatterplot shows rise-then-decline; LOWESS curve reveals the nonlinearity that linear correlation (r ≈ 0.1) hides entirely.

4. **Multivariate**: correlation matrix of (log income, age, education-as-numeric-for-screening-only) — note education treated as numeric here is a scale violation for inference but acceptable for screening; region differences via weighted means with design SEs.

5. **Graphics**: histogram of log-income (approximately normal — suggests lognormal model); ECDF overlay of income by education groups; boxplot grid income × education × region; map of regional medians.

6. **Synthesis**: the descriptive findings — strong education gradient, nonlinear age pattern, regional variation, right-skewed income — generate hypotheses for modeling (log-income regression with splines for age, region fixed effects) and flag data issues (top-coding, missingness by region) before any inferential step. This is EDA's purpose: the model should be chosen *because of* what the descriptives reveal, not despite them.

## 11. Descriptive Inference Boundary

Descriptive statistics summarize *this sample*; they do not estimate population parameters unless paired with a probability sample (CH019) or an explicit superpopulation model. The mean of a convenience sample describes that sample — it says nothing unbiased about any larger population. Confusion between descriptive and inferential statements is one of the most common statistical errors: "the average income of respondents was $62k" (descriptive, true) vs "average income is $62k" (inferential, requires design-based or model-based justification). Sample size, sampling design, and missingness determine what descriptive statistics license.

## 12. Descriptive Statistics for Time Series and Sequences

Ordered data need sequence-aware descriptives:

**Trend and seasonality.** Decompose visually: plot the raw series, then a smoothed version (moving average, LOWESS, STL decomposition into trend + seasonal + remainder). The *seasonal subseries plot* (one mini-time-series per season) reveals whether seasonal patterns are stable or evolving — more informative than a single seasonal index. Classical decomposition: Y_t = T_t + S_t + R_t (additive) or Y_t = T_t·S_t·R_t (multiplicative); STL (Cleveland) is the robust modern default.

**Autocorrelation.** The sample ACF r_k = Σ(X_t − X̄)(X_{t+k} − X̄)/Σ(X_t − X̄)² measures linear dependence at lag k; PACF isolates direct lag-k dependence given intermediate lags — the diagnostic pair for ARMA model identification (Part X). For iid data, sample ACF values are ~N(0, 1/n) — spikes beyond ±2/√n indicate real dependence. Long memory shows as slowly decaying ACF.

**Stationarity checks.** Rolling means/variances, unit-root tests (formal, Part X), structural break tests — descriptively, plot rolling statistics and look for level shifts; a series with a trend is nonstationary and its raw ACF decays slowly (spurious autocorrelation).

**Runs and patterns.** Runs tests (counting sign changes), turning-point tests, and entropy measures detect non-randomness beyond autocorrelation — useful for randomness testing in simulation quality control (Part XVI RNG testing).

## 13. Descriptive Analysis for Special Populations

**Rare events and extremes.** For heavy-tailed data (financial returns, insurance claims, network degrees), sample maxima grow with n — extreme order statistics carry the tail information. Descriptive tail summaries: mean excess function e(u) = E[X − u | X > u] (constant for exponential tails, linear for Pareto), Hill estimator for tail index (preliminary — formal EVT is Part XII), and quantile-quantile plots against Gumbel/Fréchet limits.

**Zero-inflated and count data.** Excess zeros vs Poisson prediction indicate structural zeros (never-users vs occasional-users) — two-part models or hurdle models (Part XIV). Descriptively: compare observed zero proportion to Poisson(λ̂) prediction; if observed >> predicted, zero-inflation is present.

**Bounded data.** Proportions, rates, and scores bounded in [0,1] or [a,b]: beta distributions, logit transformations, and arcsine transformations stabilize variance; means near boundaries have skewed sampling distributions — Wilson intervals (CH023) rather than Wald.

**Compositional data.** Variables summing to a constant (budget shares, chemical compositions, time-use): raw means and correlations are misleading because of the closure constraint; log-ratio transformations (alr, clr, ilr — Aitchison) map compositions to unconstrained Euclidean space where standard methods apply.

## 14. Choosing Displays: A Decision Guide

- **One variable, distribution**: histogram or density for shape; ECDF for honest cumulative view; boxplot for robust summary; strip plot for small n.
- **One variable, compare groups**: side-by-side boxplots or violin plots; small multiples of histograms for detailed shape comparison.
- **Two variables, relationship**: scatterplot for continuous×continuous; boxplot/violin for continuous×categorical; mosaic/heatmap for categorical×categorical.
- **Many variables**: correlation heatmap for linear associations; SPLOM for pairwise detail; PCA biplot for dominant structure.
- **Time**: line plot with context (gridlines, reference lines); seasonal subseries; ACF/PACF for dependence.
- **Uncertainty**: always show intervals — error bars, bands, fan charts; never bare points when precision varies.
- **Outliers/anomalies**: boxplot rules flag candidates; verify they're real, not data errors (CH017).

The meta-rule: the display should make the data's structure visible with minimal decoration; if a pattern requires a 3-D rotation or interactive manipulation to see, find a better encoding.

**Iterative workflow.** EDA is not a one-pass checklist: plot → notice anomaly → investigate → transform → re-plot → refine. Each cycle deepens understanding; stopping after the first histogram misses what resistant summaries and QQ plots reveal. Document the process — exploratory findings that motivate confirmatory tests should be labeled as such to avoid HARKing (hypothesizing after results are known, Part XXIV).

## 15. Conclusion / Synthesis

Descriptive statistics form a hierarchy of resistance: mean/SD are efficient but fragile; median/MAD and quantiles are robust; ECDF is the complete nonparametric summary; QQ plots diagnose distributional shape. EDA treats visualization as the primary analytic instrument, with resistant statistics as companions. All descriptive output must respect measurement scales (CH017), and descriptive claims about populations require sampling design (CH019). The descriptive–inferential boundary is a discipline, not a technicality.

## Cross-References

- Chapter CH017 (Data Structures and Measurement; STAT-05-017) — scales of measurement, data defects
- Chapter CH019 (Sampling Designs and Survey Sampling; STAT-05-019) — when descriptives generalize
- Chapter CH022 (Point Estimation; STAT-06-022) — robust and M-estimators as inferential extensions
- Part XI nonparametric methods (STAT-11) — EDF-based inference, density estimation
- Part XXII statistical visualization (STAT-22) — graphical principles in depth

## References / Further Reading

- Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley. — the founding EDA text.
- Tukey, J. W. (1986). *Sunset into Nightfall*. — resistant methods summary.
- Huber, P. J. & Ronchetti, E. M. (2009). *Robust Statistics*, 2nd ed. Wiley.
- Wilcox, R. R. (2011). *Introduction to Robust Estimation and Hypothesis Testing*, 3rd ed. Academic Press.
- Cleveland, W. S. (1993). *Visualizing Data*. Hobart Press.
- Tufte, E. R. (2001). *The Visual Display of Quantitative Information*, 2nd ed. Graphics Press.
- Wickham, H. (2016). *ggplot2: Elegant Graphics for Data Analysis*. Springer.
- Hoaglin, D. C., Mosteller, F. & Tukey, J. W. (eds.) (1983). *Understanding Robust and Exploratory Data Analysis*. Wiley.
