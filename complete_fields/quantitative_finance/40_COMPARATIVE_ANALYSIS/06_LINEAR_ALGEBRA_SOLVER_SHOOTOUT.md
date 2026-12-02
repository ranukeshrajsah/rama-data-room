---
title: "Comparative Analysis — Linear Algebra Solver Shootout: LU vs QR vs Iterative Methods"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/06_LINEAR_ALGEBRA_SOLVER_SHOOTOUT.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Head-to-head comparison of linear system solvers for quantitative finance: LU decomposition, QR factorization, and iterative methods (CG, GMRES, multigrid) for dense and sparse systems in portfolio optimization, PDE solvers, and large-scale factor models."
---
# Comparative Analysis — Linear Algebra Solver Shootout: LU vs QR vs Iterative Methods

**Status:** Deep (expanded)
**Scope:** Head-to-head comparison of linear system solvers for quantitative finance: LU decomposition, QR factorization, and iterative methods (CG, GMRES, multigrid) for dense and sparse systems in portfolio optimization, PDE solvers, and large-scale factor models.

---

## 1. Problem Setting

We solve $Ax = b$ where $A \in \mathbb{R}^{n \times n}$ (or sparse). In finance: portfolio optimization (mean–variance, risk parity), PDE discretizations (option pricing, term structure), factor models (PCA, APT), and large-scale Monte Carlo.

| Method | Complexity | Memory | Stability | Sparsity | Best for |
|--------|-----------|--------|-----------|----------|----------|
| LU (dense) | $O(n^3)$ | $O(n^2)$ | Good (with pivoting) | No | Small–medium dense, repeated solves |
| Cholesky | $O(n^3/3)$ | $O(n^2)$ | Excellent (SPD only) | No | Covariance matrices, normal equations |
| QR | $O(n^3)$ or $O(n^2 k)$ | $O(n^2)$ | Excellent (rank-revealing) | No | Least squares, rank-deficient systems |
| Conjugate Gradient | $O(n^2)$ per iter | $O(n)$ + matvec | Good (SPD) | Yes | Large sparse SPD |
| GMRES | $O(n^2)$ per iter | $O(nk)$ | Good (general) | Yes | Large sparse general |
| Multigrid | $O(n)$ | $O(n)$ | Excellent | Yes | PDE discretizations |
| Preconditioned CG/GMRES | $O(n)$–$O(n^2)$ | Depends | Excellent | Yes | Large-scale finance problems |

---

## 2. LU Decomposition

$$A = LU, \quad \text{solve } Ly = b, \ Ux = y.$$

- **Complexity:** $O(n^3)$ factorization, $O(n^2)$ per solve.
- **Strengths:** fast for repeated solves (factor once, solve many); simple; works for general matrices with partial pivoting.
- **Weaknesses:** $O(n^2)$ memory; fails or becomes unstable for ill-conditioned or singular matrices; no sparsity exploitation.
- **Finance use:** small–medium dense systems (portfolio optimization $n < 1000$, small PDE grids), repeated factorization for Monte Carlo.

**When to use:** dense systems $n < 5000$, multiple right-hand sides, general (non-symmetric) matrices.

---

## 3. QR Factorization

$$A = QR, \quad \text{solve } Rx = Q^\top b.$$

- **Complexity:** $O(n^3)$ for square, $O(n^2 k)$ for $n \times k$ least squares.
- **Strengths:** more stable than LU for ill-conditioned systems; rank-revealing QR detects rank deficiency; best for least-squares problems.
- **Weaknesses:** $O(n^2)$ memory; slower than LU for square systems; doesn't exploit symmetry.
- **Finance use:** least-squares problems (factor model estimation, regression), rank-deficient covariance matrices, PCA via SVD (related).

**When to use:** least-squares problems, ill-conditioned systems, rank-deficient matrices, when stability is critical.

---

## 4. Iterative Methods

### 4.1 Conjugate Gradient (CG)

For symmetric positive definite (SPD) $A$: minimizes $\|Ax - b\|_{A^{-1}}$ over Krylov subspace. $O(n^2)$ per iteration, converges in $\le n$ iterations (exact arithmetic), typically much faster with good conditioning.

- **Best for:** large sparse SPD systems (covariance matrices, PDE discretizations, graph Laplacians).
- **Limitation:** requires SPD; convergence depends on condition number $\kappa(A)$ — preconditioning essential.

