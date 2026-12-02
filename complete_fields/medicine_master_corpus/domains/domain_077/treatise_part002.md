---
title: "TREATISE — PART 002: CHAPTERS 13–21"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_077/treatise_part002.md
document_type: treatise
last_reviewed: 2026-11-30
---

## TREATISE — PART 002: CHAPTERS 13–21

### 13. MEASURES OF ASSOCIATION: RR, OR, HR, AR, PAR, NNT/NNH

#### 13.1 Relative risk (risk ratio)

The **relative risk (RR)** — also called the risk ratio — is the ratio of the risk (or incidence rate) of disease in the exposed group to that in the unexposed group: RR = I(exposed) / I(unexposed). An RR of 1.0 indicates no association; >1 indicates increased risk; <1 indicates decreased risk (protective). The RR is the primary measure of association in cohort studies and is directly interpretable as the fold-change in risk.

The RR is a **relative** measure — it describes the strength of association but not the absolute magnitude. An RR of 10 for a rare disease may have trivial public health significance; an RR of 1.5 for a common disease may be critical. Clinical and public health decisions require the absolute measures alongside the relative ones.

#### 13.2 Odds ratio

The **odds ratio (OR)** is the ratio of the odds of exposure among cases to the odds of exposure among controls (in case-control studies) or the odds of disease among exposed to unexposed (in cohort studies analyzed by logistic regression). For rare diseases (risk <10%), the OR approximates the RR; for common diseases, the OR overestimates the RR. The OR's mathematical properties — it is symmetric (the OR of disease-exposure equals the OR of exposure-disease), and it is the natural parameter of logistic regression — make it the workhorse of multivariable epidemiologic analysis.

#### 13.3 Hazard ratio

The **hazard ratio (HR)** is the ratio of hazard rates (instantaneous event rates) between groups, estimated by the Cox proportional hazards model. The HR is appropriate for time-to-event data — survival analysis — and is interpretable as a roughly constant relative risk over time if the proportional hazards assumption holds. HRs are commonly reported in clinical trials and cohort studies of mortality and morbidity.

#### 13.4 Risk difference and attributable risk

The **risk difference (RD)** — also called attributable risk or excess risk — is the absolute difference in risk between exposed and unexposed: RD = I(exposed) − I(unexposed). The RD quantifies the excess risk attributable to the exposure. If the exposure is causal and there is no confounding, the RD estimates the **attributable risk among the exposed** — the proportion of disease in the exposed that is due to the exposure.

#### 13.5 Population attributable risk/fraction

The **population attributable risk (PAR)** or **population attributable fraction (PAF)** estimates the proportion of disease in the total population that would be eliminated if the exposure were removed. PAF = P(exposed) × (RR − 1) / [P(exposed) × (RR − 1) + 1], where P(exposed) is the prevalence of exposure in the population. PAF combines the strength of association (RR) with the prevalence of exposure — a common exposure with a modest RR can have a larger PAF than a rare exposure with a large RR. PAF is the measure that matters for population-level prevention: it quantifies the maximum benefit of eliminating an exposure.

#### 13.6 Number needed to treat/harm

The **number needed to treat (NNT)** is the number of patients who must receive an intervention to prevent one additional adverse outcome: NNT = 1 / absolute risk reduction. NNT translates relative benefits into clinically intuitive terms. The **number needed to harm (NNH)** is the analogous measure for adverse effects: NNH = 1 / absolute risk increase.

NNT and NNH are **time-dependent** — the NNT for preventing one death in 5 years differs from the NNT for preventing one death in 1 year. They are also **baseline-risk-dependent** — the same relative benefit produces different NNTs in high-risk vs. low-risk populations. This is why NNTs must always be interpreted with the baseline risk and time horizon specified.

#### 13.7 Interpreting measures of association

No single measure is sufficient. The RR/OR/HR quantify the strength of association; the RD quantifies the absolute excess risk; the PAF quantifies the population-level impact; the NNT quantifies the individual-level benefit. A complete interpretation requires all of these, plus the confidence intervals, the study design, and the assessment of bias and confounding.

#### 13.8 Worked example: smoking and lung cancer

