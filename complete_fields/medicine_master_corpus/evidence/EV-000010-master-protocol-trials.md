---
title: "EV-000010 — Master Protocols: Adaptive, Platform, Basket, and Umbrella Trials"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000010-master-protocol-trials.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000001 (RCTs), EV-000017 (Bayesian methods), EV-000016 (statistical inference)"
---
# EV-000010 — Master Protocols: Adaptive, Platform, Basket, and Umbrella Trials

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000001 (RCTs), EV-000017 (Bayesian methods), EV-000016 (statistical inference)

## 1. Scope and purpose

Master protocols are overarching trial frameworks that evaluate multiple treatments, multiple diseases, or multiple biomarker-defined subgroups within a single infrastructure, using shared control arms, centralized governance, and adaptive decision rules. They emerged from oncology's need to test targeted therapies efficiently in molecularly defined subgroups and have expanded to other disease areas. The four principal designs — platform, basket, umbrella, and adaptive seamless — address different questions about treatment–disease matching.

## 2. Design types

- **Platform trials:** a single disease or condition with a shared control arm, into which multiple experimental arms can be added or dropped over time. The control arm evolves; arms graduate to confirmatory trials or are dropped for futility. Examples: I-SPY 2 (neoadjuvant breast cancer), FOCUS4-M, REMAP-CAP (critical care COVID/sepsis platform). Efficiency comes from shared infrastructure and a common control; validity requires careful handling of control-arm drift and alpha control.
- **Basket trials:** a single treatment (or treatment class) tested across multiple disease types sharing a molecular target. The hypothesis is oncogenic pathway convergence — e.g., NCI-MATCH tests targeted agents across ~30 cancer types by genomic alteration. Basket trials test whether a drug's mechanism generalizes across histologies.
- **Umbrella trials:** multiple targeted treatments tested within a single disease, stratified by molecular subtype. Each biomarker subgroup gets its matched therapy; e.g., Lung-MAP in non-small-cell lung cancer, FOCUS4 in colorectal cancer. Umbrella trials test precision-medicine matching within one cancer type.
- **Adaptive seamless designs:** phase II and III combined; interim data determine whether a treatment proceeds to confirmatory evaluation without restarting infrastructure.
- **Multi-arm multi-stage (MAMS):** pre-specified rules for dropping arms at interim analyses based on intermediate outcomes (e.g., STAMPEDE in prostate cancer).

## 3. Key methodological components

- **Master protocol document:** defines overall design, endpoints, governance, and rules for adding/removing arms.
- **Subprotocols:** each arm or disease cohort has its own protocol specifying eligibility, treatment, and analysis.
- **Statistical framework:** alpha allocation across arms and interim looks; Bayesian methods (posterior probability of benefit, predictive probability of trial success) are common; frequentist group-sequential methods also used. Multiplicity control across many arms is essential — unadjusted analyses inflate false-positive rates.
- **Interim analyses and stopping rules:** futility stopping (arms dropped when benefit unlikely), efficacy stopping (early graduation), sample-size re-estimation.
- **Shared control arm:** reduces sample size and cost; requires monitoring for control-arm drift and ensuring contemporaneous randomization for valid comparisons.
- **Biomarker stratification:** central laboratory confirmation of molecular eligibility; assay validation essential.
- **Governance:** independent data monitoring committees, central IRB/ethics review, pre-specified criteria for arm addition/removal, and regulatory engagement (FDA/EMA master protocol guidance exists for oncology).

## 4. Advantages

- Dramatic efficiency: one infrastructure tests many hypotheses; shared control reduces total enrollment.
- Faster answers for biomarker-selected populations; enables precision medicine at scale.
- Adaptive reallocation: ineffective arms dropped early, resources redirected to promising ones.
- Continuous learning infrastructure: platform trials persist and evolve over years.

## 5. Limitations and risks

- **Complexity:** statistical, operational, and regulatory complexity is high; requires specialized expertise.
- **Multiplicity and alpha control:** many comparisons demand rigorous adjustment; false positives remain a risk if subprotocols are analyzed independently.
- **Control-arm contamination:** shared controls accrue over time; changes in standard of care can invalidate comparisons with older arms.
- **Heterogeneity:** basket trials combine diseases with different biology; pooling can mask disease-specific effects or inflate apparent efficacy.
- **Regulatory uncertainty:** agencies evaluate whether basket/platform data support labeling; biomarker-stratified approvals require robust statistical justification.
- **Operational burden:** central biomarker testing, real-time randomization, and adaptive infrastructure are expensive and technically demanding.

## 6. Reporting and appraisal

No single reporting standard exists; extensions of CONSORT for adaptive designs are under development. Key appraisal questions: Was alpha controlled across the master protocol? Were stopping rules pre-specified? Was the shared control contemporaneous? Were biomarker assays validated? How were arms added/removed governed?

## 7. Relationship to other records

Master protocols are the organizational expression of adaptive design methodology (EV-000016, EV-000017) applied to precision oncology and beyond. They challenge the single-question RCT paradigm (EV-000001) while retaining randomization as the inferential core.

## 8. Master protocol governance and regulatory engagement

Successful master protocols require governance structures absent from conventional trials:

- **Centralized review:** a single institutional review board or ethics committee oversees all subprotocols, avoiding redundant review.
- **Version control:** protocol amendments must propagate to all sites; master protocol versioning and subprotocol addenda require documentation.
- **Real-time data infrastructure:** automated data capture, central randomization, and near-real-time analysis enable adaptive decisions.
- **Regulatory pre-engagement:** FDA and EMA have issued master protocol guidances; early agency consultation on statistical framework and biomarker strategy reduces approval risk.
- **Publication policy:** results from all completed arms should be published regardless of outcome; selective subprotocol reporting undermines the master protocol's validity.

## 9. Safety note

Master protocol results are hypothesis-generating until confirmatory evidence within the protocol's statistical framework supports them. Educational reference only.
