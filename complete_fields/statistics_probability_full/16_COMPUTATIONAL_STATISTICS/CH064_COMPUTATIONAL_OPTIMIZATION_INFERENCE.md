---
domain_id: STAT-16-064
title: Computational Optimization and Inference — EM, Gradient Methods, Proximal Algorithms, Variational and Approximate Bayesian Inference
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p16-18-v2
keywords: [optimization, Newton-Raphson, EM algorithm, gradient descent, L-BFGS, proximal gradient, coordinate descent, variational inference, Laplace approximation, INLA, convex optimization, stochastic gradient]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/16_COMPUTATIONAL_STATISTICS/CH064_COMPUTATIONAL_OPTIMIZATION_INFERENCE.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Computational Optimization and Inference — EM, Gradient Methods, Proximal Algorithms, Variational and Approximate Bayesian Inference

## Abstract

Most statistical estimators are solutions to optimization problems: MLEs maximize likelihoods, MAP estimates maximize posteriors, penalized estimators minimize composite objectives, and variational methods minimize divergences between approximating and true posteriors. This chapter treats the computational machinery that solves these problems at scale: derivative-free and derivative-based root-finding and optimization (Newton–Raphson, Fisher scoring, Nelder–Mead, BFGS/L-BFGS), the EM algorithm and its variants (ECM, MCEM, stochastic approximation EM), first-order methods (gradient descent, stochastic gradient descent, Adam), composite optimization (proximal gradient, coordinate descent, ADMM), convex versus nonconvex considerations, and the approximate-inference toolkit (Laplace approximation, integrated nested Laplace approximation/INLA, variational inference, expectation propagation). Each method is analyzed for cost per iteration, convergence guarantees, and failure modes, with worked examples.

## Keywords
Newton-Raphson; Fisher scoring; EM algorithm; ECM; stochastic gradient descent; L-BFGS; proximal gradient; coordinate descent; ADMM; convex optimization; Laplace approximation; INLA; variational inference; expectation propagation.

## 1. Optimization as the Engine of Estimation

Three recurring problem classes organize the chapter:

- **Unconstrained smooth maximization:** $\hat\theta = \arg\max_\theta \ell(\theta)$ — MLE. Characterized by $\nabla\ell(\hat\theta) = 0$, ideally with $\nabla^2\ell(\hat\theta) \prec 0$.
- **Penalized/composite objectives:** $\min_\theta \{-\ell(\theta) + \lambda P(\theta)\}$ — ridge, lasso, elastic net (Chapter 31). The penalty $P$ may be nonsmooth (L1), motivating proximal methods.
- **Divergence minimization:** variational inference minimizes $KL(q \| \pi)$ over a family $\mathcal{Q}$; this reframing of Bayesian inference as optimization is the subject of §7.

A critical distinction [ESTABLISHED]: **statistical convergence** (does the estimator converge to a good population quantity as $n\to\infty$?) is separate from **algorithmic convergence** (does the iteration converge to a stationary point of the sample objective?). Every method below addresses the second; the first is governed by Chapters 21–22. Optimizers routinely "converge" to saddle points or local maxima in nonconvex problems — for mixture models this is not a bug but an inherent feature requiring multiple restarts.

## 2. Newton-Type Methods for Likelihoods

**Newton–Raphson** for root-finding $\psi(\theta) = 0$ (with $\psi = \nabla\ell$, the score) iterates $\theta^{(t+1)} = \theta^{(t)} - [\nabla\psi(\theta^{(t)})]^{-1}\psi(\theta^{(t)})$. For maximum likelihood, $\nabla\psi = \nabla^2\ell$ — the observed information. Quadratic convergence near the root: error squares each step, typically 5–8 iterations to machine precision.

**Fisher scoring** replaces observed information with expected information $I(\theta) = -E[\nabla^2\ell]$ (Chapter 21), which is positive definite and cheaper to compute when the expectation has closed form (e.g., logistic regression, GLMs — where scoring coincides with iteratively reweighted least squares, IRLS). Scoring can be more stable far from the optimum; Newton is faster asymptotically. **BHHH** uses the outer product of gradients $\sum_i s_i s_i'$ — always positive semidefinite, no second derivatives needed, slower but robust.

