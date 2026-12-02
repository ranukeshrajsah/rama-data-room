---
title: "05. Heath–Jarrow–Morton, LIBOR/SOFR Market Models, and Multi-Curve Interest-Rate Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/05_hjm_lmm_and_multi_curve_frameworks.md
document_type: document
last_reviewed: 2026-11-30
---
# 05. Heath–Jarrow–Morton, LIBOR/SOFR Market Models, and Multi-Curve Interest-Rate Models

## 5.1 Introduction

Short-rate models (Chapter 07.04) compress the entire forward curve into one state variable. The Heath–Jarrow–Morton (HJM) framework instead models the *entire instantaneous forward rate curve* $f(t,T)$ as a stochastic process, guaranteeing no-arbitrage by construction and fitting the initial curve exactly. The LIBOR Market Model (LMM), also called the market model, takes the discrete set of simply-compounded forward (LIBOR/SOFR) rates as state variables—each lognormal—giving the industry-standard framework for caps, floors, and swaptions. This chapter develops HJM in full generality, specializes to Markovian (Cheyette/Hull–White-equivalent) and LMM formulations, and closes with the modern multi-curve/OIS-discounting architecture that governs post-LIBOR pricing.

**Canonical references.** Brigo & Mercurio, Ch. 4–5; Hull, Ch. 33–35; Andersen & Piterbarg, Vol. I, Ch. 6–8; Musiela & Rutkowski, Ch. 9–10; Mercurio, "Modern Pricing of Interest-Rate Derivatives" (in *Modern Mathematics for Finance*).

## 5.2 The HJM Framework

### 5.2.1 Forward-rate dynamics

Under the risk-neutral measure, the instantaneous forward rate evolves as

$$df(t,T) = \alpha(t,T)\,dt + \sigma(t,T)\,dW_t,$$

where $\sigma(t,T)$ is the volatility of the forward rate at time $t$ for maturity $T$, and $W$ is a (possibly multi-dimensional) Brownian motion. The bond price is $P(t,T) = \exp\bigl(-\int_t^T f(t,s)\,ds\bigr)$, and the short rate is $r_t = f(t,t)$.

### 5.2.2 The HJM no-arbitrage drift condition

Requiring discounted bond prices $P(t,T)/B_t$ to be martingales pins down the drift:

$$\alpha(t,T) = \sigma(t,T)\int_t^T \sigma(t,s)\,ds \quad\text{(single factor)},$$

or in vector form for $d$-dimensional Brownian motion,

$$\alpha(t,T) = \sum_{i=1}^{d} \sigma_i(t,T)\int_t^T \sigma_i(t,s)\,ds.$$

This is the **HJM drift condition**: the drift of every forward rate is determined by its own volatility structure. The model has *no free drift parameters*—once $\sigma(t,T)$ is specified, all dynamics are fixed. This is both the power (automatic no-arbitrage, exact initial-curve fit) and the burden (calibration is entirely through volatility).

The integrated forward rate is Gaussian when $\sigma$ is deterministic:

$$f(t,T) = f(0,T) + \int_0^t \alpha(s,T)\,ds + \int_0^t \sigma(s,T)\,dW_s,$$

with $\alpha(s,T) = \sigma(s,T)\int_s^T \sigma(s,u)\,du$, so

$$f(t,T) = f(0,T) + \int_0^t \sigma(s,T)\int_s^T \sigma(s,u)\,du\,ds + \int_0^t \sigma(s,T)\,dW_s.$$

Bond prices remain lognormal: $\ln P(t,T)$ is Gaussian with computable mean and variance, enabling closed-form European option prices on bonds (Jamshidian-style decompositions extend to European swaptions in Gaussian HJM).

### 5.2.3 Initial-curve fit and Markovian projection

HJM automatically fits the initial curve: $P(0,T) = \exp(-\int_0^T f(0,s)ds)$ uses market forwards. The state variable, however, is the infinite-dimensional curve $f(t,\cdot)$. For computation, two resolutions exist:

1. **Markovian/HJM-consistent short-rate models**: choose $\sigma(t,T)$ such that the model collapses to a finite-dimensional Markov process—e.g., Hull–White's $\sigma(t,T) = \sigma e^{-a(T-t)}$ yields the Hull–White short-rate model. These are **Cheyette models** when extended beyond short-rate Markovianity.
2. **LMM discretization**: evolve only the finite set of market forward rates (Section 5.3), accepting that the continuum is approximated.

### 5.2.4 HJM volatility specifications

Common volatility structures:

- **Exponential (Hull–White-type)**: $\sigma(t,T) = \sigma e^{-a(T-t)}$ — short-rate Markovian, produces humped forward vols.
- **Separability**: $\sigma(t,T) = g(t)h(T-t)$ — allows flexible term structure of vol.
- **Stationary forward volatility**: $\sigma(t,T) = \phi(T-t)$ — volatility depends only on time-to-maturity; used in some market calibrations.

Calibration fits $\sigma(t,T)$ to caplet/swaption volatilities. Since HJM has one volatility function per forward rate per time, it is over-parameterized; restrictions (e.g., $\sigma(t,T) = \sigma(T-t)$ stationary, or finite-factor structure $\sigma_i(t,T) = \sigma_i(T-t)$) are imposed for tractability.

## 5.3 The LIBOR/SOFR Market Model (LMM)

### 5.3.1 Setup and state variables

Partition time into intervals $[T_{i-1}, T_i]$ matching market tenors (3M, 6M, 1Y). Define the simply-compounded forward rate $L_i(t)$ for period $[T_{i-1},T_i]$ fixed at $T_{i-1}$:

$$L_i(t) = \frac{1}{\alpha_i}\left(\frac{P(t,T_{i-1})}{P(t,T_i)} - 1\right), \qquad \alpha_i = \frac{T_i - T_{i-1}}{12}\cdot(\text{day-count}).$$

The LMM specifies the risk-neutral dynamics of each $L_i(t)$ for $t \le T_{i-1}$:

$$\frac{dL_i(t)}{L_i(t)} = \mu_i(t)\,dt + \sigma_i(t)\,dW_t,$$

with $L_i(t)$ frozen at its fixing $L_i(T_{i-1})$ thereafter (a "LIBOR" or term-SOFR rate). Lognormal dynamics are chosen to match the Black model used by the market for caps/swaptions.

### 5.3.2 The LMM drift condition

No-arbitrage under the risk-neutral measure requires the drift of each forward rate to depend on its covariance with all discount bonds:

$$\mu_i(t) = \sigma_i(t)\sum_{j=\eta(t)}^{i} \frac{\alpha_j \rho_{ij}\sigma_j(t) L_j(t)}{1 + \alpha_j L_j(t)},$$

where the sum runs over forward rates $j$ spanning $[T_{i-1},T_i]$ that are still alive at time $t$ (i.e., $T_{j-1} > t$), $\rho_{ij}$ is the instantaneous correlation between Brownians driving $L_i$ and $L_j$, and $\eta(t)$ is the first alive index. This is the **LMM drift condition**—each forward rate's drift is a weighted sum of covariances with all rates fixing after it. It ensures that the deflated bond prices $P(t,T_i)/B_t$ are martingales.

Equivalently, under the $T_{i-1}$-forward measure (the natural measure for rate $L_i$), $L_i$ is a martingale:

$$\frac{dL_i}{L_i} = \sigma_i\,dW^{T_{i-1}}_t,$$

which is why each caplet prices with Black's formula on its own forward measure. The drift condition is what links these different forward measures together.

### 5.3.3 Caplet and floorlet pricing

A caplet on $L_i$ with strike $K$, notional $N$, period $[T_{i-1},T_i]$ pays $N\alpha_i\max(L_i(T_{i-1}) - K, 0)$ at $T_i$. Under the $T_i$-forward measure, $L_i(T_{i-1})$ is lognormal with volatility $\sigma_i$ integrated to $T_{i-1}$:

$$C_i = N\alpha_i P(0,T_i)\left[L_i(0)\Phi(d_1) - K\Phi(d_2)\right],$$

$$d_{1,2} = \frac{\ln(L_i(0)/K) \pm \tfrac12 v_i^2}{v_i}, \quad v_i^2 = \int_0^{T_{i-1}} \sigma_i^2(s)\,ds.$$

