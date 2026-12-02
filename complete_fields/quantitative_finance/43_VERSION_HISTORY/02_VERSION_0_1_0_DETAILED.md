---
title: "Version 0.1.0 — Detailed Release Notes"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/43_VERSION_HISTORY/02_VERSION_0_1_0_DETAILED.md
document_type: document
last_reviewed: 2026-11-27
release_date: "2026-11-27 · **Status:** Superseded by v0.2.0 · **Scope:** Infrastructure build-out and foundational content"
---
# Version 0.1.0 — Detailed Release Notes

**Release date:** 2026-11-27 · **Status:** Superseded by v0.2.0 · **Scope:** Infrastructure build-out and foundational content

This document provides the complete, detailed release notes for corpus version 0.1.0 — the initial build-out of the quantitative finance corpus. Version 0.1.0 established the structural foundation (master index, registries, knowledge graph) and delivered the first wave of content across all major divisions.

## 1. Release summary

Version 0.1.0 delivered:

- **43 divisions** organized across 9 thematic groups
- **~4,000 files** total (including all infrastructure and content files)
- **~500,000 words** of technical content
- **Complete infrastructure layer:** master index, equations registry, datasets catalog, knowledge graph, worked examples, case studies, academic literature, regulatory documents, implementation code, comparative analysis, quality audits, version history
- **First-wave content** in all 25 primary subject-matter divisions (02–31)



## 2. Infrastructure additions

### 2.1 Master index (00_MASTER_INDEX)

- `MASTER_INDEX.md` — Comprehensive corpus overview including:
  - Division map with descriptions and word counts
  - Recommended reading order for different audiences (student, practitioner, researcher)
  - Statistics dashboard (total files, words, divisions)
  - Navigation guide and cross-reference conventions

### 2.2 Corpus architecture (01_CORPUS_ARCHITECTURE)

- `CORPUS_ARCHITECTURE.md` — Design principles, organization rationale, maintenance strategy
- `NAMING_CONVENTIONS.md` — File naming, heading structure, metadata standards
- `CROSS_REFERENCE_GUIDE.md` — How to link between documents

### 2.3 Equations and models registry (32_EQUATIONS_MODELS_REGISTRY)

- `00_MASTER_REGISTRY.md` — Master catalog of ~200 models, formulas, and equations with tags and cross-references
- `01_OPTION_PRICING_MODELS.md` — 15 models: BSM, Heston, Merton JD, local vol, SLV, SABR, VG, rough vol, American options
- `02_INTEREST_RATE_MODELS.md` — 12 models: Vasicek, CIR, Hull-White, Black-Karasinski, LMM, Cheyette, quadratic Gaussian
- `03_CREDIT_RISK_MODELS.md` — 10 models: Merton structural, reduced-form, CDS, copula, portfolio credit, intensity models
- `04_VOLATILITY_MODELS.md` — 15 models: GARCH family, realized vol, stochastic vol, rough vol, implied vol surfaces
- `05_RISK_MEASURES_PORTFOLIO_MODELS.md` — 12 models: VaR, ES, MVO, Black-Litterman, risk parity, Kelly, execution models
- `06_TRADING_MICROSTRUCTURE_MODELS.md` — 10 models: Kyle, Glosten-Milgrom, Almgren-Chriss, Avellaneda-Stoikov, pairs trading
- `07_ASSET_PRICING_ECONOMETRIC_MODELS.md` — 12 models: CAPM, APT, CCAPM, habit formation, long-run risks, EZ preferences
- `08_COMMODITY_FX_DIGITAL_ASSET_MODELS.md` — 10 models: Gibson-Schwartz, Schwartz, Garman-Kohlhagen, crypto models

### 2.4 Financial datasets catalog (33_FINANCIAL_DATASETS)

- `00_MASTER_DATASET_CATALOG.md` — All dataset categories with descriptions and access information
- `01_EQUITY_FUNDAMENTALS_DATASETS.md` — CRSP, Compustat, TAQ, OptionMetrics, Bloomberg, Refinitiv
- `02_FIXED_INCOME_DERIVATIVES_MACRO_DATASETS.md` — Treasury, TRACE, EMMA, FRED, BIS, IMF, ECB
- `03_CRYPTO_ALTERNATIVE_DATASETS.md` — Binance, CoinGecko, Glassnode, Dune, satellite, credit card, web scraping
- `04_DATA_QUALITY_ACCESS_GOVERNANCE.md` — Point-in-time methodology, survivorship bias, licensing, data governance

### 2.5 Knowledge graph (34_KNOWLEDGE_GRAPH)

- `00_MASTER_KNOWLEDGE_GRAPH.md` — Entity types (models, instruments, regulations, datasets), relationship types, mermaid diagrams
- `01_MODEL_INSTRUMENT_REGULATION_MATRIX.md` — Model-instrument-regulation matrices in YAML format for programmatic access

### 2.6 Worked examples (35_WORKED_EXAMPLES)

