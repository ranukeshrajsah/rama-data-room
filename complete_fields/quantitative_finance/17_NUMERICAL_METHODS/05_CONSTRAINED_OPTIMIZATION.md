---
title: "05 — Constrained and Structured Optimization"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/05_CONSTRAINED_OPTIMIZATION.md
document_type: document
last_reviewed: 2026-11-30
active_set_qp: "maintain a working set of binding inequality constraints, solve the equality-constrained QP (a linear system), check KKT multipliers, add/drop constraints. Guaranteed finite convergence for convex QPs; efficient for small-to-medium problems and warm-starting."
---
# 05 — Constrained and Structured Optimization

## 5.1 The constrained optimization problem

Most financial optimization problems are constrained: portfolios must satisfy budget, long-only, turnover, and factor-exposure constraints; calibrations must respect parameter bounds ($\sigma > 0$, $|\rho| < 1$); risk limits impose inequality constraints. The general problem:

$$
\begin{aligned}
\min_{x \in \mathbb{R}^n} &\quad f(x) \\
s.t. &\quad c_i(x) = 0, \; i = 1..m_e \quad \text{(equalities)}\\
&\quad c_i(x) \ge 0, \; i = m_e+1..m \quad \text{(inequalities)}\\
&\quad l \le x \le u \quad \text{(bounds)}.
\end{aligned}
$$

Solution approaches divide into: (i) **penalty/augmented Lagrangian** methods that convert constraints into the objective; (ii) **active-set** methods that identify the binding constraints and solve equality-constrained subproblems; (iii) **interior-point methods** that keep iterates strictly feasible via barrier functions; (iv) **first-order splitting methods** (projected gradient, ADMM, proximal) suited to huge-scale or nonsmooth problems; (v) **SQP** (sequential quadratic programming) which solves a sequence of QP approximations.

## 5.2 Optimality conditions: KKT

At a local minimizer $x^*$ satisfying a constraint qualification (LICQ: active constraint gradients linearly independent; or MFCQ), there exist multipliers $\lambda, \mu \ge 0$ such that

$$
\begin{aligned}
\nabla f(x^*) - \sum_i \lambda_i \nabla c_i(x^*) - \sum_j \mu_j \nabla c_j(x^*) &= 0,\\
c_i(x^*) &= 0, \quad \mu_j c_j(x^*) = 0, \quad \mu_j \ge 0.
\end{aligned}
$$

These **Karush–Kuhn–Tucker conditions** generalize $\nabla f = 0$; the complementarity $\mu_j c_j = 0$ encodes that multipliers are nonzero only for binding constraints. For convex problems with linear constraints, KKT is sufficient — portfolio problems with quadratic objectives and linear constraints are the canonical convex case where KKT fully characterizes the optimum.

## 5.3 Quadratic programming

When $f$ is quadratic and constraints linear,

$$
\min_x \tfrac12 x^T Q x + g^T x \quad \text{s.t.} \quad Ax = b, \; Cx \ge d,
$$

the problem is a **QP**. KKT conditions form a linear system:

$$
\begin{pmatrix} Q & A^T & -C^T \\ A & 0 & 0 \\ C & 0 & -M \end{pmatrix}
\begin{pmatrix} x \\ \lambda \\ \mu \end{pmatrix}
= \begin{pmatrix} -g \\ b \\ d \end{pmatrix},
$$

where $M = \mathrm{diag}(\mu_j / c_j)$ arises from the primal-dual interior-point formulation.

**Portfolio optimization is the archetypal QP:** minimize $\tfrac12 w^T \Sigma w - \mu^T w$ subject to $\mathbf{1}^T w = 1$, $w \ge 0$, and possibly turnover/factor constraints. With $n \sim 10^3$–$10^4$ assets, interior-point methods solve this in tens of iterations, each requiring a sparse KKT solve — see §5.4.

**Active-set QP:** maintain a working set of binding inequality constraints, solve the equality-constrained QP (a linear system), check KKT multipliers, add/drop constraints. Guaranteed finite convergence for convex QPs; efficient for small-to-medium problems and warm-starting.

## 5.4 Interior-point methods

Interior-point (barrier) methods handle inequalities by keeping $x$ strictly inside the feasible region. For inequality constraints $c_j(x) \ge 0$, introduce slack $s_j > 0$ and barrier parameter $t > 0$:

$$
\min f(x) - \frac{1}{t} \sum_j \log s_j \quad \text{s.t. } c_j(x) - s_j = 0.
$$

As $t \to \infty$, the barrier term vanishes and the solution approaches the constrained optimum. The **primal-dual interior-point method** maintains primal variables $(x,s)$ and dual variables $(\lambda,\mu)$ and applies Newton's method to the KKT system with a centering parameter $\sigma$ controlling how aggressively to approach the boundary:

