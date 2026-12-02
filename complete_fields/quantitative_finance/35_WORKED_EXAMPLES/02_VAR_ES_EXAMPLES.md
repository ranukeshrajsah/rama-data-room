---
title: "Worked Examples — Risk Measures (VaR and Expected Shortfall)"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/35_WORKED_EXAMPLES/02_VAR_ES_EXAMPLES.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Parametric VaR, historical simulation VaR, filtered historical simulation, and expected shortfall — with full numerical detail."
---
# Worked Examples — Risk Measures (VaR and Expected Shortfall)

**Status:** Deep
**Scope:** Parametric VaR, historical simulation VaR, filtered historical simulation, and expected shortfall — with full numerical detail.

---

## Example 2.1 — Parametric (Variance–Covariance) VaR

**Problem.** A portfolio has expected return $\mu_p = 8\%$ and volatility $\sigma_p = 20\%$ per year. Compute 1-day 95% and 99% VaR assuming normality. Portfolio value $V = \$1{,}000{,}000$.

**Step 1 — Daily parameters.**

$$\mu_d = 0.08/252 = 0.000317, \qquad \sigma_d = 0.20/\sqrt{252} = 0.012599$$

**Step 2 — Normal quantiles.**

$z_{0.95} = 1.6449$, $z_{0.99} = 2.3263$.

**Step 3 — VaR at 95%.**

$$\mathrm{VaR}_{0.95} = -\left(\mu_d - z_{0.95}\sigma_d\right)V = -\left(0.000317 - 1.6449 \times 0.012599\right) \times 10^6$$

$1.6449 \times 0.012599 = 0.020723$. $0.000317 - 0.020723 = -0.020406$.

$$\mathrm{VaR}_{0.95} = 0.020406 \times 10^6 = \boxed{\$20{,}406}$$

**Step 4 — VaR at 99%.**

$2.3263 \times 0.012599 = 0.029308$. $0.000317 - 0.029308 = -0.028991$.

$$\mathrm{VaR}_{0.99} = \boxed{\$28{,}991}$$

**Caveat:** Normal VaR understates tail risk for fat-tailed returns; equity daily returns have excess kurtosis ≈ 5–10.

---

## Example 2.2 — Historical Simulation VaR

**Problem.** A portfolio's daily P&L over the last 250 days is given (in $000s). Compute 95% and 99% historical VaR.

**Data (sorted ascending, worst first):**

| Rank | P&L ($000) | Rank | P&L ($000) |
|------|-----------|------|-----------|
| 1 | -85 | 126 | +12 |
| 2 | -72 | 127 | +14 |
| 3 | -61 | ... | ... |
| 4 | -58 | 248 | +45 |
| 5 | -52 | 249 | +48 |
| 6 | -49 | 250 | +55 |
| 7 | -44 | | |
| 8 | -41 | | |
| 9 | -38 | | |
| 10 | -35 | | |
| ... | ... | | |
| 12 | -29 | | |
| 13 | -27 | | |

**Step 1 — 95% VaR.** The 5% tail of 250 observations = 12.5 observations. Take the average of the 12th and 13th worst (interpolation):

$$\mathrm{VaR}_{0.95} = \frac{29 + 27}{2} = \boxed{\$28{,}000}$$

**Step 2 — 99% VaR.** The 1% tail = 2.5 observations → interpolate between 2nd and 3rd worst:

$$\mathrm{VaR}_{0.99} = \frac{72 + 61}{2} = \boxed{\$66{,}500}$$

**Advantages:** No distributional assumption; captures fat tails and skewness.
**Disadvantages:** Sensitive to window choice; ignores current volatility regime; slow to adapt.

---

## Example 2.3 — Filtered Historical Simulation (FHS)

**Problem.** Historical daily returns $r_t$ (in decimals) are scaled by the ratio of current GARCH volatility to historical volatility. Compute FHS 95% VaR.

**Setup:**
- Current GARCH forecast: $\hat\sigma_{t+1} = 0.025$ (2.5% daily).
- Historical GARCH volatilities: $\bar\sigma = 0.015$ (average).
- Historical returns (250 days): worst 5% include $r = -0.09, -0.08, -0.07, \ldots$

**Step 1 — Scale factor.**
$$\text{scale} = \frac{\hat\sigma_{t+1}}{\bar\sigma} = \frac{0.025}{0.015} = 1.667$$

**Step 2 — Scaled returns.**
$$r^{scaled}_t = r_t \times 1.667$$

Worst scaled returns: $-0.09 \times 1.667 = -0.150$, $-0.08 \times 1.667 = -0.133$, $-0.07 \times 1.667 = -0.117$, etc.

**Step 3 — 95% VaR.** The 12th/13th worst scaled returns (interpolated): suppose they are $-0.075$ and $-0.072$ → scaled to $-0.125$ and $-0.120$.

$$\mathrm{VaR}_{0.95}^{FHS} = \frac{0.125 + 0.120}{2} = \boxed{12.25\%}$$

**Interpretation:** FHS captures current high-vol regime while preserving historical tail shape. Compare to raw historical VaR of $7.35\%$ — FHS is more conservative when vol is elevated.

**Reference:** Barone-Adesi, Giannopoulos, Vosper (1999), "VaR without correlations," *Journal of Futures Markets*.

---

## Example 2.4 — Expected Shortfall (ES / CVaR)

