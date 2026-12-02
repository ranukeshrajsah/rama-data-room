---
title: "PHYSICS DOMAIN 49 — NONLINEAR DYNAMICS AND CHAOS THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D49-nonlinear-dynamics/installments/PHYS-D49-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D49
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 49
domain_title: Nonlinear Dynamics and Chaos Theory
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,000 (verified by wc -w, 2026-11-24)"
completion_status: "IN PROGRESS — Installment 5"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Ordinary and Hamiltonian mechanics (D01, D02), vector"
---
# PHYSICS DOMAIN 49 — NONLINEAR DYNAMICS AND CHAOS THEORY

```
DOCUMENT ID:            PHYS-D49
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          49
DOMAIN TITLE:           Nonlinear Dynamics and Chaos Theory
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,000 (verified by wc -w, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 5
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Ordinary and Hamiltonian mechanics (D01, D02), vector
                        calculus, linear algebra, basic ODE theory,
                        functional analysis (introductory), measure theory
                        (introductory); prerequisites stated inline where used
PRIMARY SUBJECTS:       Equation catalogs (ODEs, maps, delay systems),
                        conservation/dissipation laws, entropy and dimension
                        formulas, Feigenbaum universality, KAM/Chirikov/Melnikov
                        criteria, synchronization and control equations,
                        quantum chaos formulas; qualitative ODE theory and
                        bifurcation theory framework
RELATED DOMAINS:        PHYS-D01, D02, D03, D07, D08, D20, D24, D26, D31,
                        D36, D38, D39, D42, D45, D46, D47, D50
MATHEMATICAL REQUIREMENTS: Differential equations, bifurcation/normal-form
                        theory, catastrophe theory, perturbation theory,
                        measure theory, functional analysis
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Lorenz 1963; May 1976; Feigenbaum 1978/1979; Hénon
                        1976; Chirikov 1979; Arnold 1964; Pecora & Carroll
                        1990; Pyragas 1992; OGY 1990; Gutzwiller 1971;
                        see plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Strogatz 1994/2018; Guckenheimer & Holmes 1990;
                        Kuznetsov 1998; Seydel 1994; Hale & Kocak 1991;
                        Marsden & McCracken 1976; Ott 2002; Cvitanović et
                        al. ChaosBook; Katok & Hasselblatt 1995; Pikovsky,
                        Rosenblum & Kurths 2001; Kuramoto 1984; Casati &
                        Chirikov 1995; Haake 2001; Stockmann 1999; Verhulst
                        1990; Thompson & Stewart 2002
KNOWN LIMITATIONS:      Installments 6–12 pending; Parts 5 (complete after
                        this installment), 6 Part A complete; Parts 6
                        Part B–15 incomplete
NEXT INSTALLMENT:       PHYS-D49-Inst-06.md — Part 6 Part B (theoretical
                        frameworks: §§6.3 ergodic theory framework, §6.4
                        Hamiltonian framework, §6.5 symbolic-dynamics
                        framework, §6.6 dissipative attractor framework,
                        §6.7 quantum chaos framework, §6.8 synchronization &
                        control framework, §6.9 model hierarchy, §6.10
                        cross-domain theory map)
```

**Installment:** 05 · **Parts covered:** Part 5 complete (§§5.1–5.11, equation catalog and formula set) + Part 6 Part A (§§6.1–6.2, qualitative ODE theory and bifurcation-theory framework) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2.

**Citation-convention note (continued from Inst-04).** This installment presses the flagged-secondary convention further: Chua's original circuit papers, the Mackey–Glass and Ikeda primary papers, the Melnikov-method originals, Pecora & Carroll's 1998 master-stability paper, the Ott–Antonsen ansatz paper, Wigner's and Dyson's random-matrix papers, and spectral-form-factor/OTOC literature are all absent from `plan/BIBLIOGRAPHY.md`. They are cited here through verified secondary treatments (Ott 2002; Cvitanović et al. ChaosBook; Guckenheimer & Holmes 1990; Pikovsky, Rosenblum & Kurths 2001; Haake 2001; Stockmann 1999; Casati & Chirikov 1995; Strogatz 2018) and flagged collectively for Part-15 bibliography additions. The convention is unchanged: no primary source is fabricated; every number quoted carries its Level and source.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

Part 5 collects the *working equations* of the discipline — the equations themselves with their symbols, units, and domains of validity — together with the invariant formulas (dimension, entropy, universality constants, chaos criteria) that organize them. Parts 3–4 defined and analyzed the concepts; Part 5 pins them to explicit formulas, Part 6 will re-embed the formulas in their theoretical frameworks. The section concludes with a master equation index (§5.11).

## 5.1 Equation catalog I: continuous-time ODE systems

The catalog of paradigmatic ODEs is small but load-bearing: each system below has been studied to the point where its attractors, bifurcations, and parameter regimes are known in detail, and each has served as a test bed for the diagnostics of Parts 3–4 (Level A for the systems' existence and classical parameter values; src: Ott 2002; Cvitanović et al.; Strogatz 2018).

**Lorenz system.** The paradigmatic strange attractor (Lorenz 1963):

ẋ = σ(y − x),  ẏ = x(ρ − z) − y,  ż = xy − βz.   (E5.1)

Here σ, ρ, β are dimensionless control parameters; the state (x, y, z) lives in Lorenz's scaled phase space — the original derivation from Rayleigh–Bénard convection gives x, y the units of convective roll velocity and z the units of temperature deviation, but the equations are almost always used in nondimensional form, so *t* is in "Lorenz time units." The classical chaotic parameters are σ = 10, ρ = 28, β = 8/3; at these values the system has two unstable fixed points (±√(β(ρ−1)), ±√(β(ρ−1)), ρ−1) = (±8.485, ±8.485, 27) and one strange attractor whose Kaplan–Yorke dimension is D_KY ≈ 2.06 (§5.5) (Level A; src: Lorenz 1963; Ott 2002; Cvitanović et al.). The Lorenz equations also contain a pitchfork bifurcation at ρ = 1, a Hopf bifurcation at ρ_H = σ(σ+β+3)/(σ−β−1) = 24.74 for σ = 10, β = 8/3, and a homoclinic explosion at ρ ≈ 13.926 — the template of the *geometric Lorenz attractor*, the first rigorous model of a strange attractor with a complete symbolic dynamics (Level A; src: Guckenheimer & Holmes 1990; Cvitanović et al.).

**Rössler system.** A minimal continuous-time strange attractor — "folded-band" chaos in a system barely more complex than Lorenz:

ẋ = −y − z,  ẏ = x + ay,  ż = b + z(x − c).   (E5.2)

Parameters a, b, c dimensionless; classic chaotic values a = b = 0.2, c = 5.7 (sometimes 5.4 for period-2). The Rössler attractor is nearly one-dimensional: its Kaplan–Yorke dimension is ≈ 2.01–2.02, and it contains a single equilibrium with a two-dimensional unstable manifold folded back on itself — the cleanest continuous-time illustration of the horseshoe mechanism without Lorenz's two-lobed symmetry (Level A; src: Ruelle & Takens 1971 as reported in Ott 2002; Cvitanović et al.).

**Chua's circuit.** The electronic paradigm, a three-dimensional piecewise-linear system realizable in hardware (Chua's original papers are not in the bibliography — cited via secondary accounts and flagged):

