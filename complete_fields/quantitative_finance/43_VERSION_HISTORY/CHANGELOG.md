---
title: "Quantitative Finance Corpus — Changelog"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/43_VERSION_HISTORY/CHANGELOG.md
document_type: document
last_reviewed: 2026-11-30
status: Complete
scope: "Version history of the quantitative finance corpus, including infrastructure build-out and content additions."
---
# Quantitative Finance Corpus — Changelog

**Status:** Complete
**Scope:** Version history of the quantitative finance corpus, including infrastructure build-out and content additions.

---

## Version 0.1.0 — Infrastructure Build-Out (2026-11-27)

### Summary

Initial infrastructure layer built: master index, equations/models registry, datasets catalog, knowledge graph, worked examples, case studies, academic literature, regulatory documents, implementation code, comparative analysis, quality audits, and version history.

### Files Added

#### 00_MASTER_INDEX
- `MASTER_INDEX.md` — Corpus overview, division map, reading order, statistics.

#### 32_EQUATIONS_MODELS_REGISTRY
- `00_MASTER_REGISTRY.md` — Master catalog of all models (~60k words).
- `01_OPTION_PRICING_MODELS.md` — BSM, Heston, Merton JD, local vol, SLV, SABR, VG, rough vol.
- `02_INTEREST_RATE_MODELS.md` — Vasicek, CIR, Hull-White, Black-Karasinski, LMM, Cheyette, QG.
- `03_CREDIT_RISK_MODELS.md` — Merton structural, reduced-form, CDS, copula, portfolio credit.
- `04_VOLATILITY_MODELS.md` — GARCH family, realized vol, stochastic vol, rough vol.
- `05_RISK_MEASURES_PORTFOLIO_MODELS.md` — VaR, ES, MVO, BL, risk parity, Kelly, execution.
- `06_TRADING_MICROSTRUCTURE_MODELS.md` — Kyle, Glosten-Milgrom, Almgren-Chriss, Avellaneda-Stoikov, pairs.
- `07_ASSET_PRICING_ECONOMETRIC_MODELS.md` — CAPM, APT, CCAPM, habit, LRR, EZ, behavioral.
- `08_COMMODITY_FX_DIGITAL_ASSET_MODELS.md` — Gibson-Schwartz, Schwartz, Garman-Kohlhagen, crypto.

#### 33_FINANCIAL_DATASETS
- `00_MASTER_DATASET_CATALOG.md` — All dataset categories and profiles.
- `01_EQUITY_FUNDAMENTALS_DATASETS.md` — CRSP, Compustat, TAQ, OptionMetrics, Bloomberg.
- `02_FIXED_INCOME_DERIVATIVES_MACRO_DATASETS.md` — Treasury, TRACE, EMMA, FRED, BIS, IMF.
- `03_CRYPTO_ALTERNATIVE_DATASETS.md` — Binance, CoinGecko, Glassnode, Dune, satellite, credit card.
- `04_DATA_QUALITY_ACCESS_GOVERNANCE.md` — PIT methodology, survivorship bias, licensing, governance.

#### 34_KNOWLEDGE_GRAPH
- `00_MASTER_KNOWLEDGE_GRAPH.md` — Entity types, concept relationships, mermaid diagrams.
- `01_MODEL_INSTRUMENT_REGULATION_MATRIX.md` — Model-instrument-regulation matrices, YAML graph.

#### 35_WORKED_EXAMPLES
- `00_INDEX.md` — Index of all 18 examples with difficulty ratings.
- `01_OPTION_PRICING_EXAMPLES.md` — 6 examples: BS call/put, dividends, implied vol, Black-76, Heston, parity.
- `02_VAR_ES_EXAMPLES.md` — 6 examples: parametric VaR, historical, FHS, ES, Monte Carlo, Kupiec test.
- `03_FIXED_INCOME_EXAMPLES.md` — 6 examples: duration/convexity, bootstrap, forward rates, IRS, KRD.
- `04_PORTFOLIO_OPTIMIZATION_EXAMPLES.md` — 6 examples: MVO, min variance, BL, risk parity, Kelly, vol targeting.
- `05_ECONOMETRICS_GARCH_PAIRS_EXAMPLES.md` — 6 examples: GARCH forecast, EGARCH, OU pairs, ADF, AR(1), EWMA.
- `06_CREDIT_EXECUTION_MISC_EXAMPLES.md` — 6 examples: CDS triangle, bootstrap, Almgren-Chriss, variance swap, CIP, Sharpe.

#### 36_CASE_STUDIES
- `01_2008_FINANCIAL_CRISIS.md` — Securitization failure, correlation breakdown, VaR failures.
- `02_LTCM_COLLAPSE.md` — Convergence trades, leverage, liquidity spirals.
- `03_FLASH_CRASH_2010.md` — HFT withdrawal, stub quotes, circuit breakers.
- `04_MARCH_2020_COVID_CRASH.md` — Pandemic shock, liquidity crisis, Fed intervention.
- `05_ARCHERGOS_COLLAPSE.md` — Total return swaps, hidden leverage, margin spirals.
- `06_SVB_FAILURE_2023.md` — Duration mismatch, uninsured deposits, regulatory exemptions.
- `07_GAMESTOP_SHORT_SQUEEZE.md` — Retail coordination, gamma squeeze, short interest.
- `08_BITCOIN_HALVING_CYCLES.md` — Supply shock, S2F model, institutional adoption.
- `09_TAPER_TANTRUM_2013_SWISS_FRANC_DEPEG_2015.md` — Forward guidance, currency peg abandonment.
- `10_YEN_CARRY_TRADE_UNWIND_2024.md` — Carry trade crash, BoJ hike, global deleveraging.

