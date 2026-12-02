---
title: "Worked Examples — Econometrics: GARCH, Pairs Trading, Time Series"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/35_WORKED_EXAMPLES/05_ECONOMETRICS_GARCH_PAIRS_EXAMPLES.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "GARCH(1,1) variance forecasting, ADF test intuition, OU pairs-trading calibration, and a cointegration walkthrough."
---
# Worked Examples — Econometrics: GARCH, Pairs Trading, Time Series

**Status:** Deep
**Scope:** GARCH(1,1) variance forecasting, ADF test intuition, OU pairs-trading calibration, and a cointegration walkthrough.

---

## Example 5.1 — GARCH(1,1) One-Step-Ahead Forecast

**Problem.** Estimated GARCH(1,1): $\sigma_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2$ with $\omega = 0.00001$, $\alpha = 0.08$, $\beta = 0.90$. Yesterday's squared residual $\varepsilon_{t-1}^2 = 0.0009$ (i.e., $|\varepsilon| = 3\%$) and $\sigma_{t-1}^2 = 0.0004$. Forecast today's variance and volatility.

**Step 1 — Check stationarity.**

$\alpha + \beta = 0.98 < 1$ ✓ stationary. Unconditional variance $\bar\sigma^2 = 0.00001/(1-0.98) = 0.0005$ (daily vol ≈ 2.24%).

**Step 2 — One-step forecast.**

$$\hat\sigma_t^2 = 0.00001 + 0.08(0.0009) + 0.90(0.0004)$$
$$= 0.00001 + 0.000072 + 0.00036 = 0.000442$$

$$\hat\sigma_t = \sqrt{0.000442} = 0.02102 \Rightarrow \boxed{2.10\%\text{ daily}}$$

**Step 3 — Multi-step forecast (mean reversion).**

$$E_t[\sigma_{t+h}^2] = \bar\sigma^2 + (\alpha+\beta)^{h-1}(\hat\sigma_t^2 - \bar\sigma^2)$$

For $h = 10$: $(0.98)^9 = 0.8337$; $E[\sigma_{t+10}^2] = 0.0005 + 0.8337(0.000442 - 0.0005) = 0.0005 - 0.0000483 = 0.000452$. Vol converges to unconditional ~2.13%.

**Step 4 — VaR implication.** 95% 1-day VaR for a $\$1M$ position:

$$\mathrm{VaR} = 1.6449 \times 0.02102 \times 1M = \boxed{\$34{,}573}$$

vs. unconditional-vol VaR of $1.6449 \times 0.02236 \times 1M = \$36{,}779$. GARCH conditioning matters when current vol differs from average.

**Reference:** Bollerslev (1986); Engle (1982).

---

## Example 5.2 — EGARCH Asymmetry Illustration

**Problem.** EGARCH(1,1): $\ln\sigma_t^2 = \omega + \alpha(|z_{t-1}| - E|z|) + \gamma z_{t-1} + \beta\ln\sigma_{t-1}^2$ with $\omega = -0.05$, $\alpha = 0.10$, $\gamma = -0.12$, $\beta = 0.98$, $E|z| = 0.798$ (standard normal). Compare vol response to a +3% vs. −3% shock.

**Setup:** $z_{t-1} = \varepsilon_{t-1}/\sigma_{t-1}$; assume $\sigma_{t-1} = 0.02$ so $z = \pm1.5$ for $\varepsilon = \pm3\%$.

**Case A — positive shock ($z = +1.5$):**
$$\Delta\ln\sigma^2 = 0.10(|1.5| - 0.798) + (-0.12)(1.5) = 0.10(0.702) - 0.18 = 0.0702 - 0.18 = -0.1098$$

**Case B — negative shock ($z = -1.5$):**
$$\Delta\ln\sigma^2 = 0.10(0.702) + (-0.12)(-1.5) = 0.0702 + 0.18 = 0.2502$$

**Interpretation:** The same absolute shock produces a *decrease* in log-variance for gains but a *large increase* for losses — the **leverage effect**. $\gamma < 0$ is typical for equities. This asymmetry is why EGARCH/GJR outperforms symmetric GARCH on equity index returns.

**Reference:** Nelson (1991); Glosten, Jagannathan, Runkle (1993).

---

## Example 5.3 — Ornstein–Uhlenbeck Pairs Trading Calibration

**Problem.** A spread $S_t$ (log price ratio of two cointegrated stocks) is modeled as OU: $dS_t = \kappa(\theta - S_t)dt + \sigma dW_t$. Given $\kappa = 0.05$/day, $\sigma = 0.02$, $\theta = 0$, compute entry/exit thresholds and expected trade P&L.

**Step 1 — Half-life.**
$$t_{1/2} = \frac{\ln 2}{\kappa} = \frac{0.693}{0.05} = \boxed{13.86\text{ days}}$$

**Step 2 — Stationary (equilibrium) std dev.**
$$\sigma_{eq} = \frac{\sigma}{\sqrt{2\kappa}} = \frac{0.02}{\sqrt{0.1}} = \frac{0.02}{0.3162} = 0.0632$$

