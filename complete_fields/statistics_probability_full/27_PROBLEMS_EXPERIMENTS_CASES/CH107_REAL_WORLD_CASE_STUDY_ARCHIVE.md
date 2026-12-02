---
domain_id: STAT-27-107
title: Real-World Case-Study Archive — Documented Studies Across Medicine, Economics, Climate, Engineering, Education, Social Science, Government and Computing
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p27
keywords: [case studies, Fisher iris, Student t-test, Framingham Heart Study, NHANES, John Snow cholera, control charts, randomization, survival analysis, causal inference, real-world statistics]
evidence_labels: [ESTABLISHED, HISTORICAL]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/27_PROBLEMS_EXPERIMENTS_CASES/CH107_REAL_WORLD_CASE_STUDY_ARCHIVE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Real-World Case-Study Archive — Documented Studies Across Medicine, Economics, Climate, Engineering, Education, Social Science, Government and Computing

## Abstract

This chapter archives real, documented case studies of statistical practice — not hypothetical illustrations. Each entry states the research question, data provenance, study design, key assumptions, analysis workflow, headline results, uncertainty quantification, limitations, alternative analyses, reproducibility status, and lessons. Cases span medicine (Fisher's iris, Student's t-test, Framingham Heart Study), public health (John Snow's cholera investigation, NHANES), economics and finance (Fama–MacBeth methodology, actuarial ruin), climate science (instrumental temperature trends), engineering and quality (Shewhart control charts, the Challenger O-ring investigation), education and psychometrics (Spearman's g), social and demographic science (voter turnout and census estimation), government and policy (the Moving to Opportunity and Progresa randomized experiments), business operations (airline yield management), computing and AI (MNIST digit recognition), and risk and reliability (Halley's life table, space-shuttle risk assessment). Together they demonstrate how statistical methods are actually deployed — including their failures — in the domains catalogued by Parts XVIII–XX.

## Keywords

Case studies, Fisher iris, Student t-test, Framingham Heart Study, NHANES, John Snow, control charts, randomization, survival analysis, causal inference.

## 1. How to Read a Case Entry

Each case below uses a fixed skeleton: **Question** (estimand), **Data** (provenance and size), **Design** (sampling/experiment), **Assumptions** (what must hold), **Workflow** (analysis steps), **Results** (quantitative headline), **Uncertainty** (intervals/tests), **Limitations**, **Alternatives**, **Reproducibility**, **Lessons**. Entries are compressed where the methodological detail lives in the cited corpus chapters; the point here is the *arc* from question to consequence. [ESTABLISHED]

## 2. Medicine and Clinical Statistics

### 2.1 Fisher's Iris Data (1936) — the canonical classification dataset

- **Question:** Can iris flowers be classified into three species (*setosa*, *versicolor*, *virginica*) from four morphological measurements (sepal length/width, petal length/width)?
- **Data:** 150 observations, 50 per species, measured by Edgar Anderson; published by Ronald Fisher in "The use of multiple measurements in taxonomic problems" (*Annals of Eugenics*, 1936).
- **Design:** Observational — deliberately collected measurements, not a probability sample of all irises.
- **Assumptions:** Species labels are correct; measurements are precise; the four variables carry species information.
- **Workflow:** Fisher introduced linear discriminant analysis (LDA) to find the projection maximizing between-species separation relative to within-species variance; modern workflows add logistic regression, k-NN, random forests, SVMs.
- **Results:** *setosa* is linearly separable on petal dimensions alone; *versicolor* and *virginica* overlap — even Fisher's optimal discriminant misclassifies a small fraction, and modern ML achieves ~95–97% cross-validated accuracy.
- **Uncertainty:** LDA provides posterior class probabilities and error-rate estimates; resubstitution error understates generalization — cross-validation is required.
- **Limitations:** The data are a curated, nearly noise-free benchmark; real botanical classification involves continuous variation, hybridization, and measurement error absent here. Species are fixed groups, not random draws.
- **Alternatives:** Quadratic discriminant analysis (heteroscedastic covariances), logistic regression, nonparametric classifiers, Bayesian hierarchical models for taxonomic uncertainty.
- **Reproducibility:** The dataset is public domain (bundled in R `datasets`, scikit-learn, UCI); Fisher's original 1936 paper is digitized; every standard software reproduces the discriminant coefficients.
- **Lessons:** Even the cleanest real dataset teaches the central statistical lesson — perfect classification is rare; overlap is a property of the populations, not a failure of the method.

### 2.2 Student's t-Test (1908) — inference with estimated variance

- **Question:** Does a small-sample mean differ from a hypothesized value when the population variance is unknown?
- **Data:** William Sealy Gosset, working as "Student" at Guinness Brewery, analyzed yeast cell counts and chemical data in small batches (documented in his 1908 paper "The probable error of a mean," *Biometrika*).
- **Design:** Independent small samples; normal population assumed; variance estimated from the same data.
- **Assumptions:** i.i.d. normal observations; the $t$ statistic $T = \bar X/(S/\sqrt{n})$ follows Student's $t$ distribution with $n-1$ df — derived by Gosset via geometric/algebraic arguments and Monte Carlo verification.
- **Workflow:** Compute $T$; compare to $t_{n-1}$ critical values or $p$-value.
- **Results:** Gosset showed the correct null distribution has heavier tails than the normal; using normal critical values at small $n$ inflates Type-I error (e.g., nominal 5% test actually rejects ~8–10% at $n=5$).
- **Uncertainty:** Exact under normality; robust approximately for moderate non-normality at $n \ge 30$ (Berry–Esseen bounds the error).
- **Limitations:** Sensitive to outliers at very small $n$; assumes independence — clustered or longitudinal data require mixed models.
- **Alternatives:** Wilcoxon signed-rank (nonparametric), bootstrap CIs, permutation tests.
- **Reproducibility:** Gosset's original papers and tables are published; `t.test` in R and `scipy.stats.ttest_1samp` reproduce every textbook example.
- **Lessons:** The most-used test in statistics exists because one brewer needed to decide whether a small batch differed from spec — statistical methodology born from industrial quality control (CH024, CH067).

### 2.3 The Framingham Heart Study (1948– ) — cohort risk modeling

- **Question:** What lifestyle and biometric factors predict coronary heart disease, and can individual risk be quantified prospectively?
- **Data:** Original cohort of 5,209 residents of Framingham, Massachusetts, enrolled 1948; biennial exams through 1969, offspring cohort enrolled 1971, third generation 2002 — over 15,000 participants total across generations.
- **Design:** Prospective observational cohort — not randomized; exposure (smoking, cholesterol, blood pressure) measured before outcomes.
- **Assumptions:** Representativeness of Framingham (largely white, suburban New England) limits transportability; confounding controlled by measured covariates only.
- **Workflow:** Cox proportional-hazards models for time-to-first CHD event; logistic models for 10-year risk prediction; landmark Framingham Risk Score (D'Agostino et al., 2008, *Circulation*).
- **Results:** Identified smoking, hypertension, elevated cholesterol, diabetes, and age as dominant risk factors — transforming CHD from "mystery" to quantifiable risk; risk-score C-statistic ~0.75–0.80.
- **Uncertainty:** Hazard ratios with confidence intervals; risk scores carry calibration uncertainty across populations.
- **Limitations:** Observational — residual confounding possible; cohort is homogeneous, so scores miscalibrate in other populations without recalibration; treatment era changed (statins, antihypertensives).
- **Alternatives:** Mendelian randomization for causal claims; machine-learning risk models (gradient boosting) with recalibration; competing-risks models for non-CHD mortality.
- **Reproducibility:** Framingham data are available to qualified investigators via NHLBI BioLINCC; published risk equations are fully specified and implementable.
- **Lessons:** The canonical demonstration that a well-designed observational cohort — exposure before outcome, repeated measurement, long follow-up — can establish risk factors that later randomized trials (e.g., statin trials) confirm causally.

## 3. Public Health and Epidemiology

### 3.1 John Snow and the 1854 Cholera Outbreak — natural experiment before "statistics"

- **Question:** Is cholera transmitted by contaminated water or by "miasma" (bad air)?
- **Data:** Death locations of ~616 cholera deaths in Soho, London, August–September 1854; pump-handle counts; the Broad Street pump's service area.
- **Design:** Spatial mapping and a natural experiment — households served by the Broad Street pump vs. neighboring pumps.
- **Assumptions:** Address of death approximates residence; water-company service areas define exposure.
- **Workflow:** Dot map of deaths (the famous map); comparison of cholera mortality across water companies (Lambeth vs. Southwark & Vauxhall); removal of the pump handle on September 8, 1854, after which cases collapsed.
- **Results:** Deaths concentrated around the Broad Street pump; Southwark & Vauxhall customers died at ~14× the rate of Lambeth customers (who received cleaner water); cases ceased after handle removal.
- **Uncertainty:** Snow quantified rates but had no formal significance testing (pre-Fisher); the evidence was overwhelming on magnitude and mechanism.
- **Limitations:** Ecological and observational; the handle removal was not randomized; some deaths attributed to other pumps.
- **Alternatives:** Modern spatial statistics (kernel density, scan statistics, Besag–Newell) would formalize the cluster detection — Part XIII methods applied retrospectively.
- **Reproducibility:** Snow's *On the Mode of Communication of Cholera* (1855) is public domain; the map and data tables are reprinted in every epidemiology text.
- **Lessons:** Statistics begins with disciplined data collection and comparison — Snow's "experiment" was a quasi-experiment whose logic anticipated randomization, propensity thinking, and spatial epidemiology by a century (CH019, CH067).

### 3.2 NHANES — complex survey inference at national scale

- **Question:** What are the health and nutritional characteristics of the U.S. population, and how do they change over time?
- **Data:** National Health and Nutrition Examination Survey — continuous cross-sectional samples of ~5,000–10,000 persons per cycle since 1999 (earlier cycles from 1960), combining interviews, physical exams, and biospecimens.
- **Design:** Multistage probability sample — counties, blocks, households, persons — with deliberate oversampling of minorities, low-income, and older adults.
- **Assumptions:** The sampling frame covers the non-institutionalized civilian population; nonresponse is handled by weighting; measurements are standardized across Mobile Examination Centers.
- **Workflow:** Sampling weights = base weight × nonresponse adjustment × post-stratification to census totals; all estimates use Taylor-series linearization or replicate (jackknife/bootstrap) variance estimation; subgroup analyses require special handling of sparse cells.
- **Results:** Tracks national trends — declining smoking, rising obesity prevalence (from ~10% in 1960 to ~42% in 2018), widespread vitamin D insufficiency — each a weighted national estimate with confidence intervals.
- **Uncertainty:** Design effects (DEFF) often 1.5–3 mean effective sample sizes far below nominal; replicate variance methods account for the complex design.
- **Limitations:** Excludes institutionalized populations; self-reported measures (diet, activity) carry measurement error; weights can be unstable in small domains.
- **Alternatives:** Small-area estimation (Fay–Herriot) for county-level estimates; linkage to administrative records to reduce nonresponse bias.
- **Reproducibility:** NHANES public-use files are freely downloadable with documented weights; the CDC tutorial series reproduces standard analyses in R and SAS.
- **Lessons:** Official statistics is inference under a *designed* sample — ignoring weights or design effects produces confidently wrong national estimates; this is the practical content of CH019–CH020.

## 4. Economics and Finance

### 4.1 Fama–MacBeth Methodology (1973) — two-pass regression for asset pricing

- **Question:** Do stocks with higher beta earn higher average returns, as the CAPM predicts?
- **Data:** Monthly returns on NYSE stocks, 1926–1965 (~30 years, thousands of securities); Fama and MacBeth, "Risk, return, and equilibrium" (*JPE*, 1973).
- **Design:** Two-pass procedure — first-pass time-series regressions of each stock's excess returns on market excess returns to estimate betas; second-pass cross-sectional regressions of average returns on betas each month.
- **Assumptions:** Betas are stable within the estimation window; cross-sectional regression errors may be correlated (handled by Fama–MacBeth standard errors from the time series of monthly coefficients).
- **Workflow:** Estimate betas per security; run monthly cross-sectional regressions $R_{it}^e = \gamma_{0t} + \gamma_{1t}\hat\beta_i + \varepsilon_{it}$; average the $\hat\gamma_{1t}$ over months; inference from the time-series variation of $\hat\gamma_{1t}$.
- **Results:** The market-risk premium estimate was positive but with large uncertainty; later Fama–French work showed size and value factors dominate — the CAPM's single-factor failure.
- **Uncertainty:** Fama–MacBeth standard errors correct for cross-correlation of residuals — the methodological contribution that made two-pass inference valid.
- **Limitations:** Generated-regressor problem (betas estimated, not observed); betas are unstable; the method assumes linear factor structure.
- **Alternatives:** GMM estimation of the stochastic discount factor; Bayesian hierarchical factor models; panel regressions with fixed effects.
- **Reproducibility:** CRSP data are restricted but the methodology is fully published; replications exist in open data (Kenneth French's data library is public).
- **Lessons:** Econometrics' characteristic problem — parameters estimated in one stage feeding inference in another — required a purpose-built variance estimator; methodology papers are as important as findings (CH068).

### 4.2 Actuarial Ruin Theory — probability of insolvency

- **Question:** What is the probability that an insurer's surplus ever falls below zero, given premium income and claim randomness?
- **Data:** Not a dataset but a mathematical framework applied to portfolios — Cramér–Lundberg model (early 1900s), later collective risk models with heavy-tailed claims.
- **Design:** Sparre Andersen / Cramér–Lundberg: claims arrive as Poisson process, claim sizes i.i.d.; surplus $U(t) = u + ct - \sum S_i$; ruin probability $\psi(u) = P(\inf_t U(t) < 0)$.
- **Assumptions:** Poisson arrivals, i.i.d. claims, constant premium rate $c > \lambda E[S]$ (positive loading); light-tailed claims for classical results.
- **Workflow:** Pollaczek–Khinchine formula $\psi(u) = (1-\rho)\sum_{n\ge1}\rho^n \overline{F_I^{*n}}(u)$ where $F_I$ is the integrated-tail (equilibrium) distribution and $\rho = \lambda E[S]/c < 1$; heavy-tailed claims give subexponential ruin asymptotics $\psi(u) \sim \frac{\rho}{1-\rho}\overline{F_I}(u)$.
- **Results:** Ruin probability decreases with initial surplus $u$; the adjustment coefficient $R$ governs exponential decay under light tails; heavy tails (Pareto claims) produce much fatter ruin probabilities — the mathematical reason reinsurance exists.
- **Uncertainty:** Exact formulas for exponential claims; simulations and asymptotics otherwise; parameter uncertainty in $\lambda, F$ propagates directly.
- **Limitations:** Real claims are clustered, seasonally varying, and dependent — violating Poisson/i.i.d. assumptions; modern work uses Cox processes and shot-noise models.
- **Alternatives:** Simulation (importance sampling for rare ruin events — Experiment 4.2 of CH106); collective risk models; modern ruin theory with dependence.
- **Reproducibility:** Classical results are in every risk theory text; simulation code is standard.
- **Lessons:** Ruin theory is probability applied to survival — the same mathematics governs gambler's ruin, queue overflow, and capital adequacy regulation (Solvency II, Basel) (CH012-adjacent, CH063, Part XII).

## 5. Climate and Environmental Science

### 5.1 Instrumental Temperature Trends — detecting signal in noisy, autocorrelated data

- **Question:** Has global mean surface temperature risen, and by how much, given measurement noise, missing data, and natural variability?
- **Data:** Global Historical Climatology Network (GHCN), Berkeley Earth, HadCRUT5, NOAA MLOST — thousands of land stations plus ocean buoys/satellite-era SSTs, records from ~1850 to present.
- **Design:** Observational time series with heterogeneous coverage — early decades sparse and Northern-Hemisphere-weighted; modern era dense.
- **Assumptions:** Station records are homogenized (adjusted for station moves, instrument changes, urbanization bias); grid-cell averaging with area weighting; natural variability modeled as autocorrelated noise.
- **Workflow:** Quality control and homogenization; grid averaging; trend estimation via OLS with Newey–West (HAC) standard errors or state-space models accounting for autocorrelation; fingerprint attribution comparing observed patterns to model simulations with/without forcing.
- **Results:** Best estimate ~+1.1–1.2°C above pre-industrial (1850–1900 baseline) as of ~2020; trend ~0.18–0.20°C/decade since 1981; attribution studies conclude human influence is the dominant cause (IPCC AR6, 2021).
- **Uncertainty:** Trend uncertainty dominated by coverage gaps and natural variability, not measurement error; confidence intervals widen for early periods; multiple independent datasets (GHCN, Berkeley, HadCRUT, ERA5 reanalysis) agree within uncertainty — robustness through triangulation.
- **Limitations:** Urban heat island effects (mitigated by homogenization but residual concerns remain); ocean coverage improved only with satellites; "global mean" is an area-weighted construct sensitive to polar extrapolation.
- **Alternatives:** Bayesian hierarchical models combining stations; optimal fingerprinting; comparison with climate-model ensembles; satellite-era Microwave Sounding Unit records as independent check.
- **Reproducibility:** All major datasets are public (NOAA, UK Met Office, Berkeley Earth); IPCC assessment reports document every method; Berkeley Earth is fully open.
- **Lessons:** Climate statistics is inference under *dependent, heterogeneous, evolving* data — the methods (HAC errors, homogenization, multi-dataset triangulation, model-data fingerprinting) are the toolkit of Parts X and XIII applied at planetary scale (CH037–CH040, CH049).

## 6. Engineering, Quality and Reliability

### 6.1 Shewhart Control Charts (1924) — statistical process control

- **Question:** When does a production process deviate from its stable state — i.e., when does variation signal a *cause* rather than common-cause noise?
- **Data:** Walter Shewhart at Bell Telephone Laboratories analyzed telephone manufacturing quality data — the empirical discovery that process variation has two components: chance causes (inherent) and assignable causes.
- **Design:** Retrospective analysis of production data; development of control-chart methodology.
- **Assumptions:** A stable process has variation consistent with a statistical model (initially normal with known parameters); assignable causes shift the distribution.
- **Workflow:** Compute center line and control limits (typically ±3σ); plot subgroup statistics (means for $\bar X$ charts, ranges for $R$ charts); signals = points outside limits or runs patterns.
- **Results:** Control charts became the foundation of industrial quality — Shewhart's insight that *some variation is inevitable and must be distinguished from change* transformed manufacturing.
- **Uncertainty:** Control limits are probabilistic statements — 3σ limits give ~0.27% false-alarm rate per point for normal data; run rules trade sensitivity for false alarms.
- **Limitations:** Assumes approximate normality (robust versions exist); subgrouping requires rational subgroup design; modern processes often have autocorrelation violating independence.
- **Alternatives:** CUSUM and EWMA charts (more sensitive to small shifts); multivariate charts (Hotelling $T^2$); machine-learning change detection.
- **Reproducibility:** Shewhart's 1931 book *Economic Control of Quality of Manufactured Product* is public domain; every SPC textbook reproduces the methods.
- **Lessons:** Quality control is sequential hypothesis testing — Shewhart invented the concept decades before Wald's sequential analysis; the chart is a real-time $p$-value monitor (CH024, CH082).

### 6.2 The Challenger O-Ring Investigation (1986) — regression under incomplete data

- **Question:** Did low temperature cause O-ring failure on the January 28, 1986, launch, and was the risk knowable beforehand?
- **Data:** O-ring erosion/incident data from previous Space Shuttle launches (documented in the Rogers Commission report, 1986); launch temperatures for each flight.
- **Design:** Retrospective analysis — Feynman's appendix to the Rogers Commission plotted O-ring damage vs. launch temperature; Boisjoly and Thiokol engineers had flagged cold-weather risk.
- **Assumptions:** Temperature is the relevant predictor; damage incidents are the observable (but imperfect) proxy for failure risk; launches at moderate temperatures provide limited extrapolation.
- **Workflow:** Scatter plot of O-ring incidents vs. temperature; recognition that all launches with incidents occurred below ~65°F while launches above ~70°F had none; logistic-type reasoning about the failure probability at 31°F (launch temperature).
- **Results:** The data showed a clear temperature-damage relationship; the engineers' concern was documented in memos before launch; management overrode it. Post-accident analysis confirmed cold temperatures embrittled the O-rings.
- **Uncertainty:** Small sample of launches, damage is a proxy not the failure event itself, and extrapolation to 31°F was far outside the observed range — the statistical case was strong on direction but weak on precise probability.
- **Limitations:** The proxy variable (erosion) is not the failure mechanism; confounding by mission profile; no formal power analysis of what the data could show.
- **Alternatives:** Bayesian updating with engineering prior on O-ring performance; accelerated-life testing of O-ring materials at temperature; formal reliability models.
- **Reproducibility:** The Rogers Commission report and Feynman's appendix are public; the data are reprinted in many textbooks and the `faraway`/engineering statistics literature.
- **Lessons:** The canonical case of statistics subordinated to organizational pressure — the data were adequate to show *direction* of risk but the decision-makers wanted certainty; also a lesson in extrapolation: the launch temperature was far outside the data range, where no statistical model can be trusted (CH024, CH068, Part XII).

## 7. Education, Psychology and Psychometrics

### 7.1 Spearman's g (1904) — factor analysis born from correlation matrices

- **Question:** Do diverse mental tests correlate because they all measure a single general intelligence factor?
- **Data:** Charles Spearman analyzed correlation matrices among schoolchildren's scores on diverse tests (classics, French, mathematics, pitch discrimination, etc.), published in "General intelligence, objectively determined and measured" (*AJPS*, 1904).
- **Design:** Observational — existing test scores among students; no experimental manipulation.
- **Assumptions:** Tests measure latent traits; correlations reflect common cause; the tetrad differences (differences of correlation products) vanish under a one-factor model.
- **Workflow:** Compute correlation matrix; observe that all correlations are positive ("positive manifold"); apply tetrad-difference criterion; extract first principal factor (later factor analysis).
- **Results:** Spearman proposed the two-factor theory — general intelligence $g$ plus specific abilities $s$; laid the foundation of factor analysis, later generalized by Thurstone's multiple factors and modern SEM.
- **Uncertainty:** Correlations had sampling error; Spearman's tetrad criterion was approximate; later work showed the one-factor model is too simple (hierarchical, bifactor models fit better).
- **Limitations:** Correlation is not causation — $g$ could reflect test-taking ability, motivation, or schooling rather than "intelligence"; the reification of $g$ remains contested.
- **Alternatives:** Exploratory factor analysis, confirmatory factor analysis/SEM, item response theory (IRT) models of latent traits, bifactor models.
- **Reproducibility:** Spearman's 1904 paper is public domain; modern replications use open educational datasets.
- **Lessons:** Latent-variable modeling begins here — the move from observed correlations to unobserved constructs is the origin of psychometrics, SEM, and the entire latent-trait literature (CH032, CH075, Part VIII).

## 8. Social, Demographic and Political Science

### 8.1 Voter Turnout and Survey Nonresponse — measuring a moving target

- **Question:** What fraction of eligible voters actually vote, given that surveys both under-sample and misreport turnout?
- **Data:** Administrative voting records (validated turnout) vs. survey self-reports — the divergence is documented across decades of American National Election Studies (ANES) and validated-voter studies.
- **Design:** Comparison of two measurement systems — administrative records (near-truth) vs. survey recall.
- **Assumptions:** Administrative records are accurate but may miss provisional ballots or have address-matching errors; survey respondents misremember or misreport due to social desirability.
- **Workflow:** Match survey respondents to voter files; compare reported vs. validated turnout; decompose the gap into nonresponse bias, measurement error, and social-desirability bias.
- **Results:** Survey-reported turnout overstates actual turnout by 10–20 percentage points; validated turnout in U.S. presidential elections is ~55–65% of eligible voters, not the 70–80% surveys suggest.
- **Uncertainty:** Match rates and address errors propagate; validated studies themselves have selection (only matched respondents analyzable).
- **Limitations:** Administrative data quality varies by state; "eligible voter" denominator is itself estimated; international comparisons compound these problems.
- **Alternatives:** Capture–recapture methods for hard-to-count populations; Bayesian models combining multiple imperfect measures; list experiments for sensitive behaviors.
- **Reproducibility:** ANES and validated-voter datasets (e.g., Ansolabehere & Hersh, *U.S. Census/Brookings* data) are publicly archived; methodology papers document the corrections.
- **Lessons:** The gap between what people say and what they do is a measurement-error problem — social desirability bias is a systematic, directional error that no sample size fixes (CH075, CH076).

## 9. Government, Policy and Official Statistics

### 9.1 Moving to Opportunity (MTO) — a randomized housing experiment

- **Question:** Does moving from high-poverty to low-poverty neighborhoods improve adult and child outcomes?
- **Data:** ~4,600 families in five U.S. cities randomized by HUD (1994–1998) to receive housing vouchers usable only in low-poverty neighborhoods vs. control group; long-term follow-up through 2010+.
- **Design:** Three-arm randomized trial — experimental voucher (low-poverty), Section 8 voucher (any neighborhood), control; intent-to-treat primary analysis.
- **Assumptions:** Randomization balances confounders; compliance is imperfect (voucher take-up ~60%); outcomes measured years later.
- **Workflow:** ITT estimates of voucher offer; treatment-on-treated via randomization-based instrumental variables (offer as instrument for move); adjustment for baseline covariates for precision.
- **Results:** Adults in the experimental group showed improved mental health and subjective well-being but no significant earnings effects; children who moved before adolescence showed better college attendance and lower teen pregnancy rates — effects concentrated in the young.
- **Uncertainty:** ITT confidence intervals wide for earnings; complier effects identified only for compliers; multiple outcomes raise multiple-testing concerns (handled by pre-specified primary outcomes).
- **Limitations:** Noncompliance dilutes ITT; long horizon invites attrition and historical confounding; five-city sample limits generalizability.
- **Alternatives:** Per-protocol analysis (biased); bounds under monotonicity; modern ML-based heterogeneous treatment effect estimation (causal forests) to find who benefits.
- **Reproducibility:** MTO data are public via HUD/ICPSR; the Chetty, Hendren, and Katz (2016, *AER*) analysis is the canonical modern reanalysis.
- **Lessons:** The gold standard of causal inference in the social sciences — randomization solves confounding that observational studies cannot, but noncompliance and long horizons reintroduce statistical complexity (CH033–CH036, CH067-adjacent).

### 9.2 Progresa/Oportunidades — conditional cash transfers as randomized policy

- **Question:** Do cash transfers conditioned on school attendance and health visits improve education and health outcomes among poor Mexican households?
- **Data:** ~24,000 households in 506 communities randomized by village-level phased rollout (1997–) — the program's design created an experiment by accident of implementation logistics.
- **Design:** Cluster-randomized by locality; treatment villages received Progresa grants conditional on children attending school and families using preventive health services.
- **Assumptions:** Village randomization balances village-level confounders; household-level outcomes measured before/after; attrition modest.
- **Workflow:** Difference-in-differences and fixed-effects estimators comparing treatment vs. control villages over time; instrumental variables for actual participation; cost-effectiveness analysis.
- **Results:** Increased school enrollment (especially girls), reduced child illness, improved nutrition (height-for-age); became the model for CCT programs worldwide (Bolsa Família, etc.).
- **Uncertainty:** Cluster-level inference required (only ~500 clusters); intraclass correlation inflates standard errors; spillover effects within villages possible.
- **Limitations:** External validity — results from poor rural Mexico may not transfer to urban or middle-income settings; Hawthorne effects (being studied) possible.
- **Alternatives:** Regression discontinuity at eligibility thresholds; synthetic control for non-randomized scale-ups; meta-analysis across CCT evaluations.
- **Reproducibility:** Progresa evaluation data are public via IFPRI; the Coady & Parker (2004) and Schultz (2004) evaluations are the canonical references.
- **Lessons:** Policy evaluation at scale — the program's phased rollout accidentally created a randomized experiment that became the evidence base for a global policy family; good evaluation design can be built into implementation (CH033, CH036, CH068-adjacent).

## 10. Business, Operations and Computing

### 10.1 Airline Yield Management — revenue optimization under uncertainty

- **Question:** How should an airline allocate limited seats across fare classes booked at different times to maximize expected revenue?
- **Data:** Booking curves and fare-class demand data from major carriers (American Airlines' DINAMO system, documented in operations research literature; Robert Crandall's post-deregulation transformation).
- **Design:** Deterministic and stochastic optimization — early methods used booking-limit heuristics; modern methods use dynamic programming / Markov decision processes on remaining capacity vs. time-to-departure.
- **Assumptions:** Demand per fare class follows forecastable distributions; cancellations and overbooking modeled probabilistically; revenue is additive across cabins.
- **Workflow:** Forecast demand by class and time; compute bid-price controls (opportunity cost of selling one more seat in class $k$ = displacement cost of higher classes); accept/reject requests by comparing fare to bid price; overbooking via newsvendor-type optimization balancing spoilage vs. denied boarding.
- **Results:** Yield management systems generated billions in incremental revenue industry-wide; American's transformation post-1985 is the canonical business case.
- **Uncertainty:** Forecast errors dominate; revenue estimates carry wide intervals; the system optimizes expected revenue, not worst-case.
- **Limitations:** Assumes independent demand across classes; strategic passengers (buying low, upgrading) violate this; network effects (connecting itineraries) complicate the single-leg approximation.
- **Alternatives:** Robust optimization; approximate dynamic programming; revenue management with customer choice models (which seats will customers actually pick?).
- **Reproducibility:** Methods are published in OR journals; benchmark datasets exist; the math is standard Markov decision theory.
- **Lessons:** Operations research applied statistics — the newsvendor problem (newsvendor = order-up-to under uncertain demand) and dynamic programming applied to a real-time revenue problem at industrial scale (CH064-adjacent, Part XVIII business stats).

### 10.2 MNIST Handwritten Digits — the benchmark that measured progress

- **Question:** Can machine learning classify handwritten digits from pixel images, and how does accuracy improve with method?
- **Data:** MNIST — 70,000 grayscale 28×28 images of handwritten digits (60,000 train, 10,000 test), collected by NIST from Census Bureau employees and high school students; de facto standard since LeCun et al.'s 1998 paper.
- **Design:** Fixed train/test split; supervised classification; the test set is the community benchmark.
- **Assumptions:** Train and test are i.i.d. draws from the same digit distribution; labels are reliable (minor label noise exists).
- **Workflow:** Feature extraction (pixels → representations) + classifier; progression: linear models (~92%) → SVM (~98.6%) → CNNs (~99.8%); modern transformers match or exceed.
- **Results:** Error rate fell from ~7% (1998) to <0.2% — the benchmark tracked three decades of ML progress; near-human performance on clean digits.
- **Uncertainty:** Test-set accuracy has binomial uncertainty ($\pm 0.1$–$0.4$ percentage points at 99.8%); leaderboard differences within noise are meaningless; distribution shift (real-world handwriting) degrades accuracy substantially.
- **Limitations:** MNIST is too easy for modern methods — it saturates; digits ≠ natural images; the benchmark measures in-distribution performance, not robustness.
- **Alternatives:** Harder benchmarks (EMNIST, KMNIST, Fashion-MNIST, CIFAR-10); domain-shift evaluations; adversarial robustness tests.
- **Reproducibility:** MNIST is public domain, hosted by multiple mirrors; every framework (`torchvision`, `keras`, `sklearn`) loads it identically; results are exactly reproducible.
- **Lessons:** Benchmarks are statistical instruments — a fixed test set with a clear metric enabled cumulative progress; but saturation and distribution shift mean benchmark performance ≠ deployed performance (CH057–CH060, CH081).

## 11. Risk, Reliability and Actuarial Science

### 11.1 Halley's Life Table (1693) — the first actuarial table

- **Question:** What is the probability that a person aged $x$ survives to age $x+n$, and what is the fair price of an annuity or life insurance?
- **Data:** Edmond Halley analyzed the Breslau (Wrocław) life table — annual death counts by age from 1687–1691 registers — published "An estimate of the degrees of mortality of mankind" (*Phil. Trans.*, 1693).
- **Design:** Demographic analysis of complete population registers — unprecedented for the era; the first table based on *actual* mortality experience rather than guesses.
- **Assumptions:** The register is complete and accurate; mortality rates are stationary (no trend or catastrophe); the population is closed (no migration).
- **Workflow:** Compute $q_x$ (probability of death between $x$ and $x+1$) from deaths/exposure; build survival function $l_x$; compute annuity values $a_x = \sum_k {}_k p_x v^k$ and insurance premiums via expected present value.
- **Results:** Halley's table showed survival probabilities rising steeply after childhood — the first empirical basis for life-contingency mathematics; became the foundation of the life-insurance industry.
- **Uncertainty:** No formal uncertainty quantification (pre-probability); sensitivity to the stationarity assumption is obvious in hindsight (mortality has declined since 1693).
- **Limitations:** Single city, 5 years of data, pre-industrial mortality regime; assumes independence of lifetimes across individuals (frailty violates this).
- **Alternatives:** Modern survival analysis (Kaplan–Meier, Cox models) handles censoring and covariates; Lee–Carter models mortality trends; multi-decrement tables for competing causes.
- **Reproducibility:** Halley's paper is public domain; the Breslau data are reprinted in actuarial histories; modern life tables (HMD, SSA) are public.
- **Lessons:** The birth of actuarial science — Halley converted demographic records into survival probabilities and annuity values, inventing expected-present-value pricing still used in insurance and pensions (CH045, CH067-adjacent).

## 12. Synthesis: What the Cases Teach Together

Across these twelve domains, recurring patterns emerge. **Real data are messy** — missing, mismeasured, selectively sampled, confounded — and every case required explicit modeling choices to handle them. **Design trumps analysis** — Snow's natural experiment, Framingham's prospective cohort, MTO's randomization, and Progresa's phased rollout each made causal or precise inference possible *before* any statistical technique was applied. **Uncertainty must be quantified** — every case reports intervals, standard errors, or power limitations; the Challenger case shows what happens when uncertainty is suppressed. **Methods travel** — Cox models, control charts, two-pass regression, and life tables all instantiate the same probability-and-inference principles studied in Parts II–VIII. **Reproducibility is a property of documentation** — every canonical case survives because its data and methods are public. These cases are the applied counterpart to the theorems of CH097–CH099, the problems of CH104–CH105, and the experiments of CH106.

## 13. Conclusion

This archive demonstrates that statistics is not a set of techniques but a practice: formulating questions precisely, obtaining data with known properties, choosing methods whose assumptions match reality, quantifying uncertainty honestly, and documenting everything so others can verify. The documented studies collected here — from Fisher's iris to Halley's life table to the MTO experiment — span three centuries and every domain of application, yet share the same logical structure. They are the evidence that the theorems and algorithms of this corpus work in the world, and that their failures — confounding, extrapolation, measurement error, organizational override — are as instructive as their successes.

## Cross-References

- Chapter 19–20 (Sampling Designs and Complex Surveys; STAT-05)
- Chapter 21–24 (Inference Foundations; Point Estimation; Interval Estimation; Hypothesis Testing; STAT-06)
- Chapter 25–28 (Frequentist; Bayesian; Decision Theory; STAT-07)
- Chapter 29–32 (Regression; GLMs; Regularized Regression; Multivariate/ANOVA; STAT-08)
- Chapter 33–36 (Experimental Design; Causal Inference; STAT-09)
- Chapter 37–40 (Time Series; STAT-10)
- Chapter 45 (Survival Analysis; STAT-12)
- Chapter 49–56 (Spatial; Network; Categorical; Count; STAT-13–14)
- Chapter 57–60 (Statistical Learning; STAT-15)
- Chapter 61–64 (Computational Statistics; STAT-16)
- Chapter 67–72 (Domain Sciences; STAT-18)
- Chapter 73–76 (Missing Data; Measurement; Quality; STAT-19)
- Chapter 97–99 (Theorem Archives; STAT-25)
- Chapter 104–106 (Problem and Experiment Archives; STAT-27)

## References / Further Loading

- Fisher, R. A. (1936). "The use of multiple measurements in taxonomic problems." *Annals of Eugenics* 7:179–188.
- Gosset, W. S. (Student) (1908). "The probable error of a mean." *Biometrika* 6:1–25.
- Dawber, T. R., Kannel, W. B., and Revotskie, N. (1957). "Some factors associated with the development of coronary heart disease." *American Journal of Public Health* 47:4–24. (Framingham.)
- Snow, J. (1855). *On the Mode of Communication of Cholera*. John Churchill, London.
- D'Agostino, R. B. Sr., Vasan, R. S., Pencina, M. J., et al. (2008). "General cardiovascular risk profile for use in primary care." *Circulation* 117:743–753. (Framingham Risk Score.)
- Fama, E. F. and MacBeth, J. D. (1973). "Risk, return, and equilibrium." *Journal of Political Economy* 81:607–636.
- Halley, E. (1693). "An estimate of the degrees of mortality of mankind." *Philosophical Transactions* 17:596–610.
- Shewhart, W. A. (1931). *Economic Control of Quality of Manufactured Product*. Van Nostrand.
- Presidential Commission on the Space Shuttle Challenger Accident (1986). *Report*, Vol. I; Appendix F (Feynman).
- Spearman, C. (1904). "General intelligence, objectively determined and measured." *American Journal of Psychology* 15:201–292.
- Chetty, R., Hendren, N., and Katz, L. F. (2016). "The effects of exposure to better neighborhoods on children." *American Economic Review* 106:855–902. (MTO.)
- Schultz, T. P. (2004). "School subsidies for the poor." *Journal of Development Economics* 74:199–250. (Progresa.)
- LeCun, Y., Bottou, L., Bengio, Y., and Haffner, P. (1998). "Gradient-based learning applied to document recognition." *Proceedings of the IEEE* 86:2278–2324. (MNIST.)
- IPCC (2021). *Climate Change 2021: The Physical Science Basis*. Cambridge University Press. (AR6 temperature assessment.)
- Ansolabehere, S. and Hersh, E. (2012). *Validate the Vote*. Brookings Institution Press. (Validated turnout.)
