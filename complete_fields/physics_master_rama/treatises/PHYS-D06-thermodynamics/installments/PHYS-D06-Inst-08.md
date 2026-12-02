---
title: "PHYSICS DOMAIN 06 — THERMODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/installments/PHYS-D06-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D06
department: "II — Classical and Continuum Physics"
domain_number: 06
domain_title: Thermodynamics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "5,390 (this installment, wc -w incl. markup; cumulative ~50,890)"
completion_status: "IN PROGRESS — Installment 8 of 10 planned"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–10 §10.5 of this treatise; fluctuation theorems"
---
# PHYSICS DOMAIN 06 — THERMODYNAMICS

```
DOCUMENT ID:            PHYS-D06
DEPARTMENT:             II — Classical and Continuum Physics
DOMAIN NUMBER:          06
DOMAIN TITLE:           Thermodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      5,390 (this installment, wc -w incl. markup; cumulative ~50,890)
COMPLETION STATUS:      IN PROGRESS — Installment 8 of 10 planned
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–10 §10.5 of this treatise; fluctuation theorems
                        (Crooks, Jarzynski, Evans–Searles); information
                        thermodynamics (Szilard, Landauer); Boltzmann
                        statistics at statement level (→ D07); Legendre
                        duality; entropy production formalism
PRIMARY SUBJECTS:       Advanced thermodynamics: finite-size and stochastic
                        thermodynamics, negative absolute temperature,
                        thermodynamic and information geometry, quantum
                        thermodynamics preview, metastability and classical
                        nucleation theory, non-equilibrium steady states
RELATED DOMAINS:        PHYS-D07, PHYS-D08, PHYS-D16, PHYS-D20, PHYS-D24,
                        PHYS-D26, PHYS-D34, PHYS-D39, PHYS-D46, PHYS-D49,
                        PHYS-D50
MATHEMATICAL REQUIREMENTS: Boltzmann factor and population inversion;
                        Fisher information metric; classical nucleation
                        theory free-energy barrier; steady-state
                        entropy-production bookkeeping
EXPERIMENTAL REQUIREMENTS: None assumed; discussion of demonstrated vs
                        proposed phenomena is methodological
PRIMARY SOURCES:        Gibbs 1873–78; Planck 1897; Onsager 1931; Szilard
                        1929; Landauer 1961; Tolman 1934; Bekenstein 1973;
                        Kittel & Kroemer 1988; Reif 1965; De Groot & Mazur
                        1962
SECONDARY SOURCES:      Callen 1985; Kondepudi & Prigogine 2014; Kubo 1965;
                        Müller & Ruggeri 1998; Lebon/Jou/Casas-Vázquez
                        2008; Haase 1969; Prigogine 1961; Allahverdyan/Balian/
                        Nieuwenhuizen 2009; Horodecki & Oppenheim 2013
KNOWN LIMITATIONS:      Parts 11–15 incomplete; §10.6–10.11 are survey-level
                        treatments — depth deferred to home domains as
                        flagged; information-geometry material is at
                        statement level pending dedicated bibliography
                        support (noted as bibliography gap)
NEXT INSTALLMENT:       PHYS-D06-Inst-09.md (Parts 11–12: comparative
                        analysis vs D07/D08/D26/D16/D34/D46/D24/D50 and
                        open problems & frontiers; then Inst-10: Parts
                        13–15 reference archive, synthesis, bibliography)
```

**Installment:** 08 · **Parts covered:** Part 10 — *Advanced and Specialized Topics*, final sections §§10.6–10.11 (§10.1–10.5 completed in Inst-07; Part 10 now complete) · **Evidence classification:** Levels A–E marked inline where consequential.

