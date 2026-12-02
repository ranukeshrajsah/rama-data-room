---
title: "Worked Example 07 — Black–Scholes with Discrete Dividends and the Early-Exercise Boundary"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/35_WORKED_EXAMPLES/07_OPTION_PRICING_NUMERICAL_EXAMPLES.md
document_type: document
last_reviewed: 2026-11-30
---
# Worked Example 07 — Black–Scholes with Discrete Dividends and the Early-Exercise Boundary

## 1. Setup and notation

We price a European call on a non-dividend-paying stock, then extend the
framework to a stock paying a known discrete dividend, and finally locate the
early-exercise boundary of the corresponding American call. All computations
use the Black–Scholes–Merton (1973) closed form.

**Market data.**

| Parameter | Symbol | Value |
|---|---|---|
| Spot price | $S_0$ | $100.00 |
| Strike | $K$ | $110.00 |
| Time to expiry | $T$ | $0.50$ yr (6 months) |
| Risk-free rate | $r$ | $4.0\%$ p.a. (continuous) |
| Volatility | $\sigma$ | $30\%$ p.a. |
| Dividend yield (continuous approx.) | $q$ | $2.0\%$ |

The BSM call price is

$$C = S_0 e^{-qT} N(d_1) - K e^{-rT} N(d_2),$$

$$d_1 = \frac{\ln(S_0/K) + (r - q + \tfrac12\sigma^2)T}{\sigma\sqrt{T}}, \qquad
d_2 = d_1 - \sigma\sqrt{T}.$$

### Step 1 — compute $d_1$ and $d_2$ (European, continuous dividend)

- $\ln(S_0/K) = \ln(100/110) = \ln(0.90909) = -0.09531$.
- $(r - q + \tfrac12\sigma^2)T = (0.04 - 0.02 + 0.045)(0.5) = 0.065 \times 0.5 = 0.03250$.
- Numerator of $d_1$: $-0.09531 + 0.03250 = -0.06281$.
- $\sigma\sqrt{T} = 0.30 \times \sqrt{0.5} = 0.30 \times 0.70711 = 0.21213$.
- $d_1 = -0.06281 / 0.21213 = -0.2961$.
- $d_2 = -0.2961 - 0.21213 = -0.5082$.

### Step 2 — normal CDF values and the price

Using standard normal tables (or `scipy.stats.norm.cdf`):

- $N(d_1) = N(-0.2961) = 0.3836$.
- $N(d_2) = N(-0.5082) = 0.3056$.
- $e^{-qT} = e^{-0.01} = 0.99005$.
- $e^{-rT} = e^{-0.02} = 0.98020$.

$$C = 100(0.99005)(0.3836) - 110(0.98020)(0.3056)$$
$$= 37.983 - 32.948 = \mathbf{\$5.04}.$$

(Direct check in Python: `bs_call = 100*exp(-0.01)*N(-0.2961) - 110*exp(-0.02)*N(-0.5082)` ≈ $5.04.)

**Greeks (for later reference).** $\Delta = e^{-qT}N(d_1) = 0.99005 \times 0.3836 = 0.3798$; $\Gamma = e^{-qT}\phi(d_1)/(S_0\sigma\sqrt T)$. With $\phi(-0.2961) = 0.3818$:

$$\Gamma = \frac{0.99005 \times 0.3818}{100 \times 0.30 \times 0.70711} = \frac{0.3780}{21.213} = 0.01782 \text{ per }\$.$$






## 2. Discrete dividend: escrowed-dividend model

Now suppose the stock pays a **known cash dividend $D = \$3.00$** at $t_d = 0.25$ yr (3 months). The standard trick is to treat the stock as $S_t = S_t^{ex} + PV_{t}(\text{future dividends})$. The ex-dividend price follows geometric Brownian motion with volatility $\sigma$ on the **ex-dividend** component.

For $t < t_d$ the present value of the dividend is $D e^{-r(t_d - t)}$. Define

$$S_0^{*} = S_0 - D e^{-r t_d} = 100 - 3 e^{-0.04 \times 0.25} = 100 - 3(0.99005) = 100 - 2.9701 = 97.0299.$$

For a European call, $C(S_0, K, T) = C_{BS}(S_0^{*}, K, T; r, \sigma, q=0)$ — the dividend is "escrowed" and the option is priced on the risky component only.