#### 37_ACADEMIC_LITERATURE
- `00_INDEX.md` — Master index, reading paths, Nobel connections.
- `01_ASSET_PRICING_FINANCIAL_ECONOMICS.md` — 53 references: CAPM, APT, factors, behavioral.
- `02_DERIVATIVES_VOLATILITY_LITERATURE.md` — 47 references: options, SV, rates, credit, GARCH.
- `03_RISK_PORTFOLIO_MICROSTRUCTURE_LITERATURE.md` — 51 references: risk, portfolio, microstructure, arb.
- `04_BOOKS_TEXTBOOKS_REGULATORY.md` — 77+ references: books, textbooks, regulatory docs.

#### 38_REGULATORY_DOCUMENTS
- `00_MASTER_REGULATORY_CATALOG.md` — Master index, regulation table, model impact.
- `01_BASEL_FRAMEWORK.md` — Basel I/II/III/IV/FRTB, SR 11-7.
- `02_US_REGULATION.md` — Dodd-Frank, Volcker, Reg NMS, Reg SHO, CCAR, Reg BI.
- `03_EU_REGULATION_XVA_RULES.md` — MiFID II, EMIR, MAR, CRR/CRD, Solvency II, PSD2, IFRS.

#### 39_IMPLEMENTATION_CODE
- `00_MASTER_CODE_LIBRARY.md` — BS pricing, VaR/ES, GARCH, portfolio opt, backtesting, data ingestion.
- `01_CREDIT_EXECUTION_ADVANCED.md` — CDS pricing, copula, pairs trading, order book, Monte Carlo.

#### 40_COMPARATIVE_ANALYSIS
- `01_OPTION_PRICING_VOLATILITY_COMPARISON.md` — BS vs Heston vs local vol vs SLV vs SABR vs rough vol.
- `02_RISK_CREDIT_VOLATILITY_COMPARISON.md` — VaR vs ES, credit models, GARCH variants, strategies.

#### 41_QUALITY_AUDITS
- `00_AUDIT_FRAMEWORK.md` — Audit framework, quality criteria, review process, metrics.
- `01_KNOWN_GAPS_CONSOLIDATION.md` — Gap analysis, consolidation plan, prioritization.

#### 42_PROGRESS_REGISTRY
- `CORPUS_PROGRESS.md` — Updated with infrastructure progress (preserved original structure).

#### 43_VERSION_HISTORY
- `CHANGELOG.md` — This file.

### Statistics

- **Files added:** ~45
- **Estimated words:** ~95,000 (infrastructure layer)
- **Total corpus:** ~135,000 words (~22% of 600k target)
- **Literature references:** 228+
- **Worked examples:** 18
- **Case studies:** 10
- **Regulatory documents:** 20+

### Known Issues

1. **Duplicate directories:** `NN` and `NN+1` numbering schemes coexist; consolidation planned.
2. **Empty directories:** 26 directories still empty (core divisions need content).
3. **Word count estimates:** Progress registry uses estimates; actual counts vary.
4. **Cross-reference integrity:** Some references may be broken; needs link checking.

### Next Steps

1. Consolidate duplicate directories.
2. Expand core divisions (prioritize 5–11).
3. Add more worked examples (commodities, crypto, microstructure).
4. Enhance knowledge graph with machine-readable format.
5. Add more recent case studies and literature.

---







## Version 0.0.1 — Initial Corpus (2026-11-26)

### Summary

Initial corpus creation: Division 1 (Mathematical Foundations) completed with 20 files (~22,800 words); overview files created for all 30 divisions (~15,000 words total).

### Files Added

#### 01_CORPUS_ARCHITECTURE
- `MASTER_BLUEPRINT.md` — Corpus architecture and methodology.

#### 02_MATHEMATICAL_FOUNDATIONS
- `00_DIVISION_OVERVIEW.md` — Division overview.
- `01_CALCULUS.md` through `19_PROBABILITY_DISTRIBUTIONS.md` — 19 topic files.

#### All Other Divisions (03–30)
- `00_DIVISION_OVERVIEW.md` — Overview files for each division.

#### 42_PROGRESS_REGISTRY
- `CORPUS_PROGRESS.md` — Initial progress tracking.

### Statistics

- **Files:** ~55
- **Estimated words:** ~40,000
- **Division 1:** ~22,800 words (57% of target)
- **Other divisions:** ~17,000 words (overview level)

### Known Issues

1. **Duplicate directories:** `NN` and `NN+1` numbering schemes coexist.
2. **Overview-only content:** Most divisions have only overview files.
3. **No infrastructure:** Equations registry, datasets, knowledge graph not yet built.

---

## Version History Notes

- **Versioning scheme:** Semantic versioning (major.minor.patch).
- **Major version:** Significant structural changes (e.g., directory reorganization).
- **Minor version:** Content additions or expansions.
- **Patch version:** Corrections, fixes, minor updates.

- **Changelog format:** Reverse chronological order (newest first).
- **Statistics:** Updated at each version with file/word counts.
- **Known issues:** Tracked for transparency.

---

## Future Versions

### Planned v0.2.0 — Core Division Expansion

- Expand Divisions 5–11 (derivatives, vol, FI, credit, XVA, risk, portfolio).
- Add ~100,000 words of core content.
- Consolidate duplicate directories.
- Add more worked examples and case studies.

### Planned v0.3.0 — Infrastructure Enhancement

- Machine-readable knowledge graph (JSON/Neo4j).
- Interactive calculators and Jupyter notebooks.
- Automated audit tools.
- Retrieval system for Rama integration.

### Planned v1.0.0 — Complete First Edition

- All 30 divisions at target depth (~600,000 words).
- Comprehensive infrastructure layer.
- Verified mathematical accuracy.
- Production-ready code examples.
- Full regulatory coverage.