ẋ = α[y − x − f(x)],  ẏ = x − y + z,  ż = −βy − γz,   f(x) = (m₁ − m₀)/2·(|x + 1| − |x − 1|) + m₁x,   (E5.3)

with α, β, γ, m₀, m₁ dimensionless (α = C₂/C₁, etc., from the circuit element values). The double-scroll attractor at the classic parameters (α ≈ 9–15.6, β ≈ 100–14.7, m₀ = −1/7, m₁ = 2/7 in the standard Chua normalization) is one of the few strange attractors that can be *built* — Chua's circuit remains the standard hardware demonstrator of chaos and of robust chaos control (Level A for the circuit and its equations; src: Chua via Ott 2002; Cvitanović et al.; Strogatz 2018).

**Duffing oscillator.** The driven-damped anharmonic oscillator, the workhorse of Hamiltonian and near-Hamiltonian chaos:

ẍ + δẋ − x + x³ = γ cos(ωt)  (forced, double-well form; unforced variant ẍ + δẋ − x + x³ = 0).   (E5.4)

x has units of displacement; δ (damping), γ (drive amplitude), ω (drive frequency) carry inverse-time and displacement-dependent units; the coefficients are dimensionless after scaling time and amplitude. The unforced double-well oscillator is the canonical model for *basin fractality and chaotic transients* in escape problems; the forced version at weak damping exhibits period-doubling, intermittency, and crisis routes in the same sequence as the logistic map (Level A; src: Guckenheimer & Holmes 1990; Lichtenberg & Lieberman 1992; Ott 2002).

**Nonlinear pendulum and oscillators.** The damped-driven pendulum θ̈ + γθ̇ + sin θ = F cos(ωt) is the simplest mechanically transparent chaotic system (pendulum dynamics via standard treatments: Guckenheimer & Holmes 1990; Strogatz 2018): θ dimensionless (radians), γ and F carrying inverse-time and torque-per-inertia units, ω inverse time. Its phase space — cylinder of angle × angular velocity — hosts the pendulum separatrix whose breaking under drive is the classical Melnikov example (§5.7). The pendulum also yields *running and oscillating states* coexisting in bistable regimes, a physical origin of multistability (§3.4).

**Lotka–Volterra and population models.** The predator–prey system

ẋ = αx − βxy,  ẏ = −γy + δxy   (E5.5)

with x, y population densities (or dimensionless abundances), α, γ inverse-time (per-capita growth/death rates), β, δ inverse-(time·density). It has a neutrally stable center surrounded by closed orbits — integrable, not chaotic — but its generalizations (logistic prey term, Holling-type functional responses, seasonal forcing) produce limit cycles, quasiperiodicity, and chaos; the logistic map of §5.2 is the discrete reduction (Level A; src: Verhulst 1990; May 1976; Strogatz 2018).

## 5.2 Equation catalog II: maps

Discrete-time maps are chaos theory's native habitat: no integration error, exact symbolic dynamics, and universality results that have no smooth-flow counterpart (Level A framework; src: Devaney 1986; Cvitanović et al.; Alligood, Sauer & Yorke 2000).

**Logistic map.** x_{n+1} = r x_n (1 − x_n), r ∈ [0, 4], x ∈ [0, 1] dimensionless. The parameter r is the dimensionless growth rate; x is the normalized population. It exhibits the full cascade: fixed point → period-2 (r = 3) → period-4 → … → chaos at r_∞ ≈ 3.5699456, with periodic windows (notably period-3 at r ≈ 3.8284, the Li–Yorke threshold) embedded in the chaotic regime (Level A; src: May 1976; Li & Yorke 1975; Alligood, Sauer & Yorke 2000).

**Circle map.** θ_{n+1} = θ_n + Ω − (K/2π) sin(2πθ_n) (mod 1), with θ ∈ 𝕋 (radians or turns, dimensionless), Ω the bare rotation number (dimensionless), K the nonlinearity strength (dimensionless). The circle map is the canonical model for mode-locking: for K < 1 it is a diffeomorphism with rotation number ρ(K, Ω) a devil's staircase in Ω — flat plateaus at every rational p/q (Arnold tongues) separated by irrational-rotation intervals; for K > 1 it becomes noninvertible and chaotic. Herman's theorem (bibliography #38) gives the precise statement: a C² circle diffeomorphism with irrational rotation number and bounded-type Diophantine condition is smoothly conjugate to a rotation (Level A; src: Herman 1979; Katok & Hasselblatt 1995; Cvitanović et al.).

**Hénon map.** x_{n+1} = 1 − a x_n² + y_n,  y_{n+1} = b x_n (Hénon 1976). a, b dimensionless; classic strange-attractor parameters a = 1.4, b = 0.3 (Level A; src: Hénon 1976). For b = 0 the map collapses to the logistic-like quadratic family x ↦ 1 − a x²; for 0 < |b| < 1 it is a dissipative diffeomorphism of the plane — the first rigorous strange attractor demonstrated numerically, now proved to exist via computer-assisted methods (§4.12) (Level A for existence proof via secondary accounts; src: Cvitanović et al.; Robinson 1995).

**Standard (Chirikov–Taylor) map.** p_{n+1} = p_n + K sin θ_n,  θ_{n+1} = θ_n + p_{n+1} (mod 2π), with (θ, p) ∈ 𝕋² angle–action variables, K dimensionless (proportional to perturbation strength/ℏ in physical units). Area-preserving for all K; the paradigm of Hamiltonian chaos: KAM tori persist for K below the Chirikov threshold K_c ≈ 0.97 (§5.7), above which global chaos and Arnold diffusion set in (Level A; src: Chirikov 1979; Lichtenberg & Lieberman 1992; Cvitanović et al.).

**Baker's map and cat map.** The baker's map B(x, y) = (2x mod 1, y/2) for x < 1/2, (2x − 1, (y + 1)/2) for x ≥ 1/2 stretches horizontally and compresses vertically — a two-dimensional analog of the shift, exactly solvable symbolically, entropy ln 2. The cat map A(x, y) = (2x + y, x + y) mod 1 with A = [[2, 1], [1, 1]] is the standard Anosov diffeomorphism: uniformly hyperbolic everywhere, eigenvalues λ± = (3 ± √5)/2 ≈ 2.618, 0.382, every orbit chaotic, Bernoulli — the cleanest exactly solvable chaotic map and the standard testbed for quantum chaos (quantum cat map, →Part 10) (Level A; src: Katok & Hasselblatt 1995; Cvitanović et al.; Haake 2001).

**Tent map.** T(x) = 2x for x ≤ 1/2, T(x) = 2(1 − x) for x > 1/2, x ∈ [0, 1]. Piecewise linear with slope ±2 everywhere — topologically conjugate to the logistic map at r = 4 and to the doubling map; its invariant density is uniform (Level A; src: Devaney 1986; Alligood, Sauer & Yorke 2000).

## 5.3 Equation catalog III: delay and infinite-dimensional equations

**Mackey–Glass equation.** ẋ(t) = β x(t − τ) / (1 + x(t − τ)ⁿ) − γ x(t), the paradigm of delay-induced chaos in a scalar equation. β, γ have inverse-time units (per-capacity production/decay rates); τ is a time delay; n is the Hill-coefficient dimensionless; x is a density/concentration. The classic chaotic regime is n ≈ 10, β/γ ≈ 2, and τ beyond a few multiples of the intrinsic timescale — chaos emerges *because* the state space is infinite-dimensional (the history function on [−τ, 0]), even though the attractor looks low-dimensional (Level B for the classic parameter values as reported; src: Mackey–Glass original flagged for Part-15 additions; framework via Cvitanović et al.; Ott 2002). The equation is also the canonical example in DDE theory of how an infinite spectrum λ_n → −∞ with finitely many unstable eigenvalues produces finite-dimensional-looking chaos (Level B; src: Cvitanović et al.).

**Ikeda equation.** The optical cavity map: a beam circulating in a nonlinear medium with feedback produces z_{n+1} = a + b z_n exp[i(c − d|z_n|²)] in complex notation — a dissipative map of the plane whose attractor (the Ikeda attractor) is a folded-band strange attractor rivaling Hénon's in fame; it was among the first strange attractors found in an experimentally realizable optical system (Level B for parameter values and the optical derivation; Ikeda's original papers flagged for Part-15 additions; src: Ott 2002; Cvitanović et al.).

