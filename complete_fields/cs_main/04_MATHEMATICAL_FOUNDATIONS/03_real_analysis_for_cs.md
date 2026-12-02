---
id: mf-real-analysis
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Real Analysis: Foundations for Computing"
domain: mathematical_foundations
subdomain: analysis
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Real analysis essentials: limits, continuity, differentiation, integration, sequences and series, and applications in numerical computing and algorithm analysis."
keywords: [real analysis, limits, continuity, differentiation, integration, sequences, series, numerical computing]
sources: [Rudin "Principles of Mathematical Analysis", Apostol "Mathematical Analysis", Stewart "Calculus"]
related: [mf-linear-algebra, mf-numerical-analysis, mf-probability-theory]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/04_MATHEMATICAL_FOUNDATIONS/03_real_analysis_for_cs.md
document_type: document
last_reviewed: 2026-11-24
---

# Real Analysis: Foundations for Computing






## 1. The real numbers

The **real numbers** $\mathbb{R}$ extend rationals $\mathbb{Q}$ by including irrational numbers (like $\pi, \sqrt{2}$). Key properties:

- **Complete ordered field**: every bounded subset has supremum
- **Archimedean property**: for any $x > 0$, exists $n \in \mathbb{N}$ with $n > x$
- **Least upper bound property**: every nonempty bounded set has least upper bound

**Construction**: Dedekind cuts or Cauchy sequences of rationals.

## 2. Limits and continuity

### Sequences

A **sequence** $(a_n)$ converges to $L$ if for every $\epsilon > 0$, exists $N$ such that $|a_n - L| < \epsilon$ for all $n \geq N$.

**Examples**:
- $1/n \to 0$
- $(1 + 1/n)^n \to e$
- Alternating harmonic: $1 - 1/2 + 1/3 - \cdots = \ln 2$

### Series

A **series** $\sum a_n$ converges if partial sums $S_N = \sum_{n=1}^N a_n$ converge.

**Tests**:
- **Comparison**: if $0 \leq a_n \leq b_n$ and $\sum b_n$ converges, then $\sum a_n$ converges
- **Ratio test**: if $\lim |a_{n+1}/a_n| = L < 1$, converges; $L > 1$, diverges
- **Root test**: if $\lim \sqrt[n]{|a_n|} = L < 1$, converges
- **Integral test**: if $f$ decreasing positive, $\sum f(n)$ converges iff $\int f$ converges

### Functions and limits

$f(x) \to L$ as $x \to a$ if for every $\epsilon > 0$, exists $\delta > 0$ such that $0 < |x - a| < \delta \Rightarrow |f(x) - L| < \epsilon$.

### Continuity

$f$ is **continuous** at $a$ if $\lim_{x \to a} f(x) = f(a)$.

**Intermediate value theorem**: continuous function on $[a,b]$ takes all values between $f(a)$ and $f(b)$.

**Extreme value theorem**: continuous function on closed bounded interval attains max and min.

## 3. Differentiation

$f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}$.

### Rules

- **Sum**: $(f + g)' = f' + g'$
- **Product**: $(fg)' = f'g + fg'$
- **Quotient**: $(f/g)' = (f'g - fg')/g^2$
- **Chain**: $(f \circ g)' = f'(g(x)) \cdot g'(x)$

### Mean value theorem

If $f$ continuous on $[a,b]$, differentiable on $(a,b)$, exists $c \in (a,b)$ with:
$$f'(c) = \frac{f(b) - f(a)}{b - a}$$

### Applications

- **Optimization**: find critical points where $f'(x) = 0$ or undefined
- **Newton's method**: iterative root finding using $f'(x)$
- **Taylor series**: approximate functions using derivatives

## 4. Integration

### Riemann integral

$\int_a^b f(x) dx = \lim_{\|P\| \to 0} \sum f(x_i^*) \Delta x_i$.

### Fundamental theorem of calculus

If $F'(x) = f(x)$, then $\int_a^b f(x) dx = F(b) - F(a)$.

### Techniques

