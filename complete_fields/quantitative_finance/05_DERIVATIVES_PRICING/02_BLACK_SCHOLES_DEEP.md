---
title: "Black-Scholes-Merton: Derivation, Extensions, and Limitations"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/02_BLACK_SCHOLES_DEEP.md
document_type: document
last_reviewed: 2026-11-30
---
# Black-Scholes-Merton: Derivation, Extensions, and Limitations

## 2.1 The Continuous-Time Framework

The Black-Scholes-Merton model prices European options on a non-dividend-paying (or continuous-dividend-yield) underlying whose price $S_t$ follows geometric Brownian motion under the physical measure $\mathbb{P}$:

$$dS_t = \mu S_t\,dt + \sigma S_t\,dW_t, \qquad S_0 \text{ known},$$

where $\mu$ is the instantaneous expected return, $\sigma > 0$ the constant volatility, and $W_t$ a standard Brownian motion. The Itô solution gives

$$S_t = S_0 \exp\left\{\left(\mu - \tfrac{1}{2}\sigma^2\right)t + \sigma W_t\right\},$$

so $\ln(S_t/S_0) \sim \mathcal{N}((\mu - \tfrac12\sigma^2)t,\, \sigma^2 t)$. The log-price is Gaussian, which is precisely what makes closed-form pricing possible: every expectation of a function of $\ln S_T$ reduces to a normal integral.

The money-market account $B_t = e^{rt}$ grows deterministically. The discounted stock $e^{-rt}S_t$ is generally not a martingale under $\mathbb{P}$ unless $\mu = r$. This observation — that the physical drift is unobservable in prices and must be replaced by the risk-free rate — is the engine of the entire model.

## 2.2 Derivation by Dynamic Replication

### 2.2.1 The hedged portfolio

Let $V(S_t, t)$ denote the value of an option with terminal payoff $\phi(S_T)$ at maturity $T$. Construct a self-financing portfolio that is long one option and short $\Delta$ shares, with the remainder in the money market:

$$\Pi_t = V(S_t,t) - \Delta S_t - B_t\cdot(\text{bank balance}).$$

Applying Itô's lemma to $V$:

$$dV = \left(\frac{\partial V}{\partial t} + \mu S\frac{\partial V}{\partial S} + \frac{1}{2}\sigma^2 S^2 \frac{\partial^2 V}{\partial S^2}\right)dt + \sigma S \frac{\partial V}{\partial S}dW_t.$$

The portfolio gain is $d\Pi = dV - \Delta\,dS - r(\text{cash})\,dt$. Choosing

$$\Delta = \frac{\partial V}{\partial S}$$

cancels the $dW_t$ term exactly. The remaining portfolio is locally riskless, hence must earn the risk-free rate. Equating drift to $r\Pi$ and simplifying yields the Black-Scholes PDE:

$$\boxed{\frac{\partial V}{\partial t} + rS\frac{\partial V}{\partial S} + \frac{1}{2}\sigma^2 S^2 \frac{\partial^2 V}{\partial S^2} - rV = 0}$$

with terminal condition $V(S,T) = \phi(S)$. This PDE is backward parabolic; the replacement of $\mu$ by $r$ is the mathematical signature of risk-neutral valuation — the hedger has eliminated all risk, so the return must be the risk-free rate regardless of the stock's expected return.

### 2.2.2 Risk-neutral valuation

The equivalent expectation form follows from Girsanov's theorem. Define the Radon–Nikodym derivative

$$\frac{d\mathbb{Q}}{d\mathbb{P}}\bigg|_{\mathcal{F}_t} = \exp\left\{-\frac{\mu - r}{\sigma}W_t - \frac{1}{2}\left(\frac{\mu-r}{\sigma}\right)^2 t\right\},$$

under which $\widetilde{W}_t = W_t + \frac{\mu-r}{\sigma}t$ is a Brownian motion and

$$dS_t = rS_t\,dt + \sigma S_t\,d\widetilde{W}_t.$$

The option price is the discounted risk-neutral expectation:

$$V_0 = e^{-rT}\,\mathbb{E}^{\mathbb{Q}}[\phi(S_T)].$$

This is the Feynman–Kac representation of the PDE: the PDE and the expectation are two faces of one theorem (Karatzas & Shreve, *Brownian Motion and Stochastic Calculus*, Ch. 5; Shreve, *Stochastic Calculus for Finance II*, §1.4).

### 2.2.3 Worked example: a European call

Take $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.20$, $T = 1$. Then

$$d_1 = \frac{\ln(S_0/K) + (r + \tfrac12\sigma^2)T}{\sigma\sqrt{T}} = \frac{0 + (0.05 + 0.02)}{0.20} = 0.35,$$
$$d_2 = d_1 - \sigma\sqrt{T} = 0.15.$$

With $N(0.35) = 0.6368$, $N(0.15) = 0.5596$, $e^{-rT} = 0.9512$:

$$C = 100(0.6368) - 100(0.9512)(0.5596) = 63.68 - 53.23 = 10.45.$$

The put by parity: $P = C - S_0 + Ke^{-rT} = 10.45 - 100 + 95.12 = 5.57$. Direct check: $P = Ke^{-rT}N(-d_2) - S_0N(-d_1) = 95.12(0.4404) - 100(0.3632) = 41.90 - 36.32 = 5.58$. Consistent.

## 2.3 Closed-Form Formulas

For a European call on a stock with continuous dividend yield $q$:

$$C = S_0 e^{-qT} N(d_1) - K e^{-rT} N(d_2),$$
$$P = K e^{-rT} N(-d_2) - S_0 e^{-qT} N(-d_1),$$

where

$$d_{1,2} = \frac{\ln(S_0/K) + (r - q \pm \tfrac12\sigma^2)T}{\sigma\sqrt{T}}.$$

The dividend yield enters by replacing $r$ with $r - q$ in the drift of the risk-neutral process: $dS_t = (r-q)S_t\,dt + \sigma S_t\,d\widetilde W_t$. Discrete dividends are handled by stripping the present value of declared dividends from $S_0$ (the "escrowed dividend" model) — a cruder approximation discussed in §2.7.

For an option on a futures/forward price $F$ with expiry $T$ and option maturity $T_o$ (Black-76), replace $S_0 e^{-qT}$ by $F e^{-rT_o}$:

$$C = e^{-rT_o}\left[F N(d_1) - K N(d_2)\right], \qquad d_{1,2} = \frac{\ln(F/K) \pm \tfrac12\sigma^2 T_o}{\sigma\sqrt{T_o}}.$$

## 2.4 The Greeks

The Greeks are the partial derivatives of $V$ that quantify hedging and risk. Under Black-Scholes:

| Greek | Call | Put | Interpretation |
|---|---|---|---|
| Delta $\Delta = \partial V/\partial S$ | $e^{-qT}N(d_1)$ | $-e^{-qT}N(-d_1)$ | Share-equivalent hedge |
| Gamma $\Gamma = \partial^2 V/\partial S^2$ | $\frac{e^{-qT}\phi(d_1)}{S\sigma\sqrt{T}}$ | same | Delta sensitivity |
| Vega $\partial V/\partial\sigma$ | $S e^{-qT}\phi(d_1)\sqrt{T}$ | same | Vol sensitivity |
| Theta $\partial V/\partial t$ | $-\frac{S e^{-qT}\phi(d_1)\sigma}{2\sqrt{T}} - rKe^{-rT}N(d_2) + qS e^{-qT}N(d_1)$ | analogous | Time decay |
| Rho $\partial V/\partial r$ | $KTe^{-rT}N(d_2)$ | $-KTe^{-rT}N(-d_2)$ | Rate sensitivity |

Put-call parity forces $\Delta_C - \Delta_P = e^{-qT}$, $\Gamma_C = \Gamma_P$, $\mathcal{V}_C = \mathcal{V}_P$ — the two options have identical convexity and vol exposure, differing only in level and drift.

