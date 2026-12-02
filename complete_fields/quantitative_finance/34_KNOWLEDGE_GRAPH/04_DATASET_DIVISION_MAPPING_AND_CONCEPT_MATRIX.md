---
title: "Dataset-to-Division Mapping & Concept Co-occurrence Matrix"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/34_KNOWLEDGE_GRAPH/04_DATASET_DIVISION_MAPPING_AND_CONCEPT_MATRIX.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Two complementary graph layers: (1) the bipartite dataset↔division mapping graph; (2) the concept co-occurrence matrix across corpus divisions."
---
# Dataset-to-Division Mapping & Concept Co-occurrence Matrix

**Status:** Deep (first pass)
**Scope:** Two complementary graph layers: (1) the bipartite dataset↔division mapping graph; (2) the concept co-occurrence matrix across corpus divisions.

---

## 1. Dataset-to-Division Mapping

### 1.1 Purpose

The corpus has ~74 division folders and ~40+ datasets. A user asking "where is X discussed?" or "what data supports Y model?" needs a systematic map. This bipartite graph connects datasets to divisions with edge weights reflecting coverage depth.

### 1.2 Full Mapping Table

| Dataset | Division(s) | Coverage Type | Weight |
|---------|-------------|---------------|--------|
| CRSP | 33_FINANCIAL_DATASETS, 11_PORTFOLIO_THEORY, 12_QUANTITATIVE_TRADING, 16_STATISTICAL_RESEARCH | Deep | 3 |
| Compustat | 33, 11, 12, 16 | Deep | 3 |
| IBES | 33, 16 | Moderate | 2 |
| TAQ | 33, 13_MARKET_MICROSTRUCTURE, 14_TIME_SERIES_ECONOMETRICS | Deep | 3 |
| OptionMetrics/IvyDB | 33, 05_DERIVATIVES_PRICING, 06_VOLATILITY_MODELING, 07_FIXED_INCOME | Deep | 3 |
| TRACE | 33, 07, 08_CREDIT_RISK | Moderate | 2 |
| Markit/S&P LCD | 33, 07, 08 | Moderate | 2 |
| WRDS (platform) | 33 | Deep | 3 |
| Bloomberg/Refinitiv/FactSet | 33, 18_DATA_ENGINEERING | Moderate | 2 |
| FRED | 33, 14, 15_MACHINE_LEARNING_FINANCE, 21_INTERNATIONAL_FINANCE | Deep | 3 |
| ALFRED | 33, 14, 15 | Moderate | 2 |
| BIS | 33, 04_FINANCIAL_ECONOMICS, 08, 21 | Moderate | 2 |
| IMF/World Bank | 33, 04, 21 | Moderate | 2 |
| UN Comtrade | 33, 21, 22_COMMODITIES_ENERGY | Moderate | 2 |
| OECD | 33, 04, 21 | Moderate | 2 |
| WTO | 33, 04 | Light | 1 |
| SEC EDGAR | 33, 18, 19_SOFTWARE_ENGINEERING | Moderate | 2 |
| GDELT | 33, 15, 16 | Light | 1 |
| RavenPack | 33, 15, 16 | Light | 1 |
| SimilarWeb/Semrush | 33, 15, 16 | Light | 1 |
| Sensor Tower/data.ai | 33, 15 | Light | 1 |
| Credit card (Earnest/Yodlee/Second Measure) | 33, 15, 16 | Light | 1 |
| Satellite (Planet/Orbital Insight) | 33, 15 | Light | 1 |
| AIS (MarineTraffic/Kpler/PortWatch) | 33, 22, 15 | Light | 1 |
| Glassnode | 33, 23_DIGITAL_ASSETS_DEFI | Deep | 3 |
| CryptoQuant | 33, 23 | Deep | 3 |
| Dune Analytics | 33, 23 | Moderate | 2 |
| Nansen | 33, 23 | Moderate | 2 |
| DeFiLlama | 33, 23 | Moderate | 2 |
| Binance/Coinbase APIs | 33, 23 | Deep | 3 |
| CoinGecko/CoinMarketCap | 33, 23 | Moderate | 2 |
| mempool.space | 33, 23 | Light | 1 |
| MSCI/Sustainalytics/ISS ESG | 33, 26_FINANCIAL_INSTITUTIONS | Moderate | 2 |
| PitchBook | 33, 26 | Moderate | 2 |
| Preqin | 33, 26 | Moderate | 2 |
| Burgiss/MSCI Private Assets | 33, 26 | Moderate | 2 |
| Cambridge Associates | 33, 26 | Light | 1 |
| Case-Shiller/FHFA | 33, 11, 07 | Moderate | 2 |
| RCA/Green Street/CoStar | 33, 07, 26 | Moderate | 2 |
| NCREIF/NCREIF Property | 33, 07, 26 | Moderate | 2 |
| NAREIT/FTSE EPRA | 33, 11, 07 | Light | 1 |
| Ken French Library | 33, 11, 12, 16 | Deep | 3 |
| AQR Data Library | 33, 11, 12 | Moderate | 2 |
| Goyal-Welch | 33, 14, 15 | Moderate | 2 |

