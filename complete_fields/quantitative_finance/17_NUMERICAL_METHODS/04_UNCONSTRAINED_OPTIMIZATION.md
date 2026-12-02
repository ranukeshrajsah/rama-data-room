---
title: "04 — Unconstrained Optimization: Gradient Methods to Quasi-Newton"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/04_UNCONSTRAINED_OPTIMIZATION.md
document_type: document
last_reviewed: 2026-11-30
---
# 04 — Unconstrained Optimization: Gradient Methods to Quasi-Newton

## 4.1 Problem formulation

Unconstrained optimization seeks

$$
x^* = \arg\min_{x \in \mathbb{R}^n} f(x),
$$

where $f$ is typically smooth. In quantitative finance this covers maximum-likelihood estimation (negative log-likelihood), calibration objectives (sum of squared pricing errors), portfolio expected-utility maximization without constraints, and neural-network training (file 12 covers AD-specific aspects). We develop the methods in order of information requirement: derivative-free, first-order (gradient), and second-order (Newton/quasi-Newton).

## 4.2 Line search: the shared ingredient

Nearly all descent methods generate a search direction $d_k$ and choose a step $\alpha_k$ along it. Effective line search is critical: too small wastes iterations, too large diverges.

**Armijo (sufficient decrease):**

$$
f(x_k + \alpha d_k) \le f(x_k) + c_1 \alpha \nabla f(x_k)^T d_k, \quad c_1 \in (0,1),
$$

guarantees the step reduces $f$ proportionally to the directional derivative. **Wolfe conditions** add a curvature requirement $|\nabla f(x_k + \alpha d_k)^T d_k| \le c_2 |\nabla f(x_k)^T d_k|$ ensuring the step is not too short — needed for quasi-Newton theory and for guaranteeing the BFGS update maintains positive definiteness. Strong Wolfe: $\nabla f(x_k+\alpha d_k)^T d_k \ge c_2 \nabla f(x_k)^T d_k$.

**Line search algorithms:**
- **Backtracking (Armijo):** try $\alpha = 1, \rho, \rho^2, \dots$ with $\rho \approx 0.5$ until Armijo holds. Cheap, robust; may need many function evaluations.
- **Quadratic/cubic interpolation:** fit $\phi(\alpha) = f(x_k + \alpha d_k)$ to values (and optionally derivatives) at trial points; safeguarded interpolation converges superlinearly. This is what `scipy.optimize.line_search` and Nocedal–Wright Algorithm 3.5/3.6 implement.
- **Zoom phase:** when bracketing fails, Brent-style safeguarded interpolation within the bracket.

For Newton-type methods with $\alpha=1$ typically accepted near the solution, a cheap backtracking suffices; for steepest descent, careful line search is essential.

## 4.3 Gradient descent and variants

### 4.3.1 Steepest descent

$$
x_{k+1} = x_k - \alpha_k \nabla f(x_k).
$$

Converges linearly for strongly convex $f$ with rate

$$
\|x_{k+1} - x^*\| \le \left(\frac{\kappa - 1}{\kappa + 1}\right) \|x_k - x^*\|, \quad \kappa = \kappa(\nabla^2 f),
$$

for the optimal fixed step $\alpha = 2/(\lambda_{\max} + \lambda_{\min})$. For ill-conditioned problems ($\kappa \gg 1$) convergence is painfully slow — the zigzag pathology. **Barzilai–Borwein (BB) step:**

$$
\alpha_k^{BB} = \frac{s_{k-1}^T y_{k-1}}{y_{k-1}^T y_{k-1}} \quad \text{or} \quad \frac{s_{k-1}^T s_{k-1}}{s_{k-1}^T y_{k-1}}, \quad s = x_k - x_{k-1},\; y = \nabla f_k - \nabla f_{k-1},
$$

gives nonmonotone superlinear-ish behavior at no extra cost — remarkably effective in practice for large-scale problems.

### 4.3.2 Momentum and Nesterov acceleration

Heavy-ball method:

$$
x_{k+1} = x_k - \alpha \nabla f(x_k) + \beta (x_k - x_{k-1}),
$$

with $\beta = (\sqrt{\kappa}-1)/(\sqrt{\kappa}+1)$ achieves the same rate as CG: $O(\sqrt\kappa)$ dependence. **Nesterov's accelerated gradient (NAG):**

$$
y_k = x_k + \beta_k (x_k - x_{k-1}), \qquad x_{k+1} = y_k - \alpha \nabla f(y_k),
$$

with $\beta_k = (t_{k-1}-1)/t_k$, $t_k = (1+\sqrt{1+4t_{k-1}^2})/2$, achieves the optimal first-order rate $f(x_k) - f^* = O(L\|x_0-x^*\|^2/k^2)$ for $L$-smooth convex $f$ — a factor-$\kappa$ improvement over gradient descent in iteration count. NAG is the basis of FISTA (file 07) and of modern optimizer momentum.

### 4.3.3 Nonlinear conjugate gradient