- **Substitution**: $u = g(x)$, $du = g'(x)dx$
- **Integration by parts**: $\int u \, dv = uv - \int v \, du$
- **Partial fractions**: decompose rational functions

## 5. Applications in computing

### Numerical integration

- **Trapezoidal rule**: approximate integral by trapezoids — $O(h^2)$ error
- **Simpson's rule**: quadratic approximation — $O(h^4)$ error
- **Monte Carlo integration**: random sampling — works in high dimensions

### Numerical differentiation

- **Finite differences**: $f'(x) \approx (f(x+h) - f(x-h))/(2h)$
- **Automatic differentiation**: exact derivatives via chain rule — used in ML

### Optimization

- **Gradient descent**: use derivatives to minimize functions
- **Newton's method**: use second derivatives for faster convergence
- **Convex optimization**: convex functions have unique minima

### Differential equations

- **Numerical ODE solvers**: Euler, Runge-Kutta methods
- **Finite element methods**: solve PDEs by discretization

## 6. Advanced topics

### Measure theory

Rigorous foundation for integration — Lebesgue integral handles more functions than Riemann.

### Functional analysis

Study of infinite-dimensional vector spaces of functions — basis for quantum mechanics, signal processing.

### Complex analysis

Study of complex functions — see `mf-complex-analysis.md`.

## 7. Summary

Real analysis provides rigorous foundations for limits, continuity, differentiation, and integration. These concepts underpin numerical computing (integration, differentiation, optimization), algorithm analysis (convergence, complexity), and scientific computing (ODE/PDE solvers). Understanding real analysis is essential for numerical methods, machine learning optimization, and any domain requiring continuous mathematics.

## 8. Formal definitions

### The real numbers as a complete ordered field

The real numbers $\mathbb{R}$ form an ordered field: there is a relation $<$ such that for all $a,b,c$: exactly one of $a<b$, $a=b$, $a>b$ holds; $a<b \Rightarrow a+c<b+c$; $a<b, c>0 \Rightarrow ac<bc$. The **completeness axiom** (least upper bound property) states: every nonempty subset $S \subseteq \mathbb{R}$ bounded above has a least upper bound $\sup S \in \mathbb{R}$. This single axiom distinguishes $\mathbb{R}$ from $\mathbb{Q}$: the set $\{q \in \mathbb{Q} : q^2 < 2\}$ is bounded above in $\mathbb{Q}$ but has no least upper bound *in* $\mathbb{Q}$ — its supremum is $\sqrt{2} \notin \mathbb{Q}$.

### $\epsilon$–$\delta$ definitions

- **Limit of a sequence**: $(a_n) \to L$ iff $\forall \epsilon > 0\ \exists N \in \mathbb{N}\ \forall n \geq N : |a_n - L| < \epsilon$.
- **Limit of a function**: $f(x) \to L$ as $x \to a$ iff $\forall \epsilon > 0\ \exists \delta > 0\ \forall x : 0 < |x - a| < \delta \Rightarrow |f(x) - L| < \epsilon$.
- **Continuity** at $a$: $f$ is continuous at $a$ iff $\forall \epsilon > 0\ \exists \delta > 0\ \forall x : |x - a| < \delta \Rightarrow |f(x) - f(a)| < \epsilon$.
- **Uniform continuity**: $\forall \epsilon > 0\ \exists \delta > 0\ \forall x,y : |x - y| < \delta \Rightarrow |f(x) - f(y)| < \epsilon$ — a stronger property, crucial for numerical analysis (e.g., guaranteeing uniform convergence of interpolants).

### Cauchy sequences

A sequence $(a_n)$ is **Cauchy** if $\forall \epsilon > 0\ \exists N\ \forall m,n \geq N : |a_m - a_n| < \epsilon$. Completeness of $\mathbb{R}$ is equivalent to: every Cauchy sequence converges. This is the precise statement that fails in $\mathbb{Q}$: $1, 1.4, 1.41, 1.414, \dots \to \sqrt{2}$ is Cauchy but has no rational limit.

### Riemann integrability (formal)

