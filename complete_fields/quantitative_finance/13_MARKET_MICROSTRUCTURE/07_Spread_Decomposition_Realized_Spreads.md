---
title: "07. Bid–Ask Spread Decomposition and Realized Spreads"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/07_Spread_Decomposition_Realized_Spreads.md
document_type: document
last_reviewed: 2026-11-30
---
# 07. Bid–Ask Spread Decomposition and Realized Spreads

## 7.1 Why Decompose the Spread?

The quoted spread $s = a - b$ is the price of immediacy, but it bundles several economically distinct costs: order-processing costs, inventory-holding costs, and adverse selection. Decomposing the spread attributes each component to its source, enabling tests of microstructure theory (Glosten–Milgrom predicts an adverse-selection component; Ho–Stoll adds inventory) and informing execution decisions (a taker cares about the *total* cost; a maker cares about the *realized* spread net of subsequent adverse drift).

Let a liquidity demander buy at ask $a_t$ when midpoint is $m_t$. Define:

- **Effective spread:** $ES = 2\,q_t\,(p_t - m_t)$ for buys (and $2q_t(m_t - p_t)$ for sells), where $q_t = \pm 1$ is trade sign and $p_t$ the execution price. It equals the quoted spread for trades at the ask/bid and is smaller under price improvement.
- **Realized spread:** the effective spread minus the subsequent price drift attributable to information:
$$
RS_t = 2\,q_t\,(p_t - m_{t+\Delta})
$$
for a post-trade horizon $\Delta$ (e.g., 5 minutes).
- **Price impact (adverse selection component):**
$$
PI_t = 2\,q_t\,(m_{t+\Delta} - m_t).
$$

These satisfy the identity

$$
ES_t = RS_t + PI_t
$$

for each trade (since $2q(p_t - m_t) = 2q(p_t - m_{t+\Delta}) + 2q(m_{t+\Delta} - m_t)$). Averaging over trades gives the standard decomposition.

## 7.2 Roll's Estimator: Inferring the Spread from Serial Covariance

When quotes are unobserved (only transaction prices available), Roll (1984) showed the spread can be estimated from the negative autocovariance induced by bid–ask bounce. Model:

$$
p_t = m_t + s_t, \qquad m_t = m_{t-1} + u_t, \quad s_t = \pm c/2 \text{ i.i.d.}
$$

where $c$ is the spread and $s_t$ is the half-spread deviation. Then

$$
\text{Cov}(\Delta p_t, \Delta p_{t-1}) = -\frac{c^2}{4},
$$

because consecutive price changes share the bounce term with opposite signs. The Roll estimator:

$$
\hat c = 2\sqrt{-\widehat{\text{Cov}}(\Delta p_t, \Delta p_{t-1})},
$$

valid only when the lag-1 autocovariance is negative; positive autocovariance (momentum) biases it.

### Worked example

Daily stock returns show $\widehat{\text{Cov}}(r_t, r_{t-1}) = -0.0004$ (in return units²). Then $\hat c = 2\sqrt{0.0004} = 0.04$ → 4% implied spread, implausibly large for a liquid stock — indicating either genuine negative autocorrelation from liquidity provision or model misspecification. For liquid equities the Roll spread is typically 0.05–0.30%, and quote-based measures are preferred when data permit.

## 7.3 Effective vs. Quoted Spread

Quoted spread uses the NBBO at decision time; effective spread uses actual execution price. Price improvement (midpoint executions in dark pools, sub-penny improvement by wholesalers) makes $ES < QS$ on average. For U.S. retail, effective spreads are often 30–60% of quoted spreads because most flow executes inside the spread.

Empirical pattern across order types:

| Order type | Quoted spread paid | Effective spread | Post-trade drift (adverse sel.) |
|---|---|---|---|
| Market order | Full ask−bid | ~full | Largest |
| Marketable limit | Partial | Medium | Medium |
| Non-marketable limit (maker) | Earns spread | Negative (receives) | Small adverse |
| Midpoint peg | Half spread | ~0 | Moderate |

## 7.4 Realized Spread and the Market-Maker's Problem

For a market maker who sells at ask $a_t$ to an incoming buyer, realized spread over horizon $\Delta$:

$$
RS = 2(a_t - m_{t+\Delta}) \cdot \tfrac{1}{2} = a_t - m_{t+\Delta}.
$$