$$
\begin{pmatrix} \nabla^2_{xx} \mathcal{L} & A^T & C^T \\ A & 0 & 0 \\ C & 0 & S^{-1} M \end{pmatrix}
\begin{pmatrix} \Delta x \\ \Delta\lambda \\ \Delta\mu \end{pmatrix}
= -\begin{pmatrix} \nabla_x \mathcal{L} \\ Ax - b \\ Cx - s + \sigma \mu/t \end{pmatrix}.
$$

**Convergence:** polynomial-time (Nesterov–Nemirovskii); in practice 10–50 iterations to high accuracy. Each iteration solves a symmetric indefinite KKT system via sparse LDLᵀ or iterative methods. For QPs the KKT matrix has special structure exploitable by dedicated solvers (OOQP, OOQP-derived OSQP for ADMM; MOSEK, Gurobi, CPLEX, Clarabel, ECOS for general convex).

**Warm-starting:** interior-point methods historically could not warm-start effectively (the central path changes); recent "infeasible-start" and predictor–corrector variants improve this — important for real-time rebalancing where yesterday's solution initializes today's solve.

## 5.5 Sequential quadratic programming (SQP)

SQP solves nonlinear programs by iteratively solving QP subproblems. At iterate $x_k$, linearize constraints and quadratically approximate the Lagrangian:

$$
\begin{aligned}
\min_p &\quad \nabla f(x_k)^T p + \tfrac12 p^T \nabla^2_{xx}\mathcal{L}(x_k,\lambda_k) p \\
s.t. &\quad c_i(x_k) + \nabla c_i(x_k)^T p = 0,\quad c_j(x_k) + \nabla c_j(x_k)^T p \ge 0.
\end{aligned}
$$

Set $x_{k+1} = x_k + p_k$ (with line search or trust region for globalization). SQP converges superlinearly; each QP is solved by an active-set or interior-point method. SQP is the method of choice for smooth nonlinear constrained problems where the Hessian of the Lagrangian is available or approximated (BFGS SQP).

## 5.6 First-order methods for large-scale problems

When $n$ is huge (e.g., $10^6$+ positions) or projections onto the feasible set are cheap, first-order methods scale better:

### 5.6.1 Projected gradient

$$
x_{k+1} = \Pi_{\mathcal{C}}(x_k - \alpha \nabla f(x_k)),
$$

where $\Pi_{\mathcal{C}}$ is the Euclidean projection onto the feasible set $\mathcal{C}$. Converges for convex $f$ with rate $O(1/k)$ (accelerated projected gradient achieves $O(1/k^2)$). Projections are easy for boxes ($\max(l, \min(u, \cdot))$), halfspaces, and simplex constraints (projection onto the probability simplex is $O(n \log n)$ via sorting — needed for long-only fully-invested portfolios).

### 5.6.2 Frank–Wolfe (conditional gradient)

At each step, solve the linear program $\min_{s \in \mathcal{C}} \nabla f(x_k)^T s$ and move $x_{k+1} = (1-\gamma_k) x_k + \gamma_k s$. Requires only a linear-optimization oracle over $\mathcal{C}$ — for portfolio constraints (budget, bounds, factor limits) LP is cheap via specialized solvers. Convergence $O(1/k)$ but iterates stay feasible automatically (no projection needed); sparse solutions emerge naturally. Useful when the feasible set is a polytope and projections are expensive.

### 5.6.3 Mirror descent and exponentiated gradient

For simplex constraints, mirror descent with the negative-entropy mirror map yields **multiplicative weights** / exponentiated gradient updates:

$$
x_{k+1,i} \propto x_{k,i} \exp(-\alpha \partial_i f(x_k)),
$$

which preserve positivity and sum-to-one automatically. Convergence depends on the Bregman geometry; often outperforms projected gradient on simplex-constrained portfolio problems.

## 5.7 Proximal methods and splitting

For objectives $f(x) + g(x)$ where $f$ is smooth and $g$ is nonsmooth but has a cheap **proximal operator**

$$
\mathrm{prox}_{\lambda g}(v) = \arg\min_x \left\{ g(x) + \frac{1}{2\lambda}\|x - v\|^2 \right\},
$$

**proximal gradient** iterates $x_{k+1} = \mathrm{prox}_{\alpha g}(x_k - \alpha \nabla f(x_k))$ — FISTA accelerates to $O(1/k^2)$. Proximal operators: $\ell_1$ norm → soft-thresholding; indicator of a convex set → projection; nuclear norm → singular-value thresholding.

**ADMM (alternating direction method of multipliers)** solves $\min f(x) + g(z)$ s.t. $x = z$ by the iterations

