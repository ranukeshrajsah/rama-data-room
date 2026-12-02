---
domain_id: STAT-01-003
title: Mathematical Prerequisites II — Analysis for Statistics
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p1-3
keywords: [real analysis, sequences, series, limits, calculus, multivariable calculus, linear algebra, optimization, measure theory]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/01_FOUNDATIONS/CH003_MATHEMATICAL_PREREQUISITES_II_ANALYSIS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Mathematical Prerequisites II — Analysis for Statistics

## Abstract

This chapter surveys the analytic machinery that probability and statistics use without re-deriving: convergence of sequences and series, limits and continuity, differentiation and Taylor approximation, integration, multivariable calculus (gradients, Hessians, constrained optimization), linear algebra (vector spaces, matrices, eigenvalues, quadratic forms), and a first exposure to measure theory — $\sigma$-algebras, measurable functions, and the Lebesgue integral — which is the foundation of modern probability. The level is survey rather than textbook: the goal is that every theorem invoked later in the corpus has a recognizable analytic home. [ESTABLISHED]

## Keywords

real analysis, sequences, series, convergence tests, limits, continuity, differentiation, Taylor's theorem, Riemann integral, multivariable calculus, gradient, Hessian, linear algebra, eigenvalues, quadratic forms, convexity, measure theory, Lebesgue integral

## 1. Sequences and Series

### 1.1 Sequences

A **sequence** $(a_n)$ is a function $\mathbb{N} \to \mathbb{R}$. It **converges** to $L$, written $a_n \to L$, if for every $\varepsilon > 0$ there is $N$ such that $|a_n - L| < \varepsilon$ for all $n \ge N$. Convergence notions proliferate in probability (Chapter 11): pointwise, uniform, almost everywhere, in measure, in probability, in $L^p$, in distribution — the analytic discipline of distinguishing them begins here.

Key results:

- **Bolzano–Weierstrass**: every bounded sequence in $\mathbb{R}$ has a convergent subsequence.
- **Monotone convergence**: a monotone bounded sequence converges.
- **Cauchy criterion**: $(a_n)$ converges iff for every $\varepsilon>0$ there is $N$ with $|a_m - a_n| < \varepsilon$ for all $m,n \ge N$ — convergence without naming the limit, essential for completeness arguments.
- **Squeeze theorem**: if $a_n \le b_n \le c_n$ eventually and $a_n, c_n \to L$, then $b_n \to L$. This is the analytic engine behind most "the limit exists and equals $L$" arguments, including the derivation of $E[X]$ for nonnegative $X$ as a limit of truncated expectations.

### 1.2 Series

A **series** $\sum a_n$ is the sequence of partial sums $s_N = \sum_{n=1}^N a_n$; convergence of the series is convergence of $(s_N)$. The hierarchy of tests:

- **Geometric series** $\sum r^n$ converges iff $|r| < 1$.
- **Comparison test**: $0 \le a_n \le b_n$ and $\sum b_n < \infty$ imply $\sum a_n < \infty$.
- **Ratio and root tests**: $\limsup |a_{n+1}/a_n| < 1$ (resp. $\limsup |a_n|^{1/n} < 1$) implies absolute convergence; inconclusive at boundary 1.
- **Integral test**: $\sum f(n)$ converges iff $\int^\infty f$ converges for positive decreasing $f$ — yields $\sum 1/n^p$ convergent iff $p > 1$.
- **Absolute versus conditional convergence**: $\sum |a_n| < \infty$ implies $\sum a_n$ converges, but not conversely ($\sum (-1)^n/n$ converges conditionally). Riemann's rearrangement theorem says a conditionally convergent series can be rearranged to any sum — a caution for any argument that reorders an infinite sum of random terms without justification.

**Power series** $\sum c_n (x-a)^n$ converge on an interval (the radius of convergence $R = 1/\limsup |c_n|^{1/n}$). Taylor series are the power-series expansions of smooth functions (Section 3); their radius of convergence is finite or infinite — e.g., $e^x$ converges everywhere, $\log(1+x)$ only for $|x|<1$ — a fact that constrains which moment-generating functions exist (Chapter 9).

