---
title: "05 — Inflation Dynamics: The Phillips Curve, NAIRU, and Inflation Expectations"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/05_inflation_dynamics_phillips_nairu.md
document_type: document
last_reviewed: 2026-11-30
flattening_puzzle: "estimated $\\kappa$ values imply a very flat Phillips curve — a 1 pp output gap raises inflation only ~0.02–0.05 pp per quarter. This \"missing disinflation\" during 2008–09 (output collapsed but inflation did not fall much) and \"missing inflation\" during 2010–2020 (low unemployment, low inflation) motivated debates about whether the NKPC has broken down."
---
# 05 — Inflation Dynamics: The Phillips Curve, NAIRU, and Inflation Expectations

## 5.1 The Phillips Curve: From Empirical Regularity to Structural Model

The original Phillips curve (Phillips 1958) documented a negative relationship between unemployment and wage inflation in UK data. The modern **New Keynesian Phillips curve (NKPC)** derives inflation from optimizing firms with staggered price setting:

$$\pi_t = \beta \mathbb{E}_t \pi_{t+1} + \kappa \hat y_t + u_t,$$

where $\pi_t$ is inflation, $\beta$ the discount factor, $\hat y_t$ the output gap, $\kappa$ the slope (proportional to price stickiness), and $u_t$ a cost-push shock. Forward-looking inflation is the crucial feature: firms set prices based on expected future marginal costs, not just current conditions.

**Flattening puzzle:** estimated $\kappa$ values imply a very flat Phillips curve — a 1 pp output gap raises inflation only ~0.02–0.05 pp per quarter. This "missing disinflation" during 2008–09 (output collapsed but inflation did not fall much) and "missing inflation" during 2010–2020 (low unemployment, low inflation) motivated debates about whether the NKPC has broken down.

## 5.2 NAIRU and the Unemployment–Inflation Trade-off

The **Non-Accelerating Inflation Rate of Unemployment (NAIRU)** is the unemployment rate consistent with stable inflation — the natural rate of unemployment $u^*$. The expectations-augmented Phillips curve:

$$\pi_t - \pi_{t-1} = -\beta(u_t - u^*) + \text{shocks},$$

implies that unemployment below $u^*$ accelerates inflation; above $u^*$, disinflation. Friedman's "natural rate" hypothesis and Phelps' work established that any attempt to hold unemployment below $u^*$ permanently just accelerates inflation without lowering unemployment.

**Estimation problems:** $u^*$ is unobservable and time-varying. Estimates of the US NAIRU range from ~4% (2010s) to ~6% (1970s–80s). Staiger–Stock–Watson (1997) showed NAIRU uncertainty is huge; the "confidence interval" spans several percentage points. Laubach–Williams (2003) and subsequent updates show $u^*$ fell during the 1990s–2000s boom and rose after 2008.

**The modern view:** the NAIRU is not a fixed parameter but a function of labor-market institutions, demographics, and skill mismatches. The post-2010 "missing inflation" at low unemployment suggested either $u^*$ fell dramatically or the Phillips curve flattened — both true to some extent.

## 5.3 Inflation Expectations: Anchoring and De-anchoring

Inflation expectations $\mathbb{E}_t \pi_{t+1}$ are central to the NKPC and to monetary policy. If expectations are anchored at the target, the central bank has more room to stimulate without inflation.

**Measures of inflation expectations:**
1. **Survey-based:** University of Michigan, NY Fed SCE, SPF (Survey of Professional Forecasters), ECB CES.
2. **Market-based:** breakeven inflation rates (TIPS yields vs. nominal yields), inflation swaps, inflation options.
3. **Model-based:** DSGE-implied expectations, filtered from data.

**Anchoring evidence:** long-horizon (5y5y) breakevens are remarkably stable around 2% in the US despite inflation volatility — evidence of anchoring. But 2021–22 saw 5y5y rise to ~2.5% and short-term breakevens spike to 3%+, raising de-anchoring concerns. The **expectations channel** is the mechanism: if agents expect higher future inflation, they demand higher wages and set higher prices, making the Phillips curve steeper.

**De-anchoring risk:** if inflation expectations become unanchored, the central bank loses its main tool — it must raise rates enough to break the wage-price spiral, at the cost of a recession. The Volcker disinflation (1979–82) is the canonical example: the Fed raised rates to ~20%, unemployment hit 10%, but inflation expectations eventually re-anchored.

## 5.4 Inflation Dynamics in the Data

