---
title: "Knowledge Graph — Corpus Entity-Relationship Map"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/34_KNOWLEDGE_GRAPH/00_MASTER_KNOWLEDGE_GRAPH.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Entity-relationship map of the quantitative finance corpus — concepts, models, instruments, regulations, datasets, and their connections."
---
# Knowledge Graph — Corpus Entity-Relationship Map

**Status:** Deep (first pass)
**Scope:** Entity-relationship map of the quantitative finance corpus — concepts, models, instruments, regulations, datasets, and their connections.

This knowledge graph maps the corpus's entities and relationships. It is intended for navigation, retrieval, and understanding of cross-domain connections. Mermaid diagrams visualize key subgraphs; tables provide detailed relationships.

---

## 1. Entity Types

| Entity Type | Examples | Count |
|-------------|----------|-------|
| Concepts | Arbitrage, risk premium, efficiency, volatility, liquidity | ~50 |
| Models | Black–Scholes, Heston, GARCH, CAPM, VaR | ~80 |
| Instruments | Equity, bond, option, swap, CDS, future | ~40 |
| Regulations | Basel III, MiFID II, Dodd-Frank, EMIR | ~30 |
| Datasets | CRSP, Compustat, Bloomberg, FRED, TAQ | ~40 |
| Markets | NYSE, Nasdaq, CME, ICE, LSE, crypto exchanges | ~30 |
| Institutions | Fed, ECB, IMF, World Bank, BIS | ~20 |
| Methods | Monte Carlo, finite difference, Fourier, Kalman filter | ~30 |
| Risk Factors | Market risk, credit risk, liquidity risk, operational risk | ~15 |
| Asset Classes | Equities, fixed income, FX, commodities, crypto | ~10 |

---

## 2. Core Concept Relationships

### 2.1 Asset Pricing Concepts

```mermaid
graph TD
    A[Efficient Market Hypothesis] --> B[Random Walk]
    A --> C[Risk Premium]
    C --> D[CAPM]
    C --> E[Fama-French Factors]
    C --> F[Consumption CAPM]
    C --> G[Long-Run Risk]
    D --> H[Beta]
    E --> I[Size Factor SMB]
    E --> J[Value Factor HML]
    E --> K[Profitability RMW]
    E --> L[Investment CMA]
    F --> M[Habit Formation]
    G --> N[Long-Run Consumption Risk]
```

| Concept | Definition | Related Concepts | Related Models | Related Divisions |
|---------|------------|------------------|----------------|-------------------|
| Arbitrage | Risk-free profit opportunity | No-arbitrage, pricing kernel | All pricing models | 04, 05 |
| Risk Premium | Excess return for bearing risk | CAPM, factor models | CAPM, FF, CCAPM | 04 |
| Efficient Market | Prices reflect all information | Random walk, EMH | Fama-French, behavioral | 04, 16 |
| Volatility | Price variation | Risk, option pricing | GARCH, Heston, SABR | 06, 07 |
| Liquidity | Ease of trading | Market impact, bid-ask | Kyle, Glosten-Milgrom | 13, 14 |
| Momentum | Past returns predict future | Behavioral finance | TSMOM, factor models | 12, 16 |
| Value | Cheap vs. expensive | Book-to-market, earnings yield | FF HML, value factor | 12, 16 |
| Carry | Interest rate differential | FX, commodities | Carry trade, futures roll | 21, 22 |
| Quality | Profitability, low leverage | Novy-Marx, Frazzini-Pedersen | Quality factor | 12 |

### 2.2 Derivatives Pricing Concepts

```mermaid
graph TD
    A[Option Pricing] --> B[Black-Scholes]
    A --> C[Stochastic Volatility]
    A --> D[Jump Diffusion]
    A --> E[Local Volatility]
    B --> F[Constant Volatility]
    C --> G[Heston]
    C --> H[Variance Gamma]
    D --> I[Merton JD]
    D --> J[CGMY]
    E --> K[Dupire]
    E --> L[SLV]
    A --> M[Early Exercise]
    M --> N[American Options]
    N --> O[Binomial Tree]
    N --> P[Finite Difference]
```

