---
domain_id: STAT-22-108
title: Advanced Statistical Visualization II — Bayesian, Simulation, and Graphical Integrity Displays
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p22b
keywords: [posterior visualization, MCMC diagnostics, trace plots, rank plots, posterior predictive checks, simulation displays, visual analytics, dashboards, graphical integrity, misleading graphics]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/22_STATISTICAL_VISUALIZATION/CH108_ADVANCED_STATISTICAL_VISUALIZATION_II.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Advanced Statistical Visualization II — Bayesian, Simulation, and Graphical Integrity Displays

## Abstract

This chapter completes the advanced-visualization sequence begun in Chapter 96. It treats displays whose data-generating process is itself simulated rather than observed: posterior distributions and the diagnostics of Markov chain Monte Carlo (trace plots, rank plots, autocorrelation displays), prior-versus-posterior comparisons, posterior predictive checks, and simulation-based uncertainty displays such as spaghetti plots and fan charts. It then addresses the applied layer of statistical graphics — visual analytics workflows, statistical dashboards designed under Stephen Few's information-design principles, and the ethics of graphical integrity: truncated axes, cherry-picked time windows, dual-axis charts, area and volume distortions, and the detection and prevention of misleading graphics. The chapter assumes Chapters 89 and 96 and draws on the Bayesian and computational chapters of Parts VII and XVI.

## Keywords

posterior distribution; MCMC diagnostics; trace plot; rank plot; posterior predictive check; visual analytics; statistical dashboard; graphical integrity; misleading graphics; uncertainty visualization

## 1. Posterior Distribution Visualization

### 1.1 Why posteriors need dedicated displays [ESTABLISHED]

A posterior distribution $p(\theta \mid y) \propto p(y \mid \theta)\,p(\theta)$ is a full probability distribution over parameters, not a point with an interval. Its shape carries information a mean and credible interval cannot: skewness, multimodality, heavy tails, and the location of mass near prior boundaries. The standard displays are the marginal posterior density plot (a smoothed histogram of posterior draws, ideally with a rug of individual draws), the interval display (equal-tailed or highest-density intervals, always labeled), and the joint display for multivariate posteriors (scatterplot matrices or contour plots of pairs of parameters). For a univariate posterior, the density plot with overlaid interval annotations is the workhorse; for multivariate posteriors, pairwise scatterplots reveal correlation structure that marginal plots hide entirely — two parameters can each be tightly estimated while their joint distribution is a long ridge.

### 1.2 Prior versus posterior [ESTABLISHED]

Comparing prior and posterior is the canonical Bayesian diagnostic display: overlaying the prior density and the posterior density for each parameter shows immediately whether the data overwhelmed the prior (posterior shifted and narrowed relative to prior) or whether the prior still dominates (posterior nearly coincident with prior). This display is especially important for weakly identified parameters, where the posterior may simply reproduce the prior — a fact invisible in a posterior-only plot. The prior-posterior overlay is the Bayesian analogue of the power analysis: it reveals what the data could and could not learn.

### 1.3 Interval conventions and their visual meaning [ESTABLISHED]

Credible intervals must be labeled by type: equal-tailed intervals (2.5% and 97.5% quantiles) can include regions of negligible posterior mass in skewed distributions; highest-density intervals (HDIs) contain the shortest interval at the stated probability but can be disjoint for multimodal posteriors. Displaying both, or at least stating which is shown, prevents the common error of reading an HDI as "the parameter is probably in this range" when the posterior is bimodal. For decision-relevant parameters, the posterior *probability of exceeding a threshold* — displayed as a shaded tail or annotated probability — is often more informative than any interval.

## 2. MCMC Diagnostic Displays

### 2.1 Trace plots [ESTABLISHED]

Markov chain Monte Carlo produces correlated draws; the trace plot (draw index versus parameter value, one panel per parameter or per chain) is the primary diagnostic. A healthy trace resembles stationary noise — no trends, no long flat stretches, no sudden level shifts, and (for multiple chains) interleaved chains occupying the same range. Pathologies are visually distinctive: a drifting trace indicates non-convergence or a random walk; chains occupying different regions indicate multimodality or poor mixing; periodic patterns suggest the sampler is stuck in a cycle. The trace plot diagnoses *mixing* — whether the chain explores the posterior efficiently — not correctness of the model; a perfectly mixed chain can sample a wrong posterior.

