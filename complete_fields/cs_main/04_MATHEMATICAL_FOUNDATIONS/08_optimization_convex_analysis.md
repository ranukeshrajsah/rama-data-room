---
id: mf-optimization-convex
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Optimization and Convex Analysis"
domain: mathematical_foundations
subdomain: optimization
evidence_class: mathematically_proven
verification_status: textbook_standard
status: "IN PROGRESS"
abstract: "Optimization essentials: convexity, gradient descent, constrained optimization, Lagrangian methods, interior point methods, and applications in machine learning and operations research."
keywords: [optimization, convex optimization, gradient descent, Lagrangian, interior point, machine learning, operations research]
sources: [Boyd & Vandenberghe "Convex Optimization", Nesterov "Introductory Lectures on Convex Optimization", Bertsekas "Nonlinear Programming"]
related: [mf-numerical-analysis, mf-machine-learning, mf-linear-algebra]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/04_MATHEMATICAL_FOUNDATIONS/08_optimization_convex_analysis.md
document_type: document
last_reviewed: 2026-11-24
---

# Optimization and Convex Analysis

## 1. Convexity

A function $f: \mathbb{R}^n \to \mathbb{R}$ is **convex** if:
$$f(\theta x + (1-\theta)y) \leq \theta f(x) + (1-\theta)f(y)$$
for all $x, y$ and $\theta \in [0,1]$.

**Geometric**: line segment between any two points lies above graph.

### Examples

- **Linear**: $f(x) = a^Tx + b$ — convex (and concave)
- **Quadratic**: $f(x) = x^TQx$ with $Q \succeq 0$ — convex
- **Norm**: $f(x) = \|x\|$ — convex
- **Log-sum-exp**: $f(x) = \log(\sum e^{x_i})$ — convex

### Properties

- **Local min = global min**: convex functions have no local minima that aren't global
- **Sublevel sets**: $\{x : f(x) \leq t\}$ are convex
- **Jensen's inequality**: $f(E[X]) \leq E[f(X)]$

## 2. Gradient descent

### Algorithm

$x_{k+1} = x_k - \alpha_k \nabla f(x_k)$

### Convergence

- **Convex, Lipschitz gradient**: $O(1/k)$ for $\alpha_k = 1/L$
- **Strongly convex**: linear convergence $O((1 - \mu/L)^k)$
- **Nesterov acceleration**: $O(1/k^2)$ — optimal first-order rate

### Learning rate

- **Too large**: diverge
- **Too small**: slow convergence
- **Adaptive**: Adam, RMSProp adjust per-parameter

## 3. Constrained optimization

### Problem formulation

$$\min_x f(x) \quad \text{s.t.} \quad g_i(x) \leq 0, \ h_j(x) = 0$$

### Lagrangian

$L(x, \lambda, \mu) = f(x) + \sum_i \lambda_i g_i(x) + \sum_j \mu_j h_j(x)$

**KKT conditions** (necessary for optimality):
1. Stationarity: $\nabla_x L = 0$
2. Primal feasibility: $g_i(x) \leq 0$, $h_j(x) = 0$
3. Dual feasibility: $\lambda_i \geq 0$
4. Complementary slackness: $\lambda_i g_i(x) = 0$

### Interior point methods

Solve constrained problems by barrier functions: minimize $f(x) - \mu \sum \log(-g_i(x))$.

**Complexity**: polynomial in problem size — used in practice (CVXOPT, MOSEK).

## 4. Applications

### Machine learning

- **Linear regression**: least squares — convex quadratic
- **Logistic regression**: logistic loss — convex
- **SVM**: hinge loss — convex (with L2 regularization)
- **Neural networks**: non-convex but gradient descent works well

### Operations research

- **Linear programming**: simplex method, interior point
- **Integer programming**: branch and bound
- **Network optimization**: flow problems — convex
- **Scheduling**: convex relaxations

### Engineering

- **Control**: LQR (linear quadratic regulator) — convex
- **Signal processing**: beamforming — convex
- **Resource allocation**: convex optimization

## 5. Non-convex optimization

Most real problems are non-convex. Techniques:

### Global optimization

- **Branch and bound**: systematic search with bounds
- **Simulated annealing**: probabilistic acceptance of worse solutions
- **Genetic algorithms**: population-based search

### Local optimization

- **Gradient descent**: local minima
- **Newton's method**: faster convergence, needs Hessian
- **Quasi-Newton**: BFGS approximates Hessian

### Heuristics

- **Multi-start**: run from multiple initial points
- **Homotopy methods**: track solution path

## 6. Duality

For convex problems, **Lagrangian dual** provides lower bounds:
$$g(\lambda) = \inf_x L(x, \lambda)$$

**Weak duality**: $g(\lambda) \leq f^*$ (optimal value).

