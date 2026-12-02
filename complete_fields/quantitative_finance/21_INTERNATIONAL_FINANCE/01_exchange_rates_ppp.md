---
title: "21.01 — Exchange Rates and Purchasing Power Parity"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/21_INTERNATIONAL_FINANCE/01_exchange_rates_ppp.md
document_type: document
last_reviewed: 2026-11-30
---
# 21.01 — Exchange Rates and Purchasing Power Parity

## 1. Exchange Rate Regimes and Definitions

The exchange rate is the price of one currency in terms of another. For a
currency pair quoted as $S = \text{USD per EUR}$ (e.g., $S = 1.10$), one euro
buys $1.10 of dollars. The reciprocal $1/S$ gives EUR per USD. Market
conventions matter: most currency pairs are quoted as "base/quote" where the
base currency is the numeraire (e.g., EUR/USD means EUR base, USD quote).

Exchange rate regimes span a spectrum:

- **Fixed/pegged** — currency pegged to another (USD, EUR, gold) or a basket;
  central bank intervenes to maintain parity within a band.
- **Crawling peg/band** — gradual adjustment of the peg over time.
- **Managed float** — central bank intervenes to smooth excessive volatility
  without a formal target.
- **Free float** — market-determined, minimal intervention (USD, EUR, JPY,
  GBP).

The choice of regime determines the monetary policy trilemma: a country cannot
simultaneously have a fixed exchange rate, free capital mobility, and an
independent monetary policy — it must give up one. Empirically, most countries
choose either a float with monetary autonomy or a peg with capital controls.

### 1.1 Effective exchange rates

The bilateral rate against a single currency is a partial picture. The
**effective exchange rate (EER)** — trade-weighted average of bilateral rates —
measures overall competitiveness. The BIS publishes nominal and real effective
exchange rate indices (NEER, REER) for ~60 economies. A rising REER indicates
appreciation relative to trading partners, eroding export competitiveness.

## 2. Purchasing Power Parity (PPP)

### 2.1 Absolute PPP

The law of one price extended internationally: identical goods should sell for
the same price when expressed in a common currency. If a Big Mac costs
$5.50 in the US and ¥600 in Japan, absolute PPP implies:

$$S_{\text{JPY/USD}}^{\text{PPP}} = \frac{P_{\text{US}}}{P_{\text{Japan}}}
= \frac{5.50}{600} = 0.00917 \text{ USD/JPY} = 109 \text{ JPY/USD}.$$

The Big Mac Index (The Economist, since 1986) tracks deviations of market rates
from PPP-implied rates as a lighthearted measure of currency misalignment —
but deviations are persistent and large, which is why absolute PPP is a poor
short-run predictor.

### 2.2 Relative PPP

Absolute PPP fails empirically because goods are not identical across countries
(differentiated products, non-tradables, transport costs, taxes). The weaker
**relative PPP** states that the *rate of change* of the exchange rate equals
the inflation differential:

$$\frac{\dot S}{S} = \pi_{\text{home}} - \pi_{\text{foreign}},$$

or in discrete form with $S$ in domestic currency per foreign currency:

$$\frac{S_t}{S_{t-1}} \approx \frac{1 + \pi_{\text{home}}}{1 + \pi_{\text{foreign}}}.$$

A country with higher inflation should see its currency depreciate. This
relation holds better over long horizons (5–10 years) than short ones, and is
the foundation of monetary models of exchange rates.

**Worked example.** Suppose US inflation is 3% and euro-area inflation is 2%.
Relative PPP predicts USD depreciation against EUR at approximately 1% per
year. If $S_0 = 1.10$ USD/EUR today, then in one year:

$$S_1 \approx 1.10 \times \frac{1.03}{1.02} = 1.1108 \text{ USD/EUR}.$$

The USD buys fewer EUR — depreciation — consistent with higher US inflation.

### 2.3 Balassa–Samuelson effect

A systematic deviation from PPP: countries with higher productivity growth in
tradables experience real appreciation. The mechanism — productivity growth
raises wages in tradables, which spills over to non-tradables (services) via
labor-market arbitrage, raising the relative price of non-tradables and hence
the overall price level — implies that fast-growing economies (China in the
1990s–2010s, Japan in the 1960s–80s) tend toward real exchange rate
appreciation. This effect helps explain why PPP systematically over-predicts
depreciation of high-growth economies' currencies.