### 4.2 GMRES

Generalization of CG to non-symmetric systems: minimizes $\|b - Ax\|$ over Krylov subspace. $O(n^2)$ per iteration + $O(nk)$ memory for Krylov basis.

- **Best for:** large sparse non-symmetric systems (advection-diffusion PDEs, general linear systems).
- **Limitation:** memory grows with iterations; can stagnate for poorly conditioned systems.

### 4.3 Preconditioning

Critical for iterative methods: transform $Ax = b$ to $M^{-1}Ax = M^{-1}b$ where $M \approx A$. Common preconditioners:
- **Jacobi:** diagonal scaling — cheap, modest improvement.
- **Incomplete LU (ILU):** approximate LU factorization — good for sparse systems.
- **Multigrid:** hierarchy of coarse grids — optimal for PDE discretizations.
- **Algebraic multigrid (AMG):** automatic multigrid for sparse matrices.

---

## 5. Specialized Methods for Finance

- **Cholesky for covariance:** portfolio optimization often solves $\Sigma w = \mu$ where $\Sigma$ is SPD covariance — Cholesky is faster and more stable than LU.
- **SVD for PCA/factor models:** eigenvalue decomposition of covariance or SVD of returns matrix — $O(n^3)$ but unavoidable for full decomposition.
- **Krylov methods for large portfolios:** when $n > 10^4$ assets, iterative methods (CG, GMRES) with preconditioning beat dense LU.
- **Multigrid for PDE option pricing:** for 2-D/3-D PDEs (Asian options, basket options), multigrid achieves $O(n)$ complexity vs. $O(n^3)$ for dense LU.

---

## 6. Empirical Evidence and Benchmarking

- **Dense vs. sparse:** for $n < 1000$, dense LU/Cholesky is typically fastest (LAPACK-optimized). For $n > 5000$ sparse, iterative methods win.
- **Condition number:** iterative methods degrade rapidly when $\kappa(A) > 10^6$; direct methods (LU, QR) handle ill-conditioning better.
- **Preconditioning impact:** good preconditioners can reduce CG iterations by 10–100×; poor preconditioners can make iterative methods slower than direct.

---

## 7. Regime Dependence

| Problem type | Best method | Why |
|--------------|-------------|-----|
| Small dense ($n < 500$) | LU or Cholesky | Fast, simple, LAPACK-optimized |
| SPD covariance ($n < 5000$) | Cholesky | 3× faster than LU, stable |
| Least squares / regression | QR | Stable, rank-revealing |
| Large sparse PDE | Multigrid or CG/GMRES + preconditioner | $O(n)$ vs. $O(n^3)$ |
| Large portfolio ($n > 10^4$) | Preconditioned CG/GMRES | Memory + speed |
| Rank-deficient system | QR with pivoting | Detects rank, handles singularity |
| Ill-conditioned system | QR or SVD | Maximum stability |

---

## 8. Recommendation Matrix

| System type | Method | Complexity | Notes |
|-------------|--------|-----------|-------|
| Dense, small ($n < 500$) | LU (general) / Cholesky (SPD) | $O(n^3)$ | LAPACK `dgesv`/`dposv` |
| Dense, medium ($500 < n < 5000$) | LU or QR | $O(n^3)$ | Memory permitting |
| SPD, repeated solves | Cholesky | $O(n^3)$ factor, $O(n^2)$ solve | Factor once |
| Least squares | QR or SVD | $O(n^2 k)$ | Rank-revealing |
| Large sparse SPD | CG + preconditioner | $O(n^2)$/iter | Diagonal/ILU preconditioner |
| Large sparse general | GMRES + preconditioner | $O(n^2)$/iter | ILU/multigrid preconditioner |
| PDE discretization | Multigrid | $O(n)$ | Optimal for elliptic PDEs |
| Rank-deficient | QR with pivoting or SVD | $O(n^3)$ | Handles singularity |

**Bottom line:** use Cholesky for SPD systems (covariance matrices), LU for general dense, QR for least squares and ill-conditioned systems, and preconditioned iterative methods (CG/GMRES) or multigrid for large sparse problems. Always check condition number and sparsity before choosing.

**Canonical references:** Golub & Van Loan (2013) *Matrix Computations*; Saad (2003) *Iterative Methods for Sparse Linear Systems*; Heath (2018) *Scientific Computing*; LAPACK/ARPACK documentation.
