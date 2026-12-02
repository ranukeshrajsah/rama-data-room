---
title: "PHYSICS DOMAIN 06 — THERMODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/installments/PHYS-D06-Inst-07.md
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
actual_word_count: "7,023 (this installment, wc -w incl. markup; cumulative ~45,500)"
completion_status: "IN PROGRESS — Installment 7 of 9 planned"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–8 of this treatise; all four potentials;"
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
ACTUAL WORD COUNT:      7,023 (this installment, wc -w incl. markup; cumulative ~45,500)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 9 planned
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–8 of this treatise; all four potentials;
                        Legendre transforms; phase rule; Clausius–Clapeyron;
                        steady-flow energy equation; entropy production;
                        exergy/availability concepts; Onsager linear response;
                        Nernst equation; chemical potential
PRIMARY SUBJECTS:       Thermodynamic applications and engineering
                        implementations (power generation, refrigeration,
                        engines, energy systems, chemical industry,
                        electrochemistry, materials processing, climate);
                        advanced topics (extended irreversible thermodynamics,
                        fluctuation theorems, information thermodynamics,
                        relativistic thermodynamics, black-hole thermodynamics,
                        small-systems thermodynamics)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D07, PHYS-D08,
                        PHYS-D09, PHYS-D16, PHYS-D17, PHYS-D19, PHYS-D20,
                        PHYS-D24, PHYS-D26, PHYS-D27, PHYS-D28, PHYS-D29,
                        PHYS-D34, PHYS-D39, PHYS-D41, PHYS-D46, PHYS-D49,
                        PHYS-D50, SUP-04
MATHEMATICAL REQUIREMENTS: Exergy/availability algebra; Carnot/Rankine/
                        Brayton efficiency bookkeeping; entropy-generation
                        minimization; Szilard-engine information bookkeeping;
                        fluctuation-theorem integral relations; Tolman–
                        Ehrenfest temperature scaling
EXPERIMENTAL REQUIREMENTS: None assumed; discussion of demonstrated vs
                        proposed technology is methodological
PRIMARY SOURCES:        Gibbs 1873–78; Planck 1897; Szilard 1929; Onsager
                        1931; Landauer 1961; Tolman 1934; Bekenstein 1973
SECONDARY SOURCES:      Callen 1948/1985; Fermi 1956; Kittel & Kroemer
                        1988; Kondepudi & Prigogine 2014; De Groot & Mazur
                        1962; Müller & Ruggeri 1998; Smith/Van Ness/Abbott
                        2018; Bejan 2006; Zemansky & Dittman 1997; Haase
                        1969; Pippard 1957; Denbigh 1981; Berry/Levine/
                        Smirnov 1998; NIST/JANAF/CODATA
KNOWN LIMITATIONS:      Installment 8 (Part 10 §10.6–10.11) pending in
                        progress; Parts 11–15 incomplete; application
                        coverage is thermodynamic-principle level, not
                        engineering-design detail (power-plant design
                        belongs to applied-physics domain PHYS-D43)
NEXT INSTALLMENT:       PHYS-D06-Inst-08.md (Part 10 §10.6–10.11:
                        small-systems/stochastic thermodynamics, negative
                        temperatures deep dive, thermodynamic/information
                        geometry, quantum thermodynamics preview,
                        metastability/nucleation, non-equilibrium steady
                        states; then Parts 11–12)