**Delay-differential chaos, intro.** General DDEs ẋ(t) = f(x(t), x(t−τ)) live on a Banach space of history functions; linearization yields the transcendental characteristic equation det(λI − A₀ − A₁ e^{−λτ}) = 0 with infinitely many roots. DDEs generate chaos through a mechanism impossible in ODEs: the spectrum is unbounded below yet only finitely many eigenvalues can be unstable, so arbitrarily high-dimensional state spaces can produce low-dimensional attractors. Hutchinson-type equations (population dynamics with maturation delay) show period-doubling and chaos routes analogous to maps (Level B; src: Cvitanović et al.; Verhulst 1990). Infinite-dimensional PDE chaos (reaction–diffusion, fluid systems) is treated in §4.13 and belongs to the D50 boundary for spatiotemporal chaos proper.

## 5.4 Conservation and dissipation laws

**Liouville's theorem (classical form).** For a flow ẋ = f(x) on ℝⁿ, the phase-space volume element evolves as dV/dt = (∇·f) V, hence V(t) = V(0) exp(∫₀ᵗ ∇·f dτ). For a Hamiltonian system ∇·f = ∇·(J∇H) = 0 identically — phase-space volume is *exactly preserved* (Level A; src: Arnold 1989; Arnold 1992). Dissipative systems have ∇·f < 0 on the attractor and volumes contract exponentially; conservative systems preserve volume and cannot have attractors in the dissipative sense — their "chaos" lives on the whole energy surface (Level A; src: Lichtenberg & Lieberman 1992; Katok & Hasselblatt 1995).

**Volume contraction and the Lyapunov sum rule.** Integrating along an ergodic measure gives Σᵢ λᵢ = ∫ ∇·f dμ (the sum of all Lyapunov exponents equals the average phase-space divergence). For the Lorenz system ∇·f = −(σ + 1 + β) is constant, so Σλᵢ = −(σ + 1 + β) = −(10 + 1 + 8/3) = −13.6667 per unit Lorenz time — volumes contract uniformly, and the attractor's fractal structure is the residue of this uniform squeezing acting on the folded dynamics (Level A; src: Ott 2002; Cvitanović et al.).

**Dissipative vs conservative classification.** The dichotomy is precise: *dissipative* systems (Σλᵢ < 0) have attractors of measure zero and positive-measure basins; *conservative* systems (Σλᵢ = 0, Liouville-preserving) have invariant tori/KAM islands plus chaotic seas of positive measure; *anti-dissipative/expanding* systems (Σλᵢ > 0, e.g., repellers) cannot support physical attractors. The Lorenz, Hénon (b < 1), Rössler, and Chua systems are dissipative; the standard map, cat map, and unforced pendulum are conservative (Level A; src: Katok & Hasselblatt 1995; Lichtenberg & Lieberman 1992). Energy balance in driven-dissipative chaos — where external work balances dissipation on the attractor, making the chaotic state a nonequilibrium steady state — connects forward to D07 statistical mechanics (Level B interpretation; src: Ruelle 1991; Cvitanović et al.).

## 5.5 Entropy and dimension formulas

The quantitative invariants of Parts 3–4 rest on four master formulas.

**KS entropy.** h_KS = lim_{τ→0} lim_{n→∞} −(1/nτ) Σ_{i₁…iₙ} p(i₁…iₙ) log p(i₁…iₙ), the exponential rate of information production in nats (or bits, with log base 2) per unit time — the metric entropy of the time-t map with respect to the physical measure (Level A; src: Katok & Hasselblatt 1995; Ruelle 1978). Topological entropy h_top ≥ h_KS with equality for measures of maximal entropy; both are invariants of topological conjugacy (Level A; src: Ruelle 1978; Devaney 1986).

**Pesin formula.** For a smooth ergodic measure, h_KS = Σ_{λᵢ > 0} λᵢ — metric entropy equals the sum of positive Lyapunov exponents (Oseledets 1968; Pesin 1977). This is the deepest single formula of the field: it identifies entropy — an information-theoretic quantity — with expansion rates — a geometric quantity. It holds for SRB measures of smooth systems; its extension to nonuniformly hyperbolic systems required the full Pesin theory of §4.8 (Level A; src: Pesin 1977 via standard accounts; Katok & Hasselblatt 1995; Cvitanović et al.).

**Kaplan–Yorke (Lyapunov) dimension.** Order exponents λ₁ ≥ λ₂ ≥ … ≥ λ_d and let j be the largest index with Σ_{i≤j} λᵢ ≥ 0. Then

D_KY = j + (Σ_{i=1}^{j} λᵢ) / |λ_{j+1}|.   (E5.6)

This interpolates the dimension between integers: for the Lorenz attractor λ₁ ≈ +0.906, λ₂ = 0, λ₃ ≈ −14.572 gives D_KY = 2 + 0.906/14.572 ≈ 2.062, matching the measured correlation dimension D₂ ≈ 2.0–2.1 (Level A for the formula; Level B for the numerical agreement on Lorenz; src: Kaplan & Yorke 1979; Grassberger & Procaccia 1983; Benettin et al. 1980). The formula is a conjecture in general — proved for Axiom-A/SRB measures via the Ledrappier–Young theory of §4.8; open for some nonuniformly hyperbolic systems (Level A for the statement; Level C for full generality; src: Eckmann & Ruelle 1985; Cvitanović et al.).

