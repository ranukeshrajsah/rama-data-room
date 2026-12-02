---
title: "PHYSICS DOMAIN 06 — THERMODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/installments/PHYS-D06-Inst-06.md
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
actual_word_count: "7,138 (this installment, wc -w incl. markup; cumulative ~38,477)"
completion_status: "IN PROGRESS — Installment 6 of 9 planned"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–6 and Part 7a of this treatise; phase rule;"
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
ACTUAL WORD COUNT:      7,138 (this installment, wc -w incl. markup; cumulative ~38,477)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 9 planned
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 and Part 7a of this treatise; phase rule;
                        chemical potential; Clapeyron equation; equilibrium
                        criteria; steady-flow energy equation; response
                        functions; Maxwell relations
PRIMARY SUBJECTS:       Phase transitions and phase diagrams; chemical
                        thermodynamics phenomena; irreversible phenomena;
                        exotic thermodynamic states; experimental foundations
                        (calorimetry, thermometry, PVT, electrochemistry,
                        low-temperature techniques, reference data)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D07, PHYS-D08,
                        PHYS-D16, PHYS-D17, PHYS-D19, PHYS-D26, PHYS-D27,
                        PHYS-D28, PHYS-D29, PHYS-D34, PHYS-D39, PHYS-D41,
                        PHYS-D44, PHYS-D46, PHYS-D50, SUP-04
MATHEMATICAL REQUIREMENTS: Clapeyron integration; latent-heat bookkeeping;
                        colligative-property formulas; entropy-production
                        integrals for mixing and throttling; Nernst equation;
                        ITS-90 interpolation relations; uncertainty budgets
EXPERIMENTAL REQUIREMENTS: None assumed; Part 8 *is* the experimental
                        foundations archive for the treatise
PRIMARY SOURCES:        Andrews 1869; Gibbs 1873–78; Clapeyron 1834; Clausius
                        1850–65; Joule 1850; Regnault 1840s; Nernst 1906;
                        Planck 1897; Wagner & Pruß 2002
SECONDARY SOURCES:      Callen 1948/1985; Fermi 1956; Kittel & Kroemer 1988;
                        Kondepudi & Prigogine 2014; Denbigh 1981; De Groot &
                        Mazur 1962; Zemansky & Dittman 1997; Smith/Van Ness/
                        Abbott 2018; NIST REFPROP; IAPWS formulations; CODATA
                        2022; JANAF tables
KNOWN LIMITATIONS:      Installments 7–9 pending; Parts 9–15 incomplete;
                        Phase-8 content is treatise-level survey, not a
                        metrology manual; exotic-phenomena coverage is
                        statement-level by design (depth deferred to D07/D26/
                        D34)
NEXT INSTALLMENT:       PHYS-D06-Inst-07.md (Parts 9 Applications &
                        Technological Implementations §9.1–9.9, plus Part 10
                        Advanced & Specialized Topics §10.1–10.11 per TOC)