```

**Installment:** 07 · **Parts covered:** Part 9 — *Applications and Technological Implementations* (§§9.1–9.9, complete) and Part 10 — *Advanced and Specialized Topics* (§§10.1–10.5; §10.6–10.11 deferred to Inst-08) · **Evidence classification:** Levels A–E marked inline where consequential.

> **SIGN CONVENTION (D06, binding; restated from Inst-06).** *Q* is heat transferred **to** the system; *W* is work done **on** the system; δ*W* = −*p* d*V* for quasi-static pV work. First law: Δ*U* = *Q* + *W*. Entropy production δ*S*_gen = d*S* − δ*Q*/*T* ≥ 0 for heat crossing boundary at temperature *T*. Path differentials are δ; state differentials are d. Efficiency is positive work output divided by heat input from the hot reservoir; COP is desired heat effect divided by work input.

**Chapter guide.** Parts 1–8 built the formal machinery: laws, potentials, phase equilibrium, cycles, and the experimental foundations that supply the numbers. Part 9 asks what that machinery *buys* — where the Carnot bound, the second law, and chemical potential show up as megawatts, refrigeration coefficients of performance, battery voltages, and climate energy budgets. §9.1–9.3 treat the canonical energy-conversion chains (steam, gas turbine, internal combustion); §9.4 treats the optimization currency — exergy; §9.5–9.6 treat separation and electrochemical industry; §9.7 treats materials processing; §9.8 treats the planetary-scale application, the greenhouse effect; §9.9 surveys emerging technologies. Part 10 then probes the frontier where the classical framework strains: extended irreversible thermodynamics (§10.1), fluctuation theorems (§10.2), information thermodynamics (§10.3), relativistic thermodynamics (§10.4), and black-hole thermodynamics (§10.5). The Carried Flags from Inst-06 apply: Curzon–Ahlborn efficiency remains **Level B** (endoreversible model, not universal bound); negative absolute temperature and caloric-effect claims remain **Level C/D** where noted.

---

# PART 9 — APPLICATIONS AND TECHNOLOGICAL IMPLEMENTATIONS

## 9.1 Power generation: Rankine cycles, steam plants, combined cycle, nuclear thermal hydraulics

### 9.1.1 The Rankine cycle as the backbone of fossil and nuclear power

The **Rankine cycle** — the vapor power cycle of §7.5 — is the thermodynamic skeleton of essentially all large-scale thermal electricity generation: coal, gas, oil, nuclear, biomass, and solar-thermal plants all boil a working fluid, expand it through a turbine, condense it, and pump it back (Level A; [D06-B23, B38]). Its ideal four-stroke sequence maps onto the real plant: (1) feedwater pump raises pressure isentropically-ish from condenser pressure (~5–15 kPa absolute) to boiler pressure (typically 8–30 MPa supercritical in modern units); (2) boiler adds heat *Q*_in at high pressure, mostly as latent heat near saturation plus superheat; (3) turbine expands steam to condenser pressure, producing shaft work; (4) condenser rejects *Q*_out to cooling water or air, completing the cycle (Level A; standard engineering treatment [D06-B23, B35, B38]).

The practical efficiency question is entirely a thermodynamics question once the EOS is fixed. For an ideal Rankine cycle on water between boiler conditions ~16 MPa, 810 K (superheated) and condenser 7 kPa, the Carnot ceiling between effective temperatures ~800 K and ~310 K is ~61%, but real Rankine plants achieve **thermal efficiencies of roughly 33–45%** (Level A; [D06-B38, B45]) because of irreversibilities the Carnot cycle ignores: turbine isentropic efficiency ~90%, pump work is small but real, boiler heat addition at finite Δ*T* generates entropy, and condenser rejection is at ambient temperature. The design trade is the classic exergy trade (§9.4): raising boiler pressure and temperature raises efficiency but demands more expensive alloys and raises superheater corrosion; the supercritical transition (~22.06 MPa, 647.10 K — the critical point of water §7.6.2) eliminates the latent-heat plateau and lets heat be added over a wider temperature range, which is why modern ultra-supercritical plants operate at ~25–30 MPa, ~870–900 K (Level A; [D06-B21, B45]).

The role of the water EOS here is inseparable from the cycle analysis: feed pump specific work *w*_pump ≈ *v*·Δ*p* requires the compressed-liquid specific volume (~0.001 m³/kg, nearly incompressible — Level A); turbine work requires *h*₁ − *h*₂s with the isentropic endpoint found by inverting the IAPWS formulation [D06-B21, B45]; condenser duty is *h*₂ − *h*₃. Steam tables (SUP-04) exist because hand integration of Clapeyron is insufficient (§7.6 worked example). We emphasize the structural point: **power-plant efficiency is a Legendre-transform problem** — the useful output is *G*-like availability, not raw heat content, which is why "enthalpy" alone never determines plant performance (Level A; [D06-B22, B36]).

### 9.1.2 Gas turbines and the Brayton cycle

The **Brayton cycle** (jet/industrial gas turbine: isentropic compression, constant-pressure heat addition, isentropic expansion, constant-pressure rejection) achieves ~30–42% simple-cycle efficiency for modern units and is the dominant cycle for aviation and peaking power (Level A; [D06-B23, B38]). The pressure ratio *r*_p is the key design variable: η_ideal = 1 − *r*_p^{−(γ−1)/γ} rises with *r*_p, but compressor discharge temperature *T*₂ = *T*₁·*r*_p^{(γ−1)/γ} also rises, and when *T*₂ approaches turbine-inlet temperature the net work vanishes — the cycle "chokes" thermodynamically. Real gas turbines mitigate this with **regeneration** (preheating compressed air with exhaust), **intercooling** (splitting compression), and **reheat** (two turbine stages with reheating) — each a Legendre-style trade between component irreversibility and temperature matching (Level A; [D06-B23]).

### 9.1.3 Combined cycle and nuclear thermal hydraulics

**Combined-cycle gas turbine (CCGT)** plants pair a Brayton topping cycle (~35–40%) with a bottoming Rankine cycle recovering exhaust heat (~30–35% additional), reaching **net efficiencies of 60–64%** (Level A; [D06-B23, B38]). The thermodynamic lesson is exergy cascading: the gas turbine rejects heat at ~850–900 K where its exergy content is still high, and the steam bottoming cycle extracts it far more efficiently than a standalone plant could — total system entropy generation is lower than either cycle alone. **Cogeneration (CHP)** similarly extracts process steam or hot water at 350–400 K where its exergy is lower but the avoided separate boiler makes the *system* more efficient (Level A; [D06-B36, B38]).

**Nuclear thermal hydraulics** is Rankine-cycle thermodynamics with additional constraints: the primary coolant (water or liquid metal) must remain subcooled at all points to prevent criticality excursions; the secondary side still runs a Rankine cycle at ~7 MPa, ~560–590 K giving ~33–37% efficiency (Level A; hardware/security detail → applied-physics domain D43, cross-ref noted). The thermodynamic peculiarities are modest — water EOS at 15–16 MPa, 600–620 K is exactly the IAPWS domain [D06-B21, B45] — but the safety margins are imposed by neutron physics, not thermodynamics.

**Figure notes (archive program).** *Figure 9.1 — T–s diagram of a real Rankine cycle.* States 1–4 labeled: pump 1→2 (near-vertical, compressed liquid), boiler 2→3 (isobaric heat addition with latent plateau if subcritical), turbine 3→4 (isentropic-ish expansion into two-phase dome), condenser 4→1 (isobaric rejection). Shaded area = net work; dotted Carnot rectangle inscribed between the same temperature limits shows the efficiency gap. *Figure 9.2 — CCGT energy cascade.* Gas turbine exhaust enthalpy flow split: ~35% shaft work (Brayton), ~45% recovered to HRSG/steam cycle, remainder stack loss; exergy destruction annotated at combustor, HRSG pinch point, and condenser.

## 9.2 Refrigeration and heat pumps: vapor-compression, absorption, magnetocaloric/electrocaloric

### 9.2.1 Vapor-compression refrigeration and the heat pump

The vapor-compression cycle inverts the Rankine logic: a refrigerant (historically CFCs; now HFCs/HFOs/natural refrigerants — regulatory detail, Level A background) is compressed, condensed, throttled, and evaporated at pressures chosen so that evaporation occurs below the refrigerated-space temperature and condensation above the heat-rejection temperature (Level A; [D06-B23, B38]). The thermodynamic quantities of merit are the coefficients of performance: for a refrigerator COP_R = *Q*_c/*W*, bounded by Carnot *T*_c/(*T*_h − *T*_c); for a heat pump delivering heat *Q*_h, COP_HP = COP_R + 1 ≤ *T*_h/(*T*_h − *T*_c) (Level A; §7.4). Real systems achieve roughly 40–70% of Carnot COP depending on the temperature lift (Level B; engineering catalogs [D06-B38]).

Three second-law features matter for applications. First, **the throttle is the cycle's entropy engine**: the expansion valve is isenthalpic and irreversible, generating entropy Δ*s* = *s*₄ − *s*₃ > 0; it exists because a turbine recovering that expansion work would raise COP slightly but add cost and oil-migration issues — a deliberate irreversibility trade (Level A; [D06-B23]). Second, **temperature lift dominates**: COP collapses as *T*_h − *T*_c grows; a heat pump heating a 20 °C house from −10 °C outdoor air has Carnot ceiling *T*_h/Δ*T* = 293/30 ≈ 9.8, and real units deliver ~2.5–3.5 — still 2.5–3.5 kWh of heat per kWh of electricity, which is why heat pumps are the highest-leverage decarbonization technology in moderate climates (Level A physics; deployment claims Level B [D06-B38]). Third, **the refrigerant choice is chemical-potential engineering**: the working fluid's saturation curve, latent heat, and *G*-surface shape determine the achievable temperature range — ammonia for industrial freezers, CO₂ (R-744) for transcritical operation near its 304.13 K critical point [D06-B9, B46], hydrocarbons where toxicity is acceptable (Level A; [D06-B23, B34]).

### 9.2.2 Absorption refrigeration and thermally driven systems

**Absorption refrigeration** replaces the compressor with a heat-driven separation: a refrigerant (NH₃, water in LiBr–H₂O systems) is absorbed into a solution at low pressure and driven off at high pressure by heat input — the "compressor" is a chemical potential difference, not shaft work (Level A; [D06-B34, B38]). The thermodynamic quantity is still COP, now defined per unit of *heat* input rather than work, and typical absorption COPs (~0.6–1.2 for single-effect NH₃/H₂O or LiBr/H₂O) are far below vapor-compression COPs but require only low-grade heat — which is why absorption systems pair with solar thermal, waste heat, or district heating (Level B engineering data; principle Level A). The two-stage and cascade variants recover some of the Carnot gap by using the condenser heat of one stage as the generator heat of the next — again a temperature-matching optimization identical in structure to combined-cycle design (§9.1.3) (Level A principle).

### 9.2.3 Magnetocaloric, electrocaloric, and elastocaloric refrigeration — the caloric frontier

**Caloric refrigeration** exploits field-driven phase transitions: a magnetocaloric material's temperature changes adiabatically when its magnetization changes near a magnetic ordering transition; electrocaloric materials do the same with electric field near ferroelectric transitions; elastocaloric materials with mechanical stress near martensitic transitions (Level B established effect, Level C/D for commercial viability; [D06-B26, B27] boundary → PHYS-D26/D28). The thermodynamic bookkeeping is first law: the field work term enters the fundamental relation (μ₀*H*d*M*, or −*E*·d*P* for dielectric order), and the entropy of the spin/dipole subsystem couples to the lattice — adiabatic field cycling produces the refrigeration effect. Current devices reach only a few kelvin of temperature span per cycle and operate near room temperature or below with modest efficiencies; no commercial vapor-compression replacement exists as of the research cutoff (Level B/C honest assessment; [D06-B26]). We flag the *thermodynamic* claim carefully: the effects are real and measurable (Level B), but claims of Carnot-competitive performance are unproven (Level D). The same field-coupling structure — generalized force–flux pairs in the fundamental equation — unifies all caloric effects and connects to §10.1's extended formalism.

**Figure notes (archive program).** *Figure 9.3 — T–s diagram of vapor-compression refrigeration.* Evaporator 4→1 isothermal absorption *Q*_c at *T*_c; compressor 1→2 isentropic (idealized); condenser 2→3 isobaric rejection *Q*_h; throttle 3→4 vertical-ish irreversible drop. Carnot rectangle inscribed for comparison; entropy production annotated at throttle. *Figure 9.4 — Magnetocaloric refrigeration cycle.* Schematic T–S loops for adiabatic magnetization/demagnetization and isofield heat exchange; order-parameter coupling near Curie transition shown as latent-like entropy release.

## 9.3 Internal combustion and aero engines: Otto, Diesel, Brayton — real-cycle effects

The air-standard cycles of §7.5 are ceilings; the application question is how close real engines get and where the gap lives (Level A; [D06-B23, B38]). **Spark-ignition (Otto)** engines achieve ~25–38% brake thermal efficiency in production; losses are dominated by exhaust sensible heat (~35–40% of fuel energy), cooling losses, pumping losses, and combustion irreversibility — the burned gas at ~2500 K carries exergy that the cycle cannot fully recover (Level A; [D06-B23]). **Compression-ignition (Diesel)** engines reach ~40–46% brake efficiency, the highest of any practical heat engine, because the higher compression ratio (*r* ~ 16–22 vs Otto ~10–12) and lean combustion approach the Carnot bound more closely — the thermodynamic advantage is real but paid for in NOₓ emissions and mechanical stress (Level A; [D06-B23]). **Gas turbines** (§9.1.2) reach ~35–42% simple-cycle; **combined cycles** reach 60–64% (§9.1.3) (Level A).

The unifying thermodynamic lesson is **exergy destruction auditing** (§9.4): every real engine's inefficiency can be localized to a specific irreversible process — combustion at finite temperature difference (~30% of fuel exergy destroyed in the flame itself, Level B estimate [D06-B23]), heat transfer across Δ*T*, throttling, mixing — and each has a characteristic signature in the entropy balance. This is why "efficiency" engineering and "exergy" engineering are the same discipline viewed at different resolutions: Carnot tells you the ceiling, exergy tells you where the ceiling leaks (Level A; [D06-B36]).

**Figure notes (archive program).** *Figure 9.5 — Exergy destruction Sankey diagram for a natural-gas combined cycle.* Fuel chemical exergy input → combustor destruction (~25–30%) → GT shaft work (~38%) → HRSG/steam cycle (~30%) → stack loss (~8%) → condenser rejection; band widths proportional to exergy flows. Compare with Figure 9.2's energy cascade — the exergy version shrinks the apparently-large heat flows.

## 9.4 Energy systems: exergy analysis, cogeneration, district heating, industrial process heat

### 9.4.1 Exergy/availability as the second-law currency

**Exergy** (availability) is the maximum useful work obtainable as a system comes to equilibrium with the environment at (*T*₀, *p*₀) — the dead state. For a closed system *B* = *U* − *U*₀ + *p*₀(*V* − *V*₀) − *T*₀(*S* − *S*₀); for steady-flow systems the flow exergy per unit mass is ψ = (*h* − *h*₀) − *T*₀(*s* − *s*₀) + *V*²/2 + *g*·*z* (Level A; Bejan 2006 [D06-B36]). The central theorem is **Gouy–Stodola**: exergy destruction equals *T*₀ times total entropy generation, *B*_destroyed = *T*₀·*S*_gen, summing over every irreversible process in the system boundary (Level A; [D06-B36]). This makes exergy analysis a *loss-localization* method: each component — combustor, heat exchanger, throttle, mixer — gets an exergy-efficiency score, and the engineer attacks the largest destruction first.

### 9.4.2 Cogeneration, district heating, and process heat

**Cogeneration** (§9.1.3) and **district heating/cooling** exploit the fact that heat rejected at 350–400 K still carries useful exergy if a load exists at that temperature — a hospital, a district, an industrial process. A CCGT with extraction or a back-pressure turbine delivering 120 °C steam can reach **total system efficiencies (electric + useful heat) of 75–90%** on an energy basis (Level A; [D06-B36, B38]). The thermodynamic caveat is exergy, not energy: heat at 120 °C has exergy factor ~1 − *T*₀/*T* ≈ 1 − 298/393 ≈ 0.24 relative to its enthalpy — so a "90% efficient" CHP system delivers far less *exergy* than a 60% efficient power-only plant. **Industrial process heat** (~50% of global final energy, Level B estimate [D06-B38]) is dominated by temperatures below 400 °C where electric heat pumps and solar thermal can compete with combustion — a thermodynamic opportunity created by the low exergy content of low-temperature heat.

**Figure notes (archive program).** *Figure 9.6 — Grassmann (exergy) diagram for a CHP plant.* Fuel exergy → product exergy (electricity high-grade, heat low-grade) → destruction at each component; contrast with the energy Sankey of Figure 9.5 showing much larger apparent heat flows.

## 9.5 Chemical industry: reaction engineering thermodynamics, separation processes, distillation

Chemical industry is where chemical potential (μ) and Gibbs free energy stop being abstractions (Level A; [D06-B33, B34]). **Reaction engineering** begins and ends with Δ_r*G* = Δ_r*H* − *T*Δ_r*S*: the equilibrium yield at specified *T*, *p* is set by *K* = exp(−Δ_r*G*°/*RT*) (Level A; §7.8); the reactor designer trades temperature (rates, equilibrium) against selectivity — the exothermic-reaction dilemma where raising *T* speeds kinetics but shifts equilibrium toward reactants, a Le Chatelier quantification problem (§7.8.1). **Separation processes** are chemical-potential engineering: distillation exploits differences in vapor–liquid equilibrium (activity coefficients, azeotropes §7.7.2); absorption and stripping use μ gradients; crystallization exploits solubility's *T*, *p* dependence; membrane separation exploits partial-pressure driving forces. **Distillation** specifically is repeated vaporization–condensation approaching equilibrium stage-by-stage; its thermodynamic limit is set by the minimum reflux ratio at infinite stages — a chemical-potential problem, not a kinetics problem (Level A; [D06-B33, B34]). **Solvent selection**, **azeotrope breaking** (pressure-swing, extractive distillation, membranes), and **reactive distillation** are all applications of the same μ-formalism (Level A; [D06-B34]). The boundary with chemical kinetics (rates, catalysis) belongs to PHYS-D39; here we note that thermodynamics supplies the equilibrium ceiling that no catalyst can exceed — catalysis accelerates approach to equilibrium, never its position.

## 9.6 Electrochemistry: batteries, fuel cells, corrosion, electrolysis

Electrochemistry is chemical thermodynamics rendered as voltage (Level A; [D06-B33, B37]). The **Nernst equation** *E* = *E*° − (*RT*/n*F*) ln *Q* gives the cell potential as a chemical-potential difference divided by charge (Level A; §5.8, §7.8). For a lithium-ion cell, *E*° ≈ 3.6–3.7 V reflects Δ_r*G*° ≈ −*n*F*E*° ≈ −3.6×96485 ≈ −347 kJ/mol for the intercalation reaction (Level B engineering values [D06-B46 constants]); the practical energy density (~250–300 Wh/kg cell level) is Δ_r*G* per unit mass — thermodynamics sets the ceiling, materials engineering approaches it (Level A principle; Level B current values). **Fuel cells** convert Δ_r*G* of H₂ + ½O₂ → H₂O directly to electricity; the reversible voltage *E*° = 1.229 V at 25 °C (Level A; Nernst [D06-B33]) gives a theoretical efficiency Δ_r*G*/Δ_r*H* ≈ 83% (since Δ_r*G*° ≈ −237 kJ/mol vs Δ_r*H*° ≈ −286 kJ/mol), far above any heat engine — the Second Law permits this because electrochemical conversion is not heat-engine-limited (Level A; [D06-B33, B37]). Real PEM fuel cells achieve ~50–60% electrical efficiency (Level B [D06-B38]). **Corrosion** is spontaneous galvanic electrochemistry — the metal's chemical potential is higher than its oxidized form in the electrolyte, and the cell does work until passivation or depletion; **electrolysis** runs the cell backward, requiring *E*_applied > *E* thermodynamic plus overpotential — the overpotential being exactly the entropy production of the irreversible electrode kinetics (Level A principle; kinetics → D39). **Supercapacitors** and **flow batteries** are variations on energy-storage thermodynamics; the thermodynamic figure of merit for all storage is round-trip exergy efficiency, η_rt = *B*_out/*B*_in (Level A; [D06-B36]).

## 9.7 Materials processing: heat treatment, welding, casting; phase diagrams in metallurgy

Metallurgy is phase-diagram thermodynamics applied at industrial scale (Level A; [D06-B33, B34]). **Heat treatment** — annealing, quenching, tempering — manipulates the *G*-surface to control phase fractions and microstructure: austenitizing steel above the A₃ line dissolves carbides into austenite; quenching freezes a high-temperature phase (martensite) by suppressing diffusion; tempering re-equilibrates toward lower-*G* states with controlled kinetics. Thermodynamics decides *which* phases are stable at each (*T*, composition); kinetics decides *how fast* they form — the same equilibrium/kinetics split as in chemical engineering (§9.5) (Level A). **Welding and casting** are solidification problems: the alloy solidifies along the liquidus with solute partitioning governed by the phase rule and partition coefficients; dendritic growth, microsegregation, and hot-cracking are nonequilibrium phenomena governed by the same thermodynamic driving forces plus transport (Level B; boundary → D39/D41). **Phase diagrams** (Fe–C with its eutectoid at 723 °C, 0.76 wt% C; Al–Si eutectic at 577 °C; Ni-based superalloys) are the engineer's maps — every alloy is a point in (*T*, *x*) space whose thermal history traces a path through phase fields (Level A; [D06-B33]). **Precipitation hardening** (Al–Cu, Ni–Al) exploits the miscibility gap: supersaturation followed by controlled precipitation of a second phase gives strength without sacrificing toughness — a kinetic application of thermodynamic instability (Level A principle). The thermodynamic content is the phase-rule machinery of §7.7; the engineering content is process control of (*T*, *t*, composition) paths through that machinery.

## 9.8 Environmental and climate physics: the greenhouse effect, heat engines in nature

The **greenhouse effect** is radiative heat-engine thermodynamics at planetary scale (Level A; boundary → PHYS-D31/D32 for climate modeling). The Earth receives shortwave solar flux ~340 W/m² (after albedo ~0.3) and must emit longwave to space; the surface temperature is set by the balance between absorbed solar and emitted terrestrial radiation modified by atmospheric greenhouse gases. The thermodynamic framing is the **net radiation budget** — an energy balance, not a Carnot cycle — but the *efficiency* question is thermodynamic: the atmosphere's opacity shifts the effective emission temperature from the surface value (~288 K) toward a colder effective radiating level (~255 K), raising surface temperature by ~33 K above the no-greenhouse case (Level A; standard climate-physics result [D06-B38 background]). The **anthropogenic enhancement** — adding CO₂ and other gases increases optical depth, reducing outgoing longwave flux and requiring surface warming to restore balance (Level A physics; climate-sensitivity magnitude Level B/D depending on feedbacks → D31/D32). The thermodynamic lesson for this treatise is that the greenhouse effect is **not** a violation of the second law — the Earth is an open system receiving low-entropy solar photons and emitting high-entropy terrestrial photons; the entropy budget of the planet *increases* with greenhouse forcing, exactly as §7.9's irreversible-phenomena machinery predicts (Level A; [D06-B27]).

**Heat engines in nature** — atmospheric convection (CARNOT-like heat engine driven by equator–pole temperature gradient), ocean thermoclines, biological metabolism (ATP as chemical-potential energy storage), and the climate system's general circulation — are all governed by the same second-law bounds. The atmospheric heat engine converts ~1–2% of absorbed solar exergy to kinetic energy of winds; ocean currents and the hydrological cycle are heat-driven transport processes whose efficiency is bounded by Carnot-type arguments (Level B; [D06-B27]). **Thermodynamic limits of life** — minimum energy per bit of information processing, metabolic floors — connect to §10.3's information thermodynamics (Level B/D; [D06-B18, B20]).

## 9.9 Future technologies: thermophotovoltaics, thermoelectrics, quantum thermodynamic devices

**Thermophotovoltaics (TPV)** convert thermal radiation directly to electricity via a photovoltaic cell matched to the emitter's spectrum — a heat engine whose working fluid is photons; theoretical efficiencies approach Carnot-like bounds for the radiation temperature (Level B; [D06-B36]). **Thermoelectric generators** (Seebeck/Peltier) convert temperature gradients directly to voltage via carrier entropy transport; their efficiency is bounded by the figure of merit *ZT* = *S*²σ*T*/κ (Seebeck² × electrical conductivity × *T* / thermal conductivity), and practical *ZT* ~ 1–2 limits efficiency to ~5–15% of Carnot (Level B; materials → D26/D28). **Thermally driven** and **thermally integrated** systems — solar thermochemical fuels, waste-heat recovery, building-integrated thermal storage — all exploit the same exergy-cascade principle as §9.4 (Level B; [D06-B36]). **Quantum thermodynamic devices** — quantum heat engines, quantum batteries, quantum absorption refrigerators — are active research frontiers where coherence and entanglement modify the classical bounds (Level D/E; [D06-B53, B54]); we defer detailed treatment to §10.9 and PHYS-D20/D24. **Magnetic refrigeration** (§9.2.3) and **thermoelectric** materials are the two most commercially advanced "beyond-vapor-compression" cooling technologies; neither has displaced vapor compression as of the cutoff, but both are thermodynamically sound and materials-limited rather than principle-limited (Level B honest assessment; [D06-B26]).

**Figure notes (archive program).** *Figure 9.7 — Thermoelectric energy-conversion schematic.* Temperature gradient Δ*T* across a leg of thermoelectric material; Seebeck voltage *V* = *S*Δ*T*; heat flows *Q*_h, *Q*_c; entropy production at contacts annotated. *Figure 9.8 — TPV concept.* Thermal emitter at *T*_emit radiating to PV cell at *T*_cell; photon-energy distribution matched to cell bandgap; efficiency bound sketched vs Carnot.

---

# PART 10 — ADVANCED AND SPECIALIZED TOPICS

## 10.1 Extended irreversible thermodynamics (rational ET)

Classical irreversible thermodynamics (§6.6) assumes **local equilibrium**: each fluid element is in equilibrium while gradients drive fluxes. **Extended irreversible thermodynamics (EIT)** relaxes this by promoting the fluxes themselves — heat flux **q**, viscous stress **τ**, diffusion fluxes **J**ᵢ — to independent state variables alongside the classical conserved densities (Level B; Müller & Ruggeri 1998 [D06-B29]; De Groot & Mazur [D06-B28]). The motivation is causality: Fourier's law **q** = −λ∇*T* and Fick's law are parabolic, implying infinite propagation speed of thermal signals — EIT replaces them with Cattaneo–Vernotte-type relaxational equations τ₀(∂**q**/∂t) + **q** = −λ∇*T* that give finite propagation speeds (Level B; [D06-B29, B30]).

The formal structure is a **generalized Gibbs equation** where fluxes enter the entropy as state variables: *ds* = (1/*T*)d*u* + ... + (τ₀/λ*T*²)**q**·d**q** + ... — the entropy becomes a function of fluxes, not just equilibrium variables, and the entropy production remains non-negative but now contains relaxation terms. This is a *rational* thermodynamics in Truesdell's sense: field equations derived from balance laws plus constitutive restrictions imposed by the entropy inequality (Level B; [D06-B29]). EIT is the thermodynamic foundation of **rational extended thermodynamics**, which recovers relativistic-causal heat conduction and connects to kinetic theory's moment hierarchies (Level B; [D06-B29, B30]). The boundary with statistical mechanics is clear: EIT is still continuum and phenomenological — it does not derive flux dynamics from microscopic collisions but constrains them thermodynamically. Full depth (moment equations, kinetic-theory foundations, relativistic formulations) is deferred to PHYS-D50 and PHYS-D08; here we establish that EIT is the correct classical framework when local equilibrium fails — fast transients, rarefied gases, shock waves, nanoscale heat transport (Level B; [D06-B29]).

## 10.2 Onsager–Machlup theory and fluctuation theorems: thermodynamics at the stochastic level

### 10.2.1 Onsager–Machlup: the probability of paths

Onsager's reciprocal relations (§6.6) connect *average* fluxes to forces; **Onsager–Machlup theory** goes further and assigns *probabilities* to entire thermodynamic paths (Level B; Onsager 1931 [D06-B19]; Machlup & Onsager 1953 follow-up, boundary → D07). For a system near equilibrium described by state variables *α*ᵢ, the probability density of a path {*α*(*t*)} is exp(−*A*/*k*_B*T*) where *A* is a path-action functional — a thermodynamic analog of the least-action principle. Time-reversed paths have probabilities related by exp(Δ*S*_gen/*k*_B), giving the first hint that *irreversibility is a statement about path probabilities*, not just average fluxes (Level B; [D06-B19, B28]).

### 10.2.2 Fluctuation theorems: the modern exact relations

The **fluctuation theorems** of Evans–Searles (1993) and Crooks (1999) are exact non-equilibrium relations that generalize the second law to individual trajectories (Level A/B established physics; boundary → D07 for derivations):

- **Crooks fluctuation theorem:** *P*_F(*W*)//*P*_R(−*W*) = exp((*W* − Δ*F*)/*k*_B*T*) for work distributions under forward/reverse protocols — the ratio of forward to reverse work probabilities is an exponential of the free-energy difference.
- **Jarzynski equality:** ⟨exp(−*W*/*k*_B*T*)⟩ = exp(−Δ*F*/*k*_B*T*) — the equilibrium free-energy difference is recoverable from an average over *nonequilibrium* work measurements.
- **Evans–Searles fluctuation theorem:** *P*(Σ_t)//*P*(−Σ_t) = exp(Σ_t) for total entropy production Σ_t over time *t*.

These theorems are **exact** (no linear-response approximation) and have been verified experimentally in single-molecule pulling, colloidal particles in optical traps, and quantum systems (Level A/B; [D06-B19, B27, B28]). They imply the second law as an average (⟨Σ_t⟩ ≥ 0) while permitting *individual* trajectories with negative entropy production — the resolution of Loschmidt's paradox at the stochastic level. For macroscopic systems the probability of negative-Σ trajectories is exponentially suppressed by system size; for nanoscale systems they are common — which is why fluctuation theorems matter for molecular machines, biological motors, and quantum thermodynamics (§10.9) (Level B; [D06-B27, B28]).

## 10.3 Information thermodynamics: Szilard engine, Landauer limit, Maxwell's demon

### 10.3.1 The Szilard engine: information as thermodynamic resource

Szilard's 1929 analysis (§2.12, [D06-B18]) considered a single-molecule gas in a box divided by a partition: an "intelligent being" measures which side the molecule occupies, inserts a piston on that side, and lets the molecule push the piston — extracting work *k*_B*T* ln 2 per cycle while returning the box to its initial state. The apparent violation of the second law is resolved by recognizing that the **measurement itself carries an entropy cost**: the demon's memory must be erased to complete the cycle, and erasure costs at least *k*_B*T* ln 2 of entropy production — exactly canceling the extracted work (Level B; [D06-B18, B20]). The Szilard engine establishes that **information is a thermodynamic resource**: one bit of information about a system's microstate is worth *k*_B*T* ln 2 of work extraction — the same quantity that Landauer later identified as the minimum heat dissipation per erased bit (Level B; [D06-B18, B20]).

### 10.3.2 Landauer limit and experimental verification

**Landauer's principle** (1961, [D06-B20]): erasing one bit of information in a system at temperature *T* dissipates at least *Q* = *k*_B*T* ln 2 of heat — equivalently, produces entropy *k*_B* ln 2. For *T* = 300 K, *k*_B*T* ln 2 ≈ 2.87×10⁻²¹ J ≈ 0.018 eV per bit — an extraordinarily small energy, which is why information processing is thermodynamically cheap compared to most physical processes (Level A physics; [D06-B20, B46]). The limit has been verified experimentally: Bérut et al. (2012) measured heat dissipation in a colloidal-particle bit-erasure experiment approaching the Landauer bound within experimental uncertainty (Level B; [D06-B18, B20]). Modern experiments with single electrons, superconducting qubits, and atomic spins have confirmed the bound and explored sub-*k*_B*T* regimes where quantum coherence modifies it (Level B/D; [D06-B20]).

### 10.3.3 Maxwell's demon: the full resolution

Maxwell's 1867 demon — a hypothetical intelligent being sorting fast and slow molecules to violate the second law — is resolved by the same mechanism: the demon's memory is finite, erasure costs entropy, and the total entropy of system + demon + environment never decreases (Level B; [D06-B18, B20]). Modern treatments (Sagawa–Ueda, Jarzynski, Parrondo–Horowitz–Sagawa) have generalized this to **information thermodynamics** where feedback control can extract work from information, bounded by mutual information quantities — a quantitative generalization of Szilard's insight (Level B; [D06-B18, B27]). The field is active research: information engines, Maxwell demons in quantum systems, and the thermodynamics of computation are all current topics (Level D frontier; → PHYS-D20/D24 for quantum information).

## 10.4 Relativistic thermodynamics: the moving-body temperature debate

The question "what is the temperature of a moving body?" has no consensus answer (Level D unsettled; [D06-B42]). Three candidate transformations for temperature under Lorentz boost with velocity *v* exist in the literature: Planck's *T*′ = *T*/γ (moving body appears cooler), Ott's *T*′ = γ*T* (appears hotter), and Landsberg's *T*′ = *T* (temperature invariant) — where γ = 1/√(1−*v*²/c²) (Level D; [D06-B42]). The debate is not merely semantic: different choices predict different blackbody spectra from moving sources, different equilibrium conditions in relativistic gases, and different cosmological evolution of radiation temperature (Level D; [D06-B42]). Tolman–Ehrenfest effect — the temperature gradient in a stationary gravitational field, *T*·√*g*₀₀ = const — is the gravitational analog and is better established (Level B; [D06-B42]). The resolution likely requires a fully covariant formulation of thermodynamics that does not yet exist; we flag this as an open problem (§12.x) and note that for all practical purposes (v ≪ c) the debate is irrelevant — nonrelativistic thermodynamics is unaffected (Level A for practical irrelevance).

## 10.5 Black-hole thermodynamics: Bekenstein–Hawking entropy and the information paradox

Black-hole thermodynamics is the most striking extension of thermodynamic concepts beyond the laboratory (Level B established; boundary → PHYS-D34/D46/D17). **Bekenstein's insight** (1973, [D06-B55]): a black hole's entropy is proportional to its horizon area, *S*_BH = *k*_B*c*³*A*/(4*G*ℏ) — the only extensive quantity available, since a black hole has no volume in the usual sense (Level B; [D06-B55]). **Hawking's discovery** (1974, boundary → D17): black holes radiate as blackbodies at temperature *T*_H = ℏ*c*³/(8π*GM*k*_B) — a quantum-field-theoretic result that makes black holes genuine thermodynamic objects with temperature, entropy, and (negative) heat capacity (Level B; [D06-B55]). The heat capacity is negative because *T*_H ∝ 1/*M*: adding energy (mass) makes the black hole *cooler*, a thermodynamic instability unique to gravitating systems (Level B; [D06-B55]).

The **information paradox** — whether information falling into a black hole is lost or preserved — remains unresolved (Level D/E; [D06-B55]). Recent developments (island formula, Page curve, holographic entropy) suggest information is preserved via subtle correlations, but consensus is lacking (Level D; → PHYS-D34/D46 for current status). The thermodynamic lesson for this treatise is that black-hole thermodynamics is *not* classical thermodynamics — it requires quantum mechanics (Hawking radiation) and general relativity (horizon geometry) — but it *uses* the thermodynamic framework: entropy, temperature, heat capacity, and the second law all have precise analogs (Level B; [D06-B55]). The connection to §10.3's information thermodynamics is direct: black-hole entropy is the ultimate information-storage bound — the maximum entropy any region of spacetime can contain (Bekenstein bound, Level B; [D06-B55]).

**Figure notes (archive program).** *Figure 10.1 — Szilard engine cycle.* Box with single molecule, partition insertion, measurement, piston extraction, erasure; entropy ledger shown at each step. *Figure 10.2 — Black-hole thermodynamic relations.* *T*_H vs *M* (hyperbola), *S*_BH vs *A* (linear), negative heat capacity region shaded; information paradox annotated as unresolved.

---

## SESSION CONTINUITY RECORD
─────────────────────────
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        06 — Thermodynamics
CURRENT DOCUMENT ID:   PHYS-D06
CURRENT PART:          Part 9 COMPLETE (§§9.1–9.9); Part 10 §10.1–10.5
                       COMPLETE; Parts 1–8 COMPLETE
CURRENT CHAPTER:       Ch. 9 + Ch. 10a
COMPLETED SECTIONS:    Part 9 §§9.1–9.9: power generation (Rankine cycle
                       as backbone, steam plant efficiency ~33–45% vs
                       Carnot ~61% ceiling, supercritical transition at
                       22.06 MPa/647.10 K, gas turbine Brayton ~30–42%,
                       combined-cycle CCGT 60–64%, nuclear thermal
                       hydraulics preview); refrigeration & heat pumps
                       (vapor-compression COP bounds, throttle as entropy
                       engine, temperature-lift dominance, heat pump
                       COP ~2.5–3.5 real vs ~9.8 Carnot, absorption
                       refrigeration heat-driven COP ~0.6–1.2, magnetocaloric/
                       electrocaloric/elastocaloric caloric refrigeration —
                       Level B effect, Level C/D viability, flagged);
                       IC & aero engines (Otto ~25–38%, Diesel ~40–46%,
                       real-cycle exergy destruction audit); energy systems
                       (exergy/availability formalism, Gouy–Stodola theorem
                       B_destroyed = T₀·S_gen, cogeneration 75–90% energy
                       efficiency vs lower exergy efficiency, district
                       heating, industrial process heat ~50% of final
                       energy); chemical industry (reaction engineering
                       ΔG/Le Chatelier quantification, separation/
                       distillation minimum-reflux limit, solvent
                       selection, azeotrope breaking); electrochemistry
                       (Nernst equation E=E°−RT/nF·lnQ, Li-ion ~3.6 V,
                       fuel cell E°=1.229 V → ~83% theoretical
                       efficiency, corrosion as spontaneous galvanic,
                       electrolysis overpotential = entropy production,
                       exergy round-trip efficiency); materials processing
                       (heat treatment austenitize/quench/temper,
                       welding/casting solidification, Fe–C eutectoid
                       723 °C/0.76 wt%, precipitation hardening, phase-
                       diagram metallurgy); environmental/climate
                       (greenhouse effect as radiative heat engine, ~33 K
                       surface warming, anthropogenic enhancement Level
                       A physics/B-D sensitivity, entropy budget increases,
                       atmospheric/ocean heat engines, thermodynamic
                       limits of life); future technologies (thermophoto-
                       voltaics, thermoelectrics ZT figure of merit ~1–2,
                       thermochemical fuels, quantum thermodynamic devices
                       Level D/E).
                       Part 10 §§10.1–10.5: extended irreversible
                       thermodynamics (fluxes as state variables, Cattaneo–
                       Vernotte finite propagation speed, rational ET
                       structure, local equilibrium breakdown); Onsager–
                       Machlup path probabilities + fluctuation theorems
                       (Crooks, Jarzynski, Evans–Searles — exact
                       relations, negative-entropy trajectories, second
                       law as average); information thermodynamics (Szilard
                       engine k_BT ln 2, Landauer limit 2.87×10⁻²¹ J/bit
                       at 300 K, Bérut et al. verification Level B,
                       Maxwell demon resolution, Sagawa–Ueda feedback);
                       relativistic thermodynamics (Planck/Ott/Landsberg
                       temperature debate Level D unsettled, Tolman–
                       Ehrenfest gravitational analog Level B); black-hole
                       thermodynamics (Bekenstein S∝A Level B, Hawking
                       T∝1/M Level B, negative heat capacity, information
                       paradox Level D/E, Bekenstein bound).
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 10 §10.6–10.11 (small-systems/stochastic
                       thermodynamics, negative temperatures deep dive,
                       thermodynamic/information geometry, quantum
                       thermodynamics preview, metastability/nucleation,
                       non-equilibrium steady states); Parts 11–12
                       comparative analysis & open problems (Inst-08);
                       Parts 13–15 reference archive, synthesis,
                       bibliography (Inst-09)
APPROXIMATE WORD COUNT: this installment 7,023 (wc -w, incl. markup);
                       cumulative ~45,500 of 75,000 (~61%)
SOURCES CONSULTED:     Gibbs 1873–78 (B11); Planck 1897 (B13); Szilard
                       1929 (B18); Onsager 1931 (B19); Landauer 1961
                       (B20); Tolman 1934 (B42); Bekenstein 1973 (B55);
                       Callen 1948/1985 (B22); Fermi 1956 (B25);
                       Kittel & Kroemer 1988 (B26); Kondepudi & Prigogine
                       2014 (B27); De Groot & Mazur 1962 (B28); Müller
                       & Ruggeri 1998 (B29); Haase 1969 (B30); Pippard
                       1957 (B31); Denbigh 1981 (B33); Smith/Van Ness/
                       Abbott 2018 (B34); Moran & Shapiro (B35); Bejan
                       2006 (B36); Berry/Levine/Smirnov 1998 (B37);
                       Cengel & Boles (B38); Landauer 1961 (B20);
                       Allahverdyan/Balian/Nieuwenhuizen 2009 (B53);
                       Horodecki/Oppenheim 2013 (B54); Wagner & Pruß
                       2002 (B21); NIST REFPROP/WebBook (B44); CODATA
                       2022 (B46); JANAF tables (B47); IAPWS (B45)
IMPORTANT CONCEPTS ESTABLISHED: Rankine/Brayton/combined-cycle as
                       thermodynamic skeletons of power generation;
                       Carnot ceiling vs real efficiency gap as
                       irreversibility inventory; exergy/availability as
                       second-law currency with Gouy–Stodola theorem;
                       COP as heat ratio bounded by Carnot; vapor-
                       compression throttle as deliberate irreversibility;
                       absorption refrigeration as chemical-potential
                       compression; caloric effects as field-coupled
                       phase transitions (Level B/C/D); electrochemistry
                       as chemical-potential voltmeter; Nernst EMF as
                       ΔG/nF; fuel cell ~83% theoretical efficiency vs
                       heat-engine Carnot; greenhouse effect as
                       radiative heat engine with entropy-increasing
                       budget; EIT as flux-extended state space;
                       fluctuation theorems as exact non-equilibrium
                       relations; Szilard/Landauer as information-
                       thermodynamics bridge; relativistic temperature
                       debate as open problem; black-hole thermodynamics
                       as horizon-information thermodynamics
CROSS-REFERENCES CREATED: PHYS-D07 (fluctuation theorems, stochastic
                       thermodynamics, negative temperature statistical
                       origin); PHYS-D08 (EIT, Cattaneo–Vernotte heat
                       waves); PHYS-D09 (acoustics — none direct); PHYS-D16
                       (special relativity — relativistic thermodynamics);
                       PHYS-D17/D34/D46 (black-hole thermodynamics,
                       information paradox, holography); PHYS-D19
                       (activity coefficients, solution models);
                       PHYS-D20/D24 (quantum thermodynamics, quantum
                       information); PHYS-D26/D28 (caloric materials,
                       phase transitions); PHYS-D29 (superfluid helium);
                       PHYS-D31/D32 (climate physics, greenhouse effect);
                       PHYS-D39 (reaction kinetics, catalysis);
                       PHYS-D41/D44 (cryogenics, calorimetry);
                       PHYS-D43 (power-plant engineering design);
                       PHYS-D49/D50 (non-equilibrium steady states,
                       extended thermodynamics); SUP-04 (steam tables,
                       REFPROP)
UNRESOLVED RESEARCH QUESTIONS: relativistic temperature definition
                       (Planck/Ott/Landsberg — Level D unsettled); black-
                       hole information paradox (Level D/E → D34/D46);
                       general nonequilibrium thermodynamics beyond local
                       equilibrium (carried → Part 12); quantum thermo-
                       dynamics resource theories (→ §10.9); caloric
                       refrigeration commercial viability (Level C/D);
                       information thermodynamics of quantum systems
                       (→ D20/D24)
EXACT NEXT GENERATION TASK: Write PHYS-D06-Inst-08.md — Part 10
                       remaining §10.6–10.11: small-systems/stochastic
                       thermodynamics (finite-size corrections, Jarzynski/
                       Crooks applications, fluctuation theorems in
                       biology), negative temperatures deep dive (spin
                       systems, population inversion, bounded spectrum
                       requirement — Level B physics/C-D interpretation),
                       thermodynamic geometry and information geometry
                       intro (Riemannian metric on state space, Fisher
                       information → D24/D50), quantum thermodynamics
                       preview (quantum heat engines, resource theories,
                       coherence effects — Level D/E → D20/D24),
                       metastability and nucleation (classical nucleation
                       theory ΔG‡=16πγ³/3(Δg_v)², spinodal decomposition
                       → D26/D39), non-equilibrium steady states intro
                       (NESS, house-keeping heat, boundary → D49/D50);
                       then Parts 11–12 comparative analysis and open
                       problems (Inst-08 continued or Inst-09 split per
                       TOC: Parts 11–12 ~5,000 words, Parts 13–15
                       ~5,500 words)
CARRIED FLAGS:             Curzon–Ahlborn efficiency = Level B
                       (endoreversible model, not universal bound); negative
                       absolute temperature = Level B physics/C-D
                       interpretation (bounded spectrum requirement);
                       caloric effects (magnetocaloric/electrocaloric/
                       elastocaloric) = Level B effect/C-D viability;
                       relativistic temperature = Level D unsettled;
                       quantum thermodynamics = Level D/E frontier;
                       black-hole information paradox = Level D/E;
                       greenhouse climate sensitivity = Level B physics/
                       D-E feedbacks; B33 (Denbigh) and B37 (Berry/Levine/
                       Smirnov) confirmed in bibliography and cited;
                       all numerical values traceable to CODATA/NIST/
                       JANAF/IAPWS/engineering literature
```

