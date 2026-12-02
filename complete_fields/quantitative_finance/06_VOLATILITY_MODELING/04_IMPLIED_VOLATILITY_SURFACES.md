---
title: "Implied Volatility Surfaces: Smile, Skew, and Term Structure"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/04_IMPLIED_VOLATILITY_SURFACES.md
document_type: document
last_reviewed: 2026-11-30
---
# Implied Volatility Surfaces: Smile, Skew, and Term Structure

## 1. Introduction

The Black–Scholes model prices an option with a single volatility input. The market, however, quotes different implied volatilities for different strikes and maturities, producing the **volatility surface** — a two-dimensional function $\Sigma(K,T)$ or, in log-moneyness coordinates, $\Sigma(k,T)$ with $k = \log(K/F_T)$. Understanding the surface's geometry — its smile, skew, term structure, and dynamics — is essential for pricing exotic options, hedging vanilla books, and diagnosing the market's pricing of risk. This chapter develops the empirical structure of the surface, the models that generate it, and the arbitrage constraints it must satisfy.

## 2. Definitions and Coordinates

### 2.1 Implied volatility

For a European call with strike $K$ and maturity $T$, implied volatility $\sigma_{IV}(K,T)$ solves $C_{BS}(S_0,K,T,r,\sigma_{IV}) = C^{mkt}(K,T)$. For puts, put-call parity implies the same $\sigma_{IV}$ when parity holds; in practice, small discrepancies are averaged or the more liquid side is used. The surface is typically quoted on a **delta** grid rather than strike grid for liquid underlyings (FX, equity index), because delta is the natural hedging coordinate; conversion between delta and strike requires a pricing model (usually Black–Scholes or a smile-adjusted delta).

### 2.2 Coordinates

Three coordinate systems are used:

- **Strike–maturity:** $(K,T)$. Natural for interpolation in strike but moneyness drifts with the forward.
- **Log-moneyness–maturity:** $(k,T)$ with $k = \log(K/F_T)$. Stationary in $k$ under the risk-neutral measure; the standard for model analysis.
- **Delta–maturity:** $(\Delta,T)$. Market quoting convention; delta depends on the vol model used.

The forward $F_T = S_0 e^{(r-q)T}$ (with dividend yield $q$) makes $k$ centered at the forward; ATM is $k=0$, corresponding to $K = F_T$.

### 2.3 Smile, skew, and term structure

For fixed $T$, the curve $\sigma_{IV}(k,T)$ as a function of $k$ is the **smile**. Its slope at $k=0$ is the **skew**; its curvature is the **smile convexity** or **butterfly**. For fixed $k$ (typically ATM), the curve $\sigma_{IV}(0,T)$ is the **term structure** (or ATM term structure). Empirical regularities:

- **Equity indices (SPX, EuroStoxx):** pronounced smile — IV rises for both low and high strikes — plus negative skew (low strikes have higher IV than high strikes). The skew reflects crash risk premium; the smile reflects jump/tail risk.
- **Single equities:** steeper skew than indices, higher overall IV, and often a pronounced smile at short maturities.
- **FX (EURUSD, USDJPY):** milder skew; the sign depends on the currency pair's risk asymmetry (e.g., USDJPY has positive skew — high strikes more expensive — reflecting yen appreciation crash risk).
- **Commodities:** varied; oil and gold show different skew patterns reflecting supply/demand shocks.
- **Term structure:** typically upward sloping in calm markets (longer-dated options have more time for vol to realize), inverted before events (earnings, elections, FOMC), and mean-reverting to a long-run level.

## 3. Parametric Representations of the Smile

### 3.1 SABR

The SABR (Stochastic Alpha Beta Rho) model of Hagan et al. (2002) provides a closed-form approximation for implied volatility under a CEV-type stochastic volatility model:

$$
\sigma_{BS}(k,f) \approx \frac{\alpha}{(fk)^{(1-\beta)/2}\bigl[1 + \frac{(1-\beta)^2}{24}\log^2(f/k) + \frac{(1-\beta)^4}{1920}\log^4(f/k)\bigr]}
\cdot \frac{z}{\chi(z)}
\cdot \Bigl\{1 + \bigl[\frac{(1-\beta)^2\alpha^2}{24(fk)^{1-\beta}} + \frac{\rho\beta\alpha\nu}{4(fk)^{(1-\beta)/2}} + \frac{2-3\rho^2}{24}\nu^2\bigr]T_{ex}\Bigr\},
$$