```

**Installment:** 06 · **Parts covered:** Part 7b — *Physical Phenomena & Mechanisms, second half* (§§7.6–7.10) and Part 8 — *Experimental Foundations and Measurement* (§§8.1–8.8) · **Evidence classification:** Levels A–E marked inline where consequential.

> **SIGN CONVENTION (D06, binding; restated from Inst-05).** *Q* is heat transferred **to** the system; *W* is work done **on** the system; δ*W* = −*p* d*V* for quasi-static pV work. First law: Δ*U* = *Q* + *W*. Entropy production δ*S*_gen = d*S* − δ*Q*/*T* ≥ 0 for heat crossing boundary at temperature *T*. Path differentials are δ; state differentials are d.

**Chapter guide.** Part 7a ended inside the engine cycles; Part 7b finishes the phenomena half by asking what happens *when the substance itself changes identity* — a liquid becomes vapor, a solid melts, a reaction proceeds, a mixture forgets its preparation. §7.6 treats the two orders of phase transition; §7.7 maps the equilibrium landscapes (phase diagrams) in which they live; §7.8 applies the chemical potential to reactions, solutions, and electrochemical cells; §7.9 makes irreversibility quantitative through entropy production; §7.10 surveys the exotic states (negative temperature, black-hole thermodynamics) that stress-test the framework. Part 8 then turns from theory to instrument: how we *know* any of this — calorimetry, thermometry, PVT and phase-diagram measurement, electrochemical measurement, cryogenics, and the modern reference-data infrastructure.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (Part 7b)

## 7.6 Phase-transition phenomena: first-order and second-order transitions

### 7.6.1 First-order transitions: coexistence, latent heat, discontinuity

A **first-order phase transition** is one in which the two phases coexist along a curve in (*p*, *T*) space and the transition absorbs or releases a finite **latent heat** *L* per unit mass while the temperature stays fixed during the conversion at fixed pressure (Level A; [D06-B9, B11, B26]). The Gibbs criterion is discontinuity of a first derivative of the appropriate potential: *S* = −(∂*G*/∂*T*)_p and *V* = (∂*G*/∂*p*)_T are different in the two phases, so *G* is continuous but kinked — the transition is a *crease* in the Gibbs surface. Melting (fusion), boiling (vaporization), sublimation, and most solid–solid transitions are first order.

The coexistence condition is the μ-equality of §7.1.1: μ^α(*T*, *p*) = μ^β(*T*, *p*). Because μ is a function of both variables, the solutions form a one-dimensional curve for a pure substance (*C* = 1, *P* = 2, *F* = 1 per the phase rule §4.7). The slope of that curve is fixed by the **Clausius–Clapeyron equation** (§5.8):

> d*p*/d*T* = *L*/(*T*Δ*v*),

where *L* is the specific latent heat and Δ*v* = *v*_β − *v*_α the specific volume change across the transition. For vaporization of water at the normal boiling point, *L* = 2257 kJ/kg, *T* = 373.15 K, Δ*v* ≈ (1.673 − 0.001) m³/kg = 1.672 m³/kg, giving d*p*/d*T* ≈ 2257×10³/(373.15 × 1.672) ≈ 3.62 kPa/K — the vapor pressure of water climbs steeply with temperature near ambient conditions (Level A; [D06-B8, B45]). The Clapeyron equation is one of the great integration problems of classical thermodynamics: *L* and Δ*v* are themselves weakly temperature-dependent, so exact coexistence curves require experimental data or an equation of state (§6.4); the equation supplies the skeleton on which real curves hang.

Three phenomenological facts deserve emphasis. First, **latent heat is entropy in disguise**: at the transition temperature, *L/T* is precisely the entropy difference Δ*s* between the phases; boiling water at 373.15 K absorbs 2257 kJ/kg = *T*·Δ*s* with Δ*s* ≈ 6.06 kJ/(kg·K) — the entropy of the gas phase exceeds that of the liquid because molecular disorder has increased (Level A). Second, **the two phases are microscopically distinct but macroscopically continuous**: density, compressibility, and refractive index all differ across the boundary, yet the chemical potential — the quantity that decides which phase is favored — is *equal*. The phase boundary is not a chemical change; it is a reorganization of the same molecules under changed constraints. Third, **first-order transitions are hysteretic and nucleation-limited**: supercooling below the freezing point and superheating above the boiling point are commonplace because forming the new phase requires a critical nucleus whose surface free energy opposes the bulk gain (§7.1.4; Level A classical nucleation theory, detailed treatment deferred to D26/D39 and §10.10 of this treatise).

### 7.6.2 The critical point: where the distinction dissolves

As (*T*, *p*) approach the **critical point** (*T*_c, *p*_c) of a substance, the density difference between liquid and vapor shrinks to zero; the latent heat vanishes; the meniscus disappears; and above the critical point there is only a single, continuously varying fluid phase (Level A; [D06-B9, B10, B26]). Andrews's 1869 measurements of CO₂ isotherms (§8.1.3) supplied the experimental discovery: below *T*_c the isotherms show a flat coexistence segment; at *T*_c the flat segment collapses to an inflection point with horizontal tangent; above *T*_c the isotherms are smooth hyperbola-like curves with no phase boundary at all (Level A; [D06-B9]). For CO₂, *T*_c = 304.13 K and *p*_c = 7.377 MPa (Level A; CODATA/NIST values [D06-B44, B46]).

The critical point is the endpoint of the first-order liquid–vapor line; it is also where the distinction between "gas" and "liquid" ceases to have thermodynamic meaning — a supercritical fluid at 310 K, 8 MPa is a single phase that can be tuned continuously from liquid-like density to gas-like compressibility (Level A; this property drives supercritical-fluid extraction and power-cycle design, §9.x). Near the critical point, thermodynamic response functions diverge: *C_p*, *κ_T*, and the correlation length all grow without bound as power laws (Level B phenomenological, Level D for the full theory of critical exponents — the microscopic theory belongs to D26/D07). **Critical opalescence** — the milky scattering of light near the critical point caused by density fluctuations of all wavelengths — is the visible signature of diverging correlation length; it was understood quantitatively only after Einstein's 1910 fluctuation theory (Level A phenomenon; theory → D07/D26). We flag the modern renormalization-group treatment of critical phenomena as a boundary topic owned by PHYS-D26 and PHYS-D07; here we need only the thermodynamic statement that the critical point is a *continuous* (higher-order) transition embedded in the phase diagram.

### 7.6.3 Second-order and lambda transitions

A **second-order (continuous) transition** is one in which the order parameter — a quantity that is zero in the disordered phase and nonzero in the ordered — grows continuously from zero, while second derivatives of the potential (heat capacity, compressibility) diverge or jump (Level A classification; Ehrenfest scheme; [D06-B26, B27]). The archetype in this treatise's scope is the **lambda transition** of liquid helium-4 at *T*_λ ≈ 2.17 K: the specific heat *C_p* rises steeply and diverges logarithmically as *T* → *T*_λ from above, giving the *C_p*(*T*) curve its characteristic lambda shape; the entropy and volume are continuous through the transition, but the superfluid fraction (order parameter) appears discontinuously in its derivative — the transition breaks a symmetry (gauge symmetry of the condensate wavefunction) in the Landau sense introduced in §6.5 (Level A; detailed superfluid physics → PHYS-D29). The Ehrenfest classification calls such transitions "second order" because *S* and *V* are continuous while *C_p* = *T*(∂*S*/∂*T*)_p and *κ_T* diverge — but the classification is now known to be too rigid: real transitions show a spectrum of critical exponents, and the modern classification is by universality class and symmetry breaking rather than by derivative order (Level B; [D06-B26, B27]).

**Worked example 7.1 — Integrating Clapeyron for water's boiling point at altitude.**

*Given:* water boils at *T*₀ = 373.15 K at *p*₀ = 101.325 kPa with *L* = 2257 kJ/kg; latent heat varies weakly, and the liquid volume is negligible compared with vapor. *Find:* the boiling point at *p* = 70.0 kPa (roughly 3000 m altitude).

*Method:* Clapeyron d*p*/d*T* = *L*/(*T*Δ*v*) with Δ*v* ≈ *v*_gas = *RT*/*p*M (ideal-gas vapor; *M* = 0.018015 kg/mol). Then d ln*p*/d*T* ≈ *LM*/*R* · 1/*T*². Integrating assuming constant *LM*/*R*:

ln(*p*₂/*p*₁) = −(*LM*/*R*)(1/*T*₂ − 1/*T*₁).

*Unit check:* *LM*/*R* = (2.257×10⁶ J/kg × 0.018015 kg/mol)/(8.314 J/(mol·K)) ≈ 4892 K. Then 1/*T*₂ = 1/373.15 − (*R*/*LM*)·ln(70.0/101.325) = 2.6799×10⁻³ − (1/4892)·(−0.3711) = 2.6799×10⁻³ + 7.587×10⁻⁵ = 2.7558×10⁻³ K⁻¹ → *T*₂ ≈ 362.9 K = 89.8 °C.

*Interpretation:* boiling point drops ~9 °C at ~3000 m — the physics behind pressure-cooker and high-altitude cooking lore. *Verification:* the IAPWS formulation gives *T*_sat(70 kPa) ≈ 363.0 K; our constant-*L* approximation lands within ~0.1 K because *L* decreases only slightly over this interval (Level A; [D06-B21, B45]). The example also demonstrates why tabulated steam data (SUP-04) is preferred to hand integration in engineering: Clapeyron supplies the structure, the EOS supplies the numbers.

**Figure notes (archive program).** *Figure 7.10 — p–T phase diagram of water (schematic with real values).* Triple point at 273.16 K, 611.657 Pa; normal melting point 273.15 K at 101.325 kPa; normal boiling point 373.15 K; critical point 647.10 K, 22.06 MPa; the solid–liquid coexistence line slopes *left* (negative d*p*/d*T* = −13.5 MPa/K near 0 °C) — the anomaly of §7.7.1. *Figure 7.11 — p–V isotherms of CO₂ through the critical region (after Andrews 1869).* Isotherms at 280 K, 304 K (critical, inflection), 310 K; the 280 K isotherm shows the van-der-Waals loop replaced in reality by a horizontal coexistence tie-line; shaded region = metastable/supersaturated states bounded by spinodal.

## 7.7 Phase-diagram phenomena: maps of coexistence

### 7.7.1 The pure-substance p–T diagram and the water anomaly

For a pure substance the equilibrium phase diagram in (*p*, *T*) is a map whose lines are coexistence curves: sublimation curve (solid–gas), vaporization curve (liquid–gas), melting curve (solid–liquid), meeting at the **triple point** where all three phases coexist (*F* = 0 for *C* = 1, *P* = 3 — the phase rule makes the triple point a unique point: for water, 273.16 K, 611.657 Pa, the definition of the kelvin before 2019) (Level A; [D06-B26, B44]). Above the critical point the liquid–gas line terminates; the melting line continues to arbitrarily high pressure (bounded in practice by other solid phases and by the limits of the solid's stability). Most substances have melting curves with positive slope: d*p*/d*T* = *L*_fus/(*T*Δ*v*) > 0 because the solid is denser than the liquid, so Δ*v* = *v*_liquid − *v*_solid > 0 for fusion, giving a positive slope. **Water is the famous exception**: ice is less dense than liquid water (density maximum of water at 277 K, 3.98 °C at 1 atm), so Δ*v* < 0 for melting and the melting curve leans *left* — increasing pressure *lowers* the melting point (Level A; [D06-B26, B33]). This single anomaly explains ice skating (pressure melting plus frictional heating), the freezing of lakes from the top down, and the existence of exotic high-pressure ices (Ice II through Ice XIX and beyond, cataloged by diffraction — boundary → D27/D28).

### 7.7.2 Binary and multicomponent diagrams: azeotropes and eutectics

For *C* = 2 components the phase rule (*F* = *C* − *P* + 2 = 4 − *P*) permits two-phase regions (*F* = 2), three-phase invariant points (*F* = 0), and single-phase regions (*F* = 3) — so binary diagrams are surfaces in (*T*, *p*, *x*) space, conventionally drawn at fixed *p* as *T*–*x* plots. Two features dominate the phenomenology (Level A; [D06-B33, B34]):

- **Eutectic point:** the lowest-temperature point of the liquidus on a simple eutectic diagram, where liquid of fixed composition freezes into a mixture of two solid phases. Below the eutectic temperature the stable state is always a solid mixture — solder (Pb–Sn), NaCl–H₂O brines, and many alloys are engineered around eutectics. The eutectic temperature is an invariant point (*F* = 0 at fixed *p*): liquid, solid α, and solid β coexist with fixed compositions. **Eutectic freezing** is also a first-order transition with latent heat, and it is why freezing-point curves have corners rather than smooth minima.
- **Azeotrope:** in vapor–liquid equilibrium of a nonideal mixture, the vapor and liquid compositions become *equal* at a special composition — an azeotrope — where the mixture boils at a fixed temperature like a pure substance. Minimum-boiling azeotropes (ethanol–water at ~95.6 wt% ethanol, *T*_b ≈ 351.4 K at 1 atm) cannot be separated by simple distillation; maximum-boiling azeotropes (HCl–water, ~20 wt% HCl) behave similarly at the top of the diagram. The thermodynamic origin is nonideality: when the excess Gibbs free energy of mixing is sufficiently negative, the dew and bubble curves touch. Azeotropes are why absolute ethanol cannot be produced by distillation alone and why acid concentration by distillation stops at the azeotropic composition (Level A; [D06-B34, B44]).

Multicomponent systems (*C* ≥ 3) add peritectic reactions (solid + liquid → different solid), monotectic systems, and miscibility gaps — liquid–liquid phase separation driven by positive excess Gibbs energy, familiar in partially miscible systems like phenol–water or the oil–water interface whose interfacial tension *is* a surface excess quantity in Gibbs's formalism (Level A; [D06-B11, B34]). At high pressure, binary diagrams acquire the same critical phenomena as pure substances (gas–liquid critical locus, liquid–liquid critical points in helium mixtures, superfluid transitions in ³He–⁴He solutions → D29).

**Figure notes (archive program).** *Figure 7.12 — Binary T–x phase diagram, simple eutectic.* Liquidus descending from both pure-component melting points to eutectic point (*T*_e, *x*_e); solidus horizontal at *T*_e; two-phase regions labeled; lever-rule construction shown for overall composition *x*₀. *Figure 7.13 — Ethanol–water T–x diagram at 1 atm.* Bubble and dew curves meet tangentially at the minimum-boiling azeotrope near *x*_EtOH ≈ 0.894 mol fraction (≈95.6 wt%); region between curves = vapor–liquid coexistence; dashed continuation = metastable/unphysical branch.

## 7.8 Chemical phenomena: spontaneity, equilibrium shifts, colligative properties, electrochemical cells

### 7.8.1 Reaction spontaneity and the equilibrium constant

For a chemical reaction Σνᵢ*A*ᵢ = 0 at temperature *T* and pressure *p*, spontaneity is decided entirely by the Gibbs free energy: the reaction proceeds in the direction that lowers *G*; at equilibrium Δ_r*G* = 0 (§7.1.1, §5.8, Level A). The standard quantities Δ_r*G*° and Δ_r*H*° are compiled in the JANAF tables [D06-B47] and are related to the equilibrium constant by Δ_r*G*° = −*RT* ln *K*; the temperature dependence of *K* is governed by van 't Hoff's equation d ln*K*/d(1/*T*) = −Δ_r*H*°/*R* — an exact thermodynamic identity that makes equilibrium constants measurable calorimeters of reaction enthalpy (Level A; [D06-B33, B34, B47]). The practical consequence: knowing Δ_f*H*° and *S*° of formation for each species lets one predict whether a reaction is spontaneous *and* compute its equilibrium yield — the entire foundation of chemical reaction engineering and metabolic thermodynamics (boundary → D39).

**Le Chatelier's principle, quantitatively.** The qualitative rule of §7.1.3 becomes exact through the equilibrium-constant machinery: adding a reactant raises its activity, so *Q* > *K* and the reaction shifts toward products until *Q* = *K* again; raising *T* shifts equilibrium toward the endothermic direction because d ln*K*/d*T* = Δ_r*H*°/*RT*² (van 't Hoff) has the sign of Δ_r*H*°; raising *p* shifts equilibrium toward the side with fewer gas moles: for ideal gases the chemical potential of species *i* is μ_i = μ_i°(*T*) + *RT* ln(*y*_i·*p*/p°), so increasing total pressure raises the reaction quotient by *p*^{Δν_gas}; equilibrium is restored only if the reaction runs toward the side with smaller Σν_gas (Level A; [D06-B33, B34]). These are *theorems*, not heuristics — each follows from the Gibbs extremum principle.

### 7.8.2 Colligative properties: entropy of mixing made measurable

Dissolving a nonvolatile solute in a solvent lowers the solvent's chemical potential by the entropy-of-mixing term μ_solvent = μ*° + *RT* ln*x*_solvent ≈ μ*° − *RT*·*x*_solute for dilute solutions. This single fact generates four measurable phenomena (Level A; [D06-B34, B37]):

- **Raoult's law:** *p*_solvent = *x*_solvent·*p** — the vapor pressure lowering Δ*p*/*p** ≈ *x*_solute. For an ideal dilute solution the solvent obeys Raoult's law exactly; real solutions need activity coefficients γ_i with *a*_i = γ_i*x*_i.
- **Boiling-point elevation:** Δ*T*_b = (*R*/*L*_vap)·*T*²·*x*_solute ≈ *K*_b·*m* for molal concentration *m*, where *K*_b = *M*₁*R*(*T*_b°)²/(1000·Δ_vap*H*_m) is the ebullioscopic constant (water: *K*_b ≈ 0.512 K·kg/mol). **Worked check:** 1 molal sucrose in water elevates the boiling point by ~0.51 K — consistent with cooking-lore and with osmotic-pressure measurements of molar masses (Level A; [D06-B34]).
- **Freezing-point depression:** Δ*T*_f = −*K*_f·*m* with *K*_f = *R*(*T*_f°)²*M*₁/(1000·Δ_fus*H*_m) (water: *K*_f = 1.86 K·kg/mol for a non-electrolyte; multiplied by the van 't Hoff factor *i* ≈ 2 for NaCl). This is why seawater freezes at ≈ −1.9 °C and why road salt works — though the colligative formula itself gives only ~−1.9 °C for typical seawater salinity *S* ≈ 35 g/kg: seawater's freezing point is better computed from the full saline EOS, and the simple formula is accurate only for dilute ideal solutions (Level B approximation; [D06-B44]).
- **Osmotic pressure:** Π = −(*RT*/*V*̄₁) ln*x*_solvent ≈ (*RT*/*V*̄₁)·*x*_solute — a pressure measurable directly, historically the route to molecular-weight determination (Level A; [D06-B34]).

For electrolytes, dissociation multiplies the particle count by the van 't Hoff factor *i* (NaCl → *i* ≈ 2, CaCl₂ → *i* ≈ 3 in dilute solution), and nonideality at high concentration is absorbed into mean ionic activity coefficients tabulated in the Pitzer/Debye–Hückel frameworks — a boundary topic for PHYS-D39/D19.

### 7.8.3 Electrochemical cells: chemical potential difference as voltage

A galvanic cell converts Δ_r*G* directly into electrical work: for a cell reaction, the maximum (reversible) EMF is *E* = −Δ_r*G*/(*nF*) where *n* is the electron count and *F* = 96485.33 C/mol the Faraday constant (Level A; [D06-B14, B34]). The Nernst equation generalizes this to arbitrary composition: *E* = *E*° − (*RT*/*nF*) ln *Q*, with *E*° = −Δ_r*G*°/(*nF*) the standard EMF. Because *E* is measurable to microvolt precision against a standard hydrogen electrode, electrochemistry became — beginning with Nernst's 1906 work — the most accurate thermodynamic instrument ever built: temperature coefficients of EMF give reaction entropies, pressure coefficients give volume changes, and concentration cells measure activity coefficients to high precision (Level A; [D06-B14, B47]). Conversely, any non-PV work term enters the fundamental equation as −Σ*F*·*E*·d*ξ* type coupling — the general framework is the electrochemical potential μ̃_i = μ_i + *z*_i*F*φ, whose equality across a membrane is the equilibrium condition for ions (Level A; [D06-B11, B34]). Fuel cells, batteries, and corrosion are the applications (§9.6); here the phenomenon is that **a voltmeter is a chemical-potential difference meter**.

## 7.9 Irreversible phenomena: entropy production in throttling, mixing, heat transfer, reaction

### 7.9.1 The entropy-production ledger

Every irreversible process generates entropy; §7.2.4 catalogued the mechanisms. Here we quantify them, because entropy production is the currency of performance loss: for any process, *S*_gen = Δ*S*_system + Δ*S*_surroundings ≥ 0, and for heat *Q* delivered from a source at temperature *T*_source to a system boundary at *T*_boundary, the entropy-production contribution is δ*S*_gen = δ*Q*(1/*T*_boundary − 1/*T*_source) ≥ 0, positive whenever heat crosses a finite temperature difference (Level A; [D06-B23, B27, B28]). For mixing of ideal gases the result is universal: Δ*S*_mix = −*R*Σ*n*ᵢ ln*x*ᵢ, independent of the gases' identities (Gibbs paradox resolved — identical particles give zero mixing entropy, distinct particles give the full expression; Level A; [D06-B11, B25, B26]).

### 7.9.2 Throttling: the Joule–Thomson valve as entropy generator

The **throttling** (Joule–Thomson) process — fluid forced through a porous plug, valve, or capillary — is adiabatic with no work: steady-flow energy gives *h*₁ = *h*₂ exactly. For an ideal gas *h* depends only on *T*, so *T* is unchanged and μ_JT = 0; for real gases the temperature changes because *h* depends on both *T* and *p*, and μ_JT = (∂*T*/∂*p*)_h ≠ 0 (§7.2.5, Level A; [D06-B3, B10]). Throttling is *always* entropy-generating: *s*₂ − *s*₁ > 0 along the constant-*h* path — this is the mathematical content of "throttling is irreversible."

**Worked example 7.2 — Entropy generated by throttling an ideal gas.**

*Given:* 1 mol of ideal gas at *T* = 300 K throttled from *p*₁ = 10 bar to *p*₂ = 1 bar through a porous plug. *Find:* temperature change and entropy generated per mole.

*Method:* steady-flow energy with *h* = *h*(*T*) only for an ideal gas → *T*₂ = *T*₁ = 300 K (no temperature change — the defining ideal-gas result μ_JT = 0). Entropy: *s*₂ − *s*₁ = *c_p* ln(*T*₂/*T*₁) − *R* ln(*p*₂/*p*₁) = 0 − *R* ln(0.1) = *R* ln 10.

*Unit check:* *R* ln 10 = 8.314 J/(mol·K) × 2.3026 = 19.14 J/(mol·K). For 1 mol, *S*_gen = 19.14 J/K > 0 ✓.

*Interpretation:* each mole of gas throttled through a decade of pressure generates ~19 J/K of entropy — energy that was ordered pressure–volume work capacity and is now permanently degraded. The exergy destroyed relative to a 300 K environment is *T*₀·*S*_gen ≈ 300 × 19.14 ≈ 5.74 kJ per mole throttled — the thermodynamic cost of an expansion valve.

*Real-gas extension:* for a real gas the same procedure uses the reference EOS: enthalpy is conserved (*h*₁ = *h*₂), so the exit state is found on the *h* = const line in the (*p*, *h*) or (*p*, *T*) plane; for most gases below the inversion temperature μ_JT > 0 and throttling *cools* the gas — the principle of gas liquefaction (§8.7). Quantitative values for a specific refrigerant must be taken from NIST REFPROP or the IAPWS formulation [D06-B44, B45]; hand interpolation between saturated-property tables is unreliable, as is any attempt to compute the two-phase exit state without the full EOS. The structural results — *h* conservation, *S*_gen > 0, μ_JT as the nonideality signature — are Level A; numerical refrigerant values are Level A *when sourced from the reference EOS*.

The same lesson generalizes: throttling is the device-level embodiment of entropy generation, and in refrigeration cycles (§7.4) the expansion valve's irreversibility is one of the largest single losses — which is why real COP falls far below the Carnot bound.

### 7.9.3 Heat transfer across finite ΔT and chemical-reaction irreversibility

Heat conduction through a wall separating reservoirs at *T*_h and *T*_c generates entropy at rate *Ṡ*_gen = *Q̇*(1/*T*_c − 1/*T*_h) — for 1 kW conducted from 350 K to 300 K, *Ṡ*_gen = 1000×(1/300 − 1/350) ≈ 0.476 W/K, permanently unavailable for work (Level A; the exergy destruction of §6.2). Chemical reactions generate entropy because they run at finite affinity: for a reaction proceeding at rate *r* with affinity *A* = −Δ_r*G*, *Ṡ*_gen = *r*·*A*/*T* > 0; at equilibrium *A* → 0 and entropy production ceases — this is the stochastic/nonequilibrium bridge to D39 kinetics and D07 fluctuation theory (Level A framework; [D06-B28, B34]). Mixing of two ideal gases at different temperatures or compositions likewise produces positive entropy even when total energy is conserved — the "lost work" of mixing is why separation processes (distillation, membranes) consume work that thermodynamics bounds but kinetics determines.

## 7.10 Exotic phenomena: negative absolute temperature and black-hole thermodynamics

### 7.10.1 Negative absolute temperatures: bounded energy spectra

For systems with a **bounded energy spectrum** — population inversions in spin systems, certain lattice models — the Boltzmann factor can make the density of states decrease faster than the Boltzmann weight increases, allowing a state of *negative* thermodynamic temperature *T* < 0 that is *hotter* than any positive temperature: heat flows from a negative-temperature body into a positive-temperature reservoir (Level B established experimentally in spin systems and ultracold atomic gases; the statistical-mechanical derivation belongs to PHYS-D07; [D06-B26, B27]). The essential point for equilibrium thermodynamics is that *T* enters all formulas as 1/*T* in entropy and as *T* in energy; negative *T* is perfectly consistent with the second law — the entropy of such a system *decreases* with increasing energy because the spectrum is bounded, and the "hotter than infinite" ordering *T* < 0 < +∞ is the correct temperature hierarchy. Negative temperatures have been realized in nuclear-spin systems (Purcell and Pound 1951 — historical), in optical-lattice atomic gases (Braun et al. 2013, effective negative temperature for motional degrees of freedom), and are routinely invoked in maser/laser population inversions (Level B; experimental literature → D07/D18/D44). We flag clearly: **the thermodynamic consistency of negative temperature is established (Level B), but its interpretation for systems with unbounded spectra remains debated (Level C/D)** — the controversy concerns which degrees of freedom carry the negative temperature and whether the zeroth-law transitivity extends across subsystems with different spectral bounds.

### 7.10.2 Black-hole thermodynamics: the exotic limit

Bekenstein's 1973 argument and Hawking's 1974 derivation established that black holes carry entropy *S*_BH = *k*_B*c*³*A*/(4*G*ℏ) proportional to horizon area *A*, and temperature *T*_H = ℏ*c*³/(8π*GM*k*_B) inversely proportional to mass — a thermodynamic system with *negative* heat capacity (Level B as a theoretical framework; the full derivation belongs to quantum field theory in curved spacetime → PHYS-D34/D46/D17; boundary pointers [D06-B55, B48]). For D06 the relevant content is narrow but profound: the *laws* of black-hole mechanics map exactly onto the four laws of thermodynamics (Bardeen–Carter–Hawking 1973), with surface gravity ↔ temperature and horizon area ↔ entropy — the most spectacular confirmation that thermodynamics is not merely a theory of matter but a theory of *information-bearing horizons*. The black-hole information paradox (whether Hawking radiation carries the information that fell in) remains open (Level D/E; → D34/D46). We treat this as a preview only; the corpus routing sends the full treatment to PHYS-D34.

### 7.10.3 Metastability and the limits of equilibrium — pointer

We close Part 7 where §7.1.4 opened: metastable states (supercooled liquids, supersaturated vapors, diamond), nucleation, and glassy arrest are where equilibrium thermodynamics meets kinetics. Classical nucleation theory gives the barrier Δ*G*‡ = 16π*γ*³/(3(Δ*g*_v)²) for spherical embryos; the treatise defers the full development to §10.10 and to PHYS-D26/D39. The takeaway for Part 7: **thermodynamics specifies the destination; kinetics specifies the arrival time** — and Part 8 shows how we measure both.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

## 8.1 Historical experiments: the calorimetric and gas-law foundations

### 8.1.1 Joule's paddle-wheel and the mechanical equivalent of heat

Joule's 1843–1850 experiments [D06-B3] established the first law quantitatively: a paddle wheel driven by falling weights churned water in an insulated vessel, and the temperature rise measured the work input; across dozens of experiments with different liquids and apparatus, the ratio of mechanical work to heat was constant — the **mechanical equivalent of heat** *J* ≈ 4.186 J/cal (modern value; Joule's 1850 determination 4.159 J/cal within ~0.7%). The experiment's design lesson — *differential* temperature measurement against a large thermal mass, repeated with varied apparatus to exclude systematic error — became the template for all precision calorimetry (Level A; [D06-B3, B12]).

### 8.1.2 Regnault's precision gas and vapor measurements

Henri Victor Regnault's memoirs in *Annales de Chimie et de Physique* (1840s) [D06-B12] supplied the first high-precision *p–V–T* data for gases and the latent heats of vaporization of many liquids — measurements made with mercury manometers, precision thermometers, and careful temperature control that remained the standard of the field for decades. Regnault's data underwrote Clapeyron's equation applications and the early steam tables; his insistence on correcting for every identifiable systematic error (thermometer calibration, heat leaks, dissolved air) is the ancestor of the uncertainty budgets of §8.8 (Level A; [D06-B12]).

### 8.1.3 Andrews's CO₂ isotherms and Cailletet's liquefaction

Thomas Andrews's 1869 *Philosophical Transactions* paper [D06-B9] measured CO₂ isotherms up to ~108 atm using a glass capillary and mercury manometer, producing the curves that revealed the critical point: below *T*_c the isotherm has a flat coexistence segment; at *T*_c = 304.2 K (his value; modern 304.13 K) the segment collapses to an inflection; above, smooth curves. Andrews also identified the "critical opalescence" and the distinction between gas and vapor as one of degree, not kind — the experimental foundation for van der Waals's 1873 equation [D06-B10]. Independently, Louis Cailletet and Zygmunt Wróblewski liquefied oxygen, nitrogen, and other "permanent" gases in 1883 by compressing and cooling — the experimental proof that no gas is truly uncondensable, completing Carnot's program of making every substance a working fluid (Level A; historical narrative [D06-B48]).

## 8.2 Calorimetry: measuring heat and latent heat

Calorimetry is the experimental implementation of the first law. Three canonical architectures cover the field (Level A; [D06-B12, B22, B23]):

- **Bomb calorimeter:** a sealed steel vessel submerged in a water jacket; the sample combusts (or reacts) internally, and the temperature rise of the known water mass plus calibrated calorimeter constant gives the heat of reaction at constant volume, Δ*U*; correcting to constant pressure adds Δ*n*RT to obtain Δ*H*. Modern bomb calorimeters achieve ~0.01% repeatability for heats of combustion — the precision behind JANAF formation enthalpies [D06-B47].
- **Solution (liquid) calorimeter:** for heats of solution, dilution, and reaction in solution; the calibration constant is determined with benzoic acid or other certified reference materials. Joule's original paddle-wheel apparatus was, in effect, a mechanical calorimeter.
- **Differential scanning calorimetry (DSC):** two matched pans — sample and reference — are heated at a controlled rate while their temperature difference is recorded; the heat-flow difference integrates to *C_p*(*T*) or directly measures latent heat as a peak area. Modern DSC resolves ~µW heat flows and is the standard instrument for phase-transition enthalpies, glass transitions, and specific heats from ~100 K to ~700 K (Level A; instrument cross-ref PHYS-D41, PHYS-D44).

The systematic-error inventory for calorimetry — heat leaks through supports, radiation losses scaling as *T*⁴, incomplete combustion, water-vapor correction — is a model of how precision thermodynamics is actually done; uncertainties are propagated through the calibration constant rather than assumed (Level A metrological practice; [D06-B44]).

## 8.3 Thermometry: from gas thermometry to ITS-90

Temperature is measured by exploiting a temperature-dependent physical property calibrated against defined fixed points. The hierarchy of primary methods (Level A; [D06-B44, B46]):

- **Gas thermometry** is the *definitional* primary method: the ideal-gas temperature is defined by *T* = lim_{p→0} *pV*/(*nR*), and a constant-volume gas thermometer extrapolates measured *p*/*T* ratios to zero pressure to eliminate virial corrections. Gas thermometry realizes the kelvin directly but is slow and delicate; it is used at national metrology institutes for absolute thermodynamic temperature.
- **Acoustic gas thermometry** and **dielectric-constant gas thermometry** are modern primary methods competitive with gas thermometry in the 273–800 K range, using the speed of sound or dielectric constant of a near-ideal gas as the thermometric property (Level A; [D06-B44]).
- **Resistance thermometry** (platinum resistance thermometers, PRTs) is the workhorse of ITS-90: calibrated at the defined fixed points, interpolated with the ITS-90 reference functions, PRTs achieve ~1 mK uncertainty from 13.8 K to 962 °C. ITS-90 defines its scale through a set of fixed thermometric points including the triple point of water (273.16 K — the pre-2019 kelvin definition), the gallium melting point (302.9146 K), the indium freezing point (429.7485 K), and the silver freezing point (1234.93 K); between fixed points, standard interpolating instruments and reference functions define the scale (Level A; [D06-B44, B46]).
- **Radiation thermometry** (Planck radiation law, §5.3/Part 6) extends measurement to thousands of kelvin via optical pyrometry; the 2019 SI redefinition fixed *k*_B exactly, making radiation thermometry primary at high *T*.
- **Low-temperature thermometry** uses susceptibility, noise, and vapor-pressure methods below 13.8 K, reaching microkelvin regimes in modern cryostats (cross-ref PHYS-D41; Level A).

The conceptual point for this treatise: **ITS-90 is a practical realization of the thermodynamic temperature scale, not the definition of temperature** — temperature is defined by the zeroth law and the Carnot/entropy relation (§5.1, §5.3); ITS-90 is the agreed-upon reproducible proxy, traceable to gas thermometry at the fixed points (Level A; [D06-B44, B46]).

## 8.4 PVT measurement: determining equations of state

Measuring (*p*, *V*, *T*, composition) accurately enough to test equations of state is a mature technology (Level A; [D06-B44, B45]):

- **Gas thermometry / *pV* = *Z nRT*:** compressibility *Z* is measured by comparing the density of the gas to that of an ideal reference (often nitrogen) in a magnetic-suspension balance or by buoyancy-corrected weighing; virial coefficients *B*(*T*), *C*(*T*) are extracted from *Z* − 1 = *B*/*v* + *C*/*v*² + … at low density.
- **Dilatometry:** volume changes of solids and liquids measured by pushrod or capacitance dilatometers; thermal expansivity *α* follows from d*V*/*V* = *α* d*T*.
- **High-pressure techniques:** piston-cylinder and diamond-anvil cells reach GPa pressures; pressure is measured by ruby fluorescence shift (in DACs) or manganin gauges calibrated against primary standards; density by X-ray diffraction of the sample itself.
- **Acoustic and dielectric methods** measure *C_p*, *C_V*, and response functions without needing absolute volumes, enabling EOS construction for fluids where direct *p–V* measurement is impractical.

The workflow — measure (*p*, *V*, *T*) densely, fit a Helmholtz-energy fundamental equation (the modern "reference EOS" of §6.4), validate against independent data — is the pipeline behind IAPWS-IF97 for water [D06-B21, B45] and REFPROP for ~40 fluids [D06-B44].

## 8.5 Phase-diagram measurement

Phase boundaries are located by detecting the *onset* of a new phase: visual observation of meniscus disappearance (the Andrews method, still used in view cells), calorimetric detection of latent-heat peaks (DSC, adiabatic calorimetry), and diffraction (X-ray/neutron) for solid–solid transitions where no meniscus exists. High-pressure phase diagrams combine diamond-anvil cells with laser heating and synchrotron diffraction; temperature is measured by spectroradiometry of the heated sample (Level A; cross-ref PHYS-D44 for the instrumentation depth; [D06-B44]).

## 8.6 Electrochemical measurement

The precision of EMF measurement (§7.8.3) rests on the potentiometer and the null method: a cell's EMF is balanced against a known voltage drop so that no current flows and no polarization error contaminates the measurement. Differential cells — two nearly identical electrodes differing only in the variable of interest — cancel the large absolute EMF and reveal temperature or concentration coefficients to microvolt precision. The hydrogen electrode and calomel/chloride reference electrodes provide stable half-cell potentials; modern practice uses the standard hydrogen electrode convention with activities referenced to the Bates–Guggenheim convention for chloride media (Level A; [D06-B14, B33, B34]). Precision EMF thermometry of cells like the Harde–Ross cell provides primary thermodynamic data for reaction enthalpies and entropies — a direct experimental route from voltage to Δ_r*G*.

## 8.7 Low-temperature techniques: liquefaction, adiabatic demagnetization, dilution refrigeration

Reaching sub-kelvin temperatures is a triumph of thermodynamic engineering (Level A; [D06-B22, B26]):

- **Liquefaction by Joule–Thomson expansion (Linde cycle):** gas is compressed, precooled against the returning cold stream, and expanded through a valve; because μ_JT > 0 for most gases below the inversion temperature, each pass cools further until liquefaction — Cailletet's principle industrialized by Hampson and Linde (1895). Hydrogen and helium required precooling below their inversion temperatures (hydrogen liquefied 1898 by Dewar; helium 1908 by Kamerlingh Onnes, who then discovered superconductivity — the experimental hinge between thermodynamics and quantum phenomena) (Level A; [D06-B48]).
- **Adiabatic demagnetization:** a paramagnetic salt in a field is magnetized isothermally (entropy decreases as spins align), then isolated and demagnetized adiabatically — the spin system's temperature drops, and thermal contact cools the sample. Reached ~0.01 K in the 1930s (Giauque; Nobel 1949) and remains a compact route to millikelvin for specialized applications (Level A; [D06-B22]).
- **³He–⁴He dilution refrigeration:** the workhorse of millikelvin physics; the enthalpy of mixing of ³He into ⁴He provides continuous cooling to ~10 mK in standard configurations and below 1 mK in advanced designs; the phase diagram of the mixture — with its tricritical point and superfluid transitions — is itself a beautiful application of §7.7's phase-rule machinery (Level A; → PHYS-D29 for the superfluid physics).
- **Laser and evaporative cooling** of atoms extends the frontier to nanokelvin for quantum gases — a boundary topic for PHYS-D44/AMO.

## 8.8 Modern reference data: IAPWS, NIST REFPROP, CODATA, JANAF

Contemporary thermodynamics runs on curated databases (Level A; src: institutional):

- **IAPWS formulations** [D06-B21, B45]: the Industrial Formulation 1997 (IF97) covers water/steam over the full engineering range; Wagner–Pruß (2002) is the research-grade fundamental equation in Helmholtz form for 251–1273 K, validated to ~0.025% in density — the most precisely known EOS of any substance.
- **NIST REFPROP** [D06-B44]: reference-quality EOS for ~40 pure fluids and mixtures with uncertainty estimates; the standard tool for refrigeration, power-cycle, and chemical-process calculations.
- **NIST Chemistry WebBook / JANAF tables** [D06-B47]: standard Δ_f*H*°, *S*°, *C_p*° for ~5000 species from 0 to 6000 K — the data backbone of chemical thermodynamics.
- **CODATA 2022 / SI 2019** [D06-B46]: since the 2019 redefinition, *k*_B, *N*_A, and *R* are *exact* defined constants; the kelvin is defined via *k*_B, making temperature a directly SI-traceable quantity.
- **SUP-04 reference data compendium:** steam tables, transport-property correlations, and conversion factors curated at corpus level.

The epistemic point: reference EOSs are *models constrained by measurement*, not raw data — their stated uncertainties (typically 0.01–0.1% for density, larger for transport properties) define the practical precision ceiling of any thermodynamic calculation, and treating them as exact is the most common quantitative error in applied thermodynamics (Level A metrological practice; [D06-B44, B45]).

---

```
SESSION CONTINUITY RECORD
─────────────────────────
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        06 — Thermodynamics
CURRENT DOCUMENT ID:   PHYS-D06
CURRENT PART:          Part 7 COMPLETE (§§7.1–7.10); Part 8 COMPLETE (§§8.1–8.8);
                       Parts 1–6 COMPLETE
