---
title: "Career-Path Skill Graph & Prerequisite Chains"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/34_KNOWLEDGE_GRAPH/05_CAREER_SKILL_AND_PREREQUISITE_GRAPHS.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Career-oriented graph layers: role definitions, skill requirements, prerequisite chains for learning paths, and progression routes for quantitative finance careers."
---
# Career-Path Skill Graph & Prerequisite Chains

**Status:** Deep (first pass)
**Scope:** Career-oriented graph layers: role definitions, skill requirements, prerequisite chains for learning paths, and progression routes for quantitative finance careers.

---

## 1. Career Roles in Quantitative Finance

### 1.1 Role Taxonomy

| Role | Primary Focus | Typical Background | Key Skills |
|------|--------------|-------------------|------------|
| Quantitative Researcher | Model development, alpha research | PhD Math/Physics/CS/Finance | Stochastic calculus, statistical learning, programming |
| Quantitative Trader/Strategist | Execution, signal implementation | MS/PhD + industry | Programming, market microstructure, risk |
| Risk Manager | VaR, stress testing, model validation | MS Finance/Math/Engineering | Risk models, regulatory knowledge, communication |
| Data Scientist/ML Engineer | Alternative data, ML pipelines | MS CS/Stats/Math | ML, data engineering, domain knowledge |
| Portfolio Manager | Investment decisions, client communication | CFA + experience | Asset allocation, macro, client management |
| Quant Developer | Production systems, low-latency | BS/MS CS/Engineering | C++/Rust/Python, systems, networking |
| Derivatives Trader | Options/structured products | Finance + math | Volatility, Greeks, exotics |
| Quant Analyst (Sell-side) | Research, model validation | MS/PhD | Broad quant knowledge, communication |
| Algo Execution Trader | TCA, implementation shortfall | Finance/CS | Microstructure, optimization |
| Compliance/Model Risk | SR 11-7, model governance | Finance/Engineering | Regulation, audit, documentation |

### 1.2 Career Progression DAG

```mermaid
graph TD
    BS[BS Math/Physics/CS] --> MS[MS/PhD Quant Finance/Math/Stats]
    MS --> QR[Quantitative Researcher]
    MS --> QT[Quantitative Trader]
    MS --> RM[Risk Manager]
    MS --> DS[Data Scientist]
    MS --> QD[Quant Developer]
    BS --> FT[Finance/Accounting Track]
    FT --> CFA[CFA Charterholder]
    CFA --> AM[Asset Manager/PM]
    CFA --> Analyst[Buy-side Analyst]
    QR --> SR[Senior QR / Head of Research]
    QT --> PM[Portfolio Manager]
    RM --> CRO[Chief Risk Officer]
    DS --> MLE[ML Engineer / AI Lead]
    QD --> Arch[Low-Latency Architect]
    FT --> IB[Investment Banking]
    IB --> QR2[Quant Finance Transition]
    QR --> HedgeFund[Hedge Fund QR]
    HedgeFund --> PM2[PM at Hedge Fund]
```

---

## 2. Skill Graph by Role

### 2.1 Quantitative Researcher

```mermaid
graph TD
    A[Stochastic Calculus] --> B[Asset Pricing Theory]
    C[Probability Theory] --> B
    C --> D[Statistical Inference]
    D --> E[Empirical Asset Pricing]
    F[Programming: Python/R] --> G[Backtesting]
    F --> H[Data Analysis]
    I[Machine Learning] --> J[Alternative Data]
    B --> K[Factor Models]
    E --> K
    G --> L[Research Pipeline]
    H --> L
    K --> M[Alpha Generation]
    J --> M
    M --> N[Publication / Internal Research]
```

| Skill | Prerequisites | Depth Required |
|-------|---------------|----------------|
| Stochastic calculus | Real analysis, probability | Expert |
| Time series econometrics | Statistics, linear algebra | Expert |
| Machine learning | Statistics, programming | Advanced |
| Programming (Python) | CS fundamentals | Expert |
| Financial markets knowledge | — | Advanced |
| Research methodology | Statistics | Expert |

### 2.2 Quantitative Trader

| Skill | Prerequisites | Depth |
|-------|---------------|-------|
| Market microstructure | Probability, statistics | Advanced |
| Programming (Python/C++) | CS fundamentals | Expert |
| Risk management | Portfolio theory | Advanced |
| Execution algorithms | Optimization, microstructure | Expert |
| Product knowledge | Derivatives, fixed income | Advanced |

### 2.3 Risk Manager

| Skill | Prerequisites | Depth |
|-------|---------------|-------|
| Risk models (VaR, ES) | Probability, statistics | Expert |
| Regulatory frameworks | Finance, law | Advanced |
| Stress testing | Scenario analysis | Advanced |
| Communication | — | Expert |
| Programming | Data analysis | Intermediate |

### 2.4 Data Scientist / ML Engineer

