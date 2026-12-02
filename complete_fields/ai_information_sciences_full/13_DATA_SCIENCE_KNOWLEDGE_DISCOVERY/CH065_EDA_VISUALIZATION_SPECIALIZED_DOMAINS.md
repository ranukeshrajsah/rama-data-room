---
domain_id: AIIS-13-065
title: Exploratory Data Analysis, Visualization, Methods, and Specialized Domains
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div13-15
keywords: [EDA, exploratory data analysis, data visualization, visual analytics, causal inference, experiment design, dashboards, scientific data, geospatial data, time series, biomedical data]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/13_DATA_SCIENCE_KNOWLEDGE_DISCOVERY/CH065_EDA_VISUALIZATION_SPECIALIZED_DOMAINS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Exploratory Data Analysis, Visualization, Methods, and Specialized Domains

## Abstract

This chapter closes Division 13 by covering the interpretive and methodological stages of data science: exploratory data analysis (EDA) and visualization — how analysts generate and communicate hypotheses; the methodological core — experimental design, observational inference, predictive modeling discipline, and causal inference; reproducibility and communication practices; and specialized data domains (scientific, geospatial, time-series, graph, text, image/video/audio, biomedical, financial, public-sector). It provides formal results where they carry weight: the potential-outcomes framework for causal inference, identification assumptions, and estimator classes (regression adjustment, inverse probability weighting, matching, doubly robust estimation, instrumental variables, difference-in-differences, regression discontinuity), plus evaluation metrics for forecasting and classification. The chapter ends with data governance and domain-specific open problems, connecting to downstream retrieval, databases, and knowledge organization divisions.

## Keywords

EDA, data visualization, visual analytics, causal inference, potential outcomes, experiment design, reproducibility, dashboards, geospatial data, time series, biomedical data, financial data

## 1. Exploratory Data Analysis (EDA)

EDA is the disciplined search for structure before formal modeling — Tukey's original program [ESTABLISHED]. Core activities:

- **Univariate**: histograms, box plots, quantile plots — distributional shape, skew, outliers.
- **Bivariate**: scatter plots, grouped box plots, correlation matrices — pairwise relationships.
- **Multivariate**: scatterplot matrices, parallel coordinates, heatmaps, dimensionality reduction projections (PCA, t-SNE/UMAP).
- **Temporal**: time plots, seasonal decomposition, autocorrelation functions (ACF/PACF).

Formal diagnostics: skewness $\gamma_1 = E[(X-\mu)^3]/\sigma^3$, kurtosis, normality tests (Shapiro–Wilk, Anderson–Darling), and quantile-quantile plots [ESTABLISHED]. EDA informs modeling choices: transformation needs (log for multiplicative errors), heteroscedasticity handling, interaction suspects.

