---
title: "12 — Automatic Differentiation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/12_AUTOMATIC_DIFFERENTIATION.md
document_type: document
last_reviewed: 2026-11-30
implementation: "each elementary operation $z = g(x, y)$ has a local rule: $\\dot z = \\frac{\\partial g}{\\partial x}\\dot x + \\frac{\\partial g}{\\partial y}\\dot y$. The chain rule is applied mechanically at each node of the computational graph."
---
# 12 — Automatic Differentiation

## 12.1 What AD is and why it matters

Automatic differentiation (AD) computes exact derivatives of a function by propagating derivatives through its computational graph — not by finite differences (which suffer truncation and roundoff error) and not by symbolic differentiation (which suffers expression swell). AD gives derivatives to machine precision at a cost proportional to the function evaluation.

In quantitative finance, AD is essential for: computing Greeks (sensitivities of option prices to model parameters), calibrating models by gradient-based optimization (the gradient of the pricing objective w.r.t. parameters), backpropagation in neural SDEs and ML models, and solving PDE-constrained optimization problems.

## 12.2 The two modes

### 12.2.1 Forward mode (tangent)

Propagates derivatives of the *input* forward through the computation. For a function $f: \mathbb{R}^n \to \mathbb{R}^m$, forward mode computes the Jacobian-vector product $J v$ for a given direction $v$:

$$
\dot y = J(x) v,
$$

where $\dot y$ is the derivative of the output in direction $v$. One forward pass per direction — cost $O(n)$ forward evaluations for the full Jacobian. **Best for:** few inputs, many outputs ($n \ll m$), or when only directional derivatives are needed (e.g., sensitivity to a single parameter).

**Implementation:** each elementary operation $z = g(x, y)$ has a local rule: $\dot z = \frac{\partial g}{\partial x}\dot x + \frac{\partial g}{\partial y}\dot y$. The chain rule is applied mechanically at each node of the computational graph.

### 12.2.2 Reverse mode (adjoint)

Propagates derivatives of the *output* backward through the graph. For a scalar output $f: \mathbb{R}^n \to \mathbb{R}$, reverse mode computes the gradient $\nabla f$ in **one** forward pass and **one** reverse pass — cost $\approx 3\times$ the function evaluation regardless of $n$:

$$
\bar x = J(x)^T \bar y,
$$

where $\bar y$ is the adjoint (derivative of output w.r.t. intermediate variable). Reverse mode is the workhorse of machine learning (backpropagation) and of Greeks computation.

**Best for:** many inputs, few outputs ($n \gg m$) — the typical case in finance (many model parameters → one price).

### 12.2.3 Comparison

| Mode | Cost for gradient | Cost for Jacobian | Best when |
|---|---|---|---|
| Forward | $O(n) \times$ cost($f$) | $O(n) \times$ cost($f$) | $n$ small, $m$ large |
| Reverse | $\approx 3 \times$ cost($f$) | $O(m) \times$ cost($f$) | $n$ large, $m$ small |

For Hessians, forward-over-reverse or reverse-over-forward gives $O(n^2)$ cost — still far better than finite differences for large $n$.

## 12.3 The computational graph

AD operates on a **computational graph** — a directed acyclic graph (DAG) where nodes are elementary operations and edges are data dependencies. For $y = \sin(x_1 x_2) + e^{x_1}$:

```
x1 ──┬──► * ──► sin ──┐
     │                ├──► + ──► y
x2 ──┘                │
x1 ──────────► exp ──┘
```

Each node stores: (i) the operation, (ii) the primal value, (iii) local partial derivatives. Forward mode pushes derivative values forward; reverse mode pushes adjoints backward.

**Implementation strategies:**
- **Operator overloading:** each variable is an object that overloads `+`, `*`, `sin`, etc., recording operations — used by `autograd`, `jax.grad` (via tracing), PyTorch's `autograd`.
- **Source transformation:** the code is rewritten to include derivative computations — used by Tapenade, ADIFOR.
- **Tape-based:** operations are recorded on a tape during the forward pass, then replayed backward — PyTorch, TensorFlow.

## 12.4 AD in practice: frameworks

### 12.4.1 JAX

JAX (Google) provides functional AD via `jax.grad` (reverse mode), `jax.jacfwd`/`jax.jacrev` (Jacobian), and `jax.hessian`. The key feature is **composability**: gradients of gradients work seamlessly (`jax.grad(jax.grad(f))`), and JIT compilation (`jax.jit`) fuses operations for GPU/TPU performance. JAX is the dominant framework for scientific ML and AD research.

### 12.4.2 PyTorch / TensorFlow

PyTorch's `autograd` records operations on a tape during the forward pass and computes gradients on `.backward()`. Supports higher-order derivatives via `create_graph=True`. TensorFlow's `tf.GradientTape` is similar. Both are optimized for neural networks but handle general scalar/vector functions.

### 12.4.3 Specialized AD tools

- **Stan / Turing / PyMC:** probabilistic programming with AD for MCMC — NUTS sampler needs gradients of the log-posterior.
- **CasADi:** symbolic AD for optimal control and nonlinear programming — generates C code for fast repeated evaluation.
- **Adept, CppAD, Tapenade:** C++ AD libraries for production code.
- **DiffSharp, ForwardDiff.jl:** Julia AD — ForwardDiff.jl uses forward mode with dual numbers, extremely fast for small $n$.

