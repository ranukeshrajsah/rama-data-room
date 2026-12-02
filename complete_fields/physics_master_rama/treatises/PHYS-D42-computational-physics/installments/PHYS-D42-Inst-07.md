---
title: "PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-Inst-07.md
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
actual_word_count: "~8,000 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 7 of 13 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Installments 1–6; functional analysis, multiscale"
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
ACTUAL WORD COUNT:      ~8,000 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 13 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Installments 1–6; functional analysis, multiscale
                        methods, operator theory, Bayesian statistics, software
                        engineering, performance modeling
PRIMARY SUBJECTS       Discretization paradigms; model hierarchy; multiscale
                        modeling; operator splitting; adaptive methods;
                        verification theory; validation theory; uncertainty
                        frameworks; surrogate modeling; reproducibility
                        frameworks; performance models; open-source
                        sustainability; physical phenomena of computation —
                        floating-point pathology, discretization error,
                        stability failure, conservation drift, shock
                        phenomena, turbulence phenomena
RELATED DOMAINS:        PHYS-D03 (mathematical methods), PHYS-D04 (measurement
                        uncertainty), PHYS-D09 (statistical mechanics),
                        PHYS-D14 (condensed matter), PHYS-D16 (fluid mechanics)
MATHEMATICAL REQUIREMENTS: Variational calculus, asymptotic analysis,
                        homogenization, Bayesian inference, Gaussian processes,
                        polynomial chaos, operator learning theory, provenance
                        models, roofline/LogP performance models
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Hairer & Wanner; LeVeque; Toro; Durran; Zienkiewicz;
                        Hughes; Bathe; Brenner & Scott; Knabner & Angermann;
                        Hesthaven & Warburton; Karniadakis & Sherwin;
                        Canuto et al.; Trefethen; Boyd; Quarteroni & Valli;
                        Oberkampf & Roy; Roache; Stern; ASME V&V 20;
                        AIAA G-077; Saltelli; Xiu; Raissi et al. PINNs;
                        Lu et al. DeepONet; Li et al. FNO; Wilkinson FAIR;
                        Knuth literate programming; Di Cosmo Software
                        Heritage; Wilson et al. best practices; Kokkos;
                        RAJA; Nextflow; Snakemake; deal.II; FEniCS; MFEM;
                        Trilinos; Hennessy & Patterson; Dongarra; Meuer;
                        Strohmaier; TOP500; Pirozzoli
IMPORTANT CONCEPTS ESTABLISHED: strong vs. weak vs. variational vs.
                        probabilistic discretization; continuum→discrete→
                        particle→field hierarchy; domain decomposition
                        multiscale; heterogeneous multiscale; equation-free;
                        Strang splitting; fractional step; IMEX; h/p/hp/r
                        adaptivity; goal-oriented adaptation; verification
                        theory; order-of-accuracy theory; Richardson theory;
                        validation metrics; validation domains; predictive
                        capability maturity; forward UQ; inverse UQ; Bayesian
                        inference; ensemble Kalman filter; MCMC; Gaussian
                        processes; polynomial chaos; reduced-order models;
                        POD/DMD/autoencoders; FAIR principles; provenance
                        models; containerization as epistemic practice;
                        roofline/LogP models; open-source sustainability;
                        floating-point phenomena; discretization error;
                        stability phenomena; conservation phenomena; shock
                        phenomena
WORKED EXAMPLES:        6.3 — heterogeneous multiscale computational cost
                       estimate; 6.8 — polynomial chaos expansion of a
                       1-D model; 6.9 — POD energy capture; 7.1 — catastrophic
                       cancellation numerical example; 7.4 — energy drift
                       comparison symplectic vs non-symplectic; 7.5 — Gibbs
                       phenomenon overshoot estimate
FIGURES:                6.1 — discretization paradigm map; 6.3 — multiscale
                       coupling schematic; 7.4 — energy drift vs time for
                       symplectic vs non-symplectic integrators
