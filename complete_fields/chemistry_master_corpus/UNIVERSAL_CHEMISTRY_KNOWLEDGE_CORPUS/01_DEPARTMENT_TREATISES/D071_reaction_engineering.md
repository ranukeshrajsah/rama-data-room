---
title: "D071 — Reaction Engineering"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D071_reaction_engineering.md
document_type: document
last_reviewed: 2026-11-25
---
# D071 — Reaction Engineering

- Domain ID: D071
- Department: XV — Electrochemical, Energy and Industrial Processes
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: Appendix B — jacketed-PFR
  heat-removal sizing, semibatch MTSR safety calculation, catalyst
  deactivation/regeneration-cycle scheduling, second-order
  reactor-train comparison, and a microreactor case study)
- Authoring agent: O
- Status: draft
- Cross-references: D004, D005, D026, D027, D029, D036, D049, D097

## 1. Scope and definition

Reaction engineering is the branch of chemical engineering concerned with the
design, analysis, scale-up, and optimization of chemical reactors: vessels and
flow systems in which chemical transformation occurs. It sits at the
intersection of thermodynamics (D004), kinetics (D026–D027), mass and heat
transfer, and catalysis (D029). Its central object is the **reactor design
equation** — a coupling of the mole balance, the rate law, the energy balance,
and the description of transport inside and around the reactor.

The field answers three practical questions for a given desired reaction and
desired product rate:

1. What reactor type (or combination) minimizes cost while meeting
   conversion, selectivity, and safety constraints?
2. How large must the reactor be, and what conditions (temperature, pressure,
   feed ratio, catalyst loading) achieve the target?
3. How does the system behave under disturbances — is it stable, can it run
   away, can it be started up safely?

This treatise covers idealized reactor models, nonidealities, kinetics
integration, heat management, safety, and scale-up. Advanced variants —
membrane reactors, microreactors, reactors with distributed feed — are
treated briefly and cross-referenced to D097 (flow chemistry and process
intensification).

## 2. Historical development

- **Pre-1900.** Empirical vessel design; Liebig, Le Chatelier, van 't Hoff
  established the thermodynamic and kinetic foundations. Haber–Bosch (D074)
  demonstrated that reactor engineering — recycle, heat integration,
  catalyst management — made a laboratory equilibrium commercially viable.
- **1915–1950.** Damköhler, Thiele, and Weisz developed the dimensionless
  framework (Damköhler number, Thiele modulus) relating kinetics to transport.
  Perlmutter and others clarified the difference between batch, plug flow,
  and mixed reactors. Hougen–Watson (1947) published the first systematic
  chemical process principles text.
- **1950–1980.** Fogler's *Elements of Chemical Reaction Engineering* (first
  edition 1966) and Levenspiel's texts codified the CSTR/PFR/PBR comparison
  and graphical design methods. Computational fluid dynamics (CFD) entered
  reactor design in the 1980s–90s.
- **1980–present.** Multi-scale modeling (microkinetics → CFD → process
  simulation), high-throughput screening, and process intensification
  (microreactors, membrane reactors, oscillatory flows) became standard.
  The tools today are Aspen Plus / Aspen HYSYS-class simulators built on the
  same mass/momentum/energy balances derived below.

## 3. The reactor mole balance and space time

For a single reaction in a steady-flow reactor with no accumulation:

    F_{A0} dX/dV = r_A(X, T, P, …)

where F_{A0} is the molar feed rate of key reactant A (mol/s), X the
fractional conversion, V the reactor volume, and r_A the disappearance rate
(mol/(m³·s)) positive in the rate-law convention. The **space time** τ is
defined by V / v_0 (τ has units of time) or, equivalently for constant
density, by V·c_{A0}/F_{A0}. For a constant-density system the design
equation becomes:

    τ = ∫_0^X dX′ / r_A(X′)

For an n-th order irreversible reaction r_A = k c_A0^n (1−X)^n in an ideal
plug-flow reactor (PFR), integration gives:

    k c_{A0}^{n−1} τ = [(1−X)^{1−n} − 1] / (n − 1)   for n ≠ 1
    k τ = −ln(1 − X)                                    for n = 1

For a **continuous stirred-tank reactor (CSTR)**, concentration is uniform at
the exit value, giving the algebraic form:

    τ = X / [k c_{A0}^{n−1} (1 − X)^n]   (first-order n=1: τ = X/[k(1−X)])

The central comparison: **for any positive-order kinetics and equal
conversion, the PFR requires less volume than the CSTR**, because in the PFR
the reactant concentration is everywhere at or above the CSTR exit value.
The volume ratio at X→1 diverges (CSTR volume → ∞) for n>0. Only for zero-
order kinetics (rate independent of concentration) are the two equal.

## 4. Ideal reactor models

### 4.1 Batch reactor (BR)

No inflow/outflow. Mole balance:

    d(n_A)/dt = r_A V,  with n_A = n_{A0}(1−X)

For constant V: dt = −dc_A/(r_A). Graphically, the same integral as the PFR
with t replacing τ. Used for small-scale specialty chemistry, polymerization,
fermentation, and reactions with complex kinetics where steady state is hard
to maintain. No steady-state assumptions; transient composition is tracked
explicitly.

### 4.2 Continuous stirred-tank reactor (CSTR)

Perfectly mixed contents, uniform at exit conditions. The design equation is
algebraic: τ = X/r_A evaluated at exit composition. Easy to control, tolerant
of feed fluctuations (acts as its own low-pass filter), and the standard
model for liquid-phase reactions with exothermic heat release because the
uniform temperature simplifies cooling design. Drawbacks: concentration is
uniformly low, so rates (positive order) are low; and for consecutive or
parallel reactions selectivity is often poor.

### 4.3 Plug-flow reactor (PFR)

Fluid elements travel as "plug flow" with no axial mixing but (in the ideal
model) uniform radial conditions. Composition varies along the reactor; the
differential balance integrates to the PFR equation above. PFRs are favored
for gas-phase reactions (fixed-bed packed reactors are approximated as PFR
at the continuum scale) and for reactions where high selectivity requires
maintaining a reactant at high concentration along the length.

### 4.4 Packed-bed (fixed-bed) reactor (PBR)

Solid catalyst particles immobilized in a tube; gas or liquid flows through
the void space. Modeled as PFR for the fluid phase, but with effectiveness
factor η accounting for intraparticle diffusion (Thiele modulus, §6). The
catalyst bed also has axial dispersion, which is negligible when the
Peclet number Pe = uL/D_ax ≫ 1. Multitubular reactors with thousands of
tubes inside a shell are the workhorse of heterogeneous catalysis
(ammonia synthesis, partial oxidation, steam reforming).

### 4.5 Fluidized-bed reactor (FBR)

Catalyst particles are fluidized by upward gas flow, giving near-perfect
mixing of solids with excellent heat transfer — essential for strongly
exothermic reactions such as catalytic cracking (FCC, D072). Material behaves
like a fluid; residence-time distribution approximates a CSTR for the solid
phase but can approximate plug flow for the gas phase with careful staging
of feed and catalyst. Drawbacks: particle attrition, catalyst entrainment,
and erosion of internals.

### 4.6 Other idealized models

- **Laminar-flow reactor (LFR)** — for reactions in tubes at low Re with
  parabolic velocity profile; useful for fast reactions in microchannels.
- **Ideal recycle reactor** — fresh feed premixed with a recycle stream;
  interpolates between CSTR (infinite recycle) and PFR (zero recycle). Used
  when selectivity or temperature control requires intermediate mixing.
- **Stage-wise / cascade models** — N CSTRs in series approximate a PFR as
  N→∞; useful for reactions where intermediate sampling or cooling between
  stages is required.

## 5. Residence-time distribution (RTD)

Real reactors deviate from ideality through mixing and dead zones. The RTD,
E(t), is the probability density that a fluid element exits at time t.
The mean residence time is t̄ = ∫ t E(t) dt = V/v̇ for steady state, and the
variance σ² = ∫ (t−t̄)² E(t) dt characterizes spread. Ideal limits:

- PFR: E(t) = δ(t − τ) (all elements exit at exactly τ)
- CSTR: E(t) = (1/τ) exp(−t/τ) (exponential)

