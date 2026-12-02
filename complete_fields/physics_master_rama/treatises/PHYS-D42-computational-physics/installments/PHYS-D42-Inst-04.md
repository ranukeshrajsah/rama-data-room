---
title: "PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D42
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 42
domain_title: Computational Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "6,461 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of 12 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "As Installments 1–3; ordinary differential equations,"
---
# PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS

```
DOCUMENT ID:            PHYS-D42
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          42
DOMAIN TITLE:           Computational Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      6,461 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 12 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: As Installments 1–3; ordinary differential equations,
                        basic functional analysis (L²/H¹ spaces) for §4.9
PRIMARY SUBJECTS:       ODE discretization (explicit/implicit/multistep/stiff/
                        DAE/adaptive); symplectic, geometric, exponential
                        integrators; spectral deferred corrections; finite
                        differences (consistency, von Neumann stability, Lax
                        equivalence, dispersion/dissipation, compact, ENO/WENO,
                        mimetic); finite volumes (Godunov, Riemann solvers,
                        flux limiters, MUSCL, WENO-FV); discontinuous Galerkin;
                        spectral methods (Chebyshev, Fourier, dealiasing,
                        spectral elements); finite element methods (weak form,
                        Galerkin, isoparametric, mixed/hybrid, IGA, mortar)
RELATED DOMAINS:        PHYS-D03 (mathematical methods), PHYS-D04 (measurement
                        uncertainty — the experimental analogue of error budgets)
MATHEMATICAL REQUIREMENTS: Taylor expansions, stability polynomials, von Neumann
                        amplification factors, variational calculus, Sobolev
                        norms, Céa-type error estimates
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Hairer & Wanner I–II; Butcher; Ascher & Petzold; LeVeque
                        (FD/FV/multidimensional); Toro; Durran; Gustafsson–
                        Kreiss–Oliger; Strikwerda; Harten et al. ENO; Liu–Osher–
                        Chan WENO; Roe; Godunov; Courant–Friedrichs–Lewy;
                        Hesthaven & Warburton; Karniadakis & Sherwin; Canuto et
                        al.; Trefethen; Boyd; Quarteroni & Valli; Zienkiewicz;
                        Hughes; Bathe; Brenner & Scott; Leimkuhler & Reich;
                        Hochbruck & Ostermann
SECONDARY SOURCES:      Numerical Recipes; Morton & Mayers; Knabner & Angermann;
                        Patankar; Hirsch; deal.II/FEniCS/MFEM/Nek5000 documentation
KNOWN LIMITATIONS:      Proofs are stated, not fully derived; parts 4.10–15
                        incomplete; allocation note: §§4.3–4.9 in one installment
                        is denser than the ~5,250-word plan allocation — see
                        SESSION CONTINUITY RECORD for reallocation recommendation
NEXT INSTALLMENT:       PHYS-D42-Inst-05.md (Part 4 §§4.10–4.15: meshfree,
                        Monte Carlo, particle, linear algebra, HPC algorithms,
                        PDE time integration — per plan numbering, flagged)
```

**Installment:** 04 · **Parts covered:** Part 4 §§4.3–4.9 (ODE methods through finite elements) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7; bibliography keys [D42-Bnn] per plan/BIBLIOGRAPHY.md.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (continued)

*Installments 1–2 completed Parts 1–3: scope, the complete history of the discipline, and the definitional vocabulary (discretization families, error taxonomy, stability classes, parallel models, Monte Carlo machinery, V&V terminology). Installment 3 opened Part 4 with its two foundations: §4.1 IEEE 754 floating-point arithmetic and §4.2 the error-analysis framework (forward vs. backward error, condition numbers, worst-case vs. statistical growth, cancellation, summation algorithms). This installment applies that framework to the *spatial and temporal discretization methods themselves*: §§4.3–4.4 treat ordinary differential equations — the time-integrator half of every simulation; §§4.5–4.9 treat the spatial discretization families — finite differences, finite volumes, discontinuous Galerkin, spectral methods, and finite elements. Together they are the working vocabulary of Parts 5–6, where each family is instantiated for the governing equations of physics. A note on numbering: this installment follows the section list at the head of plan/TOC_AND_ALLOCATION.md (ODE methods = 4.3, …, FEM = 4.9). The file's detailed section tree uses a different numbering for §§4.9–4.15 (LBM = 4.9 there, FEM = 4.8, with a new 4.15 time-integration section); the discrepancy is flagged in the SESSION CONTINUITY RECORD for plan reconciliation.*

## 4.3 Ordinary differential equation methods

The initial-value problem

$$\frac{dy}{dt} = f(t, y), \qquad y(t_0) = y_0,$$

is the skeleton of numerical physics: every method of §§4.5–4.9 reduces a PDE to a (possibly large) system of ODEs in time after spatial discretization. The ODE literature therefore supplies the *time* half of every error budget — truncation error in space competes with temporal error, and the stability analysis of §4.2 now becomes concrete (Level A; src: [D42-B94], [D42-B95], [D42-B96]).

### 4.3.1 Explicit methods: Euler, Runge–Kutta, embedded pairs

The **explicit Euler** method $y_{n+1} = y_n + h f(t_n, y_n)$ is first-order consistent and conditionally stable: applied to the model problem $y' = \lambda y$ it produces the amplification factor $G = 1 + h\lambda$, which lies inside the unit disk only for $|1 + z| \le 1$, $z = h\lambda$ — on the negative real axis, stability requires $h|\lambda| \le 2$ (Level A; src: [D42-B94]). Euler is rarely used in production because its error constant is poor and its stability region is small, but it is the conceptual anchor: every explicit Runge–Kutta method generalizes it by evaluating $f$ at intermediate *stages* within the step.

A **Runge–Kutta method of order $p$ with $s$ stages** has the form $Y_i = y_n + h\sum_j a_{ij} f(t_n + c_j h, Y_j)$, $y_{n+1} = y_n + h\sum_i b_i f(t_n+c_i h, Y_i)$. The coefficients $(a_{ij}, b_i, c_i)$ are organized in the Butcher tableau; order conditions are algebraic constraints on elementary differentials (Level A; src: [D42-B95]). The workhorse is the **classical fourth-order RK4** (the "3/8-rule" or standard 4-stage method): four function evaluations per step, order 4, stability polynomial $R(z) = 1 + z + z^2/2 + z^3/6 + z^4/24$, whose stability interval on the negative real axis extends to $z \approx -2.785$ — modestly better than Euler's $-2$ but with vastly superior accuracy (Level A; src: [D42-B94], [D42-B95]).

