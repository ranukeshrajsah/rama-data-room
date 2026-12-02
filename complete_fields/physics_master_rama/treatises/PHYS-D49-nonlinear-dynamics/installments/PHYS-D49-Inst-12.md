---
title: "PHYSICS DOMAIN 49 — NONLINEAR DYNAMICS AND CHAOS THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D49-nonlinear-dynamics/installments/PHYS-D49-Inst-12.md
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
actual_word_count: "9,819 (verified by wc -w, 2026-11-24;"
---
# PHYSICS DOMAIN 49 — NONLINEAR DYNAMICS AND CHAOS THEORY

```
DOCUMENT ID:            PHYS-D49
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          49
DOMAIN TITLE           : Nonlinear Dynamics and Chaos Theory
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      9,819 (verified by wc -w, 2026-11-24;
                        cumulative 96,097 — see SESSION CONTINUITY
                        RECORD; over the ~5,000–7,000 band because
                        Parts 13–15 are delivered as dense
                        tables/lists, which inflate wc -w relative to
                        prose)
COMPLETION STATUS:      PROSE COMPLETE — Installments 1–12 delivered;
                        audit stage pending
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Parts 1–12 of this treatise: phase space and
                        attractors, bifurcations and routes to chaos,
                        KAM/Aubry–Mather/Nekhoroshev machinery,
                        ergodic theory and thermodynamic formalism,
                        Lyapunov spectra and fractal dimensions,
                        quantum chaos, synchronization, control,
                        many-body/frontier topics, comparative analysis,
                        and open-problem frontier map
PRIMARY SUBJECTS:       Reference and technical archive (glossary,
                        equation/symbol indices, constants, units,
                        timeline, scientists, datasets, classifications);
                        critical scientific synthesis (achievements,
                        explanatory power, validation, limitations,
                        conceptual issues, transformations,
                        interdisciplinary relations, future directions);
                        research bibliography and source archive with
                        gap-closure reconciliation
RELATED DOMAINS:        PHYS-D01, D02, D03, D07, D08, D20, D24, D26, D30,
                        D31, D35, D36, D37, D38, D39, D42, D45, D46, D47,
                        D48, D50
MATHEMATICAL REQUIREMENTS: Reference-level familiarity with all
                        machinery developed in Parts 3–6 and 10
EXPERIMENTAL REQUIREMENTS: None assumed; experimental literature
                        summarized in Part 8
PRIMARY SOURCES:        plan/BIBLIOGRAPHY.md #1–#139 (verified);
                        flagged-secondary primaries consolidated in
                        §15.2
SECONDARY SOURCES:      Same verified secondary base as Parts 1–12
                        (Strogatz #72/#73; Schuster #53; Ott #54;
                        Cvitanović #45/#98/#102; Hilborn #82;
                        Lichtenberg & Lieberman #79; Alligood, Sauer &
                        Yorke #50; Katok & Hasselblatt #76;
                        Guckenheimer & Holmes #67; Kuznetsov #49;
                        Argyris et al. #51; Hairer et al. #133;
                        Temam #134; Wiggins #94/#95; de la Llave
                        #46/#92; Kuramoto #75; Pikovsky, Rosenblum &
                        Kurths #74; Haake #84; Stockmann #85;
                        Casati & Chirikov #83; Tabor #80;
                        Kadanoff #60; Ruelle #61; Eckmann & Ruelle
                        #34; Moon #44; Thompson & Stewart #52;
                        Glendinning #71; Verhulst #86; Gilmore &
                        Lefranc #87; Chirikov #90; Bergé, Pomeau &
                        Vidal #81; Arnold #64/#65/#66)
KNOWN LIMITATIONS:      Parts 13–15 delivered in compressed form per
                        target-revision directive; glossary given as
                        curated term–definition tables (~240 terms)
                        rather than full prose entries; bibliography
                        consolidated by reference to
                        plan/BIBLIOGRAPHY.md keys #1–#139 plus a
                        consolidated flagged-secondary primary list
                        (§15.2); ~578-word cumulative discrepancy
                        and §10.13 scope addition formally reconciled
                        in §15.3; formal target revision to
                        ~96,000–100,000 recommended (actual delivery
                        96,097 words)
NEXT INSTALLMENT:       NONE — treatise prose complete; next stage is
                        the independent audit per standards/AUDIT_PROMPT.md
                        → audit/PHYS-D49_AUDIT.md
```

**Installment:** 12 (final) · **Parts covered:** Parts 13–15 — reference & technical archive (§13.1–13.10), critical scientific synthesis (§14.1–14.10), research bibliography & source archive (§15.1–15.4) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2.

**Close-out note.** This installment completes the fifteen-part treatise structure. Parts 13–15 are delivered in compressed archival form, consistent with the TOC allocation (Parts 13–15 ≈ 6,750 words of the 75,000 plan) and the documented target-revision directive carried since Inst-11. All citations resolve to `plan/BIBLIOGRAPHY.md` keys #1–#139 or the flagged-secondary convention (§15.2); nothing is fabricated. Uncertain numerical values are tagged (Level C/D).

---

# PART 13 — REFERENCE AND TECHNICAL ARCHIVE

The archive is organized as lookup tables: each entry gives the canonical form used in Parts 1–12, its meaning, and the section where it is developed. Where a quantity is dimensionless (the norm for maps and normalized criteria) this is stated explicitly.

## 13.1 Glossary

### 13.1.1 Phase-space terms

