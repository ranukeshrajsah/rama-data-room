---
title: "Model Dependency & Regulation Graphs"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/34_KNOWLEDGE_GRAPH/03_MODEL_DEPENDENCY_AND_REGULATION_GRAPHS.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Two specialized graph layers: (1) the model dependency DAG — which pricing/financial models build on which; (2) the regulation-to-model impact graph — how regulations constrain or mandate model choices."
---
# Model Dependency & Regulation Graphs

**Status:** Deep (first pass)
**Scope:** Two specialized graph layers: (1) the model dependency DAG — which pricing/financial models build on which; (2) the regulation-to-model impact graph — how regulations constrain or mandate model choices.

---

## 1. Model Dependency Graph

### 1.1 Overview

Financial models form a DAG (directed acyclic graph) of dependencies: advanced models reduce to simpler ones under parameter limits, and complex models compose simpler ones as components. Understanding these dependencies is essential for:

- **Model validation**: you can't validate Heston without validating Black–Scholes (its limiting case).
- **Model risk management**: model changes propagate through dependents.
- **Curriculum design**: prerequisite chains for learning.
- **Code reuse**: a library implementing Black–Scholes can be reused by Heston's limiting case.

### 1.2 Core Dependency DAG

```mermaid
graph TD
    GBM[Geometric Brownian Motion] --> BS[Black-Scholes-Merton]
    BS --> Heston[Heston Stochastic Vol]
    BS --> LocalVol[Local Volatility Dupire]
    BS --> JumpDiff[Jump-Diffusion Merton]
    BS --> SABR[SABR]
    Heston --> RoughVol[Rough Volatility]
    Heston --> SVJ[Stochastic Vol + Jumps]
    LocalVol --> SLV[Stochastic-Local Vol]
    JumpDiff --> VarianceGamma[Variance Gamma]
    BS --> AmericanOpt[American Options]
    AmericanOpt --> Binomial[Binomial Tree]
    AmericanOpt --> FD[Finite Difference]
    BS --> MC[Monte Carlo Pricing]
    MC --> LSM[Longstaff-Schwartz]
    BS --> Fourier[Fourier Methods]
    Fourier --> COS[Fourier-Cosine]
    BS --> Bachelier[Bachelier Normal Model]
    BS --> HullWhite[Hull-White Short Rate]
    HullWhite --> HJM[Heath-Jarrow-Morton]
    HJM --> LIBORMarket[LMM/BGM]
    BS --> Vasicek[Vasicek Short Rate]
    Vasicek --> CIR[Cox-Ingersoll-Ross]
    CIR --> HullWhite
    BS --> MertonCredit[Merton Credit Model]
    BS --> Structural[Structural Credit Models]
    BS --> ReducedForm[Reduced-Form Credit Models]
    ReducedForm --> CDSPr[CDS Pricing]
    BS --> Black76[Black-76 Futures Options]
    BS --> GarmanKohlhagen[Garman-Kohlhagen FX]
```

### 1.3 Key Dependency Relationships

| Model | Depends On | Limiting Case | Extended By |
|-------|-----------|---------------|-------------|
| Black–Scholes | GBM, Itô calculus | — | Heston, SABR, Local Vol, Jump models |
| Heston | Black–Scholes | BS as $\xi \to 0$ | Rough vol, SVJ |
| SABR | Black–Scholes | BS as $\alpha,\beta$ fixed | SABR-LIBOR, shifted SABR |
| Local Vol (Dupire) | Black–Scholes | — | SLV, particle methods |
| Hull–White | Vasicek/CIR short rate | Vasicek as mean-reversion → const | Multi-factor HW, quasi-Gaussian |
| HJM | Short-rate models | Generalization | LIBOR Market Model |
| LSM | Monte Carlo, regression | — | Dual methods, policy iteration |
| Fourier-COS | Characteristic function, COS method | Carr–Madan | Lewis formula, Lewis-Lipton |
| Garman–Kohlhagen | Black–Scholes + FX rates | BS as $r_f = 0$ | Quanto options, composite options |
| Black-76 | Black–Scholes | BS on futures | Caps/floors on rates |
| Merton Credit | Black–Scholes + jump-to-default | — | First-passage models |

### 1.4 Cross-Domain Dependencies

Models also depend on non-model concepts:

| Model | Conceptual Dependencies |
|-------|------------------------|
| All arbitrage-free models | No-arbitrage, pricing kernel, risk-neutral measure |
| Stochastic vol models | Volatility clustering, leverage effect |
| Jump models | Lévy processes, activity time |
| Credit models | Default intensity, hazard rate, recovery rate |
| Interest rate models | Yield curve, convexity, convexity adjustments |
| FX models | Covered interest parity, purchasing power parity |

![Inflation (CPI index) & interest-rate cycle](assets/inflation.png) <!-- asset:quantitative_finance-inflation.png -->

---








## 2. Regulation-to-Model Impact Graph

### 2.1 Overview

Regulations directly and indirectly shape which models are used in practice. This graph maps regulations to the models, methods, and data they mandate or discourage.

### 2.2 Regulation → Model Constraints

