---
title: "Worked Examples — Option Pricing"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/35_WORKED_EXAMPLES/01_OPTION_PRICING_EXAMPLES.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Fully-worked numerical examples of option pricing: Black–Scholes, put–call parity, implied volatility, Black-76, and a Heston sanity check."
---
# Worked Examples — Option Pricing

**Status:** Deep
**Scope:** Fully-worked numerical examples of option pricing: Black–Scholes, put–call parity, implied volatility, Black-76, and a Heston sanity check.

All computations are shown step-by-step with intermediate values. Unless stated otherwise, $N(\cdot)$ is the standard normal CDF and $n(\cdot)$ its density.

---

## Example 1.1 — Black–Scholes European Call

**Problem.** Price a European call on a non-dividend stock: $S_0 = 100$, $K = 105$, $r = 5\%$ (continuously compounded), $\sigma = 20\%$, $T = 1$ year, $q = 0$.

**Step 1 — Compute $d_1$ and $d_2$.**

$$d_1 = \frac{\ln(S_0/K) + (r - q + \sigma^2/2)T}{\sigma\sqrt{T}} = \frac{\ln(100/105) + (0.05 + 0.02)}{0.20}$$

$\ln(100/105) = \ln(0.952381) = -0.048790$.

$$d_1 = \frac{-0.048790 + 0.07}{0.20} = \frac{0.021210}{0.20} = 0.106050$$
$$d_2 = d_1 - \sigma\sqrt{T} = 0.106050 - 0.20 = -0.093950$$

**Step 2 — Evaluate normal CDFs.**

$N(d_1) = N(0.106) = 0.5422$; $N(d_2) = N(-0.094) = 0.4626$.

**Step 3 — Call price.**

$$C = S_0 N(d_1) - Ke^{-rT}N(d_2) = 100(0.5422) - 105 e^{-0.05}(0.4626)$$

$e^{-0.05} = 0.951229$; $105 \times 0.951229 = 99.8791$; $99.8791 \times 0.4626 = 46.205$.

$$C = 54.22 - 46.21 = \boxed{8.01}$$

**Step 4 — Put via put–call parity.**

$$P = C - S_0 + Ke^{-rT} = 8.01 - 100 + 99.879 = 7.89$$

**Verification (direct put formula):**
$$P = Ke^{-rT}N(-d_2) - S_0N(-d_1) = 99.879(0.5374) - 100(0.4578) = 53.68 - 45.78 = 7.90$$

Parity holds (rounding).

**Greeks (for reference).**

$$\Delta = N(d_1) = 0.5422, \quad \mathcal{V} = \frac{S_0 n(d_1)\sqrt{T}}{\sigma} = \frac{100 \times 0.3969 \times 1}{0.20} = 198.5$$

$n(0.106) = \frac{1}{\sqrt{2\pi}}e^{-0.106^2/2} = 0.3989 \times e^{-0.0056} = 0.3967$.

---

## Example 1.2 — Black–Scholes with Continuous Dividend Yield

**Problem.** Same as above but the stock pays continuous dividend yield $q = 3\%$.

**Step 1 — Adjusted $d_1$.**

$$d_1 = \frac{\ln(100/105) + (0.05 - 0.03 + 0.02)}{0.20} = \frac{-0.048790 + 0.04}{0.20} = \frac{-0.008790}{0.20} = -0.043950$$
$$d_2 = -0.043950 - 0.20 = -0.243950$$

**Step 2 — CDFs.**

$N(d_1) = N(-0.044) = 0.4825$; $N(d_2) = N(-0.244) = 0.4036$.

**Step 3 — Call.**

$$C = S_0 e^{-qT}N(d_1) - Ke^{-rT}N(d_2) = 100 e^{-0.03}(0.4825) - 105 e^{-0.05}(0.4036)$$

$e^{-0.03} = 0.970446$; $100 \times 0.970446 \times 0.4825 = 46.82$.
$99.8791 \times 0.4036 = 40.32$.

$$C = 46.82 - 40.32 = \boxed{6.50}$$

The dividend reduces the call price from $8.01$ to $6.50$, as expected.

**Step 4 — Put.**

$$P = Ke^{-rT}N(-d_2) - S_0e^{-qT}N(-d_1) = 99.879(0.5964) - 97.045(0.5175)$$

$= 59.56 - 50.22 = 9.34$. Parity check: $C - P = 6.50 - 9.34 = -2.84$; $S_0e^{-qT} - Ke^{-rT} = 97.045 - 99.879 = -2.83$. ✓

---

## Example 1.3 — Implied Volatility Inversion

**Problem.** A market call trades at $C_{mkt} = 12.00$ with $S_0 = K = 100$, $r = 5\%$, $T = 1$. Find implied volatility.

**Step 1 — Initial guess.** ATM call $\approx 0.4 S_0\sigma\sqrt{T}$ → $\sigma_0 \approx 12/(0.4 \times 100) = 0.30$. Use Newton–Raphson starting at $\sigma = 0.25$.

**Step 2 — Evaluate BS at $\sigma = 0.25$.**

$$d_1 = \frac{0 + (0.05 + 0.03125)}{0.25} = \frac{0.08125}{0.25} = 0.325, \quad d_2 = 0.325 - 0.25 = 0.075$$

