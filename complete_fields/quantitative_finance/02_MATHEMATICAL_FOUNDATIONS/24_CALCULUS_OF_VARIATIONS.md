---
title: Calculus of Variations
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/02_MATHEMATICAL_FOUNDATIONS/24_CALCULUS_OF_VARIATIONS.md
document_type: document
last_reviewed: 2026-11-30
---
# Calculus of Variations

## 1. Introduction

The calculus of variations studies functionals — maps from functions to real numbers — and their extrema. Where ordinary calculus optimizes over vectors, the calculus of variations optimizes over entire functions: the shape of a hanging cable, the trajectory of a particle, the optimal trading strategy over time, the equilibrium price surface, the exercise boundary of an American option. The theory provides the mathematical language for variational problems in finance: dynamic programming as a variational principle, the Hamilton–Jacobi–Bellman equation as an Euler–Lagrange equation, portfolio optimization over continuous time as a constrained variational problem, and free-boundary problems (American options, optimal stopping, impulse control) as variational problems with moving boundaries. This document covers the direct method (existence via compactness and lower semicontinuity), the Euler–Lagrange equation, constraints and Lagrange multipliers in function spaces, isoperimetric problems, free-boundary problems, Hamiltonian mechanics and its financial analogues, and modern applications including optimal execution, utility maximization, and mean-field games.

## 2. The Classical Problem

### 2.1 Statement