- `00_INDEX.md` — Index of all 18 examples with difficulty ratings and prerequisites
- `01_OPTION_PRICING_EXAMPLES.md` — 6 examples: BS call/put, dividends, implied vol, Black-76, Heston, put-call parity
- `02_VAR_ES_EXAMPLES.md` — 6 examples: parametric VaR, historical VaR, FHS, expected shortfall, Monte Carlo, Kupiec test
- `03_FIXED_INCOME_EXAMPLES.md` — 6 examples: duration/convexity, curve bootstrap, forward rates, interest rate swap, key rate duration
- `04_PORTFOLIO_OPTIMIZATION_EXAMPLES.md` — 6 examples: MVO, minimum variance, Black-Litterman, risk parity, Kelly criterion, volatility targeting
- `05_ECONOMETRICS_GARCH_PAIRS_EXAMPLES.md` — 6 examples: GARCH forecast, EGARCH, OU pairs trading, ADF test, AR(1), EWMA
- `06_CREDIT_EXECUTION_MISC_EXAMPLES.md` — 6 examples: CDS triangle, CDS bootstrap, Almgren-Chriss, variance swap, covered interest parity, Sharpe ratio

### 2.7 Case studies (36_CASE_STUDIES)

- `00_INDEX.md` — Index of all case studies with themes and difficulty
- `01_MARKET_CRASHES_CRISES.md` — 1987 crash, LTCM, 2008 crisis, Flash Crash, COVID crash, Archegos
- `02_REGULATORY_CHANGES.md` — Glass-Steagall repeal, Dodd-Frank, MiFID II, Basel III/IV, Volcker Rule
- `03_QUANT_FIRM_FAILURES.md` — LTCM, Knight Capital, UBS, JPMorgan London Whale, Barings Bank
- `04_SUCCESSFUL_QUANT_STRATEGIES.md` — Renaissance Medallion, Two Sigma, AQR, Man Group, Winton
- `05_INNOVATION_DISRUPTION.md` — HFT rise, ETF growth, crypto adoption, AI/ML in finance, decentralized finance

### 2.8 Academic literature (37_ACADEMIC_LITERATURE)

- `00_INDEX.md` — Index of all papers with themes and impact ratings
- `01_CLASSIC_PAPERS.md` — 30 foundational papers: Markowitz (1952), Sharpe (1964), Black-Scholes (1973), Merton (1973), Fama-French (1993), etc.
- `02_MODERN_PAPERS.md` — 30 recent papers (2010–2025): deep hedging, rough volatility, conformal prediction, transformer models, etc.
- `03_NOBEL_PRIZES.md` — All Nobel Prize winners in economics/finance with contributions
- `04_KEY_REVIEW_ARTICLES.md` — 20 comprehensive review articles synthesizing research areas

### 2.9 Regulatory documents (38_REGULATORY_DOCUMENTS)

- `00_INDEX.md` — Index of all regulatory frameworks with jurisdictions
- `01_US_REGULATIONS.md` — Dodd-Frank, Sarbanes-Oxley, SEC rules, CFTC regulations, Basel implementation
- `02_EU_REGULATIONS.md` — MiFID II, EMIR, CRR/CRD, Solvency II, GDPR (financial data), PSD2
- `03_GLOBAL_STANDARDS.md` — Basel III/IV, IOSCO principles, FSB recommendations, CPMI-IOSCO PFMI
- `04_JURISDICTION_COMPARISON.md` — Comparison of regulatory frameworks across US, EU, UK, Asia-Pacific

### 2.10 Implementation code (39_IMPLEMENTATION_CODE)

- `00_MASTER_CODE_LIBRARY.md` — Index of all code examples with categories and difficulty
- `01_CREDIT_EXECUTION_ADVANCED.md` — Advanced credit and execution code examples

### 2.11 Comparative analysis (40_COMPARATIVE_ANALYSIS)

- `00_INDEX.md` — Index of all comparisons
- `01_MODEL_COMPARISONS.md` — Black-Scholes vs Heston vs local vol, VaR methods, GARCH variants, etc.
- `02_TOOL_COMPARISONS.md` — Python vs R vs MATLAB, pandas vs polars, backtesting frameworks, etc.
- `03_REGULATORY_COMPARISONS.md` — US vs EU vs UK regulations, Basel vs Solvency, etc.
- `04_STRATEGY_COMPARISONS.md` — Momentum vs value vs carry, long-only vs long-short, etc.

### 2.12 Quality audits (41_QUALITY_AUDITS)

- `00_AUDIT_FRAMEWORK.md` — Overall audit methodology
- `01_KNOWN_GAPS_CONSOLIDATION.md` — Consolidated list of known gaps and issues

### 2.13 Progress registry (42_PROGRESS_REGISTRY)

- `PROGRESS_REGISTRY.md` — Tracking of corpus development progress, completed items, planned items

### 2.14 Version history (43_VERSION_HISTORY)

- `CHANGELOG.md` — High-level changelog
- `VERSION_0_1_0.md` — This document (detailed v0.1.0 release notes)

## 3. Content divisions delivered (02–31)

### Mathematical foundations (02–03)

