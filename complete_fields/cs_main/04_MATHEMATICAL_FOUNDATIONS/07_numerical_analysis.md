---
id: mf-numerical-analysis
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Numerical Analysis: Computation with Approximation"
domain: mathematical_foundations
subdomain: numerical_methods
evidence_class: mathematically_proven
verification_status: textbook_standard
status: "IN PROGRESS"
abstract: "Numerical analysis essentials: floating-point arithmetic, error analysis, root finding, interpolation, numerical integration, linear systems, and applications in scientific computing."
keywords: [numerical analysis, floating point, error analysis, root finding, interpolation, numerical integration, linear systems]
sources: [Burden & Faires "Numerical Analysis", Higham "Accuracy and Stability of Numerical Algorithms", Golub & Van Loan "Matrix Computations"]
related: [mf-real-analysis, mf-linear-algebra, mf-optimization-convex]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/04_MATHEMATICAL_FOUNDATIONS/07_numerical_analysis.md
document_type: document
last_reviewed: 2026-11-24
---

# Numerical Analysis: Computation with Approximation






## 1. Floating-point arithmetic

### IEEE 754 standard

- **Single precision**: 32 bits — 1 sign, 8 exponent, 23 mantissa
- **Double precision**: 64 bits — 1 sign, 11 exponent, 52 mantissa
- **Machine epsilon**: $\epsilon = 2^{-52} \approx 2.2 \times 10^{-16}$ for double

### Sources of error

- **Rounding**: representable numbers are discrete; operations round to nearest
- **Overflow/underflow**: results exceed representable range
- **Catastrophic cancellation**: subtracting nearly equal numbers loses precision

### Example: catastrophic cancellation

$(1 + 10^{-16}) - 1$ in double precision = $0$ (correct: $10^{-16}$). The small number is lost in rounding.

## 2. Error analysis

### Absolute vs. relative error

- **Absolute error**: $|x_{approx} - x_{exact}|$
- **Relative error**: $|x_{approx} - x_{exact}|/|x_{exact}|$

### Condition number

Measures sensitivity of problem to input perturbations:
$$\kappa = \frac{|\Delta y / y|}{|\Delta x / x|}$$

- $\kappa \approx 1$: well-conditioned
- $\kappa \gg 1$: ill-conditioned (small input changes → large output changes)

### Stability

An algorithm is **stable** if small input errors produce small output errors. Stability depends on algorithm, not just problem.

## 3. Root finding

### Bisection method

For $f(a)f(b) < 0$: repeatedly halve interval. $O(\log(1/\epsilon))$ iterations, guaranteed convergence.

### Newton's method

$x_{n+1} = x_n - f(x_n)/f'(x_n)$. Quadratic convergence near root, but needs good initial guess and $f'$.

### Secant method

$x_{n+1} = x_n - f(x_n)(x_n - x_{n-1})/(f(x_n) - f(x_{n-1}))$. Superlinear convergence, no derivative needed.

### Brent's method

Combines bisection, secant, inverse quadratic interpolation. Robust, used in practice.

## 4. Interpolation

### Polynomial interpolation

Given $n+1$ points $(x_i, y_i)$, find degree-$n$ polynomial through them.

**Lagrange form**: $p(x) = \sum_{i=0}^n y_i \prod_{j \neq i} \frac{x - x_j}{x_i - x_j}$

**Runge phenomenon**: high-degree polynomial interpolation oscillates near endpoints — use piecewise (splines) instead.

### Spline interpolation

Piecewise polynomial with smoothness constraints:
- **Linear splines**: continuous, not smooth
- **Cubic splines**: $C^2$ continuous (value, first, second derivatives)

### Least squares

For overdetermined systems $Ax \approx b$: minimize $\|Ax - b\|^2$. Solution: $x = (A^T A)^{-1} A^T b$ (normal equations) or QR/SVD for stability.

## 5. Numerical integration

### Newton-Cotes formulas

