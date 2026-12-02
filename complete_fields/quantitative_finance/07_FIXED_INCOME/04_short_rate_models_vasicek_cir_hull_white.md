---
title: "04. Short-Rate Models: Vasicek, CIR, and Hull–White"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/04_short_rate_models_vasicek_cir_hull_white.md
document_type: document
last_reviewed: 2026-11-30
limitation: "Gaussian rates go negative with positive probability. $\\Pr(r_t<0) = \\Phi\\bigl(-\\mathbb{E}[r_t]/\\mathrm{sd}(r_t)\\bigr)$, which is non-negligible for typical parameters at long horizons. Post-2008 negative rates made this less objectionable, but pre-crisis the model was criticized; in practice negative-rate regions are handled by shifted/lognormal variants."
---
# 04. Short-Rate Models: Vasicek, CIR, and Hull–White

## 4.1 Introduction

Short-rate models describe the evolution of the instantaneous interest rate $r_t$ as a one-factor (occasionally multi-factor) diffusion, and derive bond prices as expectations of the money-market numéraire. They are the computational workhorses of interest-rate derivatives: tractable, Markovian, and compatible with tree/lattice and closed-form methods. This chapter covers the Vasicek and Cox–Ingersoll–Ross (CIR) models in full analytical detail, the Hull–White extension that fits the initial yield curve exactly, calibration practice, and the transition to HJM/LMM frameworks in Chapter 07.05.

**Canonical references.** Brigo & Mercurio, *Interest Rate Models—Theory and Practice*, Ch. 3; Hull, Ch. 31–33; Andersen & Piterbarg, Vol. I, Ch. 4; Musiela & Rutkowski, *Martingale Methods in Financial Modelling*.

## 4.2 The General Framework

Under the risk-neutral measure $Q$, a short-rate model specifies

$$dr_t = \mu(r_t,t)\,dt + \sigma(r_t,t)\,dW_t,$$

with money-market account $dB_t = r_t B_t dt$. The price of a zero-coupon bond paying 1 at $T$ is

$$P(t,T) = \mathbb{E}^Q_t\left[\exp\left(-\int_t^T r_s\,ds\right)\right] = \mathbb{E}^Q_t\left[\frac{B_t}{B_T}\right].$$

For affine models, $P(t,T) = A(t,T)e^{-B(t,T)r_t}$ (Vasicek) or with a state-dependent adjustment (CIR), giving closed-form bond prices, yields, and option formulas. Caps, floors, swaptions, and Bermudan structures are then priced by either closed-form formulas, trinomial trees, or Monte Carlo.

The forward rate is $f(t,T) = -\partial_T \ln P(t,T)$, and the short rate is $r_t = f(t,t)$. The model must reproduce the initial curve: $P(0,T) = A(0,T)e^{-B(0,T)r_0}$ for all $T$—this *calibration to the initial term structure* is the defining requirement separating Vasicek/CIR (which fit approximately via parameter choice) from Hull–White (which fits exactly via time-dependent drift).

## 4.3 The Vasicek Model

### 4.3.1 Dynamics

$$dr_t = a(b - r_t)\,dt + \sigma\,dW_t,$$

with mean-reversion speed $a>0$, long-run mean $b$, and constant volatility $\sigma$. This is the Ornstein–Uhlenbeck process. Solution:

$$r_t = b + (r_s - b)e^{-a(t-s)} + \sigma\int_s^t e^{-a(t-u)}\,dW_u,$$

so $r_t$ is Gaussian: $r_t \sim \mathcal{N}\bigl(b + (r_0-b)e^{-at},\; \frac{\sigma^2}{2a}(1-e^{-2at})\bigr)$. The unconditional variance is $\sigma^2/(2a)$ — rates cannot diffuse without bound.

**Limitation:** Gaussian rates go negative with positive probability. $\Pr(r_t<0) = \Phi\bigl(-\mathbb{E}[r_t]/\mathrm{sd}(r_t)\bigr)$, which is non-negligible for typical parameters at long horizons. Post-2008 negative rates made this less objectionable, but pre-crisis the model was criticized; in practice negative-rate regions are handled by shifted/lognormal variants.

### 4.3.2 Bond pricing

Conjecture $P(t,T) = A(t,T)e^{-B(t,T)r_t}$. The PDE $\partial_t P + \tfrac12\sigma^2\partial_{rr}P + a(b-r)\partial_r P - rP = 0$ with terminal $P(T,T)=1$ yields

$$B(t,T) = \frac{1 - e^{-a(T-t)}}{a},$$

