---
title: "TREATISE — PART 005: STUDY DESIGN TAXONOMY — EXPERIMENTAL, OBSERVATIONAL, SELF-CONTROLLED, QUASI-EXPERIMENTAL AND ADAPTIVE DESIGNS"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_077/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
---

## TREATISE — PART 005: STUDY DESIGN TAXONOMY — EXPERIMENTAL, OBSERVATIONAL, SELF-CONTROLLED, QUASI-EXPERIMENTAL AND ADAPTIVE DESIGNS

### 34. THE EXPERIMENTAL DESIGN SPACE

Chapter 9 introduced the randomized controlled trial as the canonical experimental design; Part 002 noted the family of variants without enumerating them. This chapter completes the taxonomy. The design of an experiment is the choice of how units (individuals, clusters, sites) are allocated to interventions and how information accumulates over time. Every design embodies a trade-off among **internal validity** (freedom from bias), **external validity** (generalisability), **efficiency** (information per unit cost), **feasibility**, and **ethics**. No design maximises all five; the art of trial design is choosing which validity to sacrifice and which to protect.

The taxonomy that follows is organised as a decision tree: first by whether allocation is randomised; then by whether units are individuals or clusters; then by the allocation pattern (parallel, crossover, factorial); then by whether the design adapts to accumulating data (group sequential, adaptive, Bayesian); then by the trial's scope (single question, platform, basket, umbrella); and finally by its explanatory stance (explanatory, pragmatic, hybrid).

#### 34.1 Classical parallel-group RCTs

The **parallel-group RCT** assigns each participant to one arm at baseline and follows all arms to a common endpoint. Its variants are defined by their inferential target:

- **Superiority trials** test whether one treatment is better than another; the null is equality. They are the default and support the largest inferential claims.
- **Non-inferiority (NI) and equivalence trials** test whether a new treatment is no worse (or statistically equivalent) to a standard, within a prespecified margin δ. NI trials dominate generic-drug and biosimilar development, where the new product is presumed similar and the question is whether any difference exceeds clinical acceptability. NI trials require *const assay sensitivity* — the trial must be capable of detecting inferiority if it existed — which demands a placebo arm, a historical active-control effect, or both, in many settings. The margin δ must be justified clinically and statistically; overly wide margins render the trial uninterpretable.
- **Pragmatic vs explanatory trials** (discussed at 34.8) are not inferential variants but stance variants of the same parallel design.

Key design features of the classical RCT: **allocation concealment** (preventing foreknowledge of assignment, which is distinct from blinding), **blinding** of participants, providers, assessors, and analysts where feasible, **intention-to-treat (ITT)** analysis as the primary analysis (all randomised participants analysed in their assigned arm regardless of adherence), **per-protocol** analysis as a sensitivity analysis, and **pre-specified stopping rules**. The ITT principle preserves the randomisation's exchangeability: analysing only adherent participants breaks the balance that randomisation created and reintroduces confounding.

The **estimand framework** of ICH E9(R1) formalises the causal question: a trial estimates a treatment effect for a specific **population** (all randomised), **treatment condition** (assignment vs. receipt vs. adherence), **endpoint** (outcome definition and measurement), and **intercurrent-event strategy** (how to handle events like treatment discontinuation or rescue medication). Different choices yield different estimands; the estimand must be declared before unblinding.

#### 34.2 Factorial designs

A **factorial design** crosses two or more interventions, so each participant receives a combination of factors. A 2×2 factorial assigns participants to four cells: neither, A only, B only, and A+B. The design simultaneously estimates the main effect of each factor and their **interaction**.

Factorial designs are efficient when the factors are plausibly independent in their effects (e.g., two different drugs for two different diseases) and when interactions are of secondary interest. The classic example is the Physicians' Health Study factorial arm testing aspirin and β-carotene simultaneously; the Women's Health Initiative used a 2×2 factorial for hormone therapy and dietary modification. The efficiency gain is real but conditional: if a significant interaction exists, the main-effect estimates become ambiguous, and the sample size must be inflated to power the interaction test, which is typically underpowered by design. Factorial designs are also used in screening trials where multiple candidate interventions are tested against a shared control — the "multi-arm" logic extended into the factorial structure.

#### 34.3 Crossover designs

A **crossover design** assigns each participant to receive interventions in sequence, with a washout period between periods. Each participant serves as their own control, which removes all time-invariant between-person confounding and dramatically reduces the required sample size — often by a factor of two to five compared with a parallel design, because the within-person comparison has much smaller variance.

The design's validity rests on three assumptions: (1) the **carryover effect** is absent or adequately washed out — if treatment A's effect persists into the period when B is given, the second-period comparison is contaminated; (2) the outcome is **stable over time** absent treatment (no secular trend confounding the period effect); (3) the treatment effect is **symmetric** — the effect of A-then-B equals B-then-A (no sequence-by-treatment interaction). Washout periods must exceed the treatment's pharmacological and biological duration; for chronic diseases with irreversible outcomes (death, permanent organ damage) or treatments with prolonged effects (surgery, vaccines), crossover is infeasible. Crossover designs dominate early-phase pharmacology (bioequivalence, dose-ranging) and chronic stable conditions (migraine prophylaxis, hypertension drug comparisons) but are rare in mortality trials.