- **Trapezoidal rule**: $\int_a^b f(x)dx \approx \frac{b-a}{2}[f(a) + f(b)]$ — $O(h^2)$
- **Simpson's rule**: $\int_a^b f(x)dx \approx \frac{b-a}{6}[f(a) + 4f(m) + f(b)]$ — $O(h^4)$

### Gaussian quadrature

Optimal nodes and weights for polynomial exactness. $n$ points exact for degree $2n-1$.

### Adaptive quadrature

Adjust step size based on error estimate — used in practice (QUADPACK).

## 6. Linear systems

### Direct methods

- **Gaussian elimination**: $O(n^3)$, unstable without pivoting
- **LU decomposition**: $O(n^3)$, reuse for multiple RHS
- **QR decomposition**: more stable, used for least squares
- **Cholesky**: for symmetric positive definite — $O(n^3/3)$

### Iterative methods

For large sparse systems:
- **Jacobi**: $x_i^{(k+1)} = (b_i - \sum_{j \neq i} a_{ij} x_j^{(k)})/a_{ii}$
- **Gauss-Seidel**: use updated values immediately
- **Conjugate gradient**: for symmetric positive definite — $O(\sqrt{\kappa} \log(1/\epsilon))$
- **GMRES**: for general matrices

## 7. Eigenvalue problems

### Power iteration

Find dominant eigenvalue: $x_{k+1} = Ax_k / \|Ax_k\|$. Converges to eigenvector of largest $|\lambda|$.

### Inverse iteration

Find smallest eigenvalue: apply power iteration to $A^{-1}$.

### QR algorithm

Iteratively compute $A = QR$, $A' = RQ$. Converges to upper triangular with eigenvalues on diagonal. $O(n^3)$ per iteration.

## 8. Optimization

### Gradient descent

$x_{k+1} = x_k - \alpha \nabla f(x_k)$. Converges for convex functions with appropriate step size.

### Newton's method

$x_{k+1} = x_k - [\nabla^2 f(x_k)]^{-1} \nabla f(x_k)$. Quadratic convergence, needs Hessian.

### Quasi-Newton (BFGS)

Approximate Hessian using gradient differences — used in practice.

## 9. Applications

### Scientific computing

- **ODE/PDE solvers**: finite differences, finite elements
- **Simulation**: molecular dynamics, climate modeling
- **Signal processing**: FFT, filtering

### Machine learning

- **Training neural networks**: gradient descent, Adam
- **Numerical stability**: careful implementation prevents NaN/Inf
- **Automatic differentiation**: exact gradients via chain rule

### Engineering

- **Structural analysis**: finite element methods
- **Fluid dynamics**: CFD simulations
- **Electromagnetics**: FDTD methods

## 10. Summary

Numerical analysis studies computation with approximation: floating-point arithmetic introduces rounding errors; error analysis quantifies accuracy; and algorithms (root finding, interpolation, integration, linear solvers, optimization) approximate mathematical solutions. Understanding numerical stability and conditioning is essential for reliable scientific computing, machine learning, and engineering simulation.

## 6. Floating-Point Arithmetic

### 6.1 IEEE 754 representation

Modern computers use **IEEE 754** floating-point: a number is $(-1)^s \times m \times 2^e$ where $s$ is the sign bit, $m$ is a $p$-bit significand (fraction), and $e$ is the exponent. **Double precision** (binary64) has $p = 53$ bits, exponent range $[-1074, 1023]$ for subnormals/normal; **single precision** (binary32) has $p = 24$ bits. Machine epsilon $\epsilon = 2^{-52} \approx 2.22 \times 10^{-16}$ for double — the gap between 1 and the next representable number.

**Special values:** $\pm\infty$ (overflow), NaN (0/0, $\infty - \infty$), $\pm 0$ (signed zeros compare equal but differ in operations). Denormals (subnormals) fill the gap near 0 with reduced precision.

### 6.2 Rounding and error