### 1.3 Coverage Weight Semantics

| Weight | Meaning |
|--------|---------|
| 3 | Dataset is central to the division; multiple files discuss it in depth |
| 2 | Dataset is discussed substantively; useful reference |
| 1 | Dataset is mentioned; peripheral coverage |

---

## 2. Concept Co-occurrence Matrix

### 2.1 Methodology

Concept co-occurrence measures how often two concepts appear in the same division folder. High co-occurrence indicates conceptual coupling — concepts that are typically learned and applied together. The matrix below is derived from the master knowledge graph's concept inventory cross-referenced with division coverage.

### 2.2 Top Concept Pairs by Division Coverage

| Concept A | Concept B | Shared Divisions | Strength |
|-----------|-----------|------------------|----------|
| Volatility | Option Pricing | 05, 06, 07 | Very High |
| Volatility | Stochastic Processes | 03, 06, 07 | Very High |
| Risk Management | VaR | 10, 11 | Very High |
| Portfolio Theory | Factor Models | 11, 12, 16 | Very High |
| Market Microstructure | High-Frequency Trading | 13, 14 | Very High |
| Credit Risk | Default Probability | 08, 09 | High |
| Interest Rates | Term Structure | 07, 14 | High |
| Derivatives | Hedging | 05, 06, 07 | High |
| Machine Learning | Alternative Data | 15, 33 | High |
| Behavioral Finance | Market Anomalies | 04, 12, 16 | High |
| Time Series | Econometrics | 14, 15 | High |
| Arbitrage | No-Arbitrage Pricing | 03, 04, 05 | High |
| Liquidity | Market Impact | 13, 14 | High |
| Regulation | Model Risk | 25, 26 | High |
| ESG | Sustainability | 26, 33 | Medium |
| Crypto | DeFi | 23, 33 | Medium |
| Private Equity | Alternative Investments | 26, 33 | Medium |
| Real Estate | Inflation Hedge | 07, 11, 33 | Medium |
| International Finance | Exchange Rates | 21, 22 | Medium |
| Commodities | Inflation | 22, 04 | Medium |

### 2.3 Co-occurrence Matrix (Selected Divisions)

Concepts most frequently co-occurring within key divisions:

**Division 05 (Derivatives Pricing):**
Black-Scholes, risk-neutral measure, hedging, volatility, Greeks, no-arbitrage, partial differential equation, Monte Carlo, American options, exotic options.

**Division 11 (Portfolio Theory):**
mean-variance, efficient frontier, CAPM, diversification, Sharpe ratio, factor models, risk parity, Black-Litterman, minimum variance, rebalancing.

**Division 13 (Market Microstructure):**
bid-ask spread, order flow, price impact, adverse selection, liquidity, limit order book, market maker, informed trader, Kyle model, Glosten-Milgrom.

**Division 15 (Machine Learning Finance):**
neural networks, gradient boosting, random forest, feature engineering, cross-validation, overfitting, alternative data, NLP, reinforcement learning, nowcasting.

**Division 33 (Financial Datasets):**
survivorship bias, point-in-time, look-ahead, corporate actions, delisting, data licensing, CRSP, Compustat, TAQ, FRED, ALFRED.

### 2.4 Cross-Division Concept Bridges

Concepts that appear in many divisions — these are "hub" concepts that connect the corpus:

| Concept | Divisions Appearing | Role |
|---------|--------------------|------|
| Volatility | 03, 05, 06, 07, 10, 11, 13, 14, 15, 16, 33 | Universal risk measure |
| Risk | All divisions | Ubiquitous |
| Arbitrage | 03, 04, 05, 12, 13 | Pricing foundation |
| Liquidity | 04, 10, 11, 13, 14, 16, 33 | Market friction |
| Machine Learning | 15, 16, 33 | Methodological tool |
| Regulation | 04, 08, 09, 10, 25, 26, 33 | Constraint layer |
| Time Series | 03, 06, 10, 13, 14, 15, 16, 33 | Analytical method |
| Factor Models | 04, 11, 12, 16, 21 | Asset pricing framework |

---

## 3. Graph Representation

### 3.1 Mermaid: Dataset-Division Bipartite (Core)

```mermaid
graph LR
    subgraph Datasets
        CRSP[CRSP]
        Comp[Compustat]
        IBES[IBES]
        TAQ[TAQ]
        OM[OptionMetrics]
        FRED[FRED/ALFRED]
        GLASS[Glassnode]
    end
    subgraph Divisions
        D33[33_Datasets]
        D11[11_Portfolio]
        D12[12_QuantTrading]
        D13[13_Microstructure]
        D14[14_TimeSeries]
        D15[15_ML]
        D16[16_Statistics]
        D23[23_Crypto]
    end
    CRSP --> D33 & D11 & D12 & D16
    Comp --> D33 & D11 & D12 & D16
    IBES --> D33 & D16
    TAQ --> D33 & D13 & D14
    OM --> D33 & D05[05_Derivatives] & D06[06_Volatility] & D07[07_FixedIncome]
    FRED --> D33 & D14 & D15 & D21[21_IntlFinance]
    GLASS --> D33 & D23
```