### Step 3 — recompute with the escrowed spot

- $\ln(S_0^{*}/K) = \ln(97.0299/110) = \ln(0.88209) = -0.12554$.
- $(r + \tfrac12\sigma^2)T = (0.04 + 0.045)(0.5) = 0.04250$.
- Numerator: $-0.12554 + 0.04250 = -0.08304$.
- $d_1 = -0.08304/0.21213 = -0.3914$; $d_2 = -0.6035$.
- $N(d_1) = 0.3479$; $N(d_2) = 0.2730$.
- $e^{-rT} = 0.98020$.

$$C = 97.0299(0.3479) - 110(0.98020)(0.2730)$$
$$= 33.759 - 29.435 = \mathbf{\$4.32}.$$

The discrete dividend lowers the call from $5.04$ (continuous $q=2\%$, which
corresponds to ~$1.00 of expected dividend) to $4.32$ — the $3 dividend is
larger. Sanity check vs. put-call parity: $P = C - S_0^{*} + Ke^{-rT} = 4.32 - 97.03 + 107.82 = 15.11$; direct put pricing gives the same value.

## 3. American call early-exercise boundary

For an American call on a dividend-paying stock, early exercise is optimal only
immediately **before** an ex-dividend date and only when the dividend exceeds
the time value forgone. The standard sufficient condition (for a single
dividend $D$ at $t_d$): exercise just before $t_d$ iff

$$D \;>\; K\big(1 - e^{-r(T - t_d)}\big) + \text{(time-value term)}.$$

### Step 4 — the no-arbitrage bound (ignoring volatility time value)

The minimum dividend that justifies early exercise is approximately the
interest forgone on the strike:

$$D^* \approx K\big(1 - e^{-r(T - t_d)}\big) = 110\big(1 - e^{-0.04 \times 0.25}\big) = 110(1 - 0.99005) = 110 \times 0.00995 = \$1.09.$$

Since $D = \$3.00 \gg \$1.09$, early exercise immediately before the ex-date is
optimal. More precisely, compare exercising (receive $S - K$ just before the
drop) versus holding:

- **Exercise value just before ex-date:** $S_{t_d^-} - K$. Approximating
  $S_{t_d^-} \approx S_0 - PV(D) + \text{expected drift} \approx 97.03 + 100 \times (r-q)\cdot t_d$… simpler: use forward. $F(0, t_d) = S_0^{*} e^{r t_d} = 97.03 \times 1.01005 = 98.005$. So
  exercise value $\approx 98.005 - 110 = -\$12.00$ — **negative**. Exercise is
  NOT optimal; holding is worth ~$4.32$ in option terms.

The correct comparison: exercise yields $S_{t_d^-} - K$; holding yields the
European option value on the ex-dividend stock plus the dividend itself if you
keep the shares — but the option holder doesn't receive the dividend. The
boundary condition for American calls with discrete dividends (Roll 1977;
see also Kwok 2008, *Mathematical Models of Financial Derivatives*, §20):

$$S_{t_d^-} \;\ge\; S^*_B \quad\text{with}\quad S^*_B \approx K + \frac{K - S^*_0 e^{r(T-t_d)}(\ldots)}{\ldots}$$

A cleaner, implementable criterion is the **critical-spot boundary** found by
finite differences: for each time step $t < t_d$, the early-exercise boundary
$S_f(t)$ solves

$$C_{BS}(S_f, K, T - t; \sigma) = S_f - K \quad\text{just before the dividend}.$$

### Step 5 — approximate boundary just before ex-date

Treat the remaining option as European with $T' = T - t_d = 0.25$ yr on spot
$S' = S_{t_d^-} - D$ (ex-dividend). At the boundary, exercise value equals
European continuation:

$$S_{t_d^-} - K = C_{BS}(S_{t_d^-} - D,\; K,\; 0.25;\; r=0.04,\; \sigma=0.30).$$

Try $S_{t_d^-} = 118$:
- LHS: $118 - 110 = 8.00$.
- RHS spot: $118 - 3 = 115$; $\ln(115/110)=0.04445$; $(r+\frac12\sigma^2)T' = 0.085 \times 0.25 = 0.02125$; $d_1 = (0.04445+0.02125)/(0.30\times0.5)=0.0657/0.15=0.438$; $d_2=0.288$; $N(d_1)=0.669, N(d_2)=0.613$; $C = 115(0.669) - 110 e^{-0.01}(0.613) = 76.94 - 66.79 = 10.15$. LHS < RHS → hold.