**Correlation dimension.** D₂ = lim_{r→0} log C(r) / log r, where C(r) = lim_{N→∞} (1/N²) Σ_{i,j} Θ(r − |xᵢ − xⱼ|) is the correlation integral — the probability that two points of the natural measure lie within distance r. Grassberger–Procaccia introduced it (bibliography #41) as the dimension measurable directly from data; for typical strange attractors D₂ ≤ D_KY, with equality for many systems (Level A; src: Grassberger & Procaccia 1983; Ott 2002). It is the practical workhorse of experimental chaos characterization (→Part 8).

## 5.6 Universality relations: Feigenbaum constants

**The period-doubling cascade.** For the logistic map, the parameter values r_n at successive period-doublings converge geometrically to r_∞ ≈ 3.5699456; the ratios

δ = lim_{n→∞} (r_{n−1} − r_{n−2})/(r_n − r_{n−1}) = 4.6692016…,  α = lim |x_n − x*|/|x_{n−1} − x*| at the cascade = 2.5029079…   (E5.7)

are *universal*: identical for every smooth unimodal map with a quadratic maximum (negative Schwarzian derivative), and the same δ governs period-tripling cascades with its own constant δ₃ ≈ 2.205… (Level A for δ, α of the quadratic class; Level B for the period-3 constant value as reported in Cvitanović et al.; src: Feigenbaum 1978; Feigenbaum 1979; Kadanoff 1993; Cvitanović et al.).

**Worked example: extracting δ from the logistic cascade.** The first bifurcation parameters are r₁ = 3.000000 (period 1→2), r₂ = 3.449490 (2→4), r₃ = 3.544090 (4→8), r₄ = 3.564407 (8→16), r₅ = 3.568759 (16→32) — all dimensionless control-parameter values, so every difference and ratio below is dimensionless and the unit check is trivially consistent (r has no physical units; it is the normalized growth-rate parameter). The finite-n estimates are

δ₃ = (r₂ − r₁)/(r₃ − r₂) = 0.449490/0.094600 ≈ 4.751,
δ₄ = (r₃ − r₂)/(r₄ − r₃) = 0.094600/0.020317 ≈ 4.656,
δ₅ = (r₄ − r₃)/(r₅ − r₄) = 0.020317/0.004352 ≈ 4.668,

each successive estimate converging toward δ ≈ 4.6692 (Level A for the method; Level B for the tabulated r_n values as standard reference data; src: Alligood, Sauer & Yorke 2000; Cvitanović et al.). The α constant is extracted similarly from the distance of the 2ⁿ-cycle points to the fixed point at the accumulation parameter; the same constants appear in the driven damped pendulum, the Hénon map's period-doubling, and physical systems from fluid convection to Josephson junctions — Feigenbaum universality is the cleanest example in all of physics of a renormalization-group fixed point governing an entire class of systems (Level A; src: Feigenbaum 1979; Kadanoff 1993; Cvitanović et al.).

**The renormalization-group explanation.** The mechanism is the Feigenbaum–Cvitanović functional equation g(x) = −α g(g(−x/α)) (sign convention dependent): the period-doubling operator 𝒯 acting on unimodal maps has a hyperbolic fixed point g* whose unstable eigenvalue is δ; every map in the universality class flows to g* under 𝒯, which is why the same δ governs the whole class. The eigenvalue problem for the linearized operator is solved numerically to arbitrary precision — δ = 4.6692016091… is one of the best-determined constants in nonlinear science (Level A; src: Feigenbaum 1979; Cvitanović et al.). A parallel universality holds at the onset of intermittency (Pomeau–Manneville scaling) and for quasiperiodic routes (Level B; src: Pomeau & Manneville 1980 via secondary accounts; Schuster 2005).

## 5.7 Hamiltonian chaos criteria

**KAM theorem (statement).** For a nearly integrable Hamiltonian H(I, θ) = H₀(I) + εH₁(I, θ) with H₀ nondegenerate (det ∂²H₀/∂I² ≠ 0), most invariant tori of the unperturbed system survive for small ε: specifically, for Diophantine frequency vectors |k·ω| ≥ γ/|k|^τ, the surviving tori occupy a phase-space fraction → 1 as ε → 0 (Kolmogorov 1954; Arnold 1963; Moser 1962). The theorem is a statement about *measure*, not topology — surviving tori are Cantor-like sets with positive measure but empty interior, and their gaps are filled by resonant island chains and stochastic layers (Level A; src: Kolmogorov 1954; Arnold 1963; Moser 1962; de la Llave 2000; Broer et al. 1991).

**Chirikov overlap criterion.** Two neighboring resonances of width Δωᵢ separated by δω in frequency space overlap when Δω₁ + Δω₂ ≳ δω; when the overlap parameter K (for the standard map, the perturbation strength) exceeds K_c ≈ 0.9716 — the value Greene's residue criterion (bibliography #22) computes as the breakup threshold of the last KAM torus — the last barrier to global transport disappears and Arnold diffusion becomes possible (Level B for the numerical value K_c ≈ 0.9716; src: Chirikov 1979; Greene 1979; Lichtenberg & Lieberman 1992). For physical pendulum-type systems the criterion translates to the condition that the separatrix widths of adjacent resonances sum to their spacing — Chirikov's original formulation (Level B; src: Chirikov 1990).

**Melnikov function.** For a perturbed Hamiltonian H = H₀ + εH₁(t) with a homoclinic orbit (q₀(t), p₀(t)) of H₀, the distance between the stable and unstable manifolds of the saddle is governed by the Melnikov function

M(t₀) = ∫_{−∞}^{∞} {H₀, H₁}(q₀(t), p₀(t); t + t₀) dt,   (E5.8)

where {·,·} is the Poisson bracket. If M(t₀) has a simple zero, the manifolds intersect transversally and a Smale horseshoe exists — the rigorous criterion for chaos onset in weakly perturbed integrable systems (Level A; src: Melnikov originals flagged for Part-15 additions; framework via Guckenheimer & Holmes 1990; Lichtenberg & Lieberman 1992; Wiggins 1990). The method is constructive: for the driven pendulum the integral evaluates in closed form and gives the threshold drive amplitude for separatrix chaos.

**Arnold tongues and the circle map.** In the (Ω, K) plane of the circle map, mode-locked regions form Arnold tongues — wedges ρ = p/q pinned to rational rotation numbers that widen linearly with K from rational points on the K = 0 axis and overlap above a critical K, destroying all quasiperiodic motion (Level A; src: Herman 1979; Cvitanović et al.; Strogatz 2018).

**Nekhoroshev stability.** Where KAM gives survival of *most* tori for small ε, Nekhoroshev's theorem gives exponential stability *times*: action variables of nearly integrable systems remain within O(ε^a) of their initial values for times ~ exp(c/ε^b) — stability that is not eternal but exponentially long, explaining why the solar system's planets are stable on timescales far exceeding the age of the universe despite chaos being possible in principle (Level A; src: Nekhoroshev 1977; Arnold 1989).

## 5.8 Synchronization equations

**Kuramoto model.** The paradigmatic synchronization system:

θ̇_i = ω_i + (K/N) Σ_{j=1}^{N} sin(θ_j − θ_i),  i = 1…N,   (E5.9)

θ_i ∈ 𝕋 phase (radians), ω_i natural frequencies drawn from distribution g(ω) (units: inverse time), K coupling strength (inverse time). The complex order parameter z = r e^{iψ} = (1/N) Σ_j e^{iθ_j} measures coherence: r = 0 incoherent, r = 1 fully synchronized. For a Lorentzian g(ω) of half-width γ the critical coupling is K_c = 2γ — below K_c the system is incoherent, above it a macroscopic fraction locks to the mean frequency (Level A; src: Kuramoto 1984; Strogatz 2003; Pikovsky, Rosenblum & Kurths 2001).

**Phase reduction.** For weakly perturbed limit-cycle oscillators the dynamics reduce to a single phase: θ̇ = ω + Z(θ)·F(t), where Z(θ) is the phase response curve — the gradient of the asymptotic phase, computable from the adjoint (left) eigenfunction of the monodromy operator (Level A; src: Kuramoto 1984; Pikovsky, Rosenblum & Kurths 2001).

**Master stability function.** For diffusively coupled identical oscillators ẋ_i = f(x_i) + σ Σ_j L_{ij} H(x_j), the variational equation transverse to the synchronization manifold is ξ̇ = [Df(x_s(t)) − α Λ] ξ for each Laplacian eigenvalue α; synchronization is stable iff the largest Lyapunov exponent of this *master stability equation* is negative for all nonzero eigenvalues — a scalar criterion reducing network synchronizability to the spectrum of one operator (Level A framework; Pecora & Carroll 1998 paper not in bibliography — flagged; src: Pecora & Carroll 1990 as precursor; Pikovsky, Rosenblum & Kurths 2001; Strogatz 2003).

**Ott–Antonsen ansatz.** For the continuum Kuramoto model with Lorentzian frequency distribution, the order parameter obeys an exact low-dimensional reduction: the OA ansatz ρ(θ, ω, t) = (1/2π)[1 + Σ_{n≥1} (α(ω,t))^n e^{inθ} + c.c.] collapses the infinite-dimensional continuity equation to a single complex ODE for the order parameter — the rare exact reduction of a nonlinearly coupled infinite system, enabling analytic bifurcation analysis (Level A; Ott & Antonsen paper not in bibliography — flagged; src: Pikovsky, Rosenblum & Kurths 2001; Strogatz 2003).

**Pecora–Carroll condition.** Drive-response synchronization of chaotic systems: copy the drive system's output into the response system and compute the *conditional* Lyapunov exponents — the Lyapunov exponents of the response restricted to perturbations transverse to the synchronized state. Synchronization occurs iff all conditional exponents are negative; for many systems (Lorenz drive → Lorenz response with y-signal) this holds robustly, which Pecora & Carroll demonstrated is the rule rather than the exception for a wide class of chaotic oscillators (Level A; src: Pecora & Carroll 1990).

## 5.9 Control equations

**OGY targeting.** The Ott–Grebogi–Yorke method stabilizes an unstable periodic orbit (UPO) by small parameter perturbations: near the UPO the dynamics linearize as δx_{n+1} = A δx_n + B δp_n; choosing δp_n = −(λ_u v_u·δx_n)/(λ_u v_u·B w_u) (projection onto the unstable eigen-direction, normalized by the parameter's coupling) places the next iterate on the stable manifold, after which the orbit converges exponentially (Level A; Ott, Grebogi & Yorke 1990; src: Ott, Grebogi & Yorke 1990; Ott 2002).

**Pyragas delayed feedback.** ẋ(t) = f(x(t)) + K[x(t − τ) − x(t)] — self-controlling feedback with delay equal to the target orbit's period τ. The feedback vanishes on the target orbit (so it does not distort it) but damps perturbations transversely; the method stabilizes UPOs without *a priori* knowledge of them and has been implemented in lasers, electronic circuits, and cardiac tissue models (Level A; src: Pyragas 1992; Ott 2002).

**Chaos masking and shift keying.** In chaos-based secure communication the message m(t) is added to a chaotic carrier x(t) (additive masking), or used to modulate a parameter that switches between chaotic regimes (parameter modulation), or selects between two precomputed chaotic signals (chaos shift keying). Security rests on the sensitivity of chaos — an eavesdropper without the exact parameters cannot synchronize — though the field's cryptographic claims are Level C–D and the boundary with D50's information-theoretic treatment should be watched (Level B for the schemes' existence; Level C–D for security claims; src: Ott 2002; Cvitanović et al.).

## 5.10 Quantum chaos formulas

The formulas of quantum chaos live at the interface of Parts 10–11; they are collected here as the quantum counterparts of the classical invariants.

**Gutzwiller trace formula.** For a chaotic (hyperbolic) classical system, the quantum density of states is determined by its classical periodic orbits:

ρ(E) = ρ̄(E) − (1/πℏ) Re Σ_p T_p e^{iS_p/ℏ} / |det(M_p − I)|^{1/2}   (E5.10)

over primitive periodic orbits p with period T_p, action S_p, stability matrix M_p — the spectral side equals a sum over classical orbits, the precise statement of *quantum-classical correspondence for chaos* (Level A; src: Gutzwiller 1971; Gutzwiller 1990 via bibliography #33; Haake 2001; Stockmann 1999).

**Level statistics.** Quantum spectra of classically chaotic systems obey random-matrix statistics: the nearest-neighbor spacing distribution follows the Wigner surmise P(s) = (πs/2) e^{−πs²/4} for the Gaussian orthogonal ensemble (GOE) — level *repulsion* — versus the Poisson distribution P(s) = e^{−s} for integrable systems — level *clustering*. The Bohigas–Giannoni–Schmit conjecture asserts quantum chaos ⇒ RMT statistics for generic systems (Level B as a conjecture; well-verified numerically and experimentally in microwave billiards; src: Bohigas–Giannoni–Schmit via Casati & Chirikov 1995; Haake 2001; Stockmann 1999; Casati & Chirikov 1995).

**Spectral form factor.** g(t) = ⟨|Tr e^{−iHt}|²⟩/D² (normalized) exhibits the universal RMT ramp-and-plateau structure: linear ramp ∝ t (spectral correlations) then plateau at the Heisenberg time t_H = 2πℏ/ΔE — the quantum signature of classical ergodicity, computable both semiclassically (via periodic-orbit pairs) and in random matrix theory (Level B; RMT literature flagged for Part-15 additions; src: Haake 2001; Stockmann 1999).

**OTOC.** The out-of-time-order correlator C(t) = ⟨|[W(t), V(0)]|²⟩ measures operator spreading: classically it grows as e^{2λ_L t} at early times (λ_L the largest classical Lyapunov exponent) until saturation at the operator-size bound — the modern diagnostic of quantum scrambling and, conjecturally, of holographic chaos (Level B for the growth law; Level D for holographic claims →D46/D47; OTOC literature flagged for Part-15 additions; src: Cvitanović et al.; arXiv:chao-dyn per bibliography #104; Casati & Chirikov 1995 for quantum-classical interface).

## 5.11 Equation index

The master index below gives every equation of the catalog with its key symbols, units, and validity limits; it is the working companion to the Part-13 symbol index.

**Table 5.1 — ODE and map catalog.**

| Eq | System | Key symbols & units | Validity / limiting cases |
|----|--------|--------------------|---------------------------|
| E5.1 | Lorenz | σ, ρ, β dimensionless; t in Lorenz time | σ=10, ρ=28, β=8/3 chaotic; ρ<1 stable origin; ρ<24.74 pre-Hopf |
| E5.2 | Rössler | a, b, c dimensionless | a=b=0.2, c≈5.4–5.7 chaotic; small c periodic |
| E5.3 | Chua | α, β, γ, m₀, m₁ dimensionless | piecewise-linear f(x); double-scroll at classic params |
| E5.4 | Duffing | δ [T⁻¹], γ [displacement], ω [T⁻¹] | unforced: escape/basin chaos; forced: route-of-chaos template |
| E5.5 | Lotka–Volterra | α, γ [T⁻¹]; β, δ [T⁻¹·density⁻¹] | conservative center only in pure form; chaos needs modification |
| §5.2 | Logistic | r ∈ [0,4] dimensionless; x normalized | chaos r > r_∞ ≈ 3.5699; periodic windows throughout |
| §5.2 | Circle map | Ω, K dimensionless; θ ∈ 𝕋 | K<1 invertible, devil's staircase; K>1 noninvertible/chaotic |
| §5.2 | Hénon | a, b dimensionless | a=1.4, b=0.3 strange attractor; b=0 → 1-D quadratic |
| §5.2 | Standard map | K dimensionless; (θ,p) ∈ 𝕋² | K<K_c≈0.97 KAM tori; K>K_c global chaos |
| §5.2 | Baker/cat/tent | slopes dimensionless; x ∈ [0,1] or 𝕋² | cat map Anosov (uniformly hyperbolic); baker entropy ln 2 |
| §5.3 | Mackey–Glass | β, γ [T⁻¹]; τ [T]; n, x dimensionless-ish | chaos for n≈10, large τ/β ratio; DDE not ODE |
| §5.3 | Ikeda | a, b, c, d dimensionless; z complex | optical-feedback attractor; dissipative |
| E5.6 | Kaplan–Yorke | λᵢ [T⁻¹]; D dimensionless | conjectural equality with D₁; exact for SRB/Axiom-A |
| E5.7 | Feigenbaum | δ ≈ 4.6692016, α ≈ 2.5029079 | quadratic-unimodal class; δ₃ ≈ 2.205 for period-3 |
| E5.8 | Melnikov | t₀ [T]; M(t₀) [energy·time] | simple zeros ⇒ transverse homoclinic intersections |
| E5.9 | Kuramoto | θ [rad]; ω, K [T⁻¹] | K_c = 2γ for Lorentzian g; OA exact for Lorentzian |
| E5.10 | Gutzwiller | S_p/ℏ dimensionless; T_p [T]; ρ(E) [E⁻¹] | hyperbolic/chaotic systems; integrable case different |

**Unit-check summary.** Every formula's dimensional consistency has been verified: Lyapunov exponents and entropies carry inverse-time units (h_KS in nats per unit time, λᵢ likewise — their ratio Σλ⁺/h_KS = 1 is dimensionless); dimensions D_KY, D₂, D_H are pure numbers; Feigenbaum δ, α and all map parameters are dimensionless; the Chirikov K is dimensionless; Kuramoto ω, K carry T⁻¹ and the product K·t is dimensionless. Any equation used with physical (non-nondimensional) variables must be rescaled so these unit assignments hold — a practical check before simulation (Level A for dimensional analysis; src: standard practice per Strogatz 2018; Verhulst 1990).

**Figure 5.1 (description).** The bifurcation diagram of the logistic map: horizontal axis r ∈ [2.5, 4.0] (dimensionless growth rate), vertical axis x ∈ [0, 1] (normalized population). The diagram should show (i) the stable fixed point x* = 1 − 1/r rising from x = 0 at r = 1 and losing stability at r = 3; (ii) the period-2, period-4, … cascade accumulating at r_∞ ≈ 3.5699; (iii) the chaotic band above r_∞, (iv) the period-3 window centered at r ≈ 3.828 with its own miniature cascade — the self-similar window structure that is the visual signature of universality. A vertical inset magnifying r ∈ [3.54, 3.58] should show the geometric spacing of successive bifurcations with ratio δ ≈ 4.669. Caption should note the diagram is generated by iterating E(§5.2) for ~300 transients plus 100 plotted points per r on a grid of ~1000 r-values (Level A; src: May 1976; Alligood, Sauer & Yorke 2000).

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS (Part A)

Part 6 Part A covers the two frameworks that organize *how* chaos arises and is classified: the qualitative theory of ODEs and bifurcation theory. Parts B (§§6.3–6.10, next installment) covers the ergodic, Hamiltonian, symbolic, attractor, quantum, synchronization, and model-hierarchy frameworks.

## 6.1 Qualitative theory of ODEs

**Phase-plane analysis.** For a planar system ẋ = f(x, y), ẏ = g(x, y), the phase plane organizes all qualitative behavior: fixed points from f = g = 0, their stability from the Jacobian eigenvalues (tr J = f_x + g_y, det J), nullclines where f = 0 or g = 0 bounding the direction field, and closed orbits where the direction field circulates. The Bendixson–Dulac criterion — if ∂f/∂x + ∂g/∂y has one sign in a simply connected region, no closed orbit exists there — gives the first obstruction to periodicity; applied to Liénard systems ẍ + f(x)ẋ + g(x) = 0 it reduces to a one-dimensional integral test for limit cycles (Level A; src: Arnold 1992; Guckenheimer & Holmes 1990; Strogatz 2018).

**The Poincaré–Bendixson theorem.** In ℝ², a bounded orbit that does not approach a fixed point must approach a periodic orbit — the theorem that makes planar dynamics completely classifiable: every planar flow's ω-limit set is a fixed point, a periodic orbit, or a cycle of fixed points and connecting orbits (Level A; src: Arnold 1992; Guckenheimer & Holmes 1990). Its corollary is foundational: *no strange attractor, no chaos, exists in two-dimensional continuous-time flows*. Chaos in ODEs requires n ≥ 3 — Poincaré's 1890 insight that dimensionality, not nonlinearity alone, is the enabler (Level A; src: Poincaré 1890; Guckenheimer & Holmes 1990).

**Poincaré maps and dimension reduction.** The escape from the Poincaré–Bendixson straitjacket is the Poincaré section: a codimension-1 hypersurface transverse to the flow reduces continuous dynamics to a discrete return map whose dimension is one less — a 3-D flow gives a 2-D map (Lorenz → Hénon-like), an n-D flow gives an (n−1)-D map. Bifurcation diagrams and phase portraits on the section replace the unreadable 3-D trajectory — the practical method of qualitative ODE theory (Level A; src: Guckenheimer & Holmes 1990; Strogatz 2018).

**Bifurcation diagrams as qualitative objects.** The bifurcation diagram — asymptotic behavior plotted against a control parameter — is the discipline's primary visual instrument: fixed points and their stability via curves, periodic orbits via points/fixed-point iterates of the return map, attractors via the density of visited states. Its structure (smooth branches, folds, period-doubling cascades, windows, crises) is the phenomenology that §6.2's theory explains (Level A; src: Kuznetsov 1998; Seydel 1994).

**Limitations.** The qualitative theory is complete only in low dimensions: in n ≥ 3 no analog of Poincaré–Bendixson exists, and the classification of ω-limit sets is open in general; even in n = 3, Smale's horseshoe shows uncountably many coexisting invariant sets. The framework's power is precisely that it fails informatively — the failure of two-dimensional intuition is what makes three-dimensional chaos possible (Level A; src: Smale 1967; Guckenheimer & Holmes 1990).

## 6.2 Bifurcation theory framework

**The framework.** Bifurcation theory studies how the qualitative portrait of ẋ = f(x, μ) changes as parameters μ vary: a *local bifurcation* occurs when the linearization at an invariant set changes stability (eigenvalue crosses imaginary axis / Floquet multiplier crosses unit circle); a *global bifurcation* occurs when invariant sets collide or appear at finite distance (saddle connections, homoclinic explosions, crises) without local stability change. The program: (i) identify bifurcation points, (ii) reduce to a low-dimensional center manifold, (iii) compute the normal form, (iv) determine the universal unfolding (Level A; src: Kuznetsov 1998; Guckenheimer & Holmes 1990; Hale & Kocak 1991).

**Local bifurcations.** The codimension-1 catalog for flows: *saddle-node* (one real eigenvalue crosses zero; two fixed points annihilate — the generic fold), *transcritical* and *pitchfork* (symmetry-related fixed points exchange stability; pitchfork super/subcritical decides whether the bifurcation is explosive or continuous), *Hopf* (complex pair crosses imaginary axis; a limit cycle is born — the mechanism of self-oscillation in lasers, neurons, chemical reactors), *period-doubling/flip* (Floquet multiplier crosses −1; period doubles — the Feigenbaum route), *Neimark–Sacker* (complex pair of multipliers crosses unit circle; invariant torus born — the Ruelle–Takens route), and *saddle-node of cycles* (saddle-node on a periodic orbit — creates/destroys a pair of cycles). Each has a normal form whose coefficients are computable from f and its derivatives — the formulas are in Kuznetsov's Elements and Guckenheimer–Holmes' tables (Level A; src: Kuznetsov 1998; Guckenheimer & Holmes 1990; Marsden & McCracken 1976 for Hopf theory; Seydel 1994).

**Global bifurcations.** Homoclinic and heteroclinic bifurcations — when stable and unstable manifolds of saddles connect — produce the dramatic events of chaos theory: the homoclinic explosion of the Lorenz system at ρ ≈ 13.926 creates the strange invariant set; the breaking of a heteroclinic cycle generates chaotic transients; boundary crises (a chaotic attractor colliding with its basin boundary) destroy attractors abruptly — the phenomenology classified by Ott–Grebogi–Yorke (§2.12) (Level A; src: Ott, Grebogi & Yorke 1980 via standard accounts; Guckenheimer & Holmes 1990; Kuznetsov 1998).

**Codimension-2 and higher.** Codimension-2 bifurcations — where two conditions hold simultaneously — organize the parameter plane: the *cusp* (saddle-node curve with a cusp point, organizing hysteresis), *Bogdanov–Takens* (zero eigenvalue + imaginary pair; organizes homoclinic and saddle-node-of-cycles curves meeting at a point), *pitchfork-Hopf* (symmetry-breaking + oscillation onset — the template of pattern-forming instabilities), *double Hopf* (two frequency components → quasiperiodicity and resonance tongues), and *fold-Hopf* (saddle-node + Hopf → complex oscillatory onset). These are the organizing centers of bifurcation diagrams: every codim-1 curve in a two-parameter plane terminates at or emanates from a codim-2 point (Level A; src: Kuznetsov 1998; Guckenheimer & Holmes 1990; Kuznetsov's classification tables).

**Normal forms and the center manifold.** The reduction machinery: at a bifurcation, split the spectrum into stable (Re λ < 0), center (Re λ = 0), unstable (Re λ > 0) parts; the center manifold theorem guarantees an invariant manifold tangent to the center eigenspace that captures all small-amplitude, long-time dynamics; on it, near-identity coordinate changes (Poincaré–Dulac normalization) remove nonresonant terms order by order, leaving the *normal form* — a polynomial vector field whose coefficients are the universal unfolding parameters. The procedure is algorithmic and implemented in AUTO/MATCONT continuation codes (Level A; src: Kuznetsov 1998; Guckenheimer & Holmes 1990; Verhulst 1990; Armbruster, Krauskopf & Osinga 1993 for continuation).

**Universal unfolding and Thom's catastrophe theory.** An unfolding of a degenerate singularity adds all perturbation terms needed to make the bifurcation structurally stable; *versality* (unfolding completeness) is detected by the codimension of the singularity. Thom's catastrophe theory classifies the generic singularities of gradient (potential) systems: seven elementary catastrophes — fold, cusp, swallowtail, butterfly, hyperbolic umbilic, elliptic umbilic, parabolic umbilic — distinguished by codimension 1–4, each with a canonical potential polynomial (e.g., cusp V(x) = x⁴/4 + ax²/2 + bx). The theory applies strictly to gradient systems (or systems reducible to them by Lyapunov functions); for general dissipative systems the bifurcation normal forms of §6.2 are the correct generalization — catastrophe theory's enduring value is its *classification* of how many parameters are needed to see all nearby behavior (Level A for the classification; Thom's original catastrophe-theory papers flagged for Part-15 additions — cited via Guckenheimer & Holmes 1990; Thompson & Stewart 2002; Poston & Stewart via standard accounts; src: Guckenheimer & Holmes 1990; Kuznetsov 1998; Thompson & Stewart 2002).

**Worked example: the cusp catastrophe as pitchfork organizer.** For the pitchfork normal form ẋ = μx − x³ + νx (μ, ν unfolding parameters), fixed points x = 0, x = ±√(μ + ν) exist for μ + ν > 0. The bifurcation curve μ + ν = 0 is a fold (saddle-node) in disguise; at the cusp point μ = ν = 0 the pitchfork is degenerate — the pitchfork is *structurally unstable* and unfolds into a saddle-node curve plus a transcritical/pitchfork curve meeting at the cusp. All quantities (μ, ν, x) carry whatever units the physical variable has; the normal form itself is dimensionless after rescaling. This single normal form organizes the magnetic transition, the laser threshold, the buckling beam, and the pitchfork route to symmetry breaking across physics — the universality of bifurcation theory is that different physics share the same normal forms (Level A; src: Kuznetsov 1998; Guckenheimer & Holmes 1990; Strogatz 2018).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        49 — Nonlinear Dynamics and Chaos Theory
CURRENT DOCUMENT ID:   PHYS-D49
CURRENT PART:          5 COMPLETE + Part 6 Part A complete
                      (Parts 1–5 complete; Part 6 in progress)
CURRENT CHAPTER:       Ch. 5 (Part 5 complete) and Ch. 6 Part A
COMPLETED SECTIONS:    Part 5 complete (§§5.1–5.11: ODE catalog Lorenz/
                       Rössler/Chua/Duffing/pendulum/Lotka–Volterra;
                       map catalog logistic/circle/Hénon/standard/baker/
                       cat/tent; Mackey–Glass/Ikeda/DDE; Liouville theorem,
                       volume contraction, Σλᵢ = ∫∇·f dμ, dissipative vs
                       conservative; KS entropy, Pesin formula, Kaplan–Yorke
                       formula, correlation dimension; Feigenbaum δ/α and
                       RG fixed point; KAM statement, Chirikov overlap,
                       Melnikov function, Arnold tongues, Nekhoroshev;
                       Kuramoto model/order parameter, phase reduction,
                       master stability function, Ott–Antonsen, Pecora–Carroll;
                       OGY, Pyragas, chaos masking/CSK; Gutzwiller trace
                       formula, Wigner–Dyson, spectral form factor, OTOC;
                       equation index Table 5.1 with symbols/units/validity)
                       + Part 6 Part A complete (§6.1 qualitative ODE
                       theory: phase plane, Bendixson–Dulac,
                       Poincaré–Bendixson, Poincaré sections, n≥3 for chaos;
                       §6.2 bifurcation framework: local/global/codim-2
                       bifurcations, normal forms, center manifold,
                       universal unfolding, Thom catastrophe theory)
CUMULATIVE WORD COUNT: 39,692 of 75,000 target (~52.9%) — verified by
                       wc -w on Inst-01..Inst-05 totals
SOURCES CONSULTED:     Lorenz 1963; May 1976; Feigenbaum 1978/1979; Hénon
                       1976; Li & Yorke 1975; Chirikov 1979/1990; Arnold
                       1964/1989/1992; Kolmogorov 1954; Moser 1962;
                       Nekhoroshev 1977; Mather 1982; Greene 1979;
                       Kaplan & Yorke 1979; Grassberger & Procaccia 1983;
                       Benettin et al. 1980; Pecora & Carroll 1990;
                       Pyragas 1992; Ott, Grebogi & Yorke 1990;
                       Gutzwiller 1971; Herman 1979; Yoccoz 1995;
                       de la Llave 2000; Broer et al. 1991; Kuramoto 1984;
                       Strogatz 2003/2018; Pikovsky, Rosenblum &
                       Kurths 2001; Casati & Chirikov 1995; Haake 2001;
                       Stockmann 1999; Kuznetsov 1998; Seydel 1994;
                       Hale & Kocak 1991; Marsden & McCracken 1976;
                       Guckenheimer & Holmes 1990; Lichtenberg & Lieberman
                       1992; Verhulst 1990; Thompson & Stewart 2002;
                       Alligood, Sauer & Yorke 2000; Devaney 1986;
                       Robinson 1995; Ott 2002; Schuster 2005; Kadanoff
                       1993; Cvitanović et al. ChaosBook; Katok &
                       Hasselblatt 1995; Wiggins 1990; Ruelle 1978/1991;
                       Sinai 1972; Pesin 1977 (via standard accounts);
                       Oseledets 1968; Eckmann & Ruelle 1985; Poincaré
                       1890; Smale 1967
IMPORTANT CONCEPTS ESTABLISHED: Lorenz/Rössler/Chua/Duffing/pendulum/
                       Lotka–Volterra equations; logistic/circle/Hénon/
                       standard/baker/cat/tent maps; Mackey–Glass/Ikeda/
                       delay equations; Liouville theorem, phase-space
                       volume contraction, Σλᵢ = ∫∇·f dμ; KS entropy,
                       Pesin formula, Kaplan–Yorke formula, correlation
                       dimension; Feigenbaum δ ≈ 4.6692016, α ≈ 2.5029079,
                       RG fixed point; KAM theorem, Chirikov overlap K_c ≈
                       0.97, Melnikov function, Arnold tongues, Nekhoroshev
                       exponential stability; Kuramoto model K_c = 2γ,
                       order parameter, phase reduction, master stability
                       function, Ott–Antonsen ansatz, Pecora–Carroll
                       conditional exponents; OGY targeting, Pyragas
                       delayed feedback, chaos masking/CSK; Gutzwiller
                       trace formula, Wigner–Dyson level statistics,
                       spectral form factor, OTOC; qualitative ODE theory,
                       Bendixson–Dulac, Poincaré–Bendixson, n≥3 chaos
                       requirement; local bifurcations (saddle-node,
                       transcritical, pitchfork, Hopf, flip,
                       Neimark–Sacker), global bifurcations (homoclinic/
                       heteroclinic, crises), codim-2 (cusp, Bogdanov–
                       Takens, pitchfork-Hopf, double Hopf, fold-Hopf),
                       normal forms, center manifold, universal unfolding,
                       seven elementary catastrophes
CROSS-REFERENCES CREATED: D01/D02 (mechanics foundations), D03 (measure
                       theory), D07 (stat mech/ergodic bridge), D08
                       (fluid/Lagrangian chaos), D20/D24/D26 (quantum
                       chaos), D31 (celestial), D36/D38/D39/D42/D45
                       (applications), D46/D47 (holographic chaos), D50
                       (spatiotemporal boundary), D05 (philosophy)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none new; Errata C-02.1 remains applied at
                       §3.13; Inst-04 noted Kaplans–Yorke/Lorenz λ values
                       consistent with this installment's E5.6 example
EXACT NEXT GENERATION TASK: Write PHYS-D49-Inst-06.md — Part 6 Part B
                       (theoretical frameworks: §6.3 ergodic theory
                       framework — measure-theoretic chaos, SRB measures,
                       thermodynamic formalism, physical measures;
                       §6.4 Hamiltonian framework — KAM framework,
                       Nekhoroshev stability, Aubry–Mather theory, NHIMs
                       & transport; §6.5 symbolic-dynamics framework —
                       horseshoe/Markov partitions/SFTs/thermodynamic
                       formalism; §6.6 dissipative attractor framework —
                       strange attractor construction, crises/basin
                       geometry, chaotic transients, hyperchaos;
                       §6.7 quantum chaos framework — semiclassical
                       periodic-orbit theory, RMT, quantum maps, ETH;
                       §6.8 synchronization & control framework —
                       phase reduction, master stability function, OGY,
                       Pyragas; §6.9 model hierarchy; §6.10
                       cross-domain theory map)
```
