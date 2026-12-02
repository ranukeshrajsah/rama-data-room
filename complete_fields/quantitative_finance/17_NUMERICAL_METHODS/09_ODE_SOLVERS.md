---
title: "09 — Ordinary Differential Equations: IVP Solvers"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/09_ODE_SOLVERS.md
document_type: document
last_reviewed: 2026-11-30
---
# 09 — Ordinary Differential Equations: IVP Solvers

## 9.1 Problem formulation

An **initial value problem** (IVP) for an ODE system seeks $y(t) \in \mathbb{R}^n$ satisfying

$$
\frac{dy}{dt} = f(t, y), \qquad y(t_0) = y_0, \quad t \in [t_0, T].
$$

In finance, IVPs arise in: calibration of term structures (integrating forward curves), bond pricing via PDE reduction to ODEs (when coefficients are time-homogeneous), credit migration (Kolmogorov forward equations), stochastic volatility transforms (Riccati equations for affine models), and reduced-form intensity models.

**Stiffness** is the central issue: an ODE system is stiff when it contains fast-decaying modes that are stable but require tiny explicit steps for stability, while the solution of interest evolves slowly. Stiffness is common in finance: mean-reverting processes (OU, CIR), fast factor models, and multi-scale volatility.

## 9.2 Explicit Runge–Kutta methods

### 9.2.1 Euler's method

$$
y_{n+1} = y_n + h f(t_n, y_n).
$$

First-order ($O(h)$), conditionally stable. For $y' = \lambda y$, stability requires $|1 + h\lambda| \le 1$, i.e., $h \le 2/|\lambda|$ for $\lambda < 0$ — the step size is limited by the *fastest* mode, not the solution's timescale. Euler is the conceptual building block; never use it for stiff problems or high accuracy.

### 9.2.2 Runge–Kutta framework

An $s$-stage RK method computes

$$
k_i = f\left(t_n + c_i h,\; y_n + h\sum_{j=1}^{s} a_{ij} k_j\right), \qquad
y_{n+1} = y_n + h\sum_{i=1}^{s} b_i k_i,
$$

with coefficients $(a_{ij}, b_i, c_i)$ satisfying order conditions. Explicit RK has $a_{ij} = 0$ for $j \ge i$ (lower triangular); implicit RK solves a coupled nonlinear system per step.

### 9.2.3 Classical RK4

The workhorse explicit method:

$$
\begin{aligned}
k_1 &= f(t_n, y_n), & k_2 &= f(t_n + \tfrac{h}{2}, y_n + \tfrac{h}{2}k_1), \\
k_3 &= f(t_n + \tfrac{h}{2}, y_n + \tfrac{h}{2}k_2), & k_4 &= f(t_n + h, y_n + h k_3), \\
y_{n+1} &= y_n + \frac{h}{6}(k_1 + 2k_2 + 2k_3 + k_4).
$$

Fourth-order ($O(h^4)$), four function evaluations per step, excellent stability region. For non-stiff problems requiring moderate accuracy, RK4 is the default choice — `scipy.integrate.solve_ivp(method='RK45')` uses Dormand–Prince 5(4) (RK45) which is RK4's 5th-order cousin with embedded error estimation.

### 9.2.4 Dormand–Prince and Fehlberg methods

**Embedded RK pairs** compute two solutions of different orders from the same stages, providing a free error estimate for adaptive step-size control. Dormand–Prince 5(4) (RK45) is the most widely used; Fehlberg's RKF45 is similar. The error estimate $\|y_{n+1}^{(5)} - y_{n+1}^{(4)}\|$ drives step-size adaptation: $h_{new} = h \cdot \min(5, \max(0.2, 0.9 \cdot (\text{tol}/\text{err})^{1/5}))$.

### 9.2.5 Stability regions