#### 34.4 Cluster randomized trials

A **cluster randomized trial (CRT)** randomises groups — clinics, schools, villages, hospitals — rather than individuals. Clustering is necessary when the intervention operates at the group level (water fluoridation, school-based vaccination campaigns, community health-worker programmes), when individual randomisation would contaminate (vaccination affects unvaccinated neighbours), or when logistics demand group allocation.

The statistical consequence is **intracluster correlation (ICC)**: outcomes of individuals within a cluster are correlated, so the effective sample size is smaller than the nominal count. The **design effect** DEFF = 1 + (m − 1)·ρ, where m is the cluster size and ρ the ICC, inflates the required sample size: a CRT with clusters of 50 and ICC 0.05 has DEFF ≈ 3.45, requiring roughly 3.5 times as many participants as an individually randomised trial for the same power. CR trials also face **recruitment bias** (participants may be enrolled after cluster allocation is known), **contamination** across clusters, and analytic challenges (the analysis must account for clustering — mixed models, generalised estimating equations, or cluster-robust variance — and the number of clusters, not individuals, is the effective unit for inference).

**Stepped-wedge designs** randomise the *timing* of intervention rollout: all clusters begin in control and sequentially cross over to intervention at randomised times. The design is ethically attractive (everyone eventually receives the intervention) and logistically convenient (phased implementation), and it yields both within-cluster and between-cluster comparisons. Analysis requires careful handling of time trends and the within-cluster correlation structure; the Hussey-Hughes mixed model and more recent within-between and generalised least-squares approaches are standard. Stepped-wedge trials are common in implementation research (rollout of electronic health records, guideline adoption) and health-systems interventions.

**Split-plot designs** randomise some factors at the cluster level and others at the individual level within clusters — the classic agricultural analogue. In health research they arise when the intervention has components at multiple levels (e.g., clinic-level policy plus patient-level counselling).

#### 34.5 Latin-square and fractional factorial designs

**Latin-square designs** arrange treatments so that each treatment appears once in each row and column — used when two nuisance factors (e.g., period and carryover, or two blocking variables) must be balanced simultaneously. They are efficient for testing multiple treatments against a common control in small samples but cannot estimate all interactions.

**Fractional factorial designs** test a subset of the full factorial combinations, chosen so that main effects (and sometimes two-way interactions) are estimable but higher-order interactions are aliased (confounded) with lower-order ones. They are used in screening experiments — e.g., testing which of 12 implementation-strategy components drive behaviour change — where the full 2^12 design is infeasible. Fractional designs trade interaction resolution for feasibility; the choice of fraction (the defining relation) determines which effects are aliased and must be justified a priori.

#### 34.6 Group-sequential and alpha-spending designs

A **group-sequential design** analyses accumulating data at pre-specified interim looks, with a spending function controlling the overall Type I error across looks. The canonical spending functions:

- **O'Brien-Fleming**: conservative early, liberal late — the boundary is high at early looks and approaches the nominal z at the final look. Preferred when early stopping for efficacy is less important than controlling false positives and when the treatment effect is expected to grow over time.
- **Pocock**: constant boundary across looks — aggressive early stopping; maximises the chance of early termination for any true effect but spends Type I error faster.
- **Haybittle-Peto**: an informal boundary (often p < 0.001 or z > 3.0 at interims, nominal 0.05 at final) — simple, widely used, slightly conservative.
- **Lan-DeMets / Kim-DeMets alpha-spending functions**: continuous spending functions that approximate O'Brien-Fleming or Pocock shapes while allowing flexible, unplanned-looking schedules; the alpha spent by information fraction t follows a specified function α(t).

The **conditional error function** formalises the group-sequential test: at each interim, the conditional Type I error given the data so far defines a boundary for the remaining data. **Conditional power** is the probability of rejecting H0 at the end given current data and a hypothesised effect; **stochastic curtailment** stops the trial when conditional power under the null exceeds a threshold (futility) or under the alternative is hopeless. **Predictive power** (Bayesian) averages conditional power over the posterior of the effect — a smoother decision criterion that incorporates uncertainty about the true effect.

The price of interim looks is **alpha inflation**: two looks at α = 0.05 without adjustment give overall Type I error ≈ 0.083. Spending functions preserve the overall level; naive repeated testing does not. **Futility boundaries** and **non-binding futility** rules manage the other direction — stopping for lack of benefit — and must be distinguished from efficacy boundaries because stopping for futility changes the operating characteristics differently.

#### 34.7 Adaptive designs: beyond group-sequential

**Adaptive designs** modify aspects of the trial based on accumulating data while preserving validity. Types include:

- **Sample-size re-estimation**: increase or decrease the planned sample size based on interim variance or effect estimates. Variance-based re-estimation is valid without adjustment (it does not use unblinded outcome data); effect-based re-estimation can inflate Type I error unless handled by combination tests or pre-specified rules.
- **Adaptive allocation (response-adaptive / multi-armed bandit)**: shift allocation probabilities toward better-performing arms. Bandit designs maximise information or participant benefit but complicate inference — the allocation probabilities depend on outcomes, inducing selection that must be handled by specialised methods (e.g., always-valid p-values, confidence sequences).
- **Arm dropping**: discontinue ineffective or harmful arms at interim (the MAMS logic below).
- **Seamless phase II/III**: combine dose-finding and confirmatory testing in one trial, using phase-II data to select doses and phase-III data to confirm — saving the time and patients of separate trials at the cost of more complex inference.

All adaptive designs share a requirement: the adaptation rule must be **pre-specified** in the protocol, and the analysis must account for the adaptation (the "adaptive analysis" problem). Designs that adapt on unblinded data require combination tests, inverse-normal methods, or Bayesian posterior probabilities to maintain error control. Post-hoc adaptation is methodologically indefensible.

#### 34.8 Platform, basket, umbrella and MAMS trials

**Platform trials** test multiple interventions against a shared control arm within a single protocol, with arms added or dropped over time. The I-SPY 2 breast-cancer trial and STAMPEDE prostate-cancer trial are canonical examples. Platform trials exploit **shared infrastructure** (control arm, eligibility criteria, endpoints), achieve economies of scale, and allow comparison of multiple questions within one framework. The master protocol specifies the framework; each arm has its own statistical analysis plan. The shared control arm must be protected against "control arm contamination" by concurrent interventions and against bias from non-concurrent controls (hence the need for careful handling of time trends and concurrent controls).

**Basket trials** test a single intervention across multiple disease types sharing a molecular target (e.g., a BRAF inhibitor across melanoma, colorectal, thyroid cancers with BRAF V600E). The "basket" assumes the target, not the organ, determines response. Basket trials are efficient for rare molecular subgroups but require that the target be causally relevant across histologies — a biological assumption tested, not assumed. Bayesian basket designs (e.g., EXNEX, MEMO) allow borrowing of information across baskets while shrinking estimates toward histology-specific effects when heterogeneity is present.

**Umbrella trials** test multiple interventions within a single disease (e.g., multiple agents for non-small-cell lung cancer, each targeting a different pathway). The "umbrella" covers the disease; each arm is a different treatment. Umbrella trials enable rapid comparison of competing therapies within a common population and control arm.

**Multi-arm multi-stage (MAMS)** designs extend group-sequential logic to multiple treatment arms, dropping arms for futility at interim stages while retaining a shared control. The STAMPEDE and FOCUS4 trials exemplify MAMS. MAMS designs require careful control of family-wise error when multiple comparisons are made; Dunnett's test and closed-testing procedures are standard.

**Bayesian adaptive designs** replace frequentist error control with posterior probabilities: interim decisions are based on P(effect > threshold | data) or predictive probabilities of trial success. Bayesian platform, basket, and umbrella trials (e.g., REMAP-CAP for COVID-19, which used Bayesian response-adaptive randomisation across multiple domains) can borrow strength across subgroups, incorporate external evidence via priors, and make decisions on clinically meaningful quantities rather than p-values. The trade-off is prior sensitivity and the need for careful prior specification — a Bayesian trial's conclusions are conditional on the prior, and stakeholders must accept that.

#### 34.9 Design safeguards: allocation concealment, blinding, and analysis populations

Three procedural safeguards distinguish a well-conducted trial from a merely randomised one. **Allocation concealment** prevents those enrolling participants from knowing the upcoming assignment — it is implemented by central randomisation, sealed envelopes, or interactive response systems, and it protects against selection bias at enrolment. **Blinding** prevents knowledge of assignment from influencing behaviour or assessment: participants (placebo control of expectations), providers (performance bias), outcome assessors (detection bias), data analysts (analysis bias), and even the sponsor (reporting bias) can each be blinded independently. Where blinding is impossible (surgical trials, behavioural interventions), **sham procedures** or **objective endpoints** substitute. **Analysis populations**: intention-to-treat (all randomised, preserving exchangeability), per-protocol (adherent only, vulnerable to confounding by adherence but estimates the effect under full compliance), and as-treated (analysed by received treatment, vulnerable to crossover contamination). The estimand determines which is primary; ITT is the default for superiority, per-protocol may be primary for non-inferiority.

**Pragmatic, explanatory and hybrid trials; real-world evidence**

**Explanatory trials** (efficacy trials) test whether a treatment works under ideal conditions — strict eligibility, standardised delivery, high adherence, placebo control. They maximise internal validity and answer "can it work?" **Pragmatic trials** test whether a treatment works in routine practice — broad eligibility, flexible delivery, usual-care comparator, outcomes that matter to patients. They maximise external validity and answer "does it work in the real world?" **Hybrid trials** blend the two, with stratified populations or embedded implementation measures.

