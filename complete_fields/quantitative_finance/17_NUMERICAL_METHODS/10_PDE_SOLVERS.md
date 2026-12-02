---
title: "10 — Partial Differential Equations: Discretization and Solvers"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/10_PDE_SOLVERS.md
document_type: document
last_reviewed: 2026-11-30
explicit_forward_euler: "$V^{n+1} = V^n + \\Delta t \\\\mathcal{L}_h V^n$ — conditionally stable, requires $\\Delta t \\le C h^2/\\sigma^2$ (parabolic CFL). For fine grids, $\\Delta t$ becomes tiny — impractical."
implicit_backward_euler: "$(I - \\Delta t \\\\mathcal{L}_h) V^{n+1} = V^n$ — unconditionally stable, first-order in time. Requires solving a tridiagonal (1D) or sparse (multi-D) linear system per step."
crank_nicolson: "$\\left(I - \\frac{\\Delta t}{2}\\\\mathcal{L}_h\\right)V^{n+1} = \\left(I + \\frac{\\Delta t}{2}\\\\mathcal{L}_h\\right)V^n$ — second-order in time, unconditionally stable. The standard for option pricing: tridiagonal solves via Thomas algorithm in $O(N)$ per step."
higher_order_time_schemes: "BDF2 (second-order, L-stable — damps high-frequency modes), SDIRK (singly diagonally implicit RK — second/third order), and extrapolation methods (Gragg–Bulirsch–Stoer) for high accuracy."
---
# 10 — Partial Differential Equations: Discretization and Solvers

## 10.1 PDEs in quantitative finance

PDE methods are the workhorse for derivative pricing and risk management. The generic pricing PDE for an option $V(S, t)$ under risk-neutral dynamics $dS/S = (r-q)dt + \sigma dW$ is

$$
\frac{\partial V}{\partial t} + \frac{1}{2}\sigma^2 S^2 \frac{\partial^2 V}{\partial S^2} + (r-q)S\frac{\partial V}{\partial S} - rV = 0,
$$

with terminal condition $V(S,T) = \text{payoff}(S)$ and boundary conditions at $S = 0$ and $S \to \infty$. Extensions: stochastic volatility (Heston — 2D PDE in $(S, v)$), local volatility (Dupire — 1D with $\sigma(S,t)$), jump-diffusion (PIDE — adds integral term), American options (free boundary / LCP), early exercise, and multi-asset basket options (high-dimensional).

The numerical solution pipeline: (i) transform to a convenient coordinate system (log-price $x = \log S$ removes convection dominance); (ii) discretize space (finite difference, finite element, finite volume, spectral); (iii) discretize time (explicit/implicit schemes); (iv) solve the resulting linear system at each time step; (v) handle boundary conditions and early exercise.






## 10.2 Finite difference methods

### 10.2.1 The method of lines

Discretize space with $N$ grid points $x_0 < x_1 < \cdots < x_N$, approximating spatial derivatives by finite differences, yielding a system of ODEs in time:

$$
\frac{dV_i}{dt} = \mathcal{L}_h V_i, \quad i = 1..N-1,
$$

where $\mathcal{L}_h$ is the discrete spatial operator. Solve this ODE system with the methods of file 09 — the PDE becomes an ODE (method of lines).

### 10.2.2 Spatial discretization

For the Black–Scholes PDE in log-coordinates $x = \log S$:

$$
V_t = \frac{1}{2}\sigma^2 V_{xx} + \left(r - q - \frac{\sigma^2}{2}\right) V_x - rV,
$$

central differences:

$$
V_x \approx \frac{V_{i+1} - V_{i-1}}{2h}, \quad V_{xx} \approx \frac{V_{i+1} - 2V_i + V_{i-1}}{h^2},
$$

give second-order spatial accuracy. **Upwind differencing** for the convection term $V_x$ (using forward or backward difference depending on the sign of the drift) adds numerical diffusion — first-order accurate but unconditionally stable for explicit time stepping. **Higher-order schemes** (fourth-order central differences, compact schemes) improve accuracy at the cost of wider stencils.