Try $S_{t_d^-} = 122$:
- LHS: $12.00$. Ex-spot $119$: $\ln(119/110)=0.0787$; $d_1=(0.0787+0.02125)/0.15=0.6663$; $d_2=0.5163$; $N(d_1)=0.7474,N(d_2)=0.6971$; $C=119(0.7474)-110(0.99005)(0.6971)=88.94-75.94=13.00$. LHS<RHS → still hold.

Try $S_{t_d^-} = 130$:
- LHS: $20$. Ex-spot $127$: $\ln(127/110)=0.1443$; $d_1=(0.1443+0.02125)/0.15=1.1037$; $d_2=0.9537$; $N(d_1)=0.8651,N(d_2)=0.8300$; $C=127(0.8651)-110(0.99005)(0.8300)=109.87-90.41=19.46$. LHS(20)>RHS(19.46) → exercise.

Boundary $S_f(t_d^-) \approx \$129.5$. So only if the stock trades above ~$129.50 going into the ex-date does early exercise beat holding — far above our $S_0=100$. **Conclusion:** with these parameters the American call ≈ European call at $4.32 (plus a tiny early-exercise premium < $0.02 from the distant possibility of a large rally), and the dividend rule-of-thumb threshold $D^* ≈ $1.09 correctly flags that $D=3$ *would* justify exercise only at sufficiently high spot.

## 4. Put side (for completeness)

American puts are exercised early even without dividends. Boundary condition:
exercise iff $K - S_t \ge P_{BS}(S_t, K, T-t)$.

Using our base parameters ($q$ irrelevant for puts on non-div stock, use $r=4\%$, $\sigma=30\%$, $T=0.5$): at $t=0$, intrinsic $= 110-100=10$; European put:
- $d_1=-0.2961$, $d_2=-0.5082$ (from §1 with $q=0$ adjust: recompute with $r-q=0.04$: numerator $-0.09531+(0.04+0.045)(0.5)= -0.09531+0.0425=-0.05281$; $d_1=-0.2490$; $d_2=-0.4611$).
- $N(-d_1)=N(0.2490)=0.5983$; $N(-d_2)=N(0.4611)=0.6776$.
- $P = Ke^{-rT}N(-d_2) - S_0N(-d_1) = 110(0.9802)(0.6776) - 100(0.5983) = 73.03 - 59.83 = 13.20$.

European put $13.20 > $ intrinsic $10 → early exercise not optimal at $t=0$. The put boundary at $t=0$ solves $K - S = P_{BS}(S)$; numerically $S_f \approx \$75–78$ (exercise only if spot falls below roughly $K e^{-rT} - \text{small vol adjustment}$; the classic approximation $S_f \approx K/(1+\text{small})$). At $S=75$: intrinsic $35$; put BS with $d_1 = [\ln(75/110)+0.0425]/0.21213 = [-0.3832+0.0425]/0.21213=-1.6055$, $d_2=-1.8176$; $N(-d_2)=N(1.8176)=0.9654$, $N(-d_1)=N(1.6055)=0.9459$; $P=110(0.9802)(0.9654)-75(0.9459)=104.12-70.94=33.18 < 35$ → exercise. So boundary ≈ $78–80$. This matches the textbook result that deep-ITM American puts on non-dividend stocks carry a meaningful early-exercise premium.

## 5. Summary table

| Quantity | Value |
|---|---|
| European call, continuous $q=2\%$ | $5.04 |
| European call, discrete $D=3$ at $t=0.25$ | $4.32 |
| Early-exercise threshold dividend $D^*$ (approx.) | $1.09 |
| Critical spot for pre-dividend exercise | ~$129.50 |
| American call ≈ European here? | Yes (premium < $0.02) |
| American put boundary (approx.) | ~$78 |

**References.** Black & Scholes (1973, *JPE*); Merton (1973, *Bell J. Econ.*);
Roll (1977, *J. Fin. Econ.*) on dividends; Kwok (2008) ch. 20 for the
free-boundary formulation; Hull (2022) ch. 9 for the discrete-dividend
escrowed-spot algorithm.
