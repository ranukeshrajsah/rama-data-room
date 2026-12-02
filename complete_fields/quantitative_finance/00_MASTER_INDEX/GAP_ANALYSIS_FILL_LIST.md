---
title: Gap Analysis and Prioritized Fill List
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/00_MASTER_INDEX/GAP_ANALYSIS_FILL_LIST.md
document_type: document
last_reviewed: 2026-11-30
status: "Living register; reconciled against `42_PROGRESS_REGISTRY/OPEN_GAPS_REGISTER.md` (severity view) and `41_QUALITY_AUDITS/`."
---
# Gap Analysis and Prioritized Fill List

**RQFI Corpus — Master Index Supplement**
**Status:** Living register; reconciled against `42_PROGRESS_REGISTRY/OPEN_GAPS_REGISTER.md` (severity view) and `41_QUALITY_AUDITS/`.

---

## 1. Method

Gaps are identified by four tests applied per division:

1. **Coverage test:** does a canonical topic list exist for the division, and is every item either covered by a file or explicitly deferred?
2. **Depth test:** are files ≥ ~1,500 words, or are they stubs?
3. **Integrity test:** internal duplication, misnumbering, naming collisions, stale status lines.
4. **Dependency test:** does any Tier-3/4 file reference a concept with no upstream coverage?

Severity classes: **P0** (blocks correctness of dependent coverage), **P1** (material coverage hole for a stated division scope), **P2** (depth/quality improvement), **P3** (cosmetic/consolidation).

---

## 2. P0 — Blocking Gaps

| # | Gap | Location | Why P0 | Proposed fill |
|---|---|---|---|---|
| G-01 | Duplicate/colliding filenames inside Division 12 (`12_QUANTITATIVE_TRADING`) — e.g., four files named variants of `Tail_Risk_Crisis_Alpha` (`50`, `56`, `60`, `68`), three of `Volatility_*` (`10`, `53`, `54`, `64`), four of `Innovation_Inflation_Rates`/`Macro_Inflation_Rates` (`32`, `55`, `57`, `65`), `Machine_Learning_AI` (`69`) | `12_QUANTITATIVE_TRADING/` | Inflates file count (63) while hiding real coverage; retrieval by filename returns near-duplicates; audit metrics are corrupted | Dedup/merge pass first; then fill only genuinely missing topics (see §4) |
| G-02 | Triplicate rough-paths file and shared `09_` prefix collision in Division 2 | `03_STOCHASTIC_FINANCE/09_ROUGH_PATHS_AND_SIGNATURE_METHODS_FINANCE.md`, `09_ROUGH_PATHS_AND_SIGNATURE_METHODS_IN_FINANCE.md`, `09_LEVY_MODELS_DETAIL.md` | Three files share prefix `09_`; two are near-identical in scope | Merge into one canonical `09_ROUGH_PATHS_AND_SIGNATURE_METHODS.md`; keep Levy file under a free index |
| G-03 | Triplicate `Real_Assets_Infrastructure` files in Division 11 (`27`, `29`, `32`) plus duplicate `Factor_Investing_Comprehensive` (`35`, `37`) | `11_PORTFOLIO_THEORY/` | Same defect class as G-01; portfolio-theory retrieval is polluted | Consolidate to single files; renumber cleanly |
| G-04 | Division 30 overview claims integrated coverage but `01`–`20` capstones each need domain prerequisites that are only partially met (e.g., `09_merger_arbitrage` presumes event-driven + deal math not covered anywhere) | `30_INTEGRATED_APPLICATIONS/` | Capstones that cite missing machinery teach wrong workflows | Add prerequisite-map annotations per capstone file; fill deal-math/event-study prerequisites in Divisions 14/16 |

## 3. P1 — Material Coverage Holes

