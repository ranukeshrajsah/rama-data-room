---
title: "02 — Iterative Linear Solvers, Sparse Matrices, and Preconditioning"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/02_ITERATIVE_SOLVERS_SPARSE_PRECONDITIONING.md
document_type: document
last_reviewed: 2026-11-30
---
# 02 — Iterative Linear Solvers, Sparse Matrices, and Preconditioning

## 2.1 When iteration beats factorization

Direct methods (file 01) compute a factorization in $O(n^3)$ and then solve in $O(n^2)$. For large sparse systems — the norm in PDEs, graph problems, and large factor models — $O(n^3)$ is prohibitive and the factorization's fill-in destroys sparsity. Iterative methods instead generate a sequence $x_0, x_1, \dots$ converging to the solution of $Ax = b$ using only matrix-vector products $Av$, which cost $O(\mathrm{nnz}(A))$ for sparse $A$. The theory of Krylov subspace methods unifies them.

## 2.2 The Krylov subspace framework

For $x_0$ with residual $r_0 = b - Ax_0$, define

$$
\mathcal{K}_k(A, r_0) = \mathrm{span}\{r_0, Ar_0, A^2 r_0, \dots, A^{k-1}r_0\}.
$$

The fundamental observation (Saad 2003): methods like CG and GMRES approximate $x_k \in x_0 + \mathcal{K}_k$ by minimizing some norm of the residual. Convergence depends on the **spectral properties** of $A$: clustered eigenvalues accelerate convergence; eigenvalues spread along $[\lambda_{\min}, \lambda_{\max}]$ slow it down. For SPD $A$, CG minimizes the $A$-norm of the error over the Krylov subspace:

$$
x_k = \arg\min_{x \in x_0 + \mathcal{K}_k} \|x - x^*\|_A, \qquad \|e\|_A^2 = e^T A e.
$$





## 2.3 Conjugate gradient (CG)

### 2.3.1 Derivation sketch

CG builds $A$-conjugate search directions $p_k$ ($p_i^T A p_j = 0$ for $i \ne j$) via a three-term recurrence, requiring one matvec and two vector updates per iteration:

$$
\begin{aligned}
r_k &= b - Ax_k, \quad \rho_k = r_k^T r_k, \quad
\beta_k = \rho_k / \rho_{k-1}, \\
p_k &= r_k + \beta_k p_{k-1}, \quad
\alpha_k = \rho_k / (p_k^T A p_k), \\
x_{k+1} &= x_k + \alpha_k p_k, \quad
r_{k+1} = r_k - \alpha_k A p_k.
\end{aligned}
$$

### 2.3.2 Convergence theory

In exact arithmetic CG terminates in at most $n$ iterations. The error bound:

$$
\|e_k\|_A \le 2\left(\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)^k \|e_0\|_A,
$$

where $\kappa = \kappa_2(A)$. The bound depends only on the condition number — pessimistic when eigenvalues cluster, which is why CG often converges far faster than the bound suggests. Each iteration costs one matvec plus $O(n)$ vector work: for sparse $A$ with $s$ nonzeros per row, $O(ns)$ per iteration versus $O(n^3)$ for dense LU.

### 2.3.3 Preconditions (introduced here, detailed in §2.6)

CG applied to the *preconditioned* system $M^{-1}Ax = M^{-1}b$ (or the symmetric form with $M = LL^T$) converges in $O(\sqrt{\kappa(M^{-1}A)})$ iterations. With a good preconditioner $\kappa(M^{-1}A) \approx O(1)$, iteration counts drop from thousands to tens.

### 2.3.4 Worked example

Solve $Ax=b$ with $A = \begin{pmatrix} 4 & 1 \\ 1 & 3 \end{pmatrix}$, $b = (1, 2)^T$, $x_0 = 0$. Exact solution: $\det A = 11$, $x = \tfrac{1}{11}(1, 7)^T$.

- $r_0 = b$, $\rho_0 = 5$, $p_0 = (1,2)^T$.
- $Ap_0 = (6, 7)^T$; $\alpha_0 = 5/(p_0^T A p_0) = 5/(6+14) = 0.25$.
- $x_1 = (0.25, 0.5)$; $r_1 = (1,2) - 0.25(6,7) = (-0.5, 0.25)$; $\rho_1 = 0.3125$.
- $\beta_1 = 0.0625$; $p_1 = (-0.5, 0.25) + 0.0625(1,2) = (-0.4375, 0.375)$.
- $Ap_1 = 4(-0.4375)+0.375,\; -0.4375+3(0.375) = (-1.375, 0.6875)$; $p_1^T A p_1 = (-0.4375)(-1.375) + 0.375(0.6875) = 0.6016 + 0.2578 = 0.8594$.
- $\alpha_1 = 0.3125/0.8594 \approx 0.3636$; $x_2 = x_1 + \alpha_1 p_1 \approx (0.0909, 0.6364)$ — converging toward $(0.0909, 0.6364) = \tfrac{1}{11}(1,7)$. CG converged in 2 iterations, as guaranteed ($n=2$).

