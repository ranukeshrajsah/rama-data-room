---
title: "DOMAIN 05 — MEDICAL RESEARCH METHODOLOGY, SCIENTIFIC REASONING AND EVIDENCE-BASED MEDICINE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_005/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
department: "I — Foundations of Medical Science"
domain: 05 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 003"
blueprint_reference: "`blueprint/department_01_foundations.md`"
---
# DOMAIN 05 — MEDICAL RESEARCH METHODOLOGY, SCIENTIFIC REASONING AND EVIDENCE-BASED MEDICINE

## Treatise on How Medical Knowledge Is Generated, Evaluated and Applied

**Department:** I — Foundations of Medical Science
**Domain:** 05 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 003
**Blueprint reference:** `blueprint/department_01_foundations.md`

---

## TREATISE — PART 003: CAUSAL INFERENCE IN DEPTH, TRIAL-DESIGN INNOVATION, AND REAL-WORLD DATA

*Covers master-hierarchy Chapters 10 (deepened), 12 (deepened), and introduces Chapters 20–21: causal-inference methods in technical depth, adaptive/master-protocol/N-of-1/pragmatic/stepped-wedge/cluster trial designs, real-world data sources, and external-validity assessment.*

---

## 10.9 CAUSAL INFERENCE METHODS: INSTRUMENTAL VARIABLES IN DEPTH

### 10.9.1 The logic restated precisely

An instrumental variable *Z* identifies the causal effect of treatment *A* on outcome *Y* when: **(i) relevance** — *Z* is associated with *A*; **(ii) independence** — *Z* is independent of the unmeasured confounders of *A* and *Y*; and **(iii) exclusion restriction** — *Z* affects *Y* only through *A*. Under these conditions, the ratio of the *Z*–*Y* association to the *Z*–*A* association (the Wald estimand) equals the causal effect — specifically the **local average treatment effect (LATE)** among *compliers*, the subpopulation whose treatment status is actually moved by the instrument.

Two consequences deserve emphasis. First, IV estimates a different population parameter than regression adjustment: it is not the average treatment effect (ATE) but the effect among compliers, who may differ systematically from the whole population. Second, the monotonicity assumption — that *Z* moves all compliers in the same direction (no "defiers") — is typically untestable and quietly load-bearing.

### 10.9.2 Estimation and the weak-instrument problem

The two-stage least squares (2SLS) estimator regresses *A* on *Z* (plus covariates) to obtain predicted treatment, then regresses *Y* on predicted *A*. When the instrument is weak — *Z* explains little variance in *A* — 2SLS estimates become biased toward the confounded ordinary-least-squares estimate, confidence intervals undercover badly, and inference can be arbitrarily misleading. The conventional diagnostic is the **first-stage F-statistic**: below ~10 (the Staiger–Stock rule of thumb; Stock–Yogo critical values give instrument-count-specific thresholds), the instrument should be considered weak. Weak instruments are endemic in pharmacoepidemiology and health-services research, where candidate instruments often explain only a few percent of treatment variance.

Mendelian randomization (MR) is the instrument that launched a thousand papers — and a cautionary literature on instrument validity. Genetic variants are assigned at conception, satisfying independence by construction, but pleiotropy (a variant affecting the outcome through a pathway other than the intended protein) violates the exclusion restriction. Modern MR therefore uses **pleiotropy-robust estimators**: MR-Egger regression (tests and allows for directional pleiotropy under the InSIDE assumption), the weighted median estimator (valid if >50% of weight comes from valid instruments), MR-PRESSO (outlier detection), and multivariable MR (adjusting for correlated risk factors). The discipline's maturation is a model for how causal-inference methods should be evaluated: not by the elegance of the assumption set but by the availability of falsification tests for those assumptions.

### 10.9.3 Instrument validity in practice

The exclusion restriction is the fragile assumption. A distance-to-hospital instrument for surgical versus medical management is confounded by rurality, which independently affects outcomes. Physician-preference instruments — the tendency of a physician to prescribe a drug, constructed from their other patients — are attractive because preference plausibly affects the patient's treatment but not their prognosis, yet channeling (sicker patients referred to aggressive prescribers) can violate independence. The E-value framework (Section 10.14) provides a way to quantify how strong an unmeasured confounder would need to be to overturn an IV-based estimate; sensitivity analyses that vary instrument strength and allow for direct effects are standard practice in careful work.

---

## 10.10 REGRESSION DISCONTINUITY IN DEPTH

### 10.10.1 Sharp and fuzzy designs

When treatment assignment is determined by a cutoff on a continuous running variable — a diagnostic threshold, an age boundary, a biomarker cutoff for trial eligibility, a blood-pressure threshold for treatment initiation — patients just above and just below the threshold are nearly exchangeable except for treatment status. Comparing outcomes across the threshold identifies the causal effect at that point.