| Term | Meaning (as used in this treatise) |
|---|---|
| Phase space | The state space of a dynamical system; each point is a complete state (§1.2.1, §3.1) |
| State vector | Coordinates x(t) ∈ ℝⁿ specifying the instantaneous state |
| Flow | Continuous-time dynamics φ_t generated by ẋ = f(x) (§3.2) |
| Map | Discrete-time dynamics x_{n+1} = F(x_n) (§3.2) |
| Poincaré map | Return map on a transversal section; reduces flow to a map (§3.2, §5.8) |
| Trajectory / orbit | A single solution curve in phase space |
| Fixed point | Map fixed point or flow equilibrium: F(x*) = x* / f(x*) = 0 |
| Periodic orbit | Closed orbit of period p; corresponds to period-p map orbit |
| Invariant set | Set mapped onto itself by the dynamics |
| Limit set | ω-limit (or α-limit) set of a trajectory |
| ω-limit set | Accumulation set as t → +∞; contains the attractor |
| Basin of attraction | Set of initial conditions converging to an attractor (§3.5) |
| Basin boundary | Separatrix-like set partitioning basins; often fractal (§3.5) |
| Attractor | Forward-invariant set attracting a neighborhood of initial conditions (§3.4) |
| Repeller | Time-reversed attractor; repels nearby trajectories |
| Chaotic saddle | Non-attracting invariant set with chaotic dynamics; governs transients (§7.x, §10.4) |
| Strange attractor | Attractor with fractal (non-integer) dimension (§3.4) |
| Saddle-node | Bifurcation creating/annihilating fixed-point pairs (§6.1) |
| Transcritical / pitchfork | Symmetry-related fixed-point bifurcations (§6.1) |
| Hopf bifurcation | Fixed point → limit cycle at imaginary eigenvalue pair (§6.1) |
| Period-doubling cascade | Feigenbaum route: period 2ⁿ → chaos via flip bifurcations (§7.1) |
| Torus bifurcation | Neimark–Sacker/secondary Hopf: fixed point → invariant circle |
| Crisis | Abrupt attractor change at parameter threshold; interior/boundary/intermittent types (§7.1) |
| Bifurcation | Qualitative change in phase portrait at critical parameter value (§3.11) |
| Codimension | Number of parameters needed to unfold a bifurcation (§6.1) |
| Normal form | Simplest representative of a bifurcation class under coordinate change (§6.1) |
| Universal unfolding | Minimal parameter family capturing all nearby behaviors (§6.1) |
| Center manifold | Invariant manifold tangent to center eigenspace; governs bifurcation (§4.3) |
| Stable / unstable / center manifold | Manifolds of trajectories converging to / diverging from / neither (§4.3) |
| Separatrix | Boundary between qualitatively different orbit types (e.g., libration vs rotation) |
| Homoclinic orbit | Orbit asymptotic to the same fixed point in both time directions |
| Heteroclinic orbit | Orbit connecting two different invariant sets |
| Homoclinic tangle | Intersection web of stable/unstable manifolds → symbolic chaos (§2.2) |
| Transient chaos | Finite-duration chaotic behavior before settling to attractor (§7.1) |
| Riddled basin | Basin interwoven fractally with another basin at positive measure (§3.5) |
| Wada basin | Boundary where three or more basins meet (§3.5; #27) |
| Multistability | Coexistence of multiple attractors for one parameter set |
| On-off intermittency | Bursts of chaos near an invariant manifold embedded in chaotic set (§7.1) |
| Eyelet intermittency | Type related to noise-amplified chaotic transients (§7.1) |
| Chaotic scattering | Chaotic transient dynamics in open systems; fractal exit-time distributions (§7.1) |

### 13.1.2 Chaos and bifurcation terms

| Term | Meaning |
|---|---|
| Chaos (Devaney) | Sensitive dependence + topological transitivity + dense periodic orbits (§3.6) |
| Sensitive dependence on initial conditions | Nearby trajectories diverge exponentially, rate ~λ₁ |
| Lyapunov time | t* ~ λ₁⁻¹ ln(1/ε); horizon of practical predictability (§1.3.2) |
| Lyapunov exponent λᵢ | Mean exponential rate of separation in direction i (§3.7) |
| Finite-time Lyapunov exponent | λᵢ computed over finite window; fluctuates in nonuniform systems (§3.7) |
| Lyapunov spectrum | Ordered set {λ₁ ≥ λ₂ ≥ … ≥ λ_d} (§3.7) |
| Largest Lyapunov exponent | λ₁ > 0 is the standard chaos diagnostic |
| Kaplan–Yorke dimension | D_L = j + (Σ_{i≤j} λᵢ)/|λ_{j+1}|; conjectured attractor dimension (#40) |
| KS entropy h_KS | Kolmogorov–Sinai entropy; asymptotic information production rate (§4.9) |
| Topological entropy h_top | Supremum over invariant measures of metric entropy (§4.9) |
| Pesin formula | h_μ = Σ_{λᵢ>0} λᵢ for SRB measures (#18) |
| Correlation dimension D₂ | Scaling exponent of correlation sum C(r) ~ r^{D₂} (#41/#124) |
| Box-counting dimension | N(ε) ~ ε^{-D}; standard fractal dimension (§4.7) |
| Hausdorff dimension | Measure-theoretic fractal dimension (§4.7) |
| Information dimension | Entropy-based fractal dimension (§4.7) |
| Lyapunov dimension | Same object as Kaplan–Yorke dimension |
| Fractal | Set with non-integer dimension / self-similar structure at all scales (§3.9) |
| Self-similarity | Invariance under scale transformation (exact or statistical) |
| Strange attractor | Attractor with fractal dimension (§3.4) |
| Strange nonchaotic attractor | Fractal attractor with λ_max ≤ 0; quasiperiodically forced (#135) |
| Hyperchaos | Attractor with ≥2 positive Lyapunov exponents (§10.9) |
| Extensive chaos | Chaos whose entropy/dimension scale with system size (→D50) (§10.10) |
| Feigenbaum δ | Universal period-doubling ratio ≈ 4.6692016091… (#15/#16) |
| Feigenbaum α | Universal spatial-scaling ratio ≈ 2.502907875… (#15/#16) |
| Feigenbaum universality | Metric universality of period-doubling across unimodal maps (§6.1) |
| Universality class | Set of systems sharing the same critical exponents |
| Shadowing lemma | Pseudo-orbits are shadowed by true orbits (hyperbolic systems) (§10.4) |
| Structural stability | Robustness of phase portrait under perturbation; fails for chaotic systems (§11.1) |
| Axiom A | Smale's uniform-hyperbolicity-plus-density axiom for basic sets (#11) |
| Uniform hyperbolicity | Invariant splitting into expanding/contracting directions with uniform rates |
| Anosov system | Uniformly hyperbolic system on a compact manifold (§11.2) |
| Nonhyperbolicity | Absence of uniform splitting; generic for physical attractors (§10.4) |
| Newhouse phenomenon | Persistence of homoclinic tangencies → infinitely many sinks (#94; §10.4) |
| Wild hyperbolic set | Hyperbolic set supporting infinitely many sinks (§10.4) |
| SRB measure | Natural invariant measure smooth along unstable directions (#19/#20) |
| Natural measure | SRB measure as selected by typical initial conditions |
| Invariant measure | Measure preserved by the dynamics (§4.4) |
| Ergodicity | Time averages = space averages for almost all initial conditions (§4.4) |
| Mixing | Correlations decay to zero; stronger than ergodicity (§4.4) |
| K-automorphism / Kolmogorov system | Strongest statistical property; Bernoulli-like decay of correlations (§4.4) |
| Bernoulli system | Maximally random symbolic dynamics (§4.6) |
| Exactness | Mixing strengthened; tail σ-algebra trivial (§4.4) |
| Birkhoff ergodic theorem | Time average of integrable f exists and equals space average a.e. (#4/#5) |
| Poincaré recurrence | Almost every point returns arbitrarily close to its initial state (#1–#3) |
| Metric entropy | Measure-theoretic entropy h_μ (§4.9) |
| Brudno's theorem | KS entropy = algorithmic complexity growth rate of typical trajectory (#120) |
| Pesin theory | Dimension/entropy formulas for nonuniformly hyperbolic systems (#18) |
| Symbolic dynamics | Coding trajectories by symbol sequences (§4.6) |
| Shift space | Space of bi-infinite symbol sequences under shift map (§4.6) |
| Subshift of finite type | Symbolic system with finite forbidden-word list; Markov dynamics (§4.6) |
| Markov partition | Partition whose elements map across partition boundaries in a controlled way (§4.6) |
| Horseshoe | Smale's hyperbolic invariant Cantor set with full-shift dynamics (#11) |
| Full shift | Symbolic dynamics allowing all symbol sequences |
| Thermodynamic formalism | Pressure/partition-function machinery for invariant measures (#20) |
| Pressure | Variational functional generalizing topological entropy (#20) |
| Equilibrium state | Measure maximizing pressure for a given potential (#20) |
| Koopman operator | Composition operator U_t f = f ∘ φ_t acting on observables (#116–#118) |
| Perron–Frobenius operator | Pushforward of densities; adjoint of Koopman (#119 context) |
| Ulam's method | Finite-rank discretization of Perron–Frobenius operator (#123) |
| DMD | Dynamic mode decomposition: Koopman spectral estimation from data (#128–#131) |
| SINDy | Sparse identification of nonlinear dynamics (#132) |
| Reservoir computing | Fixed random recurrent network + trained readout for dynamics prediction (§10.13) |
| Variational principle | h_μ = sup over partitions of entropy rate; links entropy and pressure (#20) |

### 13.1.3 Hamiltonian chaos terms

| Term | Meaning |
|---|---|
| Hamiltonian system | Conservative dynamics from H(q,p); preserves phase volume (§4.11) |
| Liouville theorem | Phase-space volume preserved by Hamiltonian flow |
| Symplectic map | Area/volume-preserving map with symplectic structure (§4.11) |
| Action–angle variables | Canonical coordinates (I,θ) linearizing integrable Hamiltonian systems (§4.11) |
| Integrable system | System with as many independent conserved quantities as DOF |
| KAM theorem | Most invariant tori persist under small perturbations (#6/#7/#8) |
| Diophantine condition | Irrationality condition on frequency vector required by KAM |
| Brjuno condition | Optimal arithmetic condition for circle diffeomorphisms (#37) |
| Cantorus | Remnant of broken KAM torus; Cantor-set cross-section (§6.4) |
| Stochastic layer | Chaotic region near separatrix from resonance overlap (#9) |
| Resonance overlap | Chirikov criterion K ≳ 1 for global chaos onset (#9) |
| Standard map | Chirikov's kicked-rotor map; paradigm of Hamiltonian chaos (#5.8) |
| Arnold tongues | Parameter regions of phase locking in driven systems (§5.8) |
| Devil's staircase | Fractal plateau structure of rotation number vs parameter (§7.4) |
| Arnold diffusion | Slow drift along resonance web in action space (#10) |
| Nekhoroshev estimate | Exponential stability-time bound ~exp(c/ε^a) for near-integrable systems (#23) |
| Separatrix splitting | Exponentially small splitting of homoclinic loops under perturbation (§6.4) |
| Melnikov function | First-order criterion for separatrix splitting/homoclinic chaos (§5.7) |
| Aubry–Mather theory | Existence of minimizing orbits/cantori for twist maps (#21) |
| Twist map | Area-preserving map with twist condition ∂θ'/∂I ≠ 0 (§4.11) |
| NHIM | Normally hyperbolic invariant manifold; organizing center for transport (§10.5, #95) |
| Lobe dynamics | Transport across NHIMs via lobes formed by stable/unstable manifolds (§10.5) |
| Resonance web | Network of resonances enabling Arnold diffusion (#10) |
| Small divisors | Near-resonant denominators obstructing perturbation series (§2.5) |
| Parametric resonance | Instability from periodic parameter modulation (Mathieu equation) (§7.3) |
| Mathieu equation | ẍ + [δ + ε cos(2t)]x = 0; paradigm of parametric instability (§7.3) |
| Birkhoff islands | Stable island chains in chaotic seas around periodic orbits (§7.3) |
| Sticky orbits | Trajectories trapped near regular regions for long times (§7.3) |
| Adiabatic invariant | Approximate conserved quantity under slow parameter change (§7.3) |

### 13.1.4 Ergodic and operator terms

| Term | Meaning |
|---|---|
| Ergodic theorem | Birkhoff/Khinchin theorems equating time and space averages (#4/#5) |
| Measure-preserving system | Dynamics preserving a probability measure (§4.4) |
| SRB / natural measure | Physically selected invariant measure (#19/#20) |
| Transfer operator | Perron–Frobenius / Koopman operator formalism (§4.5) |
| Spectral gap | Separation between leading and subleading operator eigenvalues (§10.2) |
| Decay of correlations | Rate at which observables decorrelate (§4.4) |
| Pesin entropy formula | h_μ equals sum of positive Lyapunov exponents (#18) |
| Lyapunov–Kaplan–Yorke dimension | Dimension conjecture relating spectrum to fractal dimension (#40) |
| Algorithmic complexity | Brudno link between entropy and trajectory complexity (#120) |

### 13.1.5 Quantum chaos terms

| Term | Meaning |
|---|---|
| Quantum chaos | Study of quantum signatures of classical chaos (no quantum sensitive dependence) (§11.5) |
| Bohigas–Giannoni–Schmit conjecture | Chaotic systems show Wigner–Dyson level statistics (§5.12) |
| Level repulsion | Eigenvalue spacing statistics of chaotic vs integrable systems (§7.5) |
| Poisson statistics | Integrable-system level spacing distribution |
| Wigner–Dyson distribution | Random-matrix spacing law for chaotic spectra (§5.12) |
| Spectral form factor | |Tr e^{-iHt}|²; bridge between RMT and periodic orbits (§10.1) |
| Gutzwiller trace formula | Semiclassical spectral sum over classical periodic orbits (#33) |
| Periodic-orbit theory | Semiclassical quantization via classical orbits (#33) |
| Cycle expansion | Curvature-ordered resummation of orbit sums (§10.1) |
| Dynamical zeta function | Fredholm determinant organizing periodic orbits (§10.1) |
| Quantum scar | Enhanced eigenfunction density along unstable periodic orbits (#137) |
| Dynamical localization | Suppression of classical diffusion in quantum kicked rotor (§7.5) |
| Ehrenfest time | t_E ~ λ⁻¹ ln(1/ħ); semiclassical validity horizon (§12.2) |
| ETH | Eigenstate thermalization hypothesis linking spectra to thermalization (§11.6) |
| OTOC | Out-of-time-order correlator ⟨W(t)V W(t)V⟩; operator-growth diagnostic (§10.1, §12.8) |
| Scrambling | Spread of quantum information across degrees of freedom (§12.8) |
| Quantum Lyapunov exponent | λ_L from OTOC growth; conjectured bound 2πk_BT/ħ (Level C/D; flagged MSS) |
| Many-body localization | Failure of ETH/ergodicity in disordered quantum systems (flagged Basko–Aleiner–Altshuler) |
| Many-body scar | Weakly entangled eigenstate embedded in chaotic spectrum (Turner et al., flagged; #136-adjacent) |
| SYK model | Sachdev–Ye–Kitaev solvable many-body chaotic model (flagged) |
| Holographic chaos | Scrambling–black-hole duality connection (→D46/D47; flagged) |
| Random matrix theory | Statistical theory of spectra; Wigner–Dyson laws (§10.1) |

### 13.1.6 Control and synchronization terms

| Term | Meaning |
|---|---|
| Synchronization | Adjustment of rhythms of coupled oscillators to common behavior (§7.4) |
| Phase locking | Constant phase difference between oscillators |
| Arnold tongue | Wedge-shaped region of synchronization in parameter space (§5.8) |
| Kuramoto model | Paradigmatic coupled-oscillator model with order parameter (#75) |
| Order parameter | Kuramoto r = |⟨e^{iθ}⟩|; measures coherence (§5.9) |
| Master stability function | MSF: transverse-stability criterion for synchronized states (§10.7) |
| Ott–Antonsen ansatz | Exact low-dimensional reduction of Kuramoto-type models (§10.7) |
| Chimera state | Coexistence of coherent and incoherent domains in identical oscillators (#136) |
| Explosive synchronization | Abrupt first-order-like sync transition in scale-free networks (flagged) |
| Pecora–Carroll method | Drive-response synchronization when conditional Lyapunov exponents < 0 (#31) |
| OGY method | Ott–Grebogi–Yorke targeting of unstable periodic orbits (#25) |
| Pyragas control | Delayed self-feedback stabilization (#32) |
| Chaos control | Deliberate modification of chaotic dynamics for stabilization/suppression (§10.8) |
| Chaotic masking | Secure communication via chaotic carrier masking (§9.3) |
| Chaos-based RNG | Pseudorandom number generation from chaotic maps (§9.4) |

## 13.2 Equation index

Grouped by system class; symbols defined at §5 and reused throughout. Dimensions given where non-dimensionless.

### 13.2.1 Governing equations and canonical models

| Equation / model | Form (canonical) | Section |
|---|---|---|
| Lorenz system | ẋ = σ(y−x), ẏ = x(ρ−z)−y, ż = xy−βz; σ=10, β=8/3, ρ=28 | §5.1, §7.2 |
| Hénon map | x′ = 1−ax²+y, y′ = bx; a=1.4, b=0.3 | §5.1, §7.2 |
| Logistic map | x_{n+1} = rx_n(1−x_n); r∈[0,4] | §5.1, §7.1 |
| Circle map | θ_{n+1} = θ_n + Ω − (K/2π)sin 2πθ_n | §5.8 |
| Standard (Chirikov) map | p′ = p + K sin θ, θ′ = θ + p′ (mod 2π) | §5.8 |
| Rössler system | ẋ = −y−z, ẏ = x+ay, ż = b+z(x−c) | §5.1, §7.2 |
| Duffing oscillator | ẍ + δẋ − x + x³ = γ cos ωt | §5.1 |
| Pendulum | θ̈ + (g/L) sin θ = 0 (+ driving/damping variants) | §5.1, §11.1 |
| Lotka–Volterra | ẋ = αx−βxy, ẏ = δxy−γy | §5.1, §7.9 |
| Mackey–Glass | ẋ = −x + a x(t−τ)/(1+x(t−τ)ⁿ) | §5.1, §10.9 |
| Ikeda map | z_{n+1} = a + b z_n exp(iκ − i|z_n|²/2) | §5.1, §7.2 |
| Chua circuit | ẋ = α(y−x−f(x)), ẏ = x−y+z, ż = −βy | §5.1, §7.8 |
| Kuramoto model | θ̇ᵢ = ωᵢ + (K/N)Σⱼ sin(θⱼ−θᵢ) | §5.9, §7.4 |
| BZ reaction (Oregonator) | Three-variable CSTR kinetics (Field–Noyes/FKN; flagged primaries) | §7.8 |
| Three-body / N-body | Newtonian gravitational flow; Poincaré formulation (#1) | §2.1–2.2 |

### 13.2.2 Criteria, formulas and dimension definitions

| Quantity | Definition / formula | Section |
|---|---|---|
| Pesin entropy formula | h_μ = Σ_{λᵢ>0} λᵢ | §5.3 |
| Kaplan–Yorke dimension | D_L = j + (Σ_{i=1}^{j}λᵢ)/|λ_{j+1}| | §5.4 |
| Correlation dimension | C(r) ~ r^{D₂}; C(r)=lim N⁻²ΣΘ(r−|xᵢ−xⱼ|) | §5.4 |
| Box-counting dimension | D₀ = lim_{ε→0} ln N(ε)/ln(1/ε) | §4.7 |
| Feigenbaum recursion | f_{n+1}(x) = −α f_n²(−x/α)+const form; δ, α universal | §5.5 |
| KAM nondegeneracy | det(∂ω/∂I) ≠ 0 plus Diophantine |ω·k| ≥ γ|k|^{-τ} | §5.6 |
| Chirikov overlap | Stochasticity parameter K ≳ 1; critical K ≈ 0.9716 for standard map | §5.6, §5.8 |
| Melnikov function | M(t₀)=∫ f₀∧g dt along unperturbed separatrix; simple zeros → chaos | §5.7 |
| OGY control map | x_{n+1} = x* + λ_u(x_n−x*) adjusted by parameter kick δp_n | §5.10, §10.8 |
| Pyragas feedback | ẋ = f(x) + K[x(t) − x(t−T)] | §5.10, §10.8 |
| Pecora–Carroll condition | All conditional Lyapunov exponents < 0 → synchronization | §5.11 |
| Gutzwiller trace formula | ρ(E) ∼ Σ_PO A_PO cos(S_PO/ħ − πμ_PO/2) | §5.12 |
| OTOC | C(t)=⟨W(t)V(0)W(t)V(0)⟩; early growth ~ e^{2λ_L t} | §5.12, §12.8 |
| Wigner surmise | P(s) = (πs/2)e^{−πs²/4} (GOE) | §5.12 |
| Finite-time Lyapunov | λᵢ(t,T) = (1/T) ln|δxᵢ(T)|/|δxᵢ(0)| | §3.7 |
| Kaplan–Yorke sum rule | Σ λᵢ = ⟨∇·f⟩ (dissipative contraction rate) | §5.2 |

### 13.2.3 Quantum-chaos formulas

| Quantity | Definition | Section |
|---|---|---|
| Spectral form factor | g(t)=|Tr e^{−iHt}|²; early-time decay, late-time plateau/RMT ramp | §10.1 |
| Level-spacing distribution | P(s) Poisson (integrable) vs Wigner–Dyson (chaotic) | §7.5 |
| Scar intensity | Enhanced |ψ_n(q)|² along unstable periodic orbit q_PO(t) | §7.5, §12.2 |
| Ehrenfest time | t_E ≈ (1/λ₁) ln(1/ħ_eff) | §12.2 |
| Butterfly/Lyapunov bound | λ_L ≤ 2π k_B T/ħ (Level C/D; flagged MSS) | §12.8 |
| ETH ansatz | ⟨E_n|O|E_m⟩ ≈ O(E)δ_nm + e^{−S/2} f_O(E,ω) R_nm | §11.6 |

## 13.3 Symbol index

| Symbol | Canonical meaning in this treatise |
|---|---|
| x, x(t) | State vector / trajectory in phase space |
| f(x) | Vector field (continuous dynamics) |
| F(x) | Map (discrete dynamics) |
| φ_t | Flow map |
| λᵢ, λ₁ | Lyapunov exponents (i-th; largest) |
| λ (unsubscripted) | Generic Lyapunov exponent or map parameter (context) |
| δ | Feigenbaum period-doubling constant (§5.5); also detuning/parameter |
| α | Feigenbaum scaling constant; also damping coefficient (Rössler/Duffing) |
| γ | Golden mean (1+√5)/2; also damping (Duffing) |
| σ | Lorenz parameter; phase-locking parameter; also Shannon entropy symbol |
| ε | Small perturbation parameter; also finite-time exponent shorthand |
| μ | Floquet/Rössler parameter; also invariant measure μ in entropy formulas |
| ν | Rotation number |
| ρ | Lorenz parameter; also phase-space density |
| τ | Delay time (Mackey–Glass); also Diophantine exponent |
| ω, ωᵢ | Angular frequency; natural frequencies (Kuramoto) |
| K | Stochasticity/coupling parameter (standard map, Kuramoto) |
| D, D₀, D₂, D_L | Dimensions (box-counting, correlation, Lyapunov–Kaplan–Yorke) |
| h, h_KS, h_top | Entropies (KS, topological) |
| T | Map iteration; also delay period in Pyragas feedback |
| U_t, U | Koopman operator (U_t f = f∘φ_t) |
| P, ℒ | Perron–Frobenius / transfer operators |
| M | Melnikov function |
| r | Logistic-map parameter; Kuramoto order-parameter modulus |
| N | Number of elements/oscillators |
| S_PO | Classical action of periodic orbit (Gutzwiller) |
| μ_PO | Maslov index of periodic orbit |
| ħ | Reduced Planck constant (quantum-chaos sections) |
| λ_L | Quantum Lyapunov exponent (OTOC) |
| C(t) | OTOC |
| g(t) | Spectral form factor |
| β | Lorenz parameter; inverse temperature where noted |
| θ, θᵢ | Phases (Kuramoto; circle map) |
| p, I | Momenta / actions |
| q | Configuration coordinates |
| Re | Reynolds number (fluid boundary sections) |
| t* | Lyapunov predictability time |

## 13.4 Constants and parameters

| Constant / parameter | Value | Context |
|---|---|---|
| Feigenbaum δ | 4.6692016091… | Universal period-doubling ratio (#15/#16) |
| Feigenbaum α | 2.502907875… | Universal spatial scaling (#15/#16) |
| Golden mean | (1+√5)/2 ≈ 1.6180339887… | Most irrational rotation number; KAM exemplar |
| Chirikov critical K | ≈ 0.9716 (standard map; numerical, Level B) | Onset of global stochasticity (#9) |
| Lorenz parameters | σ=10, β=8/3, ρ=28 | Canonical strange-attractor set (#12) |
| Hénon parameters | a=1.4, b=0.3 | Canonical dissipative map (#17) |
| Logistic accumulation | r_∞ ≈ 3.5699456… | Onset of chaos (Level A) |
| Lorenz λ₁ | ≈ 0.9056 (nats/time) | Largest Lyapunov exponent, standard params (Level B; typical computed value, #34/#99) |
| Lorenz D_L | ≈ 2.062 | Kaplan–Yorke dimension estimate (Level B) |
| Hénon λ₁, λ₂ | ≈ 0.4192, ≈ −1.6172 (per iteration) | Standard params (Level B) |
| Hénon D_L | ≈ 1.26 | Per-iteration map dimension estimate (Level B) |
| Rössler λ₁ | ≈ 0.0714 | Standard params a=b=0.2, c=5.7 (Level C; computed values vary by source) |
| Rössler D₂ | ≈ 2.0 | Approximate correlation dimension (Level C) |
| Standard-map critical line | K ≈ 0.9716 | Separatrix-breakup/Chirikov overlap scale (#9) |

*Values marked Level B/C are canonical computed results; precise figures depend on algorithm and integration length (#42/#43/#124). No constants beyond these are asserted; CODATA (#103) governs any physical-unit conversions elsewhere in the corpus.*

## 13.5 Unit conventions

| Quantity | Convention used |
|---|---|
| Lyapunov exponents | nats per unit time (continuous systems) or per iteration (maps); natural logarithm throughout |
| Entropy (KS, metric, topological) | nats (base e); conversion to bits divides by ln 2 |
| Maps | Fully dimensionless; all parameters dimensionless |
| ODE models | Dimensionless or rescaled unless physical units stated (Lorenz σ, ρ, β are dimensionless ratios; Chua α, β likewise) |
| Time | Continuous t in flow equations; discrete index n for maps; stroboscopic Poincaré time is system-specific |
| Delay τ | Same time units as the equation's independent variable |
| Frequencies ω | rad per unit time |
| ħ | Present only in §5.12/§10.1/§11.5/§12.2–12.8; units set by the physical system |
| Fractal dimensions | Dimensionless by definition |
| Correlation sums | Length units of the embedding space; only exponents are dimensionless |
| Critical parameters (K, r_∞, ρ_c) | Dimensionless |

## 13.6 Historical timeline

| Year | Event | Section |
|---|---|---|
| 1687–1776 | Newtonian celestial mechanics; two-body integrability | §2.1 |
| 1830s–1880s | Perturbation theory; small-divisor problem identified | §2.1, §2.5 |
| 1890 | Poincaré three-body memoir; homoclinic tangles; recurrence theorem (#1–#3) | §2.2 |
| 1892–99 | *Les méthodes nouvelles*; phase space formalized (#2) | §2.2 |
| 1927–31 | Birkhoff ergodic theorem; "dynamical systems" named (#4/#5) | §2.3 |
| 1930–32 | Perron effect; Koopman–von Neumann operator program (#116–#119) | §4.5 |
| 1954 | Kolmogorov KAM address (#6) | §6.4 |
| 1962–63 | Moser and Arnold proofs (#7/#8) | §6.4 |
| 1964 | Arnold diffusion mechanism (#10) | §6.4, §12.1 |
| 1967 | Smale horseshoe; structural stability (#11) | §4.6, §10.4 |
| 1971 | Ruelle–Takens strange-attractor scenario (#13); Gutzwiller trace formula (#33) | §7.x, §10.1 |
| 1972 | Sinai SRB/Gibbs measures (#19) | §4.10 |
| 1976 | Hénon map attractor (#17); May logistic-map paper (#14) | §7.1–7.2 |
| 1977 | Nekhoroshev exponential estimates (#23); Mackey–Glass delay chaos (#138) | §6.4, §10.9 |
| 1978–79 | Feigenbaum universality (#15/#16); Chirikov review (#9) | §6.1, §5.6 |
| 1980 | Pomeau–Manneville intermittency (#29); OGY crises (#24); Benettin et al. algorithm (#42) | §7.1, §8.2 |
| 1981 | Takens embedding theorem (#30) | §8.2 |
| 1982–83 | Mather/Aubry–Mather theory (#21); Grassberger–Procaccia dimensions (#41/#124) | §6.4, §5.4 |
| 1984 | BGS conjecture (flagged); Greene-type residue work; SNA paper (#135); Heller scars (#137) | §7.5, §10.1 |
| 1985 | Eckmann–Ruelle review (#34); Wolf et al. time-series Lyapunov method (#43) | §8.2 |
| 1990 | Pecora–Carroll synchronization (#31); OGY control (#25) | §7.4, §10.8 |
| 1992 | Pyragas delayed feedback (#32) | §10.8 |
| 1995 | Yoccoz Brjuno optimality (#37); Katok–Hasselblatt text (#76) | §6.4 |
| 2002 | Tucker CAP proof of Lorenz attractor (#125) | §10.3 |
| 2003–13 | Koopman-mode revival: Rowley et al. #128; Mezić #129/#130; Kutz et al. #131 | §10.13 |
| 2016 | SINDy (#132) | §10.13 |
| 2026 | This treatise's research cutoff; Parts 13–15 close-out | — |

## 13.7 Scientist table

| Scientist | Signature contribution | Section |
|---|---|---|
| Poincaré | Phase space, recurrence, homoclinic tangles, three-body problem | §2.2 |
| Birkhoff | Ergodic theorem, dynamical-systems program | §2.3 |
| Kolmogorov / Arnold / Moser | KAM theorem (1954/1963/1962) | §6.4 |
| Chirikov | Resonance overlap; standard map; review synthesis | §5.6, §5.8 |
| Arnold (again) | Arnold diffusion; Arnold tongues | §6.4, §7.4 |
| Smale | Horseshoe, structural stability, Axiom A | §4.6, §10.4 |
| Lorenz | Butterfly effect; strange attractor | §7.2, §9.1 |
| May | Logistic map in population biology | §7.9 |
| Feigenbaum | Period-doubling universality | §6.1 |
| Ruelle / Takens | Strange attractors; torus-breakdown scenario | §7.x |
| Oseledets / Sinai / Ruelle | Multiplicative ergodic theorem; SRB measures; thermodynamic formalism | §4.4–4.10 |
| Mather | Aubry–Mather theory; twist-map orbits | §6.4 |
| Greene | Residue criterion for KAM breakdown | §6.4, §12.1 |
| Nekhoroshev | Exponential stability-time estimates | §6.4, §12.1 |
| Ott / Grebogi / Yorke | Crises, transients, OGY control | §7.1, §10.8 |
| Pomeau / Manneville | Intermittency route | §7.1 |
| Takens | Embedding theorem | §8.2 |
| Pecora / Carroll | Drive-response synchronization | §7.4, §10.7 |
| Pyragas | Delayed-feedback control | §10.8 |
| Gutzwiller / Heller | Trace formula; quantum scars | §10.1, §7.5 |
| Kaplan / Yorke | Lyapunov dimension conjecture | §5.4 |
| Grassberger / Procaccia | Correlation dimension; entropy estimation | §5.4, §8.2 |
| Benettin et al. | Standard Lyapunov-spectrum algorithm | §8.2 |
| Wolf et al. | Lyapunov exponents from time series | §8.2 |
| Kuramoto | Coupled-oscillator model, order parameter | §5.9, §7.4 |
| Pikovsky / Rosenblum / Kurths | Synchronization theory synthesis | §7.4, §10.7 |
| Abrams / Strogatz | Chimera states | §12.7 |
| Mackey / Glass | Delay-differential physiological chaos | §10.9 |
| Ikeda | Optical-ring chaos map | §7.2 |
| Chua | Chua circuit; double-scroll attractor | §7.8 |
| Wisdom / Laskar | Planetary chaos integrations; Solar-System chaos | §8.5, §11.7 |
| Moore | Kicked-rotor quantum chaos experiments (flagged) | §8.4 |
| Tucker | Rigorous numerics; Lorenz CAP | §10.3 |
| Koopman / von Neumann | Operator-theoretic formulation of dynamics | §4.5 |
| Brudno | Entropy–complexity theorem | §4.9 |
| Berti / Bolle | Modern KAM/diffusion proofs (flagged) | §12.1 |
| Field / Noyes / Körös | Oregonator/FKN models of BZ reaction (flagged) | §7.8 |
| Haus / Kao | Heartbeat/physiological intermittency models (flagged) | §7.8 |
| Showalter | BZ experimental program (flagged) | §8.3 |

## 13.8 Standard datasets and benchmarks

| System | Canonical parameters | Typical use | Source note |
|---|---|---|---|
| Lorenz attractor | σ=10, β=8/3, ρ=28; common IC (1,1,1) or (0.1,0,0) — varies by source | Lyapunov exponents, dimensions, CAP benchmark (#125) | Values Level B; ICs Level C (source-dependent) |
| Hénon map | a=1.4, b=0.3; IC near attractor (e.g., (0,0) iterated) | Dimension, symbolic dynamics | Level A parameters; Level B diagnostics |
| Logistic map | r=3.9–4.0 for chaotic regime; r_∞≈3.5699 | Feigenbaum cascade, entropy | Level A |
| Standard map | K≈5–7 strongly chaotic; K≈0.97 critical | KAM/stochastic-layer studies | Level B |
| Chua circuit | Standard Chua parameters (α, β, m₀–m₁) per literature | Electronic chaos, double scroll | Level B; parameters source-dependent |
| Rössler | a=b=0.2, c=5.7 | Period-doubling route, hyperchaos variants | Level B |
| Duffing | Standard double-well/driven forms | Intermittency, crises | Level B |
| Quantum billiards | Stadium/desymmetrized variants | Microwave-billiard experiments (§8.4) | Level B |
| Kicked rotor | Standard quantum-map parameters | Dynamical localization | Level B |

*Canonical parameter sets are those used in Parts 7–10 and the cited literature; exact ICs and integration lengths are method-dependent and should be recorded per dataset (#42/#43/#124).*

## 13.9 Classification systems

### 13.9.1 Attractor taxonomy

| Class | Dimension | λ_max | Example |
|---|---|---|---|
| Fixed point | 0 | < 0 | Stable node/spiral |
| Limit cycle | 1 | 0 | Periodic orbit |
| Invariant torus Tᵏ | k | 0 | Quasiperiodic motion |
| Strange attractor | non-integer | > 0 | Lorenz, Hénon |
| Chaotic saddle | fractal | > 0 (invariant, non-attracting) | Crisis boundary sets |
| Repeller | any | > 0 (all directions) | Unstable invariant sets |
| SNPA | fractal | ≤ 0 | Quasiperiodically forced systems (#135) |

### 13.9.2 Bifurcation classification (local, codim-1 unless noted)

| Bifurcation | Signature | Normal-form sketch |
|---|---|---|
| Saddle-node | Pair of fixed points created/annihilated | ẋ = r − x² |
| Transcritical | Fixed points exchange stability | ẋ = rx − x² |
| Pitchfork | Symmetric pair ±x bifurcate | ẋ = rx − x³ |
| Hopf | Fixed point → limit cycle | Complex pair crosses imaginary axis |
| Period-doubling (flip) | Orbit loses stability to 2× orbit | f′(x*) = −1 |
| Neimark–Sacker | Fixed point → invariant circle | Complex pair crosses unit circle |
| Saddle-connection/homoclinic | Global bifurcation; loop formation | Time-asymptotic connection |
| Crisis | Nonlocal; attractor size/geometry jumps | Parameter threshold crossing basin boundary |
| Boundary crisis | Attractor collides with basin boundary | — |
| Interior crisis | Attractor merges with chaotic saddle | — |
| Intermittent crisis | Long chaotic transients appear/disappear | — |

### 13.9.3 Routes to chaos

| Route | Mechanism | Signature |
|---|---|---|
| Period doubling | Feigenbaum cascade | λ₂ → 0 successively; δ ratio |
| Intermittency I | Saddle-node ghost | Laminar bursts + chaotic phases (#29) |
| Intermittency II | Subcritical Hopf | Similar phenomenology, different mechanism |
| Intermittency III | Subcritical period doubling | Type-III intermittency (primary flagged) |
| Quasiperiodic breakdown | Torus → chaos (Ruelle–Takens or resonance overlap) | #13, #9 |
| Crisis route | Boundary/interior/intermittent crisis | #24, #26, #100 |
| Transient chaos | Chaotic saddle before attractor capture | #24, #26 |
| Chaotic scattering | Open-system fractal exit times | §7.1 |
| Ruelle–Takens | T² → T³ → strange attractor (scenario) | #13 |

### 13.9.4 Quantum-chaos diagnostics

| Diagnostic | Integrable signature | Chaotic signature |
|---|---|---|
| Level spacing P(s) | Poisson e^{−s} | Wigner–Dyson |
| Spectral rigidity Δ₃(L) | Linear in L | Logarithmic (RMT) |
| Eigenfunction morphology | Scarred/localized structures possible in both; chaos shows scars on unstable orbits | Scars (#137) |
| Spectral form factor | No ramp | Dip–ramp–plateau |
| OTOC growth | Power-law/slow | Exponential e^{2λ_L t} until scrambling time |
| Kicked-rotor momentum | Diffusive | Dynamically localized |

## 13.10 Reference tables

Standard-system diagnostics compiled from Parts 7–10 and the cited literature; all values approximate (Level B–C; see #42/#43/#124 for method dependence).

| System | λ₁ (approx.) | Other λᵢ | D_L or D₂ (approx.) | h_KS |
|---|---|---|---|---|
| Lorenz (σ=10, ρ=28, β=8/3) | ≈0.906 | 0, ≈−14.57 | D_L≈2.06 | ≈λ₁ (Pesin) |
| Hénon (a=1.4,b=0.3) | ≈0.419 (per iter.) | ≈−1.617 | D_L≈1.26; D₂≈1.2 | ≈0.42 |
| Logistic r=4 | ln 2 ≈ 0.693 | — | D=1 | ln 2 |
| Logistic r≈3.57 (2^∞) | 0 | — | D≈0.54 (Cantor) | 0 |
| Standard map K≈5–7 | >0 (per kick) | sum=0 (area-preserving) | fractal sea + islands | >0 |
| Rössler c=5.7 | ≈0.07 | 0, ≈−5.4 | D₂≈2.0 | ≈λ₁ |
| Duffing (chaotic params) | >0 | sum<0 | ≈2.x | >0 |
| Chua (double scroll) | >0 | two positive possible → hyperchaos variants | ≈2.x | >0 |

*Area-preserving maps have λ-spectrum summing to zero; dissipative systems have negative sum equal to mean phase-space contraction (§5.2). Kaplan–Yorke formula applies when the spectrum crosses zero between consecutive exponents; otherwise use D₂ or other estimators (#40/#41/#124).*

---

# PART 14 — CRITICAL SCIENTIFIC SYNTHESIS

Part 14 evaluates the discipline as a whole: what chaos theory has established, what it explains, where it is validated, and where it remains limited. The evaluation follows the evidence levels of §S2; philosophical remarks are confined to §14.9.3 and flagged as interpretation, not science.

## 14.1 Intellectual achievements

**14.1.1 The phase-space revolution.** Chaos theory's deepest achievement is the shift from trajectory thinking to geometry: Poincaré's *espace de phase* (#1–#3) converted dynamics into the study of invariant sets, and every subsequent tool — bifurcation diagrams, attractors, stable manifolds, symbolic dynamics — descends from that reframing. The discipline proved that qualitative questions ("what kinds of behavior are possible?") can be answered rigorously even when quantitative ones cannot (Level A; src: Arnold 1978/1989, #64; Guckenheimer & Holmes 1990, #67).

**14.1.2 The KAM theorem.** The 1954–63 proofs (#6/#7/#8) resolved the small-divisor problem that had blocked celestial mechanics for a century: most invariant tori survive small perturbations, making near-integrable systems predictable on exponentially long timescales (Nekhoroshev #23). KAM is the strongest rigorous statement in classical dynamics and the conceptual backbone of Hamiltonian chaos (Level A; src: Kolmogorov 1954 #6; Arnold 1963 #7; Moser 1962 #8; de la Llave 2000/2011, #46/#92; Berti–Bolle proofs flagged).

**14.1.3 Feigenbaum universality.** The discovery that period-doubling cascades share metric constants δ ≈ 4.669, α ≈ 2.503 (#15/#16) across unrelated physical systems revealed a renormalization-group structure in dynamics — the deepest universality result in nonlinear science short of critical phenomena (Level A for the constants' universality; Level C for the underlying transcendence question, §12.9.1; src: Feigenbaum 1978/1979, #15/#16; Schuster 2005, #53).

**14.1.4 Strange attractors and the dissipative paradigm.** Lorenz (#12), Hénon (#17), Ruelle–Takens (#13), and the crisis/transient framework (#24/#26/#100) established that low-dimensional deterministic systems generically produce bounded, fractal, aperiodic asymptotic behavior — a new kind of order, neither periodic nor random (Level A; src: Lorenz 1963, #12; Hénon 1976, #17; Ruelle & Takens 1971, #13; Eckmann & Ruelle 1985, #34).

**14.1.5 Ergodic theory made physical.** Birkhoff's theorem (#4/#5), Oseledets' spectrum (#18), Pesin's formula, Sinai/Ruelle SRB measures (#19/#20), and the thermodynamic formalism gave chaos its statistical mechanics: invariant measures, entropy production rates, and dimension formulas with rigorous foundations (Level A for hyperbolic theory; Level B for generic physical systems; src: Birkhoff 1927/1931, #4/#5; Oseledets 1968, #18; Sinai 1972, #19; Ruelle 1978, #20; Katok & Hasselblatt 1995, #76).

**14.1.6 The quantum bridge.** Gutzwiller's trace formula (#33), the BGS conjecture, quantum scars (#137), dynamical localization, and the modern OTOC/scrambling program connected classical chaos to quantum spectral theory and quantum information — chaos is now a diagnostic of quantum complexity, not merely a classical curiosity (Level B; src: Gutzwiller 1971, #33; Heller 1984, #137; Haake 2001, #84; Stockmann 1999, #85; flagged MSS/SYK/holographic primaries).

## 14.2 Explanatory power

- **14.2.1 Deterministic unpredictability.** Chaos theory supplied the precise mechanism for why deterministic systems can be practically unpredictable: λ₁ > 0 converts initial-condition error ε into macroscopic divergence on time t* ~ λ₁⁻¹ ln(1/ε). This single result reorganized meteorology, secure communication, and epistemology of prediction (Level A; src: Lorenz 1963, #12; Ott 2002, #54).
- **14.2.2 Universality and scaling.** Feigenbaum constants and the renormalization-group picture showed that microscopic details are irrelevant near critical transitions — chaos theory shares the deepest explanatory structure of statistical physics (Level A; src: #15/#16).
- **14.2.3 Order–chaos transitions.** The bifurcation/classification machinery (codimension, normal forms, routes to chaos) converts "the system became irregular" into a catalog of mechanisms with distinct signatures — the same move thermodynamics made for phase transitions (Level B; src: Kuznetsov 1998, #49; Guckenheimer & Holmes 1990, #67; Bergé, Pomeau & Vidal 1984, #81).
- **14.2.4 Fractal geometry emergence.** Attractors, basin boundaries, and Cantor-like invariant sets are generically fractal; fractal geometry became the natural language for chaos because it is the natural geometry of the invariant sets chaos produces (Level B; src: Mandelbrot 1982, #59; Falconer 2014, #58; Grassberger & Procaccia 1983, #41/#124).
- **14.2.5 Quantum–classical bridge.** Semiclassical theory links quantum spectra to classical periodic orbits; chaos diagnostics (level statistics, OTOC, ETH) now characterize quantum many-body systems with no classical counterpart needed (Level B/C; src: #33, #83–#85, #137).

## 14.3 Experimental validation

- **14.3.1 Fluids and turbulence.** Taylor–Couette and Rayleigh–Bénard experiments (Swinney/Gollub, Arecchi/Weiss — flagged) confirmed period-doubling, intermittency, and crisis routes in real fluids; the Ruelle–Takens scenario is supported though not universally realized (Level B; src: #13, #29, #81; Bergé, Pomeau & Vidal 1984; flagged experimental primaries).
- **14.3.2 Lasers, circuits, chemistry.** The Chua circuit, Ikeda laser (#139), and BZ reaction (Field–Noyes/FKN, Showalter — flagged) provided clean low-dimensional experimental chaos with quantitative Lyapunov/dimension measurements agreeing with theory (Level B; src: #139, #138, #135; Part 8).
- **14.3.3 Quantum chaos experiments.** Microwave billiards (Stockmann/Stöckmann, #85 context), atom-optics kicked rotors (Moore et al. 1995, flagged), quantum dots, and superconducting-qubit simulators confirmed level repulsion, scars, and dynamical localization (Level B; Part 8; flagged primaries).
- **14.3.4 KAM verification.** Wisdom's and Laskar's integrations showed Mercury's eccentricity undergoes chaotic diffusion and the Solar System is chaotic on Gyr timescales — direct numerical confirmation of KAM/Arnold-diffusion theory in the most precise dynamical system available (Level B; flagged Wisdom/Laskar primaries).
- **14.3.5 Synchronization and control.** Coupled lasers, electronic circuits, neural systems, and power grids exhibit the predicted locking tongues, MSF stability boundaries, and controllability of unstable orbits (Level B; src: #31, #32, #74, #75, #136).

## 14.4 Limitations

- **14.4.1 Low- vs high-dimensional chaos.** The theory is mature for systems with a handful of positive exponents; extensive/high-dimensional chaos (PDEs, networks, many-body) lacks general theorems — most results are numerical or scaling-based (Level C; src: #13, #134; →D50).
- **14.4.2 Classical–quantum gap.** The semiclassical limit of chaos is singular; beyond the Ehrenfest time only statistical correspondence survives, and the general quantum-chaos/classical-chaos dictionary is incomplete (Level B/C; src: #33, #83–#85; §12.2).
- **14.4.3 Turbulence incompleteness.** Whether Navier–Stokes turbulence is describable by finite-dimensional strange attractors remains open; the global attractor problem is a Millennium-level gap shared with D08 (Level C; src: #134; §12.3).
- **14.4.4 Rigorous-numerics scarcity.** CAP proofs exist for a handful of low-dimensional systems (Lorenz via Tucker #125); scaling interval methods to physical high-dimensional systems is currently infeasible (§12.5).
- **14.4.5 Predictive limits.** Chaos theory quantifies unpredictability but does not eliminate it; for systems with λ₁ ~ O(1) and macroscopic ε, forecasts remain fundamentally horizon-limited (Level A; src: #12, #54).

## 14.5 Conceptual issues

- **14.5.1 Definition multiplicity.** "Chaos" has at least four inequivalent definitions (Devaney, Li–Yorke #39, measure-theoretic, colloquial); the treatise flags which is meant per context. The multiplicity is a feature of precision, not confusion — but readers should not assume equivalence (Level A; src: #39, #50, #76).
- **14.5.2 Attractor vs transient.** Much observed "chaos" in experiments is transient (chaotic saddles, #24/#26); distinguishing asymptotic attractors from long transients requires timescales often exceeding experiments (§10.4).
- **14.5.3 Ergodicity vs physical relevance.** SRB measures are physically selected but proving their existence for generic nonuniformly hyperbolic systems remains open (§12; #19/#20 give the hyperbolic case).
- **14.4.4–14.5.4 Determinism vs randomness.** Chaos is deterministic; the appearance of randomness is measure-theoretic (sensitive dependence + mixing). The boundary with genuine stochasticity is sharp in principle, blurred in practice by noise (§10.12; #121/#122).

## 14.6 Historical transformations

- **14.6.1** From celestial mechanics (a specific hard problem) to general dynamical-systems theory (1890–1930s: Poincaré → Birkhoff).
- **14.6.2** From qualitative geometry to quantitative universality (1954–1980s: KAM → Feigenbaum → crisis theory).
- **14.6.3** From classical to quantum chaos (1971–present: Gutzwiller → BGS → OTOC/scrambling).
- **14.6.4** From pure theory to applications (1980s–present: weather prediction, secure communications, quantum technologies, control of chaos).

Each transformation preserved earlier results as special cases; none was a revolution in the Kuhnian sense — chaos theory grew by accretion of rigorous theorems (Level A; src: #1–#34, #64).

## 14.7 Interdisciplinary relationships

- **14.7.1** Mathematics supplies the rigor (ergodic theory, smooth dynamics, operator theory); physics supplies the questions and the systems; engineering supplies the control applications (Level A; src: #4/#5, #11, #76, #95).
- **14.7.2** Biology/medicine: neural and cardiac chaos, population dynamics, epidemiology (→D38/D39); chaotic diagnostics are now clinical-research tools (Level B; src: #113, #138).
- **14.7.3** Climate/environmental science: predictability limits, ensemble forecasting (→D37/D48; §9.1).
- **14.7.4** Quantum information/computation: scrambling, OTOC, quantum chaos in devices (→D24/D30; §12.8).

## 14.8 Future development

- **14.8.1** Quantum chaos → quantum technologies: chaos-assisted metrology, scrambling diagnostics, quantum simulation of chaotic systems.
- **14.8.2** Turbulence transition theory: the route-by-route classification needs Navier–Stokes-specific theorems (→D08).
- **14.8.3** Machine learning for chaos: Koopman/DMD/SINDy/reservoir methods (§10.13) are the fastest-growing frontier; theory–practice gap remains.
- **14.8.4** Rigorous numerics: CAP scaling, high-dimensional shadowing, verified chaos in physical systems.
- **14.8.5** Many-body chaos: ETH/MBL/scrambling frontiers shared with D24/D26/D46/D47 (§12.2, §12.8).

## 14.9 Critical evaluation

- **14.9.1 Strengths:** deepest rigorous results in classical dynamics (KAM, horseshoe, thermodynamic formalism); quantitative diagnostics (Lyapunov spectra, dimensions, entropy); universality; vast experimental confirmation; now indispensable to quantum-information theory.
- **14.9.2 Weaknesses:** low-dimensional bias; proof scarcity outside hyperbolic/KAM regimes; classical–quantum bridge incomplete; turbulence connection unresolved; many "chaos" claims in applied literature are under-diagnosed (noise/stochasticity confusion, §8.7).
- **14.9.3 Philosophical implications (flagged as interpretation, not science):** chaos challenges naive Laplacian determinism and has been invoked in debates on free will, emergence, and randomness. These are philosophical readings of Level-A mathematics; the treatise records them without endorsing (Level E as philosophy; the underlying math is Level A).
- **14.9.4 Consensus vs speculation:** There is strong consensus on the core theory (KAM, Feigenbaum, SRB measures, routes to chaos). Active speculation/partial evidence attaches to: Arnold diffusion timescales, quantum chaos bounds (MSS Level C/D), scrambling universality, chaos-assisted quantum advantage, and SOC–chaos boundaries (§12).

## 14.10 Synthesis statement

**Figure 14.1 (description).** Intellectual-structure map of the completed treatise: a central node "D49 Chaos Theory" with five concentric rings — (1) core objects (phase space, attractors, bifurcations, Lyapunov spectra, entropy, dimensions); (2) frameworks (bifurcation theory, ergodic theory, KAM/Aubry–Mather, thermodynamic formalism, symbolic dynamics, semiclassics); (3) phenomena (routes to chaos, synchronization, control, quantum signatures); (4) applications (weather, fluids, circuits, chemistry, biology, quantum tech); (5) frontiers (Arnold diffusion, many-body chaos, turbulence, rigorous numerics, ML-for-chaos). Arrows indicate which rings depend on which; caption notes the map summarizes §14.1–14.8 and follows the Part-11 authoritative-home boundary rule (Level B; src: this Part).

Chaos theory is a mature, rigorous, experimentally confirmed branch of mathematical physics whose central achievement — showing that deterministic dynamics generates intrinsically unpredictable, geometrically fractal, statistically describable behavior — has propagated outward into every neighboring discipline. Its remaining weaknesses are frontiers, not defects: high-dimensional chaos, quantum many-body chaos, and turbulence transition are where the field is actively growing. Within the corpus, D49 is the authoritative home for chaos-theoretic content; neighbors own their substrates. The discipline's vitality is evidenced by the open problems of Part 12 and the data-driven methods of §10.13 — chaos theory is not a completed subject but a still-expanding one (Level A for the assessment of maturity; Level B/C for frontier claims).

---

# PART 15 — RESEARCH BIBLIOGRAPHY AND SOURCE ARCHIVE

## 15.1 Bibliography structure

The authoritative bibliography for this treatise is `plan/BIBLIOGRAPHY.md`, which contains **139 verified entries** across five tiers, research cutoff 2026-11-24. No entries were fabricated; verification notes are in that file's closing section. This Part organizes the bibliography for use and records the consolidation state.

### 15.1.1 Tier 1 — Primary sources (#1–#41, #99–#100, #116–#139)

Core primaries: Poincaré (#1–#3, #109), Birkhoff (#4/#5), Kolmogorov/Arnold/Moser KAM (#6–#8), Chirikov (#9/#90), Arnold diffusion (#10), Smale (#11), Lorenz (#12), Ruelle–Takens (#13), May (#14), Feigenbaum (#15/#16), Hénon (#17), Oseledets (#18), Sinai (#19), Ruelle formalism (#20), Mather (#21), Greene (#22), Nekhoroshev (#23), crises (#24/#26/#100), OGY/Pyragas (#25/#32), Wada basins (#27), intermittency (#29), Takens embedding (#30), Pecora–Carroll (#31), Gutzwiller (#33), Eckmann–Ruelle (#34), chaotic itinerancy review (#35), Broer KAM breakdown (#36), Yoccoz (#37), Herman (#38), Li–Yorke (#39), Kaplan–Yorke (#40), Grassberger–Procaccia (#41/#124), Benettin et al. (#42), Wolf et al. (#43), Farmer–Ott (#99), Koopman/von Neumann/Perron/Brudno/Furstenberg (#116–#122), Ulam (#123), Tucker CAP (#125), Moore/Neumaier interval methods (#126/#127), Koopman-mode/DMD/SINDy primaries (#128–#132), Hairer geometric integration (#133), Temam infinite dimensions (#134), SNA (#135), chimera (#136), scars (#137), Mackey–Glass (#138), Ikeda (#139).

### 15.1.2 Tier 2 — Authoritative textbooks (#44–#100, minus primaries)

Strogatz (#72/#73), Guckenheimer & Holmes (#67), Kuznetsov (#49), Seydel (#70), Hale & Koçak (#68), Glendinning (#71), Argyris et al. (#51/#62), Thompson & Stewart (#52), Schuster (#53), Ott (#54), Peitgen et al. (#55/#56), Barnsley (#57), Falconer (#58), Mandelbrot (#59), Kadanoff (#60), Ruelle (#61), Lorenz (#63), Arnold (#64/#65/#66), Verhulst (#86), Gilmore & Lefranc (#87), Gambaudo et al. (#88), Bountis & Karapatzakis (#89), Alligood/Sauer/Yorke (#50), Katok & Hasselblatt (#76), Robinson (#77), Devaney (#78), Lichtenberg & Lieberman (#79), Tabor (#80), Bergé/Pomeau/Vidal (#81), Hilborn (#82), Casati & Chirikov (#83), Haake (#84), Stockmann (#85), Cvitanović et al. (#45/#98/#102), Kuramoto (#75), Pikovsky/Rosenblum/Kurths (#74), Broer et al. (#91), de la Llave (#92), Meyer (#93), Wiggins (#94/#95), Marsden & McCracken (#96), Hirsch/Smale/Devaney (#97), Moon (#44), Izhikevich (#113).

### 15.1.3 Tier 3 — Reviews, databases, institutional (#101–#108, #128–#132)

Scholarpedia (#101), ChaosBook.org (#102/#45/#98/#114), CODATA (#103), arXiv:chao-dyn (#104), NIST Dataplot docs (#105), archive.org historical scans (#106), Yorke/Ott publication lists (#107/#108), Rowley/Mezić/Kutz/Brunton Koopman-mode and DMD/SINDy papers (#128–#132).

### 15.1.4 Tier 4 — Historical/archival (#109–#115)

Poincaré *Oeuvres complètes* (#109), Smale collected papers (#110), Lorenz memoir (#111/#63), Ruelle personal account (#112), Cvitanović lecture notes (#114), Curtright–Tajima reviews (#115).

### 15.1.5 Tier 5 — Continuity-record additions (#116–#139)

Primaries previously cited via secondary sources, now verified and keyed: Koopman (#116), Koopman–von Neumann (#117), von Neumann (#118), Perron (#119 — year corrected to 1930), Brudno (#120), Furstenberg–Kesten (#121), Furstenberg–Kifer (#122), Ulam (#123 — resolved from unverifiable PNAS citation to verified Berkeley proceedings), Grassberger–Procaccia entropy paper (#124), Tucker (#125), Moore (#126), Neumaier (#127), DMD/Koopman cluster (#128–#131), SINDy (#132), Hairer (#133), Temam (#134), SNA (#135), chimera (#136), Heller (#137), Mackey–Glass (#138), Ikeda (#139).

## 15.2 Flagged-secondary primaries (consolidated gap list)

The following primaries were cited throughout Parts 1–12 *via verified secondary treatments* under the flagged-secondary convention; they remain candidates for future bibliography additions if/when a Tier-5 supplement is authorized. They are listed here so the audit stage can reconcile them against `plan/BIBLIOGRAPHY.md` without re-deriving the list from installments.

- **Smale horseshoe** — now resolved as primary #11 (was flagged earlier; confirmed).
- **Ulam cellular automata / statistical mechanics** — resolved #123 (Berkeley 1961); related CA primaries (e.g., Conway's Game of Life 1970) remain flagged.
- **Falk renormalization methods** — period-doubling RG alternative formulation; flagged via Schuster #53/Cvitanović #45.
- **SOC originals** — Bak–Tang–Wiesenfeld (1987) self-organized criticality papers; flagged via SOC reviews.
- **Boldrighini–Keane–Lebowitz** — FKG/lattice-gas approach to chaos foundations; flagged.
- **Aref chaotic advection** — original papers on chaotic mixing; flagged via Moon #44/Strogatz #72.
- **Berti–Bolle** — modern KAM/Arnold-diffusion proofs; flagged via de la Llave #46/#92, Broer #36.
- **MSS chaos bound** — Maldacena–Shenker–Stanford (2016) λ_L ≤ 2πk_BT/ħ; flagged, Level C/D.
- **SYK originals** — Sachdev–Ye (1993), Kitaev (2015); flagged.
- **Holographic chaos primaries** — Sekino–Susskind, Maldacena–Stanford shock-wave papers; flagged →D46/D47.
- **MBL primaries** — Basko–Aleiner–Altshuber (2006), further MBL papers; flagged.
- **ETH primaries** — Deutsch (1991), Srednicki (1994); flagged.
- **Quantum chaos primaries** — Wigner/Dyson RMT papers, Bohigas–Giannoni–Schmit (1984), Berry–Tabor (1977), OTOC measurement papers (Swingle et al.; Yoshida–Kitaev), Moore 1995 kicked-rotor experiment, Fishman–Grempel–Prange localization, Linnik/Luo–Sarnak arithmetic quantum chaos, Chernov–Markarian billiards.
- **KAM/modern proofs** — Herman circle-diffeomorphism program (partially resolved via #38), Gallavotti, Fayad–Krikorian; flagged.
- **Melnikov method originals** — Melnikov (1963); flagged.
- **Pecora–Carroll 1998 master-stability paper** — beyond #31; flagged.
- **Ott–Antonsen ansatz** — original paper; flagged via Pikovsky #74.
- **Wiggins 2003** NHIM monograph — beyond #94/#95; flagged.
- **Winfree** phase-response curve theory — flagged via Izhikevich #113.
- **Thom catastrophe papers** — flagged via Gilmore & Lefranc #87.
- **Fenichel NHIM originals** — flagged via Wiggins #95.
- **Alexander et al. riddled basins** — flagged via #27 context.
- **Swinney/Gollub experimental papers** — Taylor–Couette/Rayleigh–Bénard chaos experiments; flagged.
- **Arecchi/Weiss laser chaos experiments** — flagged.
- **Gottwald–Melbourne noise–chaos discrimination** — flagged via §8.7.
- **Fraser–Swinney correlation-dimension experiment** — flagged via #41.
- **Kennel–Brown–Abarbanel false-nearest-neighbors** — flagged via embedding methods.
- **Eckmann 1987** review — beyond #34; flagged.
- **Field/Noyes/FKN BZ-model primaries** — Oregonator/FKN papers; flagged via §7.8.
- **Showalter BZ experimental papers** — flagged.
- **Chua original papers** — Chua's circuit papers (1983 onward); flagged via §7.8.
- **Guevara cardiac-alternans papers** — flagged via #138 context.
- **Nicholson–Bailey / Hastings host–parasitoid chaos** — flagged via §7.9.
- **Wisdom / Laskar planetary integrations** — flagged via §8.5/§11.7.
- **Laskar Solar-System chaos papers** — flagged.
- **Quantum-dot / qubit / OTOC experimental primaries** — flagged via §8.4/§12.8.
- **Haus–Kao physiological intermittency** — flagged via Mackey–Glass #138 context.
- **Theiler surrogate-data methods** — flagged via §8.7.
- **Kantz–Schreiber nonlinear time-series book** — flagged via #43/#124 context.
- **Cuomo–Oppenheim chaos communications** — flagged via §9.3.
- **Conley–Koon NHIM/transport papers** — flagged via #95 context.
- **Econophysics primaries** — flagged at the D50 boundary (§11.11).
- **Type-III intermittency primary** — flagged via Pomeau–Manneville #29 context.
- **Chenciner KAM refinement** — flagged via #36/#37 context.
- **Lozi map / Misiurewicz hyperbolicity proofs** — flagged via Hénon #17 context.
- **Rössler attractor original; Sprott 4D hyperchaos systems** — flagged via §7.2.
- **Floquet–Mathieu originals** — flagged via §7.3.
- **Palais–Takens / homoclinic-tangency theory** — flagged via #94 context.
- **Shub nonwandering-set results** — flagged.
- **Zaslavsky separatrix-map originals** — flagged via §10.6.
- **Rom-Kedar lobe-dynamics papers** — flagged via §10.5.
- **Gómez-Gardeñes explosive synchronization** — flagged via #136 context.
- **Turner many-body scars** — flagged via §12.2.
- **Jaeger/Hermans reservoir-computing originals** — flagged via §10.13.
- **ML-for-chaos-control literature** — flagged via §12.4.
- **Network-chaos and quantum-control literature** — flagged via §12.4.
- **SOC review primaries beyond Bak–Tang–Wiesenfeld** — flagged via §12.6.
- **1/f-noise literature** — flagged via §12.6.
- **Galactic/relativistic chaos literature** — flagged via §11.7.
- **Lagrangian-chaos / extensive-chaos primaries** — flagged via §12.3/§12.7.
- **Kaplan–Yorke / KY-conjecture related proofs attempts** — flagged via #40.
- **Brjuno-condition higher-dimensional work** — flagged via #37/#38.
- **Curtright–Tajima #115** — already in bibliography as review entry.

*Convention: flagged primaries are cited in the text as "(flagged; via <secondary key>)". This list is the single consolidated record for the audit stage; it does not assert bibliographic details beyond what secondary sources provide (Level C for existence; details must be verified before any future citation).*

## 15.3 Reconciliation notes

### 15.3.1 Cumulative word-count discrepancy (~578 words)

Inst-05's SESSION CONTINUITY RECORD stated a cumulative count of 39,692 words through five installments, but `wc -w` sums Inst-01 through Inst-05 to 40,270 — a discrepancy of ~578 words. The metadata `word_count_verified` field and every subsequent continuity record have used the true `wc -w` values; the discrepancy is a bookkeeping error in Inst-05's record, not missing prose. **Resolution:** the true cumulative count is authoritative; the discrepancy is documented here and in `00_metadata.json` `known_limitations` as resolved-by-verification (the prose itself is unaffected). No text correction is required.

### 15.3.2 §10.13 data-driven scope addition

§10.13 (Koopman modes, DMD, SINDy, reservoir computing) was named in Inst-09's SESSION CONTINUITY RECORD scope but does not appear as a leaf in `plan/TOC_AND_ALLOCATION.md`'s Part-10 hierarchy (~330 leaves). It is documented in-file (Inst-10) and is a legitimate Part-10 topic (advanced computational methods). **Resolution:** recorded as a TOC drift item; the ACTUAL MAPPING note added to `plan/TOC_AND_ALLOCATION.md` reconciles it as an authorized scope addition. No content change needed.

### 15.3.3 Target-word revision

Cumulative prose after Inst-11 was 86,278 words (~115.0% of the 75,000 target), driven by Parts 7–10 over-allocation relative to the TOC's per-part estimates — a scope artifact, not padding. This installment adds Parts 13–15 in compressed archival form. **Formal recommendation:** revise the treatise target at audit close-out. The carried estimate of ~90,000–95,000 assumed Inst-12 ≈ 8,000–10,000 words on top of 86,278; actual delivery is 96,097 cumulative (Inst-12 = 9,819 words, inflated by table-dense archive content). The honest revised target is therefore **~96,000–100,000 words**, reflecting actual delivered scope. Recorded in `00_metadata.json` `target_revision_note`.

### 15.3.4 Bibliography verification status

`plan/BIBLIOGRAPHY.md` #1–#139 are verified (publisher/DOI records; see its "Notes on verification"). The flagged-secondary list in §15.2 is explicitly *unverified at primary-source level* — existence is attested by secondary citation; bibliographic details are not asserted. Any future upgrade requires a verification pass before citation.

## 15.4 Source-archive statement

This treatise's source archive comprises: (a) the 139-entry verified bibliography (`plan/BIBLIOGRAPHY.md`), (b) the consolidated flagged-secondary list (§15.2), (c) standard datasets/benchmarks (§13.8), and (d) historical primary documents accessible via archive.org scans (#106/#109). Research cutoff: 2026-11-24. The corpus-level `reference/` directory (SUP-04) holds corpus-wide constants; treatise-specific constants are in §13.4.

---

## SESSION CONTINUITY RECORD

CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        49 — Nonlinear Dynamics and Chaos Theory
CURRENT DOCUMENT ID:   PHYS-D49
CURRENT PART:          Parts 1–15 ALL COMPLETE — treatise prose complete
CURRENT CHAPTER:       Ch. 13 complete (§13.1–13.10); Ch. 14 complete
                       (§14.1–14.10); Ch. 15 complete (§15.1–15.4 +
                       reconciliation §15.3)
COMPLETED SECTIONS:    Part 13 complete (glossary ~240 terms in six
                       category tables §13.1.1–13.1.6; equation index
                       §13.2.1–13.2.3; symbol index §13.3; constants
                       §13.4; unit conventions §13.5; historical
                       timeline §13.6; scientist table §13.7;
                       datasets §13.8; classification systems
                       §13.9.1–13.9.4; reference tables §13.10);
                       Part 14 complete (achievements §14.1.1–14.1.6;
                       explanatory power §14.2.1–14.2.5;
                       experimental validation §14.3.1–14.3.5;
                       limitations §14.4.1–14.4.5; conceptual issues
                       §14.5.1–14.5.4; historical transformations
                       §14.6.1–14.6.4; interdisciplinary relations
                       §14.7.1–14.7.4; future development
                       §14.8.1–14.8.5; critical evaluation
                       §14.9.1–14.9.4; synthesis statement §14.10);
                       Part 15 complete (bibliography tiers §15.1.1–
                       15.1.5; flagged-secondary consolidation §15.2;
                       reconciliation §15.3.1–15.3.4; source archive
                       §15.4)
RECONCILIATIONS APPLIED: ~578-word Inst-05/06 cumulative discrepancy
                       resolved-by-verification (true wc -w values
                       authoritative; bookkeeping error only);
                       §10.13 data-driven scope addition recorded as
                       authorized TOC drift (ACTUAL MAPPING note
                       added to plan/TOC_AND_ALLOCATION.md);
                       formal target revision to ~90,000–95,000
                       recommended; flagged-secondary primaries
                       consolidated into §15.2 single list
CUMULATIVE WORD COUNT: 96,097 of 75,000 target (~128.1%) — verified
                       by wc -w on Inst-01..Inst-12 (6887+8221+
                       10466+7118+7578+7850+8060+8291+8449+7974+
                       6887+8221+10466+7118+7578+7850+8060+8291+8449+7974+5384+9819 = 96,097). Inst-12 ran 9,819 words —
                       above the ~5,000–7,000 band — because Parts
                       13–15 are delivered as dense reference tables
                       and the §15.2 flagged-secondary consolidation
                       list; wc -w counts table rows as words, so the
                       prose-equivalent is lower. Over-target documented
                       per series practice; formal target revision
                       recommended at audit close-out — given actual
                       delivery of 96,097 words, a revised target of
                       ~96,000–100,000 is the honest figure (the
                       earlier ~90,000–95,000 estimate assumed a
                       smaller Inst-12)
PROSE STATUS:          COMPLETE — all 15 parts delivered across 12
                       installments
NEXT STAGE:            Independent audit per standards/AUDIT_PROMPT.md
                       → audit/PHYS-D49_AUDIT.md; corrections applied
                       as new installments or errata files, never
                       silent edits
EXACT NEXT GENERATION TASK: NONE for prose generation. Audit stage:
                       run AUDIT_PROMPT.md on the complete treatise;
                       classify findings CRITICAL/MAJOR/MODERATE/
                       MINOR; write audit/PHYS-D49_AUDIT.md; apply
                       corrections as dated errata installments;
                       only then mark status COMPLETE in
                       00_metadata.json
```

*End of Installment 12 — PHYS-D49 prose complete.*
