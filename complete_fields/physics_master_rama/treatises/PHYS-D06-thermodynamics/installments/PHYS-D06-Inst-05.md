---
title: "PHYSICS DOMAIN 06 — THERMODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/installments/PHYS-D06-Inst-05.md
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
actual_word_count: "7,315 (this installment, wc -w incl. markup; cumulative ~31,339)"
completion_status: "IN PROGRESS — Installment 5 of 9 planned"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–6 of this treatise; p–V and T–s diagram literacy;"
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
ACTUAL WORD COUNT:      7,315 (this installment, wc -w incl. markup; cumulative ~31,339)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 9 planned
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 of this treatise; p–V and T–s diagram literacy;
                        first and second laws; entropy; Legendre potentials;
                        chemical potential; steady-flow energy equation
PRIMARY SUBJECTS:       Physical phenomena & mechanisms of thermodynamics, first
                        half: equilibrium criteria, quasi-static processes, heat
                        engines (Carnot bound), refrigeration, power cycles
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D07, PHYS-D08, PHYS-D16,
                        PHYS-D20, PHYS-D24, PHYS-D26, PHYS-D34, PHYS-D39, PHYS-D41,
                        PHYS-D46, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Cycle integrals on p–V and T–s planes; polytropic
                        relations; COP and efficiency bounds; air-standard cycle
                        formulas; steady-flow vs control-mass bookkeeping
EXPERIMENTAL REQUIREMENTS: None assumed; Part 8 archives the experiments
PRIMARY SOURCES:        Carnot 1824; Clapeyron 1834; Clausius 1850–65; Kelvin 1851;
                        Gibbs 1873–78; Callen 1948/1985; Planck 1897
SECONDARY SOURCES:      Fermi 1956; Kittel & Kroemer 1988; Kondepudi & Prigogine
                        2014; De Groot & Mazur 1962; Zemansky & Dittman 1997;
                        Cengel & Boles; Moran & Shapiro; Bejan 2006; Smith/Van
                        Ness/Abbott 2018; NIST REFPROP; IAPWS formulations
KNOWN LIMITATIONS:      Installments 6–9 pending; Part 7b and Parts 8–15
                        incomplete; numerical cycle values are air-standard
                        idealizations, not device predictions
NEXT INSTALLMENT:       PHYS-D06-Inst-06.md (Part 7b: phase transitions, phase
                        diagrams, chemical phenomena, irreversible phenomena,
                        exotic phenomena; plus Part 8 Experimental Foundations
                        & Measurement per TOC)