### 10.2.3 Time discretization

**Explicit (forward Euler):** $V^{n+1} = V^n + \Delta t \\mathcal{L}_h V^n$ — conditionally stable, requires $\Delta t \le C h^2/\sigma^2$ (parabolic CFL). For fine grids, $\Delta t$ becomes tiny — impractical.

**Implicit (backward Euler):** $(I - \Delta t \\mathcal{L}_h) V^{n+1} = V^n$ — unconditionally stable, first-order in time. Requires solving a tridiagonal (1D) or sparse (multi-D) linear system per step.

**Crank–Nicolson:** $\left(I - \frac{\Delta t}{2}\\mathcal{L}_h\right)V^{n+1} = \left(I + \frac{\Delta t}{2}\\mathcal{L}_h\right)V^n$ — second-order in time, unconditionally stable. The standard for option pricing: tridiagonal solves via Thomas algorithm in $O(N)$ per step.

**Higher-order time schemes:** BDF2 (second-order, L-stable — damps high-frequency modes), SDIRK (singly diagonally implicit RK — second/third order), and extrapolation methods (Gragg–Bulirsch–Stoer) for high accuracy.

### 10.2.4 Boundary conditions

- **Dirichlet:** $V(0,t) = $ known value (e.g., $V(0,t) = 0$ for a call, $= K e^{-r(T-t)}$ for a put).
- **Neumann:** $\partial V/\partial x = $ known derivative (e.g., delta at boundaries).
- **Asymptotic:** for large $S$, use the analytical asymptotic behavior (e.g., $V \sim S$ for call, $V \sim Ke^{-r(T-t)}$ for put).
- **Zero gamma / linearity:** $\partial^2 V/\partial S^2 = 0$ at far boundary — linear extrapolation.

Poor boundary conditions are a leading source of pricing errors — they propagate inward at finite speed.

### 10.2.5 American options and early exercise

American options satisfy a **linear complementarity problem** (LCP): at each time step,

$$
V \ge \text{payoff}, \quad V_t + \mathcal{L}V - rV \ge 0, \quad (V - \text{payoff})(V_t + \mathcal{L}V - rV) = 0.
$$

**Penalty methods** approximate the LCP by adding a penalty term $\rho \max(\text{payoff} - V, 0)$ to the PDE — solved iteratively. **Front-tracking** explicitly locates the early-exercise boundary. **Brennan–Schwartz** algorithm solves the LCP via a modified Thomas algorithm in $O(N)$ per step — the classic for American puts. For multi-asset or stochastic volatility, penalty + PSOR (projected SOR) is standard.

## 10.3 Finite element methods

FEM discretizes the spatial domain into elements (intervals in 1D, triangles/quadrilaterals in 2D) and approximates the solution as a linear combination of basis functions $V(x,t) \approx \sum_j V_j(t) \phi_j(x)$:

$$
M \frac{dV}{dt} + K V = F,
$$

where $M_{ij} = \int \phi_i \phi_j dx$ is the mass matrix, $K_{ij} = \int (\mathcal{L}\phi_i)\phi_j dx$ is the stiffness matrix, and $F_i = \int f \phi_i dx$ is the load vector. Time discretization (Crank–Nicolson or backward Euler) yields sparse symmetric positive definite systems solvable by Cholesky or CG.

**Advantages over finite differences:** (i) natural handling of complex geometries (multi-asset domains, irregular boundaries); (ii) variational formulation gives built-in error estimates (Galerkin orthogonality); (iii) higher-order elements (quadratic, cubic) for smooth solutions; (iv) adaptive mesh refinement.

**Disadvantages:** more complex implementation; mass matrix introduces coupling (not diagonal like finite differences); assembly cost higher.

**Applications:** basket options on 2–3 assets, exotic options on irregular domains, structural models with multiple factors.

## 10.4 Finite volume methods