### 1.3 Worked examples

**Example 1 (series).** The exponential series $e^x = \sum_{n=0}^\infty x^n/n!$ converges for all $x$ since the ratio test gives $|a_{n+1}/a_n| = |x|/(n+1) \to 0 < 1$. Truncating at $n=10$ approximates $e^1 \approx 2.71828$ to within $10^{-7}$. This series is the generating function underlying the Poisson and normal moment calculations (Chapter 9).

**Example 2 (improper integral).** $\int_1^\infty x^{-2}\,dx = \lim_{b\to\infty}[-x^{-1}]_1^b = 1$. The integral test then shows $\sum_{n\ge1} n^{-2} = \pi^2/6 \approx 1.645$ converges — a fact used in bounding expected maxima and in the analysis of record values.

**Example 3 (Taylor remainder).** For $f(x) = e^x$ at $a=0$, $f^{(k+1)}(\xi) = e^\xi \le e^h$ for $\xi \in [0,h]$, so the remainder satisfies $|R_{k+1}| \le e^h h^{k+1}/(k+1)!$ — the bound that makes the exponential series converge faster than any geometric rate.

## 2. Limits and Continuity

### 2.1 Limits

$\lim_{x \to a} f(x) = L$ means $f(x)$ approaches $L$ as $x$ approaches $a$, formalized by the $\varepsilon$–$\delta$ definition. The algebra of limits (sum, product, quotient under nonzero denominator) and the standard limits ($\lim_{x\to 0} \sin x / x = 1$, $(1 + x/n)^n \to e^x$) are used constantly. The limit $\lim_{x \to \infty} f(x)$ handles improper behavior — e.g., tail probabilities $P(X > x) \to 0$ as $x \to \infty$ for proper random variables.

**L'Hôpital's rule** resolves $0/0$ and $\infty/\infty$ forms by differentiating numerator and denominator; it is the workhorse for asymptotic approximations such as Stirling's formula $n! \sim \sqrt{2\pi n}(n/e)^n$, which underlies the derivation of the binomial's normal approximation (Chapter 12).

### 2.2 Continuity