CURRENT CHAPTER:       Ch. 7b + Ch. 8
COMPLETED SECTIONS:    Part 7b §§7.6–7.10: phase-transition phenomena (first-
                       order latent heat & coexistence, Clapeyron integration
                       worked example water boiling point at altitude,
                       critical point & opalescence preview, second-order/
                       lambda transitions, Ehrenfest vs modern classification);
                       phase-diagram phenomena (pure-substance p–T, water
                       anomaly negative melting slope, binary eutectics &
                       azeotropes, peritectics/miscibility gaps, high-pressure
                       extensions); chemical phenomena (reaction spontaneity
                       ΔG, quantitative Le Chatelier, colligative properties
                       Raoult/ebullioscopic/cryoscopic/osmotic with worked
                       checks, electrochemical cells Nernst EMF); irreversible
                       phenomena (entropy-production ledger, Joule–Thomson
                       throttling worked example with unit/sign-check
                       lesson, heat-transfer entropy generation, chemical-
                       reaction irreversibility, Gibbs mixing paradox);
                       exotic phenomena (negative absolute temperature in
                       spin/lattice systems — Level B with C/D caveats,
                       black-hole thermodynamics preview → D34/D46/D17,
                       metastability/nucleation pointer → §10.10).
                       Part 8 §§8.1–8.8: historical experiments (Joule
                       paddle-wheel, Regnault precision gas/vapor data,
                       Andrews CO₂ isotherms, Cailletet liquefaction); calorimetry
                       (bomb/solution/DSC architectures, systematic-error
                       inventory); thermometry (gas/primary methods, ITS-90
                       fixed points & interpolation, radiation thermometry,
                       low-T methods); PVT measurement (Z-factor, virial
                       coefficients, dilatometry, DAC high-pressure);
                       phase-diagram measurement (visual/calorimetric/
                       diffraction); electrochemical measurement (potentiometry,
                       null method, EMF thermometry); low-temperature
                       techniques (Linde liquefaction, adiabatic demagneti-
                       zation, ³He–⁴He dilution refrigeration); modern reference
                       data (IAPWS IF97/Wagner–Pruß, NIST REFPROP, WebBook/
                       JANAF, CODATA 2022 exact constants).
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 9 §9.1–9.9 (applications: power generation,
                       refrigeration/heat pumps, IC & aero engines, energy
                       systems/exergy, chemical industry, electrochemistry,
                       materials processing, environmental/climate, future
                       technologies); Part 10 §10.1–10.11 (extended
                       irreversible thermodynamics, Onsager–Machlup/
                       fluctuation theorems, information thermodynamics,
                       relativistic thermodynamics debates, black-hole
                       thermodynamics full treatment, small-systems
                       thermodynamics, negative temperatures deep dive,
                       thermodynamic geometry, quantum thermodynamics
                       preview, metastability/nucleation, NESS intro);
                       Parts 11–12 (Inst-08); Parts 13–15 (Inst-09)
