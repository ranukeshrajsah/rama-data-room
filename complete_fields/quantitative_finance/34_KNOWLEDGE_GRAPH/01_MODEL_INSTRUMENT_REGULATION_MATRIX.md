---
title: "Knowledge Graph — Models, Instruments, Regulations, and Data"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/34_KNOWLEDGE_GRAPH/01_MODEL_INSTRUMENT_REGULATION_MATRIX.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Cross-domain relationship matrices: which models apply to which instruments, which regulations govern which models, and which datasets support which analyses."
---
# Knowledge Graph — Models, Instruments, Regulations, and Data

**Status:** Deep
**Scope:** Cross-domain relationship matrices: which models apply to which instruments, which regulations govern which models, and which datasets support which analyses.

---

## 1. Model–Instrument Matrix

| Model | Equities | Bonds | FX | Commodities | Crypto | Credit | Volatility |
|-------|----------|-------|----|-------------|--------|--------|------------|
| Black–Scholes | ✅ | | ✅ | ✅ | | | |
| Heston | ✅ | | ✅ | | | | ✅ |
| Merton JD | ✅ | | | | | | ✅ |
| Local Vol | ✅ | | ✅ | | | | ✅ |
| SABR | | ✅ | ✅ | | | | |
| Vasicek | | ✅ | | | | | |
| CIR | | ✅ | | | | | |
| Hull–White | | ✅ | | | | | |
| LMM | | ✅ | | | | | |
| Merton Credit | | | | | | ✅ | |
| Reduced-Form | | | | | | ✅ | |
| Gaussian Copula | | | | | | ✅ | |
| GARCH | ✅ | | ✅ | ✅ | ✅ | | ✅ |
| Markowitz | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | |
| Black–Litterman | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | |
| Kelly | ✅ | ✅ | ✅ | ✅ | ✅ | | |
| Almgren–Chriss | ✅ | ✅ | ✅ | ✅ | ✅ | | |
| Avellaneda–Stoikov | ✅ | | ✅ | | ✅ | | |
| CAPM | ✅ | | | | | | |
| Fama–French | ✅ | | | | | | |
| CCAPM | ✅ | | | | | | |
| ICAPM | ✅ | | | | | | |

**Legend:** ✅ = primary use; blank = not applicable or rarely used.

---


## 2. Model–Regulation Matrix

| Model/Method | Basel III | FRTB | MiFID II | EMIR | MAR | Dodd-Frank | SR 11-7 |
|--------------|-----------|------|----------|------|-----|-----------|---------|
| VaR | ✅ | ❌ (replaced by ES) | | | | | ✅ |
| Expected Shortfall | | ✅ | | | | | ✅ |
| Internal Models | ✅ | ✅ | | | | | ✅ |
| Standardized Approach | ✅ | ✅ | | | | | |
| Credit Models (IRB) | ✅ | | | | | | ✅ |
| CVA Capital | ✅ | | | | | | ✅ |
| Market Risk Capital | ✅ | ✅ | | | | | |
| Liquidity Models | ✅ (LCR, NSFR) | | | | | | |
| Stress Testing | ✅ | | | | | ✅ | ✅ |
| Best Execution | | | ✅ | | | | |
| Transaction Reporting | | | ✅ | ✅ | | | |
| Clearing | | | | ✅ | | ✅ | |
| Market Abuse Detection | | | | | ✅ | | |
| Trade Surveillance | | | ✅ | | ✅ | | |
| Model Validation | | | | | | | ✅ |
| Research Unbundling | | | ✅ | | | | |

**Legend:** ✅ = directly governed/required; ❌ = replaced/superseded.

---

## 3. Dataset–Analysis Matrix

