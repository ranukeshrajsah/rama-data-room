---
title: "TREATISE — PART 003: WORKED NUMERICAL EXAMPLES, HISTORIC CASE STUDIES AND THE BIAS TAXONOMY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_077/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
---

## TREATISE — PART 003: WORKED NUMERICAL EXAMPLES, HISTORIC CASE STUDIES AND THE BIAS TAXONOMY

### 22. WORKED NUMERICAL EXAMPLES IN EPIDEMIOLOGY

The chapters above introduce the measures of epidemiology. This section demonstrates them in use — step-by-step computations on worked data, because the arithmetic of epidemiology is where theory becomes decision-relevant. Each example is self-contained and its assumptions are stated.

#### 22.1 Example 1 — Incidence and prevalence in a defined population

A district of 100,000 people is followed for one calendar year. At the start of the year, 5,000 people have diabetes (4,000 known cases under care, 1,000 undiagnosed). During the year, 800 new cases of diabetes are diagnosed. At the end of the year, the total number of people with diabetes is 5,600. Separately, the district records 4,000 person-years of follow-up time for the non-diabetic population during the year.

The **cumulative incidence** of new diabetes in the previously non-diabetic population is:

- Population at risk at start = 100,000 − 5,000 = 95,000 (assuming all prevalent cases excluded from the risk set).
- New cases = 800.
- Cumulative incidence = 800 / 95,000 = 0.00842 = **842 per 100,000 per year** (0.84%).

The **point prevalence** on January 1 is 5,000 / 100,000 = **5.0%**. Point prevalence on December 31 is 5,600 / 100,000 = **5.6%**. Period prevalence over the whole year — anyone with diabetes at any time during it — is approximately 5,000 + 800 = 5,800 / 100,000 = **5.8%** (slightly less if some died or migrated, since they would be counted in both start and new cases only once).

Now suppose the analysis wants an **incidence density**. If the 95,000 non-diabetic people contribute about 94,700 person-years in aggregate during the year (because some die or move away before year end), the incidence density is:

- ID = 800 / 94,700 = 0.00845 = **845 per 100,000 person-years**.

Note how close the cumulative incidence and incidence density are here — this happens because the follow-up period is short (one year) and the event is rare (risk <10%). The approximation deteriorates for longer follow-up or common outcomes: over ten years with 8% cumulative incidence, person-time denominators diverge materially from initial denominators. This is why incidence density is preferred in cohort studies with variable follow-up, and why cumulative incidence requires care when censoring is substantial.

Two further lessons follow. First, prevalence depends on incidence, duration, and the competing processes of cure and death: prevalence ≈ incidence × average duration when the disease is in steady state. If diabetes incidence rises but average duration falls (because of better control and earlier mortality), prevalence may stay flat — the classic trap of interpreting a flat prevalence as "no change." Second, prevalence is inflated by longer survival: a disease with no cure accumulates prevalent cases over time, so rising prevalence can reflect improving survival rather than rising incidence — the "prevalence pool" argument that complicates interpretation of, for example, dementia statistics.

#### 22.2 Example 2 — Risk difference, relative risk and NNT/NNH

A randomized trial of a new antihypertensive compares 5,000 patients on the drug to 5,000 on standard care, followed for 5 years. Cardiovascular events: 200 in the drug group, 300 in the control group. Serious adverse events (e.g., syncope with injury): 75 in the drug group, 50 in control.

- Risk (drug) = 200/5,000 = 0.040; risk (control) = 300/5,000 = 0.060.
- **Risk difference (ARR)** = 0.060 − 0.040 = 0.020 → absolute risk reduction of 2 percentage points.
- **Relative risk** = 0.040/0.060 = 0.667 → a 33% relative reduction.
- **Relative risk reduction (RRR)** = 1 − RR = 0.333.
- **NNT** = 1 / 0.020 = **50** — treat 50 patients for 5 years to prevent one cardiovascular event.
- For harm: risk difference = 75/5,000 − 50/5,000 = 0.015 − 0.010 = 0.005 → **NNH** = 1/0.005 = **200**.

Now apply the same trial data to a different population. Suppose a clinician treats a low-risk patient whose 5-year baseline cardiovascular risk on standard care is only 2% (not 6%), and the drug achieves the same relative risk reduction of 33%:

- Treated risk = 0.02 × 0.667 = 0.0133; ARR = 0.0067; NNT ≈ 150.

The same drug, same effect, different population: NNT moves from 50 to 150. This is the arithmetic reason guideline recommendations are baseline-risk-dependent — and why NNTs reported in trials enrolled on high-risk populations must not be naively transported to low-risk primary care. Conversely, the NNH is roughly baseline-independent when the adverse effect is drug-specific and additive (absolute excess of 0.5% either way), so in low-risk populations the benefit-harm calculus inverts: NNT rises toward and past NNH.

