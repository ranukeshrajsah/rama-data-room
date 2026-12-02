---
title: Open Gaps Register
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/42_PROGRESS_REGISTRY/OPEN_GAPS_REGISTER.md
document_type: document
last_reviewed: 2026-11-30
status: "Severity-ranked register of all known gaps; reconciles with `00_MASTER_INDEX/GAP_ANALYSIS_FILL_LIST.md` (which owns the fill sequencing)."
---
# Open Gaps Register

**RQFI — Progress Registry**
**Status:** Severity-ranked register of all known gaps; reconciles with `00_MASTER_INDEX/GAP_ANALYSIS_FILL_LIST.md` (which owns the fill sequencing).

---

## 1. Severity Definitions

- **P0 — Blocking:** corrupts metrics, retrieval, or dependent coverage. Must close before v0.2.
- **P1 — Material:** significant coverage hole within a division's declared scope. Close before v1.0.
- **P2 — Depth:** quality improvement; file exists but is thin or lacks a needed subtopic.
- **P3 — Cosmetic:** naming, numbering, housekeeping.






## 2. P0 Gaps (Blocking)

| ID | Gap | Division | Detail | Status |
|---|---|---|---|---|
| G-01 | Filename duplication | 12_QUANTITATIVE_TRADING | 63 files but ~15 are near-duplicates (`Tail_Risk_Crisis_Alpha` ×5, `Volatility_*` ×5, `Innovation_Inflation_Rates`/`Macro` ×4, `Machine_Learning_AI` dup) | Open — Batch A |
| G-02 | Prefix collision + rough-paths triplication | 03_STOCHASTIC_FINANCE | Three `09_*` files; two rough-paths files overlap | Open — Batch A |
| G-03 | Triplicate real-assets + duplicate factor/risk-parity files | 11_PORTFOLIO_THEORY | `Real_Assets_Infrastructure` ×3, `Factor_Investing_Comprehensive` ×2, risk-parity/all-weather ×2, ESG/SRI ×3 | Open — Batch A |
| G-04 | Capstone prerequisite gaps | 30_INTEGRATED_APPLICATIONS | `09_merger_arbitrage` lacks deal-math/event-study upstream; similar for other capstones | Open — annotate + fill |

## 3. P1 Gaps (Material Coverage)

| ID | Gap | Division | Detail | Status |
|---|---|---|---|---|
| G-10 | Point-in-time / survivorship-bias canonical file | 12 / 16 | Scattered across backtesting files; no dedicated treatment | Open — Batch B |
| G-11 | Market-data feeds, symbology, corporate actions | 18 | Generic DE covered; finance-specific data layer missing | Open — Batch B |
| G-12 | Bitemporal / PIT database design | 18 / 33 | As-of joins, valid/transaction time | Open — Batch B |
| G-13 | Inflation products: breakevens, TIPS mechanics, inflation swaps | 7 / 27 | Partially in 07 §07/09; needs dedicated pricing file | Open — Batch B/C |
| G-14 | Pension LDI governance + embedded options | 11 / 26 | Allocation math covered; governance/derivation thin | Open — Batch C |
| G-15 | SIMM calibration + BCBS-IOSCO margin rules detail | 9 | 07 file is overview-level | Open — Batch C |
| G-16 | FRTB internal models + NMRF + liquidity horizons | 10 / 25 | 10 §06 overview only | Open — Batch C |
| G-17 | Insurance ALM + SST/Solvency-II internal models + ILS pricing | 26 / 30 | Scattered; no dedicated file | Open — Batch C |
| G-18 | EM debt: local-currency vs hard-currency decomposition | 21 / 12 | Partially in 21 §15/16 | Open — Batch E |
| G-19 | Crypto derivatives: funding rates, basis trade, per-exchange conventions | 23 | Missing entirely | Open — Batch E |
| G-20 | DeFi liquidation mechanics + MEV formalization | 23 | 11 covers MEV overview; liquidation math missing | Open — Batch E |
| G-21 | Pairs trading: cointegration methodology, half-life, entry/exit | 12 / 14 | Stat-arb files exist; rigorous methodology missing | Open — Batch E |
| G-22 | Microstructure noise + realized measures (kernels, pre-averaging) | 14 / 13 | 14 §17 + 06 §10 partial; dedicated file missing | Open — Batch E |
| G-23 | ABM calibration + validation standards | 28 | 08/30 overview; no methodology file | Open — Batch D |
| G-24 | Quantum finance feasibility assessment | 28 / 20 | 05/15 present; honest near-term assessment missing | Open — Batch D |
| G-25 | Causal methods for policy evaluation (DID/RDD in market design) | 16 / 28 | 16 §12 covers methods; finance-specific application missing | Open — Batch D |
| G-26 | Epstein–Zin / long-run risks / rare disasters / intermediary AP | 04_FINANCIAL_ECONOMICS | 5 asset-pricing frontier topics missing | Open — Batch E or new |
| G-27 | L4/L5 layer expansion | 35 / 39 / corpus-wide | Worked examples (7 files) and code (2 files) thin relative to 500+ knowledge files; success cases absent | Open — ongoing |