Consider a cohort in which 20% of the population smokes. Suppose smokers have a 10-year lung cancer risk of 5% and non-smokers 1%. The RR is 0.05/0.01 = 5.0 — smokers have five times the risk. The risk difference is 4 percentage points. If 50% of lung cancer cases occur in smokers (i.e., exposure prevalence among cases), the population attributable fraction is approximately 0.5 × (5−1)/[0.5 × (5−1) + 1] = 2/3 ≈ 67% — meaning roughly two-thirds of lung cancer cases would be prevented if smoking were eliminated. The NNT framing: to prevent one lung cancer by eliminating smoking in 100 smokers followed for 10 years, one would need to intervene on 25 smokers (1/0.04) — a crude illustration of how the same association yields different numbers depending on which measure is used. This example shows why epidemiology reports both relative and absolute measures: the RR of 5.0 is impressive, but the absolute risk of 4% over 10 years is what informs individual decisions, and the PAF of 67% is what informs tobacco control policy.

#### 13.9 Confidence intervals and precision

Every measure of association should be reported with a confidence interval — typically 95%. The interval communicates precision: a narrow interval around a large effect is strong evidence; a wide interval around any effect is weak evidence. The relationship between effect size, sample size, and precision is the core logic of statistical power: rare outcomes, small samples, and modest effects all produce wide intervals and uncertain conclusions. Epidemiology's discipline of reporting uncertainty — rather than point estimates alone — is one of its most important contributions to honest inference.

---

### 14. SCREENING AND DIAGNOSTIC-TEST EVALUATION

#### 14.1 The screening problem

Screening tests applied to asymptomatic populations aim to detect disease early — when treatment is more effective — or to identify risk factors before disease develops. Screening is epidemiologically distinct from diagnosis: it is applied to people who do not yet know they are sick, and its value depends on whether early detection improves outcomes, not merely on whether it detects disease.

#### 14.2 The 2×2 table

Diagnostic test evaluation uses a 2×2 table comparing test results to a gold standard:

| | Disease present | Disease absent |
|--|----------------|----------------|
| Test positive | True positive (TP) | False positive (FP) |
| Test negative | False negative (FN) | True negative (TN) |

#### 14.3 Sensitivity and specificity

**Sensitivity** = TP / (TP + FN) — the proportion of diseased individuals correctly identified as positive. High sensitivity minimizes false negatives — few cases are missed.

**Specificity** = TN / (TN + FP) — the proportion of non-diseased individuals correctly identified as negative. High specificity minimizes false positives — few healthy people are falsely labeled as sick.

Sensitivity and specificity are properties of the **test**, not the population — they are (approximately) independent of disease prevalence. They are estimated in studies comparing test results to a gold standard in a defined population.

#### 14.4 Predictive values

**Positive predictive value (PPV)** = TP / (TP + FP) — the proportion of positive tests that are truly diseased. **Negative predictive value (NPV)** = TN / (TN + FN) — the proportion of negative tests that are truly non-diseased.

PPV and NPV depend on **prevalence** — the same test has higher PPV in high-prevalence populations and lower PPV in low-prevalence populations. This is why screening in low-prevalence populations generates many false positives even with highly specific tests. The relationship is described by **Bayes' theorem**: PPV = (sensitivity × prevalence) / [(sensitivity × prevalence) + (1 − specificity) × (1 − prevalence)].

#### 14.5 Likelihood ratios

**Likelihood ratios (LRs)** combine sensitivity and specificity into a single measure that can be applied to individual patients: LR+ = sensitivity / (1 − specificity); LR− = (1 − sensitivity) / specificity. LRs can be applied to pre-test probability to estimate post-test probability — the foundation of diagnostic reasoning. An LR+ >10 or LR− <0.1 is considered strong evidence; 5–10 or 0.1–0.2 moderate; 2–5 or 0.2–0.5 small.

#### 14.6 ROC curves

The **receiver operating characteristic (ROC) curve** plots sensitivity against (1 − specificity) across all possible cut-off values of a continuous test. The **area under the ROC curve (AUC)** summarizes test performance: 1.0 is perfect, 0.5 is no better than chance. ROC analysis enables comparison of tests and selection of optimal cut-offs balancing sensitivity and specificity.

#### 14.7 Screening biases

Screening introduces systematic biases that can create the illusion of benefit:

- **Lead-time bias**: earlier detection appears to prolong survival even if death is not delayed — the patient lives longer *knowing* they are sick, not longer *being* sick.
- **Length-time bias**: screening preferentially detects slowly progressing diseases (which are detectable for longer) rather than aggressive ones — creating an apparent survival advantage for screened cases.
- **Overdiagnosis**: detection of diseases that would never have caused symptoms or death — leading to unnecessary treatment and harm.
- **Volunteer bias**: people who volunteer for screening differ systematically from those who don't.

#### 14.8 Evaluating screening programs