| Concept | Definition | Related Concepts | Related Models | Related Divisions |
|---------|------------|------------------|----------------|-------------------|
| Volatility Smile | Implied vol varies by strike | Skew, term structure | Heston, local vol, SABR | 06 |
| Volatility Skew | OTM puts priced higher | Crash risk, leverage | Heston, Merton JD | 06 |
| Term Structure | Vol varies by maturity | Forward vol, ATM vol | SABR, Heston | 06 |
| Greeks | Sensitivities to inputs | Delta, gamma, vega, theta | All option models | 05, 06 |
| Put-Call Parity | C - P = S - Ke^{-rT} | Arbitrage, synthetic forwards | All European models | 05 |
| Implied Volatility | Vol backed out of price | Market expectation | Calibration | 06 |
| Early Exercise | American option feature | Optimal stopping | Binomial, finite diff | 05 |
| Barrier Option | Knock-in/out | Path-dependent | PDE, Monte Carlo | 05 |

### 2.3 Fixed Income Concepts

```mermaid
graph TD
    A[Term Structure] --> B[Yield Curve]
    A --> C[Forward Rates]
    B --> D[Spot Rates]
    B --> E[Par Rates]
    C --> F[Forward Curve]
    A --> G[Short Rate Models]
    G --> H[Vasicek]
    G --> I[CIR]
    G --> J[Hull-White]
    A --> K[Market Models]
    K --> L[LMM]
    K --> M[Cheyette]
    A --> N[Convexity]
    N --> O[Convexity Adjustment]
```

| Concept | Definition | Related Concepts | Related Models | Related Divisions |
|---------|------------|------------------|----------------|-------------------|
| Yield Curve | Term structure of yields | Spot, forward, par | Vasicek, CIR, HW | 07 |
| Duration | Sensitivity to rates | DV01, Macaulay, modified | All bond models | 07 |
| Convexity | Second-order rate sensitivity | Gamma of bonds | All bond models | 07 |
| Yield Curve Shape | Level, slope, curvature | Term premium, expectations | Nelson-Siegel, Svensson | 07 |
| Forward Rate | Future short rate | Expectations hypothesis | HJM, LMM | 07 |
| OIS Discounting | Overnight index swap | Post-2008 standard | Multi-curve | 07 |
| Basis Spread | Cross-curve basis | LIBOR-OIS, cross-currency | Multi-curve | 07 |
| Inflation | CPI-linked pricing | TIPS, linkers, breakeven | Inflation models | 07, 27 |

### 2.4 Credit Risk Concepts

```mermaid
graph TD
    A[Credit Risk] --> B[Default Probability]
    A --> C[Loss Given Default]
    A --> D[Exposure at Default]
    B --> E[Structural Models]
    B --> F[Reduced-Form Models]
    E --> G[Merton]
    E --> H[Black-Cox]
    F --> I[Jarrow-Turnbull]
    F --> J[Duffie-Singleton]
    A --> K[CDS]
    A --> L[CDO]
    L --> M[Tranches]
    M --> N[Gaussian Copula]
    M --> O[Vasicek Distribution]
```

| Concept | Definition | Related Concepts | Related Models | Related Divisions |
|---------|------------|------------------|----------------|-------------------|
| Default Probability | Probability of default | PD, hazard rate | Merton, reduced-form | 08 |
| Loss Given Default | Loss severity | LGD, recovery | All credit models | 08 |
| Exposure at Default | Potential exposure | EAD, CVA | XVA models | 09 |
| Hazard Rate | Default intensity | Survival probability | Jarrow-Turnbull | 08 |
| CDS Spread | Credit default swap premium | Credit risk premium | CDS pricing | 08 |
| CDO Tranche | Sliced portfolio risk | Senior, mezzanine, equity | Gaussian copula | 08 |
| Wrong-Way Risk | Exposure-credit correlation | WWR | Copula, structural | 09 |
| Credit Migration | Rating changes | Transition matrix | CreditMetrics | 08 |