```

**Installment:** 05 · **Parts covered:** Part 7a — *Physical Phenomena & Mechanisms, first half* (§§7.1–7.5; §§7.6–7.10 deferred to Inst-06) · **Evidence classification:** Levels A–E marked inline where consequential.

> **SIGN CONVENTION (D06, binding).** *Q* is heat transferred **to** the system; *W* is work done **on** the system; δ*W* = −*p* d*V* for quasi-static pV work. First law: Δ*U* = *Q* + *W*. In cycle work (§§7.3–7.5) the *net* heat inputs and outputs over one cycle obey ∮δ*Q* = *W*_net (work done *on* the working fluid is positive when the cycle drives work out of the system — i.e., engine convention *W*_engine = −∮δ*W*). To avoid confusion we state signs explicitly at each use: for engines we quote *W*_out > 0 delivered to surroundings; for refrigerators *W*_in > 0 supplied. Path differentials are δ; state differentials are d.

**Chapter guide.** Parts 1–6 built the vocabulary, the mathematics, the laws, and the frameworks. Part 7 asks the question every thermodynamics text must answer: *what actually happens?* We now descend from structure to phenomenon — equilibrium criteria first (§7.1), then the elementary process paths (§7.2), then the four families of cyclic machines that organize the entire applied side of the discipline: heat engines (§7.3), refrigerators and heat pumps (§7.4), and the named power cycles (§7.5). Every claim in Part 7 is a claim about *paths and cycles on state space*; the state space itself was constructed in Parts 4–5. The second half of Part 7 (§§7.6–7.10, next installment) covers phase transitions, phase diagrams, chemical phenomena, irreversibility, and exotic states.

---

# PART 7 — PHYSICAL PHENOMENSIA & MECHANISMS (Part 7a)

## 7.1 Equilibrium phenomena: the four kinds of equilibrium and their criteria

### 7.1.1 What "equilibrium" means operationally

A macroscopic system is in **equilibrium** when no macroscopic property changes with time under fixed external constraints (Level A; definition per §3.2, [D06-B23, B26]). The operational content is subtler than it sounds: equilibrium is not stasis but the *absence of macroscopic driving forces*. Microscopic motion never ceases — molecules in a gas at equilibrium have mean kinetic energy 3*k*BT/2 and collide ~10⁹ times per second at atmospheric pressure — but no net flux of energy, matter, or momentum crosses any internal surface. This is why thermodynamics can treat equilibrium states as points in state space (§4.2) even though the microscopic dynamics is ceaselessly violent.

Thermodynamics recognizes four distinct equilibrium conditions, and they are logically independent: a system can satisfy any subset without the others.

- **Thermal equilibrium:** uniform temperature throughout. Criterion: for any two subsystems able to exchange heat, *T*₁ = *T*₂. This is the zeroth law's content made quantitative — temperature is the *intensive variable whose equality* defines thermal equilibrium (§5.1, Level A).
- **Mechanical equilibrium:** uniform pressure (for simple compressible systems) and no unbalanced forces. Criterion: *p*₁ = *p*₂ across movable boundaries; generalized to *all* generalized forces: for each independent displacement coordinate, the conjugate intensive variable must equalize. In magnetic systems the criterion is equality of field *H* (not *B*); in elastic systems, equality of stress components; in gravitational fields, the relevant potential is the *specific* Gibbs free energy per unit mass including the gravitational term (Level A; [D06-B23, B27]).
- **Phase equilibrium:** when two or more phases of the same components coexist, the chemical potential of each component is equal in every phase in which it is present: μᵢ^α = μᵢ^β = μᵢ^γ … (Level A; derived in §5.6, §6.3). For a pure substance at its boiling point, liquid water and steam at 373.15 K, 1 atm have equal μ_H₂O — this single equality is *why* the two phases coexist rather than one consuming the other.
- **Chemical equilibrium:** for every independent reaction Σνᵢ*A*ᵢ = 0, the reaction quotient equals the equilibrium constant: Δ_r*G* = 0, i.e., Π*a*ᵢ^{νᵢ} = *K* = exp(−Δ_r*G*°/*RT*) (§5.8, §6.3, Level A). For the water-gas shift reaction CO + H₂O ⇌ CO₂ + H₂ at 1000 K, *K* ≈ 1.4 (Level B representative value, cf. JANAF data [D06-B47]); the gas mixture adjusts until its composition makes *Q* = *K*.

### 7.1.2 The equilibrium criterion as extremum

The unifying statement — established in §6.1 — is Gibbs's extremum principle: at fixed (*T*, *p*, {*N*ᵢ}) a closed system minimizes *G*; at fixed (*T*, *V*, {*N*ᵢ}) it minimizes *F*; at fixed (*S*, *p*) it minimizes *H*; at fixed (*S*, *V*) it minimizes *U*. Every equilibrium condition above is a *stationarity* condition of one of these functionals. Phase equilibrium μᵢ^α = μᵢ^β follows because transferring dn moles of component *i* from phase β to phase α changes *G* by (μᵢ^α − μᵢ^β)dn, which vanishes at equilibrium; chemical equilibrium follows identically from Σνᵢμᵢ = 0.

Two qualifications matter at research level. First, equilibrium is *local*: a system can be internally equilibrated on small scales while gradients persist globally (a metal rod with ends at different temperatures is in local but not global equilibrium — the foundation of §6.6's irreversible thermodynamics). Second, equilibrium is *conditional*: it is equilibrium *given the constraints*. Remove a constraint — open a valve, remove insulation — and the system moves. The "state" is defined relative to a constraint set, which is why the same physical system has different equilibrium states under different boundary conditions (Level A conceptual point; [D06-B27]).

### 7.1.3 Counting and predicting equilibrium

The phase rule *F* = *C* − *P* + 2 (§4.7) counts how many intensive variables may be independently varied while preserving *P* phases of *C* components; the equilibrium *conditions* — equal μ's, reaction quotients at *K*, mechanical and thermal balance — are the equations that determine the remaining variables. For a binary liquid–vapor system (*C* = 1, *P* = 2), *F* = 2: specify *T* and *p* is impossible independently along the coexistence curve — fixing *T* fixes *p* via the vapor-pressure curve, which is nothing but the μ-equality condition integrated along the phase boundary (Level A; Clapeyron equation §5.8).

The equilibrium criteria also organize the *response* of a system to perturbations: **Le Chatelier's principle** — a system at equilibrium responds to an imposed change so as to partially cancel it — is not an independent law but a theorem about the convexity of the equilibrium potential (§4.6, Level A). Compress a gas at constant *T*: *p* rises, and the system responds by reducing *V*; heat a reaction mixture endothermically and the equilibrium shifts toward products because that absorbs heat. The principle is qualitative; the quantitative version is the shift in *K* or coexistence pressure computed from Δ_r*G* or Clapeyron — which is what makes equilibrium thermodynamics *predictive* rather than merely descriptive.

### 7.1.4 Stability, metastability, and the limits of equilibrium

The extremum principle has a stability corollary that is easy to state and essential in practice: the equilibrium must be a *minimum* of the appropriate potential, not merely a stationary point. The stability conditions of §4.6 — *C_V* > 0, *κ_T* > 0, and the convexity of *S* in its extensive arguments — are precisely the conditions that the minimum be locally stable. When these conditions fail locally but hold globally, the system can persist in a **metastable** state: supercooled water below 0 °C, supersaturated vapor, superheated liquid, or a diamond (thermodynamically unstable relative to graphite, yet kinetically persistent for geological timescales) (Level A phenomena; [D06-B26, B27]). Metastability is not an exception to thermodynamics but a statement about *timescales*: the equilibrium criteria of §7.1.1 are approached only as fast as the kinetics allow, and nucleation — the formation of a critical embryo of the stable phase — is an activated process governed by the competition between bulk free-energy gain and surface-energy cost (Level A classical nucleation theory, preview of §10.10 and the deeper treatment in D26/D39). This is the first place in Part 7 where equilibrium thermodynamics visibly hands off to kinetics: thermodynamics tells us *where* the system wants to go; kinetics tells us *when* it gets there.

## 7.2 Quasi-static processes: the elementary paths of state space

### 7.2.1 Quasi-static vs. irreversible processes

A **quasi-static process** is a sequence of equilibrium states: the system passes through states that are each internally equilibrated, connected by parameter changes slow compared to the system's relaxation times (§3.6, Level A). A process is **reversible** if it is quasi-static *and* free of dissipative effects — no friction, no unrestrained expansion, no heat transfer across a finite temperature difference. The hierarchy is strict: every reversible process is quasi-static, but a quasi-static process with friction is still irreversible — the entropy it generates, δ*S*_gen > 0, is the quantitative measure of the violation (§5.3).

The distinction is not pedantry. For a reversible path, δ*Q* = *T*d*S* exactly, so heat and entropy are interchangeable up to the factor *T*; for an irreversible path, δ*S* > δ*Q*/*T*, and the difference δ*S*_gen is the permanent entropy production that the second law forbids recovering. All efficiency bounds in §7.3–7.5 apply to *reversible* cycles; real devices are irreversible and always do worse. This is why the idealized cycles we analyze are simultaneously (i) unattainable bounds and (ii) the reference states against which real machines are measured.

### 7.2.2 The four elementary processes for an ideal gas

For a fixed amount *n* of ideal gas (γ = *C_p*/*C_V* constant), the four standard quasi-static processes have closed forms (§5.2, [D06-B25, B26]):

- **Isothermal** (*T* = const): *pV* = *nRT* = const. Work done *on* the gas: *W* = −∫*p* d*V* = −*nRT* ln(*V*₂/*V*₁) = *nRT* ln(*V*₁/*V*₂). Since Δ*U* = 0 for an ideal gas at constant *T*, *Q* = −*W*: heat in equals work out. Entropy change Δ*S* = *nR* ln(*V*₂/*V*₁).
- **Isobaric** (*p* = const): *W* = −*p*Δ*V* = −*nR*Δ*T*; heat *Q_p* = *nC_p*Δ*T* = Δ*H*; Δ*S* = *nC_p* ln(*T*₂/*T*₁).
- **Isochoric** (*V* = const): *W* = 0; *Q_V* = *nC_V*Δ*T* = Δ*U*; Δ*S* = *nC_V* ln(*T*₂/*T*₁).
- **Isentropic/reversible adiabatic** (*S* = const, *Q* = 0): the two adiabatic relations *T*₁*V*₁^{γ−1} = *T*₂*V*₂^{γ−1} and *p*₁*V*₁^γ = *p*₂*V*₂^γ; *W* = Δ*U* = *nC_V*(*T*₂ − *T*₁); Δ*S* = 0. Note the careful wording: an *adiabatic* process need not be isentropic — only a *reversible* adiabatic process is. An irreversible adiabatic compression generates entropy even though no heat flows (Level A; this is the standard exam trap and the origin of compressor losses in §7.5).

### 7.2.3 Polytropic processes: the general path

Any quasi-static ideal-gas path of the form *pV^n* = const is **polytropic** with index *n*. The four elementary processes are special cases: isobaric *n* = 0, isothermal *n* = 1, isentropic *n* = γ, isochoric *n* → ∞. For arbitrary *n* ≠ 1, the work and heat are

> *W* = (*p*₂*V*₂ − *p*₁*V*₁)/(1 − *n*) = *n*R*(*T*₂ − *T*₁)/(1 − *n*), [*n* = polytropic index, *n* ≠ 1],

> *Q* = Δ*U* − *W* = *nC_V*Δ*T* − *nR*Δ*T*/(1 − *n*) = *nC_n*Δ*T*,

where the effective molar heat capacity along the path is *C_n* = *C_V*(*γ* − *n*)/(1 − *n*). Check the limits: *n* = 0 gives *C_n* = *C_V*γ = *C_p* (isobaric ✓); *n* = γ gives *C_n* = 0 (adiabatic ✓); *n* → 1 gives |*C_n*| → ∞ (isothermal, infinite heat capacity for finite Δ*T* ✓). Polytropic processes model real compression/expansion where heat leaks partially compensate work input: a gas turbine compressor with cooling might run at *n* ≈ 1.3 rather than isentropic *n* = γ ≈ 1.4 (Level B engineering practice; [D06-B35, B38]). The polytropic index is thus the *phenomenological* parameter that absorbs deviations from ideality — an early example of the model-hierarchy strategy of §6.9.

### 7.2.4 Reversibility criteria and why real processes fail

A quasi-static process fails to be reversible whenever any of the following occur: friction or viscosity dissipates work into heat; heat crosses a finite Δ*T*; free expansion occurs against zero external pressure; or the process outruns internal relaxation (Level A). Each failure mode has a characteristic signature in state space: the system still moves, but the return path does not retrace the forward path on the *T*–*s* plane — the loop encloses an area equal to the entropy generated (Level A; cf. §4.8, cycles as closed paths). The practical content: on a *T*–*s* diagram, reversible processes are the *boundaries* of the accessible region, and irreversible processes are strictly interior — heat engines can approach but never touch the reversible bound.

### 7.2.5 Free expansion and the Joule experiment

The starkest irreversible process is **free expansion** (Joule expansion): a gas confined in one compartment of an insulated rigid vessel is allowed to expand into an evacuated second compartment by opening a stopcock. No work is done (*W* = 0, rigid walls), no heat flows (insulated), so Δ*U* = 0 — but the gas does not return to its initial state when the stopcock is closed, because there is no path back without doing work. For an *ideal* gas, *U* depends only on *T*, so Δ*U* = 0 implies Δ*T* = 0: the expansion is isothermal despite being adiabatic in the heat-transfer sense. The entropy, however, increases: Δ*S* = *nR* ln(*V*₂/*V*₁) > 0 — an irreversible adiabatic process that is *not* isentropic, the definitive proof that "adiabatic" does not imply "reversible" (Level A; [D06-B3, B25]).

Joule's actual experiment — gas forced through a porous plug (the Joule–Thomson expansion of §6.2.2) — sought the same effect with a pressure drop rather than a volume doubling, and found that real gases *do* change temperature because their *U* depends on *V* through intermolecular forces. The Joule–Thomson coefficient μ_JT = (∂*T*/∂*p*)_h is thus the thermodynamic signature of non-ideality: for an ideal gas μ_JT = 0 exactly, and its sign and magnitude for real gases encode the balance of attractive and repulsive intermolecular forces (Level A; this is the physical basis of gas liquefaction, §8.1, §8.7). The conceptual lesson is worth stating plainly: **irreversibility is not a failure of the first law but the second law made visible** — energy is conserved in free expansion, but entropy is not, and that asymmetry is the entire content of the arrow of time at the macroscopic level.

**Figure notes (archive program).** *Figure 7.1 — The four elementary processes for an ideal gas on the p–V plane.* Four curves from a common initial state (p₁, V₁): isotherm *pV* = const (hyperbola); isobar (horizontal); isochore (vertical); adiabat *pV*^γ = const (steeper than isotherm). Annotated with work = area under each curve and the adiabatic/ isothermal ordering (*pV*^γ falls faster than *pV* as *V* increases). *Figure 7.2 — Quasi-static vs. irreversible adiabatic compression on T–s.* Two paths from (*T*₁, *s*₁): reversible adiabat vertical (Δ*s* = 0) vs. real compression slanting right (Δ*s* > 0), illustrating that "adiabatic" does not imply "isentropic."

## 7.3 Heat engine phenomena: the Carnot bound and real-engine deviations

### 7.3.1 The engine as a cyclic heat-to-work converter

A **heat engine** is a cyclic device that absorbs heat *Q_h* from a hot reservoir at *T_h*, rejects heat *Q_c* to a cold reservoir at *T_c* < *T_h*, and delivers net work *W*_out to the surroundings over one cycle (Level A; definition per §3.8). Over a complete cycle the working fluid returns to its initial state, so Δ*U* = Δ*S*_system = 0; the first law reduces to *W*_out = *Q_h* − *Q_c*, and the second law — applied to the working fluid as an isolated composite of system + reservoirs — gives the entropy balance *Q_h/T_h* − *Q_c/T_c* ≤ 0, i.e., *Q_c/Q_h* ≥ *T_c/T_h*.

Combining: *W*_out = *Q_h* − *Q_c* ≤ *Q_h*(1 − *T_c/*T_h*), so the thermal efficiency η ≡ *W*_out/*Q_h* satisfies

> η ≤ 1 − *T_c*/*T_h*,

with equality **if and only if** the cycle is reversible (Level A; Kelvin's statement forbids η = 1, i.e., forbids *Q_c* = 0 — the Kelvin–Planck formulation of §5.3). The Carnot efficiency is therefore not merely a benchmark but a *theorem*: no cyclic device operating between two reservoirs can exceed it, and any engine claiming otherwise violates the second law (Level A; [D06-B1, B4, B5, B13]).

### 7.3.2 The Carnot cycle: four legs, two reservoirs

The Carnot cycle [D06-B1, B8] is the unique reversible cycle between two reservoirs; its four legs are the four elementary processes of §7.2 applied in sequence (Level A):

1. **Isothermal expansion at *T_h***: the working fluid absorbs *Q_h* = *T_h*Δ*S* while expanding; work is done on the surroundings.
2. **Isentropic expansion**: *T* falls from *T_h* to *T_c* with no heat transfer; work continues.
3. **Isothermal compression at *T_c***: the fluid rejects *Q_c* = *T_c*Δ*S* (same Δ*S* magnitude as step 1, since the two adiabats share entropy); work is done on the fluid.
4. **Isentropic compression** back to the initial state.

The entropy balance is exact: Δ*S*_cycle = *Q_h/T_h* − *Q_c/T_c* = 0 because the adiabatic legs contribute nothing and the isothermal legs must return entropy to its initial value — hence *Q_c/Q_h* = *T_c/T_h* identically, and η_Carnot = 1 − *T_c/T_h* follows. On the *p*–*V* plane the cycle is a closed loop whose enclosed area equals *W*_net; on the *T*–*s* plane it is a rectangle of width Δ*S* and height (*T_h* − *T_c*), with *Q_h* = *T_h*Δ*S* the top edge length and *W*_net = (*T_h* − *T_c*)Δ*S* the area — the *T*–*s* diagram makes the efficiency bound visually obvious: η = area/(top edge) = (*T_h* − *T_c*)/*T_h* (Level A).

### 7.3.3 Universality and the space of engines

Two consequences organize all of applied thermodynamics. First, **all reversible engines between the same two reservoirs have the same efficiency** — η_Carnot depends only on the reservoir temperatures, not on the working fluid or the cycle details. This is why Carnot's result survived the caloric theory's collapse: Carnot reasoned with heat as a conserved fluid, yet the conclusion η = 1 − *T_c/T_h* is independent of that error because it depends only on the second-law structure, which Clausius later formalized correctly (Level A history; [D06-B1, B48]). Second, **irreversibility only lowers efficiency**: for any real cycle, η = η_Carnot − *T*_0*s*_gen,*Q_h* where *s*_gen is the entropy generated per cycle and *T*_0 a reference temperature — every source of irreversibility (finite-Δ*T* heat transfer, friction, throttling) appears as an explicit entropy-production penalty (Level A consequence of §5.3, §6.6).

### 7.3.4 Real-engine deviations: finite-time and finite-capacity effects

The Carnot bound is approached only in the limit of infinitely slow operation with perfect heat exchange. Real engines deviate for four structural reasons (Level A enumeration):

- **Finite heat-transfer Δ*T***: heat must flow across a temperature difference to have finite rate, so the working fluid's hot-side temperature must exceed *T_h* and its cold-side must fall below *T_c* — the effective temperature ratio is worse than the reservoir ratio.
- **Finite-time operation**: power output is zero for the reversible limit (quasi-static = infinitely slow) and rises then falls with cycle speed; there is an optimal finite rate. The **Curzon–Ahlborn efficiency** η_CA = 1 − √(*T_c*/*T_h*) models endoreversible engines with linear heat-transfer laws and gives a finite-power optimum below Carnot (Level B as an endoreversible model; it is *not* a universal bound — real engines can and do exceed it under different assumptions; [D06-B27]).
- **Internal irreversibilities**: compression/expansion losses, combustion irreversibility, pressure drops in heat exchangers — each contributes *s*_gen terms.
- **Working-fluid constraints**: no real fluid is ideal over all four legs; phase change, dissociation, and material limits truncate the accessible cycle.

The engineering consequence is stark: a real engine's efficiency is a *fraction* of Carnot's, and the gap is dominated by heat-exchanger irreversibility — which is why modern power-plant design is largely an exercise in reducing *s*_gen (Level B; [D06-B35, B36]).

Two further refinements matter for research-level completeness. First, **finite reservoirs**: the Carnot formula assumes reservoirs of infinite heat capacity, so *T_h* and *T_c* stay constant. If the "hot reservoir" is a finite mass cooling as it gives up heat — a thermal storage tank, a battery of phase-change material, or the Earth's finite geothermal gradient — the reservoir temperature drifts during the cycle and the effective efficiency is the integral of (1 − *T_c*/*T_h*(*t*)) weighted by the heat released, always below the initial-temperature Carnot value (Level A). This is the thermodynamic origin of why thermal storage and geothermal systems have lower practical efficiencies than their nominal reservoir temperatures suggest.

Second, **the Curzon–Ahlborn result deserves its proper epistemic status.** η_CA = 1 − √(*T_c*/*T_h*) is derived under specific assumptions: endoreversibility (all irreversibility confined to the heat-transfer boundaries, working fluid internally reversible), Newtonian heat transfer (heat flux ∝ Δ*T*), and optimization over cycle *time* to maximize power rather than efficiency. Under those assumptions it is the correct finite-power bound; under different heat-transfer laws or optimization targets the answer changes — and at maximum *efficiency* (infinite time) one recovers Carnot. Curzon–Ahlborn is therefore a *model result* (Level B), not a universal bound: it describes a specific class of engines, not all engines. Its enduring value is pedagogical and conceptual — it demonstrates that the efficiency–power trade-off is a real, quantifiable thermodynamic phenomenon, not merely an engineering inconvenience, and it launched the modern field of finite-time thermodynamics (Level B; [D06-B27], boundary → D49/D50).

**Figure notes (archive program).** *Figure 7.3 — Carnot cycle on p–V and T–s planes.* Left panel: p–V loop with two isotherms (hyperbolas at *T_h*, *T_c*) connected by two adiabats (*pV*^γ = const, steeper); shaded area = *W*_net; *Q_h* and *Q_c* arrows. Right panel: T–s rectangle, top edge *Q_h*/*T_h* = bottom edge *Q_c*/*T_c*, area = work; efficiency read as (height)/(top edge). *Figure 7.4 — Real vs. reversible engine on T–s.* Carnot rectangle vs. a real cycle's rounded, skewed loop enclosing larger entropy-production area; arrow marking *s*_gen.

## 7.4 Refrigeration phenomena: heat pumps, the vapor-compression cycle, COP

### 7.4.1 The refrigerator as reversed engine

A **refrigerator** is a cyclic device that removes heat *Q_c* from a cold reservoir at *T_c* and delivers it, plus the work input *W*_in, to a hot reservoir at *T_h* (Level A). It is the Carnot cycle run in reverse: the same four legs, directions swapped. The coefficient of performance for cooling is

> COP_ref ≡ *Q_c*/*W*_in ≤ *T_c*/(*T_h* − *T_c*),

with equality iff reversible; and for **heating** (heat pump, where the useful output is *Q_h* = *Q_c* + *W*_in):

> COP_HP ≡ *Q_h*/*W*_in = COP_ref + 1 ≤ *T_h*/(*T_h* − *T_c*).

These bounds have striking consequences. As the temperature lift (*T_h* − *T_c*) shrinks, both COPs diverge — near-ambient heat pumping is thermodynamically cheap. As the lift grows, COP collapses; deep-cryogenic refrigeration (*T_c* → 0) demands enormous work input, which is the thermodynamic reason cryogenics is expensive (Level A; the divergence as *T_c* → 0 also connects to the third law's unattainability — §5.4). Note that COP is a *ratio of heats*, not an efficiency: COP > 1 is normal and does not violate energy conservation, because the "extra" energy is heat pumped from the cold reservoir, not created (Level A; common misconception flagged in §3.12).

### 7.4.2 The vapor-compression cycle

The dominant real refrigeration cycle (§7.5 machinery, [D06-B23, B35]) replaces the Carnot legs with engineering-realizable ones using a condensable vapor as working fluid:

1. **Compression**: refrigerant vapor is compressed adiabatically (~isentropically) from low to high pressure; *T* rises well above *T_h*.
2. **Condensation**: hot high-pressure vapor rejects heat *Q_h* at ~constant pressure, condensing to liquid at temperature ≈ *T_h* + Δ*T*_glide.
3. **Throttling expansion**: liquid passes through a valve; *h* constant (Joule–Thomson, §6.2.2), *p* and *T* drop sharply into the two-phase region — this leg is *inherently irreversible* (throttling generates entropy).
4. **Evaporation**: low-pressure liquid–vapor mixture absorbs *Q_c* at ~constant pressure, fully evaporating at temperature ≈ *T_c* − Δ*T*_glide.

The phase-change working fluid is the key engineering idea: latent heat makes heat transfer occur at nearly constant temperature, mimicking the isothermal Carnot legs without needing an infinite reservoir. The irreversibilities are (i) the throttle (a major *s*_gen source), (ii) finite Δ*T* in both heat exchangers, (iii) compressor losses. Typical vapor-compression COPs for air-conditioning and refrigeration are ~3–5 at moderate lifts (Level B representative range; [D06-B23, B35]). The refrigerant's properties — latent heat, boiling-point curve, environmental impact — are what the chemical-thermodynamics framework of §6.3 is for; modern refrigerants (R-134a, R-410A, natural refrigerants CO₂/R-744, hydrocarbons) are chosen by trade-offs documented in Part 9.

### 7.4.3 Absorption and other refrigeration modes

Where a compressor is undesirable, **absorption refrigeration** replaces mechanical work with heat input: a refrigerant–absorbent pair (historically NH₃–H₂O; modern LiBr–H₂O for air conditioning) is driven by a heat source at *T*_gen* > *T_h*, using the temperature-dependent solubility to pump heat downward (Level B; [D06-B23]). Electrocaloric and magnetocaloric refrigeration — solid-state cycles exploiting field-induced entropy changes — are active research frontiers previewed in §10.x and Part 9 (Level D; [D06-B53]).

### 7.4.4 Practical cycle improvements and refrigerant selection

Real vapor-compression systems improve on the basic four-leg cycle in ways that are thermodynamically motivated. **Subcooling** the liquid before the throttle (e.g., in a heat-exchanger or economizer) increases the refrigerant's enthalpy drop across the expansion valve, raising the fraction of the evaporator dedicated to useful heat absorption rather than desuperheating — a direct *s*_gen reduction (Level B; [D06-B23, B35]). **Superheating** the vapor leaving the evaporator protects the compressor from liquid slugging but trades COP for safety; the optimal superheat is a design compromise. **Intercooling** and **multi-stage compression** with flash-tank economizers reduce compressor work when the pressure ratio is high, as in low-temperature or CO₂ transcritical systems. **Refrigerant selection** is itself a chemical-thermodynamics problem (§6.3): the refrigerant must have a boiling point bracketed by *T_c* and *T_h*, high latent heat per unit volume for compact equipment, low compression work (γ near 1), chemical stability, and acceptable environmental impact — the modern driver being the transition away from high-GWP HFCs toward natural refrigerants (R-744/CO₂, hydrocarbons, ammonia) and HFO blends (Level B; [D06-B23, B47], policy context → Part 9).

### 7.4.5 Worked example — heat-pump COP bound and real gap

**Problem.** An air-source heat pump maintains a house at *T_h* = 303 K (30 °C) from outdoor air at *T_c* = 268 K (−5 °C). (a) Compute the maximum Carnot COPs for heating and cooling. (b) A real unit delivers COP_HP = 2.8 at this condition. What entropy generation rate accompanies 5 kW of heat delivery? (c) Check units and comment on the gap.

**Solution.**

(a) Δ*T* = *T_h* − *T_c* = 303 − 268 = 35 K. [K]
COP_HP^max = *T_h*/Δ*T* = 303/35 = **8.66** (dimensionless — a ratio of heats, both in kJ or kW, units cancel ✓).
COP_ref^max = COP_HP − 1 = 7.66.

(b) Real unit: *W*_in = *Q_h*/COP = 5 kW/2.8 = 1.79 kW. For the reversible benchmark at the same *Q_h*: *W*_in^rev = 5/8.66 = 0.577 kW. The extra work 1.79 − 0.58 = 1.21 kW is dissipated as entropy generation. For a reversible device delivering *Q_h* while operating between these reservoirs, entropy balance requires Ṡ_gen such that the entropy exported to the hot reservoir equals entropy extracted from cold plus generated: Ṡ_gen = *Q_c*(1/*T_c* − 1/*T_h*) with *Q_c* = *Q_h* − *W*_in = 5 − 1.79 = 3.21 kW. Then Ṡ_gen = 3.21 kW × (1/268 − 1/303) K⁻¹ = 3.21 × (0.003731 − 0.003300) = 3.21 × 4.31×10⁻⁴ = **1.38×10⁻³ kW/K = 1.38 W/K**. [Units: kW × K⁻¹ = kW/K; convert ×10³ → W/K ✓]

(c) The Carnot bound (8.66) exceeds the real COP (2.8) by a factor ~3 — typical for vapor-compression heat pumps at this lift (Level B; [D06-B23]). The gap is dominated by finite-Δ*T* heat exchange in evaporator/condenser, the throttling irreversibility, and compressor losses — the same *s*_gen decomposition as §7.3.4. The bound is thermodynamic; the gap is engineering.

**Figure notes (archive program).** *Figure 7.5 — Carnot refrigerator/heat pump on T–s.* Rectangle reversed vs. Figure 7.3: work input *W*_in = (*T_h* − *T_c*)Δ*S* enters from outside; *Q_c* extracted at bottom, *Q_h* = *Q_c* + *W*_in rejected at top; COP_ref = bottom-edge/area, COP_HP = top-edge/area. *Figure 7.6 — Vapor-compression cycle on T–s and p–h.* T–s shows two-phase dome with isobars; cycle: isentropic compression (vertical-ish up), isobaric condensation (horizontal at high *T*), throttling (vertical drop in *h*–*s* projection, marked irreversible), isobaric evaporation (horizontal at low *T*).

## 7.5 Power cycles: the named machines of applied thermodynamics

§7.3–7.4 established the bounds and the refrigeration analog. §7.5 surveys the *named cycles* — the idealized cycle models on which real power machinery is built — in order of thermodynamic sophistication. Each is analyzed first as a reversible air-standard cycle (Level A formulas), then noted for its real-world corrections (Level B engineering). The working fluids differ: Otto/Diesel/Brayton use air (or air–fuel mixture as "air"), Rankine uses steam/water, Stirling uses a fixed mass of any gas.

### 7.5.1 The Otto cycle: spark-ignition engine

The Otto cycle models the gasoline/petrol engine: two isentropic legs (compression, expansion) joined by two isochoric legs (combustion heat addition, exhaust heat rejection) (Level A; [D06-B23, B38]):

> η_Otto = 1 − *r*^{1−γ}, *r* = compression ratio *V*₁/*V*₂, γ ≈ 1.4 for air.

Derivation: the isochoric legs have *W* = 0, so all net work comes from the isentropic pair; for isentropic legs *T*₂/*T*₁ = *r*^{γ−1} and *T*₄/*T*₃ = *r*^{1−γ}; heat in *Q_in* = *nC_V*(*T*₃ − *T*₂), heat out *Q_out* = *nC_V*(*T*₄ − *T*₁); η = 1 − *Q_out*/*Q_in* = 1 − *r*^{1−γ} after substitution. The physics: higher compression ratio raises peak temperature and efficiency — until knock (premature autoignition of the fuel–air mixture) limits *r* in practice to ~10–12 for gasoline (Level B; the knock limit is a chemical-kinetics constraint, boundary → D39).

**Worked example (Otto cycle — unit check).** A small engine has compression ratio *r* = 10 and γ = 1.4 (air-standard idealization, Level B). η_Otto = 1 − 10^{1−1.4} = 1 − 10^{−0.4} = 1 − 0.3981 = **0.602**, i.e., 60.2%. [Check: exponent 1−γ = −0.4 dimensionless; 10^{−0.4} = 0.398 dimensionless; η dimensionless ✓.] Real spark-ignition engines achieve ~25–35% brake thermal efficiency at this compression ratio (Level B; [D06-B23]); the gap is the irreversibility inventory of §7.3.4 — heat transfer during compression/expansion, combustion irreversibility (burning is not isochoric-isentropic), exhaust blowdown loss, friction, and the finite combustion temperature. The air-standard value is the thermodynamic ceiling for *this* cycle shape; real engines additionally lose the exhaust stroke's residual energy.

### 7.5.2 The Diesel cycle: compression ignition

The Diesel cycle replaces isochoric heat addition with **isobaric** heat addition (fuel injected and burned at ~constant pressure during expansion) (Level A; [D06-B23, B38]):

> η_Diesel = 1 − (1/*r*^{γ−1}) · (*ρ*^γ − 1)/(*γ*(*ρ* − 1)),

where *ρ* = cutoff ratio *V*₃/*V*₂ > 1 is the volume expansion during combustion. The formula shows Diesel efficiency depends on *two* parameters: compression ratio *r* (can be much higher than Otto — 14–24, because compression heats air without a premixed charge to knock) and cutoff ratio *ρ* (higher *ρ* = longer combustion = lower efficiency). At equal compression ratio, η_Otto > η_Diesel; but Diesels win on *r* and on part-load efficiency because unthrottled air intake avoids pumping losses (Level B; [D06-B38]).

### 7.5.3 The Brayton cycle: gas turbine

The Brayton (Joule) cycle models the gas turbine: two isentropic legs (compression, expansion) joined by two isobaric legs (heat addition in combustor, heat rejection in exhaust) (Level A; [D06-B23, B36]):

> η_Brayton = 1 − (1/*r_p*)^{(γ−1)/γ}, *r_p* = pressure ratio *p*₂/*p*₁.

The physics differs from Otto in a key way: because heat addition is at constant pressure rather than constant volume, the peak cycle temperature is lower for the same compression work, but the machinery is continuous-flow (turbomachinery) rather than reciprocating — enabling high power density and the combined-cycle applications of §7.5.6. Pressure ratios of 20–40 are typical for modern aero-derivative and heavy-duty turbines (Level B; [D06-B35]). With **regeneration** (preheating compressor discharge with turbine exhaust), exhaust heat is recovered and efficiency rises substantially — the Stirling-like insight that exhaust heat is not necessarily waste (Level B).

### 7.5.4 The Rankine cycle: steam power

The Rankine cycle is the steam-turbine cycle of every fossil and nuclear power plant: boiler (isobaric heat addition with phase change), turbine (isentropic expansion of steam), condenser (isobaric heat rejection), pump (isentropic pressurization of water) (Level A; [D06-B21, B23, B35]). Its analysis is naturally on the *T*–*s* plane using steam-table properties (§6.4):

> η_Rankine = *W*_net/*Q_in* = [*h*₁ − *h*₂ − (*h*₄ − *h*₃)]/(*h*₁ − *h*₄),

with enthalpies from IAPWS-IF97 or steam tables (Level A methodology; [D06-B21, B45]). Two improvements dominate real plants: **superheating** (raising turbine inlet temperature above saturation, since materials limit *T*, superheat is the main lever) and **regeneration** (bleed steam to preheat feedwater). Modern subcritical plants reach ~35–38% thermal efficiency; supercritical plants with double reheat ~45% (Level B; [D06-B35]). The Rankine cycle demonstrates the power of *phase change*: the boiler's latent heat input occurs at nearly constant *T*, and the turbine's expansion crosses the two-phase dome — a cycle shape no gas cycle can replicate, which is why steam dominates large baseload power.

### 7.5.5 The Stirling cycle: the regenerative ideal

The Stirling cycle uses two isothermals (heat in at *T_h*, heat out at *T_c*) connected by two isochoric "regeneration" legs, with a fixed mass of gas and a displacer that shuttles gas between hot and cold spaces. With **perfect regeneration** — the heat dumped into the regenerator during cooling is fully recovered during reheating — the Stirling cycle achieves η = 1 − *T_c*/*T_h*, the Carnot bound (Level A ideal result; [D06-B23]). Real Stirling engines approach but never reach this because regenerator heat-exchange is imperfect (Level B; practical Stirling engines reach ~30–50% of Carnot). Stirling's significance is conceptual: it proves that a cycle with *two* isothermals and *perfect heat recovery* can approach Carnot — the same principle that makes Ericsson and regenerative Brayton cycles efficient, and that makes Stirling the thermodynamic ancestor of the modern regenerative gas turbine.

### 7.5.6 Combined cycles and cogeneration

**Combined-cycle** plants stack a Brayton topping cycle and a Rankine bottoming cycle: the gas turbine's exhaust (~600 °C) drives a steam generator for the bottoming steam cycle, raising total efficiency to ~60% LHV for modern CCGT plants (Level B; [D06-B35]). The thermodynamic reason is that the two cycles have *different* optimal temperature ranges — Brayton excels at high temperature, Rankine at phase-change heat transfer — and stacking recovers exhaust exergy that a single cycle would reject. **Cogeneration** (combined heat and power, CHP) similarly rejects "waste" heat as useful process heat, raising total fuel utilization to 80–90% (Level B; [D06-B36]). Both are applications of the exergy framework of §6.2.2: the "waste" is not destroyed energy but exergy rejected to the environment; second-law optimization is the art of recovering it.

### 7.5.7 Real-cycle corrections: why the air-standard numbers are ceilings

Every cycle formula above is an *air-standard* or *ideal* result — the reversible path through state space with a perfect working fluid. Real cycles deviate in ways that are systematically enumerable:

- **Otto/Diesel real effects**: heat transfer to cylinder walls during compression and expansion (the gas is never adiabatic), finite combustion time (combustion is not instantaneous isochoric/isobaric heat addition), blowdown loss at exhaust-valve opening (high-pressure gas escapes without doing work), intake/exhaust pressure drops (pumping loss), and friction. These reduce real brake efficiency to roughly half the air-standard value (Level B; [D06-B23, B38]). Modern mitigations — direct injection, turbocharging, variable valve timing, Miller/Atkinson cycles (over-expanded effective expansion ratios) — recover part of the gap.
- **Brayton real effects**: compressor and turbine efficiencies η_c, η_t < 1 (typically 85–92% for modern machines, Level B), pressure drops in combustor and heat exchangers, and cooling-air bleed that does work in the compressor but produces no thrust/power. Intercooling between compressor stages and reheat between turbine stages recover part of the loss; regeneration recovers exhaust heat. Aero-engine thermal efficiency ~40% (simple cycle) to ~60% (combined cycle) vs. the ideal air-standard ceiling (Level B; [D06-B35]).
- **Rankine real effects**: turbine and pump isentropic efficiencies (~90%), pressure drops in boiler/economizer/condenser, feedwater heating stages (a multi-stage regeneration scheme that approaches Carnot-like internal heat recovery), and material limits on superheat temperature. The gap between ideal Rankine and real plant efficiency is typically 10–15 percentage points (Level B; [D06-B21, B45]).
- **Stirling real effects**: imperfect regeneration (regenerator effectiveness ε < 1), seal leakage, mechanical friction in the displacer drive. Practical Stirling engines reach ~30–50% of the Carnot bound; the gap is dominated by regenerator ineffectiveness (Level B; [D06-B23]).

The pattern is universal: each cycle's real efficiency is its air-standard value minus an entropy-generation penalty, and the penalty is dominated by whichever irreversibility the cycle design can least avoid — heat transfer across finite Δ*T* for external-combustion cycles (Rankine, Stirling), combustion irreversibility for internal-combustion cycles (Otto, Diesel), and turbomachinery losses for Brayton. This is the concrete engineering content of §6.6's entropy-production formalism, and it is why the *second law* — not the first — is the binding constraint on every power cycle in existence.

**Figure notes (archive program).** *Figure 7.7 — Otto and Diesel cycles on p–V.* Two indicator diagrams: Otto with vertical isochoric heat legs; Diesel with isobaric combustion leg (horizontal at high *p*); compression ratios annotated (r_Otto ≈ 10, r_Diesel ≈ 18); shaded areas = net work. *Figure 7.8 — Brayton and Rankine cycles on T–s.* Brayton: two isobars + two isentropes, pressure ratio marked; Rankine: boiler isobar crossing two-phase dome, turbine isentrope into dome, pump isentrope; regeneration/bleed streams dashed. *Figure 7.9 — Stirling cycle on T–s.* Two isothermals + two isochorics with regenerator heat flows Q_reg shown as internal arrows.

## 7.6 Synthesis: the phenomenology of §7.1–7.5 as one structure

The five subsections are not a list but a hierarchy. §7.1 established *equilibrium criteria* — the conditions that define the endpoints of every process. §7.2 established *process paths* — the quasi-static idealizations against which real paths are measured. §7.3 established the *engine bound* — the Carnot ceiling that all heat engines approach but never reach. §7.4 established the *reversed bound* — the refrigerator/heat-pump COPs and the vapor-compression realization. §7.5 surveyed the *named cycles* — Otto, Diesel, Brayton, Rankine, Stirling — each a specific path through state space optimized for a particular working fluid and application, with combined-cycle and cogeneration as the second-law-driven compositions.

The unifying thread is the entropy ledger of §6.6: every real device in §§7.3–7.5 is an irreversible heat engine or refrigerator, and its performance gap from the reversible bound is *exactly* its entropy generation rate. This is why the same four irreversibility sources recur in every cycle analysis — finite Δ*T* heat transfer, friction/dissipation, throttling/free expansion, and finite-rate operation. The second half of Part 7 (§§7.6–7.10) will show that the same bookkeeping extends to phase transitions, chemical reactions, and even exotic states like negative temperature — because entropy production is the universal currency of irreversibility.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        06 — Thermodynamics
CURRENT DOCUMENT ID:   PHYS-D06
CURRENT PART:          Part 7a COMPLETE (§§7.1–7.5); Parts 1–6 COMPLETE
CURRENT CHAPTER:       Ch. 7 (first half)
COMPLETED SECTIONS:    Part 7a §§7.1–7.5: equilibrium phenomena (thermal/
                       mechanical/phase/chemical criteria, Gibbs extremum,
                       Le Chatelier as theorem, phase-rule counting); quasi-static
                       processes (reversible vs irreversible, 4 ideal-gas
                       processes, polytropic pV^n=const, T–s reversibility
                       criterion); heat engine phenomena (Carnot bound derivation,
                       4-leg cycle, T–s rectangle, universality, Curzon–Ahlborn
                       finite-time model, real-engine deviation inventory);
                       refrigeration phenomena (COP_ref ≤ Tc/(Th−Tc), COP_HP =
                       COP_ref+1, vapor-compression cycle, absorption/electro-
                       caloric/magnetocaloric, heat-pump worked example COP_HP^max
                       = 8.66 vs real 2.8, Ṡ_gen = 1.38 W/K for 5 kW delivery);
                       power cycles (Otto η=1−r^{1−γ}, Diesel cutoff-ratio
                       formula, Brayton η=1−r_p^{(γ−1)/γ}, Rankine T–s analysis,
                       Stirling perfect-regeneration Carnot limit, combined-cycle
                       ~60% LHV, CHP 80–90% fuel utilization, Otto worked
                       example η=0.602 air-standard vs ~25–35% real).
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7b §§7.6–7.10 (phase-transition phenomena, phase-
                       diagram phenomena, chemical phenomena, irreversible
                       phenomena, exotic phenomena); Part 8 §§8.1–8.8
                       (experimental foundations & measurement); Parts 9–15
                       (4 installments remain after this one: Inst-06 Part 7b+8;
                       Inst-07 Parts 9–10; Inst-08 Parts 11–12; Inst-09 Parts
                       13–15)
APPROXIMATE WORD COUNT: this installment 7,315 (wc -w, incl. markup);
                       cumulative ~31,339 of 75,000 (~42%)
SOURCES CONSULTED:     Carnot 1824 (B1); Clapeyron 1834 (B8); Clausius
                       1850–65 (B4–B6); Kelvin 1851 (B7); Gibbs 1873–78
                       (B11); Callen 1948/1985 (B22); Planck 1897 (B13);
                       Wagner & Pruß 2002 / IAPWS (B21, B45); NIST REFPROP
                       (B44); CODATA 2022 (B46); JANAF (B47); Fermi 1956
                       (B25); Kittel & Kroemer 1988 (B26); Kondepudi &
                       Prigogine 2014 (B27); De Groot & Mazur 1962 (B28);
                       Zemansky & Dittman 1997 (B23); Cengel & Boles (B38);
                       Moran & Shapiro (B35); Bejan 2006 (B36); Smith/Van Ness/
                       Abbott 2018 (B34); Truesdell 1980 (B48); boundary:
                       Allahverdyan et al. (B53), Horodecki & Oppenheim (B54)
EQUATIONS DOCUMENTED:  η_Carnot = 1 − Tc/Th; COP_ref ≤ Tc/(Th−Tc); COP_HP =
                       COP_ref + 1 ≤ Th/(Th−Tc); Q_h/T_h − Q_c/T_c ≤ 0;
                       polytropic W = nR(T₂−T₁)/(1−n); pV^n = const;
                       TV^{γ−1} = const; pV^γ = const; η_Otto = 1−r^{1−γ};
                       η_Diesel = 1 − (ρ^γ−1)/(r^{γ−1}γ(ρ−1)); η_Brayton =
                       1 − r_p^{−(γ−1)/γ}; η_Rankine = W_net/Q_in;
                       η_Stirling → 1−Tc/Th (perfect regeneration);
                       Ṡ_gen = Q_c(1/T_c − 1/T_h)
IMPORTANT CONCEPTS ESTABLISHED: four equilibrium criteria as independent
                       conditions; equilibrium as conditional/extremum
                       statement; quasi-static vs reversible hierarchy;
                       polytropic index as phenomenological deviation parameter;
                       Carnot bound as theorem not benchmark; T–s diagram as
                       natural cycle plane; entropy generation as universal
                       performance-gap currency; COP as heat ratio not
                       efficiency; vapor-compression cycle as engineering
                       Carnot analog; air-standard cycles as ceilings not
                       predictions; combined-cycle/CHP as exergy recovery;
                       Curzon–Ahlborn as endoreversible model (not universal
                       bound)
CROSS-REFERENCES CREATED: PHYS-D07 (kinetic-theory origin of γ, fluctuation
                       corrections); PHYS-D08 (turbomachinery fluid mechanics);
                       PHYS-D26 (superconducting/magnetocaloric refrigeration,
                       critical opalescence); PHYS-D34/D46 (black-hole
                       thermodynamics, exotic states); PHYS-D39 (combustion
                       kinetics, knock limit); PHYS-D41 (refrigeration/
                       liquefaction hardware); PHYS-D49/D50 (finite-time
                       thermodynamics, nonequilibrium steady states);
                       SUP-04 (steam tables, REFPROP)
UNRESOLVED RESEARCH QUESTIONS: none new; carried caveats — relativistic
                       temperature debate remains Level B unsettled;
                       nonlinear nonequilibrium thermodynamics beyond local
                       equilibrium still open (→ Part 12)
EXACT NEXT GENERATION TASK: Write PHYS-D06-Inst-06.md — Part 7b (Physical
                       Phenomena & Mechanisms, second half per TOC §§7.6–7.10):
                       phase-transition phenomena (first-order melting/boiling/
                       sublimation, second-order lambda transitions, critical
                       opalescence preview); phase-diagram phenomena (water
                       anomalies, CO₂ supercritical, helium II, binary mixtures,
                       azeotropes, eutectics); chemical phenomena (reaction
                       spontaneity, Le Chatelier shifts, colligative properties,
                       electrochemical cells); irreversible phenomena
                       (entropy generation in throttling, mixing, heat
                       transfer, reaction); exotic phenomena (negative absolute
                       temperature in spin systems — flag statistical-mechanical
                       origin → D07, black-hole thermodynamics preview → D34);
                       PLUS Part 8 Experimental Foundations & Measurement
                       (§§8.1–8.8: historical experiments, calorimetry,
                       thermometry/ITS-90, PVT measurement, phase-diagram
                       measurement, electrochemical measurement, low-temperature
                       techniques, IAPWS/NIST reference data). ~9,500 words
                       allocated; cite only BIBLIOGRAPHY.md [D06-Bnn].
```

**Figure notes (archive program):** Figures 7.1–7.9 as described in §§7.2–7.5 (elementary processes, T–s reversibility, Carnot p–V/T–s, real-vs-reversible engine, Carnot refrigerator/heat pump, vapor-compression T–s/p–h, Otto/Diesel p–V, Brayton/Rankine T–s, Stirling T–s). Companion worked-example table: Otto cycle η = 0.602 air-standard vs ~0.25–0.35 real; heat-pump COP_HP^max = 8.66 vs real 2.8 with Ṡ_gen = 1.38 W/K at 5 kW delivery.
