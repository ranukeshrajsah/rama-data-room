---
title: 24. Price Discovery and Lead-Lag Across Markets
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/24_Price_Discovery_Lead_Lag.md
document_type: document
last_reviewed: 2026-11-30
---
# 24. Price Discovery and Lead-Lag Across Markets

## 24.1 The Price Discovery Question

When the same asset trades in multiple venues (or related assets trade), which venue's prices lead? **Price discovery** measures each venue's contribution to incorporating new information into prices.

### 24.1.1 Hasbrouck Information Share

Hasbrouck (1995) measures each market's contribution via **information share** — the proportion of efficient-price innovation variance attributable to each market's quotes. For $N$ markets observing common efficient price $m_t$:

$$
p_{i,t} = m_t + s_{i,t}, \quad i = 1,\ldots,N,
$$

where $s_{i,t}$ is market-specific noise. The information share of market $i$ is computed via VECM or Cholesky factorizations of quote-revision covariances.

Empirical finding: primary exchanges dominate (~70–90%); ECNs and dark pools contribute little because their prices are derived from lit NBBO.

### 24.1.2 Gonzalo-Granger Component Share

Alternative measure: permanent component of prices. Gonzalo & Granger (1995) decompose prices into permanent (common trend) and transitory (noise) components via VECM — the market with larger permanent-component weight leads price discovery.

## 24.2 Lead-Lag Effects

### 24.2.1 Cross-Asset Lead-Lag

- **Futures lead equities:** ES futures lead SPY and single stocks by milliseconds to seconds (Hasbrouck 2003).
- **Large-cap leads small-cap:** information diffuses from liquid to illiquid stocks.
- **Sector leads:** sector ETFs lead constituent stocks.
- **Index leads:** index futures lead index constituents.

### 24.2.2 Cross-Venue Lead-Lag

Within equities, lit exchanges lead dark pools and internalizers — dark pools execute at prices derived from lit NBBO. Lead-lag measured via cross-correlation of returns at different lags.

### Worked example: ES-SPY lead-lag

ES futures returns predict SPY returns at 100ms–1s horizons with $R^2 \approx 5$–$10\%$. The lead is due to futures' centralization (single venue, deeper liquidity) vs. ETF's fragmentation.

## 24.3 Information Diffusion

New information diffuses through markets in stages:

1. **Primary market:** futures, large-cap stocks — first to incorporate news.
2. **Secondary markets:** ETFs, sector stocks — follow within seconds.
3. **Illiquid markets:** small-caps, dark pools — follow within minutes.

This **information diffusion** creates predictable lead-lag patterns exploitable by fast traders — the basis for statistical arbitrage and latency strategies.

## 24.4 Measuring Price Discovery: Practical Methods
n- **Hasbrouck IS:** VECM-based information share.
- **Gonzalo-Granger:** permanent component share.
- **Cross-correlation:** lead-lag at specific horizons.
- **Granger causality:** which venue's returns predict others.
- **Price discovery share (Yan-Zivot):** weighted combination for multiple markets.

## 24.5 Financial Applications

- **Execution:** trade on leading venue first, then hedge on lagging venue.
- **Arbitrage:** exploit lead-lag for stat-arb.
- **Index arbitrage:** futures lead index — trade futures vs. basket.
- **Pairs trading:** lead-lag in cointegrated pairs.
- **Market making:** quote more aggressively on leading venue.

## 24.6 Summary

Price discovery measures which venue incorporates information first. Hasbrouck IS and Gonzalo-Granger quantify contributions; lead-lag effects (futures→equities, large→small cap) create predictable patterns. Primary exchanges and futures lead; dark pools and illiquid markets follow. Essential for execution, arbitrage, and understanding information diffusion across fragmented markets.

## References

- Hasbrouck, J. (1995). One security, many markets. *Journal of Finance*, 50(4).
- Gonzalo, J., & Granger, C. W. J. (1995). Estimation of common long-memory components. *Journal of Business & Economic Statistics*, 13(1).
- Hasbrouck, J. (2003). Intraday price formation in U.S. equity index markets. *Journal of Finance*, 58(6).
- Yan, B., & Zivot, E. (2010). A structural analysis of price discovery measures. *Journal of Financial Markets*, 13(1).