$$
\begin{aligned}
x^{k+1} &= \arg\min_x f(x) + \tfrac{\rho}{2}\|x - z^k + u^k\|^2,\\
z^{k+1} &= \arg\min_z g(z) + \tfrac{\rho}{2}\|x^{k+1} - z + u^k\|^2,\\
u^{k+1} &= u^k + x^{k+1} - z^{k+1},
\end{aligned}
$$

decomposing a hard problem into easier subproblems. ADMM converges for convex problems, handles nonsmooth terms, parallelizes naturally, and is the engine of OSQP (QPs), SCS (conic), and many ML training pipelines.

## 5.8 Conic and semidefinite programming

Many finance problems are naturally conic: robust portfolio optimization leads to second-order cone programs (SOCP); covariance estimation with PSD constraints leads to semidefinite programs (SDP); CVaR constraints are linear. **Interior-point methods for conic problems** (Nesterov–Nemirovskii self-concordant barriers) solve LP/SOCP/SDP with polynomial complexity. **First-order conic solvers** (SCS — splitting conic solver, based on ADMM) trade accuracy for scalability. For large SDPs (e.g., SDP relaxations of portfolio problems), low-rank/Burer–Monteiro factorization $X = VV^T$ reduces the problem to smooth nonconvex optimization — often faster despite losing convexity guarantees.

## 5.9 Mixed-integer and combinatorial aspects

Real portfolio problems include discrete decisions: asset inclusion/exclusion, lot sizes, cardinality constraints, regime switching. **Mixed-integer programming (MIP)** adds $x_i \in \{0,1\}$ or general integer constraints; solved by branch-and-bound/cut with LP/QP relaxations (Gurobi, CPLEX, SCIP, HiGHS). For very large combinatorial problems (index tracking with cardinality, optimal execution with discrete order sizes), metaheuristics (simulated annealing, genetic algorithms, tabu) or problem-specific dynamic programming are used — file 09 covers stochastic control formulations.

## 5.10 Practical solver selection

| Problem class | Recommended method | Solver examples |
|---|---|---|
| Small dense QP | Active-set | `quadprog`, Goldfarb–Idnani |
| Medium/large convex QP | Interior-point | OSQP (ADMM), Gurobi, MOSEK, Clarabel |
| SOCP (robust portfolios) | Interior-point | ECOS, MOSEK, SCS |
| SDP (covariance/robust) | Interior-point or Burer–Monteiro | MOSEK, SCS, SDPNAL+ |
| Huge-scale with cheap projections | Projected gradient / FISTA | custom, `scipy` |
| Polytope constraints, sparse solutions | Frank–Wolfe | `fully corrective FW`, `blended conditional gradients` |
| Nonsmooth + simple prox | Proximal gradient / ADMM | OSQP, SCS, `prox` libraries |
| Integer decisions | MIP | Gurobi, CPLEX, SCIP, HiGHS |
| Nonlinear smooth | SQP | SNOPT, WORHP, `cyipopt` (IPOPT) |

## 5.11 Conditioning and numerical issues

- **Ill-conditioned Hessians:** portfolio covariance matrices routinely have
- **Scaling:** constraint and variable scaling dramatically affects solver convergence; equilibrate $Q$ by diagonal scaling $D^{-1/2} Q D^{-1/2}$ before solving.
- **Degeneracy:** multiple optimal solutions (common in minimum-variance with collinear assets) slow active-set methods; interior-point handles degeneracy more gracefully.
- **Strict complementarity failure:** KKT multipliers may be nonunique at degenerate optima — solver diagnostics (e.g., IPOPT's `levenberg_marquardt` option) matter.

## 5.12 References

- Nocedal, J. & Wright, S. J. (2006). *Numerical Optimization*, 2nd ed. Springer.
- Boyd, S. & Vandenberghe, L. (2004). *Convex Optimization*. Cambridge UP.
- Nesterov, Y. & Nemirovskii, A. (1994). *Interior-Point Polynomial Algorithms in Convex Programming*. SIAM.
- Wright, S. J. (1997). *Primal-Dual Interior-Point Methods*. SIAM.
- Osborne, M. R. & Turlach, B. A. (2000). "On comparing interior point methods for solving box constrained quadratic programming problems." *Math. Program.*
- Stellato, B. et al. (2020). "OSQP: an operator splitting solver for quadratic programs." *Math. Program. Comput.*
- O'Donoghue, B. et al. (2016). "Conic optimization via operator splitting and homogeneous self-dual embedding." *J. Optim. Theory Appl.* — SCS.
- Combettes, P. L. & Pesquet, J.-C. (2011). "Proximal splitting methods in signal processing." — ADMM survey.
- Markowitz, H. (1952). "Portfolio selection." *J. Finance* — the canonical QP application.