The classical variational problem: find $y : [a,b] \to \mathbb{R}$ minimizing (or maximizing)
$$J[y] = \int_a^b L(t, y(t), y'(t))\,dt,$$
subject to boundary conditions $y(a) = y_a$, $y(b) = y_b$, where $L$ is the **Lagrangian**. The function $y$ is called an **extremal** if it is a stationary point of $J$ — i.e., the first variation vanishes. The space of admissible functions is typically $C^1([a,b])$ or the Sobolev space $W^{1,2}([a,b])$ (absolutely continuous with square-integrable derivative).

### 2.2 The First Variation and Euler–Lagrange Equation

Consider a variation $y + \epsilon \eta$ where $\eta(a) = \eta(b) = 0$ (fixed endpoints). The first variation is
$$\delta J = \left.\frac{d}{d\epsilon}J[y + \epsilon\eta]\right|_{\epsilon=0} = \int_a^b \left(\frac{\partial L}{\partial y}\eta + \frac{\partial L}{\partial y'}\eta'\right)dt.$$
Integrating the second term by parts:
$$\delta J = \int_a^b \left(\frac{\partial L}{\partial y} - \frac{d}{dt}\frac{\partial L}{\partial y'}\right)\eta\,dt + \left[\frac{\partial L}{\partial y'}\eta\right]_a^b.$$
The boundary term vanishes because $\eta(a) = \eta(b) = 0$. For $\delta J = 0$ for all admissible $\eta$, the **fundamental lemma of the calculus of variations** (if $\int_a^b g(t)\eta(t)dt = 0$ for all smooth $\eta$ with $\eta(a) = \eta(b) = 0$, then $g \equiv 0$) gives the **Euler–Lagrange equation**:
$$\frac{\partial L}{\partial y} - \frac{d}{dt}\frac{\partial L}{\partial y'} = 0.$$
This is a second-order ODE for $y$. Extremals satisfy it; minima and maxima are among the extremals but must be checked via second variation or direct methods.

### 2.3 Worked Example: The Shortest Path

Minimize arc length $J[y] = \int_a^b \sqrt{1 + (y')^2}\,dt$ with $L = \sqrt{1 + (y')^2}$. Since $L$ depends only on $y'$, the Euler–Lagrange equation reduces to $\frac{d}{dt}\frac{y'}{\sqrt{1+(y')^2}} = 0$, so $y' = c$ constant — straight lines are the unique extremals. Second variation confirms they are minima.

### 2.4 Worked Example: Fermat's Principle and Geodesics

Light travels along paths minimizing travel time $T = \int \frac{ds}{v}$ where $v$ is the speed of light in the medium. With $v = c/n(x)$ (refractive index $n$), the Lagrangian is $L = n(x)\sqrt{1 + (y')^2}$; the Euler–Lagrange equation gives Snell's law as the extremal condition. In general relativity, free particles follow geodesics — extremals of the action $S = -mc^2\int d\tau$ — the relativistic analogue of the shortest-path problem.

## 3. The Second Variation and Sufficient Conditions

### 3.1 Second Variation

For an extremal $y$, the second variation is
$$\delta^2 J = \int_a^b \left(\frac{\partial^2 L}{\partial y^2}\eta^2 + 2\frac{\partial^2 L}{\partial y\partial y'}\eta\eta' + \frac{\partial^2 L}{\partial (y')^2}(\eta')^2\right)dt.$$
A **necessary condition** for a minimum: $\delta^2 J \ge 0$ for all $\eta$ — the **Legendre condition** $L_{y'y'} \ge 0$ along the extremal. A **sufficient condition** for a strict local minimum: $\delta^2 J > 0$ for all nonzero $\eta$ and no conjugate points in $(a,b)$ — where conjugate points are where the Jacobi equation $\frac{d}{dt}(P\eta') - Q\eta = 0$ (with $P = L_{y'y'}$, $Q = L_{yy} - \frac{d}{dt}L_{yy'}$) has a nontrivial solution vanishing at both endpoints.

### 3.2 Jacobi Fields and Conjugate Points

The **Jacobi equation** is the variational equation of the Euler–Lagrange equation — it describes how nearby extremals deviate. A **conjugate point** is where a Jacobi field vanishes at both endpoints; its presence signals loss of local minimality (the extremal can be shortened by going through the conjugate point). For geodesics on a sphere, antipodal points are conjugate — the great circle stops being minimal after half the circumference. In finance, conjugate points appear in the analysis of optimal execution trajectories and in the stability of dynamic-hedging strategies.

## 4. Constraints: Isoperimetric and Holonomic Problems

### 4.1 Isoperimetric Problems

Minimize $J[y] = \int_a^b L\,dt$ subject to an integral constraint $\int_a^b G(t,y,y')dt = C$ (e.g., fixed length, fixed area, fixed budget). The Lagrange multiplier method introduces $\lambda$ and minimizes $J + \lambda(G - C)$; the Euler–Lagrange equation becomes
$$\frac{\partial (L + \lambda G)}{\partial y} - \frac{d}{dt}\frac{\partial (L + \lambda G)}{\partial y'} = 0.$$
The classical example: among all closed curves of fixed length, the circle encloses maximum area — the isoperimetric inequality. In finance, the constraint could be a budget constraint $\int w(t)dt = 1$ (total investment) or a risk constraint $\int \sigma^2(t)w^2(t)dt \le V$ (variance budget) — the Lagrange multiplier $\lambda$ is then the shadow price of the constraint.

### 4.2 Holonomic Constraints

Pointwise constraints $g(t, y(t), y'(t)) = 0$ restrict the admissible functions to a submanifold. The **Lagrange multiplier rule** for holonomic constraints introduces a function $\lambda(t)$ (not a constant) and the modified Lagrangian $L + \lambda(t) g(t,y,y')$; the Euler–Lagrange equation becomes
$$\frac{\partial (L + \lambda g)}{\partial y} - \frac{d}{dt}\frac{\partial (L + \lambda g)}{\partial y'} = 0,$$
with $\lambda(t)$ determined by the constraint $g = 0$. In finance, holonomic constraints include: no-arbitrage constraints (prices must be martingales under the pricing measure — a pointwise constraint on the drift), admissibility constraints (portfolio weights must be nonnegative — inequality constraints), and budget constraints at each time.

### 4.3 Inequality Constraints

For inequality constraints $g(t,y,y') \le 0$, the **Kuhn–Tucker conditions** apply: either the constraint is inactive ($g < 0$, $\lambda = 0$) or active ($g = 0$, $\lambda \ge 0$) with complementary slackness $\lambda g = 0$. In continuous time, this gives rise to **free-boundary problems**: the boundary between the active and inactive regions is unknown and must be determined as part of the solution — the mathematical structure of American options (exercise region vs. continuation region), optimal stopping, and impulse control.

## 5. The Direct Method

### 5.1 Existence via Compactness

The **direct method** of the calculus of variations proves existence of minimizers without solving the Euler–Lagrange equation: (i) show $J$ is bounded below; (ii) take a minimizing sequence $y_n$; (iii) show $y_n$ has a convergent subsequence in a suitable topology (compactness); (iv) show $J$ is lower semicontinuous so $J[y^*] \le \liminf J[y_n]$. The key technical tools are:

- **Sobolev spaces** $W^{1,p}$: functions with weak derivatives in $L^p$; compact embeddings $W^{1,p} \hookrightarrow L^q$ for $q < p^*$ (Rellich–Kondrachov) give the needed compactness.
- **Lower semicontinuity**: convexity of $L$ in $(y, y')$ implies weak lower semicontinuity of $J$ (Tonelli's theorem); this is why convex variational problems have solutions while nonconvex ones may not.
- **Coercivity**: $L \ge c|y'|^p - C$ with $p > 1$ ensures boundedness of minimizing sequences in $W^{1,p}$.

### 5.2 Application: Existence of Optimal Portfolios

In continuous-time portfolio optimization, the wealth process $X_t$ satisfies $dX_t = w_t^T dS_t$ (self-financing); the objective is $\max \mathbb{E}[U(X_T)]$ for utility $U$. The direct method proves existence of an optimal strategy $w^*$ by showing: (i) the set of admissible strategies is weakly compact in $L^2([0,T] \times \Omega)$; (ii) the expected utility is upper semicontinuous; (iii) a maximizing sequence has a weakly convergent subsequence. This is the foundation of the **Kramkov–Schachermayer** existence theorem for utility maximization — the rigorous justification that optimal portfolios exist under mild conditions.

## 6. Hamiltonian Mechanics and the Principle of Least Action

### 6.1 Hamilton's Principle

The **principle of least action** (actually stationary action): a mechanical system follows the path $q(t)$ that makes the action
$$S[q] = \int_{t_1}^{t_2} L(q, \dot q, t)\,dt$$
stationary, where $L = T - V$ is the Lagrangian (kinetic minus potential energy). The Euler–Lagrange equation $\frac{d}{dt}\frac{\partial L}{\partial \dot q} - \frac{\partial L}{\partial q} = 0$ gives Newton's equations. For $L = \frac12 m\dot q^2 - V(q)$, this gives $m\ddot q = -\nabla V$.

### 6.2 The Hamiltonian Formulation

Define the **momentum** $p = \partial L/\partial \dot q$ and the **Hamiltonian** $H(q,p,t) = p\dot q - L$. Hamilton's equations:
$$\dot q = \frac{\partial H}{\partial p}, \qquad \dot p = -\frac{\partial H}{\partial q}.$$
These are first-order equations preserving the symplectic structure — the basis of geometric numerical integration (symplectic integrators preserve energy and phase-space volume, essential for long-time simulations of Hamiltonian systems). For $H = \frac{p^2}{2m} + V(q)$, Hamilton's equations give $\dot q = p/m$, $\dot p = -\nabla V$ — equivalent to Newton's second law.

### 6.3 Financial Analogues

The Hamiltonian formalism maps directly onto finance:

- **Wealth as position, consumption as momentum**: in optimal consumption models (Merton's problem), the state is wealth $X_t$, the control is consumption $c_t$, and the Hamiltonian is $H = u(c) + \lambda(w^Tr - c)$ where $\lambda$ is the shadow price of wealth — the Lagrange multiplier.
- **The Hamilton–Jacobi–Bellman equation**: dynamic programming gives $\partial_t V + \max_c \{\mathcal{L}V + f(c, x)\} = 0$ — a Hamilton–Jacobi equation where the maximization over controls plays the role of the Legendre transform defining the Hamiltonian.
- **Feynman–Kac as a variational principle**: the option price $V(t,x) = \mathbb{E}[e^{-r(T-t)}g(X_T)]$ solves a parabolic PDE that is the Euler–Lagrange equation of a stochastic action functional — the connection between stochastic control and the calculus of variations.

## 7. Free-Boundary Problems

### 7.1 American Options as Free-Boundary Problems

An American put option gives the holder the right to exercise at any time $\tau \le T$ for payoff $(K - S_\tau)^+$. The value $V(t,S)$ solves the Black–Scholes PDE in the **continuation region** $\{S > S^*(t)\}$ (where $S^*(t)$ is the exercise boundary) and equals the payoff in the **exercise region** $\{S \le S^*(t)\}$. The free boundary $S^*(t)$ is determined by the **smooth-pasting condition** $\partial_S V = \partial_S \text{payoff}$ at $S = S^*$ — the value function is $C^1$ across the boundary. This is a free-boundary problem: the boundary location is unknown and must be solved for simultaneously with the PDE. The mathematical tools are: (i) the variational inequality formulation $\max(\partial_t V + \mathcal{L}V - rV, \text{payoff} - V) = 0$; (ii) the penalty method (replace the constraint with a smooth penalty); (iii) the Brennan–Schwartz algorithm (for puts, reduces to a tridiagonal system); (iv) Monte Carlo with regression (Longstaff–Schwartz).

### 7.2 Optimal Stopping

The general optimal stopping problem: $\sup_\tau \mathbb{E}[e^{-r\tau}g(X_\tau)]$ over stopping times $\tau$. The solution is characterized by the **Snell envelope** — the smallest supermartingale dominating the payoff process. The optimal stopping time is the first time the Snell envelope equals the payoff. In continuous time, this gives a free-boundary problem where the exercise region is $\{g = V\}$ and the continuation region is $\{g < V\}$. Applications: American options, real options (investment timing), optimal liquidation, and the **Dynkin game** (stopping games between two players — e.g., war of attrition in corporate finance).

### 7.3 Impulse Control

When control is applied in discrete lumps (transaction costs, fixed charges), the problem becomes **impulse control**: the state jumps at intervention times, and the value function satisfies a quasi-variational inequality $\max(\partial_t V + \mathcal{L}V - rV, \mathcal{M}V - V) = 0$ where $\mathcal{M}V$ is the intervention operator (the value after optimal intervention). The intervention region and boundary are again free. Applications: transaction-cost portfolio optimization (trade only when the benefit exceeds the cost), central bank intervention, and capacity expansion.

## 8. Modern Applications in Finance

### 8.1 Optimal Execution

The **Almgren–Chriss model** minimizes expected execution cost $\mathbb{E}[C] + \lambda \mathrm{Var}(C)$ over trading trajectories $x(t)$ (remaining position). The cost functional is
$$C = \int_0^T \left[\eta \dot x^2 + \gamma \sigma^2 x^2\right]dt,$$
where $\eta$ is the temporary-impact coefficient, $\gamma$ the risk-aversion, and $\sigma$ the volatility. The Euler–Lagrange equation gives $\ddot x = \frac{\gamma\sigma^2}{\eta}x$ — an exponential trajectory: trade fast initially, slow down, and finish at $T$ with $x(T) = 0$. The optimal trajectory is $x(t) = X_0 \frac{\sinh(\kappa(T-t))}{\sinh(\kappa T)}$ where $\kappa = \sigma\sqrt{\gamma/\eta}$ — the hyperbolic sine profile that balances impact cost against timing risk. This is a direct application of the calculus of variations to a financial problem.

### 8.2 Utility Maximization and Consumption

Merton's problem: maximize $\mathbb{E}\left[\int_0^T e^{-\rho t}u(c_t)dt + e^{-\rho T}U(X_T)\right]$ subject to $dX_t = (rX_t - c_t + w_t^T\mu)dt + w_t^T\sigma dW_t$. The HJB equation is
$$\partial_t V + \max_{c,w}\left\{u(c) + (rX - c + w^T\mu)V_X + \frac12 w^T\Sigma w V_{XX} - \rho V\right\} = 0.$$
For power utility $u(c) = c^{1-\gamma}/(1-\gamma)$, the solution is $V(t,x) = \frac{x^{1-\gamma}}{1-\gamma}g(t)$ with $g$ satisfying an ODE — the **Merton share** $w^* = \frac{	heta}{\gamma}\Sigma^{-1}\mu$ is constant over time. The variational structure is: the HJB equation is the Euler–Lagrange equation of the stochastic control problem, and the optimal control is the maximizer of the Hamiltonian.

### 8.3 Mean-Field Games

In **mean-field games** (Lasry–Lions, Huang–Malhamé), a continuum of agents each solve an optimal control problem where the cost depends on the distribution of all agents' states — the mean field. The equilibrium is characterized by a coupled system: a Hamilton–Jacobi–Bellman equation for the representative agent's value function and a Fokker–Planck equation for the evolution of the state distribution. This is a variational problem in the space of probability measures — the calculus of variations on $\mathcal{P}(\mathbb{R}^d)$ rather than on functions. Applications: systemic risk (interacting banks), algorithmic trading with crowding, and large-population games in economics.

### 8.4 Calculus of Variations on Manifolds

When the state space is a manifold (e.g., the space of probability measures with the Wasserstein metric, or the space of covariance matrices with the affine-invariant metric), the calculus of variations extends via Riemannian geometry. The **Wasserstein gradient flow** of a functional $F$ on $\mathcal{P}_2(\mathbb{R}^d)$ is the continuity equation $\partial_t \rho + \nabla\cdot(\rho v) = 0$ with $v = -\nabla_W F$ — the gradient in the Wasserstein metric. This framework unifies: the Fokker–Planck equation as a gradient flow of the free energy, the porous medium equation as a gradient flow of the Rényi entropy, and the McKean–Vlasov equation as a gradient flow in the space of measures — the modern synthesis of stochastic analysis and the calculus of variations.

## 9. Summary

The calculus of variations is the mathematical language of optimization over functions — the natural framework for continuous-time finance. Its core objects — the action functional, the Euler–Lagrange equation, the Hamiltonian, the free boundary — map directly onto financial problems: trading trajectories, consumption policies, exercise boundaries, and equilibrium price surfaces. The direct method provides existence theorems; the second variation provides optimality conditions; the free-boundary formulation handles American options and optimal stopping. Modern extensions — mean-field games, Wasserstein gradient flows, and stochastic control — push the theory into the infinite-dimensional and stochastic settings that characterize contemporary quantitative finance.

## 10. Further Reading

- Gelfand & Fomin, *Calculus of Variations* — the classic text, clear and comprehensive.
- Evans, *Partial Differential Equations* — Chapter 8 on the calculus of variations, direct method.
- Struwe, *Variational Methods* — modern treatment with applications to geometry and physics.
- Liberzon, *Calculus of Variations and Optimal Control Theory* — optimal control and the maximum principle.
- Øksendal, *Stochastic Differential Equations* — stochastic control and HJB equations.
- Yong & Zhou, *Stochastic Controls* — rigorous treatment of stochastic control.
- Carmona & Delarue, *Probabilistic Theory of Mean Field Games* — mean-field games.
- Ambrosio, Gigli & Savaré, *Gradient Flows in Metric Spaces and in the Space of Probability Measures* — Wasserstein gradient flows.
- Karatzas & Shreve, *Methods of Mathematical Finance* — utility maximization, portfolio optimization.
- Pham, *Continuous-time Stochastic Control and Optimization with Financial Applications* — comprehensive stochastic control text.

## 11A. Advanced Topics and Worked Examples

### 11A.1 The Weierstrass Excess Function and Field Theory

The **field theory** of the calculus of variations (Hilbert, Carathéodory) extends the Euler–Lagrange equation to problems with inequality constraints and provides a sufficient condition for minimality via the **Weierstrass excess function**
$$E(t, y, y', Y) = L(t, y, Y) - L(t, y, y') - L_{y'}(t, y, y')(Y - y'),$$
which measures the excess cost of using slope $Y$ instead of the extremal slope $y'$. If $E \ge 0$ for all admissible $Y$ (the **Weierstrass condition**), and a field of extremals exists (a family of extremals filling a neighborhood), then the central extremal is a strict minimum. The **Hilbert invariant integral** $\int_a^b [L(t,y,y') + L_{y'}(t,y,y')(\tilde y' - y')]dt$ is path-independent for fields of extremals — the basis of the Hamilton–Jacobi theory. In finance, the Weierstrass condition corresponds to the convexity of the cost function in the control variable: for utility maximization, concavity of $u$ ensures the Hamiltonian is concave in controls and the optimal control is unique; for mean-variance problems, convexity of the quadratic cost ensures uniqueness of the optimal portfolio.

### 11A.2 The Hamilton–Jacobi Equation and Dynamic Programming

The **Hamilton–Jacobi equation** $\partial_t V + H(t, x, \nabla V) = 0$ arises as the PDE form of the dynamic programming principle. For a deterministic control problem $\min \int_0^T L(x, u)dt + g(x_T)$, the value function $V(t,x)$ satisfies
$$\partial_t V + \min_u \{L(x,u) + \nabla V \cdot f(x,u)\} = 0, \qquad V(T,x) = g(x),$$
where $f$ is the state dynamics $\dot x = f(x,u)$. The optimal control is $u^*(t,x) = \arg\min_u \{L + \nabla V \cdot f\}$ — the feedback control derived from the value function. In stochastic control, the HJB equation becomes
$$\partial_t V + \min_u \left\{L(x,u) + \mathcal{L}^u V\right\} = 0,$$
where $\mathcal{L}^u$ is the generator of the controlled diffusion. The connection to the calculus of variations is exact: the HJB equation is the Euler–Lagrange equation of the stochastic control problem, with the value function playing the role of the action and the optimal control playing the role of the extremal. The **verification theorem** states that if $V$ is a smooth solution of the HJB equation, then $V$ is the value function and $u^*$ is optimal — the rigorous justification of the dynamic programming approach.

### 11A.3 The Lagrange Multiplier Method in Infinite Dimensions

For constrained variational problems in function spaces, the Lagrange multiplier rule extends via the **Ljusternik theorem** (the infinite-dimensional analogue of the implicit function theorem). If $J : X \to \mathbb{R}$ and $G : X \to Y$ are $C^1$ maps between Banach spaces, and $x^*$ minimizes $J$ subject to $G(x) = 0$, then there exists $\lambda \in Y^*$ such that $DJ(x^*) = \lambda \circ DG(x^*)$ — the gradient of $J$ is a linear combination of the gradients of the constraints. For a single integral constraint $\int G\,dt = C$, $\lambda$ is a scalar (constant multiplier); for a pointwise constraint $g(t,y,y') = 0$, $\lambda$ is a function $\lambda(t)$; for infinitely many constraints (e.g., a constraint at each time), $\lambda$ is a measure. The multiplier has an economic interpretation as the **shadow price** — the marginal value of relaxing the constraint. In portfolio optimization, the multiplier on the budget constraint is the risk-free rate (the shadow price of wealth); the multiplier on a risk constraint is the risk-aversion parameter.

### 11A.4 Applications to Option Pricing

**Optimal stopping for American options** is a variational problem: $V(t,S) = \sup_\tau \mathbb{E}[e^{-r(\tau-t)}(K-S_\tau)^+]$. The solution is characterized by the **variational inequality**
$$\max\left(\partial_t V + \mathcal{L}V - rV,\; (K-S)^+ - V\right) = 0,$$
where $\mathcal{L}$ is the Black–Scholes operator. In the continuation region $\{V > (K-S)^+\}$, the PDE holds; in the exercise region $\{V = (K-S)^+\}$, the constraint binds. The free boundary $S^*(t)$ separates the regions and satisfies the smooth-pasting condition $\partial_S V = -1$ at $S = S^*$. Numerically, the penalty method replaces the variational inequality with a nonlinear PDE $\partial_t V + \mathcal{L}V - rV + \rho\max((K-S)^+ - V, 0) = 0$ where $\rho$ is a large penalty parameter — the solution converges to the American price as $\rho \to \infty$. The Brennan–Schwartz algorithm exploits the put's monotonicity to reduce the problem to a sequence of tridiagonal solves.

**Optimal execution** is a deterministic variational problem (Almgren–Chriss) or a stochastic one (with stochastic volatility or order-flow). The deterministic case gives the hyperbolic-sine trajectory; the stochastic case requires the HJB equation with state $(x, S, \sigma)$ and gives a feedback control $u^*(t, x, S, \sigma)$ that adapts to market conditions. The variational structure is the same: minimize expected cost plus risk penalty over trading trajectories.

### 11A.5 Calculus of Variations on the Space of Measures

The **Wasserstein gradient flow** extends the calculus of variations to the space of probability measures $\mathcal{P}_2(\mathbb{R}^d)$ equipped with the quadratic Wasserstein metric $W_2$. A functional $F : \mathcal{P}_2 \to \mathbb{R}$ (e.g., the free energy $F(\rho) = \int \rho \log \rho\,dx + \int V\rho\,dx$) has a Wasserstein gradient $\nabla_W F$ defined via the continuity equation $\partial_t \rho + \nabla\cdot(\rho v) = 0$ with $v = -\nabla_W F$. The gradient flow $\partial_t \rho = \nabla_W F$ is the $L^2$-gradient flow of $F$ in the Wasserstein metric — a formal Riemannian structure on $\mathcal{P}_2$ where the tangent space at $\rho$ is the space of velocity fields $v$ with $\int \rho |v|^2 < \infty$. Applications: the Fokker–Planck equation $\partial_t \rho = \Delta \rho + \nabla\cdot(\rho \nabla V)$ is the Wasserstein gradient flow of the free energy $F = \int \rho\log\rho + \int V\rho$; the porous medium equation $\partial_t \rho = \Delta \rho^m$ is the gradient flow of the Rényi entropy; the McKean–Vlasov equation is the gradient flow of an interaction energy. This framework provides a unified variational theory for diffusion processes, mean-field games, and gradient flows in machine learning (Wasserstein GANs, JKO scheme for sampling).

### 11A.6 Numerical Methods for Variational Problems

**Direct discretization**: replace the functional $J[y] = \int L\,dt$ by a sum $\sum_i L(t_i, y_i, (y_{i+1} - y_i)/h)h$ over a grid; the Euler–Lagrange equation becomes a system of nonlinear equations in the values $y_i$ — solved by Newton's method. This is the basis of **discrete mechanics** and of variational integrators (which preserve symplectic structure and conservation laws exactly).

**Finite element method**: approximate $y$ by $y_h = \sum_i c_i \phi_i$ in a finite-dimensional subspace; the variational problem becomes a finite-dimensional optimization over coefficients $c_i$ — solved by standard optimization. This is the standard approach for PDEs and for optimal control problems discretized in time.

**Gradient flow discretization**: the JKO (Jordan–Kinderlehrer–Otto) scheme discretizes a Wasserstein gradient flow as $\rho_{n+1} = \arg\min_\rho \{F(\rho) + \frac{1}{2h}W_2^2(\rho, \rho_n)\}$ — a proximal point algorithm in the Wasserstein metric, solvable by entropic regularization (Sinkhorn algorithm) — the basis of modern computational optimal transport.

## 11B. Summary of Key Concepts

| Concept | Mathematical object | Financial application |
|---|---|---|
| Action functional | $J[y] = \int L\,dt$ | Trading cost, utility, risk |
| Euler–Lagrange equation | $\partial_y L - \frac{d}{dt}\partial_{y'}L = 0$ | Optimal trajectory ODE |
| Hamiltonian | $H = p\dot q - L$ | Value function, shadow prices |
| Free boundary | $S^*(t)$ separating regions | American exercise boundary |
| Variational inequality | $\max(\text{PDE}, \text{constraint}) = 0$ | American option pricing |
| Direct method | Compactness + lsc | Existence of optimal portfolios |
| Lagrange multiplier | $\lambda$ for constraint $G = 0$ | Shadow price of budget/risk |
| Wasserstein gradient flow | $\partial_t\rho = \nabla_W F$ | Fokker–Planck, mean-field games |
| Impulse control | Quasi-variational inequality | Transaction-cost trading |
| Mean-field game | HJB + Fokker–Planck system | Systemic risk, crowding |

## 11. Exercises and Problems

1. Derive the Euler–Lagrange equation for the shortest-path problem and verify that straight lines are the unique minimizers.
2. Solve the isoperimetric problem: among all closed curves of length $L$, show the circle maximizes enclosed area.
3. Prove the fundamental lemma of the calculus of variations: if $\int_a^b g(t)\eta(t)dt = 0$ for all smooth $\eta$ with $\eta(a) = \eta(b) = 0$, then $g \equiv 0$.
4. Derive the second variation for the action functional and state the Legendre and Jacobi conditions for a minimum.
5. Solve the optimal execution problem: minimize $\int_0^T [\eta \dot x^2 + \gamma\sigma^2 x^2]dt$ subject to $x(0) = X_0$, $x(T) = 0$, and show the solution is $x(t) = X_0\sinh(\kappa(T-t))/\sinh(\kappa T)$.
6. Formulate the American put option as a free-boundary problem and state the smooth-pasting condition.
7. Prove the direct method existence theorem for a coercive, lower-semicontinuous functional on a compact set.
8. Derive Hamilton's equations from the Lagrangian formulation via the Legendre transform.
9. Show that the HJB equation is the Euler–Lagrange equation of the stochastic control problem.
10. Formulate a mean-field game for a population of traders and write the coupled HJB–Fokker–Planck system.
