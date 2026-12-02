---
title: "16. Volatility, Intraday Patterns, Auctions, and Flash Events"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/16_Volatility_Intraday_Auctions_Flash.md
document_type: document
last_reviewed: 2026-11-30
---
# 16. Volatility, Intraday Patterns, Auctions, and Flash Events

## 16.1 Microstructure Volatility

At micro scales, volatility exhibits patterns distinct from daily volatility:

- **Volatility clustering:** squared returns are autocorrelated — high-vol periods follow high-vol periods (GARCH effects at all horizons).
- **Intraday U-shape:** volatility is highest at the open and close, lowest midday — reflecting information arrival and auction dynamics.
- **Volatility-of-volatility:** the variance of volatility itself is time-varying, important for options and risk.
- **Microstructure noise:** at tick frequency, observed prices bounce between bid/ask, inflating measured variance — realized-variance estimators must correct for this (two-scales, realized kernels).

### 16.1.1 The U-Shape: Formal Description

Average intraday volatility $\sigma_t$ over the trading day follows a U-shape:

$$
\sigma_t = \sigma_0 \left[1 + a\, e^{-t/\tau_1} + b\, e^{-(T-t)/\tau_2}\right],
$$

with $a, b > 0$ capturing open and close effects and $\tau_1, \tau_2$ the decay timescales (typically ~30–60 minutes). The open effect is stronger (overnight information + auction imbalance); the close effect reflects index-rebalancing and MOC order flow.

### Worked example: U-shape calibration

Hourly volatility for a stock: open hour 1.5%/hour, midday 0.4%/hour, close hour 1.2%/hour. The open/close are ~3–4× midday — consistent with U-shape parameters $a \approx 2.5$, $b \approx 2.0$.

## 16.2 Auction Mechanisms

Modern markets use **call auctions** at the open and close (and increasingly intraday for some products):

### 16.2.1 The Opening/Closing Cross

Orders accumulate during a pre-open period; at the crossing time, the exchange computes the **clearing price** $p^*$ that maximizes executable volume:

$$
p^* = \arg\max_p \; Q(p) = \min\!\left\{\sum_{i: b_i \ge p} q_i^{bid},\; \sum_{j: a_j \le p} q_j^{ask}\right\}
$$

subject to tie-breaking rules (minimize imbalance, closest to reference price). All executable orders fill at $p^*$ — a single price for all.

The closing auction is especially important: index funds and ETFs must trade at the closing price for NAV calculation, so MOC (market-on-close) orders are huge — often 5–10% of daily volume executes in the closing cross.

### 16.2.2 Auction Price Discovery

The opening auction aggregates overnight information into a single price — the day's first "consensus." The closing auction aggregates intraday information for index valuation. Imbalances (more buy than sell MOC orders) predict price pressure: a buy imbalance at the close pushes $p^*$ above the last continuous price.

### Worked example: closing auction imbalance

NBBO at 3:59pm: 100.00 × 100.01. MOC buy orders total 500k shares; MOC sell 200k. The exchange's auction algorithm finds $p^*$ maximizing volume — likely $p^* = 100.02$ or higher as buy pressure lifts the clearing price. Index funds tracking closing prices must accept this price — creating predictable demand.

## 16.3 Flash Crashes and Circuit Breakers

### 16.3.1 The May 6, 2010 Flash Crash

The canonical flash event: on May 6, 2010, the Dow Jones Industrial Average dropped ~9% (~1000 points) in minutes, then recovered most within 30 minutes. Causes (CFTC-SEC report):

- A large sell algorithm executed ~$4.1B of E-mini S&P futures in 20 minutes.
- HFT firms initially absorbed the flow, then began selling aggressively.
- Liquidity evaporated as market makers withdrew quotes.
- Stub quotes (far-from-market resting orders) executed at absurd prices (e.g., $0.01 for Accenture).
- WMI (West Virginia) circuit breakers and clearly-erroneous rules broke many trades.

### 16.3.2 Circuit Breakers and LULD

- **Market-wide circuit breakers:** halt all trading for 15 minutes if S&P 500 drops 7% (Level 1), 13% (Level 2), or 20% (Level 3, closes for day) from prior close.
- **Limit Up-Limit Down (LULD):** price bands around a reference price (5-minute average); trading pauses if price hits the band, preventing runaway moves in individual stocks.
- **Clearly erroneous rules:** exchanges can break trades executed at prices deviating beyond thresholds.

### 16.3.3 Flash Crash Mechanics

Formal model: a liquidity shock triggers a cascade — market makers withdraw quotes (adverse selection spike), spreads widen, depth evaporates, and a small order flow imbalance moves prices dramatically. The **liquidity spiral** (Brunnermeier & Pedersen 2009): falling prices → margin calls → forced selling → further price declines. HFT withdrawal amplifies the spiral.

## 16.4 Microstructure and Volatility Forecasting

Intraday volatility is forecastable using:

- **Realized volatility** at short horizons (5-min RV predicts next 5-min RV).
- **Order-flow imbalance:** OFI predicts short-horizon volatility (Cont et al. 2014).
- **VPIN:** toxicity predicts volatility spikes.
- **U-shape adjustment:** scale forecasts by time-of-day factors.

For risk management, microstructure volatility matters for: market-making inventory limits, execution scheduling (avoid high-vol periods), and options market-making.

## 16.5 Summary

Microstructure volatility exhibits clustering, U-shape intraday patterns, and microstructure noise at tick frequency. Auctions concentrate order flow into single clearing prices, with closing auctions dominating index-relevant volume. Flash crashes arise from liquidity spirals amplified by HFT withdrawal; circuit breakers and LULD provide circuit protection. Chapters 9–11 cover the speed and toxicity dynamics; Chapter 16 covers execution under these conditions.

