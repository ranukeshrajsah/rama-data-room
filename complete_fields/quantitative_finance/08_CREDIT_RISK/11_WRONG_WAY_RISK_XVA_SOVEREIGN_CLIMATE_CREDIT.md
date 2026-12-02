---
title: "08.11 Wrong-Way Risk, XVA Credit Components, Sovereign Credit, and Climate Credit Risk"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/11_WRONG_WAY_RISK_XVA_SOVEREIGN_CLIMATE_CREDIT.md
document_type: document
last_reviewed: 2026-11-30
---
# 08.11 Wrong-Way Risk, XVA Credit Components, Sovereign Credit, and Climate Credit Risk

## 1. Introduction and Notation

This file deepens credit risk into four advanced areas: (i) **wrong-way risk (WWR)** — the dangerous correlation between exposure and counterparty credit quality; (ii) **XVA credit components** — CVA, DVA, FVA, and their capital treatment; (iii) **sovereign credit** — unique risk characteristics of government debt; and (iv) **climate credit risk** — transition and physical risk impacts on credit portfolios. Canonical references: Gregory (Counterparty Credit Risk); Basel III/IV; NGFS climate scenarios.

## 2. Wrong-Way Risk (WWR)

### 2.1 Definition and types

**Wrong-way risk** occurs when exposure to a counterparty increases as the counterparty's credit quality deteriorates — the opposite of the usual assumption that exposure and credit quality are independent.

Types:

- **Specific WWR**: exposure directly linked to counterparty's credit (e.g., CDS on the counterparty itself, wrong-way in a CDS portfolio).
- **General WWR**: exposure correlated with counterparty credit through common risk factors (e.g., a bank's exposure to a corporate whose credit is tied to the bank's own sector).

### 2.2 Quantitative modeling

For a portfolio with exposure $E_t$ and counterparty default intensity $\lambda_t$, the CVA with WWR is

$$\text{CVA}_{\text{WWR}} = (1-R) \int_0^T \mathbb{E}[E_t \cdot \lambda_t \cdot D(t)] \, dt$$

where $D(t)$ is discount factor. Under independence, $\mathbb{E}[E_t \lambda_t] = \mathbb{E}[E_t] \mathbb{E}[\lambda_t]$; under WWR, the covariance term matters:

$$\mathbb{E}[E_t \lambda_t] = \mathbb{E}[E_t]\mathbb{E}[\lambda_t] + \text{Cov}(E_t, \lambda_t)$$

**Worked example 2.1.** A bank has $100\text{M}$ exposure to a hedge fund that trades the bank's own stock. If the bank's stock falls 50%, the hedge fund's exposure to the bank increases (margin calls) AND the bank's credit deteriorates → WWR. CVA underestimates risk by ignoring the positive covariance between exposure and default intensity.

### 2.3 Mitigants

- **Credit triggers**: terminate trades if counterparty rating falls below threshold.
- **Collateral calls**: require collateral proportional to exposure.
- **Netting**: reduce gross exposure via close-out netting.
- **CDS hedges**: buy protection on the counterparty.


## 3. XVA Credit Components

### 3.1 CVA, DVA, FVA

- **CVA (Credit Valuation Adjustment)**: expected loss from counterparty default = $(1-R) \int \mathbb{E}[E_t \lambda_t] D(t) dt$.
- **DVA (Debit Valuation Adjustment)**: gain from own default = $(1-R_{\text{own}}) \int \mathbb{E}[E_t \lambda_{\text{own},t}] D(t) dt$ — controversial, creates "own-credit" gains.
- **FVA (Funding Valuation Adjustment)**: cost of funding the hedge = $\int \mathbb{E}[E_t] (s_t - r_t) D(t) dt$ where $s_t$ is funding spread.

### 3.2 Basel capital treatment

Under Basel III, CVA capital charge covers counterparty credit risk in derivatives. DVA is **excluded from regulatory capital** (conservative). FVA is included in accounting P&L but not Basel capital.

### 3.3 XVA as a portfolio problem

XVA is nonlinear and path-dependent — it cannot be decomposed per-trade. Banks must run **XVA engines** (e.g., Murex, Calypso, AcadiaSoft) that simulate exposure, credit, and funding jointly under market scenarios.

**Worked example 3.1.** A bank has $10\text{B}$ derivatives exposure, average counterparty spread 100bps, own spread 80bps, funding spread 50bps. Approximate annual CVA ≈ $10\text{B} \times 1\% \times 0.6 = $60M; DVA ≈ $48M; FVA ≈ $50M. Net XVA cost ≈ $62M/year — material for ROE.