Tracers (step input of a nonreactive dye or gas pulse) measured by a detector
at the outlet determine E(t) experimentally. RTD combined with kinetics
predicts conversion for real reactors via convolution; a reactor with broad
RTD has worse selectivity for series reactions (A→B→C) because some
material "short-circuits" to high conversion while other material recirculates.
Dead volume reduces effective reactor volume; bypass streams invalidate the
single-zone assumption.

## 6. Mass transfer and the effectiveness factor

For heterogeneous reactions the observed rate is limited by the slowest of:
external mass transfer to the particle, intraparticle diffusion, surface
reaction, and product desorption.

### 6.1 External mass transfer

Flux to a particle: N_A = k_c (c_{A,bulk} − c_{A,surface}). The mass-transfer
coefficient k_c comes from Sherwood-number correlations, Sh = k_c d_p/D_AB.
For packed beds the common correlation (Gupta–Thodos / Wakao–Funazkri, both
(accuracy depends on Re and packing) — see D024/D059 for chromatography-scale
analogues) gives Sh ≈ 2 + 1.1 Re^{0.6} Sc^{1/3} (Wakao–Funazkri form,
unverified constant set — check source before use). When the observed rate
is proportional to flow velocity (external-diffusion control), increasing
temperature does little; diagnosis: run at different velocities.

### 6.2 Internal diffusion — Thiele modulus

For a first-order reaction in a spherical catalyst pellet of radius R_p,
diffusivity D_e, rate constant k:

    φ = R_p √(k/D_e)      (Thiele modulus, dimensionless)

The effectiveness factor is

    η = (3/φ) [1/tanh φ − 1/φ]

with η→1 for φ≪1 (kinetic control) and η≈3/φ for φ≫1 (diffusion control —
only the outer shell of the pellet reacts). The Weisz–Prater criterion,
ηφ² = observed rate × R_p²/(D_e c_{A,s}), distinguishes regimes without
knowing k a priori: values ≪1 indicate no diffusion limitation.

### 6.3 Consequences

- For diffusion-limited reactions, apparent activation energy is roughly
  half the true value (since D_e ∝ exp(−E_D/RT) and k ∝ exp(−E_a/RT) with
  E_D ≈ E_a/2 in many systems).
- Smaller pellets raise η but increase pressure drop (Ergun equation) and
  can worsen selectivity by promoting consecutive reactions in the pellet
  interior.
- Hierarchical (macro-meso-microporous) catalysts are an active research
  area for balancing diffusion and surface area (D038, D059).

## 7. Energy balance and thermal effects

### 7.1 Adiabatic temperature rise

For a reaction with heat of reaction ΔH_R (J/mol, negative exothermic) and
feed concentration c_{A0} in a reactor with no heat exchange:

    ΔT_ad = (−ΔH_R) c_{A0} X / (ρ c_p)

where ρ c_p is the volumetric heat capacity of the reacting fluid. Typical
values range from tens of K for dilute liquid-phase reactions to several
hundred K for concentrated gas-phase oxidations; unmitigated, an adiabatic
reactor with exothermic kinetics is thermally unstable if the heat-release
rate exceeds heat-removal capacity at some conversion.

### 7.2 Heat of reaction and thermoneutral temperature

For an adiabatic reactor the outlet temperature follows from the combined
mole and energy balances:

    Σ F_i0 Cp_i (T − T_0) + ξ ΔH_R(T_ref) = 0

For multiple reactions, each contributes its own ΔH_R and extent ξ_i.
The **thermoneutral temperature** T_ad is the temperature at which feed and
products have equal enthalpy; for highly exothermic reactions T_ad exceeds
any safe operating temperature, requiring heat removal rather than
preheating control.

### 7.3 Reactor stability and runaway

For an exothermic reaction in a cooled reactor, steady states satisfy
Q_gen(T) = Q_rem(T). Stability requires dQ_gen/dT < dQ_rem/dT at the
operating point (the "slope criterion" of van Welsenaere and Froment).
Runaway occurs when Q_gen rises faster than cooling can remove — typical
signature: temperature spike, pressure surge, possible secondary reactions
or decomposition. Safety layers:

- **Inherently safe design** — dilute feeds, small inventory, passive
  quench (e.g., dumping to a water tank), moderate ΔT_ad (D093).
- **Emergency relief** — rupture disks and relief valves sized per DIERS
  methodology; two-phase flow relief is a specialized subfield.
- **Quench injection** — rapid addition of cold inert or reactant to
  suppress temperature; used in partial oxidation reactors.
- **Temperature monitoring with interlocks** — high-temperature trips that
  cut feed or open quench.

### 7.4 Heat removal strategies

- **Jacketed vessels** — cooling/heating fluid in the annular jacket;
  limited by jacket area.
- **Internal coils** — increase area but complicate cleaning and mechanical
  design.
- **External loop / pump-around** — side stream cooled in a heat exchanger
  and returned; standard for large exothermic reactors (e.g., styrene,
  acrylic polymerization, partial oxidation).
- **Boiling coolant / vaporization** — latent heat gives high heat flux with
  nearly isothermal operation; used in some polymerization reactors.
- **Cold-shot / multi-zone feed** — distributed feed keeps local heat
  generation manageable; common in oxidation reactors (ethylene oxide,
  maleic anhydride).

## 8. Selectivity, yield, and multiple reactions

For parallel reactions A→B (desired, rate r_B) and A→C (undesired, r_C):

    Selectivity S_B/A = (moles B formed) / (moles A consumed)
    Yield Y_B = (moles B formed) / (moles A fed)

With X the conversion of A and S the selectivity: Y = X·S. For consecutive
reactions A→B→C with first-order constants k1, k2 in a PFR:

    c_B/c_{A0} = (k1/(k2−k1)) [exp(−k1 τ) − exp(−k2 τ)]   (k1 ≠ k2)

Optimal residence time maximizes c_B at τ* = ln(k2/k1)/(k2−k1) — there is a
finite optimum because B is consumed at long times. Design implications:

- For parallel reactions with different reaction orders in A, choose
  conditions favoring the desired path: lower concentration favors the
  higher-order path (dilution strategy), higher temperature favors the path
  with higher activation energy.
- For series reactions, short residence times / low conversion preserve
  intermediate B; staged reactors with intermediate separation can approach
  100% yield of B.
- Selectivity is also controlled by catalyst properties (chemisorption,
  site isolation), solvent effects, and mass-transfer limitations (diffusion
  can suppress consecutive reactions inside pellets — sometimes exploited).

## 9. Kinetics in reactor design

- **Rate laws**: power law r = k Π c_i^{ν_i}; Arrhenius k = A exp(−E_a/RT);
  Eyring transition-state theory k = (k_B T/h) exp(−ΔG‡/RT) for elementary
  steps; LHHW (Langmuir–Hinshelwood–Hougen–Watson) rate forms for
  heterogeneous catalysis with adsorption equilibria.
- **Apparent vs intrinsic kinetics**: measured rates in packed beds are
  effectiveness-factor-corrected (η) to obtain intrinsic k; temperature
  programs must check for transport artifacts (§6).
- **Multiple reactions**: network kinetics fitted simultaneously; often
  simplified lumped models (e.g., polymerization, petroleum cracking use
  lumped kinetic models with thousands of pseudo-species).
- **Equilibrium limitations**: reversible reactions (e.g., Haber–Bosch,
  SO2 oxidation, esterification) require equilibrium conversion X_eq from
  ΔG°; reactor design approaches equilibrium asymptotically; Le Chatelier
  analysis guides feed ratio and pressure choices. For gas-phase reactions
  with Δn_gas ≠ 0, higher pressure shifts equilibrium toward fewer moles.
- **Autocatalysis and complex kinetics**: polymerization, biochemical
  reactors, and some oxidations exhibit induction periods and multiple
  steady states; require transient simulation.

## 10. Scale-up

The central problem: lab data (often batch, ideal mixing, small scale) must
predict plant behavior. Strategies:

1. **Keep dimensionless groups constant**: Reynolds number (mixing),
   Peclet number (axial dispersion), Thiele modulus (diffusion), Damköhler
   number (Da = reaction rate / transport rate), Prandtl and Schmidt numbers.
   If all dimensionless groups match between scales, the reactor equations
   are scale-invariant.
