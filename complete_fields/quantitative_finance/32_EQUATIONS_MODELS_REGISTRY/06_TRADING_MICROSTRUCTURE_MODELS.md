---
title: "Equations and Models Registry — Trading, Microstructure, and Execution Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/06_TRADING_MICROSTRUCTURE_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Market microstructure models, optimal execution, market making, statistical arbitrage, and systematic strategy models."
---
# Equations and Models Registry — Trading, Microstructure, and Execution Models

**Status:** Deep
**Scope:** Market microstructure models, optimal execution, market making, statistical arbitrage, and systematic strategy models.

---

## 1. Market Microstructure Models

### 1.1 Kyle (1985) — Strategic Insider Trading

- One risk-neutral insider observes $v = p_0 + u$, $u \sim N(0, \Sigma_0)$.
- $N$ noise traders submit $x \sim N(0, \sigma_u^2)$.
- Market maker sets price $p = p_0 + \lambda x$.

Equilibrium:
$$\lambda = \frac{1}{2}\sqrt{\frac{\Sigma_0}{N\sigma_u^2}}, \quad \beta = \sqrt{\frac{N\sigma_u^2}{\Sigma_0}}$$

where $\beta$ is insider's strategy slope.

**Insights:** Price impact $\lambda$ proportional to information asymmetry; deeper markets (more noise) have lower impact.

**Canonical reference:** Kyle (1985), *Econometrica* 53(6), 1315–1335.

### 1.2 Glosten–Milgrom (1985) — Bid–Ask Spread

Sequential trade model: market maker quotes bid/ask; informed and uninformed traders arrive; spread compensates for adverse selection.

Equilibrium spread:
$$S = \frac{2\gamma \Sigma_0}{1 + \gamma}\cdot\frac{1}{E[\text{volume}]}$$

**Canonical reference:** Glosten and Milgrom (1985), *Journal of Financial Economics* 14(1), 71–100.

### 1.3 Roll (1984) — Serial Covariance

$$\Delta p_t = \frac{S}{2}(Q_t - Q_{t-1}) + \epsilon_t$$

Effective spread estimate:
$$\hat S = 2\sqrt{-\mathrm{Cov}(\Delta p_t, \Delta p_{t-1})}$$

Requires negative serial covariance; if positive, spread is zero or model misspecified.

### 1.4 Hasbrouck (1995) — Information Share

Decomposes variance of efficient price innovation across markets:
$$IS_i = \frac{([\psi]_i)^2 \Omega_{ii}}{\psi \Omega \psi^T}$$

where $\psi$ is common factor weights, $\Omega$ is covariance of market innovations.

### 1.5 Easley–O'Hara PIN Model

Probability of Informed Trading:
$$PIN = \frac{\alpha\mu}{\alpha\mu + 2\epsilon}$$

where $\alpha$ is probability of information event, $\mu$ is informed arrival rate, $\epsilon$ is uninformed arrival rate.

**Canonical reference:** Easley, Kiefer, O'Hara, Paperman (1996), "Liquidity, Information, and Infrequently Traded Stocks," *Journal of Finance* 51(4), 1405–1436.

### 1.6 Almgren–Chriss — Optimal Execution (see `05_RISK_MEASURES_PORTFOLIO_MODELS.md` §4.1)

### 1.7 Obizhaeva–Wang — Transient Impact (see `05_RISK_MEASURES_PORTFOLIO_MODELS.md` §4.2)

---

## 2. Optimal Execution Models

### 2.1 Almgren–Chriss Framework

$$\min_x E[X] + \lambda\mathrm{Var}(X)$$

where $X = \sum_{k=0}^{N-1} x_k S_k - S_0x_0$ is implementation shortfall.

**Components:**
- Permanent impact: $g(v) = \gamma v$ (affects all subsequent trades).
- Temporary impact: $h(v) = \eta v$ (affects current trade only).
- Risk: $\lambda\sigma^2\sum x_k^2\tau$.

**Optimal trajectory:** Exponential decay with boundary conditions.

### 2.2 Obizhaeva–Wang Model

$$S_t = S_0 + \sum_{i=1}^n G(n_i) x_i$$
$$G(n) = \frac{\gamma}{\rho}(1 - e^{-\rho n})$$

where $\rho$ is resilience rate; impact decays exponentially.

### 2.3 Square-Root Law

$$\text{Impact} = Y\sigma\sqrt{\frac{Q}{V}}$$

Empirical; $Y \approx 0.5$–1.0; $Q$ order size, $V$ daily volume.

### 2.4 Propagator Model

$$S_t = S_0 + \sum_{i=1}^t G(t-i) x_i$$

Generalizes Obizhaeva–Wang; $G$ is propagator function.

**Canonical reference:** Gatheral (2010), "No-dynamic-arbitrage and market impact"; Bouchaud, Bonart, Donier, Gould (2018), *Trades, Quotes and Prices*.

---

## 3. Market Making Models

### 3.1 Avellaneda–Stoikov (2008)

$$r(s,t) = s - q\gamma\sigma^2(T-t)$$
$$\delta^a + \delta^b = \gamma\sigma^2(T-t) + \frac{2}{\gamma}\ln\left(1 + \frac{\gamma}{k}\right)$$

where $q$ inventory, $\gamma$ risk aversion, $k$ order arrival intensity, $T$ horizon.

**Extension:** Guéant, Lehalle, Fernandez-Tapia (2013) add order flow imbalance and queue position.

### 3.2 Ho–Stoll (1981)