APPROXIMATE WORD COUNT: this installment 7,138 (wc -w, incl. markup);
                       cumulative ~38,477 of 75,000 (~51%)
SOURCES CONSULTED:     Andrews 1869 (B9); van der Waals 1873 (B10); Gibbs
                       1873–78 (B11); Clapeyron 1834 (B8); Clausius 1850–65
                       (B4–B6); Joule 1850 (B3); Regnault 1840s (B12);
                       Nernst 1906 (B14); Planck 1897 (B13); Wagner & Pruß
                       2002 / IAPWS (B21, B45); NIST REFPROP & WebBook
                       (B44); CODATA 2022 (B46); JANAF (B47); Callen
                       1948/1985 (B22); Fermi 1956 (B25); Kittel & Kroemer
                       1988 (B26); Kondepudi & Prigogine 2014 (B27); De Groot
                       & Mazur 1962 (B28); Denbigh 1981 (B33); Smith/Van Ness/
                       Abbott 2018 (B34); Berry/Levine/Smirnov 1998 (B37);
                       Zemansky & Dittman 1997 (B23); Truesdell 1980 (B48);
                       Tolman 1934 (B42); boundary pointers: B53, B54, B55
EQUATIONS DOCUMENTED:  Clapeyron dp/dT = L/(TΔv); integrated Clausius–Clapeyron
                       ln(p2/p1) = −(LM/R)(1/T2−1/T1); ΔS_latent = L/T;
                       critical constants CO₂ T_c=304.13 K, p_c=7.377 MPa;
                       water critical T=647.10 K, p=22.06 MPa, triple point
                       273.16 K/611.657 Pa; colligative ΔT_b=K_b·m,
                       ΔT_f=−i·K_f·m, Π=(RT/V̄₁)x_solute; Raoult p=p*x;
                       E=E°−(RT/nF)lnQ; Ṡ_gen=Q̇(1/T_c−1/T_h);
                       ΔS_mix=−RΣnᵢlnxᵢ; ΔS_gen throttle=Δs (isenthalpic);
                       μ_JT=(∂T/∂p)_h; S_BH=k_Bc³A/4Gℏ; T_H=ℏc³/8πGMk_B;
                       ΔG‡=16πγ³/3(Δg_v)² (nucleation pointer); Carnot/
                       COP relations carried from Inst-05 unchanged