### 2.5 Risk Management Concepts

```mermaid
graph TD
    A[Risk Management] --> B[Market Risk]
    A --> C[Credit Risk]
    A --> D[Liquidity Risk]
    A --> E[Operational Risk]
    B --> F[VaR]
    B --> G[Expected Shortfall]
    B --> H[Stress Testing]
    F --> I[Parametric VaR]
    F --> J[Historical VaR]
    F --> K[Monte Carlo VaR]
    G --> L[Coherent Risk Measure]
    H --> M[Scenario Analysis]
    H --> N[Reverse Stress Testing]
```

| Concept | Definition | Related Concepts | Related Models | Related Divisions |
|---------|------------|------------------|----------------|-------------------|
| VaR | Quantile of loss | Tail risk, confidence | Parametric, historical, MC | 10 |
| Expected Shortfall | Mean beyond VaR | CVaR, coherent | Spectral risk | 10 |
| Stress Testing | Extreme scenario analysis | Scenario, reverse stress | Historical, hypothetical | 10 |
| Liquidity Risk | Inability to trade | Bid-ask, market impact | Kyle, Almgren-Chriss | 13 |
| Operational Risk | Process, people, systems | Operational failures | Basel framework | 25, 26 |
| Model Risk | Model error | Validation, governance | SR 11-7 | 25 |
| Concentration Risk | Single exposure | Diversification | Portfolio models | 11 |

### 2.6 Portfolio Theory Concepts

```mermaid
graph TD
    A[Portfolio Theory] --> B[Mean-Variance]
    A --> C[Factor Models]
    A --> D[Risk Parity]
    A --> E[Black-Litterman]
    B --> F[Efficient Frontier]
    B --> G[Capital Market Line]
    C --> H[CAPM]
    C --> I[Fama-French]
    D --> J[Equal Risk Contribution]
    E --> K[Views-Based]
    A --> L[Kelly Criterion]
    L --> M[Optimal Growth]
```

| Concept | Definition | Related Concepts | Related Models | Related Divisions |
|---------|------------|------------------|----------------|-------------------|
| Mean-Variance | Balance return/risk | Efficient frontier | Markowitz | 11 |
| Efficient Frontier | Optimal portfolios | Tangency portfolio | Markowitz | 11 |
| Factor Model | Systematic risk decomposition | CAPM, FF, APT | Fama-French, Barra | 04, 11 |
| Risk Parity | Equal risk contribution | ERC, HRP | Risk parity models | 11 |
| Black-Litterman | Views + equilibrium | Bayesian updating | BL model | 11 |
| Kelly Criterion | Optimal growth | Position sizing | Kelly | 11, 12 |
| Diversification | Risk reduction | Correlation, covariance | Portfolio models | 11 |
| Rebalancing | Maintaining weights | Transaction costs | Portfolio models | 11 |

---

## 3. Instrument Relationships

### 3.1 Equity Instruments

```mermaid
graph TD
    A[Equity] --> B[Common Stock]
    A --> C[Preferred Stock]
    A --> D[ADR]
    A --> E[ETF]
    A --> F[REIT]
    B --> G[Voting Rights]
    B --> H[Dividends]
    C --> I[Fixed Dividend]
    C --> J[Priority]
    D --> K[Foreign Exposure]
    E --> L[Basket of Securities]
    E --> M[Low Cost]
    F --> N[Real Estate Income]
```

| Instrument | Underlying | Payoff | Use Case | Division |
|------------|------------|--------|----------|----------|
| Common Stock | Company equity | Dividends + capital gains | Growth, income | 04 |
| Preferred Stock | Company equity | Fixed dividend | Income, lower risk | 04 |
| ADR | Foreign stock | USD-denominated | International exposure | 04, 21 |
| ETF | Basket of securities | Tracks index | Diversification, low cost | 04, 11 |
| REIT | Real estate | Rental income + appreciation | Income, inflation hedge | 04, 22 |

### 3.2 Fixed Income Instruments