Screening program evaluation requires **randomized trials** comparing screened vs. unscreened populations on **mortality** (not survival time or stage at diagnosis) — the only outcome immune to lead-time and length-time biases. Classic trials include mammography (Swedish Two-County), PSA screening (ERSPC, PLCO), and cervical cytology. The evidence for screening is often weaker than intuitively expected — a humbling lesson in epidemiologic inference.

#### 14.9 The screening dilemma in practice

Screening embodies a fundamental trade-off: the benefit of detecting disease early must be weighed against the harms of false positives (anxiety, unnecessary procedures, overdiagnosis) and false negatives (false reassurance). The quantitative balance depends on prevalence, test characteristics, disease natural history, and treatment effectiveness. This is why screening recommendations are among the most contested areas of evidence-based medicine: the same test can be beneficial in one population (high-risk, high-prevalence) and harmful in another (low-risk, low-prevalence). The **Wilson and Jungner criteria** (1968) — still influential — specify conditions under which screening is justified: the condition should be an important health problem, the test should be acceptable and accurate, treatment should be available and effective, and the screening program should be cost-effective. Modern screening debates — PSA for prostate cancer, mammography starting age, lung cancer CT in smokers — illustrate how these criteria are applied and contested in practice.

#### 14.10 Interval cancers and program monitoring

Screening programs are monitored through **interval cancers** — cases diagnosed between screening rounds — which reveal the test's sensitivity in practice and the disease's growth rate. High interval-cancer rates may indicate insufficient screening frequency or poor test sensitivity; low rates may indicate over-screening. Interval cancers are also a source of litigation and anxiety, and their management shapes screening policy. Program evaluation extends beyond test accuracy to coverage (what proportion of the target population is screened), adherence to follow-up, and cost-effectiveness — an implementation dimension that pure test-accuracy studies miss.

---

### 15. SURVIVAL ANALYSIS

#### 15.1 Time-to-event data

Many epidemiologic questions concern **time to an event**: time to death, time to disease onset, time to treatment failure. Survival analysis handles these data, which are characterized by **censoring** — participants who have not yet experienced the event at the end of follow-up, or who are lost to follow-up. Censoring is informative (those censored may differ from those who remain), requiring specialized methods.

#### 15.2 Kaplan-Meier estimator

The **Kaplan-Meier (product-limit) estimator** estimates the survival function S(t) — the probability of surviving beyond time t — from censored data. It is a step function that drops at each event time, with the size of the drop proportional to the number at risk. The Kaplan-Meier curve is the standard graphical display of survival data.

#### 15.3 Cox proportional hazards model

The **Cox proportional hazards model** is a semiparametric regression model that estimates the effect of covariates on the hazard (instantaneous event rate) while making no assumptions about the baseline hazard's shape. The model assumes **proportional hazards** — the hazard ratio between groups is constant over time. Violations of this assumption (non-proportional hazards) require stratification, time-varying coefficients, or alternative models.

#### 15.4 Competing risks

**Competing risks** occur when individuals can experience multiple possible events, and experiencing one precludes the others (e.g., death from cancer vs. death from heart disease). Standard survival analysis treats competing events as censoring, which can bias estimates; **competing-risks methods** (cumulative incidence functions, Fine-Gray models) handle them correctly.

#### 15.5 Applications

Survival analysis is used throughout epidemiology: evaluating treatments (time to death, progression-free survival), studying disease natural history (time from exposure to disease onset), analyzing recurrent events (hospitalizations), and modeling multi-state processes (disease stages). It is the statistical foundation of clinical trials and cohort studies with time-to-event outcomes.

#### 15.6 Beyond the Cox model

The Cox model is powerful but not universal. **Parametric survival models** (Weibull, log-normal, Gompertz) assume a specific shape for the baseline hazard — useful when the shape is known or when extrapolation beyond the observed follow-up is needed (as in health economic modeling). **Accelerated failure time models** estimate how covariates stretch or compress the time scale rather than multiply the hazard. **Frailty models** account for unobserved heterogeneity (e.g., genetic susceptibility) that makes some individuals inherently higher-risk. **Joint models** combine longitudinal biomarker trajectories with survival outcomes — a rapidly growing area as wearable and biomarker data proliferate.

#### 15.7 Informative censoring and missing data

The validity of survival analysis depends on the censoring assumption: censored individuals should have the same future risk as those still under observation, conditional on measured covariates. **Informative censoring** — when those lost to follow-up differ systematically from those retained — can bias estimates substantially. Methods to address it include inverse probability of censoring weighting, multiple imputation, and sensitivity analyses. In cohort studies with long follow-up, loss to follow-up is often the dominant threat to validity — participants who drop out may be healthier (the "healthy volunteer" effect in reverse) or sicker (too ill to continue), and the direction of bias is rarely obvious. Modern epidemiology treats censoring not as a nuisance but as a first-class methodological problem, with reporting standards (e.g., STROBE) requiring explicit description of loss to follow-up and its potential impact.