**Real-world evidence (RWE)** from pragmatic trials, registries, EHRs, and claims data complements RCTs but does not replace them for causal questions where confounding is strong. The **estimand framework** applies equally: a pragmatic trial's estimand is the effect in the eligible population under real-world conditions; an explanatory trial's estimand is the effect under ideal conditions. The two answers can differ substantially — a treatment may work under ideal conditions but fail in practice due to adherence, implementation, or population differences.

#### 34.10 Bayesian adaptive designs in depth

Bayesian adaptive trials replace the frequentist operating characteristics (Type I error, power) with posterior probabilities and decision-theoretic criteria. The core machinery: a **prior distribution** for the treatment effect (often weakly informative or borrowing from historical data); a **posterior** updated sequentially as data accrue; and **decision rules** based on posterior probabilities — e.g., stop for efficacy if P(θ > 0 | data) > 0.99, stop for futility if P(θ > δ_min | data) < 0.1, or continue randomising otherwise.

The advantages are substantial: interim decisions can be made at any time without pre-specified looks (the "anytime-valid" property of Bayesian posteriors under certain conditions); multiple treatments and subgroups can be compared simultaneously with formal borrowing; external evidence can be incorporated via informative priors; and decisions can target clinically meaningful quantities (probability of benefit, probability of harm) rather than p-values. The REMAP-CAP trial for COVID-19 used Bayesian response-adaptive randomisation across multiple domains (anticoagulation, immunomodulators) with real-time adaptation to emerging evidence — a design impossible under classical frequentist constraints.

The disadvantages are equally real: the posterior depends on the prior, and stakeholders must accept that the trial's conclusions are conditional on prior beliefs; prior sensitivity analyses are mandatory; and regulatory acceptance of Bayesian trials requires pre-specification of priors, decision rules, and analysis methods. The FDA and EMA have issued guidance on Bayesian trial design, and Bayesian methods are increasingly accepted for adaptive trials, rare diseases, and platform trials where frequentist multiplicity control is impractical.

**Bayesian predictive probability** is the probability that the trial will succeed given current data and future enrolment — a smoother criterion than conditional power because it integrates over the posterior uncertainty in the effect. A trial with predictive probability > 0.8 is likely to succeed; < 0.2 is likely futile. This criterion naturally balances the information already collected against the remaining uncertainty, and it is the standard stopping rule in many Bayesian adaptive trials.

**Bayesian hierarchical models** enable borrowing across subgroups (e.g., basket trials borrowing across histologies, platform trials borrowing across arms) by modelling subgroup effects as drawn from a common distribution — the partial-pooling approach that shrinks extreme estimates toward the group mean. The degree of borrowing is data-driven: when subgroup effects are similar, borrowing is strong; when they diverge, borrowing weakens. This adaptivity is the Bayesian analogue of random-effects meta-analysis applied within a single trial.

### 35. THE OBSERVATIONAL DESIGN SPECTRUM

Observational designs are organised by the direction of inference (exposure → outcome or outcome → exposure), the unit of observation, and the degree of control over confounding. They are the primary tools when randomisation is impossible or unethical — most of epidemiology operates here.

#### 35.1 Cohort designs: the workhorse of observational epidemiology

**Prospective cohort studies** follow a defined population forward in time, measuring exposure and covariates at baseline (or repeatedly) and observing incident outcomes. They are the strongest observational design for rare exposures and multiple outcomes, support direct measurement of incidence rates and person-time, and permit time-varying exposure and confounder analysis. Framingham, Nurses' Health Study, and UK Biobank are canonical. Their costs are time (decades for chronic disease), expense, and attrition.

**Retrospective cohort studies** use existing data (registries, EHRs, claims) to reconstruct exposure and outcome histories. They are faster and cheaper but depend on data quality and completeness. The distinction between prospective and retrospective is about data collection timing, not design validity — a well-constructed retrospective cohort can be as valid as a prospective one if the data are complete and unbiased.

**Nested case-control studies** embed a case-control analysis within a cohort: cases are all incident cases in the cohort; controls are sampled from the cohort's non-cases at risk at each case's event time. The nested design preserves the cohort's exposure measurement (often pre-outcome) and permits incidence-density sampling — controls are sampled from person-time, matching the case's risk set. This is the design of choice for biomarkers measured in stored samples (nested case-control within a cohort with biobanking) because assay cost is minimised.

**Case-cohort studies** sample a random subcohort at baseline (regardless of outcome) and all cases; the subcohort provides the denominator for risk estimation. Unlike nested case-control, the subcohort is fixed at baseline, so the same controls serve all cases — efficient for multiple outcomes and when exposure measurement is expensive. The analysis uses special weighting (Prentice's method or Barlow's) to account for the case-enriched sampling.

