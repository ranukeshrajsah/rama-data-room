---
title: "EV-000002 — Systematic Reviews and Meta-Analysis: PRISMA, Cochrane, and Evidence Synthesis"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000002-systematic-reviews-meta-analysis.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000001 (RCTs), EV-000003 (GRADE), EV-000014 (bias taxonomy), EV-000016 (statistical inference)"
---
# EV-000002 — Systematic Reviews and Meta-Analysis: PRISMA, Cochrane, and Evidence Synthesis

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000001 (RCTs), EV-000003 (GRADE), EV-000014 (bias taxonomy), EV-000016 (statistical inference)

## 1. Scope and purpose

A systematic review is a rigorous, reproducible synthesis of all available evidence on a focused clinical or research question, using predefined methods to search, select, appraise, and synthesize studies. A meta-analysis statistically combines quantitative results across studies to estimate a pooled effect. Together they form the top tier of conventional evidence hierarchies because they reduce random error and mitigate single-study bias — though they inherit and can amplify the biases of their constituent studies.





## 2. The review process

1. **Question formulation:** structured questions (PICO/PICOS: Population, Intervention, Comparison, Outcome, Study design) define eligibility. Well-formed questions are essential — vague questions produce unfocused, low-value reviews.
2. **Protocol and registration:** prospective protocols (PROSPERO for health reviews; OSF) reduce selective reporting and duplication. Cochrane reviews require a published protocol before searching.
3. **Search:** comprehensive searches across multiple databases (MEDLINE/PubMed, Embase, CENTRAL, PsycINFO, CINAHL) plus trial registers, grey literature, and hand-searching. Documented search strategies with date limits and full reproducibility are mandatory. Missing grey literature inflates effect estimates.
4. **Screening and selection:** dual independent screening against eligibility criteria with recorded reasons for exclusion; PRISMA 2020 flow diagram reports the funnel from identified to included records.
5. **Data extraction:** standardized forms capturing population, interventions, outcomes, effect measures, and risk-of-bias data; dual extraction with adjudication.
6. **Risk-of-bias assessment:** domain-based tools — RoB 2 for RCTs, ROBINS-I for non-randomized studies, QUADAS-2 for diagnostic accuracy, Newcastle-Ottawa for cohort/case-control, AMSTAR 2 for reviews of reviews.
7. **Synthesis:** narrative synthesis or quantitative meta-analysis; heterogeneity explored through subgroup and sensitivity analyses.
8. **Interpretation:** certainty of evidence is graded (typically GRADE; see EV-000003) and translated into clinical implications.

## 3. Meta-analytic methods

- **Effect measures:** risk ratios, odds ratios, mean differences, standardized mean differences, hazard ratios — chosen by outcome type and study design.
- **Pooling models:** fixed-effect assumes one true effect; random-effects (DerSimonian-Laird or restricted maximum likelihood) allows true effects to vary and weights studies more equally. Random-effects is preferred when heterogeneity is expected.
- **Heterogeneity:** quantified by Cochran's Q (significance test, low power) and I² (proportion of variance due to heterogeneity; thresholds ~25%/50%/75% are conventional but crude). High I² demands investigation, not blind pooling.
- **Subgroup and meta-regression:** explore sources of heterogeneity (population, dose, follow-up length); meta-regression has low power and ecological-fallacy risk.
- **Publication bias:** funnel plots (small-study effects), Egger's and Begg's tests, trim-and-fill, selection models. Absence of evidence in registers is itself a bias signal.
- **Network meta-analysis:** compares multiple interventions simultaneously through a common comparator, assuming transitivity and consistency; used extensively in guideline development but vulnerable to intransitivity when effect modifiers differ across comparisons.
- **Rare events:** continuity corrections, Peto odds ratio, or Bayesian hierarchical models when event rates are very low.

![Fourier series → square wave (Gibbs phenomenon)](assets/fourier.png) <!-- asset:medicine_master_corpus-fourier.png -->

## 4. Reporting standards

- **PRISMA 2020** — 27-item checklist covering title/abstract, methods, results, discussion; mandatory flow diagram; replaces PRISMA 2009.
- **MOOSE** — reporting for observational studies meta-analyses.
- **PRISMA-P** — protocol reporting; **PRISMA for Abstracts**, **PRISMA for Network Meta-Analyses**, **PRISMA-S** (search strategies) as extensions.
- **Cochrane Handbook** — methodological gold standard; Cochrane Database of Systematic Reviews publishes reviews meeting its standards.

## 5. Strengths and limitations

**Strengths:** reduces random error; surfaces the totality of evidence; identifies research gaps; enables GRADE assessment; supports guideline development; reproducible when methods are transparent.

**Limitations:** quality ceiling = included-study quality ("garbage in, garbage out"); heterogeneity may make pooling inappropriate; publication bias systematically inflates pooled effects (especially for small trials); selective inclusion/exclusion of studies can bias results; meta-analysis of few small trials can be misleading; living evidence demands updating — reviews go stale within ~2–3 years.

## 6. Living systematic reviews

"Living" reviews are continuously updated as new evidence emerges (e.g., Cochrane COVID reviews, Epistemonikos). They address the staleness problem but require infrastructure and are increasingly relevant in fast-moving fields such as oncology and infectious disease.

## 7. Overview of reviews and other synthesis types

Beyond standard systematic reviews, several related evidence-synthesis products deserve distinction:

- **Overview of reviews (umbrella reviews):** synthesize existing systematic reviews to compare interventions across a broader question space; graded with AMSTAR 2 for included reviews.
- **Rapid reviews:** streamlined methods for timely evidence under deadline pressure; sacrifice comprehensiveness for speed; must disclose methodological shortcuts.
- **Scoping reviews:** map the literature breadth without quality appraisal or synthesis — appropriate for emerging topics.
- **Realist reviews:** explain *how* and *why* interventions work in context, not just *whether* they work.
- **Individual patient data (IPD) meta-analysis:** pools raw participant data rather than published summaries — gold standard for examining subgroup effects and dose-response, but resource-intensive and limited by data availability.

Each type answers different questions and carries different inferential weight.

## 8. Safety note

Systematic reviews synthesize research evidence; conclusions should be interpreted alongside GRADE certainty ratings and clinical context. They are educational references, not treatment directives.
