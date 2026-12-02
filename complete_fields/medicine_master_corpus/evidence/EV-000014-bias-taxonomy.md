---
title: "EV-000014 — Bias Taxonomy: Sources and Direction of Error in Medical Research"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000014-bias-taxonomy.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000001 (RCTs), EV-000004 (cohort), EV-000005 (case-control), EV-000006 (diagnostic accuracy), EV-000003 (GRADE)"
---
# EV-000014 — Bias Taxonomy: Sources and Direction of Error in Medical Research

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000001 (RCTs), EV-000004 (cohort), EV-000005 (case-control), EV-000006 (diagnostic accuracy), EV-000003 (GRADE)

## 1. Scope and purpose

Bias is a systematic error in study design, conduct, or analysis that produces results differing from the true value in a predictable direction. Unlike random error (which increases variance and is quantified by confidence intervals), bias shifts the estimate systematically and cannot be corrected by larger samples. This record catalogs the principal bias types by study design, their direction of effect, and their detection/appraisal tools.



## 2. Universal taxonomy

- **Selection bias:** systematic differences between compared groups in characteristics that influence outcome — arises from how participants are selected, retained, or allocated. Subtypes: volunteer bias, loss-to-follow-up bias, healthy worker effect, Neyman prevalence-incidence bias (prevalent cases exclude fatal/rapid cases).
- **Information bias (measurement/misclassification bias):** systematic error in measuring exposure or outcome. Differential misclassification (errors differ between groups) biases effect estimates; non-differential misclassification usually biases toward null (except when specificity differs).
- **Confounding:** a third variable associated with both exposure and outcome, not on the causal pathway; distorts the exposure–outcome association. Distinct from bias technically but grouped in appraisal frameworks.
- **Detection/ascertainment bias:** outcome detected differentially by exposure group (e.g., screened populations have more diagnoses).
- **Recall bias:** differential accuracy of self-reported exposure between cases and controls — signature of case-control studies.
- **Observer/interviewer bias:** knowledge of exposure status influences outcome assessment; mitigated by blinding.
- **Verification bias (work-up bias):** in diagnostic accuracy studies, only patients with certain test results receive the reference standard — partial verification inflates accuracy.
- **Incorporation bias:** reference standard incorporates the index test result — circular validation.
- **Spectrum bias:** study population's disease severity differs from clinical population — inflates diagnostic accuracy.
- **Channeling bias (confounding by indication):** patients channeled to specific treatments based on prognosis — pervasive in pharmacoepidemiology and RWE.
- **Immortal time bias:** exposure status defined over a period that guarantees event-free survival (e.g., classifying "users" only after first prescription while counting unexposed person-time from cohort entry).
- **Lead-time and length bias:** screening-specific (see EV-000007).
- **Publication/reporting bias:** studies with positive results more likely published; within studies, selective outcome reporting (outcome switching after registration).
- **Funding/sponsorship bias:** industry-funded studies more likely to report favorable results — mechanism debated (design choices, selective reporting, publication suppression).

![Eigenvalue spectrum of random symmetric 40×40 matrix](assets/eigenvalues.png) <!-- asset:medicine_master_corpus-eigenvalues.png -->

## 3. Bias by design

| Design | Dominant biases |
|--------|----------------|
| RCT | Performance, detection, attrition, reporting, publication |
| Cohort | Confounding, selection, loss to follow-up, immortal time, detection |
| Case-control | Selection (controls), recall, confounding |
| Diagnostic accuracy | Verification, incorporation, spectrum, review bias |
| Screening | Lead-time, length, overdiagnosis, volunteer |
| Systematic review | Publication bias, selective inclusion, poor-quality inputs |
| RWE/claims | Channeling, coding error, immortal time, unmeasured confounding |

## 4. Direction of bias

Bias direction depends on the mechanism: recall bias typically exaggerates exposure–disease associations; non-differential misclassification usually attenuates them toward null; confounding can go either direction; verification bias usually inflates diagnostic accuracy. Reporting bias almost always favors the intervention or test being evaluated. A key appraisal skill is predicting direction before seeing results — biases with predictable direction can sometimes be bounded.

## 5. Detection and control

- **Design-level:** randomization, allocation concealment, blinding, consecutive enrollment, prospective outcome ascertainment, pre-specified analysis plans.
- **Analysis-level:** stratification, multivariable adjustment, propensity methods, instrumental variables, sensitivity analyses for unmeasured confounding (E-value), quantitative bias analysis.
- **Reporting-level:** CONSORT, STROBE, PRISMA, trial registration, conflict-of-interest disclosure.
- **Appraisal tools:** RoB 2 (RCTs), ROBINS-I (non-randomized), QUADAS-2 (diagnostic accuracy), Newcastle-Ottawa, AMSTAR 2 (reviews), PROBAST (prediction models).

## 6. Bias vs. confounding vs. error

Bias is systematic error; confounding is a specific distortion from uncontrolled third variables; random error is chance variation quantified by confidence intervals. Confounding can be controlled analytically; many biases cannot — prevention at design stage is the only reliable remedy. The E-value quantifies how strong an unmeasured confounder would need to be to explain away an observed association.

## 7. Relationship to GRADE

Risk of bias is the first GRADE downgrade domain (EV-000003). High risk of bias in any critical domain typically lowers certainty by one level; very high risk by two. GRADE's structured approach operationalizes this taxonomy into certainty ratings.

## 8. Quantitative bias analysis

Beyond design prevention, analysts can bound or correct bias quantitatively:

- **Sensitivity analysis for unmeasured confounding:** the E-value (VanderWeele & Ding) reports how strong an unmeasured confounder would need to be — on both exposure–confounder and confounder–outcome associations — to explain away an observed effect.
- **Bias analysis for misclassification:** probabilistic bias analysis assigns distributions to sensitivity/specificity parameters and propagates uncertainty through corrected estimates.
- **Quantitative bias analysis for selection bias:** inverse probability weighting with sensitivity parameters for unmeasured selection factors.
- **Negative control outcomes and exposures:** outcomes or exposures expected to have no association test for residual confounding; systematic deviation from null indicates unmeasured bias.
- **External adjustment:** using validation subsamples or external data to correct for measurement error or selection bias.

These methods do not eliminate bias but quantify its plausible magnitude — essential when high-quality evidence is unavailable.

## 9. Safety note

Awareness of bias prevents over-interpretation of flawed studies. No study is bias-free; appraisal is about whether residual bias plausibly changes conclusions. Educational reference only.