If informed traders push $m$ up after the trade ($m_{t+\Delta} > a_t$), realized spread is negative — the maker was adversely selected. Empirically, realized spreads for displayed liquidity are small but positive, while for midpoint/dark fills they are near zero or negative — dark pools concentrate toxic flow (Chapter 12).

The market maker's per-trade profit decomposes as:

$$
\underbrace{(a_t - m_t)}_{\text{quoted half-spread}} = \underbrace{(a_t - m_{t+\Delta})}_{\text{realized}} + \underbrace{(m_{t+\Delta} - m_t)}_{\text{adverse selection}}.
$$

Optimal quoting (Ch. 6) sets the quoted half-spread equal to expected adverse selection plus inventory and processing costs — the Glosten–Milgrom zero-profit condition.

## 7.5 Spread Components: Formal Decomposition

Following Huang & Stoll (1997) and subsequent work, the quoted half-spread $s/2$ decomposes as:

$$
\frac{s}{2} = \underbrace{\alpha \cdot AS}_{\text{adverse selection}} + \underbrace{(1-\alpha)\cdot HC}_{\text{inventory/holding cost}} + \underbrace{OC}_{\text{order processing}},
$$

where $AS$ is the information component (recoverable from realized spread shortfall) and $HC$ the inventory component. In electronic markets with near-instant inventory clearing, $HC$ is small and $AS$ dominates — consistent with the finding that electronic spreads are primarily adverse-selection compensation.

## 7.6 Cross-Sectional and Time-Series Patterns

- **Spread vs. price level:** spreads are bounded below by the tick ($\$0.01$), so low-priced stocks have proportionally wider spreads (the "tick constraint" effect; see also sub-penny pilot studies).
- **Spread vs. volatility:** $s \approx c_0 + c_1 \sigma$ empirically; Glosten–Milgrom predicts spread increasing in information asymmetry, proxied by volatility and PIN.
- **Spread vs. volume:** liquid stocks have tighter spreads but also more toxic flow; the net realized spread can be non-monotone.
- **Intraday pattern:** spreads are widest at the open, narrow through midday, and widen into the close — mirroring the U-shaped volatility pattern (Ch. 15).

## 7.7 Measuring Spreads from TAQ Data

Practical computation requires care:

1. **Quote matching:** use NBBO at time $t$ (not venue-specific quotes) for decision-time benchmarks.
2. **Trade signing:** Lee–Ready (1991) algorithm — compare trade price to midpoint; tick test for midpoint trades.
3. **Horizon choice:** $\Delta$ for realized spread typically 5–30 minutes; too short captures microstructure bounce, too long includes unrelated news.
4. **Sample selection:** exclude opening/closing prints, outliers, and crossed markets.

## 7.8 Worked Example: Computing Realized Spreads

Stock trades at ask $a = 50.02$ with NBBO midpoint $m_t = 50.00$ (half-spread paid = 0.02). Five minutes later midpoint is $m_{t+5} = 50.03$. Then

$$
ES = 2(50.02 - 50.00) = 0.04,\quad
PI = 2(50.03 - 50.00) = 0.06,\quad
RS = ES - PI = -0.02.
$$

Negative realized spread means the market maker (counterparty) lost 2 cents on average to adverse selection — the trade was informed. A market maker quoting at 50.02 should have demanded a wider spread or quoted more selectively.

## 7.9 Summary

Spread decomposition separates the price of immediacy into adverse selection, inventory, and processing components. Roll's estimator recovers spreads from price autocovariance when quotes are unavailable; effective/realized spreads using quote and midpoint data provide the modern standard. The decomposition is the empirical bridge between the theoretical models of Chapters 4–6 and execution-cost measurement in Chapters 16 and TCA practice.

## 7.10 Decomposition for Market Makers: The Revenue Equation

For a market maker, the per-trade economics can be written precisely. Suppose the maker sells at ask $a_t$ to an incoming buy order, when midpoint is $m_t$. Define the half-spread captured as $h_t = a_t - m_t$. Over horizon $\Delta$, the midpoint moves to $m_{t+\Delta}$. The maker's profit per share is:

$$
\pi = a_t - m_{t+\Delta} = \underbrace{(a_t - m_t)}_{h_t \text{ captured}} - \underbrace{(m_{t+\Delta} - m_t)}_{\text{adverse drift}}.
$$

