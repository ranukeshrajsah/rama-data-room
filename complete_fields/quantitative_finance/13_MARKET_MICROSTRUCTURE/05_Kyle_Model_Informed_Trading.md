---
title: 05. The Kyle Model and Informed Trading
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/05_Kyle_Model_Informed_Trading.md
document_type: document
last_reviewed: 2026-11-30
---
# 05. The Kyle Model and Informed Trading

## 5.1 Model Setup

Kyle (1985), *"Continuous Auctions and Insider Trading"*, provides the canonical model of strategic insider trading and its aggregation into prices. Three risk-neutral agents trade a single risky asset over $N$ discrete auctions:

- **The insider** observes the asset's terminal value $\tilde{v} \sim N(p_0, \Sigma_0)$ before trading.
- **Noise traders** submit a random, price-inelastic order $u_t \sim N(0, \sigma_u^2)$ each period.
- **A competitive market maker** observes aggregate order flow $y_t = x_t + u_t$ (insider's $x_t$ plus noise $u_t$) and sets a price $p_t$ equal to the conditional expectation $\mathbb{E}[\tilde{v} \mid \text{all order flow through } t]$ — earning zero profit.

The insider chooses the sequence $\{x_t\}$ to maximize expected terminal profit $\mathbb{E}[\sum_t x_t (\tilde{v} - p_t)]$.

## 5.2 Linear Equilibrium

Conjecture a **linear equilibrium**:

$$
p_t = p_{t-1} + \lambda\, y_t, \qquad x_t = \beta\,(\tilde{v} - p_{t-1})
$$

where $\lambda > 0$ is the **market depth parameter** (inverse depth: price impact per unit order flow) and $\beta \in (0,1)$ is the insider's trading intensity. Price follows a random walk driven by order flow, and $\lambda$ is constant across periods.

Substituting the insider's strategy into aggregate flow:

$$
y_t = \beta(\tilde{v} - p_{t-1}) + u_t.
$$

The market maker's pricing rule $p_t = \mathbb{E}[\tilde{v} \mid \mathcal{F}_t]$ with $\mathcal{F}_t$ the filtration of order flow implies, by the projection theorem, that $p_t$ is a martingale with increments

$$
p_t - p_{t-1} = \frac{\text{Cov}(\tilde{v}, y_t \mid \mathcal{F}_{t-1})}{\text{Var}(y_t \mid \mathcal{F}_{t-1})}\, y_t.
$$

Compute the conditional moments: $\mathbb{E}[\tilde{v} - p_{t-1} \mid \mathcal{F}_{t-1}] = 0$ and, since $p_{t-1}$ is a martingale incorporating past flow, the remaining uncertainty is $\Sigma_{t-1} = \text{Var}(\tilde{v} \mid \mathcal{F}_{t-1})$. Then

$$
\text{Cov}(\tilde{v}, y_t) = \beta\, \Sigma_{t-1}, \qquad
\text{Var}(y_t) = \beta^2 \Sigma_{t-1} + \sigma_u^2.
$$

Hence

$$
\lambda = \frac{\beta \Sigma_{t-1}}{\beta^2 \Sigma_{T-1} + \sigma_u^2}.
$$

## 5.3 Solving for Equilibrium

The insider's problem: maximize $\mathbb{E}[x_t(\tilde{v} - p_t)] = x_t(\tilde{v} - p_{t-1} - \lambda x_t - \lambda u_t)$; since $u_t$ is mean-zero and independent, the per-period objective reduces to $x_t(\tilde{v} - p_{t-1}) - \lambda x_t^2$. FOC:

$$
x_t = \frac{\tilde{v} - p_{t-1}}{2\lambda}.
$$

Matching to the conjectured $x_t = \beta(\tilde{v} - p_{t-1})$ gives $\beta = 1/(2\lambda)$. Combined with the market-maker condition, and the recursion for conditional variance $\Sigma_t = \Sigma_{t-1} - \lambda \beta \Sigma_{t-1} = (1 - \lambda\beta)\Sigma_{t-1}$ (since $\lambda\beta = 1/2$, $\Sigma_t = \Sigma_{t-1}/2$ each period), one obtains the closed form for $N$ auctions:

$$
\boxed{\;\lambda = \frac{1}{2}\sqrt{\frac{\Sigma_0}{N\,\sigma_u^2}},\qquad
\beta = \sqrt{\frac{N\,\sigma_u^2}{\Sigma_0}},\qquad
\Sigma_N = \frac{\Sigma_0}{2^N}.\;}
$$

Wait — more precisely, with $N$ periods and variance halving each period, $\Sigma_{t} = \Sigma_0 / 2^t$ requires the recursion $\Sigma_t = \Sigma_{t-1}(1 - \lambda\beta)$ with $\lambda\beta = 1/2$ only if $\lambda$ is constant; the standard result (Kyle 1985, eq. for finite $N$) is:

$$
\lambda_t = \frac{1}{2}\sqrt{\frac{\Sigma_{t-1}}{\sigma_u^2}}, \qquad
\Sigma_t = \frac{1}{2}\Sigma_{t-1},
$$

giving $\Sigma_N = \Sigma_0/2^N$ and $\lambda_t = \frac{1}{2}\sqrt{\Sigma_0/(2^{t-1}\sigma_u^2)}$. In the continuous-time limit $N\to\infty$, $\lambda_t$ declines over time: the insider trades aggressively early and less later, total insider profit is $\frac{1}{2}\sqrt{\Sigma_0}\sigma_u \cdot (\text{scale})$, and **half of the total price variance is due to the insider's information** — the famous result that informed trading accounts for half of price discovery variance.

## 5.4 Economic Interpretation

- **Price impact $\lambda$** measures illiquidity: $\lambda = 1/(2 \times \text{depth})$. Large $\sigma_u^2$ (more noise) → smaller $\lambda$ (deeper market, less impact per unit flow) — camouflage protects the insider.
- **Insider profit** $= \mathbb{E}[\sum_t x_t(\tilde v - p_t)] = \frac{1}{2}\sigma_u\sqrt{\Sigma_0}\cdot\sqrt{N}$ in discrete time scales; in continuous time profit is finite and increasing in $\sigma_u$ — noise trading subsidizes insider rents.
- **Price is a martingale:** $p_t = \mathbb{E}[\tilde v \mid \mathcal{F}_t]$, so prices are efficient conditional on public order flow — the **efficiency of prices** result.
- **Order flow autocorrelation:** since $x_t$ depends on $\tilde v - p_{t-1}$ which itself depends on past flow, insider orders are serially correlated, generating the long-memory order flow documented empirically (Ch. 3). Kyle's model thus provides a microfoundation for order-flow persistence.

## 5.5 Empirical Estimation of Lambda

The Kyle lambda is estimated by regressing price changes on signed order flow:

$$
\Delta p_t = \lambda \cdot \text{OFI}_t + \varepsilon_t, \qquad
\text{OFI}_t = \sum_i \text{signed volume at } i.
$$

Common implementations use order-flow imbalance over short windows (e.g., Cont, Kukanov & Stoikov 2014) or trade-sign imbalance (Lee & Ready 1991 signing). Typical estimates for large-cap U.S. equities: $\lambda \approx 0.5$–$2.0$ basis points per $10^6$ shares of signed imbalance, varying inversely with dollar volume. The lambda is **state-dependent**: it rises with volatility, falls with depth, and spikes during news.

### Worked example: calibrating lambda

Suppose $\Delta p$ in dollars per share regressed on signed volume $V$ in millions of shares gives slope $\hat\lambda = 0.0008$ $/\text{Mshare}$. For a stock at $p = \$100$, one million net buy shares move price by $0.08$ dollars = 8 bp. A metaorder of 10M shares executed uniformly generates cumulative permanent impact $\approx \hat\lambda \times 10 = \$0.80$ if impact were linear — but empirically impact is concave (Ch. 7), so realized impact is closer to $0.80 \times \sqrt{10}/10 \approx 0.25$ dollars, illustrating why Kyle's linear benchmark overstates large-order impact.

## 5.6 Extensions and Limitations

- **Multiple assets:** Back (1992) extends Kyle to correlated assets; portfolio-insider trades across securities.
- **Risk aversion:** Subrahmanyam (1991) shows risk-averse insiders trade less aggressively, widening effective spreads.
- **Discrete pricing / tick constraints:** moving to tick grids produces GMM-style equilibria with spread components.
- **Limitations:** Kyle's linear impact is a benchmark, not a law — empirically impact is concave in size and transient (Ch. 7). The model's main lasting contributions are the martingale price property, the information share of order flow, and the lambda as a measurable illiquidity index (Amihud 2002 builds on it).

## 5.7 Summary

Kyle's model derives price impact endogenously: a strategic insider trades against noise traders, the market maker filters order flow into prices via Bayesian updating, and the resulting linear impact coefficient $\lambda$ governs both price dynamics and insider profits. It rationalizes why order flow predicts returns, why prices are martingales, and why liquidity is valued. Chapter 7 shows how the linear benchmark fails at metaorder scale and develops the square-root and propagator alternatives.

## 5.7 Empirical Implementation: Estimating Lambda

Kyle's lambda is estimated by regressing price changes on signed order flow. Practical implementation details:

### 5.7.1 Order-Flow Imbalance (OFI) Construction

The simplest signed volume measure: $\text{OFI}_t = \sum_i q_i$ where $q_i = +v_i$ for buys, $-v_i$ for sells. More sophisticated measures (Cont, Kukanov & Stoikov 2014) use **order-book events** — the net change in bid/ask depth at the best levels — which better captures the information content of order flow than trade signs alone.

### 5.7.2 Regression Specification

$$
\Delta p_t = \lambda \cdot \text{OFI}_t + \gamma_1 \Delta p_{t-1} + \cdots + \gamma_p \Delta p_{t-p} + \varepsilon_t.
$$

The lagged price changes control for serial correlation; $\hat\lambda$ is the Kyle lambda. For intraday data, use 1-second or 100ms intervals; for daily, use signed volume over the day.

### 5.7.3 Lambda as Illiquidity Measure

Kyle's lambda is a **price-impact** measure: $\lambda = \partial p / \partial Q$ — the marginal price move per unit order flow. It relates to other illiquidity measures:

- **Amihud (2002):** $|r_t|/\text{DVol}_t$ — impact per dollar volume (daily).
- **Roll spread:** implied spread from autocovariance.
- **Effective spread:** execution cost per trade.
- **Kyle lambda:** impact per unit signed volume (intraday).

All measure illiquidity but at different frequencies and with different information content. Kyle lambda is the most direct microstructure measure — it captures the *causal* effect of order flow on price.

### Worked example: Lambda estimation

1-second intervals for a liquid stock. Regress $\Delta p_t$ (in dollars) on $\text{OFI}_t$ (in shares): slope $\hat\lambda = 1.2 \times 10^{-7}$ dollars/share = $0.12$ bp per 1,000 shares. For a $100 stock, a 1M-share metaorder executed uniformly would generate impact ~$1.2 \times 10^{-7} \times 10^6 / 100 = 12$ bp if linear — but empirically impact is concave (Chapter 8), so realized impact ~$5$ bp.

## 5.8 Kyle's Lambda and the Square-Root Law

Kyle's linear impact $I = \lambda Q$ holds for *small* orders in the single-period model. For *large* metaorders executed over time, empirical impact follows the **square-root law** $I = Y\sigma\sqrt{Q/V}$ (Chapter 8). The reconciliation:

- Kyle's lambda applies to *order flow* (the $y_t$ in the model), not directly to *metaorder size*.
- A metaorder of size $Q$ executed over $T$ periods generates order flow $Q/T$ per period; total impact is the sum of per-period impacts.
- If impact is linear per period, total is linear in $Q$ — but empirically the per-period impact *decreases* as the metaorder progresses (transient impact decays), yielding the square-root form.

The propagator model (Chapter 8) formalizes this: each child order's impact decays over time, so later children face partially-decayed earlier impact — generating sublinear total impact.

## 5.9 Kyle's Model and Market Efficiency

Kyle's central result — price is a martingale $p_t = \mathbb{E}[\tilde v \mid \mathcal{F}_t]$ — is the microfoundation for **semi-strong market efficiency**: prices reflect all public information (order flow is public). The insider's profit comes from private information; noise traders lose to the insider but are compensated by liquidity provision.

This has a welfare interpretation: the insider's profit is the *cost* of price discovery — society pays for information aggregation through trading losses. The Kyle lambda measures this cost.

## 5.10 Summary (Extended)

Kyle's model derives linear price impact endogenously from strategic insider trading against noise traders. Lambda measures illiquidity at the trade level; empirical metaorder impact follows the square-root law. The model rationalizes order-flow predictability, martingale prices, and the information share of trading — the microfoundation for much of market microstructure.

## References

- Kyle, A. S. (1985). Continuous auctions and insider trading. *Econometrica*, 53(6), 1315–1335.
- Back, K. (1992). Insider trading in continuous time. *Review of Financial Studies*, 5(3), 387–409.
- Subrahmanyam, A. (1991). Risk aversion, market liquidity, and price efficiency. *Review of Financial Studies*, 4(2), 417–441.
- Amihud, Y. (2002). Illiquidity and stock returns: cross-section and time-series effects. *J. Financial Markets*, 5(1), 31–56.
- Cont, R., Kukanov, A., & Stoikov, S. (2014). The price impact of order book events. *J. Financial Econometrics*, 12(1), 47–88.
- Hasbrouck, J. (1991). Measuring the information content of stock trades. *J. Finance*, 46(1), 179–207.