This is exactly Black's formula on the forward rate—LMM is calibrated so this holds by construction. Floorlets are puts on $L_i$.

### 5.3.4 Swaption pricing and calibration

A payer swaption with expiry $T$ into a swap paying fixed $S$ vs. floating $L$ over $[T,T_n]$ has payoff at $T$:

$$\max\left(\sum_{j=1}^{n} \alpha_j (L_j(T) - S) P(T,T_j),\,0\right) = A(T)\max\bigl(L_{swap}(T) - S, 0\bigr),$$

where $A(T) = \sum_j \alpha_j P(T,T_j)$ is the annuity and $L_{swap}(T)$ the par swap rate. Under LMM, $L_{swap}$ is a weighted average of lognormal rates—approximately lognormal but not exactly (a sum of lognormals). Market practice uses the **freezing approximation** (freeze the weights at $t=0$) or **moment matching** to get an effective Black volatility:

$$v_{swap}^2 \approx \sum_{i,j} \frac{w_i w_j L_i(0) L_j(0) \rho_{ij}}{L_{swap}^2(0)} \int_0^{T} \sigma_i(s)\sigma_j(s)\,ds,$$

with weights $w_i = \alpha_i P(0,T_i)/A(0)$. Calibration fits the instantaneous volatilities $\sigma_i(t)$ and correlations $\rho_{ij}$ to the swaption volatility matrix (expiries × tails). The famous **swaption calibration problem**: caplet vols imply one set of $\sigma_i$, swaption vols another; LMM must reconcile both—typically by choosing $\sigma_i(t)$ piecewise-constant in time and solving for the correlation structure that fits the swaption matrix. This is an inverse problem solved iteratively (e.g., Rebonato's approach, or the "maximal correlation" / separation-of-variables parameterizations).

### 5.3.5 Simulation

LMM is simulated by discretizing the SDE for each $L_i$ under the spot (risk-neutral) measure with the drift condition, or under a terminal measure for exotics. The state is the vector $(L_1(t),\dots,L_n(t))$; dimensionality equals the number of alive rates (typically 20–40 for USD). Monte Carlo with appropriate numéraires (terminal measure for European payoffs, spot LIBOR measure for path-dependent) prices exotics like Bermudan swaptions, callable range accruals, and quanto products. The **terminal measure** approach (using $P(t,T_N)$ as numéraire for the longest-dated rate) keeps all alive rates driftless except the shortest—computationally efficient.

## 5.4 Cheyette Models and Markovian Projection

Cheyente models (Cheyette 1992; extended by Ritchken–Sankarasubramanian and others) specify HJM dynamics that remain Markovian in a finite set of state variables $X_t = (X_1(t),\dots,X_n(t))$:

$$df(t,T) = \sum_{i=1}^n \frac{\partial}{\partial X_i}\bigl[\sigma(t,T)\sigma_X(t,T)\bigr] dX_i + \text{drift} + \sigma(t,T)dW,$$

where $X_i$ are generalized Vasicek/CIR factors. The practical benefit: HJM's infinite-dimensional state collapses to $n$ factors, enabling lattice/PDE methods while retaining exact curve fit and flexible volatility. Cheyette models nest Hull–White (1 factor), G2++ (2 factors), and extend to time-dependent volatility. They are the theoretical bridge between short-rate models and HJM: choose volatility $\sigma(t,T)$ cleverly and you get a Markovian short-rate model; choose it differently and you get a genuine forward-curve model.

## 5.5 Multi-Curve and OIS-Discounting Framework

### 5.5.1 The architecture

Post-2008 pricing uses **one discount curve (OIS) and multiple projection curves (one per index tenor)**. The discount curve $D^{OIS}(0,T)$ values all cash flows. Each floating index $L^{(k)}$ (3M SOFR, 6M SOFR, term SOFR, etc.) has its own projection curve $D^{(k)}(0,T)$ from which forward rates are computed:

$$L^{(k)}_i = \frac{1}{\alpha_i}\left(\frac{D^{(k)}(0,T_{i-1})}{D^{(k)}(0,T_i)} - 1\right).$$

An interest-rate swap's value:

$$V = N\sum_i \alpha_i^{flt} L^{(k)}_i D^{OIS}(0,T_i) - N\,S\sum_j \alpha_j^{fix} D^{OIS}(0,T_j).$$

The projection forward $L^{(k)}_i$ embeds the **tenor basis**: $L^{(3M)} > L^{(OIS)}$ by the spread between term and overnight rates. This basis is itself bootstrapped from basis swaps (3s6s, OIS-vs-term) and FRA/OIS spreads.

### 5.5.2 Forward rate relationships across curves

The OIS forward for $[S,T]$ is

$$F^{OIS}(0;S,T) = \frac{D^{OIS}(0,S)}{D^{OIS}(0,T)} - 1 \over \alpha,$$

while the 3M term forward uses $D^{3M}$. The ratio $D^{3M}/D^{OIS}$ defines the basis discount factor; basis swaps quote the spread $b$ such that

$$\sum_i \alpha_i (L^{3M}_i + b) D^{OIS}_i = \sum_j \alpha_j L^{6M}_j D^{OIS}_j.$$

In LMM terms, each projection curve gets its own set of forward rates $L^{(k)}_i$ with its own volatility/correlation structure; the OIS curve provides discounting. The **multi-curve LMM** extends the single-curve drift condition: each $L^{(k)}_i$'s drift involves covariances with the OIS discount bonds *and* with other projection-curve rates, making the system higher-dimensional but still Markovian in the forward rates.

### 5.5.3 Collateral and the funding curve

The choice of OIS as discount curve assumes daily cash collateral earning the overnight rate. For trades with different CSA terms (e.g., overnight vs. term rate collateral, or non-standard currencies), the effective discount curve shifts by the collateral basis. Uncollateralized trades require funding-adjusted discounting (Chapter 09.04, FVA). In XVA exposure simulation, each netting set's discounting reflects its CSA currency and collateral terms—this is why "the discount curve" is actually a per-netting-set object in production systems.

## 5.6 SOFR and the Post-LIBOR Model Stack

With LIBOR's demise, the LMM state variables are SOFR-based:

- **Overnight-compounded SOFR** (in-arrears): the floating leg of a standard swap compounds daily SOFR over each period. Its forward rate is the OIS forward—computed from the OIS curve itself. Compounded-in-arrears introduces a **convexity adjustment** vs. the simple OIS forward because the payment is the realized compounded rate, not the forward.
- **Term SOFR** (CME): a forward-looking term rate published for 1M/3M/6M/12M, derived from SOFR futures. Used where business loans or fallback provisions require a term rate. Its curve is bootstrapped from Term SOFR swaps/FRA-like instruments, and the Term-vs-OIS basis is quoted in basis swaps.
- **SOFR futures**: strip of 3M SOFR forwards; used to build the short end of the curve (like Eurodollar futures pre-LIBOR).

The modeling consequence: LMM now runs on either (a) OIS-compounded rates with convexity adjustments for the averaging, or (b) Term SOFR forwards with their own basis. Both preserve the lognormal forward-rate framework; the difference is which curve is "the" projection curve and how the basis is modeled. Market practice increasingly uses **dual-curve with convexity-adjusted OIS forwards** for derivatives, and Term SOFR curves for anything requiring a simple forward rate.

### 5.6.1 Convexity adjustment for in-arrears compounding

A swap paying compounded SOFR in arrears over $[T_{i-1},T_i]$ has payment

$$\alpha_i \cdot \frac{1}{\alpha_i}\left(\prod_{j}(1+\alpha_j^{ON} r_j) - 1\right) \approx \alpha_i L_i^{comp},$$

where $L_i^{comp}$ is the realized daily-compounded rate. Its fair value uses the OIS discount curve; the forward compounded rate differs from the OIS simply-compounded forward by a convexity adjustment of order $O(\sigma^2 T)$ — typically a few bp for 3M periods, larger for long-dated. Under Gaussian short-rate models this adjustment is analytic; under LMM it is handled by treating the compounded rate as approximately lognormal with adjusted mean/variance.

## 5.7 Exotic and Path-Dependent Products

LMM's state-vector structure handles path-dependent exotics naturally:

- **Bermudan swaptions**: backward induction on the LMM lattice is impossible (too many state variables); use Longstaff–Schwartz least-squares Monte Carlo or Andersen's (1999) quasi-analytic approximation for the exercise boundary.
- **Callable/putable structures**: each exercise date is a Bermudan decision; LSM or PDE-on-factors methods apply.
- **Range accruals, digital caps, quanto swaps**: direct Monte Carlo on forward rates.
- **CMS (constant-maturity swap) products**: payoff depends on a swap rate at future date—requires the full forward-rate vector; convexity adjustments between swap rates and bond yields are model-dependent (Chapter 07.06).

## 5.8 Worked Examples

**Example 1 (HJM bond price).** Flat curve $f(0,T)=0.04$, Hull–White volatility $\sigma(t,T)=0.01 e^{-0.1(T-t)}$. The bond price $P(t,T)=A e^{-Br_t}$ with $B=(1-e^{-0.1(T-t)})/0.1$; at $t=0$, $P(0,5)=e^{-0.2}=0.8187$ (5y at 4% continuous). A 1y-into-5y zero-coupon bond option under this HJM spec has volatility $\sigma_p = \sigma B(1,5)\sqrt{(1-e^{-0.2})/0.2}$... standard Vasicek-type formula applies because the volatility structure is Markovian.

**Example 2 (LMM caplet).** 3M SOFR forward $L(0)=4.50\%$, strike $K=4.50\%$, $\alpha=0.25$, $P(0,T_i)=0.977$, expiry $T_{i-1}=0.25$, volatility $\sigma=40\%$ (annualized lognormal). $v = 0.40\sqrt{0.25}=0.20$. At-the-money: $d_1 = v/2 = 0.10$, $d_2=-0.10$. $C = N\alpha P [L\Phi(0.10)-K\Phi(-0.10)] = N\times0.25\times0.977\times[0.045(0.5398)-0.045(0.4602)] = N\times0.25\times0.977\times0.045\times0.0797 = N\times0.000875$. For $N=\$100$mm: caplet $\approx \$87{,}500$.

**Example 3 (swaption weights).** 5y annual swap starting in 1y: weights $w_i = \alpha_i P(0,T_{i+1})/A(0)$ with $A(0)=\sum \alpha_i P(0,T_i)$. With flat 4% curve, $P(0,t)=e^{-0.04t}$: $A(0)\approx \sum_{i=1}^5 e^{-0.04(i+1)} = e^{-0.08}+e^{-0.12}+e^{-0.16}+e^{-0.20}+e^{-0.24}=0.9231+0.8869+0.8521+0.8187+0.7866=4.2674$. $w_1 = 0.9231/4.2674=0.216$, etc. Swaption vol $v^2 = \sum_{ij} w_i w_j \rho_{ij} L_i L_j \sigma_i\sigma_j T/(L_{swap}^2)$—with $\rho_{ij}=e^{-\beta|i-j|}$, $\beta\approx0.05$–$0.1$ for USD, intermediate correlations rise and swaption vols exceed caplet-implied vols (the well-known "correlation smile").

**Example 4 (tenor basis).** OIS 1Y rate 4.00%, 3M term SOFR 1Y rate 4.15% → basis $b\approx15$bp (typical 2023–24 USD). A 5y swap projecting 3M SOFR but discounting OIS prices the floating leg higher by ~$15\text{bp}\times\text{annuity}\approx15\times4.3=6.45$ ticks — the basis is real P&L, not noise.

## 5.9 Summary

HJM provides the general no-arbitrage forward-rate framework with the drift pinned by volatility; LMM discretizes it into lognormal market forward rates with a computable drift condition, matching the Black formulas the market uses; Cheyente models restore Markovianity for lattice methods. The multi-curve architecture—OIS discounting plus per-tenor projection curves—handles the credit and liquidity premia that broke single-curve LIBOR pricing, and the post-LIBOR SOFR stack (compounded in-arrears vs. Term SOFR) is handled by the same machinery with convexity adjustments. Chapter 07.06 applies these models to callable bonds, MBS prepayment, and inflation-linked products; Chapter 07.08 covers portfolio-level risk.
