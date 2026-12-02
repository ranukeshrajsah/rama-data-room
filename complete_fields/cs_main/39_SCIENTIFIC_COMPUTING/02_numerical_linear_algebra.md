---
id: sc-002
title: "Numerical Linear Algebra"
domain: "Scientific Computing"
subdomain: "Linear Algebra"
abstract: "The numerical solution of linear systems, eigenvalue problems, and matrix factorizations: direct and iterative methods, preconditioning, sparse matrices, and the algorithms that underpin scientific computing."
keywords: ["numerical linear algebra", "linear system", "LU decomposition", "iterative methods", "preconditioning", "sparse matrix", "eigenvalue", "condition number"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Golub & Van Loan, 'Matrix Computations' (2013)."
  - "Saad, 'Iterative Methods for Sparse Linear Systems' (2003)."
  - "LAPACK, PETSc, and Trilinos documentation."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["sc-001", "sc-003", "sc-009", "sc-010"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/39_SCIENTIFIC_COMPUTING/02_numerical_linear_algebra.md
document_type: document
last_reviewed: 2026-11-25
---

# Numerical Linear Algebra

## 1. Linear Systems Ax = b

### 1.1 Problem Formulation

Solving linear systems is the most common operation in scientific computing. The problem is:

```
Ax = b
```

where A is n×n matrix, b is n-vector, x is solution.

### 1.2 Condition Number

The condition number κ(A) = ||A||·||A⁻¹|| measures sensitivity:

- κ = 1: perfectly conditioned.
- κ >> 1: ill-conditioned, small input errors → large output errors.
- κ = ∞: singular.

Ill-conditioned systems require careful numerical treatment.

## 2. Direct Methods

### 2.1 LU Decomposition

Factor A = LU where L is lower triangular, U is upper triangular:

1. Forward substitution: Ly = b.
2. Back substitution: Ux = y.

Complexity: O(n³) for dense matrices.

### 2.2 Cholesky Decomposition

For symmetric positive definite A:

```
A = LL^T
```

Complexity: O(n³/3), faster than LU for SPD matrices.

### 2.3 QR Decomposition

For least squares and eigenvalue problems:

```
A = QR
```

where Q is orthogonal, R is upper triangular.

### 2.4 Sparse Direct Methods

For sparse matrices from PDEs:

- **Nested dissection**: Order unknowns to minimize fill-in.
- **SuperLU, MUMPS**: Parallel sparse direct solvers.

## 3. Iterative Methods

### 3.1 Stationary Methods

- **Jacobi**: x_{i}^{k+1} = (b_i - Σ_{j≠i} a_{ij}x_j^k) / a_{ii}.
- **Gauss-Seidel**: Use latest values immediately.
- **SOR**: Successive over-relaxation with parameter ω.

### 3.2 Krylov Subspace Methods

- **Conjugate Gradient (CG)**: For symmetric positive definite.
- **GMRES**: For general nonsymmetric.
- **BiCGStab**: Bi-conjugate gradient stabilized.
- **MINRES**: For symmetric indefinite.

Convergence depends on eigenvalue distribution.

## 4. Preconditioning

### 4.1 Preconditioned Systems

Transform Ax = b to M⁻¹Ax = M⁻¹b where M approximates A:

- **Jacobi**: M = diag(A).
- **SSOR**: Symmetric successive over-relaxation.
- **Incomplete LU**: ILU(k), ILUT.
- **Algebraic multigrid**: AMG preconditioner.

### 4.2 Effectiveness

Good preconditioners reduce condition number, accelerating convergence.

## 5. Sparse Matrices

### 5.1 Storage Formats

- **COO**: Coordinate format.
- **CSR**: Compressed sparse row.
- **CSC**: Compressed sparse column.
- **Banded**: For banded matrices.

### 5.2 Sparse Operations

- **Matrix-vector product**: SpMV, O(nnz).
- **Sparse direct**: Fill-reducing orderings.
- **Iterative**: Only need SpMV.

## 6. Eigenvalue Problems

### 6.1 Standard Eigenvalue Problem

```
Ax = λx
```

- **Power iteration**: Dominant eigenvalue.
- **QR algorithm**: All eigenvalues.
- **Arnoldi/Lanczos**: For large sparse matrices.

### 6.2 Generalized Eigenvalue Problem

```
Ax = λBx
```

For generalized eigenvalue problems.

## 7. Matrix Factorizations

### 7.1 SVD (Singular Value Decomposition)

```
A = UΣV^T
```

Fundamental for least squares, PCA, and low-rank approximation.

### 7.2 Rank-Revealing Factorizations

- **QR with column pivoting**.
- **Rank-revealing LU**.

## 8. Applications

- **PDEs**: Discretized PDEs produce sparse linear systems.
- **Optimization**: Newton's method solves linear systems.
- **Machine learning**: Least squares, PCA.
- **Structural mechanics**: Stiffness matrices.

## 9. Summary

Numerical linear algebra provides algorithms for solving linear systems, eigenvalue problems, and matrix factorizations. Direct methods (LU, Cholesky, QR) are robust but expensive for large systems; iterative methods (CG, GMRES) are efficient for sparse systems but require preconditioning. Sparse matrix techniques enable large-scale PDE solving, while eigenvalue algorithms find spectral properties. Understanding conditioning, preconditioning, and sparse formats is essential for effective scientific computing.

## 10. Error Analysis: Forward and Backward Error

Two distinct notions of error apply to computed solutions of Ax = b.

**Forward error** measures distance to the true solution: ‖x̂ − x‖/‖x‖. It is what users ultimately care about but is unknowable without computing x exactly.

**Backward error** asks a different question: is x̂ the *exact* solution of a slightly perturbed problem? For LU with partial pivoting, the computed solution satisfies (A + ΔA)x̂ = b with ‖ΔA‖/‖A‖ = O(u·growth factor). Backward stability — small backward error — is the property algorithms are designed to have; it is *not* sufficient for small forward error when κ(A) is large. The fundamental bound:

```
‖x̂ − x‖ / ‖x‖ ≤ κ(A) · ‖Δb‖/‖b‖ + κ(A) · ‖ΔA‖/‖A‖
```

For a backward-stable solver, ‖ΔA‖/‖A‖ ≈ c·u·ρ where ρ is the growth factor (ratio of largest to smallest pivot magnitudes). Partial pivoting keeps ρ modest in practice, which is why LU with partial pivoting — not unpivoted LU — is the standard.

**Condition number nuances.** The 2-norm condition number κ₂(A) = σ_max/σ_min equals the ratio of largest to smallest singular values and has the useful property κ₂(A) = ‖A‖₂·‖A⁻¹‖₂. For symmetric positive definite matrices, κ₂(A) = λ_max/λ_min — the eigenvalue spread directly controls CG convergence. Estimating κ cheaply (e.g., via a few Lanczos iterations or Hager's condition estimator) is standard practice before launching expensive solves.

**Residual vs. error.** A small residual ‖b − Ax̂‖ does *not* imply a small error: ‖x̂ − x‖ ≤ κ(A)·‖r‖/‖b‖. Iterative solvers monitor the residual because it is computable; interpreting it as an error bound requires knowing κ.

## 11. LU Decomposition in Detail

### 11.1 Derivation

Gaussian elimination computes PA = LU where P is a permutation matrix recording row interchanges. At step k, the multiplier for row i is `l_ik = a_ik^(k) / a_kk^(k)`, and rows are updated by `a_ij ← a_ij − l_ik·a_kj`. After n−1 steps, the multipliers form L (unit diagonal), the remaining upper triangle forms U, and P records all swaps. Storage is economical: L's strict lower triangle and U's upper triangle (including diagonal) together need only n(n+1)/2 entries.

**Partial pivoting** selects at each step the row with the largest magnitude in column k. This bounds growth: for any matrix, LU with partial pivoting satisfies ρ ≤ 2^(n−1) in the worst case, but ρ is typically O(n) or smaller — small enough that backward stability holds for most practical matrices. Complete pivoting (searching both rows and columns) gives ρ ≤ n·2^(n/2)... in fact the tight bound is much better behaved, but costs more comparisons; partial pivoting is the standard compromise.

**Failure case.** Even with pivoting, LU fails if a zero pivot is encountered and no nonzero entry exists below it in that column — i.e., the leading principal minors are singular even though A is nonsingular. Example:

```
A = [[0, 1], [1, 0]]   →   first column has no nonzero pivot row... 
```

Actually this matrix *does* pivot fine (swap rows). A genuine failure needs a structural zero, e.g., a matrix whose leading (n−1)×(n−1) block is singular while the full matrix is not. The remedy is complete pivoting or a rank-revealing factorization.

### 11.2 Complexity and blocked algorithms

Unblocked LU costs ≈ (2/3)n³ flops for the factorization plus 2n² per solve. Blocked LU (right-looking) reorganizes the computation into matrix-matrix products (GEMM), which run at a large fraction of peak FLOP rate; this is how LAPACK achieves high performance. For n = 10,000, unblocked code might achieve 1–5 GFLOP/s while blocked LAPACK on a modern CPU core reaches 50–100+ GFLOP/s.

## 12. Cholesky and SPD Structure

### 12.1 Cholesky algorithm

For SPD A, the factorization A = LLᵀ exists and is unique with positive diagonal. The column-wise algorithm:

```
for j = 1..n:
    L_jj = sqrt(a_jj − Σ_{k<j} L_jk²)
    for i = j+1..n:
        L_ij = (a_ij − Σ_{k<j} L_ik·L_jk) / L_jj
```

Cost: n³/3 flops — exactly half of LU — because symmetry halves the work and no pivoting is needed (SPD guarantees positive pivots). Cholesky is backward stable without pivoting, a rare and valuable property.

### 12.2 When SPD structure appears

SPD systems arise throughout scientific computing: stiffness matrices in FEM, normal equations in least squares (AᵀA is SPD when A has full column rank), covariance matrices in statistics, and the matrices inside elliptic PDE discretizations (with appropriate boundary conditions). Exploiting SPD structure typically halves memory and compute versus general solvers — the conjugate gradient method and Cholesky both rely on it.

**Caution**: forming AᵀA explicitly squares the condition number (κ(AᵀA) = κ(A)²), which can destroy accuracy in least-squares problems. Numerically careful codes solve the augmented system or use QR/SVD on A directly instead of normal equations.

## 13. Krylov Methods: Theory and Convergence

### 13.1 The Krylov subspace

For Ax = b with initial guess x₀, define r₀ = b − Ax₀ and the Krylov subspace

```
K_m(A, r₀) = span{r₀, Ar₀, A²r₀, ..., A^{m−1}r₀}
```

Krylov methods seek the best approximation to the error within this expanding subspace. The key theoretical result: convergence depends on the *eigenvalue distribution* of A, not on n directly. CG's error after m iterations satisfies

```
‖e_m‖_A ≤ 2 · min_{p ∈ P_m, p(0)=1} max_i |p(λ_i)| · ‖e_0‖_A
```

where P_m is the space of degree-m polynomials. If eigenvalues cluster into a few tight groups, a low-degree polynomial can be small on all clusters simultaneously, giving fast convergence in far fewer than n iterations. This explains why CG often converges in tens of iterations on PDE matrices despite n ~ 10⁶.

### 13.2 CG derivation sketch

CG constructs A-conjugate search directions p_k (p_iᵀAp_j = 0 for i ≠ j) via a three-term recurrence. Two properties make it work: (1) exact arithmetic termination in at most n steps (the Krylov space exhausts the spectrum); (2) the iterate minimizes the A-norm of the error over the current Krylov subspace — an optimality property no other cheap iteration shares.

**Loss of orthogonality** in finite precision causes CG to behave as if restarting; this is benign in practice but motivates **restarted** variants for very ill-conditioned problems.

### 13.3 GMRES

GMRES builds an orthonormal basis of the Krylov subspace via Arnoldi iteration and minimizes ‖b − Ax‖₂ over it. It works for any nonsymmetric A and is the standard "black-box" solver, at the cost of storing the basis (memory grows with restart parameter m, typically 20–50) and one matrix-vector product per iteration. **Restarted GMRES(m)** caps memory but can stagnate; **GCROT** and **FGMRES** (flexible, for variable preconditioners) address related issues.

### 13.4 BiCGStab and transpose-free methods

BiCGStab runs two coupled recurrences to avoid the transpose products CGS requires, converging in roughly half the iterations of CG-like methods on nonsymmetric problems but with more erratic convergence curves. It remains popular in CFD codes where transpose-free, low-memory solves are needed.

## 14. Preconditioning Strategies in Practice

| Preconditioner | Cost per application | Typical use |
|---|---|---|
| Jacobi (diagonal) | O(n) | Nearly free; helps when diagonal dominance is high |
| SSOR / symmetric Gauss-Seidel | O(nnz) | Moderate improvement; serial bottleneck |
| Incomplete LU (ILU(0), ILUT) | O(nnz·fill) | General nonsymmetric; fill controlled |
| Incomplete Cholesky (IC(0)) | O(nnz) | SPD problems; MILU variant adds row-sum correction |
| Algebraic multigrid (AMG) | O(nnz) per V-cycle | Elliptic PDEs; near-optimal O(n) solves |
| Domain decomposition (ASM, FETI) | varies | Parallel scalability at scale |

**Modified ILU (MILU)** adjusts the factorization so that M·1 ≈ A·1, preserving the near-null-space (constants) of elliptic operators — crucial because the smallest eigenvalue mode is precisely what slows unpreconditioned CG. **AMG** constructs a hierarchy of progressively coarser matrices by aggregating strongly coupled unknowns; it is the method of choice for scalar elliptic PDEs and is what makes billion-unknown solves feasible.

**Preconditioner symmetry matters**: for CG the preconditioner must be SPD (or the method is applied to the symmetrically preconditioned system M⁻¹/²AM⁻¹/²). ILU is nonsymmetric and therefore only pairs with GMRES-family methods.

## 15. Sparse Matrix Storage and Kernels

### 15.1 CSR format

Compressed Sparse Row stores three arrays: `values[nnz]`, `col_ind[nnz]`, and `row_ptr[n+1]`. Row i's entries occupy `values[row_ptr[i] : row_ptr[i+1]]`. This gives contiguous access along rows — ideal for SpMV:

```
y[i] = Σ_{j=row_ptr[i]}^{row_ptr[i+1]−1} values[j] · x[col_ind[j]]
```

CSC stores by columns, which makes column access contiguous — used by direct solvers and for computing Aᵀ products. Conversion between formats costs O(nnz) and is routine.

### 15.2 Performance of SpMV

SpMV is memory-bound: each nonzero requires reading 8 bytes (value) + 4 bytes (index) and performing 2 flops. On a machine with ~100 GB/s memory bandwidth, an SpMV with nnz = 10⁸ moves ~1.2 GB and takes ~12 ms regardless of FLOP count — around 17 GFLOP/s effective, far below peak. Optimization strategies: merge rows to improve cache reuse, sort indices for vectorization, use mixed-precision values, and exploit the block structure of PDE stencils (e.g., storing a 5-point 2D Laplacian implicitly rather than as general CSR).

### 15.3 Ordering for fill reduction

Direct sparse solvers suffer *fill-in*: zeros created during elimination. Orderings like **reverse Cuthill–McKee (RCM)** reduce bandwidth (good for banded/profile solvers), while **nested dissection** recursively separates the graph with small separators, yielding provably near-optimal fill O(n log n) for 2D problems and O(n^{4/3}) for 3D. METIS and SCOTCH implement these orderings; they typically dominate solve time decisions for medium-size sparse direct solves.

## 16. Eigenvalue Problems

### 16.1 Power iteration and its limits

For a diagonalizable matrix with dominant eigenvalue |λ₁| > |λ₂|, the iteration x ← Ax/‖Ax‖ converges to the dominant eigenvector at rate |λ₂/λ₁|. It finds only one eigenvalue and fails for complex or repeated dominant eigenvalues — motivating Krylov methods.

### 16.2 Krylov eigenvalue methods

**Arnoldi iteration** builds an orthonormal basis V_m of K_m(A, v₀) and an upper-Hessenberg matrix H_m = V_mᵀAV_m whose eigenvalues (Ritz values) approximate extremal eigenvalues of A. **Lanczos** is the symmetric specialization: it produces a tridiagonal T_m using only three-term recurrences — half the memory of Arnoldi. Thick-restart Lanczos (as in ARPACK/SLEPc) keeps the best Ritz vectors across restarts, enabling computation of interior eigenvalues via spectral transformations (shift-invert: apply the Krylov method to (A − σI)⁻¹, which maps eigenvalues near σ to dominant positions).

**Shift-invert** is the workhorse for interior eigenproblems: each iteration requires solving (A − σI)x = b, so a good preconditioner for that shifted system is essential. For generalized problems Ax = λBx with B SPD, the standard transformation reduces to a symmetric problem via B⁻¹/² or Cholesky-based congruence.

### 16.3 The QR algorithm

For dense matrices, the implicitly-shifted QR algorithm computes all eigenvalues in O(n³) with excellent backward stability; eigenvectors add another O(n³). It remains the reference method for n up to a few thousand and underlies LAPACK's `geev`.

## 17. SVD, Least Squares, and Low-Rank Approximation

For A ∈ R^{m×n} (m ≥ n) with rank r, the SVD A = UΣVᵀ gives:

- **Least squares**: x̂ = V Σ⁺ Uᵀ b, where Σ⁺ inverts nonzero singular values — the unique minimum-norm least-squares solution when A is rank-deficient.
- **Eckart–Young theorem**: the best rank-k approximation of A (in both spectral and Frobenius norms) is A_k = U_k Σ_k V_kᵀ, the truncated SVD. The error equals σ_{k+1}.
- **Condition number**: κ₂(A) = σ₁/σ_r.

Computing the full SVD costs O(mn·min(m,n)); randomized SVD algorithms compute a rank-k approximation in O(mnk) by sketching with random test matrices — the standard approach for large matrices in data analysis and reduced-order modeling.

## 18. Practical Solver Selection Guide

| Problem | Recommended approach |
|---|---|
| Dense n < ~5000 | LU or Cholesky with partial pivoting |
| Sparse SPD, elliptic PDE | CG + AMG preconditioner |
| Sparse general, moderate size | GMRES + ILU preconditioner |
| Sparse general, large scale | Flexible GMRES + domain decomposition |
| Very large sparse direct | Nested dissection + MUMPS/SuperLU_DIST |
| Interior eigenvalues | Shift-invert Lanczos/Arnoldi + iterative inner solve |
| Least squares, rank-revealing needs | QR with pivoting or truncated SVD |

The meta-rule: benchmark on your actual matrix. Convergence depends on spectral properties that theory only bounds; 30 minutes of experimentation with 2–3 solver/preconditioner combinations routinely saves days of compute.

## 19. Exercises

1. Implement LU with partial pivoting and verify backward stability: compute ‖PA − LU‖/‖A‖ for random matrices and confirm it is O(u·n).
2. Show that Cholesky requires n³/3 flops by counting operations in the column algorithm.
3. For a 1D Laplacian of size n, derive the eigenvalues λ_k = 4 sin²(kπ/(2(n+1)))/Δx² and use them to bound CG iterations via the polynomial bound.
4. Implement PCG with Jacobi preconditioning on a 2D Poisson problem and measure iterations vs. grid size.
5. Explain why κ(AᵀA) = κ(A)² and construct a least-squares example where normal equations lose accuracy but QR does not.

## 20. Further Reading

- Golub & Van Loan, *Matrix Computations* (4th ed., 2013) — comprehensive reference.
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — the clearest introduction.
- Saad, *Iterative Methods for Sparse Linear Systems* (2nd ed., 2003) — definitive Krylov reference.
- Barrett et al., *Templates for the Solution of Linear Systems* (1994) — practical solver selection guide.
- Saad, *Numerical Methods for Large Eigenvalue Problems* (2nd ed., 2011).

## 21. Glossary of Numerical Linear Algebra Terms

- **Krylov subspace**: The space spanned by {r₀, Ar₀, …, A^{m−1}r₀}; the search space of iterative solvers, built from matrix-vector products only.
- **Arnoldi iteration**: The nonsymmetric analog of Lanczos; constructs an orthonormal basis of the Krylov subspace and a Hessenberg projection.
- **Lanczos iteration**: For symmetric A, a three-term recurrence generating a tridiagonal projection whose eigenvalues (Ritz values) approximate extremal eigenvalues of A.
- **Ritz value/vector**: Eigenpairs of the projected Hessenberg/tridiagonal matrix; approximations to eigenpairs of A.
- **Backward error**: The smallest perturbation ΔA, Δb such that x̂ solves (A+ΔA)x̂ = b+Δb exactly; measures solver stability rather than accuracy.
- **Forward error**: ‖x̂ − x‖/‖x‖, the actual distance from the computed to the true solution; bounded by κ(A) times the backward error.
- **Growth factor**: ρ = max|u_ii|/min|u_ii| for LU; large values signal instability and large backward error.
- **Fill-in**: Nonzeros created in a sparse factorization; minimized by ordering algorithms such as nested dissection.
- **Spectral transformation**: Replacing A by a function of A (e.g., (A−σI)⁻¹) to move target eigenvalues to the dominant positions for Krylov methods.
- **Preconditioner**: A matrix M approximating A whose application is cheap; transforms the system so iterative convergence accelerates.
- **SpMV**: Sparse matrix-vector product; the kernel operation of iterative methods, typically memory-bandwidth limited.
- **Eckart–Young theorem**: States that the truncated SVD gives the best rank-k approximation in both spectral and Frobenius norms.