### 5.4.1 Components of inflation

Headline CPI/PCE inflation decomposes into:
- **Demand-driven:** output gap, wage growth, commodity prices.
- **Cost-push:** energy, food, supply-chain shocks.
- **Exchange-rate pass-through:** import prices (for open economies).
- **Administered:** taxes, subsidies, regulated prices.

Core inflation (ex-food and energy) is the policy target because it is less volatile and more demand-driven. But core can be contaminated by energy pass-through (e.g., 2021–22).

### 5.4.2 Wage-price dynamics

The **wage Phillips curve** links wage growth to unemployment:

$$\Delta w_t = \gamma_0 + \gamma_1 u_t + \gamma_2 \pi_t^e + \gamma_3 \text{productivity} + \epsilon_t.$$

Post-2020, wage growth surged to ~5% annualized even as unemployment stayed low — evidence of a **tight labor market** and possibly a shift in bargaining power (unionization, quits rate). The "wage-price spiral" fear materialized partially in 2021–22.

## 5.5 Inflation Regimes and State Dependence

Inflation dynamics are **regime-dependent**:

- **Low-inflation regime (1990–2020):** anchored expectations, flat Phillips curve, central bank credibility high.
- **High-inflation regime (1970s):** unanchored expectations, steep Phillips curve, wage-price spirals.
- **Post-2021 regime:** supply shocks + demand recovery + fiscal stimulus → inflation surge; central bank credibility tested.

The **time-varying parameter** Phillips curve (Primiceri 2005; Cogley–Sargent) shows the slope $\kappa$ and the NAIRU both vary over time — the 1970s had a steep curve and high NAIRU; the 1990s–2000s had a flat curve and falling NAIRU.

## 5.6 Inflation Forecasting

Models range from simple to complex:

1. **Univariate:** ARIMA, random walk, state-space.
2. **Phillips curve:** NKPC with output gap and expectations.
3. **DSGE:** Smets–Wouters, Christiano–Eichenbaum–Evans.
4. **Nowcasting:** mixed-frequency models (Giannone–Reichlin–Small 2008) using monthly indicators.

**Performance:** inflation is notoriously hard to forecast — the "inflation is unpredictable" literature (Stock–Watson 2007) shows simple models often beat sophisticated ones. The **forecast combination** approach (averaging models) is robust.

## 5.7 Inflation and Asset Prices

Inflation expectations are a key driver of nominal asset prices:

- **Equities:** high inflation expectations → higher discount rates → lower equity valuations (all else equal). But equities also hedge inflation if earnings rise with prices.
- **Bonds:** breakeven inflation is the market's inflation forecast; the **term premium** compensates for inflation uncertainty.
- **Commodities:** real assets are inflation hedges; gold and TIPS are the canonical plays.
- **FX:** currencies of high-inflation countries depreciate (relative PPP); carry trades suffer during inflation surprises.

## 5.8 Practical Quant Applications

1. **Inflation breakevens:** the market-implied inflation expectation; trade the **breakeven curve** (2y vs. 5y vs. 10y) for inflation regime changes.
2. **Wage growth:** leading indicator of services inflation; monitor quits rate, job openings, union contracts.
3. **Phillips curve trades:** when unemployment is below NAIRU and inflation is rising, expect hawkish policy → short duration, long USD.
4. **Core vs. headline:** core is the policy target; headline surprises (energy) create noise but not policy shifts.
5. **Expectations management:** central bank communication is a tradable signal — FOMC minutes, ECB press conferences, BoJ statements.

## 5.9 References

- Phillips, A. W. (1958), "The Relation Between Unemployment and the Rate of Change of Money Wage Rates," *Economica* 25(100).
- Galí, J. (2015), *Monetary Policy, Inflation, and the Business Cycle*, 2nd ed.
- Staiger, D., Stock, J. H., and Watson, M. W. (1997), "The NAIRU, Unemployment and Inflation," *NBER WP 5521*.
- Laubach, T. and Williams, J. C. (2003), "Measuring the Natural Rate of Interest," *RFS* 16(4).
- Primiceri, G. E. (2005), "Time Varying Structural Vector Autoregressions and Monetary Policy," *RFS* 18(2).
- Stock, J. H. and Watson, M. W. (2007), "Why Has U.S. Inflation Become Harder to Forecast?" *JML* 28(3).
- Mian, A., Sufi, A., and Karger, E. (2021), "A More Equal Economy Can Generate More Jobs," *AER* 111(5).
