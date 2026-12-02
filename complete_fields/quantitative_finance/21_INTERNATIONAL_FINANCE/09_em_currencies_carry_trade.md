---
title: "21.09 — Emerging Market Currencies, Carry Trade, and Currency Investment"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/21_INTERNATIONAL_FINANCE/09_em_currencies_carry_trade.md
document_type: document
last_reviewed: 2026-11-30
---
# 21.09 — Emerging Market Currencies, Carry Trade, and Currency Investment

## 1. Emerging Market Currencies: Characteristics and Risks

Emerging market (EM) currencies — those of developing economies — differ
fundamentally from developed market (DM) currencies in their risk
characteristics, return drivers, and investment implications. EM currencies
exhibit higher volatility, lower liquidity, greater exposure to commodity
prices and global risk sentiment, and higher crash risk. Yet they also offer
the highest interest rates globally, making them the primary target of the
carry trade.

This chapter examines EM currency characteristics, the carry trade strategy
and its risks, currency investment strategies (momentum, value, PPP), and
the role of EM currencies in global portfolios.

## 2. EM Currency Characteristics

### 2.1 Volatility and crashes

EM currencies exhibit:

- **Higher volatility** — daily volatility 1.5–3× DM currencies.
- **Fat tails** — excess kurtosis 5–15 vs 3–5 for DM.
- **Crash risk** — sudden, large depreciations (e.g., TRY -30% in 2018,
  ARS -50% in 2018, ZAR -20% in 2020).
- **Jump risk** — discrete devaluations and regime changes.

**Examples of EM currency crises:**

- **1997 Asian crisis:** THB -50%, KRW -40%, IDR -80%.
- **1998 Russian crisis:** RUB -70%.
- **2001 Argentine crisis:** ARS -70% (devaluation + default).
- **2013 Taper Tantrum:** BRL -15%, INR -10%, ZAR -15%.
- **2018 Turkey crisis:** TRY -30%.
- **2020 COVID:** ZAR -20%, BRL -25%, MXN -25%.

### 2.2 Return drivers

EM currency returns are driven by:

- **Interest differentials** — higher rates attract carry trade flows.
- **Commodity prices** — commodity exporters (BRL, NOK, AUD) benefit from
  commodity booms; importers (INR, TRY, ZAR) suffer.
- **Global risk sentiment** — risk-on → EM currency appreciation; risk-off
  → depreciation.
- **Domestic fundamentals** — growth, inflation, fiscal policy, political
  stability.
- **Central bank policy** — rate differentials, intervention, reserves.

### 2.3 Liquidity and market structure

EM currency markets are less liquid than DM:

- **Wider spreads** — 5–20 pips for major EM pairs vs 1–2 for EUR/USD.
- **Lower turnover** — EM currencies account for ~15% of FX turnover
  (BIS 2022) vs ~85% for DM.
- **Onshore/offshore split** — many EM currencies have restricted offshore
  trading (NDFs — non-deliverable forwards).
- **Capital controls** — many EM countries maintain controls on outflows.

## 3. The Carry Trade

### 3.1 Strategy mechanics

The carry trade exploits the UIP puzzle: borrow in low-interest-rate
currencies (JPY, CHF, EUR), invest in high-interest-rate currencies (EM,
AUD, NZD). UIP predicts the high-yield currency will depreciate by the
interest differential; empirically, it doesn't — generating positive
excess returns.

**Implementation:**

1. Borrow $100M in JPY at 0.1%.
2. Convert to BRL at spot.
3. Invest in Brazilian bonds yielding 10%.
4. After 1 year, convert back to JPY at spot.
5. Repay JPY loan.

**Expected return:** Interest differential (~9.9%) minus expected BRL
depreciation. If BRL depreciates less than 9.9%, the trade profits.

### 3.2 Historical performance

The carry trade has been profitable on average but with severe crashes:

- **Average return:** ~4–6% per year (varies by period and currency basket).
- **Sharpe ratio:** ~0.5–0.8 (unadjusted for crash risk).
- **Crash risk:** Aug 2008 (BRL -30%, ZAR -30%), 2013 Taper Tantrum,
  2015 China devaluation, 2018 Turkey crisis, 2020 COVID.

**Key finding:** Carry returns are positively skewed in normal times but
have severe negative skew in crises — the trade earns small gains steadily
and loses large amounts suddenly.

### 3.3 Risk factors

- **Crash risk** — sudden, large depreciations erase years of gains.
- **Leverage** — carry trades are typically levered (borrow to amplify).
- **Correlation risk** — EM currencies are highly correlated in crises
  (all depreciate together).
- **Liquidity risk** — EM markets can freeze in crises.
- **Policy risk** — capital controls, intervention, political instability.

### 3.4 Carry trade variants

- **G10 carry** — long AUD, NZD; short JPY, CHF. Lower returns, lower risk.
- **EM carry** — long BRL, MXN, ZAR, TRY; short JPY, USD. Higher returns,
  higher risk.
- **Commodity carry** — long commodity exporters (AUD, NOK, CAD); short
  importers (JPY, CHF, EUR).
- **Smart carry** — weight by volatility, momentum, or value signals.

## 4. Currency Investment Strategies

### 4.1 Momentum

