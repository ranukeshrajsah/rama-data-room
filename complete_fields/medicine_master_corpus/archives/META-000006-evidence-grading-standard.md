---
title: "META-000006 — Evidence-Grading Standard"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000006-evidence-grading-standard.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000003 (GRADE), EV-000015 (evidence hierarchies), EV-000018 (guidelines), domain_001 Ch 9; META-000007 (uncertainty flagging)"
---
# META-000006 — Evidence-Grading Standard

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000003 (GRADE), EV-000015 (evidence hierarchies), EV-000018 (guidelines), domain_001 Ch 9; META-000007 (uncertainty flagging)

## 1. Purpose and scope

The corpus makes thousands of evidentiary claims across treatises and archive records. Without a shared grading vocabulary, "strong evidence" in one domain means something different in another. This record fixes the corpus's default evidence-grading standard: when and how to grade claims, which framework to invoke, and how grades are expressed in text. It complements — does not replace — the EV- methodology records, which describe the frameworks themselves.

## 2. When grading is required

Grading is **required** for: (a) treatment/management recommendations; (b) quantitative effect claims ("reduces mortality by X%"); (c) screening/prevention recommendations; (d) diagnostic accuracy claims; (e) any statement of the form "evidence shows/supports". Grading is **optional but encouraged** for descriptive epidemiology, historical claims, and mechanistic statements — these carry inherent certainty differences that prose qualifiers handle adequately.

## 3. The default framework: GRADE

For clinical recommendations and effect estimates, the corpus default is **GRADE** (Grading of Recommendations Assessment, Development and Evaluation; EV-000003). Under GRADE:

- **Certainty of evidence** is rated **High / Moderate / Low / Very low**, starting from study design (RCTs high, observational low) and rating **down** for risk of bias, inconsistency, indirectness, imprecision, and publication bias, and **up** for large magnitude of effect, dose-response, and plausible confounding that would reduce (not increase) the observed effect.
- **Strength of recommendation** is **Strong** or **Conditional (weak)**, reflecting confidence that benefits outweigh harms for most patients and the degree of value/preference variability.

Corpus text expresses this compactly: *"(GRADE: moderate-certainty evidence; conditional recommendation)"* or in prose: *"moderate-certainty evidence supports…"*. Where a treatise cites a specific guideline, the guideline's own grading (e.g., Class I/IIa, Level A/B/C in ACC/AHA style; GRADE in NICE/WHO style) may be quoted instead, with the issuing framework named.

## 4. Domain-specific hierarchies

GRADE applies to intervention questions. Other question types use their instrument's native framework, cross-referenced rather than forced into GRADE:

- **Diagnostic accuracy** → QUADAS-2 risk-of-bias + likelihood-ratio reporting conventions (EV-000006); certainty expressed qualitatively.
- **Prognosis** → QUIPS-style appraisal; GRADE can be adapted for prognosis questions.
- **Screening** → Wilson & Jungern criteria + trial evidence (EV-000007).
- **Epidemiology/association** → Bradford Hill causality criteria for causal claims; otherwise descriptive certainty language.
- **Basic science/mechanism** → no formal grade; certainty expressed as established/likely/hypothesized (see META-000007).

## 5. Expression conventions in corpus text

- Grades appear parenthetically or in dedicated "Evidence" sentences, never as naked labels.
- Downgrading/ upgrading rationale is stated when the grade is surprising ("low certainty, downgraded for imprecision").
- When evidence is absent, say so: "no randomized trials have evaluated X; evidence is very low certainty" — absence of evidence is itself graded information.
- Conflicting high-quality evidence is presented with both sides graded, not averaged into false consensus.

## 6. Relationship to treatise structure

Ch 19 (Research and evidence) and Ch 20 (Advanced/emerging research) of each treatise are where grading density is highest. Ch 13 (treatment) chapters must grade recommendations. Basic-science chapters (3–6) use mechanistic certainty language instead. Archive records state their evidence basis in the header or a dedicated section (as EV- and GUIDE- records do).

## 7. Worked example

A treatise states: *"SGLT2 inhibitors reduce heart-failure hospitalization in HFrEF (moderate-certainty evidence; strong recommendation)."* Under this standard the parenthetical means: the claim rests on multiple RCTs (EMPA-REG, DAPA-HF, EMPEROR-Reduced/Preserved) with consistent effects, rated down from high for indirectness (population differences) — yielding moderate certainty — and the recommendation is strong because benefits clearly outweigh harms across patient values. Contrast: *"SGLT2 inhibitors may reduce events in HFpEF (low-certainty evidence; conditional recommendation)"* — smaller, less consistent trial base, wider confidence intervals, more patient-value dependence. Both statements carry grades; the difference in grade is information, not weakness.

## 8. Grading in archive records

Archive records express evidence differently by type: EV- records describe methodology and carry no claim grades (their subject *is* grading); GUIDE- records report the guideline's own recommendation grades; DISEASE- records grade management claims; DRUG- records grade efficacy/safety claims per indication. A record's header may carry an overall evidence-basis note (e.g., "evidence basis: guideline-consensus level"). When an archive record cites a treatise claim, it inherits that claim's grade rather than re-grading it — grades live at the claim level, and the lowest grade in a chain governs the reader's confidence.

## 9. Limitations and contested points

GRADE does not capture all evidence types well (diagnostic test accuracy, prognostic models, qualitative evidence — see EV-000006, EV-000012, EV-000020). The corpus acknowledges GRADE's known critiques (ordinal categories imply precision they lack; thresholds are conventional). Where a domain's blueprint specifies an alternative (e.g., USPSTF letter grades for screening), that domain may use it with the choice logged. Grading is a communication tool, not a substitute for reading the underlying evidence.