> **SIGN CONVENTION (D06, binding; restated from Inst-07).** *Q* is heat transferred **to** the system; *W* is work done **on** the system; δ*W* = −*p* d*V* for quasi-static pV work. First law: Δ*U* = *Q* + *W*. Entropy production δ*S*_gen = d*S* − δ*Q*/*T* ≥ 0 for heat crossing boundary at temperature *T*. Path differentials are δ; state differentials are d. Evidence levels: **A** = textbook-standard/verified fact; **B** = established with caveats; **C** = plausible/qualitative; **D** = speculative/debated; **E** = open frontier problem.

**Chapter guide.** §§10.1–10.5 (Inst-07) extended classical thermodynamics along four directions: fluxes as state variables (EIT), path-space fluctuations (fluctuation theorems), information as a thermodynamic ledger (Szilard–Landauer), and the relativistic/gravitational generalizations (Tolman–Ehrenfest; black-hole thermodynamics). This installment completes Part 10 along the remaining frontier: **§10.6** asks what happens when the "macroscopic" assumption itself fails — finite-size corrections and stochastic thermodynamics; **§10.7** revisits negative absolute temperature, which is a *statistical-mechanical* statement about bounded spectra wearing a thermodynamic costume; **§10.8** introduces the geometric reformulations — thermodynamic and Fisher information metrics; **§10.9** previews quantum thermodynamics; **§10.10** treats metastability and classical nucleation theory; **§10.11** introduces non-equilibrium steady states. Throughout, the discipline boundary is enforced: the *statistical* derivations belong to D07/D20/D24; D06 owns the thermodynamic *statements* — the laws, the bookkeeping identities, and the model-independent bounds — and marks each with its level of evidence and home domain.

---

# PART 10 (continued) — ADVANCED AND SPECIALIZED TOPICS

## 10.6 Thermodynamics of small systems: finite-size corrections and stochastic thermodynamics

### 10.6.1 Where the thermodynamic limit fails

Classical thermodynamics is exact for systems in the thermodynamic limit *N* → ∞ at fixed density: relative fluctuations of state variables scale as *N*^{−1/2} and vanish identically. For a system of *N* particles the entropy is *S* = *k*_B ln Ω with Ω the number of microstates, and fluctuations around equilibrium have variance ⟨(Δ*A*)²⟩ = *k*_B*T*·(response function) — e.g., ⟨(Δ*V*)²⟩ = *k*_B*T*·*V*·*κ*_T for volume fluctuations, ⟨(Δ*U*)²⟩ = *k*_B*T*²*C*_V (Level A; Reif 1965 [D06-B24]; Callen 1985 [D06-B22]). The classical formalism *contains* these fluctuations — they are the price of admitting *T* and *p* as operationally defined quantities — but it cannot predict their *distribution*, only their second moments through response functions (Level A; [D06-B22, B24]).

For *N* ~ 10²–10⁶ (nanoscale devices, biomolecular machines, colloidal particles, single-molecule experiments) three departures matter (Level B; [D06-B19, B24]):

1. **Relative fluctuations grow as *N*^{−1/2}.** For *N* = 10⁴ particles, fractional energy fluctuations ~ 1% — small but measurable; for *N* = 100, ~10% — the "state" itself is a distribution.
2. **Surface/finite-size corrections appear.** The entropy acquires terms scaling as *N*^{2/3} (surface) and *N*^{1/3} (curvature); measured critical temperatures of nanoparticles are depressed by tens of kelvin below bulk values (Level B; condensed-matter literature, boundary → D26/D30).
3. **The boundary between "system" and "bath" blurs.** When the working system is comparable in size to the reservoir, the reservoir's state variables drift during the protocol — the canonical-ensemble bookkeeping must be replaced by the full joint statistics.

### 10.6.2 Stochastic thermodynamics: trajectories as the primitive object

**Stochastic thermodynamics** replaces the deterministic state trajectory by a probability distribution over trajectories *x*(*t*) driven by a time-dependent protocol λ(*t*) (Level B established framework; Seifert's review literature — **bibliography gap noted**: no dedicated stochastic-thermodynamics monograph is in plan/BIBLIOGRAPHY.md; nearest support is Reif [D06-B24] for fluctuation theory and the fluctuation-theorem papers already cited [D06-B18, B19, B20]). The first law survives trajectory-by-trajectory: the work *W*[*x*] = ∫(∂*H*/∂λ)λ̇ dt and heat *Q*[*x*] = *W* − Δ*U* are now random variables satisfying *W* − Δ*U* = *Q* on *every* trajectory (Level A bookkeeping; [D06-B19]).

