---
title: "Cross-Reference Index — Concept to Division"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/00_MASTER_INDEX/CROSS_REFERENCE_INDEX.md
document_type: index
last_reviewed: 2026-11-30
purpose: "answer \"where does the corpus cover concept X?\" without a full-text search. Each row maps a concept cluster to its *primary* division and *secondary* locations. Update whenever a file introduces a concept that lives outside its home division."
---
# Cross-Reference Index — Concept to Division

**RQFI Corpus — Master Index Supplement**
**Purpose:** answer "where does the corpus cover concept X?" without a full-text search. Each row maps a concept cluster to its *primary* division and *secondary* locations. Update whenever a file introduces a concept that lives outside its home division.

---

## 1. Pricing & Instruments

| Concept | Primary | Secondary |
|---|---|---|
| No-arbitrage / fundamental theorem | 04_FINANCIAL_ECONOMICS | 05_DERIVATIVES_PRICING, 32_REGISTRY §01 |
| Black–Scholes / risk-neutral valuation | 05_DERIVATIVES_PRICING | 02 (PDEs), 32_REGISTRY §01 |
| Exotic payoffs (barrier, Asian, lookback, digital) | 05_DERIVATIVES_PRICING | 06 (vol dynamics), 35_EXAMPLES §01 |
| Variance swaps / volatility derivatives | 05_DERIVATIVES_PRICING | 06_VOLATILITY_MODELING, 12_QT §28/§42/§64 |
| Bond math, duration, convexity | 07_FIXED_INCOME | 11_PORTFOLIO (FI factors), 32_REGISTRY §02 |
| Yield-curve bootstrapping | 07_FIXED_INCOME | 27_MACRO_FINANCE §07 |
| CDS / credit derivatives | 05_DERIVATIVES_PRICING §11–12 | 08_CREDIT_RISK, 09_XVA, 32_REGISTRY §03 |
| Securitization / tranches / waterfalls | 24_STRUCTURED_FINANCE | 08_CREDIT_RISK §07, 05 §12 |
| Equity/fund/insurance instrument specs | 04_FINANCIAL_INSTRUMENTS | 05 §04 catalog, 26 §07 |
| Inflation-linked products / breakevens | 07_FIXED_INCOME §07 | 27_MACRO_FINANCE, 12_QT §32/§55/§65 |
| Digital-asset instruments / stablecoins | 23_DIGITAL_ASSETS_DEFI | 04 §17, 26 §12 |

## 2. Risk

| Concept | Primary | Secondary |
|---|---|---|
| VaR / Expected Shortfall | 10_RISK_MANAGEMENT §01–02 | 35_EXAMPLES §02, 32_REGISTRY §05, 12_QT §33 |
| Stress testing / reverse stress | 10_RISK_MANAGEMENT §03 | 25_REGULATION §12, 30 §04/§14 |
| Model risk / validation | 10 §08, §24 | 25 §12, 05 §20, 28 §23 |
| FRTB / market-risk capital | 10 §06 | 25 §02, 38_REGULATORY §01 |
| CCR exposure / EE / PFE | 09_XVA §01–05 | 10 §11/§28, 13_MICROSTRUCTURE §25 |
| CVA/DVA/FVA/MVA/KVA | 09_XVA §02–14 | 08 §09/§11, 25 §05/§12 |
| SIMM / initial margin | 09_XVA §07 | 10 §28, 38 §03 |
| Wrong-way risk | 09 §08, 08 §08/§11 | 10 §11 |
| Liquidity risk / LRM | 10 §07, §21 | 13 §15/§23, 12 §08 |
| Operational risk / LDA | 10 §05 | 25 §12, 26 §14 |
| Insurance / ILS risk | 10 §17/§25 | 26 §07, 30 §17 |

## 3. Markets & Strategies

| Concept | Primary | Secondary |
|---|---|---|
| Factor models / factor investing | 04 §05, 11 §03/§35/§37 | 12 §01, 14 §18 |
| Mean-variance / Black–Litterman | 11 §01–02 | 04 §02 CAPM |
| Risk parity / all-weather | 11 §04/§34 | 30 §05, 12 §26 |
| Statistical arbitrage / pairs | 12 §02/§16 | 14 §05 cointegration, 35 §05 |
| Momentum / trend following | 12 §03/§17 | 14, 21 §09 carry |
| Optimal execution / TCA | 12 §05/§20, 13 §17–18 | 19_SWENG, 30 §01 |
| Market making / Avellaneda–Stoikov | 12 §04, 13 §06/§19 | 28 §10/§21 RL versions |
| HFT / latency | 12 §13/§67, 13 §09–10 | 19_SWENG §02/§11/§17 |
| Order-book / LOB dynamics | 13 §02–03 | 12 §06, 28 §30 |
| Kyle / Glosten–Milgrom | 13 §04–05 | 04 §14–15 noise traders |
| Market manipulation / market design | 13 §20/§25 | 28 §09, 25 §08 |
| ETF/index arbitrage | 12 §22/§39 | 30 §02, 13 §21 |
| Crypto quant strategies | 12 §09/§66 | 23 §16, 33 §03 |