Buy currencies that have appreciated, sell currencies that have
depreciated:

- **Lookback:** 1–12 months.
- **Rebalance:** Monthly.
- **Performance:** Positive returns historically but with drawdowns in
  reversals.

**Mechanism:** Momentum reflects gradual information diffusion, central
bank policy persistence, and investor herding.

### 4.2 Value (PPP-based)

Buy undervalued currencies (real exchange rate below PPP), sell
overvalued currencies:

- **Measure:** Real exchange rate deviation from PPP.
- **Lookback:** 3–5 years (PPP convergence is slow).
- **Performance:** Weak short-term, stronger long-term.

**Limitations:** PPP deviations can persist for decades; value signals
have poor timing.

### 3.3 PPP-based value (continued)

### 4.4 Risk parity / volatility targeting

Weight currencies by inverse volatility to equalize risk contributions:

- **Measure:** 60-day realized volatility.
- **Rebalance:** Monthly.
- **Performance:** Reduces drawdowns, improves Sharpe ratio.

## 5. EM Currencies in Global Portfolios

### 5.1 Diversification benefits

EM currencies offer diversification because:

- **Low correlation** with DM equity/bond returns.
- **High yield** — carry provides return pickup.
- **Different risk drivers** — commodity prices, political risk.

**Empirical correlations:**

- EM currencies vs MSCI World: ~0.2–0.4.
- EM currencies vs DM bonds: ~0.1–0.3.
- EM currencies vs commodities: ~0.4–0.6.

### 5.2 Portfolio construction

**Typical EM currency allocation:**

- **Developed market portfolios:** 5–15% EM currencies.
- **Global macro funds:** 20–50% EM currencies.
- **Dedicated EM currency funds:** 100% EM currencies.

**Implementation:**

- **Spot FX** — direct currency exposure.
- **FX forwards** — synthetic exposure.
- **EM bond funds** — currency-hedged or unhedged.
- **EM equity funds** — currency exposure embedded in equity returns.

### 5.3 Currency hedging for EM assets

When investing in EM equities/bonds, decide whether to hedge currency:

- **Unhedged:** Earn EM currency returns (carry + appreciation/depreciation).
- **Hedged:** Remove currency risk, earn only local asset returns.

**Empirical finding:** For EM equities, unhedged returns are higher on
average (EM currencies tend to depreciate less than interest differentials
suggest — the carry trade logic applies to EM currencies too).

## 6. Risk Management for EM Currency Strategies

### 6.1 Position sizing

- **Volatility targeting** — size positions to target constant volatility.
- **Maximum position limits** — cap exposure to any single currency.
- **Correlation limits** — cap exposure to correlated currency baskets.

### 6.2 Stop-losses and hedging

- **Stop-losses** — exit positions after X% loss.
- **Tail hedging** — buy options on EM currencies for crash protection.
- **Diversification** — spread across multiple EM currencies.

### 6.3 Monitoring and rebalancing

- **Daily monitoring** — track positions, P&L, risk metrics.
- **Weekly rebalancing** — adjust positions to target weights.
- **Event monitoring** — elections, central bank meetings, data releases.

## 7. Worked Example: EM Carry Trade

**Portfolio:** $10M capital, 3× leverage.

**Positions:**

- Long BRL: $4M (40%)
- Long MXN: $3M (30%)
- Long ZAR: $2M (20%)
- Long TRY: $1M (10%)

**Funding:** Borrow $20M in JPY at 0.1%.

**Interest rates:**

- BRL: 10%
- MXN: 9%
- ZAR: 8%
- TRY: 15%
- JPY: 0.1%

**Expected carry:**

- BRL: $4M × 9.9% = $396k
- MXN: $3M × 8.9% = $267k
- ZAR: $2M × 7.9% = $158k
- TRY: $1M × 14.9% = $149k
- **Total carry:** $970k/year

**Currency risk:** If BRL depreciates 15%, MXN 10%, ZAR 15%, TRY 20%:

- BRL loss: $4M × -15% = -$600k
- MXN loss: $3M × -10% = -$300k
- ZAR loss: $2M × -15% = -$300k
- TRY loss: $1M × -20% = -$200k
- **Total FX loss:** -$1.4M

**Net result:** $970k - $1.4M = -$430k (loss).

**Key insight:** Carry profits are easily wiped out by currency depreciation.
Risk management is essential.

## 8. Key References

- Lustig, H. and Verdelhan, A., "The Cross-Section of Foreign Currency
  Risk Premia and Consumption Growth Risk," *American Economic Review*
  97(1), 2007.
- Burnside, E., Eichenbaum, M., and Rebelo, S., "Carry Trade and Momentum
  in Currency Markets," *Annual Review of Financial Economics* 3, 2011.
- Menkhoff, L., Sarno, L., Schmeling, M., and Schrimpf, A., "Currency
  Momentum Strategies," *Journal of Financial Economics* 106(3), 2012.
- Asness, C. S., Moskowitz, T. J., and Pedersen, L. H., "Value and
  Momentum Everywhere," *Journal of Finance* 68(3), 2013.
- BIS Triennial Central Bank Survey (2022) — FX turnover data.
- IMF Annual Report on Exchange Arrangements and Exchange Restrictions.
