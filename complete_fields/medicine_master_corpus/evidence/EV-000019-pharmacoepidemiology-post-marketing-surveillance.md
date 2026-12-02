---
title: "EV-000019 — Pharmacoepidemiology and Post-Marketing Drug Safety Surveillance"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000019-pharmacoepidemiology-post-marketing-surveillance.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000004 (cohort), EV-000008 (real-world evidence), EV-000014 (bias taxonomy), EV-000003 (GRADE)"
---
# EV-000019 — Pharmacoepidemiology and Post-Marketing Drug Safety Surveillance

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000004 (cohort), EV-000008 (real-world evidence), EV-000014 (bias taxonomy), EV-000003 (GRADE)

## 1. Scope and purpose

Pharmacoepidemiology studies the use and effects of drugs in large populations, bridging the gap between pre-approval trials and post-marketing reality. Its two domains are drug utilization research (who uses what, how, and why) and drug safety/surveillance (detecting adverse effects missed by trials). This record covers spontaneous reporting systems, active surveillance networks, analytical methods, and the regulatory framework for pharmacovigilance.

## 2. Post-marketing surveillance systems

- **Spontaneous reporting systems:** clinicians, patients, and manufacturers report suspected adverse drug reactions to national/regional databases — FDA's FAERS (FDA Adverse Event Reporting System), EMA's EudraVigilance, WHO's VigiBase. They generate hypotheses but cannot estimate incidence or causation (no denominator, underreporting, stimulated reporting).
- **Active surveillance:** systematic monitoring of defined populations — FDA's Sentinel Initiative (claims and EHR data across ~200 million patients), EMA's ENCePP network, Nordic registries (Danish, Swedish national registries linked across prescriptions, hospitalizations, mortality).
- **Large simple trials and registry-based randomized trials:** embed randomization in routine care (e.g., RECOVERY, PRINCIPLE) — combine RCT rigor with RWE scale.
- **Pregnancy registries, disease-specific registries, and claims-based studies** complement spontaneous reports.

## 3. Signal detection methods

Spontaneous reports are analyzed for disproportionate reporting — whether a drug–event pair occurs more often than expected:

- **Proportional Reporting Ratio (PRR):** ratio of proportion of reports with event for drug vs. all other drugs; PRR >2 with ≥3 cases suggests signal.
- **Reporting Odds Ratio (ROR):** odds of event for drug vs. comparators in case/non-case analysis.
- **Information Component (IC):** Bayesian confidence propagation neural network; IC >0 suggests signal.
- **Empirical Bayesian Geometric Mean (EBGM):** shrinks extreme ratios toward null, handling sparse data.
- **Temporal patterns:** Weber effect (reports peak ~2 years post-launch then decline), notoriety effect (media attention stimulates reports), stimulated reporting (regulatory alerts increase reporting).

These methods generate hypotheses requiring epidemiological confirmation — a signal is not proof of causation.

## 4. Epidemiological methods for safety assessment

- **Cohort studies:** compare adverse event rates between drug users and non-users or alternative treatments; large linked databases enable this at scale.
- **Case-control studies:** efficient for rare adverse events.
- **Self-controlled designs:** case-crossover and self-controlled case series — each patient serves as their own control, eliminating between-person confounding (e.g., comparing event rates during vs. outside drug exposure windows).
- **Target trial emulation:** apply RCT-mimicking frameworks to safety questions in RWD (see EV-000008).
- **Pharmacovigilance plan (Risk Management Plan, RMP):** regulatory requirement for post-authorization safety monitoring, including PASS commitments.

## 5. Key methodological challenges

- **Confounding by indication (channeling):** patients prescribed a drug differ systematically from non-users; the drug may appear harmful because it was given to sicker patients.
- **Healthy user bias:** people who take preventive medications may be healthier overall — statins appear protective against accidents in some analyses purely through this bias.
- **Notoriety and stimulated reporting:** media coverage and regulatory alerts distort spontaneous report patterns.
- **Weber effect:** reporting intensity declines after launch as novelty fades.
- **No denominators:** spontaneous reports cannot yield incidence rates.
- **Latency:** adverse effects may emerge decades after approval (e.g., rosiglitazone cardiovascular risk took years to characterize).
- **Polypharmacy and interactions:** real-world patients use multiple drugs; trial populations rarely represent this complexity.

## 6. Regulatory framework

- **Phase IV/post-marketing requirements:** FDA may require post-marketing studies (PMRs/PMCs) for drugs approved with limited safety data.
- **Risk Evaluation and Mitigation Strategies (REMS):** FDA-mandated safety programs for high-risk drugs.
- **Boxed warnings, Dear Healthcare Provider Letters, drug withdrawals** — regulatory actions following safety signals.
- **ICH E2E pharmacovigilance planning**, ICH E2B individual case safety report standards.

## 7. Strengths and limitations

**Strengths:** detects rare and long-latency adverse effects invisible to trials; reflects real-world use patterns including off-label use, polypharmacy, and special populations; continuous monitoring enables rapid signal detection; large databases enable comparative safety across alternatives.

**Limitations:** spontaneous reports generate hypotheses only; confounding by indication pervasive; underreporting rates unknown and variable; cannot establish causation without epidemiological studies; channeling and healthy-user biases; data quality depends on clinician reporting behavior.

## 8. Drug utilization research

A parallel domain studies how drugs are prescribed, dispensed, and used:

- **Prescribing patterns:** who prescribes what, to whom, and why; variation across physicians, regions, and systems reveals both appropriate tailoring and unwarranted variation.
- **Adherence and persistence:** measures of whether patients take medications as prescribed (proportion of days covered, medication possession ratio); non-adherence is a leading cause of treatment failure.
- **Off-label use:** prescribing outside approved indications — common (20–60% of prescriptions in some classes), sometimes evidence-based, sometimes unsupported.
- **Drug-drug interactions and polypharmacy:** safety and effectiveness in patients taking multiple medications — the dominant real-world scenario absent from trials.
- **Generic substitution and formulation effects:** whether generic equivalents perform identically in practice.

## 9. Safety note

Pharmacoepidemiological findings inform regulatory action and clinical practice but individual treatment decisions require clinical judgment. Educational reference only.
