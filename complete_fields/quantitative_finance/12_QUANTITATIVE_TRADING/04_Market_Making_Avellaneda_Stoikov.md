---
title: "04 — Market Making Models: Avellaneda-Stoikov and Beyond"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/04_Market_Making_Avellaneda_Stoikov.md
document_type: document
last_reviewed: 2026-11-30
---
# 04 — Market Making Models: Avellaneda-Stoikov and Beyond

## 4.1 The Market Maker's Problem

A market maker provides liquidity by continuously quoting bid and ask
prices, earning the bid-ask spread on each round-trip trade. The challenge:
quoting too tight → adverse selection (informed traders pick off stale
quotes); quoting too wide → few trades. The market maker must balance
spread capture against inventory risk — the risk of accumulating a
one-sided position that moves against them.

The Avellaneda-Stoikov (2008) model is the canonical framework for
optimal market making. It treats market making as an optimal control
problem: choose bid/ask spreads to maximize expected utility of terminal
wealth, accounting for inventory risk and adverse selection.

## 4.2 The Avellaneda-Stoikov Model

### 4.2.1 Setup

The market maker quotes bid $S^b$ and ask $S^a$ around a reference price
$S_t$ (typically the mid-price). The spread is $S^a - S^b = 2\delta$ where
$\delta$ is the half-spread. Trades arrive as Poisson processes with
intensity $\lambda(\\delta)$ that decreases with spread — wider spreads
→ fewer trades.

The market maker's inventory $q_t$ evolves as:

$$dq_t = dN^a_t - dN^b_t,$$

where $N^a$ and $N^b$ are the counting processes for ask and bid fills.
The cash account $X_t$ evolves as:

$$dX_t = S^a_t dN^a_t - S^b_t dN^b_t.$$

The market maker's wealth is $W_t = X_t + q_t S_t$. The objective is to
maximize expected utility of terminal wealth:

$$\max_{\delta^a,\delta^b} \mathbb{E}[-e^{-\gamma W_T}],$$

where $\gamma$ is risk aversion.

### 4.2.2 The reservation price

The key insight: the market maker's reservation price (the price at which
they are indifferent to trading) is not the mid-price but is adjusted for
inventory risk:

$$r(s, q, t) = s - q\gamma\sigma^2(T-t),$$

where $s$ is the mid-price, $q$ is inventory, $\gamma$ is risk aversion,
$\sigma$ is volatility, and $T-t$ is time to horizon. When inventory is
positive ($q > 0$), the reservation price is below mid — the market maker
wants to sell; when inventory is negative, the reservation price is above
mid — they want to buy.

### 4.2.3 The optimal spread

The optimal half-spread is

$$\delta^* = \frac{1}{\gamma}\ln\left(1 + \frac{\gamma}{k}\right)
+ \frac{1}{2}\gamma\sigma^2(T-t),$$

where $k$ is the order-arrival intensity parameter. The spread has two
components: (i) a base spread that compensates for adverse selection
and provides profit, and (ii) an inventory-risk premium that increases
with inventory and time to horizon.

### 4.2.4 The optimal quotes

The optimal bid and ask prices are

$$S^{b*} = r - \delta^*, \quad S^{a*} = r + \delta^*.$$

The reservation price shifts with inventory, and the spread widens with
risk aversion, volatility, and time to horizon.

## 4.3 Extensions and Practical Implementation

### 4.3.1 Multi-asset market making

The basic model is single-asset; extensions to multiple assets account
for cross-asset correlations and inventory risk across the portfolio.
The optimal quotes for each asset depend on the total portfolio inventory
and the correlation structure.

### 4.3.2 Adverse selection and toxicity

The basic model assumes all trades are equally informative. In reality,
some trades are "toxic" — informed traders who know the true price. Market
makers use order-flow toxicity metrics (e.g., VPIN, order-flow imbalance)
to widen spreads when toxicity is high and tighten when it is low.

### 4.3.3 Queue position and fill probability

The model assumes fills are Poisson; in reality, fills depend on queue
position at the best bid/ask. Market makers must model queue dynamics —
the probability of being filled depends on order size, queue length, and
cancellation rates.

### 4.3.4 High-frequency implementation

In practice, market makers use the Avellaneda-Stoikov framework as a
starting point but add: (i) real-time volatility estimates (EWMA or
GARCH), (ii) order-flow signals (toxicity, imbalance), (iii) queue
models, and (iv) machine-learning-based spread optimization.

## 4.4 Alternative Market-Making Models

- **Glosten-Milgrom (1985)**: sequential trade model; the market maker
  updates beliefs about the true price based on trade direction.
- **Kyle (1985)**: strategic trader model; the market maker sets prices
  to extract information from order flow.
- **Ho-Stoll (1981)**: inventory-based model; the market maker adjusts
  quotes to control inventory.
- **Guéant-Lehalle-Fernandez-Tapia (2013)**: extension of Avellaneda-
  Stoikov with more realistic order-arrival processes.

## 4.5 Market Making in Crypto

Crypto market makers face unique challenges: 24/7 trading, extreme
volatility, fragmented liquidity across exchanges, and regulatory
uncertainty. The Avellaneda-Stoikov framework applies but requires:
(i) exchange-specific volatility estimates, (ii) cross-exchange
arbitrage signals, (iii) funding-rate considerations for perpetual
futures, and (iv) stablecoin depeg risk management.

## 4.6 References

- Avellaneda & Stoikov, "High-frequency trading in a limit order book",
  *Quantitative Finance* 8(3), 2008.
- Glosten & Milgrom, "Bid, ask and transaction prices in a specialist
  market with heterogeneously informed traders", *Journal of Financial
  Economics* 14(1), 1985.
- Kyle, "Continuous auctions and insider trading", *Econometrica* 53(6),
  1985.
- Ho & Stoll, "Optimal dealer pricing under transactions and return
  uncertainty", *Journal of Financial Economics* 9(1), 1981.
- Guéant, Lehalle, Fernandez-Tapia, "Dealing with the inventory risk:
  a solution to the market making problem", *Mathematics and Financial
  Economics* 7(4), 2013.
