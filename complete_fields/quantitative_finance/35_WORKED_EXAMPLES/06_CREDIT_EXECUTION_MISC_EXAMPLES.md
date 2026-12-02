---
title: "Worked Examples — Credit, Execution, and Miscellaneous"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/35_WORKED_EXAMPLES/06_CREDIT_EXECUTION_MISC_EXAMPLES.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "CDS spread approximation, credit triangle, Almgren–Chriss intuition, variance swap, covered interest parity, and a Sharpe-ratio calculation."
---
# Worked Examples — Credit, Execution, and Miscellaneous

**Status:** Deep
**Scope:** CDS spread approximation, credit triangle, Almgren–Chriss intuition, variance swap, covered interest parity, and a Sharpe-ratio calculation.

---

## Example 6.1 — CDS Spread Approximation (Credit Triangle)

**Problem.** A reference entity has 5-year PD = 2%, recovery rate $R = 40\%$. Approximate the par CDS spread using the credit triangle.

**Step 1 — Hazard rate approximation.**

$$\lambda \approx \frac{PD}{1 - R} = \frac{0.02}{0.60} = 0.03333$$

**Step 2 — CDS spread.**

$$s \approx \lambda(1 - R) = 0.03333 \times 0.60 = 0.02 \Rightarrow \boxed{200\text{ bp}}$$

The credit triangle: $s \approx PD \times LGD = 2\% \times 60\% = 120\text{ bp}$... wait — correction: $s = \lambda(1-R)$ and $\lambda = PD/(1-R)$ gives $s = PD = 200$bp only if we use the *actuarial* approximation $PD = \lambda(1-R)$ which double-counts. The correct reduced-form relation:

$$PD = 1 - e^{-\lambda T} \approx \lambda T \Rightarrow \lambda \approx PD/T = 0.02/5 = 0.004$$

Hmm — clarify: for a 5y horizon, cumulative PD = 2% means annual hazard $\lambda = -\ln(0.98)/5 = 0.00404$. Then:

$$s \approx \lambda(1-R) = 0.00404 \times 0.60 = 0.00243 \Rightarrow 24.3\text{ bp}$$

**Resolution:** The "credit triangle" $s = PD \times LGD$ applies when PD is the *annual* default probability. Here 2% is 5-year cumulative. Annual PD ≈ $1 - (1-0.02)^{1/5} = 1 - 0.99597 = 0.00403$. Then:

$$s \approx 0.00403 \times 0.60 = 0.00242 \Rightarrow \boxed{24\text{ bp}}$$

**Lesson:** Always clarify whether PD is cumulative or annual/hazard. CDS spread ≈ annual PD × LGD.

---








## Example 6.2 — CDS Bootstrap (Two Maturities)

**Problem.** Given CDS spreads: 1y = 50bp, 3y = 100bp, recovery 40%. Bootstrap piecewise-constant hazard rates.

**Step 1 — Year 1.** Assume flat hazard $\lambda_1$ for year 1. Approximate:
$$s_1 \approx \lambda_1(1-R) \Rightarrow 0.005 = \lambda_1(0.60) \Rightarrow \lambda_1 = 0.00833$$

(50bp/0.6 = 83.3bp hazard.)

**Step 2 — Years 1–3.** The 3y spread is a weighted average of year-1 and years 2–3 hazards. Premium leg weighting: roughly, year-1 weight ≈ 1/3 of annuity.

Let $\lambda_2$ = hazard for years 2–3.
$$0.010 = \frac{1}{3}\lambda_1(0.60) + \frac{2}{3}\lambda_2(0.60) \Rightarrow 0.010 = \frac{1}{3}(0.005) + \frac{2}{3}(0.60\lambda_2)$$
$$0.010 - 0.001667 = 0.4\lambda_2 \Rightarrow \lambda_2 = 0.02083$$

**Interpretation:** Upward-sloping CDS curve (50 → 100bp) implies rising hazard rates — market prices increasing credit risk. Inverted curve (short > long) signals near-term distress (e.g., SVB, Archegos).

---

## Example 6.3 — Almgren–Chriss Optimal Execution (Conceptual)

**Problem.** Execute a buy order of $X = 1{,}000{,}000$ shares over $T = 1$ day in $N = 10$ equal slices. Temporary impact $\eta = 0.5$ bp per $10^6$ shares, permanent impact $\gamma = 0.1$ bp, daily vol $\sigma = 2\%$. Compare TWAP vs. optimal trajectory.

**Step 1 — TWAP.** Trade $100{,}000$ shares each slice; expected cost = permanent impact on full order + temporary impact on each slice + timing risk (zero for TWAP in expectation if price is martingale, but variance is high early).

**Step 2 — Almgren–Chriss trade-off.**
- Trade faster → less timing risk, more temporary impact.
- Trade slower → more timing risk, less impact.

**Step 3 — Optimal trajectory shape.** With risk aversion $\lambda > 0$, optimal $x_k$ front-loads slightly then decays exponentially:
$$x_k \propto \frac{\sinh(\kappa(T-t_k))}{\sinh(\kappa T)}$$

where $\kappa = \sqrt{\eta/\lambda\sigma^2}$. Higher $\lambda$ (more risk-averse) → faster execution (front-load); higher $\eta$ (impact) → slower.