## 4. Econometrics & ML

| Concept | Primary | Secondary |
|---|---|---|
| ARIMA/ARMA, unit roots | 14 §01/§03 | 15 §23 ML-TS |
| GARCH family / volatility forecasting | 14 §11, 06 §03/§07 | 10 §14 |
| Cointegration / VECM | 14 §05–06 | 12 §02, 35 §05 |
| State-space / Kalman | 14 §08 | 16 §18, 27 §02 DSGE |
| Realized volatility / HF econometrics | 14 §17, 13 §14 | 06 §10 |
| EVT / extreme tails | 14 §19, 16 §14 | 10 §09, 35 §02 |
| Causal inference (DID/IV/RDD/SC) | 16 §12 | 28 §07/§27, 25 §14 |
| Bayesian methods / MCMC / HMC | 16 §03–07 | 11 §02 BL, 28 §26 |
| Gaussian processes | 16 §08 | 06 §02 vol surfaces |
| Regularization / GLM / quantile | 15 §04–05 | 14, 16 §13 |
| Tree ensembles / boosting | 15 §06 | 15 §17 tuning |
| Deep learning / transformers for TS | 15 §07–08, 28 §18 | 14 §23 |
| RL for trading/making | 15 §09–10, 28 §10/§21/§25 | 12 §04, §33 |
| NLP / LLM / RAG in finance | 15 §11, 28 §11/§22 | 16 §16 text |
| Conformal prediction / UQ | 15 §14, 28 §15 | 10 §24 model risk |
| Leakage / purged CV / backtest integrity | 15 §03/§16/§18 | 12 §07, 16 §09 |
| GNNs / graph methods | 15 §12, 28 §16 | 08 §06 copulas, 10 §09 |

## 5. Macro & International

| Concept | Primary | Secondary |
|---|---|---|
| Interest parity / PPP / regimes | 21 §01/§02/§11/§17 | 27 §11 |
| Carry trade / EM currency | 21 §09/§16 | 12 §18 |
| Currency crises / sudden stops | 21 §05/§16 | 36_CASES (CHF depeg, yen unwind) |
| DSGE / business cycles | 27 §01–02 | 14 §07 VAR/SVAR |
| Taylor rules / monetary transmission | 27 §03–04 | 27 §12 ZLB/QE |
| Term premium / yield-curve macro | 27 §07 | 07 §02 bootstrapping |
| Financial accelerator / credit cycles | 27 §08 | 08, 10 §27 |
| Global imbalances / savings glut | 27 §10/§16 | 21 §13 |
| Climate/carbon markets | 22 §12/§19 | 25 §11 macroprudential |

## 6. Regulation & Institutions

| Concept | Primary | Secondary |
|---|---|---|
| Basel III/IV capital | 25 §02, 38 §01 | 10 §06/§28, 08 §09, 09 §09 |
| Solvency II | 25 §03 | 10 §25, 26 §07 |
| MiFID II / EMIR / Dodd–Frank | 25 §04–05, 38 §02–03 | 13 §25 market design |
| Volcker / ring-fencing / resolution | 25 §06–07 | 26 §02 |
| AML/KYC / beneficial ownership | 25 §10 | 26 §12 |
| Macroprudential / FSB | 25 §11 | 27 §13, 10 §12/§27 |
| Bank business models / money creation | 26 §02–04 | 27 §17 CBDC |
| Asset management / pensions / insurance institutions | 26 §06–08 | 11 §18/§22/§24, 10 §25 |
| Shadow banking / NBFI / MMF | 26 §11 | 10 §12 systemic, 24 §12 |
| Fintech / stablecoin regulation | 26 §09–10/§12, 23 §18 | 25 §15 geography |

## 7. Infrastructure Concepts

| Concept | Primary | Secondary |
|---|---|---|
| Equations/models registry | 32_REGISTRY | all divisions |
| Datasets catalog | 33_DATASETS | 18_DATA_ENG |
| Knowledge graph | 34_KNOWLEDGE_GRAPH | this index |
| Worked examples | 35_WORKED_EXAMPLES | 32_REGISTRY |
| Case studies (crises) | 36_CASE_STUDIES | 10 §03, 27, 23 §15 |
| Literature/bibliography | 37_ACADEMIC_LITERATURE | all divisions' citations |
| Regulatory texts | 38_REGULATORY_DOCUMENTS | 25 |
| Implementation code | 39_IMPLEMENTATION_CODE | 19_SWENG, 17_NUMMETH |
| Model comparisons | 40_COMPARATIVE_ANALYSIS | 05 §20, 06 |
| Quality audits / gap tracking | 41_QUALITY_AUDITS | GAP_ANALYSIS, this index |

## 8. Usage Rule

When a reader asks "where is X covered?", consult this index first; when a writer adds coverage of X outside its primary division, add a secondary row here *in the same commit*. The index is intentionally shallow — it maps concepts to divisions, not files; file-level lookup is the division overview's job.