## 4. Sovereign Credit Risk

### 4.1 Unique characteristics

- **No bankruptcy regime**: sovereigns cannot be liquidated; restructuring is political.
- **Currency mismatch**: foreign-currency debt creates original sin problem.
- **Senior/junior structure**: domestic vs. external debt, official vs. private creditors.
- **GDP-linked instruments**: GDP warrants, state-contingent debt.

### 4.2 Sovereign credit models

- **Structural**: sovereign balance sheet (assets = tax base, liabilities = debt) — similar to Merton but with political risk.
- **Reduced form**: default intensity from rating/macro factors.
- **Fiscal sustainability**: debt dynamics $b_{t+1} = (1+r_g)b_t - s_t$ where $r_g$ is real interest-growth differential, $s_t$ primary surplus.

**Worked example 4.1.** Debt/GDP = 120%, real interest rate = 3%, growth = 1%, primary balance = -2%. Debt dynamics: $b_{t+1} = (1 + 0.03 - 0.01) \times 1.2 - (-0.02) = 1.224$ → debt grows 2.4%/yr → unsustainable without adjustment.

### 4.3 Sovereign CDS and restructuring

Sovereign CDS spreads reflect default probability + recovery uncertainty. Restructuring outcomes vary: Argentina 2020 (~55% haircut), Greece 2012 (~50%), Ecuador 2020 (~60%). Recovery rates are highly uncertain → sovereign credit is **fat-tailed**.

## 5. Climate Credit Risk

### 5.1 Transition risk

Risk from policy/technology shifts toward low-carbon economy:

- **Stranded assets**: fossil fuel reserves, carbon-intensive infrastructure.
- **Policy risk**: carbon taxes, regulations, divestment.
- **Technology risk**: renewable cost declines, EV adoption.

### 5.2 Physical risk

Risk from climate change impacts:

- **Acute**: hurricanes, floods, wildfires.
- **Chronic**: sea level rise, temperature increase, drought.

### 5.3 Quantitative climate credit models

**NGFS scenarios** provide standardized pathways:

- **Orderly**: early policy action, smooth transition.
- **Disorderly**: delayed action, abrupt transition.
- **Hot house**: no policy, severe physical risk.

For credit portfolios, climate risk adds a **scenario-dependent PD/LGD adjustment**:

$$\text{PD}_{\text{climate}} = \text{PD}_{\text{baseline}} \times (1 + \beta_{\text{transition}} \cdot \Delta T + \beta_{\text{physical}} \cdot \Delta E)$$

where $\Delta T$ is temperature change, $\Delta E$ is extreme weather frequency.

**Worked example 5.1.** A bank has $50\text{B}$ exposure to fossil fuel companies. Under NGFS "disorderly" scenario, carbon price rises to $200/ton by 2030 → stranded assets → PD increases 3×. Expected credit loss increases from $500M to $1.5B — material for capital planning.

### 5.4 Climate stress testing

Central banks (ECB, BoE, Fed) run climate stress tests: banks model loan losses under climate scenarios, assess capital adequacy. Results show transition risk concentrated in energy, transport, real estate; physical risk in agriculture, insurance, coastal real estate.

## 6. Canonical References

- Gregory, J. (2015). *Counterparty Credit Risk and Credit Value Adjustment*, 2nd ed.
- Basel Committee (2023). *Basel III: Finalising post-crisis reforms*.
- NGFS (2023). *Climate Scenarios for central banks and supervisors*.
- Acharya, Pedersen, Philippon, Richardson (2011). *Measuring Systemic Risk*, Review of Financial Studies.
- EBA/ECB climate stress test reports (2022–2024).
- Duffie & Singleton (2003). *Credit Risk*, Princeton.

## 7. Exercises

1. A bank has $500M exposure to a counterparty whose credit is correlated with the bank's own sector (WWR). How much should CVA be adjusted vs. independence assumption?
2. Compute CVA, DVA, FVA for a $5B derivatives book with 80bps counterparty spread, 60bps own spread, 40bps funding spread.
3. Sovereign debt dynamics: debt/GDP 100%, r=4%, g=2%, primary balance -3%. Is debt sustainable? What adjustment needed?
4. Climate stress test: $20B fossil fuel exposure, baseline PD 2%, LGD 40%. Under disorderly scenario PD triples. Compute incremental expected loss and capital impact.