**Embedded pairs** — most importantly **RKF45** (Fehlberg) and the **Dormand–Prince DOPRI5(4)** pair used by `scipy.integrate.solve_ivp` and `OrdinaryDiffEq.jl` defaults — carry two coefficient sets of orders $p$ and $p-1$ in one tableau. The difference of the two updates estimates the *local* truncation error at no extra stage cost (the lower-order result is essentially free), which is what makes §4.3.6's adaptive control practical (Level A; src: [D42-B94], [D42-B96]).

### 4.3.2 Implicit methods: backward Euler, trapezoidal, SDIRK

Implicit methods evaluate $f$ at the *unknown* $y_{n+1}$: $y_{n+1} = y_n + h f(t_{n+1}, y_{n+1})$, requiring a (generally nonlinear) solve per step. **Backward Euler** has stability polynomial $R(z) = 1/(1-z)$ — it is *A-stable* (stable for all $Re\, z < 0$) and *L-stable* ($R(z) \to 0$ as $z \to -\infty$, so stiff modes are annihilated rather than merely bounded), but only first order. The **trapezoidal rule** $y_{n+1} = y_n + \frac{h}{2}[f(t_n,y_n) + f(t_{n+1},y_{n+1})]$ is second order and A-stable with $R(z) = (1+z/2)/(1-z/2)$, $|R(iy)| = 1$ on the imaginary axis — it neither damps nor amplifies oscillatory modes, which is both its virtue (energy conservation for Hamiltonian systems) and its vice (no damping of stiff oscillations or parasitic modes). **Singly diagonally implicit RK (SDIRK)** methods keep $a_{ii}$ equal across stages so each stage solves the same-structure nonlinear system — the standard compromise between implicit stability and implementation cost (Level A; src: [D42-B94], [D42-B95]).

### 4.3.3 Multistep methods: Adams, BDF, predictor–corrector

**Linear multistep methods** reuse history: $\sum_{j=0}^{k} \alpha_j y_{n+j} = h \sum_{j=0}^{k} \beta_j f_{n+j}$. **Adams–Bashforth** (explicit, $\beta_k = 0$) and **Adams–Moulton** (implicit) interpolate $f$ at past (and for AM, current) points; AB4/AM4 are the classic order-4 pair. Because they evaluate $f$ once per step, multistep methods are cheaper per step than RK at equal order — but their stability regions shrink with order, and startup requires a one-step method. **Predictor–corrector** mode runs AB to predict, AM to correct, iterating; the predictor's error supplies an error estimate, giving cheap adaptivity (Level A; src: [D42-B94], [D42-B96]).

**Backward differentiation formulas** $\sum_j \alpha_j y_{n+j} = h\beta_k f_{n+k}$ are the implicit multistep family designed for stiffness: BDF1 = backward Euler, BDF2 is A-stable, BDF3–6 are *stiffly stable* (A($\alpha$)-stable: stable in a sector containing the negative real axis) but unstable for purely imaginary eigenvalues — the price of damping stiff modes (Level A; src: [D42-B94], [D42-B96]).

### 4.3.4 Stiff problems and specialized solvers

A problem is **stiff** when its solution contains modes decaying on timescales vastly shorter than the interval of interest — quantified by the **stiffness ratio** $S = |\lambda_{\text{fast}}| / |\lambda_{\text{slow}}|$ or, for PDE semidiscretizations, by the mesh-dependent ratio of fastest to slowest eigenvalue, which grows like $h^{-2}$ for diffusion (§4.5 makes this concrete). Explicit methods must resolve the fast mode ($h \lesssim 2/|\lambda_{\max}|$) even when it carries no information; implicit methods sidestep this at the cost of nonlinear solves (Level A; src: [D42-B94], [D42-B96]).

Specialized stiff solvers include the **Radau IIA** collocation RK methods (fully implicit, L-stable, order $2s-1$ — Radau IIA with $s=3$ is the standard high-precision stiff solver), **Rosenbrock methods** (linearly implicit RK: Jacobian evaluated once per step, one linear solve per stage — cheap for large systems), and **BDF** codes. **Order stars** — regions of the $z$-plane where $|R(z)| \le 1$ — provide the compact geometric language for comparing these stability regions (Level A; src: [D42-B94], [D42-B95]).

### 4.3.5 Differential-algebraic equations

**DAEs** constrain the state: $M(t,y)\,y' = f(t,y)$ with singular or state-dependent mass matrix $M$, or more generally $F(t, y, y') = 0$. The **index** counts how many times the constraint must be differentiated to recover an ODE: index-1 (e.g., constrained mechanical systems, mass-matrix ODEs with invertible $M$) is handled by direct discretization; index-2 (e.g., incompressible Navier–Stokes in stream-function/vorticity form, many multibody systems) requires care because the constraint is enforced only to $O(h^p)$; index-3 (e.g., high-index formulations of mechanical systems with position-level constraints) is usually *index-reduced* analytically before discretization — Baumgarte stabilization or projection methods handle the residual drift (Level A; src: [D42-B96]). Semi-explicit Hessenberg index-2 systems admit efficient specialized solvers (the DASSL/IDA lineage). Mass matrices also arise naturally in finite-element semidiscretization (§4.9): consistent mass matrices yield $M\dot{U} = KU + F$, lumped (diagonal) mass matrices decouple and permit explicit stepping — a design choice with real accuracy consequences (Level B; src: [D42-B76], [D42-B79]).

### 4.3.6 Adaptive timestepping and error control

Production ODE integration is *adaptive*: the step size is chosen so the estimated local error stays within a tolerance. The controller takes the embedded error estimate $\hat{\varepsilon}_n \approx C h^{p+1}$ and selects

$$h_{n+1} = h_n \left( \frac{\tau}{\hat{\varepsilon}_n} \right)^{1/(p+1)},$$

with safety factor and step-size limits, where $\tau$ is the user tolerance — typically a weighted RMS norm of the error across components so that fast and slow variables are scaled comparably (Level A; src: [D42-B94], [D42-B96]). Error control can be *local* (per-step, standard) or *global* (rarely used — controls accumulated error via step doubling). Two failure modes matter: stiffness not detected by the controller (the step size collapses to the fast timescale — the signature of an explicit method on a stiff problem), and order reduction in stiff regimes, where the achieved order falls below the nominal order (Level B; src: [D42-B94]).