```mermaid
graph LR
    subgraph Regulation
        R1[Basel III/IV]
        R2[MiFID II]
        R3[Dodd-Frank]
        R4[EMIR]
        R5[FRTB]
        R6[SA-CCR]
        R7[Volcker Rule]
        R8[Solvency II]
    end
    subgraph Models_Constrained
        M1[Internal Models]
        M2[VaR Models]
        M3[Expected Shortfall]
        M4[CVaR]
        M5[Pricing Models]
        M6[Counterparty Exposure Models]
    end
    R1 --> M1
    R1 --> M3
    R1 --> M6
    R2 --> M5
    R2 --> M2
    R3 --> M6
    R3 --> M5
    R4 --> M6
    R5 --> M1
    R5 --> M3
    R6 --> M6
    R7 --> M5
    R8 --> M1
    R8 --> M3
```

### 2.3 Detailed Regulation Impact Table

| Regulation | Affected Models | Mechanism | Impact |
|------------|----------------|-----------|--------|
| Basel III/IV | VaR → Expected Shortfall | Capital calculation | Internal VaR models replaced by ES at 97.5% |
| FRTB (Basel) | Market risk models | Trading desk-level capital | Internal models require P&L attribution tests; standardised approach fallback |
| SA-CCR | Counterparty exposure | CVA capital | Replaced CEM with SA-CCR for OTC derivatives exposure |
| MiFID II | Transaction reporting, best execution | Data/model requirements | RTS 27/28 reports; systematic internaliser quoting obligations |
| EMIR/Dodd-Frank | Clearing mandates | Standardised products | Pushes bespoke trades to cleared, standardized instruments |
| Volcker Rule | Prop trading | Bank trading restrictions | Limits banks' proprietary derivatives positions |
| Solvency II | Insurance capital | SCR internal models | Internal model approval process; standard formula vs. internal model |
| CCAR/DFAST | Stress testing | Scenario models | Fed-mandated stress scenarios constrain model assumptions |
| IFRS 9/CECL | Expected credit loss | Provisioning models | Forward-looking ECL models replace incurred-loss |
| AANA (EMIR) | Clearing threshold | Non-financial counterparty | Threshold-based clearing obligations |

### 2.4 Model Validation Requirements

| Regulation | Validation Requirement |
|------------|----------------------|
| Basel internal models | Annual backtesting, P&L attribution, independent validation |
| FRTB | Desk-level P&L attribution test, expected shortfall backtesting |
| MiFID II | Algorithm testing (RTS 6), transaction reporting accuracy |
| Solvency II | Internal model validation, SCR calibration |
| CCAR | Model risk management standards (SR 11-7) |

### 2.5 Model Prohibition / Restriction Edges

Some regulations effectively prohibit certain model uses:

| Regulation | Prohibited/Restricted | Reason |
|------------|----------------------|--------|
| Volcker Rule | Bank proprietary trading | Conflict of interest, taxpayer risk |
| EMIR | Uncollateralized bilateral OTC (above threshold) | Counterparty risk |
| Basel leverage ratio | Internal-model-based exposure measurement | Simplicity, comparability |
| FRTB | Internal models for illiquid risk factors | Data quality requirements |
| MiFID II RTS 6 | Untested algorithms | Market abuse prevention |

---

## 3. Dataset → Division Mapping

This graph layer maps each dataset to the corpus divisions where it's discussed and the models it supports.

| Dataset | Primary Divisions | Supports Models/Research |
|---------|------------------|--------------------------|
| CRSP | 33, 11, 12, 16 | Fama–French factors, momentum, size/value |
| Compustat | 33, 11, 12, 16 | Book-to-market, profitability, investment factors |
| IBES | 33, 16 | Earnings surprise, analyst forecast anomalies |
| TAQ | 33, 13, 14 | Market microstructure, spread/impact models |
| OptionMetrics | 33, 05, 06, 07 | Volatility surface, variance risk premium |
| TRACE | 33, 07, 08 | Credit spreads, bond liquidity |
| Markit/S&P LCD | 33, 07, 08 | Leveraged loans, CDS pricing |
| FRED/ALFRED | 33, 14, 15, 21 | Macro factors, regime models, nowcasting |
| OECD/Comtrade | 33, 04, 21 | International finance, trade models |
| BIS | 33, 04, 08 | Financial stability, credit gaps |
| Glassnode/CryptoQuant | 33, 23 | Crypto market structure, on-chain factors |
| Dune/Nansen | 33, 23 | DeFi analytics, smart-money flows |
| Satellite/alt data | 33, 15, 16 | Alternative data ML models |
| PitchBook/Preqin | 33, 26 | Private markets benchmarking |
| Case-Shiller/NCREIF | 33, 07, 11 | Real estate factors, housing models |

---

## 4. Additional Regulation Layers

### 4.1 Clearing & Reporting Regulations

