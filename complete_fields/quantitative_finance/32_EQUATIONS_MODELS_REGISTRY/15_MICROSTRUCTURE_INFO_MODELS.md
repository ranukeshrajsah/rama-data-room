---
title: "Market Microstructure Models — Information, Adverse Selection, and Price Discovery"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/15_MICROSTRUCTURE_INFO_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Sequential-trade models (Glosten–Milgrom, Kyle), spread decomposition (Roll, Hasbrouck), and the theoretical foundation of bid–ask spreads. Extends `06_TRADING_MICROSTRUCTURE_MODELS.md` and `13/14_MARKET_MICROSTRUCTURE`."
---
# Market Microstructure Models — Information, Adverse Selection, and Price Discovery

**Status:** Deep (expanded)
**Scope:** Sequential-trade models (Glosten–Milgrom, Kyle), spread decomposition (Roll, Hasbrouck), and the theoretical foundation of bid–ask spreads. Extends `06_TRADING_MICROSTRUCTURE_MODELS.md` and `13/14_MARKET_MICROSTRUCTURE`.

---

## 1. Glosten–Milgrom (1985) — Adverse Selection

### 1.1 Model Setup

A single market maker quotes bid $b$ and ask $a$; a fraction of traders are informed (know the true value $V$) and the rest are noise/uninformed. The market maker sets prices so that expected profit is zero given order flow:

$$b = E[V \mid \text{sell order}], \qquad a = E[V \mid \text{buy order}].$$

The spread $a - b$ compensates the market maker for **adverse selection** — losses to informed traders who know $V$ better than the quote.

### 1.2 Key Results

- **Spread decomposition:** $\frac{a-b}{2} \approx \frac{\text{adverse selection cost}}{\text{probability of trade}}$ — wider spreads when informed trading is more likely.
- **Trade reveals information:** each transaction updates the market maker's belief about $V$; prices follow a martingale in transaction time (Glosten–Milgrom implies a martingale in **event time**, not calendar time).
- **Sequential trade:** each trade is conditionally independent given current beliefs, but beliefs update after each trade.

### 1.3 Limitations

- Single market maker; no strategic competition.
- Assumes only one informed trader type (extreme: knows $V$ exactly or nothing).
- Does not model order-book dynamics or queue position.

**Canonical reference:** Glosten & Milgrom (1985), "Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders," *Journal of Financial Economics* 14(1), 71–100.

---

## 2. Kyle (1985) — Strategic Insider

### 2.1 Model Setup

A risk-neutral insider observes the asset's true value $V$ and chooses a quantity $x$ to submit to a competitive risk-neutral market maker. Noise traders submit $u \sim N(0, \sigma_u^2)$; total order flow is $y = x + u$. The market maker observes only aggregate order flow $y$ and sets price

$$p(y) = E[V \mid y] = \mu + \lambda y,$$

where $\lambda = \frac{\sigma_v}{2\sigma_u}$ (Kyle's lambda) measures price impact per unit of order flow.

### 2.2 Equilibrium

The insider maximizes expected profit $E[(V - p(y))x]$. In the unique linear equilibrium:

- **Insider strategy:** $x = \frac{1}{2\lambda}(V - \mu) = \frac{\sigma_u}{\sigma_v}(V - \mu)$ — trades more aggressively when value deviates further from prior mean.
- **Price impact:** $\lambda$ balances insider's desire to conceal with market maker's need to infer.
- **Information revelation:** after trading, price fully reflects $V$ (semi-strong efficiency) — the insider breaks even.

### 2.3 Extensions

- **Sequential Kyle:** multiple periods with insider gradually revealing information; price converges to $V$ over time.
- **Kyle + noise trader risk:** market maker is risk-averse → wider spreads, partial revelation.

### 2.4 Limitations

- Single insider, single period (in basic model); no limit order book.
- Assumes Gaussian noise — real order flow has fat tails and serial dependence.
- $\lambda$ is a reduced-form impact parameter, not micro-founded.

**Canonical reference:** Kyle (1985), "Continuous Auctions and Insider Trading," *Econometrica* 53(6), 1315–1335.

---

## 3. Roll (1984) — Spread from Serial Covariance

### 3.1 Model

Observed transaction price $P_t = V_t + s_t$ where $V_t$ is the true value (random walk) and $s_t$ is a bid–ask bounce component ($s_t = +c/2$ for buy, $-c/2$ for sell, alternating). If $s_t$ is serially uncorrelated and $V_t$ is a martingale, then

$$\mathrm{Cov}(\Delta P_t, \Delta P_{t-1}) = -\frac{c^2}{4}$$

and the effective spread is

$$c = 2\sqrt{-\mathrm{Cov}(\Delta P_t, \Delta P_{t-1})}.$$

### 3.2 Properties

- **Model-free estimate** of the spread from price autocovariance alone — no transaction data needed.
- **Limitation:** assumes spread is constant and bounce is iid; real spreads vary with volatility, inventory, and time of day; the estimator is biased if $V_t$ has autocorrelated changes.

**Canonical reference:** Roll (1984), "A Simple Implicit Measure of the Effective Bid–Ask Spread in an Efficient Market," *Journal of Finance* 39(4), 1127–1139.

---

## 4. Hasbrouck (1991) — Price Discovery and Information Share

### 4.1 Model

Hasbrouck models prices across multiple markets (e.g., NYSE and regional exchanges) as a vector error-correction system:

$$\Delta p_t = \alpha (p_{t-1}^{(1)} - p_{t-1}^{(2)}) + \varepsilon_t,$$

where $p_t$ is the vector of prices in different venues and $\varepsilon_t$ is the vector of innovations. The **information share** of market $i$ is the proportion of the efficient-price innovation variance attributable to market $i$:

$$IS_i = \frac{(\psi_i \sigma_i)^2}{\psi^\top \Omega \psi},$$

where $\psi$ is the common-trend vector (from the Beveridge–Nelson decomposition) and $\Omega$ is the innovation covariance.

### 4.2 Properties

- Decomposes which market leads price discovery.
- Extended to multi-asset price discovery (futures vs. spot, ETFs vs. constituents).
- **Limitation:** information shares sum to 100% only under specific orthogonalization; ordering matters when innovations are correlated (use Cholesky factorization — results depend on ordering).

**Canonical reference:** Hasbrouck (1991), "Measuring the Information Content of Stock Trades," *Journal of Finance* 46(1), 179–207; Hasbrouck (1995) "One Security, Many Markets."

---

## 5. Comparison and When-to-Use

| Model | Question answered | Key output | Assumptions | Best for |
|-------|-------------------|------------|-------------|----------|
| Glosten–Milgrom | Why do spreads exist? | Adverse-selection spread | Sequential trade, one MM | Theory, spread decomposition |
| Kyle | How does informed trading move prices? | Kyle's lambda | Strategic insider, Gaussian noise | Price impact, front-running risk |
| Roll | Estimate spread from prices alone | Effective spread | iid bounce, constant spread | Quick spread estimation |
| Hasbrouck | Who leads price discovery? | Information share | ECM, vector error correction | Multi-venue/multi-asset discovery |

**Recommendation:** use Kyle's lambda for price-impact estimation; Roll's estimator for quick spread proxies; Hasbrouck for multi-market price discovery; Glosten–Milgrom as the theoretical foundation for spread and adverse-selection modeling.

**Canonical references:** Glosten & Milgrom (1985); Kyle (1985); Roll (1984); Hasbrouck (1991, 1995); see also O'Hara (1995) *Market Microstructure Theory*.
