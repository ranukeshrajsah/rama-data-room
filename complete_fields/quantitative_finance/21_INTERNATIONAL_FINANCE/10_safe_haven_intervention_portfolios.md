---
title: "21.10 — Safe Haven Currencies, FX Intervention, and International Portfolio Theory"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/21_INTERNATIONAL_FINANCE/10_safe_haven_intervention_portfolios.md
document_type: document
last_reviewed: 2026-11-30
evidence: "During crises (2008, 2020, 2022), USD appreciates sharply"
---
# 21.10 — Safe Haven Currencies, FX Intervention, and International Portfolio Theory

## 1. Safe Haven Currencies and Flight to Quality

In times of global financial stress, investors flock to "safe haven"
currencies — currencies that appreciate (or depreciate less) during crises.
The canonical safe havens are the US dollar (USD), Japanese yen (JPY), and
Swiss franc (CHF), though the ranking varies by crisis type. Understanding
safe haven dynamics is essential for currency risk management and crisis
hedging.

This chapter covers safe haven currency characteristics, the determinants
of safe haven status, FX intervention by central banks, and international
portfolio theory (home bias, liquidity, diversification).

## 2. Safe Haven Currencies

### 2.1 The USD as the ultimate safe haven

The US dollar is the world's reserve currency and the ultimate safe haven:

- **Reserve currency status** — ~58% of global reserves held in USD (IMF
  COFER 2023).
- **Deep liquidity** — largest FX market, ~$2 trillion/day turnover.
- **Safe assets** — US Treasuries are the world's safest large asset class.
- **Network effects** — dollar invoicing in trade, commodity pricing.

**Evidence:** During crises (2008, 2020, 2022), USD appreciates sharply
against most currencies. The DXY (Dollar Index) rose ~25% in 2022 as the
Fed hiked rates and global risk-off intensified.

### 2.2 The JPY as a safe haven

The Japanese yen is the second-most important safe haven:

- **Low interest rates** — BOJ kept rates near zero for decades, making
  JPY the primary funding currency for carry trades.
- **Current account surplus** — Japan runs persistent trade surpluses.
- **Institutional repatriation** — Japanese investors repatriate foreign
  assets during crises.
- **Safe haven status** — JPY appreciates during global risk-off episodes.

**Evidence:** JPY appreciated ~20% against USD in 2008 and ~10% in 2020.
The carry trade unwind (long high-yield, short JPY) amplifies JPY
appreciation during crises.

### 2.3 The CHF as a safe haven

The Swiss franc is a smaller but important safe haven:

- **Political stability** — Swiss neutrality, strong institutions.
- **Fiscal discipline** — low debt, budget surpluses.
- **Safe haven status** — CHF appreciated during eurozone crisis (2010–12)
  and global risk-off episodes.

**Evidence:** CHF appreciated ~30% against EUR during the eurozone crisis.
The SNB's 2015 de-pegging (removing the EUR/CHF floor at 1.20) caused a
~30% instantaneous appreciation — a warning about safe haven dynamics.

### 2.4 Other safe havens

- **Gold** — not a currency but a safe haven asset; central banks hold
  gold reserves.
- **CAD** — commodity currency with safe haven properties during oil crises.
- **NOK** — oil exporter, safe haven during commodity shocks.

## 3. Determinants of Safe Haven Status

### 3.1 Economic fundamentals

- **Low inflation** — price stability preserves purchasing power.
- **Fiscal discipline** — low debt, budget surpluses.
- **Current account surplus** — less dependent on foreign financing.
- **Strong institutions** — rule of law, independent central bank.

### 3.2 Financial market depth

- **Liquid markets** — ability to absorb large flows.
- **Safe assets** — government bonds with low default risk.
- **Stable banking system** — no banking crises.

### 3.3 Network effects

- **Reserve currency status** — network effects make USD the default safe haven.
- **Trade invoicing** — commodities priced in USD.
- **Financial center status** — London, NY, Tokyo.

### 3.4 Crisis type dependence

Safe haven status varies by crisis type:

- **Global risk-off** (2008, 2020): USD, JPY, CHF all appreciate.
- **US-specific crisis** (2008): USD initially depreciates, then appreciates
  as Fed cuts rates and global flight to safety.
- **Eurozone crisis** (2010–12): CHF appreciates, USD mixed.
- **Commodity shock** (2020): NOK, CAD appreciate (oil exporters).

## 4. FX Intervention

### 4.1 Types of intervention

Central banks intervene in FX markets to:

- **Smooth volatility** — prevent excessive exchange rate movements.
- **Defend pegs** — maintain fixed exchange rates.
- **Manage competitiveness** — prevent overvaluation/undervaluation.
- **Build reserves** — accumulate foreign exchange reserves.

**Sterilized vs unsterilized:**

- **Unsterilized** — intervention changes money supply (affects monetary
  policy).
- **Sterilized** — intervention offset by open market operations (no
  monetary policy impact).

### 4.2 Intervention effectiveness

**Evidence is mixed:**

- **Short-run effectiveness** — intervention can move exchange rates
  temporarily (hours to days).
- **Long-run ineffectiveness** — fundamental determinants dominate over
  weeks to months.
- **Success depends on** — size of intervention, market conditions,
  credibility of central bank.

**Examples:**

- **SNB 2015** — abandoned EUR/CHF floor at 1.20; CHF appreciated ~30%.
- **BOJ interventions** — multiple attempts to weaken JPY; limited
  long-run success.
