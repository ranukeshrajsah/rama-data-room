---
title: "21.03 — Dornbusch Overshooting and the Mundell–Fleming Model"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/21_INTERNATIONAL_FINANCE/03_dornbusch_mundell_fleming.md
document_type: document
last_reviewed: 2026-11-30
---
# 21.03 — Dornbusch Overshooting and the Mundell–Fleming Model

## 1. Two Canonical Open-Economy Models

The Dornbusch (1976) overshooting model and the Mundell–Fleming model are the
two foundational frameworks for understanding exchange rate dynamics in
open economies. They answer complementary questions:

- **Dornbusch** — *how* does the exchange rate adjust to a monetary shock
  when goods prices are sticky but asset prices are flexible? Answer:
  immediate overshooting, followed by gradual convergence.
- **Mundell–Fleming** — *what* is the short-run effect of fiscal and monetary
  policy under different exchange rate regimes and capital mobility
  assumptions? Answer: policy effectiveness depends critically on the regime.

This chapter derives both models carefully, works through their comparative
statics, and connects them to empirical exchange rate behavior.








## 2. The Dornbusch Overshooting Model

### 2.1 Setup

A small open economy produces a single good. Three markets clear continuously:

**Goods market** — aggregate demand depends on the real exchange rate
(appreciation reduces demand for exports and increases demand for imports):
$$y^d = \gamma \bar{s} + \beta (s - p) + g,$$
where $y^d$ is log demand, $\bar{s}$ the steady-state terms of trade, $s$ the
log nominal exchange rate (foreign currency per domestic — note the convention
inverted relative to 21.01–21.02; here $s$ rising = domestic *depreciation*),
$p$ the log domestic price level, and $g$ autonomous demand.

**Money market** — real money demand depends on income and the interest rate:
$$m - p = \phi y - \alpha i,$$
with $m$ log money supply, $\phi > 0$ income elasticity, $\alpha > 0$ interest
semi-elasticity.

**Bond market** — domestic and foreign bonds are perfect substitutes, so
uncovered interest parity holds:
$$i = i^* + \dot{s}^{\,e},$$
where $\dot{s}^{\,e}$ is the expected rate of depreciation of the domestic
currency.

**Price adjustment** — goods prices are sticky in the short run but adjust
toward PPP in the long run:
$$\dot{p} = \lambda (s - p), \quad \lambda > 0,$$
where $s - p$ is the deviation of the nominal rate from its PPP level
(relative prices abroad normalized to zero).

### 2.2 Steady state

In steady state, $\dot{s}^{\,e} = 0$ so $i = i^*$ (interest parity with
stationary expectations), $\dot{p} = 0$ so $s = p$, and goods-market clearing
gives the long-run real equilibrium. A monetary expansion $dm > 0$ shifts
the money-market equilibrium.

### 2.3 The shock and overshooting

An unanticipated permanent increase in the money supply $m$ must, in the long
run, produce proportional depreciation: $ds = dp = dm$ (PPP holds, prices
fully adjust). In the short run, $p$ is fixed. The money market must clear
instantly: with $p$ fixed and $m$ up, either $y$ rises (it can't — output is
demand-determined but demand depends on $s - p$) or $i$ falls. The interest
rate falls, and by UIP:

$$\dot{s}^{\,e} = i - i^* < 0,$$

meaning the domestic currency is expected to *appreciate* going forward.
For the currency to be expected to appreciate, it must be *undervalued* today
— i.e., depreciate immediately beyond its long-run level. This is
**overshooting**:

$$ds(0) > dp = dm.$$

The exchange rate jumps discretely at impact, overshooting its new long-run
level, then appreciates gradually as $p$ rises toward $s$.

### 2.4 Solution and dynamics

Linearizing around steady state and solving the system yields exchange rate
dynamics of the form:

$$s_t - \bar{s} = (s_0 - \bar{s}) e^{\theta t},$$

where $\theta < 0$ is the stable root of the characteristic equation and
$s_0 - \bar{s} > dm$ is the overshooting jump. The speed of adjustment $\theta$
increases with $\lambda$ (faster price adjustment → faster convergence) and
decreases with $\alpha$ (more interest-sensitive money demand → larger jumps
needed to clear the money market).