| Dataset | Factor Research | Volatility | Credit Risk | Macro | Microstructure | Backtesting |
|---------|-----------------|------------|-------------|-------|----------------|-------------|
| CRSP | ✅ | | | | | ✅ |
| Compustat | ✅ | | | | | ✅ |
| TAQ | | | | | ✅ | |
| OptionMetrics | | ✅ | | | | ✅ |
| TRACE | | | ✅ | | | |
| Bloomberg | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Refinitiv | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FRED | | | | ✅ | | ✅ |
| BIS | | | | ✅ | | ✅ |
| IMF | | | | ✅ | | ✅ |
| World Bank | | | | ✅ | | |
| SEC EDGAR | ✅ | | | | | ✅ |
| WRDS | ✅ | ✅ | ✅ | | ✅ | ✅ |
| Kaggle | ✅ | | | | | ✅ |
| Yahoo Finance | ✅ | | | | | ✅ |
| CoinGecko | ✅ | ✅ | | | | ✅ |
| Binance | ✅ | ✅ | | | ✅ | ✅ |
| Glassnode | ✅ | | | | | ✅ |
| Dune Analytics | ✅ | | | | | |
| DeFiLlama | ✅ | | | | | |
| Satellite | ✅ | | | | | |
| Credit Card | ✅ | | | | | |
| News Sentiment | ✅ | | | | | ✅ |

---

## 4. Concept–Model–Division Traces

### 4.1 Volatility Risk Premium

```mermaid
graph LR
    A[Volatility Risk Premium] --> B[Implied Vol]
    A --> C[Realized Vol]
    B --> D[Option Prices]
    C --> E[GARCH]
    D --> F[Heston]
    E --> G[HAR-RV]
    F --> H[Variance Risk Premium]
    G --> I[Volatility Forecasting]
    H --> J[Variance Swaps]
```

**Trace:** `06_VOLATILITY_MODELING/` → `32_EQUATIONS_MODELS_REGISTRY/04_VOLATILITY_MODELS.md` → `35_WORKED_EXAMPLES/` (GARCH forecast) → `36_CASE_STUDIES/` (Volmageddon 2018).

### 4.2 Credit Spread Determinants

```mermaid
graph LR
    A[Credit Spread] --> B[Default Probability]
    A --> C[Loss Given Default]
    A --> D[Risk-Free Rate]
    A --> E[Liquidity Premium]
    B --> F[Structural Models]
    B --> G[Reduced-Form]
    F --> H[Merton]
    G --> I[Jarrow-Turnbull]
    A --> J[CDS Spread]
    J --> K[Credit Triangle]
```

**Trace:** `08_CREDIT_RISK/` → `32_EQUATIONS_MODELS_REGISTRY/03_CREDIT_RISK_MODELS.md` → `35_WORKED_EXAMPLES/` (CDS spread) → `36_CASE_STUDIES/` (2008 crisis, LTCM).

### 4.3 Market Microstructure and Execution

```mermaid
graph LR
    A[Market Microstructure] --> B[Order Book]
    A --> C[Price Discovery]
    A --> D[Liquidity]
    B --> E[Kyle Model]
    B --> F[Glosten-Milgrom]
    C --> G[Hasbrouck]
    D --> H[Almgren-Chriss]
    D --> I[Obizhaeva-Wang]
    D --> J[Avellaneda-Stoikov]
    A --> K[High-Frequency Trading]
```

**Trace:** `13_MARKET_MICROSTRUCTURE/` → `32_EQUATIONS_MODELS_REGISTRY/06_TRADING_MICROSTRUCTURE_MODELS.md` → `35_WORKED_EXAMPLES/` (pairs trading backtest) → `36_CASE_STUDIES/` (Flash Crash 2010).

### 4.4 Term Structure Modeling

```mermaid
graph LR
    A[Term Structure] --> B[Yield Curve]
    A --> C[Forward Rates]
    B --> D[Spot Rates]
    C --> E[Forward Curve]
    A --> F[Short Rate Models]
    A --> G[Market Models]
    F --> H[Vasicek]
    F --> I[CIR]
    F --> J[Hull-White]
    G --> K[LMM]
    G --> L[Cheyette]
    A --> M[Convexity]
    M --> N[Duration]
    M --> O[Yield Curve Strategies]
```

**Trace:** `07_FIXED_INCOME/` → `32_EQUATIONS_MODELS_REGISTRY/02_INTEREST_RATE_MODELS.md` → `35_WORKED_EXAMPLES/` (duration/convexity) → `36_CASE_STUDIES/` (Taper Tantrum 2013).

