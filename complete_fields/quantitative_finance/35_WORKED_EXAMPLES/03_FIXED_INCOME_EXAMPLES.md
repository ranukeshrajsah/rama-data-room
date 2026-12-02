---
title: "Worked Examples — Fixed Income: Duration, Convexity, Yield Curve"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/35_WORKED_EXAMPLES/03_FIXED_INCOME_EXAMPLES.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Bond pricing, Macaulay/modified duration, convexity, DV01, yield curve bootstrapping, and spot/forward rate extraction."
---
# Worked Examples — Fixed Income: Duration, Convexity, Yield Curve

**Status:** Deep
**Scope:** Bond pricing, Macaulay/modified duration, convexity, DV01, yield curve bootstrapping, and spot/forward rate extraction.

---

## Example 3.1 — Bond Price, Duration, and Convexity

**Problem.** A 3-year annual-pay bond pays $5 coupon on $100 face, yield $y = 6\%$. Compute price, Macaulay duration, modified duration, convexity, and DV01.

**Step 1 — Cash flows and PVs.**

| t | CF | PV = CF/1.06^t |
|---|-----|----------------|
| 1 | 5 | 5/1.06 = 4.7170 |
| 2 | 5 | 5/1.1236 = 4.4500 |
| 3 | 105 | 105/1.191016 = 88.1598 |

$$P = 4.7170 + 4.4500 + 88.1598 = \boxed{97.327}$$

**Step 2 — Macaulay duration.**

$$D_{Mac} = \frac{\sum t \cdot PV_t}{P} = \frac{1(4.717) + 2(4.450) + 3(88.160)}{97.327}$$
$$= \frac{4.717 + 8.900 + 264.480}{97.327} = \frac{278.097}{97.327} = \boxed{2.857 \text{ years}}$$

**Step 3 — Modified duration.**

$$D_{mod} = \frac{D_{Mac}}{1+y} = \frac{2.857}{1.06} = \boxed{2.695}$$

**Step 4 — Convexity.**

$$C = \frac{\sum t(t+1) PV_t}{P(1+y)^2}$$

$$\sum t(t+1)PV_t = 1(2)(4.717) + 2(3)(4.450) + 3(4)(88.160) = 9.434 + 26.700 + 1057.918 = 1094.052$$

$$C = \frac{1094.052}{97.327 \times 1.1236} = \frac{1094.052}{109.357} = \boxed{10.005}$$

**Step 5 — DV01.**

$$\mathrm{DV01} = P \times D_{mod} \times 0.0001 = 97.327 \times 2.695 \times 0.0001 = \boxed{0.02623}$$

Per $100 face; per $1M position: $262.30 per bp.

**Step 6 — Price change approximation for +100bp.**

$$\frac{\Delta P}{P} \approx -D_{mod}\Delta y + \frac{1}{2}C(\Delta y)^2 = -2.695(0.01) + \frac{1}{2}(10.005)(0.0001)$$
$$= -0.02695 + 0.000500 = -0.02645$$

$$\Delta P \approx -2.645\% \Rightarrow \Delta P \approx -2.574 \text{ per } 100$$

**Verification — exact reprice at $y = 7\%$:**

$$P(7\%) = 5 \times \frac{1 - 1.07^{-3}}{0.07} + 100 \times 1.07^{-3} = 5(2.6243) + 100(0.81630) = 13.122 + 81.630 = 94.752$$

Actual change: $94.752 - 97.327 = -2.575$. Duration+convexity estimate $-2.574$ — error < 0.1bp. ✓

---


## Example 3.2 — Yield Curve Bootstrapping

**Problem.** Given annual government bond yields: 1y = 4.0%, 2y = 4.2%, 3y = 4.5%. Bootstrap the zero-coupon spot curve.

**Step 1 — 1-year spot rate.** $z_1 = 4.0\%$ (zero-coupon bond price = 1/1.04).

**Step 2 — 2-year spot rate.** A 2-year par bond with coupon $c_2 = 4.2\%$:
$$1 = \frac{0.042}{(1+z_1)} + \frac{1.042}{(1+z_2)^2}$$
$$1 = \frac{0.042}{1.04} + \frac{1.042}{(1+z_2)^2}$$
$$\frac{1.042}{(1+z_2)^2} = 1 - 0.040385 = 0.959615$$
$$(1+z_2)^2 = \frac{1.042}{0.959615} = 1.08585 \Rightarrow 1+z_2 = 1.04217 \Rightarrow z_2 = 4.217\%$$

**Step 3 — 3-year spot rate.** 3-year par bond $c_3 = 4.5\%$:
$$1 = \frac{0.045}{1.04} + \frac{0.045}{(1.04217)^2} + \frac{1.045}{(1+z_3)^3}$$