$$A(t,T) = \exp\left[\left(b - \frac{\sigma^2}{2a^2}\right)(B(t,T) - (T-t)) - \frac{\sigma^2}{4a}B(t,T)^2\right].$$

Equivalently, define

$$R_\infty = b - \frac{\sigma^2}{2a^2},$$

then $\ln A(t,T) = (R_\infty - b)(T-t) - \frac{\sigma^2}{4a}B(t,T)^2 + (R_\infty - b)B(t,T)$ — the standard form. The yield is $y(t,T) = -\ln P(t,T)/(T-t) = \frac{B(t,T)}{T-t}r_t - \frac{\ln A(t,T)}{T-t}$.

**Limiting behavior:** as $T\to\infty$, $B\to 1/a$, $y \to R_\infty + \frac{a}{T-t}(r_t - R_\infty)\cdot B$ — long yields converge to $R_\infty$, the "long rate." Vasicek produces upward or hump-shaped curves depending on parameters; it cannot produce arbitrarily shaped initial curves.

### 4.3.3 Options on bonds

Because $P(t,T)$ is lognormal in $r_t$ (which is Gaussian), European options on ZCBs have Black-type closed forms. A European call with strike $K$ on $P(t,T)$:

$$C = P(t,S)\,\Phi(h) - K\,P(t,T)\,\Phi(h - \sigma_p),$$

where $S$ is option expiry, $\sigma_p = \sigma B(S,T)\sqrt{\frac{1-e^{-2a(S-t)}}{2a}}$ is the bond-price volatility, and $h = \frac{1}{\sigma_p}\ln\frac{P(t,S)\text{-forward}}{K P(t,T)} + \frac{\sigma_p}{2}$. Caps and floors decompose into caplets/floorlets; swaptions require either Jamshidian decomposition or numerical methods (single-factor Gaussian models admit the Jamshidian trick: a swaption is a portfolio of bond options).

### 4.3.4 Calibration