2. **Geometric similarity**: same aspect ratio, same packing, same tube
   diameter — works only over limited scale ranges.
3. **Intermediate pilot scale**: 1/10–1/100 scale with realistic heat/mass
   transfer; reveals fouling, mixing dead zones, and thermal stability that
   lab data miss.
4. **Rule of thumb pitfalls**: equal residence time does not guarantee equal
   conversion if RTD, temperature, or mass transfer differ.
5. **CFD and compartment models**: for complex geometries (stirred tanks,
   fluidized beds), CFD resolves velocity/temperature/concentration fields;
   compartment models approximate the vessel as networks of ideally mixed
   zones.
6. **Process simulation**: full flowsheet models (Aspen, gPROMS) couple
   reactor models with separators, heat exchangers, compressors; used for
   optimization and operability analysis.

## 11. Safety and hazardous reaction assessment

Before scale-up, a reaction must be screened for thermal hazards:

- **Differential scanning calorimetry (DSC)** and **accelerating rate
  calorimetry (ARC)** measure onset temperature, heat of reaction, gas
  generation rate, and time-to-maximum-rate (TMR_ad). A commonly cited
  screening criterion (based on TMR_ad at process temperature): TMR_ad >
  24 h is generally considered low risk; shorter times require engineered
  safeguards (this is a rule of thumb, not a guarantee).
- **Adiabatic calorimetry** gives ΔT_ad and gas pressure rise for relief
  sizing.
- **Dust explosions, peroxide formation, gas evolution, and runaway
  decomposition** are common failure modes; see D093 for laboratory and
  plant safety protocols.
- **Inherently safer design hierarchy**: minimize hazard (smaller
  inventory), substitute safer chemistry, moderate conditions
  (temperature/pressure), simplify (fewer interconnections), and add
  engineered safeguards as last resort.

## 12. Advanced and specialized reactor types

- **Membrane reactors** — selectively remove product (e.g., H₂ in
  dehydrogenation) to shift equilibrium; see D074 for hydrogen applications.
- **Microreactors / flow reactors** — channel dimensions 10–1000 µm;
  extremely high surface-to-volume ratio, fast mixing, isothermal operation;
  enable high selectivity and safe handling of hazardous intermediates
  (D097).
- **Monolith reactors** — cordierite honeycomb washcoated with catalyst;
  low pressure drop, high geometric surface area; standard for automotive
  catalytic converters and some partial oxidations.
- **Photochemical and electrochemical reactors** — light or current drives
  reaction; coupling photon/electron flux with mass transfer is the design
  challenge (D030, D074).
- **Bioreactors** — microbial/enzymatic systems with oxygen transfer,
  sterility, and long residence times as dominant constraints; largely
  distinct from chemical reactors but sharing the same mole-balance
  framework.

## 13. Quantitative methods summary

The following are the core working equations (see §19 glossary for symbols):

- CSTR design: τ = X/r_A(exit conditions)
- PFR design: τ = ∫_0^X dX′/r_A(X′)
- Batch design: t = ∫_0^X dc_A/r_A
- First-order PFR: kτ = −ln(1−X)
- First-order CSTR: kτ = X/(1−X)
- Thiele modulus (sphere): φ = R_p√(k/D_e)
- Effectiveness factor: η = (3/φ)[1/tanhφ − 1/φ]
- Adiabatic temperature rise: ΔT_ad = (−ΔH_R)c_{A0}X/(ρc_p)
- Consecutive series max concentration: τ* = ln(k2/k1)/(k2−k1)
- Damköhler number (first-order, film): Da = k_c·a·τ (ratio reaction rate
  to transport rate; forms vary — see Fogler, Elements of Chemical Reaction
  Engineering)
- Arrhenius: k = A exp(−E_a/RT)

## 14. Cross-disciplinary connections

- **D004/D005** — thermodynamic feasibility and equilibrium limits determine
  the maximum achievable conversion before kinetics matters.
- **D026/D027** — rate laws, mechanism, and network kinetics provide r_A
  for every design equation.
- **D029** — catalysis supplies the active sites and the LHHW rate forms.
- **D036/D040** — industrial processes (ammonia, methanol, partial
  oxidation, polymerization) are implemented reactor systems.
- **D097** — flow chemistry exploits the same principles in intensified
  geometries.
- **D093** — safety assessment and relief design are integral to reactor
  engineering, not an afterthought.
- **D099** — self-driving labs and Bayesian optimization are beginning to
  automate reactor screening and kinetic parameter estimation.

## 15. Frontier research directions

- **Data-driven kinetics**: machine learning for rate-law discovery and
  parameter estimation from high-throughput reactor data.
- **Multiscale modeling**: quantum chemistry → microkinetics → CFD →
  process simulation as an integrated pipeline.
- **Dynamic reactor control**: model-predictive control of nonlinear,
  multi-steady-state reactors; real-time optimization.
- **Sustainable intensification**: electrified reactors, solar-thermal
  reactors, and reactors coupled to renewable energy supply.
- **Autonomous operation**: self-optimizing reactors with embedded sensors
  and adaptive control.

## 16. Safety notes

Reaction engineering inherently involves pressure, temperature, and
hazardous chemicals. This treatise provides only conceptual design
principles; no operational detail for hazardous synthesis, explosive
mixtures, or weapons chemistry is given. For laboratory safety protocols,
see D093 and D015_SAFETY_AND_TOXICOLOGY archive.

## 17. Synthesis

Reaction engineering transforms thermodynamics and kinetics into physical
hardware: the reactor. The core discipline is the disciplined coupling of
mole, energy, and momentum balances with rate laws and transport phenomena.
The ideal reactor models (batch, CSTR, PFR, PBR, FBR) are limiting cases
that bound real behavior; dimensionless numbers and dimensionless-group
similitude guide scale-up; and safety analysis is inseparable from the
design task. Every industrial chemical process — from ammonia to aspirin —
is a reactor engineering problem first solved on paper before it is solved
in steel.

## 18. Glossary

- **Space time (τ)**: reactor volume divided by volumetric flow rate;
  equivalent to mean residence time for constant density.
- **Conversion (X)**: fraction of key reactant consumed.
- **Selectivity**: fraction of consumed reactant appearing as desired product.
- **Yield**: fraction of fed reactant appearing as desired product (Y = X·S).
- **Effectiveness factor (η)**: ratio of actual rate to rate at surface
  conditions, accounting for intraparticle diffusion.
- **Thiele modulus (φ)**: dimensionless ratio of reaction rate to diffusion
  rate inside a catalyst pellet.
- **Damköhler number**: ratio of reaction rate to transport rate.
- **Adiabatic temperature rise (ΔT_ad)**: temperature increase if all heat
  of reaction stays in the reacting mass.
- **Peclet number (Pe)**: ratio of convective to dispersive transport.
- **PFR**: plug-flow reactor.
- **CSTR**: continuous stirred-tank reactor.
- **PBR**: packed-bed reactor.
- **FBR**: fluidized-bed reactor.
- **LHHW**: Langmuir–Hinshelwood–Hougen–Watson rate form.
- **RTD**: residence-time distribution.

## 19. Major equations index

See §13. All equations are standard chemical engineering results found in
Fogler (Elements of Chemical Reaction Engineering), Levenspiel (Chemical
Reaction Engineering), and Bird–Stewart–Lightfoot (Transport Phenomena).
Numerical constants in correlations (Wakao–Funazkri, Ergun) should be
verified against the primary source before use in design calculations.

## 20. Bibliography (foundational, not exhaustive)

- Fogler, H. S. *Elements of Chemical Reaction Engineering*, 4th ed.,
  Prentice Hall.
- Levenspiel, O. *Chemical Reaction Engineering*, 3rd ed., Wiley.
- Bird, R. B., Stewart, W. E., Lightfoot, E. N. *Transport Phenomena*,
  2nd ed., Wiley.
- Hill, C. G. *An Introduction to Chemical Engineering Kinetics and
  Reactor Design*, Wiley.
- Westerterp, K. R., van Swaaij, W. P., Beenackers, A. A. C. M.
  *Chemical Reactor Design and Operations*, 2nd ed., Wiley.