where $z = \frac{\nu}{\alpha}(fk)^{(1-\beta)/2}\log(f/k)$, $\chi(z) = \log\bigl(\frac{\sqrt{1-2\rho z+z^2}+z-\rho}{1-\rho}\bigr)$, and $T_{ex}$ is the expiry. Parameters: $\alpha$ (ATM vol level), $\beta$ (CEV exponent, controls backbone), $\rho$ (correlation, controls skew), $\nu$ (vol-of-vol, controls smile curvature). SABR is the market standard for interest-rate swaptions and is widely used for FX and equity smiles. Its limitation: it is an *approximation* valid for small $T$ and moderate $|k|$; for large deviations it can produce arbitrage.

### 3.2 SVI: Stochastic Volatility Inspired

Gatheral and Jacquier (2014) proposed the **SVI** (Stochastic Volatility Inspired) parameterization for total implied variance $w(k,T) = \sigma_{IV}^2(k,T)\,T$:

$$
w(k; a,b,\rho,m,\sigma) = a + b\bigl[\rho(k-m) + \sqrt{(k-m)^2 + \sigma^2}\bigr],
$$

with parameters $a \ge 0$ (level), $b \ge 0$ (slope/ATM), $\rho \in [-1,1]$ (skew), $m$ (ATM location), $\sigma > 0$ (curvature/smile). SVI is a *static* parameterization — it fits a slice of the surface at fixed $T$ — but its functional form is motivated by the asymptotics of stochastic volatility models. It is extremely flexible and can fit any smooth smile; the challenge is enforcing no-arbitrage across slices.

### 3.3 SSVI: Arbitrage-Free SVI

Gatheral and Jacquier (2014) extended SVI to a **surface** parameterization by letting parameters depend on total variance $w$ (or time). The **SSVI** (Surface SVI) specification is

$$
w(k,\theta_t) = \frac{\theta_t}{2}\Bigl(1 + \rho\varphi(\theta_t) k + \sqrt{(\varphi(\theta_t) k + \rho)^2 + 1 - \rho^2}\Bigr),
$$

where $\theta_t = w(0,t)$ is the ATM total implied variance and $\varphi$ is a function of $\theta$. The key result: SSVI is free of **static arbitrage** (calendar and butterfly) iff

$$
\theta_t\,\varphi(\theta_t)(1+|\rho|) < 4
\quad\text{and}\quad
0 \le \partial_t\theta_t \le \frac{4}{\varphi(\theta_t)(1+|\rho|)} .
$$

The natural power-law choice $\varphi(\theta) = \eta/\theta^\gamma$ with $0\le\gamma<1$ and $\eta > 0$ yields a family of arbitrage-free surfaces. SSVI is now the industry standard for equity index and FX surface construction because it is parsimonious (3–4 parameters per surface), arbitrage-free by construction, and fits market smiles to within a few basis points of vol.

### 3.4 Other parameterizations

- **Zeliade / Malz formula:** quadratic in delta for FX smiles.
- **Vanna-volga:** builds smile from three liquid options (ATM, 25-delta risk reversal, 25-delta butterfly) using second-order Greeks — see the chapter on vanna-volga.
- **Gatheral's polynomial expansions:** fits $\sigma_{IV}$ as a polynomial in $k$ with $T$-dependent coefficients.

## 4. No-Arbitrage Constraints on the Surface

### 4.1 Calendar arbitrage

For fixed strike $K$, the call price $C(K,T)$ must be non-decreasing in $T$ (European calls on non-dividend assets; more generally, the **total implied variance** $w(k,T)$ must be non-decreasing in $T$ for fixed *log-moneyness* $k$ — this is the condition that avoids calendar arbitrage in the $(k,T)$ plane). Equivalently, the ATM variance $\theta_t$ must be non-decreasing, and more generally $\partial_T w(k,T) \ge 0$ for all $k$. Violations allow riskless profit by buying the shorter-dated option and selling the longer-dated one (or vice versa).

