---
title: "15 — The Natural Rate of Interest (r*) and Its Measurement"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/15_natural_rate_rstar.md
document_type: document
last_reviewed: 2026-11-30
---
# 15 — The Natural Rate of Interest (r*) and Its Measurement

## 15.1 Why r* Matters

The **natural rate of interest** $r^*$ is the real short-term interest rate that is consistent with output at potential and stable inflation — the rate at which the economy neither overheats nor stalls. It is the single most important unobservable in monetary policy: the central bank's stance is defined by the gap between the actual real rate and $r^*$.

When $r > r^*$: policy is **tight** — demand is restrained, inflation falls, unemployment rises.
When $r < r^*$: policy is **loose** — demand is stimulated, inflation rises, unemployment falls.

The problem: $r^*$ is **unobservable** and **time-varying**. It depends on productivity growth, demographics, savings-investment balance, risk premia, and fiscal policy. Every estimate is model-dependent and revised heavily.

## 15.2 Theoretical Foundations

### 15.2.1 Neoclassical growth model

In the Ramsey–Cass–Koopmans model, the natural rate equals the marginal product of capital net of depreciation, adjusted for population growth:

$$r^* = MPK - \delta + \text{population growth}.$$

In steady state, $r^*$ is pinned by technology ($MPK$, $\delta$) and demographics (labor force growth, dependency ratio). This gives a **long-run anchor** but says nothing about short-run fluctuations.

### 15.2.2 The Laubach–Williams framework

The most influential empirical approach (Laubach–Williams 2003, updated 2017) models $r^*$ as an unobserved component in a state-space system:

$$y_t = y^* + \tilde y_t, \qquad r_t^* = g_t + z_t,$$

where $y_t$ is log output, $y^*$ is potential output, $g_t$ is trend growth, and $z_t$ is a stationary deviation. The model uses the **output gap** (observed via Okun's law) and **inflation** (via the Phillips curve) to jointly estimate $r^*$.

Key equations:

$$\tilde y_t = \phi_1 \tilde y_{t-1} + \phi_2 \tilde y_{t-2} + \beta_1 (r_t - r_t^*) + \beta_2 (r_{t-1} - r_{t-1}^*) + \varepsilon_t^y,$$

$$\pi_t - \pi_{t-1} = \alpha_1 \tilde y_{t-1} + \alpha_2 \tilde y_{t-2} + \alpha_3 (\pi_{t-1} - \pi_{t-1}^*) + \varepsilon_t^\pi,$$

with $r_t^*$ following a local-level process. The model is estimated by Kalman filter + MLE, producing a real-time $r^*$ estimate.

### 15.2.3 Holston–Laubach–Williams (HLW) updates

The NY Fed's HLW model adds:
- A **time-varying trend growth rate** $g_t$.
- A **segmented trend** for the output gap.
- Regular updates (quarterly) and real-time data.

The NY Fed publishes the **effective lower bound** and $r^*$ estimates: $r^*$ fell from ~3% (1980s) to ~0.5% (2010s) and ~0.8% post-2021 — the **secular decline** driven by lower trend growth, higher savings, and lower MPK.

## 15.3 Estimates and Their Dispersion

| Source | r* estimate (2023) | Method |
|---|---|---|
| NY Fed HLW | ~0.9% | State-space model |
| Richmond Fed | ~1.0% | Extended HLW |
| Holston–Williams | ~0.8% | Updated model |
| Laubach–Williams | ~0.7% | Original model |
| DSGE models | 0.5–2.0% | Smets–Wouters etc. |
| Market-based | ~1.0–1.5% | Forward rates minus term premium |

**The dispersion is huge** — estimates range from 0.5% to 2%. This is the core problem: policy cannot be precisely calibrated to an unobservable with ±100 bp uncertainty.

## 15.4 What Drives r* Over Time

### 15.4.1 The secular decline (1980–2015)

$ r^*$ fell ~300 bp over three decades due to:

1. **Lower trend growth:** productivity growth slowed from ~2.5% to ~1.5%.
2. **Aging populations:** dependency ratios rose; saving rose relative to investment.
3. **Higher savings gluts:** Chinese, oil, and German surpluses increased global saving.
4. **Lower risk premia:** financial development reduced precautionary saving.
5. **Lower MPK:** capital deepening reduced the return on capital.

### 15.4.2 The post-2021 increase

$ r^*$ rose ~100 bp after 2021 due to:

1. **Higher trend growth:** AI/productivity expectations, reshoring.
2. **Lower savings:** fiscal deficits, reduced foreign surplus recycling.
3. **Higher term premia:** fiscal dominance, inflation risk.
4. **Higher risk premia:** geopolitical risk, climate risk.

## 15.5 Policy Implications

### 15.5.1 The Taylor rule and r*

The Taylor rule requires $r^*$ as an input:

$$i_t = r^* + \pi_t + 0.5(\pi_t - \pi^*) + 0.5(y_t - y^*).$$

If $r^*$ is misestimated by 100 bp, the prescribed rate is off by 100 bp — a massive policy error. This is why central banks use **ranges** and **judgment** rather than mechanical rules.

### 15.5.2 The neutral rate vs. r*

The **neutral rate** is the rate consistent with the economy's supply-side capacity; $r^*$ is the rate consistent with stable inflation. They are close but not identical — the neutral rate ignores the demand side.

### 15.5.3 Market-based estimates

Market participants estimate $r^*$ from the yield curve: long-term real yields ≈ $r^*$ + term premium + inflation risk premium. Using 10-year TIPS yields (~1.8%) minus estimated term premium (~0.5%) and inflation risk premium (~0.3%) gives $r^* \approx 1.0%$ — consistent with model estimates.

## 15.6 Criticisms and Limitations

1. **Model dependence:** estimates vary widely by model specification.
2. **Real-time problem:** estimates are revised; policy uses outdated data.
3. **Unobservable potential:** potential output and the output gap are themselves unobservable.
4. **Time variation:** $r^*$ may change rapidly during crises.
5. **Lucas critique:** estimates assume stable structural parameters.

## 15.7 Practical Quant Applications

1. **Policy stance:** the gap $r - r^*$ is the key driver of equity duration and risk appetite.
2. **Rates trading:** $r^*$ estimates drive views on the neutral rate and the path of rates.
3. **Valuation:** discount rates should reflect $r^*$ + risk premia; misestimation affects all asset prices.
4. **Cross-country:** compare $r^*$ across countries for relative value in rates and FX.

## 15.8 References

- Laubach, T. and Williams, J. C. (2003), "Measuring the Natural Rate of Interest," *RFS* 16(4).
- Holston, K., Laubach, T., and Williams, J. C. (2017), "Measuring the Natural Rate of Interest: International Trends and Determinants," *JBES* 35(2).
- Del Negro, M., Giannone, D., Giannoni, M. P., and Tambalotti, R. (2017), "The Great Inflation, the Great Moderation, and the Great Depression: Insights from a New Keynesian Model," *JME*.
- Summers, L. H. (2014), "U.S. Economic Prospects: Secular Stagnation, Hysteresis, and the Zero Lower Bound," *BPEA*.
- NY Fed, "The Natural Rate of Interest" — quarterly HLW estimates.