- van Welsenaere, R. J., Froment, G. F. (1970). Parametric sensitivity and
  runaway in chemical reactors. *Chem. Eng. Sci.* 25, 1503–1516.
- Weisz, P. B., Prater, C. D. (1954). Interpretation of measurements in
  experimental catalysis. *Adv. Catal.* 6, 143–196.

## Appendix A — Worked quantitative examples

The examples below use only the design equations of §§3–8 and standard
physical constants. All numerical values are illustrative — representative
of textbook-scale problems, not plant data. Units are stated explicitly;
check unit consistency before adapting them.

### A.1 First-order liquid-phase reaction: PFR vs CSTR vs batch

Reaction A → P, irreversible, first order in A, k = 0.02 s⁻¹ at the
operating temperature. Feed c_{A0} = 1.0 mol/L, constant density
(liquid phase, ε ≈ 0). Target conversion X = 0.90.

**PFR.** Since r_A = k c_A = k c_{A0}(1 − X):

    kτ = −ln(1 − X) = −ln(0.10) = 2.303
    τ_PFR = 2.303 / 0.02 = 115 s

**CSTR.** Concentration uniform at exit value:

    kτ = X/(1 − X) = 0.90/0.10 = 9.0
    τ_CSTR = 9.0 / 0.02 = 450 s

**Batch reactor.** Same integral as the PFR with t for τ:

    t_batch = 115 s

At equal conversion the CSTR requires 450/115 ≈ 3.9× the space time of
the PFR — directly proportional to required reactor volume at the same
throughput. This is the standard reason positive-order liquid reactions
are run in plug flow whenever practical.

**Reactor sizing.** With feed volumetric flow v_0 = 0.50 m³/s:

    V_PFR = τ·v_0 = 115 s × 0.50 m³/s = 57.5 m³
    V_CSTR = 450 s × 0.50 m³/s = 225 m³

### A.2 Second-order liquid-phase reaction

Reaction 2A → P with rate r_A = k c_A², k = 0.05 L·mol⁻¹·s⁻¹,
c_{A0} = 1.0 mol/L. Target X = 0.80.

**PFR.** τ = ∫₀^X dc_A/(-r_A) gives, for r_A = k c_A²:

    k c_{A0} τ = X/(1 − X) = 0.80/0.20 = 4.0
    k c_{A0} = 0.05 s⁻¹  →  τ_PFR = 4.0/0.05 = 80 s

**CSTR.**

    k c_{A0} τ = X/(1 − X)² = 0.80/0.04 = 20
    τ_CSTR = 20/0.05 = 400 s

The CSTR/PFR penalty grows with reaction order and with target
conversion: at X = 0.95, the second-order ratio is X/(1−X) = 19 for
the PFR vs X/(1−X)² = 380 for the CSTR — a 20-fold penalty. Second-order
(or higher) kinetics amplify the CSTR disadvantage because the exit
concentration is squared in the rate expression.

### A.3 Space-time check and conversion table

For the first-order case of A.1, τ = −ln(1−X)/k implies:

| X | 1 − X | τ (s) | Residence-time quantile |
|---|-------|-------|------------------------|
| 0.50 | 0.50 | 34.7 | median exit time in ideal PFR is τ for all elements |
| 0.90 | 0.10 | 115.1 | — |
| 0.99 | 0.01 | 230.3 | — |
| 0.999 | 0.001 | 345.4 | — |

Note that doubling X from 0.90 to 0.99 does not double τ — it doubles
it only approximately because ln(1/(1−X)) grows logarithmically. Going
from X = 0.99 to 0.999 adds another full τ-equivalent. This logarithmic
cost is why "polishing" reactors for very high conversion are sized
expensively in plug flow and prohibitively so in CSTRs
(τ_CSTR = X/[k(1−X)] diverges linearly as X → 1).

### A.4 Selectivity in parallel competing reactions

Two parallel irreversible reactions consume A:

    A → B (desired), r_1 = k_1 c_A,  k_1 = 0.06 s⁻¹
    A → C (undesired), r_2 = k_2 c_A, k_2 = 0.02 s⁻¹

For two first-order parallel reactions the selectivity to B is
independent of conversion and residence time:

    S_{B/A} = r_1/(r_1 + r_2) = k_1/(k_1 + k_2) = 0.06/0.08 = 0.75

Every mole of A consumed gives 0.75 mol B and 0.25 mol C, at any
conversion. The only handles on selectivity are therefore kinetic: change
T (if E_{a,1} ≠ E_{a,2}, the ratio k_1/k_2 shifts as
exp[(E_{a,2} − E_{a,1})/RT]), change catalyst (different relative rates),
or change the rate law environment (solvent, pressure, concentration —
irrelevant here because both are first order in A).

If the undesired path were second order in A (r_2 = k_2 c_A²), the ratio
r_1/r_2 = (k_1/k_2)/c_A would rise as c_A falls — so running at lower
conversion or diluting the feed would favor B. This is the classic
dilution strategy for parallel reactions of different orders (§8).

### A.5 Consecutive reaction A → B → C: optimum residence time

First-order consecutive kinetics in a PFR (equivalently a batch reactor):

    A → B,  k_1 = 0.05 s⁻¹
    B → C,  k_2 = 0.02 s⁻¹
    c_{A0} = 1.0 mol/L

Fractional concentration of intermediate B:

    c_B/c_{A0} = [k_1/(k_2 − k_1)] [exp(−k_1 t) − exp(−k_2 t)]

Optimum time for maximum B:

    t* = ln(k_2/k_1)/(k_2 − k_1) = ln(0.4)/(−0.03) = (−0.916)/(−0.03)
       ≈ 30.5 s

At t*:

    c_B/c_{A0} = (0.05/−0.03) [exp(−1.526) − exp(−0.611)]
               = (−1.667)(0.2174 − 0.5427) = (−1.667)(−0.3253)
               ≈ 0.542

So the maximum attainable B concentration is ~54% of feed — a hard
ceiling set by the kinetics, not by equipment. Conversion of A at t* is
X_A = 1 − exp(−k_1 t*) = 1 − 0.217 ≈ 0.78, giving selectivity to B of
0.542/0.78 ≈ 0.69 at the optimum. If B is the product, reactor volume is
set by t*, not by conversion of A: longer residence time destroys product.
If k_2 ≪ k_1 the optimum yield approaches 1 but the required time grows as
ln(k_2/k_1)/(k_2 − k_1); if k_2 > k_1 the denominator flips sign but t*
remains positive — the formula works either way.

### A.6 Packed-bed effectiveness factor

Spherical catalyst pellets, radius R_p = 2.0 mm, first-order reaction
with intrinsic rate constant k = 2.0 s⁻¹ and effective intraparticle
diffusivity D_e = 1.0 × 10⁻⁶ m²/s.

Thiele modulus:

    φ = R_p √(k/D_e) = 0.002 × √(2.0/1.0×10⁻⁶)
      = 0.002 × √(2.0×10⁶) = 0.002 × 1414 ≈ 2.83

Effectiveness factor:

    η = (3/φ)[1/tanh φ − 1/φ]
      = (3/2.83)[1/tanh(2.83) − 0.353]
      = 1.060 × [1.0073 − 0.353] ≈ 1.060 × 0.654 ≈ 0.69

tanh(2.83) = 0.9929, so 1/tanh = 1.0073.

Only ~69% of the pellet's intrinsic activity is utilized; observed rates
are ~31% below the kinetic-control prediction. φ ≈ 2.8 is in the
transition regime — neither deep kinetic (φ ≪ 1) nor fully diffusion-
limited (φ ≫ 1) control. Remedies: smaller pellets (φ ∝ R_p; halving
R_p to 1 mm gives φ ≈ 1.4 and η ≈ 0.85), higher D_e (hierarchical pores),
or operating at lower temperature if the reaction is exothermic enough
that η-weighted rates matter.

**Weisz–Prater check.** If an observed rate r_obs = 0.5 mol·m⁻³·s⁻¹ at
surface concentration c_{A,s} = 50 mol/m³ is measured, the WP parameter
is:

    Φ_WP = r_obs R_p² / (D_e c_{A,s})
          = 0.5 × (0.002)² / (1.0×10⁻⁶ × 50)
          = 2.0×10⁻⁶ / 5.0×10⁻⁵ = 0.04

