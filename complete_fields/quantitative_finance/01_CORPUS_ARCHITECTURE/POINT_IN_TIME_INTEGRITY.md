---
title: Point-in-Time Integrity Framework
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/01_CORPUS_ARCHITECTURE/POINT_IN_TIME_INTEGRITY.md
document_type: document
last_reviewed: 2026-11-30
status: "Normative; primarily binds L1 (facts) and L5 (cases) layers, and all computed claims."
---
# Point-in-Time Integrity Framework

**RQFI — Corpus Architecture**
**Status:** Normative; primarily binds L1 (facts) and L5 (cases) layers, and all computed claims.

---

## 1. The Problem

Quantitative finance is a temporal domain masquerading as a timeless one. Three distinct temporal hazards afflict any finance corpus:

1. **Regime change.** LIBOR→SOFR, Basel II→III→IV, Reg NMS→MiFID II, zero-rates→negative-rates, COVID-era market-structure breaks. A claim true in 2015 may be false in 2026.
2. **Lookahead contamination.** Any backtest, dataset, or "historical" claim constructed without point-in-time discipline embeds future information — the single most common source of fake alpha.
3. **Revision and restatement.** Macro data (GDP, payrolls), index constituents, fundamentals, and even "final" regulatory texts are revised. A dataset citation without a vintage is not reproducible.

![Return distribution histogram vs normal fit (VaR context)](assets/var.png) <!-- asset:quantitative_finance-var.png -->

This framework defines how the corpus marks, stores, and audits temporal validity.





## 2. As-Of Dating (L1 Claims)

### 2.1 Rules

- Every claim about regulation, market structure, instrument availability, or institutional practice carries an explicit as-of window: `(as of YYYY-MM-DD)` or a range `(2013–2024)`.
- Claims about *stable* mathematics (Itô's formula, put–call parity) need no date — timelessness is itself the claim.
- When a file spans a regime change, it must either (a) split the claim temporally ("pre-2013 …; post-2013 …"), or (b) declare the file's scope window in the header (`Scope: Basel III framework, 2011–2024`).

### 2.2 Examples

- Correct: "Under Basel III (as of 2024), the output floor phases in at 50% of standardized-approach capital, rising to 72.5% by 2028" (S, dated).
- Correct: "SOFR replaced LIBOR as the primary USD reference rate following the 2021–2023 cessation" (S, dated event).
- Defect: "Banks must hold 8% capital" — undated, regime-ambiguous.

## 3. Vintage Discipline (C Claims and Datasets)

### 3.1 Dataset vintages

Every computed claim or dataset reference must identify the *vintage* — the state of the data at the time it was observed, not the state after revisions:

- **Market data:** vendor and pull date (`Bloomberg, pulled 2025-11-01`); adjustments declared (split/dividend-adjusted vs raw).
- **Macro data:** ALFRED-style vintage matters — "US GDP Q1 2020 was −5.0%" differs across vintages. Cite the release vintage.
- **Index constituents:** point-in-time membership, not current constituents — the survivorship-bias trap.
- **Regulatory texts:** version/date of the rule text, not "the regulation."

### 3.2 Computed-claim metadata

`EVIDENCE_GRADING.md` Grade-C claims extend naturally: a VaR backtest computed on data pulled in 2024 must say so; the same computation on 2026 data may differ (regime change). The corpus never silently "refreshes" numbers — refreshes are new claims with new vintages, and the changelog records them.

## 4. Point-in-Time Database Design (L4/L5 Applications)

For any file describing backtesting, data infrastructure, or empirical work, the corpus requires awareness of bitemporal modeling:

- **Valid time** ($t_{valid}$): when the fact was true in the world.
- **Transaction time** ($t_{tx}$): when the fact was known/recorded.

A point-in-time-correct query answers "what did we know at time $T$?" — joining on $t_{tx} \le T$ *and* $t_{valid} \le T$, excluding records that were recorded later but describe earlier periods (revisions, restatements). Files in `18_DATA_ENGINEERING` and `33_FINANCIAL_DATASETS` must, when covering this topic, present the bitemporal schema:

```
record(entity_id, attribute, value,
       valid_from, valid_to,       -- when true in world
       tx_from, tx_to)             -- when recorded/known
```

The classic failure: using today's constituent list to backtest 2010 returns (survivorship bias), or using revised GDP to "predict" 2008 events (lookahead).

![GBM stock price path (μ=8%, σ=20%, daily steps)](assets/gbm.png) <!-- asset:quantitative_finance-gbm.png -->

## 5. Lookahead Bias — The Canonical Failure

The corpus treats lookahead as a *named defect class*, not a vague caution:

| Bias | Mechanism | Detection |
|---|---|---|
| Survivorship | Delisted/dead entities excluded | Compare point-in-time vs current universes |
| Revision | Restated data used as if first-release | Vintage comparison (ALFRED) |
| Constituent | Index membership known only in future | Point-in-time constituent files |
| Calendar | Using same-day close for next-day signal | Timestamp audit of signal vs trade |
| Parameter | Tuning on full sample then "backtesting" | Purged/embargoed CV (Div 15 §03) |
| Macro | Nowcast data used for historical nowcasts | Real-time data vintages |

Every empirical file in Divisions 12, 14, 15, 16 must either (a) cite its point-in-time discipline, or (b) carry a `PIT: not addressed` flag — unmarked empirical claims are audit failures.

## 6. Case Studies as Temporal Anchors (L5)

`36_CASE_STUDIES` files are inherently dated (Flash Crash = May 6, 2010; Archegos = March 2021; SVB = March 2023). Each case must state its window and distinguish:

- **What was known at the time** (information set at $T$) vs **what we know now** (hindsight).
- Post-event regulatory responses as *subsequent* events with their own dates (e.g., Archegos → 2022–2024 margin-rule reforms).

A case that explains 2008 using Basel III capital rules (finalized 2010–2017) commits a temporal-layering error: the rules didn't exist during the crisis.

## 7. Versioning Interaction

Point-in-time integrity and `VERSIONING_STRATEGY.md` are complementary:

- **File versioning** handles corpus evolution (v0.1 → v1.0).
- **As-of dating** handles world evolution (regime changes).
- A file may be *version-stable* but *as-of-dated* — e.g., a Basel III file unchanged since 2024 but explicitly scoped "as of 2024."
- When regulation changes, the correct action is a *new dated section or file*, not silent editing of the old claim — preserving the historical record of what was believed when.

## 8. Audit Checklist

`41_QUALITY_AUDITS` verifies point-in-time integrity by checking:

1. Regulated/market-structure claims carry as-of dates.
2. Dataset references carry vintages/vendor/pull-date.
3. Empirical files state PIT discipline or carry the flag.
4. Case studies separate information-at-$T$ from hindsight.
5. No file silently updates a previously dated claim — updates are new sections with new dates, logged in changelog.
