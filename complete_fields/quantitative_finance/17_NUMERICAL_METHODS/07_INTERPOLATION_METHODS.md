---
title: "07 — Interpolation: Polynomial, Spline, and Meshfree Methods"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/07_INTERPOLATION_METHODS.md
document_type: document
last_reviewed: 2026-11-30
existence_and_uniqueness: "for distinct nodes there is exactly one polynomial of degree $\\le n$ interpolating $n+1$ points."
error_formula: "if $f \\in C^{n+1}$,"
runge_phenomenon: "for equispaced nodes on $[-1,1]$, interpolation of smooth functions (e.g., $f(x) = 1/(1+25x^2)$) diverges near the endpoints as $n \\to \\infty$ — the polynomial oscillates wildly. This is why polynomial interpolation on equispaced grids is forbidden in practice; **Chebyshev nodes** (below) cure it."
computational_note: "evaluating all Lagrange basis polynomials naively costs $O(n^2)$ per point; barycentric interpolation reduces evaluation to $O(n)$:"
---
# 07 — Interpolation: Polynomial, Spline, and Meshfree Methods

## 7.1 The interpolation problem

Given distinct nodes $x_0 < x_1 < \cdots < x_n$ and values $y_i = f(x_i)$, find $p$ in some function class with $p(x_i) = y_i$. Interpolation underlies curve construction in finance: yield-curve bootstrapping, volatility-surface interpolation, implied-density extraction from option prices, and reconstructing term structures from sparse quotes. The choice of interpolant determines smoothness, positivity, and stability — properties that matter enormously when the interpolant is *differentiated* (forward rates, Greeks) or *integrated* (discount factors, probabilities).

We classify methods by the function space: algebraic polynomials, piecewise polynomials (splines), trigonometric polynomials (Chebyshev), radial basis functions, and shape-preserving variants.

## 7.2 Lagrange interpolation

The **Lagrange interpolating polynomial** of degree $\le n$ through $(x_i, y_i)$ is

$$
p(x) = \sum_{i=0}^n y_i \ell_i(x), \qquad \ell_i(x) = \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}.
$$

**Existence and uniqueness:** for distinct nodes there is exactly one polynomial of degree $\le n$ interpolating $n+1$ points.

**Error formula:** if $f \in C^{n+1}$,