#### 35.2 Case-control designs: efficient for rare diseases

**Case-control studies** sample cases (with the disease) and controls (without) and compare exposure histories. They are efficient for rare diseases (you can oversample cases) and for diseases with long latency (you can study exposure decades before diagnosis). Their weaknesses are recall bias (cases may remember exposures differently), selection bias (controls must represent the source population's exposure distribution), and inability to estimate incidence or absolute risk directly — only odds ratios, which approximate risk ratios when the disease is rare.

**Incidence-density case-control** (also called case-cohort within a cohort, or density sampling) samples controls from person-time at risk, matching the case's risk set — the modern standard because it supports rate-ratio estimation and handles time-varying exposure. **Matched case-control** pairs each case with control(s) on confounders (age, sex, calendar time, neighbourhood) and analyses discordant pairs — efficient when matching variables are strong confounders but can overmatch and reduce efficiency.

#### 35.3 Cross-sectional, case-series and ecological designs

**Cross-sectional studies** measure exposure and outcome simultaneously in a population snapshot. They estimate prevalence and can generate hypotheses, but cannot establish temporality — the exposure may have followed the outcome. They are useful for health surveys, burden estimation, and hypothesis generation, not causal inference.

**Case series** describe a group of patients with a common exposure and outcome (e.g., thalidomide and phocomelia, DES and clear-cell adenocarcinoma). They are the weakest design — no comparison group — but they have generated major discoveries when the signal is large and the background rate is near zero. Modern case series with formal comparison to expected rates (using registry data) are more informative.

**Ecological studies** compare exposure and outcome at the population level (countries, regions, time periods). They are susceptible to the **ecological fallacy**: the association at the group level may not hold at the individual level (e.g., countries with higher fat intake have lower breast cancer rates, but within countries higher fat intake is associated with higher risk). They are useful for generating hypotheses and studying population-level determinants (policy, environment) but cannot support individual-level causal inference.

#### 35.4 Self-controlled designs: each person is their own control

Self-controlled designs eliminate all time-invariant confounding by comparing periods within the same individual — the most powerful control for unmeasured confounding short of randomisation.

**Case-crossover design**: each case serves as their own control; exposure in a "hazard" window before the event is compared to exposure in "control" windows (e.g., the same time on previous days/weeks). Used for transient exposures and acute outcomes (e.g., air pollution and myocardial infarction, exertion and sudden cardiac death). Assumptions: the exposure's effect is transient (no carryover), the outcome is acute, and the control windows are exchangeable with the hazard window (no time trends in exposure). The design cannot study chronic exposures or outcomes with long latency.

**Case-time-control design**: extends case-crossover to adjust for time trends in exposure by adding a separate control group measured over the same calendar periods — separating the exposure's time trend from the case's hazard window. Used when exposure has a secular trend (e.g., medication use increasing over time) that would otherwise confound the case-crossover comparison.

**Self-controlled case series (SCCS)**: used for vaccine safety and drug safety; compares the incidence rate of the outcome in exposed vs. unexposed periods within individuals who experienced the outcome. The SCCS conditions on having the event, so it estimates the relative incidence — a rate ratio within the case series. It is powerful for rare outcomes after vaccination or drug initiation, but requires that the outcome not affect future exposure (no "event-dependent exposure") and that observation be independent of the event (no event-dependent observation time).

#### 35.5 Target trial emulation and related designs

**Target trial emulation (TTE)** applies RCT principles to observational data by specifying the hypothetical trial and emulating its design. The **clone-censor-weight** approach: clone each eligible individual into treatment and control arms; censor each clone when the observed treatment deviates from the assigned arm; weight the uncensored observations by the inverse probability of remaining uncensored. This emulates both randomisation (via cloning) and adherence (via censoring and weighting). TTE has been applied to compare surgical vs. medical treatment, compare glucose-lowering drugs, and evaluate screening strategies — questions where RCTs are infeasible or unethical.

**New-user designs** restrict analysis to individuals initiating treatment (incident users) rather than prevalent users, avoiding the bias from prevalent-user immortal time (prevalent users have survived to treatment initiation, creating immortal person-time). **Active-comparator designs** compare new users of drug A vs. new users of drug B (rather than vs. non-users), balancing indication and severity — the standard for comparative effectiveness in pharmacoepidemiology.

#### 35.6 Hybrid and emerging observational designs

Several designs blur the boundary between experimental and observational. **N-of-1 trials** randomise treatment order within a single patient over multiple periods — a crossover design applied to one individual, producing patient-specific causal estimates and serving as both clinical care and evidence generation. They are particularly valuable for chronic symptomatic conditions (migraine, chronic pain, insomnia) where treatment response is highly individual. Aggregated N-of-1 trials form a form of randomised evidence with maximal external validity.

**Stepped-wedge cluster trials** (described above) are also increasingly used in implementation science as a hybrid of experimental rigour and pragmatic rollout — the intervention is delivered as it would be in routine practice, but randomisation of timing provides causal identification.

**Registry-based randomised trials** embed randomisation within disease registries, combining the infrastructure efficiency of observational studies with the causal validity of randomisation. The **target trial emulation within registries** approach uses registry data to emulate trials that would be infeasible to run prospectively.

**Mendelian randomisation within cohorts** combines genetic instruments with rich phenotypic data — one-sample MR in cohorts like UK Biobank — enabling multivariable MR (adjusting for correlated exposures), non-linear MR (testing dose-response), and MR with measured confounders. These designs are becoming the standard for causal inference in genetic epidemiology.

**Negative-control and falsification designs** embed the bias-detection logic of experimental design into observational studies: include outcomes or exposures that should show no association (negative controls) to detect residual confounding, and pre-specify **falsification endpoints** — analyses that should produce null results if the methods are valid — as a form of internal validation.

### 36. QUASI-EXPERIMENTAL DESIGNS AND NATURAL EXPERIMENTS

When randomisation is impossible, quasi-experimental designs exploit natural experiments — events or policies that assign treatment as-if randomly.

**Regression discontinuity designs (RDD)** exploit a threshold rule: individuals just above and just below a cutoff (e.g., a poverty threshold for programme eligibility, a test score for scholarship) are compared, assuming they are exchangeable except for treatment. RDD is credible when the cutoff is sharp, manipulation is limited, and the relationship between the running variable and outcome is smooth at the cutoff. It provides local average treatment effects near the threshold — internally valid but limited in generalisability.

**Difference-in-differences (DiD)** compares the change in outcomes in a treated group vs. an untreated group over time, assuming parallel trends absent treatment. It is widely used in policy evaluation (e.g., Medicaid expansion and mortality) but requires the parallel-trends assumption, which is untestable and often violated; recent advances (event-study plots, synthetic control methods, staggered-adoption robust estimators) address these issues.

**Interrupted time series (ITS)** analyses outcome trends before and after an intervention at a population level, using segmented regression to estimate the level and slope change. It is powerful for policy interventions (smoking bans, vaccination campaigns) but requires sufficient pre-intervention data and is vulnerable to concurrent events.

**Instrumental variables (IV)** estimate causal effects using a variable that affects the outcome only through the exposure. The canonical epidemiologic IV is **Mendelian randomisation (MR)**: genetic variants associated with the exposure (e.g., BMI-associated SNPs) are used as instruments to estimate the effect of the exposure on the outcome, exploiting the random allocation of alleles at conception. MR assumptions: (1) relevance — the variant is strongly associated with the exposure; (2) independence — the variant is independent of confounders; (3) exclusion restriction — the variant affects the outcome only through the exposure. Violations (pleiotropy — the variant affects the outcome through other pathways) are common; methods to detect and adjust for pleiotropy include MR-Egger regression (tests for directional pleiotropy), weighted median MR (robust to up to 50% invalid instruments), and MR-PRESSO (detects outlier variants).

**Two-sample MR** uses summary statistics from separate GWAS of exposure and outcome — efficient and avoids winner's curse, but requires the samples to be from the same population and the exposure-outcome association to be mediated through the exposure. **One-sample MR** uses individual-level data — more flexible but vulnerable to weak-instrument bias.

**Two-stage least squares (2SLS)** is the standard IV estimator: first stage regresses exposure on instruments and covariates; second stage regresses outcome on predicted exposure and covariates. 2SLS is consistent under the IV assumptions but can be biased in finite samples (especially with weak instruments); **limited information maximum likelihood (LIML)** is more robust to weak instruments. **Generalised method of moments (GMM)** extends IV to multiple instruments and nonlinear models, optimally weighting moments by their covariance.

**Mendelian randomisation in depth.** MR exploits the random assortment of genetic variants at conception as a natural experiment. The exposure is a modifiable risk factor (BMI, LDL cholesterol, blood pressure); the instrument is a set of SNPs associated with the exposure from GWAS; the outcome is the disease of interest. The MR estimate is the ratio of the variant-outcome association to the variant-exposure association (for a single variant), or a weighted combination across variants (for multiple instruments). The key assumptions — relevance, independence, exclusion restriction — are testable only partially: relevance via F-statistics (weak instruments bias toward the null in two-sample MR, toward the confounded estimate in one-sample MR); independence via population stratification checks; exclusion restriction via pleiotropy tests and sensitivity analyses.

Pleiotropy-robust methods form a hierarchy: **MR-Egger regression** allows directional pleiotropy (the InSIDE assumption — instrument strength independent of direct effect) and tests for it; **weighted median MR** is robust to up to 50% invalid instruments; **MR-PRESSO** identifies and removes outlier variants driving pleiotropy; **multivariable MR** adjusts for pleiotropic pathways by including genetic variants for correlated exposures; **MR with negative controls** uses outcomes known not to be affected by the exposure to calibrate bias. **Non-linear MR** tests whether the exposure-outcome relationship is dose-dependent (e.g., J-shaped for alcohol). **Two-sample MR** remains the most common design because it avoids winner's curse and requires only summary statistics — but it cannot adjust for individual-level confounders or test non-linear relationships.

**Mendelian randomisation assumptions in detail.** Relevance requires that the genetic variants are strongly associated with the exposure — weak instruments bias MR estimates toward the null in two-sample designs but toward the confounded observational estimate in one-sample designs. Independence requires that the variants are not associated with confounders — population stratification (ancestry differences correlating with both variant frequency and outcome) is the main threat, addressed by restricting to homogeneous populations, adjusting for principal components, or using within-family designs. Exclusion restriction requires that the variants affect the outcome only through the exposure — pleiotropy (variants affecting multiple traits) is the main violation, addressed by the sensitivity methods above. The three assumptions are hierarchical: relevance is testable, independence is partially testable, exclusion restriction is largely untestable — which is why MR is best viewed as a complement to, not a replacement for, other causal methods.

### 35.7 Worked example: choosing a design for a causal question

Suppose the question is: "Does sodium-glucose cotransporter-2 (SGLT2) inhibitor initiation reduce cardiovascular death in type 2 diabetes patients with established cardiovascular disease?" A parallel-group RCT is infeasible (the drug is already standard of care; withholding it would be unethical). A retrospective cohort comparing new users of SGLT2 inhibitors vs. other glucose-lowering drugs is feasible but vulnerable to confounding by indication (sicker patients may be preferentially prescribed SGLT2 inhibitors) and channeling bias. A **new-user, active-comparator cohort** with propensity score adjustment addresses much of this: restrict to incident users, compare SGLT2 inhibitors vs. DPP-4 inhibitors (a reasonable active comparator), adjust for measured confounders via propensity scores or TTE, and use negative control outcomes (e.g., unrelated cancers) to detect residual confounding. If unmeasured confounding remains a concern, **Mendelian randomisation** using genetic variants associated with SGLT2 inhibitor response (or with glycemic control) provides a complementary estimate under different assumptions. The final causal claim integrates evidence across designs — the cohort for precision and generalisability, MR for robustness to unmeasured confounding — each with its own assumptions made explicit.

### 35.8 Reporting standards and design evaluation

Every design has a reporting standard that specifies what must be documented for reproducibility and appraisal: **SPIRIT** for trial protocols, **CONSORT** for trial reports (with extensions for cluster, crossover, non-inferiority, pragmatic, and adaptive designs), **STROBE** for observational studies, **RECORD** for routinely collected health data, **STROBE-MR** for Mendelian randomisation, and **TARGET** for target trial emulation. These standards are not bureaucratic formalities — they ensure that the design's key features (randomisation method, allocation concealment, blinding, analysis population, missing-data handling, interim analyses) are transparent enough for readers to appraise validity.

Design evaluation proceeds through a structured appraisal: **internal validity** (risk of bias — selection, information, confounding), **external validity** (generalisability — population, setting, intervention fidelity), **precision** (confidence interval width, power), and **feasibility** (was the design implementable as specified?). Risk-of-bias tools — Cochrane RoB 2 for trials, ROBINS-I for non-randomised studies, Newcastle-Ottawa for cohort/case-control — operationalise these appraisals. A design's quality is judged not by its label ("RCT" or "cohort") but by its execution: a poorly conducted RCT can be less valid than a well-conducted cohort study.

### Synthesis: choosing a design

The choice of design is a causal question before it is a statistical one. Randomised designs are preferred when feasible and ethical; their variants (factorial, crossover, cluster, adaptive, platform, basket, umbrella, MAMS) trade efficiency, feasibility, and inferential scope. Observational designs are necessary when randomisation is impossible; their variants (cohort, case-control, cross-sectional, self-controlled, TTE) trade bias, efficiency, and generalisability. Quasi-experimental designs exploit natural experiments when neither randomisation nor standard observational methods suffice. The design determines what causal questions can be answered and what biases must be controlled — and no design eliminates all threats to validity.

#### Table 36.1: Design comparison — key features

| Design | Randomised? | Self-controlled? | Key strength | Key weakness | Best for |
|--------|-------------|------------------|--------------|--------------|----------|
| Parallel RCT | Yes | No | Gold standard causal inference | Cost, ethics, generalisability | Efficacy questions |
| Factorial | Yes | No | Tests multiple interventions efficiently | Interaction underpowered | Multiple independent interventions |
| Crossover | Yes | Yes (within-person) | Small sample, removes between-person confounding | Carryover, unstable outcomes | Chronic stable conditions, bioequivalence |
| Cluster RCT | Yes (clusters) | No | Group-level interventions, contamination control | ICC inflates sample size, fewer effective units | Community/health-system interventions |
| Stepped-wedge | Yes (timing) | No | Everyone gets intervention, phased rollout | Time trends, complex analysis | Implementation research |
| Group-sequential | Yes | No | Early stopping for efficacy/futility | Alpha spending, complexity | Long trials with interim looks |
| Adaptive | Yes | No | Efficiency, flexibility | Complexity, pre-specification critical | Dose-finding, arm dropping, sample re-estimation |
| Platform/basket/umbrella | Yes | No | Shared infrastructure, multiple questions | Master protocol complexity, control contamination | Multiple agents/diseases |
| MAMS | Yes | No | Multi-arm with interim arm dropping | Family-wise error control | Multiple treatments, shared control |
| Prospective cohort | No | No | Rare exposures, multiple outcomes, incidence | Time, cost, attrition | Chronic disease etiology |
| Nested case-control | No (within cohort) | No | Biomarker efficiency, preserves cohort design | Requires cohort infrastructure | Stored-sample biomarker studies |
| Case-cohort | No | No | Multiple outcomes, fixed subcohort | Special weighting, less efficient than nested | Multiple outcomes, expensive exposure |
| Case-control | No | No | Rare diseases, long latency | Recall/selection bias, no incidence | Rare disease etiology |
| Cross-sectional | No | No | Prevalence, hypothesis generation | No temporality | Health surveys, burden |
| Case series | No | No | Hypothesis generation, rare exposures | No comparison group | Signal detection, adverse events |
| Ecological | No | No | Population-level determinants | Ecological fallacy | Policy, environment |
| Case-crossover | No | Yes | Transient exposures, acute outcomes | No chronic exposure, time trends | Air pollution, exertion, drugs |
| Case-time-control | No | Yes | Adjusts for exposure time trends | Requires control group | Time-trending exposures |
| SCCS | No | Yes | Vaccine/drug safety, rare outcomes | Event-dependent exposure/observation | Vaccine safety, drug safety |
| TTE | No (emulated) | Partial | RCT principles on observational data | Clone-censor-weight complexity | Infeasible RCTs |
| RDD | No | No | Sharp local causal inference | Local effects only, manipulation | Threshold-based policies |
| DiD | No | No | Policy evaluation, parallel trends | Parallel-trends assumption | Policy changes |
| ITS | No | No | Population-level interventions | Concurrent events, long pre-period | Policy, public health campaigns |
| IV/MR | No | No | Unmeasured confounding (under assumptions) | Strong assumptions, imprecision | Education→health, genetic instruments |

#### Table 36.2: Adaptive design features

| Feature | Group-sequential | Adaptive | Bayesian adaptive | Platform | MAMS |
|---------|-----------------|----------|-------------------|----------|------|
| Interim looks | Yes | Yes | Yes | Yes | Yes |
| Error control | Alpha spending | Combination tests / pre-spec | Posterior probabilities | Per-arm alpha | Dunnett/closed testing |
| Adaptation | Stopping only | Sample size, allocation, arms | Allocation, borrowing | Add/drop arms | Drop futile arms |
| Analysis | Spending function boundaries | Combination test or adjusted | Posterior prob / predictive | Master protocol SAPs | Stage-wise testing |
| Key risk | Alpha inflation | Post-hoc adaptation | Prior sensitivity | Control contamination | Multiplicity |

#### Table 36.3: Observational design features

| Feature | Cohort | Nested CC | Case-cohort | Case-control | SCCS | TTE |
|---------|--------|-----------|-------------|--------------|------|-----|
| Direction | Exposure→outcome | Exposure→outcome | Exposure→outcome | Outcome→exposure | Within-person | Emulated RCT |
| Denominator | Person-time | Risk set | Subcohort | Controls | Cases only | Clones |
| Temporality | Yes | Yes | Yes | Assumed | Yes | Emulated |
| Incidence | Yes | Rate ratio | Yes (weighted) | No (OR only) | Rate ratio | Yes |
| Confounding control | Adjustment/matching | Matching on time | Adjustment | Matching/adjustment | Self-controlled | Cloning+weighting |
| Best for | Rare exposures | Biomarkers | Multiple outcomes | Rare diseases | Vaccine safety | Infeasible RCTs |

---







## CLOSING NOTE ON PART 005

This installment deepened the study-design taxonomy: experimental designs from classical parallel RCTs through factorial, crossover, cluster, stepped-wedge, Latin-square, fractional factorial, group-sequential, alpha-spending, adaptive, platform, basket, umbrella, MAMS, and Bayesian adaptive designs; observational designs from prospective and retrospective cohorts through nested case-control, case-cohort, case-control, cross-sectional, case-series, and ecological studies; self-controlled designs (case-crossover, case-time-control, SCCS); target trial emulation and related new-user/active-comparator designs; and quasi-experimental designs (RDD, DiD, ITS, IV/MR). Synthesis tables compare designs across validity, efficiency, feasibility, and inferential scope. Together with Parts 001–004, this treatise establishes epidemiology as a unified scientific discipline: a method of measuring, comparing, inferring, and acting on population health data — with its own history, its own logic of evidence, and its own unresolved challenges.