### 2.2 Rank plots and the modern diagnostic suite [EMERGING]

Vehtari, Gelman, Simpson, Carpenter, and Bürkner (2021) introduced rank-normalized diagnostics that supersede visual-only assessment: splitting each chain in half and computing the rank of each draw among all draws yields, under convergence, a uniform distribution of ranks. Plotting ranks against draw index (the "rank plot") makes non-stationarity and between-chain differences visible as deviations from uniformity in a way trace plots can miss, particularly for heavy-tailed or skewed parameters. The same framework yields quantitative summaries — R-hat (potential scale reduction factor), effective sample size (ESS), and tail-ESS — but the rank plot remains the diagnostic *display* that reveals *where* in the run problems occur. Good practice: inspect trace plots for all parameters, not just those of interest, because a pathological nuisance parameter can contaminate the whole fit.

### 2.3 Autocorrelation and energy displays [ESTABLISHED]

The autocorrelation function plot (lag versus autocorrelation) shows how quickly the chain forgets its past; high autocorrelation at long lags signals slow mixing and low ESS. The energy plot (Betancourt 2016) plots the marginal energy distribution of the Hamiltonian Monte Carlo transition against its theoretical distribution — a Bayesian-fidelity check that detects when the sampler's kinetic energy distribution is wrong, which trace plots cannot reveal. These displays complement rather than replace trace and rank plots; together they form the standard MCMC visual diagnostic suite.

## 3. Simulation and Uncertainty Displays

### 3.1 Spaghetti plots and fan charts [ESTABLISHED]

