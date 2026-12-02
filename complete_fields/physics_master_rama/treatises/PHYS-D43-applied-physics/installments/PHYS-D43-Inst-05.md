---
title: "PHYSICS DOMAIN 43 — APPLIED PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/installments/PHYS-D43-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D43
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 43
domain_title: Applied Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "TBD (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 5 (of 12 planned; see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Part 3 vocabulary complete; undergraduate mechanics and materials at statement level; ODE/linear-algebra fluency assumed at usage level"
related_domains: "PHYS-D01–D05, D06, D08–D11, D13, D26–D30, D36–D42, D44, D45"
mathematical_requirements: "vectors/matrices/complex numbers; second-order ODEs; Fourier transforms; probability distributions; Buckingham π; variational/weak-form intuition; numerical integration"
experimental_requirements: "Measurement and testing practice at engineering level (fatigue rigs, modal testing, condition monitoring)"
---
# PHYSICS DOMAIN 43 — APPLIED PHYSICS

```
DOCUMENT ID:            PHYS-D43
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          43
DOMAIN TITLE:           Applied Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      TBD (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of 12 planned; see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Part 3 vocabulary complete; undergraduate mechanics and materials at statement level; ODE/linear-algebra fluency assumed at usage level
PRIMARY SUBJECTS:       Engineering mathematics (stress tensors, ODEs, Fourier, statistics, similarity, FEA usage, optimization, numerics, uncertainty, signal processing); conservation-law applications; Coulomb friction; Hertz contact; Archard wear; fatigue equation catalog
RELATED DOMAINS:        PHYS-D01–D05, D06, D08–D11, D13, D26–D30, D36–D42, D44, D45
MATHEMATICAL REQUIREMENTS: vectors/matrices/complex numbers; second-order ODEs; Fourier transforms; probability distributions; Buckingham π; variational/weak-form intuition; numerical integration
EXPERIMENTAL REQUIREMENTS: Measurement and testing practice at engineering level (fatigue rigs, modal testing, condition monitoring)
PRIMARY SOURCES:        Hertz (1882); Stribeck (1902/03); Archard (1953); Basquin (1910/1933); Paris–Erdogan (1963); Miner (1945); Coffin (1954); Manson NACA TN-2933 (1953); Weibull (1951); Shewhart (1931); GUM JCGM 100:2008; ASTM E399/E466/E1049; Bendsøe (1989); Hill & Meltz (1985)
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md [D43-B1–B110]: Rao, Den Hartog, Wittenburg, Boresi, Ugural, Shigley, Norton, Budynas, Juvinall, Johnson, Hamrock, Gohar, Szeri, Hutchings, Tabor, Bowden & Tabor, Dowling, Anderson, Dieter, Callister, Ashby, Cook, Bendsøe & Sigmund, Gülich, Kays & London, Cumpsty, Dixon, Gillespie, Genta, Pacejka, Iwnicki, Chopra, Fraden, Khandpur, Senturia, Randall, Giurgiutiu, Krautkramer, Rose, Modarres, O'Connor, Melchers, Fatemi & Socie, Downing & Socie, Taylor error analysis, Debroy, Gibson/Rosen/Stucker
KNOWN LIMITATIONS:      Installments 6–12 pending; Parts 5 (remainder)–15 incomplete
NEXT INSTALLMENT:       PHYS-D43-Inst-06.md (Part 5 Part B: §§5.6–5.18 — fracture, creep, corrosion, solidification, welding, turbomachinery, pumps/heat exchangers, vehicles, rotors, reliability, machine tools, equation catalog table)
```

**Installment:** 05 · **Parts covered:** Part 4 complete (§§4.1–4.10) + Part 5 Part A (§§5.1–5.5: conservation principles, Coulomb friction, Hertz contact, Archard wear, fatigue equation catalog — 5 of 18 Part-5 sections) · **Evidence classification:** Levels A–E marked inline; empirical laws flagged Level B/C; engineering practice statements carry explicit validity flags.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

Parts 3's vocabulary is operational only if the mathematics it names can actually be executed. Part 4 is therefore deliberately a *toolbox*, not a mathematics treatise: each section states the structure needed for applied work, the notation used hereafter, the failure modes of the method, and where the authoritative derivation lives. The corpus-wide mathematics authority is PHYS-D03; D42 owns numerical-method fundamentals; D04 owns measurement uncertainty theory. D43 uses all three at the level of practice.

## 4.1 Engineering mathematics toolkit: vectors, matrices, and complex numbers for stress states

The stress state at a point is a symmetric second-order tensor σ_ij with six independent components: three normal stresses σ_x, σ_y, σ_z and three shear stresses τ_xy, τ_yz, τ_zx. The engineering payoff is that the physics is coordinate-invariant — rotating coordinates changes the components, not the state, and the transformation law σ'_ij = a_ik a_jl σ_kl (summation convention; a_ik the direction cosines) lets us choose coordinates that simplify the problem. The two **principal stresses** σ_1 ≥ σ_2 ≥ σ_3 are the eigenvalues of the tensor: normal stresses on planes where shear vanishes, and all §3.4 failure criteria reduce to functions of them. Mohr's circle is the 2D graphical embodiment: the circle through (σ_x, τ_xy) and (σ_y, −τ_xy) has center ((σ_x+σ_y)/2, 0) and radius √(((σ_x−σ_y)/2)² + τ_xy²); the principal stresses are its intersections with the σ axis, and in 3D the maximum shear τ_max = (σ_1 − σ_3)/2 occurs on the plane bisecting the extreme principal directions [Level A; Ugural D43-B31, Boresi D43-B32].

Matrices enter through the same object: the stress tensor is a 3×3 matrix, strain ε_ij likewise, and linear elasticity is σ = C·ε with C the 6×6 stiffness matrix. For isotropic materials C has only two independent entries — E and ν; anisotropic materials (composites) require the full matrix [Level A; Jones D43-B85]. The practical convention is **Voigt notation**: pack the symmetric tensor into a 6-vector (σ_x, σ_y, σ_z, τ_yz, τ_zx, τ_xy) and work with 6×6 matrices — the notation every commercial FEA code uses internally.

Complex numbers enter where physics is harmonic. A steady-state response at frequency ω is written as the real part of a complex phasor: if x(t) = Re{X e^{iωt}}, velocity is Re{iωX e^{iωt}} and acceleration Re{−ω²X e^{iωt}} — differentiation becomes multiplication by iω. This is the algebra that makes the transfer-function formalism of §4.2 tractable: complex exponentials are eigenfunctions of linear time-invariant operators, so superposition is trivial. The cost is that |X| is amplitude, arg(X) is phase, and every result must return to real part before physical interpretation; the benefit is that products, ratios, and frequency shifts are algebraic rather than differential [Level A; Rao D43-B34].

**Units discipline at this level:** stresses in Pa (MPa in printed tables — always state which), lengths in m (mm in drawings — convert before substitution), frequencies in Hz (rad/s in ω-formulas — the 2π factor is the most common order-of-magnitude error in machine design).

## 4.2 Ordinary differential equations: second-order systems, modal decomposition, and transfer functions

The canonical applied-physics ODE is the single-degree-of-freedom oscillator

m·ẍ + c·ẋ + k·x = F(t),