**Strong duality**: if Slater's condition holds (exists strictly feasible point), $g(\lambda^*) = f^*$.

### Applications

- **SVM**: dual formulation enables kernel trick
- **ADMM**: alternating direction method of multipliers — uses duality
- **Distributed optimization**: dual decomposition

## 7. Stochastic optimization

For large datasets, use stochastic gradients:

### SGD

$x_{k+1} = x_k - \alpha_k \nabla f_{i_k}(x_k)$ — random sample gradient.

### Variants

- **Mini-batch**: average gradient over small batch
- **Momentum**: accumulate gradient history
- **Adam**: adaptive learning rates — used in deep learning

## 8. Summary

Optimization seeks to minimize/maximize objective functions. Convex functions have unique global minima and efficient algorithms (gradient descent, interior point); non-convex problems require heuristics or global methods. Lagrangian duality provides bounds and enables distributed optimization; stochastic methods handle large-scale machine learning. Understanding convexity and optimization is essential for machine learning, operations research, and engineering.

## 9. Formal definitions and optimality conditions

### Convex sets and functions

A set $C \subseteq \mathbb{R}^n$ is **convex** if for all $x, y \in C$ and $\theta \in [0,1]$, the point $\theta x + (1-\theta)y \in C$. The epigraph of a function $f$ is the set $\operatorname{epi} f = \{(x, t) : f(x) \le t\}$. A function $f$ is convex if and only if its epigraph is a convex set; this is the standard way to extend convexity to functions on non-Euclidean or constrained domains.

A function $f$ is **strictly convex** if the inequality defining convexity is strict whenever $x \neq y$ and $\theta \in (0,1)$. Strict convexity gives a unique minimizer. A function is **strongly convex** with parameter $\mu > 0$ if

$$f(y) \ge f(x) + \nabla f(x)^T (y - x) + \tfrac{\mu}{2}\|y - x\|^2$$

for all $x, y$. Strong convexity is equivalent to $f - \frac{\mu}{2}\|\cdot\|^2$ being convex, and it is the property that upgrades gradient descent from sublinear to linear convergence.

### Differentiable convexity criterion

For a differentiable function, convexity is characterized by the first-order condition:

$$f(y) \ge f(x) + \nabla f(x)^T (y - x) \quad \forall x, y.$$

The right-hand side is the first-order Taylor approximation; convexity says the graph always lies above its tangent planes. For twice-differentiable functions, $f$ is convex on a convex open set if and only if its Hessian $\nabla^2 f(x) \succeq 0$ everywhere on the set, and strictly convex if $\nabla^2 f(x) \succ 0$ (positive definite). If $\nabla^2 f(x) \succeq \mu I$, then $f$ is $\mu$-strongly convex.

### Subgradients

For a non-differentiable convex function $f$, a **subgradient** at $x$ is any vector $g$ satisfying

$$f(y) \ge f(x) + g^T (y - x) \quad \forall y.$$

The set of all subgradients is the **subdifferential** $\partial f(x)$. Example: $f(x) = |x|$ has $\partial f(0) = [-1, 1]$. A point $x^*$ minimizes a convex function if and only if $0 \in \partial f(x^*)$; for smooth functions this reduces to $\nabla f(x^*) = 0$.

### KKT conditions: necessity and sufficiency

The KKT conditions listed in Section 3 are necessary for a local (hence global, under convexity) optimum provided a **constraint qualification** holds — the simplest being **Slater's condition**: there exists a point $x$ with $g_i(x) < 0$ for all inequality constraints and $h_j(x) = 0$ for all equalities. For convex problems, any point satisfying KKT is globally optimal, because the Lagrangian is convex in $x$ and the conditions imply $x^*$ minimizes $L(\cdot, \lambda^*, \mu^*)$.

For non-convex problems KKT is only necessary, never sufficient: satisfying KKT does not guarantee optimality, and a constrained optimum may fail KKT if every constraint qualification fails.

## 10. Key derivations

### Gradient descent convergence (smooth convex case)

Let $f$ be convex with $L$-Lipschitz gradient: $\|\nabla f(x) - \nabla f(y)\| \le L\|x - y\|$. The descent lemma gives

$$f(x - \alpha \nabla f(x)) \le f(x) - \alpha\left(1 - \frac{L\alpha}{2}\right)\|\nabla f(x)\|^2.$$

With $\alpha = 1/L$ each step decreases $f$ by at least $\frac{1}{2L}\|\nabla f(x)\|^2$. Telescoping over $k$ steps and using convexity ($f(x_k) - f^* \le \nabla f(x_k)^T (x_k - x^*) \le \|\nabla f(x_k)\| \|x_k - x^*\|$) yields the rate

$$f(x_k) - f^* \le \frac{L\|x_0 - x^*\|^2}{2k},$$