## 3. Interest Rate Parity

### 3.1 Uncovered Interest Parity (UIP)

UIP states that the expected change in the exchange rate offsets the interest
differential:

$$(1 + i_{\text{home}}) = \frac{E[S_{t+1}]}{S_t}(1 + i_{\text{foreign}}),$$

where $i$ are one-period nominal interest rates and $S$ is domestic currency
per foreign currency. Rearranged:

$$\frac{E[S_{t+1}] - S_t}{S_t} \approx i_{\text{home}} - i_{\text{foreign}}.$$

The currency with the higher interest rate is expected to depreciate by
approximately the interest differential — so uncovered investment yields equal
expected returns. UIP is the risk-neutral benchmark; empirically it fails
badly (the **forward premium puzzle**: high-interest currencies tend to
appreciate rather than depreciate, generating positive excess returns for
carry trades — see 21.09).

### 3.2 Covered Interest Parity (CIP)

CIP is an arbitrage condition, not an expectation: hedging the exchange rate
risk via the forward market eliminates expected depreciation, leaving:

$$F_t = S_t \frac{1 + i_{\text{home}}}{1 + i_{\text{foreign}}},$$

where $F_t$ is the forward rate for delivery at $t+1$. CIP holds almost
exactly in deep markets (deviations of a few basis points, largely reflecting
balance-sheet costs post-2008 — see the CIP deviations literature of Du,
Tepper, and Verdelhan). CIP is the foundation of FX swap pricing and is
exploited in cross-currency basis trades.

### 3.3 The forward premium puzzle

Fama (1984) regressed the ex-post depreciation on the forward premium:

$$\Delta s_{t+1} = \alpha + \beta (f_t - s_t) + \varepsilon_{t+1},$$

where $s = \ln S$. UIP implies $\beta = 1$; the empirical finding across
decades of data is $\beta < 0$ — when the forward premium is positive (foreign
currency at a forward discount), the foreign currency tends to *appreciate*
rather than depreciate. This anomaly motivates carry-trade strategies, limits
to arbitrage, and time-varying risk premia models.

## 4. Monetary Models of Exchange Rates

### 4.1 Flexible-price monetary model

Assuming purchasing power parity holds continuously and money demand is
stable ($m - p = y - \alpha i$), the exchange rate is determined by relative
money supplies and incomes:

$$s_t = (m_t - m_t^*) - \alpha(i_t - i_t^*) - \beta(y_t - y_t^*),$$

where $m$ is log money supply, $y$ log real income, and $\alpha, \beta$ are
semi-elasticities. The model predicts that unexpected money supply growth
depreciates the currency — supported by episodes like the German hyperinflation
and 1970s float experience, but performs poorly for major currencies at
short horizons.

### 4.2 Sticky-price overshooting (Dornbusch 1976)

Dornbusch's seminal model resolves the PPP-versus-UIP tension by combining
sticky goods prices with flexible asset prices. An unanticipated monetary
expansion lowers the domestic interest rate; by UIP, the currency must be
expected to appreciate, which requires an immediate *overshooting*
depreciation today. The exchange rate jumps discretely, then appreciates
gradually as prices adjust — producing the observed pattern of large initial
movements followed by slow convergence (see 21.03 for the full model).

### 4.3 Portfolio balance models

If investors have preferred asset allocations across countries, exchange
rates are determined by the stocks of domestic and foreign bonds relative to
wealth. A fiscal expansion that increases the supply of domestic bonds must
be absorbed by a depreciation (to make domestic bonds more attractive to
foreigners) — the **portfolio balance effect**. These models perform poorly
empirically because bonds are close substitutes across countries and
portfolio shares adjust slowly.

## 5. Real Exchange Rates

The **real exchange rate** strips nominal movements of relative prices:

$$Q = \frac{S \cdot P^*}{P},$$