### 4.5 Systematic Trading Strategies

```mermaid
graph LR
    A[Systematic Trading] --> B[Factor Investing]
    A --> C[Statistical Arbitrage]
    A --> D[Trend Following]
    A --> E[Carry]
    A --> F[Value]
    B --> G[Fama-French]
    B --> H[Quality]
    C --> I[Pairs Trading]
    C --> J[Residual Reversal]
    D --> K[Time-Series Momentum]
    E --> L[FX Carry]
    E --> M[Commodity Carry]
    F --> N[Value Factor]
```

**Trace:** `12_QUANTITATIVE_TRADING/` → `32_EQUATIONS_MODELS_REGISTRY/06_TRADING_MICROSTRUCTURE_MODELS.md` → `35_WORKED_EXAMPLES/` (pairs trading) → `36_CASE_STUDIES/` (Yen Carry 2024).

### 4.6 Portfolio Construction

```mermaid
graph LR
    A[Portfolio Construction] --> B[Mean-Variance]
    A --> C[Risk Parity]
    A --> D[Black-Litterman]
    A --> E[Factor Models]
    B --> F[Markowitz]
    C --> G[Equal Risk Contribution]
    D --> H[Views-Based]
    E --> I[CAPM]
    E --> J[Fama-French]
    A --> K[Kelly Criterion]
    K --> L[Optimal Growth]
    A --> M[Transaction Costs]
    M --> N[Almgren-Chriss]
```

**Trace:** `11_PORTFOLIO_THEORY/` → `32_EQUATIONS_MODELS_REGISTRY/05_RISK_MEASURES_PORTFOLIO_MODELS.md` → `35_WORKED_EXAMPLES/` (portfolio optimization) → `36_CASE_STUDIES/` (Archegos 2021).

### 4.7 Regulatory Impact on Models

```mermaid
graph LR
    A[Regulation] --> B[Basel III]
    A --> C[FRTB]
    A --> D[MiFID II]
    A --> E[EMIR]
    A --> F[Dodd-Frank]
    B --> G[Capital Requirements]
    B --> H[Liquidity Coverage]
    C --> I[Expected Shortfall]
    C --> J[Standardized Approach]
    D --> K[Best Execution]
    D --> L[Research Unbundling]
    E --> M[Clearing]
    E --> N[Reporting]
    F --> O[Swap Reporting]
    F --> P[Volcker Rule]
```

**Trace:** `25_REGULATION_GOVERNANCE/` → `38_REGULATORY_DOCUMENTS/` → `40_COMPARATIVE_ANALYSIS/` → `41_QUALITY_AUDITS/`.

---

## 5. Machine-Readable Graph (YAML)

```yaml
# knowledge_graph.yaml
entities:
  - id: black_scholes
    type: model
    name: Black-Scholes-Merton
    division: 05_DERIVATIVES_PRICING
    registry: 32_EQUATIONS_MODELS_REGISTRY/01_OPTION_PRICING_MODELS.md
    instruments: [equity_option, index_option, fx_option]
    assumptions: [constant_vol, continuous_trading, lognormal, frictionless]
    limitations: [no_smile, european_only, constant_rates]
    references: [Black_Scholes_1973, Merton_1973]

  - id: heston
    type: model
    name: Heston Stochastic Volatility
    division: 06_VOLATILITY_MODELING
    registry: 32_EQUATIONS_MODELS_REGISTRY/01_OPTION_PRICING_MODELS.md
    instruments: [equity_option, index_option, fx_option]
    assumptions: [cir_variance, correlation, mean_reversion]
    limitations: [calibration_instability, smile_dynamics]
    references: [Heston_1993]

  - id: var
    type: risk_measure
    name: Value at Risk
    division: 10_RISK_MANAGEMENT
    registry: 32_EQUATIONS_MODELS_REGISTRY/05_RISK_MEASURES_PORTFOLIO_MODELS.md
    instruments: [all]
    regulations: [basel_iii, frtb_replaced_by_es]
    limitations: [not_subadditive, tail_ignorance]
    references: [Jorion_2007, McNeil_2015]

  - id: crsp
    type: dataset
    name: CRSP
    division: 18_DATA_ENGINEERING
    catalog: 33_FINANCIAL_DATASETS/01_EQUITY_FUNDAMENTALS_DATASETS.md
    coverage: [us_equities, daily, 1926_present]
    cost: academic
    access: wrds
    use_cases: [factor_research, event_studies, long_run_returns]

relationships:
  - from: black_scholes
    to: option_pricing
    type: implements
  - from: heston
    to: volatility_smile
    type: models
  - from: var
    to: basel_iii
    type: regulated_by
  - from: crsp
    to: factor_research
    type: supports
```