### 4.2 Butterfly arbitrage

For fixed $T$, the call price $C(K,T)$ must be convex in $K$: $\partial^2 C/\partial K^2 \ge 0$. In terms of implied variance, this translates to a constraint on $\partial_{kk} w$. For SVI, the butterfly condition is $b(1+|\rho|) \le 4$ in the large-$|k|$ limit and $b\,\sigma(1+|\rho|) \le 4$ near ATM... more precisely, the no-butterfly-arbitrage condition for SVI slice is

$$
g(k) = \bigl(1 - \tfrac{k\,w'(k)}{2w(k)}\bigr)^2 - \tfrac{w'(k)^2}{4}\Bigl(\tfrac{1}{w(k)} + \tfrac{1}{4}\Bigr) + \tfrac{w''(k)}{2} \ge 0
$$

for all $k$, where $w(k) = w(k,T)$ is total implied variance. Violations permit constructing a positive-probability "butterfly" portfolio with negative cost — a static arbitrage.

### 4.3 Bounds on implied variance

Roger Lee's moment formula (2004) gives asymptotic bounds on implied variance as $|k|\to\infty$:

$$
\limsup_{k\to+\infty} \frac{\sigma_{IV}^2(k,T)\,T}{|k|} \le 2, \qquad
\limsup_{k\to-\infty} \frac{\sigma_{IV}^2(k,T)\,T}{|k|} \le 2,
$$

with equality iff the underlying has moments of all orders up to a critical exponent. These bounds imply that implied variance can grow at most linearly in $|k|$ — a constraint that rules out parameterizations with faster growth (e.g., quadratic smiles).

## 5. Surface Dynamics: Sticky Strike, Sticky Delta, Sticky Moneyness

How does the surface move when the underlying moves? Three stylized facts:

- **Sticky strike:** the smile is fixed in strike; when $S$ moves, the whole smile shifts with the forward. ATM vol stays constant, moneyness changes. Empirically reasonable for short maturities in equity markets.
- **Sticky delta:** the smile is fixed in delta; when $S$ moves, the smile shifts to keep delta constant, so ATM vol changes with moneyness. Reasonable for longer maturities.
- **Sticky moneyness:** the smile is fixed in log-moneyness $k$; intermediate between the two.

In practice, the surface exhibits a mixture: short-dated smiles are closer to sticky strike/delta, long-dated closer to sticky moneyness. For hedging, the relevant quantity is the **surface delta** — the change in option price when $S$ moves, accounting for the smile's movement — which differs from Black–Scholes delta by a correction proportional to the smile slope (the "smile delta" or "minimum variance delta").

## 6. Calibration and Construction

### 6.1 Slice-by-slice fitting

The simplest approach: fit each maturity slice independently with SVI (5 parameters per slice). This guarantees a good fit to each slice but does not enforce calendar arbitrage across slices; post-hoc arbitrage removal is needed.

### 6.2 Global parameterizations

SSVI fits the entire surface with a small number of parameters by letting $\theta_t$ and $\varphi(\theta_t)$ vary with time. The typical calibration: choose $\theta_t$ to match ATM total variances across maturities, then choose $\rho$ and $\eta$ (in $\varphi(\theta) = \eta/\theta^\gamma$) to match the skew and smile across all slices. This is done by minimizing a weighted sum of squared differences between model and market implied variances, with weights reflecting bid-ask spreads and liquidity.

### 6.3 Interpolation and extrapolation

Between quoted strikes, cubic splines in $k$ or in total variance $w$ are standard. Extrapolation beyond the quoted range must respect Lee's bounds and butterfly constraints; SSVI provides a natural extrapolation since its asymptotic behavior is controlled. For very short maturities ($T < 1$ week), the surface is dominated by event risk (earnings, FOMC) and may have discontinuities; special handling (e.g., adding a jump component) is needed.

## 7. Empirical Regularities and Model Implications

### 7.1 The leverage effect and skew

The negative skew in equity indices is largely explained by the **leverage effect**: negative returns increase future volatility (correlation $\rho < 0$ between spot and variance shocks in stochastic volatility models). In Heston, $\rho < 0$ produces a downward-sloping skew; in SABR, $\rho < 0$ does the same. The magnitude of the skew is controlled by $\rho$ and the vol-of-vol.

### 7.2 The smile and jumps

The symmetric smile (high IV at both wings) is largely explained by **jump risk**: the possibility of large moves in either direction. In jump-diffusion models (Merton, Kou), the jump intensity and size distribution determine the smile's curvature. Rough volatility models (see the chapter on rough volatility) generate a power-law smile $\sigma_{IV}(k) - \sigma_{ATM} \propto |k|^\alpha$ with $\alpha \approx 0.4$–$0.5$ for short maturities, matching empirical observations better than classical models (which predict $\alpha = 1$ for diffusion-driven smiles).

### 7.3 Term structure and mean reversion

The ATM term structure reflects the market's expectation of future volatility. In mean-reverting models (Heston, GARCH), short-dated IV is dominated by current vol, long-dated by long-run vol, producing an upward-sloping term structure when current vol is below long-run vol. In rough volatility models, the term structure has a characteristic power-law decay of ATM variance with maturity: $\theta_t \propto t^{2H}$ with $H \approx 0.1$–$0.2$, implying very steep short-end term structures.

## 8. Worked Examples

### 8.1 SVI fit to a single slice

Suppose for $T = 0.25$ (3 months) the market quotes: ATM IV $= 20\%$, 25-delta put IV $= 24\%$, 25-delta call IV $= 18\%$. Total implied variances: $w_{ATM} = 0.04 \times 0.25 = 0.01$, $w_{25P} = 0.0576 \times 0.25 = 0.0144$, $w_{25C} = 0.0324 \times 0.25 = 0.0081$. A rough SVI fit might give $a = 0.005$, $b = 0.02$, $\rho = -0.6$, $m = -0.05$, $\sigma = 0.1$. The resulting smile has negative skew (put wing higher than call wing) and moderate curvature — consistent with equity index behavior.

### 8.2 Calendar arbitrage check

Suppose $w(k=0, T_1) = 0.01$ for $T_1 = 0.25$ and $w(k=0, T_2) = 0.009$ for $T_2 = 0.5$. Since $w$ decreased with $T$, there is calendar arbitrage: buy the $T_2$ call and sell the $T_1$ call at the same strike... actually the correct trade is to sell the longer-dated option (expensive relative to its total variance) and buy the shorter-dated one, locking in a profit if the total variance is lower for longer maturity. This is a static arbitrage and must be removed in calibration.

## 9. Summary

The implied volatility surface is the market's complete pricing kernel for vanilla options. Its geometry — smile, skew, term structure — encodes risk premia for jumps, leverage, and volatility risk. SVI/SSVI provide parsimonious, arbitrage-free parameterizations that fit market data to within bid-ask spreads. Understanding the surface's dynamics (sticky strike vs delta) is essential for hedging, and its no-arbitrage constraints (calendar, butterfly, Lee bounds) are non-negotiable for any production system.

## 10. References

- Berestycki, H., Busca, J., & Florent, I. (2002). "Computing the Implied Volatility in Stochastic Volatility Models." *Finance and Stochastics* 6(4), 427–446.
- Gatheral, J. (2006). *The Volatility Surface: A Practitioner's Guide*. Wiley.
- Gatheral, J., & Jacquier, A. (2014). "Arbitrage-free SVI Volatility Surfaces." *Quantitative Finance* 14(1), 59–71.
- Hagan, P. S., Kumar, D., Lesniewski, A. S., & Woodward, D. E. (2002). "Managing Smile Risk." *Wilmott Magazine*, 84–108.
- Lee, R. W. (2004). "The Moment Formula for Implied Volatility at Extreme Strikes." *Mathematical Finance* 14(3), 469–480.
- Malz, A. M. (1997). "Foreign Exchange Option Pricing with a Smile." *Risk*, October.
- Rosenberg, J. V., & Engle, R. F. (2002). "VIX and Correlation Trading." *Journal of Futures Markets* 22(10), 939–962.