**Step 4 — Numerical intuition.** For moderate parameters, optimal trajectory ≈ TWAP with slight front-loading (~55/45 first-half/second-half split vs. 50/50 TWAP).

**Step 5 — Implementation shortfall.** Expected cost components:
- Permanent impact: $\gamma X^2/2$ (unavoidable, affects all subsequent trades).
- Temporary impact: $\eta \sum x_k^2$ (minimized by spreading evenly).
- Timing risk: $\lambda\sigma^2\sum x_k^2 (T-t_k)$ (minimized by trading early).

**Reference:** Almgren and Chriss (2001); Almgren (2012).

---

## Example 6.4 — Variance Swap Fair Value

**Problem.** A 1-year variance swap on an index: notional $N = \$1M$ per unit variance, strike $K_{var} = 400$ (i.e., 20% vol). Realized variance over the year = 500 (22.36% vol). Compute the payoff.

**Step 1 — Payoff formula.**
$$\text{Payoff} = N \times (RV - K_{var})$$

where $RV = \frac{252}{n}\sum_{i=1}^n (\ln(S_i/S_{i-1}))^2 \times 10^4$ (in bp²).

**Step 2 — Plug in.**
$$\text{Payoff} = 1M \times (500 - 400) \times 10^{-4} = 1M \times 100 \times 10^{-4} = \$10{,}000$$

Wait — units: if strike is quoted in variance points (400 = 20% vol squared × 10⁴), then payoff = $N \times (RV - K)/10^4$. With $RV = 500$, $K = 400$:

$$\text{Payoff} = \$1M \times (500-400)/10^4 = \$10{,}000$$

**Step 3 — Fair strike (replication).** The fair variance strike is the risk-neutral expectation of realized variance, replicated by a log contract:
$$K_{var}^{fair} = \frac{2}{T}\left(rT - \ln(F/S_0) - \frac{S_0 e^{rT}}{F}\cdot 0 + \ldots\right)$$

In practice, fair strike ≈ implied variance from option prices (log-contract replication):
$$K_{var}^{fair} = \frac{2e^{rT}}{T}\left[\int_0^{F} \frac{P(K)}{K^2}dK + \int_F^\infty \frac{C(K)}{K^2}dK\right]$$

**Step 4 — Variance risk premium.** If implied vol = 20% (400) but realized = 22.36% (500), the swap buyer profits — consistent with the empirical finding that implied variance exceeds realized on average (variance risk premium ≈ +2–4 vol points for equity indices).

**Reference:** Carr and Madan (1998), "Towards a Theory of Volatility Trading"; Demeterfi et al. (1999), *The Volatility Surface*.

---

## Example 6.5 — Covered Interest Parity Check

**Problem.** Spot EUR/USD = 1.1000, 1y EUR rate = 2%, 1y USD rate = 5%. Compute the 1y forward and check CIP.

**Step 1 — CIP forward.**
$$F = S \times \frac{1+r_{USD}}{1+r_{EUR}} = 1.1000 \times \frac{1.05}{1.02} = 1.1000 \times 1.029412 = 1.13235$$

**Step 2 — Arbitrage check.** If market forward = 1.1350 (> CIP 1.13235):
- Borrow USD at 5%, buy EUR spot, invest EUR at 2%, sell EUR forward at 1.1350.
- At expiry: EUR investment grows to $1/1.10 \times 1.02 = 0.92727$ EUR... let me do properly.

Borrow $1 USD → convert to EUR: $1/1.10 = 0.9091$ EUR → invest at 2% → $0.9091 \times 1.02 = 0.9273$ EUR → sell forward at 1.1350 USD/EUR → $0.9273 \times 1.1350 = 1.0525$ USD → repay loan $1.05$ → profit $0.0025$ USD per $1.

**Step 3 — Conclusion.** Market forward 1.1350 vs. CIP 1.13235 → **arbitrage exists** (in practice, bid/ask and funding costs eliminate it; persistent deviations = cross-currency basis, ~10–30bp post-2008).

**Reference:** Fama (1984); Du, Tepper, Verdelhan (2018), "Deviations from Covered Interest Rate Parity," *Journal of Finance*.

---

## Example 6.6 — Sharpe Ratio and Information Ratio

**Problem.** A hedge fund returns 12% annually with 18% vol; benchmark returns 8% with 15% vol; correlation 0.7; risk-free 2%. Compute Sharpe and information ratio.

**Step 1 — Sharpe.**
$$SR = \frac{0.12 - 0.02}{0.18} = \frac{0.10}{0.18} = \boxed{0.556}$$

**Step 2 — Active return stats.**
$$\mu_{active} = 0.12 - 0.08 = 0.04$$
$$\sigma_{active}^2 = 0.18^2 + 0.15^2 - 2(0.7)(0.18)(0.15) = 0.0324 + 0.0225 - 0.0378 = 0.0171$$
$$\sigma_{active} = 0.1308$$

**Step 3 — Information ratio.**
$$IR = \frac{0.04}{0.1308} = \boxed{0.306}$$

**Interpretation.** IR of 0.3 is good for a long-only fund; >0.5 is excellent. IR uses tracking error (active risk) as denominator — measures efficiency of active bets, not total risk.

**Reference:** Grinold and Kahn (2000), *Active Portfolio Management*; Bacon (2019), *Practical Portfolio Performance Measurement*.