---

## 6. Graph Navigation Guide

### 6.1 By Research Question

- **"How do I price an option?"** → `32_EQUATIONS_MODELS_REGISTRY/01_OPTION_PRICING_MODELS.md` → `05_DERIVATIVES_PRICING/` → `06_VOLATILITY_MODELING/`
- **"How do I measure risk?"** → `32_EQUATIONS_MODELS_REGISTRY/05_RISK_MEASURES_PORTFOLIO_MODELS.md` → `10_RISK_MANAGEMENT/` → `40_COMPARATIVE_ANALYSIS/01_RISK_MEASURES_COMPARISON.md`
- **"How do I build a portfolio?"** → `32_EQUATIONS_MODELS_REGISTRY/05_RISK_MEASURES_PORTFOLIO_MODELS.md` → `11_PORTFOLIO_THEORY/` → `35_WORKED_EXAMPLES/04_PORTFOLIO_EXAMPLES.md`
- **"How do I trade systematically?"** → `32_EQUATIONS_MODELS_REGISTRY/06_TRADING_MICROSTRUCTURE_MODELS.md` → `12_QUANTITATIVE_TRADING/` → `13_MARKET_MICROSTRUCTURE/` → `35_WORKED_EXAMPLES/07_PAIRS_TRADING_BACKTEST.md`
- **"What data do I need?"** → `33_FINANCIAL_DATASETS/` → `18_DATA_ENGINEERING/` → `19_DATA_ENGINEERING/`
- **"What regulations apply?"** → `38_REGULATORY_DOCUMENTS/` → `25_REGULATION_GOVERNANCE/` → `26_REGULATION_GOVERNANCE/`

### 6.2 By Career Path

- **Quantitative Researcher:** `02_MATHEMATICAL_FOUNDATIONS/` → `03_STOCHASTIC_FINANCE/` → `05_DERIVATIVES_PRICING/` → `06_VOLATILITY_MODELING/` → `28_ADVANCED_RESEARCH/`
- **Risk Manager:** `10_RISK_MANAGEMENT/` → `08_CREDIT_RISK/` → `09_COUNTERPARTY_RISK_XVA/` → `25_REGULATION_GOVERNANCE/` → `38_REGULATORY_DOCUMENTS/`
- **Portfolio Manager:** `11_PORTFOLIO_THEORY/` → `12_QUANTITATIVE_TRADING/` → `04_FINANCIAL_ECONOMICS/` → `16_MACHINE_LEARNING_FINANCE/`
- **Data Scientist:** `14_TIME_SERIES_ECONOMETRICS/` → `15_MACHINE_LEARNING_FINANCE/` → `16_STATISTICAL_RESEARCH/` → `18_DATA_ENGINEERING/` → `19_DATA_ENGINEERING/`
- **Software Engineer:** `17_NUMERICAL_METHODS/` → `18_NUMERICAL_METHODS/` → `19_SOFTWARE_ENGINEERING/` → `20_SOFTWARE_ENGINEERING/` → `20_RESEARCH_INFRASTRUCTURE/`
- **Trader:** `12_QUANTITATIVE_TRADING/` → `13_MARKET_MICROSTRUCTURE/` → `14_TIME_SERIES_ECONOMETRICS/` → `15_MACHINE_LEARNING_FINANCE/`

---

## 7. Maintenance

- **Update trigger:** New model, instrument, dataset, or regulation added.
- **Validation:** Check matrix completeness; verify relationships; update mermaid diagrams.
- **Version control:** Git commits with descriptive messages; changelog in `43_VERSION_HISTORY/`.