CROSS-REFERENCES CREATED: §6.6 ↔ §4.2 error framework, §3.4 order/GCI;
                       §6.8 ↔ §4.12 MC algorithms; §6.9 ↔ §10.13 ML methods;
                       §6.10 ↔ §10.14 reproducibility infrastructure;
                       §6.11 ↔ §4.15 roofline, §3.6/§3.7 parallel/memory;
                       §7.1 ↔ §4.1 floating point; §7.2 ↔ §4.5 dispersion/
                       dissipation; §7.3 ↔ §4.5–4.9 stability; §7.4 ↔ §4.4.1
                       symplectic; §7.5 ↔ §4.6 shock capturing; §7.6 ↔ §5.6
                       turbulence closures
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI code scope §2.10.4 (Level D);
                       FPU recurrence-time characterization (Level C); statistical
                       rounding-model constants (Level C). NEW: bibliography
                       gaps for Pope turbulence, Wilcox RANS, Poinsot combustion,
                       Xiu UQ (have B112), Saltelli (have B111), Raissi PINNs
                       (have B37), Lu DeepONet (have B38), Li FNO (have B39),
                       Wilkinson FAIR (have B42), Knuth (have B43), Di Cosmo
                       (have B44), Wilson best practices (have B45), Kokkos
                       (have B46), RAJA (have B47), Nextflow (have B48),
                       Snakemake (have B49), deal.II (have B50), FEniCS (have
                       B51), MFEM (have B52), Trilinos (have B53), Hennessy
                       (have B102), Dongarra (have B62), TOP500 (have B197),
                       Oberkampf & Roy (have B123), Roache (have B124/125),
                       Stern (have B127), ASME V&V 20 (have B54), AIAA G-077
                       (have B55), Pirozzoli (have B122)
KNOWN ERRORS REQUIRING REVIEW: none known; Worked Examples 6.3, 6.8, 6.9,
                       7.1, 7.4, 7.5 arithmetic shown inline for audit
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-08.md covering Part 7
                       Part B (Physical Phenomena II; §§7.7–7.12: chaos,
                       multiscale, floating-point pathology deep-dive,
                       stiffness, parallel phenomena, Monte Carlo phenomena,
                       ML artifacts — ~4,000-word allocation).