which models a machine element on its mounts, a rotor on its bearings, a vibration-isolated instrument, or a cantilever's tip mass. Two derived parameters organize all of its behavior: the undamped natural frequency ω_n = √(k/m) and the damping ratio ζ = c/(2√(km)). The response divides by ζ: underdamped (ζ < 1) gives decaying oscillation at ω_d = ω_n√(1−ζ²), critically damped (ζ = 1) returns fastest without overshoot, overdamped (ζ > 1) creeps back slowly. These are not approximations — they are exact for linear viscous damping, and they are the vocabulary of §3.6's resonance, decay, and transmissibility discussions [Level A; Rao D43-B34, Den Hartog D43-B35].

**Modal decomposition** generalizes this to continuous structures: a structure with distributed mass and stiffness has infinitely many natural modes — eigenpairs (ω_i, φ_i(x)) of the spatial eigenvalue problem — and any free vibration is a superposition Σ A_i φ_i(x) cos(ω_i t + θ_i) (damped: each mode decays at its own rate). Forced vibration decomposes the same way: each mode responds as an SDOF oscillator to the modal force, so a complex response reduces to a sum of scalar frequency-response functions. This is why modal testing works: measuring response at a few points and frequencies identifies the mode shapes φ_i and damping ratios ζ_i the ODE predicts. For finite-element models the same eigenproblem is solved numerically — eigenvalues ω_i² and eigenvectors φ_i of K·φ = ω²M·φ — the computational core of §4.6 [Level A; Rao D43-B34, Cook D43-B89].

The **transfer function** H(ω) = X(ω)/F(ω) for the SDOF system is

H(ω) = 1/(k − mω² + icω) = (1/k)·1/(1 − (ω/ω_n)² + 2iζ(ω/ω_n)),

whose magnitude peaks near ω_n (amplification ≈ 1/(2ζ) for light damping — the Q-factor relation of §3.6) and whose phase sweeps through 90° at ω_n. The magnitude-versus-frequency plot is the **frequency response function (FRF)** — the experimental signature connecting an ODE to a measurement. Rotating machinery adds forcing at shaft frequency Ω (unbalance m e Ω² sin Ωt); the response produces the **Campbell diagram** of §3.2 — natural frequencies versus spin speed, crossing excitation lines at critical speeds [Level A; Childs D43-B36, Gülich D43-B91].

**Limitation that must be stated:** linear ODE theory assumes small amplitudes and linear damping. Real machines violate this — joint clearances give bilinear stiffness, friction gives Coulomb damping that viscous models cannot represent, and large rotor deflections introduce geometric stiffening. The linear model is the design baseline; nonlinear phenomena (jump, limit cycle, subharmonic response) are treated as perturbations or separately [Level A for linear theory; Level B for the nonlinear-extension practice].

## 4.3 Fourier analysis and FFT: spectra of vibration and noise

Any periodic signal decomposes into a Fourier series of harmonics; any finite-energy transient into a continuous Fourier transform. For measurement the operative object is the **power spectral density (PSD)** — the Fourier transform of the autocorrelation function — which converts a time history x(t) into power distribution over frequency. A bearing defect at a characteristic frequency, a gear-mesh frequency, a blade-passing tone: each appears as a line or band in the PSD, which is why §3.9's sensors and §3.12's condition monitoring are built on spectral analysis [Level A; Randall D43-B77].

The **FFT** (fast Fourier transform) is the algorithm that makes this practical: it computes the discrete Fourier transform in O(N log N) rather than O(N²), turning a million-point time record into a usable spectrum in milliseconds on modern hardware. Its inputs are discrete samples at rate f_s; its outputs are N/2 complex amplitudes at spacing Δf = f_s/N — which couples three design parameters: **frequency resolution** (want Δf small → long record T = 1/Δf), **frequency range** (want f_s high → covers high frequencies), and **time-frequency trade-off** (a record cannot be simultaneously short and finely resolved — the uncertainty relation Δf·T ≈ 1).

Three pathologies dominate applied signal work:

- **Aliasing.** Frequencies above f_s/2 (the Nyquist frequency) fold back into the band and masquerade as low frequencies. The fix is anti-alias filtering *before* sampling, plus oversampling when feasible. Undersampled vibration data do not just lose information; they corrupt it with phantom peaks.
- **Leakage.** The FFT assumes the record is periodic; a non-integer number of cycles in the window spreads a pure tone's energy across adjacent bins. Remedies: windowing (multiply by a taper — Hann, Hamming, Kaiser — at the cost of wider main lobe and amplitude correction), longer records, or exact-bin alignment.
- **Windowing choice.** Rectangular windows give best resolution but worst leakage; Hann/Hamming balance; flat-top windows give accurate amplitude at the cost of resolution. The choice is a measurement-design decision, not a default [Level A; Randall D43-B77, Giurgiutiu D43-B78 for the SHM acquisition context].

Figure 4.3.1 (schematic, to be rendered): three stacked panels — (a) time record of a 5 Hz tone plus noise, (b) FFT magnitude spectrum showing the 5 Hz line and noise floor, (c) the same spectrum with a truncated record and Hann window, showing leakage skirt and corrected amplitude. Caption: "The FFT converts time to frequency; windowing and sampling choices determine whether the spectrum is a measurement or an artifact." Evidence level: schematic; the phenomena are Level A.

**Units:** PSD in (quantity)²/Hz; amplitude spectrum in quantity units; frequency in Hz. Always state whether a "spectrum" is amplitude, power, or PSD — the three differ by factors of 2, N, and window gain respectively, and mixing them is a classic 3–10 dB error in vibration severity assessment.

## 4.4 Probability and statistics for engineering: distributions, confidence, regression, SPC

Engineering data are samples from populations; statistics is the machinery that turns samples into statements with quantified uncertainty. The three workhorse distributions:

- **Normal (Gaussian)** for measurement errors and properties near their mean: symmetric, described by (μ, σ); the 68–95–99.7 rule bounds the central mass.
- **Weibull** for failure times and strengths: F(t) = 1 − exp[−(t/η)^β] with shape β and scale η — β < 1 infant mortality, β ≈ 1 exponential, β > 1 wear-out (§3.12). Its flexibility is why it dominates reliability work (Weibull D43-B18; Modarres D43-B82).
- **Lognormal** for quantities that are products of many positive factors (corrosion depths, crack-growth increments, some fatigue lives): if log X is normal, X is lognormal — heavy right tail, always positive.