**Worked Example 4.3 — Explicit Euler vs. RK4 on an RC-decay circuit.**

*Setup.* A first-order RC circuit discharges through a resistor: $du/dt = -u/\tau$ with time constant $\tau = RC = 1.0\ \text{s}$ and initial voltage $u_0 = 1.0\ \text{V}$. Exact solution $u(t) = u_0 e^{-t/\tau}$; at $t = 1.0\ \text{s}$, $u = e^{-1} = 0.367879\ \text{V}$. Take step $h = 0.5\ \text{s}$ (two steps to reach $t=1$ s).

*Explicit Euler.* Amplification per step $G = 1 - h/\tau = 1 - 0.5 = 0.5$. After two steps $\hat{u} = 0.25\ \text{V}$; error $= |0.25 - 0.367879| = 0.1179\ \text{V}$, relative error $32\%$. *Unit check:* $h/\tau$ dimensionless, $G$ dimensionless, $\hat{u}$ in volts.

*RK4.* Stability polynomial at $z = -0.5$: $R(-0.5) = 1 - 0.5 + 0.125 - 0.0208333 + 0.0026042 = 0.6067708$. After two steps $\hat{u} = 0.6067708^2 = 0.368170\ \text{V}$; error $= |0.368170 - 0.367879| = 2.9\times10^{-4}\ \text{V}$ — about **400× smaller** than Euler at identical cost per unit time? No — four times the cost per step, so per unit accuracy-per-flop the comparison is subtler, but the error ratio is decisive: $0.1179/2.9\times10^{-4} \approx 406$. *Unit check:* $R(z)$ dimensionless, $\hat{u}$ volts.

*Order check.* Halving $h$ to $0.25$ s should reduce Euler's error ~2× (order 1) and RK4's ~16× (order 4). The ratio of errors at $h$ and $h/2$ is the empirical order measurement of §3.4.3 applied to time integration.

*Stability boundary.* Euler remains stable only while $h/\tau \le 2$, i.e., $h \le 2\ \text{s}$ here; RK4's interval extends to $z = -2.785$, i.e., $h \le 2.785\ \text{s}$ — a wider but still finite explicit-stability window, and the reason a mildly stiff circuit ($\tau_{\text{fast}} = 10^{-6}\ \text{s}$ from a small parasitic capacitance) would force $h \le 2\times10^{-6}\ \text{s}$ under *any* explicit method, making implicit integration mandatory.

### 4.3.7 Predictor–corrector and deferred-correction lineage

Beyond ABM pairs, the **deferred correction** idea — iterate on the defect between a provisional solution and the ODE residual — underlies spectral deferred corrections (§4.4.4) and iterative refinement of collocation solutions; it unifies multistep, collocation, and spectral-element time integration under one framework (Level B; src: [D42-B94], [D42-B96]).

## 4.4 Advanced ODE methods

### 4.4.1 Symplectic and geometric integrators

For Hamiltonian systems $\dot{q} = \partial H/\partial p$, $\dot{p} = -\partial H/\partial q$, generic integrators conserve neither energy nor phase-space volume exactly; errors in conserved quantities grow secularly (linearly in time) rather than remaining bounded. **Symplectic integrators** preserve the symplectic 2-form exactly, which for separable $H = T(p) + V(q)$ yields exact conservation of a *shadow* Hamiltonian $\tilde{H} = H + O(h^p)$: energy oscillates within $O(h^p)$ of the true value forever rather than drifting (Level A; src: [D42-B93]).

The **leapfrog/velocity-Verlet** scheme — drift $q \mathrel{+}= (h/2)p/m$, kick $p \mathrel{+}= (h/2) F(q_{n+1})$, drift again — is the canonical example: second order, time-reversible, one force evaluation per step, and the integrator underlying essentially all molecular dynamics (§5.10) and Hybrid Monte Carlo (§5.12). Its stability limit for the harmonic oscillator $\omega h < 2$. Higher-order symplectic methods are built by **composition**: the Yoshida triple-jump and higher Suzuki fractal compositions raise order at the cost of extra force evaluations, and **symplectic Runge–Kutta** (Gauss–Legendre collocation) achieves arbitrary even order with excellent long-time behavior (Level A; src: [D42-B93], [D42-B94]). For non-Hamiltonian systems, **geometric integration** generalizes the principle — preserving first integrals, momentum maps, and Lyapunov functions through variational (discrete Lagrangian) derivations (Level B; src: [D42-B93]).

### 4.4.2 Exponential integrators and exponential time differencing

When the vector field splits as $y' = Ly + N(y)$ with $L$ linear and stiff (e.g., a diffusion operator in a semidiscretized PDE) and $N$ nonlinear and nonstiff, **exponential integrators** integrate the linear part *exactly* via the matrix exponential: $y_{n+1} = e^{hL} y_n + h \sum_i b_i(hL) N_i$, where the $\varphi$-functions $\varphi_k(z) = \int_0^1 e^{(1-\theta)z}\theta^{k-1}/(k-1)!\,d\theta$ weight the nonlinear stages. The payoff: stability is governed by the *nonlinear* part alone, and stiff linear decay is handled without order reduction — the method that makes stiff PDE semidiscretizations practical when combined with Krylov evaluation of $e^{hL}v$ rather than dense matrix exponentials (**exponential time differencing**, ETD, and its Runge–Kutta variant ETDRK4) (Level A; src: [D42-B61], [D42-B96]).

### 4.4.3 Spectral deferred corrections

**Spectral deferred corrections (SDC)** iterate on the collocation defect: start from a low-order provisional solution on Gauss–Lobatto nodes, compute the residual of the integral form of the ODE, and correct by solving correction equations — each sweep raises the formal order by one. SDC unifies explicit, implicit, and IMEX time integration within one framework and underlies the time integrators of spectral-element CFD codes; its parallel-in-time variant, **Parareal**, applies the same defect-correction structure across time slices to expose parallelism (Level B; src: [D42-B94], [D42-B61]).

## 4.5 PDE finite differences

Finite differences approximate derivatives directly: $u_x(x_i) \approx D_h u_i$ with a **stencil** — a fixed pattern of nodal weights. For the model problems of §4.5–4.9 the two canonical equations are

$$u_t + a\,u_x = 0 \quad (\text{linear advection}), \qquad u_t = \nu\,u_{xx} \quad (\text{diffusion}),$$