- **Sharp RD:** treatment status is a deterministic function of the running variable — everyone above the threshold receives treatment, everyone below does not.
- **Fuzzy RD:** the running variable shifts the probability of treatment but does not determine it (noncompliance, clinical discretion); the cutoff serves as an instrument for treatment, and the local effect is identified by the Wald ratio at the threshold.

### 10.10.2 The manipulation problem and its diagnostics

The central threat is **sorting**: if agents can influence their position relative to the cutoff, the near-threshold comparison is contaminated. Clinical examples are legion — clinicians who "round up" a borderline lab value, patients who time measurements, documentation practices that shift a risk score across a threshold. Diagnostics include:

- **Density test (McCrary 2008):** tests whether the running variable's distribution is discontinuous at the cutoff — bunching just above or below suggests manipulation.
- **Covariate continuity:** baseline covariates should be smooth through the threshold; a discontinuity in, say, age or comorbidity count signals that the cutoff coincides with another process.
- **Placebo cutoffs:** applying the analysis at pseudo-thresholds where no treatment change occurs should yield null effects.

### 10.10.3 Bandwidth, specification, and interpretation

The analysis must choose a bandwidth — how close to the threshold to restrict the sample. Narrow bandwidths reduce bias (local exchangeability is more credible) but increase variance. Data-driven bandwidth selectors (Imbens–Kalyanaraman, Calonico–Cattaneo–Titiunik) balance these. Results should be robust across bandwidths and polynomial specifications; a treatment effect that appears only under one bandwidth or one polynomial order is fragile. RD estimates are **local** — they describe the effect at the threshold, not the average effect for the whole treated population — and treatment effects often vary with the running variable itself, so the local estimand can differ materially from the population average.

Medical applications include the effect of statin initiation at LDL thresholds, dialysis initiation at eGFR cutoffs, antihypertensive treatment at blood-pressure thresholds, ICU admission at severity-score cutoffs, and screening eligibility at age boundaries. RD is arguably the cleanest quasi-experimental design available in observational medical data, precisely because the local comparison requires minimal extrapolation.

---

## 10.11 DIFFERENCE-IN-DIFFERENCES IN DEPTH

### 10.11.1 The canonical design and its assumption

Difference-in-differences compares the change in outcome in a treated group to the change in a comparison group over the same period. If both groups would have followed parallel trends absent treatment, the difference in differences identifies the treatment effect. The identifying assumption — **parallel trends** — is fundamentally untestable for the post-treatment period but can be probed in pre-treatment periods (event-study plots should show no differential pre-trends), tested with placebo periods, and strengthened with covariate adjustment.

### 10.11.2 The staggered-adoption problem

The modern DiD literature was transformed by the recognition that the textbook two-way fixed-effects (TWFE) estimator is biased under **staggered treatment timing** — when different units receive treatment at different times. The problem: TWFE uses already-treated units as implicit controls for later-treated units, and with heterogeneous treatment effects over time, the estimate becomes a contaminated weighted average that can even reverse sign. Goodman-Bacon (2021) decomposed the TWFE estimand into 2×2 comparisons and showed which comparisons are contaminated. The correction wave produced estimators that recover clean group-time average treatment effects: Callaway–Sant'Anna (2021), Sun–Abraham (2021), and de Chaisemartin–D'Haultfoeuille. Medical applications — hospital policy rollouts, staggered adoption of sepsis bundles, telehealth expansion — must use these modern estimators; reporting a TWFE DiD without addressing staggered timing is a methodological red flag reviewers increasingly catch.

### 10.11.3 Event studies, anticipation, and spillovers

Expressed dynamically, DiD becomes an **event study**: estimating leads and lags of treatment to trace the effect over time. Leads should be zero (no pre-trends); significant leads signal anticipation or confounding. Practical threats include **anticipation** (units change behavior before treatment — e.g., hospitals preparing for a forthcoming mandate), **spillovers** (treated units affecting controls — an intervention in one hospital changing referral patterns to another), and **composition change** (differential attrition between groups). Matching or reweighting (propensity-score DiD, matrix completion methods) addresses observed imbalance; sensitivity analyses address the unobserved.

Medical applications include evaluations of Medicaid expansion, the Affordable Care Act's insurance provisions, hospital readmission penalties, opioid prescribing guidelines, and COVID-19 policy responses. The design has become the workhorse of health-policy evaluation because policy changes create natural experiments at scale.

---

## 10.12 SYNTHETIC CONTROL IN DEPTH

### 10.12.1 Construction and inference

When a single treated unit — one state, one hospital system, one country — receives an intervention and no natural comparison exists, synthetic control constructs a weighted combination of untreated "donor" units that best reproduces the treated unit's pre-intervention outcome trajectory. The post-intervention gap between treated and synthetic is the estimated effect. Weights are chosen to minimize pre-treatment prediction error over outcome lags and covariates, constrained to be non-negative and sum to one.