Φ_WP ≪ 1 indicates no significant diffusion limitation for that observed
rate — i.e., the measured rate is consistent with kinetic control even
though φ computed from intrinsic k suggests partial limitation. The
apparent discrepancy is resolved by noting that WP uses the *observed*
rate and *surface* concentration; if r_obs corresponds to η-weighted
kinetics it can be small while φ is moderate. (Values illustrative.)

### A.7 Adiabatic temperature rise and a stability estimate

Exothermic liquid reaction, ΔH_R = −150 kJ/mol, c_{A0} = 2.0 mol/L
= 2000 mol/m³, volumetric heat capacity ρc_p ≈ 4.2 × 10⁶ J·m⁻³·K⁻¹
(water-like), target X = 0.80.

    ΔT_ad = (−ΔH_R) c_{A0} X / (ρ c_p)
          = (150×10³)(2000)(0.80) / (4.2×10⁶)
          = 2.40×10⁸ / 4.2×10⁶ ≈ 57 K

An adiabatic reactor fed at 80 °C would exit near 137 °C at X = 0.80.
For first-order kinetics with E_a ≈ 80 kJ/mol, the rate constant roughly
quadruples over that 57 K rise — the classic feedback that can produce
runaway if cooling cannot track heat release. This is why exothermic
liquid reactors are almost always operated with heat removal (jacket,
pump-around) sized to keep the temperature nearly isothermal, and why
TMR_ad screening (§11) precedes scale-up.

### A.8 Arrhenius temperature dependence

Same reaction measured at two temperatures: k(350 K) = 0.02 s⁻¹,
k(380 K) = 0.05 s⁻¹.

    ln(k_2/k_1) = (E_a/R)(1/T_1 − 1/T_2)
    ln(2.5) = 0.916 = (E_a/8.314)(1/350 − 1/380)
    (1/350 − 1/380) = 30/(350×380) = 2.256×10⁻⁴ K⁻¹
    E_a = 0.916 × 8.314 / 2.256×10⁻⁴ ≈ 33.8 kJ/mol

A modest E_a ≈ 34 kJ/mol produces a 2.5× rate increase for a 30 K
rise — consistent with many liquid-phase organic reactions. High-E_a
reactions (E_a > 100 kJ/mol) are far more temperature-sensitive and
dominate runaway risk assessments.

### A.9 Damköhler-number sanity check for scale-up

For a first-order reaction in a packed bed, Da = k·τ compares reaction
rate to convective transport rate (τ = residence time). If a lab reactor
runs at kτ = 2.3 (X ≈ 0.90, A.1) and the pilot plant is designed for the
same kτ, conversion is preserved *only if* the RTD is also plug-flow-
like and temperature/mass transfer are matched. A pilot CSTR at the same
kτ gives only X = kτ/(1 + kτ) = 2.3/3.3 ≈ 0.70 — a 20-point conversion
penalty from mixing alone. This is the quantitative content of the
scale-up rules in §10: match dimensionless groups, not just τ.

### A.10 Heat-removal sizing — from ΔT_ad to a cooler duty

Exothermic CSTR, same reaction as A.7 but now with cooling. Feed
2000 mol/m³ A at v_0 = 0.10 m³/s (F_A0 = 200 mol/s), target X = 0.80,
ΔH_R = −150 kJ/mol, ρc_p = 4.2×10⁶ J·m⁻³·K⁻¹. Reactor held isothermal at
T = 350 K with coolant at 320 K.

**Heat generation rate:**

    Q_gen = F_A0 · X · (−ΔH_R) = 200 × 0.80 × 150,000
          = 2.4×10⁷ W = 24 MW

**Required UA** for isothermal operation (LMTD with CSTR ≈ arithmetic
mean ΔT since reactor is isothermal at 350 K, coolant ~320 K):

    Q = UA·ΔT_lm ≈ UA·(350 − 320) = UA·30
    UA = 24×10⁶ / 30 = 8.0×10⁵ W/K = 800 kW/K

A jacketed vessel would need enormous area; this duty class is exactly
why industrial exothermic reactors use external pump-around loops with
dedicated shell-and-tube exchangers (§7.4). If instead the reactor were
allowed to float adiabatically, outlet T would be 350 + ΔT_ad = 350 +
57 ≈ 407 K — and as A.8 shows, the rate constant would roughly quadruple,
making temperature control mandatory rather than optional.

**Safety margin check.** If cooling fails, heat release at the
(adibatic) temperature rises ~4×: worst-case Q_gen ≈ 90+ MW into the
same inventory — the classic runaway signature. This is the number that
goes into the DIERS relief-sizing calculation (§7.3, §11).

### A.11 Batch vs continuous comparison — same chemistry, different τ

A specialty reaction needs X = 0.95 of a second-order reaction
(k c_{A0} = 0.05 s⁻¹ as A.2). Options:

- **Batch**: t = X/[k c_{A0}(1−X)] → wait, batch second-order integral:
  k c_{A0} t = X/(1−X) = 19 → t = 19/0.05 = 380 s per batch.
- **PFR**: same integral, τ = 380 s of *residence time per unit volume
  throughput* — but the PFR delivers product continuously.
- **CSTR**: k c_{A0} τ = X/(1−X)² = 0.95/0.0025 = 380 → τ = 7600 s ≈ 2.1 h.

At high conversion the batch and PFR agree on required time (both see
the concentration decay); the CSTR needs ~20× longer — the divergence
is maximized exactly where selectivity and yield matter most. This is
the textbook justification for running high-value fine chemicals in
batch (flexibility, complex kinetics) or plug flow, and reserving CSTRs
for exothermic reactions where isothermal operation outweighs the
volume penalty.

### A.12 Gas-phase reaction with volume change — isobaric PFR design

The constant-density integrals of A.1–A.3 fail when gas moles change.
Consider the first-order decomposition A → 2B at constant pressure P and
temperature T, in a PFR with negligible pressure drop. The design equation
must be written in molar terms:

    dF_A/dV = −k c_A,   with c_A = P_A/(RT) = y_A P/(RT)

For isothermal, isobaric ideal gas, c_A = c_{A0}(1−X)/(1+εX) where
ε = δ·y_{A0} is the fractional volume change per conversion and δ = 1
(one mole of A gives two moles of product gas, ignoring inert carrier).
With a pure A feed, ε = 1.

For first-order kinetics r_A = k c_A and F_A = F_{A0}(1−X):

    τ = ∫_0^X (1+εX′) dX′ / [k(1−X′)]
      = (1/k) [ ε X + (1+ε) ln(1/(1−X)) ]   (first-order, isobaric)

**Worked example.** k = 0.10 s⁻¹, ε = 1 (pure feed), target X = 0.80:

    kτ = 1×0.80 + 2×ln(1/0.20) = 0.80 + 2×1.609 = 4.02
    τ_PFR = 4.02/0.10 = 40.2 s

Compare the constant-density result (A.1) for the same k and X:
kτ = −ln(0.20) = 1.609 → τ = 16.1 s. The gas-phase reactor needs 2.5×
the space time because (a) dilution by product gas lowers c_A and (b) the
reactor volume grows along its length — both effects captured by the
(1+εX)/(1−X) integrand. The practical consequence: gas-phase designs
quote space velocity or weight hourly space velocity (WHSV), not just τ,
because "volume" is ambiguous when molar flow changes.

If a large excess of inert diluent is present (ε ≈ 0.05 for 5% A in
carrier), the correction shrinks toward the liquid-phase result — which
is why steam crackers use high steam ratios partly for dilution/selectivity
and partly to keep ε small enough that kinetic models remain tractable.

### A.13 Nonisothermal PFR — the adiabatic temperature profile

For an adiabatic PFR the combined mole and energy balances give a direct
relation between conversion and temperature (no heat removal):

    T(X) = T_0 + ΔT_ad · X        (constant Cp, single reaction, constant ΔH)

with ΔT_ad from §7.1. For a first-order reaction the local rate constant
follows Arrhenius:

    k(T) = k_0 exp[ −E_a/R (1/T − 1/T_0) ]