Every arithmetic operation rounds to nearest representable value: $\text{fl}(x) = x(1 + \delta)$ with $|\delta| \le \epsilon/2$ (round-to-nearest). This is **relative error**; absolute error for $x$ near 0 can be large. Key rules:

- Addition/subtraction of nearby numbers causes **catastrophic cancellation** — relative error explodes.
- Multiplication/division have small relative error ($\le \epsilon$).
- Summation error grows with number of terms; naive summation has error $O(n\epsilon)$, pairwise summation $O(\log n \cdot \epsilon)$, Kahan compensated summation $O(\epsilon)$ independent of $n$.

**Example:** $(1 + 10^{-16}) - 1$ in double precision gives 0, not $10^{-16}$ — the $10^{-16}$ is below machine epsilon relative to 1.

### 6.3 Conditioning vs. stability

**Condition number** $\kappa = \lim_{\delta \to 0} \sup_{|\Delta x| \le \delta} \frac{|f(x+\Delta x) - f(x)|}{|f(x)|} \cdot \frac{|x|}{|\Delta x|}$ measures sensitivity of the problem to input perturbations. A problem is **ill-conditioned** if $\kappa$ is large (e.g., evaluating $e^x$ for large $x$); **well-conditioned** if $\kappa$ is small. **Numerical stability** is a property of the *algorithm*: a stable algorithm produces small error for well-conditioned problems; an unstable algorithm amplifies rounding errors. The goal: stable algorithms for well-conditioned problems.

## 7. Root Finding

### 7.1 Bisection method

For $f$ continuous on $[a,b]$ with $f(a)f(b) < 0$, bisection halves the interval each step: $c = (a+b)/2$, keep subinterval with sign change. Converges linearly: error $\le (b-a)/2^n$ after $n$ iterations — guaranteed but slow ($\sim 50$ iterations for $10^{-15}$).

### 7.2 Newton's method

For differentiable $f$, Newton iterates $x_{n+1} = x_n - f(x_n)/f'(x_n)$. **Quadratic convergence** near a simple root: $|e_{n+1}| \le C|e_n|^2$. Requires good initial guess and $f'$ available; can diverge or cycle for bad guesses, and fails at multiple roots (linear convergence only). Safeguarded variants (Newton–bisection hybrid) combine global and local convergence.

**Example:** solve $x^2 - 2 = 0$ starting at $x_0 = 1$: $x_1 = 1.5$, $x_2 = 1.4167$, $x_3 = 1.4142157$ — converges to $\sqrt2$ in 3 iterations to 7 digits.

### 7.3 Secant and false position

**Secant method** approximates $f'$ by finite difference: $x_{n+1} = x_n - f(x_n)(x_n - x_{n-1})/(f(x_n) - f(x_{n-1}))$ — superlinear convergence (~1.618 order) without derivatives. **False position** (regula falsi) keeps one endpoint fixed — guaranteed convergence but can be slow; Illinois modification fixes stagnation.

### 7.4 Fixed-point iteration

Solve $x = g(x)$ by iterating $x_{n+1} = g(x_n)$. Converges linearly if $|g'(x^*)| < 1$ at the fixed point; rate $|g'(x^*)|$. **Aitken's $\Delta^2$** accelerates: $\hat x = x_n - (x_{n+1}-x_n)^2/(x_{n+2} - 2x_{n+1} + x_n)$ — quadratic for linear convergence. Contraction mapping theorem guarantees unique fixed point for $|g'| < 1$ on complete metric space.

## 8. Interpolation and Approximation

### 8.1 Polynomial interpolation

Given $n+1$ points $(x_i, y_i)$ with distinct $x_i$, the **interpolation polynomial** $p_n(x)$ of degree $\le n$ is unique. **Lagrange form:** $p_n(x) = \sum_{i=0}^n y_i \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}$ — explicit but numerically unstable for high degree. **Newton form** with divided differences is more stable and allows incremental node addition. **Error formula:** $f(x) - p_n(x) = f^{(n+1)}(\xi) \prod (x - x_i)/(n+1)!$ — error depends on $(n+1)$-th derivative, which is why high-degree interpolation of smooth functions can still fail (Runge phenomenon).

