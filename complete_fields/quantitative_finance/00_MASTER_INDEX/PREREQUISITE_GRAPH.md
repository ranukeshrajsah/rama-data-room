---
title: Prerequisite Graph
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/00_MASTER_INDEX/PREREQUISITE_GRAPH.md
document_type: document
last_reviewed: 2026-11-30
status: "Machine-checkable in principle; maintained by hand. Edge list below is the canonical dependency relation: *A → B* means \"coverage of A should precede or accompany coverage of B.\" It is deliberately not a strict topological order — cycles exist (e.g., volatility ↔ derivatives) and are marked."
---
# Prerequisite Graph

**RQFI Corpus — Master Index Supplement**
**Status:** Machine-checkable in principle; maintained by hand. Edge list below is the canonical dependency relation: *A → B* means "coverage of A should precede or accompany coverage of B." It is deliberately not a strict topological order — cycles exist (e.g., volatility ↔ derivatives) and are marked.

---

## 1. Graph Model

Nodes are divisions (or division-clusters where a whole division is a prerequisite). Edges carry a weight class:

- **H (hard):** B is unusable without A. E.g., stochastic calculus (3) without measure-theoretic probability (1).
- **S (soft):** B is substantially better with A but can be read standalone. E.g., ML in finance (15) without econometrics (14).
- **C (contextual):** B references A for interpretation, not derivation. E.g., regulation (25) without pricing (5).

## 2. Tier Structure

### Tier 0 — Orientation
`README`, `00_MASTER_INDEX`, `01_CORPUS_ARCHITECTURE` — no prerequisites.

### Tier 1 — Mathematical foundations
- `02_MATHEMATICAL_FOUNDATIONS` — hard-prereq: Tier 0.
- `03_STOCHASTIC_FINANCE` — hard-prereq: Div 1 (probability, measure theory, SDEs, functional analysis).

### Tier 2 — Pricing core
- `04_FINANCIAL_ECONOMICS` — hard: Div 1 (optimization, probability); soft: Div 2 (martingale pricing).
- `05_DERIVATIVES_PRICING` — hard: Div 1 (PDEs, probability), Div 2 (Itô, Girsanov, Feynman–Kac); soft: Div 3 (no-arbitrage).
- `06_VOLATILITY_MODELING` — hard: Div 5 (pricing machinery); hard: Div 2 (affine processes, characteristic functions).
- `07_FIXED_INCOME` — hard: Div 1 (PDEs, ODEs); hard: Div 5 (short-rate models are derivative pricing).
- `08_CREDIT_RISK` — hard: Div 5 (contingent-claim pricing), Div 2 (jump processes for default); soft: Div 7 (risk-free curve as discounting input).
- `09_COUNTERPARTY_RISK_XVA` — hard: Div 8 (default/exposure), Div 5 (pricing), Div 2 (simulation of exposure paths).
- `10_RISK_MANAGEMENT` — soft: Div 1 (probability, EVT basics); hard: Div 14 (time-series methods for VaR backtesting); contextual: Div 8/9.
- `11_PORTFOLIO_THEORY` — hard: Div 1 (optimization, linear algebra); hard: Div 4 (factor models, CAPM); soft: Div 14.

### Tier 3 — Markets and strategies
- `12_QUANTITATIVE_TRADING` — hard: Div 11 (portfolio construction), Div 13 (execution reality); soft: Div 5–9 per strategy asset class.
- `13_MARKET_MICROSTRUCTURE` — hard: Div 1 (game theory, stochastic processes); soft: Div 2 (point processes, Hawkes — partially covered).
- `14_TIME_SERIES_ECONOMETRICS` — hard: Div 1 (probability, linear algebra); soft: Div 2 (stochastic volatility links to GARCH).
- `15_MACHINE_LEARNING_FINANCE` — soft: Div 14 (CV for dependent data), Div 16 (statistical foundations); hard: none — but its *credibility* depends on Div 16's leakage/overfitting canon.
- `16_STATISTICAL_RESEARCH` — hard: Div 1 (measure-theoretic probability, asymptotics); soft: Div 2.
- `17_NUMERICAL_METHODS` — hard: Div 1 (linear algebra, analysis, PDEs); hard: Div 2 (SDE simulation methods consume it).
- `18_DATA_ENGINEERING` — hard: none mathematically; contextual: Div 12 (what the data feeds).
- `19_SOFTWARE_ENGINEERING` — hard: none; contextual: Div 17–20.
- `20_RESEARCH_INFRASTRUCTURE` — contextual: Div 18–19.

