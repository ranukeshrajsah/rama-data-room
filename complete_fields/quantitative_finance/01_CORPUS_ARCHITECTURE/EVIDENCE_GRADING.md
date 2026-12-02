---
title: Evidence Grading Scheme
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/01_CORPUS_ARCHITECTURE/EVIDENCE_GRADING.md
document_type: document
last_reviewed: 2026-11-30
status: "Normative; applies to every file making an empirical, mathematical, or regulatory claim."
---
# Evidence Grading Scheme

**RQFI — Corpus Architecture**
**Status:** Normative; applies to every file making an empirical, mathematical, or regulatory claim.

---

## 1. Purpose

The corpus's consumers — human readers and the Rama platform — must be able to distinguish *what is known* from *what is derived* from *what is computed* from *what is conjectured*. Prose confidence is not evidence. This scheme assigns every substantive claim one of four grades, defined below with corpus-internal examples and marking conventions.



## 2. The Four Grades

### Grade S — Sourced

A claim directly attributable to a named, checkable source: a canonical paper, textbook, regulator text, or market data series.

- **Marking:** inline citation `(Author Year)` or footnote; full reference in `37_ACADEMIC_LITERATURE` or `38_REGULATORY_DOCUMENTS`.
- **Examples:** "Merton (1974) derives the equity-as-call result" (S); "Basel III minimum total capital ratio is 8% with a 2.5% conservation buffer" (S, as-of Basel framework text).
- **Failure mode:** citing a secondary source for a primary claim (e.g., citing a blog for a formula that appears in Hull). Downgrade to S− or re-source.

### Grade D — Derived

A claim that follows by stated mathematical or logical steps from premises already established (in the same file, an upstream file, or Grade-S facts).

- **Marking:** the derivation must be present or referenced; the claim inherits the weakest grade of its premises.
- **Examples:** the Black–Scholes formula (D, from no-arbitrage + GBM + Itô); put–call parity (D, from linearity of payoff and absence of arbitrage).
- **Failure mode:** a "derivation" that silently assumes what it claims to prove (circular). Circular derivations are downgraded to H with a note.

### Grade C — Computed

A numerical claim reproducible from stated inputs, method, and (where feasible) code — Monte Carlo prices, historical vol estimates, VaR backtest counts, regression coefficients on named datasets.

- **Marking:** inputs, method, seed/software, and dataset identifier must be stated; ideally the listing lives in `39_IMPLEMENTATION_CODE` or the number appears in `35_WORKED_EXAMPLES`.
- **Examples:** "Heston price of ATM 1Y call ≈ 12.4 with parameters …" (C); "GARCH(1,1) on SPX daily returns 1990–2020 gives $\alpha+\beta \approx 0.98$" (C, dataset-dependent).
- **Failure mode:** a computed number without reproducibility metadata is treated as H for downstream use. Computed claims decay: a 2019 backtest result is C for 2019 data, not for 2025.

### Grade H — Hypothesis

An interpretation, practitioner heuristic, contested empirical regularity, or forward-looking judgment not (yet) established by S/D/C evidence in the corpus.

- **Marking:** explicitly hedged language ("is consistent with", "may reflect", "one interpretation is") plus, where possible, the evidence that would confirm or refute it.
- **Examples:** "Pairs-trading capacity declined post-2008" (H until a cited study or computed capacity estimate exists); "LLM-based alpha will persist" (H/speculative).
- **Failure mode:** hypothesis written in declarative prose. This is the most common and most dangerous defect — the corpus treats unmarked H as a P1 defect in quality audits.

## 3. Grade Combinations and Inheritance

- A derived claim resting on a hypothesis premise is capped at H. (If the risk-neutral drift assumption is only heuristic, the "derived" price inherits the weakness.)
- A computed claim resting on a sourced dataset and a derived estimator is C, but its *interpretation* is H unless separately supported.
- Citations to `36_CASE_STUDIES` events are S for the event's occurrence and H for causal attribution unless the case file itself grades the mechanism.

## 4. Marking Conventions in Files

Use the lightest-weight convention that preserves auditability:

1. **Citation markers** for S: `(Black & Scholes 1973)`, `(BCBS 2017, CRE31)`.
2. **Derivation blocks** for D: `Derivation:` followed by steps or a pointer `Derivation: see Division 5, §01`.
3. **Reproducibility footnote** for C: `Computed: params=…, method=…, seed=…` or a `35_WORKED_EXAMPLES` reference.
4. **Hedge markers** for H: phrases like `(hypothesis)`, `(interpretation)`, `(contested)`, or a `Grade: H` tag in the header for files that are predominantly interpretive (e.g., career advice in Division 29).

Files that are *predominantly* one grade may declare it in the header (`Dominant grade: D`) instead of marking every line.

## 5. Grading by Division (Expected Profile)

| Division type | Expected mix |
|---|---|
| Math/stochastic (1–3) | Mostly D, some S (theorems), few C |
| Pricing/risk (5–10) | D + C dominant; S for market conventions |
| Trading/microstructure (12–13) | C + H heavy — empirical claims need datasets |
| Econometrics/ML (14–16) | C + D; H for empirical regularities |
| Data/software/infra (18–20) | S + C; vendor claims are H until verified |
| Applied domains (21–28) | Mixed; frontier files (28) are H-heavy by design |
| Practice (29) | H-dominant — advice is interpretation; must say so |
| Infrastructure (32–43) | S for registries/catalogs; the *selection* of what to include is H |

## 6. Audit Procedure

`41_QUALITY_AUDITS` applies the scheme via sampling:

1. Sample 10% of files per division per audit cycle.
2. For each sampled file, extract claims in three categories: definitional (expect S or D), numerical (expect C with metadata), causal/empirical (expect S or explicit H).
3. A file fails if >20% of sampled claims are unmarked H or unmarked C-without-metadata.
4. Failures are logged in `OPEN_GAPS_REGISTER` with severity P2 (single file) or P1 (systematic within a division).

## 7. Relation to Other Schemes

- **Layering model** (`KNOWLEDGE_LAYERING_MODEL.md`): grade × layer matrix — e.g., an L3 model spec is typically D; its calibration results are C; its marketing claims are H.
- **Point-in-time integrity** (`POINT_IN_TIME_INTEGRITY.md`): S claims about markets/regulation carry as-of windows; C claims carry dataset vintages; H claims carry review dates.
- **Versioning** (`VERSIONING_STRATEGY.md`): a grade can be *upgraded* (H→S when a study lands) or *decayed* (S→dated when regulation changes). Grades are historical, not eternal — the changelog records re-grades.
