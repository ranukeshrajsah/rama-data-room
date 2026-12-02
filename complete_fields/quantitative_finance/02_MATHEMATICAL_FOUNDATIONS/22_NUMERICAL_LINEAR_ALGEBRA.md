---
title: Numerical Linear Algebra for Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/02_MATHEMATICAL_FOUNDATIONS/22_NUMERICAL_LINEAR_ALGEBRA.md
document_type: document
last_reviewed: 2026-11-30
---
# Numerical Linear Algebra for Quantitative Finance

## 1. Introduction

Numerical linear algebra is the computational backbone of quantitative finance. Every pricing engine, calibration routine, risk calculation, and portfolio optimization reduces at its core to solving systems of linear equations, computing eigenvalues and singular values of large matrices, or applying fast matrix decompositions to structured operators. A covariance matrix of 5,000 assets, an implied-volatility calibration Jacobian, a finite-difference operator on a two-dimensional PDE grid, and the Hessian of a portfolio objective are all instances of the same underlying linear-algebraic problems. This document covers the theory and algorithms actually used in production: matrix decompositions (LU, Cholesky, QR, eigendecomposition, SVD), conditioning and backward error analysis, iterative methods for large sparse systems, structured matrices (covariance, Toeplitz, sparse, low-rank), least-squares problems and regularization, and the numerical linear algebra of Monte Carlo, PDE, and calibration workloads.

## 2. Matrix Decompositions

### 2.1 LU Decomposition

Every matrix $A \in \mathbb{R}^{n \times n}$ with nonzero leading principal minors admits a factorization $A = LU$ where $L$ is unit lower triangular and $U$ is upper triangular. With partial pivoting (row exchanges encoded in a permutation matrix $P$), $PA = LU$ exists for any nonsingular $A$. Solving $Ax = b$ reduces to two triangular solves: $Ly = Pb$ then $Ux = y$, each $O(n^2)$ after the $O(n^3/3)$ factorization. LU with partial pivoting is backward stable: the computed solution solves a nearby system $(A + E)x = b$ with $\|E\|/\|A\| = O(u)$ where $u \approx 2.2 \times 10^{-16}$ is machine epsilon. In practice, dense LU is used for moderate systems ($n \lesssim 10^4$) and as a building block inside larger algorithms (QR via Householder is more stable but slower).

### 2.2 Cholesky Decomposition

A symmetric positive definite (SPD) matrix $A$ has a unique factorization $A = LL^T$ with $L$ lower triangular having positive diagonal. Cholesky is roughly twice as fast as LU for SPD matrices ($n^3/6$ flops vs $2n^3/3$) and is the method of choice whenever the matrix is a covariance or Gram matrix — which is to say, almost everywhere in finance. Key properties:

- **Existence test**: the algorithm fails (negative square root) iff $A$ is not positive definite — a free positive-definiteness test.
- **Sampling**: if $A = LL^T$ is a covariance matrix, $LZ$ for $Z \sim N(0,I)$ is a sample from $N(0,A)$; Cholesky is the standard way to generate correlated Gaussian factors.
- **Square root**: $L$ is the matrix square root used in principal-component simulation and in solving $A^{1/2}x = b$.
- **Stability**: Cholesky is backward stable for SPD matrices, but requires the matrix to be numerically positive definite; near-singular covariances need jitter ($A + \epsilon I$) or pivoted variants.

For a correlation matrix $R$ (SPD, unit diagonal), Cholesky gives the **one-factor-at-a-time** construction of correlated normals: the $i$-th asset's factor loading is the $i$-th row of $L$.

### 2.3 QR Decomposition

$A = QR$ with $Q$ orthogonal ($Q^TQ = I$) and $R$ upper triangular. Computed by Householder reflections (most stable, $2n^3$ flops but small constant) or modified Gram–Schmidt (faster, $2n^2 m$ for $n \times m$, but less stable in classical form; reorthogonalization fixes it). QR solves least-squares problems: for $Ax \approx b$ overdetermined, $Rx = Q^Tb$ is the normal-equations-free solution, avoiding the condition-number squaring of the normal equations $A^TAx = A^Tb$. QR with column pivoting handles rank-deficient matrices. In finance: QR is the basis of orthogonal polynomial methods in interest-rate curve fitting, of Gram–Schmidt in the Gram–Schmidt... of factor extraction, and of Householder-based eigenvalue algorithms.

### 2.4 Eigendecomposition and Schur Decomposition