The expected profit is $\mathbb{E}[\pi] = h_t - \mathbb{E}[\Delta m \mid \text{buy order}]$. For the maker to break even in expectation (Glosten-Milgrom), $h_t = \mathbb{E}[\Delta m \mid \text{buy}]$ — the half-spread equals expected adverse drift. Empirically, realized spreads are positive on average because makers also earn the **queue-position option value** and **rebate**.

### 7.10.1 The Realized Spread as a Function of Order Type

| Order type | Quoted half-spread | Realized spread (5min) | Interpretation |
|---|---|---|---|
| Displayed limit (maker) | +0.5 tick | +0.1–0.3 tick | Profitable but thin margin |
| Midpoint peg | 0 (half-spread) | −0.1 to +0.1 tick | Adverse selection concentrated |
| Dark pool fill | 0 | −0.2 to 0 tick | Most toxic |
| Internalized retail | +0.5 cent | +0.3–0.5 cent | Least toxic (uninformed flow) |

The pattern confirms theory: the more "hidden" or "toxic" the venue, the lower the realized spread — adverse selection is priced into where flow executes.

## 7.11 Spread Decomposition Across Market Conditions

The spread components vary systematically:

- **Volatility:** high-vol periods → wider spreads, higher adverse-selection component (more informed flow during uncertainty).
- **Time of day:** open and close have wider spreads (more information, auction imbalance); midday narrower.
- **News events:** spreads widen dramatically around earnings, Fed announcements — the adverse-selection component spikes.
- **Tick constraint:** for low-priced stocks, the minimum tick binds — quoted spread = 1 tick, but effective spread can be smaller via midpoint/sub-penny.

### Worked example: Earnings-day spread

Stock normally spreads 2 cents (4bp). On earnings day, spread widens to 15 cents (30bp) in the hour before announcement, then collapses to 3 cents after. The widening is almost entirely adverse selection — informed traders are active, market makers demand compensation.

## 7.12 Effective Spread vs. Implementation Shortfall

Effective spread measures *per-trade* cost; implementation shortfall (Chapter 17) measures *per-order* cost including timing and fees. For a parent order executed via VWAP, the IS decomposes as:

$$
\text{IS} = \underbrace{\text{effective spread}}_{\text{per-trade}} + \underbrace{\text{timing cost}}_{\text{arrival vs. decision}} + \underbrace{\text{market impact}}_{\text{size effect}} + \underbrace{\text{fees}}_{\text{explicit}}.
$$

The effective spread is the largest component for small orders; impact dominates for large orders. TCA must decompose all components to attribute cost correctly.

## 7.13 Practical Spread Measurement

For accurate spread statistics:

1. **Use NBBO at decision time**, not venue-specific quotes.
2. **Sign trades correctly** (Lee-Ready or exchange flags).
3. **Choose horizon** $\Delta$ carefully — 5–30 min for daily data, 1–5 sec for intraday.
4. **Exclude auctions** and clearly erroneous prints.
5. **Weight by volume** — large trades matter more than small.
6. **Report by order type** — market vs. limit vs. midpoint have different spread economics.

## 7.14 Summary (Extended)

Spread decomposition separates the price of immediacy into adverse selection, inventory, and processing costs. Roll's estimator recovers spreads from autocovariance; effective/realized spreads measure execution economics; the decomposition varies with volatility, time, and news. The realized spread is the market maker's profit — positive for noise flow, near zero for informed flow. Chapter 17 develops TCA and implementation shortfall.

## References

- Roll, R. (1984). A simple implicit measure of the effective bid-ask spread in an efficient market. *Journal of Finance*, 39(4), 1127–1139.
- Huang, R. D., & Stoll, H. R. (1997). The components of the bid-ask spread: a general approach. *Review of Financial Studies*, 10(4), 995–1034.
- Lee, C. M. C., & Ready, M. J. (1991). Inferring trade direction from intraday data. *Journal of Finance*, 46(2), 733–746.
- Foucault, T., Pagano, M., & Röell, A. (2013). *Market Liquidity: Theory, Evidence, and Policy*. Oxford University Press.
- Boehmer, E., Grammig, J., & Theissen, E. (2007). Estimating the probability of informed trading. *J. Financial Markets*, 10(3), 270–295.