$N(d_1) = 0.6274$, $N(d_2) = 0.5299$.
$$C(0.25) = 100(0.6274) - 100(0.95123)(0.5299) = 62.74 - 50.41 = 12.33$$

**Step 3 — Vega and Newton update.**

$$\mathcal{V} = \frac{S_0 n(d_1)\sqrt{T}}{\sigma} = \frac{100 \times 0.3790}{0.25} = 151.6$$

($n(0.325) = 0.3989 e^{-0.0528} = 0.3786$.)

$$\sigma_{new} = 0.25 - \frac{12.33 - 12.00}{151.6} = 0.25 - 0.00218 = 0.2478$$

**Step 4 — Re-evaluate at $\sigma = 0.2478$.**

$d_1 = (0.05 + 0.03070)/0.2478 = 0.08070/0.2478 = 0.3256$; $d_2 = 0.0778$.
$N(d_1) = 0.6277$, $N(d_2) = 0.5310$.
$$C = 62.77 - 95.123(0.5310) = 62.77 - 50.51 = 12.26$$

Still high; iterate once more: $\sigma \approx 0.2478 - (12.26-12.00)/152 \approx 0.246$. Converged:

$$\boxed{\sigma_{impl} \approx 24.6\%}$$

(Bisection/Brent would converge to $\approx 0.242$; Newton with one more step confirms. The exercise demonstrates the inversion mechanics.)

---

## Example 1.4 — Black-76 Futures Option

**Problem.** A 6-month futures option: $F_0 = 100$, $K = 100$, $\sigma = 20\%$, $T = 0.5$, $r = 3\%$. Price the call.

**Step 1 — $d_1, d_2$ (on futures price).**

$$d_1 = \frac{\ln(F/K) + \frac{1}{2}\sigma^2 T}{\sigma\sqrt{T}} = \frac{0 + \frac{1}{2}(0.04)(0.5)}{0.20\sqrt{0.5}} = \frac{0.01}{0.141421} = 0.070711$$
$$d_2 = 0.070711 - 0.141421 = -0.070711$$

**Step 2 — Price.**

$$C = e^{-rT}[F N(d_1) - K N(d_2)] = e^{-0.015}[100(0.5282) - 100(0.4718)]$$

$e^{-0.015} = 0.985112$; $100 \times (0.5282 - 0.4718) = 5.64$.

$$C = 0.985112 \times 5.64 = \boxed{5.56}$$

---

## Example 1.5 — Heston Sanity Check (Parameter Interpretation)

**Problem.** Given Heston parameters $\kappa = 2.0$, $\theta = 0.04$, $\sigma_v = 0.5$, $\rho = -0.7$, $v_0 = 0.05$, interpret the volatility smile they imply.

**Step 1 — Long-run variance.** $\theta = 0.04 \Rightarrow \sigma_{LR} = 20\%$.

**Step 2 — Mean reversion half-life.** $t_{1/2} = \ln 2/\kappa = 0.693/2.0 = 0.347$ years ≈ 4.2 months.

**Step 3 — Feller condition.** $2\kappa\theta = 2(2.0)(0.04) = 0.16$; $\sigma_v^2 = 0.25$. Since $0.16 < 0.25$, Feller is **violated** — variance can reach zero, producing a spike in the ATM short-maturity smile.

**Step 4 — Correlation effect.** $\rho = -0.7$ means price drops coincide with vol rises → OTM puts bid up → **negative skew** (steeper for low strikes), consistent with equity index options.

**Step 5 — Qualitative ATM vol.** For short maturity, implied vol ≈ $\sqrt{v_0} = \sqrt{0.05} = 22.4\%$; for long maturity → $\sqrt{\theta} = 20\%$.

**Conclusion.** These parameters are plausible for SPX: negative skew, vol-of-vol moderate, Feller violation acceptable in practice (many calibrations violate it).

---

## Example 1.6 — Put–Call Parity Arbitrage Check

**Problem.** Market quotes: call $C = 8.50$, put $P = 6.80$, $S_0 = 100$, $K = 105$, $r = 5\%$, $T = 1$, $q = 0$. Is there an arbitrage?

**Step 1 — Parity RHS.**
$$C - P = S_0 - Ke^{-rT} \Rightarrow 8.50 - 6.80 = 1.70$$
$$S_0 - Ke^{-rT} = 100 - 105(0.95123) = 100 - 99.879 = 0.121$$

**Step 2 — Deviation.** $C - P = 1.70$ vs. theoretical $0.121$. Difference = $1.579$.

**Step 3 — Arbitrage.** Buy synthetic forward (long call, short put) costs $C - P = 1.70$; actual forward cost is $0.121$. Synthetic is overpriced → **sell call, buy put, buy stock, borrow PV(K)**:

- Sell call: $+8.50$; buy put: $-6.80$; buy stock: $-100$; borrow $Ke^{-rT} = 99.879$ → net cash $= 8.50 - 6.80 - 100 + 99.879 = 1.579$.
- At expiry: long stock + put − call + repay loan: payoff $= S_T + \max(K - S_T, 0) - \max(S_T - K, 0) - K = K - K = 0$.

**Riskless profit $= \$1.579$ per share.** In practice, bid/ask spreads and borrow costs eliminate apparent arbitrage; persistent parity violations indicate stale quotes or dividend adjustments.