so the PFR design integral becomes

    τ = ∫_0^X dX′ / [k(T(X′)) · c_{A0}(1−X′)]

**Worked example.** First-order exothermic gas reaction, E_a = 80 kJ/mol,
k(350 K) = 0.05 s⁻¹, c_{A0} = 2000 mol/m³, ΔH_R = −150 kJ/mol,
ρc_p = 3.0×10⁶ J·m⁻³·K⁻¹, T_0 = 350 K, target X = 0.80. Then

    ΔT_ad = (150×10³ × 2000 × 0.80)/(3.0×10⁶) ≈ 80 K
    T_out = 430 K

The rate constant at outlet:

    k(430)/k(350) = exp[ −80000/8.314 · (1/430 − 1/350) ]
                  = exp[ 9623 × 5.32×10⁻⁴ ] ≈ e^{5.11} ≈ 166

k rises ~166-fold along the reactor. For first-order kinetics in a
constant-density PFR the local balance is dX/dτ = k(T(X))·(1−X), so

    τ = ∫_0^X dX′ / [k(T(X′))·(1−X′)]

evaluated numerically (Simpson, five panels — illustrative):

| X | T (K) | k (s⁻¹) | 1/[k(1−X)] (s) |
|---|-------|---------|----------------|
| 0.0 | 350 | 0.050 | 20.0 |
| 0.2 | 366 | 0.166 | 7.5 |
| 0.4 | 382 | 0.50 | 3.3 |
| 0.6 | 398 | 1.38 | 1.8 |
| 0.8 | 414 | 3.5 | 1.4 |

Integrating the tabulated integrand gives τ ≈ 4.4 s — versus
τ = −ln(0.20)/0.050 ≈ 32 s if the reactor stayed at inlet temperature
throughout. Self-heating does most of the "work": conversion is achieved
in a fraction of the isothermal space time, concentrated in the hotter
downstream half where the integrand is smallest. **Design lesson:**
for adiabatic exothermic reactions, inlet temperature is the real control
variable — a few degrees of T_0 swing moves k exponentially, which is why
partial-oxidation furnaces trim feed preheat rather than jacket the bed.
The same nonlinearity is what makes adiabatic reactors prone to runaway:
the rate accelerates as it converts (§7.3).

### A.14 Adiabatic CSTR — solving for steady states

For the same reaction in an adiabatic CSTR, steady states satisfy

    Q_gen = F_{A0} X (−ΔH_R) = Q_rem = F·ρc_p·(T − T_c)

with T = T_0 + ΔT_ad·X (energy balance) and X = k(T)τ/(1+k(T)τ) for
first-order kinetics. Using the numbers of A.13 but with feed at
T_0 = 350 K and coolant at T_c = 330 K, ρc_p per unit volume basis,
take F_{A0} = 200 mol/s, v_0 = 0.1 m³/s, τ = 60 s:

**Trial state 1 (cold guess):** assume X = 0.30. Then T = 350 + 80×0.30 =
374 K. k(374) = 0.05·exp[9623·(1/350−1/374)] = 0.05·e^{1.76} ≈ 0.29 s⁻¹.
CSTR conversion at τ = 60: X = kτ/(1+kτ) = 17.4/18.4 = 0.945 ≠ 0.30 —
inconsistent, so iterate upward.

**Trial state 2 (hot branch):** assume X = 0.945. Then T = 350 + 75.6 =
425.6 K, k(425.6) ≈ 0.05·e^{4.9} ≈ 7.3 s⁻¹, X_calc = 438/439 ≈ 0.998.
One more iteration: X ≈ 0.998 → T ≈ 429.8 K → X_calc ≈ 0.998.
Converged. Check heat balance: Q_gen = 200×0.998×150,000 ≈ 30.0 MW;
Q_rem = ρc_p·v_0·(T − T_c) = 3.0×10⁶×0.1×(430−330) ≈ 30 MW ≈ Q_gen.
Consistent — the reactor sits on the hot branch at X ≈ 0.998,
T ≈ 430 K.

**The hidden branches:** solving Q_gen(T) = Q_rem(T) systematically shows
three intersections when cooling is marginal (τ larger or coolant warmer):
a cold branch (low X, low T), an unstable middle branch where
dQ_gen/dT > dQ_rem/dT (§7.3), and the hot branch found above. This
iterative procedure — guess X → get T → get k → get X — is exactly how
adiabatic-CSTR operability is mapped; a one-line "isothermal assumption"
would have missed the ~80 K self-heating entirely.

### A.15 LHHW kinetics — a surface-reaction-limited PBR

For a catalytic reaction A + * ⇌ A* → P + *, the Langmuir rate form is

    r_A = k K_A c_A / (1 + K_A c_A + K_P c_P)

Taking a simpler irreversible form r = k K c_A/(1 + K c_A) (product
adsorption neglected), in a PFR:

    τ = ∫₀^X (1 + K c_A)/(k K c_A) dX′

With c_A = c_{A0}(1−X):

    kτ = ∫₀^X [1/(K c_{A0}(1−X′)) + 1] dX′
        = (1/(K c_{A0})) ln(1/(1−X)) + X

**Worked example.** K c_{A0} = 4.0 (moderate adsorption), k = 0.02 s⁻¹,
target X = 0.90:

    kτ = (1/4)·ln(10) + 0.90 = 0.25×2.303 + 0.90 = 1.476
    τ = 1.476/0.02 = 73.8 s

Sanity checks on the limits: as Kc_{A0} → ∞ the surface saturates and
r → k (zero-order); τ → X/k = 45 s. As Kc_{A0} → 0 the denominator → 1,
the rate becomes r ≈ kKc_A = k(Kc_{A0})(1−X) — effectively first order
with rate constant k·Kc_{A0} → 0, so τ diverges (weak adsorption is
slow, not fast). At Kc_{A0} = 4 the system sits between regimes and
τ = 74 s. The adsorption denominator means the apparent reaction order
lies between 0 and 1 — a classic pitfall when fitting power-law kinetics
to catalytic data (§9, apparent vs intrinsic): two reactors at different
c_{A0} will show different apparent orders even though the intrinsic
chemistry is unchanged.

### A.16 Tanks-in-series — interpreting a real RTD

A step-input tracer on a real vessel gives an S-curve; matching it to the
tanks-in-series model E(t) for N equal CSTRs yields an effective N. For
first-order reaction A→P with k = 0.02 s⁻¹ and τ_total = 200 s
(kτ = 4.0):

- PFR limit (N→∞): X = 1 − e^{−4} = 0.982
- CSTR (N = 1): X = kτ/(1+kτ) = 4/5 = 0.80
- N = 4: X = 1 − (1 + kτ/N)^{−N} = 1 − (2.0)^{−4} = 0.9375
- N = 10: X = 1 − (1.4)^{−10} = 1 − 0.0355 = 0.965

If the tracer fit gives N ≈ 6, predicted X ≈ 1 − (1+4/6)^{−6} =
1 − (1.667)^{−6} = 1 − 0.0467 ≈ 0.953 — between PFR and CSTR as
expected. This quantifies the §5 statement that broad RTD hurts
selectivity: for the consecutive system of A.5, running at N = 6 instead
of plug flow changes both the B yield and its optimum time, and the
deviation is only predictable if the RTD is measured, not assumed.

### A.17 Scale-up worked example — matching Damköhler, not volume

A lab PFR achieves X = 0.95 at kτ = 3.0 for a first-order reaction at
T = 400 K. The plant reactor is a packed bed approximated as PFR but
operates at T = 430 K where k is larger (E_a = 90 kJ/mol):

    k(430)/k(400) = exp[ −90000/8.314·(1/430 − 1/400) ]
                  = exp[ 10825 × 1.744×10⁻⁴ ] ≈ e^{1.89} ≈ 6.6