### 8.2 Runge phenomenon and Chebyshev nodes

Interpolating at equally spaced points can diverge wildly near endpoints for functions like $1/(1+25x^2)$ — the **Runge phenomenon**. **Chebyshev nodes** $x_i = \cos((2i+1)\pi/(2n+1))$ minimize the Lebesgue constant $\Lambda_n = \max_x \sum |\ell_i(x)|$, giving near-optimal interpolation. **Chebyshev polynomials** $T_n(x) = \cos(n \arccos x)$ are orthogonal on $[-1,1]$ and satisfy the three-term recurrence $T_{n+1} = 2xT_n - T_{n-1}$ — numerically stable for high degree.

### 8.3 Least squares and splines

**Least squares** fits $p$ minimizing $\sum (f(x_i) - p(x_i))^2$ — solved by normal equations $A^TA\hat\beta = A^Tb$ (can be ill-conditioned; QR/SVD preferred). **Splines** are piecewise polynomials with smoothness constraints at knots — cubic splines minimize $\int (f'')^2$ subject to interpolation, giving smooth, stable approximations. **B-splines** provide a stable basis for spline spaces.

## 9. Numerical Integration

### 9.1 Newton–Cotes formulas

**Trapezoid rule:** $\int_a^b f \approx \frac{b-a}{2}[f(a) + f(b)]$ — error $O(h^2)$. **Simpson's rule:** $\int_a^b f \approx \frac{b-a}{6}[f(a) + 4f(m) + f(b)]$ — error $O(h^4)$, exact for cubics. **Boole's rule** uses 5 points, error $O(h^6)$. Composite versions apply these on subintervals; higher-order Newton–Cotes formulas can be unstable.

### 9.2 Gaussian quadrature

**Gaussian quadrature** chooses nodes and weights to integrate polynomials of degree $\le 2n-1$ exactly using $n$ points — optimal for smooth integrands. **Gauss–Legendre** on $[-1,1]$: nodes are roots of Legendre polynomial $P_n$; error $O(f^{(2n)})$. **Gauss–Hermite** for weight $e^{-x^2}$ (expectations under normal); **Gauss–Laguerre** for $e^{-x}$ on $[0,\infty)$ (Poisson expectations). Spectral accuracy for analytic integrands.

### 9.3 Adaptive and Monte Carlo methods

**Adaptive quadrature** refines subintervals where error estimate exceeds tolerance (recursive Simpson). **Monte Carlo integration** estimates $\int f$ by random sampling — error $O(\sigma/\sqrt N)$ independent of dimension, essential for high-dimensional integrals (Bayesian posterior expectations, financial derivatives). **Quasi-Monte Carlo** (low-discrepancy sequences like Sobol, Halton) achieves $O((\log N)^d/N)$ for smooth functions — better than MC in moderate dimensions.

## 10. Linear Systems and Iterative Methods

### 10.1 Direct methods

**Gaussian elimination** with partial pivoting solves $Ax = b$ in $O(n^3)$ — stable for most problems. **LU decomposition** $A = LU$ enables solving multiple right-hand sides efficiently. **Cholesky decomposition** $A = LL^T$ for symmetric positive definite (SPD) matrices — $O(n^3/3)$, numerically stable. **QR decomposition** for least squares and rank-deficient systems.

### 10.2 Iterative methods

For large sparse systems, iterative methods avoid $O(n^3)$:

- **Jacobi:** $x_i^{(k+1)} = (b_i - \sum_{j \ne i} a_{ij}x_j^{(k)})/a_{ii}$ — parallelizable, slow convergence.
- **Gauss–Seidel:** uses latest values — faster, sequential.
- **SOR (Successive Over-Relaxation):** $x^{(k+1)} = x^{(k)} + \omega(b - Ax^{(k)})_i/a_{ii}$ — optimal $\omega$ can dramatically accelerate.
- **Conjugate gradient (CG):** for SPD matrices, minimizes $\|x - x^*\|_A$ over Krylov subspace — converges in $\le n$ iterations, often much faster; optimal for sparse SPD systems (finite element, graph Laplacians).
- **GMRES/BiCGSTAB:** for nonsymmetric systems — Krylov subspace methods.

