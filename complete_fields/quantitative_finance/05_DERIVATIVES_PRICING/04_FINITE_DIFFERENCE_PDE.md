---
title: Finite-Difference and PDE Methods for Option Pricing
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/04_FINITE_DIFFERENCE_PDE.md
document_type: document
last_reviewed: 2026-11-30
forward_difference_in_space: "$\\partial V/\\partial X \\approx (V_{i+1,j} - V_{i,j})/\\Delta X$ — first-order accurate, unstable for convection-dominated problems."
backward_difference: "$\\partial V/\\partial X \\approx (V_{i,j} - V_{i-1,j})/\\Delta X$ — first-order, more stable but biased."
central_difference: "$\\partial V/\\partial X \\approx (V_{i+1,j} - V_{i-1,j})/(2\\Delta X)$ — second-order accurate but can produce oscillations when the grid Péclet number is large."
---
# Finite-Difference and PDE Methods for Option Pricing

## 4.1 The PDE Framework

Every derivative pricing problem reduces to a partial differential equation — the Feynman–Kac equation associated with the underlying risk-neutral dynamics. For a general diffusion

$$dX_t = \mu(X_t,t)\,dt + \sigma(X_t,t)\,dW_t,$$

the price $V(X,t)$ of a claim with payoff $\phi(X_T)$ satisfies

$$\frac{\partial V}{\partial t} + \mu(X,t)\frac{\partial V}{\partial X} + \frac{1}{2}\sigma^2(X,t)\frac{\partial^2 V}{\partial X^2} - r(t)V = 0,$$

with terminal condition $V(X,T) = \phi(X)$. For Black-Scholes, $X = S$, $\mu = (r-q)S$, $\sigma = \sigma S$, recovering

$$\frac{\partial V}{\partial t} + (r-q)S\frac{\partial V}{\partial S} + \frac{1}{2}\sigma^2S^2\frac{\partial^2 V}{\partial S^2} - rV = 0.$$

Finite-difference methods discretize this PDE on a grid in $(X,t)$ and solve it backward from maturity. They are the workhorse of derivatives pricing: they handle American exercise (just take the max at each time step), path dependence (add state variables), early exercise boundaries (free-boundary problems), and complex payoffs, all within a single framework. The cost is the curse of dimensionality — a $d$-dimensional problem needs $O(n^d)$ grid points — which limits pure PDE methods to roughly 3–4 dimensions.

## 4.2 Discretization

### 4.2.1 Grid and notation

Choose a spatial grid $X_i = X_{\min} + i\,\Delta X$ for $i = 0, \ldots, N_X$ and a temporal grid $t_j = j\,\Delta t$ for $j = 0, \ldots, N_t$, with $\Delta t = T/N_t$. Write $V_{i,j} \approx V(X_i, t_j)$. The PDE is solved backward: start from the terminal payoff $V_{i,N_t} = \phi(X_i)$ and compute $V_{i,j}$ for $j = N_t-1, \ldots, 0$.

The spatial derivatives are approximated by finite differences. The three canonical schemes are:

**Forward difference (in space):** $\partial V/\partial X \approx (V_{i+1,j} - V_{i,j})/\Delta X$ — first-order accurate, unstable for convection-dominated problems.

**Backward difference:** $\partial V/\partial X \approx (V_{i,j} - V_{i-1,j})/\Delta X$ — first-order, more stable but biased.

**Central difference:** $\partial V/\partial X \approx (V_{i+1,j} - V_{i-1,j})/(2\Delta X)$ — second-order accurate but can produce oscillations when the grid Péclet number is large.

For the second derivative, the standard central difference is

$$\frac{\partial^2 V}{\partial X^2} \approx \frac{V_{i+1,j} - 2V_{i,j} + V_{i-1,j}}{(\Delta X)^2},$$

which is second-order accurate and unconditionally stable for diffusion terms.

### 4.2.2 The theta-scheme (weighted scheme)

The time derivative is approximated by a weighted combination of forward and backward differences:

$$\frac{\partial V}{\partial t} \approx \frac{V_{i,j+1} - V_{i,j}}{\Delta t}.$$

Wait — since we solve backward in time, define $\tau = T - t$ as time-to-maturity and solve forward in $\tau$. The PDE becomes

$$\frac{\partial V}{\partial \tau} = \mathcal{L}V - rV,$$