$f : [a,b] \to \mathbb{R}$ is **Riemann integrable** iff for every $\epsilon > 0$ there exists a partition $P$ such that $U(P,f) - L(P,f) < \epsilon$, where $U$ and $L$ are upper/lower Darboux sums. Equivalently, upper and lower integrals coincide. Every continuous function on $[a,b]$ is Riemann integrable (uniform continuity gives control of oscillation on small subintervals).

## 9. Theorem–proof pairs

### Bolzano–Weierstrass theorem

**Theorem.** Every bounded sequence in $\mathbb{R}$ has a convergent subsequence.

*Proof.* Let $(x_n)$ be bounded, say $x_n \in [-M, M]$. Bisect the interval: at least one half contains infinitely many terms; call it $I_1$. Repeat inside $I_1$ to get $I_2 \subset I_1$, and so on. The intervals $I_k$ have length $2M/2^k \to 0$, so they shrink to a single point $x^*$. Choosing one term from each $I_k$ with increasing indices yields a subsequence converging to $x^*$. $\square$

**CS relevance.** This is the analytic heart of compactness: it underlies why gradient descent on a compact set has limit points, why iterative algorithms that stay bounded must have convergent subsequences, and why the Bolzano bisection method for root-finding is guaranteed to converge.

### Heine–Borel / extreme value theorem

**Theorem.** A continuous function $f$ on a closed bounded interval $[a,b]$ attains its maximum and minimum.

*Proof sketch.* Take a maximizing sequence $x_n$ with $f(x_n) \to \sup f$. By Bolzano–Weierstrass, a subsequence $x_{n_k} \to x^* \in [a,b]$ (closed intervals contain their limit points). By continuity $f(x_{n_k}) \to f(x^*)$, so $f(x^*) = \sup f$. $\square$

**Counterexample without hypotheses.** $f(x) = 1/x$ on $(0,1]$ is continuous but unbounded above (no max); $f(x) = x$ on $[0,1)$ has no maximum. Both hypotheses — closed and bounded — are essential, which is why numerical optimizers on unbounded domains need coercivity or regularization assumptions.

### Mean value theorem

**Theorem.** If $f$ is continuous on $[a,b]$ and differentiable on $(a,b)$, there exists $c \in (a,b)$ with $f'(c) = \frac{f(b)-f(a)}{b-a}$.

*Proof sketch.* Consider $g(x) = f(x) - \left[f(a) + \frac{f(b)-f(a)}{b-a}(x-a)\right]$, which vanishes at $a$ and $b$. By Rolle's theorem (applied to $g$), $g'(c) = 0$ for some $c$, which rearranges to the claim. $\square$

**Consequence.** If $f' \geq 0$ on an interval then $f$ is nondecreasing there — the fundamental link between derivative sign and function monotonicity used throughout optimization.

### Fundamental theorem of calculus (both parts)

**Part 1.** If $f$ is continuous on $[a,b]$, then $F(x) = \int_a^x f(t)\,dt$ is differentiable with $F'(x) = f(x)$.

**Part 2.** If $F' = f$ is continuous, then $\int_a^b f(x)\,dx = F(b) - F(a)$.

*Proof sketch of Part 1.* For $h > 0$, $\frac{F(x+h)-F(x)}{h} = \frac{1}{h}\int_x^{x+h} f(t)\,dt$. By continuity of $f$, the average value of $f$ on $[x, x+h]$ tends to $f(x)$ as $h \to 0$ (the integral mean value theorem gives a point $\xi_h$ with the average equal to $f(\xi_h)$, and $\xi_h \to x$). $\square$

**Consequence.** Differentiation and integration are inverse operations — the analytic justification for Newton–Leibniz quadrature in every numerical integrator.

### Weierstrass approximation theorem

**Theorem.** Every continuous function on $[a,b]$ can be uniformly approximated by polynomials: for every $\epsilon > 0$ there is a polynomial $p$ with $|f(x) - p(x)| < \epsilon$ for all $x \in [a,b]$.