For large-scale problems where storing an $n\times n$ Hessian approximation is impossible, nonlinear CG builds conjugate directions using only gradients:

$$
d_k = -\nabla f(x_k) + \beta_k d_{k-1},
$$

with $\beta_k$ given by Fletcher–Reeves $\beta = \|g_k\|^2/\|g_{k-1}\|^2$, Polak–Ribière $\beta = g_k^T(g_k - g_{k-1})/\|g_{k-1}\|^2$ (with restart when $\beta < 0$), or Hestenes–Stiefel. PR+ generally outperforms FR; periodic restarts every $n$ iterations or when $d_k^T g_k \ge 0$ prevent loss of conjugacy. Convergence is typically between gradient descent and quasi-Newton — worth trying when memory is constrained.

## 4.4 Newton's method

### 4.4.1 The method

$$
x_{k+1} = x_k - [\nabla^2 f(x_k)]^{-1} \nabla f(x_k).
$$

Quadratic convergence near a strict local minimum: $\|x_{k+1}-x^*\| \le C\|x_k - x^*\|^2$. Requires the Hessian (or Hessian-vector products via AD) and a linear solve per iteration — $O(n^3)$ for dense Hessians, prohibitive for $n > 10^4$ but unbeatable for $n < 10^3$ calibration problems.

### 4.4.2 Globalization

Newton is only locally convergent. Standard globalizations:
- **Damped Newton with line search:** $x_{k+1} = x_k - \alpha_k H_k^{-1} g_k$.
- **Trust region:** minimize quadratic model $m_k(p) = f(x_k) + g_k^T p + \tfrac12 p^T H_k p$ subject to $\|p\| \le \Delta_k$; adjust $\Delta_k$ based on the ratio of actual to predicted reduction. Robust for indefinite Hessians (the trust-region subproblem is solved via eigenvalue decomposition or More–Sorensen iteration).
- **Levenberg–Marquardt:** $ (H_k + \lambda I) p = -g_k$ interpolates between gradient and Newton steps — the workhorse for nonlinear least squares (see §4.6).

### 4.4.3 Hessian modifications

When $H_k$ is indefinite or singular, modified Cholesky (Gill–Murray) adds a diagonal perturbation to make it SPD while staying close to $H_k$; Schnabel–Eskow update maintains positive definiteness across iterations. These enable Newton to descend even far from the solution.

## 4.5 Quasi-Newton methods: BFGS and L-BFGS

### 4.5.1 BFGS

BFGS approximates the inverse Hessian $H_k \approx [\nabla^2 f]^{-1}$ via a rank-two update that satisfies the **secant equation** $H_{k+1} y_k = s_k$ (where $s_k = x_{k+1}-x_k$, $y_k = g_{k+1}-g_k$) and preserves positive definiteness when $y_k^T s_k > 0$:

$$
H_{k+1} = \left(I - \frac{s_k y_k^T}{y_k^T s_k}\right) H_k \left(I - \frac{y_k s_k^T}{y_k^T s_k}\right) + \frac{s_k s_k^T}{y_k^T s_k}.
$$

Properties: superlinear convergence for strictly convex smooth $f$; only gradient evaluations needed (no Hessian); storage $O(n^2)$. With exact line search on quadratics, BFGS terminates in $n$ steps with $H_n = A^{-1}$ — finite termination. In practice BFGS is the default choice for smooth unconstrained problems with $n \lesssim 10^4$.

The **DFP** update is the alternative rank-two formula; BFGS generally performs better and is preferred. **SR1** (symmetric rank-one) allows indefinite updates — useful for nonconvex problems but requires safeguarding.

### 4.5.2 Limited-memory BFGS (L-BFGS)

For $n$ large, storing $H_k$ is impossible. **L-BFGS** keeps the last $m$ pairs $(s_i, y_i)$ ($m = 5$–$20$ typical) and computes $H_k v$ implicitly via a two-loop recursion:

$$
\begin{aligned}
q &= v; \quad &\text{for } i = k-1 \dots k-m:\; \alpha_i = \rho_i s_i^T q,\; q -= \alpha_i y_i;\\
r &= H_0 q \quad (&H_0 = \gamma_k I,\; \gamma_k = s_{k-1}^T y_{k-1}/y_{k-1}^T y_{k-1});\\
&\text{for } i = k-m \dots k-1:\; \beta = \rho_i y_i^T r,\; r += s_i(\alpha_i - \beta);
\end{aligned}
$$

Cost per iteration: $O(mn)$ — essentially gradient-descent cost — with superlinear convergence retained in practice. L-BFGS is the optimizer behind most large-scale calibration, and behind `scipy.optimize.minimize(method='L-BFGS-B')` (which adds bound constraints via projected gradient — see file 05).

### 4.5.3 Worked example: Rosenbrock function

