---
title: Matrix and Tensor Analysis for Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/02_MATHEMATICAL_FOUNDATIONS/23_MATRIX_AND_TENSOR_ANALYSIS.md
document_type: document
last_reviewed: 2026-11-30
---
# Matrix and Tensor Analysis for Quantitative Finance

## 1. Introduction

Matrices and tensors are the algebraic objects underlying every multi-asset, multi-factor, and multi-dimensional problem in quantitative finance. Covariance matrices encode dependence; factor loading matrices encode exposure; correlation tensors encode higher-order dependence; and the spectra of these objects determine risk, hedging, and the feasibility of diversification. This document develops the matrix and tensor theory actually used in finance: the spectral theory of symmetric and general matrices, positive (semi)definite matrices and their factorizations, matrix norms and perturbation theory, structured matrices (covariance, correlation, factor, sparse), matrix functions (square roots, exponentials, logarithms), tensor decompositions and their financial applications, and the specialized matrix problems of portfolio theory, risk management, and multi-asset derivative pricing.

## 2. Spectral Theory of Matrices

### 2.1 Eigenvalues and Eigenvectors

For $A \in \mathbb{C}^{n \times n}$, an eigenvalue $\lambda$ and eigenvector $v \ne 0$ satisfy $Av = \lambda v$. The eigenvalues are roots of the characteristic polynomial $\det(A - \lambda I) = 0$; they are the diagonal entries of the Schur form and are invariant under similarity transformations. The **spectral radius** $\rho(A) = \max_i |\lambda_i|$ governs asymptotic behavior of powers $A^k$ and of discrete-time dynamical systems $x_{k+1} = Ax_k$: the system is stable iff $\rho(A) < 1$.

### 2.2 Symmetric and Hermitian Matrices

For real symmetric $A = A^T$ (or complex Hermitian $A = A^*$), the spectral theorem gives $A = Q\Lambda Q^T$ with $Q$ orthogonal and $\Lambda = \mathrm{diag}(\lambda_1, \ldots, \lambda_n)$ real. Eigenvectors for distinct eigenvalues are orthogonal; the eigendecomposition is backward stable and eigenvalues are perfectly conditioned ($\kappa(\lambda_i) = 1$). Every symmetric matrix is diagonalizable; symmetric matrices have real spectra — this is why covariance matrices, Hessians of convex functions, and generator matrices of reversible Markov chains are analyzed spectrally. The **Courant–Fischer theorem** gives the eigenvalues as extrema of the Rayleigh quotient:
$$\lambda_k = \max_{\dim V = k} \min_{x \in V, \|x\|=1} x^T A x = \min_{\dim W = n-k+1} \max_{x \in W, \|x\|=1} x^T A x,$$
so $\lambda_{\max}(A) = \max_{\|x\|=1} x^TAx$ and $\lambda_{\min}(A) = \min_{\|x\|=1} x^TAx$. This variational characterization underlies power iteration (converges to the dominant eigenvector at rate $|\lambda_2/\lambda_1|$), Lanczos iteration (optimal Krylov approximation of extreme eigenvalues), and the proof that the largest eigenvalue of a covariance matrix is bounded by the maximum variance.

### 2.3 Positive (Semi)Definite Matrices