## 2.4 MINRES and SYMMLQ

For symmetric **indefinite** systems, CG fails (the $A$-norm is not a norm). **MINRES** (Paige–Saunders 1975) minimizes $\|r_k\|_2$ over the Krylov subspace for symmetric indefinite $A$, using a Lanczos three-term recurrence. **SYMMLQ** solves $\min \|x\|$ subject to... actually SYMMLQ solves $Ax=b$ stably when MINRES's short recurrence loses orthogonality; it is mathematically equivalent to CG on the normal equations but avoids explicitly forming $A^TA$. For nonsymmetric or indefinite systems in finance (e.g., saddle-point KKT systems), MINRES is the standard choice; for least-squares problems, LSQR/LSMR (below) are preferred.

## 2.5 GMRES and BiCGStab for nonsymmetric systems

### 2.5.1 GMRES

Generalized minimal residual (Saad & Schultz 1986) builds an orthonormal basis $V_k$ of $\mathcal{K}_k(A, r_0)$ via modified Gram–Schmidt Arnoldi and minimizes $\|b - Ax\|_2$ over $x \in x_0 + \mathcal{K}_k$. Each iteration requires one matvec, one Gram–Schmidt orthogonalization ($O(k)$ vector ops), and a small least-squares solve of the $(k+1)\times k$ Hessenberg system — total cost grows as $O(k^2 n)$ in orthogonalization, so restarted GMRES($m$) caps memory at $m$ basis vectors. Without restart, GMRES can stagnate on tough problems; restart $m = 30$–$100$ is typical.

### 2.5.2 BiCGStab and transpose-free variants

BiCGStab (van der Vorst 1992) runs two coupled two-term recurrences, avoiding storage of the Krylov basis entirely — $O(n)$ memory vs. GMRES's $O(mn)$. It often converges in fewer iterations than GMRES but with less predictable behavior (irregular convergence, occasional breakdowns). **TFQMR**, **BiCGStab(l)**, and **IDR(s)** are refinements. For most nonsymmetric sparse systems in finance (transport problems, credit migration matrices), preconditioned GMRES(50) or BiCGStab are the workhorses; Eigen's `BiCGSTAB` and PETSc's `KSPBCGSL`/`KSPFGMRES` are standard implementations.

### 2.5.3 Flexible GMRES

When the preconditioner varies per iteration (e.g., inner iterative solves), **FGMRES** (Saad 1993) stores the preconditioned vectors $z_i = M_i^{-1} v_i$ and modifies the Arnoldi relation accordingly — essential for multilevel/multigrid preconditioners.

## 2.6 Sparse matrices: storage and structure

### 2.6.1 Storage formats

- **CSR (compressed sparse row):** `values[]`, `col_ind[]`, `row_ptr[]`. The universal format for SpMV; one pass over rows.
- **CSC (compressed sparse column):** transpose view of CSR; efficient for $A^Tx$ and column slicing.
- **COO (coordinate):** `(row, col, val)` triplets; easy construction, convert to CSR.
- **DIA (diagonal):** offsets + diagonals; ideal for banded matrices (finite differences).
- **ELL/BSELL:** padded rows for GPU-friendly access.

For a banded $n\times n$ matrix with bandwidth $p$, storage is $O(np)$ vs. $O(n^2)$ dense. Finance examples: tridiagonal covariance structures in state-space models, banded Jacobians in term-structure PDEs.

### 2.6.2 Fill-in and ordering

Direct factorization of a sparse matrix introduces **fill-in**: zeros become nonzero in $L,U$. The ordering of unknowns determines fill-in magnitude. **Minimum degree** (AMD, approximate minimum degree) and **nested dissection** (METIS/SCOTCH) orderings reduce fill dramatically. For a 2D Laplacian on a $k\times k$ grid ($n=k^2$): natural ordering gives $O(n^{3/2})$ fill; nested dissection gives $O(n \log n)$ fill and $O(n^{3/2})$ factorization flops vs. $O(n^3)$ dense — the reason sparse direct solvers (UMFPACK, MUMPS, SuperLU) remain competitive for 2D/3D PDE problems up to ~$10^6$ unknowns.

### 2.6.3 Sparsity in finance

- **Factor models:** covariance $\Sigma = BFB^T + D$ with $k$ factors has a sparse-plus-low-rank structure; the Sherman–Morrison–Woodbury formula inverts it via $k\times k$ solves — this is exactly how Barra/ Axioma risk models operate.
- **Credit networks:** migration intensity matrices and contagion graph Laplacians are sparse.
- **PDE pricing:** finite-difference discretizations of Black–Scholes-type operators yield tridiagonal (1D) or sparse (2D/3D) systems solved thousands of times per calibration.

## 2.7 Preconditioning