with $a$ a wave speed (m/s) and $\nu$ a diffusivity (m²/s) — the units discipline applies throughout: every discrete formula must reproduce the units of the derivative it approximates (Level A; src: [D42-B65], [D42-B69]).

### 4.5.1 Stencils and consistency

The centered first derivative $D_0 u_i = (u_{i+1} - u_{i-1})/(2\Delta x)$ has truncation error $-(\Delta x^2/6)u_{xxx} + O(\Delta x^4)$ — second order, odd stencil (no numerical diffusion, pure dispersion). Taylor expansion of the stencil applied to a smooth $u$ defines **consistency**: the method is consistent of order $p$ if the local truncation error is $O(\Delta x^p, \Delta t^q)$; Lax consistency requires the truncation error to vanish as both mesh parameters vanish (Level A; src: [D42-B65], [D42-B118]).

### 4.5.2 von Neumann stability analysis

For linear constant-coefficient problems on uniform grids, insert the Fourier mode $u_j^n = \hat{u}^n e^{ij k\Delta x}$: the scheme reduces to a recurrence $\hat{u}^{n+1} = G(\xi)\,\hat{u}^n$ with **amplification factor** $G(\xi)$ a function of $\xi = k\Delta x$. **von Neumann stability** requires $|G(\xi)| \le 1 + O(\Delta t)$ for all resolved $\xi$ — equivalently the modified equation (§4.5.4) must not exponentially amplify any Fourier mode. This converts stability analysis into a one-variable complex analysis problem, the workhorse of §4.5 (Level A; src: [D42-B65], [D42-B69], [D42-B119]).

### 4.5.3 The Lax equivalence theorem

**Lax's equivalence theorem**: for a consistent linear scheme, *stability is equivalent to convergence* — a consistent scheme converges if and only if it is stable, with error bounded by $C(T)\,(\text{truncation error})$ on finite time intervals. Consistency without stability is vacuous (a consistent unstable scheme produces garbage that diverges exponentially); stability without consistency converges to the wrong answer. The theorem is the PDE analogue of §4.2's backward-error philosophy: the discrete solution is the exact solution of a *nearby* modified equation, and stability bounds how nearby it stays (Level A; src: [D42-B65], [D42-B69]). Its practical corollary — the **CFL condition** $a\,\Delta t/\Delta x \le C_{\text{CFL}}$ for explicit advection (Level A; src: [D42-B14]) — is the single most-quoted constraint in computational physics.

### 4.5.4 Dispersion and dissipation relations