PV of coupons: $0.045/1.04 = 0.043269$; $0.045/1.08586 = 0.041441$. Sum = 0.084710.

$$\frac{1.045}{(1+z_3)^3} = 1 - 0.084710 = 0.915290$$
$$(1+z_3)^3 = \frac{1.045}{0.915290} = 1.14169 \Rightarrow 1+z_3 = 1.04515 \Rightarrow z_3 = 4.515\%$$

**Resulting spot curve:** $z_1 = 4.00\%$, $z_2 = 4.22\%$, $z_3 = 4.52\%$ — upward sloping, consistent with coupon yields.

---

## Example 3.3 — Forward Rate Calculation

**Problem.** Using the spot curve from Example 3.2, compute the 1-year forward rate for year 2 (i.e., $f_{2,3}$ = forward rate from year 1 to year 2... precisely the 2y1y forward: rate over year 3 implied by spot rates).

**Step 1 — No-arbitrage forward.**

$$(1+z_3)^3 = (1+z_2)^2 (1+f_{2,3})$$

**Step 2 — Solve.**

$$1+f_{2,3} = \frac{(1+z_3)^3}{(1+z_2)^2} = \frac{1.14169}{1.08586} = 1.05138$$

$$f_{2,3} = \boxed{5.14\%}$$

**Interpretation:** The market implies the 1-year rate one year hence will be ~5.14%, above current 3y spot (4.52%) — consistent with an upward-sloping curve and positive term premium.

---

## Example 3.4 — Interest Rate Swap Valuation

**Problem.** A 5-year annual-pay fixed-for-floating IRS: notional $N = \$100M$, fixed rate $K = 4.0\%$, floating = 1y Libor. Current par swap rate = 3.8%. Value the swap to the fixed payer.

**Step 1 — Approximate value (parallel shift assumption).**

If all spot rates shift so the swap is priced at par when $K = 3.8\%$, then a 20bp higher fixed rate has PV:

$$V \approx N \times (K - S) \times \text{Annuity} = 100M \times 0.002 \times A$$

Annuity for 5y at ~4%: $A = \sum_{t=1}^5 1.04^{-t} = 4.452$.

$$V \approx 100M \times 0.002 \times 4.452 = \boxed{\$890{,}400}$$

The fixed payer receives floating, pays fixed at 4% when fair is 3.8% → **positive value ~$890k** (before discounting nuances).

**Step 2 — Exact valuation** requires projecting floating coupons (forward Libor) and discounting at OIS — see `02_INTEREST_RATE_MODELS.md` §7.

---

## Example 3.5 — Convexity Bias in Yield Curve Fitting

**Problem.** A Eurodollar future settles at 100 − implied rate. Show why futures rates exceed forward rates (convexity bias).

**Step 1 — Setup.** Future price $F = 100(1 - r_{fut})$; forward rate $r_{fwd}$ for the same period.

**Step 2 — Jensen's inequality.** Since futures are marked-to-market daily, the futures rate is a martingale under the risk-neutral measure *of the futures measure*, not the forward measure. The convexity adjustment:

$$r_{fut} = r_{fwd} + \frac{1}{2}\sigma_r^2 T$$

For $\sigma_r = 1\%$, $T = 1$: bias ≈ $0.5 \times 0.0001 \times 1 = 0.005\%$ = 0.5bp per year — small for rates but material for long-dated contracts ($T = 10$: ~5bp).

**Step 3 — Practical impact.** Bootstrapping a curve from Eurodollar futures without convexity adjustment overstates forward rates slightly; modern practice uses OIS swaps directly, eliminating the issue.

---

## Example 3.6 — Key Rate Duration

**Problem.** A 10-year bond has cash flows concentrated at years 2, 5, and 10. Compute key rate durations (KRD) for the 2y, 5y, and 10y tenors, assuming parallel shift vs. localized shifts.

**Setup.** Shift only the 5y spot rate by +1bp; reprice; KRD₅ = −ΔP/P per bp.

**Method:**
1. Bootstrap spot curve.
2. Bump the 5y zero rate by +1bp; refit spline to keep other nodes.
3. Reprice bond with new discount factors.
4. $\mathrm{KRD}_5 = -(P_{new} - P_{old})/P_{old} \times 10^4$ bp.

**Example numbers.** If PV of the year-5 cash flow is $PV_5 = 30$ and bond price $P = 100$, and the 5y discount factor changes by $\Delta D_5 \approx -D_5 \times 1\text{bp} \times 5 = -30 \times 0.0005 = -0.015$:

$$\Delta P = 30 \times (-0.0005) = -0.015 \Rightarrow \mathrm{KRD}_5 = 0.015/100 \times 10^4 = 1.5 \text{ bp}^{-1}$$

**Interpretation.** KRDs sum to effective duration; they reveal which curve points drive risk — essential for curve trades (steepeners, butterflies).
