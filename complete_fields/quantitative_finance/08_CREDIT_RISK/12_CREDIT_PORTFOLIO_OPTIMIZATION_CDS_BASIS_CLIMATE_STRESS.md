---
title: "08.12 Credit Portfolio Optimization, CDS Basis, Wrong-Way Risk Deep Dive, and Climate Stress Testing"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/12_CREDIT_PORTFOLIO_OPTIMIZATION_CDS_BASIS_CLIMATE_STRESS.md
document_type: document
last_reviewed: 2026-11-30
---
# 08.12 Credit Portfolio Optimization, CDS Basis, Wrong-Way Risk Deep Dive, and Climate Stress Testing

## 1. Introduction

This file extends credit risk into portfolio-level analytics: (i) **credit portfolio optimization** — constructing portfolios subject to concentration, rating, and sector constraints; (ii) **CDS basis trading** — arbitrage between cash bonds and CDS; and (iii) **climate stress testing** — quantitative frameworks for transition and physical risk. Canonical references: CreditMetrics (JP Morgan); Gregory (Counterparty Credit Risk); NGFS climate scenarios.

## 2. Credit Portfolio Optimization

### 2.1 Problem formulation

Minimize portfolio credit risk subject to return and constraints:

$$\min_w \; \sigma_{\text{credit}}(w) \quad \text{s.t.} \quad \mu^T w \ge r_{\text{target}}, \; w_i \ge 0, \; \sum_i w_i = 1, \; w_i \le w_{\max}$$

Credit risk measured by:

- **Expected loss (EL)**: $\sum_i w_i \text{PD}_i \text{LGD}_i \text{EAD}_i$.
- **Unexpected loss (UL)**: $\sqrt{\text{UL}^T \Sigma \text{UL}}$ where $\Sigma$ is asset correlation matrix.
- **VaR/CVaR**: quantile of loss distribution.

### 2.2 Concentration constraints

Typical constraints:

- **Single name**: $w_i \le 5\%$ of portfolio.
- **Sector**: $w_{\text{sector}} \le 25\%$.
- **Rating**: $w_{\text{BBB}} \le 40\%$, $w_{\text{BB}} \le 10\%$.
- **Country**: $w_{\text{country}} \le 15\%$.

### 2.3 Correlation modeling

Asset return correlation $\rho_{ij}$ drives unexpected loss. For credit portfolios, use:

- **Asset correlation**: equity return correlation.
- **Default correlation**: default event correlation (lower than asset correlation).
- **Factor models**: single-factor (market), multi-factor (sector, country).

**Worked example 2.1.** Portfolio of 50 corporate bonds, avg PD 1%, LGD 40%, avg asset correlation 0.3. EL = 50 × 2% × 1% × 40% = 0.4% of portfolio. UL ≈ EL × sqrt(1 + (n-1)ρ) = 0.4% × sqrt(1 + 49×0.3) = 0.4% × 3.9 = 1.56% — diversification reduces UL but correlation limits it.







## 3. CDS Basis Trading

### 3.1 Basis definition

The **CDS basis** is the difference between CDS spread and bond spread:

$$\text{basis} = s_{\text{CDS}} - s_{\text{bond}}$$

where $s_{\text{bond}}$ is the bond's spread to risk-free (Z-spread or asset swap spread).

### 3.2 Basis trade mechanics

- **Negative basis** (CDS < bond spread): buy bond + buy CDS protection → collect spread difference.
- **Positive basis** (CDS > bond spread): buy CDS + short bond → collect spread difference.

**Worked example 3.1.** Bond spread = 200bps, CDS spread = 180bps → basis = -20bps. Buy $10M bond, buy $10M CDS protection → collect 20bps = $20k/year risk-free-ish (if no default). If default: bond loses principal, CDS pays out → hedged.

### 3.3 Basis risks

- **Cheapest-to-deliver**: CDS protection allows delivery of any eligible bond → basis risk.
- **Funding costs**: long bond requires funding → affects net return.
- **Liquidity**: CDS and bond markets have different liquidity.
- **Counterparty risk**: CDS counterparty risk not fully hedged.

## 4. Wrong-Way Risk Deep Dive

### 4.1 Specific vs. general WWR

- **Specific WWR**: exposure directly linked to counterparty credit (e.g., CDS on counterparty itself).
- **General WWR**: exposure correlated with counterparty credit through common factors.

### 4.2 Quantitative modeling

For exposure $E_t$ and default intensity $\lambda_t$:

$$\text{CVA}_{\text{WWR}} = (1-R) \int_0^T \mathbb{E}[E_t \lambda_t] D(t) dt$$

Under independence: $\mathbb{E}[E_t \lambda_t] = \mathbb{E}[E_t] \mathbb{E}[\lambda_t]$. Under WWR:

$$\mathbb{E}[E_t \lambda_t] = \mathbb{E}[E_t]\mathbb{E}[\lambda_t] + \text{Cov}(E_t, \lambda_t)$$

The covariance term can be significant for correlated exposures.

### 4.3 WWR in practice

- **Financial institutions**: exposure to clients trading their own securities.
- **Commodities**: exposure to producers whose credit depends on commodity prices.
- **Sovereigns**: exposure to countries whose debt is denominated in foreign currency.

## 5. Climate Stress Testing

### 5.1 NGFS scenarios

| Scenario | Carbon price 2030 | GDP impact | Transition risk |
|---|---|---|---|
| Orderly | $50/ton | -2% | Low |
| Disorderly | $150/ton | -5% | High |
| Hot house | $0 | -1% short-term, -10% long-term | Physical risk |

### 5.2 Climate credit risk model

For a loan portfolio, adjust PD/LGD by sector exposure:

$$\text{PD}_{\text{adjusted}} = \text{PD}_{\text{base}} \times (1 + \beta_{\text{transition}} \cdot \Delta P_{\text{carbon}} + \beta_{\text{physical}} \cdot \Delta E_{\text{weather}})$$

where $\beta$ are sector-specific sensitivities.

**Worked example 5.1.** Bank has $10\text{B}$ fossil fuel exposure. Under disorderly scenario, carbon price rises $100/ton → PD increases 2.5× → expected loss increases from $200M to $500M → capital requirement increases $300M.

### 5.3 Climate stress test methodology

1. **Scenario selection**: NGFS orderly/disorderly/hot house.
2. **Exposure mapping**: map loans to climate-sensitive sectors.
3. **Risk factor shocks**: carbon price, energy prices, physical damage.
4. **Loss estimation**: PD/LGD adjustments, collateral haircuts.
5. **Capital assessment**: CET1 ratio impact, capital shortfall.

## 6. Canonical References

- JP Morgan CreditMetrics (1997).
- Gregory, J. (2015). *Counterparty Credit Risk and Credit Value Adjustment*.
- Basel Committee (2023). *Basel III: Finalising post-crisis reforms*.
- NGFS (2023). *Climate Scenarios for central banks and supervisors*.
- Acharya, Pedersen, Philippon, Richardson (2011). *Measuring Systemic Risk*.

## 7. Exercises

1. Portfolio of 30 bonds, avg PD 1.5%, LGD 45%, correlation 0.25. Compute EL, UL, and 99% VaR.
2. CDS basis: bond spread 250bps, CDS 230bps, $20M notional. Compute annual carry and break-even default probability.
3. WWR: bank exposure to hedge fund trading bank's stock. Bank stock falls 40% → exposure increases 30%, bank PD increases 2×. Quantify CVA impact.
4. Climate stress: $5B commercial real estate exposure in flood zone. Under hot house scenario, physical damage increases LGD by 20%. Compute incremental loss.