For a diagonalizable matrix $A = V\Lambda V^{-1}$ with eigenvalues $\lambda_i$ and eigenvector matrix $V$. The **Schur decomposition** $A = QTQ^*$ with $Q$ orthogonal and $T$ upper triangular (real Schur for real matrices, quasi-triangular with $2\times2$ blocks for complex pairs) exists for every square matrix and is what numerical algorithms actually compute. The **QR algorithm** — iterating $A_k = Q_k R_k$, $A_{k+1} = R_k Q_k$ — converges to Schur form; with shifts (Wilkinson, Hessenberg reduction) it is the workhorse of dense eigenvalue computation ($\sim 25n^3$ flops). For symmetric matrices, the **symmetric QR / divide-and-conquer** algorithms compute all eigenvalues and eigenvectors; eigenvalues are real and eigenvectors orthogonal, computable to high relative accuracy even for clustered eigenvalues.

### 2.5 Singular Value Decomposition

Every $A \in \mathbb{R}^{m \times n}$ has $A = U\Sigma V^T$ with $U \in \mathbb{R}^{m\times m}$, $V \in \mathbb{R}^{n\times n}$ orthogonal and $\Sigma = \mathrm{diag}(\sigma_1 \ge \sigma_2 \ge \cdots \ge 0)$. The singular values satisfy $\sigma_i = \sqrt{\lambda_i(A^TA)}$ and $\sigma_1 = \|A\|_2$ (spectral norm). SVD is the most important decomposition in computational finance:

- **Pseudo-inverse**: $A^+ = V\Sigma^+ U^T$ with $\Sigma^+$ inverting nonzero singular values — the minimum-norm least-squares solution, the basis of regularized calibration.
- **Low-rank approximation**: Eckart–Young theorem — the rank-$k$ truncation $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$ is the best rank-$k$ approximation in spectral and Frobenius norms. This powers PCA of covariance matrices, proper orthogonal decomposition of yield curves, and low-rank factor models for large portfolios.
- **Condition number**: $\kappa_2(A) = \sigma_1/\sigma_n$ measures sensitivity; for covariance matrices the condition number can exceed $10^6$, making naive inversion dangerous.
- **Structure**: computing SVD of an $m \times n$ matrix costs $O(mn\min(m,n))$; for tall-skinny or wide matrices, computing the SVD of the smaller Gram matrix $A^TA$ or $AA^T$ is faster.

### 2.6 Specialized Decompositions

- **Cholesky with pivoting / LDL^T**: for symmetric indefinite matrices, $A = LDL^T$ with $D$ diagonal (Bunch–Parlett) avoids square roots and works when Cholesky fails.
- **Bunch–Kaufman**: stable $LDL^T$ for symmetric indefinite — used in quadratic programming KKT systems.
- **Hessenberg reduction**: first step of the QR eigenvalue algorithm; $O(n^3)$.
- **QZ algorithm**: generalized eigenvalues for matrix pencils $Ax = \lambda Bx$ — used in solving generalized Riccati equations for LQ control problems in portfolio optimization.
- **Kronecker structure**: covariance matrices of the form $A \otimes B$ (space-time separable) admit efficient eigendecomposition; used in multi-asset term-structure models.

## 3. Conditioning and Error Analysis

### 3.1 Condition Numbers

The **condition number** of a problem measures sensitivity of the output to perturbations in the input, independent of the algorithm. For a matrix $A$, $\kappa_p(A) = \|A\|_p \|A^{-1}\|_p$ for the operator norms $p = 1, 2, \infty$. $\kappa_2(A) = \sigma_1(A)/\sigma_n(A) = |\lambda_1|/|\lambda_n|$ for SPD matrices. A matrix is **ill-conditioned** when $\kappa$ is large; solving $Ax = b$ then amplifies input errors by up to $\kappa$. For a covariance matrix $\Sigma$ with eigenvalues spanning decades (typical: market factor eigenvalue $\sim 10^3$ times idiosyncratic), $\kappa(\Sigma)$ can be $10^4$–$10^6$, so computing $\Sigma^{-1}$ or $\Sigma^{-1/2}$ loses 4–6 digits of the 16 available — often unacceptable.

### 3.2 Backward Error Analysis

Numerical algorithms are analyzed by **backward error**: the computed solution $\hat x$ of $Ax = b$ is the exact solution of a perturbed problem $(A + E)\hat x = b + f$ with small $\|E\|, \|f\|$. The **backward stability** of LU/Cholesky/QR means $\|E\|/\|A\| = O(u)$, so the forward error satisfies
$$\frac{\|\hat x - x\|}{\|x\|} \le \kappa(A) \cdot O(u) \cdot \left(1 + \frac{\|b\|}{\|A\|\,\|x\|}\right).$$
The factor $\kappa(A)$ is unavoidable — it is a property of the problem, not the algorithm. This is why **regularization** (truncated SVD, Tikhonov $\lambda I$ damping, ridge regression) is essential: it trades bias for variance by restricting the solution to the well-conditioned subspace.

### 3.3 Forward vs. Backward Stability in Finance