FVM discretizes the PDE in **conservation form** $\partial_t V + \nabla \cdot \mathbf{F}(V) = S(V)$ by integrating over control volumes and approximating fluxes at faces. The method is inherently conservative — crucial for problems with conservation laws (though option pricing PDEs are not strictly conservation laws, the FVM framework handles advection-diffusion naturally).

For the Black–Scholes PDE written as $V_t = \frac{\sigma^2}{2}(S^2 V_S)_S + (r-q)(SV_S) - rV$, FVM discretizes the flux $\mathbf{F} = -\frac{\sigma^2}{2}S^2 V_S - (r-q)SV$ at cell faces using upwind or central schemes. FVM is the standard for computational fluid dynamics and is increasingly used in quantitative finance for high-dimensional problems where conservation and monotonicity matter.

## 10.5 Spectral methods

Spectral methods expand the solution in global basis functions — Fourier series (periodic domains), Chebyshev polynomials (bounded domains), or spherical harmonics:

$$
V(x,t) = \sum_{k=0}^{N} a_k(t) T_k(x),
$$

where $T_k$ are Chebyshev polynomials. Spatial derivatives are computed via spectral differentiation matrices or recurrence relations. Time integration uses explicit or implicit schemes.

**Advantages:** spectral (exponential) convergence for smooth solutions — far fewer grid points than finite differences; ideal for smooth payoffs and early-exercise-free problems.

**Disadvantages:** dense differentiation matrices ($O(N^2)$ storage, $O(N^2)$ matvec via FFT for Chebyshev); Gibbs oscillations for non-smooth payoffs (the kink at strike); boundary conditions must be built into the basis or imposed strongly.

**Applications:** COS method (Fang & Oosterlee 2008) — uses Fourier-cosine series for option pricing, achieving spectral accuracy with $N \sim 100$–$200$ terms; Fourier methods for characteristic-function-based pricing (file 16); spectral element methods for multi-asset problems.

## 10.6 Alternating direction implicit (ADI) methods

For multi-dimensional PDEs (Heston: 2D in $(S,v)$; basket: $d$-dimensional), standard implicit methods require solving large sparse systems. **ADI** splits the operator into directional components:

$$
\frac{\partial V}{\partial t} = (\mathcal{L}_x + \mathcal{L}_y + \mathcal{L}_{xy})V,
$$

and approximates the implicit step by solving in each direction sequentially:

$$
\left(I - \frac{\Delta t}{2}\mathcal{L}_x\right)\left(I - \frac{\Delta t}{2}\mathcal{L}_y\right)V^{n+1} = \left(I + \frac{\Delta t}{2}\mathcal{L}_x\right)\left(I + \frac{\Delta t}{2}\mathcal{L}_y\right)V^n + \Delta t \\
ho \mathcal{L}_{xy} \tilde V,
$$

where $\mathcal{L}_{xy}$ is the mixed-derivative term handled explicitly or by correction. Each directional solve is tridiagonal — $O(N)$ per direction. **Hundsdorfer–Verwer** and **Modified Craig–Sneyd** schemes are the standard ADI methods for Heston and multi-asset pricing — unconditionally stable, second-order accurate.

## 10.7 Sparse linear algebra for PDEs

The implicit time-stepping requires solving $Ax = b$ where $A$ is sparse (tridiagonal in 1D, banded in multi-D with ADI, sparse in FEM/FVM). Methods:

- **Direct solvers:** banded LU (LAPACK `dgbsv`), sparse LU (UMFPACK, MUMPS, SuperLU) — for 1D and moderate 2D problems.
- **Iterative solvers:** CG (SPD systems from FEM), BiCGStab/GMRES (nonsymmetric from upwind schemes), multigrid (optimal $O(N)$ for elliptic problems) — for large 2D/3D problems.
- **Preconditioning:** incomplete LU, algebraic multigrid, domain decomposition — essential for iterative solvers on PDE systems.

