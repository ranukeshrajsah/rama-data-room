---
domain_id: STAT-18-071
title: Industrial, Engineering, and Quality Statistics — SPC, Capability, Acceptance Sampling, and Measurement Systems
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p18b
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
keywords: [statistical process control, Shewhart charts, CUSUM, EWMA, process capability, Cp, Cpk, Ppk, acceptance sampling, ANSI Z1.4, ISO 2859, OC curve, Six Sigma, gage R&R, measurement systems analysis, reliability design]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/18_DOMAIN_STATISTICAL_SCIENCES/CH071_INDUSTRIAL_ENGINEERING_SOCIAL_STATISTICS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Industrial, Engineering, and Quality Statistics — SPC, Capability, Acceptance Sampling, and Measurement Systems

## Abstract

Industrial statistics is the oldest applied branch of the discipline — it grew out of Shewhart's 1920s control charts at Bell Telephone and Deming's later quality revolution — and it remains the most decision-oriented: its output is not a paper but a verdict (ship or hold, continue or intervene, capable or not). This chapter covers the four pillars of quality statistics: statistical process control (Shewhart, CUSUM, EWMA charts and their design theory); process-capability indices (Cp, Cpk, Pp, Ppk and their pitfalls); acceptance sampling (ANSI Z1.4, ISO 2859-1, double/multiple sampling, operating-characteristic curves); and measurement-systems analysis (Gage R&R, bias, linearity, stability). It then extends into reliability-design statistics and Six Sigma, and closes with the second half of the domain: social, behavioral, and educational statistics — survey methodology's applied face, psychometrics (classical test theory, item response theory, measurement invariance), multilevel modeling, educational assessment, demography, political polling, behavioral experiments, social-network analysis, and small-area estimation.

## Keywords

statistical process control · Shewhart charts · CUSUM · EWMA · process capability · acceptance sampling · OC curve · Six Sigma · gage R&R · reliability design · psychometrics · item response theory · multilevel models · survey sampling · small-area estimation

## 1. The Statistical Character of Industrial Data

Industrial and quality data share three structural features that distinguish them from the data of the other domain sciences [ESTABLISHED].

**First, the process is under control.** Unlike observational science, the industrial statistician can intervene: stop the line, recalibrate the gauge, tighten the specification. Statistical process control (SPC) is therefore not merely diagnostic but prescriptive — control charts exist to trigger actions, and their design constants (3-sigma limits, Western Electric rules) encode a cost calculus about the relative cost of false alarms versus missed signals.

**Second, specification limits are economic, not physical.** A part either meets the drawing tolerance or it does not, but the tolerance itself is a negotiated economic object — tightening it raises manufacturing cost while reducing downstream failure cost. Process-capability indices exist to quantify the margin between the process distribution and these economic limits.

**Third, sampling is adversarial.** Acceptance sampling decides whether to accept a lot of parts; the producer and consumer have opposed interests, so the sampling plan must guarantee operating characteristics under *both* parties' hypotheses. The OC curve is the contract.

A fourth feature is measurement noise of comparable magnitude to process variation: a gauge with poor repeatability can make a capable process look incapable and vice versa, which is why measurement-systems analysis (MSA) precedes all other quality work.

## 2. Statistical Process Control

### 2.1 Shewhart control charts

Walter Shewhart's 1924–1931 work at Bell Telephone introduced the control chart: plot a statistic $Q_t$ (sample mean, sample range, proportion defective) against time, with control limits derived from the null hypothesis of a stable process [HISTORICAL]. For an $\bar X$ chart with subgroup size $n$, if the process mean $\mu$ and standard deviation $\sigma$ are known, the three-sigma limits are

$$\mu \pm 3\,\frac{\sigma}{\sqrt{n}}.$$

In practice $\sigma$ is estimated, classically from the average range $\bar R$ via control-chart constants ($\hat\sigma = \bar R/d_2$, with $d_2 = 2.326$ for $n=5$) or from the average moving range. A point outside the limits signals a special cause; runs, trends, and Western Electric rules (e.g., two of three consecutive points beyond $2\sigma$, eight consecutive on one side of the center line) detect smaller shifts at the cost of more false alarms. The control limits are *not* specification limits: they describe the process's own noise, and their width depends on subgroup size in a way that makes chart design a statistical problem in itself.

### 2.2 CUSUM and EWMA

Shewhart charts are memoryless — each point is judged alone — and are therefore inefficient against small sustained shifts. The cumulative sum (CUSUM) chart accumulates deviations,