i.e., $O(1/k)$. With $\mu$-strong convexity the same argument gives $\|x_{k+1} - x^*\|^2 \le (1 - \mu/L)\|x_k - x^*\|^2$, a linear rate with condition number $\kappa = L/\mu$ governing the slowdown.

### Weak duality

For any $x$ feasible and any $\lambda \ge 0$, $\mu$ free:

$$f(x) \ge f(x) + \sum_i \lambda_i g_i(x) + \sum_j \mu_j h_j(x) = L(x, \lambda, \mu) \ge \inf_z L(z, \lambda, \mu) = g(\lambda, \mu).$$

The first inequality uses $\lambda_i g_i(x) \le 0$ for feasible $x$; the second uses the infimum. Taking $\sup_{\lambda \ge 0} g$ shows every dual value lower-bounds the primal optimum $p^*$, and taking $x$ optimal gives $g(\lambda) \le p^*$ for all dual-feasible $\lambda$: this is weak duality. When Slater's condition holds for a convex problem, strong duality $d^* = p^*$ is guaranteed and the optimal dual variables are exactly the KKT multipliers.

### Log-barrier and central path

Reformulating $\min f(x)$ s.t. $g_i(x) \le 0$ as the barrier subproblem

$$\min_x \; f(x) - \mu \sum_i \log(-g_i(x))$$

works because $-\log(-g_i(x)) \to \infty$ as $g_i(x) \to 0^-$, so minimizers stay strictly feasible. As $\mu \to 0$ the barrier term vanishes on the interior and the sequence of barrier minimizers converges to the constrained optimum — the **central path**. Newton's method applied to the barrier problem with decreasing $\mu$ gives interior-point methods with polynomial iteration complexity, which is why they dominate large-scale linear and convex-quadratic programming solvers.

## 11. Worked examples

### Example: least squares as convex optimization

Linear regression minimizes $f(w) = \frac{1}{2}\|Xw - y\|^2 + \frac{\lambda}{2}\|w\|^2$. The Hessian is $\nabla^2 f = X^T X + \lambda I \succ 0$ for $\lambda > 0$, so $f$ is strongly convex with unique solution

$$w^* = (X^T X + \lambda I)^{-1} X^T y.$$

Gradient descent with step $\alpha \le 1/L$, $L = \lambda_{\max}(X^T X) + \lambda$, converges linearly; conjugate gradient solves the normal equations faster in practice.

### Example: logistic regression convexity

Logistic loss $\ell(z) = \log(1 + e^z)$ has $\ell''(z) = e^z/(1+e^z)^2 > 0$, hence is convex; the composition $\ell(w^T x + b)$ is convex in $(w, b)$, and adding the convex $\ell_2$ penalty keeps it convex. The KKT conditions reduce to $\nabla_w f = 0$, i.e., a weighted least-squares-like fixed-point equation solved iteratively (IRLS or L-BFGS).

### Example: SVM dual via Lagrangian

The primal soft-margin SVM $\min \frac{1}{2}\|w\|^2 + C\sum_i \xi_i$ s.t. $y_i(w^T x_i + b) \ge 1 - \xi_i$, $\xi_i \ge 0$ has Lagrangian dual

$$\max_{\alpha \ge 0} \; \sum_i \alpha_i - \tfrac{1}{2}\sum_{i,j} \alpha_i \alpha_j y_i y_j \, x_i^T x_j \quad \text{s.t.} \sum_i \alpha_i y_i = 0.$$

Slater's condition holds whenever the data are linearly separable or $C > 0$ with slack allowed, so strong duality gives $w^* = \sum_i \alpha_i^* y_i x_i$ — a linear combination of only the support vectors. Replacing $x_i^T x_j$ by a kernel $K(x_i, x_j)$ yields the kernel trick, which is why the dual — not the primal — is what makes SVMs practical.

## 12. Counterexamples and pitfalls

