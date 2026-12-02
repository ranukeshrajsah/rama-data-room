---
title: "Visual Atlas Entries — Statistics & Probability Corpus (Parts 28–30 supplement)"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/32_VISUAL_ATLAS/visual_atlas_entries_stat28_30.md
document_type: document
last_reviewed: 2026-11-30
---
# Visual Atlas Entries — Statistics & Probability Corpus (Parts 28–30 supplement)

Visual atlas entries: name, what it shows, construction, interpretation, common misuse, canonical software.

## VA-001 Histogram
- Shows: empirical distribution of a continuous variable via binned counts/densities.
- Construction: equal-width bins (Freedman–Diaconis or Scott's rule for bandwidth), density = count/(n·binwidth).
- Interpretation: shape (unimodal/bimodal/skewed), center, spread, outliers.
- Misuse: bin-width sensitivity; misleading truncation of y-axis; use with small n.
- Software: R `hist()`, ggplot2 `geom_histogram()`, Python `plt.hist()`, `seaborn.histplot()`.

## VA-002 Kernel density estimate (KDE)
- Shows: smooth estimate of the probability density function.
- Construction: sum of kernels centered at observations; bandwidth h controls smoothness (Silverman 1986 rule; Sheather–Jones 1991).
- Interpretation: modes, shoulders, tail behavior; boundary bias near 0 for positive data.
- Misuse: oversmoothing hides multimodality; boundary bias; h too small → spurious bumps.
- Software: R `density()`, `ggplot2::geom_density()`, Python `scipy.stats.gaussian_kde`, `seaborn.kdeplot`.

## VA-003 Boxplot / box-and-whisker
- Shows: median, quartiles, whiskers (typically 1.5·IQR), outliers as points.
- Interpretation: center, spread, skewness (median position in box), outlier count.
- Misuse: hides modality and sample size; for small n prefer strip plots.
- Variants: notched boxplot (CI on median), violin plot (adds KDE), bean plot.
- Software: `boxplot()`, `geom_boxplot()`, `seaborn.boxplot`, `geom_violin()`.

## VA-004 Q-Q plot (quantile–quantile)
- Shows: sample quantiles vs theoretical quantiles of a reference distribution.
- Interpretation: points on a line → distribution matches reference; S-shape → tail differences; curvature → skew/kurtosis mismatch.
- Misuse: formal tests needed for inference (Shapiro–Wilk, Anderson–Darling); n small → noisy.
- Software: R `qqnorm()/qqline()`, Python `scipy.stats.probplot`, `statsmodels.qqplot`.

## VA-005 ECDF (empirical cumulative distribution function)
- Shows: step function F̂ₙ(x) = proportion of observations ≤ x.
- Interpretation: full distributional shape; compare groups by overlaying ECDFs; Kolmogorov–Smirnov statistic = max vertical distance.
- Misuse: hard to read for large n; use with rug plots for point masses.
- Software: R `ecdf()`, Python `statsmodels.distributions.ECDF`, `seaborn.ecdfplot`.

## VA-006 Scatterplot and variants
- Shows: joint distribution of two variables.
- Variants: hexbin/2D density (large n), bubble plot (third variable via size), scatterplot matrix (pairs), marginal histograms.
- Interpretation: association direction/strength, clusters, outliers, heteroskedasticity.
- Misuse: overplotting; ignoring sampling weights; causal interpretation of correlation.
- Software: `geom_point()`, `plt.scatter()`, `seaborn.scatterplot`, `sns.pairplot`.

## VA-007 Residual diagnostics
- Shows: residuals vs fitted, Q-Q of residuals, scale–location, leverage (Cook's distance).
- Interpretation: patterns → model misspecification; funnel → heteroskedasticity; curvature → nonlinearity; high leverage → influential points.
- Misuse: ignoring autocorrelation in time-ordered residuals (Durbin–Watson, Ljung–Box).
- Software: R `plot.lm()`, Python `statsmodels.graphics.gofplots`, `seaborn.residplot`.

## VA-008 Forest plot
- Shows: effect estimates with confidence intervals across studies/subgroups.
- Interpretation: pooled effect (diamond = CI), heterogeneity (I²), direction consistency.
- Misuse: selective inclusion; ignoring study weights; fixed vs random effects.
- Software: R `meta::forest()`, `ggplot2` custom, Python `matplotlib`.

## VA-009 Funnel plot
- Shows: effect size vs precision (or SE) across studies; asymmetry → publication bias.
- Interpretation: symmetric funnel → low bias; asymmetry → small-study effects.
- Misuse: few studies (<10) → unreliable; heterogeneity can mimic asymmetry.
- Software: R `meta::funnel()`, `metafor::funnel()`.

## VA-010 Survival curve (Kaplan–Meier)
- Shows: Ŝ(t) = Π(1−dᵢ/nᵢ) step function; censoring ticks.
- Interpretation: median survival, survival probabilities at time points, curve separation (log-rank test).
- Misuse: ignoring censoring; comparing curves without log-rank test; crossing curves violate PH assumption.
- Software: R `survfit()`, `survminer::ggsurvplot()`, Python `lifelines.KaplanMeierFitter`.

## VA-011 ROC curve and calibration plot
- ROC: sensitivity vs 1−specificity across thresholds; AUC summarizes discrimination.
- Calibration: predicted probability vs observed frequency; reliability diagram; Hosmer–Lemeshow or calibration slope.
- Misuse: AUC without calibration; ROC on imbalanced data → misleading (use PR curve).
- Software: R `pROC`, `rms::val.prob`, Python `sklearn.metrics.roc_curve`, `calibration_curve`.

## VA-012 Posterior trace and density plots (Bayesian)
- Shows: MCMC trace plots (iterations vs parameter), posterior density, HPD intervals.
- Interpretation: trace mixing → convergence; density → posterior uncertainty; HPD → credible interval.
- Misuse: single-chain inspection; ignoring R̂/ESS diagnostics; multimodality hidden by density plot.
- Software: R `bayesplot` (mcmc_trace, mcmc_density), PyMC `az.plot_trace`, `az.plot_posterior`.

## VA-013 Trace/diagnostics for MCMC
- Shows: trace plot, autocorrelation function, Gelman–Rubin R̂, effective sample size (ESS).
- Interpretation: R̂ ≈ 1.0 → convergence; ESS > ~400 → reliable estimates; high autocorrelation → inefficient sampling.
- Misuse: relying on visual inspection alone; short chains; not checking divergences (HMC).
- Software: `bayesplot::mcmc_rank_overlay`, `arviz.plot_trace`, `az.summary`.

## VA-014 ACF and PACF plots (time series)
- Shows: autocorrelation function and partial autocorrelation function of a series or residuals.
- Interpretation: AR(p) → PACF cuts off after p; MA(q) → ACF cuts after q; slow decay → nonstationarity.
- Misuse: ignoring seasonality; using raw series without differencing; Ljung–Box test for formal check.
- Software: R `acf()/pacf()`, `forecast::ggAcf`, Python `statsmodels.graphics.tsaplots.plot_acf`.

## VA-015 Time-series decomposition plot
- Shows: observed = trend + seasonal + remainder; or STL decomposition.
- Interpretation: trend direction, seasonal amplitude, residual noise level, structural breaks.
- Misuse: assuming decomposition is unique (classical vs STL); ignoring changing seasonality.
- Software: R `decompose()`, `forecast::mstl`, Python `statsmodels.tsa.seasonal.seasonal_decompose`, `STL`.

## VA-016 Variogram and correlogram (spatial)
- Shows: semivariance γ(h) vs distance h; or Moran's I correlogram.
- Interpretation: nugget (measurement error), sill (total variance), range (spatial correlation length); model fit.
- Misuse: ignoring anisotropy; using too-few lags; confounding trend with spatial correlation.
- Software: R `gstat::variogram()`, `geoR::variog`, Python `gstools`, `skgstat`.

## VA-017 Heatmap / correlation matrix plot
- Shows: matrix of values as color grid; correlation matrices, confusion matrices, gene-expression heatmaps.
- Interpretation: clusters of similar rows/columns; block structure; diagonal dominance.
- Misuse: perceptual issues (color scales); row/column ordering matters; missing values handling.
- Software: R `pheatmap`, `corrplot`, Python `seaborn.heatmap`, `matplotlib.imshow`.

## VA-018 Parallel coordinates plot
- Shows: multivariate data as lines across parallel axes; each axis scaled independently.
- Interpretation: clusters, outliers, correlations as line patterns; high-dimensional structure.
- Misuse: overplotting with large n; axis ordering affects readability; categorical variables poorly shown.
- Software: R `GGally::ggparcoord`, Python `plotly.parallel_coordinates`.

## VA-019 Ridgeline / joyplot
- Shows: overlapping density curves for groups, stacked vertically.
- Interpretation: distributional differences across groups (e.g., by year, category); multimodality comparison.
- Misuse: overlapping curves can obscure detail; better with moderate number of groups.
- Software: R `ggridges::geom_density_ridges`, Python `joypy`.

## VA-020 Calibration and reliability diagram (forecasting)
- Shows: predicted probabilities vs observed frequencies; or predicted vs observed values.
- Interpretation: points on diagonal → calibrated; deviations → miscalibration; reliability curves for classifiers.
- Misuse: binning sensitivity; ignoring sample size per bin; conflating discrimination with calibration.
- Software: R `rms::calibrate`, `PredictABEL`, Python `sklearn.calibration.CalibratedClassifierCV`.

## VA-021 Probability integral transform / PIT histogram
- Shows: distribution of F(xᵢ) under the model; uniform → calibrated model.
- Interpretation: U-shaped → underdispersion; humped → overdispersion; used in forecast evaluation.
- Misuse: requires continuous distributions; discrete data needs randomized PIT.
- Software: custom code; `scoringRules` package (R), `properscoring` (Python).

## VA-022 Nomogram (clinical prediction)
- Shows: graphical calculator for prediction models — points per predictor summed to linear predictor to probability.
- Interpretation: individual predictor contributions; intuitive bedside use.
- Misuse: models must be validated before clinical use; static nomograms don't update with new data.
- Software: R `rms::nomogram`, `DynNom` for dynamic.