**Failure modes:** singular Hessians at boundary solutions (e.g., separation in logistic regression — the MLE is at infinity and Newton diverges), non-concave likelihoods (mixtures, latent-variable models) where Newton climbs to saddle points, and poor scaling — all diagnosed via step-halving line search, trust regions, or switching to first-order methods.

**Derivative-free methods:** Nelder–Mead simplex and Powell's direction-set methods need only function values — useful for debugging and low-dimensional problems but scale poorly beyond $d \sim 20$. Brent's method is the standard 1-D root-finder, guaranteeing bracketing when a sign change exists.

## 3. The EM Algorithm

For models with latent variables $z$ and observed $y$, the **EM algorithm** (Dempster, Laird & Rubin 1977) maximizes the observed-data likelihood $\ell(\theta) = \log\int p(y,z\mid\theta)\,dz$, which is intractable directly, via two steps:

- **E-step:** compute $Q(\theta \mid \theta^{(t)}) = E_{z\mid y,\theta^{(t)}}[\log p(y,z\mid\theta)]$ — requires the posterior of the latent variables.
- **M-step:** $\theta^{(t+1)} = \arg\max_\theta Q(\theta \mid \theta^{(t)})$ — often closed form.

The guarantee: $\ell(\theta^{(t+1)}) \ge \ell(\theta^{(t)})$ — EM never decreases the observed likelihood [ESTABLISHED]. It is precisely a **minorization-maximization** algorithm: the E-step constructs a tangent lower bound to $\ell$ at $\theta^{(t)}$ (the "minorizer"), touching it at the current point; the M-step maximizes the bound. Variants: **ECM** (expectation-conditional-maximization) replaces the joint M-step with a sequence of conditional maximizations; **ECME** uses the actual observed likelihood in some steps; **GEM** allows approximate M-steps; **MCEM** replaces the E-step by Monte Carlo over $z\mid y,\theta^{(t)}$ (needed when the posterior is unsamplable); **stochastic approximation EM (SAEM)** replaces the E-step by a Robbins–Monro average, giving convergence under weaker conditions and handling intractable E-steps [ESTABLISHED].

EM's strengths: works when the complete-data likelihood is easy, handles missing data as a special case (Chapter 19), and gives natural standard-error machinery via Louis' identity or the Oakes identity. Weaknesses: linear (not quadratic) convergence — the rate is the fraction of missing information, so highly incomplete data converge agonizingly slowly; convergence to saddle points or local maxima; and no general theory of the right stopping rule (Aitken acceleration or likelihood-ratio monitoring help). Applications: mixture models, factor analysis, hidden Markov models, missing-data imputation, variance components.

## 4. First-Order and Stochastic Gradient Methods

When $d$ is large or each likelihood evaluation is expensive, first-order methods dominate.

**Gradient descent / gradient ascent:** $\theta^{(t+1)} = \theta^{(t)} + \eta_t \nabla \ell(\theta^{(t)})$. Convergence requires step size $\eta_t$ below $2/L$ where $L$ is the Lipschitz constant of the gradient; fixed steps oscillate or diverge otherwise. **Line search** (Armijo, strong Wolfe) adapts $\eta_t$ per iteration; **Barzilai–Borwein** step sizes often outperform tuned fixed steps.

**L-BFGS** maintains a low-rank approximation to the inverse Hessian from the last $m$ gradient pairs — superlinear convergence with $O(d)$ memory. The default optimizer for smooth MLE/MAP in R (`optim`), Stan's initialization, and most scientific computing; quasi-Newton BFGS stores the full $d\times d$ matrix ($O(d^2)$ memory). Both handle box constraints via L-BFGS-B.

