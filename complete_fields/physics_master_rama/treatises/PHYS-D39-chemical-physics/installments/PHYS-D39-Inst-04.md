---
title: "PHYSICS DOMAIN 39 — CHEMICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D39-chemical-physics/installments/PHYS-D39-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D39
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 39
domain_title: Chemical Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000"
actual_word_count: "7,477 (this installment; measured by wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 4 of 13 planned"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics (D20), molecular physics (D19), statistical mechanics (D07), classical and analytical mechanics (D01–D02), thermodynamics (D06)"
primary_subjects: "Reaction dynamics, spectroscopy, statistical mechanics of reactions, solvation dynamics, catalysis physics, atmospheric chemistry physics, combustion physics"
related_domains: "PHYS-D07, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D26–D28, PHYS-D36–D38, PHYS-D40, PHYS-D42–D44, PHYS-D49–D50"
mathematical_requirements: "Quantum dynamics, scattering theory, Fokker–Planck/Langevin stochastic theory, partition functions, group theory, nonlinear dynamics"
experimental_requirements: "None assumed; instruments documented in Part 8"
primary_sources: "Eyring 1935; Wigner 1932; Kramers 1940; Onsager 1931–36; Kubo 1957; Marcus 1956; Langmuir 1918; Smoluchowski 1916; Verwey–Overbeek 1948"
known_limitations: "Installments 5–13 pending; Parts 6–15 incomplete; bibliographic gap-fill entries #129–#132 now available for later installments"
next_installment: "PHYS-D39-Inst-05.md (Part 6: Theoretical Frameworks & Models, §§6.1–6.9)"
---
# PHYSICS DOMAIN 39 — CHEMICAL PHYSICS

```
DOCUMENT ID:            PHYS-D39
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          39
DOMAIN TITLE:           Chemical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000
ACTUAL WORD COUNT:      7,477 (this installment; measured by wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 13 planned
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics (D20), molecular physics (D19), statistical mechanics (D07), classical and analytical mechanics (D01–D02), thermodynamics (D06)
PRIMARY SUBJECTS:       Reaction dynamics, spectroscopy, statistical mechanics of reactions, solvation dynamics, catalysis physics, atmospheric chemistry physics, combustion physics
RELATED DOMAINS:        PHYS-D07, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D26–D28, PHYS-D36–D38, PHYS-D40, PHYS-D42–D44, PHYS-D49–D50
MATHEMATICAL REQUIREMENTS: Quantum dynamics, scattering theory, Fokker–Planck/Langevin stochastic theory, partition functions, group theory, nonlinear dynamics
EXPERIMENTAL REQUIREMENTS: None assumed; instruments documented in Part 8
PRIMARY SOURCES:        Eyring 1935; Wigner 1932; Kramers 1940; Onsager 1931–36; Kubo 1957; Marcus 1956; Langmuir 1918; Smoluchowski 1916; Verwey–Overbeek 1948
SECONDARY SOURCES:      Steinfeld/Francisco/Hase; Levine & Bernstein; Fowler & Guggenheim; Laidler; McQuarrie & Simon; Atkins & Friedman; Child; Nitzan; Warnatz 2006; Law 2006; Pollak–Talkner–Hänggi 1990; Fernández-Ramos et al. 2006
KNOWN LIMITATIONS:      Installments 5–13 pending; Parts 6–15 incomplete; bibliographic gap-fill entries #129–#132 now available for later installments
NEXT INSTALLMENT:       PHYS-D39-Inst-05.md (Part 6: Theoretical Frameworks & Models, §§6.1–6.9)
```

**Installment:** 04 · **Parts covered:** Part 5 §§5.1–5.17 (complete Part 5) · **Evidence classification:** Level A–E tags with source keys per standards addendum S2; citation keys refer to `plan/BIBLIOGRAPHY.md` entries by number. New gap-fill bibliography entries are used where they support claims: #131 (Wilson collision-theory chapter, §5.3), #132 (JPL 25-1 evaluation, §5.15). MCTDH primaries #129–#130 remain available for Part 6 treatment of wavepacket methods; no claim in this installment requires them.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

