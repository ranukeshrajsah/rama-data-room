---
title: "21 — Liquidity-Adjusted Risk Measures and Market Impact Modeling"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/21_Liquidity_Adjusted_Risk_Measures.md
document_type: document
last_reviewed: 2026-11-30
---
# 21 — Liquidity-Adjusted Risk Measures and Market Impact Modeling

## 21.1 The Liquidity Adjustment Problem

Standard risk measures (VaR, ES) assume positions can be liquidated
instantly at current prices. In reality, liquidation takes time and
moves prices against the seller. Liquidity-adjusted risk measures
incorporate the cost and time of liquidation into the risk estimate.

### 21.1.1 Liquidity-adjusted VaR (LaVaR)

LaVaR augments VaR with a liquidity-risk premium:

$$\text{LaVaR} = \text{VaR} + \text{Liquidity risk premium},$$

where the premium is the expected cost of liquidating the portfolio
over a stressed horizon. The premium depends on: (i) position sizes
relative to market liquidity, (ii) bid-ask spreads, (iii) market
impact, and (iv) liquidation horizon.

### 21.1.2 LaVaR calculation

For a portfolio of $N$ positions, the liquidity premium is approximately

$$\text{Liquidity premium} \approx \sum_i \left(\frac{S_i}{2}Q_i +
Y_i\sigma_i\sqrt{\frac{Q_i}{V_i}}Q_i\right),$$

where $S_i$ is the bid-ask spread, $Q_i$ is the position size, $V_i$
is daily volume, $\sigma_i$ is volatility, and $Y_i$ is the impact
coefficient. The first term is the spread cost; the second is the
market-impact cost.


## 21.2 Market Impact Models

### 21.2.1 The square-root law

The standard model for market impact is the **square-root law**:

$$I(Q) \approx Y \cdot \sigma \cdot \sqrt{\frac{Q}{V}},$$

where $I(Q)$ is the price impact (as a fraction of price), $Q$ is the
trade size, $V$ is daily volume, $\sigma$ is daily volatility, and
$Y \approx 0.5$–$1$ is a calibration constant. The square-root
scaling reflects that large orders are split and executed over time,
and that liquidity is replenished.

### 21.2.2 Linear vs. square-root impact

- **Linear impact**: $I(Q) \propto Q$; appropriate for small trades
  in illiquid markets.
- **Square-root impact**: $I(Q) \propto \sqrt{Q}$; appropriate for
  large trades in liquid markets.
- **Concave impact**: $I(Q) \propto Q^\alpha$ with $\alpha < 1$;
  the general form that nests linear and square-root.

### 21.2.3 Temporary vs. permanent impact

- **Temporary impact**: the price impact that reverts after the trade;
  reflects the cost of providing liquidity.
- **Permanent impact**: the price impact that persists after the trade;
  reflects information revealed by the trade.

The Almgren-Chriss model separates these: permanent impact is linear
in trading rate, temporary impact is linear in trading rate squared.

## 21.3 Liquidity Horizons

FRTB assigns liquidity horizons of 10, 20, 40, 60, and 120 days to
different risk factors. The liquidity horizon is the time required to
liquidate the position at acceptable cost. Longer horizons → higher
capital requirements.

### 21.3.1 Liquidity horizon assignment

- **10 days**: highly liquid assets (major equity indices, government
  bonds, major currencies).
- **20 days**: liquid assets (large-cap equities, investment-grade
  credit).
- **40 days**: moderately liquid assets (small-cap equities, high-
  yield credit).
- **60 days**: illiquid assets (structured products, some EM assets).
- **120 days**: very illiquid assets (exotic derivatives, private
  assets, NMRFs).

## 21.4 References

- Almgren, Thum, Hauptmann, Li, "Direct estimation of equity market
  impact", *Risk* 18(7), 2005.
- Almgren & Chriss, "Optimal execution of portfolio transactions",
  *Journal of Risk* 3(2), 2001.
- Basel Committee, "Minimum Capital Requirements for Market Risk"
  (FRTB), 2016.
- Gatheral, "No-dynamic-arbitrage and market impact", *Quantitative
  Finance* 10(7), 2010.