Three parameters $(a,b,\sigma)$ are typically fit to: (i) the initial yield curve (approximately, since Vasicek can't fit exactly), (ii) caplet/swaption volatilities, or (iii) historical rate dynamics. Common approach: choose $a,\sigma$ to match swaption/caplet vols, then set $b$ (or $r_0$) to best-fit the curve level. Because the model can't match the whole curve, practitioners either accept the misfit or move to Hull–White.

## 4.4 The Cox–Ingersoll–Ross Model

### 4.4.1 Dynamics

$$dr_t = a(b - r_t)\,dt + \sigma\sqrt{r_t}\,dW_t.$$

The square-root volatility keeps rates non-negative (for $2ab\ge\sigma^2$, the Feller condition; otherwise zero is attainable but unattainable-and-instantly-reflecting in the limit). CIR is more realistic than Vasicek for rate levels: volatility scales with $\sqrt{r}$, so low-rate environments have low absolute vol — empirically accurate (vol is roughly proportional to rate level across regimes).

### 4.4.2 Bond pricing

Affine structure $P = A e^{-Br}$ still holds, with

$$B(t,T) = \frac{2(e^{\gamma(T-t)}-1)}{(\gamma+a)(e^{\gamma(T-t)}-1)+2\gamma}, \quad \gamma = \sqrt{a^2 + 2\sigma^2},$$

$$A(t,T) = \left[\frac{2\gamma e^{(a+\gamma)(T-t)/2}}{(\gamma+a)(e^{\gamma(T-t)}-1)+2\gamma}\right]^{2ab/\sigma^2}.$$

Options on bonds in CIR lack simple Black formulas; prices require numerical integration or transform methods (CIR bond prices are known in closed form; European options on ZCBs can be priced via the noncentral chi-square distribution of $r_T$).

### 4.4.3 CIR++ and positivity-preserving extensions

Because CIR also can't fit the initial curve exactly, the **CIR++** model adds a deterministic shift:

$$dr_t = a(b - r_t)\,dt + \sigma\sqrt{r_t}\,dW_t + \psi(t)\,dt,$$

with $\psi(t)$ chosen so the model matches the initial curve exactly (Brigo & Mercurio). The shift preserves positivity of the *total* rate only if $r_t + \psi(t)\ge0$; in negative-rate regimes this fails and shifted-lognormal or quadratic models are used instead.

## 4.5 The Hull–White (Extended Vasicek) Model

### 4.5.1 Dynamics

$$dr_t = [\theta(t) - a r_t]\,dt + \sigma\,dW_t,$$

where $\theta(t)$ is a deterministic function calibrated to the initial yield curve exactly. This is Vasicek with time-dependent mean reversion level. Solution:

$$r_t = r_s e^{-a(t-s)} + \int_s^t e^{-a(t-u)}\theta(u)\,du + \sigma\int_s^t e^{-a(t-u)}\,dW_u.$$

The stochastic part is identical to Vasicek; only the deterministic drift differs. Bond price remains affine: $P(t,T) = A(t,T)e^{-B(t,T)r_t}$ with the same $B(t,T) = (1-e^{-a(T-t)})/a$, and

$$A(t,T) = \frac{P^{mkt}(0,T)}{P^{mkt}(0,t)}\exp\left[\frac{1}{2}\bigl(V(t,T) - V(0,T) + V(0,t)\bigr) - \frac{B(t,T)}{?}\cdot(\text{adjustment})\right]$$

More precisely, matching $P(0,T)=P^{mkt}(0,T)$ determines

$$A(t,T) = \frac{P^{mkt}(0,T)}{P^{mkt}(0,t)}\exp\left\{B(t,T)f^{mkt}(0,t) - \frac{\sigma^2}{4a}\bigl(1-e^{-2at}\bigr)B(t,T)^2\right\},$$

where $f^{mkt}(0,t)$ is the market instantaneous forward rate. This formula shows the decomposition: the market discount ratio times a convexity/drift adjustment.

### 4.5.2 Calibration of $\theta(t)$ and $a,\sigma$

$\theta(t)$ is not a free function to fit by hand; it is *implied* by the initial curve via

$$\theta(t) = \frac{\partial f^{mkt}(0,t)}{\partial t} + a f^{mkt}(0,t) + \frac{\sigma^2}{2a}(1-e^{-2at}),$$

obtained by differentiating the bond-price formula. Given market discount factors $P^{mkt}(0,T)$ and their forward rates, $\theta$ is computed numerically (requires $\partial_T f^{mkt}$, hence a smooth curve—splines or NSS). Parameters $a$ and $\sigma$ are then fit to option volatilities (caplet/swaption vols) or historical dynamics; typical $a \approx 0.01$–$0.1$, $\sigma \approx 0.01$ (100 bp absolute vol).

### 4.5.3 Trinomial tree implementation

Hull–White is the standard model for tree-based exotics because it is Markovian in $r_t$ alone (unlike HJM, which needs the whole forward curve as state). A trinomial tree discretizes $r$ with time steps $\Delta t$, mean-reverting branching probabilities, and Arrow–Debreu state prices that reprice the initial curve exactly. American/Bermudan swaptions, callable bonds, and ratchet products are valued by backward induction. The tree construction (Hull's algorithm) chooses $\Delta r = \sigma\sqrt{3\Delta t}$ spacing and sets node probabilities to match mean and variance; drift $\theta(t)$ enters through Arrow–Debreu prices. Chapter 07.06 uses trees for callable bonds.

### 4.5.4 Hull–White with time-dependent volatility

Replacing $\sigma$ with $\sigma(t)$ generalizes the model; bond volatilities then depend on $\int \sigma^2$. This is used to match a term structure of caplet vols (each caplet sees a different average volatility). Multi-factor Hull–White (2–3 factors) fits the correlation structure of swaption vols across expiries and tails—important for Bermudan exotics where factor structure drives exercise boundaries.

## 4.6 Black–Karasinski and Other Short-Rate Variants

The Black–Karasinski model applies Vasicek dynamics to $\ln r_t$:

$$d\ln r_t = \bigl[\theta(t) - a\ln r_t\bigr]dt + \sigma\,dW_t,$$

guaranteeing $r_t>0$ and lognormal rate distribution. It requires numerical solution (no closed-form bond prices) but handles the positive-rate regime that Vasicek violates. G2++ (two-factor Hull–White) and quadratic Gaussian models extend the Gaussian framework; Cheyette models (Chapter 07.05) generalize Hull–White to state variables beyond $r_t$ while retaining Markovianity.

## 4.7 Worked Examples

**Example 1 (Vasicek bond price).** $a=0.1$, $b=0.05$, $\sigma=0.01$, $r_0=0.04$, $T=5$. $B(0,5)=(1-e^{-0.5})/0.1=3.9347$. $R_\infty = 0.05 - 0.0001/(0.02)=0.045$. $A = \exp[(0.045-0.05)(3.9347-5) - (0.0001/(0.4))\cdot3.9347^2/4]$... compute: first term $(R_\infty-b)(B-(T-t)) = (-0.005)(3.9347-5)=0.00533$; second $-\frac{\sigma^2}{4a}B^2 = -\frac{0.0001}{0.4}(15.48)=-0.00387$. $\ln A = 0.00146$ → $A=1.00146$. $P = 1.00146\, e^{-3.9347\times0.04} = 1.00146\times0.8547 = 0.8559$. Yield $= -\ln(0.8559)/5 = 3.11\%$.

**Example 2 (Vasicek negative-rate probability).** Same params, $t=10$: $\mathbb{E}[r_{10}] = 0.05+(0.04-0.05)e^{-1}=0.0463$; variance $=\frac{0.0001}{0.2}(1-e^{-2})=0.000432$, sd $=0.0208$. $\Pr(r<0)=\Phi(-0.0463/0.0208)=\Phi(-2.23)=1.3\%$. Over 30y the probability rises as mean reversion to $b=5\%$ dominates—long-horizon negativity is small but non-zero; at $b=0.01$ it would be severe.

**Example 3 (Hull–White calibration check).** Market $P^{mkt}(0,5)=0.855$ with flat 4% curve; model must reproduce it for any $r_0$ by construction of $\theta$. Verify: choose $r_0=0.04$, $a=0.05$, $\sigma=0.01$. The formula yields $A(0,5)$ such that $P(0,5)=0.855$ exactly—the calibration is algebraic, not a fit. The free parameters $a,\sigma$ affect *dynamics* (option vols), not the initial curve.

**Example 4 (Jamshidian swaption).** A 1y-into-5y payer swaption with strike $S=4\%$ under Hull–White: exercise value at $T=1$ is $\max\bigl(\sum_j \alpha_j(L_j^{fix}-S)P(1,T_j),0\bigr)$. Jamshidian's trick: find $r^*$ solving swap value $=0$; the exercise region is $r_1 < r^*$ (payer); the swaption equals a portfolio of $n$ puts on ZCBs with strikes $K_j = P(1,T_j; r^*)$, weights $\omega_j = \alpha_j(S - L_j^{fix})$... standard result: payer swaption $= \sum_j \omega_j P(0,T_j)\Phi(-h_j + \sigma_j)$ summed appropriately. Each bond option is Black-type under the $T_j$-forward measure. This reduces Bermudan-free European swaption pricing to $n$ closed-form bond options—one of the key computational wins of Gaussian models.

## 4.8 Model Comparison and Selection

| Feature | Vasicek | CIR | Hull–White | Black–Karasinski |
|---|---|---|---|---|
| Closed-form bond price | Yes | Yes | Yes | No |
| Exact initial-curve fit | No | No | Yes | Yes |
| Negative rates | Possible | Prevented | Possible | Prevented |
| Vol structure | Constant | $\propto\sqrt r$ | Constant | Lognormal |
| Tree implementation | Easy | Moderate | Easy (trinomial) | Moderate |
| Best use | Pedagogy, simple exotics | Positive-rate realism | Production exotics | Positive-rate exotics |

In production, Hull–White (1–3 factors) dominates for exotics; LMM/SOFR-based models dominate for caps/swaptions on the new benchmarks; Cheyente/HJM frameworks for consistency with market vols (Chapter 07.05).

## 4.9 Calibration in Practice

A production calibration pipeline:

1. Build OIS discount curve and projection curves (Chapter 07.02).
2. Choose model (e.g., 2-factor Hull–White).
3. Extract target volatilities: caplet vols (from cap quotes), swaption vols (from swaption matrix), bond option vols if available.
4. Optimize parameters $(a_i, \sigma_i, \rho)$ to minimize squared errors in implied vols, weighted by vega/liquidity.
5. Validate: reprice calibration instruments; check forward-vol stability; stress-test parameter sensitivity (a 10% change in $a$ can move Bermudan values 2–5%).

Overfitting to a single swaption matrix is a known failure mode; multi-expiry/multi-tail data and regularization (penalty on parameter drift) improve robustness. For XVA exposure simulation, the short-rate model's *joint* dynamics with credit spreads matter (Chapter 09), so calibration must preserve rate–credit correlation.

## 4.10 Summary

Short-rate models reduce term-structure dynamics to a one-dimensional Markov diffusion of $r_t$. Vasicek gives closed-form tractability but allows negative rates and can't fit the curve; CIR adds realistic level-dependent volatility and positivity; Hull–White restores exact curve calibration via deterministic $\theta(t)$ and remains the workhorse for lattice-based exotics; Black–Karasinski and multi-factor extensions cover remaining regimes. The analytical bond-price formulas, Jamshidian decomposition, and trinomial-tree machinery developed here are the computational core that Chapter 07.05 generalizes into HJM/LMM and that Chapter 07.06 applies to callable bonds and structured products.