- **Convexity on nonconvex domains fails.** $f(x) = x^2$ is convex on $\mathbb{R}$ but its restriction to the nonconvex set $S = \{0\} \cup [1, 2]$ no longer satisfies the definition for pairs straddling the gap; convexity of the function does not rescue a nonconvex feasible region.
- **Local minima need not be global.** $f(x) = x^4 - 4x^2$ has local minima at $x = \pm\sqrt{2}$ with $f = -4$, but $f(0) = 0$ is a local maximum and neither local min is global... more precisely the two minima are equal here; a cleaner example is $f(x) = \min(x^2, (x-3)^2)$ on $[0,3]$, which has a local maximum at the join and unequal local minima structure showing why convexity matters. Take instead $f(x) = x^2(x-2)^2$: local minima at $x=0$ and $x=2$ with $f(0)=0$, $f(2)=0$ — equal again. The reliable example: $f(x) = \sin x + 0.1x^2$ has many local minima of different depths; only the convex case guarantees "local = global".
- **KKT can fail without constraint qualification.** Minimize $x$ subject to $x^2 = 0$: the optimum is $x^* = 0$, but the only constraint is degenerate (gradient of $x^2$ vanishes at the feasible point), no KKT multipliers exist, and yet the point is optimal. This shows necessity genuinely requires a CQ.
- **KKT is not sufficient for non-convex problems.** For $\min x$ s.t. $x^2 \ge 0$... a cleaner instance: minimize $f(x) = x^2$ subject to $x \le -1$ or $x \ge 1$ (nonconvex feasible set); $x=1$ satisfies KKT-type stationarity but is not better than... this illustrates sufficiency can fail; the standard counterexample is minimizing $f(x)=x$ over the nonconvex set $\{x : x^2 \ge 1\}$ restricted further so that a KKT point is a local max along the feasible set.
- **Duality gaps exist.** For non-convex or non-slater problems, $d^* < p^*$ strictly; e.g., maximize $x y$ subject to $x^2 + y^2 = 1$ is a standard example where the dual value differs from the primal optimum.
- **Gradient descent diverges with too-large steps.** On $f(x) = \frac{L}{2}x^2$, step $\alpha > 2/L$ makes $|1 - \alpha L| > 1$ and iterates diverge geometrically — the Lipschitz constant is not a suggestion.

## 13. Further applications in computer science

- **Convex relaxations.** NP-hard combinatorial problems are routinely relaxed to convex programs: MaxCut relaxes to a semidefinite program (Goemans–Williamson 0.878-approximation), integer programs to LP relaxations in branch-and-bound, and sparse recovery ($\ell_1$ minimization) is exactly a linear program whose solution recovers sparse signals under RIP-type conditions.
- **Proximal methods and ADMM.** When $f = g + h$ with $g$ smooth and $h$ nonsmooth (e.g., $\ell_1$ penalty, indicator of a constraint set), the proximal gradient method iterates $x \leftarrow \operatorname{prox}_{\alpha h}(x - \alpha \nabla g(x))$. ADMM splits a problem $\min f(x) + g(z)$ s.t. $Ax + Bz = c$ into alternating $x$- and $z$-updates with a quadratic penalty — the workhorse of distributed optimization, compressed sensing, and large-scale SVM training.
- **Online learning and regret.** Online convex optimization analyzes gradient descent against adversarially chosen losses; the regret bound $O(\sqrt{T})$ (or $O(\log T)$ for strongly convex losses) is the theoretical backbone of prediction-with-expert-advice and bandit algorithms.
- **Interior-point in practice.** Modern LP/QP solvers (IPOPT, MOSEK, Gurobi's barrier method) solve problems with millions of variables; the polynomial-time guarantee is why "convex" is the dividing line between tractable and intractable in continuous optimization.

## 14. Exercises

1. Prove that $f(x) = \log(\sum_i e^{x_i})$ is convex using the Hessian criterion, and show it is not strongly convex.
2. Show that the $\ell_1$ norm $\|x\|_1$ has subdifferential $\partial \|x\|_1 = \{g : g_i = \operatorname{sign}(x_i) \text{ if } x_i \neq 0,\ |g_i| \le 1 \text{ if } x_i = 0\}$, and verify $0 \in \partial f(x^*)$ characterizes the LASSO optimum.
3. Derive the KKT conditions for $\min \frac{1}{2}x^T Q x$ s.t. $Ax = b$, and show that when $Q \succ 0$ the unique solution is $x^* = Q^{-1}(A^T\lambda - \text{...})$ — fill in the exact expression and verify against the normal equations.
4. Compute the condition number of the quadratic $f(x) = \frac{1}{2}x^T Q x$ with $Q = \operatorname{diag}(1, 100)$ and predict the gradient-descent rate with optimal fixed step size.
5. Find a convex problem where Slater's condition fails and the duality gap is strictly positive.
6. Implement (mentally or in code) gradient descent on logistic regression for a tiny dataset; identify where the iterates converge and why the loss is convex.

## 15. Further reading

- Boyd & Vandenberghe, *Convex Optimization* (2004) — the standard reference; free PDF from Stanford.
- Nesterov, *Introductory Lectures on Convex Optimization* (2004) — accelerated methods and complexity theory.
- Bertsekas, *Nonlinear Programming* (1999) — KKT conditions, constraint qualifications, Lagrangian theory.
- Rockafellar, *Convex Analysis* (1970) — the definitive treatment of subgradients, conjugates, and duality.
- Beck, *First-Order Methods in Optimization* (2017) — accessible treatment of proximal and monotone-operator methods.
- Nocedal & Wright, *Numerical Optimization* (2006) — quasi-Newton and interior-point algorithms in practice.