---

### 16. META-ANALYSIS AND EVIDENCE SYNTHESIS

#### 16.1 Definition

**Meta-analysis** is the statistical synthesis of results from multiple studies addressing the same question. It combines effect sizes (RRs, ORs, HRs, mean differences) across studies to produce a pooled estimate with greater precision than any individual study. Meta-analysis is the quantitative component of **systematic review** — the structured process of identifying, appraising, and synthesizing all relevant evidence.

#### 16.2 The systematic review process

A systematic review follows a protocol: formulate a question (PICO — Population, Intervention, Comparison, Outcome), search comprehensively for studies, select studies by explicit criteria, extract data, assess risk of bias, synthesize results (meta-analysis or narrative), and interpret findings. The **Cochrane Collaboration** (founded 1993) institutionalized this process for healthcare interventions.

#### 16.3 Statistical models

- **Fixed-effects model**: assumes all studies estimate the same true effect; weights studies by inverse variance. Appropriate when heterogeneity is low.
- **Random-effects model**: assumes studies estimate different but related effects; incorporates between-study heterogeneity into the weights. More conservative and generally preferred.

#### 16.4 Heterogeneity

**Heterogeneity** — variation in effect sizes across studies beyond what would be expected by chance — is assessed by Cochran's Q test and the I² statistic. Substantial heterogeneity (>50%) suggests that studies differ in populations, interventions, or methods, and pooled estimates should be interpreted cautiously. Subgroup analyses and meta-regression explore sources of heterogeneity.

#### 16.5 Publication bias

**Publication bias** — the tendency for studies with positive results to be published while negative results remain unpublished — can distort meta-analyses. Detection methods include funnel plots (asymmetry suggests bias), Egger's test, and trim-and-fill analysis. Registration of trials (ClinicalTrials.gov) and prospective meta-analyses are partial solutions.

#### 16.6 Limitations

Meta-analysis is only as good as the included studies: it cannot fix flawed primary studies, cannot overcome publication bias completely, and can produce precise but misleading estimates when studies are heterogeneous or biased in the same direction. The "garbage in, garbage out" problem is real — meta-analysis amplifies both signal and noise.

#### 16.7 Beyond pairwise meta-analysis

Modern evidence synthesis extends beyond simple pairwise comparisons. **Network meta-analysis** compares multiple interventions simultaneously using both direct and indirect evidence — enabling ranking of treatments that have never been compared head-to-head (e.g., ranking all antihypertensives for cardiovascular prevention). **Individual participant data (IPD) meta-analysis** pools raw data rather than summary statistics, enabling consistent adjustment for confounders and exploration of subgroup effects — the gold standard when feasible but resource-intensive. **Umbrella reviews** synthesize existing systematic reviews to map the evidence landscape for a broad topic (e.g., all evidence on diet and health). **Living systematic reviews** update continuously as new evidence emerges — exemplified by the COVID-19 evidence ecosystem, where reviews were updated weekly during the pandemic. These extensions reflect a maturation of evidence synthesis from a statistical technique to a comprehensive infrastructure for knowledge management.

---

### 17. EVIDENCE-BASED PUBLIC HEALTH

#### 17.1 Definition

**Evidence-based public health (EBPH)** applies the principles of evidence-based medicine to population-level interventions: using the best available evidence to inform decisions about policies, programs, and practices that affect population health. EBPH faces challenges distinct from clinical EBM: interventions are often community-level (not individual), outcomes are population-level (not patient-level), and the evidence base is thinner and more heterogeneous.

#### 17.2 The evidence hierarchy for public health

The evidence hierarchy for public health interventions differs from clinical medicine: **systematic reviews of RCTs** remain the gold standard for intervention effectiveness, but many public health interventions cannot be randomized (e.g., tobacco taxes, built environment changes). For these, **quasi-experimental designs** (natural experiments, interrupted time series, difference-in-differences) and **observational studies** are the best available evidence. The hierarchy is pragmatic, not dogmatic.

#### 17.3 Implementation science

**Implementation science** studies how to get evidence-based interventions adopted and sustained in real-world settings. It addresses the gap between efficacy (what works under ideal conditions) and effectiveness (what works in practice). Implementation outcomes include adoption, fidelity, reach, effectiveness, maintenance, and cost. EBPH requires not just knowing what works but understanding how to deliver it at scale.