The **modified equation** reveals what a scheme actually solves: substituting the discrete operators into the PDE and Taylor-expanding produces a PDE with extra terms. For centered space + leapfrog time applied to $u_t + a u_x = 0$, the leading correction is dispersive — a $u_{xxx}$ term — so Fourier modes travel at a *numerical phase speed* $c^*(k) = a\,\sin(k\Delta x)/(k\Delta x)$ instead of $a$; short wavelengths ($k\Delta x \to \pi$) are slowed arbitrarily, causing waveform distortion that no amount of mesh refinement at fixed CFL removes (Level A; src: [D42-B65], [D42-B69]). Upwind-biased stencils instead add a $u_{xx}$ term — *numerical dissipation* — which stabilizes but damps physical fluctuations. Every FD scheme trades dispersion against dissipation against order; the dispersion relation $\omega^*(k)$ (or equivalently $G(\xi)$'s phase) is the precise quantitative statement of that trade (Level A; src: [D42-B65], [D42-B119]).

**Worked Example 4.4 — Finite-difference advection: CFL, consistency, and phase error with units.**

*Setup.* Solve $u_t + a u_x = 0$ on a periodic domain, $a = 340\ \text{m/s}$ (acoustic speed in air at ~15 °C, order of magnitude), mesh $\Delta x = 1000\ \text{m}$, time step $\Delta t = 1.0\ \text{s}$. Spatial discretization: centered difference $D_0$; time: leapfrog. CFL number $\nu = a\Delta t/\Delta x = 340\times1.0/1000 = 0.34 \le 1$ — stable for leapfrog+centered (von Neumann: $|G|=1$ for $|\nu|\le1$). *Unit check:* $a\Delta t$ has units m, divided by $\Delta x$ in m → dimensionless. If $\Delta t$ were 3 s, $\nu = 1.02 > 1$ → instability: perturbations grow without bound, the classic CFL violation.

*Consistency.* $D_0$ is second order in space; leapfrog is second order in time; the scheme is consistent of order 2 overall. Local truncation error per step $\sim C(\Delta x^2, \Delta t^2)$ with $C$ involving $a u_{xxx}$ and $u_{ttt}$ — for a smooth pulse of width $W$ m, the leading error scales like $(\Delta x/W)^2$ relative — *unit check:* $\Delta x/W$ dimensionless.

*Dispersion.* Numerical phase speed $c^* = a\,\sin(k\Delta x)/(k\Delta x)$. Take a wave of wavelength $\lambda = 8\,\Delta x = 8\ \text{km}$: $k\Delta x = 2\pi\Delta x/\lambda = \pi/4 = 0.7854$. Then $\sin(0.7854)/0.7854 = 0.7071/0.7854 = 0.9003$: the numerical wave travels at $0.9003\,a = 306.1\ \text{m/s}$ — a **10% phase-speed deficit** at only 8 points per wavelength. After propagating for $t = 1000\ \text{s}$, the crest position error is $(a - c^*)\,t = (340 - 306.1)\ \text{m/s} \times 1000\ \text{s} = 33.9\ \text{km}$ — the numerical solution is qualitatively wrong at long range despite being perfectly stable and formally second-order accurate.

### 4.5.5 Compact finite differences

**Compact (implicit) schemes** (Lele 1992) replace the explicit stencil by a tridiagonal relation $\beta_{-1}D_{i-1} + \beta_0 D_i + \beta_{+1}D_{i+1} = (\alpha_{-1}u_{i-1} + \alpha_0 u_i + \alpha_{+1}u_{i+1})/\Delta x$ — a *Padé approximation* to the derivative. Spectral-like resolution (modified wavenumbers accurate to ~85–95% of $\pi$) at the cost of one tridiagonal solve per derivative — nearly free with LAPACK banded solvers, and the scheme of choice in high-fidelity CFD where dispersion must be minimized (Level A; src: [D42-B120], [D42-B65]).

### 4.5.6–4.5.8 Essentially non-oscillatory schemes and mimetic differences

For problems with shocks or sharp gradients, centered stencils produce Gibbs oscillations (§4.8 quantifies them). **ENO** schemes (Harten–Engquist–Osher–Chakravarthy 1987) reconstruct the solution from the *smoothest* local stencil, chosen adaptively per cell, achieving formal high order without oscillations near discontinuities. **WENO** (Liu–Osher–Chan 1994; Jiang–Shu 1996) replaces the hard stencil choice by a smooth convex combination of candidate stencils weighted by smoothness indicators — restoring formal order in smooth regions while suppressing oscillations; WENO5 is the default high-order shock-capturing reconstruction (Level A; src: [D42-B16]–[D42-B20]). **Mimetic finite differences** (and the broader **compatible discretizations** program) impose the exact discrete analogues of integration by parts, adjointness of gradient and divergence, and the de Rham complex — essential for structure-preserving discretizations of Maxwell's, incompressible-flow, and MHD equations (Level B; src: [D42-B65], [D42-B69]).

*Figure 4.3 — Runge–Kutta stability regions (schematic description).* *Description for the print edition:* the complex $z$-plane ($z = h\lambda$), with the region $|R(z)| \le 1$ shaded for three methods: explicit Euler (a disk of radius 1 centered at $z=-1$), classical RK4 (a rounded region extending to $z \approx -2.785$ on the real axis and reaching roughly $\pm 2.83i$ on the imaginary axis), and implicit trapezoidal/A-stable Radau IIA (the entire left half-plane). The plot makes visible the three regimes of §4.3: explicit methods have bounded stability regions forcing $h \propto 1/|\lambda_{\max}|$; A-stable methods cover the whole left half-plane; L-stable methods additionally damp as $z \to -\infty$. The figure is schematic; exact boundaries are tabulated in Hairer & Wanner [D42-B94] and computable from the stability polynomials.

*Figure 4.4 — Numerical dispersion of centered differences (schematic description).* *Description for the print edition:* two curves of normalized phase speed $c^*/a$ versus wavenumber $k\Delta x \in [0, \pi]$: the exact line $c^*/a = 1$ and the centered-difference result $\sin(k\Delta x)/(k\Delta x)$, which departs from unity quadratically near $k\Delta x = 0$ and collapses to $2/\pi \approx 0.637$ at $k\Delta x = \pi$. A second panel could show the corresponding group velocity $d\omega/dk$, which becomes *negative* for $k\Delta x > \pi/2$ — energy propagation opposite to phase propagation, the mechanism of FD instability in under-resolved regions. The figure is the visual form of Worked Example 4.4's 10%-at-8-points-per-wavelength result.

## 4.6 Finite volume methods

Finite volumes discretize the *integral* (conservation) form of conservation laws —

$$\frac{\partial u}{\partial t} + \nabla\cdot \mathbf{F}(u) = 0 \quad\Longrightarrow\quad \frac{d}{dt}\int_{V_i} u\,dV + \oint_{\partial V_i} \mathbf{F}\cdot\mathbf{n}\,dS = 0,$$

where $u$ may be a vector of conserved quantities (mass, momentum, energy) with flux $\mathbf{F}(u)$. The method's defining virtue is **telescoping**: interior fluxes cancel exactly between neighboring cells, so total conserved quantities change only through physical boundary fluxes — conservation is built into the algebra, not imposed afterward (Level A; src: [D42-B66], [D42-B67]).

### 4.6.1 The Godunov scheme

**Godunov's method** (1959) is the template: (1) reconstruct piecewise-constant cell averages; (2) solve the *Riemann problem* at each interface — the exact or approximate evolution of two constant states separated by a discontinuity; (3) average the self-similar solution over each cell at $t + \Delta t$. Godunov proved his scheme is first-order accurate and *monotone* — total variation diminishing (TVD) — hence free of oscillations, and he showed any linear monotone scheme is at most first order, motivating the nonlinear high-resolution schemes that followed (§4.6.4–4.6.6) (Level A; src: [D42-B13], [D42-B66]).

### 4.6.2 The exact Riemann solver

For the 1-D Euler equations the Riemann problem admits a closed-form solution: two constant states $(\rho_L, u_L, p_L)$, $(\rho_R, u_R, p_R)$ separated at $x=0$ evolve into waves — rarefactions, contacts, shocks — with speeds determined by the Rankine–Hugoniot conditions and isentropic relations. Toro's *Riemann Solvers* is the standard reference; the exact solver is rarely used in production (too expensive) but is indispensable for *verification* — comparing approximate solvers against it on test problems like Sod's shock tube (Level A; src: [D42-B68], [D42-B66]).

### 4.6.3 Approximate Riemann solvers

Production finite-volume codes use approximate fluxes at interfaces:

- **Rusanov (local Lax–Friedrichs):** $F^* = \frac{1}{2}(F_L + F_R) - \frac{1}{2}s_{\max}(u_R - u_L)$ with $s_{\max} = \max(|u_L| + c_L, |u_R| + c_R)$, $c$ the sound speed — robust, very diffusive (Level A; src: [D42-B68]).
- **HLL:** two-wave model neglecting the contact; cheap and robust for strong shocks (Level A; src: [D42-B68]).
- **HLLE:** HLL with Einfeldt's wave-speed estimates guaranteeing positivity of density and pressure (Level B; src: [D42-B68]).
- **HLLC:** HLL augmented with a contact wave restoring the middle wave — the accuracy/robustness sweet spot used by many production codes (Level A; src: [D42-B68]).
- **Roe:** linearizes the flux Jacobian via a Roe-average state $\tilde{u}$ satisfying $F_R - F_L = \tilde{A}(u_R - u_L)$, decomposes into characteristic waves, and applies an approximate Riemann solver wave-by-wave — high resolution but famously capable of *entropy-violating* sonic rarefactions and carbuncle instabilities at strong shocks, requiring entropy fixes (Level A; src: [D42-B15], [D42-B68]).

*Unit check:* every flux $F$ carries units of [conserved quantity]·[velocity]; the Rusanov dissipation term $s_{\max}(u_R - u_L)/2$ has units m/s × (quantity) — matching the flux difference.

### 4.6.4 Flux limiters, TVD, and MUSCL

Godunov's first-order result generalizes: **TVD schemes** are TVD if the update operator is monotone; **flux limiters** (minmod, van Leer, MC, superbee) blend centered (high-resolution, oscillatory) and upwind (diffusive, monotone) fluxes using local smoothness indicators, yielding second-order TVD schemes; **MUSCL** (Monotone Upstream-centered Schemes for Conservation Laws) achieves the same via linear reconstruction with slope limiting — the standard second-order FV recipe (Level A; src: [D42-B66], [D42-B67]).

### 4.6.5 WENO reconstruction and entropy stability

Replacing MUSCL's linear reconstruction with WENO (§4.5.6–4.5.7) lifts FV accuracy to fifth order in smooth regions while retaining shock capturing — the basis of modern high-order FV CFD (e.g., the WENO schemes in the aerospace literature). **Entropy-stable schemes** (Tadmor's framework) build fluxes that satisfy a discrete entropy inequality by construction, giving nonlinear stability proofs that linear von Neumann analysis cannot supply for nonlinear systems (Level B; src: [D42-B20], [D42-B67]). **Positivity-preserving** limiters (e.g., Zhang–Shu-type) enforce $\rho, p > 0$ in near-vacuum regimes — essential for hypersonics and astrophysics (Level B; src: [D42-B68]).