- `02_MATHEMATICAL_FOUNDATIONS/` — Measure theory, probability, stochastic processes, martingales, Ito calculus
- `03_STOCHASTIC_FINANCE/` — Brownian motion, geometric Brownian motion, jump processes, Lévy processes, stochastic volatility

### Financial economics and instruments (04–05)

- `04_FINANCIAL_ECONOMICS/` — Asset pricing theory, efficient markets, behavioral finance, market microstructure theory
- `05_DERIVATIVES_PRICING/` — Option pricing models, term structure models, credit derivatives pricing

### Volatility and fixed income (06–08)

- `06_VOLATILITY_MODELING/` — GARCH family, stochastic volatility, implied volatility surfaces, realized volatility
- `07_FIXED_INCOME/` — Bond pricing, yield curves, interest rate derivatives, mortgage-backed securities
- `08_CREDIT_RISK/` — Credit risk models, CDS pricing, credit portfolios, counterparty risk

### Risk management and portfolio theory (10–12)

- `10_RISK_MANAGEMENT/` — VaR, expected shortfall, stress testing, risk aggregation, model risk
- `11_PORTFOLIO_THEORY/` — Modern portfolio theory, factor models, risk parity, Black-Litterman, Kelly criterion
- `12_QUANTITATIVE_TRADING/` — Statistical arbitrage, pairs trading, momentum, mean reversion, market making

### Trading and microstructure (13–14)

- `13_MARKET_MICROSTRUCTURE/` — Order book dynamics, market making, execution algorithms, high-frequency trading
- `14_TIME_SERIES_ECONOMETRICS/` — Stationarity, cointegration, GARCH, state-space models, regime switching

### Machine learning and statistics (15–17)

- `15_MACHINE_LEARNING_FINANCE/` — Supervised learning, unsupervised learning, deep learning, reinforcement learning
- `16_STATISTICAL_RESEARCH/` — Hypothesis testing, Bayesian methods, time series analysis, spatial statistics
- `17_NUMERICAL_METHODS/` — Optimization, Monte Carlo, finite differences, PDE solvers, numerical linear algebra

### Data and software engineering (18–20)

- `18_DATA_ENGINEERING/` — Data pipelines, ETL, data quality, data governance, big data
- `19_SOFTWARE_ENGINEERING/` — Software architecture, API design, testing, deployment, DevOps
- `20_RESEARCH_INFRASTRUCTURE/` — Research platforms, backtesting frameworks, experiment management, reproducibility

### International finance and commodities (21–24)

- `21_INTERNATIONAL_FINANCE/` — Exchange rates, international asset pricing, currency hedging, global portfolios
- `22_COMMODITIES_ENERGY/` — Commodity pricing, energy markets, agricultural markets, metals
- `23_DIGITAL_ASSETS_DEFI/` — Cryptocurrency, blockchain, DeFi, NFTs, digital finance
- `24_STRUCTURED_FINANCE/` — CDOs, CLOs, securitization, structured notes, exotic derivatives

### Regulation and institutions (25–27)

- `25_REGULATION_GOVERNANCE/` — Financial regulation, compliance, risk governance, regulatory capital
- `26_FINANCIAL_INSTITUTIONS/` — Banks, insurance companies, hedge funds, asset managers, exchanges
- `27_MACRO_FINANCE/` — Macroeconomic models, monetary policy, fiscal policy, business cycles

### Advanced research and professional practice (28–31)

- `28_ADVANCED_RESEARCH/` — Frontier research topics, open problems, research methodology
- `29_PROFESSIONAL_PRACTICE/` — Career development, certifications, industry practices, networking
- `30_INTEGRATED_APPLICATIONS/` — End-to-end case studies, capstone projects, integrated examples
- `31_INTEGRATED_APPLICATIONS/` — Additional integrated applications (note: 30 and 31 may have overlap)

## 4. Known limitations of v0.1.0

- **Incomplete coverage:** many divisions have only foundational content; advanced topics are thin
- **Limited code examples:** implementation code division has only 2 files; needs expansion
- **Quality audits:** only 2 audit files; needs comprehensive audit framework
- **No version history:** only high-level changelog; needs detailed release notes
- **Cross-references:** many documents lack "See also" sections
- **Currency:** some content may be outdated (pre-2025 research, older regulations)

## 5. Migration path to v0.2.0

Version 0.2.0 addresses v0.1.0 limitations by:
- Expanding implementation code (39_IMPLEMENTATION_CODE) with 12 new files covering all major topics
- Adding comprehensive quality audit framework (41_QUALITY_AUDITS) with 7 new files
- Adding detailed version history (43_VERSION_HISTORY) with 5 new files
- Filling content gaps identified in `41_QUALITY_AUDITS/01_KNOWN_GAPS_CONSOLIDATION.md`
- Updating outdated content identified in freshness review

## 6. References

- Internal: `43_VERSION_HISTORY/CHANGELOG.md` (high-level changelog)
- Internal: `41_QUALITY_AUDITS/01_KNOWN_GAPS_CONSOLIDATION.md` (known gaps)
- Internal: `00_MASTER_INDEX/MASTER_INDEX.md` (corpus overview)