Multi-period market making; reservation price accounts for inventory and time.

### 3.3 Glosten (1994)

Adverse selection component of spread; limit order book dynamics.

**Canonical reference:** Avellaneda and Stoikov (2008), *Quantitative Finance* 8(3); Guéant (2017), *The Financial Mathematics of Market Liquidity*.

---

## 4. Statistical Arbitrage and Pairs Trading

### 4.1 Ornstein–Uhlenbeck Pairs Trading

Spread $S_t = \ln P_{1,t} - \ln P_{2,t}$ follows:
$$dS_t = \kappa(\theta - S_t)dt + \sigma dW_t$$

Half-life: $t_{1/2} = \ln 2/\kappa$.

**Trading rule:** Enter when $|S_t - \theta| > z_0\sigma_{eq}$, exit when $|S_t - \theta| < z_1\sigma_{eq}$.

### 4.2 Cointegration-Based Pairs

Engle–Granger or Johansen test for cointegration; trade the error-correction term.

### 4.3 Distance Method (Gatev, Goetzmann, Rouwenhorst 2006)

Rank pairs by normalized price distance; trade convergence.

### 4.4 Statistical Arbitrage Factors

- **Residual reversal:** Mean-revert residuals from factor model.
- **Lead-lag:** Lagged cross-asset predictability.
- **Calendar effects:** Day-of-week, turn-of-month.

**Canonical reference:** Gatev et al. (2006), *Journal of Finance* 61(5); Do and Faff (2010), *Journal of Banking & Finance* 34(10); Avellaneda and Lee (2010), "Statistical arbitrage in the US equities market."

---

## 5. Factor Investing and Smart Beta

### 5.1 Factor Zoo

Hundreds of claimed factors; many fail out-of-sample (Harvey, Liu, Zhu 2016; McLean and Pontiff 2016).

### 5.2 Factor Timing

Valuation, momentum, and macro variables predict factor returns (Asness, Moskowitz, Pedersen 2013).

### 5.3 Multi-Factor Models

- **Barra/MSCI:** Commercial risk models with 10+ style factors.
- **Axioma:** Similar; used by institutional investors.
- **Open-source:** `skfolio`, `empyrical`, `alphalens`.

**Canonical reference:** Fama and French (1993, 2015); Carhart (1997); Asness et al. (2013), *Journal of Finance* 68(6).

---

## 6. High-Frequency Trading Models

### 6.1 Order Book Imbalance

$$I_t = \frac{B_t - A_t}{B_t + A_t}$$

where $B_t, A_t$ are bid/ask depths. Predicts short-term price moves.

### 6.2 Queue Position Models

Probability of fill depends on queue position; models by Guéant et al. (2013), Lehalle and Mounjid (2016).

### 6.3 Latency Arbitrage

Exploit speed advantages; models by Budish, Cramton, Shim (2015), "The High-Frequency Trading Arms Race."

**Canonical reference:** Budish, Cramton, Shim (2015), *Quarterly Journal of Economics* 130(4); Hasbrouck and Saar (2013), "Low-latency trading."

---

## 7. Systematic Strategy Frameworks

### 7.1 Trend Following

Time-series momentum (Moskowitz, Ooi, Pedersen 2012):
$$r_{t+1} = \alpha + \beta_{12} r_{t-12:t} + \beta_{1} r_{t-1:t} + \varepsilon$$

Sign of past return predicts future return; works across asset classes.

### 7.2 Carry

Interest rate differential / futures roll yield predicts returns (Koijen, Moskowitz, Pedersen, Vrugt 2018).

### 7.3 Value

Book-to-market, earnings yield, cash-flow yield predict returns (Fama–French; Asness, Moskowitz, Pedersen 2013).

### 7.4 Quality

Profitability, investment, accruals, leverage predict returns (Novy-Marx 2013; Frazzini and Pedersen 2014).

### 7.5 Defensive Equity

Low-beta anomaly; betting-against-beta (Frazzini and Pedersen 2014).

**Canonical reference:** Moskowitz, Ooi, Pedersen (2012), *Journal of Financial Economics* 104(2); Koijen et al. (2018), *Journal of Financial Economics* 127(2); Frazzini and Pedersen (2014), *Journal of Financial Economics* 111(1).

---

## 8. Model Comparison

| Model | Horizon | Data | Complexity | Robustness | Capacity |
|-------|---------|------|------------|------------|----------|
| Kyle | Intraday | Order flow | Medium | Theoretical | N/A |
| Glosten–Milgrom | Intraday | Quotes | Medium | Theoretical | N/A |
| Almgren–Chriss | Execution | Trade data | Medium | High | High |
| Obizhaeva–Wang | Execution | Trade data | Medium | High | High |
| Avellaneda–Stoikov | MM | Order book | Medium | Medium | Medium |
| Pairs OU | Days–weeks | Prices | Low | Medium | Medium |
| Cointegration | Days–weeks | Prices | Medium | Medium | Medium |
| TSMOM | Months | Prices | Low | High | High |
| Carry | Months | Rates | Low | High | High |
| Value | Months–years | Fundamentals | Low | High | Medium |

## 9. Implementation Notes

- **Python:** `zipline`, `backtrader`, `vectorbt`, `bt` for backtesting; `hftbacktest` for HFT; `lmdb` for tick data.
- **Data:** Tick data (LOB), daily bars, fundamentals; survivorship bias correction essential.
- **Validation:** Walk-forward, purged cross-validation, deflated Sharpe ratio (Bailey and López de Prado 2014).