| Skill | Prerequisites | Depth |
|-------|---------------|-------|
| Machine learning | Statistics, linear algebra | Expert |
| Data engineering | CS, databases | Advanced |
| Domain knowledge | Finance | Intermediate |
| NLP/computer vision | ML, programming | Advanced |
| Cloud infrastructure | DevOps | Advanced |

---

## 3. Prerequisite Chains for Learning Paths

### 3.1 Path A: Mathematical Foundations → Quant Researcher

```text
1. Linear Algebra (vectors, matrices, eigenvalues)
   ↓
2. Real Analysis (limits, continuity, measure theory basics)
   ↓
3. Probability Theory (random variables, distributions, expectation)
   ↓
4. Mathematical Statistics (inference, hypothesis testing, MLE)
   ↓
5. Stochastic Processes (Brownian motion, martingales, SDEs)
   ↓
6. Financial Mathematics (asset pricing, derivatives)
   ↓
7. Empirical Asset Pricing (factor models, anomalies)
   ↓
8. Machine Learning for Finance (optional but increasingly required)
```

**Estimated time**: 2–4 years for PhD-level; 1–2 years for MS-level with prior math background.

### 3.2 Path B: Finance → Risk Manager

```text
1. Corporate Finance / Investments
   ↓
2. Fixed Income / Derivatives (product knowledge)
   ↓
3. Risk Management (VaR, expected shortfall, stress testing)
   ↓
4. Regulatory Frameworks (Basel, SR 11-7, CCAR)
   ↓
5. Model Validation & Governance
   ↓
6. Communication & Reporting
```

### 3.3 Path C: CS → Quant Developer

```text
1. Data Structures & Algorithms
   ↓
2. Systems Programming (C++/Rust)
   ↓
3. Computer Architecture & Networking
   ↓
4. Databases & Time-Series Storage
   ↓
5. Low-Latency Programming (kernel bypass, FPGA basics)
   ↓
6. Financial Domain Knowledge (markets, instruments, regulations)
   ↓
7. Production Systems & DevOps
```

### 3.4 Path D: Generalist → Portfolio Manager

```text
1. Economics / Finance Fundamentals
   ↓
2. Asset Allocation & Portfolio Theory
   ↓
3. Macroeconomics & Monetary Policy
   ↓
4. Sector & Security Analysis
   ↓
5. Behavioral Finance & Market Psychology
   ↓
6. Client Communication & Manager Selection
```

---

## 4. Skill Dependency Graph (Cross-Role)

```mermaid
graph TD
    subgraph Foundations
        LA[Linear Algebra]
        Calc[Calculus]
        Prob[Probability]
        Stats[Statistics]
        Prog[Programming]
    end
    subgraph Intermediate
        TS[Time Series]
        Stoch[Stochastic Processes]
        FinMath[Financial Math]
        ML[Machine Learning]
        Micro[Market Microstructure]
    end
    subgraph Advanced
        AssetPrice[Asset Pricing]
        RiskModels[Risk Models]
        Derivatives[Derivatives Pricing]
        RegTech[Regulatory Technology]
        NLP[NLP for Finance]
        AltData[Alternative Data]
    end
    subgraph Expert
        QR[Quant Research]
        Risk[Risk Management]
        Trading[Trading Strategies]
        Dev[Quant Development]
        PM[Portfolio Management]
    end
    LA --> Stoch & ML & RiskModels
    Calc --> Stoch & FinMath
    Prob --> Stoch & AssetPrice & RiskModels & TS
    Stats --> TS & ML & AltData
    Prog --> ML & NLP & Dev
    TS --> AltData & NLP
    Stoch --> FinMath & Derivatives & AssetPrice
    FinMath --> Derivatives & AssetPrice
    ML --> AltData & NLP
    Micro --> Trading
    AssetPrice --> QR & PM
    RiskModels --> Risk
    Derivatives --> Trading
    RegTech --> Risk
    AltData --> QR
    NLP --> QR
    QR --> Expert_QR[Expert QR]
    Risk --> Expert_Risk[Expert Risk]
    Trading --> Expert_Trading[Expert Trading]
    Dev --> Expert_Dev[Expert Dev]
    PM --> Expert_PM[Expert PM]
```

---

## 5. Career Transition Paths

| From | To | Bridge Skills Needed | Typical Time |
|------|-----|---------------------|--------------|
| Software Engineer | Quant Developer | Finance domain, low-latency | 6–12 months |
| Data Scientist | Quant Researcher | Stochastic calculus, asset pricing | 1–2 years |
| Financial Analyst | Quant Trader | Programming, microstructure | 1–2 years |
| Academic (Physics/Math) | Quant Researcher | Finance knowledge, programming | 6–12 months |
| Risk Analyst | Risk Manager | Advanced models, regulation | 2–3 years |
| IB Analyst | Quant Finance | Math/stats, programming | 1–2 years |
| PM | Quant Researcher | Programming, ML | 1–2 years |
| Auditor/Compliance | Model Risk | Quant models, SR 11-7 | 2–3 years |

