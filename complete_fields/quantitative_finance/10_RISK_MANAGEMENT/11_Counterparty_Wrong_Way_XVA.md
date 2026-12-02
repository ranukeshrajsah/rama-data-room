---
title: "11 — Counterparty Risk, Wrong-Way Risk, and XVA in Portfolio Context"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/11_Counterparty_Wrong_Way_XVA.md
document_type: document
last_reviewed: 2026-11-30
---
# 11 — Counterparty Risk, Wrong-Way Risk, and XVA in Portfolio Context

## 11.1 Counterparty Risk in Portfolio Management

Counterparty risk is the risk that a trading counterparty defaults on
its obligations. For a portfolio manager, this arises from: (i) OTC
derivatives (swaps, options, forwards), (ii) repo and securities lending,
(iii) prime brokerage agreements, and (iv) clearing members. The 2008
crisis demonstrated that counterparty risk can be as significant as
market risk — Lehman's failure froze $40B+ of collateral and derivatives.

### 11.1.1 Exposure measurement

Counterparty exposure is the potential loss if the counterparty defaults.
It depends on: (i) the current mark-to-market value of the position,
(ii) the potential future exposure (PFE) — the maximum expected exposure
over the life of the contract, and (iii) the recovery rate in default.

The standard measure is **EEPE (Expected Exposure at Default)** or
**PFE (Potential Future Exposure)**:

$$\text{PFE} = \text{Percentile}_{95\%}(\text{Exposure at } t),$$

where exposure at time $t$ is $\max(V_t, 0) + \text{Collateral}(t)$.

### 11.1.2 Mitigation

- **Netting**: ISDA Master Agreements allow netting of exposures across
  contracts, reducing net exposure.
- **Collateral**: CSA (Credit Support Annex) requires posting of
  collateral (cash or securities) to cover exposure; daily margin calls
  reduce PFE.
- **Clearing**: central clearing (CCP) interposes a clearinghouse
  between counterparties, reducing bilateral exposure but introducing
  CCP risk.
- **Diversification**: spread exposure across multiple counterparties
  to reduce concentration risk.

## 11.2 Wrong-Way Risk

Wrong-way risk occurs when exposure to a counterparty is positively
correlated with the counterparty's credit quality — i.e., the counterparty
is most likely to default exactly when the exposure is highest. This
amplifies losses beyond what independent models predict.

### 11.2.1 Types

- **General wrong-way risk**: the counterparty's credit quality is
  correlated with systematic risk factors (e.g., a bank exposed to a
  counterparty that is short the bank's stock).
- **Specific wrong-way risk**: the exposure is directly linked to the
  counterparty's credit quality (e.g., a CDS on the counterparty itself,
  or a loan to a company that is also a derivative counterparty).

### 11.2.2 Modeling

Wrong-way risk is modeled by making the counterparty's default intensity
$\lambda(t)$ dependent on the exposure drivers:

$$\lambda(t) = \lambda_0(t) \cdot \exp(\beta \cdot \text{Exposure}(t)),$$

where $\beta > 0$ captures the wrong-way correlation. This increases
expected exposure and CVA (credit valuation adjustment) for wrong-way
exposures.

## 11.3 XVA: The Valuation Adjustments

XVA is the umbrella term for valuation adjustments that account for
counterparty risk and funding:

- **CVA (Credit Valuation Adjustment)**: the expected loss from
  counterparty default; CVA = EPE × LGD × PD.
- **DVA (Debit Valuation Adjustment)**: the benefit to the firm from
  its own default risk; DVA = EPE × LGD × PD (own).
- **FVA (Funding Valuation Adjustment)**: the cost of funding the
  position; FVA = EPE × funding spread.
- **MVA (Margin Valuation Adjustment)**: the cost of posting margin;
  MVA = EPE × margin funding spread.
- **KVA (Capital Valuation Adjustment)**: the cost of regulatory
  capital; KVA = EPE × capital charge.

The total XVA is the sum of these adjustments; it can be a significant
fraction of the derivative's value for long-dated or illiquid trades.

### 11.3.1 CVA calculation

The standard CVA formula:

$$\text{CVA} = \text{LGD} \sum_{t=1}^T \text{EE}(t) \times
\text{PD}(t) \times \text{DF}(t),$$

where EE is expected exposure, PD is probability of default in period
$t$, DF is discount factor, and LGD is loss given default. CVA is
computed by simulation (Monte Carlo) over the life of the trade.

## 11.4 Portfolio-Level Counterparty Risk

For a portfolio of OTC derivatives, counterparty risk is managed at
the portfolio level:

- **Exposure aggregation**: net exposures across all trades with each
  counterparty; ISDA netting reduces gross to net exposure.
- **Concentration limits**: limit exposure to any single counterparty
  to a fraction of capital (e.g., 10% of tier-1 capital).
- **Stress testing**: simulate counterparty defaults and market moves;
  measure the impact on portfolio value.
- **Wrong-way monitoring**: identify and limit wrong-way exposures;
  apply higher CVA charges.

## 11.5 References

- Gregory, *The xVA Challenge: Counterparty Risk, Funding, Collateral,
  and Capital*, Wiley, 2015.
- Brigo, Morini, Pallavicini, "Counterparty risk under collateralization
  with rehypothecation and netting", *Mathematical Finance* 23(4), 2013.
- Gregory, *Counterparty Credit Risk and Credit Value Adjustment*, Wiley,
  2009.
- Basel Committee, "The application of Basel II to trading activities
  and the treatment of double default effects", 2010.