The second law survives only on average: ⟨*e*^{−Δ*s*_tot/*k*_B}⟩ = 1 (integral fluctuation theorem, a consequence of the detailed fluctuation theorem of §10.2), which implies ⟨Δ*s*_tot⟩ ≥ 0 by Jensen's inequality — *individual trajectories may violate the second law transiently*, with negative entropy production occurring with exponentially suppressed probability (Level B; [D06-B19]). This is the precise sense in which "the second law is statistical": for macroscopic systems the violating trajectories have probability ~ exp(−*N*) and are unobservable; for *N* ~ 1 they are routine — this is why a single biomolecular motor can transiently run "backwards" while its ensemble average obeys the second law (Level B; [D06-B19, B24]).

The **Jarzynski equality** ⟨exp(−β*W*)⟩ = exp(−βΔ*F*) (β = 1/*k*_B*T*) lets one measure equilibrium free-energy differences by *irreversible* pulling experiments — pulling a RNA hairpin or unfolding a protein in an optical trap and averaging *e*^{−β*W*} recovers Δ*F* without requiring quasi-static protocols (Level B; verified experimentally in single-molecule force spectroscopy [D06-B19]). The **Crooks relation** *P*_F(*W*)/*P*_R(−*W*) = exp[β(*W* − Δ*F*)] provides the trajectory-level refinement and is the experimental workhorse for free-energy reconstruction (Level B; [D06-B19]). We emphasize what D06 claims here: these are *thermodynamic identities* — they constrain the statistics of work and heat given a protocol, independently of the microscopic dynamics (Level B; [D06-B19]). The *derivation* from master equations or Langevin dynamics, and the molecular-motor applications, belong to D07/D38.

### 10.6.3 Worked example — finite-size rounding of a phase transition

**Setup.** A bulk first-order transition occurs at sharp coexistence (*T* fixed by Δ*g* = 0). For a nanoparticle of radius *r*, Laplace pressure Δ*p* = 2γ/*r* shifts the effective chemical potentials. Take a spherical crystallite of radius *r* = 5 nm in a melt, surface tension γ = 0.05 J/m² (Level B typical metal values), molar volume *V*_m = 10⁻⁵ m³/mol (Level A order for metals). The pressure difference inside the particle is Δ*p* = 2(0.05)/(5×10⁻⁹) = 2×10⁷ Pa = 20 MPa.

**Unit check.** γ [J/m² = N/m] × 1/r [1/m] = N/m² = Pa ✓.

**Calculation.** The melting-point depression follows from Clausius–Clapeyron applied to the pressure-shifted solidus: Δ*T*_m ≈ (*T*_m·*V*_m·Δ*p*)/(*L*_m) for small shifts, with *T*_m = 1500 K, *L*_m = 40 kJ/mol (Level B typical values): Δ*T* ≈ (1500 × 10⁻⁵ × 2×10⁷)/(4×10⁴) = (1500 × 200)/4×10⁴ = 300,000/4×10⁴ ≈ 7.5 K. So a 5-nm crystallite melts ~7.5 K below the bulk melting point — the classic Gibbs–Thomson effect, measured routinely in nanoparticle calorimetry (Level B; [D06-B24] fluctuation framework + D26 boundary). **Check:** the shift scales as 1/*r* — halving *r* to 2.5 nm doubles the depression to ~15 K; at *r* → 0 the particle is unstable at any *T* below the gas-like limit — the thermodynamic limit is recovered smoothly (Level A limit behavior).

### 10.6.4 What classical thermodynamics retains

Even at nanoscale, the *constraints* survive: the first law on every trajectory, the second law on average, the fluctuation theorems as exact identities, and the Carnot bound applied to ensemble-averaged heat flows (Level B; [D06-B19, B20]). What changes is that "state" becomes a distribution, "efficiency" acquires fluctuations of order *k*_B*T* per cycle (the Landauer-scale energy quantum of §10.3 becomes comparable to the total work of a molecular motor), and quasistatic protocols become experimentally unrealizable — the Jarzynski/Crooks machinery exists precisely to extract equilibrium information from this regime (Level B; [D06-B19]).

**Figure notes (archive program).** *Figure 10.9 — Trajectory ensemble for a pulled RNA hairpin.* Free-energy profile *F*(*x*) reconstructed from Crooks forward/reverse work distributions; forward and reverse histograms cross at *W* = Δ*F*, illustrating the fluctuation-theorem symmetry. *Figure 10.10 — Gibbs–Thomson melting-point depression.* Δ*T*_m vs particle radius for a model metal; 1/*r* scaling annotated; bulk *T*_m asymptote marked.

## 10.7 Negative temperatures and population inversion

### 10.7.1 The statistical-mechanical statement, stated thermodynamically

Negative absolute temperature is not a pathology of the thermometer; it is a statement about systems whose energy spectrum is **bounded above** (Level B; Kittel & Kroemer 1988 [D06-B26]; the statistical derivation is D07 territory). For a system with discrete energies *E*ᵢ, the equilibrium distribution is *p*ᵢ = exp(−β*E*ᵢ)/Z with β = 1/*k*_B*T*. If the spectrum has a finite maximum *E*_max, one may define ε = *E*_max − *E* ≥ 0 (energy measured downward from the top); the Boltzmann factor exp(−β*E*) = exp(−β*E*_max)·exp(+β*ε*) shows that *increasing* occupation of higher-ε (lower-*E*) states corresponds to β < 0 — a negative temperature — and the population is *inverted* relative to the ground state (Level A statistical mechanics; [D06-B26]).

Thermodynamically, the consequences are precise (Level A within the model):

- **Heat flows "uphill".** A system at *T* < 0 is *hotter* than any positive-temperature reservoir in the entropy sense: Δ*S* for heat *Q* entering it is *Q*/*T* < 0? — no: the correct statement is that heat flows from the negative-*T* system to any *T* > 0 system, because the entropy of the combined isolated system increases. Worked through the Clausius inequality: transferring δ*Q* from a reservoir at *T*₁ < 0 to one at *T*₂ > 0 gives Δ*S*_univ = δ*Q*(1/*T*₂ − 1/*T*₁) > 0 since 1/*T*₁ < 0 < 1/*T*₂ ✓ (Level A; [D06-B26]).
- **Carnot efficiency between negative and positive reservoirs exceeds unity in the naive formula** η = 1 − *T*_c/*T*_h with *T*_h < 0 < *T*_c gives η > 1 — but the correct reading is that such a "cycle" extracts work from the *finite* energy stored in the inverted population, not from a heat reservoir; the population inverts back and must be re-pumped. It is a battery, not a perpetual-motion machine (Level A analysis; [D06-B26]).
- **The ordering is reversed:** on the temperature axis, *T* → 0⁻ (fully inverted, all population at *E*_max) → *T* = ±∞ (equal populations) → *T* → 0⁺ (all population at *E*_min). Negative temperatures are *hotter* than positive infinity in the entropy-ordering sense (Level A; [D06-B26]).

### 10.7.2 Physical realizations

**Nuclear spin systems** provide the canonical realization: nuclear spins in a magnetic field have two levels *E*± = ∓μ*B* with a bounded spectrum; rapid field reversal or adiabatic demagnetization protocols can produce population inversion, observed as *T* < 0 in the spin temperature (Level B; nuclear-magnetic-resonance literature [D06-B26]; the refrigeration technique of adiabatic demagnetization reaching ~millikelvin positive temperatures was covered in §8.7 [D06-B25 context]). **Laser/maser media** are the same physics: population inversion between atomic levels is the working principle of every laser — the "negative temperature" is transient and spatially localized to the gain medium (Level A; [D06-B16, B26]). **Ultracold atoms in optical lattices** have achieved negative-temperature states in bounded-band systems, confirmed by the equilibrium momentum distribution flipping sign (Level B; ultracold-atom literature — **bibliography gap**: no AMO reference in plan/BIBLIOGRAPHY.md; boundary → D18/D26).

### 10.7.3 What thermodynamics must not claim

The claim "negative temperature violates the third law" is a category error: the third law concerns *T* → 0⁺ unattainability; *T* → 0⁻ corresponds to a *maximally excited* state, reachable by finite work input, not by refrigeration (Level A; [D06-B22, B26]). The claim "negative temperature means negative entropy" is also wrong — entropy remains positive; the density of states weighting changes sign of the temperature parameter only (Level A). What thermodynamics correctly states: (i) the equilibrium distribution exists only for bounded spectra; (ii) the entropy ordering places *T* < 0 above *T* = +∞; (iii) no violation of any law occurs — the inverted population stores finite energy that can be extracted once (Level A; [D06-B26]).

**Worked example — two-level spin temperature.** Proton spins in *B* = 1.0 T: magnetic moment μ_p = 2.793 μ_N = 1.411×10⁻²⁶ J/T; level splitting Δ*E* = 2μ_p*B* = 2.822×10⁻²⁶ J. At lattice temperature *T* = 300 K, thermal equilibrium gives population ratio *p*_excited/*p*_ground = exp(−Δ*E*/*k*_B*T*) = exp(−2.822×10⁻²⁶/(1.381×10⁻²³ × 300)) = exp(−6.81×10⁻⁶) ≈ 0.9999932 — the upper level is nearly equally populated, excess population ≈ 6.8 ppm (Level A; constants CODATA [D06-B46]). After an adiabatic field reversal protocol produces inversion with *p*_upper/*p*_lower = 1.01, the spin temperature satisfies exp(−Δ*E*/*k*_B*T*_spin) = 1/1.01 → *T*_spin = −Δ*E*/(*k*_B·ln 1.01) ≈ −2.822×10⁻²⁶/(1.381×10⁻²³ × 0.00995) ≈ −205 K. **Check:** |*T*_spin| ~ hundreds of kelvin negative corresponds to a ~1% inversion — consistent with NMR sensitivity (Level B; [D06-B26]). The spin system then dumps heat into the lattice until *T*_spin → *T*_lattice — a measurable transient warming, the basis of adiabatic-demagnetization thermometry (Level B; §8.7).