**Worked example — vega.** With $S=K=100$, $r=0.05$, $q=0$, $\sigma=0.20$, $T=1$: $\phi(d_1) = \phi(0.35) = 0.3752$, so $\mathcal{V} = 100(0.3752)(1) = 37.52$ per unit vol (i.e., $0.3752 per 1 vol point per $100 notional). A 1-point rise in implied vol (0.20 → 0.21) raises the call by ≈ $0.38 — the vega-gamma approximation $\Delta V \approx \mathcal{V}\Delta\sigma + \frac12\Gamma(\Delta S)^2$.

**Theta for a 1-year ATM call:** first term $= -\frac{100(0.3752)(0.20)}{2} = -3.75$; second $= -0.05(100)(0.9512)(0.5596) = -2.66$; total ≈ $-6.41$ per year, or $-0.0176$ per calendar day. Long-option theta bleed is the price of convexity.

## 2.5 Extensions

### 2.5.1 Discrete dividends

If dividends $D_i$ are paid at times $t_i < T$, the escrowed-dividend approach sets $S_0' = S_0 - \sum_i D_i e^{-rt_i}$ and applies Black-Scholes to $S_0'$ with $q=0$. This is exact only if the stock price drops by exactly $D_i$ at each payment (deterministic proportional drop). Stochastic or proportional dividends require models such as the discrete-dividend tree ( escrowed + binomial on the risky component) or the Hilliard–Schwartz model $dS/S = (r - \delta(S,t))dt + \sigma dW$ where $\delta$ is a dividend yield rate depending on $S$.

### 2.5.2 FX options

Under domestic risk-neutral measure, the foreign currency grows at $r_f$; converting, $S$ (domestic per foreign) satisfies $dS = (r_d - r_f)S\,dt + \sigma S\,d\widetilde W$. The Garman–Kohlhagen formula is Black-Scholes with $r \to r_d$ and $q \to r_f$:

$$C = S_0 e^{-r_f T}N(d_1) - K e^{-r_d T}N(d_2), \quad d_{1,2} = \frac{\ln(S_0/K) + (r_d - r_f \pm \tfrac12\sigma^2)T}{\sigma\sqrt{T}}.$$

A quanto option pays $\phi(S_T)$ in domestic currency where $S$ is a foreign asset — the quanto adjustment replaces the foreign drift by the quanto drift $r_d - \rho\sigma_S\sigma_{FX}$, discussed fully in §13.

### 2.5.3 Bachelier (normal) model

If $dF_t = \sigma_N\,dW_t$ (arithmetic Brownian motion on the forward), option prices are

$$C = (F-K)N(d) + \sigma_N\sqrt{T}\,\phi(d), \qquad d = \frac{F-K}{\sigma_N\sqrt{T}},$$