A symmetric matrix $A$ is **positive semidefinite** (PSD) if $x^TAx \ge 0$ for all $x$, equivalently all eigenvalues $\ge 0$, equivalently $A = BB^T$ for some $B$. It is **positive definite** if $x^TAx > 0$ for $x \ne 0$, equivalently eigenvalues $> 0$, equivalently all leading principal minors $> 0$ (Sylvester's criterion) and Cholesky exists. PSD matrices are exactly the covariance matrices of random vectors: $\Sigma = \mathbb{E}[(X - \mu)(X-\mu)^T] = LL^T$ where $L$ is the matrix of factor loadings. The cone of PSD matrices $\mathbb{S}^n_+$ is a closed convex cone — the foundation of semidefinite programming (SDP) relaxations used in portfolio optimization with cardinality constraints, in correlation matrix repair, and in robust covariance estimation.

### 2.4 Singular Value Decomposition

Every $A \in \mathbb{R}^{m \times n}$ has $A = U\Sigma V^T$ with $U, V$ orthogonal and $\Sigma$ diagonal with nonnegative entries $\sigma_1 \ge \cdots \ge \sigma_r > 0 = \sigma_{r+1} = \cdots$, where $r = \mathrm{rank}(A)$. The left/right singular vectors are eigenvectors of $AA^T$ and $A^TA$ respectively. SVD gives: the spectral norm $\|A\|_2 = \sigma_1$; the Frobenius norm $\|A\|_F = \sqrt{\sum \sigma_i^2}$; the pseudo-inverse $A^+ = V\Sigma^+U^T$; and the best rank-$k$ approximation (Eckart–Young). For covariance matrices, SVD is PCA: $\Sigma = V\Lambda V^T$ with singular values $=$ eigenvalues. For non-symmetric matrices (Jacobian of a pricing map, generator of a non-reversible Markov chain, transition matrix of a credit network), SVD still applies and gives the dominant directions of sensitivity.

### 2.5 General Matrices: Schur and Jordan Forms

Every square matrix has a **Schur decomposition** $A = QTQ^*$ with $Q$ unitary and $T$ upper triangular (complex case) or quasi-triangular with $2\times2$ blocks (real case). The diagonal of $T$ contains the eigenvalues. When $A$ is diagonalizable, $T$ is diagonal and $A = V\Lambda V^{-1}$; otherwise the **Jordan canonical form** $A = PJP^{-1}$ with $J$ having eigenvalues on the diagonal and $1$'s on the superdiagonal reveals the nilpotent structure — defective eigenvalues produce polynomial growth $t^k e^{\lambda t}$ in matrix exponentials, which matters for stability analysis of non-diagonalizable generators (e.g., at bifurcations in regime-switching models).

## 3. Matrix Norms and Perturbation Theory

### 3.1 Matrix Norms

A matrix norm $\|A\|$ is a vector norm on $\mathbb{R}^{mn}$. The **induced (operator) norms** $\|A\|_p = \sup_{x \ne 0} \|Ax\|_p/\|x\|_p$ satisfy $\|AB\|_p \le \|A\|_p\|B\|_p$ and $\|Ax\|_p \le \|A\|_p\|x\|_p$. Key cases:

- $\|A\|_1 = \max_j \sum_i |a_{ij}|$ (max absolute column sum).
- $\|A\|_\infty = \max_i \sum_j |a_{ij}|$ (max absolute row sum).
- $\|A\|_2 = \sigma_1(A)$ (largest singular value).
- $\|A\|_F = \sqrt{\sum_{ij} a_{ij}^2}$ (Frobenius — not induced but unitarily invariant).

The **spectral radius** satisfies $\rho(A) \le \|A\|$ for any induced norm; $\lim_{k\to\infty} \|A^k\|^{1/k} = \rho(A)$ (Gelfand's formula). For symmetric $A$, $\rho(A) = \|A\|_2$.

### 3.2 Perturbation Theory

For $A$ nonsingular and perturbation $E$, the solution of $(A+E)x = b$ satisfies
$$\frac{\|\hat x - x\|}{\|x\|} \le \kappa(A)\frac{\|E\|}{\|A\|} + O(\|E\|^2), \qquad \kappa(A) = \|A\|\,\|A^{-1}\|.$$
The condition number $\kappa_p(A) = \|A\|_p\|A^{-1}\|_p$ measures worst-case sensitivity; $\kappa_2(A) = \sigma_1/\sigma_n$ for general matrices and $= \lambda_{\max}/\lambda_{\min}$ for SPD matrices. **Backward error analysis** shows that computed solutions of $Ax=b$ by LU/QR/Cholesky solve a perturbed system $(A+\Delta A)\hat x = b$ with $\|\Delta A\|/\|A\| = O(u)$ — so the forward error is $\kappa(A) \cdot O(u)$, unavoidable for ill-conditioned $A$. For eigenvalue problems, perturbation bounds involve eigenvector conditioning: a simple eigenvalue $\lambda$ of $A$ moves by at most $\kappa(\lambda)\|E\|$ where $\kappa(\lambda) = 1/|y^*x|$ for normalized left/right eigenvectors $y, x$; for normal matrices $\kappa(\lambda) = 1$.

### 3.3 Applications to Finance

- **Covariance inversion**: $\Sigma^{-1}$ for a sample covariance has condition number inflated by eigenvalue dispersion; shrinkage reduces $\kappa$ at cost of bias.
- **Hedging matrices**: the matrix of asset sensitivities (deltas, gammas) in a multi-asset hedge is often ill-conditioned because assets are highly correlated; regularization or factor-based hedging is required.
- **PDE discretization**: the discrete operator inherits conditioning from the continuous problem; parabolic PDEs have condition number $O(h^{-2})$ in grid spacing $h$.
- **Calibration Jacobians**: the sensitivity matrix $J = \partial(\text{prices})/\partial(\text{parameters})$ is typically ill-conditioned because prices are insensitive to some parameter combinations (e.g., Heston $\kappa$ and $\theta$ are partially redundant); the small singular values correspond to parameter directions that are unidentifiable from the data — truncated SVD or Tikhonov regularization is mandatory.

## 4. Matrix Functions and Structured Matrices

### 4.1 Matrix Functions

For a diagonalizable $A = V\Lambda V^{-1}$, a matrix function $f(A) = Vf(\Lambda)V^{-1} = \sum_i f(\lambda_i) v_i w_i^T$ where $w_i$ are left eigenvectors. For non-diagonalizable $A$, $f(A)$ is defined via the Jordan form or via the Dunford–Schwartz integral $f(A) = \frac{1}{2\pi i}\oint_\Gamma f(z)(zI - A)^{-1}dz$. Key matrix functions:

- **Matrix exponential** $e^{At} = \sum_k (At)^k/k!$: solves $\dot x = Ax$; used in term-structure models ($e^{At}$ propagates the state), in Markov chain transition matrices ($P(t) = e^{Qt}$), and in computing matrix powers of transition matrices.
- **Matrix square root** $A^{1/2}$: for SPD $A$, the unique SPD square root via eigendecomposition $A^{1/2} = V\Lambda^{1/2}V^T$; used in sampling $N(0,\Sigma)$ as $\Sigma^{1/2}Z$ and in computing matrix geometric means.
- **Matrix logarithm** $\log A$: for SPD $A$, $\log A = V\log(\Lambda)V^T$; used in matrix-valued geometric Brownian motion (Wishart processes) and in information geometry (the log-Euclidean metric on covariance matrices).
- **Matrix inverse** $A^{-1}$: computed by LU/Cholesky solve; for SPD, Cholesky-based inverse is stable but unnecessary — solve $Ax=b$ directly.

### 4.2 Structured Matrices

- **Toeplitz matrices** $T_{ij} = t_{i-j}$: covariance of stationary processes; diagonalized approximately by FFT via circulant embedding.
- **Circulant matrices**: diagonalized exactly by the DFT; $C = F^*\Lambda F$ with $\Lambda$ the DFT of the first column.
- **Hankel matrices**: $H_{ij} = h_{i+j}$; arise in moment problems and in the analysis of orthogonal polynomials.
- **Sparse matrices**: PDE discretizations, graph Laplacians of credit networks, factor models.
- **Kronecker products** $A \otimes B$: block structure for multi-asset problems; $(A\otimes B)(x\otimes y) = (Ax)\otimes(By)$; eigenvalues of $A\otimes B$ are products $\lambda_i(A)\mu_j(B)$.
- **Low-rank plus diagonal**: $A = UV^T + D$ — the structure of factor models and of shrinkage estimators.
- **Hierarchically semiseparable (HSS) and $\mathcal{H}$-matrices**: data-sparse formats for covariance matrices of size $10^5$–$10^6$ with $O(n \log n)$ storage.

## 5. Tensor Analysis

### 5.1 What Tensors Are

A **tensor** of order $d$ is a multidimensional array $T \in \mathbb{R}^{n_1 \times \cdots \times n_d}$; order-1 tensors are vectors, order-2 are matrices, order-3 are "three-way" arrays. In finance, tensors arise as: correlation tensors $C_{ijk}$ (third-order dependence), implied-volatility surfaces $\Sigma(K,T)$ viewed as matrices or as order-3 tensors $(underlying, strike, maturity)$, term-structure cubes $(time, maturity, factor)$, and multi-asset covariance tensors for basket products. The algebra of tensors generalizes matrix algebra but loses many nice properties — tensor rank is NP-hard to compute, tensor decomposition is not unique, and the spectral theory is much less developed.

### 5.2 Tensor Decompositions

- **CP decomposition** (CANDECOMP/PARAFAC): $T \approx \sum_{r=1}^R \lambda_r \, a_r \circ b_r \circ c_r$ where $\circ$ denotes outer product and $a_r \in \mathbb{R}^{n_1}$, $b_r \in \mathbb{R}^{n_2}$, $c_r \in \mathbb{R}^{n_3}$. The minimal $R$ is the **tensor rank** — unlike matrix rank, it can exceed all dimensions and is NP-hard to compute. CP is unique under mild conditions (Kruskal's theorem) — the basis of independent component analysis (ICA) for separating mixed signals.
- **Tucker decomposition**: $T \approx \mathcal{G} \times_1 A \times_2 B \times_3 C$ where $\mathcal{G}$ is a small core tensor and $A, B, C$ are factor matrices; equivalent to a sequence of matrix SVDs along each mode (higher-order SVD, HOSVD). Tucker always exists, is essentially unique up to rotations, and is the workhorse of multi-way data analysis — used for compressing volatility surfaces, term-structure dynamics, and multi-asset return panels.
- **Tensor-train (TT) decomposition**: $T(i_1,\ldots,i_d) = G_1(i_1)G_2(i_2)\cdots G_d(i_d)$ with matrix-valued factors $G_k$ of bounded rank — a chain-structured low-rank format that scales linearly in dimension $d$, used for high-dimensional option pricing (tensor-train approximation of the value function on sparse grids) and for compressing multi-factor term-structure models.

### 5.3 Financial Applications of Tensors

- **Volatility surface modeling**: a volatility surface $\sigma(K,T)$ or $\sigma(S,K,T)$ for multiple underlyings is a tensor; Tucker decomposition with a $3\times3\times3$ core captures the dominant modes (level, skew, term structure, smile) with 27 parameters vs. hundreds for a full spline — useful for calibration, interpolation, and scenario generation.
- **Correlation tensors**: third-order correlation $C_{ijk} = \mathbb{E}[r_i r_j r_k]$ measures joint tail dependence beyond pairwise correlation; tensor methods extract dominant co-movement modes (e.g., all equities crash together in stress) for systemic-risk and stress-testing applications.
- **Multi-asset basket options**: the joint density of $d$ asset prices is a $d$-dimensional object; tensor-train or sparse-grid approximations make high-dimensional integration feasible for $d$ up to ~20 where Monte Carlo is slow and full grids are impossible.
- **Term-structure dynamics**: the forward curve $f(t,T)$ over time is a matrix (time × maturity); PCA via SVD extracts the dominant modes (level, slope, curvature); tensor extensions handle multi-curve systems (OIS, LIBOR, cross-currency) as order-3 tensors (time × maturity × curve).

## 6. Matrix Analysis in Portfolio Theory

### 6.1 The Mean-Variance Problem

Markowitz portfolio optimization: $\max_w w^T\mu - \frac{\gamma}{2}w^T\Sigma w$ subject to $w^T\mathbf{1} = 1$. The solution is $w^* = \frac{1}{\gamma}\Sigma^{-1}(	ilde\mu - \nu\mathbf{1})$ where $\nu$ is the Lagrange multiplier for the budget constraint. The matrix $\Sigma^{-1}$ is the key object: it is the **precision matrix** (inverse covariance), whose entries are negative partial correlations — the basis of graphical models of dependence. For large $n$, computing $\Sigma^{-1}$ is $O(n^3)$ and numerically dangerous when $\Sigma$ is ill-conditioned; factor models $\Sigma = FF^T + D$ reduce to $O(nk^2)$ solves via the Woodbury identity $(FF^T + D)^{-1} = D^{-1} - D^{-1}F(I + F^TD^{-1}F)^{-1}F^TD^{-1}$.

### 6.2 The Error-Maximization Problem

The Markowitz optimizer is an **error maximizer**: small errors in estimated $\mu$ and $\Sigma$ produce large errors in $w^*$ because the objective is flat in some directions and steep in others. The condition number of $\Sigma$ controls the sensitivity: $\|\delta w\|/\|w\| \le \kappa(\Sigma) \cdot (\|\delta\mu\|/\|\mu\| + \|\delta\Sigma\|/\|\Sigma\|)$. For sample covariances with $n/T \approx 0.5$, $\kappa(\Sigma)$ can exceed $10^4$, making naive Markowitz useless — this is the mathematical justification for shrinkage, factor models, and constraints.

### 6.3 Constraints and Quadratic Programming

Real portfolios have constraints: no shorting ($w \ge 0$), position limits ($w_i \le w_{\max}$), sector limits, turnover limits, cardinality constraints ($\|w\|_0 \le k$). The first set is a **quadratic program** (QP): $\min \frac12 w^T\Sigma w - \mu^Tw$ s.t. $Aw \le b$, $Cw = d$; solved by active-set methods (for small $n$), interior-point methods (for medium $n$), or first-order methods (projected gradient, ADMM for large $n$). Cardinality constraints make the problem NP-hard; relaxations (LASSO penalty $\lambda\|w\|_1$, semidefinite relaxation) give practical approximations. The KKT conditions for the QP are $\Sigma w - \mu + A^T\lambda + C^T\nu = 0$ with complementary slackness — the matrix $\Sigma$ must be PSD for convexity, and the KKT system is a saddle-point problem solvable by sparse direct methods when $n$ is moderate.

## 7. Matrix Analysis in Risk Management

### 7.1 Covariance Matrix Estimation

The sample covariance $S = \frac{1}{T-1}\sum_t (r_t - \bar r)(r_t - \bar r)^T$ is the maximum likelihood estimator under Gaussianity but is noisy when $n/T$ is not small. Improvements:

- **Shrinkage**: $\hat\Sigma = (1-\alpha)S + \alpha F$ where $F$ is a structured target (single-index, constant-correlation, or identity); optimal $\alpha$ minimizes expected Frobenius loss (Ledoit–Wolf).
- **Factor models**: $\Sigma = \beta\Sigma_f\beta^T + D$ where $\beta$ is $n \times k$ factor loadings; reduces parameters from $O(n^2)$ to $O(nk)$.
- **Nonlinear shrinkage**: estimate the oracle shrinkage of each eigenvalue from the sample spectrum (Ledoit–Wolf 2012/2020) — the state of the art for large covariance estimation.
- **Robust estimators**: MCD (minimum covariance determinant), Tyler's M-estimator for elliptical distributions — resistant to outliers, important for fat-tailed returns.

### 7.2 Extreme Value and Tail Dependence

Matrix methods extend to tail dependence via **extremal correlation matrices**: for a set of assets, the extremal dependence measure $\chi_{ij} = \lim_{u\to1} \mathbb{P}(F_i(X_i) > u \mid F_j(X_j) > u)$ captures joint tail behavior beyond correlation. The extremal correlation matrix is not necessarily PSD — a useful diagnostic of model misspecification. For portfolio tail risk, the relevant object is the **tail covariance matrix** $\Sigma^{tail} = \mathbb{E}[(X - \mu)(X-\mu)^T \mathbf{1}_{\{X \in \text{tail}\}}]$ which differs from $\Sigma$ when returns are skewed — the basis of expected-shortfall-based risk measures.

### 7.3 Stress Testing and Scenario Analysis

Scenario analysis applies a matrix of shocks $\Delta r = A \epsilon$ where $A$ is the exposure matrix (sensitivities to risk factors) and $\epsilon$ is the scenario vector; portfolio P&L is $\Delta V = \Delta r^T w + \frac12 \Delta r^T \Gamma \Delta r$ where $\Gamma$ is the gamma matrix (second-order sensitivities). The matrix $\Gamma$ is typically dense and ill-conditioned for large portfolios; stress tests focus on the dominant eigen-directions of $\Gamma$ (the directions of largest convexity exposure). For credit portfolios, the exposure matrix to obligors is sparse but the joint default correlation matrix (from a Gaussian copula or intensity model) is dense — the computational challenge of CVA/Exposure calculation at scale.

## 8. Matrix Analysis in Multi-Asset Derivatives

### 8.1 Basket Options

A basket option on $d$ assets has payoff $(\sum_i w_i S_T^i - K)^+$; pricing requires the joint distribution of $(S_T^1, \ldots, S_T^d)$, encoded by the correlation matrix $\Sigma$ and the copula. For Gaussian copula with lognormal marginals, the price is a $d$-dimensional integral — feasible for $d \le 5$ by quadrature, for $d \le 20$ by Monte Carlo with variance reduction (control variates using the geometric-average approximation), and for larger $d$ by asymptotic expansions (the **Curran / Turnbull–Wakeman** approximation for large baskets) or by conditioning on the market factor (one-factor reduction reduces dimension by 1). The correlation matrix enters through Cholesky sampling: $Z = L\varepsilon$ with $\Sigma = LL^T$.

### 8.2 Quanto and Composite Options

Quanto options (payoff in foreign currency, struck in domestic) involve the correlation between asset price and exchange rate — a $2 \times 2$ correlation matrix extended to the covariance of $(S, X)$ where $X$ is the FX rate. The quanto adjustment is $\exp(-\rho\sigma_S\sigma_X T)$ — the off-diagonal element of the correlation matrix. For composite options (payoff depends on multiple underlyings in different currencies), the full covariance matrix of all underlyings and FX rates is needed — dimension grows quickly, motivating factor models.

### 8.3 American Options and Early Exercise

The value function $V(t, S)$ for an American option solves a free-boundary problem; discretization gives a sparse linear system at each time step (the Brennan–Schwartz algorithm for American puts, the penalty method for general payoffs). For multi-asset Americans, the curse of dimensionality makes PDE infeasible for $d > 3$; least-squares Monte Carlo (Longstaff–Schwartz) uses regression on basis functions — the linear algebra is the least-squares fit at each exercise date, with the design matrix being evaluations of basis functions at simulated states.

## 9. Advanced Topics

### 9.1 Matrix Perturbation for Stochastic Models

When a stochastic model's parameters are perturbed (e.g., volatility surface recalibration), the induced perturbation in prices propagates through the Jacobian $J = \partial C/\partial\theta$. The **sensitivity matrix** $S = J^T W J$ (Gauss–Newton Hessian) determines the local identifiability of parameters: small singular values of $J$ correspond to parameter combinations that are unidentifiable from prices — the mathematical reason Heston's $\kappa$ and $\theta$ are partially redundant and why regularization or reparameterization is needed.

### 9.2 Matrix Concentration Inequalities

For random matrices (sample covariance, random correlation), **matrix concentration inequalities** (Matrix Bernstein, Matrix Chernoff, Matrix Hoeffding) bound the deviation of the random matrix from its expectation in spectral norm: $\mathbb{P}(\|\hat\Sigma - \Sigma\|_2 > t) \le n \exp(-ct^2/(\sigma^2 + bt))$ — the matrix analogue of scalar Bernstein inequalities. These give finite-sample guarantees for covariance estimation and for the Marchenko–Pastur asymptotics, justifying the use of shrinkage even when $n/T$ is moderate.

### 9.3 Operator Theory and Infinite-Dimensional Matrices

For infinite-dimensional problems (term-structure curves, spatial random fields), matrices become **operators** on function spaces; the spectral theory extends to compact self-adjoint operators (Karhunen–Loève), to unbounded operators (generators of Markov semigroups), and to operator-valued stochastic processes (Hilbert-space-valued SDEs). The matrix intuition — eigenvalues, singular values, condition numbers — carries over but requires care: compact operators have discrete spectra accumulating at zero, unbounded operators have continuous spectra, and the condition number can be infinite (ill-posed inverse problems like implied-density extraction).

## 10. Summary

Matrix and tensor analysis provides the algebraic infrastructure for all multi-dimensional problems in quantitative finance. The key objects — covariance matrices, correlation matrices, factor loading matrices, Jacobian matrices, tensor decompositions — encode dependence, exposure, and sensitivity. The key tools — eigendecomposition, SVD, Cholesky, QR, tensor decompositions — provide the computational methods. The key challenges — ill-conditioning, high dimensionality, noise in estimation — are addressed by shrinkage, regularization, factor models, and low-rank approximations. Understanding these tools at the level of both theory and numerics is essential for implementing robust production systems.

## 11. Further Reading

- Horn & Johnson, *Matrix Analysis* — the definitive matrix theory reference.
- Golub & Van Loan, *Matrix Computations* — numerical algorithms for matrix decompositions.
- Trefethen & Bau, *Numerical Linear Algebra* — modern, accessible treatment.
- Higham, *Functions of Matrices* — matrix functions, square roots, logarithms.
- Kolda & Bader, "Tensor Decompositions and Applications" (2009) — comprehensive tensor review.
- Ledoit & Wolf, "Spectrum estimation: a unified framework" (2015) — optimal covariance shrinkage.
- Meucci, *Risk and Asset Allocation* — matrix methods in portfolio theory.
- Gatheral, *The Volatility Surface* — tensor methods for volatility modeling.
- Corsi, "A simple approximate long-memory model of realized volatility" — matrix methods in volatility.

## 12A. Worked Examples and Derivations

### 12A.1 Markowitz Optimization as a Matrix Problem

Given expected returns $\mu \in \mathbb{R}^n$ and covariance $\Sigma \in \mathbb{R}^{n\times n}$ (SPD), the unconstrained maximum-Sharpe portfolio solves
$$\max_w \frac{w^T\mu}{\sqrt{w^T\Sigma w}}.$$
Setting the gradient of the ratio to zero gives $\mu = \lambda \Sigma w$ for some scalar $\lambda$, so $w \propto \Sigma^{-1}\mu$ — the **tangency portfolio**. Normalizing to invest fully ($w^T\mathbf{1} = 1$) introduces the budget constraint; the solution becomes
$$w^* = \frac{\Sigma^{-1}\mu}{\mathbf{1}^T\Sigma^{-1}\mu} \cdot \frac{1}{\gamma} + \text{(constraint correction)},$$
more precisely $w^* = \frac{1}{\gamma}\Sigma^{-1}(\mu - r_f\mathbf{1})$ when a risk-free rate $r_f$ is present and the budget constraint is handled by the Lagrange multiplier. The expected excess return is $\mu_e^Tw^* = \frac{1}{\gamma}(\mu - r_f\mathbf{1})^T\Sigma^{-1}(\mu - r_f\mathbf{1})$ and the variance is $\frac{1}{\gamma^2}(\mu - r_f\mathbf{1})^T\Sigma^{-1}(\mu - r_f\mathbf{1})$ — the **information ratio** is $\sqrt{SR}$ where $SR = (\mu - r_f\mathbf{1})^T\Sigma^{-1}(\mu - r_f\mathbf{1})$ is the squared Sharpe ratio of the tangency portfolio. This is the matrix formulation of the Capital Asset Pricing Model's prediction: the market portfolio is the tangency portfolio, and all efficient portfolios are combinations of it and the risk-free asset.

The **minimum-variance portfolio** ignores $\mu$ and minimizes $w^T\Sigma w$ subject to $w^T\mathbf{1} = 1$: $w_{mv} = \Sigma^{-1}\mathbf{1}/(\mathbf{1}^T\Sigma^{-1}\mathbf{1})$. Its variance is $1/(\mathbf{1}^T\Sigma^{-1}\mathbf{1})$ — the reciprocal of the sum of all entries of $\Sigma^{-1}$. For a diagonal $\Sigma$ (uncorrelated assets), $w_{mv} \propto 1/\sigma_i^2$ — inverse-variance weighting; for correlated assets, the off-diagonal terms of $\Sigma^{-1}$ adjust for hedging opportunities (assets that hedge each other get higher weight).

### 12A.2 Covariance Matrix Cleaning via Eigenvalue Shrinkage

The sample covariance $S$ has eigenvalues that are biased: the largest are overestimated, the smallest underestimated, and the eigenvectors are inconsistent when $n/T$ is not small. **Eigenvalue clipping** (replace eigenvalues below a threshold with the average of the discarded ones) is the simplest cleaning. **Linear shrinkage** $\hat\Sigma = (1-\alpha)S + \alpha F$ moves the spectrum toward the target $F$'s spectrum. **Nonlinear shrinkage** (Ledoit–Wolf) applies a different shrinkage intensity to each eigenvalue, estimated from the sample spectrum via the Marchenko–Pastur equation — it optimally denoises each eigenvalue while preserving the eigenvectors (which are consistent for the top eigenvectors when $n/T < 1$). The oracle shrinkage intensity for eigenvalue $\lambda_i$ is approximately
$$d_i^* \approx \frac{\lambda_i}{|1 - c - c\lambda_i \breve m(\lambda_i)|^2},$$
where $\breve m$ is the Stieltjes transform of the sample spectral distribution — computable numerically from the observed eigenvalues. This is the state-of-the-art covariance estimator for large portfolios.

### 12A.3 Cholesky Factorization of a Correlation Matrix

For a correlation matrix $R$ (SPD, unit diagonal), the Cholesky factorization $R = LL^T$ has a direct interpretation: the $i$-th row of $L$ gives the factor loadings of asset $i$ on $i$ orthogonal factors. The first factor explains $L_{11}^2 = R_{11} = 1$... more precisely, the variance explained by factor $j$ is $\sum_i L_{ij}^2$ — the sum of squared loadings on that factor. For an equicorrelation matrix $R_{ij} = \rho$ for $i \ne j$, $R_{ii} = 1$, the Cholesky factor has first column $\sqrt{\rho}$ for all rows and remaining columns forming an orthonormal basis of the orthogonal complement scaled by $\sqrt{1-\rho}$ — the **one-factor model** representation: $r_i = \sqrt{\rho}\,f + \sqrt{1-\rho}\,\varepsilon_i$ where $f$ is the market factor and $\varepsilon_i$ are idiosyncratic. This is the matrix basis of the Capital Asset Pricing Model: the market factor is the first principal component, and the remaining factors are idiosyncratic or sector factors.

### 12A.4 Tensor Decomposition of a Volatility Surface

A volatility surface $\sigma(K, T)$ for a single underlying is a matrix; for multiple underlyings $\sigma(S, K, T)$ it is an order-3 tensor. The **Tucker decomposition** with ranks $(r_S, r_K, r_T)$ writes
$$\sigma(s,k,t) \approx \sum_{i=1}^{r_S}\sum_{j=1}^{r_K}\sum_{l=1}^{r_T} g_{ijl}\, u_i(s)\, v_j(k)\, w_l(t),$$
where $g$ is a small core tensor and $u, v, w$ are factor matrices. For equity index surfaces, $r_S = r_K = r_T = 3$ typically captures >99% of variance: the modes correspond to (i) overall level (ATM vol), (ii) skew (strike dependence), (iii) term structure (maturity dependence), and (iv) smile curvature (second-order strike dependence). The Tucker core $g$ encodes the interactions between modes — e.g., how skew changes with maturity. This decomposition is used for: (a) interpolation between quoted strikes/maturities (evaluate the factor matrices at new points and sum); (b) scenario generation (perturb the core tensor); (c) calibration (fit the core tensor to market prices, holding the factor matrices fixed from PCA of historical surfaces); (d) compression (store $3 \times 3 \times 3 = 27$ core parameters + factor matrices instead of a full $100 \times 50 \times 20$ surface).

### 12A.5 Matrix Exponential for Term-Structure Models

In a Gaussian HJM model, the forward curve evolves as $df(t,T) = \alpha(t,T)dt + \sigma(t,T)dW_t$; the integrated short rate $\int_0^T r_s ds$ determines bond prices $P(t,T) = \mathbb{E}[e^{-\int_t^T r_s ds}]$. For a Markovian short-rate model $dr_t = b(r_t)dt + \sigma(r_t)dW_t$, the bond price $P(t,T,r_t)$ solves the PDE $\partial_t P + \mathcal{L}P - rP = 0$; for the Hull–White model $dr_t = (\theta(t) - \kappa r_t)dt + \sigma dW_t$ the solution is Gaussian and $P(t,T)$ has closed form involving $e^{-\kappa(T-t)}$ — the matrix exponential of the mean-reversion matrix. For multi-factor models, the state vector $x_t$ evolves as $dx_t = Ax_t dt + \Sigma dW_t$ and bond prices are $P(t,T) = e^{a(t,T) + b(t,T)^T x_t}$ where $b(t,T) = -(I - e^{-A(T-t)})A^{-1}\Sigma\Sigma^T \cdots$ — the matrix exponential $e^{-A(T-t)}$ propagates the factor structure. Computing $e^{At}$ for the $k \times k$ factor matrix $A$ ($k \le 5$ typically) is trivial via eigendecomposition; for large $k$ (curve models with many factors), scaling-and-squaring with Padé approximation is used.

## 12B. Key Theorems and Proofs

### 12B.1 The Spectral Theorem for Symmetric Matrices

**Statement.** Every real symmetric matrix $A = A^T$ has $n$ real eigenvalues $\lambda_1 \ge \cdots \ge \lambda_n$ and an orthonormal basis of eigenvectors; $A = Q\Lambda Q^T$.

**Proof sketch.** Existence of at least one eigenvalue: the unit sphere is compact, so the Rayleigh quotient $x^TAx$ attains its maximum $\lambda_1$ at some unit $x_1$; the gradient condition gives $Ax_1 = \lambda_1 x_1$. For distinct eigenvalues, eigenvectors are orthogonal: $\lambda_i x_i^Tx_j = x_i^TAx_j = \lambda_j x_i^Tx_j$ implies $(\lambda_i - \lambda_j)x_i^Tx_j = 0$. For repeated eigenvalues, the eigenspace is the kernel of $A - \lambda I$, which has an orthonormal basis by Gram–Schmidt. Induction on the orthogonal complement gives the full decomposition. Reality of eigenvalues: $\lambda = x^TAx$ is real for real $x$; for complex eigenvector $v$, $\bar v^T A v = \lambda \bar v^T v = \lambda\|v\|^2$ and also $= \overline{v^T A v} = \bar\lambda\|v\|^2$, so $\lambda = \bar\lambda$.

### 12B.2 The Eckart–Young Theorem

**Statement.** For $A \in \mathbb{R}^{m\times n}$ with SVD $A = \sum_i \sigma_i u_i v_i^T$, the best rank-$k$ approximation in both spectral and Frobenius norms is $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$.

**Proof.** Let $B = \sum_{i=1}^k \alpha_i u_i v_i^T + \sum_{i>k} \beta_i u_i v_i^T$ be any rank-$k$ matrix in the singular basis (the general case follows by rotation). The rank constraint forces at least $n-k$ of the $\beta_i$ to vanish... more precisely, $\mathrm{rank}(B) \le k$ implies $B$ cannot have nonzero components in all $n-k$ directions orthogonal to the top-$k$ left singular subspace. The error $A - B = \sum_i (\sigma_i - \alpha_i)u_iv_i^T - \sum_{i>k}\beta_i u_iv_i^T$ has Frobenius norm squared $\sum_i (\sigma_i - \alpha_i)^2 + \sum_{i>k}\beta_i^2$ minimized by $\alpha_i = \sigma_i$ for $i \le k$ and $\beta_i = 0$, giving $\|A - A_k\|_F^2 = \sum_{i>k}\sigma_i^2$. For spectral norm, the same choice minimizes $\max_i |\sigma_i - \alpha_i|$ subject to the rank constraint.

### 12B.3 The Woodbury Matrix Identity

**Statement.** For $A \in \mathbb{R}^{n\times n}$ invertible, $U \in \mathbb{R}^{n\times k}$, $C \in \mathbb{R}^{k\times k}$ invertible, $V \in \mathbb{R}^{n\times k}$:
$$(A + UCV^T)^{-1} = A^{-1} - A^{-1}U(C^{-1} + V^TA^{-1}U)^{-1}V^TA^{-1}.$$

**Proof.** Verify by multiplication: $(A + UCV^T)(A^{-1} - A^{-1}U(C^{-1} + V^TA^{-1}U)^{-1}V^TA^{-1}) = I + UCV^TA^{-1} - U(C^{-1} + V^TA^{-1}U)^{-1}V^TA^{-1} - UCV^TA^{-1}U(C^{-1} + V^TA^{-1}U)^{-1}V^TA^{-1}$. The last two terms combine: $-U[(C^{-1} + V^TA^{-1}U)^{-1} + CV^TA^{-1}U(C^{-1} + V^TA^{-1}U)^{-1}]V^TA^{-1} = -U[(I + CV^TA^{-1}U)(C^{-1} + V^TA^{-1}U)^{-1}]V^TA^{-1}$. Now $(I + CV^TA^{-1}U) = C(C^{-1} + V^TA^{-1}U)$, so the bracket is $C(C^{-1} + V^TA^{-1}U)(C^{-1} + V^TA^{-1}U)^{-1} = C$, giving $-UCV^TA^{-1}$, which cancels the $+UCV^TA^{-1}$ term. Hence the product is $I$.

**Application.** For a factor model $\Sigma = FF^T + D$ with $D$ diagonal, $\Sigma^{-1}w = D^{-1}w - D^{-1}F(I + F^TD^{-1}F)^{-1}F^TD^{-1}w$ — the $n \times n$ inversion reduces to a $k \times k$ inversion ($k$ = number of factors), reducing cost from $O(n^3)$ to $O(nk^2 + k^3)$.

### 12B.4 Courant–Fischer and the Power Method

**Statement (Courant–Fischer).** For symmetric $A$ with eigenvalues $\lambda_1 \ge \cdots \ge \lambda_n$:
$$\lambda_k = \max_{\dim V = k}\min_{x \in V, \|x\|=1} x^TAx = \min_{\dim W = n-k+1}\max_{x \in W, \|x\|=1} x^TAx.$$

**Proof sketch.** Let $V_k = \mathrm{span}(v_1, \ldots, v_k)$ be the top-$k$ eigenvector span. For any $k$-dimensional $V$, $V$ intersects $v_{k+1}^\perp$ nontrivially (dimension argument: $\dim V + \dim v_{k+1}^\perp = k + (n-1) > n$), so there is unit $x \in V$ with $x \perp v_1, \ldots, v_k$, giving $x^TAx \le \lambda_{k+1}$... the max-min formula follows by choosing $V = V_k$ and noting $x^TAx \ge \lambda_k$ for $x \in V_k$. The min-max formula is analogous.

**Power method.** Iterate $x_{k+1} = Ax_k/\|Ax_k\|$; converges to the dominant eigenvector at rate $|\lambda_2/\lambda_1|$ per step. For covariance matrices, $\lambda_1 \gg \lambda_2$ (market factor dominates), so convergence is fast — typically 10–50 iterations for the market eigenvector. **Lanczos iteration** builds the Krylov space $\mathcal{K}_k(A, b)$ and computes the Ritz values (eigenvalue approximations) via a small tridiagonal eigenproblem — optimal for extreme eigenvalues, used in large-scale PCA and in computing the smallest eigenvalues of covariance matrices (the ones that matter for minimum-variance portfolios).

## 12. Exercises and Problems

1. Prove the spectral theorem for real symmetric matrices and derive the Courant–Fischer variational characterization of eigenvalues.
2. Show that a matrix is PSD iff all its eigenvalues are nonnegative, and iff it can be written as $BB^T$ for some $B$.
3. Compute the SVD of a rank-2 matrix and verify the Eckart–Young theorem for the best rank-1 approximation.
4. Prove that the condition number of a covariance matrix satisfies $\kappa(\Sigma) \ge \lambda_{\max}/\lambda_{\min}$ and explain why this makes inverse covariance unstable.
5. Derive the Woodbury identity $(A + UCV^T)^{-1} = A^{-1} - A^{-1}U(C^{-1} + V^TA^{-1}U)^{-1}V^TA^{-1}$ and apply it to factor-model covariance inversion.
6. Implement the Marchenko–Pastur law and determine the optimal number of factors to retain for a covariance matrix with $n/T = 0.5$.
7. Prove that the tensor rank can exceed the matrix rank of any unfolding and construct an example.
8. Show that the CP decomposition is unique under Kruskal's condition and explain its application to ICA.
9. Derive the Tikhonov regularization solution and interpret the filter factors $\sigma_i^2/(\sigma_i^2 + \lambda)$.
10. Compute the condition number of the Black–Scholes pricing operator as a function of grid spacing and explain why implicit schemes are necessary.