To keep the same kτ = 3.0, space time must drop to τ_plant = 3.0/(6.6k_400)
— i.e., ~6.6× shorter. If throughput is unchanged, reactor volume shrinks
~6.6× — but only if the higher T does not shift equilibrium or selectivity.
For a reversible reaction this is the classic mistake: matching conversion
by raising T can *lower* equilibrium conversion (exothermic equilibrium,
Le Chatelier) while kinetics speed up — the two effects oppose and the
net optimum is found by solving X_eq(T) and kinetics simultaneously.
Scale-up rule restated quantitatively: hold k(T)·τ and the dimensionless
groups (Pe, φ, Da) constant, not τ alone.

### A.18 Partial-oxidation case study — the cold-shot reactor

Ethylene oxide synthesis (C₂H₄ + ½O₂ → C₂H₄O, ΔH_R ≈ −210 kJ/mol —
unverified, check primary data) illustrates every §7 safeguard at once.
The reaction is extremely exothermic and the desired partial oxidation
competes with total combustion:

    C₂H₄ + 3O₂ → 2CO₂ + 2H₂O   ΔH_R ≈ −1320 kJ/mol (illustrative)

Design response:

- **Dilute feed**: ethylene kept at a few mol% in air — caps ΔT_ad and
  keeps the mixture outside flammable limits in the inlet section.
- **Multitubular bed**: thousands of small tubes in a shell; tube-side
  gas, shell-side boiling water/steam removes heat nearly isothermally —
  the "heat-removal-limited" regime of §7.3 inverted: heat removal is
  sized to be faster than generation everywhere.
- **Catalyst (Ag) selectivity**: the Ag surface suppresses the deep-
  oxidation pathway; selectivity to EO is typically ~80–90 mol% of
  ethylene converted (unverified — configuration dependent).
- **Quench**: product gas is rapidly quenched to stop consecutive
  reactions and coke formation.

Energy check: for a feed of 5 mol% C₂H₄ in air at 10 bar and 250 °C,
total gas concentration c_tot = P/(RT) = 10⁶/(8.314×523) ≈ 230 mol/m³,
so c_C2H4 ≈ 11.5 mol/m³. At X = 0.5 with ΔH = −210 kJ/mol and
ρc_p ≈ 3.5×10⁶ J·m⁻³·K⁻¹ (hot gas):

    Heat released per m³ gas ≈ 11.5 × 0.5 × 210,000 ≈ 1.2×10⁶ J/m³
    ΔT_ad ≈ 1.2×10⁶ / 3.5×10⁶ ≈ 0.35 K

Trivially safe *because of dilution*; the hazard is local hot spots at
the tube wall where the gas boundary layer is thin and heat removal is
finite — which is why the reactor is still carefully controlled even
though the bulk adiabatic rise is negligible. This is the quantitative
meaning of "inherently safer by dilution": the bulk ΔT_ad is tiny yet
the design still treats local kinetics seriously. (All values
illustrative; real EO reactors run richer feeds with correspondingly
larger ΔT_ad managed by multitubular boiling-water cooling.)

### A.19 Takeaway

The recurring pattern across these examples: reactor choice is decided
by *kinetic order and target conversion* before any hardware is
considered. Positive-order kinetics always favor PFR over CSTR at equal
conversion; the penalty diverges as X → 1; consecutive-reaction products
have an intrinsic yield ceiling set by k_1/k_2; and diffusion can
silently subtract 30% or more from a catalyst bed's nominal activity.


## Appendix B — Additional worked examples and case studies (v0.4)

### B.1 Jacketed tubular reactor — heat-removal sizing from the differential energy balance

Example A.13 treated the *adiabatic* PFR; here the reactor has a cooling
jacket, so the energy balance carries a removal term. For a liquid-phase
PFR with first-order kinetics:

    ρc_p · dT/dτ = (−ΔH_r)·r(c,T) − α·(T − T_c)

where α = UA/V is the heat-removal coefficient per unit reactor volume
(W·m⁻³·K⁻¹) and T_c is the coolant temperature. The design question is
not the average duty but whether α is large enough to suppress the
*inlet* hot spot, because rate — and hence heat generation — peaks
where reactant concentration is highest.

**Specification.** A → P, first order, ΔH_r = −100 kJ/mol,
k(350 K) = 4.0 h⁻¹, c_A0 = 500 mol·m⁻³, ρc_p = 2.0×10⁶ J·m⁻³·K⁻¹,
feed 350 K, target X = 0.85, coolant at 20 °C (293 K), V̇ = 20 m³·h⁻¹.

Step 1 — space time (isothermal approximation at 350 K):

    τ = −ln(1 − X)/k = −ln(0.15)/4.0 = 0.474 h
    V = τ·V̇ = 0.474 × 20 ≈ 9.5 m³

Step 2 — total heat duty:

    Q = V̇·c_A0·X·(−ΔH_r) = 20 × 500 × 0.85 × 100,000 J·h⁻¹
      = 8.5×10⁸ J·h⁻¹ ≈ 236 kW

Step 3 — the trap: peak local generation, not average. At the inlet,
r = k·c_A0 = 4.0 × 500 = 2000 mol·m⁻³·h⁻¹, so volumetric heat generation
is 2000 × 100,000 = 2.0×10⁸ J·m⁻³·h⁻¹ ≈ 55.6 kW·m⁻³. If the jacket is
sized only on the average duty, Q/V = 236/9.5 ≈ 24.8 kW·m⁻³, the inlet
region generates at more than twice that rate and a hot spot forms even
though the bulk balance closes. To hold the inlet near 350 K against a
55.6 kW·m⁻³ source with ΔT = 350 − 293 = 57 K:

    α_required ≈ 55,600 W·m⁻³ / 57 K ≈ 976 W·m⁻³·K⁻¹
    UA = α·V ≈ 976 × 9.5 ≈ 9.3 kW·K⁻¹

Step 4 — coolant flow for a 10 K coolant-side rise:

    V̇_c = Q/(ρc_p,c·ΔT_c) = 236,000/(4.18×10⁶ × 10) ≈ 5.6×10⁻³ m³·s⁻¹
        ≈ 20 m³·h⁻¹ of water

Step 5 — self-consistency check. If the jacket underperforms and the
reactor runs adiabatically instead, ΔT_ad = c_A0·X·(−ΔH_r)/ρc_p =
500 × 0.85 × 100,000 / 2.0×10⁶ ≈ 21 K — the outlet would reach
371 K, where k is roughly 40–50% higher (Ea ~ 60 kJ/mol, cf. A.8) and
conversion overshoots the design value. This is the coupling the
nonisothermal PFR of A.13 captures exactly and the isothermal design
above only bounds: **heat-removal design is a stability calculation,
not just a duty calculation.** In practice the jacket is sized so that
α(T − T_c) ≥ peak volumetric generation everywhere along the bed, and
the resulting LMTD check uses the *local* temperature profile, not the
inlet temperature.

### B.2 Semibatch dosing — an MTSR safety calculation

Section 11 introduced MTSR (maximum temperature of the synthesis
reaction); here it is computed for a dosing-controlled semibatch
recipe. Consider A + B → P, ΔH_r = −250 kJ·mol⁻¹, run in toluene
(b.p. 110.6 °C at 1 atm). The batch initially holds A at
1.5 mol·L⁻¹ in 10 m³ of solvent (ρc_p ≈ 1.9×10⁶ J·m⁻³·K⁻¹); reagent B
is dosed over 4 h so that the *total* B charged corresponds to
300 mol·m⁻³ of reaction mixture.

**Worst case — all accumulated B reacts at once.** If dosing is
interrupted and accumulated B reacts, the adiabatic rise is

    ΔT_ad = c_B,total·(−ΔH_r)/ρc_p = 300 × 250,000 / 1.9×10⁶ ≈ 39.5 K
    MTSR = T_p + ΔT_ad = 80 + 39.5 = 119.5 °C

MTT = min(b.p. solvent, decomposition onset) = min(110.6 °C, ~300 °C
for toluene decomposition — unverified) = 110.6 °C. Since
MTSR (119.5 °C) > MTT (110.6 °C), the recipe as stated **fails the
thermal safety screen** — accumulated B could boil the solvent.

**Allowed accumulation.** To keep MTSR ≤ MTT − margin with a 10 K
safety margin:

    ΔT_allow = 110.6 − 80 − 10 = 20.6 K
    Heat_allow = ρc_p·ΔT_allow = 1.9×10⁶ × 20.6 ≈ 3.9×10⁷ J·m⁻³
    c_B,accum,max = 3.9×10⁷ / 250,000 ≈ 156 mol·m⁻³

