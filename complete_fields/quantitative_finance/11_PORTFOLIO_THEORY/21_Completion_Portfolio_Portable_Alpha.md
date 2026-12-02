---
title: "21 — Completion Portfolios and Portable Alpha"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/21_Completion_Portfolio_Portable_Alpha.md
document_type: document
last_reviewed: 2026-11-30
---
# 21 — Completion Portfolios and Portable Alpha

## 21.1 Completion Portfolios

A completion portfolio is a portfolio that completes an investor's
existing holdings to achieve a target allocation. If an investor
already holds a concentrated position (e.g., employer stock, inherited
assets), the completion portfolio adds the missing pieces to achieve
diversification.

### 21.1.1 The completion problem

Given existing holdings $\mathbf{w}_0$ and target allocation
$\mathbf{w}^*$, the completion portfolio $\mathbf{w}_c$ solves:

$$\min_{\mathbf{w}_c} \text{Risk}(\mathbf{w}_0 + \mathbf{w}_c)
\quad \text{s.t.} \quad \mathbf{w}_0 + \mathbf{w}_c = \mathbf{w}^*,$$

where Risk is typically variance or tracking error. The completion
portfolio may have large positions in assets that hedge the existing
holdings.

### 21.1.2 Applications

- **Employer stock**: employees who hold concentrated employer stock
  use completion portfolios to diversify.
- **Inherited assets**: heirs who inherit concentrated portfolios use
  completion portfolios to achieve diversification.
- **Active overlays**: investors who hold index funds use completion
  portfolios to add active tilts.

## 21.2 Portable Alpha

Portable alpha separates the alpha (excess return) from the beta
(market exposure) of an investment strategy. The investor earns the
alpha while maintaining their desired market exposure through a
separate beta overlay.

### 21.2.1 The portable alpha framework

The portable alpha strategy:

1. **Alpha source**: invest in an active strategy (e.g., hedge fund,
   active manager) that generates excess return.
2. **Beta overlay**: use futures or swaps to achieve the desired
   market exposure (e.g., 100% equity beta).
3. **Result**: the investor earns the active return plus the market
   return, with controlled risk.

### 21.2.2 Implementation

- **Futures overlay**: use equity index futures to achieve beta
  exposure; the alpha source can be any active strategy.
- **Swap overlay**: use total return swaps to achieve beta exposure;
  more flexible but introduces counterparty risk.
- **Cash management**: invest the collateral in short-term instruments
  to earn additional return.

### 21.2.3 Portable alpha in practice

Portable alpha is used by: (i) pension funds seeking active returns
with controlled beta, (ii) endowments seeking to enhance returns on
core holdings, and (iii) fund-of-funds seeking to add alpha to index
portfolios.

## 21.3 References

- Brinson, Hood, Beebower, "Determinants of portfolio performance",
  *Financial Analysts Journal* 42(4), 1986.
- Clarke, de Silva, Thorley, "Portfolio management and performance
  attribution", *Journal of Portfolio Management* 28(4), 2002.
- Maginn, Tuttle, McLeavey, *The Handbook of Portfolio Management*,
  Wiley, 2007.