The 95% confidence interval for the risk difference in this trial can be approximated. With 200/5,000 vs 300/5,000, the standard error of the difference is approximately √[p1(1−p1)/n1 + p0(1−p0)/n0] = √[0.04×0.96/5000 + 0.06×0.94/5000] ≈ √(0.00000768 + 0.00001128) ≈ 0.00436. The 95% CI for the 0.020 difference is 0.020 ± 1.96×0.00436 ≈ 0.0115 to 0.0285 — comfortably excluding zero. The corresponding NNT 95% CI ranges from 1/0.0285 ≈ 35 to 1/0.0115 ≈ 87. Reporting "NNT = 50 (95% CI 35–87)" is the honest form; reporting "NNT = 50" alone conceals substantial uncertainty.

#### 22.3 Example 3 — Bayesian updating of pre-test and post-test probability

A 55-year-old man with exertional chest pain has a 12% pre-test probability of coronary artery disease based on age, sex, and symptoms. A stress ECG is performed; suppose its sensitivity is 70% and specificity is 70% (typical of exercise ECG). The test is positive.

- **Positive likelihood ratio (LR+)** = sensitivity / (1 − specificity) = 0.70 / 0.30 = 2.33.
- **Pre-test odds** = 0.12 / 0.88 = 0.136.
- **Post-test odds** = pre-test odds × LR+ = 0.136 × 2.33 = 0.318.
- **Post-test probability** = 0.318 / (1 + 0.318) = **24.1%**.

The test raised the probability from 12% to 24% — a meaningful but far from diagnostic shift. A positive stress test does not mean "likely disease"; it means the probability roughly doubled.

Suppose now that coronary CT angiography is performed, with sensitivity 95% and specificity 90%. It is positive.

- LR+ = 0.95 / 0.10 = 9.5.
- Post-test odds = 0.318 × 9.5 = 3.02 → post-test probability = 3.02/4.02 = **75%**.

Sequential testing compounds, but not additively — the second test operates on the already-updated probability. This is the correct Bayesian logic, and it is also the source of a common error: applying LR+ to the *original* pre-test probability for each successive test, which overestimates confidence. The formula to remember is the odds form:

**post-test odds = pre-test odds × LR** — and LR− = (1 − sensitivity)/specificity for negative results.

Check the negative branch for completeness: if the stress test had been negative, LR− = 0.30/0.70 = 0.43; post-test odds = 0.136 × 0.43 = 0.058 → probability = 5.5%. The same test, negative result, nearly halves the probability. The asymmetry — a positive result moves probability more than a negative result — is characteristic of tests with imperfect specificity, and explains why "rule-out" tests need high sensitivity while "rule-in" tests need high specificity.

#### 22.4 Example 4 — Standardization by the direct method

Crude mortality rates can mislead when populations differ in age structure. Compare two countries:

| Age group | Country A deaths | A population | Country B deaths | B population | Standard pop |
|-----------|-----------------|--------------|-----------------|--------------|--------------|
| <65 | 1,000 | 800,000 | 1,500 | 400,000 | 500,000 |
| ≥65 | 9,000 | 200,000 | 5,000 | 600,000 | 500,000 |

