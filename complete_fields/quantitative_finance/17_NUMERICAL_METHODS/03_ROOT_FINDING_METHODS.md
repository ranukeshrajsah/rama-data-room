---
title: "03 — Root-Finding: Scalar and Multivariate Methods"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/03_ROOT_FINDING_METHODS.md
document_type: document
last_reviewed: 2026-11-30
convergence_order_p: "$|e_{k+1}| \\le C|e_k|^p$. Linear ($p=1$): bisection, fixed-point; superlinear ($p \\to \\varphi \\approx 1.618$): secant, Brent variants; quadratic ($p=2$): Newton."
---
# 03 — Root-Finding: Scalar and Multivariate Methods

## 3.1 Problem formulation and taxonomy

A **root-finding problem** seeks $x^*$ such that $f(x^*) = 0$. In finance, roots arise everywhere: implied volatilities (Black–Scholes inversion), zero-coupon bond yields from prices, critical thresholds in optimal stopping, equilibrium prices in game-theoretic models, and solutions to nonlinear systems like the Heston characteristic-function calibration. We classify methods by (i) whether they need derivatives, (ii) whether they bracket the root, (iii) convergence order, and (iv) robustness.

**Convergence order $p$:** $|e_{k+1}| \le C|e_k|^p$. Linear ($p=1$): bisection, fixed-point; superlinear ($p \to \varphi \approx 1.618$): secant, Brent variants; quadratic ($p=2$): Newton.

## 3.2 Bracketing methods

### 3.2.1 Bisection

If $f(a)f(b) < 0$ and $f$ is continuous, the intermediate value theorem guarantees a root in $(a,b)$. Bisection evaluates the midpoint $c=(a+b)/2$ and replaces the endpoint sharing the sign of $f(c)$:

$$
|b_k - a_k| = \frac{|b_0 - a_0|}{2^k},
$$

i.e., **linear convergence with rate $1/2$** — 1 bit of accuracy per iteration. Robust and unconditionally convergent given a bracket, but slow: ~53 iterations for double precision from a unit interval, and it wastes information about function values.

### 3.2.2 False position (regula falsi)

Replace bisection's midpoint with the secant intersection with the $x$-axis:

$$
x_{k+1} = \frac{a_k f(b_k) - b_k f(a_k)}{f(b_k) - f(a_k)}.
$$

Converges superlinearly in favorable cases but can stall badly: one endpoint may remain fixed while the other crawls ("stagnation"), giving effective linear convergence. Illinois's modification halves the retained endpoint's function value when the same side is kept twice, restoring guaranteed convergence; **Pegasus** and **Anderson–Bjork** variants use adaptive damping factors.

### 3.2.3 Ridder's method

Ridder (1979) combines exponential transformation with false position for quadratic ($p=2$) convergence while retaining bracketing:

$$
x_{k+1} = c + (c-a)\,\mathrm{sign}(f(a)-f(b))\,\frac{f(c)}{\sqrt{f(c)^2 - f(a)f(b)}}, \quad c = \frac{a+b}{2},
$$

where the square root term uses $f(c)^2 - f(a)f(b)$ evaluated carefully (catastrophic cancellation when $f(a) \approx f(b)$ — use the equivalent stable form). Ridder's is a standard robust fallback in Brent-style codes.

### 3.2.4 Brent's method

Brent (1973) is the gold standard — combines bisection, secant, and inverse quadratic interpolation with a rigorous convergence guarantee. The algorithm maintains a bracket $[b, c]$ with $f(b)f(c) < 0$ and, at each step, chooses among:

1. **Secant step** using the last two iterates.
2. **Inverse quadratic interpolation** through the last three iterates.
3. **Bisection step** as a safeguard.

Acceptance criteria enforce that steps are not too small relative to the bracket and that interpolation is not attempted when the iterates are nearly collinear. Brent's method converges superlinearly (order $\approx 1.839$ in the Brent–Dekker analysis) and is what `scipy.optimize.brentq` implements. For production root-finding, Brent is the default recommendation: robustness of bisection with near-Newton speed.

### 3.2.5 Dekker's method

The predecessor of Brent: secant with bisection fallback when the secant step leaves the bracket or fails to reduce the interval sufficiently. Simpler but slightly weaker guarantees than Brent.


## 3.3 Open methods: Newton and its variants

### 3.3.1 Newton–Raphson

For differentiable $f$,

$$
x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}.
$$