- **Covariance inversion**: $\Sigma^{-1}$ for a sample covariance of $n$ assets estimated from $T$ observations has condition number inflated by the ratio of largest to smallest sample eigenvalue; Ledoit–Wolf shrinkage $\hat\Sigma = (1-\alpha)S + \alpha F$ (toward a structured target $F$) reduces condition number at the cost of bias — the analytic foundation of shrinkage estimators.
- **Implied volatility inversion**: the map price $\to$ implied vol has condition number $1/(\nu \sqrt{T})$ where $\nu$ is vega; deep out-of-the-money options have tiny vega, so implied vol is hypersensitive to price errors — the reason quote filtering and smoothing are mandatory.
- **PDE discretization**: the discrete operator inherits the conditioning of the continuous problem; for parabolic PDEs the condition number grows like $O(1/h^2)$ in grid spacing $h$, requiring iterative solvers with preconditioning rather than direct methods for fine grids.

## 4. Iterative Methods for Large Systems

### 4.1 Stationary Iterations

The simplest iterative methods split $A = M - N$ and iterate $x_{k+1} = M^{-1}(N x_k + b)$. Convergence requires the spectral radius $\rho(M^{-1}N) < 1$. Examples: Jacobi ($M = \mathrm{diag}(A)$), Gauss–Seidel ($M$ = lower triangle + diagonal), SOR (successive over-relaxation, $M = D/\omega + L$). These converge only for diagonally dominant or symmetric positive definite matrices with suitable splitting — rarely satisfied for dense financial matrices, but effective for sparse PDE discretizations.

### 4.2 Krylov Subspace Methods

Krylov methods build the space $\mathcal{K}_k(A, b) = \mathrm{span}\{b, Ab, \ldots, A^{k-1}b\}$ and seek the best approximation within it.

- **Conjugate Gradient (CG)**: for SPD $A$, minimizes the $A$-norm of the error over $\mathcal{K}_k$; converges in at most $n$ steps (exact arithmetic) and typically $O(\sqrt{\kappa})$ iterations. The workhorse for SPD systems — used in PDE solves, Gaussian-process regression (kernel matrix is SPD), and normal-equation-free least squares.
- **MINRES**: for symmetric indefinite $A$; minimizes residual norm.
- **GMRES**: for general nonsymmetric $A$; minimizes residual over the Krylov space, restarting after $m$ iterations to bound memory. Used for nonsymmetric PDE discretizations and general linear systems.
- **BiCGSTAB, QMR, TFQMR**: transpose-free variants for nonsymmetric systems where full orthogonalization is too expensive.

Convergence depends on eigenvalue clustering, not just condition number: CG converges fast when eigenvalues cluster into a few groups. **Preconditioning** — solving $M^{-1}Ax = M^{-1}b$ with $M \approx A$ — clusters eigenvalues and is essential in practice. Preconditioners: diagonal (Jacobi), incomplete Cholesky/ILU, SSOR, algebraic multigrid, and domain-specific ones (e.g., for PDEs, geometric multigrid is optimal with $O(n)$ complexity).

### 4.3 Iterative Refinement

Given an approximate solver (e.g., single precision or iterative), compute residual $r = b - A\hat x$, solve $A\Delta = r$, update $x \leftarrow \hat x + \Delta$. Iterative refinement recovers full accuracy from a low-precision factorization — used to get double-precision results from single-precision Cholesky, and to polish iterative solutions.

## 5. Structured Matrices in Finance

### 5.1 Covariance and Correlation Matrices

A covariance matrix $\Sigma$ is symmetric positive semidefinite (PSD); a correlation matrix adds unit diagonal. Properties exploited numerically:

- **Factor structure**: $\Sigma = FF^T + D$ (factor model) reduces storage from $O(n^2)$ to $O(nk)$ and speeds matrix-vector products — the basis of multi-factor risk models ( Barra-style ) and of fast Monte Carlo for large portfolios.
- **Nearest correlation matrix**: when a sample correlation matrix is not PSD (due to missing data or asynchronous prices), the fix is the nearest PSD matrix in Frobenius norm — a convex SDP solved by alternating projections (Higham's algorithm).
- **Shrinkage**: $\hat\Sigma_\alpha = (1-\alpha)S + \alpha \mu I$ or toward a single-index target; optimal $\alpha$ estimated by minimizing expected Frobenius loss (Ledoit–Wolf, Oracle Approximating Shrinkage). Shrinkage is the single most important numerical fix for portfolio optimization — unshrunk sample covariances produce extreme weights (the "error maximization" property of Markowitz).

### 5.2 Toeplitz and Circulant Matrices

A **Toeplitz matrix** has constant diagonals: $T_{ij} = t_{i-j}$ — covariance of a stationary time series, covariance of stationary Gaussian processes, autocorrelation matrices. **Circulant matrices** (each row a cyclic shift) are diagonalized by the FFT: $C = F^* \Lambda F$ where $F$ is the DFT matrix. Circulant embedding embeds a Toeplitz covariance into a circulant one of double size, enabling $O(n \log n)$ simulation of stationary Gaussian processes (Davies–Harte method) — the standard fast method for simulating long memory processes, term-structure curves, and spatial random fields.

### 5.3 Sparse Matrices

PDE discretizations (finite differences, finite elements) produce sparse matrices with $O(n)$ nonzeros regardless of $n$. Sparse direct solvers (SuperLU, UMFPACK, CHOLMOD) exploit fill-reducing orderings (AMD, nested dissection); sparse iterative methods (CG, GMRES with sparse matvec) avoid factorization entirely. In finance: sparse Jacobian/Hessian in calibration, sparse finite-element discretization of high-dimensional PDEs (sparse grids), and sparse precision matrices in graphical models of credit networks.

### 5.4 Low-Rank and Hierarchically Structured Matrices

Kernel matrices from Gaussian processes, covariance matrices of large factor models, and discretized integral operators often have numerically low rank: singular values decay exponentially or super-algebraically. **Hierarchical matrices** ($\mathcal{H}$-matrices, Hackbusch) exploit this with $O(n \log n)$ storage and matvec; **HODLR** and **HSS** formats give fast approximate arithmetic for covariance matrices of size $10^5$–$10^6$ — the enabling technology for large-scale spatial/temporal covariance and for covariance operators in infinite-dimensional models.

## 6. Least Squares and Regularization

### 6.1 The Least-Squares Problem

For $A \in \mathbb{R}^{m \times n}$, $b \in \mathbb{R}^m$, minimize $\|Ax - b\|_2$. If $A$ has full column rank, the unique solution is $x = (A^TA)^{-1}A^Tb$ (normal equations) — but forming $A^TA$ squares the condition number, so QR or SVD is preferred. If $A$ is rank-deficient, infinitely many solutions exist; the **minimum-norm** solution is $x = A^+b$ via SVD. Weighted least squares $\min \|W(Ax - b)\|$ handles heteroskedasticity; iteratively reweighted least squares (IRLS) solves robust regression (Huber, Tukey) by reweighting — the standard method for robust calibration and for $L^1$ problems via linear programming.

### 6.2 Regularization

Ill-posed inverse problems (calibration, implied density extraction, deconvolution) require regularization:

- **Tikhonov (ridge)**: $\min_x \|Ax - b\|^2 + \lambda \|x\|^2$; solution $(A^TA + \lambda I)^{-1}A^Tb$; parameter $\lambda$ chosen by discrepancy principle, L-curve, or GCV.
- **Truncated SVD**: keep singular values above threshold $\tau$; filter factors $\sigma_i^2/(\sigma_i^2 + \lambda)$ smooth the cutoff.
- **Total variation / smoothness penalties**: penalize derivatives rather than the solution itself — used for implied-volatility surface smoothing and for local-volatility calibration where the surface should be smooth but not small.
- **Early stopping**: iterative methods (CG, gradient descent) regularize by stopping before convergence — the iteration count plays the role of $\lambda$.
- **LASSO / sparse recovery**: $\min \|Ax-b\|^2 + \lambda\|x\|_1$ promotes sparsity — used for selecting factors in large models and for sparse portfolio constraints.

The **discrepancy principle** chooses $\lambda$ so the residual norm equals the noise level — the theoretically justified choice when the noise magnitude is known (bid-ask spread, quote uncertainty). The **L-curve** (log-log plot of residual vs. solution norm) gives a practical heuristic; its corner balances fit and smoothness.

### 6.3 Application: Calibrating a Local Volatility Surface

The calibration problem: given $N$ option prices $C_i^{mkt}$ with strikes $K_i$, maturities $T_i$, find a local volatility surface $\sigma(K,T)$ such that model prices match. The forward map is nonlinear and compact; the Jacobian $J_{ij} = \partial C_i / \partial \sigma_j$ is computed by finite differences or adjoint methods. Tikhonov regularization with a smoothness penalty on $\partial_{KK}\sigma$, $\partial_{TT}\sigma$ yields a well-posed problem; the regularization parameter is chosen by discrepancy principle using the bid-ask spread as noise level. In practice, calibration is done in stages: fit a parametric stochastic-volatility model (Heston, ~5 parameters) first, then calibrate a local-volatility correction or a spline residual. This staged approach exploits the low condition number of the parametric fit and reserves the expensive regularized surface calibration for the residual.

## 7. Eigenvalue Problems in Finance

### 7.1 Portfolio Optimization as a Generalized Eigenvalue Problem

The **maximum Sharpe ratio portfolio** solves $\max_w \frac{w^T\mu}{\sqrt{w^T\Sigma w}}$ subject to $\sum w_i = 1$. Without the budget constraint, the first-order condition gives $\Sigma w \propto \mu$, i.e., $w \propto \Sigma^{-1}\mu$ — the tangency portfolio. With constraints, the problem becomes a quadratic program. The **minimum-variance portfolio** is $w \propto \Sigma^{-1}\mathbf{1}$. When $\mu$ is replaced by the vector of expected returns, the solution involves $\Sigma^{-1}$; when the constraint set is an ellipsoid, the solution is a generalized eigenvalue problem $\Sigma w = \lambda B w$.

The **capital market line / efficient frontier** is parametrized by the risk-aversion parameter $\gamma$ in $\max_w w^T\mu - \frac{\gamma}{2}w^T\Sigma w$, giving $w^* = \frac{1}{\gamma}\Sigma^{-1}\mu$. For large $n$, computing $\Sigma^{-1}\mu$ by Cholesky solve is $O(n^3)$ once plus $O(n^2)$ per right-hand side — feasible for $n \sim 10^4$ but requiring factor models for $n \sim 10^5$.

### 7.2 PCA and Factor Models

Eigen-decompose $\Sigma = V\Lambda V^T$; the first $k$ eigenvectors are the principal components (PCs), explaining $\sum_{i=1}^k \lambda_i / \sum_i \lambda_i$ of variance. For equity returns, PC1 (market) explains ~30%, PC2 (size) ~10%, and the spectrum decays like a power law — the basis of statistical arbitrage, risk decomposition, and factor-based covariance cleaning (keep top $k$ eigenvalues, shrink or discard the rest — the **Marchenko–Pastur** law predicts the noise eigenvalue distribution when $n/T$ is not small, giving a principled cutoff). For yield curves, PCA on daily curve changes yields level/slope/curvature explaining >99% of variance — the foundation of the **Hull–White / Litterman** three-factor models and of curve simulation via factor SDEs.

### 7.3 Generalized Eigenvalues in Control and Hedging

The **algebraic Riccati equation** $A^TP + PA - PBR^{-1}B^TP + Q = 0$ arises in LQ portfolio optimization (Merton's problem with transaction costs) and in $H^\infty$ robust hedging. Solving it reduces to a generalized eigenvalue problem via the Hamiltonian matrix; the stabilizing solution is the one with eigenvalues in the left half-plane. Numerical solution via the **QZ algorithm** (generalized Schur) or via the **structured doubling algorithm** (structure-preserving, $O(n^3)$) is standard.

## 8. Numerical Linear Algebra of Monte Carlo

### 8.1 Covariance Sampling

To simulate correlated Gaussian factors $Z \sim N(0, \Sigma)$: compute Cholesky $\Sigma = LL^T$ once ($O(n^3)$), then each sample is $Z = L\varepsilon$ with $\varepsilon \sim N(0,I)$ — $O(n^2)$ per sample, or $O(nk)$ if a rank-$k$ factor approximation $\Sigma \approx FF^T$ is used. For $n = 10^4$ assets and $10^6$ paths, Cholesky once + matvec per path is the standard approach; eigen-decomposition-based sampling $Z = V\Lambda^{1/2}\varepsilon$ is equivalent and allows truncation to top factors.

### 8.2 Sparse Matrix-Vector Products

In Monte Carlo for large portfolios, the payoff depends on asset returns through sparse exposures (each option depends on few underlyings, each trade on few assets). Representing exposures as sparse matrices and doing matrix-free matvecs avoids $O(n^2)$ dense operations — critical for XVA, wrong-way risk, and large-basket options.

### 8.3 Quasi-Monte Carlo and Lattice Rules

QMC replaces pseudo-random numbers with low-discrepancy sequences (Sobol, Halton, lattice rules) achieving $O((\log N)^d/N)$ error for smooth integrands vs. $O(N^{-1/2})$ for MC. Implementation requires direction numbers and digital shifts; effective dimension reduction (Brownian bridge, PCA ordering of factors) is essential because QMC degrades in high nominal dimension — the effective dimension of financial payoffs is typically 5–20 even when the nominal dimension is 1000. Linear algebra enters through the PCA reordering: simulate factors in order of decreasing eigenvalue so early QMC coordinates carry the most variance.

## 9. Numerical Linear Algebra of PDE Methods

### 9.1 Discretization and Sparse Systems

The Black–Scholes PDE $\partial_t V + \frac12\sigma^2 S^2 \partial_{SS}V + rS\partial_S V - rV = 0$ discretized on an $N_S \times N_t$ grid gives a sparse system of $O(N_S N_t)$ equations with $O(1)$ nonzeros per row (five-point stencil). For one-dimensional problems, the tridiagonal structure allows $O(n)$ Thomas algorithm solves; for two-factor models (Heston, local-stochastic vol) the pentadiagonal/block structure calls for sparse direct or multigrid solvers. **ADI (alternating direction implicit)** schemes split the 2D operator into 1D tridiagonal solves, reducing 2D problems to sequences of tridiagonal solves — the standard method for Heston and Bates PDEs.

### 9.2 The CFL Condition and Stability

Explicit schemes for parabolic PDEs require $\Delta t \le C\Delta x^2$ (diffusion stability); implicit schemes (Crank–Nicholson, backward Euler) are unconditionally stable but require solving sparse systems. Crank–Nicholson is second-order in time and space but can produce oscillations for nonsmooth payoffs; Rannacher smoothing (a few implicit Euler half-steps) fixes this. The choice between explicit (fast per step, many steps) and implicit (slow per step, few steps) is a linear-algebra trade-off: explicit schemes have $O(1)$ work per step but $O(n^2)$ steps; implicit have $O(n)$ work per step (tridiagonal) but $O(n)$ steps — implicit wins for fine grids.

### 9.3 Sparse Grids and High Dimensions

For basket options on $d$ underlyings or for American options with many factors, tensor-product grids are infeasible ($n^d$ points). **Sparse grids** (Smolyak construction) reduce to $O(n \log^{d-1} n)$ points while preserving accuracy for smooth payoffs; combined with Monte Carlo or PDE hybrid methods (e.g., PIDE for jump models with sparse-grid quadrature in the jump dimension), they handle moderate dimensions ($d \le 10$). For higher dimensions, the curse of dimensionality is circumvented by Monte Carlo or by low-rank/tensor-train approximations of the value function.

## 10. Accuracy, Stability, and Complexity Summary

| Operation | Complexity | Stability | Finance use |
|---|---|---|---|
| Dense LU | $O(n^3)$ | Backward stable | Small dense solves |
| Cholesky | $O(n^3/6)$ | Backward stable, requires SPD | Covariance, sampling |
| QR (Householder) | $O(n^2 m)$ | Backward stable | Least squares, orthogonalization |
| Eigendecomposition | $O(n^3)$, ~$25n^3$ for QR algo | Sensitive to non-normality | PCA, factor models, stability |
| SVD | $O(mn\min(m,n))$ | Backward stable | Pseudo-inverse, low-rank, regularization |
| CG (SPD) | $O(\sqrt{\kappa}\cdot n \cdot \mathrm{nnz})$ | Stable with SPD | PDE, GP regression |
| GMRES | $O(k \cdot n \cdot \mathrm{nnz})$ | Stable | General sparse systems |
| FFT-based circulant | $O(n \log n)$ | Stable | Stationary process simulation |
| Sparse direct | $O(n^{3/2})$–$O(n^2)$ | Stable | 2D/3D PDE |

## 11. Further Reading

- Golub & Van Loan, *Matrix Computations* — the definitive numerical linear algebra reference.
- Trefethen & Bau, *Numerical Linear Algebra* — clear, modern treatment with emphasis on stability.
- Higham, *Accuracy and Stability of Numerical Algorithms* — error analysis, condition numbers, iterative refinement.
- Strang, *Introduction to Linear Algebra* and *Computational Science and Engineering* — accessible treatment with applications.
- Ledoit & Wolf, "A well-conditioned estimator for large-dimensional covariance matrices" (2004) — shrinkage theory.
- Higham, "Computing the nearest correlation matrix" (2002) — alternating projections for PSD projection.
- Tavella & Randall, *Pricing Financial Instruments: The Finite Difference Method* — PDE discretization and linear solvers.
- Glasserman, *Monte Carlo Methods in Financial Engineering* — QMC, covariance sampling, variance reduction.

## 12A. Advanced Topics and Worked Derivations

### 12A.1 The QR Algorithm for Eigenvalues

The Francis double-shift QR algorithm is the standard dense eigensolver. After reducing $A$ to upper Hessenberg form $H$ (via Householder similarity transformations, $O(n^3)$), the algorithm iterates
$$H_k = Q_k R_k, \qquad H_{k+1} = R_k Q_k = Q_k^T H_k Q_k,$$
which preserves eigenvalues (similarity) and drives subdiagonal entries to zero, converging to quasi-triangular Schur form. Wilkinson shifts (eigenvalues of the trailing $2\times2$ block) accelerate convergence cubically near the end. Each iteration costs $O(n^2)$ for the QR step on Hessenberg form plus $O(n)$ for bulge chasing; total cost ~$O(n^3)$ with a modest constant, and eigenvectors are accumulated via the product of all orthogonal transformations. For symmetric tridiagonal matrices (arising after tridiagonalization of symmetric $A$), the **QL/QR algorithm with implicit shifts** is even faster and is the basis of LAPACK's `syevd`/`heevd`. Eigenvalue **perturbation theory**: for non-normal matrices, eigenvalues can be hypersensitive — a perturbation $E$ moves eigenvalue $\lambda_i$ by at most $\kappa(\lambda_i)\|E\|$ where the eigenvalue condition number $\kappa(\lambda_i) = 1/|y_i^* x_i|$ involves the angle between left and right eigenvectors. For normal matrices (symmetric, unitary) eigenvalues are perfectly conditioned; for highly non-normal matrices (typical of convection-dominated PDE discretizations and of some credit-network generators) small data errors produce large eigenvalue errors — a warning for stability analysis via eigenvalues of non-normal Jacobians.

### 12A.2 Incomplete Factorizations and Preconditioning

**Incomplete Cholesky (IC)** computes $A \approx LL^T$ keeping only the sparsity pattern of $A$ (or a superset), dropping fill-in; used as preconditioner $M = LL^T$ for SPD systems. **ILU(0)** similarly for nonsymmetric $A$. The quality of the preconditioner determines Krylov convergence: for a 2D Poisson problem, IC(0)-CG converges in $O(\sqrt{n})$ iterations vs. $O(n)$ for Jacobi-CG; **algebraic multigrid (AMG)** achieves $O(1)$ iterations (optimal $O(n)$ complexity) by coarsening based on matrix graph rather than geometry — essential for unstructured meshes in basket-option PDEs and for the huge sparse systems of XVA exposures. **Domain decomposition** (Schwarz methods) splits the domain into subdomains solved in parallel with interface conditions — the parallelization strategy for cluster-based pricing engines.

### 12A.3 The Marchenko–Pastur Law and Optimal Shrinkage

For a sample covariance matrix $S = \frac{1}{T}XX^T$ with $X \in \mathbb{R}^{n \times T}$ i.i.d. entries of variance $\sigma^2$, as $n, T \to \infty$ with $n/T \to c \in (0,1)$, the empirical eigenvalue distribution converges to the **Marchenko–Pastur law** with density
$$p(\lambda) = \frac{1}{2\pi c\sigma^2\lambda}\sqrt{(\lambda_+ - \lambda)(\lambda - \lambda_-)}, \qquad \lambda_\pm = \sigma^2(1 \pm \sqrt{c})^2,$$
supported on $[\lambda_-, \lambda_+]$. When $c$ is not small (e.g., $n = 500$ assets, $T = 1000$ days → $c = 0.5$), the sample eigenvalues are heavily distorted: the largest sample eigenvalue overestimates the true top eigenvalue, and eigenvectors are inconsistent (the ``eigenvector overlap'' problem). **Optimal shrinkage** (Ledoit–Wolf, and the nonlinear shrinkage of Ledoit–Wolf 2012/2020) estimates the oracle shrinkage intensities from the sample spectrum itself, achieving near-oracle performance without knowing the true covariance. In practice: for equity universes with $n/T \approx 0.3$–$0.8$, nonlinear shrinkage is the recommended default; for $n/T < 0.1$ simple linear shrinkage toward a factor target suffices. The MP law also gives the **optimal number of factors**: eigenvalues within $[\lambda_-, \lambda_+]$ are consistent with pure noise and should be discarded or shrunk.

### 12A.4 Tensor Decompositions for Multi-Asset Problems

When the state is multi-dimensional — e.g., a volatility surface $\sigma(K,T)$ or a correlation tensor $C_{ij}(t)$ — matrix methods extend to **tensor decompositions**. The **CANDECOMP/PARAFAC (CP)** decomposition writes a tensor as a sum of rank-one terms $\sum_{r=1}^R a_r \circ b_r \circ c_r$; the **Tucker decomposition** writes it as a core tensor multiplied by factor matrices along each mode. For volatility surfaces, a low-rank Tucker model $\sigma(K,T) \approx \sum_{i,j} g_{ij} u_i(K) v_j(T)$ with $3 \times 3$ or $5 \times 5$ core captures the surface with far fewer parameters than a full spline — useful for calibration and for interpolation between quoted strikes/maturities. For correlation matrices of large baskets, the **Kronecker product structure** $\Sigma = A \otimes B$ (e.g., sector × asset) reduces $O(n^2)$ parameters to $O(n_1^2 + n_2^2)$ — used in multi-asset basket options and in spatial-temporal covariance models.

### 12A.5 Randomized Numerical Linear Algebra

For matrices too large for exact decompositions ($n \gtrsim 10^5$), **randomized algorithms** approximate the dominant subspace: draw a Gaussian test matrix $\Omega \in \mathbb{R}^{n \times (k+p)}$, form $Y = A\Omega$, compute QR of $Y$, project $B = Q^T A$, and SVD $B$ — cost $O(nk^2)$ vs. $O(n^3)$ exact, with near-optimal accuracy when singular values decay. This is the standard approach for PCA of massive covariance matrices, for randomized range finders in kernel methods, and for sketching in large-scale least squares (the **Blendenpik** algorithm). Randomized SVD with $k + p$ oversampling ($p \approx 10$) gives accuracy within a few percent of exact SVD at orders-of-magnitude lower cost — the enabling technology for real-time risk on million-asset portfolios.

## 12B. Practical Numerical Recipes

### 12B.1 Cholesky Sampling of Correlated Returns

Given daily returns covariance $\Sigma$ ($n \times n$): (1) clean $\Sigma$ — project to nearest correlation matrix if needed, apply shrinkage; (2) compute Cholesky $L$; (3) for each Monte Carlo path, draw $\varepsilon \sim N(0,I_n)$ and set returns $= L\varepsilon$; (4) for antithetic variates, also use $-\varepsilon$. For $n = 1000$, Cholesky costs $\sim 10^9/6 \approx 1.7 \times 10^8$ flops once; each path costs $n^2 = 10^6$ flops for the matvec — $10^4$ paths cost $10^{10}$ flops, feasible in seconds on modern hardware with BLAS-optimized matvec. If only top-$k$ factors matter, use eigendecomposition and truncate at $k = 50$: matvec cost drops to $2nk = 10^5$ per path.

### 12B.2 Solving a Sparse PDE System

For a 2-factor Heston PDE on a $200 \times 100$ grid ($20,000$ unknowns): assemble the sparse matrix $A$ (pentadiagonal, ~$5 \times 20,000 = 10^5$ nonzeros); solve with BiCGSTAB preconditioned by ILU(0) or with GMRES(50) — typical convergence in $100$–$300$ iterations, each costing $O(\mathrm{nnz}) = O(10^5)$ flops → $3 \times 10^7$ flops per time step, $100$ time steps → $3 \times 10^9$ flops total, seconds on a single core. ADI splitting reduces to tridiagonal solves: $200$ unknowns per line, Thomas algorithm $O(200)$ per line, $100$ lines per direction → $2 \times 100 \times 200 = 4 \times 10^4$ flops per time step — a factor of $10^3$ speedup, at the cost of splitting error $O(\Delta t^2)$ which is usually acceptable.

### 12B.3 Regularized Calibration Workflow

For a stochastic-volatility model calibration to 200 options: (1) parameterize $\theta = (v_0, \kappa, \theta_{var}, \sigma_{vol}, \rho)$; (2) compute model prices by FFT (Lewis formula) or PDE; (3) compute Jacobian $J$ by finite differences ($5$ extra price evaluations per parameter); (4) solve the regularized normal equations $(J^T W J + \lambda I)\Delta\theta = J^T W r$ where $W$ weights by inverse bid-ask variance; (5) update $\theta \leftarrow \theta + \Delta\theta$; iterate until convergence. The Levenberg–Marquardt damping $\lambda$ adapts: large $\lambda$ (steepest descent) far from solution, small $\lambda$ (Gauss–Newton) near convergence. Each iteration costs $O(200 \times 5)$ price evaluations + $O(5^3)$ linear solve — trivial compute, but the FFT pricing dominates. For a local-volatility surface calibration to the same options, the unknowns are $50 \times 20 = 1000$ grid values; the Jacobian is $200 \times 1000$; Tikhonov with smoothness penalty requires solving a $1000 \times 1000$ sparse SPD system per iteration — still fast, but the regularization parameter choice (discrepancy principle with bid-ask noise) is the critical step.

## 12. Exercises and Problems

1. Prove that the Cholesky factorization $A = LL^T$ of an SPD matrix exists and is unique, and show the algorithm detects non-positive-definiteness.
2. Show that $\kappa_2(A) = \sigma_1(A)/\sigma_n(A)$ and that for a symmetric positive definite matrix the condition number equals the ratio of extreme eigenvalues.
3. Derive the normal equations $A^TAx = A^Tb$ and explain why they square the condition number; compare QR and SVD solutions for an ill-conditioned least-squares problem.
4. Prove the Eckart–Young theorem: the best rank-$k$ approximation to $A$ in spectral norm is $\sum_{i=1}^k \sigma_i u_i v_i^T$.
5. Implement the Marchenko–Pastur law prediction for the noise eigenvalue distribution of a sample covariance matrix with $n$ assets and $T$ observations, and determine the optimal number of factors to retain.
6. Show that a circulant matrix is diagonalized by the DFT matrix and derive the Davies–Harte algorithm for simulating a stationary Gaussian process with Toeplitz covariance in $O(n \log n)$.
7. Prove that CG minimizes the $A$-norm of the error over the Krylov space, and derive the three-term recurrence.
8. For a $d$-dimensional Black–Scholes basket option, estimate the number of grid points needed for a tensor-product finite-difference scheme and a sparse-grid scheme at accuracy $10^{-4}$.
9. Show that Tikhonov regularization $(A^TA + \lambda I)^{-1}A^Tb$ has filter factors $\sigma_i^2/(\sigma_i^2 + \lambda)$ and interpret them as smooth shrinkage of singular components.
10. Compute the condition number of the Black–Scholes pricing operator as a function of grid spacing $h$ and time step $\Delta t$, and explain why implicit schemes are necessary for fine grids.