Country A crude rate = 10,000/1,000,000 = 1,000 per 100,000. Country B crude rate = 6,500/1,000,000 = 650 per 100,000. Crude rates suggest B is healthier — but B has a much older population (600,000 ≥65 vs. A's 200,000).

Direct standardization: apply each country's age-specific rates to a common standard population (1,000,000, half <65 and half ≥65).

- Age-specific rates, A: <65 → 1,000/800,000 = 1.25 per 1,000 = 125 per 100,000; ≥65 → 9,000/200,000 = 4.5% = 4,500 per 100,000.
- Age-specific rates, B: <65 → 1,500/400,000 = 375 per 100,000; ≥65 → 5,000/600,000 = 833 per 100,000.

Standardized deaths, A = (500,000 × 125/100,000) + (500,000 × 4,500/100,000) = 625 + 22,500 = 23,125 → standardized rate = 2,313 per 100,000.
Standardized deaths, B = (500,000 × 375/100,000) + (500,000 × 833/100,000) = 1,875 + 4,167 = 6,042 → standardized rate = 604 per 100,000.

After age adjustment, A's mortality is nearly four times B's — the crude comparison was entirely an artifact of age structure. This is the direct method: it requires age-specific rates in both populations and a chosen standard. The choice of standard matters — comparing countries standardized to a young standard vs. an old standard changes absolute rates but typically not the ranking. The **indirect method** (standardized mortality ratio) is used when age-specific rates are unavailable for the study population; it applies standard age-specific rates to the study population's age structure and compares observed to expected deaths. SMR = observed deaths / expected deaths, where expected = Σ (study population age-group size × standard rate). An SMR of 1.2 means 20% more deaths than expected given the age structure.

Standardization extends beyond age: it applies to sex, race/ethnicity, socioeconomic position, calendar period, and any confounder expressible as a stratification variable. Its limit is the strata it cannot see — residual confounding by unmeasured factors persists. Standardization is stratification performed at the summary level; regression adjustment achieves the same goal more flexibly.

#### 22.5 Example 5 — Attributable risk and population attributable fraction

Using the data from Example 2 (smoking and lung cancer): suppose in a population, 25% smoke. Over 10 years, 5% of smokers and 1% of non-smokers develop lung cancer.

- Risk difference among exposed = 0.05 − 0.01 = 0.04 (4 excess cases per 100 smokers).
- RR = 5.0.
- **PAF** = [P_exposed × (RR − 1)] / [P_exposed × (RR − 1) + 1] = [0.25 × 4] / [0.25 × 4 + 1] = 1.0/2.0 = **0.50**.

Half of all lung cancer in this population is attributable to smoking. Equivalently, eliminating smoking would prevent 50% of cases — the maximum possible prevention benefit.

Note the Levin formula assumes a causal RR and that removing exposure returns risk to the unexposed level. With a non-causal or confounded association, PAF overestimates true preventable fraction. And PAF is population-specific: in a population where smoking prevalence is 10% instead of 25%, PAF = [0.10 × 4]/[0.10 × 4 + 1] = 0.4/1.4 = 0.286 — the same exposure, same RR, different population impact. This is why tobacco control is prioritized in high-prevalence settings and why PAF estimates must always carry their exposure-prevalence assumption.

#### 22.6 Example 6 — Life-table survival calculation

A cohort of 1,000 patients enters a survival study at diagnosis of a condition. Follow-up is organized into 4 annual intervals:

| Interval | At risk at start | Deaths | Lost to follow-up | Survival to end |
|----------|------------------|--------|--------------------|-----------------|
| Year 1 | 1,000 | 100 | 50 | ? |
| Year 2 | 850 | 85 | 45 | ? |
| Year 3 | 720 | 72 | 38 | ? |
| Year 4 | 610 | 61 | 30 | ? |

The actuarial (life-table) method assumes censoring occurs uniformly through each interval, so the effective number at risk is at-risk-at-start minus half the losses:

- Year 1: effective at risk = 1,000 − 25 = 975; q1 = 100/975 = 0.1026; p1 = 0.8974.
- Year 2: at risk at start = 1,000 − 100 − 50 = 850; effective = 850 − 22.5 = 827.5; q2 = 85/827.5 = 0.1027; p2 = 0.8973.
- Year 3: start = 850 − 85 − 45 = 720; effective = 720 − 19 = 701; q3 = 72/701 = 0.1027; p3 = 0.8973.
- Year 4: start = 720 − 72 − 38 = 610; effective = 610 − 15 = 595; q4 = 61/595 = 0.1025; p4 = 0.8975.

Cumulative survival to 4 years = p1×p2×p3×p4 = 0.8974 × 0.8973 × 0.8973 × 0.8975 ≈ **0.650** — about 65% survive four years.

The life table reveals structure that a single "5-year survival of 65%" conceals: the hazard is roughly constant here (~10% per year), meaning the condition has a roughly exponential survival pattern — each year carries the same proportional risk. Had interval hazards risen or fallen, the cumulative curve would bend accordingly. Life tables also produce median survival (the interval where cumulative survival crosses 50%), and, with cause-of-death information, cause-specific and competing-risk tables. The actuarial assumption — censoring uniformly distributed within intervals — is a simplifying approximation; Kaplan-Meier handles the same data non-parametrically at each observed event time, which is why it is preferred when exact event times are known.

#### 22.7 Example 7 — Odds ratio in a case-control study

A case-control study investigates whether occupational solvent exposure is associated with a rare leukemia. Researchers enroll 200 cases and 400 controls and ask about past solvent exposure.

| | Exposed | Unexposed | Total |
|--|---------|-----------|-------|
| Cases | 80 | 120 | 200 |
| Controls | 100 | 300 | 400 |

- Odds of exposure among cases = 80/120 = 0.667.
- Odds of exposure among controls = 100/300 = 0.333.
- **Odds ratio** = 0.667 / 0.333 = **2.0** — exposed individuals have twice the odds of being a case.

Because leukemia is rare (cumulative incidence well under 10%), the OR approximates the risk ratio: exposed individuals have approximately twice the risk of leukemia. The 95% confidence interval for this OR can be estimated on the log scale: ln(OR) = 0.693, SE ≈ √(1/80 + 1/120 + 1/100 + 1/300) = √(0.0125 + 0.0083 + 0.01 + 0.0033) = √0.0341 ≈ 0.185. The 95% CI for ln(OR) is 0.693 ± 1.96×0.185 = 0.330 to 1.056 → OR 95% CI = e^0.330 to e^1.056 ≈ **1.39 to 2.87**. The association is statistically significant and moderately strong.

Two further computations complete the picture. First, if the exposure prevalence in the source population is 25%, the **population attributable fraction** is [0.25 × (2−1)]/[0.25 × (2−1) + 1] = 0.25/1.25 = **0.20** — 20% of leukemia cases are attributable to solvent exposure. Second, the **number needed to expose** (analogous to NNT but for harmful exposures) depends on baseline risk: if the 10-year leukemia risk in unexposed workers is 0.1%, the risk in exposed workers is approximately 0.2%, and the risk difference is 0.1% — meaning 1,000 workers would need to be exposed for 10 years to produce one excess case. This illustrates how even a "strong" association (OR = 2.0) can have modest absolute impact when the baseline risk is very low — a crucial distinction between relative and absolute measures.

#### 22.8 Example 8 — Prevalence–incidence–duration relationship

A disease has an incidence of 100 new cases per 100,000 person-years and an average duration of 5 years among prevalent cases. Assuming steady state (incidence constant, duration constant), the expected prevalence is:

- Prevalence ≈ Incidence × Duration = 100/100,000 × 5 = 500/100,000 = **0.5%**.

Now suppose a new treatment extends average survival from 5 to 8 years without changing incidence. New prevalence = 100/100,000 × 8 = 800/100,000 = **0.8%**. Prevalence rises by 60% even though incidence is unchanged — the increase reflects longer survival, not more disease. This is the prevalence pool problem: rising prevalence can mean rising incidence, longer duration, or both, and disentangling them requires incidence data.

Conversely, suppose incidence doubles to 200/100,000 but duration falls to 3 years (because treatment is more effective at curing or because mortality increases). New prevalence = 200/100,000 × 3 = 600/100,000 = 0.6% — up from 0.5% but less than the naive doubling would suggest. The relationship prevalence ≈ incidence × duration is a useful approximation but must be applied with care: it assumes steady state, ignores competing risks, and breaks down for diseases with changing incidence or duration.

---

### 23. HISTORIC CASE STUDIES IN EPIDEMIOLOGIC METHOD

Epidemiology's methods were forged in specific historical encounters between data and disease. These case studies are not antiquarian exercises: each illustrates a methodological principle that remains operative, and each contains a cautionary lesson about the gap between association and action.

#### 23.1 Case study: John Snow and the Broad Street pump (1854)

In the summer and autumn of 1854, London suffered a cholera outbreak that killed over 500 people in the Golden Square district in ten days. John Snow, a physician who had already theorized that cholera was transmitted by contaminated water rather than miasma, conducted what is arguably the first modern epidemiologic field investigation.

Snow's analysis proceeded in three stages that remain the template for outbreak investigation. First, **mapping**: he plotted the deaths of the outbreak on a map of the district and found they clustered around the Broad Street water pump — but not exclusively, since deaths also occurred elsewhere. Second, **hypothesis testing through the "natural experiment"**: he compared cholera mortality among subscribers to two water companies drawing from different sources — the Lambeth Company (which had recently moved its intake upstream, to cleaner water) and the Southwark & Vauxhall Company (which still drew from the contaminated Thames). Mortality was 14 times higher among Southwark & Vauxhall customers — and since customers could not choose which water arrived at their taps, exposure was effectively randomized by company assignment. This was, in effect, an unplanned cohort study. Third, **the pump-handle intervention**: convinced that the Broad Street pump was the vehicle, Snow persuaded the local board to remove the handle; the outbreak declined (though it was already waning — a point often forgotten).

The methodological lessons are precise. Snow used **person-place-time** analysis before the phrase existed; he exploited a **natural experiment** that approximated randomization a century before the term was coined; and he distinguished correlation from mechanism by testing alternative explanations (he explicitly considered that the water company customers differed socially, and used the company boundary as the key stratifier). His famous conclusion — that cholera was "communicable" through water — preceded the identification of *Vibrio cholerae* by Robert Koch by over thirty years. Epidemiology had identified the cause and route before microbiology could name the agent — a reminder that epidemiologic inference does not require knowing the mechanism.

The cautionary note: Snow's handle removal coincided with the outbreak's natural decline, and his mortality mapping, while suggestive, could not exclude alternative explanations — contaminated food, person-to-person spread, or coincidence. The intervention was correct, but the evidence for causation was inferential. A century later, the Broad Street pump investigation is taught as the birth of epidemiology precisely because its logic — systematic data, comparison groups, intervention testing — was sound even where its certainty was provisional.

#### 23.2 Case study: Semmelweis and puerperal fever (1847)

In 1846, Ignaz Semmelweis was appointed assistant at the First Obstetrical Clinic of the Vienna General Hospital. The clinic's maternal mortality from puerperal (childbed) fever was approximately 10–18%, while the Second Clinic — staffed by midwives rather than physicians — had mortality around 2–3%. Semmelweis noted that doctors and medical students in the First Clinic performed autopsies and then delivered babies without washing their hands, while midwives did not perform autopsies.

In May 1847, a colleague, Jakob Kolletschka, died of what appeared to be the same disease after a scalpel cut during an autopsy. Semmelweis hypothesized that "cadaverous particles" from autopsy material were transmitted to patients via the hands of physicians. He instituted handwashing with chlorinated lime solution for anyone entering the clinic. Mortality in the First Clinic fell to approximately the Second Clinic's level within months — one of the most dramatic single-intervention effects in medical history.

Semmelweis's method was essentially a **natural experiment with a concurrent comparison group**: the Second Clinic served as a quasi-control, and the timing of the intervention allowed before-after comparison within the First Clinic. His inference — that a specific practice (unwashed hands after autopsy) caused a specific outcome (puerperal fever) — was correct, and it preceded germ theory by two decades.

The methodological failure was not scientific but social: Semmelweis could not explain *why* handwashing worked (no germ theory existed), he communicated poorly, he resisted publishing until 1861, and the medical establishment — threatened by the implication that physicians themselves spread disease — rejected him. He died in an asylum in 1865, largely unrecognized. The lesson for epidemiology is twofold: correct causal inference does not guarantee acceptance when it implicates powerful interests, and intervention effects observed in a single institution under extraordinary circumstances require replication and mechanistic explanation before they become standard practice. The chlorine handwash worked; the chlorine didn't matter — what mattered was the removal of the causal agent, which Semmelweis could not name.

#### 23.3 Case study: Doll and Hill and the smoking–lung cancer link (1950–2004)

In the 1940s and 1950s, lung cancer mortality in Britain had risen dramatically, and clinicians suspected smoking but lacked systematic evidence. Richard Doll and Austin Bradford Hill launched the **British Doctors Study** in 1951: a prospective cohort of 40,687 male physicians who completed smoking questionnaires and were followed for decades. Simultaneously, Doll and Hill conducted case-control studies comparing lung cancer patients to controls on smoking history.

The findings were consistent across designs: heavy smokers had lung cancer risks roughly 20–30 times those of non-smokers; the risk rose with duration, intensity, and earlier age at initiation; quitting reduced risk toward the non-smoker level over time. The British Doctors Study became one of the longest-running cohort studies in history, following participants into their 90s and producing repeated updates through 2004 — demonstrating the cohort method's capacity for long-term follow-up of a defined population.

The methodological significance is the **triangulation of evidence**: case-control studies (fast, efficient for rare outcomes, but vulnerable to recall bias — smokers might over-report or under-report differently than controls), cohort studies (slower, more expensive, but immune to recall bias because exposure was recorded before outcome), and eventually randomized cessation trials (the strongest evidence but ethically constrained — you cannot randomize smoking). When all designs converged on the same association, confidence increased. The dose-response relationship — more cigarettes, more cancer — provided evidence against confounding, since a confounder would have to track the precise gradient of exposure.

The causal case was further strengthened by **Hill's own criteria** (temporality, strength, consistency, dose-response, plausibility, coherence, analogy) and by the biological mechanism (carcinogens in tobacco smoke, later identified). The epidemiologic conclusion — smoking causes lung cancer — was reached in the early 1950s and accepted by the mid-1960s, but full public policy response took decades, illustrating the gap between epidemiologic certainty and social action. The British Doctors Study also illustrates cohort study costs: 40,000 physicians followed for 50 years, with meticulous record-keeping, produced the definitive evidence — but at a scale and duration few studies can match.

#### 23.4 Case study: The Framingham Heart Study (1948–present)

In 1948, the U.S. Public Health Service and Boston University launched the Framingham Heart Study in Framingham, Massachusetts — a prospective cohort of 5,209 adults with no cardiovascular disease, followed for the development of heart disease and its risk factors. The study's explicit goal was to identify the factors that predict cardiovascular disease so that prevention could target them before disease occurred.

Framingham's contributions are foundational to modern epidemiology. It established the concept of **risk factors** — the idea that cardiovascular disease is not a random event but is predicted by measurable characteristics (age, sex, blood pressure, cholesterol, smoking, diabetes, obesity) that can be modified. The study produced the **Framingham Risk Score**, a multivariable prediction model that estimates 10-year cardiovascular risk from these factors — still widely used to guide statin and aspirin decisions. It demonstrated the value of **longitudinal cohort design** — measuring risk factors and outcomes repeatedly over decades in a defined population. It also pioneered **multigenerational follow-up** — the original cohort's children and grandchildren were enrolled, creating family-based data that enabled genetic and familial aggregation studies.

Methodologically, Framingham illustrates both the power and the limits of cohort studies. Its strength: a well-defined population, repeated measurements, long follow-up, and standardized protocols produced high-quality data on incidence, risk factors, and natural history. Its limits: the cohort was overwhelmingly white and from a single town, limiting generalizability; loss to follow-up, though modest, introduced potential selection bias; and the observational design, despite adjustment for known confounders, could not fully exclude residual confounding — a persistent problem for risk-factor epidemiology that randomized trials later addressed for specific interventions.

The Framingham Risk Score also illustrates a key epidemiologic principle: **prediction is not causation**. The risk score predicts who will get heart disease, but the factors in it are not necessarily all causal — some may be markers of underlying risk. This distinction matters for intervention: lowering a causal risk factor prevents disease; lowering a marker may not. Mendelian randomization studies have since tested which Framingham risk factors are causal (e.g., LDL cholesterol is causal; HDL cholesterol, despite its association, has not shown causal benefit when raised pharmacologically).

#### 23.5 Case study: The Nurses' Health Study and the power of repeated measurement

The Nurses' Health Study (NHS), launched in 1976, enrolled 121,700 female nurses aged 30–55 in a prospective cohort examining diet, lifestyle, and disease risk. Participants completed detailed questionnaires every two years on diet, physical activity, smoking, alcohol, medications, and health outcomes — with validation studies confirming the accuracy of self-reported data. The study has produced landmark findings on diet and chronic disease: the benefits of unsaturated fats, the risks of trans fats, the importance of fiber, the link between red meat consumption and cardiovascular disease and colorectal cancer, and the protective effects of physical activity.

The NHS illustrates the **methodological advantages of prospective cohorts with repeated exposure measurement**: exposure data collected before disease onset avoids recall bias; repeated measurement captures changes over time (diet, weight, exercise); and the large sample size (over 100,000 participants) provides statistical power for rare outcomes and subgroup analyses. The biennial questionnaire design balances data quality against participant burden — a practical compromise that most large cohorts adopt.

The study also illustrates the **challenges of nutritional epidemiology**: diet is complex (hundreds of interacting nutrients), measurement is imperfect (food frequency questionnaires have substantial error), confounding is pervasive (healthy eaters differ from unhealthy eaters in many ways), and the effect sizes are modest (dietary factors typically change disease risk by 10–30%, not the 5–30-fold effects of smoking). These challenges led to innovations: energy-adjustment methods, cumulative exposure models, and eventually the use of biomarkers (e.g., plasma carotenoids) to validate dietary self-report. The NHS findings on diet were not definitive proof of causation but were sufficiently consistent and biologically plausible to inform dietary guidelines — illustrating how epidemiology operates under uncertainty.

#### 23.6 Case study: COVID-19 epidemiology — speed, scale, and uncertainty

The COVID-19 pandemic produced the most intensive epidemiologic effort in history — and exposed both the power and the fragility of epidemiologic methods under real-time pressure.

**Early outbreak investigation**: When cases appeared in Wuhan in December 2019, Chinese epidemiologists rapidly applied standard outbreak methods — case identification, contact tracing, and exposure analysis — to characterize the disease. The identification of a seafood market as a potential source, the recognition of human-to-human transmission, and the estimation of the incubation period and serial interval were all achieved within weeks using methods Snow would have recognized. The speed was unprecedented, aided by digital contact-tracing data and genomic surveillance.

**Epidemiologic modeling**: Mathematical models projected case trajectories and the effects of interventions — lockdowns, masking, vaccination. These models, built on compartmental frameworks (SIR/SEIR models), provided crucial early estimates of transmissibility (R₀ ≈ 2–3 initially), the impact of interventions, and the potential for healthcare system overload. But models also illustrated epidemiology's uncertainty: early projections of mortality varied widely, assumptions about behavior and compliance were hard to validate, and model predictions were sometimes politically weaponized or publicly misunderstood.

**Vaccine effectiveness**: The rapid development and deployment of COVID-19 vaccines created a natural experiment of unprecedented scale. Epidemiologic methods — test-negative design case-control studies, cohort studies with electronic health records, and randomized trials — estimated vaccine effectiveness against infection, hospitalization, and death across variants, age groups, and immune statuses. The estimates were generally consistent (high effectiveness against severe disease, lower against infection with variants) but varied by study design, population, and timing — illustrating the challenges of real-world vaccine effectiveness estimation.

**Long COVID and post-acute sequelae**: The recognition of persistent symptoms after acute COVID-19 infection created a new epidemiologic challenge — defining and measuring a condition with no clear diagnostic test, heterogeneous symptoms, and uncertain prevalence. Epidemiologic studies using large cohorts and electronic health records estimated that 10–30% of infected individuals experience persistent symptoms, but estimates varied widely by case definition, population, and follow-up duration. This illustrates the difficulty of epidemiologic measurement when the outcome itself is poorly defined.

**Methodological lessons from COVID-19**: The pandemic demonstrated that epidemiology can operate at unprecedented speed and scale, but also that real-time inference is vulnerable to bias (testing practices, ascertainment, changing case definitions), confounding (vaccination status correlates with behavior), and uncertainty (emerging variants, waning immunity). The most reliable findings came from studies with clear designs and large samples — the methodological principles of Part 001 held even under crisis conditions.

---

### 24. THE EXPANDED BIAS AND CONFOUNDING TAXONOMY

Chapters 10 and 14 introduced the major categories of bias and confounding. This section expands the taxonomy with the full range of biases documented in epidemiologic methods literature, organized by mechanism, with detection methods for each. The taxonomy is not exhaustive — new biases are continually identified as study designs evolve — but it covers the biases most likely to affect interpretation of published epidemiology.

#### 24.1 Selection bias — systematic error in subject selection

Selection bias occurs when the study sample is not representative of the target population, or when selection into the study is related to both exposure and outcome. Major types:

- **Berkson's bias (admission rate bias)**: Occurs in hospital-based case-control studies where selection depends on hospitalization, which is related to both exposure and outcome. If exposure increases hospitalization risk among non-cases but not cases, the exposure-disease association is distorted. Detection: compare exposure prevalence in hospital controls vs. community controls; sensitivity analysis with different control sources.
- **Neyman bias (prevalence-incidence bias)**: Occurs when prevalent cases (survivors) are compared to controls, excluding fatal or rapidly fatal cases. If exposure affects survival, prevalent cases are a selected subset. Detection: use incident cases rather than prevalent cases; compare results across case definitions.
- **Loss to follow-up bias**: In cohort studies, differential loss to follow-up related to exposure and outcome biases results. If exposed participants with the outcome are more likely to be lost, the association is underestimated. Detection: compare baseline characteristics of those lost vs. retained; inverse probability weighting; sensitivity analysis for unmeasured confounding.
- **Healthy worker effect**: Occupational cohorts show lower mortality than the general population because only healthy people can be employed. Detection: compare with general population adjusted for employment status; use internal comparisons within the workforce.
- **Volunteer bias**: Participants in observational studies may differ from non-participants in health behaviors and outcomes. Detection: compare participants vs. non-participants on available characteristics; use population-based registries.
- **Referral bias**: Patients referred to specialty clinics differ from community cases. Detection: use population-based case ascertainment rather than clinic-based.

#### 24.2 Information bias — systematic error in measurement

Information bias occurs when exposure or outcome measurement is systematically inaccurate in a way related to the other variable.

- **Recall bias**: Cases may remember past exposures differently than controls. Classic in case-control studies of rare exposures — mothers of children with birth defects may recall suspect exposures more vividly. Detection: use prospectively collected exposure data; validate recall against objective records; use exposure assessment blinded to case status.
- **Interviewer bias**: Interviewers aware of case/control status may probe differently. Detection: blind interviewers to case status; use standardized questionnaires.
- **Detection bias (ascertainment bias)**: Exposed individuals may be screened more frequently, increasing disease detection. Classic in studies of screening and incidental findings. Detection: adjust for healthcare utilization; use outcomes unlikely to be affected by screening.
- **Verification bias (work-up bias)**: In diagnostic test studies, the gold standard is applied selectively — more often to test-positive or high-risk patients — biasing sensitivity/specificity. Detection: apply gold standard to a random sample of all patients, not just test-positives; use verification-adjusted analysis.
- **Diagnostic access bias**: Differential access to diagnostic testing by exposure or socioeconomic status creates spurious associations. Detection: adjust for healthcare access; use outcomes that do not require diagnostic testing.
- **Surveillance bias**: Increased surveillance in exposed groups leads to more detected cases. Detection: compare with outcomes measured independently of surveillance; use active case finding.

#### 24.3 Confounding — distortion by a third variable

Confounding occurs when a variable is associated with both exposure and outcome, and is not on the causal pathway. Major types:

- **Classical confounding**: A measured or unmeasured variable (e.g., age, sex, smoking) confounds the exposure-outcome association. Addressed by stratification, matching, regression adjustment, or restriction.
- **Confounding by indication**: The reason for treatment (indication) is associated with both treatment and outcome. Classic in pharmacoepidemiology — sicker patients get more aggressive treatment, making the treatment appear harmful. Addressed by propensity score methods, instrumental variables, or restriction to specific indications.
- **Confounding by contraindication**: Patients with contraindications are excluded from treatment, making the treated group appear healthier. Addressed by including contraindicated patients in the analysis or using intention-to-treat principles.
- **Confounding by severity**: Disease severity affects both treatment decisions and outcomes. Addressed by severity scores, propensity methods, or restriction.
- **Confounding by healthy adherer**: Patients who adhere to treatment may have healthier behaviors overall, confounding the treatment-outcome association. Addressed by comparing adherent patients across treatment arms or using instrumental variables for adherence.
- **Channeling bias**: Physicians channel specific patients to specific treatments based on perceived risk — new drugs to high-risk patients, old drugs to low-risk. Addressed by propensity score adjustment or restriction.
- **Depletion of susceptibles**: In cohort studies, the most susceptible individuals get the outcome early and exit the risk set, leaving a healthier remainder — biasing incidence estimates downward over time. Detection: analyze incidence in fixed cohorts vs. open populations; use incidence density rather than cumulative incidence.
- **Protopathic bias (reverse causation)**: Early disease affects exposure measurement — e.g., early cancer symptoms cause dietary changes, making diet appear protective or harmful. Detection: lag exposure assessment before outcome; use time-dependent exposure models.
- **Immortal time bias**: In observational studies comparing treatments, a period of "immortal time" (where patients must survive to receive treatment) is misclassified as unexposed time, making the treatment appear protective. Classic in studies comparing surgery vs. conservative treatment — surgery patients must survive the waiting period. Detection: use time-dependent exposure classification; landmark analysis; clone-censor-weight methods.

#### 24.4 Detection and control of bias and confounding

**Detection methods:**

- **Sensitivity analysis**: Repeat analysis under different assumptions about bias or confounding; if conclusions are robust, bias is less concerning.
- **Negative control exposure/outcome**: Use an exposure or outcome known not to be causally related to test for residual bias. If a "null" association appears, bias is likely present.
- **E-values**: Calculate the minimum strength of association an unmeasured confounder would need with both exposure and outcome to explain away the observed association. High E-values indicate robust findings; low E-values indicate vulnerability.
- **Quantitative bias analysis**: Model the impact of specific biases (e.g., misclassification, selection) on effect estimates using probabilistic methods.
- **Comparison across designs**: If the same association appears across study designs with different bias structures (cohort, case-control, ecological), confidence increases.
- **Plausibility assessment**: Evaluate whether the observed association is biologically plausible, consistent with dose-response, and coherent with other evidence.

**Control methods:**

- **Randomization**: Random allocation eliminates confounding by known and unknown factors (in expectation).
- **Restriction**: Limit analysis to a homogeneous subgroup to control confounding.
- **Matching**: Match exposed and unexposed on confounders.
- **Stratification**: Analyze within strata of confounders and combine.
- **Regression adjustment**: Include confounders in multivariable models.
- **Propensity score methods**: Model the probability of exposure and use it to balance or weight.
- **Instrumental variables**: Use a variable that affects exposure but not outcome directly.
- **Negative controls**: Include outcomes or exposures expected to be null to detect residual bias.
- **Sensitivity analysis**: Quantify the impact of unmeasured confounding.

#### 24.5 The hierarchy of evidence — a cautionary note

The evidence hierarchy (RCTs at top, expert opinion at bottom) is a useful heuristic but should not be applied mechanically. A well-conducted observational study can provide stronger evidence than a poorly conducted RCT; an ecological study can identify a hypothesis that an RCT cannot test (e.g., population-level interventions); and some questions (rare exposures, long latency, ethical constraints) cannot be answered by RCTs at all. Epidemiology's strength is its ability to integrate evidence across designs, each with its own strengths and limitations. The hierarchy is a starting point, not a verdict.

---

### 25. SYNTHESIS: THE STATE OF EPIDEMIOLOGY AFTER PART 003

Epidemiology's methods — measures of occurrence, measures of association, study designs, bias and confounding assessment, causal inference — are now well-established. The worked examples demonstrate that the arithmetic is straightforward but the interpretation is subtle: every measure depends on the population, the time frame, and the assumptions. The historical case studies show that epidemiology has always been a practical science — answering real questions with real data under real constraints — and that its greatest triumphs (Snow, Semmelweis, Doll-Hill, Framingham) combined methodological rigor with epidemiologic intuition.

The expanded bias taxonomy reminds us that observational epidemiology is vulnerable to a wide range of systematic errors, and that no single study — however large or sophisticated — can eliminate them all. The response is not despair but discipline: sensitivity analyses, negative controls, quantitative bias analysis, and triangulation across designs. Epidemiology's credibility rests not on the infallibility of any single study but on the convergence of evidence from multiple sources, each with its own limitations.

The next installment (Part 004) extends epidemiology into its modern forms: causal inference methods that formalize what Hill's criteria implied; big-data epidemiology that scales measurement to unprecedented levels; genomic epidemiology that disentangles genetic from environmental causes; and equity-focused epidemiology that addresses the social determinants of health. Together, these developments represent epidemiology's continued evolution from a discipline of counting cases to a discipline of causal understanding.

---

## CLOSING NOTE ON PART 003

This installment deepens the epidemiologic foundation with worked numerical examples (incidence, prevalence, NNT/NNH, Bayesian updating, standardization, attributable risk, life-table survival), historical case studies (Snow, Semmelweis, Doll-Hill, Framingham, Nurses' Health Study, COVID-19), and an expanded bias/confounding taxonomy with detection methods. The treatment maintains the treatise's commitment to methodological rigor, evidence-aware prose, and cross-domain integration. It prepares the reader for Part 004's exploration of modern epidemiologic methods and applications.