Developed by Abadie, Diamond, and Hainmueller, the method's canonical application was California's Proposition 99 tobacco control program. In health, applications include evaluations of single-state policy changes (Medicaid expansions, Medicaid work requirements, harm-reduction policies), hospital-system interventions, and national health-system reforms.

**Inference** proceeds by **placebo permutation**: apply the same procedure to each donor unit as if it were treated, and compare the treated unit's post-intervention gap to the distribution of placebo gaps. The p-value is the rank of the true gap among all gaps — assumption-light and honest about the small effective sample size. Extensions — synthetic difference-in-differences and matrix completion — generalize to multiple treated units and imperfect donor pools.

**Limits:** requires many donor units with similar outcome dynamics; a single treated unit means inference rests on few effective observations; donor-pool definition can be influential; and like all quasi-experimental designs it assumes no unmeasured shock uniquely affecting the treated unit post-intervention.

---

## 10.13 NEGATIVE CONTROLS AND FALSIFICATION ENDPOINTS IN DEPTH

### 10.13.1 The logic

The deepest threat in observational causal analysis is unmeasured confounding. Two families of methods attack it directly.

**Negative control outcomes (NCOs)** are outcomes that should *not* be affected by the treatment if the estimate is unbiased. If the analysis shows an "effect" on a negative control outcome — an exposure "causing" an outcome it cannot biologically cause, or an effect measured before exposure — unmeasured confounding or bias is present. **Negative control exposures** should similarly show no effect; their apparent effect calibrates the bias. The **control outcome calibration approach (COCA)** formalizes this calibration. In OHDSI's pharmacoepidemiologic pipeline, negative-control outcomes and exposures are embedded as a standard validation layer: a drug-outcome pair that produces implausible associations across the negative-control battery is flagged.

**Falsification (placebo) endpoints** apply the same logic within the analysis: testing the exposure against outcomes occurring *before* exposure, or against implausible outcomes. The **outcome-wide epidemiology** approach (Schuemie et al.) runs an exposure against hundreds of outcomes simultaneously — a true effect appears as a specific signal against a background of null results, while systematic confounding appears as diffuse spurious associations.

### 10.13.2 Self-controlled designs

**Self-controlled designs** use each person as their own control, eliminating time-invariant confounding entirely. The **self-controlled case series (SCCS)** — standard for vaccine safety — asks whether a rare adverse event clusters in the risk window after vaccination, conditioning on the individual's total event count. The **case-crossover** design suits transient exposures: does heavy alcohol use trigger MI in the following hours? Both require the exposure to be transient and the outcome not to affect future exposure (the "exposure-independent censoring" assumption), and both are vulnerable to time trends (handled by adding seasonal or secular terms) and to event-dependent exposure (protopathic bias).

---

## 10.14 E-VALUES AND QUANTITATIVE BIAS ANALYSIS IN DEPTH

### 10.14.1 The E-value

The **E-value** (VanderWeele & Ding, 2017) answers a practical question: *how strong would an unmeasured confounder have to be, to explain away the observed association?* For a relative-risk-scale estimate, the E-value is the minimum strength of association — on the risk-ratio scale — that an unmeasured confounder would need with both treatment and outcome, above and beyond measured covariates, to fully explain the observed effect. A large E-value means confounding would have to be implausibly strong; a small E-value means the result could easily be an artifact. For an observed RR of 1.5, the E-value is approximately 2.2 — an unmeasured confounder associated with both exposure and outcome by a factor of 2.2 could explain it away. E-values are now routinely reported in pharmacoepidemiology and increasingly demanded by reviewers of high-impact observational claims.

### 10.14.2 Quantitative bias analysis

