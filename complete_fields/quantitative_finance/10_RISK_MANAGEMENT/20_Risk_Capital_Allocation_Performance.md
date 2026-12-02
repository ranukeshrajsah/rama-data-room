---
title: "20 — Risk-Based Capital Allocation and Performance Measurement"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/20_Risk_Capital_Allocation_Performance.md
document_type: document
last_reviewed: 2026-11-30
---
# 20 — Risk-Based Capital Allocation and Performance Measurement

## 20.1 The Capital Allocation Problem

Banks and financial institutions must allocate capital across business
lines, desks, and products. The allocation determines which businesses
are profitable (return on capital exceeds hurdle rate) and which are
unprofitable (return on capital below hurdle rate). The goal: maximize
firm-wide return on capital subject to risk constraints.

### 20.1.1 Regulatory vs. economic capital

- **Regulatory capital**: the minimum capital required by regulators
  (Basel III); determined by risk-weighted assets and leverage ratios.
- **Economic capital**: the capital required to support the firm's
  risk profile at a target solvency level; determined by internal
  risk models.

The two can differ significantly; economic capital is used for
internal decision-making, regulatory capital for compliance.

### 20.1.2 Capital allocation methods

- **Proportional allocation**: allocate capital in proportion to
  risk-weighted assets or VaR; simple but ignores diversification.
- **Euler allocation**: allocate capital based on marginal contribution
  to firm-wide risk; accounts for diversification.
- **Shapley allocation**: allocate capital based on the Shapley value
  from cooperative game theory; fair but computationally intensive.
- **Scenario-based allocation**: allocate capital based on stress
  scenario losses; intuitive but less precise.






## 20.2 Return on Capital Metrics

### 20.2.1 RAROC and RORAC

- **RAROC (Return on Risk-Adjusted Capital)**: return divided by
  economic capital; measures risk-adjusted performance.
- **RORAC (Return on Risk-Adjusted Capital)**: same concept but
  sometimes computed on regulatory capital.
- **ROE (Return on Equity)**: return divided by accounting equity;
  the traditional measure but ignores risk.

### 20.2.2 EVA and MVA

- **EVA (Economic Value Added)**: NOPAT minus cost of capital;
  the dollar version of RAROC.
- **MVA (Market Value Added)**: market value minus book value;
  measures value creation for shareholders.

## 20.3 Performance Measurement

### 20.3.1 Risk-adjusted returns

- **Sharpe ratio**: excess return over risk-free rate divided by
  volatility; the standard risk-adjusted return measure.
- **Sortino ratio**: excess return divided by downside deviation;
  focuses on downside risk.
- **Calmar ratio**: annualized return divided by maximum drawdown;
  focuses on tail risk.
- **Information ratio**: active return divided by tracking error;
  measures active management skill.

### 20.3.2 Attribution

- **Brinson attribution**: decomposes return into allocation,
  selection, and interaction effects.
- **Factor attribution**: decomposes return into factor exposures
  and residual alpha.
- **Carino attribution**: adjusts attribution for cash flows.

## 20.4 References

- Basel Committee, "International Convergence of Capital Measurement
  and Capital Standards", 2004.
- Matzner, Smirnov, Siefert, "Credit risk assessment using economic
  capital modelling", *Journal of Risk* 3(2), 2000.
- Tasche, "Capital allocation to business units and sub-portfolios:
  the Euler principle", 2008.
- Grinold & Kahn, *Active Portfolio Management*, McGraw-Hill, 2000.