where $P$ and $P^*$ are domestic and foreign price levels. $Q > 1$ indicates
the domestic currency is *undervalued* relative to PPP (domestic goods are
cheap for foreigners); $Q < 1$ indicates overvaluation. Real exchange rates
are highly persistent — deviations from PPP can persist for decades
(Rogoff's "purchasing power parity puzzle": half-life of PPP deviations is
3–5 years). Persistent undervaluation has been a deliberate strategy for
export-led growth (China's managed yuan, 1994–2014).

## 6. FX Market Structure

### 6.1 Market size and participants

The BIS Triennial Central Bank Survey (2022) estimates global FX turnover at
**$7.5 trillion per day**, of which spot transactions are ~$2.1 trillion and
the remainder derivatives (forwards, swaps, options). The market is
overwhelmingly interdealer: the top 10 dealers account for ~75% of turnover.

Key facts:

- **Geography:** UK (~38%), US (~19%), Singapore, Hong Kong, Japan.
- **Currency shares:** USD on one side of ~88% of trades; EUR ~31%; JPY ~17%.
- **Electronic trading:** ~75% of spot volume via EBS, Reuters Matching,
  and single-dealer platforms; voice/phone broking remains for exotic pairs
  and large blocks.
- **24-hour market:** the "follow the sun" sequence — Sydney/Tokyo →
  London → New York — means the market never closes; liquidity migrates
  with the sun and spreads widen in the overlap lulls.

### 6.2 Quoting conventions and the cross

The **cross rate** is the implied rate between two currencies derived from
their USD legs: $S_{\text{EUR/JPY}} = S_{\text{EUR/USD}} \times
S_{\text{USD/JPY}}$. Triangular arbitrage keeps crosses consistent to within
a fraction of a pip. Pip conventions vary: most pairs quote 4–5 decimal
places (pip = 0.0001), JPY pairs 2 (pip = 0.01), and some EM pairs fewer.

### 6.3 Forward points and the swap market

The outright forward $F$ decomposes into spot $S$ plus **forward points**
$F - S$, which reflect the interest differential via CIP. The FX swap market
— simultaneous spot and forward transaction — is the largest FX market
segment (~$3.8 trillion/day): institutions use swaps to roll hedges and to
fund positions in foreign currency at the implied dollar-libor-plus basis.

## 7. Worked Example: CIP Deviation and Cross-Currency Basis

Suppose $S = 1.10$ USD/EUR, $i_{\text{USD}} = 5.25\%$, $i_{\text{EUR}} = 4.00\%$.
CIP-implied 3-month forward:

$$F = 1.10 \times \frac{1 + 0.0525 \times 0.25}{1 + 0.0400 \times 0.25}
= 1.10 \times \frac{1.013125}{1.010000} = 1.10340.$$

If the market forward is $F^{\text{mkt}} = 1.10410$, the deviation of 7 pips
implies a **cross-currency basis**: borrowing USD against EUR collateral costs
more than CIP suggests — a manifestation of dollar funding scarcity (see 21.08
for the basis trade mechanics). Deviations of this sign were large during
2008 and March 2020.

## 8. Empirical Regularities

1. **Volatility clustering** — FX returns exhibit GARCH effects; crisis
   periods show vol 3–10× normal.
2. **Fat tails** — daily FX returns have excess kurtosis ~5–10; extreme
   moves (SNB de-pegging 2015, TRY collapse 2018, EM unwinds) far exceed
   Gaussian predictions.
3. **Leverage effects** — depreciation tends to raise subsequent volatility.
4. **Long-horizon PPP convergence is weak** — real exchange rates are close
   to random walks; PPP is a poor timing signal.
5. **PPP works best for inflation forecasting** — high-inflation countries'
   currencies depreciate roughly in line with relative PPP over multi-year
   horizons.

## 9. Key References

- Rogoff, K., "The Purchasing Power Parity Puzzle," *Journal of Economic
  Literature* 34(2), 1996.
- Fama, E. F., "Forward and Spot Exchange Rates," *Journal of Monetary
  Economics* 14(3), 1984 — the forward premium puzzle.
- BIS Triennial Central Bank Survey (2022), `bis.org/statistics/rpfx22.htm`.
- The Economist, "The Big Mac Index" — PPP in practice.
- Engel, C., "Equivalence Results for Optimality Conditions for Forward
  Exchange Rate Models," *Journal of Monetary Economics* 35(2), 1995.
- Taylor, M. P. and Taylor, H. P., "The Economics of Exchange Rates,"
  *Journal of Economic Literature* 42(1), 2004 — comprehensive survey.