#### 17.4 Examples

- **Tobacco control**: taxation, advertising bans, smoke-free laws — evidence from natural experiments and quasi-experimental studies.
- **Vaccination programs**: school-based vaccination, reminder systems, community outreach — evidence from RCTs and implementation studies.
- **Built environment**: walkability, green space, food access — evidence from observational studies and natural experiments.
- **Health communication**: mass media campaigns, social marketing — evidence from community trials and quasi-experimental studies.

---

### 18. CLINICAL EPIDEMIOLOGY: APPLYING POPULATION EVIDENCE TO PATIENTS

#### 18.1 Definition

**Clinical epidemiology** is the application of epidemiologic methods and findings to clinical practice — using population-level evidence to inform decisions about individual patients. It is the bridge between public health and clinical medicine: epidemiology produces the evidence; clinical epidemiology translates it into clinical action.

#### 18.2 Pre-test probability and Bayesian reasoning

Clinical epidemiology's core skill is **Bayesian reasoning**: estimating the probability that a patient has a disease before testing (pre-test probability), updating this probability based on test results (likelihood ratios), and arriving at a post-test probability that guides further testing or treatment. Pre-test probability is estimated from prevalence, patient characteristics, and clinical judgment; likelihood ratios come from diagnostic test studies; post-test probability guides decisions.

#### 18.3 Diagnostic reasoning

Clinical epidemiology reframes diagnosis as a probabilistic process: generate a differential diagnosis (a list of possible diseases with pre-test probabilities), select tests whose likelihood ratios will most efficiently update probabilities, and reach a post-test probability that justifies treatment or further testing. This approach — formalized in **clinical prediction rules** and **decision analysis** — reduces diagnostic errors and unnecessary testing.

#### 18.4 Prognosis and risk prediction

Clinical epidemiology also addresses prognosis: estimating the probability of future outcomes (death, disease progression, treatment response) based on patient characteristics. **Prognostic models** (e.g., Framingham Risk Score, CHA₂DS₂-VASc, APACHE) combine multiple predictors to estimate individual risk. These models are developed in cohort studies, validated in independent populations, and used to guide treatment decisions.

#### 18.5 Treatment decisions: NNT in practice

Clinical epidemiology translates trial results into patient-specific estimates: the NNT for a treatment depends on the patient's baseline risk, which depends on their characteristics. A treatment with an NNT of 100 in a low-risk population may have an NNT of 10 in a high-risk population — the same treatment, different absolute benefit. Clinical epidemiology provides the tools to estimate baseline risk and apply relative benefits to individual patients.

#### 18.6 Shared decision-making

Clinical epidemiology supports **shared decision-making**: presenting patients with quantitative information about benefits, harms, and uncertainties, and involving them in treatment choices. This requires communicating risks clearly (natural frequencies, visual aids), acknowledging uncertainty, and respecting patient values and preferences.

#### 18.7 Worked example: applying a likelihood ratio

A 55-year-old patient presents with chest pain. The pre-test probability of coronary artery disease is estimated at 20% (based on age, sex, and symptoms). A stress test has a sensitivity of 80% and specificity of 90% for significant coronary disease. The positive likelihood ratio is 0.80/(1−0.90) = 8.0. Applying this to the pre-test odds (0.20/0.80 = 0.25) gives post-test odds of 0.25 × 8 = 2.0, corresponding to a post-test probability of 2/3 ≈ 67%. This dramatic update — from 20% to 67% — illustrates the power of Bayesian reasoning: a positive test in a moderate-probability patient is far more informative than the same test in a low-probability patient (where a positive result might still leave probability below 10%). The same calculation applies in reverse: a negative test (LR− = 0.20/0.90 ≈ 0.22) reduces probability from 20% to about 5%. This is the quantitative foundation of diagnostic reasoning — and the reason why "test characteristics" alone are meaningless without knowing the patient's pre-test probability.

---

### 19. MODERN METHODS: MENDELIAN RANDOMIZATION, TARGET TRIAL EMULATION, BIG DATA

#### 19.1 Mendelian randomization

**Mendelian randomization (MR)** uses genetic variants as **instrumental variables** to infer causal effects of modifiable exposures on outcomes. The logic: genetic variants are randomly assigned at conception (Mendelian randomization), are associated with the exposure (relevance), affect the outcome only through the exposure (exclusion restriction), and are independent of confounders (independence). MR can distinguish causal from confounded associations — e.g., showing that LDL cholesterol causally affects heart disease while CRP does not.