## 4. P2 Gaps (Depth)

| ID | Item | Division |
|---|---|---|
| G-30 | Division 18 files avg ~725 words — raise to ≥1,500 | 18_DATA_ENGINEERING |
| G-31 | Risk-measure lattice: coherence, law-invariance, elicitability | 10_RISK_MANAGEMENT |
| G-32 | Market conventions file (day-counts, calendars, settlement) | 04_FINANCIAL_INSTRUMENTS |
| G-33 | Term-premium estimation methods (ACM, KW) dedicated file | 27_MACRO_FINANCE |
| G-34 | Salary/negotiation jurisdiction scope note | 29_PROFESSIONAL_PRACTICE |
| G-35 | Power-market shape/volume risk deeper treatment | 22_COMMODITIES_ENERGY |
| G-36 | Malliavin calculus depth verification (file 18 exists; depth unchecked) | 03_STOCHASTIC_FINANCE |
| G-37 | Division 12 effective coverage audit post-dedup — some "covered" topics may be stub-level | 12_QUANTITATIVE_TRADING |

## 5. P3 Gaps (Cosmetic/Housekeeping)

| ID | Item |
|---|---|
| G-40 | 26 empty `NN+1` scaffold directories — remove in Batch A |
| G-41 | Division 3 `09_*` index renumbering after rough-paths merge |
| G-42 | Stale stats: `MASTER_INDEX.md` division table, `CORPUS_PROGRESS.md` word counts — superseded by dashboard; mark as historical |
| G-43 | `22_INTERNATIONAL_FX/` empty scaffold — delete |
| G-44 | `12_QUANTITATIVE_TRADING` mixed `snake_case`/`Title_Case` — normalize during dedup |
| G-45 | `24_STRUCTURED_FINANCE` numbering starts at 02 (no `01` file) — cosmetic; leave or fill slot |
| G-46 | `25_REGULATION_GOVERNANCE` numbering starts at 02 — same |

## 6. Gap Lifecycle

```
Open → (claimed by batch) → In Progress → Closed (file(s) cited)
                              ↘ Deferred (reason + revisit date) → Closed/Still Deferred
```

- A gap closes only when the filling file(s) are listed in the register entry.
- Deferred gaps require a reason and a target milestone — no silent abandonment.
- New gaps discovered during writing are added immediately with severity estimate; the maintainer confirms severity at next review.

## 7. Current Counts

| Severity | Open | In Progress | Deferred | Closed (this pass) |
|---|---|---|---|---|
| P0 | 4 | 0 | 0 | 0 |
| P1 | 18 | 0 | 0 | 0 |
| P2 | 8 | 0 | 0 | 0 |
| P3 | 7 | 0 | 0 | 0 |
| **Total** | **37** | **0** | **0** | **0** |

*Note: this pass added documentation files, not content fills — no gaps closed yet; the register now accurately reflects the pre-Batch-A state.*