A preconditioner $M \approx A$ transforms the system so the preconditioned matrix $M^{-1}A$ has clustered eigenvalues. Requirements: (i) $M^{-1}v$ computable cheaply; (ii) $M$ captures the "difficult" part of $A$; (iii) for CG, $M$ must be SPD.

### 2.7.1 Classical preconditioners

- **Jacobi (diagonal):** $M = \mathrm{diag}(A)$. Trivial cost; helps when diagonal dominance is moderate. Often nearly useless for anisotropic problems.
- **SSOR:** symmetric successive over-relaxation; $M = (D+\omega L)D^{-1}(D+\omega L^T)/(\omega(2-\omega))$ — a good compromise between cost and quality.
- **Incomplete LU (ILU($p$)):** LU factorization dropping fill beyond level $p$ (or by threshold). ILU(0) preserves the sparsity pattern; ILUT uses dual dropping criteria. Strong general-purpose preconditioner for nonsymmetric problems; for SPD problems ILU may break symmetry — use IC (incomplete Cholesky) instead.
- **Incomplete Cholesky (IC/ICT):** modified IC keeps the factor SPD.

### 2.7.2 Multigrid and domain decomposition

**Algebraic multigrid (AMG)** builds a hierarchy of progressively coarser problems by aggregating strongly-coupled unknowns, then cycles (V/W) between smooth error-reduction (Gauss–Seidel/Jacobi sweeps) on fine levels and coarse-grid correction. Convergence is mesh-independent — $O(1)$ iterations regardless of $n$ — making AMG the method of choice for elliptic PDEs (Poisson, Black–Scholes in multiple dimensions). **Domain decomposition** (Schwarz methods) partitions the domain, solves subproblems in parallel, and iterates on interface conditions — the parallel-scaling backbone for distributed PDE solvers.

### 2.7.3 Physics-based preconditioning in finance

For option-pricing PDEs, preconditioners exploiting the known Black–Scholes operator (e.g., using the constant-coefficient part as $M$, solved by FFT or sparse direct) dramatically accelerate GMRES on stochastic-volatility and local-vol operators. For portfolio optimization, constraint preconditioners (projecting onto the feasible affine subspace before iterating) turn an ill-conditioned KKT system into a well-conditioned reduced system.

## 2.8 Stopping criteria and reliability

Iterative solvers need stopping rules balancing accuracy and cost:

- **Residual tolerance:** $\|r_k\|/\|b\| \le \tau$ with $\tau \sim 10^{-8}$–$10^{-10}$ for double precision pricing work; looser ($10^{-4}$) acceptable inside Newton outer loops (inexact Newton, see file 04).
- **Stagnation detection:** relative residual reduction over $p$ iterations below threshold → restart or escalate preconditioner quality.
- **Divergence guards:** for BiCGStab, monitor $\rho$ and $\omega$ parameters; breakdown requires fallback to GMRES.

Backward-error interpretation: iterative methods produce $x_k$ with small *residual* $\|b - Ax_k\|$, which bounds the backward error directly — a desirable property absent from truncated direct methods.

## 2.9 Performance engineering notes

- **SpMV dominates:** iteration cost is essentially matvec cost. For CSR on CPU, memory-bandwidth-bound; achieving >50% of peak requires cache-blocking or ELL/SELL formats on GPU. cuSPARSE and Ginkgo provide optimized SpMV.
- **Communication:** in distributed settings (MPI), each iteration requires an all-reduce for inner products — latency-bound at scale; pipelined/reduced-communication Krylov variants (Communication-Avoiding CG, s-step methods) reduce global synchronizations by a factor of $s$.
- **Mixed precision:** store the matrix in single precision for the matvec but accumulate residuals in double; or use "single-precision preconditioner, double-precision outer iteration" — halves memory traffic with minimal accuracy loss for well-conditioned preconditioned systems.

## 2.10 References

- Saad, Y. (2003). *Iterative Methods for Sparse Linear Systems*, 2nd ed. SIAM. — definitive Krylov reference.
- Greenbaum, A. (1997). *Iterative Methods for Solving Linear Systems*. SIAM.
- Barrett, R. et al. (1994). *Templates for the Solution of Linear Systems*. SIAM. — practical selection guide.
- van der Vorst, H. A. (2003). *Iterative Krylov Methods for Large Linear Systems*. Cambridge UP.
- Trefethen, L. N. & Bau, D. (1997). *Numerical Linear Algebra*. SIAM. — CG derivation and analysis.
- Briggs, W. L., Henson, V. E. & McCormick, S. F. (2000). *A Multigrid Tutorial*, 2nd ed. SIAM.
- Trottenberg, U., Oosterlee, C. W. & Schüller, A. (2001). *Multigrid*. Academic Press.
- Hestenes, M. R. & Stiefel, E. (1952). "Methods of conjugate gradients for solving linear systems." *J. Res. NBS* 49. — original CG.