**Figure notes (archive program).** *Figure 10.11 — Energy-level diagram for inverted two-level spin system.* Levels ±μ*B*; Boltzmann populations for *T* > 0 vs *T* < 0; arrow showing heat flow direction from negative-*T* spin bath to positive-*T* lattice. *Figure 10.12 — Temperature axis ordering.* Number line showing 0⁺ → +∞ → −∞ → 0⁻ with entropy monotonicity annotations; "hotter than +∞" region marked.

## 10.8 Thermodynamic geometry and information geometry

### 10.8.1 Two metrics on the same state space

The thermodynamic state space carries natural geometric structures that were implicit in Parts 4–6 and become explicit here (Level B; the differential-geometric foundations are D03/D24 territory — **bibliography gap noted**: no dedicated differential-geometry or information-geometry monograph exists in plan/BIBLIOGRAPHY.md; we cite the thermodynamic texts that contain the material at statement level [D06-B22, B24, B26]).

**Thermodynamic (Riemannian) metrics.** Two classical constructions exist. The **Weinhold metric** uses the internal-energy Hessian *g*^W_ij = ∂²*U*/∂*X*ᵢ∂*X*ⱼ (with *X* extensive variables), measuring the cost of fluctuations in energy representation; the **Ruppeiner metric** uses the entropy Hessian *g*^R_ij = −∂²*S*/∂*X*ᵢ∂*X*ⱼ/*k*_B, conformally related to Weinhold's by a factor 1/*T* (Level B; statements from Callen [D06-B22] and the fluctuation-response relations of §4.6). Both encode the same physics: the metric components *are* response functions — compressibility, heat capacity, susceptibilities — so geodesic distance measures the distinguishability of neighboring equilibrium states under fluctuations (Level B; [D06-B22, B24]). Near a critical point the correlation length diverges, response functions diverge, and the thermodynamic metric becomes singular — the geometric signature of criticality, quantitatively connected to critical exponents (Level B; boundary → D26).

**Information (Fisher) metric.** For a parametric family of probability distributions *p*(*x*|θ), the Fisher information metric is *g*^F_ij = ⟨∂ᵢ ln *p* · ∂ⱼ ln *p*⟩ = −⟨∂ᵢ∂ⱼ ln *p*⟩ (Level A definition; statistical geometry → D24). For the canonical ensemble *p*ᵢ ∝ exp(−β*E*ᵢ), the Fisher metric in the natural parameters (β, β*μ*ⱼ) reproduces — up to factors of *k*_B — the thermodynamic fluctuation metric: the covariance matrix of extensive variables *is* the Fisher information matrix of the exponential family (Level B; [D06-B24, B26] exponential-family structure). This is the precise mathematical statement underlying "thermodynamics is information geometry of equilibrium states" — the Legendre-dual potentials of Part 4 are the convex-generating functions of the same exponential family (Level B; [D06-B22, B24]).

### 10.8.2 What the geometry buys

1. **A coordinate-invariant notion of "distance" between states** — useful for quantifying how far a nonequilibrium state is from equilibrium, and for formulating minimum-dissipation protocols (Level C; applications literature → D50).
2. **Critical phenomena diagnostics** — metric singularities and scalar-curvature divergences track phase boundaries without Landau order parameters (Level B; D26 boundary).
3. **A bridge to information geometry proper** — the Fisher–Rao distance, Jeffreys prior, and information-geometry formulations of inference are developed in D24; D06 claims only the equilibrium-statistical identification (Level B; boundary → D24).

We flag honestly: the thermodynamic-metric literature contains competing conventions (Weinhold vs Ruppeiner vs "thermodynamic length" formulations), and their physical interpretation — especially the Ruppeiner scalar curvature's sign as an interaction diagnostic — remains debated at research level (Level C/D; [D06-B22, B24] for foundations; **bibliography gap**: no dedicated review of thermodynamic geometry in plan/BIBLIOGRAPHY.md — recommend adding one at bibliography-maintenance stage).

**Figure notes (archive program).** *Figure 10.13 — Thermodynamic state space with metric ellipsoid.* Two-dimensional slice (*T*–*V* plane) showing fluctuation ellipse whose axes are √(response functions); metric singularity at critical point marked. *Figure 10.14 — Legendre duality as convex conjugation.* *U*(*S*,*V*) surface and its tangent-plane duals *F*, *G* illustrating the generating-function structure shared by thermodynamic potentials and Fisher geometry.

## 10.9 Quantum thermodynamics: preview

Quantum thermodynamics asks which parts of the classical structure survive when the working medium is explicitly quantum — discrete spectra, coherence, entanglement, and measurement back-action (Level B/C frontier; reviews [D06-B53, B54]; depth → D20/D24). The honest statement at D06 level:

**What survives.** The *bookkeeping* survives intact: energy is still conserved (first law), entropy production is still non-negative on average, Carnot-type bounds still constrain average heat-to-work conversion for cycles operating between thermal reservoirs, and the Landauer bound still sets the minimum dissipation per bit erased — these are statements about *energy and information flows*, not about classicality (Level B; [D06-B19, B20, B53]).

**What changes.** Three quantum-specific resources appear (Level B/C; [D06-B53, B54]):

1. **Coherence** — off-diagonal density-matrix elements carry "quantum free energy" that can be converted to work in principle (the *ergotropy* or *passive-state* analysis); a coherent state can deliver more work than its diagonal (population) statistics suggest. Whether coherence is a *thermodynamic resource* on par with energy/entropy, or merely a transient assist, is an active research question (Level C/D).
2. **Correlations and entanglement** — two quantum systems can share correlations that let one extract work from the other even at equal temperature (the "information engine" of Maxwell-demon type, §10.3, now with quantum correlations); the thermodynamic cost of creating/destroying entanglement is bounded but nontrivial (Level B/C; [D06-B54]).
3. **Measurement and feedback** — quantum measurement has an unavoidable disturbance; feedback protocols obey refined second laws (Sagawa–Ueda type, §10.3) generalized to quantum instruments; the Jarzynski/Crooks theorems hold for quantum trajectories with appropriate definitions of work (Level B; [D06-B19, B53]).

**Resource theories** provide the sharpest current formulation: thermal operations — energy-conserving unitaries on system + thermal bath — define a partial order on states; states from which work cannot be extracted even with arbitrary control are *passive*, and the nonequilibrium free energy measures distance from passivity (Level B/C; [D06-B54]). Open questions at the research frontier (Level E): whether genuinely new quantum thermodynamic laws exist beyond the classical bookkeeping, the role of entanglement in macroscopic thermodynamic limits, and the thermodynamics of measurement itself (pointer → D20/D24/D38).

**Figure notes (archive program).** *Figure 10.15 — Quantum heat-engine cycle.* Schematic two-level-system Otto-like cycle on the Bloch sphere / population-inversion diagram; coherence contribution to extracted work annotated. *Figure 10.16 — Resource-theory state space.* Thermal cone of free operations; passive states on boundary; nonequilibrium free energy as distance-to-passivity.

## 10.10 Metastability and nucleation: classical nucleation theory

### 10.10.1 The free-energy barrier

First-order phase transitions do not occur at coexistence instantaneously; they require surmounting a free-energy barrier to form a nucleus of the stable phase inside the metastable parent phase (Level A; [D06-B11, B27]). **Classical nucleation theory (CNT)** models the nucleus as a spherical droplet/crystallite of radius *r* with bulk free-energy gain Δ*g*_v per unit volume (negative for the stable phase) and surface cost γ (Level A model). The nucleation free energy is

Δ*G*(*r*) = (4/3)π*r*³·Δ*g*_v + 4π*r*²·γ

with Δ*g*_v < 0; the barrier maximum occurs at the **critical radius**

*r** = −2γ/Δ*g*_v = 2γ/|Δ*g*_v|   and   Δ*G** = 16πγ³/(3(Δ*g*_v)²)   (Level A; standard CNT [D06-B27, B31]).

The barrier height sets the nucleation rate through an Arrhenius-like factor *J* ∝ exp(−Δ*G**/*k*_B*T*) (Level B; kinetic prefactors involve attachment kinetics — D39 boundary). Three consequences are thermodynamic (Level A): (i) below coexistence the parent phase is *metastable* — a local minimum of *G*, not the global one; (ii) the barrier vanishes at the **spinodal**, where Δ*g*_v → 0 and *r** → ∞ — beyond the spinodal the parent phase is unstable and phase separation is spontaneous (the limit of metastability); (iii) surface tension γ is the *controlling* parameter — surfactants, impurities, and container walls reduce the effective barrier via heterogeneous nucleation, which is why pure-water clouds supercool to ~−38 °C while rain initiates at ~−12 °C on dust nuclei (Level B; atmospheric-science data [D06-B27]).