**Worked example.** Suppose $dm = 10\%$ (log points), $\lambda = 0.5$ per
period, $\alpha = 1$, $\phi = 1$. The long-run depreciation is $dp = 10\%$.
The initial jump is approximately $ds(0) \approx dm \times (1 + \text{overshoot
factor})$; for typical calibrations the overshoot factor is 0.5–2, so the
currency depreciates 15–30% on impact, then appreciates back toward the 10%
long-run depreciation over 2–4 years. This pattern — sharp initial move,
slow retracement — matches the empirical behavior of floating currencies
after monetary surprises (e.g., BoJ surprises, Fed pivots).

### 2.5 Extensions

- **Risk premium** — adding a time-varying risk premium $\rho_t$ to UIP
  modifies the expected depreciation term; can generate excess volatility.
- **Non-traded goods** — a non-traded goods sector (services) decouples the
  terms of trade from PPP, weakening the overshooting prediction.
- **Sticky prices vs sticky information** — menu costs vs information delays
  change the speed of adjustment but preserve overshooting.
- **Real rigidities** — wage stickiness and unemployment effects (New
  Keynesian open-economy models) generate hump-shaped responses rather than
  monotonic overshooting.

## 3. The Mundell–Fleming Model

### 3.1 Setup

The Mundell–Fleming model (Mundell 1963, Fleming 1962) is the IS-LM model
extended to an open economy. A small open economy has:

**IS curve** — goods-market equilibrium, depending on the interest rate and
the real exchange rate:
$$Y = C(Y - T) + I(i) + G + NX(\varepsilon P^*/P),$$
where $NX$ is net exports, a decreasing function of the real exchange rate.

**LM curve** — money-market equilibrium:
$$\frac{M}{P} = L(Y, i),$$
with $L_Y > 0$, $L_i < 0$.

**Interest parity** — $i = i^*$ under perfect capital mobility (the domestic
interest rate equals the world rate; deviations would trigger infinite
capital flows).

**Exchange rate determination** — under a float, the nominal exchange rate
$E$ adjusts to clear the goods and money markets; under a peg, the central
bank must intervene to maintain $E = \bar{E}$, changing the money supply $M$
as needed.

### 3.2 Policy effectiveness: the four quadrants

Mundell–Fleming's central result is that policy effectiveness depends on two
dimensions: exchange rate regime (fixed vs floating) and capital mobility
(perfect vs imperfect). The canonical results:

**Monetary policy:**
- *Floating + perfect capital mobility:* fully effective. An increase in $M$
  lowers $i$ temporarily, depreciates $E$, raises net exports and $Y$. Output
  rises by the full multiplier.
- *Fixed + perfect capital mobility:* completely ineffective. The central bank
  must sell foreign reserves to defend the peg, contracting $M$ back to its
  original level — "sterilized" intervention merely swaps one asset for
  another.

**Fiscal policy:**
- *Floating + perfect capital mobility:* completely ineffective. A fiscal
  expansion raises $i$ above $i^*$, attracting capital inflows, appreciating
  $E$, and reducing net exports by exactly the fiscal injection — complete
  crowding out via the exchange rate.
- *Fixed + perfect capital mobility:* fully effective. The central bank
  accommodates the money-supply increase needed to keep $i = i^*$, and the
  fiscal multiplier operates without exchange-rate crowding out.

**Imperfect capital mobility** interpolates between these extremes: both
policies have partial effects, and the relative effectiveness depends on the
degree of capital mobility (the "impossible trinity" trade-off).

### 3.3 Graphical analysis

In ($Y$, $i$) space:

- IS: downward sloping (higher $i$ → lower $I$ → lower $Y$).
- LM: upward sloping (higher $Y$ → higher money demand → higher $i$).
- With perfect capital mobility, $i = i^*$ is horizontal — equilibrium is at
  the intersection of IS and the horizontal $i^*$ line; LM adjusts via $M$ or
  $E$.

A monetary expansion shifts LM right; under a float, $i$ falls below $i^*$,
capital flows out, $E$ depreciates, IS shifts right (higher NX), and $Y$
rises. Under a peg, the central bank sells reserves, LM shifts back, and
nothing changes.

## 4. Dornbusch vs Mundell–Fleming: Complementary Perspectives

| Dimension | Dornbusch | Mundell–Fleming |
|---|---|---|
| Focus | Exchange rate dynamics | Policy effectiveness |
| Time horizon | Short-run adjustment to steady state | Short-run comparative statics |
| Price flexibility | Goods prices sticky, asset prices flexible | Implicitly short-run |
| Key mechanism | Overshooting via UIP + sticky prices | Exchange rate regime + capital mobility |
| Policy result | Monetary policy works via exchange rate | Effectiveness depends on regime |