## 12.5 AD for Greeks: a worked example

Consider pricing a European call under Black–Scholes with parameters $\theta = (S_0, K, r, q, \sigma, T)$:

$$
C = S_0 e^{-qT}\Phi(d_1) - Ke^{-rT}\Phi(d_2), \quad d_{1,2} = \frac{\log(S_0/K) + (r-q \pm \sigma^2/2)T}{\sigma\sqrt{T}}.

$$

**Finite differences:** $\frac{\partial C}{\partial \sigma} \approx \frac{C(\sigma + h) - C(\sigma - h)}{2h}$ — truncation error $O(h^2)$, roundoff error $O(\varepsilon/h)$; optimal $h \sim \varepsilon^{1/3} \approx 6 \times 10^{-6}$ gives ~$10^{-10}$ accuracy — adequate but fragile.

**AD (reverse mode):** one forward pass computes $C$, one reverse pass computes all six Greeks simultaneously at machine precision (~$10^{-16}$ relative error). Cost: ~$3\times$ the pricing evaluation — far cheaper than six finite-difference evaluations and infinitely more accurate.

**Greeks via AD:** Delta ($\partial C/\partial S_0$), Gamma ($\partial^2 C/\partial S_0^2$), Vega ($\partial C/\partial \sigma$), Theta ($\partial C/\partial T$), Rho ($\partial C/\partial r$), and higher-order Greeks (Vanna, Volga, Charm) — all computed exactly.

## 12.6 AD for calibration

Model calibration minimizes $\mathcal{L}(\theta) = \sum_i (P_{model}(\theta; \xi_i) - P_{market}(\xi_i))^2$ over parameters $\theta$. The gradient $\nabla_\theta \mathcal{L} = 2\sum_i (P_{model} - P_{market}) \nabla_\theta P_{model}$ requires $\nabla_\theta P_{model}$ — the sensitivity of prices to parameters. AD computes this exactly and efficiently, enabling gradient-based optimizers (L-BFGS, file 04) instead of derivative-free methods (Nelder–Mead). For a 5-parameter Heston calibration with 50 option prices, AD reduces the gradient computation from $5 \times 50 = 250$ finite-difference evaluations to ~3 pricing evaluations — a ~80x speedup.

## 12.7 AD for PDE-constrained optimization

When the objective involves a PDE solution (e.g., calibrating a local volatility surface $\sigma(S,t)$ to option prices), the gradient requires differentiating through the PDE solver. **Discrete AD** differentiates through the discretized PDE (the linear algebra of file 01), while **continuous AD** differentiates the PDE itself and solves an adjoint PDE backward in time. Continuous AD is more efficient for fine grids but requires deriving the adjoint PDE; discrete AD is simpler and works with any solver.

## 12.8 Higher-order derivatives and AD of AD

- **Hessian:** forward-over-reverse or reverse-over-forward — cost $O(n) \times$ gradient cost. For $n = 100$ parameters, ~300 function evaluations — feasible.
- **Third derivatives:** rarely needed but available via nested AD.
- **Jacobian of Jacobian:** for sensitivity analysis of sensitivities (second-order Greeks, parameter uncertainty propagation).

## 12.9 AD pitfalls and limitations

- **Control flow:** AD requires the computation to be differentiable — `if` statements on values that depend on inputs break the graph. Use smooth approximations (softplus for ReLU) or fix the branch.
- **Discrete operations:** rounding, argmax, sorting are non-differentiable — use straight-through estimators or smooth relaxations.
- **Memory:** reverse mode stores all intermediate values — for large computations (neural networks with millions of parameters), this is the memory bottleneck. Gradient checkpointing trades compute for memory.
- **Higher-order derivatives:** some frameworks have limited support or numerical instability for third+ derivatives.
- **Non-smooth payoffs:** options with kinks (calls, puts) have undefined second derivatives at the strike — AD gives one-sided derivatives or subgradients; smooth the payoff or use the analytic formula.

## 12.10 References

- Griewank, A. & Walther, A. (2008). *Evaluating Derivatives: Principles and Techniques of Algorithmic Differentiation*, 2nd ed. SIAM.
- Baydin, A. G. et al. (2018). "Automatic differentiation in machine learning: a survey." *J. Mach. Learn. Res.* 18(153).
- Margossian, C. C. (2019). "A review of automatic differentiation and its efficient implementation." *WIREs Data Min. Knowl. Discov.* 9(4).
- Paszke, A. et al. (2019). "PyTorch: an imperative style, high-performance deep learning library." *NeurIPS*.
- Bradbury, J. et al. (2018). "JAX: composable transformations of Python+NumPy programs." — JAX documentation.
- Giles, M. B. (2008). "An extended collection of matrix derivative results for forward and reverse mode algorithmic differentiation." — AD for linear algebra.
- Srajer, P. et al. (2022). "Efficient algorithmic differentiation of the Cholesky decomposition." *SIAM J. Sci. Comput.* — AD for matrix factorizations.
- Giles, M. B. (2000). "An extended collection of matrix derivative results for forward and reverse mode algorithmic differentiation." — technical report.
- Naumann, U. (2012). *The Art of Differentiating Computer Programs*. SIAM.
- Werner, K. et al. (2023). "JAX-FLIP: a differentiable optimization library for fluid dynamics." — AD for PDEs.