```mermaid
graph TD
    A[Fixed Income] --> B[Government Bonds]
    A --> C[Corporate Bonds]
    A --> D[Municipal Bonds]
    A --> E[Inflation-Linked]
    A --> F[Securitized]
    B --> G[Treasuries]
    B --> H[Gilts]
    B --> I[Bunds]
    C --> J[Investment Grade]
    C --> K[High Yield]
    D --> L[Tax-Exempt]
    E --> M[TIPS]
    E --> N[Linkers]
    F --> O[MBS]
    F --> P[ABS]
    F --> Q[CLOs]
```

| Instrument | Underlying | Payoff | Use Case | Division |
|------------|------------|--------|----------|----------|
| Treasury | Government debt | Coupon + principal | Safe haven, duration | 07 |
| Corporate Bond | Corporate debt | Coupon + principal | Income, credit risk | 07, 08 |
| Muni Bond | Municipal debt | Tax-exempt coupon | Tax efficiency | 07 |
| TIPS | US Treasury + CPI | Real return | Inflation protection | 07 |
| MBS | Mortgages | Principal + interest | Income, prepayment risk | 07, 24 |
| CLO | Leveraged loans | Tranches | Structured credit | 08, 24 |

### 3.3 Derivative Instruments

```mermaid
graph TD
    A[Derivatives] --> B[Forwards]
    A --> C[Futures]
    A --> D[Options]
    A --> E[Swaps]
    B --> F[OTC]
    B --> G[Physical Delivery]
    C --> H[Exchange-Traded]
    C --> I[Daily Marking]
    D --> J[Calls]
    D --> K[Puts]
    D --> L[Vanilla]
    D --> M[Exotic]
    E --> N[Interest Rate Swaps]
    E --> O[Currency Swaps]
    E --> P[Credit Default Swaps]
```

| Instrument | Underlying | Payoff | Use Case | Division |
|------------|------------|--------|----------|----------|
| Forward | Any asset | Linear, OTC | Hedging, speculation | 05 |
| Future | Any asset | Linear, exchange | Hedging, speculation | 05 |
| Call Option | Right to buy | max(S-K,0) | Bullish, protection | 05 |
| Put Option | Right to sell | max(K-S,0) | Bearish, protection | 05 |
| IRS | Interest rate | Fixed vs. floating | Rate hedging | 07 |
| CDS | Credit risk | Protection payment | Credit hedging | 08 |
| VIX Future | Volatility | Volatility exposure | Vol trading | 06 |

### 3.4 FX and Commodity Instruments

| Instrument | Underlying | Payoff | Use Case | Division |
|------------|------------|--------|----------|----------|
| Spot FX | Currency pair | Exchange rate | Trade, hedging | 21 |
| FX Forward | Currency pair | Locked rate | Hedging | 21 |
| FX Option | Currency pair | Right to exchange | Hedging, speculation | 21 |
| Commodity Future | Commodity | Locked price | Hedging, speculation | 22 |
| Commodity Option | Commodity | Right to buy/sell | Hedging, speculation | 22 |
| Gold ETF | Gold | Gold price exposure | Inflation hedge, safe haven | 22 |

### 3.5 Digital Assets

| Instrument | Underlying | Payoff | Use Case | Division |
|------------|------------|--------|----------|----------|
| Bitcoin | Decentralized currency | Price appreciation | Store of value | 23 |
| Ethereum | Smart contract platform | Gas fees + staking | Platform, DeFi | 23 |
| Stablecoin | Fiat peg | 1:1 redemption | Payments, DeFi | 23 |
| DeFi Token | Protocol governance | Fees + governance | Yield, governance | 23 |
| NFT | Unique digital asset | Collectible | Art, gaming | 23 |

---

## 4. Regulation Relationships

### 4.1 Basel Framework