MR has limitations: weak instrument bias, pleiotropy (genetic variants affect multiple traits), and the assumption that genetic effects are linear and homogeneous. Methods to address these (MR-Egger, weighted median, MR-PRESSO) have expanded MR's applicability, but causal claims from MR remain probabilistic.

#### 19.2 Target trial emulation

**Target trial emulation** (Hernán & Robins) applies the logic of RCTs to observational data by specifying a hypothetical trial (eligibility criteria, treatment strategies, outcomes, follow-up) and emulating it using observational data. This approach makes the causal assumptions explicit and uses g-methods (g-computation, inverse probability weighting, marginal structural models) to estimate causal effects. It has been applied to questions that cannot be randomized: hormone therapy, air pollution, and healthcare policies.

#### 19.3 Big data epidemiology

**Big data** — electronic health records, claims data, genomic data, wearable devices, social media — offers unprecedented scale and resolution for epidemiologic research. But big data introduces new challenges: **confounding by indication** (sicker people get more treatment), **immortal time bias** (misclassification of person-time), **selection bias** (who uses wearables?), and the **multiple comparisons problem** (millions of associations, most spurious). Big data epidemiology requires the same methodological rigor as traditional epidemiology — more data does not mean better inference.

#### 19.4 Machine learning and causal inference

Machine learning methods — random forests, gradient boosting, neural networks — are increasingly used for prediction (risk stratification, outcome prediction) and causal inference (heterogeneous treatment effects, propensity scores). But ML does not solve the fundamental problem of causal inference: it can improve prediction but cannot create causation from association without the same assumptions (exchangeability, positivity, consistency) required by traditional methods.

#### 19.5 Genomic and precision epidemiology

**Genomic epidemiology** studies how genetic variation influences disease risk, treatment response, and population health. **Precision epidemiology** aims to identify subgroups at high risk and target interventions accordingly — the population-level analogue of precision medicine. These approaches require large samples, careful validation, and attention to equity (genomic findings may not generalize across ancestries).

#### 19.6 Sensitivity analyses and negative controls

Modern causal inference emphasizes **sensitivity analysis** — systematically exploring how conclusions change under different assumptions. For unmeasured confounding, **E-values** quantify how strong an unmeasured confounder would need to be (both with the exposure and the outcome) to explain away an observed association. For MR, **negative control exposures and outcomes** (variables known not to be causally related) test whether the method produces spurious associations. For target trial emulation, **negative control outcomes** (outcomes that should not be affected by the treatment) test whether residual confounding remains. These tools do not eliminate uncertainty but make it explicit and quantifiable — a hallmark of mature causal inference.

#### 19.7 The reproducibility crisis and registered reports

Observational epidemiology has faced a **reproducibility crisis**: many published associations cannot be replicated, and the "decline effect" (initial large effects shrinking in replication) is well documented. Contributing factors include publication bias, p-hacking, researcher degrees of freedom, and the sheer number of associations tested. Responses include: **preregistration** of analysis plans, **registered reports** (peer review before data collection), multiverse analysis (testing all reasonable analysis choices), and greater emphasis on replication and cumulative evidence rather than single landmark studies. The crisis has been uncomfortable but ultimately strengthening — it has forced epidemiology to confront the gap between its aspirations for causal certainty and the fragility of observational inference.

---

### 20. SURVEILLANCE, EPIDEMIOLOGIC TRANSITION AND GLOBAL BURDEN OF DISEASE

#### 20.1 Disease surveillance

**Surveillance** is the ongoing, systematic collection, analysis, interpretation, and dissemination of health data for the purpose of preventing and controlling disease. Surveillance systems range from **passive** (mandatory disease reporting, vital statistics) to **active** (sentinel surveillance, laboratory networks) to **syndromic** (real-time monitoring of symptoms, emergency visits, pharmacy sales). Modern surveillance includes genomic surveillance (tracking pathogen variants in real time) and digital surveillance (social media, search trends, wastewater monitoring).

Surveillance's purpose is not merely to count cases but to **detect changes early** — outbreaks, emerging diseases, shifts in disease patterns — and to **evaluate interventions** — did the vaccination campaign reduce cases? Did the tobacco tax reduce smoking? Surveillance is epidemiology's immune system: continuous, vigilant, and oriented toward early detection.

#### 20.2 The epidemiologic transition

The **epidemiologic transition** describes the shift from infectious to chronic disease dominance that accompanies economic development. Omran's original model (1971) described three stages: the age of pestilence and famine, the age of receding pandemics, and the age of degenerative and man-made diseases. Subsequent modifications added a fourth stage (age of delayed degenerative diseases) and emphasized that the transition is not uniform — many low-income countries face a **double burden** of infectious and chronic diseases simultaneously.