---

## 6. Geographic & Institutional Variations

| Region | Key Employers | Notable Focus |
|--------|---------------|---------------|
| US | Jane Street, Citadel, Two Sigma, DE Shaw, Renaissance, Bridgewater, AQR | HFT, statistical arbitrage, macro |
| UK | G-Research, XTX Markets, Man Group, GSA Capital, Winton | ML-driven, European markets |
| Europe | Deutsche Bank, UBS, SocGen, BNP Paribas quant desks | Banking quants, risk |
| Asia | Jump, Tower, Optiver (Singapore), Squarepoint | HFT, market making |
| Hedge funds | Citadel, Millennium, Point72, D.E. Shaw | Multi-strategy pods |

**Credential patterns**: PhD from top-50 program for QR roles; MS for trading/dev; CFA for PM/analyst paths; FRM for risk roles.

## 7. Certifications & Credentials

| Credential | Focus | Career Value |
|------------|-------|-------------|
| CFA (Chartered Financial Analyst) | Investments, ethics, portfolio mgmt | Essential for AM/analyst paths |
| FRM (Financial Risk Manager) | Risk management, VaR, regulation | Essential for risk roles |
| CQF (Certificate in Quantitative Finance) | Math/stats/ML for finance | Strong for QR transitions |
| CAIA (Chartered Alternative Investment Analyst) | Private markets, hedge funds | Useful for alternatives |
| PRM (Professional Risk Manager) | Operational/credit risk | GARP alternative to FRM |
| PhD (Math/Physics/Stats/CS) | Research-level math | Gold standard for QR |
| MS (Financial Engineering/Mathematical Finance) | Applied quant | Common QR entry |

### 7.1 Credential → Role Mapping

| Credential | Best-Fit Roles |
|------------|----------------|
| PhD + quant finance | Quantitative Researcher, Head of Research |
| MS FE/MFE | Quantitative Researcher, Quant Trader, Risk Manager |
| CFA | Portfolio Manager, Analyst, Wealth Manager |
| FRM | Risk Manager, CRO track |
| CQF | Career-changer into QR, Data Scientist |
| CAIA | Private Markets, Hedge Fund Analyst |

## 8. Interview Preparation Graph

Quant interviews test specific skill clusters:

```mermaid
graph TD
    subgraph Technical
        A[Probability & Statistics]
        B[Linear Algebra]
        C[Stochastic Processes]
        D[Derivatives Pricing]
        E[Market Microstructure]
        F[Programming]
    end
    subgraph Brain_Teasers
        G[Probability Puzzles]
        H[Expected Value]
        I[Game Theory]
        J[Estimation]
    end
    subgraph Finance_Knowledge
        K[Asset Pricing]
        L[Risk Management]
        M[Market Structure]
        N[Regulations]
    end
    A --> B & C
    C --> D
    D --> E
    F --> AllTech[All Technical Roles]
    G --> H
    H --> I & J
    K --> L
    L --> M
    M --> N
```

| Interview Type | Typical Questions | Preparation Focus |
|----------------|-------------------|-------------------|
| QR (research) | Stochastic calculus, empirical methods, programming | PhD-level math + coding |
| QT (trading) | Market making, execution, risk | Microstructure + practical |
| Risk | VaR, stress testing, regulation | FRM curriculum + models |
| Dev | C++/Python, systems, low-latency | LeetCode + systems design |
| PM | Asset allocation, macro, behavioral | CFA + market knowledge |

## 9. Compensation Benchmarks (Approximate)

| Role | Entry (US) | Mid (US) | Senior/Lead |
|------|-----------|----------|-------------|
| Quant Researcher | $150–250k | $250–500k | $500k–2M+ (HF) |
| Quant Trader | $150–300k | $300–600k | $600k–2M+ |
| Risk Manager | $120–180k | $180–300k | $300–500k |
| Quant Developer | $130–200k | $200–350k | $350–600k |
| Data Scientist | $120–180k | $180–300k | $300–500k |
| Portfolio Manager | $150–250k + bonus | $250–500k + bonus | $500k–5M+ |

*Note: hedge fund compensation is heavily bonus-driven; figures are total comp estimates and vary widely by firm, location, and performance.*

## 10. Networking & Career Development

| Activity | Value |
|----------|-------|
| QuantNet/QuantStart forums | Community, interview prep, job postings |
| Wilmott forums | Derivatives-focused community |
| LinkedIn quant groups | Industry news, job leads |
| Conference attendance (QuantCon, Risk.net events) | Networking, cutting-edge research |
| Open-source contributions | GitHub quant libraries, Kaggle competitions |
| Blog/research writing | Visibility, thought leadership |
| Internal mobility | Banks often have QR↔trading↔risk rotations |

Canonical references: "A Career in Quantitative Finance" (Aaron Brown); QuantNet/QuantStart curricula; Wilmott Institute materials.