### Tier 4 — Applied domains
- `21_INTERNATIONAL_FINANCE` — hard: Div 4 (asset pricing, parity conditions), Div 14 (macro time series); soft: Div 5 (FX derivatives).
- `22_COMMODITIES_ENERGY` — hard: Div 5 (commodity derivatives), Div 2 (mean reversion/jumps); soft: Div 27 (macro drivers).
- `23_DIGITAL_ASSETS_DEFI` — hard: Div 4 (pricing), soft: Div 5/6 (crypto options), Div 13 (market structure analogs); unique: tokenomics has no upstream division — flag as self-contained frontier.
- `24_STRUCTURED_FINANCE` — hard: Div 8 (credit), Div 5 (tranche pricing), Div 11 (portfolio/correlation); hard: Div 4 (securitization economics).
- `25_REGULATION_GOVERNANCE` — contextual: Div 8–10 (capital rules), Div 26 (institutional scope).
- `26_FINANCIAL_INSTITUTIONS` — hard: Div 25 (regulatory constraints shape business models); soft: Div 11.
- `27_MACRO_FINANCE` — hard: Div 14 (macro time series), Div 4 (macro asset pricing); soft: Div 21.
- `28_ADVANCED_RESEARCH` — hard: Tier 2–3 complete; each frontier file has its own upstream (rough vol → Div 6; RL → Div 15; econophysics → Div 1/14).
- `29_PROFESSIONAL_PRACTICE` — contextual: all divisions; entry points reference every path.
- `30_INTEGRATED_APPLICATIONS` — hard: the divisions its case draws on; treat each file as a capstone requiring its domain prerequisites.

### Tier 5 — Infrastructure
`32`–`43` are reference layers, not prerequisites — they *consume* knowledge divisions. `35_WORKED_EXAMPLES` and `32_EQUATIONS_MODELS_REGISTRY` are the exception: they are usable as just-in-time references at any tier.

## 3. Critical Paths (Longest Dependency Chains)

1. **XVA chain:** Div 1 → 2 → 5 → 7/8 → 9 → 25 → 26. Depth: 7 divisions.
2. **Systematic credit:** Div 1 → 14 → 8 → 12 → 24 → 30. Depth: 6.
3. **ML alpha:** Div 1 → 14 → 16 → 15 → 12 → 20. Depth: 6.
4. **Rough-vol research:** Div 1 → 2 → 6 → 28 → 37. Depth: 5.
5. **Macro strategies:** Div 1 → 14 → 27 → 21 → 12 → 30. Depth: 6.

## 4. Anti-Patterns the Graph Prevents

- Reading Division 15 before Division 16 produces confident misuse of cross-validation (the purged/embargoed CV material exists precisely because naive splits fail on financial series).
- Reading Division 9 before Division 8 leaves exposure simulation without a default model.
- Reading Division 24 before Division 8 leaves tranche pricing without a copula/default-time model.
- Reading Division 23 without Division 4 leaves token valuation without an asset-pricing frame (the DeFi files flag this dependency explicitly).

## 5. Maintenance Rule

When a new file is added that introduces a concept previously absent, update: (a) this graph if the concept creates a cross-division dependency; (b) `08_CROSS_REFERENCE_INDEX.md`; (c) the affected division's `00_DIVISION_OVERVIEW` "connections" section.