*Proof sketch (Bernstein polynomials).* Define $B_n(f;x) = \sum_{k=0}^n f(k/n)\binom{n}{k}x^k(1-x)^{n-k}$. Using the law of large numbers for $\mathrm{Binomial}(n,x)$ (see `mf-probability-theory.md`), $B_n(f;x) \to f(x)$ uniformly. $\square$

**CS relevance.** This theorem is why neural networks (which are compositions of simple nonlinear functions, not polynomials per se, but whose universal approximation property plays the same role) and spline/polynomial approximation schemes work at all: continuous target functions are dense-approximable by tractable function classes.

## 10. Worked examples

### Example A — $\epsilon$–$\delta$ proof: $f(x) = x^2$ is continuous at $x = 3$

Given $\epsilon > 0$, want $\delta$ with $|x - 3| < \delta \Rightarrow |x^2 - 9| < \epsilon$. Factor: $|x^2 - 9| = |x-3||x+3|$. If we first require $\delta \leq 1$, then $|x - 3| < 1$ gives $|x + 3| < 7$, so $|x^2 - 9| < 7|x-3|$. Choosing $\delta = \min(1, \epsilon/7)$ works. This illustrates the standard technique: bound the "nice" factor locally, then solve for the small factor.

### Example B — Series convergence: the harmonic series and its variants

The harmonic series $\sum 1/n$ diverges: partial sums satisfy $S_{2^k} \geq 1 + k/2$ (group terms in blocks of doubling length, each block sums to at least $1/2$). But $\sum 1/n^2 = \pi^2/6 \approx 1.645$ converges — provable by the integral test: $\int_1^\infty dx/x^2 = 1 < \infty$. More subtly, the alternating harmonic series $\sum (-1)^{n+1}/n = \ln 2$ converges (by the alternating series test: terms decrease in absolute value to 0), while the rearrangement $1 - 1/2 - 1/4 + 1/3 - 1/6 - 1/8 + \cdots$ converges to a *different* value — demonstrating that conditional convergence permits rearrangement to arbitrary sums, a fact that matters for floating-point summation order.

### Example C — Newton's method convergence analysis

