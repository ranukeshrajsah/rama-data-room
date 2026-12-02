---
title: The Volatility Risk Premium
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/08_VOLATILITY_RISK_PREMIUM.md
document_type: document
last_reviewed: 2026-11-30
---
# The Volatility Risk Premium

## 1. Introduction

The **volatility risk premium** (VRP) — the systematic difference between implied volatility (the market's expectation of future volatility, backed out of option prices) and expected realized volatility (what volatility actually turns out to be) — is one of the most robust and economically important regularities in financial markets. Implied volatility exceeds realized volatility on average by a significant margin, and this gap represents a **risk premium** for bearing volatility risk: investors pay to hedge against volatility spikes, and volatility sellers earn a premium for providing that insurance. This chapter develops the theory of the VRP, its measurement, its term structure, and its use in trading and risk management.

## 2. Definitions and Measurement

### 2.1 Implied vs realized volatility

The VRP at horizon $T$ is defined as

$$
VRP_T = \sigma_{IV,T} - E_t[\sigma_{RV,T}],
$$

where $\sigma_{IV,T}$ is the implied volatility of a $T$-maturity at-the-money option and $E_t[\sigma_{RV,T}]$ is the expected realized volatility over $[t, t+T]$. In practice, $E_t[\sigma_{RV,T}]$ is proxied by historical realized volatility or by a volatility forecast.

### 2.2 Variance vs volatility premium

The premium is more cleanly defined in **variance** terms:

$$
VRP_T^{var} = E_t^{\mathbb{Q}}\Bigl[\frac{1}{T}\int_t^{t+T}\sigma_s^2\,ds\Bigr] - E_t^{\mathbb{P}}\Bigl[\frac{1}{T}\int_t^{t+T}\sigma_s^2\,ds\Bigr],
$$

where $\mathbb{Q}$ is the risk-neutral measure (implied) and $\mathbb{P}$ is the physical measure (realized). The difference between variance premium and volatility premium is a convexity correction: since $\sigma = \sqrt{v}$, $E[\sigma] < \sqrt{E[v]}$, so the volatility premium is slightly smaller than the variance premium divided by $2\sqrt{\bar v}$.

### 2.3 Model-free measurement

The model-free implied variance is the fair strike of a variance swap, computable from the option surface via the **Carr–Madan replication formula**:

$$
E^{\mathbb{Q}}\Bigl[\frac{1}{T}\int_t^{t+T}\sigma_s^2\,ds\Bigr] = \frac{2e^{rT}}{T}\Bigl[\int_0^{F_t} \frac{P(K)}{K^2}dK + \int_{F_t}^\infty \frac{C(K)}{K^2}dK\Bigr],
$$

where $C(K), P(K)$ are call and put prices. This is model-free — it uses only observed option prices. The physical expected variance is estimated from historical realized variance or a forecast model.

### 2.4 The VIX as a VRP measure

The VIX index is (approximately) the model-free implied volatility of the S&P 500 over the next 30 days, computed from SPX option prices. The **VIX premium** is $VIX - E[RV_{30d}]$, which has averaged about 3–5 vol points historically. This is the most widely cited VRP measure.



## 3. Economic Theory

### 3.1 Why does the VRP exist?

Three complementary explanations:

1. **Risk premium for volatility risk:** volatility is negatively correlated with returns (leverage effect). When the market crashes, volatility spikes and investors need insurance. Options are insurance contracts; the VRP is the insurance premium. This is the **risk-based** explanation (Carr and Wu 2016).

2. **Demand for convexity:** institutional investors (pension funds, insurers) buy options for portfolio insurance, creating excess demand for convexity that raises implied vol above expected realized vol. This is the **demand-based** explanation (Bollen and Whaley 2004).

3. **Behavioral:** investors overestimate the probability of extreme events (disaster myopia, availability bias), leading to systematically high option prices. This is the **behavioral** explanation (Bakshi and Kapadia 2003).

All three mechanisms likely contribute; the relative importance is debated.

### 3.2 The variance risk premium as a stochastic discount factor

In asset pricing terms, the VRP is the covariance between returns and volatility innovations:

$$
VRP \approx -\operatorname{Cov}_t\bigl(\Delta \log S, \Delta v\bigr) \cdot \text{risk aversion}.
$$

Since $\Delta v$ is large and positive when $\Delta \log S$ is large and negative (volatility spikes in crashes), the covariance is negative, and the VRP is positive. This is the **price of volatility risk** in the stochastic discount factor framework.

### 3.3 Cross-sectional variation

The VRP varies across assets and time:

- **Equity indices:** large positive VRP (VIX premium ~3–5 vol points).
- **Single stocks:** smaller VRP, sometimes negative (idiosyncratic vol is less correlated with market vol).
- **FX:** smaller VRP, varies by currency pair.
- **Commodities:** varies by commodity; oil and gold have different VRP dynamics.
- **Time variation:** VRP is high in crises (2008, 2020) and low in calm markets; it is countercyclical.

## 4. Trading the Volatility Risk Premium

### 4.1 Short volatility strategies

The VRP implies that **short volatility** positions earn a premium on average:

- **Short straddles/strangles:** sell ATM or OTM options, collect premium, hedge delta. Profitable on average but with large tail risk (a vol spike can wipe out years of premium).
- **Variance swap selling:** sell variance swaps at implied variance, receive realized variance. The VRP is the expected profit. Variance swaps have better tail properties than options because they are linear in variance.
- **VIX futures shorting:** sell VIX futures (which embed a premium over expected realized vol), roll monthly. The "VIX risk premium" has been persistent but with occasional large losses.

### 4.2 Risk management of short vol

Short vol strategies have **negative skew**: many small gains, occasional large losses. Risk management requires:

- **Position sizing:** limit exposure to a small fraction of capital (e.g., 1–5% of NAV per unit of short vega).
- **Stop-losses:** exit on vol spikes (e.g., VIX > 30) or on large drawdowns.
- **Diversification:** across underlyings, maturities, and strategies.
- **Tail hedging:** buy deep OTM puts to cap losses (this reduces but does not eliminate the VRP capture).

### 4.3 The VRP and the variance swap curve

The VRP varies by maturity: short-dated VRP is typically larger (more event risk) and more volatile; long-dated VRP is smaller and more stable. The **term structure of the VRP** reflects the market's pricing of near-term vs long-term volatility risk. For example, before earnings, short-dated IV spikes while long-dated IV is less affected, creating a steep VRP term structure.

## 5. The VRP and Volatility Forecasting

### 5.1 Implied vol as a forecast

Implied volatility is a **market-based forecast** of future realized volatility. It incorporates all available information (including information not in historical data) and is forward-looking. For forecasting purposes, implied vol is often more accurate than historical or GARCH forecasts, especially at short horizons.

### 5.2 The VRP as forecast bias

The systematic difference between implied and realized vol means that implied vol is a **biased** forecast of realized vol — it overestimates on average. For risk management, this bias is conservative (overestimating risk is safer); for trading, it represents the VRP opportunity. Adjusting implied vol by the historical VRP gives a "realized vol forecast" that is less biased.

### 5.3 VRP and volatility forecasting models

Some volatility forecasting models explicitly include the VRP: the **variance risk premium** is a state variable in some affine term structure models, and the **volatility risk premium** is a key input to stochastic volatility models calibrated to option prices. In practice, the VRP is often estimated as the difference between implied and forecast realized vol and used as a feature in machine learning volatility forecasts.

## 6. Empirical Evidence

### 6.1 Magnitude and persistence

The equity VRP has been remarkably persistent:

- **VIX premium:** $VIX - RV_{30d}$ averaged about 3.5 vol points from 1990–2020, with a standard deviation of about 4 vol points.
- **Variance premium:** the difference between implied and realized variance is larger in relative terms (variance is more volatile than volatility).
- **Persistence:** the VRP is highly autocorrelated (AR(1) coefficient ~0.9), meaning it is predictable at short horizons.

### 6.2 Crisis dynamics

The VRP spikes in crises:

- **2008:** VIX reached 80, realized vol reached 60 — VRP was large but realized vol also spiked.
- **2020 COVID:** VIX reached 85, realized vol reached 70 — VRP compressed briefly (realized caught up to implied) then re-widened.
- **2018 Volmageddon:** VIX spiked from 17 to 50 in days; short vol strategies suffered catastrophic losses.

### 6.3 Cross-sectional evidence

The VRP varies systematically:

- **High-beta stocks:** larger VRP (more crash risk).
- **Low-vol stocks:** smaller VRP (less crash risk).
- **Value stocks:** larger VRP than growth stocks.
- **Small caps:** larger VRP than large caps.

These patterns are consistent with the risk-based explanation: assets with more downside risk command higher VRP.

## 7. The VRP in Different Markets

### 7.1 Equity index options

The S&P 500 VRP is the most studied and most traded. The VIX premium is the canonical measure. Variance swaps on SPX are the most liquid volatility derivatives.

### 7.2 Single stock options

Single stock VRP is smaller and more variable. Idiosyncratic volatility is less correlated with market volatility, so the insurance value is lower. However, single stock VRP has been increasing as more institutional investors use single stock options for hedging.

### 7.3 FX options

FX VRP is smaller than equity VRP. Currency pairs have different risk asymmetries (e.g., USDJPY has crash risk from yen appreciation), creating different VRP patterns. The VRP is more related to interest rate differentials and risk reversals than to realized vol.

### 7.4 Commodity options

Commodity VRP varies by commodity. Oil and gold have different VRP dynamics reflecting different risk factors (supply shocks vs safe-haven demand). Agricultural commodities have seasonal VRP patterns.

## 8. Worked Examples

### 8.1 Computing the VRP for SPX

Suppose VIX = 20 (implied vol for 30-day SPX), and 30-day realized vol forecast = 16%. The VRP is $20 - 16 = 4$ vol points, or in variance terms $0.20^2 - 0.16^2 = 0.04 - 0.0256 = 0.0144$ (144 basis points of variance). A variance swap seller receives implied variance $0.04$ and pays realized variance $0.0256$, earning $0.0144$ per unit notional — a 14.4% return on the variance notional.

### 8.2 Short straddle P&L

Sell a 30-day ATM straddle on SPX at IV = 20%, notional $1M. The straddle premium is approximately $S_0 \times \sigma_{IV} \times \sqrt{T/2\pi} = 4000 \times 0.20 \times \sqrt{30/252/2\pi} \approx 4000 \times 0.20 \times 0.0775 \approx \$62,000$. If realized vol turns out to be 16%, the straddle expires worthless and the seller keeps $\$62,000$. If realized vol is 20%, the straddle is roughly fair value and the seller breaks even (ignoring gamma scalping). If realized vol is 25%, the straddle loses approximately $S_0 \times (0.25 - 0.20) \times \sqrt{T/2\pi} \approx 4000 \times 0.05 \times 0.0775 \approx \$15,500$. The VRP is the expected profit; the tail risk is the occasional large loss.

### 8.3 VIX futures term structure

VIX futures for different maturities embed different VRP expectations. If VIX spot = 20, VIX 3-month futures = 22, VIX 6-month futures = 24, the market expects volatility to rise (or the VRP to compress at longer maturities). A trader expecting vol to stay at 20 could sell the 6-month futures at 24 and buy the 3-month futures at 22, profiting if the term structure flattens.

## 9. Challenges and Pitfalls

### 9.1 Tail risk

Short vol strategies have large tail risk. A single vol spike can erase years of premium. Proper risk management is essential.

### 9.2 Regime dependence

The VRP is not constant; it varies with market conditions, monetary policy, and risk appetite. Strategies that work in one regime may fail in another.

### 9.3 Model risk

Estimating the VRP requires a model for expected realized vol. Different models give different VRP estimates, affecting trading decisions.

### 9.4 Capacity constraints

Volatility trading strategies have limited capacity — large positions move the market and erode the VRP. The VRP is a premium for bearing risk, not a free lunch.

## 10. Summary

The volatility risk premium is the systematic difference between implied and realized volatility, representing compensation for bearing volatility risk. It is one of the most robust regularities in finance, with clear economic foundations (risk premium, demand for convexity, behavioral biases). Trading the VRP requires short volatility positions with careful risk management due to tail risk. The VRP varies across assets, maturities, and time, and is a key input to volatility forecasting, derivatives pricing, and risk management.

## 11. References

- Bakshi, G., & Kapadia, N. (2003). "Delta-Hedged Gains and the Negative Market Volatility Risk Premium." *Review of Financial Studies* 16(2), 527–566.
- Bollerslev, T., Tauchen, G., & Zhou, H. (2009). "Expected Stock Returns and Variance Risk Premia." *Review of Financial Studies* 22(11), 4463–4492.
- Carr, P., & Wu, L. (2016). "Analyzing Volatility Risk and Risk Premium in Option Contracts." *Review of Financial Studies* 29(4), 1054–1096.
- Demeterfi, K., Derman, E., Kamal, M., & Zou, J. (1999). "More Than You Ever Wanted to Know About Volatility Swaps." *Goldman Sachs Quantitative Strategies Research Notes*.
- Gatheral, J. (2006). *The Volatility Surface: A Practitioner's Guide*. Wiley.
- Schwert, G. W. (1989). "Why Does Stock Market Volatility Change Over Time?" *Journal of Finance* 44(5), 1115–1153.