where $\mathcal{L}$ is the spatial operator. Discretizing in $\tau$ with a weight $\theta \in [0,1]$:

$$\frac{V_{i,j+1} - V_{i,j}}{\Delta \tau} = \theta\,\mathcal{L}V_{j+1} + (1-\theta)\,\mathcal{L}V_j - r(\theta V_{j+1} + (1-\theta)V_j).$$

The three canonical choices:

- **$\theta = 0$ (explicit):** $V_j$ depends only on $V_{j+1}$ — wait, direction. With $\tau$ increasing forward, explicit means $V_{j+1}$ computed from $V_j$ using only known values: $V_{i,j+1} = V_{i,j} + \Delta\tau\,\mathcal{L}V_j$. Simple but **conditionally stable**: requires $\Delta \tau \le (\Delta X)^2/(2\sigma^2)$ (the CFL condition). For equity options with $\sigma \sim 0.2$ and $\Delta X \sim 1$, this forces $\Delta \tau \lesssim 12.5$ years$^{-1}$... in practice $\Delta t \lesssim 0.001$–$0.01$, making explicit schemes too slow for production.

- **$\theta = 1$ (implicit / backward Euler):** $V_{j+1}$ appears on both sides; solve a tridiagonal linear system at each time step. **Unconditionally stable** but only first-order accurate in time, which introduces numerical diffusion (smearing) that can distort the exercise boundary and Greeks.

- **$\theta = \tfrac12$ (Crank–Nicolson):** second-order accurate in both space and time, unconditionally stable. The standard choice for equity options. However, CN can produce non-physical oscillations near discontinuities (e.g., digital payoffs or the payoff kink at $S=K$) because it is not monotone. The fix is **Rannacher smoothing**: take a few implicit ($\theta=1$) half-steps at the start to damp the high-frequency oscillations, then switch to CN.

### 4.2.3 Boundary conditions

The PDE is posed on a truncated domain $[X_{\min}, X_{\max}] \times [0,T]$. Boundary conditions depend on the option type:

**Call option, $S \to \infty$:** $V \approx S e^{-q(T-t)} - K e^{-r(T-t)}$ (the option behaves like the stock minus discounted strike). More precisely, $\partial^2 V/\partial S^2 \to 0$, so one can impose $V_{SS} = 0$ at the upper boundary, giving a linearity condition.

**Call option, $S \to 0$:** $V \to 0$ (the call is worthless if the stock is zero).

**Put option, $S \to \infty$:** $V \to 0$.

**Put option, $S \to 0$:** $V \approx K e^{-r(T-t)}$ (the put is worth the discounted strike).

For American options, the same boundary conditions apply but the early-exercise constraint $V \ge \phi(S)$ is enforced at every interior node at every time step.

**Worked example — grid setup.** For a 1-year European call with $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.20$, $q = 0$: choose $S \in [0, 200]$ (or log-space $[\ln 20, \ln 400]$), $N_S = 200$ spatial points ($\Delta S = 1$), $N_t = 200$ time steps ($\Delta t = 0.005$). Crank–Nicolson with Rannacher smoothing (4 implicit half-steps) converges to the BS price $C = 10.45$ within $\$0.001$–$\$0.01$. The grid must be fine enough near $S = K$ to resolve the payoff kink; a common trick is a **non-uniform grid** concentrated around the strike and around $S_0$.

## 4.3 The Black-Scholes PDE in Log-Moneyness

A crucial simplification is to transform to log-moneyness $x = \ln(S/K)$ and time-to-maturity $\tau = T - t$. The BS PDE becomes

$$\frac{\partial V}{\partial \tau} = \frac{1}{2}\sigma^2\frac{\partial^2 V}{\partial x^2} + \left(r - q - \frac{1}{2}\sigma^2\right)\frac{\partial V}{\partial x} - rV,$$

with terminal condition $V(x,0) = K\max(e^x - 1, 0)$ for a call. This form has constant coefficients — no $S$-dependent drift or diffusion — which makes the finite-difference discretization cleaner and the stability analysis simpler. The domain is $x \in [\ln(S_{\min}/K), \ln(S_{\max}/K)]$, typically $[-4\sigma\sqrt{T}, +4\sigma\sqrt{T}]$ or wider. Most production pricers work in this coordinate system.

## 4.4 American Options: The Free-Boundary Problem

American options introduce an early-exercise constraint that turns the PDE into a **free-boundary problem**. The option price $V(S,t)$ must satisfy