**Step 3 — Entry/exit bands.** Enter at $|z| > 2$ (i.e., $|S - \theta| > 2\sigma_{eq} = 0.1265$); exit at $|z| < 0.5$ ($|S| < 0.0316$).

**Step 4 — Expected trade P&L (approx).** For OU, expected excursion from entry $z_0$ to exit $z_1$:
$$E[\text{P&L}] \approx \sigma_{eq}(z_0 - z_1) \times \text{position size}$$

With $z_0 = 2$, $z_1 = 0.5$: expected convergence $= 0.0632 \times 1.5 = 0.0949$ (9.5% of spread notional) per round trip, before costs.

**Step 5 — Frequency.** Mean-reversion half-life ~14 days → expect ~2 round trips/month per pair. With 20 pairs, ~40 trades/month.

**Reference:** Avellaneda and Lee (2010); Gatev, Goetzmann, Rouwenhorst (2006).

---

## Example 5.4 — ADF Test Intuition (Cointegration Check)

**Problem.** Two stock log-prices $\ln P_1, \ln P_2$ are each $I(1)$ (unit root). Their spread $S_t = \ln P_1 - \ln P_2$ is tested for stationarity. Explain the procedure and decision rule.

**Step 1 — Levels test (expect non-stationary).**

Regress $\Delta \ln P_{i,t} = \alpha_i + \rho_i \ln P_{i,t-1} + \varepsilon_t$. For $I(1)$ series, $\rho_i \approx 0$; ADF fails to reject unit root.

**Step 2 — Spread test (hope stationary).**

Regress $\Delta S_t = \alpha + \rho S_{t-1} + \varepsilon_t$. If cointegrated, $\rho < 0$ significantly; ADF rejects unit root at 5% (critical value ≈ −2.86 for no constant, −3.41 with constant — use MacKinnon p-values).

**Step 3 — Johansen alternative (multivariate).**

For $>2$ series, Johansen's trace/max-eigenvalue tests determine cointegration rank $r$. If $r = 1$ among 2 series → one cointegrating vector → one stationary spread.

**Step 4 — Trading implication.**

If cointegrated: trade the spread (long undervalued leg, short overvalued). If not: spread can diverge indefinitely — do not trade convergence.

**Pitfall:** Spurious regression — two independent random walks can show high $R^2$ in levels; always test in differences or via cointegration framework (Granger–Newbold 1974).

**Reference:** Engle and Granger (1987); Johansen (1991); Hamilton (1994).

---

## Example 5.5 — AR(1) Forecast and Confidence Interval

**Problem.** Daily excess returns follow $r_t = \phi r_{t-1} + \varepsilon_t$ with $\hat\phi = -0.05$, $\hat\sigma_\varepsilon = 0.01$. Yesterday's return $r_{t-1} = +0.03$. Forecast today and a 95% interval.

**Step 1 — Point forecast.**

$$\hat r_t = -0.05 \times 0.03 = -0.0015 \Rightarrow -0.15\%$$

**Step 2 — Multi-step forecast.**

$$E_t[r_{t+h}] = \phi^h r_t = (-0.05)^h (0.03)$$

$h=2$: $0.0025 \times 0.03 = 0.000075$; $h=5$: $(-0.05)^5 = -3.125e-7 \times 0.03 ≈ 0$. Reverts to zero quickly — weak mean reversion at daily horizon.

**Step 3 — Forecast variance.**

$$\mathrm{Var}_t(r_{t+h}) = \sigma_\varepsilon^2 \frac{1 - \phi^{2h}}{1 - \phi^2}$$

For $h=1$: $0.0001$. For $h=10$: $0.0001 \times (1 - (-0.05)^{20})/(1-0.0025) ≈ 0.0001/0.9975 = 0.00010025$. Nearly constant — consistent with weak autocorrelation.

**Step 4 — 95% interval for $h=1$.**

$$\hat r_t \pm 1.96 \times 0.01 = -0.0015 \pm 0.0196 \Rightarrow [-2.11\%, +1.81\%]$$

**Lesson:** Daily equity autocorrelation is small; AR(1) explains little variance — most predictability is in volatility (GARCH), not mean.

---

## Example 5.6 — GARCH vs. EWMA Comparison

**Problem.** Compare GARCH(1,1) forecast (Example 5.1: $\hat\sigma = 2.10\%$) with RiskMetrics EWMA using $\lambda = 0.94$, given yesterday's squared return $r_{t-1}^2 = 0.0009$ and yesterday's EWMA variance $\sigma_{t-1}^2 = 0.0004$.

**EWMA update:**
$$\sigma_t^2 = 0.94(0.0004) + 0.06(0.0009) = 0.000376 + 0.000054 = 0.000430$$
$$\sigma_t = 0.02074 \Rightarrow 2.07\%$$

**Comparison:** GARCH gives 2.10%, EWMA gives 2.07% — close here, but GARCH has mean reversion to unconditional variance; EWMA has no long-run anchor (IGARCH-like, integrated). Over long horizons EWMA stays at last level; GARCH reverts. For risk management, GARCH is preferred; EWMA is simpler and was the RiskMetrics standard.

**Reference:** J.P. Morgan RiskMetrics (1996); Engle and Mezrich (1996).