Part 4 developed the machinery — the nuclear Schrödinger equation, partition functions, master equations, stochastic dynamics, linear response. Part 5 assembles that machinery into the working equations of chemical physics: the rate laws and spectroscopic formulas that practitioners actually write down, each stated with its symbols, units, assumptions, and domain of validity. The organizing principle is that *every equation in chemical physics is an approximation with a regime of validity*, and the skill being taught here is not algebra but knowing which approximation applies where. (Level A for the framework; BIB #59–#65, #98–#101.)

## 5.1 Nuclear Schrödinger equation on a potential energy surface

Within the Born–Oppenheimer approximation (Part 4 §4.1), the nuclear motion obeys the time-independent Schrödinger equation

iħ ∂Ψ(R,t)/∂t = [−Σ_A (ħ²/2M_A)∇²_{R_A} + E_e(R)] Ψ(R,t),

or, in stationary form, Ĥ_nuc χ_v(R) = E_v χ_v(R) with eigenfunctions χ_v and eigenvalues E_v that give the bound-state energy levels measured spectroscopically (Level A; BIB #68, #69). Here E_e(R) is the electronic potential energy surface of Part 3 §3.1 and the nuclear kinetic operator is written in mass-weighted coordinates for notational cleanliness. Two refinements matter in practice. First, the **nonadiabatic** form replaces the single E_e(R) by a matrix of coupled surfaces with derivative couplings **d**_{ij}(R) — the same couplings that make conical intersections dynamically accessible (§4.1). Second, the **time-dependent wavepacket** formulation is the computational workhorse: a nuclear wavepacket Ψ(R,t) is propagated on the PES and its overlap with product channels gives state-to-state reaction probabilities — the formal bridge between the stationary scattering problem of Part 4 §4.3 and the femtosecond experiments of Part 2 §2.9 (Level B; BIB #62, #63, #129, #130).

The stationary equation is rarely solved exactly for chemically interesting systems; its role in Part 5 is to fix notation — eigenstates χ_v, energies E_v, quantum numbers (v, J, electronic state) — that all spectroscopic and dynamical equations in §§5.12–5.13 refer back to (Level A; BIB #68, #71). Two structural remarks complete the section. First, for bound systems the eigenvalue problem is separable only approximately: the rigid-rotor/harmonic-oscillator term values of §5.12 are precisely the eigenvalues of Ĥ_nuc expanded about equilibrium in normal coordinates — the spectroscopic equations are thus *solutions* of the Schrödinger equation under controlled approximations, not independent postulates. Second, for scattering and reactive problems the stationary equation is replaced by its asymptotic boundary conditions: incoming plane wave + outgoing spherical waves in each channel, with the S-matrix encoding all state-to-state probabilities (Part 4 §4.3). The time-dependent form interpolates between these limits — wavepackets prepared at t = 0 evolve under Ĥ_nuc and are analyzed by projection onto product-channel eigenstates, which is how exact quantum dynamics of small systems (H + H₂, F + H₂, and their isotopologues) produces state-resolved cross sections that benchmark every approximate rate theory in this part (Level B; BIB #62, #63, #86, #129, #130).

## 5.2 The Arrhenius equation

The most-used equation in chemical kinetics is also the least derived:

k = A exp(−E_a/RT),   equivalently   ln k = ln A − E_a/(RT),

where k is the rate constant (units reflecting molecularity: s⁻¹ unimolecular, dm³ mol⁻¹ s⁻¹ bimolecular in solution), A the pre-exponential factor ("frequency factor"), E_a the activation energy, R the gas constant, T absolute temperature (Level A as an empirical law; BIB #1, #123, #124). Arrhenius's 1889 fit to sucrose inversion data established the exponential form phenomenologically; the linear ln k vs 1/T plot remains the standard diagnostic of activated behavior. The **modified Arrhenius** form

k = A T^n exp(−E_a/RT)

absorbs weak temperature dependence of the prefactor — n = −1/2 recovers diffusion-controlled gas kinetics, n = +1 or +2 appear in some solution and surface regimes — and is treated as a fitting device rather than a law (Level C; BIB #60, #124). The bridge to statistical mechanics is the approximate identification E_a ≈ ΔH‡ + RT for elementary steps in solution (the exact offset depends on molecularity and standard-state convention, so it is flagged Level C rather than A; BIB #59, #124). A is *not* a fundamental constant: it varies by orders of magnitude between reaction classes, and extracting A and E_a from a two-parameter fit to data spanning less than ~50 K is a classic source of correlated-parameter error (Level B; BIB #60, #124). The Arrhenius form's deepest limitation is that it presumes a single barrier and temperature-independent mechanism — chain reactions, enzyme kinetics, and diffusion-influenced reactions all violate it in identifiable ways (Level B; BIB #60, #61). A worked illustration fixes the fitting procedure and its pitfalls. Suppose k = 2.5×10⁻³ s⁻¹ at 300 K and k = 1.1×10⁻¹ s⁻¹ at 330 K. Then ln(k₂/k₁) = ln(44) = 3.78 = (E_a/R)(1/T₁ − 1/T₂) = (E_a/R)(1/300 − 1/330) = (E_a/R)(3.030×10⁻⁴ K⁻¹), giving E_a/R = 12,480 K and E_a = 12,480 × 8.314 J mol⁻¹ = 103.8 kJ mol⁻¹ ≈ 24.8 kcal mol⁻¹. Back-substitution gives A = k e^{E_a/RT} = 1.1×10⁻¹ × exp(103800/(8.314×330)) = 1.1×10⁻¹ × exp(37.8) ≈ 1.1×10⁻¹ × 2.6×10¹⁶ ≈ 2.9×10¹⁵ s⁻¹ — a plausible unimolecular frequency factor. Unit check: E_a/RT is dimensionless, ln k has units of (rate) but only ratios enter the slope; the intercept ln A inherits the units of k, which is why A's units always encode molecularity. The extrapolation hazard is equally instructive: using this two-point fit to predict k at 273 K gives E_a/RT = 45.7 and k ≈ 2.9×10¹⁵ × e^{−45.7} ≈ 4×10⁻⁵ s⁻¹ — but if the mechanism changes below 290 K (a common occurrence), the Arrhenius extrapolation fails silently, which is why experimental rate databases report the temperature range of validity alongside every fitted parameter (Level C for the illustrative data; BIB #60, #116, #132).

## 5.3 Collision-theory rate constant

The simplest microscopic model treats reaction as hard-sphere encounters with an energy threshold:

k = σ v̄ N_A exp(−E_0/RT)   [molar form],   k_2 = σ v̄ exp(−E_0/k_BT)   [per-molecule form],

where σ = πd² is the reaction cross section for collision diameter d, v̄ = √(8k_BT/πμ) the mean relative speed for reduced mass μ, E_0 the threshold energy, and N_A converts per-molecule to molar units (the m³ mol⁻¹ s⁻¹ form requires σ in m² and v̄ in m s⁻¹; converting to dm³ mol⁻¹ s⁻¹ divides by 1000 — the conversion is where most student unit errors live) (Level C; BIB #59, #124, #131). The derivation is elementary: collision frequency per unit volume is n_A n_B σ v̄; a Boltzmann fraction exp(−E_0/k_BT) of collisions exceeds threshold; dividing by n_A n_B gives the rate law (Level B for the derivation structure; BIB #59, #131). Two empirical repairs are always needed: the **steric/orientation factor** p ≤ 1 accounting for unfavorable approach geometry, and the recognition that σ and E_0 are energy-dependent — proper collision theory integrates σ(E)v over the Maxwell–Boltzmann distribution with an energy-dependent cross section obtained from scattering experiments or potential-energy surfaces (Level B; BIB #59, #63, #131). The model's value is conceptual: it explains why rates rise as √T at fixed E_0, why E_0 ≤ E_a typically, and why the Arrhenius A-factor is enormous for bimolecular gas reactions — σv̄N_A ~ 10¹⁰–10¹¹ dm³ mol⁻¹ s⁻¹ before any steric penalty (Level C; BIB #59, #124). The quantum refinement — replacing the classical threshold with an energy-dependent opacity function P(E) obtained from the S-matrix of Part 4 §4.3 — is the semiclassical collision theory of Wilson's canonical chapter, which connects hard-sphere intuition to rigorous scattering: the reaction probability as a function of partial wave l and collision energy E replaces σ(E) = π(2l+1)λ² summed over contributing partial waves (Level B; BIB #131). The steric factor is therefore not merely empirical: for atom–diatom reactions it factorizes approximately into an orientation factor (approach geometry) and a dynamical factor (energy partitioning into the reactive mode), a decomposition that Polanyi's rules make predictive in Part 6 (Level B; BIB #21–#23, #131).

## 5.4 The Eyring transition-state-theory equation

Eyring's 1935 formulation (Part 2 §2.6) converts the activated-complex picture into a computable rate law:

k = κ (k_BT/h) exp(−ΔG‡/RT) = κ (k_BT/h) (Q‡/Π_i Q_i) exp(−ΔE_0‡/RT),

where Q‡ is the partition function of the activated complex with the reaction-coordinate mode removed, Π_i Q_i the reactant partition functions per unit volume where appropriate, ΔE_0‡ the bottom-of-well barrier, and κ the transmission coefficient correcting for recrossing and tunneling (Level A for the equation's status as the canonical TST result; BIB #3, #4, #98). The prefactor k_BT/h = 6.212×10¹² s⁻¹ at 298.15 K is a universal frequency — the thermal energy expressed as a rate — and the partition-function ratio carries all system-specific information: translational, rotational, vibrational, and electronic contributions enter on the same footing as in ordinary statistical mechanics (Level A; BIB #3, #59, #69). The assumptions are explicit: (i) reactants and the activated complex are in thermal equilibrium; (ii) every trajectory crossing the dividing surface toward products reacts (no recrossing); (iii) the reaction coordinate is classical and separable; (iv) anharmonicity and quantum effects in bound modes are negligible or corrected. Violations of (ii) produce κ < 1 (or κ > 1 with tunneling); violations of (i) occur in barrierless and recombination reactions; violation of (iii) is the domain of tunneling corrections (§5.5) (Level B; BIB #3, #98, #113). TST is best understood as a *variational upper bound* — the exact rate cannot exceed the TST estimate for a given dividing surface — which is the seed of the variational theory developed next (Level B; BIB #98, #113). A second worked evaluation shows how the partition-function form is used in practice. For a unimolecular reaction A → products at 298.15 K, take ΔE_0‡ = 100 kJ mol⁻¹ and suppose the ratio Q‡/(Q_A)·(h/k_BT)^{Δn‡} — the free-rotor/translational bookkeeping collapses, for a unimolecular step, to the vibrational partition functions of the bound modes — gives Q‡_vib/Q_A,vib ≈ 0.5 (the loose TS has fewer bound vibrations). Then k_TST = 0.5 × 6.212×10¹² × exp(−100000/2478.96) = 3.106×10¹² × exp(−40.34) = 3.106×10¹² × 3.02×10⁻¹⁸ = 9.4×10⁻⁶ s⁻¹. Unit check: k_BT/h has units s⁻¹, the partition-function ratio is dimensionless, the exponential is dimensionless — k comes out in s⁻¹ for a unimolecular step; for a bimolecular step the reactant partition functions are per unit volume and an extra factor of standard concentration converts the result to dm³ mol⁻¹ s⁻¹, a conversion that is the single most common source of order-of-magnitude error in published TST calculations (Level C for the illustrative numbers; BIB #3, #59, #115, #122).

## 5.5 Variational transition-state theory

Conventional TST places the dividing surface at the potential-energy saddle point. **Variational TST** recognizes that the optimal dividing surface need not coincide with the saddle: for a chosen generalized transition state located at position s along the minimum-energy path, the generalized TST rate is

k^GT(T,s) = κ(s) (k_BT/h) (Q^GT(s)/Q_R) exp(−V_MEP(s)/k_BT),

and the **canonical variational TST** (CVT) rate is the minimum over s: k^CVT(T) = min_s k^GT(T,s). Because the TST expression is an upper bound for each s, minimizing over dividing surfaces tightens the bound — the CVT surface typically lies slightly *before* the saddle in the entrance channel where entropic recrossing is least costly (Level B; BIB #98, #99). The **microcanonical** analog μVT performs the same minimization at fixed total energy using sums of states N(E,s) in place of partition functions: k^μVT(E) = min_s N^GT(E,s)/[hρ_R(E)] — essential for unimolecular and energy-resolved dynamics where thermal averaging is inappropriate (Level B; BIB #98, #99, #113). **Small-curvature tunneling** (SCT) supplements VTST with a multidimensional tunneling correction computed along the small-curvature tunneling path — an imaginary-frequency mode-following construction that captures corner-cutting through the barrier region more faithfully than the one-dimensional Wigner or Eckart corrections of Part 4 §4.9 (Level B; BIB #98, #99). The VTST/SCT combination, as implemented in the POLYRATE/Psi4N-RT suites, is the current standard for quantitatively accurate gas-phase rate constants over 200–3000 K, routinely achieving agreement with experiment within a factor of two where simple TST fails by orders of magnitude (Level B; BIB #99, #113). Two qualifications bound the method's reach. First, VTST still assumes a single dominant reaction path — reactions with multiple competing channels require summing channel-specific VTST rates, and reactions with barrierless association (radical recombination, ion–molecule capture) violate the dividing-surface picture entirely, requiring phase-space or capture models instead (Level C; BIB #63, #99). Second, the tunneling corrections, however sophisticated, remain semiclassical: deep-tunneling regimes at cryogenic temperatures can require instanton or exact quantum dynamics, and the crossover temperature T_c = ħω_b/(2πk_B) = hcν̃_b/(2πk_B) below which tunneling dominates over thermal activation is the diagnostic quantity — for an imaginary frequency ν̃_b = 1000 cm⁻¹, T_c ≈ 229 K, so many atmospheric and combustion reactions operate near or below their crossover (Level B; BIB #2, #98, #99, #132).

## 5.6 RRKM theory, master equations, and the fall-off curve

For unimolecular reactions at specified energy, the **RRKM** (Rice–Ramsperger–Kassel–Marcus) rate constant is

k(E) = N‡(E − E_0) / [h ρ(E)],

where N‡(E−E_0) is the sum of states of the transition state at available energy E−E_0 and ρ(E) the density of states of the reactant — the microcanonical TST result obtained by replacing the canonical partition-function ratio with state counts (Level A for the formula's derivation; BIB #60, #61, #98). Whitten–Rabinovitch-type semiclassical approximations evaluate N and ρ from molecular parameters without full state counting, and canonical RRKM is recovered by Boltzmann-averaging k(E) over ρ(E)e^{−E/k_BT} (Level B; BIB #60, #98). When collisions compete with reaction, the energy-resolved rate must be embedded in a **master equation**: populations n(E,t) obey dn(E,t)/dt = Σ_{E'} [P(E→E')n(E') − P(E'→E)n(E)] − k(E)n(E) + collisional gain/loss terms, solved to steady state or time dependence (Level A for the structure; BIB #60, #99–#101).

The competition between collisional activation and unimolecular decay produces the **fall-off curve**. The Lindemann two-channel model gives the observed first-order rate constant

k_obs = k_1 k_2 [M] / (k_{−1}[M] + k_2),

which is second order in [M] at low pressure (activation is rate-limiting) and first order at high pressure (decay of energized molecules is rate-limiting), with turnover near [M] ~ k_2/k_{−1} — the same crossover estimated in Part 4 §4.5 (Level A; BIB #60, #61). The full Lindemann–Troe interpolation between the low-pressure limit k_0[M] and high-pressure limit k_∞ is

k = k_∞ · (k_0[M]/k_∞) / (1 + k_0[M]/k_∞) · F_cent^{1/(1+[log10(k_0[M]/k_∞)/N]²)},

with N ≈ 0.75 − 1.27 log10 F_cent a weakly varying broadening parameter; F_cent = 1 recovers pure Lindemann (two-plateau) behavior, while F_cent < 1 captures the experimentally observed broadening of the fall-off region (Level B; BIB #60, #99–#101). Pressure-dependent rate measurements in shock tubes and flow reactors determine k_0 and k_∞ experimentally, and Troe's parametrization is the standard fitting framework of combustion and atmospheric chemistry (Level B; BIB #100, #101, #116, #132). A numerical check fixes the interpolation's character. Take k_0 = 10⁻¹² cm³ molecule⁻¹ s⁻¹, k_∞ = 10¹³ s⁻¹ (units mixed deliberately to show the conversion discipline: k_0[M] must be in s⁻¹ before the ratio is formed). At [M] = 10¹⁸ molecule cm⁻³, k_0[M] = 10⁶ s⁻¹, so k_0[M]/k_∞ = 10⁻⁷ — deeply in the low-pressure regime, k_obs ≈ k_0[M] = 10⁶ s⁻¹. At [M] = 10²¹ molecule cm⁻³ (~40 atm), k_0[M] = 10⁹ s⁻¹, ratio 10⁻⁴ — still low-pressure. Only when k_0[M] ~ k_∞ does the fall-off begin; for typical unimolecular decompositions the turnover pressure is tens to hundreds of atmospheres, which is why fall-off curves require shock-tube or high-pressure flow experiments rather than ordinary kinetics benches (Level C for the illustrative constants; BIB #60, #100, #116, #132).

## 5.7 Kramers rate expressions and the Grote–Hynes correction

For a reaction coordinate coupled to a thermal bath, Kramers's spatial-diffusion (moderate-to-high friction) rate for escape over a parabolic barrier of height ΔV is

k_Kramers = (ω_a/2π) · [√(ζ²/4 + ω_b²) − ζ/2] / ω_b · exp(−ΔV/k_BT),

where ω_a is the reactant-well angular frequency, ω_b the magnitude of the imaginary barrier frequency, and ζ the friction coefficient in frequency units. The correct limits are instructive: as ζ → 0 the bracketed factor tends to unity and k → (ω_a/2π)e^{−ΔV/k_BT}, the TST attempt frequency; as ζ → ∞ the bracket tends to ω_b²/ζ and k → (ω_a ω_b/2πζ)e^{−ΔV/k_BT} ∝ ζ⁻¹ — overdamped diffusive crossing. **Correction note:** the expression printed in Inst-03 §4.6 placed ζ rather than ω_b in the denominator of the prefactor, which diverges as ζ → 0 and is inconsistent with the TST limit; the form above is the standard Kramers result (Level A for the corrected expression; BIB #8, #45; erratum flagged in the SESSION CONTINUITY RECORD).

At *low* friction the bottleneck reverses: the reaction coordinate is underdamped, and the rate-limiting step is pumping energy from the bath into the coordinate — the **energy-diffusion** regime, where k rises approximately linearly with ζ and is governed by the energy-transfer kernel of the master equation (Part 4 §4.5) rather than by spatial crossing (Level B; BIB #45–#47). A useful interpolation between the two Kramers limits is the **Mel'nikov–Meshkov** form, which patches the energy-diffusion and spatial-diffusion rates through the turnover region; the exact turnover still requires solving the full Klein–Kramers equation in phase space or the reactive-flux correlation function of Part 4 §4.8 (Level B; BIB #45–#47). **Grote–Hynes theory** replaces the static ζ by a frequency-dependent friction ζ̂(ω) evaluated self-consistently at the reactive frequency λ_b, which solves λ_b = ω_b²/[λ_b + ζ̂(λ_b)] in mass-weighted form; the resulting transmission coefficient κ_GH = λ_b/ω_b multiplies the TST rate. The physical content is that solvent relaxation on timescales comparable to barrier crossing *helps* the reaction — a fast-relaxing solvent presents low effective friction at the reactive frequency even when its zero-frequency friction is large (Level B; BIB #46, #47, #73). For electron transfer this is the origin of the solvent-controlled adiabatic limit (§5.9) (Level B; BIB #46, #47).

## 5.8 The Smoluchowski diffusion-controlled rate

When every encounter reacts, transport to the encounter surface is rate-limiting and the rate constant is purely diffusive:

k_D = 4π(D_A + D_B) R_AB   [m³ s⁻¹ per pair],

with D_i the diffusion coefficients and R_AB the reaction radius (Level A; BIB #41, #73). For two small molecules in water at 298 K with D ~ 10⁻⁹ m² s⁻¹ and R ~ 0.5 nm, k_D ~ 4π·2×10⁻⁹·5×10⁻¹⁰ ≈ 1.3×10⁻¹⁷ m³ s⁻¹ per pair — about 7×10⁹ dm³ mol⁻¹ s⁻¹ molar, i.e., essentially every collision complex in solution reacts (worked evaluation in Inst-01 §2.4). Real reactions have finite intrinsic reactivity, and **Collins–Kimball** interpolation gives the partially diffusion-controlled rate

1/k_obs = 1/k_act + 1/k_D   ⟹   k_obs = 4πDR·k_act/(4πDR + k_act),

the harmonic-mean form: slow intrinsic kinetics dominate when k_act ≪ k_D, diffusion dominates when k_D ≪ k_act, and the crossover defines the diffusion-controlled regime (Level B; BIB #41, #60). **Geminate recombination** — the fate of a pair created in proximity, e.g., a photodissociation fragment pair — is governed by the same diffusion equation with an inner-boundary (radiation) condition at R_AB; the survival probability S(t) for an initially contact-separated pair decays on the diffusive timescale τ_D ~ R_AB²/(6D) ~ tens of picoseconds for small molecules in water (the Smoluchowski first-passage result), which is why geminate effects dominate ultrafast photochemistry: a fraction of photofragments recombines before escaping the solvent cage, and cage-escape yields are direct measures of the competition between diffusion and reaction (Level B; BIB #41, #55, #73).

## 5.9 The Marcus electron-transfer equation

For outer-sphere electron transfer, Marcus theory (Part 2 §2.7) gives the nonadiabatic rate

k_ET = k_0 exp(−ΔG‡/k_BT),   ΔG‡ = (λ + ΔG°)²/(4λ),   λ = λ_in + λ_out,

with λ_in the inner-sphere (bond-length, high-frequency vibrational) reorganization energy and λ_out the solvent (outer-sphere) reorganization energy, well approximated by the dielectric continuum form λ_out = (e²/8πε_0)(1/a − 1/(2R_D))·(1/n_op² − 1/n_s²) for donor–acceptor separation R_D in a solvent of static and optical dielectric constants n_s² and n_op² (Level A for the ΔG‡ form; BIB #19, #20, #73, #74). The prefactor in the nonadiabatic (weak-coupling) limit is

k_0 = (2π/ħ) V² (4πλk_BT)^{−1/2},

the Fermi golden-rule rate with V the electronic coupling and the Gaussian lineshape arising from the classical solvent coordinate (Level B; BIB #19, #20, #73). In the adiabatic limit (strong coupling) k_0 instead becomes a nuclear-frequency factor times an electronic transmission probability, and solvent dynamics enters through the frequency-dependent friction of §5.7 — the solvent-controlled regime (Level B; BIB #46, #47, #109). The full temperature dependence is richer than the simple Gaussian form: the **Sumi–Marcus** and **Jortner–Bixon** quantum corrections replace the classical solvent coordinate with quantum-mechanical nuclear wavefunctions, producing a sum of Marcus-like terms weighted by Franck–Condon factors of the accepting solvent modes — essential at cryogenic temperatures or for high-frequency intramolecular modes where ħω ≫ k_BT (Level B; BIB #19, #20, #73, #74). The **Hush model** provides the spectroscopic counterpart: intervalence-charge-transfer band lineshapes in mixed-valence complexes directly image the same parabolas, with band energy E_op = λ + ΔG° and band shape reporting λ and the electronic coupling V — a rare case where the rate-theory parameters are measurable independently of kinetics (Level B; BIB #73, #94).

**Worked example — nonadiabatic Marcus rate.** Take λ = 1.00 eV, ΔG° = −0.50 eV, electronic coupling V = 10 meV, T = 298 K. Then ΔG‡ = (1.00 − 0.50)²/(4·1.00) = 0.0625 eV; k_BT = 0.025693 eV (Part 4 §4.13), so exp(−ΔG‡/k_BT) = exp(−2.432) = 0.0878. For k_0 use ħ = 6.5821×10⁻¹⁶ eV·s: 4πλk_BT = 4π·1.00·0.025693 = 0.3228 eV², so (4πλk_BT)^{−1/2} = 1.760 eV⁻¹; (2π/ħ)V² = 2π·(1.0×10⁻² eV)²/(6.5821×10⁻¹⁶ eV·s) = 9.55×10¹¹ eV s⁻¹. Then k_0 = 9.55×10¹¹ × 1.760 = 1.68×10¹² s⁻¹ and k_ET = 1.68×10¹² × 0.0878 = **1.5×10¹¹ s⁻¹**. Unit check: V² has eV², divided by ħ (eV·s) gives eV s⁻¹, times the eV⁻¹ lineshape factor gives s⁻¹ — consistent. The result sits near the solution-phase encounter/diffusion ceiling (~10¹⁰–10¹¹ s⁻¹ for contact pairs), signaling that at V = 10 meV the reaction is effectively activationless-to-barrierless and the nonadiabatic prefactor overestimates what a finite encounter rate allows; this is the standard caution that Marcus k_ET must be compared against k_D before interpretation (Level C for the illustrative parameters; BIB #19, #20, #73, #109).

**Figure 5.1 (described).** *Marcus parabolas*: a schematic plot of free energy G versus a solvent-polarization (or generalized) coordinate q. Two identical-curvature parabolas represent the reactant (D⁻A⁺) and product (D⁺A⁻) free-energy surfaces, displaced horizontally by the reorganization energy λ and vertically by ΔG°. The intersection point defines the transition state; vertical arrows mark ΔG‡ = (λ+ΔG°)²/4λ on the product side and show the inverted-region behavior for ΔG° < −λ, where the barrier rises again despite increased driving force. The figure is the standard diagnostic of ET energetics (Level B; BIB #19, #20, #73).

## 5.10 Onsager reciprocal relations and entropy production

Near equilibrium, irreversible thermodynamics writes phenomenological laws coupling fluxes to forces:

J_i = Σ_j L_ij X_j,   with   L_ij = L_ji   (Onsager reciprocity),

where J_i are fluxes (particle, heat, charge, reaction extent) and X_j the conjugate thermodynamic forces (−∇(μ/T), ∇(1/T), −∇(φ/T), affinity/T for reactions) (Level A for the structure; BIB #43, #44). The entropy production rate density is σ = Σ_i J_i X_i ≥ 0 — the local statement of the second law — and Onsager's theorem states that the matrix L is symmetric *provided the fluxes and forces are chosen as time-derivatives of state variables and the system is in the linear (near-equilibrium) regime with microscopic reversibility* (Level A; BIB #43). The reciprocity has direct chemical-physics content: it is the reason thermoelectric, electrokinetic, and chemiosmotic couplings are constrained — e.g., the equality of the Seebeck and Peltier coefficients — and its breakdown signals departure from linear response or from time-reversal-symmetric microscopic dynamics (Level B; BIB #43, #44). Far from equilibrium σ remains non-negative but the L-matrix need not be symmetric, and the appropriate framework becomes Prigogine's dissipative-structure theory (Part 6 §6.9) (Level B; BIB #51–#53). Fluctuation–dissipation relations connect the same L_ij to equilibrium correlation functions — the classical statement that spontaneous fluctuations and forced responses share one microscopic origin (Level A; BIB #42, #43). A concrete chemical-physics example fixes the content: for a dilute reactive gas or solution, the chemical affinity A = −Δ_rG/T plays the role of force conjugate to the reaction-extent flux J_r = dξ/dt, giving σ = J_r A/T ≥ 0 — the entropy production of a chemical reaction is its affinity times its rate divided by temperature, which is the thermodynamic statement that spontaneous reactions produce positive entropy while equilibrium reactions produce none (Level B; BIB #43, #51).

## 5.11 Kubo relaxation formulas and spectral detailed balance

Linear response theory expresses any observable's relaxation after a perturbation through equilibrium time-correlation functions. The response function and the relaxation (correlation) function are related by

χ(t) = (i/ħ) θ(t) ⟨[B(t), A(0)]⟩,   Φ(t) = ⟨A(t)A(0)⟩/⟨A²⟩,

with χ the causal response of B to a force conjugate to A, and Φ the normalized autocorrelation whose decay times are the system's relaxation times (Level A; BIB #42, #73). The frequency-domain representation — the spectral function S(ω) = ∫_{−∞}^{∞} dt e^{iωt} ⟨A(t)A(0)⟩ — connects to measurable lineshapes: absorption is proportional to the imaginary part of the susceptibility, which is the sine transform of the correlation function (Level A; BIB #42, #82). Detailed balance appears in spectra as the quantum symmetry

S(−ω) = e^{−βħω} S(+ω),   i.e.,   S(ω)/S(−ω) = e^{βħω},

stating that emission at ω is exponentially weaker than absorption at −ω by the Boltzmann factor — the detailed-balance condition that makes every spectrum a thermometer of the system's effective temperature, and the same relation that enforces Einstein's A/B coefficients in §5.12 (Level A; BIB #42, #72). These formulas are the mathematical content of "spectroscopy measures dynamics": the lineshape is the Fourier transform of the correlation function, so linewidths report dephasing and population relaxation (Part 4 §4.11) (Level B; BIB #42, #82). The classical limit is worth noting for continuity with Part 5.10: as ħω ≪ k_BT, the detailed-balance ratio e^{βħω} → 1 + βħω, and the quantum FDT reduces to the classical fluctuation–dissipation theorem χ″(ω) = (βħω/2)S(ω)-type relations — the bridge between Kubo's quantum formalism and Onsager's classical irreversible thermodynamics (Level A; BIB #42, #43).

## 5.12 Spectroscopic equations

The term-value formulas of molecular spectroscopy are the most concrete equations in the corpus, each an asymptotic expansion in a small parameter hierarchy (rotation ≪ vibration ≪ electronic) (Level A; BIB #71, #72):

- **Rigid rotor:** E_J = BJ(J+1) − D_J[J(J+1)]² with B = h/(8π²cI) in cm⁻¹ (I the moment of inertia); centrifugal distortion D_J corrects for bond stretching at high J (Level A; BIB #12, #71).
- **Harmonic oscillator:** G(v) = ω_e(v + ½), equally spaced levels; real bonds are anharmonic, G(v) = ω_e(v+½) − ω_e x_e(v+½)² + ω_e y_e(v+½)³…, with x_e the anharmonicity constant that compresses the level spacing and ultimately limits the number of bound vibrational states (Level A; BIB #12, #71).
- **Vibration–rotation term values:** F_v(J) = B_v J(J+1) − D_v[J(J+1)]² with B_v = B_e − α_e(v+½), giving P/R branch positions ν̃ = ν̃_0 + (B′+B″)m + (B′−B″)m² for m = ±1, ±2… (Level A; BIB #12, #71).
- **Electronic term values:** T = T_e + G(v) + F_v(J), with Λ, Σ, Ω labels for angular momenta about the internuclear axis (Hund's cases) (Level B; BIB #12, #14, #90, #91).
- **Franck–Condon factors:** vibronic band intensities ∝ |⟨χ_v′|χ_v″⟩|² — the squared overlap of vibrational wavefunctions between electronic states, evaluated on the displaced/distorted multidimensional oscillator including Duschinsky rotation (Part 4 §4.2) (Level A; BIB #17, #68, #88).
- **Einstein relations:** A_21/B_12 = 8πhν³/c³ and g_1B_12 = g_2B_21 connect spontaneous emission, stimulated emission/absorption, and level degeneracies; the integrated absorption coefficient relates to the **oscillator strength** f through f = 4.32×10⁻⁹ ∫ ε(ν̃) dν̃ with ε the molar decadic absorptivity — a directly measurable, dimensionless measure of transition strength (Level A; BIB #71, #72, #96). The quantum FDT of §5.11 guarantees these relations are consistent with the spectral detailed-balance symmetry (Level A; BIB #42, #72).

## 5.13 Selection rules as equations

Selection rules are symmetry constraints expressed as selection equations on quantum numbers and transition moments (Level A; BIB #71, #72):

- **Rotational (one-photon electric dipole):** ΔJ = 0, ±1 with J = 0 ↮ 0 excluded; for Σ–Σ transitions ΔJ = ±1 only; parity must change (+ ↔ −) for electric-dipole transitions in the molecule-fixed frame (Level A; BIB #71).
- **Vibrational:** within the harmonic approximation only Δv = ±1 fundamentals are IR-active; overtones and combination bands appear only through anharmonicity or vibronic borrowing (Herzberg–Teller mechanism, Part 4 §4.11) (Level A; BIB #71).
- **Raman:** ΔJ = 0, ±2 (rotational Raman) and Δv = ±1 with the polarizability derivative as transition moment — the mutual-exclusion structure of §4.11 follows directly (Level A; BIB #71, #72).
- **IR intensity:** I_IR ∝ |⟨ψ_f|∂μ/∂Q_k|ψ_i⟩|² — proportional to the squared transition dipole, which for a fundamental equals |∂μ/∂Q_k|² times the vibrational matrix element; modes with ∂μ/∂Q = 0 by symmetry are IR-inactive (Level A; BIB #12, #71).
- **Raman intensity:** I_Raman ∝ |⟨ψ_f|∂α/∂Q_k|ψ_i⟩|² with α the polarizability tensor — different symmetry species, hence complementary spectra (Level A; BIB #12, #71).
- **Nuclear-spin statistics:** allowed J values restricted by exchange symmetry of identical nuclei — e.g., alternating intensity in H₂ rotational Raman and missing lines in O₂ (Level A; BIB #71, #72).

Forbidden transitions are not zero but weak: magnetic-dipole, electric-quadrupole, and vibronically borrowed intensity provide the intensity floor, and these "forbidden" bands carry the spin-orbit and fine-structure information that allowed transitions hide (Level B; BIB #71, #72, #88). The practical consequence is that selection rules are simultaneously a computational filter — a symmetry-adapted basis block-diagonalizes the Hamiltonian so only symmetry-allowed couplings need be computed — and an experimental diagnostic: an unexpectedly strong "forbidden" band signals either lowered symmetry (a phase transition, a defect site, an isotopologue) or breakdown of the approximation that produced the rule (Level B; BIB #71, #72).

## 5.14 Surface-kinetics equations

On surfaces, coverage θ replaces concentration as the state variable. The **Langmuir isotherm** for non-dissociative adsorption A(g) ⇌ A(ads) is

θ = KP/(1 + KP),   K = k_ads/k_des,

approaching θ → 1 at high pressure; dissociative adsorption A₂ ⇌ 2A(ads) gives θ = √(K₂P)/(1 + √(K₂P)) (Level A; BIB #26, #78). **Langmuir–Hinshelwood** kinetics assume both reactants adsorbed and react on the surface: r_LH = k θ_A θ_B (with the mixed form r = kK_AK_BP_A P_B/(1+K_A P_A+K_B P_B)² when coverages are competitive); **Eley–Rideal** kinetics assume one adsorbed reactant strikes a gas-phase molecule: r_ER = k θ_A P_B or k θ_A θ_B^gas-equivalent flux form (Level B; BIB #26, #78). Rate maxima versus pressure or composition — volcano curves — arise whenever binding must be strong enough to hold reactants but weak enough to release products; the **Sabatier principle** is the qualitative statement, and scaling relations make it semi-quantitative (Level B; BIB #27, #34, #78, #79).

For electrocatalysis the **computational hydrogen electrode** (CHE) equation maps DFT total energies to potential-dependent free energies:

ΔG(U, pH) = ΔE_DFT + ΔZPE − TΔS + ΔG_U − ΔG_pH,

with ΔZPE the zero-point-energy correction, ΔS the entropy change (often approximated by tabulated gas-phase values), ΔG_U = −neU the electron free-energy shift at electrode potential U versus the reversible hydrogen electrode, and ΔG_pH = −k_BT ln(10)·n_H·pH the proton chemical-potential correction (Level B; BIB #32, #33, #78, #121). The CHE framework assumes the computational hydrogen electrode's thermodynamic reference is exact and neglects explicit solvent and potential-dependent coverage — its errors are the dominant uncertainty in computational electrocatalysis (Level C; BIB #32, #33, #121). A worked check on the isotherm makes the coverage language concrete: for CO adsorption on Pt with K = 10³ atm⁻¹ at 500 K (illustrative), θ = KP/(1+KP) gives θ = 0.909 at P = 10⁻² atm and θ = 0.9901 at P = 10⁻¹ atm — the isotherm saturates quickly, so LH rates r = kθ_Aθ_B become nearly pressure-independent at high coverage, the classic signature that distinguishes LH from ER kinetics experimentally (Level C for the illustrative K; BIB #26, #78).

## 5.15 Combustion equations

The **laminar burning velocity** s_u is defined by the mass flux through the flame front divided by the unburned-gas density: s_u = ṁ/(ρ_u A) = ρ_b v_b/(ρ_u) in the steady planar frame, with units m s⁻¹ (Level A; BIB #100–#103). The simplest predictive model is the thermal-diffusive theory, which balances heat conduction ahead of the front against reaction heat release: s_u² ≈ (λ/ρc_p)_u · (reaction-rate term)/(ρ_u c_p (T_b − T_u))·exp(−E_a/RT_b)-type scaling, giving the Frank-Kamenetskii activation-energy asymptotics — in the limit E_a/RT_b ≫ 1 the burning velocity acquires the characteristic exponential factor exp(−E_a/2RT_b) times algebraic factors in transport properties, so modest changes in E_a or T_b produce large changes in s_u (Level B; BIB #100–#105). The **Zeldovich–von Neumann–Döring (ZND)** detonation model reduces the detonation structure to three conservation laws across the reaction zone — mass flux ρu = const, momentum ρu² + P = const, energy h + u²/2 = const — supplemented by the reaction-progress equation; the Chapman–Jouguet condition selects the self-sustained velocity D_CJ ≈ √(2(γ²−1)q) for an idealized strong detonation with energy release q per unit mass and isentropic exponent γ (Level B; BIB #100–#102, #104). Soot inception is treated phenomenologically as PAH nucleation followed by surface growth and coagulation — the detailed chemistry is mechanism-dependent, so engineering models parametrize inception with empirical correlations (Level C; BIB #100, #105). Evaluated rate constants for the underlying elementary steps come from the JPL/IUPAC atmospheric-kinetics evaluations and the detailed combustion mechanisms of Warnatz and Law (Level B; BIB #100, #101, #116, #132). The detonation equations deserve one more line of interpretation: the ZND structure is a *deflagration-to-detonation* idealization in which the leading shock compresses and heats the gas to autoignition, after which a thin reaction zone releases energy that sustains the shock; real detonations exhibit cellular instability — transverse waves that corrugate the front — which the one-dimensional ZND model cannot capture, and which is why detonation velocity measurements scatter around D_CJ by a few percent rather than matching it exactly (Level B; BIB #100–#102, #104).

## 5.16 DLVO interaction and complex-fluid model equations

The **DLVO** (Derjaguin–Landau–Verwey–Overbeek) interaction free energy between charged colloidal particles is the sum of electrostatic double-layer repulsion and van der Waals attraction:

V_DLVO(R) = V_elec(R) + V_vdW(R),

with V_elec the screened-Coulomb (Debye–Hückel) repulsion decaying as e^{−κR} at center-to-center separation R (κ the inverse Debye length) and V_vdW the non-retarded attraction ∝ −A_H/R for spheres at large separation; at contact the sphere–sphere expressions include geometric factors (Level B; BIB #50, #107). The **Hamaker constant** A_H sets the attraction strength; its approximate form combines the zero-frequency (entropic, ∝ k_BT) and dispersion (∝ hν_e, electronic absorption frequency) contributions:

A_H ≈ (3/4)k_BT [(ε_1−ε_3)/(ε_1+ε_3)]² + (3hν_e/16√2) · [(n_1²−n_3²)²/((n_1²+n_3²)^{3/2}(√(n_1²+n_3²)+√(2n_3²)))],

with ε_i dielectric constants and n_i refractive indices of particle (1) and solvent (3); the full expression sums over absorption frequencies (Level B; BIB #15, #16, #107). Colloid stability — the balance of V_elec against V_vdW — is the physical content of DLVO: secondary minima give reversible flocculation, primary minima irreversible coagulation, and the critical coagulation concentration is where the barrier disappears (Level B; BIB #50, #107). The theory's known failures are as instructive as its successes: it assumes pairwise additivity (breaks down at high ionic strength or concentrated dispersions), treats the surface potential as constant rather than charge-regulating, neglects hydration and steric stabilization (the reason modern colloids use polymer brushes DLVO cannot describe), and omits retardation of the van der Waals term at separations comparable to the absorption wavelength — each failure marks an active research area in colloid and interface science (Level C; BIB #50, #107).

For self-assembled surfactant systems, the **micelle equilibrium** treats aggregation as a mass-action law: X_n ⇌ nX_1 with equilibrium constant K_n = [X_n]/[X_1]^n; above the **critical micelle concentration** (cmc), added surfactant populates micelles rather than monomers, and the cmc marks a sharp transition in surface tension and transport properties — the thermodynamic signature of amphiphilic self-assembly (Level B; BIB #50, #107). The **Gray–Scott** model — a two-variable reaction–diffusion system ∂u/∂t = D_u∇²u − uv² + f(1−u), ∂v/∂t = D_v∇²v + uv² − (f+k)v — generates the stationary spots, stripes, and labyrinth patterns that model Turing-type pattern formation, while the abstract **Belousov–Zhabotinsky** kinetics (Field–Körös–Noyes scheme) provides the chemical realization of oscillations and excitability in a stirred reactor (Level B; BIB #51–#53).

## 5.17 Equation catalog

Table 5.1 collects the working equations of Parts 4–5 with their regimes of validity. The catalog's function is navigational: each row names the equation, its symbols, units, and the physical assumption that fails first when the equation is pushed outside its domain.

**Table 5.1 — Chemical-physics equation catalog (selected).**

| Equation | Symbols/units | Key assumption | First failure mode |
|---|---|---|---|
| k = A e^{−E_a/RT} | A: rate units; E_a: J mol⁻¹ | single barrier, T-independent mechanism | chain/diffusion control |
| k = σv̄N_A e^{−E_0/RT} | σ: m²; v̄: m s⁻¹ | hard sphere, threshold energy | energy-dependent σ, orientation |
| k = κ(k_BT/h)e^{−ΔG‡/RT} | k_BT/h: s⁻¹ | thermalized TS, no recrossing | barrierless, non-equilibrium |
| k^CVT = min_s k^GT(s) | s: reaction coordinate | MEP well-defined | multiple channels |
| k(E) = N‡(E−E_0)/hρ(E) | N‡, ρ: states per energy | RRKM ergodicity | non-RRKM dynamics |
| k_obs fall-off (Troe) | k_0[M], k_∞: s⁻¹ | Lindemann two-channel + broadening | multiple TSs, chemical activation |
| k_Kramers (§5.7) | ω_a, ω_b, ζ: s⁻¹ | parabolic barrier, Markovian friction | memory, multidimensionality |
| k_D = 4π(D_A+D_B)R | m³ s⁻¹ per pair | every encounter reacts | finite k_act → Collins–Kimball |
| k_ET = k_0 e^{−ΔG‡/k_BT} | λ, ΔG°: J (or eV consistently) | classical solvent coordinate | nuclear tunneling, adiabatic limit |
| J_i = ΣL_ijX_j; L_ij=L_ji | L: Onsager coefficients | linear response, microscopic reversibility | far-from-equilibrium |
| S(−ω) = e^{−βħω}S(ω) | ω: rad s⁻¹ or cm⁻¹ | quantum detailed balance | none (exact) |
| E_J = BJ(J+1); G(v) = ω_e(v+½)−ω_ex_e(v+½)² | B, ω_e in cm⁻¹ | rigid rotor / Morse-like oscillator | centrifugal distortion, rotation–vibration coupling |
| f = 4.32×10⁻⁹∫ε dν̃ | f dimensionless; ε: dm³ mol⁻¹ cm⁻¹ | integrated band, decadic convention | overlapping bands |
| θ = KP/(1+KP); r_LH = kθ_Aθ_B; r_ER = kθ_A P_B | θ dimensionless; P: pressure | ideal Langmuir sites, no lateral interactions | dissociative/multilayer adsorption |
| ΔG = ΔE_DFT+ΔZPE−eU−TΔS (+pH corr.) | ΔG: eV per electron (CHE convention) | CHE reference, implicit solvent | coverage, explicit water |
| s_u = ṁ/(ρ_u A); D_CJ ≈ √(2(γ²−1)q) | s_u: m s⁻¹; q: J kg⁻¹ | planar steady flame / CJ idealization | turbulence, instability, real EOS |
| V_DLVO = V_elec+V_vdW; A_H formula | V: J; κ: m⁻¹ | pairwise additivity, constant potential | many-body, retardation |
| Gray–Scott ∂u/∂t = D_u∇²u−uv²+f(1−u) | D: m² s⁻¹; u,v dimensionless | two-variable reduction | full chemical mechanism |

**Figure 5.2 (described).** *Equation-family map*: a schematic diagram organizing the rate laws of this part into three families — (i) *activated-crossing* theories (Arrhenius, collision theory, Eyring TST, VTST, RRKM, Kramers), all expressing k as attempt frequency × Boltzmann factor × transmission/recrossing corrections; (ii) *transport-limited* theories (Smoluchowski, Collins–Kimball, Marcus adiabatic limit, diffusion-controlled catalysis), where k is set by diffusion or solvent relaxation rather than the barrier; (iii) *spectroscopic/thermodynamic* formulas (term values, selection rules, Einstein relations, Onsager, Kubo), which relate measured spectra and fluxes to microscopic correlation functions. The figure's point is that the families overlap at their boundaries — the turnover regimes of §5.6–5.7 and the adiabatic/nonadiabatic crossover of §5.9 are precisely where two descriptions must be matched (Level B; BIB #45–#47, #59–#61, #98–#101).

The catalog closes Part 5 and completes the "laws and equations" layer of the treatise: Parts 1–3 gave the conceptual and historical frame, Part 4 the mathematical machinery, and Part 5 the working formulas. Part 6 now turns to the *theoretical frameworks* — the coherent models (TST variants, Marcus-type ET, solvation, surface microkinetics, nonequilibrium thermodynamics) that organize these equations into predictive structures. (Level A; BIB #59–#65, #98–#101.)

---

*Installment 4 ends at §5.17, completing Part 5. Installment 5 begins Part 6 (Theoretical Frameworks & Models, §§6.1–6.9).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        39 — Chemical Physics
CURRENT DOCUMENT ID:   PHYS-D39
CURRENT PART:          5 (complete)
CURRENT CHAPTER:       Ch. 1–5 (Parts 1–5)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.7); Part 2 (§§2.1–2.14); Part 3 (§§3.1–3.12);
                       Part 4 (§§4.1–4.13); Part 5 (§§5.1–5.17 complete)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 (§§6.1–6.9), Parts 7–15 (see TOC)
APPROXIMATE WORD COUNT: 7,477 (wc -w); cumulative ~28,461 of 85,000 target
SOURCES CONSULTED:     BIB #1 (Arrhenius), #3–4 (Eyring), #8–9 (Kramers),
                       #12–16 (Herzberg/London), #17 (FC), #19–20 (Marcus),
                       #26–27 (Langmuir/Sabatier), #30–34 (d-band/scaling/CHE),
                       #41 (Smoluchowski), #42–44 (Kubo/Onsager), #45–47 (Kramers/Grote–Hynes),
                       #50–53 (DLVO/BZ/Prigogine), #55 (ultrafast), #59–65 (kinetics texts),
                       #68–72 (spectroscopy texts), #73–74 (Nitzan/Bagchi),
                       #78–79 (surface texts), #82 (spectroscopy reviews),
                       #88–91 (nonadiabatic/spectroscopy), #96–97 (Einstein/oscillator strength),
                       #98–105 (VTST/RRKM/combustion), #107 (DLVO), #108–109 (solvation dynamics),
                       #113–116 (rates reviews/CODATA/NIST/JPL), #121 (Materials Project),
                       #122 (IUPAC), #123–124 (Laidler histories), #129–130 (MCTDH primaries — noted,
                       not required by this part), #131 (Wilson collision theory), #132 (JPL 25-1)
EQUATIONS DOCUMENTED:  nuclear Schrödinger (t-dep & t-indep); Arrhenius k=Ae^{−Ea/RT} &
                       modified Arrhenius k=AT^n e^{−Ea/RT}; collision theory k=σv̄N_A e^{−E0/RT}
                       with v̄=√(8kBT/πμ); Eyring k=κ(kBT/h)e^{−ΔG‡/RT} and partition-function form;
                       CVT k^GT(T,s)/min_s; μVT N(E,s)/hρ(E); RRKM k(E)=N‡(E−E0)/hρ(E);
                       Whitten–Rabinovitch state counting; master-equation steady state;
                       Lindemann k_obs=k1k2[M]/(k−1[M]+k2); Troe fall-off interpolation;
                       Kramers spatial-diffusion rate [CORRECTED prefactor — see note];
                       energy-diffusion limit; Grote–Hynes λ_b self-consistency;
                       Smoluchowski k_D=4π(D_A+D_B)R; Collins–Kimball 1/k=1/k_act+1/k_D;
                       Marcus k_ET=k0 e^{−ΔG‡/kBT}, ΔG‡=(λ+ΔG°)²/4λ, k0=(2π/ħ)V²(4πλkBT)^{−1/2}
                       [worked example: λ=1.00 eV, ΔG°=−0.50 eV, V=10 meV, T=298 K → k≈1.5×10¹¹ s⁻¹];
                       Onsager J_i=ΣL_ijX_j, L_ij=L_ji; entropy production σ=ΣJ_iX_i;
                       Kubo χ(t), Φ(t), spectral S(ω); detailed balance S(−ω)=e^{−βħω}S(ω);
                       rigid rotor E_J=BJ(J+1); anharmonic oscillator G(v)=ω_e(v+½)−ω_ex_e(v+½)²;
                       vibration–rotation F_v(J)=B_vJ(J+1); electronic term values;
                       FC factors |⟨χ'|χ''⟩|²; Einstein A/B relations; oscillator strength
                       f=4.32×10⁻⁹∫ε dν̃; selection rules ΔJ=0,±1/±2, Δv=±1;
                       IR ∝|∂μ/∂Q|², Raman ∝|∂α/∂Q|²; Langmuir θ=KP/(1+KP);
                       LH r=kθ_Aθ_B; ER r=kθ_A P_B; volcano/Sabatier;
                       CHE ΔG=ΔE_DFT+ΔZPE−eU−TΔS(+pH); laminar burning velocity;
                       ZND conservation laws & D_CJ≈√(2(γ²−1)q); Frank-Kamenetskii exp(−Ea/2RT_b);
                       DLVO V=V_elec+V_vdW; Hamaker A_H two-term form; micelle mass-action/cmc;
                       Gray–Scott & BZ model equations
IMPORTANT CONCEPTS ESTABLISHED: equation-as-approximation epistemology; partition-function
                       bookkeeping in TST; dividing-surface variational principle;
                       microcanonical vs canonical VTST; RRKM state counting; Troe fall-off
                       broadening; Kramers turnover regimes; frequency-dependent friction;
                       encounter vs activation control (Collins–Kimball); Marcus nonadiabatic
                       prefactor & solvent-controlled limit; Onsager reciprocity & linear
                       irreversible thermodynamics; Kubo response & spectral detailed balance;
                       term-value hierarchy & selection-rule equations; Langmuir/LH/ER
                       microkinetics; CHE computational electrocatalysis; thermal-diffusive
                       flame theory & CJ detonation; DLVO stability & Hamaker constant;
                       micelle equilibrium; Gray–Scott/Turing patterns
CROSS-REFERENCES CREATED: D04 (units), D06 (thermo), D07 (stat mech), D19 (molecular
                       structure), D20 (QM), D28 (materials/surfaces), D36–D37 (plasma/
                       atmospheric), D38 (biophysics), D42 (computational), D49–D50
                       (nonlinear/complex systems)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: CORRECTION — Inst-03 §4.6 Kramers prefactor had ζ (not ω_b)
                       in the denominator of the bracketed factor, giving wrong low-friction
                       asymptotics; corrected form used here (§5.7). 00_metadata.json equation
                       entry updated to match. Flagged for audit.
EXACT NEXT GENERATION TASK: Write PHYS-D39-Inst-05.md — Part 6 Theoretical Frameworks & Models
                       (§§6.1–6.9): TST family detail (conventional/CVT/μVT/VTST+SCT/history);
                       RRKM & master-equation frameworks (unimolecular, bimolecular, EE);
                       Kramers-type stochastic frameworks (1D Smoluchowski, GLE, GH,
                       multidimensional, reactive flux); Marcus-type ET (classical, quantum
                       corrections Sumi–Marcus/Jortner–Bixon, Hush, solvent vs nonadiabatic);
                       spectroscopic frameworks (rigid rotor→asymmetric top, vibronic,
                       Herzberg notation, time vs frequency domain, nonlinear response, 2D maps);
                       molecular-beam & scattering frameworks (Newton diagrams, opaque-sphere/
                       phase-shift, reaction paths, Polanyi rules); surface-science frameworks
                       (adsorption models BET/Temkin/Freundlich, LH/ER/MvK, d-band, scaling,
                       microkinetics); solvation frameworks (Born/Onsager continuum, explicit MD,
                       PMF+GLE, QC methods); nonequilibrium frameworks (Onsager LIT,
                       Prigogine, oscillation models Field–Noyes/Oregonator/Gray–Scott).
                       May now cite MCTDH primaries #129–#130 for wavepacket content.
```