**Pitfalls**: visualizing aggregates hides heterogeneity (Simpson's paradox — trends reverse when conditioned on a confounder); cherry-picking plots inflates false discoveries; multiple comparisons apply to visual search too [ESTABLISHED]. Interactive visualization (visual analytics) addresses this by combining algorithmic detection with human judgment — see §2.

## 2. Data Visualization and Visual Analytics

### 2.1 Visualization grammars and types

Grammar of Graphics (Wilkinson) decomposes plots into data → aesthetic mappings → geometric objects → facets → coordinate systems → scales [ESTABLISHED]. Core types: bar/line for trends and comparisons; scatter for relationships; heatmaps for matrices; histograms/density plots for distributions; maps for spatial; network diagrams for graphs.

### 2.2 Design principles

- **Perceptual accuracy**: position on common scale is the most accurate channel; area and color are weaker [ESTABLISHED — Cleveland & McGill experiments].
- **Honesty**: truncated axes, dual axes, and 3D distortions mislead — Tufte's data-ink ratio and lie-factor critique [ESTABLISHED as design norms].
- **Uncertainty display**: error bars, confidence bands, and fan charts are essential for honest inference; research on uncertainty visualization (hypothetical outcome plots, quantile dotplots) shows improved calibration [EMERGING].

### 2.3 Dashboards and visual analytics

Dashboards aggregate KPIs for monitoring; visual analytics systems (e.g., Tableau/PowerBI-class tools plus custom systems) support the loop: overview → filter → drill → annotate, with the analyst in the reasoning loop [ESTABLISHED]. For AI systems, explainability interfaces increasingly use counterfactual visualizations and feature-attribution displays [EMERGING].

## 3. Methods: Experiment Design and Inference

### 3.1 Experimental design

Design principles [ESTABLISHED]: randomization removes confounding; blocking controls known nuisance variables; factorial designs estimate interactions; power analysis determines sample size ($n \approx (z_{1-\alpha/2} + z_{1-\beta})^2 \sigma^2 / \delta^2$ for two-group mean tests). Pre-registration prevents p-hacking. Sequential testing and multi-armed bandits adapt allocation under constraints [ESTABLISHED].

### 3.2 Observational inference

When experiments are infeasible, observational data require explicit causal assumptions — the **potential outcomes framework** (Neyman–Rubin): for unit $i$, $Y_i(1), Y_i(0)$ are potential outcomes under treatment/control; the individual effect $Y_i(1) - Y_i(0)$ is never fully observed; targets are population averages: ATE $= E[Y(1) - Y(0)]$, ATT $= E[Y(1) - Y(0) \mid T=1]$ [ESTABLISHED].

**Identification assumptions** [ESTABLISHED]:

- **SUTVA** (stable unit treatment value): no interference, no hidden versions of treatment.
- **Unconfoundedness / ignorability**: $\{Y(0), Y(1)\} \perp T \mid X$ — all confounders measured.
- **Positivity/overlap**: $0 < P(T=1 \mid X) < 1$ — every covariate profile has both treatment possibilities.

**Estimator families**:

- **Regression adjustment**: fit $E[Y \mid T, X]$ and average predictions under both treatments. Simple but extrapolates; sensitive to model misspecification.
- **Inverse probability weighting (IPW)**: weight by $1/e(X)$ or $1/(1-e(X))$ where $e(X) = P(T=1 \mid X)$ is the propensity score (Rosenbaum–Rubin). Unbiased if propensity model correct; high variance with extreme weights.
- **Matching**: pair treated/control units on $X$ or propensity score; estimand becomes ATT on the matched population.
- **Doubly robust / AIPW**: combines outcome and propensity models; consistent if *either* is correct — the modern default for robustness.
- **Instrumental variables**: when unmeasured confounding remains, a valid instrument $Z$ ($Z \to T$, $Z \perp$ confounders, exclusion restriction) identifies local effects via Wald estimand $\frac{E[Y \mid Z=1] - E[Y \mid Z=0]}{E[T \mid Z=1] - E[T \mid Z=0]}$.
- **Difference-in-differences**: parallel-trends assumption; DiD $= (\bar{Y}_{T,post} - \bar{Y}_{T,pre}) - (\bar{Y}_{C,post} - \bar{Y}_{C,pre})$.
- **Regression discontinuity**: treatment assigned by threshold in running variable; local randomization just above/below cutoff.

**Sensitivity analysis**: since ignorability is untestable, tools like Rosenbaum bounds and E-values quantify how strong unmeasured confounding would need to be to overturn conclusions [ESTABLISHED as practice].

### 3.3 Predictive vs causal vs descriptive

The three inferential goals require different discipline: prediction optimizes out-of-sample accuracy regardless of mechanism; causal inference targets intervention effects and requires design/assumptions; description summarizes without inferential claims. Confusing them — e.g., using predictive feature importance as causal evidence — is a pervasive error [ESTABLISHED].

## 4. Reproducibility, Notebooks, and Communication

- **Reproducibility spectrum**: replicability (same data/methods → same result), reproducibility (new data → same conclusion), generalizability (new settings → same conclusion) [ESTABLISHED].
- **Practices**: versioned code (git), environment capture (containers, lockfiles), seeded randomness, data versioning (DVC), automated pipelines, documented random seeds and hyperparameters.
- **Notebooks**: excellent for exploration, dangerous as production artifacts — stateful execution hides bugs; literate-programming discipline (clear cell order, no hidden state) mitigates [ESTABLISHED as practice].
- **Communication**: results should report uncertainty (CIs, not just point estimates), assumptions, and limitations; model cards and datasheets (Chapter 63) document provenance.

## 5. Specialized Data Domains

### 5.1 Scientific data

Instrumentation produces calibrated measurements (Chapter 62 §2.4); challenges: extreme dimensionality (images, spectra), domain-specific formats, and reproducibility across instruments. Self-describing formats and FAIR principles (Chapter 61) apply directly [ESTABLISHED].

### 5.2 Geospatial data

Vector (points/lines/polygons) and raster (grids, imagery) representations; coordinate reference systems (CRS) must be harmonized before analysis; operations: spatial joins, buffering, overlay, kriging/interpolation. Issues: projection distortion, MAUP (modifiable areal unit problem), privacy of location traces [ESTABLISHED].

### 5.3 Time-series data

Decomposition $Y_t = T_t + S_t + C_t + \epsilon_t$ (trend, seasonality, cycle, residual); stationarity requirements for ARIMA-class models; state-space models (Kalman filtering) unify forecasting and signal extraction; deep models (DeepAR, transformers) now dominate large-scale forecasting [ESTABLISHED]. Evaluation: rolling-origin backtesting, MASE, CRPS for probabilistic forecasts [ESTABLISHED].

### 5.4 Graph data

Covered algorithmically in Chapter 64 §7; domain issues: heterogeneous node/edge types, temporal graphs, and scale (billions of edges) [ESTABLISHED].

### 5.5 Text data

Tokenization, embeddings, and LLM-based representations dominate (Division 07); mining tasks: classification, NER, topic modeling, summarization. Issues: language coverage, code-switching, and bias in pretrained representations [ESTABLISHED].

### 5.6 Image/video/audio data

Computer vision and speech pipelines (Divisions 08, 07) provide representations; data issues: labeling cost, class imbalance, domain shift across sensors/conditions, and temporal redundancy in video [ESTABLISHED].

### 5.7 Biomedical data

Electronic health records, genomics, medical imaging, wearables. Challenges: extreme heterogeneity, privacy regulation (HIPAA/GDPR), rare-event outcomes, and the need for clinical validation beyond predictive metrics [ESTABLISHED]. Federated learning is motivated heavily by this domain [EMERGING].

### 5.8 Financial data

Tick-level market data (ultra-high frequency), alternative data, transaction records. Challenges: nonstationarity, adversarial dynamics, look-ahead bias in backtests, and regulatory constraints on data use [ESTABLISHED].

### 5.9 Public-sector data

Census, administrative records, open-government portals. Challenges: coverage gaps (hard-to-count populations), record linkage across agencies, and balancing transparency with privacy [ESTABLISHED].

## 6. Governance at the Analysis Stage

Analysis-stage governance includes: approved analysis plans for regulated studies, audit trails of queries and exports, differential-privacy budgets for public releases, and model risk management (validation, documentation, ongoing monitoring) required by financial regulators [ESTABLISHED]. The connection to Division 22 (AI Ethics, Law, Governance) is direct: data analysis is where governance policies meet practice.

## 7. Open Problems

- **Causal ML at scale**: combining flexible ML with valid causal identification (double/debiased ML, causal forests, heterogeneous treatment effects) is active research [EMERGING].
- **LLM-assisted analysis**: code-generating models accelerate EDA but introduce unverifiable steps; provenance tracking is immature [EMERGING].
- **Trustworthy visualization**: how to visualize model uncertainty and counterfactuals in ways users actually understand remains open [EMERGING].
- **Domain shift and foundation models**: whether general-purpose models reduce or amplify domain-specific data problems is contested [CONTESTED].

## 8. Worked Example: From EDA to Causal Estimate

A team analyzes whether a new onboarding flow improves 30-day retention. 40,000 users, half routed to the new flow by a non-random rollout (earlier users got old flow, later got new — plus opt-in bias). Trace the full analytical pipeline.

### 8.1 EDA reveals the confounding

Initial comparison: new-flow users retain at 42% vs old-flow 38% — a naive +4pp "effect." But EDA (§1) shows the groups differ systematically: new-flow users are younger (median age 29 vs 41), more mobile-heavy (68% vs 45%), and signed up more recently. Retention correlates strongly with all three — the +4pp is confounded, not causal [ESTABLISHED].

Visualization choices here matter (§2): a side-by-side histogram of age distributions (position-on-common-scale, the most accurate channel per Cleveland & McGill) reveals the shift immediately; a bar chart of retention by flow alone would have hidden it. This is the EDA→causal pipeline working as intended: visualization surfaces the confounding structure that summary statistics conceal.

### 8.2 Propensity score and overlap

Fit a propensity model $e(X) = P(T=1 \mid X)$ using age, platform, signup recency (§3.2). Diagnostics reveal a positivity problem (§3.2): users over 55 almost never received the new flow ($e(X) < 0.02$ for that subgroup) — the treatment wasn't offered to them. IPW with these extreme propensities produces enormous weights ($1/e$ up to 50×) and variance inflation; trimming or restricting to the overlap region (users with $0.1 < e(X) < 0.9$) is the standard remedy [ESTABLISHED]. The estimand quietly changes: from ATE (all users) to ATT-on-overlap (users who could plausibly have received either flow) — a distinction that must be reported, not buried.

### 8.3 Doubly robust estimation

The modern default combines outcome regression $\hat{\mu}_t(X) = E[Y \mid T=t, X]$ with IPW weights (§3.2): the AIPW estimator is consistent if *either* model is correct — protection against misspecification in either direction [ESTABLISHED]. On this data, outcome regression captures the age-retention nonlinear relationship; propensity weights correct residual imbalance; the doubly robust estimate lands at +2.1pp (95% CI: +0.8 to +3.4) — roughly half the naive estimate, and honestly uncertain.

### 8.4 Sensitivity and honesty

Ignorability is untestable (§3.2): an unmeasured confounder — say, intrinsic tech-savviness correlating with both flow exposure and retention — could explain part of the remaining +2.1pp. Rosenbaum bounds / E-values (§3.2) quantify the required confounding strength: an unobserved variable would need to increase odds of treatment by ~1.8× and affect retention by ~1.5× to nullify the result — plausible or implausible depending on domain knowledge [ESTABLISHED]. The honest report states the estimate, the assumptions, and the sensitivity bound — not just the point estimate.

### 8.5 Visualization of the result

The final communication uses the uncertainty-display practices of §2.2: a coefficient plot with confidence intervals (not a single number), a covariate-balance plot showing propensity-weighted vs raw group differences (demonstrating the weighting worked), and a sensitivity contour showing how the estimate degrades under hypothetical confounding. These visuals do argumentative work: they let a skeptical reader verify the analysis rather than trust it — the visual-analytics loop of §2.3 applied to inference communication.

### 8.6 Forecasting evaluation: a worked example

A retailer forecasts weekly demand for 500 SKUs. Model comparison (§5.3): naive seasonal (last year's same week), ARIMA, gradient-boosted trees, and a deep model (DeepAR-class). Evaluation uses rolling-origin backtesting — train through week $t$, forecast $t+1..t+4$, roll forward — avoiding look-ahead bias (§5.3) [ESTABLISHED]. Metrics: MASE (mean absolute scaled error — scaled by naive forecast error, so MASE < 1 beats naive) and CRPS for probabilistic forecasts (proper scoring rule rewarding calibrated uncertainty) [ESTABLISHED].

The results illustrate a persistent pattern: the deep model wins on aggregate MASE but loses on the top-20 revenue SKUs (where accuracy matters most) — aggregate metrics hide heterogeneity (§1's Simpson's-paradox warning applies to model evaluation too). The business decision isn't "which model is best" but "which model is best *for which SKUs*" — segment-level evaluation reveals that simple methods suffice for slow movers while complex methods earn their keep on fast movers [ESTABLISHED]. This is the EDA→modeling loop applied to model selection: visualize errors by segment before choosing globally [ESTABLISHED].

### 8.7 Geospatial analysis: the MAUP in action

Analyzing crime rates by neighborhood (§5.2): the modifiable areal unit problem means results depend on how boundaries are drawn — the same point data aggregated to census tracts vs police beats vs custom grids yields different spatial patterns and different statistical conclusions [ESTABLISHED]. A hotspot that appears significant at tract level may dissolve at beat level (ecological fallacy — inferring individual behavior from aggregates). The analyst's choices — which boundaries, which scale, which projection — are *modeling decisions* disguised as preprocessing [ESTABLISHED]. Defenses: sensitivity analysis across aggregations, kernel density estimation (scale-free), and explicit acknowledgment that spatial units are constructs, not natural kinds [ESTABLISHED]. This connects to §5.2's privacy concern: fine-grained location data enables re-identification even when "anonymized" — another reason spatial analysis requires governance (§6) [ESTABLISHED].

### 8.8 The reproducibility checklist, operationalized

A minimal reproducibility audit for the onboarding-flow analysis (§8): (a) data version — is the extract dated and hashed? (b) code — is the analysis in version control with a lockfile? (c) randomness — are seeds fixed for propensity model and bootstrap CIs? (d) environment — does a container reproduce the results? (e) documentation — do the assumptions (ignorability, overlap) appear in the report? Each check maps to a failure mode: unversioned data → results change silently; unfixed seeds → CIs differ across runs; undocumented assumptions → reviewers can't assess validity [ESTABLISHED]. The checklist is deliberately boring — reproducibility is a discipline of unglamorous hygiene, not a technical breakthrough [ESTABLISHED].

### 8.9 Causal forests for heterogeneous effects

The onboarding analysis (§8.2–8.4) estimates a single average effect — but the effect likely varies: mobile users may benefit more than desktop, new users more than veterans. Causal forests (§3.2, Athey & Imbens) extend random forests to treatment-effect estimation: each tree splits to maximize treatment-effect heterogeneity rather than outcome prediction, producing estimates of $\tau(x) = E[Y(1) - Y(0) \mid X = x]$ across covariate space [ESTABLISHED]. On the onboarding data, a causal forest might reveal the new flow helps mobile users (+4pp) but slightly hurts desktop power users (−1pp) — information invisible to the ATE and directly actionable for rollout decisions. The catch: heterogeneous-effect estimates have wider confidence intervals and require larger samples; and the ignorability/positivity assumptions (§3.2) apply *within each leaf* — positivity violations concentrate exactly where heterogeneity is largest (subgroups rarely treated) [ESTABLISHED]. This is why causal ML remains an active research area (§7): the methods exist, but validating that estimated heterogeneity is real rather than noise requires the same discipline as any mined pattern (Chapter 64 §10) [EMERGING].

### 8.10 EDA as hypothesis generation, formalized

Tukey's original framing (§1) casts EDA as *exploratory* — generating hypotheses for confirmatory testing — but modern practice often blurs the boundary: the same analyst who spots a pattern in a scatterplot also tests it formally, inflating Type I error through researcher degrees of freedom [ESTABLISHED]. The formal remedy is *data splitting*: use one portion for exploration (unrestricted search), hold out another for confirmation (pre-specified tests). When data are scarce, alternatives include: Bonferroni-style correction for the number of patterns examined; cross-validation that penalizes adaptive analysis; and preregistration of the analysis plan before touching data (§3.1) [ESTABLISHED]. The deeper point: EDA is not "unscientific" — it is *generative*, and its outputs are hypotheses whose confirmation requires a separate evidentiary step. Confusing the two stages is the most common statistical error in applied data science [ESTABLISHED].

## 9. Conclusion / Synthesis

Division 13 has traced the data-science pipeline end-to-end: foundations (61) → acquisition (62) → preparation (63) → mining (64) → interpretation and methods (65). Its core lessons: data are representations with biases baked in at collection; preparation is where errors are born; mining finds hypotheses, not facts; EDA and visualization are where human judgment enters; and causal inference provides the only principled route from association to intervention — with assumptions that must be stated, tested where possible, and defended where not. The formal apparatus developed here (sampling variance, missing-data mechanisms, support/confidence, information gain, potential outcomes, propensity scores) recurs across the corpus wherever data meets decision-making.

## Cross-References

- Chapter 61 (Data Foundations and the Data Lifecycle; AIIS-13-061) — lifecycle and data types underlying all analysis.
- Chapter 63 (Data Preparation; AIIS-13-063) — cleaning and labeling feeding EDA and modeling.
- Chapter 64 (Data Mining; AIIS-13-064) — algorithmic pattern discovery interpreted here.
- Chapter 66 (Foundations of Information; AIIS-14-066) — entropy-based information measures underlying information gain and MDL.
- Chapter 76+ (Information Retrieval, Databases; AIIS-16/17 ranges) — downstream consumption of prepared, analyzed data.

## References / Further Reading

- Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley.
- Wilkinson, L. (2005). *The Grammar of Graphics*, 2nd ed. Springer.
- Cleveland, W. S., & McGill, R. (1984). *Dynamic Graphics for Statistics*. Wadsworth.
- Imbens, G. W., & Rubin, D. B. (2015). *Causal Inference for Statistics, Social, and Biomedical Sciences*. Cambridge UP.
- Hernán, M. A., & Robins, J. M. (2020). *Causal Inference: What If*. Chapman & Hall/CRC.
- Rosenbaum, P. R., & Rubin, D. B. (1983). "The Central Role of the Propensity Score." *Biometrika*, 70(1), 41–55.
- Athey, S., & Imbens, G. (2016). "Recursive Partitioning for Heterogeneous Causal Effects." *PNAS*, 113(27), 7353–7360.
- Blei, D. M. (2014). "Build, Compute, Critique, Repeat: Data Analysis with Latent Variable Models." *Annual Review of Statistics*, 1, 203–232.