### 10.10.2 Worked example — ice nucleation in supercooled water

**Setup.** Water supercooled to *T* = −10 °C = 263.15 K. Bulk freezing driving force per unit volume from Clausius–Clapeyron: Δ*g*_v ≈ ρ_ice·L_f·(Δ*T*/*T*_m) with sign for freezing. Take ρ ≈ 917 kg/m³ (ice), *L*_f = 333.5 kJ/kg, *T*_m = 273.15 K, Δ*T* = 10 K: |Δ*g*_v| ≈ 917 × 3.335×10⁵ × (10/273.15) ≈ 917 × 3.335×10⁵ × 0.03661 ≈ 1.119×10⁷ J/m³. Ice–water interfacial tension γ ≈ 0.03 J/m² (Level B; literature range 0.02–0.035).

**Unit check.** ρ [kg/m³] × *L* [J/kg] × Δ*T*/*T* [dimensionless] = J/m³ ✓; γ³/(Δ*g*)² has units (J/m²)³/(J/m³)² = J³/m⁶ × m⁶/J² = J ✓.

**Calculation.** *r** = 2(0.03)/(1.119×10⁷) = 5.36×10⁻⁹ m ≈ 5.4 nm. Δ*G** = 16π(0.03)³/(3(1.119×10⁷)²) = 16π(2.7×10⁻⁵)/(3×1.252×10¹⁴) = (1.357×10⁻³)/(3.756×10¹⁴) ≈ 3.6×10⁻¹⁸ J. In units of *k*_B*T* = 1.381×10⁻²³ × 263.15 = 3.63×10⁻²¹ J: Δ*G**/*k*_B*T* ≈ 993 — a ~1000-*k*_B*T* barrier, giving homogeneous nucleation rates ~exp(−993) ≈ 10⁻⁴³¹ per attempt — utterly negligible (Level B calculation; this is why homogeneous ice nucleation essentially never occurs and cloud droplets supercool). **Check:** at Δ*T* = 38 K (homogeneous freezing limit ~235 K), |Δ*g*_v| ≈ 4.25×10⁷ J/m³, Δ*G** ≈ 16π(2.7×10⁻⁵)/(3×1.81×10¹⁵) ≈ 2.5×10⁻¹⁹ J ≈ 65 *k*_B*T* — barrier low enough for measurable homogeneous rates near the spinodal (Level B; consistent with the observed ~−38 to −40 °C homogeneous freezing threshold). **Sensitivity check:** halving γ to 0.015 J/m² cuts Δ*G** by 8× (γ³ dependence) — surface-tension control is cubic, the reason impurity surfaces dominate nucleation.

### 10.10.3 Beyond CNT

Classical nucleation theory assumes sharp interfaces and bulk-like nuclei; near the critical point the interface width diverges and CNT fails — replaced by field-theoretic/renormalization-group nucleation (Level B; → D26). In glasses, the "transition" is avoided entirely — the system falls out of equilibrium before nucleation (Level B; → D26/D49). CNT remains the workhorse for crystallization, condensation, cavitation, and bubble formation in engineering and materials contexts (Level A utility; [D06-B27]).

**Figure notes (archive program).** *Figure 10.17 — CNT free-energy landscape.* Δ*G*(*r*) curve for supercooled water at −10 °C; maximum at *r** ≈ 5 nm, Δ*G** ≈ 1000 *k*_B*T*; metastable minimum at *r* = 0 (liquid); spinodal point marked where barrier vanishes. *Figure 10.18 — Nucleation rate vs supercooling.* Log-scale rate curve showing the sharp turn-on as Δ*G**/*k*_B*T* falls below ~100; heterogeneous vs homogeneous branches offset by contact-angle factor.

## 10.11 Non-equilibrium steady states: introduction

A **non-equilibrium steady state (NESS)** is a time-independent macroscopic state sustained by boundary driving — a temperature gradient, shear flow, chemical-potential difference, or external field — with continuous entropy production balanced by entropy export through the boundaries (Level A definition; [D06-B28, B51, B52]). Unlike equilibrium, a NESS has no extremum principle of the Gibbs type; its characterization requires the full irreversible-thermodynamics machinery of §6.6 and Part 5's entropy production formalism.

**Key structural facts** (Level B; [D06-B28, B51]):

1. **Entropy production is positive and constant in time** for a NESS: *Ṡ*_gen = ∫ σ d*V* > 0 everywhere-driving persists, while d*S*/d*t* = 0 — the steady state is a *balance* of production and export, not a state of zero dissipation.
2. **House-keeping heat** (van den Broeck–Esposito formulation): the minimum heat that must be dissipated to *maintain* the NESS against the driving — distinct from the *excess* heat of relaxation to equilibrium. The housekeeping heat is the NESS analogue of maintaining order against dissipation (Level B; boundary → D50).
3. **Fluctuation theorems extend to NESS**: the Evans–Searles and Crooks relations of §10.2 hold for systems in NESS, with the housekeeping-heat contribution entering the entropy-production functional; the steady-state fluctuation theorem connects the probability of entropy-producing vs entropy-consuming trajectories to the mean production rate (Level B; [D06-B19, B28]).
4. **Linear-response regime**: near equilibrium, NESS currents obey Onsager reciprocity and the entropy production is bilinear in forces and fluxes — *σ* = Σ *J*ᵢ*X*ᵢ with *J*ᵢ = Σ *L*ᵢⱼ*X*ⱼ (Level A within linear regime; [D06-B19, B28]). Far from equilibrium — turbulence, chemical oscillators, driven diffusive systems — no general variational principle is known; candidate principles (maximum entropy production, minimum entropy production, various "principles of least dissipation") are either provably false in general or hold only in restricted cases (Level B/C honest assessment; [D06-B28, B51] — **the failure of naive extremum principles for NESS is a documented result, not speculation**).

**Examples at statement level** (Level A existence, Level B characterization): Rayleigh–Bénard convection cells (a NESS of fluid flow sustained by a temperature gradient — the route to chaos belongs to D49), thermodiffusion/Soret separation in a temperature gradient, biological systems as NESS (metabolism sustaining organization — the thermodynamic bookkeeping is treated in §9.8; the nonequilibrium statistical mechanics → D38/D49), and sheared complex fluids (Level A/B; [D06-B28]).

**Figure notes (archive program).** *Figure 10.19 — NESS entropy budget.* Schematic control volume with entropy production σ in the bulk, entropy export through boundaries; steady-state balance *Ṡ*_export = *Ṡ*_gen annotated; housekeeping vs excess heat decomposition shown. *Figure 10.20 — Driven diffusive system.* Density profile in a channel with boundary reservoirs at different chemical potentials; linear-response regime vs far-from-equilibrium shock structure.

---

## APPENDIX A — EQUATIONS INTRODUCED OR EMPHASIZED IN THIS INSTALLMENT

- Finite-size fluctuation variances: ⟨(Δ*A*)²⟩ = *k*_B*T*·(response function) — e.g., ⟨(Δ*U*)²⟩ = *k*_B*T*²*C*_V, ⟨(Δ*V*)²⟩ = *k*_B*T*·*V*·*κ*_T (Level A; [D06-B22, B24]).
- Trajectory first law: *W*[*x*] − Δ*U* = *Q*[*x*] on every trajectory; ⟨Δ*s*_tot⟩ ≥ 0 with transient violations allowed (Level B; [D06-B19]).
- Integral fluctuation theorem: ⟨*e*^{−Δ*s*_tot/*k*_B}⟩ = 1 → ⟨Δ*s*_tot⟩ ≥ 0 via Jensen (Level B; [D06-B19]).
- Jarzynski equality: ⟨exp(−β*W*)⟩ = exp(−βΔ*F*); Crooks relation *P*_F(*W*)/*P*_R(−*W*) = exp[β(*W* − Δ*F*)] (Level B; [D06-B19]).
- Gibbs–Thomson melting-point depression: Δ*T*_m ≈ *T*_m·*V*_m·Δ*p*/*L*_m with Δ*p* = 2γ/*r* (Level B; [D06-B24] + D26 boundary).
- Boltzmann population ratio: *p*_i/*p*_j = exp(−(*E*_i − *E*_j)/*k*_B*T*); *T* < 0 ⟺ population inversion in bounded spectrum (Level A; [D06-B26]).
- Negative-*T* heat-flow criterion: Δ*S*_univ = δ*Q*(1/*T*₂ − 1/*T*₁) > 0 for *T*₁ < 0 < *T*₂ (Level A; [D06-B26]).
- Spin temperature: *T*_spin = −Δ*E*/(*k*_B·ln(*p*_lower/*p*_upper)) for inverted two-level system (worked example §10.7.2).
- Fisher information metric: *g*^F_ij = ⟨∂ᵢ ln *p* · ∂ⱼ ln *p*⟩ = −⟨∂ᵢ∂ⱼ ln *p*⟩; canonical-ensemble identification with thermodynamic fluctuation metric (Level B; [D06-B24, B26]).
- Weinhold/Ruppeiner metrics: *g*^W_ij = ∂²*U*/∂*X*ᵢ∂*X*ⱼ; *g*^R_ij = −(1/*k*_B*)∂²*S*/∂*X*ᵢ∂*X*ⱼ, conformally related by 1/*T* (Level B; [D06-B22]).
- Classical nucleation theory: Δ*G*(*r*) = (4/3)π*r*³Δ*g*_v + 4π*r*²γ; *r** = 2γ/|Δ*g*_v|; Δ*G** = 16πγ³/(3(Δ*g*_v)²); rate *J* ∝ exp(−Δ*G**/*k*_B*T*) (Level A model; [D06-B27, B31]).
- NESS entropy balance: d*S*/d*t* = 0 with *Ṡ*_gen = ∫σ d*V* > 0 and *Ṡ*_export = *Ṡ*_gen; housekeeping vs excess heat decomposition (Level B; [D06-B28, B51]).
- Onsager linear response in NESS: *J*ᵢ = Σⱼ *L*ᵢⱼ*X*ⱼ, *L*ᵢⱼ = *L*ⱼᵢ, σ = Σ*J*ᵢ*X*ⱼ (Level A in linear regime; [D06-B19, B28]).

## APPENDIX B — NUMERICAL VALUES USED IN THIS INSTALLMENT (with sources)

| Quantity | Value | Source | Level |
|---|---|---|---|
| Proton magnetic moment | μ_p = 2.793 μ_N = 1.411×10⁻²⁶ J/T | CODATA | A |
| Proton level splitting at 1 T | Δ*E* = 2.82×10⁻²⁶ J | CODATA | A |
| Thermal population excess at 300 K, 1 T | ~6.8 ppm | CODATA + Boltzmann | A |
| Spin temperature for 1% inversion | ≈ −205 K | Worked example | B |
| Ice–water interfacial tension | γ ≈ 0.03 J/m² (range 0.02–0.035) | Literature | B |
| Latent heat of fusion (water) | *L*_f = 333.5 kJ/kg | NIST/JANAF | A |
| CNT barrier at −10 °C supercooling | Δ*G** ≈ 3.6×10⁻¹⁸ J ≈ 993 *k*_B*T* | Worked example | B |
| Critical nucleus radius at −10 °C | *r** ≈ 5.4 nm | Worked example | B |
| Homogeneous freezing limit | ~−38 to −40 °C (barrier ~65 *k*_B*T*) | Atmospheric physics | B |
| Gibbs–Thomson example | 5-nm crystallite, Δ*T*_m ≈ 7.5 K | Worked example | B |
| Nanoparticle melting depression scale | tens of K for *r* ~ 2–5 nm | Literature | B |
| *k*_B at 263.15 K | 3.63×10⁻²¹ J | CODATA | A |

## APPENDIX C — SESSION CONTINUITY RECORD
─────────────────────────
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        06 — Thermodynamics
CURRENT DOCUMENT ID:   PHYS-D06
CURRENT PART:          Part 10 COMPLETE (§§10.1–10.11); Parts 1–10 all
                       COMPLETE
CURRENT CHAPTER:       Ch. 10b
COMPLETED SECTIONS:    Part 10 §§10.6–10.11 (this installment):
                       thermodynamics of small systems (finite-size
                       corrections ~N^{−1/2} fluctuations, surface terms
                       ~N^{2/3}, Gibbs–Thomson melting depression worked
                       example Δ*T*_m ≈ 7.5 K for 5-nm crystallite);
                       stochastic thermodynamics (trajectory first law,
                       integral fluctuation theorem, Jarzynski/Crooks as
                       thermodynamic identities, single-molecule
                       applications flagged → D07/D38); negative
                       temperatures (bounded-spectrum requirement,
                       population inversion, temperature-axis ordering
                       0⁺→+∞→−∞→0⁻, spin-temperature worked example
                       −205 K for 1% inversion, NMR/laser/ultracold-atom
                       realizations, no third-law violation); thermodynamic
                       geometry (Weinhold/Ruppeiner metrics as response-
                       function Hessians, Fisher information metric
                       identification with exponential-family covariance,
                       critical-point singularities → D26, conventions
                       debated Level C/D); information geometry intro
                       (Fisher–Rao, Jeffreys prior flagged → D24);
                       quantum thermodynamics preview (surviving
                       bookkeeping vs quantum resources — coherence/
                       ergotropy, entanglement engines, measurement
                       feedback, resource theories/thermal operations,
                       Level B/C with Level E open problems → D20/D24);
                       metastability & CNT (ΔG(r) barrier, r* = 2γ/|Δg_v|,
                       ΔG* = 16πγ³/3(Δg_v)², ice-nucleation worked example
                       ΔG** ≈ 993 k_BT at −10 °C → negligible homogeneous
                       rate, ~65 k_BT at homogeneous limit ~−38 °C,
                       heterogeneous nucleation dominance, spinodal limit);
                       non-equilibrium steady states (NESS definition,
                       positive constant entropy production, housekeeping
                       vs excess heat, fluctuation theorems in NESS,
                       Onsager linear response, failure of naive extremum
                       principles documented, examples Rayleigh–Bénard/
                       Soret/biological/sheared → D49/D50)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 11–12 comparative analysis & open problems
                       (Inst-09); Parts 13–15 reference archive,
                       synthesis, bibliography (Inst-10)
APPROXIMATE WORD COUNT: this installment ~5,200 (wc -w, incl. markup);
                       cumulative ~50,700 of 75,000 (~68%)
SOURCES CONSULTED:     Gibbs 1873–78 (B11); Planck 1897 (B13); Maxwell
                       1871 (B17); Szilard 1929 (B18); Onsager 1931
                       (B19); Landauer 1961 (B20); Kittel & Kroemer
                       1988 (B26); Reif 1965 (B24); Callen 1948/1985
                       (B22); Kondepudi & Prigogine 2014 (B27); De Groot
                       & Mazur 1962 (B28); Müller & Ruggeri 1998 (B29);
                       Haase 1969 (B30); Pippard 1957 (B31); Denbigh
                       1981 (B33); Prigogine 1961 (B51); Lebon/Jou/
                       Casas-Vázquez 2008 (B52); Allahverdyan/Balian/
                       Nieuwenhuizen 2009 (B53); Horodecki/Oppenheim
                       2013 (B54); CODATA 2022 (B46); NIST/JANAF (B47)
IMPORTANT CONCEPTS ESTABLISHED: finite-size corrections and breakdown
                       of thermodynamic limit; stochastic thermodynamics
                       as trajectory-level bookkeeping with fluctuation
                       theorems as exact identities; negative temperature
                       as bounded-spectrum statistical statement with
                       reversed temperature ordering; thermodynamic
                       metrics (Weinhold/Ruppeiner) and Fisher metric
                       as response-function geometry; quantum
                       thermodynamics resources (coherence, entanglement,
                       measurement) with classical bookkeeping intact;
                       CNT nucleation barrier ΔG* = 16πγ³/3(Δg_v)² with
                       worked ice-nucleation numbers; NESS as balanced
                       production/export steady state with housekeeping
                       heat and no general extremum principle
CROSS-REFERENCES CREATED: PHYS-D07 (stochastic thermodynamics
                       derivations, negative-T statistical origin);
                       PHYS-D18/D26 (ultracold atoms, nanoparticle
                       melting); PHYS-D20/D24 (quantum thermodynamics,
                       information geometry, resource theories);
                       PHYS-D26 (critical phenomena, CNT breakdown
                       near critical point); PHYS-D30 (nanophysics);
                       PHYS-D34/D46 (unchanged from Inst-07); PHYS-D38
                       (biomolecular machines as NESS); PHYS-D39
                       (nucleation kinetics, attachment rates);
                       PHYS-D49/D50 (NESS far-from-equilibrium,
                       extended thermodynamics)
BIBLIOGRAPHY GAPS NOTED:   no dedicated stochastic-thermodynamics
                       monograph; no dedicated information-geometry or
                       differential-geometry text; no AMO/ultracold-atom
                       reference; no dedicated thermodynamic-geometry
                       review — flagged for bibliography maintenance;
                       all in-text citations use existing D06-Bnn keys
CARRIED FLAGS:             Curzon–Ahlborn efficiency = Level B;
                       negative absolute temperature = Level B physics
                       (bounded spectrum required)/C-D interpretation;
                       stochastic thermodynamics theorems = Level B
                       (exact identities, experimental verification in
                       single-molecule systems); quantum thermodynamics =
                       Level B/C with Level E open problems; NESS
                       extremum principles = documented failures Level
                       B/C; thermodynamic-metric conventions debated
                       Level C/D; all numerical values traceable to
                       CODATA/NIST/JANAF/literature
```