```mermaid
graph TD
    A[Basel Framework] --> B[Basel I]
    A --> C[Basel II]
    A --> D[Basel III]
    A --> E[Basel IV / FRTB]
    B --> F[Credit Risk Weights]
    B --> G[Market Risk 8%]
    C --> H[Three Pillars]
    C --> I[IRB Approach]
    C --> J[Operational Risk]
    D --> K[Leverage Ratio]
    D --> L[Liquidity Coverage]
    D --> M[Net Stable Funding]
    E --> N[Expected Shortfall]
    E --> O[Internal Models]
```

| Regulation | Scope | Key Provisions | Effective | Impact on Quant |
|------------|-------|----------------|-----------|-----------------|
| Basel I | Banks | Credit risk weights, 8% capital | 1988 | Basic capital models |
| Basel II | Banks | Three pillars, IRB, operational risk | 2004–2008 | Advanced credit models |
| Basel III | Banks | Leverage, liquidity, capital buffers | 2010–2023 | Stress testing, LCR/NSFR |
| Basel IV/FRTB | Banks | ES, standardized approach | 2023–2025 | Market risk models |

### 4.2 US Regulation

| Regulation | Scope | Key Provisions | Effective | Impact on Quant |
|------------|-------|----------------|-----------|-----------------|
| Dodd-Frank | Banks, derivatives | Swap reporting, clearing, Volcker | 2010 | Clearing, XVA |
| Volcker Rule | Banks | Proprietary trading ban | 2013 | Bank trading limits |
| MAR | Markets | Market abuse, insider trading | 2016 | Compliance, surveillance |
| Reg NMS | US markets | Order protection, trade-through | 2005 | Market structure |
| Reg SHO | Short selling | Locate, close-out | 2004 | Short interest |

### 4.3 EU Regulation

| Regulation | Scope | Key Provisions | Effective | Impact on Quant |
|------------|-------|----------------|-----------|-----------------|
| MiFID II | Investment firms | Best execution, research unbundling | 2018 | Execution, research |
| EMIR | Derivatives | Clearing, reporting, risk mitigation | 2012 | Clearing, XVA |
| MAR | Markets | Market abuse, disclosure | 2016 | Compliance |
| Solvency II | Insurers | Capital requirements, risk modules | 2016 | Insurance risk models |
| CRR/CRD | Banks | Capital requirements | 2013 | Banking models |
| PSD2 | Payments | Open banking, APIs | 2018 | Payment systems |

### 4.4 International Regulation

| Regulation | Scope | Key Provisions | Impact on Quant |
|------------|-------|----------------|-----------------|
| FSB | Global | G-SIB surcharges, TLAC | Systemic risk |
| IOSCO | Global | Principles for markets | Market integrity |
| BCBS | Global | Basel standards | Banking regulation |
| IAIS | Global | Insurance regulation | Insurance models |
| FATF | Global | AML/CFT | Compliance |

---

## 5. Dataset Relationships

### 5.1 Equity Datasets

```mermaid
graph TD
    A[CRSP] --> B[US Equities]
    A --> C[Delistings]
    A --> D[Returns]
    E[Compustat] --> F[Fundamentals]
    E --> G[Income Statement]
    E --> H[Balance Sheet]
    I[TAQ] --> J[Tick Data]
    I --> K[Order Book]
    L[OptionMetrics] --> M[Options]
    L --> N[Implied Vols]
    O[Bloomberg] --> P[All Asset Classes]
    O --> Q[Real-Time]
    R[Refinitiv] --> S[All Asset Classes]
    R --> T[Fixed Income Focus]
```

