---
title: "04. Adverse Selection: The Glosten–Milgrom Model"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/04_Glosten_Milgrom_Adverse_Selection.md
document_type: document
last_reviewed: 2026-11-30
---
# 04. Adverse Selection: The Glosten–Milgrom Model

## 4.1 The Adverse Selection Problem

Adverse selection arises whenever a liquidity provider trades against counterparties who may be better informed. The canonical statement (Akerlof 1970, applied to markets by Glosten & Milgrom 1985): a market maker who quotes a single price attracts sellers when the true value is low and buyers when it is high, so unconditional trades are on average unfavorable. The bid–ask spread must compensate the market maker for this **winner's curse**.

Formally, let $V$ be the random fundamental value, distributed with prior $\pi(v)$, and let order flow carry information about $V$. A market maker quoting ask $a$ and bid $b$ faces expected profit per unit time:

$$
\Pi = \lambda_a (a - \mathbb{E}[V \mid \text{buy order}]) \cdot \mu_a - \lambda_b (\mathbb{E}[V \mid \text{sell order}] - b) \cdot \mu_b
$$

where $\lambda_a, \lambda_b$ are arrival rates of buy/sell market orders and $\mu$ are order sizes. Zero-profit competition among market makers drives $\Pi \to 0$, determining the quotes.

## 4.2 The Glosten–Milgrom (1985) Model

Setup:

- One risky asset with value $V \in \{v_L, v_H\}$ with prior $\Pr(V=v_H)=\pi$.
- A sequence of risk-neutral traders arrive; each is either **informed** (observes $V$) with probability $\mu$, or **uninformed** (random buy/sell) with probability $1-\mu$.
- Competing risk-neutral market makers observe the entire order flow but not $V$; they set bid $b$ and ask $a$ each period and break even in expectation.
- Informed traders buy iff $V > a$ and sell iff $V < b$; uninformed trade randomly.

Let $q_t = \Pr(V = v_H \mid \text{history through } t)$ be the market maker's posterior — the **market belief**. After observing a buy order, Bayes' rule gives the posterior $q^+$:

$$
q^+ = \frac{\pi \big[\mu + (1-\mu)/2\big]}{\pi\big[\mu + (1-\mu)/2\big] + (1-\pi)(1-\mu)/2}
$$

because given $V = v_H$, a buy order arrives if the trader is informed (prob $\mu$) or uninformed-and-buying (prob $(1-\mu)/2$); given $V = v_L$, only uninformed buyers trade. Similarly after a sell order:

$$
q^- = \frac{\pi (1-\mu)/2}{\pi(1-\mu)/2 + (1-\pi)\big[\mu + (1-\mu)/2\big]}.
$$

Zero-profit quoting implies

$$
a = \mathbb{E}[V \mid \text{buy}] = q^+ v_H + (1-q^+) v_L, \qquad
b = \mathbb{E}[V \mid \text{sell}] = q^- v_H + (1-q^-) v_L.
$$

The **bid–ask spread** $s = a - b$ is therefore entirely an adverse-selection cost: it equals the difference in posterior means induced by order flow.

### Worked example

Let $v_L = 90$, $v_H = 110$, $\pi = 0.5$, $\mu = 0.3$. Then $(1-\mu)/2 = 0.35$ and the buy-order likelihood weights are $0.65$ (high state) vs. $0.35$ (low state). Since priors are equal,

$$
q^+ = \frac{0.5 \cdot 0.65}{0.5\cdot0.65 + 0.5\cdot0.35} = \frac{0.65}{1.0} = 0.65,
$$

$$
q^- = \frac{0.5\cdot0.35}{0.5\cdot0.35 + 0.5\cdot0.65} = 0.35.
$$

Then

$$
a = 0.65(110) + 0.35(90) = 103, \qquad
b = 0.35(110) + 0.65(90) = 97,
$$