The transition is driven by: declining infectious disease mortality (sanitation, vaccines, antibiotics), rising life expectancy (more time to develop chronic disease), urbanization and lifestyle changes (diet, physical activity, smoking), and aging populations. Understanding where a population is in this transition is essential for health planning.

#### 20.3 Global Burden of Disease

The **Global Burden of Disease (GBD)** study — led by the Institute for Health Metrics and Evaluation (IHME) — quantifies health loss from hundreds of diseases, injuries, and risk factors across 200+ countries. It uses **disability-adjusted life years (DALYs)** — the sum of years of life lost to premature mortality and years lived with disability — to compare health burdens across conditions and populations.

GBD has transformed global health priority-setting: it revealed that mental health disorders, musculoskeletal disorders, and road injuries — long neglected — contribute as much or more to global disease burden than better-known conditions. It has also documented dramatic shifts: the rise of noncommunicable diseases in low-income countries, the persistent burden of maternal and child health in some regions, and the growing impact of injuries and mental health worldwide.

#### 20.4 Health equity and social epidemiology

Epidemiology increasingly recognizes that health is shaped not only by biology and behavior but by **social determinants** — income, education, housing, discrimination, and access to resources. **Social epidemiology** studies how these determinants produce health inequalities — the systematic, avoidable, and unfair differences in health between groups. The **social gradient** — better health at every step up the socioeconomic ladder — is one of the most robust findings in epidemiology, and it demands population-level interventions, not just individual behavior change.

#### 20.5 The limits of surveillance: Google Flu Trends

Not all surveillance innovations succeed. **Google Flu Trends** (2008–2015) used search query data to predict influenza outbreaks — initially accurate, later substantially overestimating flu prevalence for years before being discontinued. The failure illustrates a core epidemiologic lesson: **correlation is not prediction, and digital proxies are not ground truth**. Search behavior changes for reasons unrelated to disease (media coverage, algorithm changes, seasonal search patterns), and models trained on historical data fail when the underlying relationship shifts. The episode is a cautionary tale for the current enthusiasm for digital disease surveillance — social media, wastewater, wearables — and a reminder that surveillance systems require continuous validation against traditional gold-standard data.

#### 20.6 One Health and planetary health

Epidemiology's scope has expanded beyond human populations to encompass the **One Health** paradigm — recognizing that human, animal, and environmental health are interconnected. Zoonotic diseases (COVID-19, Ebola, avian influenza), antimicrobial resistance, and climate-sensitive diseases (vector-borne illness expanding with warming) all require epidemiologic methods applied across species and ecosystems. **Planetary health** extends this further, studying how human activities alter Earth's systems in ways that feed back on human health — deforestation, climate change, biodiversity loss, pollution. These frameworks position epidemiology not merely as a medical discipline but as a science of complex adaptive systems — one that must integrate ecology, climatology, economics, and sociology alongside biomedicine.

---

### 21. SYNTHESIS AND REFERENCE ARCHIVE

#### 21.1 The unity of epidemiology

Epidemiology is a unified discipline: its methods (study designs, measures, statistical models), its concepts (distribution, determinants, causation, bias), and its applications (surveillance, outbreak investigation, screening, clinical decision-making) form an integrated whole. The same logic that underlies a cohort study of smoking and lung cancer underlies a clinical trial of a new drug, a screening program for cancer, and a surveillance system for COVID-19. Epidemiology's power lies in its generality — the ability to apply population-based reasoning to any health question.

#### 21.2 Key principles

1. **Measure first**: epidemiology begins with accurate measurement of disease frequency and distribution.
2. **Compare carefully**: valid comparisons require attention to confounding, bias, and measurement.
3. **Infer cautiously**: association is not causation; causal inference requires convergent evidence.
4. **Act on evidence**: epidemiologic findings should inform prevention and clinical practice.
5. **Communicate uncertainty**: epidemiology's conclusions are probabilistic; uncertainty must be conveyed honestly.

#### 21.3 Connection to other domains

Epidemiology connects to: **biostatistics** (the mathematical machinery), **public health** (the institutional context and application), **clinical medicine** (the individual-level application), **microbiology** (infectious disease agents), **genetics** (molecular epidemiology), **social sciences** (social determinants), and **health economics** (resource allocation). It is a hub discipline — many domains feed into it, and it feeds into many.

#### 21.4 Glossary of key terms