For $y' = \lambda y$, RK methods have stability regions in the complex $h\lambda$ plane. RK4 is stable for $|h\lambda| \le 2.78$ along the negative real axis; Euler only $|h\lambda| \le 2$. For oscillatory problems ($\lambda = i\omega$), RK4's imaginary-axis stability limit is $|h\omega| \le 2\sqrt{2} \approx 2.83$. These limits dictate step sizes for explicit methods on stiff problems — often prohibitively small.

## 9.3 Multistep methods

### 9.3.1 Adams–Bashforth (explicit)

Uses past function values to extrapolate:

$$
y_{n+1} = y_n + h\sum_{j=0}^{k-1} b_j f_{n-j},
$$

where $b_j$ are chosen for order $k$. Adams–Bashforth 4 (AB4) is common: one new function evaluation per step (vs. four for RK4) — more efficient for smooth problems where function evaluations dominate. Less stable than RK; needs small steps for stiff problems.

### 9.3.2 Adams–Moulton (implicit)

Includes $f_{n+1}$ in the formula — implicit, requiring solution of a nonlinear equation per step (usually by fixed-point iteration since $f_{n+1}$ depends on $y_{n+1}$). Adams–Moulton methods are more stable and more accurate than Adams–Bashforth of the same order; **predictor–corrector** pairs (ABM) use AB to predict and AM to correct — efficient and accurate.

### 9.3.3 Backward differentiation formulas (BDF)

BDF methods approximate $y'(t_{n+1})$ by a backward difference:

$$
\sum_{j=0}^{k} \alpha_j y_{n+1-j} = h f(t_{n+1}, y_{n+1}),
$$

solved implicitly for $y_{n+1}$. BDF1 = backward Euler (unconditionally stable, first-order); BDF2 is second-order and A-stable; BDF3–BDF6 are increasingly stiffly stable but not A-stable. **BDF is the method of choice for stiff problems** — `scipy.integrate.solve_ivp(method='BDF')` and `LSODA` (which auto-switches between Adams and BDF) implement this.

## 9.4 Stiff solvers

### 9.4.1 Implicit Runge–Kutta (Radau, Lobatto)

Fully implicit RK methods (Radau IIA, Lobatto IIIC) are A-stable or L-stable — unconditionally stable for linear problems, handling stiff decay modes without step-size restriction. Radau IIA (5th-order, 3 stages) is `scipy`'s `Radau` method — excellent for very stiff problems but requires solving a coupled $3n$-dimensional nonlinear system per step (expensive for large $n$).

### 9.4.2 Rosenbrock methods

Rosenbrock methods linearize the implicit system: replace the Jacobian $\partial f/\partial y$ by its value at $t_n$, turning the implicit solve into a sequence of linear solves with the same matrix $I - h\gamma J$. **ROS3P**, **Rodas**, and **GRK4A** are popular Rosenbrock schemes — they handle stiffness with only linear algebra per step, no Newton iteration. `scipy`'s `LSODA` uses BDF for stiff; `SUNDIALS CVODE` offers BDF and Adams with Newton solves.

### 9.4.3 Exponential integrators

For problems of the form $y' = Ly + N(y)$ where $L$ is linear (stiff) and $N$ is nonlinear (nonstiff), **exponential integrators** compute the linear part exactly:

$$
y(t+h) = e^{hL}y(t) + \int_0^h e^{(h-\tau)L}N(y(t+\tau))d\tau \approx e^{hL}y(t) + h\varphi_1(hL)N(y(t)),
$$

where $\varphi_1(z) = (e^z - 1)/z$. Exponential Euler, exponential Rosenbrock, and exponential Runge–Kutta methods handle stiff linear parts with large steps — ideal for mean-reverting processes and linear-quadratic control problems.

## 9.5 Adaptive step-size control

All modern solvers use embedded error estimates or step-doubling to adapt $h$:

- **Step-doubling:** compute $y_{n+1}$ with one step $h$ and two steps $h/2$; the difference estimates the error. Costs 3x the base method but simple and reliable.
- **Embedded pairs:** RK45, RK78, BDF with embedded lower-order — free error estimate.
- **PI controllers:** proportional-integral step-size controllers smooth step-size changes and reduce rejected steps.