**Problem.** Using the same portfolio ($\mu_p = 8\%$, $\sigma_p = 20\%$ annual, normal), compute 95% Expected Shortfall.

**Step 1 — Normal ES formula.**

$$\mathrm{ES}_\alpha = -\left(\mu - \sigma \frac{\phi(z_\alpha)}{1-\alpha}\right)$$

where $\phi$ is standard normal density, $z_\alpha = \Phi^{-1}(\alpha)$.

For $\alpha = 0.95$: $z = 1.6449$, $\phi(1.6449) = 0.1031$.

$$\frac{\phi(z)}{1-\alpha} = \frac{0.1031}{0.05} = 2.062$$

**Step 2 — Daily ES.**

$$\mathrm{ES}_{0.95} = -\left(0.000317 - 0.012599 \times 2.062\right) = -\left(0.000317 - 0.025980\right) = 0.025663$$

$$\mathrm{ES}_{0.95} = \boxed{\$25{,}663}$$

**Step 3 — Compare to VaR.** VaR₉₅ = $20,406; ES₉₅ = $25,663. ES is ~26% higher, reflecting tail losses beyond the 95th percentile.

**Step 4 — Coherence check.** For a portfolio of two independent sub-portfolios each with ES₉₅ = $10,000$, combined ES ≤ $20,000$ (subadditivity holds for ES but not VaR).

**Basel III context:** FRTB mandates ES at 97.5% (equivalent tail to VaR 99%).

---

## Example 2.5 — Monte Carlo VaR for a Two-Asset Portfolio

**Problem.** Portfolio: 60% asset A ($\mu_A = 10\%$, $\sigma_A = 25\%$), 40% asset B ($\mu_B = 6\%$, $\sigma_B = 15\%$), correlation $\rho = 0.4$. Compute 1-day 99% VaR via Monte Carlo with $N = 100{,}000$ scenarios.

**Step 1 — Portfolio parameters.**

$$\mu_p = 0.6(0.10) + 0.4(0.06) = 0.084$$
$$\sigma_p^2 = 0.6^2(0.0625) + 0.4^2(0.0225) + 2(0.6)(0.4)(0.4)(0.25)(0.15)$$
$$= 0.36(0.0625) + 0.16(0.0225) + 0.48(0.015) = 0.0225 + 0.0036 + 0.0072 = 0.0333$$
$$\sigma_p = 0.1825$$

**Step 2 — Parametric VaR (for comparison).**

$$\mathrm{VaR}_{0.99} = -(0.084/252 - 2.3263 \times 0.1825/\sqrt{252}) \times V$$

$\mu_d = 0.000333$, $\sigma_d = 0.011497$. $2.3263 \times 0.011497 = 0.026746$.
$$\mathrm{VaR}_{0.99} = (0.026746 - 0.000333) \times V = 0.026413V$$

For $V = \$1M$: $\$26,413$.

**Step 3 — Monte Carlo procedure.**

1. Draw $Z_A, Z_B \sim N(0,1)$ correlated: $Z_B = \rho Z_A + \sqrt{1-\rho^2}\varepsilon$.
2. $R_A = \mu_A/252 + \sigma_A Z_A/\sqrt{252}$; $R_B = \mu_B/252 + \sigma_B Z_B/\sqrt{252}$.
3. $R_p = 0.6R_A + 0.4R_B$.
4. Sort $R_p$; take 1st percentile as VaR.

**Step 4 — Result (typical MC output).** With $N = 100k$, MC VaR₉₉ ≈ $\$26,000$–$\$27,000$, converging to parametric $\$26,413$ under normality. MC adds value when returns are fat-tailed or nonlinear (options, credit).

---

## Example 2.6 — VaR Backtesting (Kupiec Test)

**Problem.** A bank's 99% VaR model produces 8 exceptions (days when actual loss exceeds VaR) in 250 trading days. Is the model adequately calibrated?

**Step 1 — Kupiec POF test.**

$$LR_{POF} = -2\ln\left[\frac{(1-p)^{T-x}p^x}{(1-\hat p)^{T-x}\hat p^x}\right]$$

where $T = 250$, $x = 8$, $p = 0.01$, $\hat p = x/T = 0.032$.

**Step 2 — Compute.**

$$(1-p)^{T-x}p^x = 0.99^{242}(0.01)^8$$
$$(1-\hat p)^{T-x}\hat p^x = 0.968^{242}(0.032)^8$$

$$LR_{POF} = -2\ln\left(\frac{0.99^{242} \times 0.01^8}{0.968^{242} \times 0.032^8}\right)$$

Taking logs: $242\ln(0.99/0.968) + 8\ln(0.01/0.032) = 242(0.0224) + 8(-1.163) = 5.42 - 9.30 = -3.88$.

$$LR_{POF} = -2(-3.88) = 7.76$$

**Step 3 — Compare to chi-square.** $\chi^2_1$ 95% critical = 3.84. Since $7.76 > 3.84$, **reject** the null that the model is correctly calibrated — the model underestimates risk.

**Step 4 — Interpretation.** 8 exceptions vs. expected 2.5 suggests fat tails, wrong vol estimate, or regime change. Action: review model, consider ES, add stressed VaR.

**Reference:** Kupiec (1995), "Techniques for Verifying the Accuracy of Risk Measurement Models," *Journal of Derivatives*.