- **Attributable risk**: excess risk due to exposure (risk difference).
- **Bias**: systematic error in study design or conduct.
- **Case-control study**: comparison of exposures between cases and controls.
- **Cohort study**: follow-up of exposed and unexposed groups over time.
- **Confounding**: distortion by a third variable associated with both exposure and outcome.
- **Cumulative incidence**: proportion of population at risk that develops disease.
- **Epidemiologic transition**: shift from infectious to chronic disease dominance.
- **Hazard ratio**: ratio of hazard rates between groups.
- **Incidence**: rate of new disease occurrence.
- **Likelihood ratio**: ratio of test result probabilities in diseased vs. non-diseased.
- **Mendelian randomization**: use of genetic variants as instrumental variables for causal inference.
- **Meta-analysis**: statistical synthesis of multiple studies.
- **Odds ratio**: ratio of odds of exposure among cases to controls.
- **Population attributable fraction**: proportion of disease eliminated if exposure removed.
- **Prevalence**: proportion of population with disease at a point in time.
- **Randomized controlled trial**: experiment with random allocation to intervention and control.
- **Relative risk**: ratio of risk in exposed to unexposed.
- **Sensitivity/specificity**: test's ability to correctly identify diseased/non-diseased.
- **Survival analysis**: analysis of time-to-event data with censoring.
- **Surveillance**: ongoing systematic collection of health data.

#### 21.5 Selected references

- **Foundational**: Snow J. *On the Mode of Communication of Cholera* (1855); Farr W. vital statistics reports; Graunt J. *Observations on the Bills of Mortality* (1662).
- **Methodological**: Hill AB. "The environment and disease: association or causation?" (1965); Rothman KJ. *Modern Epidemiology*; Hernán MA, Robins JM. *Causal Inference: What If*; Rothman KJ, Greenland S, Lash TL. *Modern Epidemiology*.
- **Landmark studies**: Doll R, Hill AB. British Doctors Study; Framingham Heart Study; Doll R, Peto R. Smoking and lung cancer (1950); DES cohort studies.
- **Screening**: Welch HG. *Should I Be Tested for Cancer?*; Marmot M. social determinants of health.
- **Modern methods**: Burgess S, Thompson SG. Mendelian randomization; Hernán MA, Robins JM. target trial emulation; GBD 2021 collaborators. *Lancet*.
- **Clinical epidemiology**: Sackett DL. evidence-based medicine; McGee S. *Evidence-Based Physical Diagnosis*.

#### 21.6 Unresolved questions

- How should epidemiology balance rigor with timeliness — the tension between waiting for perfect evidence and acting on imperfect evidence?
- Can big data epidemiology overcome its methodological challenges, or will it amplify spurious associations?
- How should causal inference from observational data be standardized and validated?
- How can epidemiology better address social determinants and health equity?
- What is the role of epidemiology in an era of AI-driven prediction and precision medicine?
- How should epidemiologic uncertainty be communicated to the public without undermining trust?
- Can surveillance systems be designed to detect the next pandemic before it becomes one?
- How should epidemiology integrate planetary health and ecological determinants into its core framework?

#### 21.7 Concluding reflection

Epidemiology is ultimately a discipline of humility and vigilance. Its central finding — that health is patterned, predictable, and shaped by conditions we can measure and sometimes change — is both empowering and sobering. The same methods that identified contaminated water in 1854 cholera now track SARS-CoV-2 variants in wastewater; the same logic that linked smoking to lung cancer now disentangles genetic from environmental causes of chronic disease; the same statistical rigor that underpins the Framingham Heart Study now powers Mendelian randomization and target trial emulation.

The treatise ends where epidemiology begins: with the recognition that individual health is a population phenomenon, that knowledge about populations can improve the care of individuals, and that the pursuit of this knowledge — honest, rigorous, and humane — remains one of medicine's most consequential enterprises.

---

## CLOSING NOTE ON PART 002

This installment completes the treatise's core content: measures of association (RR, OR, HR, AR, PAR, NNT/NNH); screening evaluation (sensitivity, specificity, predictive values, ROC curves, screening biases); survival analysis (Kaplan-Meier, Cox models, competing risks); meta-analysis and evidence synthesis; evidence-based public health; clinical epidemiology applications (Bayesian reasoning, diagnostic reasoning, prognostic models, shared decision-making); modern methods (Mendelian randomization, target trial emulation, big data epidemiology, machine learning); surveillance; the epidemiologic transition; the Global Burden of Disease; and synthesis with glossary and references.

Together with Part 001, this treatise establishes epidemiology as a unified scientific discipline: a method of measuring, comparing, inferring, and acting on population health data — with its own history, its own logic of evidence, and its own unresolved challenges.