When a fitted model produces a predictive distribution over time or space — forecast trajectories, posterior predictive paths, bootstrap curves — overlaying many simulated paths (a spaghetti plot) shows the full predictive distribution: the fan of lines reveals skew, multimodality, and tail behavior that a mean line plus interval band compresses. Fan charts (the Bank of England's convention) summarize the same information as nested shaded bands at probability levels (e.g., 10–90%, 25–75%, 50–75%) — more readable than spaghetti for large path counts, but requiring the viewer to know that nested bands represent cumulative probability regions, not separate scenarios. Spaghetti plots work best with tens of paths and strong color/alpha control; beyond that, aggregation into fan charts or quantile ribbons is necessary.

### 3.2 Posterior predictive checks [ESTABLISHED]

A posterior predictive check (Rubin 1984) simulates replicated datasets $y^{\mathrm{rep}}$ from the posterior predictive distribution and compares them to the observed data — visually, by overlaying histograms, ECDFs, or time-series plots of replicated and observed data. Discrepancy displays — plotting a test statistic $T(y)$ against $T(y^{\mathrm{rep}})$ — quantify whether the observed statistic is extreme relative to replications. The visual power of PPCs is that model failure is often visible before it is statistically significant: a replicated histogram missing a bimodal feature, or replicated trajectories smoother than observed, reveals misfit that a single fit statistic would miss. The limitation is that PPCs can only detect failures in the dimensions checked — a model can pass on means and variances while failing on tail dependence.

### 3.3 Simulation envelopes and ensemble displays [EMERGING]

In computational statistics more broadly, simulation-based displays include: Monte Carlo standard error annotations (showing that a smooth-looking curve is estimated, not exact), bootstrap distribution displays (histograms of bootstrap estimates with the point estimate marked), and ensemble member plots for weather/climate forecasts. A common design error is plotting the ensemble mean as if it were a forecast — the mean of multimodal predictive distributions can fall in a region of low probability (e.g., the mean of a bimodal distribution lies between the modes). Displaying the full ensemble or its quantiles, not just the mean, is the statistically honest choice.

### 3.4 Hypothetical outcome plots and animated uncertainty [EMERGING]

Hullman, Resnick, and Adar (2015) demonstrated experimentally that hypothetical outcome plots — animated sequences showing individual plausible datasets or outcomes drawn from a model — communicate distributional uncertainty more accurately than static error bars or violin plots, because viewers perceive frequency of outcomes rather than having to decode interval geometry. The cost is substantial: animation is inaccessible to screen readers and static exports lose the information entirely; frame rate and transition design affect comprehension; and the number of frames determines whether rare outcomes appear at all. Where animation is impractical, the static analogue is a small-multiple grid of plausible outcomes or a quantile dotplot — displays that preserve the "count the outcomes" perceptual strategy without motion. For publication and reporting, static displays with explicit probability labels remain the safer default; animation belongs in exploratory and presentation contexts where its interpretive advantage can be verified with the actual audience.

## 4. Visual Analytics and Statistical Dashboards

### 4.1 Visual analytics workflows [EMERGING]

Visual analytics (Keim et al. 2008) integrates automated analysis with interactive visual interfaces in a closed loop: the analyst sees a display, selects a subset, the system recomputes statistics or models on the selection, and updates the display. For statistical work this formalizes what exploratory graphics already do informally — brushing a scatterplot to exclude outliers is a model refit triggered by visual selection. The epistemic danger is identical to that of interactive exploration generally (Chapter 89): every selection-and-refit cycle is a researcher degree of freedom, and dashboards that make refitting effortless can accelerate undisclosed model search. Documenting the sequence of selections, or separating exploration dashboards from confirmatory reporting, is the mitigation.

### 4.2 Statistical dashboards [ESTABLISHED]

Stephen Few's *Information Dashboard Design* (2006) established design rules for operational dashboards: the most important information occupies the most prominent position (top-left in left-to-right reading cultures); dashboards display only what is needed for the current decisions — "the fewer the numbers, the better"; comparisons should be made visually obvious through aligned scales and consistent baselines; and every number should have context (a target, a prior period, a threshold). For statistical dashboards specifically, Few's rules interact with statistical principles: a dashboard of point estimates without uncertainty intervals violates statistical communication norms; a dashboard of 30 metrics violates Few's own design rules. The synthesis is a dashboard that shows few quantities, each with its uncertainty and comparison baseline, arranged by decision priority.

### 4.3 Real-time and streaming displays [EMERGING]

Dashboards fed by streaming data add temporal-encoding problems: updating charts can induce change blindness (viewers miss updates), animated transitions can imply trends that are sampling noise, and real-time displays invite overreaction to noise (the "dashboard gambler's fallacy" — treating random fluctuation as signal). Best practice: distinguish signal from noise visually (control limits, smoothing with disclosed windows), avoid animating every update, and provide historical context so current values are read against baseline variation rather than in isolation.

## 5. Graphical Integrity: Misleading Graphics and Their Detection

### 5.1 Truncated axes and baseline effects [ESTABLISHED]

The most common distortion: bar charts and area charts with nonzero baselines exaggerate differences by making length differences larger than value differences. The rule established in Chapter 89 applies with full force here: position-encoded charts (line, scatter) may truncate the y-axis legitimately; length-encoded charts (bar, area, stacked) may not. A bar chart of values 98, 99, 100 on a 95–100 axis looks like a threefold difference. Detection: check whether the axis starts at zero for length-encoded marks; check whether the visual ratio of bar lengths matches the ratio of values.

### 5.2 Cherry-picking and selective time windows [ESTABLISHED]

Selecting a time window that flatters a trend — starting the x-axis just before a favorable event, ending just before an unfavorable one — is cherry-picking by axis. Related distortions: cherry-picking the metric (reporting the one of twenty KPIs that improved), cherry-picking the subgroup (reporting the treatment effect in the subgroup where it is largest), and stopping rules applied to visual displays (monitoring a chart until it "looks significant"). Detection requires the full context: the complete time series, all reported metrics, and the pre-specified analysis plan. A chart that cannot be interpreted without knowing what was excluded is suspect by construction.

### 5.3 Dual axes, area, and volume distortions [ESTABLISHED]

Dual-axis charts place two series on independent scales in one panel; because the vertical positions are arbitrary functions of scale choice, any apparent correlation or divergence between the series is an artifact of the chosen scales — two series can be made to "move together" or "diverge" by adjusting axis ranges. Tufte's recommendation is to use two panels with aligned x-axes (small multiples) rather than dual axes. Area distortions: 3-D pie charts, 3-D bar charts, and bubble charts encode magnitude in area or volume, but humans judge area and volume poorly — a sphere of twice the radius has eight times the volume, so 3-D encodings systematically exaggerate large values. The general rule from Cleveland and McGill (1984): position and length are decoded accurately; area, volume, angle, and color saturation are not. Any chart whose primary quantity is encoded in a low-accuracy channel invites misreading.

### 5.4 Detecting and preventing misleading graphics [ESTABLISHED]

A practical detection checklist: (1) does the axis baseline match the mark type (zero for bars, arbitrary for lines)? (2) are the units, time range, and denominators stated? (3) does the visual effect size match the data effect size (the lie factor)? (4) is the color scale perceptually uniform and labeled? (5) for dual-axis or multi-panel charts, are scales comparable or explicitly different? (6) is uncertainty shown, and is its type labeled? Prevention is institutional as much as technical: pre-registered analysis plans, documented plotting code (the grammar-of-graphics reproducibility argument from Chapter 89), review by a second analyst, and journal policies requiring underlying data or plotting scripts. Cairo's *The Truthful Art* (2016) argues that graphical integrity is an ethical obligation, not merely a technical one — the designer is responsible for how the graphic will be read, including by audiences who will never see the data.

## 6. Synthesis

Bayesian and simulation displays inherit the disclosure obligations of Chapter 96 with one addition: the Monte Carlo sampling step must itself be disclosed (number of draws, convergence diagnostics, seed where relevant). Posterior plots show distribution shape; MCMC diagnostics show whether the sampler reached it; predictive checks show whether the model reproduces the data's visible structure. At the applied layer, dashboards and visual analytics compress the exploratory loop into real time, which amplifies both the power and the risk of undisclosed researcher degrees of freedom. Graphical integrity — truncated axes, cherry-picking, dual axes, area distortions — is not a matter of taste but of measurable distortion, detectable by checking the encoding channel against the quantity it claims to represent.

## Conclusion / Synthesis

The second volume of advanced visualization covers displays whose content is generated rather than observed: posteriors and their diagnostics, simulated predictive paths, and replicated-data checks. These displays make uncertainty visible in ways point estimates cannot, but they require the viewer to understand that every element is an estimate of an estimate. The applied layer — visual analytics, dashboards, and the ethics of misleading graphics — turns these displays into instruments of decision and persuasion, where the same encoding principles that aid exploration can be inverted to deceive. The unifying principle across both volumes: a statistical graphic is a model rendered as geometry, and its integrity is measured by whether the geometry preserves the quantity of interest, at the resolution and scale at which the audience will actually read it.

## Cross-References

- Chapter 89 (Statistical Visualization Foundations and Visual Encoding; STAT-22-089)
- Chapter 96 (Advanced Statistical Visualization I — Density, Projection, and Model-Based Displays; STAT-22-096)
- Chapter on Bayesian inference and MCMC (Part VII and Part XVI; STAT-07-xxx, STAT-16-xxx)
- Chapter on communicating uncertainty and reporting standards (Part XXIV; STAT-24-xxx)

## References / Further Reading

- Betancourt, M. (2016). Diagnosing suboptimal cotangent disintegrations in HMC. *arXiv:1604.00695*.
- Cairo, A. (2016). *The Truthful Art: Data, Charts, and Maps for Communication*. New Riders.
- Few, S. (2006). *Information Dashboard Design: The Effective Visual Communication of Data*. O'Reilly.
- Healy, K. (2018). *Data Visualization: A Practical Introduction*. Princeton University Press.
- Hullman, J., & Diakopoulos, N. (2011). Visualization rhetoric: Framing effects in narrative visualization. *IEEE TVCG*, 17(12), 2231–2240.
- Keim, D., Andrienko, G., Fekete, J.-D., Görg, C., Kohlhammer, J., & Melançon, G. (2008). Visual analytics: Definition, process, and challenges. In *Information Visualization* (pp. 154–175). Springer.
- Kruschke, J. K. (2014). *Doing Bayesian Data Analysis* (2nd ed.). Academic Press.
- McInnes, L., Healy, J., & Melville, J. (2018). UMAP: Uniform manifold approximation and projection for dimension reduction. *arXiv:1802.03426*.
- Tufte, E. R. (1983). *The Visual Display of Quantitative Information*. Graphics Press.
- Tufte, E. R. (1990). *Envisioning Information*. Graphics Press.
- van der Maaten, L., & Hinton, G. (2008). Visualizing data using t-SNE. *JMLR*, 9, 2579–2605.
- Vehtari, A., Gelman, A., Simpson, D., Carpenter, B., & Bürkner, P.-C. (2021). Rank-normalization, folding, and localization: An improved R-hat for assessing convergence of MCMC. *Bayesian Analysis*, 16(2), 667–718.
- Wilkinson, L. (1999). *The Grammar of Graphics*. Springer.