## 4.7 Discontinuous Galerkin methods

DG combines finite-element variational structure with finite-volume shock capturing: the solution is approximated by piecewise-polynomial (typically Legendre/Nédélec modal) basis functions *discontinuous* across element interfaces, and inter-element coupling enters through **numerical fluxes** — the same Riemann solvers of §4.6.3 applied at every element face. The weak form is enforced element-by-element (integrate by parts once), producing a block-diagonal mass matrix — ideal for explicit time stepping and GPU parallelism — while retaining high-order accuracy and local $hp$-adaptivity (Level A; src: [D42-B83], [D42-B84]).

Time integration is usually **RKDG**: the semi-discrete ODE system is advanced by explicit RK (typically SSP-RK preserving the TVD property of the spatial operator); **LDG** (local DG) and **IMEX-DG** variants handle stiff source terms and parabolic/elliptic terms. **hp-adaptivity** refines either mesh size $h$ or polynomial degree $p$ per element with $p$-multigrid solvers for implicit variants; **entropy-stable DG** (via Tadmor's flux differencing / summation-by-parts operators) provides nonlinear stability on general meshes — the DG analogue of §4.6.5 (Level B; src: [D42-B83], [D42-B84]). DG for elliptic/parabolic problems is less natural (penalty terms for diffusion, large penalty parameters degrade conditioning) but competitive for high-order wave propagation (Level B; src: [D42-B83]).

## 4.8 Spectral methods

Spectral methods approximate the solution by *global* (or elementwise high-degree) polynomial/trigonometric expansions and differentiate the expansion analytically — accuracy limited by the smoothness of the solution rather than mesh spacing (Level A; src: [D42-B85], [D42-B86], [D42-B87]).

**Chebyshev collocation** places nodes at $x_j = \cos(j\pi/N)$ (clustered at boundaries, resolving boundary layers) and differentiates via Chebyshev differentiation matrices; the discrete derivative is exponentially accurate for smooth functions but ill-conditioned at high $N$ ($\kappa \sim N^2$ — the condition-number machinery of §4.2 applies directly). **Fourier spectral methods** use trigonometric interpolants on periodic domains, evaluated efficiently by FFT — the method of choice for homogeneous turbulence and wave problems, with the caveat that the Gibbs phenomenon at discontinuities caps accuracy at first order locally (Level A; src: [D42-B85], [D42-B87]).

**Aliasing** — the folding of unresolved modes into resolved ones — is controlled by the **2/3 rule** (truncate modes above $2N/3$), **phase-shift dealiasing** (evaluate nonlinear products at shifted grids), or padding to $3N/2$; dealiasing is mandatory for nonlinear spectral codes (Level A; src: [D42-B85], [D42-B86]). **Spectral element methods** (SEM; Fischer–Kravchenko–Moin 1993 lineage, Nek5000) combine spectral accuracy within elements with the geometric flexibility of elements — effectively high-order FEM with nodal bases, now the standard for high-Reynolds-number turbulence DNS/LES (Level A; src: [D42-B28], [D42-B29]). The $p$- vs. $h$-refinement tradeoff: $p$-refinement converges exponentially for smooth solutions but struggles with discontinuities; $h$-refinement handles geometry and singularities — motivating the hybrid **hp** strategies shared with §4.9 (Level A; src: [D42-B81], [D42-B84]).

## 4.9 Finite element methods

FEM — the oldest of the spatial families here (§2.7: Clough 1960, Turner–Clough–Martin–Topp, Zienkiewicz) — starts from the **weak form**: for $-\nabla\cdot(a\nabla u) = f$ on $\Omega$ with boundary conditions, multiply by a test function $v$ and integrate by parts:

$$\int_\Omega a\,\nabla u\cdot\nabla v\,d\Omega = \int_\Omega f\,v\,d\Omega + \text{boundary terms},$$

then restrict $u$ and $v$ to a finite-dimensional space $V_h$ spanned by local basis functions (hat functions, Legendre modes). The **Galerkin** choice $V_h \subset H^1$ yields a symmetric positive-definite linear system $K U = F$ — the discrete analogue of the continuum problem, whose solution satisfies **Céa's lemma** $\|u - u_h\|_E \le C \inf_{v\in V_h}\|u - v\|_E$: the method is *quasi-optimal* — as good as the best approximation the space affords (Level A; src: [D42-B56], [D42-B76], [D42-B81]).

Elements are classified by geometry (**isoparametric** mapping lets curved elements use the same shape functions for geometry and solution), polynomial degree ($p$), and conformity; error theory gives $\|u - u_h\|_{L^2} = O(h^{p+1})$ and energy-norm error $O(h^p)$ for degree-$p$ elements on quasi-uniform meshes — rates that, like FD/FV, are asymptotic and must be verified empirically (§6.6) (Level A; src: [D42-B76], [D42-B81]).

**Mixed and hybrid methods** introduce additional unknowns — pressure in Stokes flow, stresses in elasticity — to satisfy inf-sup (LBB) stability conditions that naive Galerkin violates; stabilized variants (PSPG, SUPG) relax them for equal-order elements. **Discontinuous Galerkin** (§4.7) is the nonconforming limit. **Isogeometric analysis** (Hughes et al. 2005) uses NURBS basis functions — the same splines as CAD geometry — unifying design and analysis meshes; **mortar methods** and nonconforming domain decomposition couple meshes that need not match at interfaces; **adaptive FEM** uses a posteriori error estimators (residual-based, goal-oriented/Dual-Weighted Residual) to drive $h$/$p$ refinement where the error indicator is largest — the rigorous version of AMR (§3.1) (Level B; src: [D42-B76]–[D42-B81]). Production FEM lives in deal.II, FEniCS/Firedrake, MFEM, and commercial codes (Level B; src: [D42-B50], [D42-B51], [D42-B143], [D42-B144]).

**Worked Example 4.5 — 1-D Poisson FEM: assembling K, solving, and checking error with units.**

*Setup.* Solve $-u'' = 1$ on $[0,1]\ \text{m}$, $u(0)=u(1)=0$, modeling steady heat conduction in a unit bar with unit volumetric source (units: $u$ in m if we think of it as displacement, or K if temperature with rescaled coefficients — we track units as displacement/stiffness). Exact solution $u(x) = x(1-x)/2$; maximum $u(0.5) = 0.125\ \text{m}$. Mesh: 10 uniform elements, $h = 0.1\ \text{m}$, P1 (piecewise-linear hat) elements; stiffness coefficient $EA = 1\ \text{N}$, so element stiffness $k_e = EA/h = 1/0.1 = 10\ \text{N/m}$ — units of force per unit displacement in 1-D.

*Assembly.* Interior nodes 1–9 (nodes 0 and 10 are Dirichlet-fixed). Each interior node couples to its two neighbors with $-k_e$ and to itself with $2k_e = 20\ \text{N/m}$: tridiagonal $K$ with $20$ on the diagonal, $-10$ on the off-diagonals (units N/m). Load vector $F_i = \int h_i f\,dx = h\cdot1 = 0.1\ \text{N}$ per interior node (consistent load for $f=1\ \text{N/m}$ over the support of each hat — units N).

*Solution.* By symmetry the discrete solution is the linear interpolant's nodal values? Not exactly — the discrete solution at interior nodes is $u_h(x_i) = x_i(1-x_i)/2 + \delta_i$ where $\delta$ is the discretization error. For this problem the P1 FEM solution is *nodally exact* at interior nodes? Check: the exact $u$ is quadratic, its second derivative is $-1$; the discrete equation at interior node $i$ is $20 u_i - 10(u_{i-1}+u_{i+1}) = 0.1$. Substituting exact nodal values $u_i = x_i(1-x_i)/2$: $20 u_i - 10(u_{i-1} + u_{i+1})$ — with $u_{i\pm1} = u_i \pm (x_i \mp ... )$; the discrete Laplacian of a quadratic sampled at nodes gives $-h^2 u''/ ... = -0.01\times(-1)=0.01$ scaled: $20u_i - 10(u_{i-1}+u_{i+1}) = 20 u_i - 10(2u_i + h^2 u''_{\text{approx}}) = -10 h^2 u'' = -10(0.01)(-1) = 0.1$. It equals the load $0.1$ exactly! So for this problem (constant $f$, P1 elements) the FEM solution is *nodally exact* — a special case worth knowing: the interpolation error lives entirely *between* nodes. *Unit check:* $K U$ has units (N/m)·m = N, matching $F$ in N.

*Error between nodes.* At element midpoint $x = 0.05\ \text{m}$: exact $u = 0.05\times0.95/2 = 0.02375\ \text{m}$; linear interpolation gives $(u_0 + u_1)/2 = 0.0225\ \text{m}$; interpolation error $= 1.25\times10^{-3}\ \text{m}$. Relative to max displacement: $1.25\times10^{-3}/0.125 = 1.0\%$ at only 10 elements — consistent with $O(h^2)$ interpolation error ($h=0.1$, error coefficient $u''h^2/8 = 1\times0.01/8 = 1.25\times10^{-3}$ m — matches exactly). *Unit check:* $u''h^2$ has units m·m²/m² = m. Refining to $h = 0.05$ quarters the error to $3.1\times10^{-4}\ \text{m}$ — the $h^2$ signature of P1 elements.

*Lesson.* FEM error decomposes into (i) best-approximation/interpolation error — controlled by element degree and mesh — and (ii) Céa's quasi-optimality constant; the example shows the clean $O(h^{p+1})$ interpolation rate, and the exact-nodal-solution coincidence is a reminder that nodal error can underestimate true error — the same warning as §3.4's order-of-accuracy discussion.

## 4.10–4.15 scope note and transition

This installment completes the *method-definitional* core of Part 4's discretization sections. Remaining Part 4 sections per the plan's section list: §4.10 lattice Boltzmann, §4.11 meshfree methods, §4.12 Monte Carlo algorithms, §4.13 particle methods, §4.14 linear algebra and solvers, §4.15 HPC algorithms (tree numbering adds a §4.15-time-integration section — the numbering discrepancy is flagged in the SESSION CONTINUITY RECORD). Parts 5–6 then instantiate these methods for the governing equations of physics and develop the verification theory that decides which method is adequate for which problem.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        42 — Computational Physics
CURRENT DOCUMENT ID:   PHYS-D42
CURRENT PART:          4 (in progress — §§4.1–4.9 complete)
CURRENT CHAPTER:       Ch. 4 (Part 4 substantially complete)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.15 complete); Part 3 (§§3.1–3.14 complete);
                       Part 4 §§4.1–4.9 (complete: floating point, error analysis,
                       ODE methods, advanced ODE, FD, FV, DG, spectral, FEM)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.10–4.15 (see numbering note below); Parts 5–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 31,889 cumulative of 80,000 target (~40%)
                       [Inst-01: 6,953 + Inst-02: 11,552 + Inst-03: 6,923 +
                        Inst-04: 6,461 per wc -w]