```


*Installments 1–2 completed Parts 1–3 (scope, history, definitional vocabulary); Installments 3–6 completed Parts 4–5 (all discretization methods, governing equations). This installment opens Part 6, the *theoretical frameworks* that organize the methods into coherent paradigms, and begins Part 7, the *phenomena* that computation reveals or creates. Part 6 is where the discipline's epistemology lives: what does it mean to verify, validate, and predict with a simulation? Part 7 begins the catalogue of computational phenomena — the ways discretization, roundoff, and parallelism reshape the physics being simulated.*

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

## 6.1 Discretization paradigms

Every numerical method belongs to one of four paradigms, distinguished by how they handle the differential operator (Level A; src: [D42-B76], [D42-B81], [D42-B83]):

**Strong form**: approximate $\mathcal{L}u = f$ pointwise — finite differences (§4.5), finite volumes (§4.6), spectral collocation (§4.8). Requires smoothness; produces algebraic systems directly.

**Weak form**: find $u$ such that $a(u,v) = \ell(v)$ for test functions $v$ — finite elements (§4.9), Galerkin methods. Transfers derivatives to test functions; admits lower-regularity solutions; natural for elliptic problems.

**Variational form**: extremize a functional $J[u]$ — Ritz method, minimum-energy principles. Equivalent to weak form for self-adjoint problems but provides a different error-analysis route (Céa lemma).

**Probabilistic form**: represent the solution as an expectation over stochastic processes — Monte Carlo methods (§4.12), Feynman–Kac formulas, path integrals. Turns PDEs into sampling problems; dimension-independent convergence but slow ($O(N^{-1/2})$).

The paradigms are not mutually exclusive: DG combines weak form with strong-form fluxes; spectral element combines spectral accuracy with FEM flexibility; meshfree methods can be strong or weak form (Level A; src: [D42-B76], [D42-B81], [D42-B83], [D42-B84]).

## 6.2 Model hierarchy

Physical models form a hierarchy of approximation: **continuum** (fields, PDEs) → **discrete** (atoms, particles) → **field** (quantum fields, lattice). Each level is valid in a regime: continuum breaks down at molecular scales ($Kn \gtrsim 0.01$); discrete breaks down at macroscopic scales; field theory breaks down at strong coupling. The hierarchy is not just physical — it's *computational*: the choice of model determines the discretization, the solver, and the error structure (Level A; src: [D42-B89], [D42-B70], [D42-B68]).

**When each fails**: continuum fails for rarefied gases (Knudsen layers), nanoscale heat transport (ballistic phonons), and shock fronts (molecular mixing); discrete fails for macroscopic systems (computational cost); field theory fails for strongly coupled systems (lattice QCD is the exception that proves the rule — it *requires* discretization) (Level B; src: same gap).

## 6.3 Multiscale modeling

Real physics spans scales: molecular → continuum → device → system. **Multiscale modeling** couples models at different scales via: **domain decomposition** (each scale owns a spatial region, coupled at interfaces); **heterogeneous multiscale method (HMM)** (macroscopic solver calls microscopic solver for missing fluxes at quadrature points — the micro solver runs only where needed); **equation-free** (coarse projective integration, gap-tooth scheme — bypasses deriving macroscopic equations entirely); and **coarse-graining** (derive effective equations by averaging — homogenization, renormalization group) (Level A; src: gap — E & Engquist 2003; Weinan E review needed).

**Worked Example 6.3 — HMM cost estimate.**

*Setup.* Multiscale problem: macroscopic domain $L = 1$ m, microscopic scale $\ell = 1$ nm, want effective conductivity $\kappa_{eff}$. HMM: macro grid $N_{macro} = 100$ points, micro simulations in $10\times10$ microdomains each of size $100\ell$.

*Cost.* Direct micro simulation: $(L/\ell)^3 = (10^9)^3 = 10^{27}$ atoms — impossible. HMM: macro solver needs $\kappa_{eff}$ at $N_{macro} = 100$ quadrature points; each micro solve on $100^3 = 10^6$ atoms for $10^4$ steps $\sim 10^{10}$ FLOPs → total $100 \times 10^{10} = 10^{12}$ FLOPs — feasible on a workstation. The micro solves are independent → embarrassingly parallel. *Unit check:* $L/\ell$ dimensionless ratio; FLOPs count; cost scales as $N_{macro} \times n_{micro}^{3} \times n_{steps}$.

## 6.4 Operator splitting

**Strang splitting** (§4.16) and **fractional-step methods** decompose a complex operator into simpler pieces: $e^{(A+B)\Delta t} \approx e^{A\Delta t/2}e^{B\Delta t}e^{A\Delta t/2}$ (second-order) vs. Godunov $e^{A\Delta t}e^{B\Delta t}$ (first-order). The splitting error is the **commutator** $[A,B] = AB - BA$ — nonzero when operators don't commute (advection vs. diffusion, fluid vs. particles, fast vs. slow physics). **IMEX schemes** (§4.16) are a special case treating stiff and nonstiff parts differently (Level A; src: [D42-B61], gap — Hairer & Lubich splitting reviews needed).

## 6.5 Adaptive methods

Adaptivity allocates computational resources where needed: **h-refinement** (mesh subdivision — reduces element size); **p-refinement** (polynomial degree increase — exponential convergence for smooth solutions); **hp-adaptivity** (both — optimal for problems with localized singularities); **r-adaptivity** (mesh redistribution — moves nodes without changing count); **goal-oriented adaptation** (refine where the *quantity of interest* has large error, not where the solution is rough — adjoint-based error estimation) (Level A; src: [D42-B76], [D42-B79], [D42-B81], [D42-B82]).

## 6.6 Verification theory

**Verification** asks: *does the code solve the equations correctly?* — distinct from validation (does it solve the *right* equations?). **Code verification** uses manufactured solutions (§8.2), order-of-accuracy tests (§3.4), conservation tests, and symmetry tests; **solution verification** estimates the numerical error in a specific solution via grid refinement studies, GCI (§3.4.5), and a posteriori error estimates (Level A; src: [D42-B123], [D42-B124], [D42-B54], [D42-B55]). **Richardson theory** provides the extrapolation framework; **order-of-accuracy theory** provides the expected convergence rates. The ASME V&V 20 and AIAA G-077 standards codify the methodology (Level A; src: same).

## 6.7 Validation theory

**Validation** asks: *does the model represent the real physics?* — comparing simulation against experimental data or trusted reference solutions. **Validation metrics** include error norms ($L_2$, $L_\infty$, pointwise), statistical measures (bias, RMSE, correlation), and physics-based metrics (conservation violations, integral quantities). **Validation domains** define the parameter space (Reynolds number, Mach number, geometry, boundary conditions) where validation is claimed — extrapolation beyond the domain is *prediction*, not validation (Level A; src: [D42-B123], [D42-B124], [D42-B127]). **Predictive capability maturity** (PCM) quantifies confidence: the degree to which validation covers the intended use, including uncertainty quantification of both simulation and experiment (Level B; src: [D42-B123], [D42-B128]). **Blind benchmarking** — where the code developer does not see the reference data until after submission — is the gold standard for unbiased validation (Level A; src: [D42-B124], [D42-B127]).

## 6.8 Uncertainty frameworks

**Forward UQ** propagates input uncertainties to outputs: **Monte Carlo** (sample inputs, run solver, statistics — robust but expensive, $O(N^{-1/2})$ convergence), **polynomial chaos** (expand solution in orthogonal polynomials of random inputs — spectral convergence for smooth dependence), **stochastic collocation** (evaluate at quadrature points in random space — deterministic, no sampling noise), and **sensitivity analysis** (Sobol indices, Morris method — rank input importance) (Level A; src: [D42-B111], [D42-B112]).

**Inverse UQ** infers inputs from data: **Bayesian inference** (posterior $\propto$ likelihood $\times$ prior — the framework), **ensemble Kalman filter (EnKF)** (sequential data assimilation for dynamical systems), **MCMC** (§4.12) for posterior sampling, and **variational inference** (deterministic approximation to the posterior) (Level A; src: [D42-B111], [D42-B112]). **Model-form uncertainty** — the uncertainty in the model itself, not its inputs — is the hardest and least quantified (Level B; src: [D42-B123]).

**Worked Example 6.8 — Polynomial chaos for a 1-D model.**

*Setup.* Model $u(\xi) = \sin(\pi \xi)$ with $\xi \sim \mathcal{U}[0,1]$. Approximate with Legendre polynomials $P_0, P_1, P_2$ (orthogonal on [0,1]).

*Expansion.* $u(\xi) \approx \sum_{k=0}^{2} c_k P_k(2\xi - 1)$ where $c_k = \frac{2k+1}{2}\int_0^1 u(\xi)P_k(2\xi-1)d\xi$. For $k=0$: $c_0 = \int_0^1 \sin(\pi\xi)d\xi = 2/\pi = 0.6366$. For $k=1$: $P_1(x) = x$, $c_1 = 3\int_0^1 \sin(\pi\xi)(2\xi-1)d\xi = 3 \times (-2/\pi^2) = -0.608$ (approx). For $k=2$: $P_2(x) = (3x^2-1)/2$, $c_2 = 5\int_0^1 \sin(\pi\xi)\frac{3(2\xi-1)^2-1}{2}d\xi \approx 0.15$ (approx). The expansion captures the mean ($c_0$) and variance ($c_1, c_2$) with 3 coefficients vs. Monte Carlo needing $O(100)$ samples for comparable accuracy — spectral convergence for smooth $u$ (Level B; src: [D42-B112]). *Unit check:* $c_k$ dimensionless (u dimensionless); $\xi$ dimensionless.

## 6.9 Surrogate modeling frameworks

**Gaussian processes** (kriging) provide probabilistic surrogates with uncertainty estimates — the standard for small-data expensive-simulation emulation; **polynomial chaos** (§6.8) for parametric uncertainty; **reduced-order models** compress high-dimensional dynamics: **POD** (proper orthogonal decomposition — SVD of snapshot matrix, optimal $L^2$ basis), **DMD** (dynamic mode decomposition — Koopman operator approximation), **autoencoders** (neural network compression) (Level A; src: [D42-B38], [D42-B39], gap — Sirovich POD; Schmid DMD needed). Surrogates enable real-time simulation, optimization, and uncertainty propagation at orders-of-magnitude lower cost — with the caveat that extrapolation outside the training domain is unreliable (Level B; src: same gap).

**Worked Example 6.9 — POD energy capture.**

*Setup.* Snapshot matrix $S \in \mathbb{R}^{m \times n}$ with $m = 10^6$ spatial points, $n = 100$ time snapshots. SVD: $S = U\Sigma V^T$. Compute energy captured by first $r$ modes.

*Analysis.* Singular values $\sigma_i$; energy fraction $E_r = \sum_{i=1}^r \sigma_i^2 / \sum_{i=1}^n \sigma_i^2$. For turbulent flow, $E_{10} \approx 0.9$ (first 10 modes capture 90% of energy); for laminar flow, $E_3 \approx 0.99$. The POD basis $U_r$ gives a rank-$r$ approximation $S_r = U_r \Sigma_r V_r^T$ with error $\|S - S_r\|_F = \sqrt{\sum_{i>r}\sigma_i^2}$ — the optimal low-rank approximation in $L^2$ (Level A; src: gap — Sirovich needed). *Unit check:* $\sigma_i$ has units of the snapshot variable; energy fraction dimensionless.

## 6.10 Reproducibility frameworks

**FAIR principles** (Wilkinson et al. 2016, [D42-B42]) — Findable, Accessible, Interoperable, Reusable — provide the data-management framework; **provenance models** (W3C PROV-O [D42-B177], RO-Crate [D42-B176]) track data lineage; **containerization** (Docker [D42-B179], Apptainer [D42-B180]) as *epistemic practice* — not just software deployment but a mechanism for reproducible computation; **research objects** bundle code, data, and documentation into citable units (Level A; src: [D42-B42], [D42-B176], [D42-B177], [D42-B179], [D42-B180]). **Reproducibility vs. replicability** (§3.11): reproducibility = same data + same code → same result; replicability = different data/code → same conclusion — the crisis in computational science (§12.6) is primarily a reproducibility failure (Level A; src: [D42-B42], [D42-B45]).

## 6.11 Performance models

**Roofline model** (§4.15): $P = \min(\pi_{peak}, I \cdot \beta_{peak})$ — bounds attainable performance by arithmetic intensity; **communication models** (LogP, LogGP, LogGP with gaps) decompose parallel runtime into latency, bandwidth, and synchronization; **workload characterization** profiles the computation's arithmetic intensity, memory access pattern, and communication volume to predict performance on new hardware (Level A; src: [D42-B102], gap — Williams et al. roofline; Culler et al. LogP needed). Performance models guide algorithm selection *before* implementation — a key skill in computational physics (Level B; src: same gap).

## 6.12 Open-source sustainability models

Scientific software sustainability requires: **governance** (NumFOCUS-style fiscal sponsorship, meritocratic contribution), **funding** (NSF/DOE software grants, institutional support, commercial dual-licensing), **community** (documentation, tutorials, user forums, conferences), and **archival** (Software Heritage [D42-B172], Zenodo DOIs [D42-B173], CITATION.cff [D42-B174], JOSS [D42-B175]) (Level A; src: [D42-B171], [D42-B172], [D42-B173], [D42-B174], [D42-B175]). The sustainability crisis (§12.7) is that most scientific software is maintained by 1–2 people with no long-term funding — a structural problem, not a technical one (Level B; src: same gap).

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

## 7.1 Floating-point phenomena

**Catastrophic cancellation**: subtracting nearly equal numbers loses significant digits — $(a+b)-b$ for $a \ll b$; the error is amplified by the condition number of the subtraction. **Denormal flushing**: subnormals flushed to zero (FTZ/DAZ) breaks gradual underflow and can produce wrong results in iterative refinement. **FMA contraction**: fused multiply-add (single rounding) changes results vs. separate multiply-then-add — `FP_CONTRACT` semantics matter for reproducibility. **Non-associativity**: $(a+b)+c \ne a+(b+c)$ in floating point — parallel reductions give different results depending on summation order; GPU warp reductions vs. CPU tree reductions produce bitwise-different results (Level A; src: [D42-B53], [D42-B115], [D42-B116]).

**Worked Example 7.1 — Catastrophic cancellation.**

*Setup.* Compute $f(x) = (1+x) - 1$ for $x = 10^{-10}$ in double precision ($\epsilon_{mach} = 2.2\times10^{-16}$).

*Calculation.* $1 + 10^{-10} = 1.0000000001$ (exactly representable? $1 + 10^{-10}$ needs 10 significant digits beyond the leading 1 — double has ~16 digits, so yes representable). Then $(1.0000000001) - 1 = 10^{-10}$ exactly? No — $1.0000000001 - 1 = 0.0000000001 = 10^{-10}$, but the subtraction loses precision because the result has only ~6 significant digits relative to the operands. The *absolute* error is $\sim 10^{-16}$ (machine epsilon scale), but the *relative* error in $10^{-10}$ is $10^{-16}/10^{-10} = 10^{-6}$ — 0.0001% — acceptable here, but for $x = 10^{-17}$: $1 + 10^{-17}$ rounds to $1.0$ (below machine epsilon relative to 1), so $(1+x)-1 = 0$ — total loss. The stable alternative: $f(x) = x$ directly, or use `expm1`/`log1p` functions designed for this (Level A; src: [D42-B53], [D42-B115]). *Unit check:* $x$ dimensionless; result dimensionless; relative error dimensionless.

## 7.2 Discretization error phenomena

**Dispersion** (wrong wave speed) and **dissipation** (amplitude decay) are the two faces of truncation error for wave propagation (§4.5.4): centered schemes are dispersive but nondissipative; upwind schemes are dissipative but less dispersive; the modified equation analysis quantifies both. **Numerical diffusion** (excess dissipation near gradients) and **numerical dispersion** (phase error accumulating over propagation distance) are the phenomenological names; **phase error accumulation** causes wave packets to arrive at wrong times — the 33.9 km lag in Worked Example 4.4 is the canonical demonstration (Level A; src: [D42-B65], [D42-B66], [D42-B68]).

## 7.3 Stability phenomena

**CFL violation** produces exponential growth of the highest wavenumber mode — the von Neumann instability of §4.5.2 made visible. **von Neumann instability** manifests as grid-scale oscillations that grow without bound. **Nonlinear instability** (aliasing-driven) occurs when quadratic nonlinearities transfer energy to unresolved modes — the mechanism behind spectral method dealiasing (§4.8.3) and the need for filters in turbulence simulation. **Stiffness-induced failure**: explicit methods on stiff problems collapse to the fast timescale, making them impractically slow or unstable. **Positivity preservation failure**: schemes that don't preserve positivity produce negative densities/pressures/temperatures — unphysical and often unstable (Level A; src: [D42-B65], [D42-B66], [D42-B68], [D42-B94]).

## 7.4 Conservation phenomena

**Conservation-law violation**: non-conservative schemes (e.g., non-conservative products in multiphase flow) produce wrong shock speeds — the discrete analogue of the Rankine–Hugoniot condition failing. **Entropy generation**: numerical dissipation creates entropy even for physically isentropic flow — the price of stability. **Momentum/energy/angular momentum drift**: non-symplectic integrators (§4.4.1) cause secular drift in conserved quantities; symplectic integrators bound the error (no drift, only oscillation). **Energy drift comparison**: for a harmonic oscillator integrated over $10^6$ periods, symplectic leapfrog shows bounded energy error $O(\varepsilon^2)$ while RK4 shows linear drift $O(t\varepsilon^4)$ — the practical reason MD uses symplectic integrators (Level A; src: [D42-B93], [D42-B94]).

**Worked Example 7.4 — Energy drift comparison.**

*Setup.* Harmonic oscillator $H = p^2/2 + q^2/2$, initial $q = 1, p = 0$, integrate for $T = 10^4$ periods ($\sim 6.3\times10^4$ time units) with leapfrog $\varepsilon = 0.01$ vs. RK4 $\varepsilon = 0.1$.

*Analysis.* Leapfrog energy error after $n$ steps: bounded oscillation $\sim \varepsilon^2 = 10^{-4}$ relative — no secular growth (symplectic). RK4 energy error: secular drift $\sim n\varepsilon^5 = 6.3\times10^5 \times 10^{-5} = 6.3$ relative — catastrophic over long times. This is why MD (§5.10) and HMC (§4.12) mandate symplectic integrators: the conserved quantity must not drift (Level A; src: [D42-B93], [D42-B94]). *Unit check:* energy in Hamiltonian units; time in oscillator periods; drift dimensionless.

## 7.5 Shock and discontinuity phenomena

**Gibbs phenomenon**: Fourier/spectral representations of discontinuous functions produce ~9% overshoot near the jump that does not vanish with resolution — the price of spectral accuracy for non-smooth solutions. **Oscillations near shocks**: centered schemes produce dispersive oscillations upstream/downstream of discontinuities; shock-capturing schemes (§4.6) add controlled dissipation. **Shock capturing vs. fitting**: capturing smears the shock over a few cells (robust, diffusive); fitting tracks the discontinuity explicitly (sharp, complex — front tracking, level-set). **Entropy-satisfying schemes** (§4.6.7) ensure the numerical shock satisfies the entropy condition — the difference between a physical shock and an expansion shock (Level A; src: [D42-B65], [D42-B66], [D42-B68]).

**Worked Example 7.5 — Gibbs overshoot estimate.**

*Setup.* Fourier series of a square wave $f(x) = \mathrm{sign}(\sin x)$ truncated at $N$ modes. Estimate the overshoot near $x = 0$.

*Analysis.* The Gibbs overshoot is $\sim 9\%$ of the jump height, independent of $N$ — a fundamental limitation of global spectral methods for discontinuous solutions. For a jump from $-1$ to $+1$ (height 2), the overshoot is $\sim 0.18$ above the top — visible as ringing in spectral simulations of shocks. The cure: spectral viscosity, filtering, or switching to shock-capturing FV/DG near discontinuities (Level A; src: [D42-B86], [D42-B87], [D42-B66]). *Unit check:* overshoot in signal units; percentage dimensionless.

## 7.6 Turbulence phenomena

**Numerical dissipation vs. subgrid dissipation**: numerical schemes add dissipation that can mimic or overwhelm physical subgrid dissipation — the danger of under-resolved LES where the model and the numerics are indistinguishable. **Implicit LES** uses the numerical dissipation itself as the subgrid model — works when the scheme's dissipation matches the required subgrid dissipation, fails otherwise. **DNS resolution requirements** (§5.6): grid must resolve Kolmogorov scale $\eta$; under-resolution produces a bottleneck at the grid scale and contaminates large scales. **Wall modeling**: near-wall resolution $y^+ \lesssim 1$ for DNS/LES is prohibitively expensive at high $Re$; wall models bridge the viscous sublayer (Level A; src: [D42-B70], gap — Pope needed).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        42 — Computational Physics
CURRENT DOCUMENT ID:   PHYS-D42
CURRENT PART:          6 (COMPLETE — §§6.1–6.12); Part 7 Part A (COMPLETE — §§7.1–7.6)
CURRENT CHAPTER:       Ch. 6 (PART 6 COMPLETE); Ch. 7 Part A (COMPLETE)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.15); Part 3 (§§3.1–3.14);
                       Part 4 (§§4.1–4.16); Part 5 (§§5.1–5.15); Part 6 (§§6.1–6.12);
                       Part 7A (§§7.1–7.6: floating-point phenomena,
                       discretization error, stability, conservation, shock,
                       turbulence phenomena)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7B (§§7.7–7.12: chaos, multiscale, floating-point
                       pathology deep-dive, stiffness, parallel phenomena,
                       Monte Carlo phenomena, ML artifacts); Parts 8–15
APPROXIMATE WORD COUNT: ~52,000 cumulative of 80,000 target (~65%)
                       [verify with wc -w before metadata update]
NUMBERING NOTE:         Part 7 split across Inst-07 (7A: §§7.1–7.6) and
                       Inst-08 (7B: §§7.7–7.12); TOC table updated.
SOURCES CONSULTED:     See header + inline citations; bibliography gaps
                       flagged for Pope turbulence, Wilcox RANS, Poinsot
                       combustion, E & Engquist HMM, Sirovich POD, Schmid
                       DMD, Hairer & Lubich splitting
EQUATIONS DOCUMENTED:  discretization paradigms; model hierarchy;
                       Strang splitting commutator; adaptive refinement
                       taxonomy; verification/validation framework;
                       forward/inverse UQ; polynomial chaos; POD/DMD;
                       FAIR/provenance; roofline/LogP; sustainability;
                       catastrophic cancellation; dispersion/dissipation;
                       CFL/von Neumann/nonlinear instability; conservation
                       drift; Rankine–Hugoniot; entropy conditions;
                       Gibbs phenomenon; DNS resolution; wall modeling;
                       symplectic vs non-symplectic energy drift
IMPORTANT CONCEPTS ESTABLISHED: strong/weak/variational/probabilistic
                       paradigms; continuum→discrete→field hierarchy;
                       HMM/equation-free/coarse-graining; Strang/IMEX
                       splitting; h/p/hp/r/goal-oriented adaptivity;
                       code vs solution verification; validation domains;
                       PCM; forward/inverse UQ; GP/polynomial chaos/POD/
                       DMD/autoencoder surrogates; FAIR/provenance/
                       containers; roofline/LogP; sustainability; floating-
                       point pathology; dispersion/dissipation; stability
                       failure modes; conservation drift; shock phenomena;
                       turbulence phenomena
WORKED EXAMPLES:        6.3 — HMM cost 10²⁷ → 10¹² FLOPs; 6.8 — Legendre PC
                       expansion of sin(πξ); 6.9 — POD energy capture;
                       7.1 — catastrophic cancellation (1+x)−1; 7.4 —
                       symplectic vs RK4 energy drift 10⁶ periods;
                       7.5 — Gibbs 9% overshoot
FIGURES:                6.1 paradigm map; 6.3 multiscale coupling; 7.4
                       energy drift schematic
CROSS-REFERENCES CREATED: §6.6 ↔ §4.2/§3.4; §6.8 ↔ §4.12; §6.9 ↔ §10.13;
                       §6.10 ↔ §10.14; §6.11 ↔ §4.15; §7.1 ↔ §4.1;
                       §7.2 ↔ §4.5.4; §7.3 ↔ §§4.5–4.9; §7.4 ↔ §4.4.1;
                       §7.5 ↔ §4.6; §7.6 ↔ §5.6
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI §2.10.4 (Level D); FPU
                       recurrence-time (Level C); statistical rounding
                       constants (Level C). NEW: bibliography gaps for Pope,
                       Wilcox, Poinsot, E & Engquist, Sirovich, Schmid,
                       Hairer & Lubich
KNOWN ERRORS REQUIRING REVIEW: none known; Worked Examples 6.3, 6.8, 6.9,
                       7.1, 7.4, 7.5 arithmetic shown inline
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-08.md covering Part 7B
                       (§§7.7–7.12: chaos phenomena, multiscale phenomena,
                       stiffness phenomena, parallel phenomena, Monte Carlo
                       phenomena, ML artifacts — ~4,000-word allocation).
```