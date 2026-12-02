---
title: "11 — Exchange Rate Regimes, FX Markets, and International Monetary Transmission"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/11_exchange_rate_regimes.md
document_type: document
last_reviewed: 2026-11-30
post_2008_cip_violations: "the **cross-currency basis** — the difference between CIP-implied and actual forward rates — widened dramatically. For USD/EUR, the basis reached ~50 bp in 2008 and ~30 bp in 2020. Causes:"
---
# 11 — Exchange Rate Regimes, FX Markets, and International Monetary Transmission

## 11.1 Exchange Rate Regimes: A Taxonomy

Exchange rate regimes range from hard pegs to free floats:

| Regime | Description | Examples | Pros | Cons |
|---|---|---|---|---|
| **Currency board** | Central bank holds foreign reserves equal to domestic currency | HKD (1983), Bulgaria | Credible peg, discipline | No monetary independence, vulnerability to speculative attack |
| **Conventional peg** | Fixed rate with limited reserves | Saudi riyal (3.75/USD) | Stability, low transaction costs | Requires large reserves, vulnerable to attack |
| **Crawling peg/band** | Rate adjusts slowly or within a band | Chile (1990s), Singapore | Flexibility + stability | Speculative pressure at band edges |
| **Managed float** | Central bank intervenes occasionally | China (pre-2015), India | Flexibility + influence | Discretion, unpredictable |
| **Free float** | Market-determined, no intervention | USD, EUR, JPY | Monetary independence, automatic adjustment | Volatility, overshooting |

The **IMF's AREAER** classifies regimes annually; the **de facto** regime often differs from the announced one.

## 11.2 Covered Interest Parity (CIP) and Its Breakdown

**CIP** says the forward premium equals the interest differential:

$$\frac{F}{S} = \frac{1 + i_d}{1 + i_f} \approx 1 + (i_d - i_f).$$

This is an arbitrage condition: borrowing in the low-rate currency, converting to the high-rate currency, investing, and hedging back should earn zero profit.

**Post-2008 CIP violations:** the **cross-currency basis** — the difference between CIP-implied and actual forward rates — widened dramatically. For USD/EUR, the basis reached ~50 bp in 2008 and ~30 bp in 2020. Causes:
- **Balance sheet constraints:** banks cannot expand balance sheets to arbitrage.
- **Regulatory costs:** leverage ratio makes CIP arbitrage capital-intensive.
- **Hedging demand:** Japanese and European investors demand dollar assets, paying a premium for currency hedges.

The basis is a **price of bank balance sheet** — it widened when bank capital was scarce (2008, 2020) and narrowed when abundant.

## 11.3 Uncovered Interest Parity (UIP) and the Forward Premium Puzzle

**UIP** says expected depreciation equals the interest differential:

$$\mathbb{E}_t(\Delta s_{t+1}) = i_t - i_t^*,$$

where $s$ is the log exchange rate (domestic per foreign). If UIP held, high-interest currencies would be expected to depreciate, offsetting the carry.

**The forward premium puzzle** (Fama 1984): high-interest currencies tend to **appreciate**, not depreciate — the carry trade is profitable on average. This violates UIP and implies either:
- **Risk premium:** investors demand compensation for holding high-interest currencies.
- **Expectations errors:** markets systematically overestimate depreciation.
- **Liquidity premium:** safe currencies (USD, JPY, CHF) are expensive to borrow.

## 11.4 Exchange Rate Determination

### 11.4.1 The monetary model

The **monetary model of exchange rates** (Mundell–Fleming) links the exchange rate to money supply, income, and interest rates:

$$s = m - p + \phi y - \lambda i,$$

where $s$ is log exchange rate, $m$ log money supply, $p$ log price level, $y$ log income, and $i$ interest rate. A monetary expansion depreciates the currency (more money → higher prices → lower real money balances → depreciation).

### 11.4.2 The portfolio balance model

Investors allocate wealth between domestic and foreign assets. The exchange rate equilibrates the demand for foreign assets:

$$B = B(s, i - i^* - \rho),$$

where $B$ is net foreign asset holdings, $s$ the exchange rate, and $\rho$ the risk premium. A rise in foreign interest rates or a fall in risk premium increases demand for foreign assets, depreciating the domestic currency.

### 11.4.3 The Dornbusch overshooting model

Dornbusch (1976) showed that a monetary expansion causes the exchange rate to **overshoot**: it depreciates more than the long-run equilibrium, then appreciates back. The mechanism: prices are sticky short-run, so the real money supply must adjust via the exchange rate.

## 11.5 FX Market Microstructure

The FX market is the largest and most liquid market: ~$7.5T daily turnover (BIS 2022). Key features:

- **Decentralized:** no central exchange; trades via brokers, ECNs, and direct dealing.
- **24-hour:** trading follows the sun from Sydney to London to New York.
- **Leverage:** typical leverage 50:1 to 100:1; margin calls are common.
- **Spreads:** major pairs (EUR/USD, USD/JPY) have spreads ~0.1–1 pip; EM pairs wider.

**Key participants:** central banks, commercial banks, hedge funds, corporates, retail traders, and algorithmic traders.

**Order flow:** the FX market is driven by **order flow** — the imbalance of buy vs. sell orders. Microstructure studies (Evans–Lyons 2002) show order flow explains ~60% of short-term exchange rate movements.

## 11.6 Carry Trades and Currency Momentum

**Carry trade:** borrow in a low-interest currency (JPY, CHF), invest in a high-interest currency (AUD, NZD, EM). The trade profits from the interest differential but suffers when the high-interest currency depreciates.

**Currency momentum:** currencies that have appreciated tend to continue appreciating (Menkhoff et al. 2012). This is related to the **underreaction** to news and **slow-moving capital**.

**Carry crash risk:** carry trades are vulnerable to sudden reversals — when risk appetite falls, high-interest currencies depreciate sharply, causing large losses. The 2008 crisis saw the AUD fall ~30% vs. USD in 6 months.

## 11.7 Currency Crises: Models and Mechanisms

### 11.7.1 First-generation models (Krugman 1979)

A peg is unsustainable if the government runs a fiscal deficit financed by money creation. Speculators attack when reserves are insufficient to defend the peg. The **Krugman model** predicts a sudden collapse once reserves fall below a threshold.

### 11.7.2 Second-generation models (Obstfeld 1994)

Even with sound fundamentals, a peg can collapse if speculators believe it will. The **self-fulfilling crisis**: speculation raises interest rates, hurting the economy, validating the speculation. Multiple equilibria: the peg can hold or collapse depending on expectations.

### 11.7.3 Third-generation models (Asian crisis 1997)

Financial sector weaknesses (currency mismatches, moral hazard, crony capitalism) interact with capital flows. The **balance sheet channel**: depreciation raises the local-currency value of foreign debt, causing bankruptcies and further depreciation.

## 11.8 Central Bank Intervention

Central banks intervene in FX markets to:

1. **Smooth volatility:** reduce excessive exchange rate fluctuations.
2. **Defend the peg:** buy/sell reserves to maintain the rate.
3. **Influence competitiveness:** weaken the currency to boost exports.
4. **Signal policy:** intervention signals future monetary policy.

**Effectiveness:** sterilized intervention (offsetting domestic money supply) has **limited** effect on the exchange rate — the **sterilization puzzle**. Unsterilized intervention (changing money supply) is more effective but affects domestic policy.

## 11.9 The Trilemma in FX Policy

The impossible trinity constrains FX policy:

- **Fixed rate + free capital mobility → no monetary independence:** the central bank must match foreign rates.
- **Fixed rate + monetary independence → capital controls:** restrict capital flows to defend the peg.
- **Free capital mobility + monetary independence → floating rate:** the exchange rate adjusts to shocks.

**Rey's dilemma:** even with a floating rate, global financial cycles can transmit shocks to domestic policy — the trilemma may be a **dilemma** in practice.

## 11.10 Practical Quant Applications

1. **FX carry:** the interest differential is the carry; the risk is depreciation. Use volatility-adjusted carry (carry / volatility) for ranking.
2. **FX momentum:** currencies trend; use time-series momentum or cross-sectional momentum.
3. **FX value:** PPP and REER (real effective exchange rate) identify over/undervalued currencies.
4. **FX volatility:** FX volatility is predictable from option-implied vol and past realized vol; trade volatility with options.
5. **Event risk:** central bank meetings, elections, referendums — FX is sensitive to political risk.

## 11.11 References

- Fama, E. F. (1984), "Forward and Spot Exchange Rates," *Journal of Monetary Economics* 14(3).
- Dornbusch, R. (1976), "Expectations and Exchange Rate Dynamics," *JPE* 84(6).
- Krugman, P. (1979), "A Model of Balance-of-Payments Crises," *J. Money, Credit and Banking* 11(3).
- Obstfeld, M. (1994), "The Logic of Currency Crises," *QJE* 109(4).
- Menkhoff, L., Sarno, L., Schmeling, M., and Schrimpf, A. (2012), "Currency Momentum Strategies," *JFE* 106(3).
- Evans, M. D. D. and Lyons, R. K. (2002), "Order Flow and Exchange Rate Dynamics," *J. Political Economy* 110(1).
- Rey, H. (2015), "Dilemma not Trilemma," *NBER WP 21162*.