**Quantitative bias analysis (QBA)** goes further than bounding: it *specifies plausible* confounder parameters (prevalence among exposed and unexposed, the confounder's association with exposure and with outcome) and computes a bias-adjusted estimate, typically with Monte Carlo simulation over the parameter uncertainty. QBA converts the vague caveat "residual confounding is possible" into a numerical statement: "even if an unmeasured confounder of this strength existed, the adjusted estimate would be X." Its credibility depends on the plausibility of the specified parameters — which is why it pairs naturally with external data on confounder prevalence and with the negative-control evidence of Section 10.13.

### 10.14.3 Sensitivity analysis for matched designs

For propensity-score-matched analyses, **Rosenbaum bounds** ask how large an unmeasured confounder's effect would need to be — expressed in units of the observed covariate imbalance — to overturn significance. The method produces a sensitivity parameter Γ at which conclusions change; interpretation requires judgment about whether such an imbalance is plausible.

---

## 10.15 CHOOSING AMONG QUASI-EXPERIMENTAL DESIGNS

The design choice follows the data structure:

| Data structure | Preferred method |
|---|---|
| Sharp rule at a cutoff on a continuous variable | Regression discontinuity |
| Group-level treatment timing, many units, pre/post data | Difference-in-differences (modern estimators) |
| One or few treated units, many donors, long pre-period | Synthetic control |
| Individual-level exposure, rich covariates, no cutoff | Propensity methods, g-computation, TMLE |
| Plausibly exogenous instrument available | Instrumental variables |
| Within-person transient exposure | Self-controlled designs |
| Any observational estimate | Negative controls + E-values/QBA as sensitivity layer |

The mature practice is not to choose one method but to **triangulate**: a credible causal claim in observational medicine typically survives convergence of several designs — a cohort analysis, a negative-control falsification, a DiD exploiting a policy change, and a sensitivity analysis showing what confounding would be required to explain the result away. Single-method causal claims, however sophisticated, remain provisional.

---

## 10.16 DOUBLY ROBUST ESTIMATION, TMLE, AND CAUSAL MACHINE LEARNING

### 10.16.1 Doubly robust estimation

The workhorse of modern observational causal inference is **doubly robust (DR) estimation** — estimators that combine an outcome model and a treatment (propensity) model such that consistency requires only *one* of the two models to be correctly specified. If the propensity model is right but the outcome model is wrong, the estimate is still consistent (and vice versa). The canonical implementations are **augmented inverse probability weighting (AIPW)** and **targeted maximum likelihood estimation (TMLE)**. TMLE is the current methodological standard in pharmacoepidemiology (used throughout the OHDSI framework): it produces a targeted estimate of the causal parameter, provides valid inference under weaker conditions than plug-in estimators, and has a well-developed asymptotic theory including semiparametric efficiency bounds.

The practical meaning for the medical reader: modern observational studies no longer "adjust for confounders" by throwing covariates into a regression and hoping. They specify a causal parameter (an estimand), model treatment and outcome flexibly (including machine learning), and estimate with an estimator whose consistency rests on assumptions that can be stated and tested.

### 10.16.2 Propensity methods in depth

**Propensity score methods** remain widely used and deserve precise statement. The propensity score is the probability of treatment given measured covariates. Three uses: **matching** (pair treated and untreated units with similar scores — nearest-neighbor, caliper, kernel), **stratification** (subclassify on score quintiles), and **weighting** (inverse probability of treatment weighting, IPTW — create a pseudo-population in which treatment is independent of measured covariates). Each has failure modes: matching discards data and depends on the caliper; stratification can leave residual imbalance within strata; IPTW is sensitive to extreme weights (positivity violations — regions of covariate space where treatment is nearly deterministic). Modern practice diagnoses all three: covariate balance tables (standardized mean differences, not p-values), weight distributions, and overlap plots.

The **positivity assumption** — every patient has a nonzero probability of receiving each treatment — is the practical constraint that limits all propensity methods. When positivity fails (e.g., no clinician would give chemotherapy to a patient with an ECOG of 4), the causal question is undefined in that region, and analyses should restrict to the region of common support rather than extrapolate.

### 10.16.3 Causal machine learning

Machine learning has entered causal inference along three lines:

- **Heterogeneous treatment effects** — estimating *which* patients benefit. **Causal forests** (Wager & Athey) and **Bayesian additive regression trees (BART)** estimate conditional average treatment effects (CATEs) while providing valid uncertainty quantification. The honest caveat: individual-level effect estimation requires far larger samples than average-effect estimation, and most trials are powered only for the latter. Most CATE estimates are exploratory and require validation in independent data.
- **Nuisance estimation** — using flexible ML (gradient boosting, random forests, super learners) to estimate propensity scores and outcome regressions more accurately than parametric models, plugged into DR estimators. The "double/debiased machine learning" framework (Chernozhukov et al.) provides valid inference when both nuisance models are estimated by ML.
- **Target trial emulation** — specifying the causal question as a trial protocol (eligibility, treatment strategies, assignment, follow-up, outcome, analysis) and emulating it in observational data using the methods above. Hernán and Robins's *Causal Inference: What If* is the definitive methodological reference; the approach has been applied to questions ranging from hormone therapy timing to statin initiation strategies.

### 10.16.4 Mediation analysis

**Mediation** asks not whether *A* affects *Y* but *how* — through which intermediate variables. The classical decomposition into natural direct and indirect effects requires strong assumptions (no unmeasured confounding of the mediator–outcome relationship, no exposure-induced confounding) that are rarely defensible. Modern approaches — interventional mediation effects, the mediation formula — relax some assumptions but remain sensitive. Mediation is most useful for hypothesis generation and mechanistic understanding; causal claims about specific pathways should be treated with the same skepticism as any observational causal claim.

---

## 12.9 TRIAL-DESIGN INNOVATION IN DEPTH

### 12.9.1 Adaptive designs: the machinery

An **adaptive design** is a trial in which pre-specified rules permit modification of design elements based on accumulating data while preserving integrity — type-I-error control and unbiased estimation. The adaptations fall into classes:

**Group sequential designs** — interim analyses for efficacy or futility with pre-specified stopping boundaries (O'Brien–Fleming, Pocock, Lan–DeMets alpha-spending). Stopping a trial early for overwhelming benefit or clear harm is the canonical adaptation; the alpha-spending function determines how much of the total type-I error is "spent" at each look.

**Sample-size re-estimation** — adjusting planned N based on observed variance or conditional power at interim. Unblinded re-estimation preserves type-I error if the rule is pre-specified; it is widely accepted for nuisance-parameter adaptation but requires care to avoid operational bias.

**Arm dropping** — removing arms for futility or harm. I-SPY 2's graduating/retiring mechanism is the exemplar: investigational arms that don't meet pre-specified response criteria in a biomarker-defined subgroup are dropped, while promising arms graduate to a confirmatory stage.

**Dose finding** — phase I/II seamless designs (continual reassessment method, Bayesian optimal interval) find the maximum tolerated dose efficiently.

**Response-adaptive randomization** — shifting allocation probabilities toward better-performing arms. Ethically attractive — fewer patients receive inferior treatment — but statistically delicate: it can bias naive estimators, complicates inference, and is best handled with Bayesian methods that update allocation probabilities from accumulating outcome data.

### 12.9.2 Master protocols: platform, basket, umbrella, MAMS

**Master protocols** use a single trial infrastructure to test multiple hypotheses efficiently:

- **Platform trials** — a shared control arm tests multiple interventions simultaneously, with arms added or dropped over time. RECOVERY and REMAP-CAP for COVID-19 demonstrated the design's power: definitive answers on dexamethasone, tocilizumab, and anticoagulation in months. The shared concurrent control is crucial — historical controls would reintroduce the confounding randomization exists to prevent.
- **Basket trials** — one targeted therapy tested across multiple tumor types sharing a biomarker (e.g., pembrolizumab for MSI-high cancers across indications). Efficient for rare biomarker-defined populations, but requires the assumption that the biomarker — not the tumor type — drives response; basket trials have produced both breakthroughs and sobering failures when that assumption broke.
- **Umbrella trials** — multiple targeted therapies tested within one disease, each matched to a biomarker-defined subgroup (Lung-MAP in non-small-cell lung cancer).
- **Multi-arm multi-stage (MAMS)** — arms are compared at interim stages and dropped for futility while promising arms continue to a final analysis (STAMPEDE in prostate cancer).

The statistical machinery requires pre-specified adaptation rules, methods controlling type-I error across adaptations (combination tests, conditional error functions), and honest handling of **estimation bias** — adaptive designs can produce biased point estimates, and naive maximum-likelihood estimates overestimate effects. Bayesian methods handle adaptation more naturally but require prior-specification discipline.

### 12.9.3 N-of-1 trials in depth

An **N-of-1 trial** is a single-patient, multiple-crossover randomized trial: one patient alternates between treatment and control (or between two treatments) across multiple periods, with outcomes measured in each period. It is the most rigorous form of individualized evidence — randomization within the patient eliminates between-patient confounding entirely.

**Requirements:** the condition must be chronic and stable enough for crossover; the treatment must have short onset and offset (no unmanageable carryover); the outcome must be measurable repeatedly (patient-reported or objective); and periods must be long enough for steady state. **Analysis** is typically a paired comparison across periods or a Bayesian hierarchical model pooling multiple N-of-1 trials; **aggregation** across patients can generate population-level evidence competitive with conventional trials for chronic conditions.

**Advantages:** maximal internal validity for the individual; directly answers "does this treatment work for *this* patient?"; feasible where population RCTs are impossible (rare diseases, treatments untestable at population scale); and ethical — no exposure to ineffective treatment beyond what is needed. **Limitations:** carryover and period effects; patient burden; requires motivated patients and clinicians; blinding is often impossible, introducing performance bias; and generalizability requires aggregation. Regulatory agencies have accepted aggregated N-of-1 evidence in rare diseases.

### 12.9.4 Pragmatic trials and the PRECIS-2 spectrum

**Pragmatic trials** test whether an intervention works in real-world conditions: broad eligibility ("real-world" populations including comorbidity, nonadherence, imperfect delivery), routine-care comparators, outcomes that matter to patients and payers, and delivery through existing healthcare systems. They answer the **effectiveness** question — "does it work in practice?" — as opposed to the **efficacy** question — "can it work under ideal conditions?"

The **PRECIS-2** framework scores trials on a 9-domain explanatory–pragmatic continuum: eligibility, recruitment, setting, organization, flexibility of delivery, flexibility of adherence, follow-up, primary outcome, and primary analysis. Most real trials sit between the poles. Pragmatic trials often use **registry-based infrastructure** — randomization embedded within disease or quality registries that provide eligibility ascertainment, baseline data, and outcome follow-up — dramatically reducing cost while maintaining randomization's causal validity. **Point-of-care trials** recruit patients at the moment of clinical decision; emergency research may proceed under exception-from-informed-consent provisions where consent is impossible.

### 12.9.5 Stepped-wedge cluster randomized trials

In the **stepped-wedge design**, all clusters begin in control and transition to treatment in a randomized sequence over time — a hybrid of parallel and crossover at the cluster level. By the end, all clusters receive the intervention. It is used when withholding a beneficial intervention is unethical or impractical (infection-control protocols, quality-improvement rollouts), or when the intervention is delivered at cluster level.

**Statistical considerations:** the design requires modeling both treatment effect and time effects — treatment is confounded with calendar time; analysis uses mixed-effects models with cluster and period effects; and the **intra-cluster correlation (ICC)** inflates required sample size by the design effect 1 + (m−1)·ICC. Stepped-wedge trials must handle **time trends** (secular improvement can be misattributed to the intervention) and **carryover** (effects persisting after crossover).

### 12.9.6 Cluster randomized trials in depth

**Cluster RCTs** randomize groups — clinics, schools, communities, hospitals — rather than individuals. Required when the intervention is delivered at group level, when individual randomization would cause contamination (patients of the same clinician can't receive different interventions), or when the outcome is inherently group-level (disease transmission).

**Key statistical features:** the **ICC** — the proportion of outcome variance due to cluster membership — is typically small (0.01–0.05) but not negligible; with cluster size 50 and ICC 0.02, the design effect is ~2, doubling required sample size. The **design effect** = 1 + (m−1)·ICC, where m is average cluster size; more clusters with fewer patients each is more efficient than few clusters with many patients. Analysis must account for clustering (mixed-effects models, GEE, cluster-robust standard errors); analyzing as if individuals were independent inflates significance. **Contamination** — control-cluster participants receiving the intervention through spillover — biases toward the null and must be assessed.

### 12.9.7 Other efficient designs: crossover, factorial, enrichment, seamless phase II/III

**Crossover trials** assign each participant to treatment and control in sequence, using the participant as their own control. They are highly efficient for chronic, stable conditions where the outcome returns to baseline between periods and carryover can be managed by washout. The design fails when the condition is progressive, the treatment has irreversible effects, or carryover cannot be eliminated; the **CONSORT crossover extension** requires reporting the washout period and the analysis of period effects. The two-treatment two-period crossover doubles information per patient; multi-period designs (e.g., Williams designs) balance period and sequence effects.

**Factorial trials** test two or more interventions simultaneously by crossing them (e.g., a 2×2 design testing drug A yes/no and drug B yes/no). They answer main-effect questions for each intervention plus the interaction, at the cost of requiring larger samples to detect interactions. Factorial designs are efficient when interventions are independent and when the interaction is of secondary interest — e.g., testing whether a statin adds benefit in patients already on a polypill.

**Enrichment designs** restrict enrollment to participants likely to respond — by biomarker (targeted enrichment), by a run-in period demonstrating tolerance or early response, or by adaptive enrichment that drops non-responding subgroups at interim. They increase power and reduce exposure of non-responders to ineffective treatment, but narrow generalizability: the estimand becomes the effect *in the enriched population*, and results must be labeled accordingly.

**Seamless phase II/III designs** combine dose-finding and confirmatory testing in one trial — phase II arms graduate to phase III expansion without restarting infrastructure. The statistical challenge is controlling type-I error across the seamless transition; group-sequential and combination-test methods handle it.

### 12.9.8 Microrandomized trials and just-in-time adaptive interventions

A **microrandomized trial (MRT)** randomizes treatment at many decision points within the same individual — e.g., randomizing whether to send a mobile-health prompt at each of 50 daily decision points. It is the experimental analog of intensive longitudinal data, enabling estimation of *time-varying* treatment effects and moderation by context (location, mood, recent behavior). **Just-in-time adaptive interventions (JITAI)** are the interventions such trials evaluate: treatments delivered when a person's context and state indicate need — the methodological backbone of digital-health and behavioral-medicine research. The statistical challenge is the enormous multiplicity of decision points and the need for marginal structural models or weighted estimators to handle time-varying confounding and treatment.

---

## 20. REAL-WORLD DATA SOURCES IN DEPTH

### 20.1 Claims and administrative data

Records generated for billing and reimbursement — medical claims, pharmacy claims, insurance eligibility files. US sources: Medicare claims (Parts A/B/D), Medicaid, commercial payer claims (MarketScan, Optum, IQVIA); other systems: national insurance claims databases (Japan's NDB, Taiwan's NHIRD, Nordic registries).

**Strengths:** very large populations enabling rare-outcome and subgroup analyses; longitudinal continuous enrollment capturing real-world treatment sequences and adherence; routinely collected at low marginal cost; and population-representative, capturing patients excluded from trials (elderly, comorbid, nonadherent).

**Characteristic biases:** **confounding by indication** — the dominant problem, sicker patients get more treatment; **outcome misclassification** — claims record billing diagnoses, not clinical diagnoses, and coding varies; **exposure misclassification** — dispensing ≠ ingestion; **missing clinical detail** — no lab values, severity scores, or notes, so key confounders are often absent; **selection** — only insured populations are visible; and the **healthy adherer effect**. Appropriate uses: drug-safety surveillance (FDA Sentinel, EMA analyses), comparative effectiveness of established treatments, utilization and cost studies, and hypothesis generation.

### 20.2 Electronic health records

Data generated in the course of clinical care — demographics, diagnoses, medications, laboratory results, vital signs, notes, imaging, procedures.

**Strengths:** clinical detail that claims lack (labs, vitals, imaging); real-world clinical context; NLP extraction from unstructured notes; and **common data models** — OHDSI/OMOP standardizes EHR data across sites, enabling federated analyses without centralizing patient data.

**Characteristic biases:** **missingness** — data recorded for clinical purposes, missing non-randomly (sicker patients have more data); **site variation** in EHR systems and documentation; **linkage challenges** to claims, registries, or wearables; **selection** toward academic-center populations; and privacy/governance complexity. Appropriate uses: comparative effectiveness with rich confounder adjustment, phenotyping for trial recruitment, predictive-model development and validation, and learning-health-system infrastructure.

### 20.3 Disease and quality registries

Condition-specific databases with standardized protocolized collection — cancer registries (SEER; national registries worldwide), cardiac registries (NCDR), joint-replacement registries, transplant registries, and disease-specific cohorts (cystic fibrosis, HIV).

**Strengths:** standardized, protocolized collection yields higher data quality than routine EHR or claims; complete case ascertainment within defined geography or systems; long-term follow-up over decades; and disease-specific clinical detail (cancer stage, ejection fraction, viral load) that generic sources lack. **Limits:** voluntary or mandate-dependent participation can introduce selection; data collection burden limits scale; registry definitions and coding may drift over time; and generalizability depends on the registry's catchment. Registries are the backbone of many surgical and device studies where RCTs are infeasible, and they increasingly serve as the infrastructure for registry-based RCTs.

### 20.4 Pragmatic-trial and registry-linked data

The boundary between RWD and trial data is blurring: registry-based RCTs generate RWD-grade real-world populations with randomization-grade inference; pragmatic trials embedded in routine care produce data that are simultaneously trial and real-world evidence. The FDA's RWE framework (2018) and the 21st Century Cures Act formalized regulatory acceptance of RWE for certain decisions — particularly for post-market safety, device registries, and rare diseases where RCTs are infeasible. The framework's five components — data relevance, study design appropriateness, data quality, transparency, and study conduct — mirror the appraisal logic of Chapter 14 applied to non-randomized data.

### 20.5 Wearables and patient-generated data

Smartwatches, continuous glucose monitors, actigraphy, mobile-app symptom diaries, and implantable sensors generate dense longitudinal data on physiological and behavioral states outside clinical encounters.

**Strengths:** continuous rather than episodic measurement; patient-centered outcomes captured in natural environments; potential for early detection of deterioration; and objective measures of adherence and exposure (e.g., step counts as a behavioral intervention's dose).

**Characteristic biases and limits:** **device heterogeneity** — different devices measure the same construct differently; **engagement bias** — who wears and syncs devices is self-selected; **algorithmic opacity** — proprietary scoring algorithms (sleep stages, arrhythmia detection) are trade secrets, complicating validation; **data deluge without clinical endpoints** — steps and heart-rate variability are intermediate measures whose link to hard outcomes is often unproven; and **regulatory ambiguity** — whether a wearable-derived measure is a "device," a "biomarker," or a "patient-reported outcome" affects how it can support claims. Wearables are most credible as **adjuncts** — enriching trial data, enabling pragmatic measurement, generating hypotheses — rather than as standalone evidence for regulatory or guideline decisions.

### 20.6 Biobanks, genomics, and omics data

Population biobanks (UK Biobank, All of Us, FinnGen, deCODE) and disease-specific cohorts link germline and somatic genomic data to longitudinal phenotypes and outcomes. They enable **Mendelian randomization** at scale, pharmacogenomic studies, polygenic risk score development, and drug-target validation — and they generate the instrumental-variable evidence that Section 10.9 relies on. Their characteristic biases: **healthy volunteer bias** (biobank participants are healthier than the general population), **ancestry bias** (genomic findings from European-ancestry cohorts may not transport), and **survivor bias** (deceased individuals are underrepresented). Omics data (transcriptomics, proteomics, metabolomics) add layers of molecular phenotype but multiply the multiple-testing burden and the risk of overfitting.

### 20.7 Social media and web data

Search-engine queries, social-media posts, and online health-community activity provide real-time signals of disease outbreaks (Google Flu Trends — instructive failure), medication adherence, and patient experience. Their methodological problems are severe: **selection bias** (who posts is not representative), **bot and astroturf contamination**, **privacy concerns**, **language and platform bias**, and **no clinical validation** of inferred states. They are most useful as **complementary surveillance** — hypothesis generation and early-warning — not as evidence for causal or clinical claims.

### 20.8 Data quality, linkage, and the common data model

RWD's credibility depends on **data quality** — completeness, accuracy, consistency, and timeliness — and on **linkage** across sources (EHR to claims to registry to wearable). The **OMOP Common Data Model** and OHDSI network standardize structure and vocabularies, enabling federated analyses where patient-level data never leaves the source institution. Key quality dimensions: **plausibility** (do values fall in expected ranges?), **conformance** (do records follow expected patterns?), **completeness** (are expected data present?), and **timeliness** (how current are the data?). Negative-control calibration (Section 10.13) provides empirical evidence of residual systematic error.

---

## 21. EXTERNAL VALIDITY AND TRANSPORTABILITY IN DEPTH

### 21.1 The estimand of applicability

**Internal validity** asks whether a study's results are unbiased for its own population; **external validity** (generalizability or transportability) asks whether those results apply elsewhere. The distinction matters because the populations differ: trial participants are systematically different from real-world patients — younger, healthier, more adherent, more motivated, with fewer comorbidities and better access. The "efficacy–effectiveness gap" is the empirical signature of this difference.

### 21.2 Assessing applicability

Formal tools structure the assessment. **QUADAS-2** and **PROBAST** explicitly separate *risk of bias* (internal validity) from *applicability concerns* (external validity) across participants, index test/predictors, and outcomes. For trials, the **PRECIS-2** pragmatic-explanatory continuum characterizes how far a trial sits toward real-world conditions. For systematic reviews, **applicability assessments** ask whether the included studies' populations match the intended clinical question — a review of trials in high-income countries may not transport to low-resource settings.

### 21.3 Quantifying transportability

When the target population differs from the study population, the effect estimate must be transported. Methods include:

- **Weighting/reweighting** — reweighting the study sample to match the target population's covariate distribution (inverse probability of sampling weights, or propensity-score calibration).
- **G-computation/standardization** — modeling the effect as a function of effect modifiers and standardizing to the target population's covariate distribution.
- **Meta-regression on population characteristics** — testing whether effect sizes vary with population features (age, comorbidity burden, baseline risk) across studies.
- **Target-trial emulation in the target population** — the strongest form: replicate the trial's design in the actual target population using observational data and the causal-inference methods of Section 10.

### 21.4 Heterogeneity of treatment effects

Even within a trial, effects vary across patients — the **treatment-effect heterogeneity** that personalized medicine seeks to exploit. Methods for estimating individual-level effects include causal forests, Bayesian additive regression trees, and meta-learners (T-learner, S-learner, X-learner). The challenge is that individual-level effect estimation requires far larger samples than average-effect estimation, and most trials are powered only for the latter. Subgroup analyses — the traditional approach — are vulnerable to multiplicity, low power, and ecological fallacy (a subgroup defined by a baseline characteristic may not be the subgroup that actually benefits).

### 21.5 The diversity mandate

Regulatory and funder pressure is increasing trial diversity — the FDA's 2020 guidance on diversity plans, the NIH's inclusion policy, and journal requirements push for enrollment reflecting the populations that will use the intervention. Underrepresentation of women, racial and ethnic minorities, elderly patients, and low-income populations is not merely an equity issue but a validity issue: if effect modifiers correlate with the excluded characteristics, the average effect estimate is biased for the populations most in need.

---

## 22. SYNTHESIS: WHERE CAUSAL INFERENCE, TRIAL DESIGN, AND REAL-WORLD DATA MEET

The three threads of this installment converge on a single insight: **the credible causal claim in modern medicine is rarely the product of a single design**. A drug's effect might be estimated by an RCT (internal validity, efficacy), transported to real-world populations via target-trial emulation in claims data (external validity, effectiveness), stress-tested by negative controls and E-values (robustness to unmeasured confounding), and monitored continuously through sentinel surveillance (long-term safety). Each method contributes a different kind of validity; no single method supplies all of them.

The mature methodological stance is therefore **triangulation over hierarchy**: not "RCTs are best, observational is worst" but "different designs answer different questions, and the strongest evidence base is the one where designs converge." Where they diverge — efficacy exceeding effectiveness, trial effects attenuating in practice — the divergence itself is informative, pointing to implementation failure, population differences, or the fragility of the original estimate.

Part 004 continues the deepening: advanced evidence synthesis (network meta-analysis, IPD meta-analysis, living/umbrella/scoping/rapid reviews), diagnostic and prognostic research in depth, implementation science frameworks in depth, research waste and integrity, metascience and reproducibility, publication bias and p-hacking, predatory publishing, open science, patient involvement, and research priority setting — followed by the domain synthesis and consolidated reference archive.