with put by parity $C - P = F - K$. The Bachelier model permits negative rates and prices — empirically appropriate for interest rates post-2008 — and is the backbone of modern rates markets (SABR's normal backbone, §18). Its implied "volatility" $\sigma_N$ has units of price per $\sqrt{\text{time}}$ rather than percent.

### 2.5.4 Stochastic volatility and jumps

Black-Scholes assumes constant $\sigma$; equity and FX markets exhibit volatility clustering, smile/skew, and jumps. The natural generalization $dS/S = (r-q)dt + \sqrt{v_t}\,dW_1$, $dv_t = \kappa(\bar v - v_t)dt + \xi\sqrt{v_t}\,dW_2$ with correlation $\rho$ (Heston, 1993) preserves the log-affine structure and admits semi-closed-form pricing via Fourier inversion. Merton's jump-diffusion adds compound-Poisson jumps $\sum_{i=1}^{N_t}(J_i - 1)$, producing fat tails and an implied-vol smile that is symmetric in strike. These extensions trade closed-form tractability for calibration flexibility; they are covered in the volatility-modeling division.

## 2.6 Where Black-Scholes Fails

The model's failures are as instructive as its successes:

1. **Volatility is not constant.** Implied vols vary with strike (smile/skew) and maturity (term structure). BS prices one number; the market prices a surface. For equity index options the skew is steep (downside puts bid); for FX it is symmetric-ish around ATM; for rates it is humped around ATM strikes.
2. **Returns are not lognormal.** Empirical log-returns have excess kurtosis ≈ 3–10 and negative skewness; the Gaussian model underprices wings. Jump risk and stochastic volatility are the standard repairs.
3. **Continuous trading is impossible.** Transaction costs, discrete rebalancing, and market impact make the replicating portfolio unattainable. Leland (1985) showed proportional costs $k$ effectively raise the vol to $\hat\sigma = \sqrt{\sigma^2 + \frac{2k\sigma}{\sqrt{2\pi}}\cdot(\text{hedge frequency})}$... more precisely $\hat\sigma^2 = \sigma^2 + \frac{2k\sigma S^2 \Gamma^2}{...}$ — see §19.
4. **American exercise is unhandled.** European formulas cannot price early exercise; the free-boundary problem requires numerical methods (§10, §17).
5. **Dividends are not smooth.** Discrete, stochastic, or special dividends break the escrowed approximation.

Despite this, BS remains the quoting convention (vol is quoted as the BS implied vol), the basis for the Greeks, and the first-order approximation for nearly-ATM short-dated options.

## 2.7 Numerical Verification

A Monte Carlo sanity check for the example of §2.2.3: simulate $S_T = 100\exp((0.05 - 0.02) + 0.2 Z)$ for $Z \sim N(0,1)$, payoff $\max(S_T - 100, 0)$, discount $e^{-0.05}$. With 200,000 paths the standard error is roughly $\sigma_{\text{payoff}}/\sqrt{N}$; payoff std ≈ $12$, giving SE ≈ $0.027$, so MC should land within $10.45 \pm 0.08$ at 95% confidence — a useful cross-check that the closed form is implemented correctly (Hull, *Options, Futures, and Other Derivatives*, Ch. 21; Glasserman, *Monte Carlo Methods in Financial Engineering*, Ch. 1).

## 2.8 Summary

Black-Scholes-Merton converts a stochastic problem into a deterministic one: the no-arbitrage principle forces the drift $\mu$ out of the price and leaves only $r$, $\sigma$, $S$, $K$, $T$, $q$. Its PDE is the prototype for all derivative pricing — every more complex model (stochastic vol, local vol, multi-factor rates, credit) is a variation on the same theme: write the generator of the underlying dynamics, impose the discounting PDE or its Feynman–Kac expectation, and solve either analytically (rarely), numerically (usually), or approximately (sometimes). The model's enduring value is conceptual — it establishes that option prices are expectations under a unique pricing measure in complete markets — even where its constant-volatility assumption is abandoned.

## 2.9 The Martingale Approach and Measure Theory

The risk-neutral pricing formula $V_0 = e^{-rT}\mathbb{E}^{\mathbb{Q}}[\phi(S_T)]$ is an instance of the **fundamental theorem of asset pricing** (FTAP): in a complete, arbitrage-free market, there exists a unique equivalent martingale measure $\mathbb{Q}$ under which all discounted asset prices are martingales, and every derivative price is the discounted expectation of its payoff under $\mathbb{Q}$. The completeness of the Black-Scholes market (one Brownian motion, continuous trading) guarantees uniqueness of $\mathbb{Q}$ — this is why the BS price is model-independent within the BS framework: any model with the same volatility produces the same price.

The Radon–Nikodym derivative $d\mathbb{Q}/d\mathbb{P}$ is the **state-price density** (or pricing kernel) — it converts physical expectations to risk-neutral expectations. The market price of risk $\theta = (\mu - r)/\sigma$ is the compensation investors demand for bearing stock risk; Girsanov's theorem shifts the drift by $-\theta$ to produce the risk-neutral measure.

For incomplete markets (stochastic volatility, jumps, transaction costs), the martingale measure is not unique — there are infinitely many equivalent martingale measures, each giving a different price. The choice of measure becomes a modeling decision: the **minimal entropy measure** (closest to $\mathbb{P}$ in relative entropy), the **variance-optimal measure** (minimizes hedging error), or the **indifference measure** (utility-based). This is the foundation of utility-indifference and good-deal pricing (§5.23–5.25 in the division overview).

## 2.10 Put-Call Parity: Derivation and Extensions

European put-call parity states

$$C - P = S_0 e^{-qT} - K e^{-rT},$$

for options on the same underlying, strike, and maturity. The derivation is a static replication argument: a portfolio long one call and short one put has payoff $\max(S_T - K, 0) - \max(K - S_T, 0) = S_T - K$ at maturity — identical to holding $S_T$ and owing $K$. The present value of this payoff is $S_0 e^{-qT} - Ke^{-rT}$, which must equal $C - P$ by no-arbitrage.

Parity has several important consequences:

1. **One degree of freedom:** only one of $C$ and $P$ needs to be priced — the other follows from parity. This is why markets quote only calls or puts for liquid strikes.
2. **Bounds:** since $C, P \ge 0$, parity implies $C \ge S_0 e^{-qT} - Ke^{-rT}$ and $P \ge Ke^{-rT} - S_0 e^{-qT}$ — the no-arbitrage lower bounds.
3. **American parity fails:** for American options, early exercise breaks parity — an American call on a dividend-paying stock is worth more than its European counterpart, while the American put's early exercise premium differs. The American put-call inequality is $C_{Am} - P_{Am} \ge S_0 e^{-qT} - Ke^{-rT}$ (with equality only for non-dividend calls).
4. **Dividend adjustments:** parity with discrete dividends uses $S_0 - \sum_i D_i e^{-rt_i}$ in place of $S_0 e^{-qT}$ — the escrowed dividend model.

**Worked example — parity check.** For $S_0 = 100$, $K = 100$, $r = 0.05$, $q = 0$, $T = 1$, $\sigma = 0.2$: $C = 10.45$, $P = 5.57$. Parity: $C - P = 10.45 - 5.57 = 4.88$. RHS: $100 - 100 e^{-0.05} = 100 - 95.12 = 4.88$. Consistent — parity holds exactly for European options.

## 2.11 Early Exercise of American Calls on Dividend-Paying Stocks

For a non-dividend-paying stock, early exercise of an American call is never optimal: the call's time value is always positive, and exercising early forfeits both the time value and the interest on the strike. The proof: if $S_t > K$ at time $t < T$, exercising gives $S_t - K$; holding the call gives at least $S_t - Ke^{-r(T-t)} > S_t - K$ (since $e^{-r(T-t)} < 1$). The call is always worth more alive than dead.

With dividends, the calculus changes: just before an ex-dividend date, the stock drops by $D$, and the call holder loses $D$ in intrinsic value. If the dividend is large enough, early exercise (capturing $S_t - K$ before the drop) can be optimal. The condition for early exercise of an American call just before a dividend $D$ at time $t_d$ is approximately

$$D > K(1 - e^{-r(T - t_d)}),$$

i.e., the dividend exceeds the interest saved by exercising early. For a $K = 100$ call with $r = 5\%$ and 3 months to expiry, the threshold is $100(1 - e^{-0.0125}) = 100(0.0124) = 1.24$ — a dividend above $1.24 per share justifies early exercise.

In practice, American calls on dividend-paying stocks are exercised only in narrow windows just before large ex-dividend dates — the "dividend capture" strategy. Most of the time, the American call behaves like a European call.

## 2.12 The Black-Scholes PDE: Transformations and Solution

The Black-Scholes PDE

$$\frac{\partial V}{\partial t} + rS\frac{\partial V}{\partial S} + \frac{1}{2}\sigma^2S^2\frac{\partial^2 V}{\partial S^2} - rV = 0$$

can be transformed to a heat equation via the substitution $x = \ln(S/K)$, $\tau = T - t$, and $V = e^{-r\tau}u(x,\tau)$. The transformed PDE is

$$\frac{\partial u}{\partial \tau} = \frac{1}{2}\sigma^2\frac{\partial^2 u}{\partial x^2} + \left(r - q - \frac{1}{2}\sigma^2\right)\frac{\partial u}{\partial x},$$

a constant-coefficient advection-diffusion equation solvable by Fourier methods or finite differences. The terminal condition $V(S,T) = \phi(S)$ becomes the initial condition $u(x,0) = \phi(Ke^x)e^{r\tau}$.

The closed-form solution for a European call is obtained by solving this PDE with the payoff $u(x,0) = K(e^x - 1)^+$. The solution is the familiar $C = S_0 e^{-qT}N(d_1) - Ke^{-rT}N(d_2)$, where $d_{1,2}$ are the standardized log-moneyness measures.

For exotic payoffs, the PDE must be solved numerically — finite differences (§4), Fourier methods (§4.8), or Monte Carlo (§5). The PDE framework is universal: every derivative pricing problem is a PDE (or its Feynman–Kac expectation) with different coefficients and boundary conditions.

## 2.13 Numerical Implementation: The Normal CDF and Edge Cases

The Black-Scholes formula requires the standard normal CDF $N(x)$. In production code, $N(x)$ is computed by rational approximation (e.g., Abramowitz & Stegun 7.1.26, or the more accurate Winitzki or Cody algorithms) — accurate to ~$10^{-7}$, sufficient for most applications. For extreme arguments ($|x| > 8$), $N(x)$ saturates to 0 or 1; the formula should handle these gracefully.

Edge cases:

- **$T \to 0$:** the option approaches its intrinsic value; $d_{1,2} \to \pm\infty$ depending on moneyness. The formula should return $\max(S_0 - K, 0)$ for a call.
- **$\sigma \to 0$:** the option approaches a forward contract; the price is $e^{-rT}\max(F - K, 0)$ where $F = S_0 e^{(r-q)T}$.
- **$S_0 = 0$:** the call is worthless; the put is worth $Ke^{-rT}$.
- **$K = 0$:** the call is worth $S_0 e^{-qT}$; the put is worthless.
- **$r = 0$, $q = 0$:** the forward price is $S_0$; the option is a pure bet on the terminal price.

## 2.14 Black-Scholes in Practice: Quoting Conventions and Market Usage

Implied volatility is the primary quoting convention for options — the market quotes the BS implied vol $\sigma_{BS}$ such that the BS price equals the market price. The implied vol surface $\sigma_{BS}(K, T)$ is the primary input for pricing and hedging. For equity index options, the surface has a steep skew (OTM puts have higher implied vol); for FX, the surface is flatter; for rates, the surface is humped.

The Greeks are computed from the BS formula or by bump-and-revalue (reprice with $S \pm \Delta S$, $\sigma \pm \Delta\sigma$). In practice, Greeks are computed by finite differences of the pricing function — more accurate than analytical formulas for exotic options and more consistent across models.

Black-Scholes is used as a **benchmark** — any more complex model should reduce to BS in the appropriate limit (constant vol, European exercise). It is also used as a **control variate** in Monte Carlo — the BS price is the expected value of a European option, making it an ideal control variate for exotic options.

## 2.15 Greeks Under Stochastic Volatility and Smile Dynamics

Under Black-Scholes, the Greeks are computed analytically from the closed-form solution. Under more realistic models (stochastic volatility, local vol, jump-diffusion), the Greeks must be computed numerically — by bump-and-revalue (reprice with $S \pm \Delta S$, $\sigma \pm \Delta\sigma$, $r \pm \Delta r$) or by solving the Greek PDEs (the PDE differentiated with respect to the parameter). Bump-and-revalue is the production standard because it captures all model effects — smile dynamics, correlation, jumps — not just the analytical partial derivatives.

The choice of bump size is critical: too small and numerical noise dominates; too large and the finite difference is inaccurate. Standard bumps: $\Delta S = 0.1\%$–$1\%$ of spot, $\Delta\sigma = 0.1$–$1$ vol point, $\Delta r = 1$–$10$bp. For second-order Greeks (gamma, volga), the bump must be larger or a higher-order finite difference used.

The **smile dynamics** problem is the key subtlety: when the underlying moves, does the implied vol surface move with it (sticky delta), stay fixed in strike (sticky strike), or move with moneyness (sticky moneyness)? The answer affects the effective delta and gamma of exotic options — a barrier option's delta depends on whether the smile moves with the underlying. This is why exotic option desks use full revaluation for Greeks rather than analytical formulas — the model captures the smile dynamics implicitly.

## 2.16 The Fundamental Theorem of Asset Pricing in Practice

The FTAP states that in an arbitrage-free market, there exists an equivalent martingale measure $\mathbb{Q}$ under which discounted asset prices are martingales, and derivative prices are discounted expectations under $\mathbb{Q}$. In practice:

- **Complete markets** (Black-Scholes): unique $\mathbb{Q}$ — the price is model-independent within the model class.
- **Incomplete markets** (stochastic vol, jumps, transaction costs): infinitely many $\mathbb{Q}$ — the price depends on the choice of measure. The choice is a modeling decision: minimal entropy, variance-optimal, or utility-indifference.
- **Calibration:** the measure $\mathbb{Q}$ is calibrated to market prices — the model's parameters are chosen so that model prices match market prices for liquid instruments. The calibrated measure is then used to price illiquid instruments.

The FTAP is the theoretical foundation of all derivative pricing — every pricing formula, every numerical method, and every calibration procedure is an implementation of the FTAP. Understanding the measure-theoretic foundations (Karatzas & Shreve, *Methods of Mathematical Finance*) is essential for advanced derivatives work, even though most practitioners use the expectation form without the measure theory.

## 2.17 Black-Scholes as a Quoting Convention

Even where the model's assumptions fail, Black-Scholes remains the universal quoting convention for options. The **implied volatility** $\sigma_{BS}$ is defined as the volatility parameter that, when plugged into the BS formula, reproduces the market price. The implied vol surface $\sigma_{BS}(K,T)$ is the primary input for pricing and hedging — it captures the market's view of volatility across strikes and maturities.

The implied vol is not the "true" volatility — it is a quoting convention that absorbs all model misspecifications (stochastic vol, jumps, smile) into a single number per strike/maturity. For ATM short-dated options, the implied vol is close to the expected realized vol; for OTM options, the implied vol is higher (the smile) reflecting the market's aversion to tail risk.

The Greeks computed from the BS formula (or by bump-and-revalue on the implied vol surface) are the standard risk measures — delta, gamma, vega, theta. In practice, desks use **surface Greeks** — Greeks computed by bumping the entire implied vol surface and repricing, not just the single implied vol. This captures the smile dynamics that analytical BS Greeks miss.

## 2.18 Summary of Black-Scholes Deep Dive

This chapter has covered the Black-Scholes model in depth: the continuous-time framework, the dynamic replication derivation, the risk-neutral pricing approach, the closed-form formulas, the Greeks, the extensions (dividends, FX, Bachelier, stochastic vol, jumps), the limitations, the numerical implementation, the Greeks under stochastic vol, the FTAP in practice, and the quoting conventions. Black-Scholes is the foundation of modern option pricing — every more complex model is a variation on the same theme: write the generator of the underlying dynamics, impose the discounting PDE or its Feynman–Kac expectation, and solve either analytically (rarely), numerically (usually), or approximately (sometimes). The model's enduring value is conceptual — it establishes that option prices are expectations under a unique pricing measure in complete markets — even where its constant-volatility assumption is abandoned.

**References:** Black & Scholes (1973); Merton (1973); Hull (2023), Chs. 13, 26; Shreve (2004), §1.4; Karatzas & Shreve (1991), Ch. 5; Wilmott (2006), *Paul Wilmott on Quantitative Finance*; Haug (2007), *The Complete Guide to Option Pricing Formulas*; Gatheral (2006), *The Volatility Surface*.