For a 2D Heston PDE on a $200 \times 200$ grid ($N = 40{,}000$), sparse direct solves are feasible; for 3D or higher, iterative methods with multigrid preconditioning are required.

## 10.8 Stability and convergence

- **Consistency:** the discrete operator approximates the continuous one — verified by Taylor expansion.
- **Stability:** errors don't amplify — von Neumann analysis for constant-coefficient problems; energy methods for variable coefficients.
- **Convergence:** Lax equivalence theorem — consistent + stable ⟹ convergent.

**Parabolic CFL condition:** for explicit schemes, $\Delta t \le C h^2/\sigma^2$ — the $h^2$ dependence makes explicit methods impractical for fine grids. Implicit schemes remove this restriction at the cost of linear solves.

**Numerical diffusion:** upwind differencing adds artificial diffusion $O(h)$ — stabilizes but smears sharp features (payoff kinks). Central differencing is second-order but can produce oscillations near discontinuities — use **flux limiters** (van Leer, minmod) or **WENO** schemes for non-smooth payoffs.

## 10.9 Error analysis and Richardson extrapolation

For a scheme with error $O(h^p)$, compute solutions on grids $h$ and $h/2$ and extrapolate:

$$
V_{extrapolated} = \frac{2^p V_{h/2} - V_h}{2^p - 1}.

$$

This cancels the leading error term, gaining one order of accuracy. For Crank–Nicolson ($p=2$ in space and time), Richardson extrapolation in both directions can achieve fourth-order accuracy — useful for benchmark-quality pricing.

## 10.10 Worked example: European call via Crank–Nicolson

Price a European call on $S_0 = 100$, $K = 100$, $r = 0.05$, $q = 0$, $\sigma = 0.2$, $T = 1$.

1. Transform to $x = \log(S/K)$, solve on $x \in [-4, 4]$ with $N = 200$ grid points ($h = 0.04$).
2. Time step $\Delta t = T/M$ with $M = 400$ steps.
3. Initial condition: $V(x, T) = K(e^x - 1)^+$.
4. Boundary conditions: $V(-4, t) = 0$, $V(4, t) = S_0 e^{(r-q)(T-t)} - Ke^{-r(T-t)}$ (asymptotic).
5. Crank–Nicolson time stepping with central differences in space.
6. Result: $V \approx 10.4506$ (Black–Scholes exact: $10.4506$) — agreement to 4 decimal places.

The tridiagonal solves use the Thomas algorithm — each step $O(N)$, total $O(NM) = 80{,}000$ operations — microseconds on modern hardware.

## 10.11 References

- Wilmott, P. (2007). *Paul Wilmott on Quantitative Finance*, 2nd ed. Wiley. — PDE methods for finance.
- Tavella, D. & Randall, C. (2000). *Pricing Financial Instruments: The Finite Difference Method*. Wiley.
- Zvan, R., Forsyth, P. A. & Vetzal, K. R. (2000). "A finite difference approach for contingent claims valuation." *Manage. Sci.* 46(4).
- Hundsdorfer, W. & Verwer, J. G. (2003). *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*. Springer. — ADI methods.
- Ikonen, S. & Toivanen, J. (2008). "Operator splitting methods for American option pricing." *Appl. Math. Comput.* 186(2).
- Craig, I. J. D. & Sneyd, A. D. (1988). "An alternating-direction implicit scheme for parabolic equations with mixed derivatives." *Comput. Math. Appl.* 16(2).
- Fang, F. & Oosterlee, C. W. (2008). "A novel pricing method for European options based on Fourier-cosine series expansions." *SIAM J. Sci. Comput.* 31(2). — COS method.
- LeVeque, R. J. (2007). *Finite Difference Methods for Ordinary and Partial Differential Equations*. SIAM.
- Brenner, S. C. & Scott, L. R. (2008). *The Mathematical Theory of Finite Element Methods*, 3rd ed. Springer.
- Quarteroni, A. & Valli, A. (2008). *Numerical Approximation of Partial Differential Equations*. Springer.