| # | Gap | Division | Proposed fill |
|---|---|---|---|
| G-10 | Point-in-time / survivorship-bias treatment for backtesting is scattered; no canonical file | 12 / 16 | `POINT_IN_TIME_DATA_AND_SURVIVORSHIP_BIAS.md` in 12, cross-linked from 16 |
| G-11 | Market-data specifics: feeds, symbology, corporate actions, calendars, adjustment factors | 18 | `MARKET_DATA_FEEDS_AND_CORPORATE_ACTIONS.md`, `SYMBOLOGY_AND_INSTRUMENT_MASTER.md` |
| G-12 | Point-in-time database design (as-of joins, bitemporal modeling) | 18 / 33 | `BITEMPORAL_DATABASES_AND_ASOF_QUERIES.md` |
| G-13 | Inflation dynamics beyond Phillips-curve overview: breakevens, TIPS mechanics, inflation swaps pricing | 7 / 27 | `INFLATION_LINKED_PRODUCTS_AND_BREAKEVENS.md` (7); macro file exists at 27 — link |
| G-14 | LDI/governance detail for pensions is thin relative to allocation math | 11 / 26 | `PENSION_LDI_GOVERNANCE_AND_EMBEDDED_OPTIONS.md` |
| G-15 | XVA: close-out/netting sets under BCBS-IOSCO margin rules; SIMM calibration detail | 9 | `SIMM_CALIBRATION_AND_MARGIN_RULES.md` |
| G-16 | FRTB: expected-shortfall-based capital with liquidity horizons and NMRF treatment is only overview-level | 10 / 25 | `FRTB_INTERNAL_MODELS_AND_NMRF.md` |
| G-17 | Insurance: ALM, SST/Solvency-II internal models, ILS pricing mechanics | 10 / 26 / 30 | `INSURANCE_ALM_AND_ILS_PRICING.md` (26 or 30) |
| G-18 | EM debt: local-currency vs hard-currency decomposition, currency-hedged indices | 21 / 12 | `EM_DEBT_CURRENCY_DECOMPOSITION.md` |
| G-19 | Digital assets: options on crypto per exchange convention, funding-rate mechanics, basis trade | 23 | `CRYPTO_DERIVATIVES_FUNDING_AND_BASIS.md` |
| G-20 | DeFi liquidation mechanics and MEV formalization beyond overview | 23 | `DEFI_LIQUIDATION_AND_MEV_FORMALIZATION.md` |
| G-21 | Statistical arbitrage: rigorous cointegration/pairs methodology with half-life and entry/exit rules | 12 / 14 | `PAIRS_TRADING_COINTEGRATION_METHODOLOGY.md` |
| G-22 | High-frequency econometrics: realized kernels, pre-averaging, microstructure noise | 14 / 13 | `MICROSTRUCTURE_NOISE_AND_REALIZED_MEASURES.md` |
| G-23 | Agent-based models: calibration to empirical moments, validation standards | 28 | `ABM_CALIBRATION_AND_VALIDATION.md` |
| G-24 | Quantum finance: amplitude estimation for Monte Carlo — honest assessment of near-term feasibility | 28 / 20 | `QUANTUM_FINANCE_FEASIBILITY_ASSESSMENT.md` |
| G-25 | Causal inference in finance: difference-in-differences for policy evaluation, regression discontinuity in market design | 16 / 28 | `CAUSAL_METHODS_FOR_POLICY_EVALUATION.md` |

## 4. P2 — Depth Improvements

| # | Item | Division |
|---|---|---|
| G-30 | Division 18 files average ~725 words — raise market-data files to ≥1,500 words each |
| G-31 | Division 10 risk-measure lattice: coherence (Artzner et al.), law-invariance, elicitability — dedicated file |
| G-32 | Division 4: market-convention tables (day counts, calendars, settlement) deserve a dedicated file |
| G-33 | Division 27: term-premium estimation methods (ACM, KW) deserve dedicated treatment |
| G-34 | Division 29: salary/negotiation content is jurisdiction-specific; add scope note |
| G-35 | Division 22: power-market shape/volume risk deserves deeper file; currently overview-level |

## 5. P3 — Consolidation and Cosmetic

| # | Item |
|---|---|
| G-40 | 26 empty `NN+1` scaffold directories: either populate or remove in a single housekeeping commit |
| G-41 | `03_STOCHASTIC_FINANCE` index collisions (`09_*` ×3) — renumber after merge |
| G-42 | Stale status lines: `MASTER_INDEX.md` table still reports pre-expansion file counts; `CORPUS_PROGRESS.md` reports ~200k words vs actual ~880k — both superseded by this pass's dashboard files |
| G-43 | `22_INTERNATIONAL_FX/` exists as empty scaffold while Division 21 is canonical — delete in housekeeping |
| G-44 | Some Division 12 filenames mix `snake_case` and `Title_Case` — normalize per `07_NAMING_CONVENTIONS.md` |

## 6. Prioritized Fill Sequence

Recommended order for the next three writing batches:

1. **Batch A (integrity):** G-01, G-02, G-03 dedup/merge; G-40/G-43 housekeeping. *Unblocks accurate metrics.*
2. **Batch B (market plumbing):** G-11, G-12, G-10, G-32 — the data layer everything empirical depends on.
3. **Batch C (capital & regulation depth):** G-16, G-15, G-17, G-14 — highest practitioner demand.
4. **Batch D (frontier honesty):** G-23, G-24, G-25 — keeps Division 28 credible.
5. **Batch E (domain fills):** G-18–G-22, then P2 items by user demand.

Each fill must obey the evidence-grading scheme (`01_CORPUS_ARCHITECTURE/EVIDENCE_GRADING.md`) and update the cross-reference index on completion.