For $f(x) = x^2 - 2$, Newton's iteration is $x_{n+1} = \frac{1}{2}(x_n + 2/x_n)$. Near the root $\sqrt{2}$, write $x_n = \sqrt{2} + e_n$; expanding gives $e_{n+1} = e_n^2/(2x_n)$, so errors satisfy $e_{n+1} \approx e_n^2/(2\sqrt{2})$ — **quadratic convergence**: the number of correct digits roughly doubles each step. Starting from $x_0 = 1$: $x_1 = 1.5$, $x_2 = 1.4167$, $x_3 = 1.4142$, already 4 digits by iteration 3. This local quadratic rate is a theorem (requires $f''$ bounded near the root and $f'(\sqrt2) \neq 0$); global convergence is not guaranteed without safeguards like bracketing (cf. `mf-numerical-analysis.md`, Brent's method).

### Example D — Trapezoidal rule error derivation

For $\int_a^b f(x)\,dx$ with one panel of width $h = b-a$, the trapezoidal estimate $T = \frac{h}{2}(f(a)+f(b))$ has error given by $E = -\frac{h^3}{12}f''(\xi)$ for some $\xi \in (a,b)$. *Derivation:* expand $f$ about the midpoint $m = (a+b)/2$ in Taylor series; the linear term integrates to zero by symmetry, the quadratic term produces exactly the $h^3/12$ coefficient, and higher-order terms are absorbed into the mean-value form of the remainder. With $n$ panels ($h = (b-a)/n$), total error is $O(h^2) = O(1/n^2)$ — halving $h$ quarters the error. Simpson's rule gains an extra order because its symmetry kills the cubic term too, leaving error $-\frac{(b-a)h^4}{180}f^{(4)}(\xi)$.

## 11. Counterexamples and pitfalls

### Differentiability does not imply continuous derivative

$f(x) = x^2\sin(1/x)$ for $x \neq 0$, $f(0) = 0$ is differentiable everywhere — $f'(0) = 0$ exists — but $f'(x) = 2x\sin(1/x) - \cos(1/x)$ oscillates wildly near 0 and is discontinuous there. Consequence for numerics: a function can have a derivative at every point yet Newton-type methods based on local slope estimates can behave erratically nearby.

### Continuity does not imply differentiability

$|x|$ is continuous everywhere but not differentiable at $0$ (left and right derivatives are $-1$ and $+1$). More dramatically, the Weierstrass function $W(x) = \sum_n a^n \cos(b^n \pi x)$ (with $ab > 1 + 3\pi/2$) is continuous everywhere and differentiable nowhere — a reminder that "continuous" is a much weaker property than it feels. In signal processing this corresponds to signals that are everywhere defined yet have no well-defined instantaneous frequency.

### Pointwise vs. uniform convergence

$f_n(x) = x^n$ on $[0,1]$ converges pointwise to $0$ for $x < 1$ and $1$ at $x = 1$ — the limit is discontinuous, which is impossible under uniform convergence (uniform limits of continuous functions are continuous). The failure of uniform convergence here is exactly the Runge-type phenomenon: convergence is slow near $x = 1$ no matter how large $n$ is. Uniform convergence is what justifies swapping limits and integrals/sums — the analytic foundation of term-by-term differentiation of power series.

### Conditional convergence and non-associativity of infinite sums

$\sum (-1)^n/n$ converges, but inserting parentheses differently or summing in a different order changes the sum; in floating point, reordering terms of a nearly-cancelling series can change the result arbitrarily. This is why compensated summation (Kahan) exists and why `math.fsum` in Python is more accurate than naive `sum`.

### The intermediate value theorem fails constructively

IVT guarantees a root exists but provides no algorithm and no bound on how hard it is to find: a continuous function can cross zero on a set of positive measure while being nonzero at every rational point (e.g., suitable nowhere-zero-on-rationals constructions). Conversely, computable analysis shows some continuous functions have no computable root-finding procedure without extra information — relevant to exact real arithmetic and verified numerics.

## 12. CS and ML applications — deeper look

### Automatic differentiation vs. numerical differentiation

Finite differences $f'(x) \approx (f(x+h)-f(x-h))/(2h)$ suffer a fundamental tradeoff: too-large $h$ gives truncation error $O(h^2)$, too-small $h$ gives roundoff error $O(\epsilon_{mach}/h)$. The optimal $h \approx \epsilon_{mach}^{1/3}$ limits accuracy to about 8 digits in double precision for first derivatives. **Automatic differentiation** (forward/reverse mode) applies the chain rule exactly to the computational graph — no truncation error, cost proportional to the function's operation count (reverse mode gives all partials in ~3× the cost of one evaluation). This is the engine of every deep-learning framework: backpropagation *is* reverse-mode AD applied to the network's computational graph.

### Complexity and convergence of iterative algorithms

Many CS algorithms are analyzed via contraction mappings: Banach's fixed-point theorem (which follows from completeness of $\mathbb{R}^n$) says a contraction $T$ with constant $q < 1$ has a unique fixed point, reached geometrically: $\|x_n - x^*\| \leq q^n \|x_0 - x^*\|$. This single theorem yields convergence of value iteration in MDPs, power iteration for PageRank (with the damping factor ensuring contraction), Jacobi/Gauss-Seidel under diagonal dominance, and fixed-point iterations in program analysis (abstract interpretation).

### Monte Carlo and the law of large numbers

Estimating $\pi$ by sampling uniform points in a square, or estimating an integral $\int f$ in $d$ dimensions, relies on the strong law of large numbers: the estimator's error decays as $O(1/\sqrt{N})$ regardless of dimension — the reason Monte Carlo beats grid methods beyond ~10 dimensions. The central limit theorem quantifies the error distribution: for 95% confidence need $N \approx (2\sigma/\text{tol})^2$ samples. Quasi-Monte Carlo (low-discrepancy sequences) improves the rate to nearly $O(1/N)$ in practice for smooth integrands.

### Differential equations and simulation

Every ODE solver is a study in local truncation error vs. stability. Euler's method has local error $O(h^2)$, global $O(h)$; Runge–Kutta 4 has global error $O(h^4)$. **Stability regions** (where the method applied to $y' = \lambda y$ stays bounded) determine usable step sizes for stiff systems — the same analysis underlies explicit vs. implicit schemes in climate models and circuit simulation. The Picard–Lindelöf theorem (existence/uniqueness via Banach fixed point) is the theoretical guarantee that well-posed ODEs have solutions.

