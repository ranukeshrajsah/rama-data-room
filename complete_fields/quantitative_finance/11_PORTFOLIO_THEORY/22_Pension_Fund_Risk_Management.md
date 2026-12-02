---
title: "25 — Pension Fund Risk Management and Liability Hedging"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/22_Pension_Fund_Risk_Management.md
document_type: document
last_reviewed: 2026-11-30
---
# 25 — Pension Fund Risk Management and Liability Hedging

## 25.1 Pension Fund Risk Framework

Pension funds face two types of risk: (i) asset risk (the risk that
investments underperform), and (ii) liability risk (the risk that
liabilities grow faster than assets). The surplus — assets minus
liabilities — is the key metric; surplus risk is the volatility of
the surplus.

### 25.1.1 Funding ratio

The funding ratio is assets / liabilities. A ratio >1 means the fund
is overfunded; <1 means underfunded. The goal is to maintain a
healthy funding ratio while minimizing surplus risk.

### 25.1.2 Surplus risk

Surplus risk is the volatility of the surplus:

$$\sigma_S^2 = \sigma_A^2 + \sigma_L^2 - 2\rho_{AL}\sigma_A\sigma_L,$$

where $\sigma_A$ is asset volatility, $\sigma_L$ is liability
volatility, and $\rho_{AL}$ is the correlation between assets and
liabilities. If assets and liabilities are perfectly correlated and
have the same duration, surplus risk is zero — the fund is fully
hedged.

## 25.2 Liability Hedging

### 25.2.1 Duration matching

Match the duration of assets to the duration of liabilities. If
liabilities have a duration of 15 years, hold bonds with a duration
of 15 years. This immunizes the surplus against parallel shifts in
the yield curve.

### 25.2.2 Cash-flow matching

Match the timing and amount of asset cash flows to liability payments.
This is typically achieved with a laddered bond portfolio or cash-
flow-matched derivatives.

### 25.2.3 LDI strategies

LDI (liability-driven investing) combines duration matching with
growth assets to generate surplus return while controlling surplus
risk. The optimal LDI portfolio balances hedging (to reduce surplus
risk) and return-seeking (to increase surplus).

## 25.3 Pension Fund Asset Allocation

### 25.3.1 Traditional allocation

Traditional pension funds allocate 60–70% to equities and 30–40% to
bonds, seeking equity returns with bond stability. This approach has
high surplus risk because equities and liabilities are weakly
correlated.

### 25.3.2 LDI allocation

LDI funds allocate 40–60% to bonds (duration-matched to liabilities)
and 40–60% to growth assets (equities, alternatives). This reduces
surplus risk while maintaining return potential.

### 25.3.3 Risk parity allocation

Risk parity allocates capital to equalize risk contribution across
asset classes. For pension funds, this means allocating more to
bonds (which have lower volatility) and less to equities — a
lower-risk, lower-return approach.

## 25.4 References

- Leibowitz & Bova, "Pension funds: liability-driven investing",
  *Journal of Portfolio Management* 32(1), 2005.
- Vitagliano, "Liability-driven investing: a guide to modern pension
  risk management", *Journal of Portfolio Management* 36(4), 2010.
- Ang & Bekaert, "Regime switches in interest rates", *Journal of
  Business & Economic Statistics* 20(2), 2002.
- Dempster, Medani, Zhou, "Embedded option pricing for constant
  maturity swaps", *Journal of Computational Finance* 14(4), 2011.
