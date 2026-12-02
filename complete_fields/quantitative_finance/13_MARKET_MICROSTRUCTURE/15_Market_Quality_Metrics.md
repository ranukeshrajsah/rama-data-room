---
title: "15. Market Quality Metrics: Amihud, Roll, and Hasbrouck"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/15_Market_Quality_Metrics.md
document_type: document
last_reviewed: 2026-11-30
---
# 15. Market Quality Metrics: Amihud, Roll, and Hasbrouck

## 15.1 Why Measure Market Quality?

Market quality encompasses liquidity (tightness, depth, resilience), price discovery efficiency, and stability. Regulators, exchanges, and practitioners need comparable metrics across stocks, venues, and time. The canonical measures:

- **Amihud illiquidity** — price impact per dollar volume.
- **Roll spread** — implied spread from price autocovariance.
- **Hasbrouck information share / price discovery** — contribution of a venue to price discovery.
- **Effective/realized spreads** — execution-cost measures (Chapter 7).
- **Depth and resilience** — book quantities and refill rates.

## 15.2 Amihud Illiquidity

Amihud (2002) proposed the ratio of absolute return to dollar volume:

$$
\text{ILLIQ}_t = \frac{|r_t|}{\text{DVol}_t},
$$

where $r_t$ is the return (log or simple) and $\text{DVol}_t$ is dollar volume. High ILLIQ means prices move a lot per dollar traded — illiquid. It is dimensionally a "price impact per dollar" measure, related to Kyle's lambda but computed from daily data without order-flow signing.

### Worked example

Stock A: daily return 2%, dollar volume $10M → ILLIQ = 0.02/10M = 2×10⁻⁹. Stock B: return 0.5%, volume $50M → ILLIQ = 1×10⁻¹⁰. Stock A is 20× more illiquid per dollar.

Amihud is robust (uses only prices and volume) but conflates volatility with illiquidity — a volatile stock has high |r| regardless of liquidity. Corrections: use absolute return per unit *signed* volume, or regress |r| on volume to get a slope measure.

## 15.3 Roll Spread

Roll (1984) infers the effective spread from negative lag-1 autocovariance of price changes (Chapter 7):

$$
\hat c = 2\sqrt{-\widehat{\text{Cov}}(\Delta p_t, \Delta p_{t-1})},
$$

valid when autocovariance is negative. Roll spread is useful when quotes are unavailable but is biased by momentum (positive autocovariance) and by time-varying spreads.

## 15.4 Hasbrouck Information Share and Price Discovery

Hasbrouck (1995) measures each market's contribution to price discovery using the **information share**: the proportion of the efficient-price innovation variance attributable to each market's quotes. Setup: $N$ markets observe a common efficient price $m_t$ plus noise; each market's price $p_{i,t} = m_t + s_{i,t}$. The information share of market $i$ is

$$
IS_i = \frac{\sigma^2_{\epsilon_i}}{\sigma^2_{\epsilon_{\text{total}}}},
$$

where $\epsilon_i$ is the innovation in market $i$'s price after orthogonalizing. Computed via vector error-correction (VECM) or via Cholesky factorizations of the covariance matrix of quote revisions.

Empirical finding: the NYSE and Nasdaq dominate price discovery for NYSE-listed stocks; ECNs and dark pools contribute little because their quotes are derived from or pegged to lit prices.

### Worked example: two-market information share

Two venues quote the same stock. Venue A's quote innovations have variance $\sigma_A^2 = 4$; Venue B's $\sigma_B^2 = 1$; correlation $\rho = 0.5$. Cholesky ordering (A first): A's information share = $\sigma_A^2 / (\sigma_A^2 + \sigma_B^2 - 2\rho\sigma_A\sigma_B)$ ... the precise formula depends on ordering; Hasbrouck reports shares summing to 1 across orderings averaged.

## 15.5 Additional Quality Metrics

- **Effective spread:** $2q(p - m)$ averaged over trades — direct execution cost.
- **Realized spread:** effective spread minus post-trade drift — liquidity provider's profit.
- **Price impact:** post-trade midpoint drift — adverse selection cost.
- **Depth:** total displayed volume within $x$ bps of midpoint.
- **Resilience:** time for depth to refill after a large trade.
- **Volatility:** realized variance at various horizons.
- **Autocorrelation:** return autocorrelation (should be ~0 for efficient prices; negative for bid-ask bounce).

## 15.6 Cross-Metric Relationships

The metrics interrelate through microstructure theory:

- High Amihud ↔ high Kyle lambda ↔ high effective spread: all measure illiquidity/impact.
- Low realized spread ↔ high adverse selection: toxic markets have low maker profitability.
- High information share concentration ↔ fragmented but consolidated price discovery.

A composite "liquidity score" can be built by normalizing and averaging ILLIQ, Roll spread, effective spread, and inverse depth — used by brokers for venue selection and by regulators for market-quality surveillance.

## 15.7 Worked Example: Computing a Liquidity Dashboard

For a stock over a month:

| Metric | Value | Interpretation |
|---|---|---|
| Amihud ILLIQ | 5×10⁻⁹ | Illiquid (small-cap) |
| Roll spread | 0.8% | Wide implied spread |
| Effective spread | 0.6% | Actual cost |
| Realized spread | 0.1% | Thin maker margin → toxic flow |
| Hasbrouck IS (primary exchange) | 0.7 | Primary venue leads discovery |

Diagnosis: wide spreads, thin realized margins → adverse-selection-heavy, low liquidity. Execution should use passive orders and dark venues carefully.

## 15.8 Regulatory Use

Regulators use these metrics for:

- **Best execution** oversight (Rule 605 reports effective spreads by venue).
- **Market surveillance:** abnormal spreads, volatility, or impact flag manipulation.
- **Tick size evaluation:** whether tick constraints bind (spreads at one tick).
- **Fragmentation assessment:** venue concentration and price-discovery shares.

## 15.9 Summary

Market quality metrics quantify liquidity, price discovery, and execution cost. Amihud measures impact per dollar; Roll infers spreads from autocovariance; Hasbrouck measures venue contributions to discovery; effective/realized spreads measure execution economics. Together they form the empirical toolkit for assessing market quality across stocks, venues, and regimes — essential for TCA (Chapter 16) and regulatory analysis.

## 15.10 Liquidity Measures: A Comprehensive Taxonomy

Liquidity is multidimensional — no single metric captures it. The canonical dimensions (Kyle 1985; Hasbrouck 2007):

### 15.10.1 Tightness

How close bid and ask are to each other — measured by quoted spread, effective spread, relative spread (spread/midprice).

### 15.10.2 Depth

How much volume is available at each price — measured by displayed depth within $x$ bps of midpoint, total book volume, market depth (Kyle's lambda inverse).

### 15.10.3 Resilience

How quickly the book refills after a large trade — measured by time-to-refill, depth recovery rate.

### 15.10.4 Price Discovery

How quickly prices incorporate information — measured by Hasbrouck information share, price discovery share, lead-lag.

### 15.10.5 Stability

How stable liquidity is over time — measured by liquidity volatility, liquidity commonality (Chapter on liquidity commonality).

## 15.11 Practical Liquidity Dashboards

For a trading desk or regulator, a liquidity dashboard combines:

| Metric | Frequency | Source | Use |
|---|---|---|---|
| Quoted spread | Real-time | NBBO | Execution cost estimate |
| Effective spread | Daily | TAQ | TCA benchmark |
| Kyle lambda | Intraday | Tick data | Impact estimate |
| Amihud ILLIQ | Daily | Prices+volume | Cross-sectional ranking |
| Depth at touch | Real-time | LOB | Immediate liquidity |
| VPIN | Real-time | Tick data | Toxicity warning |
| Hasbrouck IS | Weekly | Quotes | Venue quality |

A composite "liquidity score" normalizes and averages these — used for venue selection, risk limits, and regulatory surveillance.

## 15.12 Liquidity Commonality

Liquidity is **correlated across assets** — when market-wide liquidity dries up (crisis), all assets become illiquid simultaneously. This **liquidity commonality** (Chordia, Roll & Subrahmanyam 2000) means:

- Liquidity risk is systematic — can't diversify away.
- Liquidity dries up exactly when needed most (flight to quality).
- Liquidity is a priced factor — expected returns compensate for liquidity risk (Amihud 2002).

Empirical finding: liquidity commonality increases during crises; the correlation of individual-stock liquidity with market liquidity spikes in stress.

## 15.13 Liquidity and Asset Pricing

Liquidity is a priced risk factor:

- **Amihud (2002):** expected returns increase with illiquidity — compensation for liquidity risk.
- **Pastor & Stambaugh (2003):** liquidity risk is priced — stocks with high liquidity-beta earn higher returns.
- **Acharya & Pedersen (2005):** liquidity is a priced characteristic — expected return increases with liquidity beta and illiquidity level.

This links microstructure (liquidity measurement) to asset pricing (expected returns) — a key bridge between chapters.

## 15.14 Summary (Extended)

Market quality metrics quantify liquidity (tightness, depth, resilience), price discovery (Hasbrouck IS), and execution cost (effective/realized spreads). Amihud measures impact per dollar; Roll infers spreads from autocovariance; Kyle lambda measures trade-level impact. Liquidity commonality makes liquidity risk systematic; liquidity is a priced factor in asset pricing. Chapter 16 develops execution under these conditions.

## References

- Amihud, Y. (2002). Illiquidity and stock returns. *Journal of Financial Markets*, 5(1).
- Roll, R. (1984). A simple implicit measure of the effective bid-ask spread. *Journal of Finance*, 39(4).
- Hasbrouck, J. (1995). One security, many markets. *Journal of Finance*, 50(4).
- Hasbrouck, J. (2003). Intraday price formation in U.S. equity index markets. *Journal of Finance*, 58(6).
- SEC Rule 605 reports; FINRA TRACE for fixed income.