**Preconditioning** transforms $Ax = b$ to $M^{-1}Ax = M^{-1}b$ for faster convergence — incomplete LU, SSOR, algebraic multigrid.

## 11. Ordinary Differential Equations

### 11.1 Initial value problems

**Euler's method:** $y_{n+1} = y_n + h f(t_n, y_n)$ — error $O(h)$ local, $O(h)$ global; simplest but inaccurate. **Runge–Kutta 4 (RK4):** $k_1 = f(t_n, y_n)$, $k_2 = f(t_n + h/2, y_n + hk_1/2)$, $k_3 = f(t_n + h/2, y_n + hk_2/2)$, $k_4 = f(t_n + h, y_n + hk_3)$, $y_{n+1} = y_n + h(k_1 + 2k_2 + 2k_3 + k_4)/6$ — error $O(h^4)$ local, $O(h^4)$ global; the workhorse for non-stiff ODEs.

**Stiff equations** (fast and slow timescales) require **implicit methods**: backward Euler $y_{n+1} = y_n + hf(t_{n+1}, y_{n+1})$, trapezoidal rule — unconditionally stable but require solving nonlinear systems each step.

### 11.2 Error control and adaptive stepping

**Embedded methods** (RK45 Dormand–Prince) provide error estimates for free: compare 4th and 5th order solutions, adjust step size to keep local error below tolerance. **Step doubling** similarly estimates error by comparing one big step vs. two half steps.

### 11.3 Boundary value problems