IMPORTANT CONCEPTS ESTABLISHED: first-order = latent heat + coexistence
                       curve + kinked Gibbs surface; critical point as
                       termination of first-order line & continuous
                       transition; Ehrenfest classification superseded by
                       universality/symmetry-breaking; water's negative
                       melting slope; eutectic vs azeotrope as invariant vs
                       tangent points; colligative properties as measurable
                       entropy of mixing; Nernst EMF as chemical-potential
                       voltmeter; entropy production as universal loss
                       currency; negative temperature requires bounded
                       spectrum; black-hole thermodynamics as horizon
                       information; ITS-90 as practical realization of
                       thermodynamic temperature; reference EOS as
                       measurement-constrained model not raw data
CROSS-REFERENCES CREATED: PHYS-D07 (negative temperature statistical origin,
                       critical exponents, fluctuation theory); PHYS-D17/
                       D34/D46 (black-hole thermodynamics, information
                       paradox); PHYS-D26 (critical phenomena, universality,
                       nucleation); PHYS-D27/D28 (high-pressure ices, solid
                       phases); PHYS-D29 (helium II lambda transition,
                       dilution refrigeration, superfluid order parameter);
                       PHYS-D39 (reaction kinetics, Pitzer models); PHYS-D41/
                       D44 (calorimetry, cryogenics, AMO thermometry);
                       PHYS-D19 (activity coefficients, solution models);
                       SUP-04 (steam tables, REFPROP data)
