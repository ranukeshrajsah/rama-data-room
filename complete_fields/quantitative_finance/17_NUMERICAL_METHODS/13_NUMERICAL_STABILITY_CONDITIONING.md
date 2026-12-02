---
title: "13 — Numerical Stability, Conditioning, and Error Analysis"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/13_NUMERICAL_STABILITY_CONDITIONING.md
document_type: document
last_reviewed: 2026-11-30
rule_of_thumb: "a problem is well-conditioned if $\\kappa \\lesssim 1/\\varepsilon \\approx 4.5 \\times 10^{15}$ — but for practical accuracy, $\\kappa \\lesssim 10^6$ is desirable. Financial matrices (covariance, correlation, factor loadings) routinely have $\\kappa \\in [10^3, 10^8]$ — borderline."
---
# 13 — Numerical Stability, Conditioning, and Error Analysis

## 13.1 The condition number

The **condition number** of a problem measures its sensitivity to input perturbations. For a matrix $A$ and norm $\|\cdot\|$,

$$
\kappa(A) = \|A\| \, \|A^{-1}\| = \max_{x \ne 0} \frac{\|Ax\|}{\|x\|} \cdot \max_{y \ne 0} \frac{\|A^{-1}y\|}{\|y\|}.

$$

For the 2-norm, $\kappa_2(A) = \sigma_{\max}(A)/\sigma_{\min}(A)$ — the ratio of largest to smallest singular value. For SPD matrices, $\kappa_2(A) = \lambda_{\max}/\lambda_{\min}$. Common norms:

- $\kappa_1$: max absolute column sum of $A$ times max absolute column sum of $A^{-1}$ — easy to compute, standard for linear systems.
- $\kappa_\infty$: max absolute row sum — useful for row-scaled systems.
- $\kappa_2$: spectral — the most meaningful but requires SVD ($O(n^3)$).

**Rule of thumb:** a problem is well-conditioned if $\kappa \lesssim 1/\varepsilon \approx 4.5 \times 10^{15}$ — but for practical accuracy, $\kappa \lesssim 10^6$ is desirable. Financial matrices (covariance, correlation, factor loadings) routinely have $\kappa \in [10^3, 10^8]$ — borderline.



## 13.2 Forward and backward error

### 13.2.1 Forward error

The forward error is the actual error in the computed solution: $\|\hat x - x^*\|$. For linear systems,

$$
\frac{\|\hat x - x^*\|}{\|x^*\|} \le \kappa(A) \frac{\|E\|}{\|A\|} + O(\varepsilon^2),
$$

where $E$ is the backward error (the perturbation to $A$ and $b$ that makes $\hat x$ exact). The condition number amplifies the backward error — a backward-stable algorithm (small $E$) can still produce large forward error if $\kappa(A)$ is large.

### 13.2.2 Backward error

A backward-stable algorithm produces $\hat x$ such that $(A + E)\hat x = b + f$ with $\|E\|/\|A\| = O(\varepsilon)$ and $\|f\|/\|b\| = O(\varepsilon)$. LU with partial pivoting, Cholesky, QR, and SVD are all backward stable for their respective problem classes. Forward stability (small forward error) is *not* guaranteed for ill-conditioned problems — no algorithm can beat the condition number.

### 13.2.3 Residual vs. error

The residual $r = b - A\hat x$ satisfies $\|r\|/\|b\| = O(\varepsilon)$ for backward-stable methods, but $\|\hat x - x^*\|$ can be much larger when $\kappa(A)$ is large. **Iterative refinement** improves the forward error: compute $r = b - A\hat x$, solve $Ae = r$, update $\hat x \leftarrow \hat x + e$. Each refinement reduces the forward error by a factor of $\kappa(A)\varepsilon$ — for $\kappa < 1/\varepsilon$, one or two refinements achieve machine precision.

## 13.3 Catastrophic cancellation

Cancellation occurs when subtracting nearly equal numbers, losing significant digits. Example: computing $1 - \cos x$ for small $x$ — both terms ≈ 1, their difference ≈ $x^2/2$ loses $\sim 2\log_{10}(1/x)$ digits. For $x = 10^{-8}$, the result has only ~8 correct digits instead of 16.

