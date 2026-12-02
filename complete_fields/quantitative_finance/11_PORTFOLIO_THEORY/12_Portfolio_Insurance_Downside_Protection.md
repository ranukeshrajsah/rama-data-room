---
title: "12 — Portfolio Insurance and Downside Protection"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/12_Portfolio_Insurance_Downside_Protection.md
document_type: document
last_reviewed: 2026-11-30
---
# 12 — Portfolio Insurance and Downside Protection

## 12.1 The Need for Portfolio Insurance

Portfolio insurance seeks to limit downside losses while preserving
upside potential — analogous to insurance on a house or car. The
motivation: investors are loss-averse (Kahneman & Tversky), and large
drawdowns can force selling at the worst time or cause abandonment of
the strategy.

### 12.1.1 The cost of insurance

Insurance is not free — it costs either in the form of option premiums
(explicit insurance) or reduced upside (implicit insurance via
rebalancing rules). The question is whether the cost is justified by
the protection.





## 12.2 Explicit Portfolio Insurance

### 12.2.1 Protective puts

Buy put options on the portfolio or its components to limit downside.
A 5% out-of-the-money put on the S&P 500 costs ~1–2% annually; it
provides protection below the strike but expires worthless if the
market rises.

### 12.2.2 Collars

Combine a protective put (long put) with a covered call (short call)
to reduce the cost of insurance. The collar limits both downside
(protected by the put) and upside (capped by the call) — it's a
"participate but don't exceed" strategy.

### 12.2.3 Put spreads

Buy a put at a higher strike and sell a put at a lower strike to
reduce the cost of insurance. The put spread provides protection
in a specific range but leaves extreme losses unprotected.

### 12.2.4 Tail hedging

Buy deep out-of-the-money puts or variance swaps to protect against
tail events (crashes, crises). Tail hedges are expensive (negative
carry) but provide protection against extreme losses that other
strategies miss.

## 12.3 Implicit Portfolio Insurance

### 12.3.1 Constant proportion portfolio insurance (CPPI)

CPPI maintains a fixed proportion of the portfolio in risky assets
and the rest in safe assets. When the risky sleeve grows, more is
shifted to safe; when it falls, more is shifted to risky. This creates
a "ratchet" effect: losses are limited because the risky allocation
decreases as losses mount.

The CPPI formula: risky weight $= \min(\text{multiplier} \times
\text{cushion}, 1)$, where cushion = (portfolio value - floor) /
portfolio value and floor is the minimum acceptable value.

### 12.3.2 Drawdown control

Reduce exposure when drawdowns exceed thresholds. For example,
reduce equity exposure by 50% when the portfolio is down 10% from
peak; restore when it recovers. This is a simple, effective form of
implicit insurance.

### 12.3.3 Volatility targeting

Reduce exposure when volatility rises, increase when it falls.
This provides implicit insurance because high volatility often
precedes losses; the strategy deleverages before the worst losses.

## 12.4 The Cost-Benefit Analysis

Portfolio insurance is most valuable when:

- **Drawdowns are large and persistent**: insurance protects against
  losses that would force selling or abandonment.
- **Rebalancing is costly**: implicit insurance via rebalancing rules
  is cheaper than explicit options.
- **The investor is loss-averse**: the psychological benefit of
  avoiding large losses may justify the cost.

Portfolio insurance is least valuable when:

- **Markets trend upward**: insurance costs are wasted in bull
  markets.
- **Drawdowns are short-lived**: quick recoveries make insurance
  unnecessary.
- **The investor can tolerate volatility**: sophisticated investors
  may prefer to ride out drawdowns rather than pay for insurance.

## 12.5 References

- Perold & Sharpe, "Dynamic strategies for asset allocation", *Financial
  Analysts Journal* 44(1), 1988.
- Black & Jones, "Simplifying portfolio insurance", *Journal of
  Portfolio Management* 14(4), 1988.
- Estep & Kritzman, "The spectrum of portfolio insurance: beyond
  portfolio insurance", *Journal of Portfolio Management* 14(4), 1988.
- Kaminski & Lo, "When do stop-loss rules stop losses?", *Journal of
  Financial Markets* 17(2), 2014.