**Confidence intervals** quantify what a sample mean tells us: x̄ ± t_{n−1,α/2}·s/√n for the normal-based case, the t-factor widening for small n. A fatigue test of 5 specimens reporting "mean life 100,000 cycles" without an interval is incomplete — the interval might span a factor of two. **Regression** fits models to data — linear least squares for S–N curves in log-log coordinates (exactly how Basquin's law is extracted, §5.5), power-law fits for creep and wear — with residual scatter giving the prediction band that design must respect.

**Design of experiments (DOE)** systematizes data collection: full factorial designs vary all factors at all levels (2^k runs for k factors at two levels), fractional factorials sacrifice interaction resolution for fewer runs, and response-surface methods fit quadratic models to optimize process parameters — separating the effect of temperature from pressure from material lot in a single experiment rather than a dozen one-factor-at-a-time runs [Level A as method; Shewhart D43-B3 for the SPC lineage].

**Statistical process control (SPC)** applies the same mathematics to manufacturing: Shewhart control charts plot a statistic (x̄, range R, or count) against control limits set at ±3σ of the *in-control* process; points outside limits signal special-cause variation worth investigating. The Western Electric rules refine this — runs of 8+ points on one side of center, 6+ trending, 14+ alternating — catching shifts before they breach limits. **Process capability** compares process spread to specification width: Cp = (USL − LSL)/(6σ) measures potential capability, Cpk = min[(USL − μ)/(3σ), (μ − LSL)/(3σ)] accounts for centering — the index that predicts out-of-spec fraction. Cpk ≈ 1.0 barely fits; 1.33 is the common minimum for critical characteristics; 2.0 is Six-Sigma-adjacent [Level A; Shewhart D43-B3, Deming D43-B4]. Figure 4.4.1 (schematic): x̄-and-R chart pair with control limits, a shift event, and Western-Electric run-rule annotations.

**Worked example — confidence interval on a fatigue mean (real numbers).** Five axial fatigue specimens of a steel alloy tested at σ_a = 400 MPa give lives (cycles, ×10⁵): 1.2, 1.8, 2.5, 3.1, 2.4. Mean x̄ = 2.20×10⁵ cycles. Sample standard deviation s = 0.72×10⁵ (computed from deviations −1.0, −0.4, +0.3, +0.9, +0.2 in units of 10⁵). For n = 5 at 95% confidence, t₄,₀.₀₂₅ = 2.776. CI = x̄ ± t·s/√n = 2.20 ± 2.776·0.72/√5 = 2.20 ± 0.894 → [1.31, 3.09]×10⁵ cycles. **Unit check:** all quantities in cycles; s/√n in cycles; t dimensionless ✓. Interpretation: the true mean life lies between 1.31 and 3.09×10⁵ cycles with 95% confidence — a ±41% band. If the design life is 2×10⁵ cycles, the data are consistent with both adequate and inadequate life; more specimens or a lower stress are needed. This is the arithmetic reality behind "test until the confidence bound clears the requirement" [Level A for method; the data are illustrative].

## 4.5 Dimensional analysis and similitude: Buckingham π for machines

Physical laws are dimensionally homogeneous; dimensional analysis exploits this to discover the dimensionless groups governing a phenomenon before any equation is written. The **Buckingham π theorem** states that a relation among n variables containing r independent dimensions reduces to n − r dimensionless groups. For a centrifugal pump, the performance Q (flow), head H, power P, speed N, impeller diameter D, and fluid properties ρ, μ yield groups like the **flow coefficient** Q/(ND³), **head coefficient** gH/(N²D²), **power coefficient** P/(ρN³D⁵), and **Reynolds number** ρND²/μ — four numbers that collapse all pump data onto universal curves. This is why pump and fan catalogs plot head coefficient versus flow coefficient, not head versus flow [Level A; Gülich D43-B91, Dixon D43-B67].

The rotating-machinery group inventory:

- **Reynolds number** Re = ρVD/μ (or ρND²/μ for rotors) — ratio of inertial to viscous forces; governs boundary-layer state, friction regime, and turbulence onset.
- **Euler number** Eu = Δp/(ρV²) or pressure coefficient — pressure rise normalized by dynamic pressure; the turbomachinery loading parameter.
- **Froude number** Fr = V/√(gL) — inertial to gravitational; governs free-surface and stratified flows, less central to enclosed turbomachinery but essential for open-channel and sloshing problems.
- **Mach number** Ma = V/a — compressibility; essential for compressors, turbines, and high-speed fans where Ma > 0.3 invalidates incompressible similarity.
- **Specific speed** N_s = N√Q/(gH)^{3/4} (pump convention; several unit variants exist — always state the convention) — classifies pump types (radial, mixed, axial) and enables selection.
- **Tip-speed ratio** λ = ωR/V for wind turbines, **Strouhal number** St = fD/V for vortex shedding — the dimensionless frequencies that make §3.6's shedding and §3.8's wind physics scale-invariant.

**Similitude** is the engineering use of these groups: if model and prototype share the relevant dimensionless numbers, the dimensionless performance curves transfer. For pumps and fans, geometric similarity plus Reynolds-number matching gives reliable scaling — with the affinity laws Q ∝ N, H ∝ N², P ∝ N³ as the special case of changing only speed (§5.12 treats the laws themselves). The discipline's honesty rule: similarity fails when a relevant dimensionless group is unmatched — Reynolds effects in small models, Mach effects at high speed, surface roughness relative to boundary-layer thickness — and every scale-up carries an explicit list of which groups were matched and which were assumed [Level A; Gülich D43-B91, Dixon D43-B67, Cumpsty D43-B66].

*Note for Part 15:* the Buckingham (1914) π-theorem primary source is not in the current bibliography; flag for addition alongside the similitude literature.

## 4.6 Finite-element method as applied tool: usage level

The finite-element method (FEM) discretizes a continuous structure into elements — beams, plates, solids, shells — connected at nodes, and solves the governing PDE approximately by enforcing equilibrium (or its weak form) over each element. At usage level, four concepts govern whether an FEA result is trustworthy:

**Weak form and energy.** Instead of satisfying the strong-form PDE pointwise, FEM minimizes the total potential energy Π = U − W over the admissible displacement field: elastic strain energy U minus work done by loads W. Displacement-based elements assume polynomial shapes within each element; the element stiffness matrix K_e = ∫ B^T D B dV assembles into the global K, and the discrete problem is K·u = F — the same linear algebra as a spring network, with the springs replaced by integrated material response [Level A; Cook D43-B89, Boresi D43-B32].

**Element types and fidelity.** The engineer's choice is fidelity versus cost: 1D beam elements for shafts and frames; 2D plane-stress/strain or axisymmetric elements for cross-sections and disks; 3D solid elements (tetrahedral for complex geometry, hexahedral for regular shapes and better accuracy per element) for full-field stress; shell elements for thin-walled structures where through-thickness stress is negligible. **Reduced integration** (one-point quadrature on certain elements) avoids shear locking in thin bending problems at the cost of possible hourglass modes — a stabilization trade-off every analyst meets [Level A; Cook D43-B89].

**Mesh convergence practice.** The discretization error decreases with mesh refinement until the solution converges to the continuum answer. Practice: refine h until the quantity of interest (max stress, deflection, frequency) changes by less than a stated tolerance between successive refinements — typically 5% or the design margin. Stress singularities (sharp corners, crack tips) never converge — the answer depends on the local mesh, which is why fracture mechanics (§5.6) uses K rather than FEA stress at the tip. **h-refinement** shrinks elements; **p-refinement** raises polynomial order; **adaptive meshing** puts resolution where the error estimate is largest [Level A; Cook D43-B89].

**Boundary-condition fidelity** is where most FEA errors actually live: a bolt modeled as fixed when it has finite stiffness; a pressure applied over the wrong area; symmetry assumed where the part is not symmetric; thermal loads neglected. The model is only as faithful as its BCs, and a converged mesh with wrong BCs is precisely wrong. **Material models** must match the physics: linear elastic for small-strain service, elastic-plastic for forming and ultimate strength, hyperelastic for rubber and seals, damage models for progressive failure — the choice determines which failure modes the model can even represent [Level A; Cook D43-B89, Dowling D43-B46].

**Verification and validation (V&V)** is the discipline's closing ritual: *verification* asks "does the code solve the equations correctly?" (patch tests, benchmark problems, mesh studies); *validation* asks "do the equations describe the real artifact?" (comparison with test data, with documented discrepancies). FEA is not proof — a converged, verified model with unvalidated material properties and idealized BCs is a hypothesis, not a result. Cross-ref D42 for the formal V&V framework [Level A; Cook D43-B89].

## 4.7 Optimization methods: SIMP topology optimization and design trade-offs

Engineering design is constrained optimization: minimize compliance (or mass, or cost) subject to stress, displacement, and manufacturing constraints. **Gradient-based methods** move design variables along the direction that most improves the objective per unit constraint violation — the workhorse of sizing optimization where variables are parametric (thicknesses, diameters, angles). The sensitivity analysis (∂objective/∂variable) is computed efficiently by the **adjoint method**: one forward solve plus one adjoint solve yields gradients for thousands of variables, which is why modern structural optimization is practical at all [Level A; Bendsøe & Sigmund D43-B90].

**Topology optimization** removes geometry entirely: the design domain is discretized, each element carries a density variable ρ_e ∈ [0,1], and the **SIMP** (solid isotropic material with penalization) scheme interpolates stiffness as E(ρ) = ρ^p·E_0 with penalty p ≈ 3–4, which drives densities toward 0 or 1 because intermediate densities are inefficient. The resulting optimal layout — the truss-like, bone-like structures that look "organic" — emerges from the physics: material concentrates where stress flows, voids where it does not. The catch: the optimum is for the *model* — loads, supports, manufacturing constraints (minimum member size, draw directions for casting/molding, overhang angles for AM) must be encoded or the "optimal" part cannot be built [Level A; Bendsøe D43-B20, Bendsøe & Sigmund D43-B90].

**Multi-objective trade-offs** recognize that real design has competing objectives — mass versus stiffness, cost versus performance, safety versus weight. The **Pareto front** is the set of designs where no objective can improve without worsening another; engineering chooses a point on it, not a single "optimum." The practical tools are weighted sums (which bias the result), ε-constraint methods, and multi-objective evolutionary algorithms for non-convex problems [Level A; Ashby D43-B55 for the materials-selection analog].

## 4.8 Numerical methods for engineering ODEs and DAEs: time integration and contact at usage level

Transient analysis — crash, drop test, start-up transient, seismic response — requires integrating the equations of motion in time. The method choice trades accuracy, stability, and cost:

- **Explicit methods** (central differences, Newmark-β with β = 0): conditionally stable — Δt must satisfy stability limits set by the fastest wave in the mesh. Cheap per step; standard for impact and wave-propagation problems.
- **Implicit methods** (Newmark-β with β > 0, generalized-α, HHT-α): unconditionally stable for linear problems, but each step solves a linear system — expensive per step. Standard for structural dynamics and quasi-static processes.
- **Energy-momentum and variational integrators** preserve conservation properties exactly, valuable for long-time simulations where numerical damping would corrupt the physics.

**DAEs** (differential-algebraic equations) arise wherever constraints are enforced exactly — multibody dynamics with joints, incompressible flow, contact. The constraint forces become Lagrange multipliers; the system mixes differential equations with algebraic constraint equations, and the solver must handle the resulting index-2 (or higher) structure. At usage level the rule is: choose the formulation (absolute coordinates with constraints vs. relative/Lie-group coordinates) that matches the problem's dominant physics, and let the solver's documentation carry the theory [Level A as method classification; Wittenburg D43-B33 for the multibody formulation, Cook D43-B89 for structural dynamics, D42 for method fundamentals].

**Contact algorithms** deserve explicit mention because they are the dominant nonlinearity in machine simulation: penalty methods add a stiff spring at the interface (simple, mesh-sensitive); Lagrange-multiplier methods enforce non-penetration exactly (accurate, heavier); augmented Lagrangian combines both. Friction is handled by return-mapping algorithms enforcing the Coulomb stick/slip conditions incrementally — the same mathematics as §5.2's friction law, discretized. Every contact solution is mesh- and step-size-sensitive near impact; verification against analytical solutions (Hertz impact, oblique collision) is mandatory [Level A; Johnson D43-B44, Cook D43-B89].

## 4.9 Estimation and uncertainty propagation in engineering data

Every engineering measurement produces not a number but an estimate ± uncertainty. The **GUM** (Guide to the Expression of Uncertainty in Measurement) framework decomposes uncertainty into **Type A** (evaluated by statistical analysis of repeated observations) and **Type B** (evaluated by other means — calibration certificates, manufacturer specs, experience). The combined standard uncertainty u_c(y) for a model y = f(x₁, x₂, …, xₙ) propagates through the first-order sensitivity coefficients:

u_c²(y) = Σ (∂f/∂x_i)² u²(x_i) + 2Σ Σ (∂f/∂x_i)(∂f/∂x_j) u(x_i, x_j)   (for correlated inputs).

For uncorrelated inputs the covariance terms vanish and the law of propagation of uncertainty reduces to the root-sum-square of sensitivity-weighted component uncertainties. The expanded uncertainty U = k·u_c with coverage factor k ≈ 2 gives the ~95% interval reported as "y ± U" — the notation every calibration certificate and test report uses [Level A; JCGM GUM D43-B26, Taylor D43-B106 for the error-analysis companion].

**Sensitivity coefficients** ∂f/∂x_i are where engineering judgment enters: a quantity that the model is insensitive to contributes little even if its uncertainty is large, and vice versa. This is why uncertainty budgets are built bottom-up — list every input, its uncertainty, its sensitivity, its contribution — rather than top-down guesses. **Monte Carlo propagation** replaces the linear approximation with random sampling for strongly nonlinear models or non-normal input distributions; it is expensive but handles arbitrary f.

**Traceability** closes the loop: every measurement must chain back to a national standard through an unbroken sequence of calibrations, each with stated uncertainty. A load cell calibrated to ±0.5% contributes that uncertainty to every stress value; these contributions do not cancel — they propagate. The metrology fundamentals (SI, calibration chains, significant figures) are owned by PHYS-D04; D43 uses the GUM at the level of "build the budget, report U, state k" [Level A; GUM D43-B26].

**Worked example — uncertainty in electrical power (real numbers).** A test measures DC power P = V·I with V = 24.0 V ± 0.12 V (u_V = 0.06 V, rectangular→standard) and I = 10.0 A ± 0.10 A (u_I = 0.05 A). P = 240 W. Sensitivity coefficients: ∂P/∂V = I = 10.0 A, ∂P/∂I = V = 24.0 V. Contributions: u_P(V) = 10.0·0.06 = 0.60 W; u_P(I) = 24.0·0.05 = 1.20 W. Combined: u_c = √(0.60² + 1.20²) = √(0.36 + 1.44) = √1.80 ≈ 1.34 W. Expanded U = 2·1.34 ≈ 2.7 W → P = 240 ± 3 W (k=2). **Unit check:** ∂P/∂V has units A (W/V = A ✓); ∂P/∂I has units V (W/A = V ✓); u_c in W ✓. Interpretation: the current measurement contributes 4× the variance of the voltage measurement (1.44 vs 0.36) — improving the ammeter, not the voltmeter, reduces the uncertainty. This is the arithmetic that turns "the power was 240 W" into "240 ± 3 W at ~95% confidence" — the difference between a number and a measurement [Level A for method; the input uncertainties are illustrative].

## 4.10 Time-series and signal processing for condition monitoring

Condition monitoring (§3.9–3.12) converts raw sensor time histories into diagnostic information. The core tools:

**Time-domain statistics** are the first screen: RMS level (the energy content — tracks bearing wear, imbalance growth), crest factor (peak/RMS — detects impulsive events like spalls and gear tooth cracks that RMS misses), kurtosis (fourth moment — sensitive to impulsiveness), and envelope statistics. **Envelope analysis** is the workhorse for bearing and gear diagnosis: band-pass filter around a resonance (typically 2–30 kHz for rolling-element bearings), rectify (absolute value), low-pass filter, then FFT the envelope — the demodulation that extracts the low-frequency modulation of high-frequency resonance caused by periodic impacts. A BPFO/BPFI defect frequency appears in the envelope spectrum even though it is invisible in the raw spectrum [Level A; Randall D43-B77].

**Order tracking** handles variable-speed machinery: as speed changes, characteristic frequencies move proportionally — a fixed-frequency FFT smears them. Order tracking resamples the time history at constant *angle* rather than constant time (computed from a tachometer or shaft encoder), converting time-domain data to angle-domain where orders (multiples of shaft speed) are stationary. Spectral analysis then gives amplitude versus order — the format in which §3.2's Campbell-diagram physics and §3.7's vehicle vibration are expressed. **Cepstrum** (inverse FFT of the log-magnitude spectrum) detects periodic structure *in* the spectrum — harmonics of a harmonic family produce rahmonics at the quefrency corresponding to the spacing — used to detect bearing defect families and gear-mesh sidebands without knowing the exact frequencies a priori [Level A; Randall D43-B77, Giurgiutiu D43-B78].

**Operational modal analysis (OMA)** extends modal testing to in-service structures: instead of instrumented impact testing, OMA extracts modes from ambient or operating response using output-only algorithms (frequency-domain decomposition, stochastic subspace identification). The modes identified under real loads, real boundary conditions, and real damping are often more representative than bench-test modes — which is why OMA has become standard for bridges, wind turbines, and aircraft in service [Level A; Giurgiutiu D43-B78, Randall D43-B77].

Figure 4.10.1 (schematic, to be rendered): signal-processing chain for bearing diagnosis — raw vibration time history → band-pass around resonance → envelope → FFT → envelope spectrum with BPFO/BPFI/BSF lines labeled. Caption: "Envelope analysis demodulates high-frequency resonance to reveal low-frequency defect periodicity that the raw spectrum cannot show." Evidence level: schematic; methods Level A.

**Part 4 summary.** The ten sections of Part 4 establish the mathematical vocabulary that Parts 5–10 will use without re-derivation: tensors and phasors for stress and harmonic response (§4.1), second-order ODEs and modal/transfer-function analysis for dynamics (§4.2), Fourier/FFT for measurement spectra (§4.3), distributions and SPC for data and quality (§4.4), dimensional analysis for machine similitude (§4.5), FEA usage practice (§4.6), optimization for design (§4.7), time integration for transient analysis (§4.8), GUM uncertainty for measurement (§4.9), and order/envelope/cepstrum for condition monitoring (§4.10). Each is a usage-level treatment; the authoritative derivations live in the cited domain treatises and textbooks.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

Part 5 is the equation catalog: every governing equation used in Parts 6–10, stated with its derivation level, assumptions, units, and validity domain. Part 5A (this installment) covers conservation principles, friction, contact, wear, and the fatigue catalog; Part 5B (Inst-06) covers fracture, creep, corrosion, solidification, welding, turbomachinery, pumps, heat exchangers, vehicles, rotors, reliability, machine tools, and the master equation table.

## PART 5A — Conservation, Friction, Contact, Wear, Fatigue

## 5.1 Conservation principles as applied: mass, momentum, energy in control volumes

The engineering form of conservation laws uses a **control volume** — a fixed region of space through which fluid flows — rather than tracking individual fluid particles. For steady flow, conservation of mass gives the continuity equation ∮ρ**v**·d**A** = 0 over the control surface; for one-dimensional flow in a duct it reduces to ṁ = ρVA = constant. Conservation of momentum gives the force balance Σ**F** = ∮ρ**v**(**v**·n̂)dA + pressure terms — the form that produces thrust, pressure forces, and pipe-wall loads. Conservation of energy gives the steady-flow energy equation: ṁ(h₁ + V₁²/2 + gz₁) + Q̇ = ṁ(h₂ + V₂²/2 + gz₂) + Ẇ_shaft + losses — the first-law statement that connects enthalpy, kinetic energy, potential energy, heat, shaft work, and dissipation [Level A; Dixon D43-B67, Gülich D43-B91].

**Bernoulli with losses** is the workhorse simplification for incompressible, inviscid-along-a-streamline flow with head loss:

p₁/ρg + V₁²/2g + z₁ = p₂/ρg + V₂²/2g + z₂ + h_L,

where h_L is the head loss — the energy dissipated by friction, turbulence, and fittings. The loss is typically written h_L = K·V²/2g with K the loss coefficient (K = 1 for a sudden expansion, ~0.5 for a 90° elbow, fL/D for pipe friction with Darcy f) — the empirical coefficients that make Bernoulli usable in real piping and turbomachinery design. The equation's validity conditions are strict: steady, incompressible, inviscid *along* the streamline (losses are lumped, not distributed), and no shaft work between the two sections — which is why it applies to inlet runs and diffusers but not across a pump or turbine, where the energy equation with h and Ẇ must be used instead [Level A; Dixon D43-B67, Gülich D43-B91, Kays & London D43-B92 for the heat-exchanger application].

**Application pattern:** pump system curves, pipe-network analysis, heat-exchanger energy balances, and turbomachinery stage work all reduce to these three conservation laws plus constitutive relations (equations of state, friction-factor correlations, loss coefficients). The engineering skill is identifying the correct control volume, stating the steady/unsteady and compressible/incompressible assumptions explicitly, and checking that the result satisfies the limiting cases (no flow → no pressure drop; no loss → Bernoulli recovered).

**Worked example — pipe flow with friction loss (real numbers).** Water (ρ = 1000 kg/m³) flows through 50 m of 100 mm-diameter pipe at V = 2.0 m/s. Darcy friction factor f = 0.02 (typical turbulent flow in steel pipe). Head loss h_L = f·(L/D)·V²/2g = 0.02·(50/0.10)·(4.0)/(2·9.81) = 0.02·500·4.0/19.62 = 40.0/19.62 ≈ 2.04 m. **Unit check:** f dimensionless, L/D dimensionless, V²/2g in m (m²/s² ÷ m/s² = m ✓) → h_L in m of water column ✓. Pressure drop Δp = ρg·h_L = 1000·9.81·2.04 ≈ 20.0 kPa. Interpretation: a 2 m/s flow in 50 m of 100 mm pipe loses ~20 kPa — modest, but the pump must supply it continuously; doubling velocity quadruples the loss (h_L ∝ V²), which is why pipe sizing trades capital cost against pumping power [Level A for formula and arithmetic; f = 0.02 is a representative value — actual f depends on Re and relative roughness].

## 5.2 Coulomb friction law and its limits; friction–velocity regimes; Stribeck parameterization

Coulomb's law states that the friction force opposing sliding is F_f = μN — proportional to the normal load, independent of apparent contact area, and (in its simplest form) independent of sliding velocity. The friction coefficient μ is not a material constant but a system property depending on the two surfaces, their cleanliness, temperature, and the lubrication regime — which is why §3.3's Stribeck curve is the operational framework: **boundary lubrication** (μ high, surface films dominate), **mixed lubrication** (partial film), **hydrodynamic lubrication** (full film, μ low and rising with speed), and **EHL** (thin film under elastic contact).

The law's limits are as important as the law: it assumes dry or boundary contact, Amontons–Coulomb behavior (μ constant with load and speed); it fails in hydrodynamic lubrication where friction is viscous (F_f ∝ ηVA/h, not μN); it fails at very low speeds where static friction exceeds kinetic (the static–kinetic transition produces stick-slip); and it fails when adhesion dominates (clean metals in vacuum can have μ > 1). The velocity dependence in mixed regimes is captured by the **Stribeck curve** — μ versus the bearing parameter ηN/P (viscosity × speed / pressure) — which shows the U-shaped curve from boundary (high μ) through mixed (minimum) to hydrodynamic (rising μ). Modern parameterizations fit μ(Stribeck parameter) with rational functions or lookup tables; the curve's minimum identifies the optimal operating point for journal bearings [Level A for Coulomb's law; Level B for the Stribeck parameterization as engineering practice; Bowden & Tabor D43-B6, Stribeck D43-B8, Hutchings D43-B39].

**Worked example — journal-bearing friction torque (real numbers).** A 50 mm-diameter journal bearing supports a radial load W = 5.0 kN at 1000 rpm. In boundary lubrication μ ≈ 0.10 (representative for steel-on-babbitt with marginal lubrication). Friction force F_f = μW = 0.10·5000 = 500 N. Friction torque T = F_f·r = 500·0.025 = 12.5 N·m. Power loss P = T·ω = 12.5·(2π·1000/60) = 12.5·104.7 ≈ 1309 W ≈ 1.3 kW. **Unit check:** μ dimensionless; F_f in N; T in N·m; ω in rad/s; P = N·m·rad/s = W ✓ (rad dimensionless). Interpretation: a modest bearing dissipates ~1.3 kW as heat — enough to require cooling in continuous operation; the heat is the energy that must be removed by the lubricant, and it is why bearing design balances load capacity against thermal limits [Level A for the arithmetic; μ = 0.10 is a representative boundary-regime value, Level C].

## 5.3 Hertz contact mechanics equations: applied usage

When two elastic bodies touch, they deform locally into a contact patch whose size and pressure distribution are determined by the geometry and elastic properties. Hertz's solution (Hertz D43-B7; full theory → D09/D01) gives, for two spheres of radii R₁, R₂ with relative radius R = R₁R₂/(R₁+R₂) under normal load P:

Contact radius: a = [3PR/(4E*)]^(1/3), where 1/E* = (1−ν₁²)/E₁ + (1−ν₂²)/E₂.

Peak pressure: p₀ = 3P/(2πa²); mean pressure p_m = 2p₀/3; pressure distribution p(r) = p₀√(1 − r²/a²) — semi-elliptical, zero at the contact edge.

For a sphere on a flat, R = R_sphere. For a cylinder on a flat (line contact), the contact half-width b = √(4PR/(πL·E*)) and p₀ = 2P/(πbL) — different geometry, different formula, same physics. **Subsurface stresses** are the design-relevant output: the maximum shear stress occurs below the surface at depth ≈ 0.48a for ν = 0.3 (circular contact) with value τ_max ≈ 0.31p₀ — which is why Hertzian contacts fail by subsurface fatigue (pitting) rather than surface fracture, and why the peak pressure, not the mean, correlates with life [Level A; Johnson D43-B44].

The solution's assumptions: linear elasticity, small strains, frictionless contact, smooth surfaces, static loading. Real contacts violate all of these — roughness makes the real contact area a fraction of the nominal, friction changes the subsurface stress field, plasticity flattens the pressure distribution at high loads, and cycling changes the surface. Hertz remains the reference because it is exact within its assumptions and because the corrections (rough-surface models, elastic-plastic extensions, EHL) are built as perturbations around it [Level A; Johnson D43-B44].

**Worked example — steel ball on steel flat (real numbers).** A 10 mm-diameter steel ball (R = 5.0 mm) pressed against a steel flat with P = 500 N. Both E = 210 GPa, ν = 0.3 → 1/E* = 2(1−0.09)/210e9 = 1.82/210e9 = 8.667e-12 Pa⁻¹ → E* = 1.154e11 Pa. Contact radius a = [3·500·0.005/(4·1.154e11)]^(1/3) = [7.5/(4.615e11)]^(1/3) = [1.625e-11]^(1/3) ≈ 2.53e-4 m ≈ 0.253 mm. Peak pressure p₀ = 3·500/(2π·(2.53e-4)²) = 1500/(2π·6.40e-8) = 1500/4.02e-7 ≈ 3.73e9 Pa ≈ 3.7 GPa. Mean pressure ≈ 2.5 GPa. **Unit check:** 3PR/(4E*) has units N·m/Pa = N·m/(N/m²) = m³ ✓ (cube root → m); p₀ = N/m² = Pa ✓. Interpretation: a 500 N load on a 10 mm ball produces ~3.7 GPa peak pressure — already near the hardness of through-hardened steel (~6–8 GPa) and well above the yield of most structural steels (~0.5–1.5 GPa), so real contact involves plasticity; Hertz gives the elastic reference against which the plastic correction is measured. Subsurface τ_max ≈ 0.31·3.7 ≈ 1.15 GPa at depth ≈ 0.12 mm — the stress state that initiates pitting after many cycles [Level A for formulas and arithmetic; material values Level B].

## 5.4 Archard wear law: V = kWL/H

Archard's adhesive-wear law (Archard D43-B9) states that the wear volume V is proportional to the normal load W and sliding distance L, and inversely proportional to the hardness H of the softer surface: V = k·W·L/H, where k is the dimensionless **wear coefficient**. The physical picture: friction junctions between asperities shear, transferring material from the softer to the harder surface (or producing debris); the volume transferred scales with the number of junctions formed (∝ load) and the distance slid (∝ junction encounters), and is suppressed by hardness (∝ resistance to plastic deformation of the junctions).

The wear coefficient k is the empirical heart of the law: it ranges over orders of magnitude — ~10⁻⁸ for well-lubricated or boundary-lubricated steel, ~10⁻⁶ to 10⁻⁴ for dry sliding metals, ~10⁻³ to 10⁻² for severe adhesive wear — and it is *not* a material constant but a system property depending on the pair, surface finish, temperature, and environment. The law's utility is dimensional honesty: it correctly predicts V ∝ WL/H across the adhesive regime, which is why it is the standard first-order wear model in machine design. Its limits: it describes adhesive wear only (abrasive, fatigue, corrosive wear have different laws — §7.4 covers the taxonomy); it assumes steady-state wear (running-in transients violate it); it does not predict the transition to catastrophic wear; and k must be measured for the actual pair or taken from tables with wide scatter [Level B as empirical law; Archard D43-B9, Hutchings D43-B39, Tabor D43-B40].

**Variants and corrections:** the **Archard–Hirst** formulation adds a term for the fraction of wear debris retained; **mild vs severe wear** regimes show different k values; **oxidational wear** at high temperature has a different mechanism (Hardy/Archard-type laws for oxide-layer-controlled wear). For rolling contacts (bearings), the analogous law is the **Lundberg–Palmgren** fatigue-life relation L ∝ (1/P)^p with p ≈ 3 for ball bearings and p ≈ 10/3 for roller bearings — cited here for completeness; the full bearing-life treatment belongs to Part 5B's reliability section [Level B; Zaretsky D43-B37, Harris D43-B38 for bearing-life context].

**Worked example — pin-on-disk wear volume (real numbers).** A steel pin (H = 2.0 GPa for the softer counterface) slides on a steel disk under W = 20 N for L = 1000 m. Wear coefficient k = 5×10⁻⁶ (mild adhesive wear, representative for boundary-lubricated steel — Level C, system-dependent). Wear volume V = kWL/H = 5e-6·20·1000/(2.0e9) = 5e-6·20000/2.0e9 = 0.1/2.0e9 = 5.0e-11 m³ = 5.0e-5 mm³. Over 1000 m this is 50 µm³ per meter — microscopic; over 10⁶ m (a long test) it becomes 0.05 mm³, still small but measurable. **Unit check:** k dimensionless; WL/H = N·m/Pa = N·m/(N/m²) = m³ ✓. Interpretation: the law's real value is scaling — doubling load doubles wear rate; doubling distance doubles wear; doubling hardness halves wear. The absolute prediction carries the uncertainty of k, which is why wear tests measure k for the actual pair rather than trusting tables [Level B for the law; k value Level C — strongly system-dependent].

## 5.5 Fatigue equation catalog: Basquin, Coffin–Manson, Marin, mean-stress corrections, Paris, Miner, rainflow

Fatigue is not one phenomenon but a family of regimes, each with its own governing equation. The catalog:

**Basquin stress-life (high-cycle fatigue, HCF):** σ_a = σ'_f·N_f^b — stress amplitude versus cycles to failure, valid for elastic-dominated lives (N_f ≳ 10³–10⁴). σ'_f is the fatigue strength coefficient (≈ true fracture strength σ_f for many metals), b the fatigue strength exponent (≈ −0.08 to −0.12 for steels). Basquin D43-B10; the S–N curve of §3.5 is this equation plotted.

**Coffin–Manson strain-life (low-cycle fatigue, LCF):** ε_a = ε'_f·N_f^c + (σ'_f/E)·N_f^b — total strain amplitude as elastic plus plastic parts; the plastic term (Coffin–Manson) dominates at short lives (N_f ≲ 10⁴) where localized plasticity drives crack initiation. ε'_f ≈ ductility ε_f, c ≈ −0.6 (remarkably universal for metals). Coffin D43-B14, Manson D43-B15.

**Marin factors:** the endurance limit S_e of a rotating-beam specimen is modified for the actual component: S_e = k_a·k_b·k_c·k_d·k_e·k_f·S'_e — surface finish k_a (machined surfaces reduce it substantially), size k_b (larger sections → lower, because the stressed volume is larger and the probability of a critical flaw is higher — the weakest-link statistics of Weibull), loading k_c (axial/bending/torsion), temperature k_d, reliability k_e (e.g., 90% reliability → k_e ≈ 0.9), and miscellaneous k_f (notches use q-notch sensitivity separately). The factors are empirical — Level B — but they encode real physics: surface finish controls initiation, size controls the flaw-sampling volume, loading mode changes the stress gradient [Level B; Dowling D43-B46, Juvinall D43-B28].

**Mean-stress corrections** handle the σ_m ≠ 0 case: **Goodman** σ_a/S_e + σ_m/S_ut = 1 (linear, conservative for most steels); **Soderberg** σ_a/S_e + σ_m/σ_y = 1 (more conservative, uses yield instead of ultimate); **Gerber** σ_a/S_e + (σ_m/S_ut)² = 1 (parabolic, fits ductile metals better). The R-ratio R = σ_min/σ_max parameterizes the loading; fully reversed (R = −1) has σ_m = 0 and needs no correction. These are the three canonical mean-stress models — all Level B empirical fits with different conservatism [Level B; Dowling D43-B46].

**Paris law (crack-growth fatigue):** da/dN = C·(ΔK)^m — crack growth rate per cycle versus stress-intensity range, valid in the linear-elastic regime (Region II of the da/dN–ΔK curve). C and m are material constants (C in MPa√m units varies by orders of magnitude between alloys — always state units); the law integrates to N_f = Δa/(C·(ΔK)^m·...) for constant-amplitude loading, and cycle-by-cycle integration for variable amplitude. Paris & Erdogan D43-B13; the ΔK threshold ΔK_th below which cracks don't grow is the Region I boundary.

**Miner's rule (cumulative damage):** D = Σ n_i/N_f,i — linear damage accumulation: each cycle at stress level i consumes fraction n_i/N_f,i of life; failure at D ≈ 1. Simple, widely used, and known to be non-conservative for certain load sequences (high-low vs low-high ordering effects) — the Palmgren–Miner linear rule is the baseline, and nonlinear damage rules exist for critical applications [Level B; Miner D43-B16, Dowling D43-B46].

**Rainflow counting** converts a variable-amplitude stress history into the cycle-by-cycle (range, mean) pairs that Miner/Paris need. The ASTM E1049 standard (B25) defines the procedure: rearrange the history to start at the highest peak, then count closed hysteresis loops by the three-point rule — a range is counted when the third point closes a loop of smaller or equal range. Downing & Socie (B96) simplified this to a four-point algorithm that is now the industrial standard. Rainflow is not a fatigue model itself — it is the preprocessing that makes variable-amplitude data usable by the S–N or da/dN models [Level A as standard; B25, B96].

**Worked example — Basquin life with Goodman correction (real numbers).** A steel shaft sees σ_max = 500 MPa, σ_min = 100 MPa (σ_a = 200 MPa, σ_m = 300 MPa, R = 0.2). Material: σ'_f = 1200 MPa, b = −0.10 (Level C representative values for a medium-carbon steel). Goodman correction: allowable σ_a at this σ_m satisfies σ_a/S_e + σ_m/S_ut = 1. With S_ut = 800 MPa and estimated S_e = 400 MPa (0.5·S_ut, Level C): allowable σ_a = S_e·(1 − σ_m/S_ut) = 400·(1 − 300/800) = 400·0.625 = 250 MPa. Since applied σ_a = 200 < 250 MPa, the design is within the Goodman line. For life: use Basquin in terms of σ_a vs N_f — σ_a = σ'_f·N_f^b → N_f = (σ_a/σ'_f)^(1/b) = (200/1200)^(1/−0.10) = (0.1667)^(−10) = (1/0.1667)^10 = 6^10 ≈ 6.05×10⁷ cycles. **Unit check:** σ_a, σ'_f, S_e, S_ut all in MPa ✓; exponents dimensionless; N_f in cycles ✓. Interpretation: ~60 million cycles at this stress amplitude — typical of HCF regime where Basquin applies; the Goodman check confirms the mean stress is not the limiting factor, but the actual life must be verified against the S–N curve at the corrected stress, and Marin factors would reduce S_e further for the real shaft geometry [Level B for method; material constants Level C].

**Figure 5.5.1 (schematic, to be rendered):** three-panel fatigue catalog — (a) S–N curve with Basquin line and endurance-limit plateau; (b) ε–N curve showing elastic and plastic strain components; (c) da/dN–ΔK curve with Region I (threshold), II (Paris), III (fracture) labeled. Caption: "The fatigue catalog spans three regimes: stress-life for HCF, strain-life for LCF, and crack-growth for damage tolerance — they are not interchangeable." Evidence level: schematic; curves Level A/B.

---

## Boundary note and hand-off

**Part 4 is complete** (§§4.1–4.10): the engineering mathematics toolkit, ODEs and modal/transfer-function analysis, Fourier/FFT, probability and SPC, dimensional analysis and similitude, FEA usage, optimization, numerical methods, GUM uncertainty, and condition-monitoring signal processing. **Part 5 Part A is complete** (§§5.1–5.5): conservation principles in control volumes, Coulomb friction and its limits, Hertz contact equations, Archard wear law, and the fatigue equation catalog (Basquin, Coffin–Manson, Marin, Goodman/Soderberg/Gerber, Paris, Miner, rainflow). **Part 5 Part B** (§§5.6–5.18) remains for Inst-06: fracture mechanics, creep, corrosion, solidification, welding, turbomachinery, pumps/heat exchangers, vehicle dynamics, rotor dynamics, reliability equations, machine-tool equations, and the master equation catalog table.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        43 — Applied Physics
CURRENT DOCUMENT ID:   PHYS-D43
CURRENT PART:          4 (COMPLETE — all §§4.1–4.10 delivered);
                       Part 5 in progress — Part A done (§§5.1–5.5)
CURRENT CHAPTER:       Part 5 Part B boundary
COMPLETED SECTIONS:    Part 1 (§§1.1–1.8); Part 2 complete (§§2.1–2.12);
                       Part 3 complete (§§3.1–3.14); Part 4 complete
                       (§§4.1–4.10); Part 5 §§5.1–5.5
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §§5.6–5.18 (13 sections); Part 6 §§6.1–6.20;
                       Part 7 §§7.1–7.23; Part 8 per TOC; Parts 9–15 per TOC
APPROXIMATE WORD COUNT: TBD cumulative (6,944 + 7,392 + 6,977 + 7,879 + TBD)
                       of 75,000 target
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md [D43-B1–B110]; worked examples
                       use pipe-flow head loss h_L=f(L/D)V²/2g, journal
                       bearing friction torque T=μWr, Hertz sphere-on-flat
                       a=[3PR/4E*]^(1/3) p0=3P/2πa², Archard V=kWL/H,
                       Basquin+Goodman fatigue life, Weibull/normal CI,
                       GUM uncertainty propagation P=VI
EQUATIONS DOCUMENTED:  stress tensor σ_ij, Mohr's circle, principal stresses
                       (eigenvalues); m·ẍ+c·ẋ+k·x=F(t), ω_n=√(k/m),
                       ζ=c/(2√km), ω_d=ω_n√(1−ζ²), Q≈1/(2ζ); H(ω) transfer
                       function, FRF; PSD/FFT/Δf=f_s/N, Nyquist f_s/2;
                       Weibull F(t)=1−exp[−(t/η)^β]; Cp=(USL−LSL)/6σ,
                       Cpk=min[(USL−μ)/3σ,(μ−LSL)/3σ]; Buckingham π groups
                       (Q/ND³, gH/N²D², P/ρN³D⁵, Re, Eu, Fr, Ma, N_s,
                       λ_tip, St); FEA K·u=F, K_e=∫BᵀDB dV, Kφ=ω²Mφ;
                       SIMP E(ρ)=ρ^pE_0, p≈3–4; GUM u_c²=Σ(∂f/∂x_i)²u²(x_i),
                       U=ku_c; Bernoulli with losses p/ρg+V²/2g+z=const+h_L,
                       h_L=KV²/2g, Δp=ρgh_L; Coulomb F_f=μN, Stribeck μ(ηN/P);
                       Hertz a=[3PR/4E*]^(1/3), p0=3P/(2πa²), line-contact
                       b=√(4PR/πLE*); Archard V=kWL/H, Lundberg–Palmgren
                       L∝P^(−p); Basquin σ_a=σ'_f N_f^b; Coffin–Manson
                       ε_a=ε'_f N_f^c+(σ'_f/E)N_f^b; Marin S_e=Πk_i·S'_e;
                       Goodman/Soderberg/Gerber mean-stress lines; Paris
                       da/dN=C(ΔK)^m; Miner D=Σn_i/N_fi; rainflow ASTM E1049
IMPORTANT CONCEPTS ESTABLISHED: Voigt notation; complex phasor harmonic
                       response; modal decomposition/eigenproblem Kφ=ω²Mφ;
                       Campbell diagram; PSD/FFT/windowing/aliasing/leakage;
                       normal/Weibull/lognormal distributions; confidence
                       intervals/t-distribution; DOE/SPC/Cpk/Western Electric
                       rules; Buckingham π for pumps/fans; specific speed/
                       tip-speed ratio/Strouhal; FEA weak form/element types/
                       mesh convergence/BC fidelity/V&V; SIMP topology
                       optimization/adjoint sensitivity/Pareto front; explicit
                       vs implicit time integration/DAE/penalty-Lagrange-
                       augmented-Lagrangian contact; Type A/B uncertainty/
                       sensitivity coefficients/Monte Carlo propagation/
                       traceability; envelope analysis/order tracking/cepstrum/
                       OMA; control volume/steady-flow energy equation/
                       Bernoulli with losses/loss coefficients; Coulomb
                       friction limits/Stribeck regimes/stick-slip; Hertz
                       circular vs line contact/subsurface τ_max≈0.31p0 at
                       0.48a; Archard k system-dependence/Lundberg–Palmgren;
                       HCF vs LCF vs crack-growth regimes; Marin factors/
                       Goodman-Soderberg-Gerber/R-ratio/Paris threshold/
                       Miner non-conservatism/rainflow preprocessing
CROSS-REFERENCES CREATED: D03 (authoritative mathematics), D04 (metrology/
                       uncertainty), D09 (contact theory, elasticity), D42
                       (numerical methods/V&V), D01/D02 (dynamics fundamentals)
UNRESOLVED RESEARCH QUESTIONS: New flag for Part 15 bibliography expansion:
                       Buckingham (1914) π-theorem primary source; Nyquist/
                       Shannon sampling primary; ODE integrator references
                       (Hairer & Wanner); ASTM E1049 rainflow standard is
                       cited (B25) but the Downing–Socie algorithm paper
                       (B96) is also cited — verify edition details; Goodman
                       diagram historical attribution (Goodman 1899 vs later
                       formulations); Soderberg vs Goodman conservatism
                       literature; rainflow-counting software validation
                       references. Prior flags carried forward: ~50–60
                       uncited-but-discussed topics from Inst-01–04 (see
                       Inst-04 continuity record); Newcomen efficiency Level C;
                       Whitney priority Level B/C; Gilbreth "Fatigue Study"
                       1919 title; TOC installment-table reallocation pending
KNOWN ERRORS REQUIRING REVIEW: none new; Inst-01–04 open items carried
                       forward (Newcomen efficiency Level C; Whitney priority
                       Level B/C; Gilbreth title; TOC installment-table
                       reallocation still pending — TOC line 15 still says
                       Inst-05 = 10,500 w but actual delivered ~TBD; Part 4
                       and Part 5A completed as specified)
EXACT NEXT GENERATION TASK: Write PHYS-D43-Inst-06.md — Part 5 Part B
                       (§§5.6–5.18 per TOC lines 86–98): fracture mechanics
                       equations (K_I=Yσ√πa, G=K²/E′, J-integral, K_Ic);
                       creep equations (Norton, Larson–Miller, Monkman–Grant,
                       creep-fatigue interaction); corrosion electrochemistry
                       (mixed potential, Tafel, Evans diagrams, Faraday's
                       law); solidification equations (Stefan condition,
                       Scheil, G/R, hot-tearing criteria); welding heat flow
                       (Rosenthal, cooling time, HAZ peak temperature);
                       turbomachinery equations (Euler turbine equation,
                       velocity triangles, isentropic efficiency, stage
                       loading, De Haller); pump/fan/compressor equations
                       (affinity laws, specific speed, cavitation number);
                       heat exchanger equations (effectiveness–NTU, LMTD,
                       U); vehicle dynamics equations (bicycle model,
                       slip-angle tire model, weight transfer, quarter-car);
                       rotor dynamics equations (Jeffcott rotor, unbalance
                       response, critical speed, gyroscopic moment, Campbell
                       diagram); reliability equations (Weibull β/η,
                       exponential failure, MTBF/availability, safety factor
                       vs partial factors); machine tool equations (Taylor
                       VTⁿ=C, specific cutting energy, MRR=V·f·d); and the
                       §5.18 master equation catalog table with symbols,
                       units, validity, Level tags. Estimated remaining
                       Part 5 words per TOC: ~4,000–4,500.
```