For $y'' = f(x, y, y')$ with boundary conditions, use **shooting method** (solve IVP with guessed initial slope, iterate to match boundary) or **finite differences** (discretize on grid, solve large sparse linear system). **Collocation methods** approximate solution by piecewise polynomials satisfying ODE at collocation points.

## 12. Optimization

### 12.1 Gradient descent and Newton's method

**Gradient descent:** $x_{k+1} = x_k - \alpha \nabla f(x_k)$ — converges linearly for strongly convex functions; step size $\alpha$ critical (too large diverges, too small slow). **Newton's method:** $x_{k+1} = x_k - [\nabla^2 f(x_k)]^{-1} \nabla f(x_k)$ — quadratic convergence but requires Hessian (expensive for high dimension). **Quasi-Newton** (BFGS, L-BFGS) approximates Hessian from gradient history — superlinear convergence, standard for smooth optimization.

### 12.2 Constrained optimization

**Lagrange multipliers:** for $\min f(x)$ s.t. $g_i(x) = 0$, solve $\nabla f = \sum \lambda_i \nabla g_i$. **KKT conditions** extend to inequality constraints: stationarity, primal/dual feasibility, complementary slackness. **Penalty methods** add $\mu \sum g_i^2$ to objective; **augmented Lagrangian** adds multipliers for faster convergence.

## 13. Exercises

7. Compute the condition number of $f(x) = x^2$ at $x = 1$ and $x = 100$; discuss implications for root finding.
8. Implement bisection and Newton's method for $f(x) = x^3 - 2x - 5$; compare iteration counts.
9. Show that Simpson's rule is exact for cubics by integrating $x^3$ on $[-1,1]$.
10. Derive the error formula for the trapezoid rule using Taylor expansion.
11. Solve $Ax = b$ for a tridiagonal system using Thomas algorithm; prove it's $O(n)$.
12. Implement RK4 for $y' = -y$, $y(0) = 1$ and verify error decreases as $h^4$.
13. Show that the secant method has superlinear convergence by computing the order numerically.
14. Implement Chebyshev interpolation for $f(x) = 1/(1+x^2)$ on $[-1,1]$ and compare with equally spaced nodes.
15. Prove that Gaussian quadrature with $n$ points is exact for polynomials of degree $\le 2n-1$.
16. Analyze the stability of Euler's method for $y' = \lambda y$ — show it requires $|1 + h\lambda| < 1$.
17. Implement adaptive RK45 and verify error control on a stiff problem.

## 14. Further Reading

- Burden & Faires, *Numerical Analysis* — standard undergraduate text.
- Trefethen & Bau, *Numerical Linear Algebra* — excellent for iterative methods.
- Press et al., *Numerical Recipes* — practical algorithms with code.
- Higham, *Accuracy and Stability of Numerical Algorithms* — definitive reference.
- Atkinson, *An Introduction to Numerical Analysis* — clear exposition.
- Quarteroni, Sacco & Saleri, *Numerical Mathematics* — comprehensive.

## 15. Special Topics

### 15.1 Fast algorithms and structured matrices

**FFT** computes DFT in $O(n \log n)$ vs. naive $O(n^2)$ — the Cooley–Tukey recursion exploits $\omega_n^2 = \omega_{n/2}$. **Fast multipole method (FMM)** accelerates N-body problems (gravitational, electrostatic) from $O(n^2)$ to $O(n \log n)$ by hierarchical approximation. **Multigrid methods** solve elliptic PDEs in $O(n)$ by smoothing on coarse grids — optimal for structured meshes.

### 15.2 Automatic differentiation

**Forward-mode AD** computes derivatives alongside function evaluation using dual numbers — efficient for few inputs, many outputs. **Reverse-mode AD** (backpropagation) computes gradients of scalar functions w.r.t. many inputs in $O(1)$ function evaluations — the backbone of deep learning. **Algorithmic differentiation** provides machine-precision derivatives without finite-difference error.

### 15.3 Interval arithmetic

**Interval arithmetic** represents numbers as intervals $[a,b]$ and propagates bounds through operations — rigorous error bounds for all computations. Used in verified computing, global optimization, and safety-critical systems where floating-point uncertainty must be bounded.

### 15.4 Sparse matrices and graph algorithms

Many numerical problems involve sparse matrices (finite elements, graphs, PDEs). **Sparse direct methods** (nested dissection, minimum degree ordering) reduce fill-in; **iterative methods** exploit sparsity via matrix-vector products. Graph algorithms (PageRank, community detection) are essentially sparse linear algebra.

## 16. Practical Considerations

### 16.1 Choosing methods

- **Problem size:** small → direct methods; large sparse → iterative.
- **Accuracy needed:** machine precision → careful algorithms; moderate → fast approximations.
- **Structure:** symmetry, sparsity, Toeplitz, low-rank → exploit.
- **Stability:** check condition number; use stable algorithms.
- **Cost:** memory vs. time tradeoffs; iterative methods need preconditioners.

### 16.2 Common pitfalls

- Ignoring conditioning: solving ill-conditioned problems naively.
- Catastrophic cancellation in formulas like $1 - \cos x$ for small $x$ — use $2\sin^2(x/2)$ instead.
- Overflow/underflow in exponentials, products — work in log space.
- Assuming convergence without checking residuals.
- Using finite differences for derivatives when AD is available.

### 16.3 Software ecosystem

**LAPACK/BLAS:** optimized dense linear algebra. **PETSc/SLEPc:** parallel sparse solvers and eigenvalue problems. **SciPy/NumPy:** Python scientific computing. **Julia:** high-performance numerical computing. **MATLAB/Octave:** interactive numerical environment. **R:** statistical computing. **Julia's DifferentialEquations.jl, OrdinaryDiffEq.jl:** modern ODE solvers.

## 17. Summary

Numerical analysis bridges continuous mathematics and discrete computation, providing algorithms for solving problems that have no closed-form solutions. Key themes: floating-point error and stability, approximation theory, iterative vs. direct methods, adaptive algorithms, and exploitation of problem structure. The field continues to evolve with automatic differentiation, GPU computing, and machine learning integration.