---

## APPENDIX A — EQUATIONS INTRODUCED OR EMPHASIZED IN THIS INSTALLMENT

- Rankine-cycle efficiency: η = (*h*_₃ − *h*_₄)/(*h*_₃ − *h*_₂) for turbine work over boiler heat input (Level A; [D06-B23]).
- Brayton-cycle ideal efficiency: η = 1 − *r*_p^{−(γ−1)/γ} (carried from §7.5; applied in §9.1.2).
- Combined-cycle efficiency: η_CC = η_GT + η_ST·(1 − η_GT)·(heat-recovery fraction) — additive exergy-cascade structure (Level A; [D06-B23]).
- Refrigerator COP bound: COP_R ≤ *T*_c/(*T*_h − *T*_c); heat pump COP_HP = COP_R + 1 ≤ *T*_h/(*T*_h − *T*_c) (Level A; §7.4 applied §9.2).
- Exergy destruction: *B*_destroyed = *T*₀·*S*_gen (Gouy–Stodola theorem; Level A; [D06-B36]).
- Flow exergy: ψ = (*h* − *h*₀) − *T*₀(*s* − *s*₀) + *V*²/2 + *g*·*z* (Level A; [D06-B36]).
- Nernst equation: *E* = *E*° − (*RT*/n*F*) ln *Q* (carried from §5.8; applied §9.6).
- Fuel-cell reversible voltage: *E* = −Δ_r*G*/n*F*; H₂/O₂ *E*° = 1.229 V at 298.15 K (Level A; [D06-B33]).
- Thermoelectric figure of merit: *ZT* = *S*²σ*T*/κ (Level B; [D06-B26]).
- Crooks fluctuation theorem: *P*_F(*W*)/*P*_R(−*W*) = exp((*W* − Δ*F*)/*k*_B*T*) (Level B; [D06-B19]).
- Jarzynski equality: ⟨exp(−*W*/*k*_B*T*)⟩ = exp(−Δ*F*/*k*_B*T*) (Level B; [D06-B19]).
- Evans–Searles fluctuation theorem: *P*(Σ_t)//*P*(−Σ_t) = exp(Σ_t) (Level B; [D06-B19]).
- Landauer limit: *Q*_erase ≥ *k*_B*T* ln 2 per bit; at 300 K = 2.87×10⁻²¹ J ≈ 0.018 eV (Level B; [D06-B20]).
- Szilard work extraction: *W* = *k*_B*T* ln 2 per measurement cycle (Level B; [D06-B18]).
- Tolman–Ehrenfest: *T*·√*g*₀₀ = const in stationary gravitational field (Level B; [D06-B42]).
- Bekenstein–Hawking: *S*_BH = *k*_B*c*³*A*/(4*G*ℏ); *T*_H = ℏ*c*³/(8π*GM*k*_B) (Level B; [D06-B55]).
- Relativistic temperature candidates: *T*′ = *T*/γ (Planck), *T*′ = γ*T* (Ott), *T*′ = *T* (Landsberg) — all Level D unsettled (Level D; [D06-B42]).
- Extended irreversible thermodynamics: generalized Gibbs equation with fluxes as state variables; Cattaneo–Vernotte τ₀(∂**q**/∂t) + **q** = −λ∇*T* (Level B; [D06-B29]).

## APPENDIX B — NUMERICAL VALUES USED IN THIS INSTALLMENT (with sources)

| Quantity | Value | Source | Level |
|---|---|---|---|
| Water critical point | *T*_c = 647.10 K, *p*_c = 22.06 MPa | IAPWS/CODATA | A |
| CO₂ critical point | *T*_c = 304.13 K, *p*_c = 7.377 MPa | CODATA/NIST | A |
| Rankine plant efficiency | ~33–45% | Engineering literature | A |
| CCGT efficiency | ~60–64% | Engineering literature | A |
| Diesel brake efficiency | ~40–46% | Engineering literature | A |
| Gas turbine simple-cycle | ~30–42% | Engineering literature | A |
| Heat pump real COP | ~2.5–3.5 | Engineering literature | A/B |
| Absorption COP | ~0.6–1.2 | Engineering literature | B |
| Li-ion cell voltage | ~3.6–3.7 V | NIST/JANAF | B |
| Fuel cell *E*° | 1.229 V at 298.15 K | Nernst/NIST | A |
| Landauer energy per bit | 2.87×10⁻²¹ J at 300 K | k_B ln 2 | A |
| Fe–C eutectoid | 723 °C, 0.76 wt% C | Metallurgy texts | A |
| Greenhouse warming | ~33 K | Climate physics | A |
| Solar flux at TOA | ~340 W/m² (after albedo ~0.3) | Climate physics | A |
| *ZT* thermoelectric | ~1–2 current | Materials literature | B |
| Bekenstein–Hawking *S*, *T*_H | Formulas above | Bekenstein/Hawking | B |