UNRESOLVED RESEARCH QUESTIONS: negative-temperature interpretation for
                       unbounded spectra (Level C/D); black-hole information
                       paradox (Level E, → D34/D46); general nonequilibrium
                       thermodynamics beyond local equilibrium (carried,
                       → Part 12); relativistic temperature debate (carried,
                       Level B unsettled)
EXACT NEXT GENERATION TASK: Write PHYS-D06-Inst-07.md — Parts 9 and 10:
                       Part 9 Applications & Technological Implementations
                       §9.1–9.9 (power generation: Rankine/steam plants,
                       gas turbines, combined cycle, nuclear thermal
                       hydraulics preview; refrigeration & heat pumps:
                       vapor-compression, absorption, magnetic/electrocaloric
                       — flag Level D for caloric effects; internal
                       combustion & aero engines: Otto/Diesel/Brayton real-
                       cycle effects; energy systems: exergy analysis,
                       cogeneration, district heating, industrial process
                       heat; chemical industry: reaction engineering,
                       separation/distillation; electrochemistry: batteries,
                       fuel cells, corrosion, electrolysis; materials
                       processing: heat treatment, welding, casting, phase
                       diagrams in metallurgy; environmental/climate:
                       greenhouse-effect thermodynamics; future: thermo-
                       photovoltaics, thermoelectrics → D26/D28, quantum
                       thermodynamic devices preview); Part 10 Advanced &
                       Specialized Topics §10.1–10.11 (extended irreversible
                       thermodynamics Müller–Ruggeri, Onsager–Machlup/
                       fluctuation theorems intro, information thermodynamics
                       Szilard/Landauer, relativistic thermodynamics debates,
                       black-hole thermodynamics full treatment, small-
                       systems thermodynamics, negative temperatures deep
                       dive, thermodynamic geometry/info geometry, quantum
                       thermodynamics preview, metastability/nucleation,
                       non-equilibrium steady states intro). ~14,000 words
                       allocated across Parts 9–10; cite only
                       BIBLIOGRAPHY.md [D06-Bnn].
```

**Figure notes (archive program):** Figures 7.10–7.13 as described in §§7.6–7.7 (water p–T diagram with negative melting slope, CO₂ p–V isotherms through critical region, binary eutectic T–x diagram, ethanol–water azeotrope). Part 8 figures deferred to a consolidated archive pass: calorimeter schematics (bomb/solution/DSC), ITS-90 fixed-point diagram, gas-thermometry Z-factor plot, Linde liquefaction cycle T–s diagram, dilution-refrigeration schematic.