The models are complementary: Mundell–Fleming tells you *whether* policy
works; Dornbusch tells you *how* the exchange rate adjusts when it does.

## 5. Empirical Relevance and Limitations

### 5.1 What the models get right

- **Overshooting is real** — exchange rates do jump discretely on monetary
  news and then partially retrace (evidenced in high-frequency event studies
  of central bank announcements).
- **Regime matters** — the impossible trinity is confirmed: countries with
  fixed rates and open capital accounts have less monetary autonomy.
- **Fiscal policy is weak under floats** — the twin-deficits literature and
  empirical evidence show limited fiscal effectiveness in floating regimes.

### 5.2 What they miss

- **Risk premia and bubbles** — UIP fails; Dornbusch assumes risk neutrality.
- **Financial frictions** — credit constraints, bank balance sheets, and
  sudden stops are absent.
- **Multiple goods and pricing-to-market** — real exchange rates are
  persistent; PPP deviations are large and long-lived.
- **Hysteresis and path dependence** — exchange rates exhibit long memory;
  the models are stateless.

### 5.3 Modern extensions

- **New Keynesian open-economy models** — sticky prices + sticky information
  + financial frictions (Gali & Monacelli 2005).
- **DSGE models** — dynamic stochastic general equilibrium with optimizing
  agents (e.g., SIGMA, GIMF used by central banks).
- **Sudden stops** — Calvo (1998) extends Mundell–Fleming to financial
  crises where capital inflows reverse abruptly.

## 6. Worked Example: Mundell–Fleming Policy Comparison

Consider a small open economy with perfect capital mobility, $i^* = 5\%$,
$M/P = 100$, IS: $Y = 200 - 20i + NX$, LM: $M/P = Y + 10i$ (simplified).

**Initial equilibrium:** $i = i^* = 5\%$ → LM: $100 = Y + 50$ → $Y = 50$.
IS: $50 = 200 - 100 + NX$ → $NX = -50$. (Net exports negative — consistent
with capital inflow financing a trade deficit.)

**Monetary expansion $M/P: 100 → 120$ under float:**
LM shifts right. At $i = 5\%$, $120 = Y + 50$ → $Y = 70$. IS at $i = 5\%$:
$70 = 200 - 100 + NX$ → $NX = -30$. To raise NX from -50 to -30, the real
exchange rate must depreciate by 20 units — the nominal exchange rate
depreciates, and output rises by 20 (the full multiplier).

**Same expansion under fixed rate:** The central bank must keep $i = 5\%$,
so LM must return to $M/P = 100$ — it sells $\Delta M = 20$ of foreign
reserves. Output unchanged at $Y = 50$.

**Fiscal expansion $G: +10$ under float:** IS shifts right. At $i = 5\%$,
new IS: $Y = 210 - 100 + NX = 110 + NX$. For goods-market clearing with
$M/P$ unchanged, LM requires $i > 5\%$ — but capital mobility forces
$i = 5\%$, so $E$ appreciates, NX falls by exactly 10, and $Y$ stays at 50.
Complete crowding out.

**Same expansion under fixed rate:** Central bank expands $M$ to keep
$i = 5\%$; IS shift is accommodated; $Y$ rises by the multiplier (~5–10
depending on parameters).

## 7. Key References

- Dornbusch, R., "Expectations and Exchange Rate Dynamics," *JPE* 84(6),
  1976 — the overshooting model.
- Mundell, R. A., "Capital Mobility and Stabilization Policy under
  Fixed and Flexible Exchange Rates," *Canadian Journal of Economics*
  29(4), 1963.
- Fleming, J. M., "Domestic Financial Policies under an Absolute Price
  Specie Flow Mechanism," *IMF Staff Papers* 9(3), 1962.
- Obstfeld, M. and Rogoff, K., *Foundations of International Macroeconomics*
  (1996) — standard textbook treatment.
- Gali, J. and Monacelli, T., "Monetary Policy and Exchange Rate
  Volatility in a Small Open Economy," *RFS* 18(3), 2005 — modern
  New Keynesian extension.
- Calvo, G. A., "Capital Flows and Capital-Market Crises: The Simple
  Economics of Sudden Stops," *Journal of Applied Economics* 1(1), 1998.