$$V(S,t) \ge \phi(S) \quad \text{for all } S, t,$$

with equality (exercise) in the exercise region and strict inequality (continuation) in the continuation region. The boundary between them, $S^*(t)$ for a put or $S^*(t)$ for a call, is unknown and must be determined as part of the solution.

The finite-difference solution handles this naturally: at each time step, after computing the continuation value $V^{cont}$ from the PDE, set

$$V_{i,j} = \max(V^{cont}_{i,j},\; \phi(S_i)).$$

This is the **penalty method** or **explicit constraint enforcement** — it is stable and converges to the true American price as $\Delta t, \Delta S \to 0$. The exercise boundary is located where $V = \phi$; its accuracy is limited by the grid spacing, typically $O(\Delta S)$.

For a more accurate boundary, one can use the **front-tracking** or **boundary-fitted** method, which explicitly tracks $S^*(t)$ and applies the **smooth-pasting condition** $\partial V/\partial S = \phi'(S)$ at the boundary. This is more accurate but more complex; it is rarely used in production because the simple max-constraint method is fast and accurate enough for most purposes.

**Worked example — American put, PDE vs. tree.** For $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.20$, $T = 1$, $q = 0$: the European put (BS) is $P = 5.57$ (from §2.2.3). The American put on a fine PDE grid ($N_S = 400$, $N_t = 400$, CN + Rannacher) prices at approximately $P_{Am} \approx 6.1$–$6.3$ — the early-exercise premium is roughly $\$0.5$–$0.7$. A binomial tree with $N = 500$ gives a similar value but with oscillations; the PDE is smoother. The exercise boundary at $t = 0$ is around $S^* \approx 78$–$82$ — the put should be exercised only when the stock falls well below strike.

## 4.5 Path-Dependent Options: Adding State Variables

Path-dependent options require augmenting the state space. The PDE becomes multi-dimensional.

### 4.5.1 Asian options

An arithmetic Asian call pays $\max(\bar{S}_T - K, 0)$ where $\bar{S}_T = \frac{1}{T}\int_0^T S_t\,dt$ (continuous) or $\bar{S}_T = \frac{1}{n}\sum_{i=1}^n S_{t_i}$ (discrete). The running average $A_t = \int_0^t S_u\,du$ is an additional state variable, giving a 2D PDE in $(S, A)$:

$$\frac{\partial V}{\partial t} + (r-q)S\frac{\partial V}{\partial S} + S\frac{\partial V}{\partial A} + \frac{1}{2}\sigma^2S^2\frac{\partial^2 V}{\partial S^2} - rV = 0,$$

with terminal condition $V(S,A,T) = \max(A/T - K, 0)$ (for continuous averaging; for discrete, adjust at fixing dates). The $A$-derivative term has no diffusion (the average evolves deterministically given $S$), making the PDE degenerate in the $A$ direction — but it is still solvable with upwinding or a coordinate transformation.

A common simplification is the **geometric Asian** (Kemna–Vorst), where the average is geometric and the problem reduces to a 1D BS-like formula. For arithmetic Asians, the **Turnbull–Wakeman** or **Levy** approximation matches the first two moments of the average and uses a BS formula with adjusted forward and vol.

### 4.5.2 Barrier options

A barrier option knocks out (or in) if $S_t$ crosses a barrier $H$. The PDE is the same as vanilla but with an additional boundary condition at $S = H$: for a knockout, $V(H,t) = 0$; for a knock-in, $V(H,t) = $ the value of the surviving option. For **continuous monitoring**, this is exact. For **discrete monitoring** (e.g., daily), the barrier condition is applied only at monitoring dates, which requires a time-dependent boundary — still tractable on a grid but more complex.

**Worked example — down-and-out call.** $S_0 = 100$, $K = 100$, $H = 90$, $r = 0.05$, $\sigma = 0.20$, $T = 1$, continuous monitoring. The PDE with $V(90, t) = 0$ and $V(200, t) = S - Ke^{-r(T-t)}$ at the upper boundary gives a price of approximately $C_{DO} \approx 8.5$–$9.0$, versus $C_{BS} = 10.45$ — the barrier knocks out roughly 15–20% of the time, reducing value by ~$1.5$–$2$. The up-and-out call with $H = 110$ prices at ~$7.0$–$7.5$.

### 4.5.3 Lookback options