| Dataset | Coverage | Frequency | Cost | Access | Use Case |
|---------|----------|-----------|------|--------|----------|
| CRSP | US equities | Daily | Academic | WRDS | Factor research |
| Compustat | Fundamentals | Quarterly | Academic | WRDS | Fundamental analysis |
| TAQ | Tick data | Tick | Academic | WRDS | Microstructure |
| OptionMetrics | Options | Daily | Academic | WRDS | Volatility |
| Bloomberg | All | Real-time | $$$$ | Terminal/API | Trading, research |
| Refinitiv | All | Real-time | $$$$ | Terminal/API | Trading, research |
| FRED | Macro | Daily-monthly | Free | API | Macro analysis |
| BIS | Macro | Monthly-annual | Free | SDMX | Global macro |
| IMF | Macro | Monthly-annual | Free | API | Emerging markets |
| World Bank | Development | Annual | Free | API | Country risk |
| SEC EDGAR | Filings | Real-time | Free | API | Fundamentals, NLP |
| WRDS | Academic | Daily | Academic | Web | Academic research |
| Kaggle | Mixed | Daily | Free | Download | Education, backtesting |
| Yahoo Finance | Equities, FX | Daily | Free | API | Quick analysis |
| CoinGecko | Crypto | Real-time | Free | API | Crypto analysis |
| Binance | Crypto | Real-time | Free | API | Crypto trading |

### 5.2 Fixed Income Datasets

| Dataset | Coverage | Frequency | Cost | Access | Use Case |
|---------|----------|-----------|------|--------|----------|
| US Treasury | Government bonds | Daily | Free | API | Yield curve |
| TRACE | Corporate bonds | Tick | Free/Academic | FINRA/WRDS | Credit spreads |
| EMMA | Municipal bonds | Real-time | Free | Web | Muni analysis |
| ICE Data | Global bonds | Daily | Commercial | API | Fixed income |
| Bloomberg | All bonds | Real-time | Commercial | Terminal | Trading |
| FRED | Macro rates | Daily | Free | API | Macro |

### 5.3 Derivatives Datasets

| Dataset | Coverage | Frequency | Cost | Access | Use Case |
|---------|----------|-----------|------|--------|----------|
| CME DataMine | Futures, options | Tick | Commercial | API | Rates, commodities |
| ICE Data | Derivatives | Tick | Commercial | API | Energy, financial |
| OptionMetrics | Equity options | Daily | Academic | WRDS | Volatility |
| Deribit | Crypto options | Real-time | Free/Paid | API | Crypto vol |
| Bloomberg | All derivatives | Real-time | Commercial | Terminal | Trading |

### 5.4 Alternative Datasets

| Dataset | Coverage | Frequency | Cost | Access | Use Case |
|---------|----------|-----------|------|--------|----------|
| Satellite imagery | Global | Daily | Commercial | API | Supply chain, retail |
| Credit card data | US | Weekly | Commercial | API | Consumer demand |
| Web traffic | Global | Daily | Commercial | API | E-commerce |
| News sentiment | Global | Real-time | Commercial | API | Sentiment analysis |
| Social media | Global | Real-time | Free/Paid | API | Retail sentiment |
| Supply chain | Global | Monthly | Commercial | Web | Revenue prediction |
| ESG data | Global | Annual | Commercial | API | ESG investing |

---

## 6. Market Relationships

### 6.1 Major Exchanges

| Exchange | Location | Asset Classes | Hours | Cost |
|----------|----------|---------------|-------|------|
| NYSE | New York | Equities | 9:30-16:00 ET | Commercial |
| Nasdaq | New York | Equities, options | 9:30-16:00 ET | Commercial |
| CME | Chicago | Futures, options | Nearly 24h | Commercial |
| ICE | London/NY | Futures, options | Nearly 24h | Commercial |
| LSE | London | Equities, fixed income | 8:00-16:30 GMT | Commercial |
| HKEX | Hong Kong | Equities, derivatives | 9:30-16:00 HKT | Commercial |
| Binance | Global | Crypto | 24/7 | Free/Paid |
| Coinbase | US | Crypto | 24/7 | Free/Paid |

### 6.2 Market Structure

```mermaid
graph TD
    A[Primary Markets] --> B[IPOs]
    A --> C[Secondary Markets]
    C --> D[Exchanges]
    C --> E[OTC]
    C --> F[Dark Pools]
    D --> G[Lit Exchanges]
    D --> H[Electronic Communication Networks]
    E --> I[Dealer Markets]
    E --> J[Brokered Markets]
    F --> K[Non-Displayed Liquidity]
```