- **PBoC interventions** — managed yuan appreciation/depreciation;
  gradual approach.

### 4.3 Intervention costs

- **Opportunity cost** — reserves invested in low-yielding assets.
- **Sterilization cost** — interest differential between domestic and
  foreign assets.
- **Political cost** — accusations of currency manipulation.

### 4.4 Currency manipulation accusations

The US Treasury monitors currency manipulation by trading partners:

- **Criteria:** Large trade surplus with US, current account surplus >3%
  of GDP, persistent one-sided FX intervention.
- **Consequences:** Diplomatic pressure, potential tariffs.

**Examples:** China (managed yuan), Japan (yen weakness), Switzerland
(safe haven franc).

## 5. International Portfolio Theory

### 5.1 The international CAPM

The international Capital Asset Pricing Model extends CAPM to global
markets:

$$E[R_i] - R_f = \beta_i (E[R_m] - R_f) + \gamma_i (E[R_{fx}] - R_f),$$

where $\beta_i$ is exposure to global market risk and $\gamma_i$ is
exposure to currency risk. Empirically, currency risk is not priced
consistently — the international CAPM has limited explanatory power.

### 5.2 Home bias

Investors hold disproportionately large allocations to domestic assets:

- **US investors:** ~70% domestic equities despite US being ~40% of global
  market cap.
- **Japanese investors:** ~90% domestic bonds.
- **European investors:** ~60% domestic equities.

**Explanations:**

- **Familiarity** — investors prefer what they know.
- **Information advantage** — better information about domestic assets.
- **Regulatory barriers** — capital controls, tax treatment.
- **Currency risk aversion** — fear of exchange rate volatility.
- **Hedging demand** — domestic assets hedge domestic liabilities.

**Costs:** Home bias reduces diversification, lowers risk-adjusted
returns. International diversification can improve Sharpe ratio by
0.2–0.5.

### 5.3 Liquidity and currency risk

**Liquidity risk:** EM currencies have lower liquidity, wider spreads,
higher transaction costs. Liquidity risk is priced — investors demand
higher returns for less liquid currencies.

**Currency risk:** Unhedged foreign assets have currency risk; hedged
assets have lower return but lower volatility. The optimal hedge ratio
depends on:

- **Risk aversion** — more risk-averse → higher hedge ratio.
- **Currency volatility** — higher volatility → higher hedge ratio.
- **Correlation** — higher correlation with domestic assets → lower hedge.

### 5.4 Optimal currency allocation

For a global equity portfolio, optimal currency allocation depends on:

- **Base currency** — investor's home currency.
- **Hedging policy** — fully hedged, unhedged, or partial.
- **Risk tolerance** — risk-averse → more hedging.
- **Investment horizon** — long-term → less hedging (currency risk
  diversifies over time).

**Empirical findings:**

- **Unhedged** — higher average returns, higher volatility.
- **Hedged** — lower returns, lower volatility, better Sharpe for risk-averse.
- **Partial hedge (50%)** — often optimal for balanced portfolios.

## 6. Safe Havens in Portfolio Construction

### 6.1 Safe haven allocation

Investors allocate 5–15% to safe haven currencies/assets:

- **USD cash/T-bills** — liquidity + safety.
- **JPY bonds** — safe haven + low correlation.
- **CHF bonds** — safe haven + diversification.
- **Gold** — safe haven + inflation hedge.

### 6.2 Crisis hedging

Safe havens provide crisis protection:

- **2008 crisis:** USD +15%, JPY +20%, gold +25%.
- **2020 COVID:** USD +10%, JPY +5%, gold +25%.
- **2022 inflation:** USD +15%, gold +5% (initially), then -10%.

**Limitations:** Safe havens don't always appreciate in all crises;
overcrowding can reduce effectiveness.

## 7. Worked Example: International Portfolio Optimization

**Investor:** US-based, $10M portfolio, 60/40 stock/bond.

**Current allocation:**

- US equities: $4.8M (80%)
- US bonds: $1.2M (20%)
- International equities: $2.4M (40% of equities)
- International bonds: $0.6M (40% of bonds)

**Problem:** Heavy home bias — 80% US equities vs ~60% US weight in global
market cap.

**Optimized allocation:**

- US equities: $3.6M (60%)
- International equities: $2.4M (40%)
- US bonds: $1.0M (50%)
- International bonds: $1.0M (50%)
- Safe haven (JPY/CHF): $1.0M (10%)

**Expected benefits:**

- Higher diversification → lower volatility.
- Higher risk-adjusted returns → better Sharpe.
- Safe haven allocation → crisis protection.

## 8. Key References

- Ranaldo, A. and Söderlind, P., "Safe Haven Currencies," *Review of
  Finance* 14(3), 2010.
- Baur, D. G. and Lucey, B. M., "Is Gold a Hedge or a Safe Haven? An
  Analysis of Stocks, Bonds and Gold," *Financial Review* 45(2), 2010.
- French, K. R. and Poterba, J. M., "Investor Diversification and
  International Equity Markets," *American Economic Review* 81(2), 1991.
- Obstfeld, M. and Taylor, A. M., "Global Capital Markets: Integration,
  Crisis, and Growth," Cambridge University Press, 2004.
- BIS Triennial Central Bank Survey (2022) — FX turnover data.
- IMF COFER database — currency composition of reserves.