Quadratic convergence near a simple root ($f'(x^*) \ne 0$): $|e_{k+1}| \approx \tfrac{1}{2}|f''(x^*)/f'(x^*)|\,|e_k|^2$. Two failure modes: (i) poor initial guess → divergence or convergence to a different root; (ii) multiple root ($f'(x^*)=0$) → only linear convergence of order $m/(m-1)$... precisely, for a root of multiplicity $m$, convergence is linear with rate $1 - 1/m$.

### 3.3.2 Safeguarded Newton

Combine Newton with a bracket when one exists: if the Newton step leaves $[a,b]$ or the residual fails to decrease, fall back to bisection/regula falsi. This preserves quadratic convergence near the root and guarantees global convergence — implemented in `rtsafe` (Numerical Recipes) and used throughout calibration code.

### 3.3.3 Damped and modified Newton

- **Damped Newton:** $x_{k+1} = x_k - \lambda_k f(x_k)/f'(x_k)$ with $\lambda_k \in (0,1]$ chosen by line search on $|f|$ or $f^2$ — for globalizing Newton when far from the root.
- **Modified Newton (chord method):** freeze the derivative at $x_0$: $x_{k+1} = x_k - f(x_k)/f'(x_0)$. Saves derivative evaluations (order drops to linear with rate $|1 - f'(x^*)/f'(x_0)|$, superlinear if $x_0$ close).
- **Schroder's method** for multiple roots: $x_{k+1} = x_k - m f(x_k)/f'(x_k)$ with known multiplicity $m$ restores quadratic convergence.

### 3.3.4 Halley's and Householder methods

Higher-order open methods use second/third derivatives:

- **Halley (order 3):** $x_{k+1} = x_k - \dfrac{2 f f'}{2(f')^2 - f f''}$.
- **Householder (order $d+1$):** generalizes via derivatives up to order $d$.

Rarely worth the extra derivative cost unless derivatives are cheap (e.g., analytic characteristic functions).

## 3.4 Derivative-free methods

### 3.4.1 Secant method

$$
x_{k+1} = x_k - f(x_k)\,\frac{x_k - x_{k-1}}{f(x_k) - f(x_{k-1})},
$$

the Newton iteration with the derivative replaced by a finite-difference quotient. Superlinear order $\varphi \approx 1.618$. Requires no derivative and only one new function evaluation per step (reuse previous). Safeguarded versions maintain a bracket (like Brent's secant branch). Failure: division by zero when $f(x_k) = f(x_{k-1})$.

### 3.4.2 Fixed-point iteration

Write $f(x)=0$ as $x = g(x)$ and iterate $x_{k+1} = g(x_k)$. Converges linearly with rate $|g'(x^*)|$ if $|g'(x^*)| < 1$. Convergence acceleration via **Aitken's $\Delta^2$**:

$$
\hat x = x_k - \frac{(x_{k+1}-x_k)^2}{x_{k+2} - 2x_{k+1} + x_k},
$$

or **Steffensen's method** (order 1.839). Fixed-point reformulations are ubiquitous: solving $x = e^{-x}$ for the Omega constant, bootstrapping zero-coupon curves via $P(T) = P(T-\Delta)e^{-r\Delta}$, and policy-function iteration in dynamic programming.

### 3.4.3 Muller and quadratic interpolation

**Muller's method** fits a parabola through three points $(x_{k-2}, f_{k-2}), (x_{k-1}, f_{k-1}), (x_k, f_k)$ and takes the root nearest $x_k$:

$$
x_{k+1} = x_k - \frac{2 f_k}{g_k \pm \sqrt{g_k^2 - 4 f_k h_k}},
$$

with $h_k = (x_k - x_{k-1})/(x_{k-1}-x_{k-2})$ etc. (standard divided-difference formulation). Order $\approx 1.839$, handles complex roots (unlike Brent), no derivatives needed. Used in finding all roots of polynomials and in eigenvalue algorithms.

### 3.4.4 Inverse quadratic interpolation

Brent's third branch fits a quadratic to $(x_i, f_i)$ *as a function of $f$* — i.e., $x = q(f)$ — and evaluates at $f=0$. This interpolates the inverse function directly, giving excellent convergence when $f$ is smooth and monotone.

## 3.5 Multivariate root-finding

For $F: \mathbb{R}^n \to \mathbb{R}^n$, Newton's method solves $J(x_k)\,\Delta = -F(x_k)$ where $J = \partial F/\partial x$ is the Jacobian:

$$
x_{k+1} = x_k + \Delta.
$$

Quadratic convergence near a regular root ($\det J \ne 0$). Issues mirror the scalar case plus: Jacobian computation cost ($n$ function evaluations by finite differences, or analytic/automatic differentiation — see file 12), singular Jacobians (use least-squares step or regularization), and globalization (line search on $\|F\|$, trust region).

**Broyden's method** builds a rank-one update approximation to $J^{-1}$ from successive residuals — quasi-Newton for systems, superlinear convergence, $O(n^2)$ per iteration without forming $J$. **Krylov methods** (Newton–Krylov, `scipy.optimize.newton_krylov`) solve the Newton correction equation iteratively — essential for $n \sim 10^5$ PDE-constrained problems.

## 3.6 Financial worked examples

### 3.6.1 Implied volatility inversion

Given Black–Scholes price $C_{BS}(\sigma)$ and market price $C_{mkt}$, solve $g(\sigma) = C_{BS}(\sigma) - C_{mkt} = 0$. Newton with $\partial C/\partial\sigma = \nu$ (vega) converges in 3–5 iterations from $\sigma_0 = 0.2$; Jäckel's `lets_be_rational` and the rthetalib implementations use rational initial guesses plus Halley refinement for full double precision. Edge cases: deep ITM/OTM options have tiny vega — Newton stalls; Brent on a wide bracket $[10^{-6}, 5]$ is the robust fallback.

### 3.6.2 Bootstrapping a yield curve

Given bond prices, bootstrap sequentially: each new maturity's zero rate solves a nonlinear equation because coupon bonds depend on all prior discount factors. Newton on $r_n$ with analytic derivative of the bond price converges quadratically; the whole curve bootstrap is $O(n)$ scalar solves. The Hagan–West smooth-forward method avoids oscillations by parametrizing instantaneous forwards instead.

### 3.6.3 Heston calibration

Calibrate $(\kappa, \theta, \sigma, \rho, v_0)$ by minimizing squared pricing errors — the inner pricing step (characteristic function integration) is deterministic; the outer optimizer (Nelder–Mead or Levenberg–Marquardt on implied vols) does not need derivatives. Each function evaluation costs $\sim 10^3$ FFT evaluations — derivative-free robustness matters more than convergence order.

## 3.7 Error analysis and stopping

- **Residual vs. error:** stopping on $|f(x_k)| < \tau$ does not bound $|x_k - x^*|$ when $f'(x^*)$ is small; for nearly-flat functions use a step-size or interval-width criterion instead.
- **Condition of the root:** $\kappa_{root} = |f'(x^*)|^{-1}$ amplifies function-evaluation noise; when $f'$ is tiny, roots are ill-conditioned and forward error can be large even with tiny residuals.
- **Multiple roots:** detect via $f'(x^*) \approx 0$; use modified Newton with estimated multiplicity or switch to minimization of $f^2$.
- **Complex roots:** methods requiring real arithmetic (bisection, Brent) fail; Muller and Durand–Kerner (simultaneous polynomial root-finding) handle complex roots.

## 3.8 Selection guide

| Situation | Method |
|---|---|
| Derivative available, good initial guess | Newton (safeguarded) |
| No derivative, bracket exists | Brent |
| No derivative, no bracket, smooth | Secant or Muller |
| Guaranteed convergence required | Bisection / Brent |
| Multiple/clustered roots | Modified Newton or Aberth–Ehrlich |
| $n$ large system | Newton–Krylov or Broyden |
| Black-box calibration objective | Nelder–Mead / Powell (file 04) |

## 3.9 References

- Brent, R. P. (1973). "Algorithms for minimization without derivatives." Prentice-Hall. — Brent's method and its analysis.
- Press, W. H. et al. (2007). *Numerical Recipes*, 3rd ed. Cambridge UP. — practical algorithms incl. `rtsafe`, `zbrent`.
- Kelley, C. T. (1995). *Iterative Methods for Linear and Nonlinear Equations*. SIAM. — Newton–Krylov.
- Kelley, C. T. (2003). *Solving Nonlinear Equations with Newton's Method*. SIAM.
- Higham, N. J. (2002). *Accuracy and Stability of Numerical Algorithms*. SIAM.
- Jäckel, P. (2015). "Let's be rational." *Wilmott* — implied-vol root finding.
- Numerical Recipes in C, §9 — classic reference implementations.