**Remedies:**
- **Algebraic reformulation:** $1 - \cos x = 2\sin^2(x/2)$ — stable for small $x$.
- **Series expansion:** $e^x - 1 \approx x + x^2/2$ for small $x$.
- **Compensated summation (Kahan):** track the lost low-order bits and add them back — reduces summation error from $O(n\varepsilon)$ to $O(\varepsilon)$.
- **Double-double / quad precision:** use higher precision for critical computations.

**In finance:** cancellation is common in: implied volatility calculations (small time to expiry, deep ITM/OTM), yield curve bootstrapping (subtracting nearly equal discount factors), and covariance matrix computations (subtracting means from data).

## 13.4 Pivoting and scaling

### 13.4.1 Pivoting

Pivoting permutes rows/columns to improve numerical stability:

- **Partial pivoting (LU):** swap rows to put the largest element in the pivot position — bounds multipliers by 1, controls growth.
- **Complete pivoting:** search the entire submatrix — strongest guarantee, higher cost.
- ** rook pivoting:** compromise — search a row and column alternately.
- **Threshold pivoting:** partial pivoting with a threshold $\tau \in (0,1]$ — accept a pivot if it's within $\tau$ of the column maximum; faster but less stable.

For symmetric matrices, pivoting breaks symmetry — use Bunch–Kaufman pivoting for symmetric indefinite systems (preserves symmetry while controlling growth).

### 13.4.2 Scaling

Poorly scaled problems (variables with wildly different magnitudes) degrade accuracy. **Equilibration** scales rows and columns so that their norms are comparable:

$$
D_r A D_c,
$$

where $D_r$, $D_c$ are diagonal scaling matrices. For linear systems, scale so that $\max_j |a_{ij}| = 1$ for each row $i$ (row scaling) and $\max_i |a_{ij}| = 1$ for each column $j$ (column scaling). LAPACK's `dgeequ` computes these scalings. For optimization, scale variables so that typical magnitudes are $O(1)$ — improves condition number of Hessians and constraint matrices.

**In finance:** interest rates (~0.01–0.1), prices (~10–1000), vols (~0.01–1), times (~0.01–10) — vastly different scales. Always scale before solving.

## 13.5 Floating-point arithmetic

IEEE-754 double precision: 53-bit mantissa (~15.95 decimal digits), exponent range $\pm 1023$. Key properties:

- **Machine epsilon:** $\varepsilon = 2^{-52} \approx 2.22 \times 10^{-16}$ — the gap between 1 and the next representable number.
- **Unit roundoff:** $u = \varepsilon/2 \approx 1.11 \times 10^{-16}$ — half the gap.
- **Overflow/underflow:** results exceeding $\sim 10^{308}$ overflow to $\infty$; results below $\sim 10^{-308}$ underflow to 0 — dangerous in exponentials and log-likelihoods.
- **Denormals:** numbers below the normal range lose precision — flush-to-zero (FTZ) modes can improve performance but break correctness for some algorithms.
- **NaN/Inf:** propagate through arithmetic — always check for these in production code.

**Extended precision:** `long double` (80-bit on x86, ~18 decimal digits), `__float128` (quad precision, ~33 digits), arbitrary precision (MPFR, mpmath). Use for: critical accumulations, ill-conditioned problems, and validation of double-precision results.

## 13.6 Stability of specific algorithms

### 13.6.1 Linear algebra

- **LU with partial pivoting:** backward stable; forward error $\le \kappa(A) \cdot O(\varepsilon)$.
- **Cholesky:** backward stable for SPD; fails for indefinite — use Bunch–Kaufman or LDLᵀ.
- **QR:** backward stable for least squares; Householder preferred over MGS for ill-conditioned $A$.
- **SVD:** the gold standard — backward stable, handles rank deficiency, computes condition number directly.
- **Normal equations** $A^TAx = A^Tb$: **not recommended** — squares the condition number ($\kappa(A^TA) = \kappa(A)^2$); use QR or SVD instead.

### 13.6.2 Root-finding

- **Newton:** quadratic convergence but sensitive to initial guess; safeguard with bracketing.
- **Brent:** robust, superlinear, guaranteed convergence given a bracket.
- **Bisection:** linear but unconditionally stable — the safety net.

### 13.6.3 Optimization

- **Gradient descent:** stable but slow for ill-conditioned problems.
- **Newton:** quadratic near optimum; needs Hessian and good initial guess.
- **Quasi-Newton (BFGS):** superlinear, robust, no Hessian needed — the practical choice.
- **Interior-point:** polynomial convergence but sensitive to scaling and degeneracy.