$f$ is continuous at $a$ if $\lim_{x\to a} f(x) = f(a)$. Continuous functions preserve convergent sequences and attain extrema on compact sets (extreme value theorem). **Uniform continuity** strengthens pointwise continuity: the $\delta$ in the $\varepsilon$–$\delta$ definition is uniform in $x$. Continuous mappings preserve convergence in distribution (Chapter 11's continuous mapping theorem is its probabilistic analogue).

**One-sided limits** matter because distributions have atoms and support endpoints: the CDF $F(x) = P(X \le x)$ is right-continuous with left limits (cadlag) — a property that makes it a valid CDF and that the Skorokhod topology exploits in functional limit theorems (Chapter 12).

## 3. Differentiation and Taylor Approximation

### 3.1 Derivatives

$f'(a) = \lim_{h\to 0} [f(a+h)-f(a)]/h$ measures local linear rate of change. Rules: sum, product, quotient, chain. The derivative of a probability generating function or moment generating function at 0 yields factorial moments — $G_X^{(k)}(0) = E[(X)_k]$ — linking calculus directly to probability (Chapter 9).

### 3.2 Mean value theorem and Taylor's theorem

The **mean value theorem** states $f(b) - f(a) = f'(c)(b-a)$ for some $c \in (a,b)$; it underlies monotonicity tests and the mean-value form of error bounds.

**Taylor's theorem with remainder**: if $f$ is $k+1$ times differentiable near $a$, then
$$f(a+h) = \sum_{j=0}^{k} \frac{f^{(j)}(a)}{j!} h^j + R_{k+1}, \qquad |R_{k+1}| \le \frac{M}{(k+1)!}|h|^{k+1},$$
where $M$ bounds $|f^{(k+1)}|$. Taylor approximation is the analytic heart of asymptotic statistics: the delta method (Chapter 12) is a first-order Taylor expansion; higher-order Edgeworth and saddlepoint approximations are higher-order Taylor/Laplace expansions of integrals.

## 4. Integration

### 4.1 Riemann integration

The **Riemann integral** $\int_a^b f(x)\,dx$ is defined as the limit of Riemann sums over partitions. It exists for continuous functions and, more generally, for bounded functions whose discontinuity set has measure zero (Lebesgue's criterion). Fundamental theorem of calculus: if $F' = f$ continuous, $\int_a^b f = F(b) - F(a)$; more generally, $\frac{d}{dx}\int_a^x f(t)\,dt = f(x)$ at continuity points. Improper integrals extend to infinite intervals and unbounded integrands via limits — required for expectations of unbounded random variables.

### 4.2 Expectation as integral — preview

For a continuous random variable with density $f$, $E[X] = \int x f(x)\,dx$ and $E[g(X)] = \int g(x) f(x)\,dx$ are Riemann (or Lebesgue) integrals. For discrete variables the integral is a sum $\sum_x x\, p(x)$. The unification of sums and integrals under one integration theory is precisely what measure theory provides (Section 7).

## 5. Multivariable Calculus

Statistics is intrinsically multivariate: parameters are vectors, likelihoods are functions of several variables, and data are vectors. The needed machinery:

- **Partial derivatives** $\partial f / \partial x_i$; the **gradient** $\nabla f = (\partial f/\partial x_1, \dots, \partial f/\partial x_n)$ points in the direction of steepest ascent. Setting $\nabla \ell = 0$ gives the likelihood equations whose solution is the MLE (Part VI).
- **Hessian** $H = [\partial^2 f / \partial x_i \partial x_j]$: the matrix of second derivatives. Positive definiteness of $-H$ at a critical point certifies a local maximum (second-order condition); the observed information matrix is minus the Hessian of the log-likelihood.
- **Chain rule** in several variables: $\partial f(g(x))/\partial x_i = \sum_j (\partial f/\partial y_j)(\partial y_j/\partial x_i)$ — the engine of the delta method (Chapter 12).
- **Constrained optimization**: maximize $f$ subject to $g_j(x) = 0$ via **Lagrange multipliers**: at an optimum, $\nabla f = \sum_j \lambda_j \nabla g_j$. Used throughout experimental design and constrained estimation.
- **Jacobian determinant**: for a transformation $y = g(x)$, volumes scale by $|\det J_g|$ where $J_g = [\partial g_i/\partial x_j]$; the multivariate change-of-variables formula (Chapter 7) uses it to convert densities.

## 6. Linear Algebra

### 6.1 Vector spaces and matrices

$\mathbb{R}^n$ is the model space for data vectors and parameter vectors. A **matrix** $A \in \mathbb{R}^{m \times n}$ represents linear maps; key operations are transpose $A^\top$, product $AB$, inverse $A^{-1}$ (when it exists), and determinant $\det A$. The **rank** of $A$ is the dimension of its column space; rank deficiency signals collinearity — the algebraic form of confounding.

### 6.2 Eigenvalues, eigenvectors, and quadratic forms

$Av = \lambda v$ defines eigenvalues $\lambda$ and eigenvectors $v$. A real symmetric matrix has real eigenvalues and orthogonal eigenvectors and admits the spectral decomposition $A = Q \Lambda Q^\top$ with $Q$ orthogonal — the foundation of PCA (Part VIII). A **quadratic form** $x^\top A x$ is positive definite if $A$ has all positive eigenvalues; positive-definiteness of covariance matrices and Hessians certifies strict convexity of likelihoods — the algebraic content of identifiability.

### 6.3 Norms, inner products, and least squares

The Euclidean norm $\|x\|_2 = \sqrt{x^\top x}$ and inner product $x^\top y$ generalize to $L^p$ function spaces where random variables live (Chapter 9). **Least squares** minimizes $\|y - X\beta\|^2$; the normal equations $X^\top X \beta = X^\top y$ have solution $\hat\beta = (X^\top X)^{-1} X^\top y$ when $X$ has full column rank. The SVD $X = U \Sigma V^\top$ gives the numerically stable solution and underlies reduced-rank regression and principal components. Condition number $\kappa(X) = \sigma_{\max}/\sigma_{\min}$ quantifies sensitivity (Chapter 2).

### 6.4 Worked examples

**Example 4 (spectral decomposition and PCA).** Let the covariance matrix of bivariate data be $\Sigma = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$. Its eigenvalues solve $\det(\Sigma - \lambda I) = (5-\lambda)(2-\lambda) - 4 = \lambda^2 - 7\lambda + 6 = 0$, giving $\lambda_1 = 6, \lambda_2 = 1$. The first principal component direction is the eigenvector for $\lambda_1$: solving $(\Sigma - 6I)v = 0$ gives $-v_1 + 2v_2 = 0$, so $v_1 \propto (2,1)/\sqrt{5}$. PCA projects data onto this direction; the explained variance ratio is $6/7 \approx 86\%$. This eigenvalue computation is the entire algebraic content of PCA (Part VIII).

**Example 5 (least squares).** For $y = X\beta + \varepsilon$ with $X \in \mathbb{R}^{n\times p}$ of full column rank, the residual sum of squares $\|y - X\beta\|^2$ is minimized at $\hat\beta = (X^\top X)^{-1}X^\top y$. Geometrically, $X\hat\beta$ is the orthogonal projection of $y$ onto the column space of $X$: the normal equations $X^\top(y - X\hat\beta) = 0$ say the residual is orthogonal to every column of $X$. This projection geometry — residual orthogonality, hat matrix $H = X(X^\top X)^{-1}X^\top$ — reappears in regression diagnostics (Part VIII).

### 6.5 Condition number and stability

The **condition number** of a matrix $\kappa(X) = \sigma_{\max}(X)/\sigma_{\min}(X) = \sqrt{\kappa(X^\top X)}$ bounds the amplification of input error: relative error in the solution of $X\beta = y$ is at most $\kappa(X)$ times the relative error in $y$. Ill-conditioned $X$ (nearly collinear columns) makes estimates unstable even when the model is correct — the algebraic reason regularization (ridge, lasso; Part XV) and careful design matter.

## 7. Optimization and Convexity

### 7.1 Unconstrained optimization

Maximizing a differentiable function: find critical points via $\nabla f = 0$, classify via the Hessian, verify global optimality via concavity. **Concave** functions ($f(\lambda x + (1-\lambda)y) \ge \lambda f(x) + (1-\lambda) f(y)$) have the property that every local maximum is global — the reason log-likelihoods of exponential families are tractable. **Convexity** is the mirror image and governs minimization (loss functions, regularized estimators).

### 7.2 Iterative methods

Closed-form optima are rare; iterative schemes — gradient ascent/descent, Newton's method $x_{n+1} = x_n - H^{-1}(x_n)\nabla f(x_n)$, Fisher scoring, EM (Part XVI) — converge under regularity conditions. Newton's method converges quadratically near the optimum; gradient methods converge linearly. The choice between them trades per-iteration cost against iteration count — the central trade-off of computational statistics.

### 7.3 Worked examples

**Example 6 (Lagrange multipliers).** Maximize $f(x,y) = xy$ subject to $x + y = 10$, $x,y > 0$. The Lagrangian condition $\nabla f = \lambda \nabla g$ gives $(y, x) = \lambda(1,1)$, so $x = y$; with $x + y = 10$ this yields $x = y = 5$ and $f = 25$. This is AM–GM in disguise: the product is maximized when the factors are equal — the same principle that shows normal densities maximize entropy for fixed variance.

**Example 7 (Newton's method for MLE).** For a one-parameter likelihood, Newton's iteration is $\theta_{n+1} = \theta_n + \ell'(\theta_n)/[-\ell''(\theta_n)]$ where $\ell = \log L$. Near the MLE $\hat\theta$, $\ell'(\hat\theta)=0$ and $-\ell''(\hat\theta) = I(\hat\theta)$ is the observed information; the update is a quadratic (second-order) approximation. Convergence is quadratic once close; failure modes (non-concave likelihoods, boundary optima) are treated in Part XVI.

## 8. An Invitation to Measure Theory

### 8.1 Why measure theory

Riemann integration fails for functions with too many discontinuities and cannot integrate over spaces of infinite product measure — yet probability needs both (sample paths, stochastic processes). Measure theory replaces "length of interval" with "measure of set" and "sum over points" with "integral over sets."

### 8.2 The core objects

- A **$\sigma$-algebra** $\mathcal{F}$ on $\Omega$ is a collection of subsets closed under complements and countable unions — the legal events. The Borel $\sigma$-algebra on $\mathbb{R}$ is generated by open intervals.
- A **measure** $\mu$ assigns nonnegative extended-real values to sets with $\mu(\emptyset)=0$ and countable additivity.
- A function $f$ is **measurable** if preimages of Borel sets lie in $\mathcal{F}$; measurable functions are exactly those for which integrals are defined.
- The **Lebesgue integral** $\int f\,d\mu$ extends Riemann integration: it integrates functions discontinuous on measure-zero sets, handles infinite measure spaces, and satisfies monotone and dominated convergence theorems (Chapter 11) — the analytic foundation of expectation.

### 8.3 What is used later

In probability (Chapter 5 and Part IV): sample space $(\Omega, \mathcal{F})$, probability measure $P$, random variables as measurable $X: \Omega \to \mathbb{R}$, expectation as $E[X] = \int_\Omega X\,dP = \int_{\mathbb{R}} x\,dF(x)$. The Lebesgue–Stieltjes integral $\int g(x)\,dF(x)$ unifies discrete (sums), continuous (densities), and mixed distributions in a single notation. Measure theory is also where the subtle pathologies live — nonmeasurable sets, conditional probability given probability-zero events — and why the field was axiomatized by Kolmogorov in 1933 (Chapter 4).

## 9. Conclusion

The analytic prerequisites form a dependency chain: series and limits → continuity and differentiation → integration → multivariable extensions → linear algebra and optimization → measure theory. Each layer is used repeatedly: Taylor expansions power asymptotics, Jacobians power transformations, eigenvalues power PCA, convexity powers estimation, and measure theory powers everything in Parts II–IV. Chapter 4 then turns to the historical development that assembled these tools into the discipline of statistics.

## Cross-References

- Chapter 2 (Mathematical Prerequisites I: Logic, Sets, Functions, Proof; STAT-01-002)
- Chapter 4 (A History of Probability and Statistics; STAT-01-004)
- Chapter 5 (Axiomatic Probability; STAT-02-005) — $\sigma$-algebras, measures, Kolmogorov axioms
- Chapter 7 (Random Variables; STAT-02-007) — measurable functions, Jacobians
- Chapter 9 (Expectation and Moments; STAT-03-009) — expectation as integral
- Chapter 11 (Convergence and Limit Theorems I; STAT-03-011) — monotone/dominated convergence
- Chapter 12 (Convergence and Limit Theorems II; STAT-03-012) — delta method, FCLT
- Later parts (by topic): measure-theoretic probability (Part IV); multivariate methods and PCA (Part VIII); optimization in computational statistics (Part XVI).

## References / Further Reading

- Rudin, W. (1976). *Principles of Mathematical Analysis* (3rd ed.). McGraw-Hill — sequences, series, differentiation, integration.
- Rudin, W. (1987). *Real and Complex Analysis* (3rd ed.). McGraw-Hill — measure theory at survey level.
- Axler, S. (2015). *Linear Algebra Done Right* (3rd ed.). Springer — eigenvalues, inner products, spectral theorem.
- Boyd, S., & Vandenberghe, S. (2004). *Convex Optimization*. Cambridge University Press — convexity and optimization.
- Stein, E. M., & Shakarchi, R. (2005). *Real Analysis: Measure Theory, Integration, and Hilbert Spaces*. Princeton University Press.
- Billingsley, P. (1995). *Probability and Measure* (3rd ed.). Wiley — the measure-theoretic viewpoint applied to probability.