| Market Type | Characteristics | Regulation | Quant Impact |
|-------------|-----------------|------------|--------------|
| Exchange | Centralized, transparent | Reg NMS | Price discovery, liquidity |
| OTC | Decentralized, negotiated | MiFID II, EMIR | Customization, counterparty risk |
| Dark Pool | Hidden orders | MiFID II | Reduced information leakage |
| ECN | Automated matching | Reg NMS | High-frequency trading |
| Dealer | Bilateral | MiFID II | Relationship-based |

---

## 7. Institutional Relationships

### 7.1 Central Banks

| Institution | Region | Mandate | Data | Impact on Quant |
|-------------|--------|---------|------|-----------------|
| Federal Reserve | US | Dual mandate | H.15, H.4.1, FOMC | Rates, liquidity, macro |
| ECB | Eurozone | Price stability | Yield curves, bank lending | Euro rates, QE |
| Bank of England | UK | Inflation target | Yield curves, money markets | GBP rates |
| BOJ | Japan | Price stability | Yield curves, Tankan | JPY rates, QQE |
| PBOC | China | Growth, stability | Policy rates, credit | CNY, capital controls |
| BIS | Global | Bank for central banks | Credit, FX, property | Financial stability |

### 7.2 Regulatory Bodies

| Body | Region | Scope | Key Functions |
|------|--------|-------|---------------|
| SEC | US | Securities markets | Disclosure, enforcement |
| CFTC | US | Derivatives | Clearing, position limits |
| FINRA | US | Broker-dealers | Registration, surveillance |
| FCA | UK | Financial markets | Conduct, prudential |
| ESMA | EU | Securities markets | MiFID II, MAR |
| BaFin | Germany | Financial markets | Banking, insurance |
| ASIC | Australia | Financial markets | Conduct, disclosure |

### 7.3 International Bodies

| Body | Scope | Key Functions |
|------|-------|---------------|
| Basel Committee | Global banking | Basel standards |
| IOSCO | Global securities | Principles for markets |
| FSB | Global financial stability | G-SIBs, TLAC |
| IMF | Global macro | Surveillance, lending |
| World Bank | Global development | Development finance |
| FATF | Global AML/CFT | Money laundering, terrorism financing |

---

## 8. Cross-Domain Connections

### 8.1 Mathematics → Finance

```mermaid
graph LR
    A[Stochastic Calculus] --> B[Option Pricing]
    A --> C[Interest Rate Models]
    A --> D[Credit Models]
    E[Optimization] --> F[Portfolio Theory]
    E --> G[Execution Models]
    E --> H[Risk Parity]
    I[PDEs] --> J[Option Pricing]
    I --> K[Term Structure]
    L[Measure Theory] --> M[Risk-Neutral Pricing]
    L --> N[Girsanov Theorem]
```

### 8.2 Finance → Computer Science

```mermaid
graph LR
    A[Market Data] --> B[Data Engineering]
    B --> C[Time-Series Databases]
    B --> D[Stream Processing]
    E[Quant Models] --> F[Numerical Methods]
    F --> G[Monte Carlo]
    F --> H[Finite Differences]
    F --> I[Fourier Methods]
    J[Backtesting] --> K[Software Engineering]
    K --> L[Testing]
    K --> M[Version Control]
    K --> N[CI/CD]
```

### 8.3 Finance → Economics

```mermaid
graph LR
    A[Asset Pricing] --> B[Consumption CAPM]
    A --> C[Production Economy]
    A --> D[Behavioral Finance]
    E[Macro Finance] --> F[Monetary Policy]
    E --> G[Fiscal Policy]
    E --> H[International Finance]
    I[Financial Economics] --> J[Market Microstructure]
    I --> K[Corporate Finance]
    I --> L[Banking]
```

---

## 9. Retrieval and Navigation

### 9.1 By Topic