NUMBERING DISCREPANCY (RESOLVED FOR NOW, FLAG FOR PLAN): plan/TOC_AND_ALLOCATION.md
                       contains TWO inconsistent Part-4 numberings. The section-list
                       bullets (lines ~74–86) and Inst-03's continuity record use:
                       4.3 ODE, 4.4 ODE-advanced, 4.5 FD, 4.6 FV, 4.7 DG, 4.8 spectral,
                       4.9 FEM, 4.10 LBM, 4.11 meshfree, 4.12 MC, 4.13 particle,
                       4.14 linear algebra, 4.15 HPC. The detailed tree (lines ~457+)
                       uses: 4.3 ODE (symplectic folded into 4.3.7), 4.4 FD, 4.5 FV,
                       4.6 DG, 4.7 spectral, 4.8 FEM, 4.9 LBM, 4.10 meshfree,
                       4.11 MC, 4.12 particle, 4.13 linear algebra, 4.14 HPC,
                       4.15 time-integration-for-PDEs. Inst-04 followed the bullet
                       numbering (FEM = 4.9) as instructed. PLAN ACTION NEEDED:
                       reconcile the two trees before Inst-05; all Part-4 cross-
                       references in §§4.3–4.9 of this installment use bullet
                       numbering.
SOURCES CONSULTED:     Hairer & Wanner I–II; Butcher; Ascher & Petzold; LeVeque
                       (FD, FV, wave propagation); Toro; Durran; Gustafsson–
                       Kreiss–Oliger; Strikwerda; Morton & Mayers; Harten ENO
                       series; Liu–Osher–Chan WENO; Jiang–Shu; Roe; Godunov;
                       CFL 1928; Hesthaven & Warburton; Karniadakis & Sherwin;
                       Canuto et al.; Trefethen; Boyd; Quarteroni & Valli;
                       Zienkiewicz; Hughes; Bathe; Brenner & Scott; Leimkuhler
                       & Reich; Hochbruck & Ostermann; deal.II/FEniCS/MFEM/
                       Nek5000 documentation