| Regulation | Scope | Model Impact |
|------------|-------|-------------|
| EMIR (EU) | OTC derivatives reporting/clearing | Drives standardized clearing; affects XVA models |
| Dodd-Frank Title VII | US OTC derivatives | Clearing mandates, swap execution facilities |
| SFTR (EU) | Securities financing transactions | Repo/securities-lending reporting |
| CSDR (EU) | Central securities depositories | Settlement discipline, buy-in rules |
| SEC Rule 15c3-5 | Market access controls | Pre-trade risk checks for broker-dealers |
| Reg NMS | US equity market structure | Order protection, trade-through rules |
| MiFID II RTS 6 | Algorithm testing | Algorithm validation requirements |
| MAR (EU) | Market abuse regulation | Surveillance model requirements |

### 4.2 Fund & Asset Management Regulations

| Regulation | Scope | Impact |
|------------|-------|--------|
| UCITS | EU fund structures | Constraints on leverage, derivatives use |
| AIFMD | EU alternative funds | Reporting, leverage limits for hedge funds |
| SEC Investment Advisers Act | US advisers | Fiduciary duty, marketing rules |
| Form PF | US private funds | Systemic risk reporting |
| ESG disclosure rules (SEC, EU SFDR, CSRD) | Sustainability | ESG data/model requirements |

### 4.3 Climate & Emerging Regulations

| Regulation | Scope | Model Impact |
|------------|-------|-------------|
| SEC Climate Disclosure | US public companies | Climate risk disclosure models |
| EU CSRD | EU sustainability reporting | Double-materiality assessment |
| EU SFDR | Sustainable finance | ESG classification models |
| TCFD/ISSB | Climate-related disclosure | Scenario analysis models |
| CBAM (EU) | Carbon border adjustment | Trade/carbon cost models |

## 5. Model Risk Management Graph

SR 11-7 (Fed/OCC model risk management guidance) defines the model lifecycle that constrains all quantitative models in regulated institutions:

```mermaid
graph TD
    A[Model Development] --> B[Model Validation]
    B --> C[Model Approval]
    C --> D[Model Implementation]
    D --> E[Model Monitoring]
    E --> F{Model Still Valid?}
    F -->|Yes| D
    F -->|No| G[Model Retirement/Replacement]
    G --> A
    H[Model Inventory] --> A
    I[Model Risk Tiering] --> A
    J[Independent Validation] --> B
    K[Backtesting] --> E
    L[P&L Attribution] --> E
```

| SR 11-7 Requirement | Graph Node | Affected Models |
|---------------------|------------|-----------------|
| Model inventory | `qf:ModelInventory` | All models |
| Conceptual soundness | `qf:ConceptualSoundness` | Pricing, risk models |
| Ongoing monitoring | `qf:OngoingMonitoring` | All models |
| Outcomes analysis | `qf:OutcomesAnalysis` | Backtesting, P&L attribution |
| Independent validation | `qf:IndependentValidation` | All models |
| Effective challenge | `qf:EffectiveChallenge` | Validation function |

## 6. Graph Traversal Examples

### 4.1 Find all models that depend on Black–Scholes

```cypher
MATCH (m:Model)-[:extends|requires_method*1..3]->(bs:Model {name: "BlackScholes"})
RETURN m.name, m.division
```

### 4.2 Find regulations affecting a given model

```cypher
MATCH (r:Regulation)-[:constrains]->(m:Model {name: "InternalVaR"})
RETURN r.name, r.jurisdiction, r.effective_date
```

### 4.3 Find all datasets used in a division

```cypher
MATCH (d:Division {id: "Division12"})<-[:implemented_in]-(m:Model)-[:uses_dataset]->(ds:Dataset)
RETURN DISTINCT ds.name, ds.provider
```

## 7. Model Inventory Examples

A practical model inventory (as required by SR 11-7) maps each model to its dependencies, validation status, and regulatory tier:

| Model | Division | Dependencies | Validation Status | Regulatory Tier |
|-------|----------|--------------|-------------------|-----------------|
| Black-Scholes | 05 | GBM, Itô | Validated | Tier 1 (pricing) |
| Heston | 05, 06 | Black-Scholes, FFT | Validated | Tier 1 |
| GARCH(1,1) | 06, 14 | Time series | Validated | Tier 2 (risk) |
| VaR (historical) | 10, 11 | Returns data | Validated | Tier 1 (capital) |
| Expected Shortfall | 10, 11 | Returns data | Under FRTB review | Tier 1 |
| CAPM | 04, 11 | Returns, risk-free rate | Validated | Tier 3 (research) |
| Fama-French 5-factor | 11, 12, 16 | CRSP, Compustat | Validated | Tier 3 |
| XVA models | 09 | Yield curves, hazard rates | Validated | Tier 1 |
| SA-CCR exposure | 09, 10 | Trade data, netting | Regulatory-mandated | Tier 1 |
| Alt-data ML models | 15, 33 | Alternative data feeds | Emerging | Tier 2–3 |

### 7.1 Model Tiering (SR 11-7)

| Tier | Criteria | Validation Frequency |
|------|----------|---------------------|
| Tier 1 | Material impact on capital/risk | Annual + event-driven |
| Tier 2 | Moderate impact | Biennial |
| Tier 3 | Limited impact, research | Ad hoc |

Canonical references: Basel Committee standards (BCBS); FRTB documentation; SEC/FINRA rule texts; SR 11-7 (Fed model risk management).