- **Option pricing:** `32_EQUATIONS_MODELS_REGISTRY/01_OPTION_PRICING_MODELS.md`, `05_DERIVATIVES_PRICING/`, `06_VOLATILITY_MODELING/`
- **Fixed income:** `32_EQUATIONS_MODELS_REGISTRY/02_INTEREST_RATE_MODELS.md`, `07_FIXED_INCOME/`
- **Credit risk:** `32_EQUATIONS_MODELS_REGISTRY/03_CREDIT_RISK_MODELS.md`, `08_CREDIT_RISK/`, `09_COUNTERPARTY_RISK_XVA/`
- **Volatility:** `32_EQUATIONS_MODELS_REGISTRY/04_VOLATILITY_MODELS.md`, `06_VOLATILITY_MODELING/`
- **Risk management:** `32_EQUATIONS_MODELS_REGISTRY/05_RISK_MEASURES_PORTFOLIO_MODELS.md`, `10_RISK_MANAGEMENT/`
- **Portfolio theory:** `32_EQUATIONS_MODELS_REGISTRY/05_RISK_MEASURES_PORTFOLIO_MODELS.md`, `11_PORTFOLIO_THEORY/`
- **Trading:** `32_EQUATIONS_MODELS_REGISTRY/06_TRADING_MICROSTRUCTURE_MODELS.md`, `12_QUANTITATIVE_TRADING/`, `13_MARKET_MICROSTRUCTURE/`
- **Time series:** `32_EQUATIONS_MODELS_REGISTRY/07_ASSET_PRICING_ECONOMETRIC_MODELS.md`, `14_TIME_SERIES_ECONOMETRICS/`
- **Machine learning:** `16_MACHINE_LEARNING_FINANCE/`, `15_MACHINE_LEARNING_FINANCE/`
- **Numerical methods:** `17_NUMERICAL_METHODS/`, `18_NUMERICAL_METHODS/`
- **Data engineering:** `19_DATA_ENGINEERING/`, `18_DATA_ENGINEERING/`, `33_FINANCIAL_DATASETS/`
- **Software engineering:** `20_SOFTWARE_ENGINEERING/`, `19_SOFTWARE_ENGINEERING/`
- **International finance:** `21_INTERNATIONAL_FINANCE/`, `22_INTERNATIONAL_FX/`
- **Commodities:** `22_COMMODITIES_ENERGY/`, `23_COMMODITIES_ENERGY/`
- **Crypto:** `23_DIGITAL_ASSETS_DEFI/`, `24_DIGITAL_ASSETS_DEFI/`
- **Structured finance:** `24_STRUCTURED_FINANCE/`, `25_STRUCTURED_FINANCE/`
- **Regulation:** `25_REGULATION_GOVERNANCE/`, `26_REGULATION_GOVERNANCE/`, `38_REGULATORY_DOCUMENTS/`
- **Institutions:** `26_FINANCIAL_INSTITUTIONS/`, `27_FINANCIAL_INSTITUTIONS/`
- **Macro:** `27_MACRO_FINANCE/`, `28_MACRO_FINANCE/`
- **Advanced research:** `28_ADVANCED_RESEARCH/`, `29_ADVANCED_RESEARCH/`
- **Professional practice:** `29_PROFESSIONAL_PRACTICE/`, `30_PROFESSIONAL_PRACTICE/`
- **Integrated:** `30_INTEGRATED_APPLICATIONS/`, `31_INTEGRATED_APPLICATIONS/`, `36_CASE_STUDIES/`

### 9.2 By Model

See `32_EQUATIONS_MODELS_REGISTRY/00_MASTER_REGISTRY.md` §12 for alphabetical index.

### 9.3 By Dataset

See `33_FINANCIAL_DATASETS/00_MASTER_DATASET_CATALOG.md` for dataset catalog.

### 9.4 By Regulation

See `38_REGULATORY_DOCUMENTS/00_MASTER_REGULATORY_CATALOG.md` for regulatory catalog.

---

## 10. Graph Maintenance

- **Update frequency:** Whenever new content is added to any division.
- **Validation:** Check for broken references; verify entity names; update relationships.
- **Tools:** Mermaid for diagrams; markdown tables for structured data; YAML for machine-readable graph.
- **Version control:** Track changes in git; document major updates in `43_VERSION_HISTORY/`.