So at most ~52% of the dosed B may accumulate instantaneously. Industrial
practice (e.g., the "dosing factor" used in hazard assessment) targets
accumulation well below this — typically 10–20% — because the MTSR
screen assumes instantaneous, uniform reaction, while real runaway is
often faster locally. The dosing rate is then set so consumption keeps
pace: if the reaction is pseudo-first-order in B with
k·c_A ≈ 0.15 h⁻¹ at 80 °C (illustrative), B is consumed at
0.15 × c_B mol·m⁻³·h⁻¹; to dose 300 mol·m⁻³ over 4 h (75 mol·m⁻³·h⁻¹
average) while keeping instantaneous accumulation under, say, 60
mol·m⁻³, the dose must be paused or throttled whenever the reactor-side
concentration exceeds the setpoint — exactly the feedback loop that
dosing pumps with temperature-tracking controllers implement. The
calculation converts a qualitative "add slowly" instruction into a
checkable number: MTSR < MTT with margin, or the recipe is not
inherently safe and must rely on engineered safeguards (quench,
relief, dump tank).

### B.3 Catalyst deactivation and regeneration-cycle scheduling

A fixed-bed reactor with first-order deactivation, a(t) = exp(−k_d·t),
sees its effective rate constant decay during each run. For a CSTR with
kτ = 4 at fresh activity (X₀ = 4/5 = 0.80), find the cycle time at
which conversion falls to X_min = 0.70:

    X(t) = a(t)·kτ / (1 + a(t)·kτ)
    0.70 = 4a/(1 + 4a)  →  4a = 0.70(1 + 4a) = 0.70 + 2.80a
    → 1.20a = 0.70 → a_min = 0.583

Then

    t_cycle = ln(1/a_min)/k_d = ln(1/0.583)/k_d

For k_d = 0.05 h⁻¹ (a half-life of ~14 h — typical for a moderately
poisoned or sintering-prone catalyst, unverified): t_cycle = 0.539/0.05
≈ 10.8 h of operation per cycle. If regeneration (burn-off or
reduction) takes 2 h offline, the unit is productive only
10.8/(10.8+2) ≈ 84% of calendar time.

The scheduling trade-off is now quantitative. Two options: (a) run to
X_min and regenerate — conversion oscillates between 0.80 and 0.70,
averaging ~0.75, times 84% availability ≈ 63% effective throughput per
calendar hour; (b) oversize the bed (kτ = 6 fresh → X₀ = 0.857) so it
can run longer before hitting 0.70 — a_min then solves
0.70 = 6a/(1+6a) → 6a = 0.70 + 4.2a → a = 0.389,
t_cycle = ln(1/0.389)/0.05 ≈ 18.9 h; with 2 h regeneration availability
is 90%, average X ≈ (0.857+0.70)/2 ≈ 0.78 → effective ≈ 70%. The larger
bed wins on throughput but costs more catalyst and pressure drop. A
third option — a swing reactor with two beds alternating — removes the
offline penalty entirely at the cost of duplicated hardware. This is
the same capacity-factor arithmetic as D073's battery degradation and
D074's electrolyzer fade: levelized cost is set by the *trajectory*
of performance, not the fresh-catalyst rating.

### B.4 Reactor-train comparison for second-order kinetics — two CSTRs vs one PFR

For A + B → P with equimolar feed c_A0 = c_B0 = 1.0 mol·L⁻¹,
rate = k·c_A·c_B, k = 0.8 L·mol⁻¹·h⁻¹, compare configurations at the
same *total* space time τ_tot = 2 h. (This extends A.4's parallel-reaction
selectivity analysis to a single second-order reaction — the classic
Levenspiel comparison.)

For equimolar second-order kinetics the integrated forms are:

    PFR:  1/(1−X) − 1 = k·c_A0·τ        → X_PFR at τ=2:
          kcτ = 1.6 → 1/(1−X) = 2.6 → X = 0.615
    1 CSTR (τ=2): X = kcτ(1−X)² → 1.6X² − 4.2X + 1.6 = 0
          X = (4.2 − √(17.64−10.24))/3.2 = 0.463
    2 CSTRs (τ=1 each): first reactor X₁ solves
          X₁ = 0.8(1−X₁)² → X₁ = 0.344;
          second reactor inlet c = 0.656 mol·L⁻¹: relative
          conversion Y solves Y = 0.8×0.656×(1−Y)² = 0.525(1−Y)²
          → Y = 0.276 → overall X = 1−(0.656)(0.724) = 0.525

| Configuration | Total τ (h) | X |
|---|---|---|
| Single PFR | 2.0 | 0.615 |
| Two CSTRs in series | 2.0 | 0.525 |
| Single CSTR | 2.0 | 0.463 |

The ordering is the general result: for positive-order kinetics,
segregation beats mixing — every increment of "mixedness" costs
conversion at fixed volume. Extrapolating the trend, N CSTRs approach
the PFR result as N → ∞, which is exactly the tanks-in-series RTD
model of A.16 read in reverse: an RTD approaching plug flow (N large)
approaches PFR performance. Practical consequences: (i) if a real
reactor's RTD is broad (short-circuiting, dead zones), it performs
*below* the ideal CSTR prediction for positive-order kinetics —
tracer tests (A.16) quantify the penalty; (ii) if the desired product
is an intermediate in consecutive reactions, the ranking can invert
partially because backmixing changes the residence-time distribution
seen by the consecutive pathway — always integrate the *full*
kinetic scheme over the measured E(t), not just the rate law.

### B.5 Case study — short-contact microreactor for a fast exotherm

A nitration step with τ_target ≈ 5 s at 20 °C and ΔH_r = −150 kJ·mol⁻¹
must be run at throughput 50 mol·h⁻¹ of limiting reagent. In a 10 mm
tube the required velocity is set by the channel volume; instead a
plate microreactor (channel depth 0.4 mm, width 200 mm, length 0.5 m)
gives a single-channel volume of 4×10⁻⁵ m³ = 40 cm³. To hold τ = 5 s
the volumetric flow is

    V̇ = 4×10⁻⁵ m³ / (5/3600 h) = 0.0288 m³·h⁻¹ ≈ 8 mL·s⁻¹

per channel; with the reagent at c = 2 mol·L⁻¹ the molar feed is
0.0288 m³·h⁻¹ × 2000 mol·m⁻³ ≈ 58 mol·h⁻¹ — on target. The heat-removal
check is where microreactors earn their name: heat generation per unit
channel volume is r·(−ΔH_r) with r ≈ c·k; if k ≈ 0.2 s⁻¹ (τ=5 s at
partial conversion), r ≈ 400 mol·m⁻³·s⁻¹ → 60 MW·m⁻³ locally.
Because the channel half-depth is only 0.2 mm, conductive path length to
the wall is ~50× shorter than in a 10 mm tube, so wall heat transfer
coefficients of 5–20 kW·m⁻²·K⁻¹ (typical for microchannels, unverified)
give an effective α = U/d_h of order 10⁷ W·m⁻³·K⁻¹ — the characteristic
heat-removal time ρc_p/α ≈ 0.2 s, far below τ = 5 s. The reactor is
therefore effectively isothermal *by geometry*, which is exactly the
regime where the isothermal design equations of §3–§4 apply without
the runaway caveat of §7.3. The trade-offs: (i) laminar flow (Re ≈
ρu d_h/μ ≈ 1000 × 1 × 4×10⁻⁴/10⁻³ ≈ 400 — transitional) gives an RTD
broader than plug flow but still far narrower than a stirred tank;
(ii) fouling or a single blocked channel among thousands can shift
flow distribution, so numbering-up (many identical channels) requires
ΔP balancing; (iii) at 60 MW·m⁻³ local generation, wall hot spots are
the residual risk — computational fluid dynamics of the channel
corner is standard practice. The quantitative lesson is dimensional:
when τ_chem ≈ τ_heat-removal the reactor is stable; when τ_chem ≫
τ_heat-removal heat accumulates; microreactors move the boundary by
shrinking the diffusion length, not by adding control hardware.