so $s = 6$. Note $s > v_H - v_L = 20$? No — $s = 6 < 20$, consistent with trade occurring. If $\mu \to 1$ (fully informed flow), $q^+ \to 1$, $q^- \to 0$, and $a \to 110$, $b \to 90$: the spread widens to the full support of $V$ and trade collapses — the classic Glosten–Milgrom no-trade region.

## 4.3 Dynamics: The Market Learns

Repeated trading is a **Bayesian learning** process. Each buy pushes $q$ up; each sell pushes $q$ down. With probability 1 the posterior converges to the truth $V$, after which informed traders stop trading (no profit) and only uninformed flow remains, so the spread narrows to reflect residual uncertainty. This produces the **spread dynamics** observed empirically: spreads widen after order-flow surprises and narrow as information is incorporated.

The model also predicts a positive relation between spread and information asymmetry ($\mu$), and that **trade reveals information**: price changes are serially correlated in the direction of order-flow imbalance — a primitive version of the propagator model (Ch. 7).

## 4.4 Extensions

- **Multiple price levels:** Glosten (1994) and later work extend to finite grids, generating the full LOB as an outcome of adverse selection rather than an assumption.
- **Risk aversion:** Ho & Stoll (1981) show inventory risk adds an inventory-holding component to the spread: $s = s_{\text{info}} + s_{\text{inv}}$.
- **Dealers vs. customers:** the model distinguishes liquidity suppliers who absorb flow at a cost from end traders.
- **Discrete vs. continuous time:** Easley, Kiefer, O'Hara & Paperman (1996) develop the **PIN model** — probability of informed trading — estimating $\mu$-like parameters from buy/sell arrival counts.

### Worked example: spread decomposition intuition

In the Ho–Stoll extension with inventory aversion, a market maker with inventory $I$ shades quotes by $\gamma \sigma^2 I$ where $\gamma$ is risk aversion and $\sigma^2$ per-period variance. Total half-spread:

$$
\frac{s}{2} = \underbrace{\frac{\text{adverse selection}}{2}}_{\text{Glosten–Milgrom}} + \underbrace{\gamma \sigma^2 I}_{\text{inventory}}.
$$

Empirical decompositions (e.g., Huang & Stoll 1997) attribute roughly half of observed spreads to adverse selection in large-cap equities, with the rest split between inventory and order-processing costs.

## 4.5 Empirical Content and Limitations

Glosten–Milgrom delivers three robust predictions: (i) spreads compensate for asymmetric information; (ii) prices follow a martingale with order flow as the information carrier; (iii) trade intensity and spread are related. However, the binary-value, per-period structure is restrictive. Modern usage treats it as the **microfoundation for spread components** rather than a literal model: realized-spread decompositions (Ch. 6) estimate the adverse-selection component directly from post-trade price drift.

## 4.6 Summary

Adverse selection is the first-order cost of immediacy. The Glosten–Milgrom model shows how competition among risk-neutral market makers translates order-flow information into bid–ask spreads via Bayesian updating, and predicts spread widening with informed participation and convergence of beliefs through trade. The next chapter develops Kyle's (1985) continuous-time model, which endogenizes price impact as a linear function of order flow.

## 4.7 Extensions: Multi-Period and Multi-Asset Versions

### 4.7.1 Multi-Period Glosten-Milgrom

The single-period model extends to multiple trading rounds where market makers update beliefs after each trade. The posterior $q_t$ follows a martingale under the market maker's information — each trade is a signal that moves beliefs toward the truth. The spread dynamics reflect the remaining uncertainty: wide when beliefs are uncertain, narrow as information accumulates.

In continuous time, the belief process $q_t$ is a martingale converging to the true value $V$; the spread $s_t = a_t - b_t$ is proportional to the posterior variance — the **learning premium**.

### 4.7.2 Glosten (1994): The Limit Order Book as Adverse Selection