## 16.6 Intraday Volatility Patterns: Detailed Analysis

### 16.6.1 The U-Shape: Mechanisms

Intraday volatility follows a U-shape — highest at open and close, lowest midday. Explanations:

- **Open:** overnight information accumulated; opening auction imbalance; initial price discovery.
- **Close:** index rebalancing, MOC orders, NAV calculation, end-of-day positioning.
- **Midday:** information flow slows; lunch effect; lower participation.

The U-shape is remarkably robust across stocks, days, and markets — one of the strongest stylized facts in finance.

### 16.6.2 Volatility-of-Volatility

The variance of volatility itself is time-varying — important for options pricing and risk management. High vol-of-vol periods (crises) make volatility forecasting harder and options more expensive.

### 16.6.3 Microstructure Noise at Tick Frequency

At tick-by-tick frequency, observed prices bounce between bid/ask — inflating measured variance. Realized-variance estimators must correct:

- **Two-scales realized variance (Zhang, Mykland & Aït-Sahalia 2005):** average RV over sparse and all grids.
- **Realized kernels (Barndorff-Nielsen et al.):** kernel-weighted autocovariances.
- **Pre-averaging:** smooth returns before computing RV.

Without correction, tick-level RV overestimates true variance by 10–100× for liquid stocks.

## 16.7 Auction Mechanisms: Detailed Mechanics

### 16.7.1 The Opening Cross

- **Pre-open period:** orders accumulate (typically 9:30–9:45am for NYSE).
- **Imbalance publication:** exchange publishes indicative clearing price and imbalance every few seconds.
- **Cross:** at 9:30, exchange computes clearing price maximizing executable volume.
- **Price formation:** single price for all — no bid-ask spread in auction.

The opening auction aggregates overnight information — the day's first consensus price. Imbalances predict price pressure: buy imbalance pushes price up.

### 16.7.2 The Closing Cross

- **MOC orders:** market-on-close orders accumulate through the day.
- **3:50pm:** imbalance publication begins.
- **4:00pm:** closing cross executes all MOC + limit-on-close orders at clearing price.

The closing auction is especially important: index funds and ETFs must trade at closing price for NAV — often 5–10% of daily volume executes in the closing cross. Closing imbalances predict end-of-day price moves.

### 16.7.3 Intraday Auctions

Some markets use intraday auctions (e.g., Cboe's opening/closing crosses for ETFs, Europe closing auctions). These concentrate liquidity at specific times, reducing spreads for large orders.

## 16.8 Flash Crashes: Anatomy and Prevention

### 16.8.1 The May 6, 2010 Flash Crash

Detailed timeline (CFTC-SEC report):

- **2:32pm:** Waddell & Reed sell algorithm begins executing ~$4.1B E-mini S&P futures over 20 minutes.
- **2:32–2:40:** HFT firms initially absorb flow, then begin aggressive selling as they detect one-sided flow.
- **2:40–2:45:** Liquidity evaporates — spreads widen 100×, depth drops 90%.
- **2:45:** Dow drops ~9% (~1000 points) in minutes; Accenture trades at $0.01 (stub quote).
- **2:48:** WMI circuit breakers trigger; clearly erroneous rules break trades.
- **2:50–3:00:** Prices recover most of the drop.

### 16.8.2 Circuit Breakers and LULD

- **Market-wide circuit breakers:** halt all trading for 15 minutes if S&P 500 drops 7% (Level 1), 13% (Level 2), or 20% (Level 3, closes for day) from prior close.
- **Limit Up-Limit Down (LULD):** price bands around a 5-minute reference price; trading pauses if price hits the band, preventing runaway moves in individual stocks.
- **Clearly erroneous rules:** exchanges can break trades executed at prices deviating beyond thresholds.

### 16.8.3 The Liquidity Spiral

Brunnermeier & Pedersen (2009) formalize the **liquidity spiral**: falling prices → margin calls → forced selling → further price declines → more margin calls. HFT withdrawal amplifies the spiral: when volatility spikes, market makers pull quotes to avoid adverse selection, liquidity evaporates exactly when needed most.

## 16.9 Other Flash Events

- **Aug 24, 2015:** ETF flash crash — S&P futures dropped ~5% intraday, ETFs traded at absurd discounts to NAV; circuit breakers triggered.
- **Mar 2020 COVID:** multiple circuit breaker triggers; liquidity evaporated briefly then recovered.
- **Jan 2021 GameStop:** retail-driven short squeeze; volatility extreme but no circuit breaker trigger.

## 16.10 Summary (Extended)

Microstructure volatility exhibits clustering, U-shape intraday patterns, and microstructure noise at tick frequency. Auctions concentrate order flow into single clearing prices, with closing auctions dominating index-relevant volume. Flash crashes arise from liquidity spirals amplified by HFT withdrawal; circuit breakers and LULD provide protection. Chapters 9–11 cover the speed and toxicity dynamics.

## References

- CFTC-SEC (2010). Findings regarding the market events of May 6, 2010.
- Brunnermeier, M. K., & Pedersen, L. H. (2009). Market liquidity and funding liquidity. *Review of Financial Studies*, 22(6).
- Cont, R., Kukanov, A., & Stoikov, S. (2014). The price impact of order book events. *J. Financial Econometrics*.
- Easley, D., López de Prado, M. M., & O'Hara, M. (2012). Flow toxicity and liquidity. *Review of Financial Studies*.
- SEC LULD plan; market-wide circuit breaker rules (Rule 80B).