$$
f(x) - p(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\prod_{i=0}^n (x - x_i), \quad \xi \in [\min x_i, \max x_i].
$$

**Runge phenomenon:** for equispaced nodes on $[-1,1]$, interpolation of smooth functions (e.g., $f(x) = 1/(1+25x^2)$) diverges near the endpoints as $n \to \infty$ — the polynomial oscillates wildly. This is why polynomial interpolation on equispaced grids is forbidden in practice; **Chebyshev nodes** (below) cure it.

**Computational note:** evaluating all Lagrange basis polynomials naively costs $O(n^2)$ per point; barycentric interpolation reduces evaluation to $O(n)$:

$$
p(x) = \frac{\sum_i \frac{w_i y_i}{x - x_i}}{\sum_i \frac{w_i}{x - x_i}}, \qquad w_i = \frac{1}{\prod_{j \ne i}(x_i - x_j)},
$$

with the exact-node convention $p(x_i) = y_i$. Barycentric form is backward stable for Chebyshev and Legendre nodes.

## 7.3 Newton interpolation and divided differences

**Newton form:**

$$
p(x) = c_0 + c_1(x-x_0) + c_2(x-x_0)(x-x_1) + \cdots + c_n \prod_{i<n}(x-x_i),
$$

where coefficients $c_k = f[x_0, \dots, x_k]$ are **divided differences** computed recursively:

$$
f[x_i] = y_i, \qquad f[x_i, \dots, x_{i+k}] = \frac{f[x_{i+1}, \dots, x_{i+k}] - f[x_i, \dots, x_{i+k-1}]}{x_{i+k} - x_i}.
$$

Advantages over Lagrange: (i) adding a new node costs $O(n)$ (one new column in the divided-difference table) vs. recomputing all basis functions; (ii) the Newton basis is better conditioned for clustered nodes; (iii) directly yields Hermite–Genocchi integral representations used in error analysis. For finance curve construction where nodes are added sequentially (bootstrapping), Newton's form is natural.

## 7.4 Hermite interpolation

When derivative values are also known (e.g., yield curve with known instantaneous forward rates, or option prices with known Greeks), **Hermite interpolation** matches both values and derivatives:

$$
p(x_i) = y_i, \quad p'(x_i) = y_i', \quad i = 0..n.

$$

This is a $2(n+1)$-dimensional linear system for a degree-$\le 2n+1$ polynomial — the **osculatory interpolation** problem. Hermite interpolation on yield curves produces smoother forward curves than value-only interpolation, but global polynomial Hermite inherits Runge-type instability; piecewise versions (Hermite splines) fix this.

## 7.5 Piecewise polynomial interpolation: splines

A **spline** of degree $k$ with knots $x_0 < \cdots < x_n$ is a piecewise polynomial of degree $k$ on each $[x_i, x_{i+1}]$, with $C^{k-1}$ continuity at interior knots (for cubic splines, $C^2$). The spline space has dimension $n + k + 1$; imposing interpolation ($n+1$ conditions) leaves $k$ degrees of freedom, fixed by **boundary conditions**.

### 7.5.1 Cubic splines

The most-used spline: piecewise cubics with $C^2$ continuity. Conditions: $n-1$ continuity equations for second derivatives at interior knots, plus $n-1$ for first derivatives, plus $n-1$ for function values = $3n-3$ equations for $4n$ coefficients; boundary conditions (2 more) complete the system. Standard choices:

- **Natural spline:** $p''(x_0) = p''(x_n) = 0$ — linear beyond endpoints.
- **Clamped spline:** prescribed first derivatives $p'(x_0) = d_0$, $p'(x_n) = d_n$.
- **Not-a-knot:** first and second intervals share the same cubic — popular default (`scipy.interpolate.CubicSpline`).

The system is **tridiagonal** in the second derivatives $M_i = p''(x_i)$:

$$
\frac{h_{i-1}}{6} M_{i-1} + \frac{h_{i-1}+h_i}{3} M_i + \frac{h_i}{6} M_{i+1} = \frac{y_{i+1}-y_i}{h_i} - \frac{y_i - y_{i-1}}{h_{i-1}},
$$

with $h_i = x_{i+1} - x_i$. Solvable in $O(n)$ by Thomas algorithm — fast and stable. Error: $\|f - p\|_\infty \le \tfrac{5}{384} h^4 \|f^{(4)}\|_\infty$ for cubic splines — fourth-order accurate, the best achievable for $C^2$ piecewise cubics.

### 7.5.2 B-splines

A **B-spline basis** represents splines as $p(x) = \sum_i c_i B_{i,k}(x)$ where $B_{i,k}$ are piecewise polynomials of degree $k$ with local support $[t_i, t_{i+k+1}]$ and the partition-of-unity property $\sum_i B_{i,k} = 1$. B-splines are the industry standard for curve representation (NURBS for surfaces) because: (i) local support means modifying one coefficient affects only $k+1$ spans; (ii) variation-diminishing property — spline doesn't oscillate more than its control polygon; (iii) stable evaluation via de Boor's algorithm. The **de Boor–Cox recursion**:

$$
B_{i,0}(x) = \mathbf{1}_{[t_i, t_{i+1})}(x), \quad
B_{i,k}(x) = \frac{x - t_i}{t_{i+k} - t_i} B_{i,k-1}(x) + \frac{t_{i+k+1} - x}{t_{i+k+1} - t_{i+1}} B_{i+1,k-1}(x).
$$

For nonuniform knots (denser where curvature is high), B-splines adapt resolution locally — exactly what volatility surfaces need.

### 7.5.3 Smoothing splines

When data are noisy, exact interpolation is inappropriate. **Smoothing splines** minimize

$$
\sum_i (y_i - p(x_i))^2 + \lambda \int p''(x)^2 dx,
$$

over all sufficiently smooth $p$ — trading fidelity to data against curvature penalty. The solution is a natural cubic spline with knots at every data point, and $\lambda$ controls smoothness ($\lambda \to 0$ → interpolating; $\lambda \to \infty$ → linear regression). $\lambda$ is chosen by generalized cross-validation (GCV) or maximum likelihood. Smoothing splines are the foundation of nonparametric regression (file 16).

## 7.6 Shape-preserving interpolation

Financial curves must satisfy economic constraints: discount factors positive and decreasing, forward rates positive, implied vols nonnegative, probability densities nonnegative. Polynomial/spline interpolation can violate these.

### 7.6.1 Monotone interpolation (Fritsch–Carlson, PCHIP)

**PCHIP** (Piecewise Cubic Hermite Interpolating Polynomial, Fritsch–Monotone 1980) constructs a cubic Hermite spline with slopes $m_i$ chosen to preserve monotonicity: if $y_i$ is monotone in a neighborhood, $p$ is monotone there. Slopes are set to zero at local extrema and limited by a weighted harmonic mean of secant slopes otherwise. PCHIP is $C^1$ (not $C^2$) but shape-preserving — the default for yield curves where negative forwards are unacceptable. `scipy.interpolate.PchipInterpolator`.

### 7.6.2 Convexity-preserving interpolation

For convex curves (e.g., option prices as functions of strike must be convex for no-arbitrage), constrained splines enforce $p'' \ge 0$ — solvable as a QP. Similarly, **positivity-preserving** interpolation for densities/discount factors uses log-transform interpolation or constrained splines.

### 7.6.3 Arbitrage-free yield-curve interpolation

Bootstrapped discount factors $P(T_i)$ must satisfy $P(T) > 0$, $-\partial_T P(T) \ge 0$ (positive forwards), and $\partial_{TT} P(T) \ge 0$ (convexity). Standard approach: interpolate the **log-discount function** $\log P(T)$ or the **instantaneous forward rate** $f(T) = -\partial_T \log P(T)$ with shape-preserving methods, then integrate to get $P(T) = \exp(-\int_0^T f(s)ds)$. Hagan & West (2006) survey this extensively; their monotone-convex method interpolates $f(T)$ preserving positivity and convexity.

## 7.7 Chebyshev interpolation and spectral methods

### 7.7.1 Chebyshev polynomials

$T_n(x) = \cos(n \arccos x)$ on $[-1,1]$ are orthogonal w.r.t. weight $(1-x^2)^{-1/2}$. Interpolation at **Chebyshev nodes** $x_i = \cos(\pi i/n)$, $i = 0..n$ exhibits spectral convergence: for analytic $f$, the error decays like $\rho^{-n}$ for some $\rho > 1$ — exponentially fast, vs. algebraic rates for splines. This is the foundation of **spectral methods** for PDEs (file 10) and of Chebyshev-approximant techniques for option pricing (Lewis 2000 uses Chebyshev expansions of characteristic functions).

### 7.7.2 Chebyshev approximation vs. interpolation

Rather than interpolating at $n+1$ points, **Chebyshev approximation** computes coefficients

$$
c_k = \frac{2}{n}\sum_{j=0}^{n-1} f(x_j) T_k(x_j), \qquad p(x) = \sum_{k=0}^{n-1} {}' c_k T_k(x),
$$

where $x_j = \cos(\pi(j+\tfrac12)/n)$ are Chebyshev–Gauss points and $\sum'$ halves the $k=0$ term. The discrete orthogonality of Chebyshev polynomials makes coefficient computation an FFT (file 16). The resulting approximation is near-best in the minimax sense and exponentially accurate for smooth functions.

### 7.7.3 Runge phenomenon cured

For $f(x) = 1/(1+25x^2)$ on $[-1,1]$: equispaced interpolation diverges (Runge); Chebyshev interpolation converges exponentially until machine precision at $n \approx 40$. This contrast is the standard demonstration that node placement matters more than polynomial degree.

## 7.8 Radial basis function (RBF) interpolation

**RBF interpolation** approximates scattered data by

$$
s(x) = \sum_{i=1}^N \lambda_i \phi(\|x - x_i\|),
$$

where $\phi$ is a radial kernel (Gaussian, multiquadric, thin-plate spline, polyharmonic). Coefficients $\lambda$ solve the $N \times N$ linear system $\Phi \lambda = y$ with $\Phi_{ij} = \phi(\|x_i - x_j\|)$ (plus polynomial tail for conditionally positive definite kernels).

Properties: meshfree (no grid needed), spectrally accurate for smooth kernels, handles scattered/irregular data. Applications: scattered volatility quotes, spatial correlation surfaces, surrogate modeling. Cost $O(N^3)$ for the solve and $O(N)$ per evaluation — fine for $N \lesssim 10^4$, prohibitive beyond; fast multipole and partition-of-unity RBFs extend reach. The **thin-plate spline** kernel $\phi(r) = r^2 \log r$ is the conditionally positive definite choice connected to polyharmonic splines.

## 7.9 Multivariate interpolation

For $f: \mathbb{R}^d \to \mathbb{R}$ on scattered data:

- **Tensor-product splines:** on tensor-product grids, use univariate spline machinery dimension-by-dimension — efficient but requires structured grids.
- **Thin-plate splines (Duchon):** minimize $\int \|\nabla^2 s\|^2$ subject to interpolation — the multivariate generalization of natural cubic splines, conditionally positive definite.
- **Kriging / Gaussian process regression:** the Bayesian approach — RBF-like interpolation with a learned covariance kernel, providing posterior uncertainty (file 16). For deterministic interpolation, ordinary kriging reduces to RBF with the covariance as kernel.
- **Griddata / scattered interpolation:** `scipy.interpolate.griddata` offers linear, cubic, and nearest-neighbor on Delaunay triangulations — quick but not shape-preserving.

## 7.10 Worked example: yield-curve interpolation

Given zero rates $r(T_i)$ at maturities $T_i = \{0.25, 0.5, 1, 2, 5, 10\}$ years, construct a continuous discount curve $P(T) = e^{-r(T)T}$.

**Bad approach:** linear interpolation of zero rates → piecewise-constant instantaneous forwards with jumps at nodes → negative forward rates possible.

**Better:** interpolate log-discount factors $\log P(T_i) = -r(T_i)T_i$ with a cubic spline → smooth forwards, but forwards can still go negative.

**Best (Hagan–West):** bootstrap discount factors, compute discrete forward rates $f_i = -\log(P_{i+1}/P_i)/(T_{i+1}-T_i)$, interpolate $f(T)$ with a monotone-convex-preserving method (e.g., PCHIP on forward rates or a shape-constrained spline), integrate to get $P(T)$. This guarantees positive, smooth forward curves — essential for exotics pricing off the curve.

## 7.11 Numerical stability and error analysis

- **Conditioning:** the Vandermonde system for polynomial interpolation has condition number growing exponentially in $n$ for equispaced nodes; Chebyshev nodes reduce this dramatically. In practice, always use barycentric/Newton forms rather than solving the Vandermonde system directly.
- **Lebesgue constant:** $\Lambda_n = \max_x \sum_i |\ell_i(x)|$ measures worst-case amplification of data errors. For equispaced nodes $\Lambda_n$ grows exponentially (Runge); for Chebyshev nodes $\Lambda_n = O(\log n)$ — the theoretical justification for Chebyshev interpolation.
- **Spline conditioning:** cubic spline interpolation is well-conditioned; the tridiagonal system has condition number $O(n^2)$ for quasi-uniform meshes — benign.
- **RBF conditioning:** Gaussian RBFs produce increasingly ill-conditioned $\Phi$ as nodes cluster or shape parameter shrinks — use polyharmonic splines or regularization ($\Phi + \epsilon I$) for stability.

## 7.12 References

- de Boor, C. (2001). *A Practical Guide to Splines*, revised ed. Springer.
- Fritsch, F. N. & Carlson, R. E. (1980). "Monotone piecewise cubic interpolation." *SIAM J. Numer. Anal.* 17(2).
- Hagan, P. S. & West, G. (2006). "Interpolation methods for curve construction." *Appl. Math. Finance* 13(2).
- Hagan, P. S. & West, G. (2008). "Methods for constructing a yield curve." *Wilmott*.
- Burden, R. L. & Faires, J. D. (2011). *Numerical Analysis*, 9th ed. Cengage. — Lagrange/Newton/divided differences.
- Trefethen, L. N. (2013). *Approximation Theory and Approximation Practice*. SIAM. — Chebyshev methods.
- Wendland, H. (2005). *Scattered Data Approximation*. Cambridge UP. — RBF theory.
- Wahba, G. (1990). *Spline Models for Observational Data*. SIAM. — smoothing splines.
- Gordon, W. J. & Wixson, R. E. (1978). "Quasi-interpolation with bivariate splines." — multivariate splines.
- Buhmann, M. D. (2003). *Radial Basis Functions: Theory and Implementations*. Cambridge UP.
- Durran, D. R. (2010). *Numerical Methods for Fluid Dynamics*, 2nd ed. Springer. — spectral methods.