$f(x,y) = (1-x)^2 + 100(y - x^2)^2$, minimum at $(1,1)$, $f^*=0$. This banana-shaped valley is the standard stress test: steepest descent zigzags along the valley for thousands of iterations; BFGS converges in ~30 iterations; Newton converges in ~6. L-BFGS with $m=10$ converges in ~40. The example quantifies why quasi-Newton dominates gradient methods for smooth low-dimensional problems.

## 4.6 Nonlinear least squares

When the objective is a sum of squares $f(x) = \tfrac12 \|r(x)\|^2$ with $r: \mathbb{R}^n \to \mathbb{R}^m$ (calibration residuals, curve fitting), specialized methods exploit structure:

$$
\nabla f = J^T r, \qquad \nabla^2 f = J^T J + \sum_i r_i \nabla^2 r_i,
$$

where $J$ is the Jacobian of residuals. **Gauss–Newton** drops the second term: $p = -(J^T J)^{-1} J^T r$, giving superlinear (often quadratic) convergence when residuals are small. **Levenberg–Marquardt** adds $\lambda I$ for robustness — the standard for curve fitting (MINPACK `lmdif`). For $m \ll n$ or rank-deficient $J$, use QR/SVD of $J$ instead of forming $J^TJ$.

## 4.7 Derivative-free optimization (overview)

When gradients are unavailable or noisy:

- **Nelder–Mead simplex:** $n+1$ vertices, reflect/expand/contract/shrink operations. Robust for $n \le 10$, no gradients, but can stall in high dimensions and on non-smooth functions. `scipy.optimize.minimize(method='Nelder-Mead')`.
- **Powell's method:** sequential line minimizations along conjugate directions built up over cycles. No derivatives; efficient for smooth low-dimensional problems.
- **Pattern search / mesh adaptive direct search (MADS):** poll a stencil of directions around the incumbent; guaranteed convergence for nonsmooth functions (Audet & Dennis).
- **Bayesian optimization / surrogate methods:** for expensive black-box objectives ($f$ costs seconds–hours, e.g., full Monte Carlo calibration), fit a Gaussian-process surrogate and choose evaluation points via expected improvement — see file 16 for Bayesian calibration.

## 4.8 Stochastic and noisy objectives

When $f(x) = \mathbb{E}[F(x,\xi)]$ is estimated by sampling (Monte Carlo objective, file 06), deterministic line searches fail. Use **stochastic approximation** (Robbins–Monro): $x_{k+1} = x_k - \alpha_k g_k$ with $\alpha_k \to 0$, $\sum \alpha_k = \infty$, $\sum \alpha_k^2 < \infty$, where $g_k$ is a noisy gradient estimate. Convergence rates depend on variance; iterate averaging and variance reduction (file 06) matter. L-BFGS with a fixed sample and increasing sample size across outer iterations is common for simulation-based optimization.

## 4.9 Convergence criteria and diagnostics

- **Gradient norm:** $\|\nabla f\| \le \epsilon_g$ — scale-aware version: $\|g\|_\infty \le \epsilon (1 + |f|)$.
- **Step size:** $\|x_{k+1} - x_k\| \le \epsilon_x (1 + \|x_k\|)$ — can stall prematurely on flat valleys.
- **Function change:** $|f_{k+1} - f_k| \le \epsilon_f$ — dangerous alone; combine with gradient check.
- **Iteration budget:** always enforce a maximum; log convergence curves for calibration diagnostics.

For noisy objectives, use **common random numbers** (file 06) so that $f(x)$ is a deterministic function of $x$ — making deterministic optimizers applicable to Monte Carlo objectives.

## 4.10 Selection guide

| Problem size | Method |
|---|---|
| $n < 50$, smooth, Hessian cheap | Newton / trust-region |
| $n < 5000$, smooth | BFGS |
| $n$ large or memory-limited | L-BFGS or nonlinear CG |
| Sum of squares | Gauss–Newton / Levenberg–Marquardt |
| No derivatives, $n$ small | Nelder–Mead / Powell / MADS |
| Noisy Monte Carlo objective | Stochastic approximation + CRN |
| Expensive black-box | Bayesian optimization |

## 4.11 References

- Nocedal, J. & Wright, S. J. (2006). *Numerical Optimization*, 2nd ed. Springer. — canonical text.
- Fletcher, R. (1987). *Practical Methods of Optimization*, 2nd ed. Wiley.
- Dennis, J. E. & Schnabel, R. B. (1996). *Numerical Methods for Unconstrained Optimization and Nonlinear Equations*. SIAM.
- Byrd, R. H., Lu, P., Nocedal, J. & Zhu, C. (1995). "A limited memory algorithm for bound constrained optimization." *SIAM J. Sci. Comput.* 16(5). — L-BFGS-B.
- Lewis, A. S. & Overton, M. L. (2013). "Nonsmooth optimization via quasi-Newton methods." *Math. Program.* — BFGS on nonsmooth functions.
- Conn, A. R., Gould, N. I. M. & Toint, Ph. L. (2000). *Trust Region Methods*. SIAM.
- Robbins, H. & Monro, S. (1951). "A stochastic approximation method." *Ann. Math. Statist.* 22(3).
