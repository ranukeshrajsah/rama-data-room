---
title: "EV-000016 — P-Values and Frequentist Inference in Medical Research"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000016-p-values-frequentist-inference.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000014 (bias taxonomy), EV-000017 (Bayesian methods), EV-000003 (GRADE)"
---
# EV-000016 — P-Values and Frequentist Inference in Medical Research

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000014 (bias taxonomy), EV-000017 (Bayesian methods), EV-000003 (GRADE)

## 1. Scope and purpose

Frequentist statistical inference — centered on the p-value, null hypothesis significance testing (NHST), confidence intervals, and type I/II error control — remains the dominant framework for analyzing clinical trial and epidemiological data, though its interpretation is widely misunderstood and increasingly challenged. This record defines the core concepts, documents the reproducibility crisis that exposed their misuse, and describes reforms now standard in rigorous research.

## 2. Core concepts

- **Null hypothesis (H₀):** the default position that there is no effect/difference (e.g., treatment = control). The alternative (H₁) is what the researcher hopes to show.
- **P-value:** the probability of obtaining results at least as extreme as those observed, *assuming H₀ is true*. A p-value of 0.03 means: if the null were true, data this extreme would occur 3% of the time by chance alone. It is NOT the probability that the null is true, NOT the probability the result is due to chance, and NOT a measure of effect size or clinical importance.
- **Significance level (α):** the pre-specified threshold for rejecting H₀, conventionally 0.05. Arbitrary — chosen by convention, not derived from first principles. The 2019 ASA statement on p-values noted that "a p-value less than 0.05 does not mean there is only a 5% chance the hypothesis is incorrect."
- **Type I error:** rejecting a true null (false positive); controlled at rate α.
- **Type II error:** failing to reject a false null (false negative); its complement is power (1−β), conventionally 80–90%.
- **Confidence interval (CI):** the range of effect sizes compatible with the data at a given confidence level (95% CI excludes the null at p<0.05 for two-sided tests). CIs convey precision and are generally more informative than p-values alone.
- **Statistical vs. clinical significance:** a large trial can produce p<0.001 for a trivially small effect; a small trial can miss a large clinically important effect. Effect sizes and CIs must accompany p-values.

## 3. The reproducibility crisis

The replication crisis in psychology, biomedicine, and economics exposed systematic NHST failures:

- **P-hacking / researcher degrees of freedom:** selective analysis choices (outcome selection, covariate adjustment, subgroup analysis, stopping rules, transformation of variables) inflate false-positive rates. Simmons, Nelson & Simonsohn's 2011 "false-positive psychology" paper demonstrated how undisclosed flexibility produces spurious significance.
- **Publication bias:** journals preferentially publish p<0.05; negative results disappear — the file-drawer problem.
- **Low power:** most studies are underpowered; low-power studies produce inflated effect sizes when they do achieve significance (winner's curse / truth inflation).
- **Multiple comparisons:** testing many hypotheses without correction guarantees false positives; genome-wide association studies require genome-wide significance thresholds (p<5×10⁻⁸).
- **HARKing:** hypothesizing after results are known — presenting post-hoc findings as pre-specified.
- **Garden of forking paths:** even honest researchers face many analytic choices; each choice is a fork that can lead to significance.

## 4. Reforms and best practices

- **Pre-registration:** hypotheses, outcomes, and analysis plans registered before data collection (OSF, ClinicalTrials.gov, AsPredicted) — prevents HARKing and selective reporting.
- **Registered reports:** journals commit to publishing based on peer review of methods before results are known.
- **Estimation over testing:** emphasize effect sizes and CIs; the 2019 ASA statement and the "New Statistics" movement advocate abandoning dichotomous significance.
- **Multiplicity control:** Bonferroni, Holm, false discovery rate (Benjamini-Hochberg), hierarchical testing, and gatekeeping procedures for confirmatory families of hypotheses.
- **Sequential monitoring:** group-sequential and alpha-spending designs for interim analyses; Bayesian alternatives (EV-000017).
- **Transparent reporting:** full disclosure of all analyses, including non-significant ones; CONSORT requires reporting all pre-specified outcomes.
- **Replication culture:** large-scale replication projects (Reproducibility Project: Psychology, Cancer Biology) have revised effect-size estimates downward.

## 5. P-values in regulatory and guideline contexts

Despite criticism, p<0.05 remains the conventional threshold for regulatory approval and many guideline recommendations. However, modern appraisal frameworks — GRADE (EV-000003) — explicitly rate imprecision using confidence intervals and optimal information size, not p-values. The FDA and EMA accept Bayesian methods as alternatives; the ASA has stated p-values can be useful when properly interpreted but should not determine publication or policy.

## 6. Relationship to other records

P-value misuse connects to bias taxonomy (EV-000014 — selective reporting, publication bias), Bayesian methods (EV-000017 — an alternative inferential paradigm), and evidence hierarchies (EV-000015 — significance-chasing distorts the evidence base). Understanding NHST limitations is prerequisite to interpreting the clinical literature critically.

## 7. Safety note

Statistical significance is not clinical significance. Treatment decisions should never be based solely on p-values — effect sizes, confidence intervals, patient values, and harms matter equally. Educational reference only.