A floating-strike lookback call pays $S_T - \min_{t \le T} S_t$; a fixed-strike lookback pays $\max(\max_{t \le T} S_t - K, 0)$. The running minimum $m_t = \min_{s \le t} S_s$ is a state variable. The PDE in $(S, m)$ is 2D, but because $m$ only decreases, the domain is triangular ($m \le S$). Goldman–Sosin–Gatto (1979) derived closed-form solutions for lookbacks under BS; the PDE approach is a cross-check and handles discrete monitoring and dividends more easily.

## 4.6 Multi-Dimensional PDEs

For options on two or more assets, the PDE becomes multi-dimensional. A 2-asset option on $(S_1, S_2)$ with correlation $\rho$ satisfies

$$\frac{\partial V}{\partial t} + \sum_{i=1}^2 (r-q_i)S_i\frac{\partial V}{\partial S_i} + \frac{1}{2}\sum_{i,j}\rho_{ij}\sigma_i\sigma_j S_i S_j \frac{\partial^2 V}{\partial S_i \partial S_j} - rV = 0.$$

The cross-derivative term $\partial^2 V/\partial S_1 \partial S_2$ couples the dimensions. Discretizing on a 2D grid with $N_1 \times N_2$ points and $N_t$ time steps costs $O(N_1 N_2 N_t)$ per step — feasible for $N_1 = N_2 = 100$, $N_t = 200$ (2 million points, ~seconds on modern hardware) but intractable for 3+ assets. For higher dimensions, **ADI (Alternating Direction Implicit)** schemes decompose the multi-dimensional operator into a sequence of 1D implicit solves, reducing cost to $O(N_1 N_2 N_t)$ with better stability — the standard approach for 2–3 asset problems.