### 3.2 Mermaid: Concept Co-occurrence (Selected)

```mermaid
graph TD
    subgraph VolCluster
        Vol[Volatility]
        Opt[Option Pricing]
        Stoch[Stochastic Processes]
        GARCH[GARCH]
        Heston[Heston]
    end
    subgraph RiskCluster
        Risk[Risk Management]
        VaR[VaR]
        ES[Expected Shortfall]
        Stress[Stress Testing]
    end
    subgraph MLCluster
        ML[Machine Learning]
        Alt[Alternative Data]
        NLP[NLP]
        Feature[Feature Engineering]
    end
    Vol --- Opt
    Vol --- Stoch
    Vol --- GARCH
    Vol --- Heston
    Risk --- VaR
    Risk --- ES
    Risk --- Stress
    ML --- Alt
    ML --- NLP
    ML --- Feature
    Vol -.->|cross-domain| Risk
    ML -.->|applied to| Vol
    ML -.->|applied to| Risk
```

---

## 4. Query Examples

### 4.1 Cypher: Find all datasets for Division 13

```cypher
MATCH (d:Dataset)-[r:discussed_in {division: "Division13"}]->(div:Division)
RETURN d.name, r.weight ORDER BY r.weight DESC
```

### 4.2 Cypher: Find divisions sharing most concepts

```cypher
MATCH (c:Concept)-[:appears_in]->(d1:Division), (c)-[:appears_in]->(d2:Division)
WHERE d1 <> d2
WITH d1, d2, count(DISTINCT c) AS shared
RETURN d1.name, d2.name, shared ORDER BY shared DESC LIMIT 20
```

### 4.3 SPARQL: Datasets with coverage weight ≥ 2 in division 33

```sparql
PREFIX qf: <https://quant.finance/kg/>
SELECT ?dataset ?provider WHERE {
  ?dataset a qf:Dataset ;
           qf:discussed_in [ qf:division "Division33" ; qf:weight ?w ] ;
           qf:provider ?provider .
  FILTER(?w >= 2)
}
```

---

## 5. Co-occurrence Computation Methodology

### 5.1 Definition

Two concepts $c_i$ and $c_j$ co-occur in division $d$ if both appear in at least one file within $d$. The co-occurrence count is:

$$C_{ij} = \sum_{d \in D} \mathbb{1}[c_i \in d \land c_j \in d]$$

where $D$ is the set of all divisions.

### 5.2 Normalization

Raw co-occurrence counts favor ubiquitous concepts (e.g., "risk" appears everywhere). Normalized measures:

| Measure | Formula | Interpretation |
|---------|---------|----------------|
| Jaccard | $\frac{|c_i \cap c_j|}{|c_i \cup c_j|}$ | Overlap relative to union |
| Cosine | $\frac{|c_i \cap c_j|}{\sqrt{|c_i||c_j|}}$ | Normalized by frequency |
| PMI | $\log\frac{P(c_i,c_j)}{P(c_i)P(c_j)}$ | Pointwise mutual information |
| Lift | $\frac{P(c_i,c_j)}{P(c_i)P(c_j)}$ | Association strength |

For corpus-scale analysis (74 divisions), Jaccard is most interpretable.

### 5.3 Hub vs. Bridge Concepts

| Role | Definition | Example |
|------|-----------|---------|
| Hub | Appears in many divisions | "Volatility" (10+ divisions) |
| Bridge | Connects otherwise-distant divisions | "Machine Learning" links 15↔16↔33 |
| Cluster | Tightly co-occurring group | {GARCH, volatility, time series} |
| Peripheral | Appears in 1–2 divisions | "SABR" (05, 06 only) |

### 5.4 Community Detection

Applying Louvain community detection to the concept co-occurrence graph reveals natural clusters:

| Community | Concepts |
|-----------|----------|
| Derivatives/Vol | Black-Scholes, Heston, SABR, volatility, Greeks, hedging |
| Portfolio/Risk | CAPM, VaR, expected shortfall, diversification, Sharpe |
| Microstructure | Bid-ask, order flow, price impact, liquidity, LOB |
| ML/Data | Neural nets, feature engineering, alternative data, NLP |
| Macro/Intl | Exchange rates, interest rates, trade, inflation |
| Credit/Fixed Income | CDS, bonds, spreads, duration, convexity |
| Crypto/DeFi | Blockchain, smart contracts, AMMs, stablecoins |

## 6. Maintenance

The co-occurrence matrix should be regenerated whenever divisions are added or significantly expanded. The dataset-division mapping is stable unless new divisions are added. Both are maintained in the master knowledge graph file (`00_MASTER_KNOWLEDGE_GRAPH.md`) and this file.

Canonical references: corpus-internal (see master KG); concept co-occurrence methodology adapted from bibliometric coupling analysis.