### 13.6.4 Integration

- **Trapezoidal:** stable, second-order, spectral for periodic functions.
- **Simpson:** fourth-order, stable for smooth functions.
- **Gaussian quadrature:** spectral for analytic integrands, but nodes/weights must be computed accurately (use precomputed tables or `numpy.polynomial`).
- **Monte Carlo:** unconditionally stable, $O(N^{-1/2})$ regardless of conditioning.

## 13.7 Worked examples

### 13.7.1 Ill-conditioned covariance matrix

A covariance matrix $\Sigma$ with $\kappa(\Sigma) = 10^{10}$ (common in factor models with near-collinear factors). Computing $\Sigma^{-1}$ amplifies errors by $10^{10}$ — the inverse is meaningless. Remedies:

- **Eigenvalue clipping:** $\Sigma_{clip} = V \max(\Lambda, \lambda_{min}) V^T$ where $\lambda_{min} = 10^{-6} \lambda_{max}$ — preserves eigenvectors, floors small eigenvalues.
- **Shrinkage:** $\hat\Sigma = (1-\alpha)\Sigma + \alpha \frac{\mathrm{tr}(\Sigma)}{n} I$ — Ledoit–Wolf optimal $\alpha$.
- **Factor model:** $\Sigma = BFB^T + D$ — invert via Sherman–Morrison–Woodbury using the low-rank structure.

### 13.7.2 Catastrophic cancellation in bond pricing

Computing the yield $y$ from price $P$ and time $T$: $y = -\log P / T$. For $P = 0.9999$ and $T = 0.25$, $y \approx 0.0004$ — the log of a number near 1 loses precision. Remedy: use $\log(1 + x) \approx x - x^2/2$ for small $x$, or compute $-\log P$ via the series expansion.

### 13.7.3 Ill-conditioned Vandermonde system

Interpolating at equispaced nodes: the Vandermonde matrix has $\kappa \sim e^{cn}$ — for $n = 20$, $\kappa \sim 10^{10}$. Remedy: use Chebyshev nodes (reduces $\kappa$ to $O(n)$) or barycentric/Newton forms (avoid forming the Vandermonde system).

## 13.8 Practical guidelines

1. **Always check condition numbers** before solving — use LAPACK's `dgecon`/`dpocon` or compute $\kappa$ via SVD.
2. **Scale variables and equations** — equilibrate before solving.
3. **Use backward-stable algorithms** — LU with pivoting, QR, SVD, Cholesky (SPD only).
4. **Avoid normal equations** — use QR or SVD for least squares.
5. **Use compensated summation** for long accumulations.
6. **Reformulate to avoid cancellation** — algebraic identities, series expansions.
7. **Validate with residuals** — $\|b - Ax\|/\|b\|$ should be $O(\varepsilon)$; if not, the algorithm or conditioning is the problem.
8. **Use iterative refinement** when forward error matters.
9. **Test edge cases** — near-singular matrices, extreme parameter values, boundary conditions.
10. **Document precision requirements** — know when double precision suffices and when quad precision is needed.

## 13.9 References

- Higham, N. J. (2002). *Accuracy and Stability of Numerical Algorithms*, 2nd ed. SIAM. — the definitive text.
- Trefethen, L. N. & Bau, D. (1997). *Numerical Linear Algebra*. SIAM.
- Golub, G. H. & Van Loan, C. F. (2013). *Matrix Computations*, 4th ed. — condition numbers, stability.
- Demmel, J. W. (1997). *Applied Numerical Linear Algebra*. SIAM.
- Knuth, D. E. (1997). *The Art of Computer Programming*, Vol. 2: Seminumerical Algorithms, 3rd ed. — floating-point, error analysis.
- Goldberg, D. (1991). "What every computer scientist should know about floating-point arithmetic." *ACM Comput. Surv.* 23(1).
- IEEE 754-2019. *IEEE Standard for Floating-Point Arithmetic*.
- Muller, J.-M. et al. (2018). *Handbook of Floating-Point Arithmetic*, 2nd ed. Birkhäuser.
- Kahan, W. (1965). "Pracniques: further remarks on reducing truncation errors." *Commun. ACM* 8(1). — compensated summation.