**Tolerance specification:** absolute tolerance `atol` and relative tolerance `rtol` define the acceptable local error: $\text{err} \le \text{atol} + \text{rtol} \cdot |y|$. For financial ODEs, `rtol = 10^{-8}` to `10^{-10}` is typical for pricing accuracy.

## 9.6 Worked examples in finance

### 9.6.1 Riccati equation in affine term structure models

In the Hull–White / GSR affine framework, bond prices are $P(t,T) = e^{A(t,T) - B(t,T)r_t}$ where $B$ satisfies the Riccati ODE

$$
\frac{dB}{d\tau} = 1 - \kappa B - \frac{\sigma^2}{2}B^2, \quad B(0) = 0,
$$

with $\tau = T - t$. This is a scalar Riccati equation — solvable in closed form for Hull–White, but for multi-factor Gaussian models the system is coupled and stiff when $\kappa$ is large. RK4 with $h = 0.01$ gives machine precision; BDF handles the stiff case.

### 9.6.2 Credit migration ODE

In a reduced-form credit model, default probabilities evolve via the Kolmogorov forward equation:

$$
\frac{d\pi(t)}{dt} = Q^T \pi(t),
$$

where $\pi$ is the vector of state probabilities and $Q$ is the generator matrix. $Q$ has eigenvalues with large negative real parts (fast transitions) — stiff. BDF or implicit RK handles this; explicit RK requires $h \le 2/|\lambda_{max}|$ which can be prohibitively small for realistic transition intensities.

### 9.6.3 ODE reduction of PDEs

For time-homogeneous PDEs $\partial_t V = \mathcal{L}V$ (Black–Scholes without time-dependent coefficients), separation of variables reduces the PDE to an ODE eigenvalue problem — the basis of COS method (file 10) and characteristic-function methods (file 16).

## 9.7 Software ecosystem

- **Python:** `scipy.integrate.solve_ivp` (RK45, RK23, DOP853, Radau, BDF, LSODA); `assimulo` (SUNDIALS interface); `sundials` Python bindings.
- **MATLAB:** `ode45` (Dormand–Prince), `ode15s` (stiff, BDF/NDF), `ode23s` (stiff, Rosenbrock), `ode113` (Adams variable order).
- **C/C++:** SUNDIALS (CVODE for stiff/nonstiff ODEs, IDA for DAEs), OrdinaryDiffEq.jl (Julia), Boost.Odeint.
- **Finance-specific:** QuantLib's `FiniteDifferenceModel` uses custom time-stepping; FINCAD and Numerix use implicit schemes for stability.

## 9.8 References

- Hairer, E., Nørsett, S. P. & Wanner, G. (1993). *Solving Ordinary Differential Equations I: Nonstiff Problems*, 2nd ed. Springer.
- Hairer, E. & Wanner, G. (1996). *Solving Ordinary Differential Equations II: Stiff and Differential-Algebraic Problems*. Springer.
- Butcher, J. C. (2016). *Numerical Methods for Ordinary Differential Equations*, 3rd ed. Wiley.
- Shampine, L. F. & Reichelt, M. W. (1997). "The MATLAB ODE suite." *SIAM J. Sci. Comput.* 18(1).
- Hindmarsh, A. C. et al. (2005). "SUNDIALS: suite of nonlinear and differential/algebraic equation solvers." *ACM Trans. Math. Softw.* 31(3).
- Ascher, U. M. & Petzold, L. R. (1998). *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*. SIAM.
- Brenan, K. E., Campbell, S. L. & Petzold, L. R. (1996). *Numerical Solution of Initial-Value Problems in Differential-Algebraic Equations*. SIAM.
- Iserles, A. (2009). *A First Course in the Numerical Analysis of Differential Equations*, 2nd ed. Cambridge UP.