**Stochastic gradient descent (SGD):** for objectives $F(\theta) = \frac{1}{n}\sum_i f_i(\theta)$ with $n$ huge (or streaming data), use minibatch gradients $\hat g = \frac{1}{b}\sum_{i \in B_t} \nabla f_i$. SGD converges at rate $O(1/\sqrt{T})$ for convex problems (with diminishing step sizes) and finds stationary points for nonconvex ones; its noise is both a feature (escapes saddle points, implicit regularization) and a cost (requires averaging, Polyak–Ruppert averaging recovers optimal rates). **Adam** (Kingma & Ba 2015) adds per-parameter adaptive step sizes from gradient second moments — the workhorse of deep learning and increasingly of large-scale penalized likelihoods. For statistical inference, SGD matters most in: online/streaming estimation, generalized linear models at scale, matrix-factorization and recommender models, and amortized inference.

## 5. Composite Optimization: Proximal, Coordinate, and ADMM

Penalized objectives with nonsmooth terms — lasso $\lambda\|\beta\|_1$, fused lasso, group lasso — cannot be handled by gradient methods directly because $\nabla P$ doesn't exist at kinks.

- **Proximal gradient (ISTA/FISTA):** iterate $\theta^{(t+1)} = \mathrm{prox}_{\eta P}(\theta^{(t)} + \eta \nabla \ell(\theta^{(t)}))$ where $\mathrm{prox}_P(v) = \arg\min_u \{P(u) + \frac{1}{2}\|u-v\|^2\}$ has closed form for separable penalties ($\mathrm{prox}$ of $\lambda|\cdot|$ is soft-thresholding). FISTA adds Nesterov momentum, restoring $O(1/k^2)$ convergence for convex problems.
- **Coordinate descent:** optimize one coordinate at a time with the others fixed. For lasso-type problems each coordinate update is a soft-thresholding operation with a precomputed Gram matrix — extremely fast in practice and the algorithm behind `glmnet`. Converges for convex problems with separable nonsmooth terms; can cycle slowly under strong correlation.
- **ADMM (alternating direction method of multipliers):** splits the objective via auxiliary variables and an augmented Lagrangian, alternating closed-form updates; handles complex composite constraints (e.g., fused lasso, total variation denoising, constrained MLE). Convergence is reliable but can be slow without tuning of the penalty parameter $\rho$.
- **MM algorithms** generalize EM: majorize the objective by a surrogate tangent at the current point and maximize the surrogate — the framework unifying EM, proximal methods, and many robust-regression algorithms.

## 6. Convexity, Nonconvexity, and Global Guarantees

**Convex problems** (log-concave likelihoods: exponential families, logistic/Poisson GLMs, ridge regression) admit global convergence guarantees: any stationary point is global, gradient descent converges to the optimum, and rates are $O(1/k)$ (GD) to $O(1/k^2)$ (accelerated). **Nonconvex problems** — Gaussian mixtures, latent variable models, deep learning, matrix factorization — have local optima, saddles, and plateaus; theory guarantees convergence to *stationary points* only, and practical practice is multiple random restarts plus careful initialization. For mixture models specifically, method-of-moments or spectral initializations can provably land in the basin of the global optimum under separation conditions [EMERGING]. The statistical literature increasingly studies *optimization landscapes* directly: benign overparameterization, implicit bias of SGD toward minimum-norm solutions, and the double-descent phenomenon (Chapter 60).

## 7. Approximate Bayesian Inference

Exact Bayes requires integrating the posterior $p(\theta\mid y) \propto p(y\mid\theta)p(\theta)$ — intractable except for conjugate models (Chapter 26). Two deterministic alternatives to MCMC:

- **Laplace approximation:** expand $\log p(\theta\mid y)$ to second order around the posterior mode $\hat\theta$: $p(\theta\mid y) \approx N(\hat\theta, [-\nabla^2\log p(\hat\theta\mid y)]^{-1})$. Fast, uses the same Hessian machinery as Newton; accurate for large $n$ (Bernstein–von Mises regime) but poor for skewed, multimodal, or small-sample posteriors.
- **INLA (Integrated Nested Laplace Approximation, Rue, Martino & Chopin 2009):** for latent Gaussian models $y \sim p(y\mid\eta)$, $\eta = A\theta + \epsilon$, $\theta \sim N(0, Q^{-1})$ — the class encompassing GLMMs, spatial models, survival models — INLA approximates each 1-D marginal posterior $p(\theta_i\mid y)$ by nested Laplace approximations over a grid, then integrates hyperparameters numerically. Accuracy comparable to long MCMC runs at a fraction of the cost; the standard engine for applied Bayesian hierarchical modeling (R-INLA). Requirements: Gaussian latent field; non-Gaussian observations handled by local approximations [ESTABLISHED].
- **Variational inference (VI):** approximate $p(\theta\mid y)$ by $q(\theta) \in \mathcal{Q}$ minimizing $KL(q\|p(\cdot\mid y))$. Mean-field $q(\theta) = \prod q_i(\theta_i)$ gives coordinate-ascent updates; structured families (normalizing flows — see Chapter 68's adjacent discussion and Part 20) approximate complex posteriors. **CAVI** (coordinate ascent VI) is deterministic, fast, scales to massive data via stochastic gradients (SVI); the cost is the KL's mode-seeking behavior, which underestimates posterior variance and can miss multimodality — the price of turning integration into optimization [ESTABLISHED].
- **Expectation propagation (EP):** iteratively approximates each likelihood term by an exponential-family site, matching moments; historically important for GP classification and Gaussian process models, though EP can diverge on non-log-concave terms.

## 8. Choosing an Algorithm

A decision tree in practice:

1. Is the problem small, smooth, and low-dimensional? → Newton/scoring with line search.
2. Latent variables with tractable complete-data likelihood? → EM (check convergence rate).
3. $n$ huge or streaming, or nonsmooth penalty? → SGD/Adam or proximal/coordinate methods.
4. Need uncertainty quantification for a hierarchical latent Gaussian model? → INLA.
5. Need full posterior for complex nonconjugate models? → HMC/NUTS (Chapter 63) — the gold standard; VI/Laplace when speed matters more than fidelity.
6. Posterior possibly multimodal? → tempering/SMC, or VI with mixture families — no deterministic approximation handles multimodality well.

## 9. Worked Examples: EM for Mixtures, Proximal Gradient, and ADMM

**EM for a two-component Gaussian mixture.** Suppose data $x_1, \dots, x_n$ are drawn from $f(x) = \pi N(x; \mu_1, \sigma_1^2) + (1-\pi) N(x; \mu_2, \sigma_2^2)$. The E-step computes responsibilities $\gamma_{ij} = P(\text{component } j \mid x_i, \theta^{(t)})$; the M-step updates $\pi = \bar\gamma$, $\mu_j = \sum_i \gamma_{ij} x_i / \sum_i \gamma_{ij}$, $\sigma_j^2 = \sum_i \gamma_{ij}(x_i - \mu_j)^2 / \sum_i \gamma_{ij}$. Starting from $\mu_1 = -1$, $\mu_2 = 1$, $\sigma_1 = \sigma_2 = 1$, $\pi = 0.5$, EM converges to a local maximum of the likelihood — the mixture likelihood is famously multimodal, and different starting values can yield different solutions. This is the canonical example of why EM needs multiple starts and why mixture-model inference requires care about identifiability (label switching, degenerate solutions with $\sigma_j \to 0$).

**Proximal gradient for lasso.** The lasso minimizes $\frac{1}{2n}\|y - X\beta\|^2 + \lambda \|\beta\|_1$. The proximal gradient (ISTA) iteration is $\beta^{(t+1)} = S_{\lambda/L}(\beta^{(t)} + \frac{1}{L}X^T(y - X\beta^{(t)}))$ where $S_\tau$ is soft-thresholding and $L$ is the Lipschitz constant of the gradient. FISTA adds momentum: $\beta^{(t+1)} = S_{\lambda/L}(z^{(t)} + \frac{1}{L}X^T(y - Xz^{(t)}))$ with $z$ an extrapolated point — achieving $O(1/k^2)$ convergence versus ISTA's $O(1/k)$. For $p \gg n$ problems (genomics, text), coordinate descent is often faster because each update has closed form and sparse solutions make most updates trivial. The choice between proximal gradient, coordinate descent, and ADMM depends on problem structure: proximal for general convex, coordinate for separable penalties, ADMM for constrained or multi-block problems.

**ADMM for the lasso.** ADMM splits the problem: minimize $\frac{1}{2n}\|y - X\beta\|^2 + \lambda\|z\|_1$ subject to $\beta = z$. The iterations are: $\beta^{(t+1)} = (X^TX + \rho I)^{-1}(X^Ty + \rho(z^{(t)} - u^{(t)}))$; $z^{(t+1)} = S_{\lambda/\rho}(\beta^{(t+1)} + u^{(t)})$; $u^{(t+1)} = u^{(t)} + \beta^{(t+1)} - z^{(t+1)}$. The $\beta$-update requires solving a linear system once (factorize $X^TX + \rho I$); subsequent iterations are cheap. ADMM's advantage is modularity — the $z$-update handles any proximal operator, making it ideal for complex penalties (group lasso, fused lasso, total variation). Its disadvantage is slower convergence than specialized methods and sensitivity to the penalty parameter $\rho$.

## 10. Implementation Notes and Failure Modes

**Convergence criteria.** EM: monitor the observed-data log-likelihood; stop when the relative increase is below $10^{-6}$ or when parameter changes are negligible. Newton-type: monitor gradient norm and step size; for likelihood problems, also monitor the likelihood itself (it should increase). Gradient methods: monitor objective value and gradient norm; for stochastic methods, use running averages. Proximal/ADMM: monitor primal and dual residuals — ADMM converges when both are small.

**Line search and step size.** Newton methods need a line search (backtracking, Wolfe conditions) to ensure the likelihood increases; without it, steps can overshoot and diverge. Gradient methods need step-size selection: fixed step requires knowing $L$; backtracking line search adapts; Adam/RMSProp use adaptive per-parameter steps. For stochastic gradients, learning-rate schedules (step decay, cosine annealing, warmup) matter as much as the optimizer choice.

**Numerical issues.** Watch for: (1) overflow/underflow in likelihoods — work in log space; (2) singular Hessians — add ridge regularization or use pseudo-inverse; (3) non-positive-definite covariance estimates — use nearest-PD or reparameterize; (4) gradient explosion in deep models — gradient clipping; (5) NaN/Inf from bad data — sanitize inputs. Automatic differentiation makes gradients cheap but does not make them correct — always verify with finite differences on small problems.

**Initialization matters.** EM is sensitive to starting values; use multiple random starts or method-of-moments initializations. Gradient methods benefit from smart initialization (e.g., OLS for regression, previous solution for warm starts). For Bayesian inference, initialization affects warmup length — start near the posterior mode or use variational inference for initialization.

## 11. Choosing Algorithms: A Decision Guide and Open Problems

**By problem type.** For *maximum likelihood with closed-form gradients*: Newton or BFGS. For *missing data / latent variables*: EM or data augmentation. For *large-scale convex with simple penalties*: proximal gradient or coordinate descent. For *complex constraints or multi-block*: ADMM. For *nonconvex deep models*: SGD/Adam with momentum. For *Bayesian inference*: NUTS/HMC (Chapter 63) or variational inference for speed. For *intractable likelihood*: ABC, synthetic likelihood, or simulation-based inference.

**By scale.** Small problems ($n < 10^4$, $p < 10^2$): any method works; choose for accuracy. Medium ($n \sim 10^5$–$10^6$): stochastic gradients or minibatch EM. Large ($n > 10^6$ or $p > 10^4$): stochastic methods, coordinate descent, or distributed optimization; exact Newton is infeasible. Massive ($n > 10^8$): online algorithms, streaming EM, or subsampling methods.

**Open problems.** Three areas remain active. First, *optimization for modern ML*: the loss landscapes of deep networks are nonconvex with saddle points and flat regions; understanding why SGD works despite this is incomplete. Second, *scalable Bayesian inference*: MCMC doesn't scale to massive data; variational inference scales but sacrifices accuracy; the gap between them is an active research area. Third, *optimization under uncertainty*: when the objective itself is uncertain (e.g., robust optimization, distributionally robust optimization), the algorithms are less mature and theory is thinner.

## 12. Deeper Worked Examples: EM Convergence, Proximal Details, and Variational Objectives

**EM convergence numerically.** For the two-component mixture above, suppose the true parameters are $\pi = 0.4$, $\mu_1 = -1$, $\mu_2 = 1.5$, $\sigma_1 = \sigma_2 = 1$, and we start at $\mu_1 = -0.5$, $\mu_2 = 0.5$. The first E-step assigns responsibilities based on the initial (wrong) means; points near $-1$ get high $\gamma_{i1}$, points near $1.5$ get high $\gamma_{i2}$, but points near $0$ are ambiguous. The M-step updates means toward the responsibility-weighted averages — $\mu_1$ moves toward $-1$, $\mu_2$ toward $1.5$. After ~20–50 iterations the estimates stabilize; the observed-data log-likelihood increases monotonically (EM's key guarantee: each iteration never decreases the likelihood). Convergence is linear — the rate depends on the fraction of missing information; for well-separated mixtures it is fast, for overlapping components it is slow. This is why EM can require hundreds of iterations even when the answer is "close enough" — the last few iterations crawl toward the maximum.

**Proximal gradient details.** The proximal operator for the $\ell_1$ norm is soft-thresholding: $S_\tau(z) = \text{sign}(z)\max(|z| - \tau, 0)$. For the lasso, the update shrinks each coefficient toward zero by $\lambda/L$ and zeros out coefficients below that threshold — this is why lasso produces sparse solutions. The step size $1/L$ requires the Lipschitz constant $L = \lambda_{\max}(X^TX)/n$; estimating it via power iteration is standard. FISTA's momentum term $t^{(k)}$ accelerates convergence but can overshoot — restart schemes (resetting momentum when the objective increases) restore stability. For grouped penalties (group lasso), the proximal operator is block soft-thresholding; for fused lasso (total variation), it requires more complex algorithms (e.g., the taut-string method or ADMM).

**Variational inference objectives.** Mean-field VI minimizes $KL(q(\theta) \| p(\theta \mid y))$ over a factorized family $q(\theta) = \prod_j q_j(\theta_j)$. The evidence lower bound (ELBO) is $\mathcal{L} = E_q[\log p(y,\theta)] - E_q[\log q(\theta)]$; maximizing it is equivalent to minimizing the KL divergence. The coordinate-ascent update for each $q_j$ is $q_j(\theta_j) \propto \exp(E_{-j}[\log p(y,\theta)])$ — the expectation over all other factors. For conjugate models this is closed-form; for non-conjugate models it requires numerical optimization or sampling. The mean-field assumption (independence across factors) is the key limitation: it cannot capture posterior correlations, which matters for uncertainty quantification. Structured VI (e.g., normalizing flows, normalizing-flow posteriors) relaxes this at the cost of complexity.

## 13. Software Implementation and Practical Notes

**Standard libraries.** For optimization, `scipy.optimize` (Python) provides BFGS, L-BFGS-B, Nelder-Mead, and trust-region methods; `optim` (R) provides Nelder-Mead, BFGS, and CG; `Optim.jl` (Julia) provides a comprehensive suite. For EM, `mixtools` (R), `sklearn.mixture` (Python), and custom implementations are common. For proximal methods, `sklearn` (coordinate descent for lasso), `cvxpy` (disciplined convex programming), and `proxTV` (total variation) are standard. For ADMM, `osqp` (quadratic programming), `splitting.conic` (R), and custom implementations are used.

**Gradient checking.** Before trusting gradients from automatic differentiation or hand-coded derivatives, verify them against finite differences: $\partial f/\partial x_i \approx (f(x + h e_i) - f(x - h e_i))/(2h)$ for small $h$. This catches sign errors, missing terms, and scaling bugs — the most common source of optimization failures. Most AD frameworks provide built-in gradient checking; use it during development.

**Convergence diagnostics.** Monitor the objective value (should decrease or increase monotonically for descent/ascent methods), gradient norm (should approach zero), and step size (should stabilize). For stochastic methods, use running averages and check that the noise level is consistent with the minibatch size. For EM, monitor the observed-data log-likelihood; for VI, monitor the ELBO; for MCMC, monitor $\hat R$ and ESS.

**Common pitfalls.** (1) Forgetting to standardize predictors before regularized regression — penalties are scale-dependent; (2) using the wrong loss function (e.g., MSE for classification); (3) not accounting for the intercept in penalized models (usually don't penalize the intercept); (4) using too few iterations for EM or VI (they converge slowly); (5) ignoring convergence warnings (they're usually right).

## Synthesis

Computational inference is optimization wearing different masks: Newton solves score equations, EM minorizes likelihoods, proximal methods handle nonsmooth penalties, SGD scales to massive data, and variational inference converts Bayes' theorem into divergence minimization. The chapter's recurring lesson is that every algorithm encodes a trade-off — speed versus exactness, deterministic versus stochastic, local versus global — and the "right" choice is a statistical judgment about what approximation the problem can afford. Chapter 63 supplies the stochastic counterpart for cases where optimization alone cannot reach the posterior.

## Cross-References
- Chapter 21 (Statistical Inference Foundations; STAT-06-021)
- Chapter 22 (Point Estimation; STAT-06-022)
- Chapter 26 (Bayesian Foundations and Inference; STAT-07-026)
- Chapter 31 (Regularized, Mixed-Effects, and Bayesian Regression; STAT-08-031)
- Chapter 43 (Semiparametric Models and Estimating Equations; STAT-11-043)
- Chapter 61 (Computational Foundations of Statistics; STAT-16-061)
- Chapter 63 (Monte Carlo Integration and Markov Chain Monte Carlo; STAT-16-063)

## References / Further Reading
- Dempster, A. P., Laird, N. M., & Rubin, D. B. (1977). Maximum likelihood from incomplete data via the EM algorithm. *JRSS B* 39(1): 1–22.
- McLachlan, G. J., & Krishnan, T. (2008). *The EM Algorithm and Extensions* (2nd ed.). Wiley.
- Nocedal, J., & Wright, S. J. (2006). *Numerical Optimization* (2nd ed.). Springer. — The standard reference for Newton, BFGS, trust-region, and constrained methods.
- Beck, A., & Teboulle, M. (2009). A fast iterative shrinkage-thresholding algorithm for linear inverse problems. *SIAM J. Imaging Sciences* 2(1): 183–202. — FISTA.
- Kingma, D. P., & Ba, J. (2015). Adam: A method for stochastic optimization. *ICLR*. — The adaptive-step optimizer standard.
- Boyd, S., Parikh, N., Chu, E., Peleato, B., & Eckstein, J. (2011). Distributed optimization and statistical learning via the alternating direction method of multipliers. *Foundations and Trends in Machine Learning* 3(1): 1–122.
- Rue, H., Martino, S., & Chopin, N. (2009). Approximate Bayesian inference for latent Gaussian models by using integrated nested Laplace approximations. *JRSS B* 71(2): 319–392.
- Blei, D. M., Kucukelbir, A., & McAuliffe, J. D. (2017). Variational inference: a review for statisticians. *JASA* 112(518): 859–877.
- Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*. Springer. — EM derivations and variational methods in a statistical context.
- Wu, C. F. J. (1983). On the convergence properties of the EM algorithm. *Annals of Statistics* 11(1): 95–103.
- Opper, M., & Archambeau, C. (2009). The variational Gaussian approximation revisited. *Neural Computation* 21(3): 786–792. — Expectation propagation and Gaussian approximations.