Glosten's extension derives the *entire* limit order book from adverse selection: each price level's depth reflects the probability that orders at that level are adversely selected. Deeper levels (further from midprice) have less adverse selection (orders there are less likely to be hit by informed flow) but also less execution probability — generating the observed book shape.

### 4.7.3 Multi-Asset Adverse Selection

When multiple assets are traded, information about one asset's value may signal about correlated assets. A market maker quoting asset A must account for order flow in asset B — cross-asset adverse selection. This underlies **lead-lag** effects and **cross-impact** in execution (Chapter 8).

## 4.8 Empirical Tests of Adverse Selection

How to test whether spreads compensate for adverse selection:

### 4.8.1 Realized Spread Decomposition

Compute realized spread (Chapter 7) for different order types and trader categories. If adverse selection is priced correctly, realized spreads should be ~zero for the marginal trader — the quoted spread exactly compensates for expected drift. Empirically, realized spreads are positive for most flow but near zero for the most toxic (informed) flow — consistent with Glosten-Milgrom.

### 4.8.2 PIN Estimation

The **Probability of Informed Trading (PIN)** model (Easley, Kieran, O'Hara & Paperman 1996) estimates the fraction of volume that is informed from buy/sell arrival counts:

$$
\text{PIN} = \frac{\alpha \mu}{\alpha \mu + 2\varepsilon},
$$

where $\alpha$ is the probability of an information event, $\mu$ the informed arrival rate, $\varepsilon$ the uninformed arrival rate per side. Estimated by ML on daily buy/sell counts. High PIN → high adverse selection → wider spreads — the Glosten-Milgrom prediction tested.

### Worked example: PIN for two stocks

Stock A (large-cap): PIN = 0.15 — 15% of volume informed. Stock B (small-cap): PIN = 0.35 — more asymmetric information. Spreads: A ~0.05%, B ~0.30% — consistent with higher adverse selection in B.

### 4.8.3 Spread vs. PIN Regression

Cross-sectional regression: $\text{spread}_i = \alpha + \beta \cdot \text{PIN}_i + \gamma \cdot \text{controls}$. Significant $\beta > 0$ supports adverse-selection theory. Empirical studies find $\beta$ significant but explain only part of spread variation — inventory and processing costs matter too.

## 4.9 The Winner's Curse in Market Making

The Glosten-Milgrom model is a **winner's curse** model: the market maker who quotes the best price attracts the most informed order flow — the trades that execute are disproportionately those where the trader knows something the maker doesn't. The spread is the compensation for this curse.

This has a striking implication for **queue position**: an order at the front of the queue is *more* likely to be adversely selected than one at the back — the first fill is the most informed. This is why fill probability and adverse selection are inversely related (Chapter 12).

## 4.10 Summary (Extended)

Adverse selection is the first-order cost of immediacy, formalized by Glosten-Milgrom's Bayesian learning model. Extensions (Glosten 1994, multi-asset, PIN) generate the LOB shape and provide empirical tests. The winner's curse explains why passive fills are systematically disadvantaged and why spreads widen with information asymmetry. Chapter 5 develops Kyle's continuous-time model of price impact.

## References

- Glosten, L. R., & Milgrom, P. R. (1985). Bid, ask and transaction prices in a specialist market with heterogeneously informed traders. *J. Financial Economics*, 14(1), 71–100.
- Akerlof, G. A. (1970). The market for "lemons". *Quarterly Journal of Economics*, 84(3), 488–500.
- Ho, T., & Stoll, H. R. (1981). Optimal dealer pricing under transactions and return uncertainty. *J. Financial Economics*, 9(1), 47–73.
- Glosten, L. R. (1994). Is the electronic open limit order book inevitable? *J. Finance*, 49(4), 1127–1161.
- Easley, D., Kiefer, N. M., O'Hara, M., & Paperman, J. B. (1996). Liquidity, information, and infrequently traded stocks. *J. Finance*, 51(4), 1405–1436.