### Optimization landscapes

Convex analysis (see `mf-optimization-convex.md`) rests on real analysis: a differentiable convex function satisfies $f(y) \geq f(x) + \nabla f(x)^T(y-x)$, so $\nabla f(x^*) = 0$ is sufficient for global optimality. Gradient descent's convergence rate $O(1/k)$ for convex Lipschitz functions and linear rate under strong convexity are proved via exactly these tools. The mean value theorem underlies the descent lemma: $f(x - \alpha \nabla f(x)) \leq f(x) - \alpha(1 - L\alpha/2)\|\nabla f(x)\|^2$.

## 13. Exercises

1. Prove that if $(a_n)$ converges then it is bounded, and find a bounded divergent sequence. Then prove the Bolzano–Weierstrass theorem's conclusion fails in $\mathbb{Q}$ (hint: $x_{n+1} = x_n/2 + 1/x_n$ converges to $\sqrt2$).
2. Using the $\epsilon$–$\delta$ definition, prove $f(x) = 1/x$ is continuous at $x = 2$ and find an explicit $\delta(\epsilon)$.
3. Prove the alternating series test: if $a_n \downarrow 0$, then $\sum (-1)^n a_n$ converges, and bound the error after $N$ terms by $a_{N+1}$.
4. Show that $\sum_{n=1}^\infty 1/n^p$ converges iff $p > 1$ (integral test), and compute $\sum 1/n^2$ bound via comparison with $\int$.
5. Prove the mean value theorem implies Rolle's theorem, and use MVT to show: if $f' > 0$ on $(a,b)$ then $f$ is strictly increasing.
6. Derive the error formula for the midpoint rule $\int_a^b f \approx (b-a)f((a+b)/2)$ and compare its order to the trapezoidal rule.
7. Prove Weierstrass's theorem for $f(x) = |x|$ on $[-1,1]$ is nontrivial: show no *finite* computation gives exact equality, and estimate the degree needed for $\epsilon = 0.01$ using Jackson's theorem bound.
8. Show that uniform convergence allows term-by-term integration: if $f_n \to f$ uniformly on $[a,b]$ and each $f_n$ is Riemann integrable, then $\int f_n \to \int f$.
9. (Programming) Implement adaptive Simpson's quadrature: recursively bisect until the Simpson estimates on $[a,m]$ and $[m,b]$ agree within tolerance. Test on $\int_0^1 e^{-x^2}dx$ and compare to the known value $\approx 0.746824$.
10. Prove Banach's fixed-point theorem in $\mathbb{R}^n$: a contraction $T$ with $\|Tx - Ty\| \leq q\|x-y\|$, $q<1$, has a unique fixed point, and $x_{n+1} = Tx_n$ converges geometrically.

## 14. Further reading

- Walter Rudin, *Principles of Mathematical Analysis* ("Baby Rudin") — concise, rigorous; the standard first course.
- Tom Apostol, *Mathematical Analysis* — more generous explanations; excellent for self-study.
- James Stewart, *Calculus: Early Transcendentals* — computational intuition before rigor.
- Elias Stein & Rami Shakarchi, *Real Analysis: Measure Theory, Integration, and Hilbert Spaces* — the bridge from Riemann to Lebesgue.
- Richard Wheeden & Antoni Zygmund, *Measure and Integral* — gentle introduction to measure-theoretic integration.
- Online: MIT OpenCourseWare 18.100A (Real Analysis); Trefethen's *Approximation Theory and Approximation Practice* (free PDF) connects Weierstrass-type results to computation.