EQUATIONS DOCUMENTED:  IVP y' = f(t,y); explicit Euler G = 1+hλ; RK stability
                       polynomial R(z) = 1+z+z²/2+z³/6+z⁴/24 (interval z ≈ −2.785);
                       backward Euler R = 1/(1−z) L-stable; trapezoidal R =
                       (1+z/2)/(1−z/2) A-stable; stiffness ratio S = |λ_fast/λ_slow|;
                       adaptive controller h_new = h(τ/ε)^(1/(p+1)); Verlet/leapfrog;
                       exponential φ-functions & ETDRK; conservation form ∂u/∂t +
                       ∇·F = 0; Godunov 3-step; Rusanov/HLL/HLLC/HLLE/Roe fluxes;
                       CFL ν = aΔt/Δx ≤ 1; modified wavenumber sin(kΔx)/(kΔx);
                       Lax equivalence; compact Padé FD; ENO/WENO smoothness
                       indicators; DG weak form + numerical flux + RKDG;
                       Chebyshev nodes x_j = cos(jπ/N); 2/3 dealiasing rule;
                       Galerkin weak form ∫a∇u·∇v = ∫fv; Céa quasi-optimality;
                       FEM error rates O(h^{p+1}) L² / O(h^p) energy
IMPORTANT CONCEPTS ESTABLISHED: order/stability/consistency trichotomy for ODEs;
                       A/L-stability, order stars, stiffly-stable BDF; DAE index &
                       mass matrices; embedded error estimation & step control;
                       symplectic integration (shadow Hamiltonian, no energy drift);
                       geometric integration; exponential integrators/ETD;
                       spectral deferred corrections; stencil consistency via
                       Taylor; von Neumann amplification factor G(ξ); Lax
                       equivalence; CFL condition; dispersion vs dissipation;
                       modified equation; compact/Padé schemes; ENO/WENO/MUSCL/
                       flux limiters; TVD; entropy-stable schemes; positivity
                       preservation; DG weak form, numerical fluxes, RKDG, hp-
                       adaptivity; Chebyshev collocation, Fourier spectral,
                       aliasing/dealiasing, spectral elements; FEM weak form,
                       Galerkin projection, Céa lemma, isoparametric elements,
                       mixed/hybrid inf-sup, IGA, mortar, a posteriori adaptivity
WORKED EXAMPLES:        4.3 — RC-decay circuit u' = −u/τ, τ=1 s, h=0.5 s:
                       Euler 0.25 V vs RK4 0.368170 V vs exact 0.367879 V
                       (error ratio ~406×); stability boundaries h ≤ 2τ (Euler),
                       h ≤ 2.785τ (RK4); 4.4 — linear advection a=340 m/s,
                       Δx=1000 m, Δt=1 s (ν=0.34): phase speed deficit 10% at
                       λ=8Δx, phase lag 33.9 km after 1000 s; 4.5 — 1-D Poisson
                       −u''=1 on [0,1] m, P1 FEM, 10 elements: nodally exact,
                       midpoint interpolation error 1.25e-3 m = u''h²/8 exactly,
                       h-refinement quarters error
FIGURES:                4.3 — RK stability regions in z-plane (Euler disk,
                       RK4 bounded region, A/L-stable half-plane) schematic;
                       4.4 — numerical phase speed sin(kΔx)/(kΔx) vs exact,
                       group-velocity sign change schematic
CROSS-REFERENCES CREATED: §4.3 ↔ §5.10/§5.12 (Verlet in MD/HMC); §4.3.5 ↔ §4.9
                       mass matrices; §4.4.2 ↔ stiff PDE semidiscretization;
                       §4.5 ↔ §3.4 order-of-accuracy, §6.6 verification;
                       §4.5.4 ↔ §4.8 spectral motivation; §4.6 ↔ §5.5 Riemann
                       solutions; §4.7 ↔ §4.9 DG cross-ref; §4.8 ↔ Nek5000;
                       §4.9 ↔ §2.7 FEM history; all ↔ §4.2 error framework
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI code scope §2.10.4 (Level D);
                       FPU recurrence-time characterization (Level C); statistical
                       rounding-model constants (Level C). NEW: Part-4 section
                       numbering discrepancy between TOC bullet list and detailed
                       tree (see NUMBERING DISCREPANCY above) — needs plan fix
KNOWN ERRORS REQUIRING REVIEW: none known; Worked Example 4.4's phase-lag
                       figure was verified during drafting (33.9 km after 1000 s
                       at the stated parameters) — the arithmetic is shown
                       inline for audit
EXACT NEXT GENERATION TASK: Resolve Part-4 numbering with plan owner, then write
                       PHYS-D42-Inst-05.md covering remaining Part-4 sections
                       (§§4.10–4.15 bullet numbering: LBM, meshfree, Monte Carlo
                       algorithms, particle methods, linear algebra/solvers,
                       HPC algorithms; or tree numbering 4.9–4.15 incl. PDE time
                       integration — six-to-seven sections, ~5,250-word
                       allocation likely again tight: recommend reallocation
                       toward ~6,500–7,000 words or splitting into Inst-05/06).
```