$$S_t = \max\!\left(0,\; S_{t-1} + (\bar X_t - \mu_0 - k)\right),$$

signaling when $S_t > h$; the reference value $k$ is typically set to half the smallest shift to detect, and $h$ is chosen from the desired average run length (ARL). EWMA charts use exponentially weighted averages $z_t = \lambda \bar X_t + (1-\lambda)z_{t-1}$, interpolating between the Shewhart chart ($\lambda = 1$) and the CUSUM-like accumulation as $\lambda \to 0$ [ESTABLISHED]. Both have known ARL operating characteristics; Lucas & Saccucci (1990) showed EWMA with $\lambda \approx 0.1$ detects small shifts far faster than Shewhart limits while retaining reasonable false-alarm performance.

### 2.3 Design and economics of charts

Chart design is a sequential-testing problem: the in-control ARL determines false-alarm cost; the out-of-control ARL determines detection delay. Economic design (Duncan's model) weighs the cost of investigating false alarms against the cost of producing defective product during the detection delay. Multivariate extensions (Hotelling $T^2$ charts) handle correlated quality characteristics; the charting of individual observations ($X$ and $R$ charts, $n=1$) uses moving ranges to estimate within-subgroup variation.

## 3. Process Capability

### 3.1 Indices and their interpretation

For a normally distributed quality characteristic with process mean $\mu$ and standard deviation $\sigma$, and specification limits $LSL$, $USL$:

$$C_p = \frac{USL - LSL}{6\sigma}, \qquad C_{pk} = \min\!\left(\frac{USL - \mu}{3\sigma},\, \frac{\mu - LSL}{3\sigma}\right).$$

$C_p$ measures potential capability — the spread relative to the tolerance band — while $C_{pk}$ penalizes off-centering [ESTABLISHED]. A process with $C_{pk} = 1.33$ produces about 63 parts per million outside specifications *if* the distribution is normal and parameters are known; $C_{pk} = 2$ ("Six Sigma") corresponds to ~3.4 ppm per tail-side when centered. The notorious formula $\text{ppm} = 2\,(1 - \Phi(3C_{pk}))\times10^6$ assumes normality and centering; real processes have heavier tails, so Six-Sigma programs report actual defect rates alongside the index.

### 3.2 The estimation problem: $P_p$, $P_{pk}$, and their biases

$C_p$ and $C_{pk}$ treat $\mu, \sigma$ as known; in practice they are estimated from a sample, giving $\hat C_p$, $\hat C_{pk}$. The **performance indices** $P_p$, $P_{pk}$ use the *total* observed standard deviation (including between-subgroup and special-cause variation) rather than the within-subgroup variation, and are computed from *all* data regardless of process stability. The conventional industry rule: report $P_p$/$P_{pk}$ for overall performance and $C_p$/$C_{pk}$ only for a process in statistical control; report $P_{pk}$ for a non-normal or unstable process [ESTABLISHED].

Two statistical subtleties matter. First, capability indices are *ratios of estimates* and inherit their sampling distributions — confidence intervals for $C_p$ and $C_{pk}$ are derived from the noncentral chi-square and noncentral $t$ distributions respectively (Bissell 1990); treating $rac{USL-LSL}{6\hat\sigma}$ as exact understates uncertainty at small $n$. Second, indices answer "how many defects will this process make" only under the normal model; for skewed or multimodal distributions the defect rate should be computed directly from the fitted distribution or from empirical exceedance, not from $C_{pk}$.

## 4. Acceptance Sampling

Acceptance sampling is the statistical contract between producer and consumer: inspect a sample of $n$ items from a lot of $N$; accept the lot if the number of defectives $D \le c$. The plan is characterized by the **operating characteristic (OC) curve** $P_a(p) = P(D \le c \mid p)$, the probability of acceptance as a function of the true lot fraction defective $p$ [ESTABLISHED].

### 4.1 The OC curve and the AQL/LTPD contract

For single sampling with binomial (or hypergeometric, for finite lots) sampling, $P_a(p) = \sum_{d=0}^{c} \binom{n}{d} p^d (1-p)^{n-d}$. The OC curve is decreasing and sigmoidal; its two economically critical points are the **acceptable quality level (AQL)** — the worst quality the consumer agrees to accept with high probability (producer's risk $\alpha = 1 - P_a(AQL)$, typically 5–10%) — and the **lot tolerance percent defective (LTPD)** — the quality the consumer insists on rejecting with high probability (consumer's risk $\beta$, typically 5–10%). A plan $(n, c)$ is chosen to pass through both points approximately; ANSI/ASQ Z1.4 and ISO 2859-1 tabulate standard plans by lot size and inspection level, switching rules (normal → tightened → reduced) adjust stringency with supplier history, and MIL-STD-105E was the wartime ancestor still widely mirrored in industry.

### 4.2 Sequential and variables plans

**Double and multiple sampling** allow a second (or several) samples when the first is inconclusive, reducing average sample number for the same protection. **Variables sampling** uses the measured characteristic rather than pass/fail count: accept if $\bar X \pm k s$ lies within specification limits (the "$k$-method"), which is substantially more efficient than attribute sampling when the characteristic is normally distributed — the same data carry more information. Acceptance sampling by variables requires estimating both mean and variance from a small sample, and its OC curves are computed via the noncentral $t$ distribution.

### 4.3 What OC curves do and do not guarantee

An OC curve describes *lot-by-lot* risk, averaged over lots; it does not bound the consumer's total risk across a stream of lots, nor does it protect against a producer gaming the inspection (e.g., sorting before inspection). Dodge–Romig plans were designed for the consumer's total inspection burden. Modern approaches — Bayesian acceptance sampling, which puts a prior on lot quality and computes posterior probabilities of acceptance — formalize the same contract with explicit risk allocation [EMERGING in industry adoption; ESTABLISHED methodology].

## 5. Measurement Systems Analysis and Gage R&R

Before any process statistic is meaningful, the measurement system must be trustworthy. MSA decomposes observed variation into product variation, appraiser (operator) variation, equipment (gage) variation, and their interaction.

### 5.1 Gage R&R

In a crossed design — $a$ appraisers measure $b$ parts, $r$ replicates each — variance components are estimated by ANOVA or the range method. The metrics:

- **%GRR** = $\sqrt{\sigma^2_{gage} + \sigma^2_{appraiser} + \sigma^2_{interaction}} / \sigma_{total}$: the fraction of total observed variation due to measurement. Common rules of thumb (AIAG MSA manual): under 10% acceptable, 10–30% marginal, over 30% unacceptable — though these are conventions, not statistical tests [CONTESTED as universal thresholds; ESTABLISHED as heuristics].
- **Number of distinct categories (ndc)**: $\lfloor 1.41 \times (PV/GRR) \rfloor$; an ndc below 2 means the measurement system cannot distinguish parts.

The crossed design assumes every appraiser measures every part; nested designs handle destructive testing. **Attribute MSA** (for pass/fail gauging) uses kappa statistics and signal-detection indices.

### 5.2 Beyond R&R: bias, linearity, stability

A gage can have low R&R yet be biased. Calibration studies estimate bias ($\bar X_{gage} - \text{reference}$), linearity (bias varying with part size, tested by regression of bias on reference value), and stability (bias drifting over time, monitored by control charts on check standards — the metrological link to SPC). Measurement error in quality data attenuates correlations and inflates apparent process variation; methods for errors-in-variables correction (Part XIX) apply when the measurement-error variance is known from MSA.

## 6. Reliability Design and Six Sigma

Reliability engineering applies the failure-time machinery of Part XII to design decisions: system reliability as a function of component reliabilities (series/parallel redundancy, $k$-out-of-$n$ structures), accelerated life testing (ALT) to estimate field-life from elevated stress, and degradation models for wear-out. Design-for-reliability statistics translate component failure distributions into system-level metrics like mean time between failures and availability $A = \text{MTBF}/(\text{MTBF} + \text{MTTR})$.

**Six Sigma** packages SPC, capability, and DMAIC (define–measure–analyze–improve–control) into a management methodology. Statistically, it is not a new theory but a disciplined application of control charts, process capability, DOE (Part IX), and hypothesis testing with an emphasis on defect-rate quantification (DPMO) and cost-of-poor-quality accounting. Its statistical validity rests entirely on the underlying methods' assumptions — normality of quality characteristics, stable measurement systems, adequate subgrouping — and its celebrated results are sometimes overstated because defects-per-million calculations ignore non-normality and because selection of projects is nonrandom [CONTESTED as a general paradigm; ESTABLISHED as a toolkit].

## 7. Surveys, Sampling, and Measurement in Social Science

The social sciences inherit the survey machinery of Part V and specialize it for human respondents. Key structures:

- **Complex survey designs**: stratification, clustering, and unequal selection probabilities require design-based weights; ignoring them underestimates standard errors by factors of 1.5–2 in typical designs (the design effect, $deff = 1 + (m-1)\rho$, where $m$ is cluster size and $\rho$ the intraclass correlation).
- **Nonresponse**: unit and item nonresponse are rarely missing at random; weighting adjustments, multiple imputation, and sensitivity analysis are standard. The 2020 U.S. census nonresponse follow-up is a case study in design-based correction.
- **Questionnaire effects**: question wording, ordering, and mode (interview vs. self-administered vs. web) measurably shift responses; total survey error frameworks decompose error into sampling, coverage, nonresponse, measurement, and processing.

## 8. Psychometrics: Classical Test Theory and Item Response Theory

Psychometrics is the statistical theory of measurement for unobservable traits — ability, attitude, personality.

### 8.1 Classical test theory (CTT)

The observed score $X = T + E$ decomposes into true score $T$ and error $E$, assumed uncorrelated. Reliability is the ratio $\sigma_T^2/\sigma_X^2$, estimated by test–retest, parallel forms, or internal consistency (Cronbach's $\alpha$). CTT's limitations: reliability depends on the sample's score variance (a test is "more reliable" in a heterogeneous population), item statistics depend on the sample, and there is no unique scale for scores across tests [ESTABLISHED].

### 8.2 Item response theory (IRT)

IRT models the probability of a correct response as a function of latent trait $\theta$ and item parameters. The two-parameter logistic model:

$$P(X_{ij} = 1 \mid \theta_i) = \frac{1}{1 + \exp\![-a_j(\theta_i - b_j)]},$$

where $b_j$ is item difficulty and $a_j$ discrimination; the three-parameter model adds a guessing parameter $c_j$ [ESTABLISHED]. IRT's advantages over CTT: item parameters are (approximately) sample-independent, measurement is on a latent scale permitting computer-adaptive testing (CAT), and missing responses are ignorable under the model. Marginal maximum likelihood (Bock & Aitkin 1981) estimates item parameters by integrating over a population distribution of $\theta$; the EM algorithm is standard. Dichotomous IRT extends to polytomous items (Samejima's graded response model) and multidimensional traits.

**Measurement invariance** testing — whether item parameters are equivalent across groups (sex, culture, time) — uses differential-item-functioning (DIF) analyses; lack of invariance means observed score differences reflect measurement, not the trait [ESTABLISHED methodology].

## 9. Multilevel and Longitudinal Models in Social Science

Social data are clustered: students in schools, patients in clinics, voters in districts. Ignoring clustering understates standard errors and confounds levels. The **multilevel (hierarchical) linear model**

$$y_{ij} = \beta_0 + u_{0j} + \beta_1 x_{ij} + u_{1j} x_{ij} + e_{ij}, \qquad u_j \sim N(0, \Sigma_u),\; e_{ij} \sim N(0, \sigma^2),$$

estimates variance components, allows random slopes, and separates within- from between-group effects — the between-within distinction being essential because group-level and individual-level associations can differ in sign (the ecological fallacy, Robinson 1950). Extensions include crossed random effects, generalized linear mixed models, latent growth models for longitudinal data, and Bayesian hierarchical models that regularize small clusters toward the population mean — the partial-pooling principle underlying both educational value-added models and small-area estimation [ESTABLISHED].

## 10. Educational Assessment and Demography

**Educational assessment** statistics includes item banking, equating (putting scores from different test forms on a common scale), standard-setting (Angoff, bookmark methods for cut scores), and growth modeling. Value-added models attribute student achievement growth to teachers or schools — statistically fraught because they condition on prior achievement, which is itself partly a measure of the same teacher effect; shrinkage (empirical Bayes) is essential since most teachers' differences are within noise [CONTESTED for high-stakes use; ESTABLISHED methodology].

**Demography** provides the bookkeeping of populations: life tables (the demographic survival function), cohort-component projection, fertility/mortality rates, and population momentum. Its statistical problems — small-area population estimates, migration uncertainty, and the Lee–Carter model for mortality forecasting (Lee & Carter 1992), which decomposes log-mortality into a time index and age loadings — make it a bridge between official statistics (Section 14 of the companion chapter) and stochastic modeling.

## 11. Political Polling, Behavioral Experiments, and Network Analysis

**Political polling** is survey methodology under adversarial conditions: likely-voter screens, nonresponse that correlates with partisanship, and the 2016-era failures of probability-only weighting. Modern polling combines probability samples with model-based adjustments; the American Association for Public Opinion Research (AAPOR) disclosure standards codify what must be reported.

**Behavioral experiments** (laboratory and field) randomize treatments — ultimatum games, dictator games, conjoint designs — and analyze with the same causal machinery as Part IX, plus multiple-hypothesis-testing controls because experiments measure many outcomes. Pre-registration has become normative after the replication crisis.

**Social network analysis** treats relations as data: network sampling (respondent-driven sampling for hidden populations), exponential random graph models (ERGMs), stochastic block models, and latent-space models; dependence is pervasive because actors' outcomes correlate through network position — the network analogue of clustering in multilevel models. Network interference violates the stable-unit-treatment assumption, requiring interference-aware estimands [ESTABLISHED methods; active research frontier].

**Small-area estimation** (Fay–Herriot models, empirical-Best linear unbiased prediction) borrows strength across areas to produce reliable estimates for domains too small for direct survey estimates — the statistical engine behind poverty maps, disease prevalence maps, and electoral district estimates. Its core tradeoff is bias versus variance: model-based estimators are more precise but rely on the linking model being correct.

## 12. Conclusion / Synthesis

The domain sciences share one lesson: applied statistics succeeds when it respects the structure of the data-generating process. Quality statistics work because they impose order on a controlled process; survey and psychometric statistics work because they model the measurement process itself; social statistics work because they respect clustering and selection. The recurring failure mode is ignoring structure — unweighted cluster samples, unadjusted nonresponse, capability indices applied to non-normal data, CTT reliability compared across populations, network interference treated as independent noise. The frontier — Bayesian adaptive designs, IRT-based CAT, model-based small-area estimation, network-causal inference — continues the same pattern: richer models, but only as good as their assumptions, and always requiring that assumptions be stated, tested, and reported.

## Cross-References

- Part V (Descriptive and Data / Sampling and Surveys): the design-based foundations for Sections 7, 11.
- Chapter on time-series process monitoring (STAT-10-031/032): CUSUM/EWMA extensions to autocorrelated processes.
- Chapter on ANOVA and mixed models (STAT-08-029/030): the variance-components machinery underlying Section 9.
- Part XII (Survival, Reliability, Extremes): the failure-time distributions and ALT methods of Section 6.
- Part IX (Experimental Design and Causal Inference): randomization and potential outcomes for behavioral experiments and program evaluation.
- Chapter on spatial statistics (STAT-13-051): small-area estimation as a spatial-smoothing problem.
- Chapter on categorical data (STAT-14-043/044): logistic models for item response and survey outcomes.
- Chapter 71 (Physical, Environmental, and Computational Statistics; STAT-18-072): the companion domain-science chapter.

## References / Further Reading

- AIAG. (2010). *Measurement Systems Analysis Reference Manual*, 4th ed. Automotive Industry Action Group.
- Bissell, A. F. (1990). *How Reliable is Your Capability Index?* Applied Statistics, 39(3), 325–342.
- Bock, R. D., & Aitkin, M. (1981). Marginal maximum likelihood estimation of item parameters. *Psychometrika*, 46, 443–459.
- Duncan, A. J. (1956). The economic design of \(\bar X\) charts. *Journal of the American Statistical Association*, 51, 811–833.
- Hamaker, E. L., van der Maas, H. L. J., & Molenaar, D. (2013). What's new in factor analysis? *Multivariate Behavioral Research*, 48, 934–952.
- ISO 2859-1. (1999). *Sampling procedures for inspection by attributes*. International Organization for Standardization.
- Lee, R. D., & Carter, L. R. (1992). Modeling and forecasting U.S. mortality. *Journal of the American Statistical Association*, 87, 659–671.
- Lucas, J. M., & Saccucci, M. S. (1990). Exponentially weighted moving average control schemes. *Technometrics*, 32, 1–10.
- Montgomery, D. C. (2020). *Introduction to Statistical Quality Control*, 8th ed. Wiley.
- Raudenbush, S. W., & Bryk, A. S. (2002). *Hierarchical Linear Models*, 3rd ed. Sage.
- Robinson, W. S. (1950). Ecological correlations and the behavior of individuals. *American Sociological Review*, 15, 351–357.
- Shewhart, W. A. (1931). *Economic Control of Quality of Manufactured Product*. Van Nostrand.
- Samejima, F. (1969). Estimation of latent ability using a response pattern of graded scores. *Psychometrika Monograph*.