For basket options on many assets, the dimensionality curse is severe. Approximations include: (1) **moment matching** — approximate the basket as lognormal with matched mean and variance (Curran, Turnbull–Wakeman); (2) **conditioning** — condition on one asset and integrate analytically over the rest (Iain Curran's method); (3) **Monte Carlo** — the practical choice for large baskets.

## 4.7 Stability and Convergence

### 4.7.1 Stability

The explicit scheme is conditionally stable: $\Delta \tau \le (\Delta X)^2/(2\sigma^2_{max})$. The implicit and Crank–Nicolson schemes are unconditionally stable — any $\Delta \tau, \Delta X$ gives a bounded solution. However, "stable" does not mean "accurate": large $\Delta \tau$ with CN can produce oscillations near discontinuities.

### 4.7.2 Convergence

Crank–Nicolson is second-order in both space and time: error $\sim C_1(\Delta X)^2 + C_2(\Delta \tau)^2$. In practice, the spatial error dominates for smooth payoffs; for payoffs with kinks (vanilla calls/puts) or discontinuities (digitals), the convergence is slower unless Rannacher smoothing is used. The **Vega–Gamma** or **Greeks** computed from the PDE inherit the same order of accuracy.

### 4.7.3 Numerical Greeks

Once $V(S,t)$ is computed on the grid, Greeks are obtained by finite differences of the grid values:

- **Delta:** $\partial V/\partial S \approx (V_{i+1,j} - V_{i-1,j})/(2\Delta S)$ — central difference, second-order.
- **Gamma:** $\partial^2 V/\partial S^2 \approx (V_{i+1,j} - 2V_{i,j} + V_{i-1,j})/(\Delta S)^2$.
- **Theta:** $\partial V/\partial t \approx (V_{i,j+1} - V_{i,j-1})/(2\Delta t)$ — but since we solve backward, use $\partial V/\partial \tau$ and negate.
- **Vega:** bump $\sigma$ by $\pm\Delta\sigma$, reprice, and take the difference — this requires two extra PDE solves per Greek, which is expensive but accurate. Alternatively, solve the **Greek PDEs** directly (differentiate the pricing PDE with respect to the parameter) — this is the "forward sensitivity" approach and is more efficient for multiple Greeks.

## 4.8 Transform Methods: Fourier and Cosine

For European options with path-independent payoffs, **Fourier methods** are often faster and more accurate than finite differences. The Carr–Madan formula expresses the call price as an inverse Fourier transform of the characteristic function of $\ln S_T$:

$$C(K) = \frac{e^{-\alpha \ln K}}{\pi}\int_0^\infty e^{-iu\ln K}\,\psi(u)\,du,$$

where $\psi(u) = \frac{e^{-rT}\varphi(u - i(\alpha+1))}{\alpha^2 + \alpha - u^2 + i(2\alpha+1)u}$ and $\varphi$ is the characteristic function of $\ln S_T$. For models with known characteristic functions (BS, Heston, VG, NIG), this gives prices for **all strikes simultaneously** in one FFT — extremely efficient for building a volatility surface.

The **COS method** (Fang & Oosterlee) expands the density in a cosine series and prices options by summing coefficients — even faster than FFT for a moderate number of strikes and very accurate for smooth densities. Both methods are covered in detail in the numerical-methods division; here we note they are the preferred choice for European options under stochastic-volatility or jump models where the PDE would require a 2D or 3D grid.

## 4.9 Practical Considerations

### 4.9.1 Grid design

- **Non-uniform grids** concentrate points near the strike, the spot, and the barriers. A common choice is a hyperbolic-sine (sinh) transformation of a uniform grid.
- **Log-space grids** ($x = \ln S$) give uniform relative spacing and handle the wide range of stock prices better than linear grids.
- **Time stepping** should be finer near maturity (where the payoff kink is sharpest) and near exercise dates (for Bermudans).

### 4.9.2 Early exercise and dividends

For American calls on dividend-paying stocks, the exercise boundary jumps at ex-dividend dates. The PDE handles this by adjusting the boundary condition at each dividend date: just before the ex-date, compare the continuation value with $S - D$ (the stock drops by $D$); just after, the stock is $S - D$ and the option value is continuous. This is the **escrowed dividend** model and is standard in production pricers.

### 4.9.3 Convergence testing

A robust pricer must demonstrate convergence: double the grid in each dimension and verify the price changes by less than a tolerance (e.g., $\$0.001$ for equity options). For American options, also verify the exercise boundary stabilizes. Greeks should be computed by bump-and-revalue (reprice with $S \pm \Delta S$) rather than by differentiating the grid, to avoid grid artifacts.

## 4.10 Summary

Finite-difference methods discretize the pricing PDE on a grid and solve it backward in time. Crank–Nicolson with Rannacher smoothing is the standard for equity options; implicit schemes are used for stability in stiff problems (e.g., high rates, mean reversion). American options are handled by enforcing the early-exercise constraint at each step; path dependence requires adding state variables (running average, running min/max, barrier flag). Multi-asset problems use ADI schemes or Monte Carlo. Fourier and COS methods offer an alternative for European options under models with known characteristic functions. The choice of method depends on dimensionality, path dependence, early exercise, and the required accuracy — and every production pricer is, at its core, a carefully engineered finite-difference or Monte Carlo scheme wrapped in a model.

## 4.11 ADI Schemes for Multi-Dimensional Problems

For multi-asset options (2–3 underlyings), the PDE is multi-dimensional and the standard implicit scheme requires solving a large sparse linear system at each time step. The **Alternating Direction Implicit (ADI)** scheme decomposes the multi-dimensional operator into a sequence of 1D implicit solves, reducing the cost from $O(N^d)$ to $O(d \cdot N)$ per time step.

For a 2D problem with operator $\mathcal{L} = \mathcal{L}_1 + \mathcal{L}_2 + \mathcal{L}_{12}$ (where $\mathcal{L}_1, \mathcal{L}_2$ are the 1D operators and $\mathcal{L}_{12}$ is the cross-derivative), the ADI scheme is

$$(I - \theta \Delta t \mathcal{L}_1)(I - \theta \Delta t \mathcal{L}_2)V^{n+1} = (I + (1-\theta)\Delta t \mathcal{L}_1)(I + (1-\theta)\Delta t \mathcal{L}_2)V^n + \Delta t \mathcal{L}_{12}V^{n+1/2},$$

where $V^{n+1/2}$ is an intermediate value. The cross-derivative term is treated explicitly (it couples the dimensions) — this introduces a small error but maintains stability. The ADI scheme is unconditionally stable for $\theta \ge 0.5$ and second-order accurate for $\theta = 0.5$ (Crank–Nicolson ADI).

For 3D problems (e.g., spread options on 3 assets), the ADI scheme extends naturally — decompose into three 1D solves. For higher dimensions, the curse of dimensionality makes PDE infeasible — Monte Carlo or sparse grids are preferred.

## 4.12 Operator Splitting and Strang Splitting

Operator splitting decomposes a complex operator into simpler sub-operators that can be solved separately. The **Strang splitting** (Strang, 1968) is a second-order accurate splitting:

$$e^{(A+B)\Delta t} \approx e^{A\Delta t/2} e^{B\Delta t} e^{A\Delta t/2},$$

where $A$ and $B$ are the sub-operators. For a PDE with convection and diffusion terms, Strang splitting alternates between solving the convection (advection) and diffusion (heat equation) — each is a 1D problem solvable by fast methods.

Strang splitting is used for:

- **Stochastic volatility:** split the Heston PDE into the $S$-direction and $v$-direction — each is a 1D problem.
- **Jump-diffusion:** split the diffusion and jump operators — the diffusion is a PDE, the jump is an integral operator.
- **Multi-asset:** split the multi-dimensional operator into 1D operators — reduces to ADI.

The splitting error is $O(\Delta t^2)$ for Strang splitting — second-order accurate but with a larger constant than Crank–Nicolson. For stiff problems (large convection or diffusion), Strang splitting can be more stable than the unsplit scheme.

## 4.13 Sparse Grid Methods

Sparse grids (Smolyak, 1963) reduce the curse of dimensionality for high-dimensional integration and PDE problems. Instead of a full tensor grid with $O(N^d)$ points, a sparse grid uses $O(N \log^{d-1} N)$ points — exponentially fewer for high $d$.

For option pricing, sparse grids are used for:

- **High-dimensional integration:** computing expectations over many dimensions (e.g., basket options on 10+ assets).
- **PDE in high dimensions:** solving the pricing PDE on a sparse grid — feasible for ~5–10 dimensions.
- **Interpolation:** interpolating the pricing function on a sparse grid — more accurate than Monte Carlo for smooth functions.

The sparse grid construction uses hierarchical basis functions — the grid is the union of tensor grids of increasing resolution in different directions. The sparse grid interpolant is exact for polynomials of degree $\le$ the level, and the error decreases exponentially for smooth functions.

## 4.14 Boundary Conditions for Different Option Types

The boundary conditions depend on the option type and the domain truncation:

**European call, $S \to \infty$:** $V \approx S e^{-q(T-t)} - Ke^{-r(T-t)}$ — the option behaves like the stock minus discounted strike. In practice, impose $V_{SS} = 0$ at the upper boundary (linearity condition) or $V = S e^{-q(T-t)} - Ke^{-r(T-t)}$.

**European call, $S \to 0$:** $V \to 0$ — the call is worthless if the stock is zero.

**European put, $S \to \infty$:** $V \to 0$ — the put is worthless if the stock is very high.

**European put, $S \to 0$:** $V \approx Ke^{-r(T-t)}$ — the put is worth the discounted strike.

**American put, $S \to \infty$:** $V \to 0$ — same as European.

**American put, $S \to 0$:** $V = K - S$ — immediate exercise is optimal.

**Barrier option, $S = H$:** $V = 0$ for knockout, $V = $ surviving value for knock-in.

**Asian option, $A \to \infty$:** $V \approx A/T - Ke^{-r(T-t)}$ for a call — the average dominates.

**Lookback option, $S = m$ (running min):** $V = $ payoff when the minimum is updated — the boundary is the diagonal $S = m$.

## 4.15 Convergence Analysis: Lax Equivalence and Error Estimation

The Lax equivalence theorem states that a consistent and stable scheme converges to the true solution. For finite differences:

- **Consistency:** the truncation error (the difference between the PDE and the discrete scheme) must go to zero as $\Delta t, \Delta x \to 0$. For Crank–Nicolson, the truncation error is $O(\Delta t^2 + \Delta x^2)$.
- **Stability:** the scheme must not amplify errors — the amplification factor must be $\le 1$. Crank–Nicolson is unconditionally stable; explicit is conditionally stable.
- **Convergence:** consistency + stability → convergence (Lax equivalence).

The **error estimate** for Crank–Nicolson is

$$\|V_{numerical} - V_{exact}\| \le C(\Delta t^2 + \Delta x^2),$$

where $C$ depends on the solution's derivatives. For payoffs with kinks (vanilla options), the convergence is slower unless Rannacher smoothing is used — the kink introduces high-frequency components that the scheme must resolve.

**Richardson extrapolation** combines solutions from two grid sizes to cancel the leading error term:

$$V_{extrapolated} = \frac{4V_{fine} - V_{coarse}}{3},$$

for a second-order scheme. This improves the convergence to $O(\Delta t^4 + \Delta x^4)$ for smooth problems.

## 4.16 PDE Methods for Stochastic Volatility

For stochastic volatility models (Heston, SABR), the pricing PDE is 2D in $(S, v)$:

$$\frac{\partial V}{\partial t} + (r-q)S\frac{\partial V}{\partial S} + \kappa(\bar v - v)\frac{\partial V}{\partial v} + \frac{1}{2}\sigma^2S^2\frac{\partial^2 V}{\partial S^2} + \rho\sigma S \xi\sqrt{v}\frac{\partial^2 V}{\partial S \partial v} + \frac{1}{2}\xi^2 v\frac{\partial^2 V}{\partial v^2} - rV = 0,$$

where $\sigma$ is the vol-of-vol, $\xi$ is the vol-of-vol coefficient, and $\rho$ is the correlation between $S$ and $v$. The cross-derivative term couples the dimensions — the ADI scheme handles this efficiently.

The boundary conditions are:

- **$S \to 0$:** $V \to 0$ for calls, $V \to Ke^{-r(T-t)}$ for puts.
- **$S \to \infty$:** $V \approx S e^{-q(T-t)} - Ke^{-r(T-t)}$ for calls, $V \to 0$ for puts.
- **$v \to 0$:** the variance process hits zero — the PDE degenerates (no diffusion in $v$); use one-sided differences.
- **$v \to \infty$:** the variance is very high — the option value approaches the intrinsic value; use $V \approx$ payoff.

The Heston PDE is solved on a 2D grid — typically $100 \times 50$ points in $(S, v)$ — with ADI or operator splitting. The calibration to the implied vol surface is done by adjusting the Heston parameters ($\kappa, \bar v, \sigma, \rho$) to match market vols.

## 4.17 PDE Methods for Jump-Diffusion

For jump-diffusion models (Merton, Kou), the pricing PDE includes an integral term for the jumps:

$$\frac{\partial V}{\partial t} + (r-q)S\frac{\partial V}{\partial S} + \frac{1}{2}\sigma^2S^2\frac{\partial^2 V}{\partial S^2} - rV + \lambda \int_{-\infty}^{\infty} [V(Se^y, t) - V(S,t)] f_Y(y) dy = 0,$$

where $\lambda$ is the jump intensity, $f_Y$ is the jump size distribution, and the integral term accounts for the jumps. The integral term makes the PDE non-local — the value at $(S,t)$ depends on values at $(Se^y, t)$ for all $y$.

The integral term is discretized by quadrature — typically a Fourier transform or a finite sum over jump sizes. The resulting scheme is implicit in the diffusion part and explicit in the jump part — a **IMEX (implicit-explicit)** scheme. The jump term is treated explicitly for stability; the diffusion term is treated implicitly for accuracy.

## 4.18 PDE Methods for Interest Rates

For interest-rate derivatives, the pricing PDE is in the short rate $r$ (Hull–White, CIR) or the forward rate (HJM):

$$\frac{\partial V}{\partial t} + \kappa(\theta - r)\frac{\partial V}{\partial r} + \frac{1}{2}\sigma^2\frac{\partial^2 V}{\partial r^2} - rV = 0,$$

for the Hull–White model. The boundary conditions are:

- **$r \to -\infty$:** the short rate is very low — the bond price approaches par; the option value approaches the payoff.
- **$r \to +\infty$:** the short rate is very high — the bond price approaches zero; the option value approaches zero.
- **$t \to T$:** the option expires — the value approaches the payoff.

The short-rate PDE is solved on a 1D grid in $r$ — typically $100$–$200$ points — with Crank–Nicolson or implicit schemes. For Bermudan options (callable bonds, swaptions), the early-exercise constraint is applied at exercise dates.

For multi-factor rate models (2-factor Hull–White, LMM), the PDE is multi-dimensional — ADI or Monte Carlo is used.

**References:** Wilmott, Howison & Dewynne (1995), *The Mathematics of Financial Derivatives*; Forsyth & Vetzal (2002), "Quadratic convergence for valuing American options using a penalty method"; Crank & Nicolson (1947); Rannacher (1984); Hull (2023), Ch. 21; Shreve (2004), Ch. 6; Glasserman (2004), Ch. 8; Fang & Oosterlee (2008), "A novel pricing method for European options based on Fourier-cosine series expansions."
