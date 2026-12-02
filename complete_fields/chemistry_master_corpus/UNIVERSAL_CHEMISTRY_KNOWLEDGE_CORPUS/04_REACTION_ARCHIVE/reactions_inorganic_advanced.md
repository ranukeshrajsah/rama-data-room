---
title: "Reaction Archive — Inorganic/Industrial Reactions (Advanced, Part B)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/04_REACTION_ARCHIVE/reactions_inorganic_advanced.md
document_type: document
last_reviewed: 2026-11-24
---
# Reaction Archive — Inorganic/Industrial Reactions (Advanced, Part B)
- Archive ID: RXN-INORG-ADV
- Authoring agent: W3 (archive agent, round 2)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: RXN-000111 – RXN-000175 (continues RXN-000036 in `reactions_inorganic.md`, RXN-000080 in `reactions_organic.md`, RXN-000110 in `reactions_biochem_industrial.md`)
- Companion files: `reactions_inorganic.md`, `reactions_organic.md`, `reactions_biochem_industrial.md`
- Mechanism links refer to `05_MECHANISM_ARCHIVE/` (MECH- ids).
- Records marked (unverified) where conditions/yields could not be sourced; no operational detail for hazardous synthesis is given.







## REACTION RECORD SCHEMA (26 fields)
1 RXN_ID · 2 NAME · 3 CLASSIFICATION · 4 BALANCED_EQUATION (atoms AND charge) ·
5 REACTANTS (coefficients) · 6 PRODUCTS (coefficients) · 7 CONDITIONS ·
8 SOLVENT · 9 CATALYST_OR_INITIATOR · 10 TEMPERATURE · 11 PRESSURE ·
12 MECHANISM_LINK · 13 KINETICS · 14 THERMODYNAMICS · 15 SELECTIVITY ·
16 YIELD (sourced only; else "not reported (unverified)") · 17 SIDE_REACTIONS ·
18 LIMITATIONS · 19 SAFETY · 20 REPRESENTATIVE_SCOPE · 21 HISTORICAL_NOTE ·
22 INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE · 23 RELATED_REACTIONS ·
24 RELATED_MECHANISMS · 25 STATUS_AND_EVIDENCE · 26 REFERENCES_OR_CROSS_REFS

## A. Alkali and heavy-chemical process chemistry

### RXN-000111 — Solvay process: lime regeneration of ammonium chloride
1. RXN_ID: RXN-000111
2. NAME: Solvay process — slaked-lime treatment of ammonium chloride liquor
3. CLASSIFICATION: inorganic; industrial metathesis; ammonia recycle
4. BALANCED_EQUATION: CaCO3(s) + 2 NH4Cl(aq) → 2 NH3(g) + CO2(g) + H2O(l) + CaCl2(aq)
5. REACTANTS: 1 mol CaCO3; 2 mol NH4Cl
6. PRODUCTS: 2 mol NH3 (recycled to carbonation step RXN-000019); 1 mol CO2 (to carbonation); 1 mol CaCl2 (waste byproduct)
7. CONDITIONS: CaO slaked to Ca(OH)2 first (RXN-000133); NH4Cl mother liquor from NaHCO3 filtration heated with lime
8. SOLVENT: aqueous mother liquor
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~80–100 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: acid–base metathesis; NH4+ deprotonated by Ca(OH)2, Ca2+ precipitates Cl−
13. KINETICS: fast heterogeneous reaction; steam stripping removes NH3/CO2
14. THERMODYNAMICS: driven by CaCl2 solubility and NH3 volatility; overall Solvay cycle is exothermic-ish overall (unverified)
15. SELECTIVITY: NH3/CO2 recovery quantitative; CaCl2 accumulates as calcium chloride liquor waste
16. YIELD: NH3 recycle >95% typical (unverified)
17. SIDE_REACTIONS: CaCO3 carries unreacted NaCl traces; residual NaCl recycled to brine feed
18. LIMITATIONS: CaCl2 waste stream is the process's main environmental liability (historically discharged)
19. SAFETY: NH3 toxic gas; CO2 asphyxiant; lime dust caustic
20. REPRESENTATIVE_SCOPE: Solvay soda-ash plants; ammonia loop closure
21. HISTORICAL_NOTE: Solvay 1861; superseded Leblanc process (RXN-000112–114)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: closes the Solvay cycle; defines Na2CO3 route used until Hou's/trona/electrolytic alternatives grew
23. RELATED_REACTIONS: RXN-000019 (carbonation), RXN-000020 (bicarbonate calcination), RXN-000133 (slaking)
24. RELATED_MECHANISMS: acid–base metathesis; gas stripping
25. STATUS_AND_EVIDENCE: established; textbook Solvay cycle step
26. REFERENCES_OR_CROSS_REFS: D036 industrial chemistry; Ullmann's "Sodium compounds"

### RXN-000112 — Leblanc process: sulfuric acid attack on salt
1. RXN_ID: RXN-000112
2. NAME: Leblanc process — sodium chloride + sulfuric acid to sodium sulfate/sulfate intermediate
3. CLASSIFICATION: inorganic; industrial acid–salt metathesis; historical
4. BALANCED_EQUATION: 2 NaCl(s) + H2SO4(l) → Na2SO4(s) + 2 HCl(g)   (implemented as NaCl + H2SO4 → NaHSO4 + HCl below ~600 °C)
5. REACTANTS: 2 mol NaCl; 1 mol H2SO4
6. PRODUCTS: 1 mol Na2SO4 (or NaHSO4 intermediate); 2 mol HCl gas (absorbed → hydrochloric acid/muriatic acid)
7. CONDITIONS: cast-iron or lead retort/muffle furnace; ~600 °C for full sulfate, lower T for bisulfate stage
8. SOLVENT: none (molten/solid reactants, gaseous HCl)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~550–650 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: high-T metathesis; HCl volatilization drives equilibrium
13. KINETICS: batch furnace operation historically; gas evolution rate controls
14. THERMODYNAMICS: HCl gas evolution shifts equilibrium; strongly exothermic acid–salt reaction
15. SELECTIVITY: HCl and sulfate selective; NaHSO4 intermediate must be converted by second NaCl charge
16. YIELD: "not reported (unverified)" — continuous flow industrial process
17. SIDE_REACTIONS: incomplete conversion leaves NaHSO4; corrosion of iron vessels required lead lining
18. LIMITATIONS: HCl recovery and SO2 pollution from black-ash stage made it obsolete; labor-intensive batch
19. SAFETY: HCl gas corrosive/toxic; SO2 later in process; furnace hazards
20. REPRESENTATIVE_SCOPE: Leblanc soda-ash works (19th c.); precursor to Mannheim furnace (RXN-000127)
21. HISTORICAL_NOTE: Leblanc 1791 patent; dominant soda process until Solvay (1860s)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: first large-scale synthetic sodium carbonate; spawned hydrochloric acid industry
23. RELATED_REACTIONS: RXN-000113 (sulfate reduction), RXN-000114 (black ash), RXN-000127 (salt-cake furnace)
24. RELATED_MECHANISMS: none specific
25. STATUS_AND_EVIDENCE: established historically; superseded
26. REFERENCES_OR_CROSS_REFS: D016 history of chemistry; D036

### RXN-000113 — Leblanc process: carbothermal reduction of sodium sulfate
1. RXN_ID: RXN-000113
2. NAME: Leblanc process — reduction of sodium sulfate with coke to sodium sulfide ("black ash")
3. CLASSIFICATION: inorganic; industrial carbothermal reduction; historical
4. BALANCED_EQUATION: Na2SO4(s) + 2 C(s) → Na2S(s) + 2 CO2(g)
5. REACTANTS: 1 mol Na2SO4; 2 mol C (coke)
6. PRODUCTS: 1 mol Na2S ("black ash"); 2 mol CO2
7. CONDITIONS: reverberatory furnace, mixed with lime and coke; ~1000 °C (unverified)
8. SOLVENT: none (solid-state furnace)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~1000–1100 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: Boudouard-derived CO reduces sulfate; see RXN-000017
13. KINETICS: furnace throughput limited; endothermic reduction
14. THERMODYNAMICS: endothermic; driven by CO2 evolution and high T
15. SELECTIVITY: Na2S selective; Na2SO3/Na2S2O3 side sulfates possible (unverified)
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: CaS formation when lime flux present (RXN-000114); unreacted sulfate carryover
18. LIMITATIONS: furnace scale-up, sulfurous emissions; obsolete
19. SAFETY: CO/CO2 asphyxiant, SO2 if sulfate decomposes, furnace burns
20. REPRESENTATIVE_SCOPE: Leblanc black-ash furnaces
21. HISTORICAL_NOTE: core step of Leblanc process from 1810s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: produced sodium sulfide intermediate for soda recovery
23. RELATED_REACTIONS: RXN-000017 (Boudouard CO supply), RXN-000114
24. RELATED_MECHANISMS: carbothermal reduction (see D036)
25. STATUS_AND_EVIDENCE: established historically
26. REFERENCES_OR_CROSS_REFS: D036; historical process literature

### RXN-000114 — Black-ash conversion: sodium sulfide to sodium carbonate
1. RXN_ID: RXN-000114
2. NAME: Leblanc process — conversion of black ash (Na2S + CaS) to sodium carbonate
3. CLASSIFICATION: inorganic; industrial metathesis + oxidation; historical
4. BALANCED_EQUATION: CaS(s) + 2 O2(g) → CaSO4(s)   [Na2CO3 recovered separately by water leaching of Na2CO3 formed via Na2S + CaCO3 → Na2CO3 + CaS]
5. REACTANTS: 1 mol CaS (from Na2S + CaCO3 → CaS + Na2CO3); 2 mol O2
6. PRODUCTS: 1 mol CaSO4 (gypsum, waste); Na2CO3 remains in leach liquor from the metathesis step
7. CONDITIONS: "roasting" of black ash in air; then lixiviation (water leach) of Na2CO3
8. SOLVENT: water (leaching step)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~500–700 °C roasting (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: sulfide oxidation to sulfate; metathesis driven by CaCO3/CaS solubility difference
13. KINETICS: solid-state oxidation; leaching is simple dissolution
14. THERMODYNAMICS: sulfide→sulfate strongly exothermic; metathesis favorable
15. SELECTIVITY: Na2CO3 recovered as "soda ash" liquor; CaSO4 solid residue
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: SO2 evolution if oxidation incomplete; Na2SO4 carryover
18. LIMITATIONS: dirty product required repeated crystallization; CaSO4 waste
19. SAFETY: SO2 toxic; lime/alkali dust
20. REPRESENTATIVE_SCOPE: Leblanc soda recovery; historical alkali manufacture
21. HISTORICAL_NOTE: black-ash treatment defined Leblanc economics until Solvay displaced it
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: demonstrates early industrial precipitation/leaching metallurgy of alkalis
23. RELATED_REACTIONS: RXN-000112, RXN-000113, RXN-000020 (NaHCO3 route to same product)
24. RELATED_MECHANISMS: none specific
25. STATUS_AND_EVIDENCE: established historically; superseded by Solvay/trona
26. REFERENCES_OR_CROSS_REFS: D036; D016

### RXN-000115 — Lead chamber process: SO2 oxidation with NO catalyst
1. RXN_ID: RXN-000115
2. NAME: Lead chamber process — SO2 oxidation to H2SO4 using NO/NO2 catalyst (historical)
3. CLASSIFICATION: inorganic; redox; homogeneous gas–liquid oxidation; historical
4. BALANCED_EQUATION: SO2(g) + NO2(g) + H2O(l) → H2SO4(l) + NO(g)   (NO reoxidized: 2NO + O2 → 2NO2, see RXN-000005)
5. REACTANTS: 1 mol SO2; 1 mol NO2; 1 mol H2O
6. PRODUCTS: 1 mol H2SO4; 1 mol NO (recycled)
7. CONDITIONS: Pb-lined chambers (~60 m long), ~60–80 °C; NO catalyst maintained by nitric acid addition
8. SOLVENT: water/nitric acid droplets in chamber gas
9. CATALYST_OR_INITIATOR: NO/NO2 gas-phase catalyst; nitrosylsulfuric acid (lead chamber acid) intermediate
10. TEMPERATURE: ~60–80 °C chambers (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: NO oxidizes to NO2 which oxidizes SO2 in aqueous nitrosylsulfuric acid; see chamber-process literature
13. KINETICS: gas–liquid mass transfer limited; chamber geometry maximizes droplet contact
14. THERMODYNAMICS: SO2 oxidation exothermic; overall favorable at low T
15. SELECTIVITY: H2SO4 product ~60–70% acid (chamber acid), later concentrated by Glover tower
16. YIELD: "not reported (unverified)" — dilute acid required tower concentration
17. SIDE_REACTIONS: NO2 slip; nitrosylsulfuric acid decomposition; Pb contamination risk
18. LIMITATIONS: dilute product, NOx emissions, lead corrosion — superseded by Contact process (RXN-000007)
19. SAFETY: SO2/NOx toxic; lead exposure; strong acid mist
20. REPRESENTATIVE_SCOPE: pre-1900 sulfuric acid plants; pyrite-roasting off-gas
21. HISTORICAL_NOTE: developed ~1746 (Roebuck); dominant until vanadium Contact catalyst (~1920)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: first continuous industrial oxidation process; enabled fertilizer/chemical industry
23. RELATED_REACTIONS: RXN-000005 (NO→NO2), RXN-000007 (Contact successor), RXN-000008
24. RELATED_MECHANISMS: gas–liquid redox; nitrosyl intermediates
25. STATUS_AND_EVIDENCE: established historically; superseded
26. REFERENCES_OR_CROSS_REFS: D036; D016 history

### RXN-000116 — Nitric acid from Chile saltpeter and sulfuric acid
1. RXN_ID: RXN-000116
2. NAME: Nitric acid manufacture from sodium nitrate + sulfuric acid (saltpeter route)
3. CLASSIFICATION: inorganic; acid metathesis; industrial/historical
4. BALANCED_EQUATION: NaNO3(s) + H2SO4(l) → NaHSO4(s) + HNO3(g)
5. REACTANTS: 1 mol NaNO3; 1 mol H2SO4
6. PRODUCTS: 1 mol HNO3 (distilled); 1 mol NaHSO4 (salt cake)
7. CONDITIONS: retort/steam-heated still; HNO3 distilled overhead at ~83 °C azeotrope
8. SOLVENT: none (molten/solid reactants)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~150–200 °C still pot (unverified)
11. PRESSURE: near-atmospheric to slight vacuum for HNO3 distillation
12. MECHANISM_LINK: acid displacement; HNO3 more volatile than H2SO4
13. KINETICS: distillation-rate limited
14. THERMODYNAMICS: HNO3 volatility (bp 83 °C) drives separation
15. SELECTIVITY: HNO3 selective; NaHSO4 residue
16. YIELD: "not reported (unverified)"; historically efficient
17. SIDE_REACTIONS: Na2SO4 formation if excess NaNO3; brown NO2 contamination if acid decomposes on heating
18. LIMITATIONS: depends on imported nitrate; Ostwald process (NH3 route) displaced it
19. SAFETY: HNO3 strong oxidizer, NO2 toxic; H2SO4 corrosive
20. REPRESENTATIVE_SCOPE: Chilean saltpeter works; laboratory preparation of dilute HNO3
21. HISTORICAL_NOTE: standard HNO3 route 19th–early 20th c. before Ostwald scaling
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: bridged nitrate fertilizer and explosives industries
23. RELATED_REACTIONS: RXN-000006 (Ostwald HNO3), RXN-000117 (arc NO route)
24. RELATED_MECHANISMS: none specific
25. STATUS_AND_EVIDENCE: established historically
26. REFERENCES_OR_CROSS_REFS: D036; D016

### RXN-000117 — Electric arc process: direct N2 + O2 oxidation to NO
1. RXN_ID: RXN-000117
2. NAME: Nitric oxide synthesis by electric-arc/thermal plasma oxidation of air
3. CLASSIFICATION: inorganic; redox; electrothermal gas reaction; historical
4. BALANCED_EQUATION: N2(g) + O2(g) ⇌ 2 NO(g)
5. REACTANTS: 1 mol N2; 1 mol O2 (air)
6. PRODUCTS: 2 mol NO (low equilibrium yield)
7. CONDITIONS: high-voltage arc or plasma; rapid quench to freeze NO before back-reaction
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: electric discharge initiates dissociation/radical chemistry
10. TEMPERATURE: ~3000 °C in arc (unverified); quench required
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: Zeldovich radical mechanism at high T; N≡N dissociation then O attack
13. KINETICS: equilibrium-limited; NO yield ~1–4% per pass typical (unverified)
14. THERMODYNAMICS: endothermic (+180.5 kJ/mol NO); high T required; equilibrium falls with falling T → quench essential
15. SELECTIVITY: NO/NO2 mix; N2O trace
16. YIELD: per-pass low; overall with recycle "not reported (unverified)"
17. SIDE_REACTIONS: NO back-decomposition to N2+O2 on slow cooling; ozone/NOx trace
18. LIMITATIONS: huge energy cost vs Haber–Ostwald route; only viable with cheap hydroelectricity historically
19. SAFETY: high voltage, ozone/NOx toxicity, UV emission
20. REPRESENTATIVE_SCOPE: Birkeland–Eyde and later arc plants (Norway)
21. HISTORICAL_NOTE: Birkeland–Eyde process 1903–1940s; demonstrated plasma chemistry industrially
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: first industrial plasma process; precursor to Ostwald economics
23. RELATED_REACTIONS: RXN-000004 (Ostwald NH3 route), RXN-000116
24. RELATED_MECHANISMS: Zeldovich mechanism (see MECH archive)
25. STATUS_AND_EVIDENCE: established historically; abandoned industrially
26. REFERENCES_OR_CROSS_REFS: D016; D029

### RXN-000118 — N2O5 preparation by NO2 oxidation
1. RXN_ID: RXN-000118
2. NAME: Dinitrogen pentoxide synthesis: NO2 oxidation over concentrated H2SO4
3. CLASSIFICATION: inorganic; redox; gas–liquid; laboratory/industrial
4. BALANCED_EQUATION: 4 NO2(g) + O2(g) → 2 N2O5(s)   (implemented as 2NO2 + O2 + H2O → N2O5 + H2O2-type pathway; net gas oxidation shown)
5. REACTANTS: 4 mol NO2; 1 mol O2
6. PRODUCTS: 2 mol N2O5 (crystalline, unstable)
7. CONDITIONS: NO2/O2 passed through concentrated H2SO4 or oleum at low T; N2O5 crystallizes
8. SOLVENT: concentrated H2SO4/oleum desiccant
9. CATALYST_OR_INITIATOR: none (acid medium)
10. TEMPERATURE: ~0 °C or below (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: NO2 dimer N2O4 oxidized to N2O5 in acid medium; nitronium chemistry
13. KINETICS: gas absorption + crystallization rate limited
14. THERMODYNAMICS: N2O5 unstable above ~0 °C, decomposes to NO2+O2; favored at low T
15. SELECTIVITY: N2O5 selective; NO2/H2O impurities
16. YIELD: "not reported (unverified)" — laboratory scale
17. SIDE_REACTIONS: N2O5 decomposition; HNO3/HNO2 contamination if water present
18. LIMITATIONS: unstable, must be stored cold/dry; explosive with organics
19. SAFETY: powerful oxidizer; N2O5 violent decomposition; H2SO4 corrosive
20. REPRESENTATIVE_SCOPE: nitration reagent prep; explosives-adjacent chemistry (no operational detail given)
21. HISTORICAL_NOTE: classic route to anhydrous nitric acid (N2O5 + H2O → 2HNO3)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: reagent in high-purity nitration; limited industrial use due to instability
23. RELATED_REACTIONS: RXN-000005 (NO2 source), RXN-000006 (HNO3)
24. RELATED_MECHANISMS: NOx acid chemistry
25. STATUS_AND_EVIDENCE: established laboratory chemistry
26. REFERENCES_OR_CROSS_REFS: inorganic chemistry texts; D036

### RXN-000119 — Anthraquinone process: hydrogen peroxide synthesis (net)
1. RXN_ID: RXN-000119
2. NAME: Hydrogen peroxide manufacture by anthraquinone auto-oxidation (net)
3. CLASSIFICATION: inorganic; industrial redox; catalytic shuttle process
4. BALANCED_EQUATION: H2(g) + O2(g) → H2O2(l)   (net; implemented via anthraquinone ⇌ anthrahydroquinone hydrogenation/oxidation loop)
5. REACTANTS: 1 mol H2; 1 mol O2 (air)
6. PRODUCTS: 1 mol H2O2 (aqueous, ~30–70 wt%)
7. CONDITIONS: two-step loop: (a) H2 + anthraquinone → anthrahydroquinone (Ni/Pd catalyst); (b) anthrahydroquinone + O2 → H2O2 + anthraquinone; solvent = organic (alkylated anthraquinone in hydrocarbon solvent)
8. SOLVENT: organic working solvent (e.g., alkylbenzene mixture, unverified)
9. CATALYST_OR_INITIATOR: Ni or Pd hydrogenation catalyst; anthraquinone carrier is stoichiometric shuttle not catalyst
10. TEMPERATURE: hydrogenation ~30–50 °C; oxidation ~30–50 °C (unverified)
11. PRESSURE: H2 at several bar (unverified)
12. MECHANISM_LINK: quinone/hydroquinone redox shuttle; autoxidation radical chain on working solution
13. KINETICS: mass-transfer limited in both steps; anthraquinone degradation limits cycle life
14. THERMODYNAMICS: H2+O2→H2O2 ΔG° ≈ +116 kJ/mol — unfavorable direct; quinone shuttle makes it feasible
15. SELECTIVITY: H2O2 selective; H2O/byproducts from over-reduction; anthraquinone degradation products
16. YIELD: selectivity to H2O2 ~95–99% on H2 (unverified figure); product ~50–70 wt%
17. SIDE_REACTIONS: anthraquinone degradation (taints product, requires purge); water formation; direct H2+O2 explosion risk managed by phase separation
18. LIMITATIONS: solvent loop complexity; product limited to ~70% (higher needs distillation/extraction); energy for H2
19. SAFETY: H2/O2 explosive mixture; concentrated H2O2 strong oxidizer; organic solvent flammability
20. REPRESENTATIVE_SCOPE: all large-scale H2O2 plants since 1940s–50s
21. HISTORICAL_NOTE: Riedl–Pfleiderer anthraquinone process ~1939 (IG Farben); replaced electrolytic H2O2
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: sole route to commodity H2O2; bleach, pulp, wastewater, rocket oxidizer
23. RELATED_REACTIONS: RXN-000027 (H2O2 decomposition), RXN-000036 (Fenton)
24. RELATED_MECHANISMS: quinone redox; autoxidation chains
25. STATUS_AND_EVIDENCE: established; dominant industrial process
26. REFERENCES_OR_CROSS_REFS: D036; Ullmann's "Hydrogen peroxide"

### RXN-000120 — Chlor-alkali: diaphragm cell electrolysis of brine
1. RXN_ID: RXN-000120
2. NAME: Diaphragm-cell chlor-alkali process: 2NaCl + 2H2O → 2NaOH + H2 + Cl2
3. CLASSIFICATION: inorganic; electrolysis; industrial redox
4. BALANCED_EQUATION: 2 NaCl(aq) + 2 H2O(l) → 2 NaOH(aq) + H2(g) + Cl2(g)   (anode: 2Cl− → Cl2 + 2e−; cathode: 2H2O + 2e− → H2 + 2OH−)
5. REACTANTS: 2 mol NaCl; 2 mol H2O
6. PRODUCTS: 2 mol NaOH (~11–12 wt% cell liquor); 1 mol H2; 1 mol Cl2
7. CONDITIONS: porous diaphragm (asbestos historically, now polymer) separates anolyte/catholyte; catholyte recirculated to maintain OH− gradient
8. SOLVENT: aqueous NaCl brine + NaOH catholyte
9. CATALYST_OR_INITIATOR: none; dimensionally stable anodes (DSA: RuO2/IrO2 on Ti) replace graphite
10. TEMPERATURE: ~80–90 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: membrane/diaphragm transport limits OH− back-migration; see chlor-alkali electrochemistry
13. KINETICS: current efficiency ~90–95% (unverified); voltage ~3 V per cell
14. THERMODYNAMICS: E°cell ≈ +2.17 V for NaCl electrolysis to NaOH/H2/Cl2 at standard state
15. SELECTIVITY: Cl2 and NaOH selective; O2 small at anode; H2 at cathode
16. YIELD: current efficiency ~90–96% typical (unverified)
17. SIDE_REACTIONS: OH− migration to anode → O2 + chlorate formation; NaCl carryover in NaOH (~15%)
18. LIMITATIONS: dilute NaOH product needs multi-effect evaporation; asbestos phase-out; membrane cells (RXN-000121) displaced diaphragm for high-purity NaOH
19. SAFETY: Cl2 toxic/oxidizer; H2 explosive; asbestos legacy hazard; mercury not used
20. REPRESENTATIVE_SCOPE: chlor-alkali plants worldwide; pulp/paper, PVC, bleach demand
21. HISTORICAL_NOTE: Castner–Kellner mercury cell (1892) → diaphragm (early 1900s) → membrane (1970s+)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: largest electrolytic chemical process; co-produces Cl2, H2, NaOH
23. RELATED_REACTIONS: RXN-000009 (generic), RXN-000121 (membrane), RXN-000122 (mercury cell)
24. RELATED_MECHANISMS: aqueous electrolysis; electrode kinetics
25. STATUS_AND_EVIDENCE: established; still ~large share of global Cl2/NaOH
26. REFERENCES_OR_CROSS_REFS: D028 electrochemistry; D036

### RXN-000121 — Chlor-alkali: membrane cell electrolysis of brine
1. RXN_ID: RXN-000121
2. NAME: Membrane-cell chlor-alkali: 2NaCl + 2H2O → 2NaOH + H2 + Cl2 (Nafion separator)
3. CLASSIFICATION: inorganic; electrolysis; industrial redox
4. BALANCED_EQUATION: 2 NaCl(aq) + 2 H2O(l) → 2 NaOH(aq) + H2(g) + Cl2(g)   (anode: 2Cl− → Cl2 + 2e−; cathode: 2H2O + 2e− → H2 + 2OH−; Na+ crosses perfluorinated cation membrane)
5. REACTANTS: 2 mol NaCl (membrane-grade brine, low hardness); 2 mol H2O
6. PRODUCTS: 2 mol NaOH (~32 wt% direct); 1 mol H2; 1 mol Cl2
7. CONDITIONS: perfluorosulfonic acid cation-exchange membrane (e.g., Nafion-type); anolyte acidic (pH ~2), catholyte ~32% NaOH
8. SOLVENT: aqueous brine
9. CATALYST_OR_INITIATOR: DSA-coated Ti anodes; cathodes Ni/activated Ni or Raney-type (unverified)
10. TEMPERATURE: ~85–90 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: cation-selective membrane blocks OH−/Cl− crossover; transport through hydrated sulfonic acid channels
13. KINETICS: current efficiency ~96–98% (unverified); voltage ~3.0–3.3 V/cell
14. THERMODYNAMICS: same overall as RXN-000120; lower parasitic losses
15. SELECTIVITY: NaOH purity high (low NaCl ~50–100 ppm typical, unverified); Cl2 high purity
16. YIELD: current efficiency >96% typical (unverified)
17. SIDE_REACTIONS: trace Cl2 crossover to cathode → chlorate/hypochlorite; membrane fouling by Ca/Mg if brine not pretreated
18. LIMITATIONS: membrane cost and poisoning sensitivity; requires high-purity brine; O2 at anode small
19. SAFETY: Cl2 toxic; H2 flammable; membrane degradation by oxidants; HF risk if membrane attacked
20. REPRESENTATIVE_SCOPE: dominant modern chlor-alkali technology; food-grade NaOH
21. HISTORICAL_NOTE: commercialized 1970s–80s (Dupont membrane); >dominant share by 2000s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: enables high-purity NaOH and low-energy Cl2; backbone of chlor-alkali industry
23. RELATED_REACTIONS: RXN-000009, RXN-000120, RXN-000122
24. RELATED_MECHANISMS: ion-exchange membrane transport; DSA electrocatalysis
25. STATUS_AND_EVIDENCE: established; current best-available technology
26. REFERENCES_OR_CROSS_REFS: D028; D036; membrane literature

### RXN-000122 — Mercury-cell chlor-alkali: sodium amalgam decomposition
1. RXN_ID: RXN-000122
2. NAME: Castner–Kellner mercury-cell process: Na amalgam + water → NaOH + H2 + Hg
3. CLASSIFICATION: inorganic; electrolysis; industrial redox; historical
4. BALANCED_EQUATION: 2 Na(Hg)(l) + 2 H2O(l) → 2 NaOH(aq) + H2(g) + 2 Hg(l)   (cell step: Na+ + e− → Na(Hg); anode: 2Cl− → Cl2 + 2e−)
5. REACTANTS: 2 mol Na amalgam (Na dissolved in Hg); 2 mol H2O
6. PRODUCTS: 2 mol NaOH (~50% NaOH product possible); 1 mol H2; 2 mol Hg (recycled to cell)
7. CONDITIONS: mercury cathode flowing film; amalgam decomposed in separate "decomposer" with graphite/iron grids; brine anolyte acidic by Cl2 hydrolysis
8. SOLVENT: brine (cell); water (decomposer)
9. CATALYST_OR_INITIATOR: mercury liquid cathode; DSA-type or graphite anodes historically
10. TEMPERATURE: ~80 °C cell; ambient–60 °C decomposer (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: Na amalgam is strong reductant; water decomposition on graphite surfaces in decomposer
13. KINETICS: fast amalgam–water reaction; mercury recycle loop
14. THERMODYNAMICS: Na(Hg) oxidation by water highly favorable
15. SELECTIVITY: NaOH very pure historically; Cl2 separate
16. YIELD: "not reported (unverified)"; mercury losses historically significant
17. SIDE_REACTIONS: Hg volatilization/dissolution into products; chlor-alkali brine impurities
18. LIMITATIONS: mercury emissions (Minamata disaster driver); being phased out globally under mercury treaties
19. SAFETY: mercury neurotoxin vapor; Cl2/H2 hazards; historical environmental catastrophe
20. REPRESENTATIVE_SCOPE: chlor-alkali plants 1890s–2010s; Castner–Kellner caustic soda
21. HISTORICAL_NOTE: Castner–Kellner 1892; mercury cell dominated until membrane displacement post-2000
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: produced high-purity NaOH/Cl2; environmental legacy drives mercury-cell bans
23. RELATED_REACTIONS: RXN-000009, RXN-000120, RXN-000121, RXN-000021 (alkali+water analog)
24. RELATED_MECHANISMS: liquid-metal cathode electrochemistry
25. STATUS_AND_EVIDENCE: established historically; phase-out in progress
26. REFERENCES_OR_CROSS_REFS: D028; D093 safety; environmental mercury literature

### RXN-000123 — Dow process: calcium carbide nitridation
1. RXN_ID: RXN-000123
2. NAME: Calcium carbide process (Frank–Caro/Dow): CaC2 + N2 → CaCN2 + C
3. CLASSIFICATION: inorganic; high-T solid-state; nitrogen fixation; historical/industrial
4. BALANCED_EQUATION: CaC2(s) + N2(g) → CaCN2(s) + C(s)
5. REACTANTS: 1 mol CaC2; 1 mol N2
6. PRODUCTS: 1 mol calcium cyanamide (CaCN2); 1 mol carbon
7. CONDITIONS: electric resistance furnace, ~1000 °C; N2 gas flow through molten CaC2/C mixture
8. SOLVENT: none (molten salt/solid)
9. CATALYST_OR_INITIATOR: none; electrical heating
10. TEMPERATURE: ~1000–1100 °C (unverified)
11. PRESSURE: near-atmospheric N2
12. MECHANISM_LINK: N≡N activation at molten carbide surface; carbide nitrogenation
13. KINETICS: furnace residence time; N2 mass transfer into melt
14. THERMODYNAMICS: endothermic overall; driven by furnace T and N2 stripping
15. SELECTIVITY: CaCN2 selective; unreacted CaC2 recycled; CaO traces from moisture
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: CaO formation from moisture (CaC2 + H2O → C2H2 + CaO, see RXN-000103); cyanamide further N addition minor
18. LIMITATIONS: energy-intensive; carbide feedstock; largely displaced by Haber–Bosch for NH3
19. SAFETY: CaC2 generates flammable C2H2 with water; furnace hazards; N2 asphyxiant
20. REPRESENTATIVE_SCOPE: cyanamide fertilizer plants (early 20th c.); also cyanide chemistry feedstock
21. HISTORICAL_NOTE: Frank–Caro process 1898–1901; Dow improvements; pre-Haber nitrogen fixation
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historic fixed-nitrogen route; CaCN2 still used as fertilizer/thiourea precursor
23. RELATED_REACTIONS: RXN-000103 (CaC2 manufacture), RXN-000124 (cyanamide hydrolysis), RXN-000003 (Haber successor)
24. RELATED_MECHANISMS: solid-state nitridation
25. STATUS_AND_EVIDENCE: established historically; niche current use
26. REFERENCES_OR_CROSS_REFS: D036; D016

### RXN-000124 — Calcium cyanamide hydrolysis to ammonia (Frank–Caro/Dow)
1. RXN_ID: RXN-000124
2. NAME: Hydrolysis of calcium cyanamide: CaCN2 + 3H2O → CaCO3 + 2NH3
3. CLASSIFICATION: inorganic; hydrolysis; nitrogen release
4. BALANCED_EQUATION: CaCN2(s) + 3 H2O(l) → CaCO3(s) + 2 NH3(g)
5. REACTANTS: 1 mol CaCN2; 3 mol H2O
6. PRODUCTS: 1 mol CaCO3 (lime/limestone, soil amendment); 2 mol NH3
7. CONDITIONS: steam/water treatment; lime-superphosphate co-granulation common for fertilizer
8. SOLVENT: water
9. CATALYST_OR_INITIATOR: none; steam aids hydrolysis
10. TEMPERATURE: ~80–100 °C (unverified)
11. PRESSURE: near-atmospheric; NH3 stripped
12. MECHANISM_LINK: cyanamide anion protonation → urea-like intermediate → NH3 + carbonate
13. KINETICS: hydrolysis rate depends on particle size/steam
14. THERMODYNAMICS: exothermic hydrolysis; NH3 volatility drives completion
15. SELECTIVITY: NH3 selective; residual cyanamide hydrolyzes further to urea trace (unverified)
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: partial hydrolysis to urea intermediate; Ca(OH)2 intermediate before carbonation
18. LIMITATIONS: lower N content than urea/ammonium fertilizers; slower soil release
19. SAFETY: NH3 toxic; cyanamide dust irritant; CaCN2 moisture-sensitive
20. REPRESENTATIVE_SCOPE: cyanamide fertilizer; historical NH3 source pre-Haber
21. HISTORICAL_NOTE: Frank–Caro fertilizer process early 1900s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: fixed-N fertilizer; also route to thiourea, guanidine chemistry
23. RELATED_REACTIONS: RXN-000123 (CaCN2 formation), RXN-000108 (urea route)
24. RELATED_MECHANISMS: hydrolysis of NCN²⁻ anion
25. STATUS_AND_EVIDENCE: established historically
26. REFERENCES_OR_CROSS_REFS: D036; fertilizer chemistry references

### RXN-000125 — Castner–Kellner molten-salt electrolysis (sodium production)
1. RXN_ID: RXN-000125
2. NAME: Castner–Kellner process: molten NaCl electrolysis to sodium metal
3. CLASSIFICATION: inorganic; electrolysis; industrial redox; historical
4. BALANCED_EQUATION: 2 NaCl(l) → 2 Na(l) + Cl2(g)   (Na2CO3 flux added to lower melting point to ~600 °C; Na then reacts 2Na + 2H2O → 2NaOH + H2 downstream)
5. REACTANTS: 2 mol NaCl (molten); Na2CO3 flux (not consumed)
6. PRODUCTS: 2 mol Na(l); 1 mol Cl2(g)
7. CONDITIONS: Downs-type cell variant; Na2CO3 (~? wt%) depresses mp of NaCl (~801 °C → ~600 °C, unverified)
8. SOLVENT: molten NaCl/Na2CO3 mixture
9. CATALYST_OR_INITIATOR: none; iron/steel cathode collects Na
10. TEMPERATURE: ~600 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: molten-salt electrolysis; Na+ reduction at cathode, Cl− oxidation at anode
13. KINETICS: current-limited; Na coalescence and separation
14. THERMODYNAMICS: NaCl electrolysis E° ≈ +3.0 V; energy-intensive
15. SELECTIVITY: Na and Cl2 selective; Na2CO3 flux inert
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: Na vapor loss; Cl2 dissolution; carbonate decomposition trace
18. LIMITATIONS: high energy; Na reactivity downstream; largely replaced by Down's cell (RXN-000164) and membrane chlor-alkali for NaOH
19. SAFETY: molten Na explodes with water; Cl2 toxic; high T/voltage
20. REPRESENTATIVE_SCOPE: Castner–Kellner caustic soda works; early sodium metal production
21. HISTORICAL_NOTE: Castner–Kellner 1890s; integrated NaOH/Cl2 manufacture via amalgam (RXN-000122)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: enabled chlor-alkali industry before membrane cells
23. RELATED_REACTIONS: RXN-000122 (amalgam route), RXN-000164 (Downs Na cell), RXN-000021
24. RELATED_MECHANISMS: molten electrolysis
25. STATUS_AND_EVIDENCE: established historically
26. REFERENCES_OR_CROSS_REFS: D028; D036

### RXN-000126 — Hargreaves process: salt cake from SO2 oxidation
1. RXN_ID: RXN-000126
2. NAME: Hargreaves process — NaCl + SO2 + O2 + H2O → Na2SO4 + HCl
3. CLASSIFICATION: inorganic; industrial redox; acid manufacture; historical
4. BALANCED_EQUATION: 4 NaCl(s) + 2 SO2(g) + O2(g) + 2 H2O(l) → 2 Na2SO4(s) + 4 HCl(g)
5. REACTANTS: 4 mol NaCl; 2 mol SO2; 1 mol O2; 2 mol H2O
6. PRODUCTS: 2 mol Na2SO4 (salt cake); 4 mol HCl (absorbed)
7. CONDITIONS: heated salt bed, SO2/air/water vapor passed through; ~600 °C (unverified)
8. SOLVENT: none (solid bed, gas reactants)
9. CATALYST_OR_INITIATOR: none; possibly metal oxide promoters (unverified)
10. TEMPERATURE: ~500–600 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: SO2 oxidized by O2 in presence of NaCl/water to sulfate; chloride displaced as HCl
13. KINETICS: gas–solid bed reaction; water balance critical
14. THERMODYNAMICS: overall exothermic; HCl volatilization drives
15. SELECTIVITY: Na2SO4 and HCl selective; NaHSO4 intermediate possible
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: Na2S2O3/Na2SO3 impurities; unreacted SO2 slip
18. LIMITATIONS: superseded by Mannheim furnace (RXN-000127) and modern HCl (H2 byproduct of chlor-alkali)
19. SAFETY: SO2/HCl toxic gases; high T; corrosion
20. REPRESENTATIVE_SCOPE: HCl production coupled to salt-cake for alkali recovery; pyrite off-gas use
21. HISTORICAL_NOTE: Hargreaves 1870s; used where cheap SO2 available
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: integrated HCl + sulfate chemistry; precursor to Cl–S balance processes
23. RELATED_REACTIONS: RXN-000127 (salt-cake conversion), RXN-000112 (H2SO4 route), RXN-000007 (SO2 oxidation)
24. RELATED_MECHANISMS: gas–solid oxidation/metathesis
25. STATUS_AND_EVIDENCE: established historically; superseded
26. REFERENCES_OR_CROSS_REFS: D036; D016

### RXN-000127 — Salt-cake furnace: NaCl + NaHSO4 → Na2SO4 + HCl
1. RXN_ID: RXN-000127
2. NAME: Mannheim furnace / salt-cake conversion: NaCl + NaHSO4 → Na2SO4 + HCl(g)
3. CLASSIFICATION: inorganic; industrial acid manufacture; high-T metathesis
4. BALANCED_EQUATION: NaCl(s) + NaHSO4(s) → Na2SO4(s) + HCl(g)
5. REACTANTS: 1 mol NaCl; 1 mol NaHSO4 (from first-stage H2SO4 acidulation, RXN-000112)
6. PRODUCTS: 1 mol Na2SO4 (salt cake); 1 mol HCl gas
7. CONDITIONS: reverberatory/muffle furnace ~600–700 °C; HCl evolved and absorbed
8. SOLVENT: none (solid reactants, gas product)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~600–700 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: high-T acid displacement; HCl volatility drives
13. KINETICS: batch/continuous furnace; gas evolution
14. THERMODYNAMICS: HCl gas evolution favors completion
15. SELECTIVITY: Na2SO4 and HCl selective
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: residual NaCl/NaHSO4 recycle; Na2S2O3 trace impurities
18. LIMITATIONS: furnace operation; largely displaced by direct H2SO4 + NaCl (RXN-000112) and chlor-alkali HCl
19. SAFETY: HCl corrosive/toxic; SO2/Na2S impurities possible; furnace hazards
20. REPRESENTATIVE_SCOPE: Leblanc and Mannheim HCl plants; salt-cake for soda recovery
21. HISTORICAL_NOTE: Mannheim process 1850s–; standard HCl route for ~150 years
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: produced HCl and salt cake for alkali industry
23. RELATED_REACTIONS: RXN-000112 (first stage), RXN-000126 (Hargreaves alternative)
24. RELATED_MECHANISMS: none specific
25. STATUS_AND_EVIDENCE: established historically
26. REFERENCES_OR_CROSS_REFS: D036; D016

### RXN-000128 — Hydrofluoric acid production: fluorspar + sulfuric acid
1. RXN_ID: RXN-000128
2. NAME: Hydrofluoric acid manufacture: CaF2 + H2SO4 → CaSO4 + 2 HF(g)
3. CLASSIFICATION: inorganic; acid manufacture; industrial
4. BALANCED_EQUATION: CaF2(s) + H2SO4(l) → CaSO4(s) + 2 HF(g)
5. REACTANTS: 1 mol CaF2 (fluorspar concentrate); 1 mol H2SO4
6. PRODUCTS: 2 mol HF gas (absorbed in water → aqueous HF); 1 mol CaSO4 (waste)
7. CONDITIONS: heated reactor/rotary kiln ~200–300 °C; HF evolved and absorbed in water
8. SOLVENT: none (solid/liquid reactants); aqueous HF product
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~200–300 °C reaction (unverified)
11. PRESSURE: near-atmospheric; slight negative to draw HF
12. MECHANISM_LINK: acid displacement; HF volatility (bp 19.5 °C) drives
13. KINETICS: gas evolution rate; HF absorption mass transfer
14. THERMODYNAMICS: HF formation favorable; H2SO4 nonvolatile fixes reaction
15. SELECTIVITY: HF selective; SiF4/H2SiF6 impurities from silica in fluorspar
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: SiF4/H2SiF6 from SiO2 impurity; H2SO4 decomposition trace SO3
18. LIMITATIONS: HF extreme toxicity/corrosivity limits materials; fluorspar supply
19. SAFETY: HF causes severe deep burns, systemic fluoride toxicity; CaSO4 dust; H2SO4
20. REPRESENTATIVE_SCOPE: HF for fluorochemicals, aluminum fluoride, uranium processing
21. HISTORICAL_NOTE: standard route since 19th c.; still dominant
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: feeds fluoropolymer, refrigerant, AlF3, nuclear fuel chains
23. RELATED_REACTIONS: RXN-000167 (F2 from HF electrolysis)
24. RELATED_MECHANISMS: none specific
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; safety literature D093

### RXN-000129 — Wet-process phosphoric acid: rock acidulation
1. RXN_ID: RXN-000129
2. NAME: Wet-process phosphoric acid: apatite + sulfuric acid → H3PO4 + gypsum
3. CLASSIFICATION: inorganic; industrial acid manufacture; fertilizer feedstock
4. BALANCED_EQUATION: Ca3(PO4)2(s) + 3 H2SO4(l) + 6 H2O(l) → 2 H3PO4(aq) + 3 CaSO4·2H2O(s)
5. REACTANTS: 1 mol Ca3(PO4)2 (fluorapatite Ca5(PO4)3F variant; written simplified); 3 mol H2SO4; 6 mol H2O
6. PRODUCTS: 2 mol H3PO4 (~28–32% P2O5); 3 mol gypsum (CaSO4·2H2O)
7. CONDITIONS: dihydrate process ~70–80 °C; hemihydrate variant ~90–100 °C (unverified)
8. SOLVENT: aqueous sulfuric acid slurry
9. CATALYST_OR_INITIATOR: fluoride complexation aids dissolution (unverified detail)
10. TEMPERATURE: 70–100 °C depending on hydrate mode (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: acid dissolution of apatite lattice; CaSO4 crystallization drives equilibrium
13. KINETICS: solid–liquid; filtration of gypsum cake limits throughput
14. THERMODYNAMICS: strongly exothermic acid dissolution; gypsum precipitation removes Ca2+
15. SELECTIVITY: H3PO4 selective; HF/SiF4 byproduct gases; organic impurities from rock
16. YIELD: ~95%+ P2O5 recovery typical (unverified)
17. SIDE_REACTIONS: HF evolution (reacts to H2SiF6); residual sulfate in acid (~1–3%); metal impurities (Fe, Al)
18. LIMITATIONS: product is wet-process grade — requires purification for food/pharma; gypsum waste
19. SAFETY: H2SO4/H3PO4 corrosive; HF gas hazard; dust
20. REPRESENTATIVE_SCOPE: all wet-process phosphoric acid plants; superphosphate/P2O5 feed
21. HISTORICAL_NOTE: wet process dominant since ~1900 for fertilizer phosphates
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ~90% of phosphoric acid is wet-process; fertilizer backbone
23. RELATED_REACTIONS: RXN-000130 (thermal route), RXN-000132 (superphosphate), RXN-000131 (gypsum dehydration)
24. RELATED_MECHANISMS: acid–solid metathesis; crystallization
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; fertilizer chemistry

### RXN-000130 — Thermal phosphoric acid: elemental phosphorus route
1. RXN_ID: RXN-000130
2. NAME: Thermal phosphoric acid: P4 combustion → P4O10 hydration → H3PO4
3. CLASSIFICATION: inorganic; industrial oxidation + hydration
4. BALANCED_EQUATION: P4(s) + 5 O2(g) + 6 H2O(l) → 4 H3PO4(l)   (steps: P4 + 5O2 → P4O10; P4O10 + 6H2O → 4H3PO4)
5. REACTANTS: 1 mol P4 (white/yellow phosphorus); 5 mol O2; 6 mol H2O
6. PRODUCTS: 4 mol H3PO4 (food/feed/technical grade, high purity)
7. CONDITIONS: P4 burned in excess air to P4O10; hydrated in water; high-purity variant uses purified P4O10
8. SOLVENT: water (hydration)
9. CATALYST_OR_INITIATOR: none; combustion chamber design
10. TEMPERATURE: combustion ~3000 °C flame zone (unverified); hydration ~80–100 °C
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: P4 oxidation to P4O10 cage; hydration of P–O–P anhydride
13. KINETICS: combustion fast; hydration mass-transfer limited
14. THERMODYNAMICS: P4 combustion strongly exothermic; hydration favorable
15. SELECTIVITY: H3PO4 selective; P4O10 mist/phosphorus oxides (P4O6) impurities controlled
16. YIELD: "not reported (unverified)" — continuous process
17. SIDE_REACTIONS: P4O6 formation if O2 deficient; acid mist carryover
18. LIMITATIONS: energy- and phosphorus-intensive; only ~10% of H3PO4 market; elemental P hazardous feedstock
19. SAFETY: white P pyrophoric/toxic; P4O10 violently hygroscopic; strong acid
20. REPRESENTATIVE_SCOPE: food-grade phosphoric acid; high-purity technical acid
21. HISTORICAL_NOTE: original industrial route; wet process took volume share mid-20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: produces highest-purity phosphoric acid for food/pharma
23. RELATED_REACTIONS: RXN-000129 (wet route), RXN-000132 (superphosphate uses either acid)
24. RELATED_MECHANISMS: combustion + hydration
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; phosphorus chemistry

### RXN-000131 — Gypsum calcination to plaster of Paris
1. RXN_ID: RXN-000131
2. NAME: Gypsum dehydration: CaSO4·2H2O → CaSO4·0.5H2O + 1.5 H2O (plaster of Paris)
3. CLASSIFICATION: inorganic; thermal decomposition; building material
4. BALANCED_EQUATION: 2 CaSO4·2H2O(s) → 2 CaSO4·0.5H2O(s) + 3 H2O(g)   (equivalently CaSO4·2H2O → CaSO4·½H2O + 1½H2O)
5. REACTANTS: 2 mol gypsum (CaSO4·2H2O)
6. PRODUCTS: 2 mol hemihydrate (plaster of Paris); 3 mol water vapor
7. CONDITIONS: kettle/mill calcination ~120–180 °C; controlled to hemihydrate not anhydrite
8. SOLVENT: none (solid)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~120–180 °C (unverified); >200 °C risks anhydrite formation
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: stepwise dehydration: dihydrate → hemihydrate (~150 °C) → anhydrite (>200 °C, slow rehydration)
13. KINETICS: solid-state dehydration; grinding aids; rehydration on setting
14. THERMODYNAMICS: endothermic dehydration; hemihydrate metastable
15. SELECTIVITY: hemihydrate selective in narrow T window; over-calcination gives insoluble anhydrite
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: anhydrite formation if overheated; soluble anhydrite minor
18. LIMITATIONS: temperature window narrow; product must be ground/milled
19. SAFETY: dust respirable; CaSO4 low toxicity
20. REPRESENTATIVE_SCOPE: plaster, drywall, dental cast, pottery molds
21. HISTORICAL_NOTE: plaster of Paris known since antiquity; industrial calcination 19th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: building materials; also byproduct gypsum from wet-process acid (RXN-000129)
23. RELATED_REACTIONS: RXN-000129 (gypsum source), RXN-000013 (analogous carbonate calcination)
24. RELATED_MECHANISMS: solid-state dehydration
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D039 materials; construction references

### RXN-000132 — Superphosphate manufacture: acidulation of phosphate rock
1. RXN_ID: RXN-000132
2. NAME: Single superphosphate: apatite + sulfuric acid → monocalcium phosphate + gypsum
3. CLASSIFICATION: inorganic; industrial fertilizer manufacture
4. BALANCED_EQUATION: Ca3(PO4)2(s) + 2 H2SO4(l) → Ca(H2PO4)2(s) + 2 CaSO4(s)   (with hydration water → CaSO4·2H2O)
5. REACTANTS: 1 mol Ca3(PO4)2; 2 mol H2SO4; water
6. PRODUCTS: 1 mol monocalcium phosphate Ca(H2PO4)2 (plant-available P); 2 mol CaSO4 (gypsum filler)
7. CONDITIONS: batch/continuous acidulation; ~100 °C (unverified); product "superphosphate" ~16–20% P2O5
8. SOLVENT: aqueous acid slurry
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~80–100 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: acid dissolution then CaSO4 precipitation; H2PO4− remains soluble/available
13. KINETICS: solid–liquid; mixing critical; setting time matters
14. THERMODYNAMICS: exothermic; CaSO4 precipitation drives phosphate release
15. SELECTIVITY: Ca(H2PO4)2 selective; residual free acid controlled
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: excess acid → free phosphoric acid in product; CaHPO4 if under-acidulated
18. LIMITATIONS: low analysis (~18% P2OO5) vs triple superphosphate (TSP uses phosphoric acid directly)
19. SAFETY: H2SO4/H3PO4 corrosive; dust; fluoride byproducts minor
20. REPRESENTATIVE_SCOPE: SSP fertilizer; triple superphosphate (TSP) variant uses H3PO4 + rock → Ca(H2PO4)2
21. HISTORICAL_NOTE: superphosphate = first chemical fertilizer (Lawes, 1840s)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: basis of phosphate fertilizer industry
23. RELATED_REACTIONS: RXN-000129 (H3PO4 source), RXN-000131 (gypsum product)
24. RELATED_MECHANISMS: acid metathesis + precipitation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; agronomy references

### RXN-000133 — Slaking of quicklime
1. RXN_ID: RXN-000133
2. NAME: Lime slaking: CaO + H2O → Ca(OH)2 (exothermic)
3. CLASSIFICATION: inorganic; hydration; industrial
4. BALANCED_EQUATION: CaO(s) + H2O(l) → Ca(OH)2(s)   (ΔH° ≈ −65 kJ/mol)
5. REACTANTS: 1 mol CaO; 1 mol H2O
6. PRODUCTS: 1 mol calcium hydroxide (hydrated lime)
7. CONDITIONS: controlled water addition to quicklime; ~exothermic, temperature controlled
8. SOLVENT: water
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: adiabatic rise to ~90–100 °C in practice (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: hydration of CaO lattice; steam evolution at high water ratios
13. KINETICS: fast but controllable; overheating risks "dead-burned" product
14. THERMODYNAMICS: strongly exothermic; ΔG° ≈ −58 kJ/mol at 25 °C
15. SELECTIVITY: Ca(OH)2 selective; unreacted CaO if under-slaked
16. YIELD: quantitative
17. SIDE_REACTIONS: Ca(OH)2 carbonation if exposed to CO2 air (RXN-000134); steam generation
18. LIMITATIONS: heat management; dust; Ca(OH)2 lower reactivity than CaO
19. SAFETY: CaO/Ca(OH)2 caustic; steam burn; dust
20. REPRESENTATIVE_SCOPE: construction lime, Solvay process (RXN-000111), flue-gas desulfurization sorbent
21. HISTORICAL_NOTE: oldest chemical processing step; mortar/limestone cycle since antiquity
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: converts calcined lime to usable alkali; FGD sorbent
23. RELATED_REACTIONS: RXN-000013 (CaO production), RXN-000134 (carbonation), RXN-000035 (softening)
24. RELATED_MECHANISMS: hydration kinetics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; building materials references

### RXN-000134 — Carbonation of lime (mortar hardening / Ca-cycle closure)
1. RXN_ID: RXN-000134
2. NAME: Carbonation of calcium hydroxide: Ca(OH)2 + CO2 → CaCO3 + H2O
3. CLASSIFICATION: inorganic; acid–base; atmospheric chemistry
4. BALANCED_EQUATION: Ca(OH)2(s) + CO2(g) → CaCO3(s) + H2O(l)
5. REACTANTS: 1 mol Ca(OH)2; 1 mol CO2
6. PRODUCTS: 1 mol CaCO3; 1 mol H2O
7. CONDITIONS: air/CO2 exposure; mortar/plaster setting; aqueous suspension for sorbents
8. SOLVENT: water film / suspension
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ambient typical
11. PRESSURE: ~CO2 partial pressure of air (~0.04%) or enriched
12. MECHANISM_LINK: CO2 hydration to H2CO3 → carbonic acid neutralizes Ca(OH)2; CaCO3 precipitation
13. KINETICS: slow in air (months–years for mortar); fast in suspension/FGD
14. THERMODYNAMICS: strongly favorable; ΔG° ≈ −74 kJ/mol at 25 °C
15. SELECTIVITY: CaCO3 selective; Ca(HCO3)2 forms only in excess CO3²−/high CO2 water
16. YIELD: quantitative over time
17. SIDE_REACTIONS: surface CaCO3 passivation slows further carbonation; Mg analogues in dolomitic lime
18. LIMITATIONS: slow solid-state kinetics; product layer blocks CO2 ingress
19. SAFETY: Ca(OH)2 caustic; CO2 asphyxiant in confined spaces
20. REPRESENTATIVE_SCOPE: lime mortar/plaster hardening; FGD sorbent utilization; ocean alkalinity
21. HISTORICAL_NOTE: mechanism of lime mortar strength since Roman times
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: closes CaO–Ca(OH)2–CaCO3 cycle; carbon sequestration relevant
23. RELATED_REACTIONS: RXN-000133 (slaking), RXN-000013 (reverse calcination), RXN-000035
24. RELATED_MECHANISMS: carbonic acid neutralization; precipitation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; atmospheric chemistry refs

## B. Hydrogen and syngas chemistry

### RXN-000135 — Methane partial oxidation (POX) to syngas
1. RXN_ID: RXN-000135
2. NAME: Partial oxidation of methane: CH4 + ½O2 → CO + 2 H2
3. CLASSIFICATION: inorganic; industrial gas-phase partial oxidation
4. BALANCED_EQUATION: 2 CH4(g) + O2(g) → 2 CO(g) + 4 H2(g)
5. REACTANTS: 2 mol CH4; 1 mol O2 (substoichiometric for combustion)
6. PRODUCTS: 2 mol CO; 4 mol H2
7. CONDITIONS: non-catalytic or Ni-catalyzed; autothermal with steam optional; ~1200–1500 °C non-catalytic (unverified)
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: Ni-based catalyst for catalytic POX; flame for non-catalytic
10. TEMPERATURE: ~800–1500 °C depending on variant (unverified)
11. PRESSURE: ~20–70 bar typical industrial (unverified)
12. MECHANISM_LINK: radical oxidation at high T; partial oxidation regime before full combustion
13. KINETICS: fast; heat balance sets product distribution
14. THERMODYNAMICS: exothermic; CO + H2 favored at high T, low O2
15. SELECTIVITY: syngas selective; CO2/ soot byproducts if O2 too high/low
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: full combustion to CO2+H2O; soot (carbon) deposition; CH4 slip
18. LIMITATIONS: heat integration; O2 supply (ASU) cost; product needs WGS conditioning
19. SAFETY: H2/CO flammable/toxic; high T; O2-enriched oxidizer
20. REPRESENTATIVE_SCOPE: gas-to-liquids, ammonia feed, H2 production
21. HISTORICAL_NOTE: POX commercialized mid-20th c. for syngas
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: syngas route for heavy feedstocks (resid, coal slurry)
23. RELATED_REACTIONS: RXN-000095 (SMR), RXN-000141 (dry reforming), RXN-000146 (RWGS)
24. RELATED_MECHANISMS: radical oxidation; reforming chemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; gasification literature

### RXN-000136 — Coal/char steam gasification
1. RXN_ID: RXN-000136
2. NAME: Steam gasification of carbon: C + H2O → CO + H2
3. CLASSIFICATION: inorganic; industrial gasification; endothermic
4. BALANCED_EQUATION: C(s) + H2O(g) → CO(g) + H2(g)   (ΔH° ≈ +131 kJ/mol)
5. REACTANTS: 1 mol C (coal/coke/char); 1 mol H2O
6. PRODUCTS: 1 mol CO; 1 mol H2
7. CONDITIONS: >700 °C; steam/char ratio controls H2/CO ratio; fluidized or fixed bed
8. SOLVENT: none (solid–gas)
9. CATALYST_OR_INITIATOR: none typically; alkali catalysts studied for kinetics
10. TEMPERATURE: ~700–1000 °C (unverified)
11. PRESSURE: ~1–30 bar (unverified)
12. MECHANISM_LINK: heterogeneous C–H2O reaction; CO2 intermediate; see gasification literature
13. KINETICS: slow heterogeneous; intraparticle diffusion at high conversion
14. THERMODYNAMICS: endothermic; favored by high T and H2O partial pressure
15. SELECTIVITY: CO+H2 selective; CO2 via water–gas shift (RXN-000096); CH4 trace
16. YIELD: carbon conversion high; cold-gas efficiency variable (unverified)
17. SIDE_REACTIONS: Boudouard (RXN-000017) produces CO; char gasification; tar formation at low T
18. LIMITATIONS: ash/sulfur in feed; heat supply; product needs cleanup (tar, H2S)
19. SAFETY: CO toxic; H2 flammable; high T; syngas handling
20. REPRESENTATIVE_SCOPE: coal gasification for chemicals/H2 with CCS; biomass char
21. HISTORICAL_NOTE: coal gasification for town gas (pre-natural gas era)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: feedstock-flexible syngas/H2 route
23. RELATED_REACTIONS: RXN-000017 (Boudouard), RXN-000096 (WGS), RXN-000137
24. RELATED_MECHANISMS: heterogeneous gasification kinetics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; D041 carbon cycle context

### RXN-000137 — Biomass/steam gasification (cellulose model)
1. RXN_ID: RXN-000137
2. NAME: Steam gasification of biomass (cellulose unit): C6H10O5 + H2O → 6 CO + 6 H2
3. CLASSIFICATION: inorganic/biomass; industrial gasification
4. BALANCED_EQUATION: C6H10O5(s) + H2O(g) → 6 CO(g) + 6 H2(g)
5. REACTANTS: 1 mol cellulose unit; 1 mol H2O
6. PRODUCTS: 6 mol CO; 6 mol H2
7. CONDITIONS: ~700–900 °C; steam/biomass ratio; fluidized bed typical
8. SOLVENT: none
9. CATALYST_OR_INITIATOR: Ni/olivine/dolomite catalysts improve tar cracking (unverified)
10. TEMPERATURE: ~700–900 °C (unverified)
11. PRESSURE: ~1 atm typical
12. MECHANISM_LINK: pyrolysis + steam reforming of volatiles + char gasification; tar cracking catalytic
13. KINETICS: complex multi-step; tar is kinetic bottleneck
14. THERMODYNAMICS: overall endothermic; steam addition raises H2 yield
15. SELECTIVITY: syngas selective; CH4, CO2, tar byproducts; char residue
16. YIELD: cold-gas efficiency ~60–80% typical (unverified)
17. SIDE_REACTIONS: tar formation, CH4 slip, char carryover, alkali ash issues
18. LIMITATIONS: feedstock variability; tar cleanup; ash fouling
19. SAFETY: CO/H2 flammable/toxic; high T; dust
20. REPRESENTATIVE_SCOPE: biomass-to-syngas; waste-to-energy chemical route
21. HISTORICAL_NOTE: biomass gasification revived for biofuels/BECCS
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: renewable syngas/H2 route
23. RELATED_REACTIONS: RXN-000136 (char gasification), RXN-000141
24. RELATED_MECHANISMS: pyrolysis–gasification cascade
25. STATUS_AND_EVIDENCE: established at demonstration/commercial scale
26. REFERENCES_OR_CROSS_REFS: D036; biomass energy literature

### RXN-000138 — Sulfur–iodine thermochemical water-splitting cycle (net)
1. RXN_ID: RXN-000138
2. NAME: Sulfur–iodine cycle: net 2H2O → 2H2 + O2 via I2/S/HI intermediates
3. CLASSIFICATION: inorganic; thermochemical; nuclear/solar heat driven
4. BALANCED_EQUATION: 2 H2O(l) → 2 H2(g) + O2(g)   (net; three coupled steps: Bunsen 2HI + SO2 + 2H2O → H2SO4 + 2HI? — canonical steps: (1) I2 + SO2 + 2H2O → 2HI + H2SO4; (2) 2HI → H2 + I2 (Δ); (3) H2SO4 → H2O + SO2 + ½O2 (Δ))
5. REACTANTS: 2 mol H2O (net)
6. PRODUCTS: 2 mol H2; 1 mol O2
7. CONDITIONS: coupled reactors; ~850–900 °C for H2SO4 decomposition; Bunsen reaction ~120 °C (unverified)
8. SOLVENT: aqueous HI/H2SO4
9. CATALYST_OR_INITIATOR: none for main reactions; membrane/reactor separation critical
10. TEMPERATURE: 120–900 °C across steps (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: closed chemical cycle regenerating I2/S reagents; heat-driven decomposition steps
13. KINETICS: HI decomposition and H2SO4 splitting are rate/energy bottlenecks
14. THERMODYNAMICS: overall +237 kJ/mol H2O equivalent; high-T heat required
15. SELECTIVITY: I2/S regenerated; HIx species (HI3) and sulfuric acid purity issues
16. YIELD: "not reported (unverified)" — pilot scale
17. SIDE_REACTIONS: HI oxidation to I2 byproducts; sulfur oxide corrosion; I2 volatility
18. LIMITATIONS: materials corrosion at high T; complex separations; energy balance challenging
19. SAFETY: HI/H2SO4 corrosive; H2/O2 flammable; high-T reactors
20. REPRESENTATIVE_SCOPE: thermochemical H2 pilot plants (Japan/China demos, unverified status)
21. HISTORICAL_NOTE: proposed 1970s for nuclear/solar H2; still pre-commercial
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: potential zero-carbon H2 route if high-T heat available
23. RELATED_REACTIONS: RXN-000002 (electrolytic split), RXN-000139/140 (photo routes)
24. RELATED_MECHANISMS: closed chemical cycles
25. STATUS_AND_EVIDENCE: demonstrated pilot; pre-commercial
26. REFERENCES_OR_CROSS_REFS: D100 frontier; D036; thermochemical literature

### RXN-000139 — Photoelectrochemical water splitting
1. RXN_ID: RXN-000139
2. NAME: Photoelectrochemical (PEC) water splitting: 2H2O + hν → 2H2 + O2
3. CLASSIFICATION: inorganic; photochemistry; solar fuels
4. BALANCED_EQUATION: 2 H2O(l) + hν → 2 H2(g) + O2(g)
5. REACTANTS: 2 mol H2O; photons (semiconductor absorbed)
6. PRODUCTS: 2 mol H2; 1 mol O2
7. CONDITIONS: photoelectrode (e.g., BiVO4, Fe2O3, III–V tandem) under illumination; applied bias optional
8. SOLVENT: aqueous electrolyte
9. CATALYST_OR_INITIATOR: semiconductor photoelectrode + HER/OER co-catalysts (Pt, NiOOH, CoPi)
10. TEMPERATURE: ambient typical
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: photon-driven band bending → e−/h+ separation → water redox at surface; see PEC literature
13. KINETICS: limited by charge recombination and surface kinetics; STH efficiency ~<10% state of art (unverified)
14. THERMODYNAMICS: requires photon energy ≥1.23 eV + overpotentials; wide-bandgap oxides need tandem design
15. SELECTIVITY: H2/O2 selective; corrosion of photoelectrode is main issue
16. YIELD: "not reported (unverified)" — research scale
17. SIDE_REACTIONS: photoelectrode photocorrosion; H2O2 intermediate possible (2e− OER pathway)
18. LIMITATIONS: efficiency, stability, scale-up unproven; materials cost
19. SAFETY: H2/O2 explosive; UV light; chemical handling
20. REPRESENTATIVE_SCOPE: solar H2 research; artificial photosynthesis analog of RXN-000081
21. HISTORICAL_NOTE: Fujishima–Honda TiO2 PEC 1972 landmark
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: potential direct solar→fuel route; far from commercial
23. RELATED_REACTIONS: RXN-000140 (photocatalytic variant), RXN-000002 (electrolysis), RXN-000081
24. RELATED_MECHANISMS: semiconductor photophysics; surface redox
25. STATUS_AND_EVIDENCE: established science; pre-commercial technology
26. REFERENCES_OR_CROSS_REFS: D100; D047 computational; PEC reviews

### RXN-000140 — Photocatalytic water splitting (TiO2-class)
1. RXN_ID: RXN-000140
2. NAME: Photocatalytic water splitting: 2H2O → 2H2 + O2 (hν, TiO2-class semiconductor)
3. CLASSIFICATION: inorganic; photochemistry; solar fuels
4. BALANCED_EQUATION: 2 H2O(l) → 2 H2(g) + O2(g)   (photon-driven; overall same as PEC but powder/slurry photocatalyst)
5. REACTANTS: 2 mol H2O; photons
6. PRODUCTS: 2 mol H2; 1 mol O2
7. CONDITIONS: TiO2 or modified semiconductor suspension/electrode; UV illumination typical (bandgap ~3.2 eV for anatase)
8. SOLVENT: water (slurry or photoelectrode)
9. CATALYST_OR_INITIATOR: TiO2 (or doped/heterojunction photocatalyst); Pt cocatalyst for HER
10. TEMPERATURE: ambient
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: bandgap excitation → e−/h+ → surface redox; recombination is dominant loss
13. KINETICS: quantum yield low (~<10%); UV-only limits solar utilization
14. THERMODYNAMICS: needs >3.2 eV photon for TiO2 → UV fraction only; visible-light catalysts under development
15. SELECTIVITY: H2/O2 selective; catalyst corrosion minimal for TiO2
16. YIELD: "not reported (unverified)" — research scale
17. SIDE_REACTIONS: electron–hole recombination; H2O2 intermediate; sacrificial agents used in research
18. LIMITATIONS: UV-only absorption; low efficiency; scale-up unproven
19. SAFETY: UV exposure; H2/O2 flammable; nanoparticle handling
20. REPRESENTATIVE_SCOPE: research photocatalysis; solar fuel materials screening
21. HISTORICAL_NOTE: Honda–Fujishima 1972; decades of photocatalyst development
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: foundational solar-fuels chemistry; not yet industrial
23. RELATED_REACTIONS: RXN-000139 (PEC), RXN-000002
24. RELATED_MECHANISMS: photocatalysis mechanisms (see MECH archive)
25. STATUS_AND_EVIDENCE: established science; pre-commercial
26. REFERENCES_OR_CROSS_REFS: D100; photocatalysis literature

### RXN-000141 — Dry reforming of methane
1. RXN_ID: RXN-000141
2. NAME: Dry reforming: CH4 + CO2 → 2 CO + 2 H2
3. CLASSIFICATION: inorganic; industrial catalysis; syngas
4. BALANCED_EQUATION: CH4(g) + CO2(g) → 2 CO(g) + 2 H2(g)
5. REACTANTS: 1 mol CH4; 1 mol CO2
6. PRODUCTS: 2 mol CO; 2 mol H2
7. CONDITIONS: Ni/Co catalyst; ~700–900 °C; often with RWGS to tune ratio (unverified)
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: Ni-based (Ni/Al2O3, Ni/MgO) or Ru/Co catalysts
10. TEMPERATURE: ~700–900 °C (unverified)
11. PRESSURE: ~1–30 bar (unverified)
12. MECHANISM_LINK: CH4 dehydrogenation + CO2 activation on metal surface; carbon deposition issue
13. KINETICS: coke formation deactivates catalyst; promoters (La, Ce) mitigate
14. THERMODYNAMICS: endothermic (~+247 kJ/mol); high T favored; carbon deposition thermodynamically possible
15. SELECTIVITY: syngas selective; CH4/CO2 slip; soot byproduct
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: Boudouard carbon deposition; methane cracking C + 2H2
18. LIMITATIONS: catalyst coking; CO2 utilization niche; energy-intensive
19. SAFETY: H2/CO flammable/toxic; high T; CO2 asphyxiant
20. REPRESENTATIVE_SCOPE: biogas/CO2 co-utilization; syngas with high CO2 feed
21. HISTORICAL_NOTE: studied since 1990s for CO2 valorization
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: potential CO2-to-fuel route; not yet large-scale
23. RELATED_REACTIONS: RXN-000095 (SMR), RXN-000135 (POX), RXN-000146 (RWGS)
24. RELATED_MECHANISMS: reforming surface chemistry; coking
25. STATUS_AND_EVIDENCE: established science; pilot/demonstration scale
26. REFERENCES_OR_CROSS_REFS: D036; D100

### RXN-000142 — Catalytic methanation (CO + H2 → CH4)
1. RXN_ID: RXN-000142
2. NAME: Methanation: CO + 3 H2 → CH4 + H2O (Ni catalyst)
3. CLASSIFICATION: inorganic; industrial catalysis; syngas
4. BALANCED_EQUATION: CO(g) + 3 H2(g) → CH4(g) + H2O(g)
5. REACTANTS: 1 mol CO; 3 mol H2
6. PRODUCTS: 1 mol CH4; 1 mol H2O
7. CONDITIONS: Ni/Al2O3 catalyst; ~300–400 °C; ~20–100 bar (unverified)
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: Ni-based catalyst; promoters (La2O3, CeO2)
10. TEMPERATURE: ~300–400 °C (unverified)
11. PRESSURE: ~20–100 bar (unverified)
12. MECHANISM_LINK: CO dissociation + successive hydrogenation on Ni; see methanation literature
13. KINETICS: first order in CO typically; inhibited by H2O; light-off behavior
14. THERMODYNAMICS: exothermic (~−206 kJ/mol); high P favored; equilibrium-limited
15. SELECTIVITY: CH4 selective; higher hydrocarbons trace; carbon deposition at low T
16. YIELD: high per-pass at low T/high P (unverified)
17. SIDE_REACTIONS: CO2 + 4H2 → CH4 + 2H2O (methanation of CO2 variant); carbon deposition
18. LIMITATIONS: equilibrium-limited; heat removal critical; sulfur poisoning
19. SAFETY: H2/CO/CH4 flammable; high P; CO toxic
20. REPRESENTATIVE_SCOPE: SNG production; syngas cleanup; CO removal
21. HISTORICAL_NOTE: methanation used for town gas enrichment and SNG since mid-20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: converts syngas to pipeline gas; CO2 methanation for storage
23. RELATED_REACTIONS: RXN-000095 (SMR reverse-ish), RXN-000143 (methanol)
24. RELATED_MECHANISMS: surface hydrogenation; Fischer–Tropsch related (RXN-000097)
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; catalysis references

### RXN-000143 — Methanol synthesis from syngas
1. RXN_ID: RXN-000143
2. NAME: Methanol synthesis: CO + 2 H2 → CH3OH (Cu/ZnO/Al2O3)
3. CLASSIFICATION: inorganic; industrial catalysis; syngas
4. BALANCED_EQUATION: CO(g) + 2 H2(g) → CH3OH(g)   (also CO2 + 3H2 → CH3OH + H2O pathway active)
5. REACTANTS: 1 mol CO; 2 mol H2 (with CO2/H2O present)
6. PRODUCTS: 1 mol CH3OH
7. CONDITIONS: Cu/ZnO/Al2O3 catalyst; ~200–300 °C; ~50–100 bar (unverified)
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: Cu/ZnO/Al2O3; Cu surface active phase
10. TEMPERATURE: ~200–300 °C (unverified)
11. PRESSURE: ~50–100 bar (unverified)
12. MECHANISM_LINK: CO hydrogenation via formate/methoxy intermediates on Cu–ZnO interface; RWGS supplies CO2 route
13. KINETICS: first order in CO/H2; inhibited by water; per-pass conversion modest (~20–30%, unverified)
14. THERMODYNAMICS: exothermic (~−90.7 kJ/mol); high P favored; equilibrium-limited
15. SELECTIVITY: CH3OH selective; DME/ethanol trace; higher alcohols minor
16. YIELD: per-pass limited; total with recycle >99% (unverified)
17. SIDE_REACTIONS: RWGS CO2 + H2 → CO + H2O; dimethyl ether trace; catalyst deactivation by sintering
18. LIMITATIONS: equilibrium-limited; heat removal; feed purity (S compounds poison)
19. SAFETY: H2/CO flammable/toxic; CH3OH toxic/flammable; high P
20. REPRESENTATIVE_SCOPE: methanol-to-olefins, MTBE (historical), formaldehyde, fuel methanol
21. HISTORICAL_NOTE: high-pressure ZnO/Cr2O3 → Cu catalyst modern era mid-20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: largest-volume organic chemical intermediate
23. RELATED_REACTIONS: RXN-000095 (syngas source), RXN-000142 (methanation), RXN-000144
24. RELATED_MECHANISMS: Cu-based methanol synthesis mechanism
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; catalysis literature

### RXN-000144 — Higher alcohol synthesis from syngas
1. RXN_ID: RXN-000144
2. NAME: Higher alcohol synthesis: syngas → C2+ alcohols (e.g., 1-butanol representative)
3. CLASSIFICATION: inorganic/organometallic; industrial catalysis; syngas
4. BALANCED_EQUATION: 4 CO(g) + 8 H2(g) → C4H9OH(g) + 3 H2O(g)   (representative 1-butanol; actual product is C1–C15 alcohol mixture)
5. REACTANTS: 4 mol CO; 8 mol H2
6. PRODUCTS: 1 mol C4H9OH (example); + 3 mol H2O; actual = mixed alcohols
7. CONDITIONS: modified methanol catalysts (alkali-promoted Cu/ZnO, Co, MoS2, Rh-based); ~300–400 °C; ~100–300 bar (unverified)
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: alkali-promoted Cu/ZnO or Co/Rh catalysts; bifunctional metal–acid sites
10. TEMPERATURE: ~300–400 °C (unverified)
11. PRESSURE: ~100–300 bar (unverified)
12. MECHANISM_LINK: CO insertion into growing alkyl chain on metal + aldol-type C–C coupling (mechanism debated, unverified)
13. KINETICS: complex; C–C coupling is selectivity bottleneck
14. THERMODYNAMICS: exothermic; high P favors chain growth
15. SELECTIVITY: mixed alcohols; ethanol/propane byproducts; selectivity to C2+ limited (~<30%, unverified)
16. YIELD: "not reported (unverified)" — pilot/demonstration scale
17. SIDE_REACTIONS: methanol co-product, hydrocarbons, CO2 via RWGS
18. LIMITATIONS: selectivity, catalyst stability, separation costs; commercial niche (some Chinese plants)
19. SAFETY: syngas flammable/toxic; alcohols flammable/toxic; high P
20. REPRESENTATIVE_SCOPE: higher alcohols for solvents, plasticizers, fuels
21. HISTORICAL_NOTE: studied since 1920s (German work); limited commercial success vs methanol→MTBE era
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: potential syngas-to-fine-chemicals route; mostly R&D
23. RELATED_REACTIONS: RXN-000143 (methanol), RXN-000145 (oxo synthesis alternative C–C route)
24. RELATED_MECHANISMS: CO insertion; chain growth mechanisms (partly debated)
25. STATUS_AND_EVIDENCE: established science; limited commercial
26. REFERENCES_OR_CROSS_REFS: D036; catalysis literature

### RXN-000145 — Oxo synthesis (hydroformylation): propene → butanal
1. RXN_ID: RXN-000145
2. NAME: Oxo process / hydroformylation: propene + CO + H2 → butanal (n- or iso-)
3. CLASSIFICATION: organometallic; industrial catalysis; C–C bond formation
4. BALANCED_EQUATION: CH2=CH–CH3(g) + CO(g) + H2(g) → CH3CH2CH2CHO(l)   (n-butanal; iso-butyraldehyde minor)
5. REACTANTS: 1 mol propene; 1 mol CO; 1 mol H2
6. PRODUCTS: 1 mol n-butanal (main); iso-butyraldehyde (minor)
7. CONDITIONS: Rh or Co catalyst; ~100–200 °C; ~10–50 bar (unverified); solvent = product or organic
8. SOLVENT: reaction product or toluene-type solvent
9. CATALYST_OR_INITIATOR: RhH(CO)(PPh3)3-type or Co2(CO)8 high-pressure oxo
10. TEMPERATURE: ~100–200 °C (unverified)
11. PRESSURE: ~10–50 bar (unverified)
12. MECHANISM_LINK: alkene coordination → migratory insertion of CO → acyl → H2 oxidative addition/reductive elimination; see hydroformylation mechanism
13. KINETICS: first order in alkene/CO/H2 typically; n:iso ratio catalyst-dependent (~10:1 n-selective with bulky phosphines)
14. THERMODYNAMICS: exothermic (~−110 kJ/mol); high P favors CO addition
15. SELECTIVITY: butanal selective; isobutanal, hydrogenation to alcohols, heavy ends
16. YIELD: high (>95% conversion typical, unverified); aldehyde selectivity high
17. SIDE_REACTIONS: alkene hydrogenation to propane; aldol condensation of aldehyde; catalyst decomposition
18. LIMITATIONS: catalyst cost (Rh); separation of aldehyde; isomer control
19. SAFETY: CO toxic; H2 flammable; high P; organometallic catalyst handling
20. REPRESENTATIVE_SCOPE: butyraldehyde → 2-ethylhexanol (plasticizers), butanol, butyric acid
21. HISTORICAL_NOTE: Roelen oxo 1938 (Co); Rh low-pressure oxo 1970s (Union Carbide/Dow)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: bulk C4 aldehydes for plasticizer alcohols; oxo chemistry broadly
23. RELATED_REACTIONS: RXN-000144 (alternative syngas→alcohol), Fischer–Tropsch RXN-000097
24. RELATED_MECHANISMS: hydroformylation mechanism (established organometallic)
25. STATUS_AND_EVIDENCE: established; large-scale industry
26. REFERENCES_OR_CROSS_REFS: D029 catalysis; organometallic texts

### RXN-000146 — Reverse water–gas shift
1. RXN_ID: RXN-000146
2. NAME: Reverse water–gas shift: CO2 + H2 → CO + H2O
3. CLASSIFICATION: inorganic; industrial catalysis; syngas conditioning
4. BALANCED_EQUATION: CO2(g) + H2(g) → CO(g) + H2O(g)
5. REACTANTS: 1 mol CO2; 1 mol H2
6. PRODUCTS: 1 mol CO; 1 mol H2O
7. CONDITIONS: Cu/ZnO or Cu/ZrO2 catalyst; ~200–300 °C; ~1–30 bar (unverified)
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: Cu-based catalysts (reverse of WGS catalyst preference)
10. TEMPERATURE: ~200–300 °C (unverified)
11. PRESSURE: ~1–30 bar (unverified)
12. MECHANISM_LINK: reverse of WGS mechanism (RXN-000096); RWGS favored at high T/low P
13. KINETICS: equilibrium-limited; per-pass conversion modest
14. THERMODYNAMICS: endothermic (+41 kJ/mol); high T favored
15. SELECTIVITY: CO selective; CH4 via methanation side reaction at low T
16. YIELD: equilibrium-limited (~30–60% per pass typical, unverified)
17. SIDE_REACTIONS: methanation CO2 + 4H2 → CH4 + 2H2O (RWGS catalysts also methanate); reverse WGS then FT coupling
18. LIMITATIONS: equilibrium-limited; heat input required
19. SAFETY: CO/H2 flammable/toxic; high T
20. REPRESENTATIVE_SCOPE: CO2 valorization; syngas H2/CO ratio adjustment; FT feed prep
21. HISTORICAL_NOTE: RWGS studied as CO2-chemistry route since 1970s–2000s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: converts CO2 to CO for fuels/chemicals; key in CO2-to-methanol
23. RELATED_REACTIONS: RXN-000096 (WGS), RXN-000141 (dry reforming), RXN-000143
24. RELATED_MECHANISMS: same surface chemistry as WGS reversed
25. STATUS_AND_EVIDENCE: established; demonstration/pilot scale
26. REFERENCES_OR_CROSS_REFS: D036; CO2 chemistry D100

## C. Metallurgy and element extraction

### RXN-000147 — Basic oxygen steelmaking: decarburization of molten iron
1. RXN_ID: RXN-000147
2. NAME: Basic oxygen furnace (BOF) decarburization: C + ½O2 → CO (in molten Fe)
3. CLASSIFICATION: inorganic; industrial metallurgy; oxidation refining
4. BALANCED_EQUATION: 2 C(dissolved in Fe) + O2(g) → 2 CO(g)   (also Si, P, Mn oxidize; lime flux CaO added)
5. REACTANTS: dissolved C in pig iron (~4%); O2 blown through lance; CaO flux
6. PRODUCTS: CO/CO2 gas; FeO/Fe2O3 slag with lime; refined steel
7. CONDITIONS: basic O2 furnace or converter; O2 lance ~2000 °C bath (unverified); ~10–20 min blow
8. SOLVENT: molten iron (~1600 °C)
9. CATALYST_OR_INITIATOR: none; oxygen lance initiates oxidation
10. TEMPERATURE: ~1600–1700 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: oxygen dissolution → oxidation of C/Si/P/Mn by FeO intermediates; slag–metal equilibrium
13. KINETICS: mass-transfer limited; blow rate controls decarburization
14. THERMODYNAMICS: strongly exothermic; self-heating
15. SELECTIVITY: C removal selective; Fe loss to slag controlled by slag chemistry
16. YIELD: "not reported (unverified)" — process yield ~>95% Fe recovery typical
17. SIDE_REACTIONS: Fe oxidation to FeO (FeO + C → Fe + CO recycles); P/Si removal as slag phosphates/silicates; lime reaction CaO + SiO2 → CaSiO3 (RXN-000014)
18. LIMITATIONS: batch process; scrap ratio limited; off-gas CO recovery needed
19. SAFETY: molten metal splash; CO toxic; high T; oxygen lance hazards
20. REPRESENTATIVE_SCOPE: integrated steel mills; BOF dominant route
21. HISTORICAL_NOTE: Linz–Donawitz (LD) process 1952; displaced open hearth/Bessemer
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: dominant steelmaking route globally
23. RELATED_REACTIONS: RXN-000018 (ironmaking), RXN-000014 (slag), RXN-000013 (lime)
24. RELATED_MECHANISMS: slag–metal equilibria
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; metallurgy references

### RXN-000148 — Bayer process: bauxite digestion in caustic
1. RXN_ID: RXN-000148
2. NAME: Bayer digestion: gibbsite/bauxite + NaOH → sodium aluminate solution
3. CLASSIFICATION: inorganic; industrial hydrometallurgy; alumina production
4. BALANCED_EQUATION: Al2O3·3H2O(s) + 2 NaOH(aq) → 2 Na[Al(OH)4](aq)   (gibbsite form; boehmite/diaspore need higher T)
5. REACTANTS: 1 mol Al2O3·3H2O (gibbsite in bauxite); 2 mol NaOH
6. PRODUCTS: 2 mol Na[Al(OH)4] (sodium tetrahydroxoaluminate, in liquor)
7. CONDITIONS: ~140–240 °C depending on bauxite mineralogy; digestion vessels; impurities (Fe, Si, Ti) report to red mud
8. SOLVENT: aqueous NaOH (~150–250 g/L)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~140–240 °C (unverified; gibbsite lower, boehmite higher)
11. PRESSURE: autogenous ~several bar (unverified)
12. MECHANISM_LINK: Al(OH)3 amphoteric dissolution as aluminate; Si/Fe report to residue
13. KINETICS: digestion time; liquor density controls precipitation
14. THERMODYNAMICS: favorable in concentrated NaOH; alumina solubility increases with T/NaOH
15. SELECTIVITY: Al selective; Fe/Si/Ti to red mud; reactive Si (kaolinite) consumes NaOH
16. YIELD: Al2O3 recovery ~90%+ typical (unverified)
17. SIDE_REACTIONS: NaOH consumption by reactive silica → sodium silicate; Fe2O3·xH2O (red mud) formation
18. LIMITATIONS: red mud waste; NaOH losses to silicate; energy for digestion
19. SAFETY: caustic NaOH; high T/pressure; red mud alkalinity
20. REPRESENTATIVE_SCOPE: alumina refineries feeding Hall–Héroult (RXN-000102)
21. HISTORICAL_NOTE: Bayer 1888–1892; still dominant bauxite route
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: produces metallurgical/purity-grade alumina
23. RELATED_REACTIONS: RXN-000149 (precipitation), RXN-000102 (smelting), RXN-000150
24. RELATED_MECHANISMS: amphoteric dissolution; desilication
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; metallurgy references

### RXN-000149 — Bayer process: seeded aluminate precipitation
1. RXN_ID: RXN-000149
2. NAME: Bayer precipitation: Na[Al(OH)4] → Al(OH)3↓ + NaOH (seeded crystallization)
3. CLASSIFICATION: inorganic; industrial crystallization; hydrometallurgy
4. BALANCED_EQUATION: Na[Al(OH)4](aq) → Al(OH)3(s) + NaOH(aq)
5. REACTANTS: 1 mol Na[Al(OH)4] liquor; seed crystals of gibbsite
6. PRODUCTS: 1 mol Al(OH)3 (gibbsite, filterable); 1 mol NaOH (recycled to digestion)
7. CONDITIONS: cooling/crystallizers ~60–80 °C (unverified); seeded with fine gibbsite; agitated
8. SOLVENT: sodium aluminate liquor
9. CATALYST_OR_INITIATOR: gibbsite seed crystals (surface nucleation)
10. TEMPERATURE: ~60–80 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: supersaturation-driven gibbsite growth on seeds; liquor density controls yield
13. KINETICS: growth-limited; seed surface area critical; agglomeration management
14. THERMODYNAMICS: precipitation favored by cooling and low NaOH (recycled liquor)
15. SELECTIVITY: gibbsite selective; fine crystals vs agglomerates tradeoff
16. YIELD: Al2O3 recovery ~90%+ (unverified)
17. SIDE_REACTIONS: NaOH carryover; organic impurities adsorbed on product
18. LIMITATIONS: supersaturation control; fines recycle; liquor circuit complexity
19. SAFETY: caustic liquor; high T; dust after calcination
20. REPRESENTATIVE_SCOPE: alumina precipitation; gibbsite product calcined to Al2O3
21. HISTORICAL_NOTE: Bayer precipitation is the second half of Bayer process (RXN-000148)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: yields smelter-grade alumina
23. RELATED_REACTIONS: RXN-000148, RXN-000150, RXN-000102
24. RELATED_MECHANISMS: seeded crystallization
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036

### RXN-000150 — Carbothermic aluminum reduction
1. RXN_ID: RXN-000150
2. NAME: Carbothermic reduction of alumina: Al2O3 + 3C → 2Al + 3CO
3. CLASSIFICATION: inorganic; industrial carbothermal reduction; emerging
4. BALANCED_EQUATION: Al2O3(s) + 3 C(s) → 2 Al(l) + 3 CO(g)
5. REACTANTS: 1 mol Al2O3; 3 mol C
6. PRODUCTS: 2 mol Al; 3 mol CO
7. CONDITIONS: >2000 °C (above Al boiling point strategy varies); arc furnace; Al vapor recovery
8. SOLVENT: none (solid/molten)
9. CATALYST_OR_INITIATOR: electric arc heating
10. TEMPERATURE: ~2000–2300 °C (unverified)
11. PRESSURE: near-atmospheric to reduced (unverified)
12. MECHANISM_LINK: carbothermic reduction at very high T; Al2O3 + C → Al4C3 intermediate possible
13. KINETICS: high-T kinetics; vapor-phase Al recovery
14. THERMODYNAMICS: very endothermic; requires extreme T vs electrolysis
15. SELECTIVITY: Al/CO selective; Al4C3 byproduct risk; carbon balance
16. YIELD: "not reported (unverified)" — pre-commercial
17. SIDE_REACTIONS: Al4C3 formation; CO disproportionation to C+CO2
18. LIMITATIONS: energy intensity vs Hall–Héroult; materials at high T; pre-commercial
19. SAFETY: molten Al reacts with water; CO toxic; extreme T
20. REPRESENTATIVE_SCOPE: research route to carbon-free aluminum; carbothermic pilot plants
21. HISTORICAL_NOTE: investigated since 1970s as electrolysis alternative; renewed interest for inert-anode-free Al
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: potential lower-capex Al route if solved
23. RELATED_REACTIONS: RXN-000102 (Hall–Héroult), RXN-000017 (Boudouard CO)
24. RELATED_MECHANISMS: carbothermal reduction
25. STATUS_AND_EVIDENCE: research/pilot scale; pre-commercial
26. REFERENCES_OR_CROSS_REFS: D036; aluminum literature

### RXN-000151 — Copper matte smelting
1. RXN_ID: RXN-000151
2. NAME: Copper smelting to matte: 2CuFeS2 + O2 → Cu2S + 2FeS + SO2
3. CLASSIFICATION: inorganic; industrial pyrometallurgy; copper extraction
4. BALANCED_EQUATION: 2 CuFeS2(s) + O2(g) → Cu2S(l, matte) + 2 FeS(s) + SO2(g)
5. REACTANTS: 2 mol chalcopyrite CuFeS2; 1 mol O2 (partial oxidation)
6. PRODUCTS: 1 mol Cu2S (matte with FeS); 2 mol FeS; 1 mol SO2
7. CONDITIONS: flash smelter or reverberatory/ISA furnace; ~1200–1300 °C; O2-enriched air (unverified)
8. SOLVENT: molten sulfide/oxide phases
9. CATALYST_OR_INITIATOR: none; bath chemistry controls Fe/Si slag formation
10. TEMPERATURE: ~1200–1300 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: partial roasting/smelting; Fe oxidized to fayalite slag Fe2SiO4; Cu stays as sulfide matte
13. KINETICS: bath mixing; SO2 evolution rate
14. THERMODYNAMICS: exothermic; self-sustaining with concentrate grade
15. SELECTIVITY: Cu to matte, Fe to slag selective via SiO2 flux and pO2 control
16. YIELD: Cu recovery ~97–99% typical (unverified)
17. SIDE_REACTIONS: FeS in matte (needs conversion step RXN downstream); SO2 to acid plant; magnetite Fe3O4 formation if overoxidized
18. LIMITATIONS: SO2 capture required; matte requires converting (Peirce–Smith) before electrorefining
19. SAFETY: SO2 toxic; molten sulfides; high T; dust
20. REPRESENTATIVE_SCOPE: copper smelters; flash/converting route to blister copper
21. HISTORICAL_NOTE: flash smelting (Inco/Outotec) mid-20th c.; converting since antiquity
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: primary Cu extraction route; feeds electrorefining (RXN-000152)
23. RELATED_REACTIONS: RXN-000152 (electrowinning/refining), RXN-000153 (SX-EW alternative)
24. RELATED_MECHANISMS: slag–matte equilibria
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; metallurgy references

### RXN-000152 — Copper electrowinning from sulfate electrolyte
1. RXN_ID: RXN-000152
2. NAME: Copper electrowinning: CuSO4 + H2O → Cu + H2SO4 + ½O2 (electrolytic)
3. CLASSIFICATION: inorganic; electrolysis; hydrometallurgy
4. BALANCED_EQUATION: 2 CuSO4(aq) + 2 H2O(l) → 2 Cu(s) + 2 H2SO4(aq) + O2(g)   (cathode: Cu2+ + 2e− → Cu; anode: 2H2O → O2 + 4H+ + 4e−)
5. REACTANTS: 2 mol CuSO4; 2 mol H2O
6. PRODUCTS: 2 mol Cu (cathode sheets); 2 mol H2SO4 (regenerated); 1 mol O2 (anode gas)
7. CONDITIONS: electrowinning cells; acidified copper sulfate electrolyte; ~50–60 °C; current density ~200–400 A/m² (unverified)
8. SOLVENT: aqueous CuSO4 + H2SO4 electrolyte
9. CATALYST_OR_INITIATOR: lead-alloy or dimensionally stable anodes; stainless/ti cathode blanks
10. TEMPERATURE: ~50–60 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: Cu2+ reduction at cathode; water oxidation at anode (Pb anode → PbSO4 passivation manages it)
13. KINETICS: current efficiency ~80–90% for Cu (unverified); cell voltage ~2 V
14. THERMODYNAMICS: Cu deposition favorable; O2 evolution sets anode potential
15. SELECTIVITY: Cu selective; Fe co-deposition if present; H2 minor
16. YIELD: current efficiency ~80–90% typical (unverified)
17. SIDE_REACTIONS: Fe3+/Fe2+ cycling; H2 evolution; Pb dissolution from anode
18. LIMITATIONS: energy for O2 evolution; electrolyte purity; anode maintenance
19. SAFETY: CuSO4 irritant; H2SO4 corrosive; O2 supports combustion; electrical hazards
20. REPRESENTATIVE_SCOPE: SX-EW copper plants; electrorefining finishing
21. HISTORICAL_NOTE: SX-EW commercialized 1970s–80s (Morenci etc.); now ~15–20% of Cu (unverified)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: enables low-grade oxide ore copper recovery without smelting
23. RELATED_REACTIONS: RXN-000151 (smelting route), RXN-000153 (SX step), electrorefining (reverse of dissolution)
24. RELATED_MECHANISMS: electrowinning cell chemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D028; D036

### RXN-000153 — Copper solvent extraction (SX): Cu2+ + extractant → organic complex
1. RXN_ID: RXN-000153
2. NAME: Copper solvent extraction: aqueous Cu2+ + hydroxyoxime extractant → organic Cu complex + H+
3. CLASSIFICATION: inorganic; hydrometallurgy; liquid–liquid extraction
4. BALANCED_EQUATION: Cu2+(aq) + 2 RH(org) → CuR2(org) + 2 H+(aq)   (RH = hydroxyoxime extractant, e.g., LIX-type; schematic)
5. REACTANTS: 1 mol Cu2+ (in leach liquor); 2 mol extractant RH (organic phase)
6. PRODUCTS: 1 mol CuR2 (loaded organic); 2 mol H+ (spent aqueous)
7. CONDITIONS: mixer–settler stages; pH ~1.5–2 controlled; organic/aqueous ratio ~1:1 (unverified)
8. SOLVENT: kerosene-type diluent with hydroxyoxime extractant
9. CATALYST_OR_INITIATOR: none; extractant is the reagent
10. TEMPERATURE: ambient ~25–35 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: chelation of Cu2+ by oxime; two protons released per Cu; selectivity over Fe/Al
13. KINETICS: fast extraction; isotherm determines stages; crud formation possible
14. THERMODYNAMICS: favorable at low pH; loading capacity extractant-limited
15. SELECTIVITY: Cu highly selective over Fe3+/Al; minor Co/Ni co-extraction
16. YIELD: Cu recovery >95% typical with 2–3 stages (unverified)
17. SIDE_REACTIONS: Fe3+ extraction at low pH; entrainment losses; crud (third phase)
18. LIMITATIONS: extractant degradation; organic losses; crud handling
19. SAFETY: organic solvents flammable; Cu electrolyte handling; mixer-settler safety
20. REPRESENTATIVE_SCOPE: SX-EW copper plants; also nickel/cobalt SX
21. HISTORICAL_NOTE: LIX reagents (Ashland) commercialized 1960s–70s; enabled SX-EW boom
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: heart of modern low-grade copper recovery
23. RELATED_REACTIONS: RXN-000152 (electrowinning), RXN-000157 (Ni SX analog)
24. RELATED_MECHANISMS: chelation/solvation extraction
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; solvent extraction literature

### RXN-000154 — Zinc oxide acid leaching
1. RXN_ID: RXN-000154
2. NAME: Zinc leaching: ZnO + H2SO4 → ZnSO4 + H2O (roast–leach–electrowin route)
3. CLASSIFICATION: inorganic; hydrometallurgy; zinc extraction
4. BALANCED_EQUATION: ZnO(s) + H2SO4(aq) → ZnSO4(aq) + H2O(l)
5. REACTANTS: 1 mol ZnO (from roasted sphalerite, RXN-000015); 1 mol H2SO4
6. PRODUCTS: 1 mol ZnSO4 (leach liquor); 1 mol H2O
7. CONDITIONS: ~60–90 °C leach; sulfuric acid; Fe precipitation as jarosite/goethite (unverified detail)
8. SOLVENT: aqueous H2SO4
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~60–90 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: acid dissolution of ZnO calcine; impurity Fe/Ag removal by cementation/precipitation
13. KINETICS: leach kinetics; neutralization with calcine/lime
14. THERMODYNAMICS: acid–base favorable
15. SELECTIVITY: Zn leaches; Fe/Ag/Pb require separate removal (cementation, SX)
16. YIELD: Zn recovery ~90–95% typical (unverified)
17. SIDE_REACTIONS: H2 evolution if acid excess + Zn metal present; Fe hydrolysis; silica gel formation
18. LIMITATIONS: impurity management; acid balance with spent electrolyte
19. SAFETY: H2SO4 corrosive; H2S if sulfide bypassed; dust
20. REPRESENTATIVE_SCOPE: zinc roast–leach–electrowin (RLE) plants; also lead/silver co-recovery
21. HISTORICAL_NOTE: RLE zinc commercialized mid-20th c.; dominant route today
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: produces SHG/electrolytic zinc; co-recovers Pb/Ag/Cd
23. RELATED_REACTIONS: RXN-000015 (roasting), RXN-000155 (electrowinning)
24. RELATED_MECHANISMS: acid leaching
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036

### RXN-000155 — Zinc electrowinning
1. RXN_ID: RXN-000155
2. NAME: Zinc electrowinning: ZnSO4 + H2O → Zn + H2SO4 + ½O2 (electrolytic)
3. CLASSIFICATION: inorganic; electrolysis; hydrometallurgy
4. BALANCED_EQUATION: 2 ZnSO4(aq) + 2 H2O(l) → 2 Zn(s) + 2 H2SO4(aq) + O2(g)   (cathode: Zn2+ + 2e− → Zn; anode: 2H2O → O2 + 4H+ + 4e−)
5. REACTANTS: 2 mol ZnSO4 (purified electrolyte); 2 mol H2O
6. PRODUCTS: 2 mol Zn (cathode); 2 mol H2SO4 (regenerated); 1 mol O2
7. CONDITIONS: electrowinning cells; acid electrolyte; ~35–40 °C; Al cathodes (unverified)
8. SOLVENT: aqueous ZnSO4 + H2SO4
9. CATALYST_OR_INITIATOR: Pb-Ag anodes or DSA; Al cathode blanks
10. TEMPERATURE: ~35–40 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: Zn2+ deposition at cathode; O2 at anode; current efficiency reduced by H2 evolution
13. KINETICS: current efficiency ~85–92% typical (unverified); voltage ~3.3–3.5 V
14. THERMODYNAMICS: Zn deposition favorable vs H2 (overpotential advantage)
15. SELECTIVITY: Zn selective; H2 co-evolution major loss; Fe co-deposition if >5 mg/L (unverified)
16. YIELD: current efficiency ~85–92% typical (unverified)
17. SIDE_REACTIONS: H2 evolution (main loss); Pb dissolution from anode; Cd/Co co-deposition minor
18. LIMITATIONS: energy intensity; electrolyte purification critical (Fe removal)
19. SAFETY: ZnSO4 irritant; H2SO4/O2 hazards; electrical
20. REPRESENTATIVE_SCOPE: SHG zinc production; finishing of RLE plants
21. HISTORICAL_NOTE: electrowinning since early 20th c.; still dominant
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: high-purity zinc for galvanizing/die-casting
23. RELATED_REACTIONS: RXN-000154 (leaching), RXN-000152 (Cu analog)
24. RELATED_MECHANISMS: zinc electrowinning cell chemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D028; D036

### RXN-000156 — Lead concentrate roasting
1. RXN_ID: RXN-000156
2. NAME: Lead concentrate roasting: 2PbS + 3O2 → 2PbO + 2SO2 (sintering)
3. CLASSIFICATION: inorganic; industrial pyrometallurgy; lead extraction
4. BALANCED_EQUATION: 2 PbS(s) + 3 O2(g) → 2 PbO(s) + 2 SO2(g)
5. REACTANTS: 2 mol PbS (galena concentrate); 3 mol O2
6. PRODUCTS: 2 mol PbO (litharge/sinter); 2 mol SO2 (to acid plant)
7. CONDITIONS: sinter machine or multiple-hearth furnace; ~900–1000 °C (unverified); self-heating sinter
8. SOLVENT: none (solid)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~900–1000 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: sulfide roasting; PbO sinter product feeds blast furnace/reduction
13. KINETICS: sintering rate; SO2 evolution
14. THERMODYNAMICS: strongly exothermic; self-sustaining
15. SELECTIVITY: PbO selective; PbSO4 intermediate possible; SO3 minor
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: PbSO4 formation if under-roasted; SO3 trace
18. LIMITATIONS: SO2 capture required; sinter quality affects smelting
19. SAFETY: SO2/Pb dust toxic; high T; Pb exposure
20. REPRESENTATIVE_SCOPE: lead blast furnace feed; secondary lead smelting
21. HISTORICAL_NOTE: sinter roasting standard since 19th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: primary lead smelting route
23. RELATED_REACTIONS: RXN-000018 (BF reduction analog), RXN-000007 (SO2 use)
24. RELATED_MECHANISMS: sulfide roasting
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; metallurgy references

### RXN-000157 — Nickel laterite high-pressure acid leaching (HPAL)
1. RXN_ID: RXN-000157
2. NAME: HPAL nickel laterite leaching: NiO·xH2O + H2SO4 → NiSO4 + H2O
3. CLASSIFICATION: inorganic; hydrometallurgy; nickel extraction
4. BALANCED_EQUATION: NiO(s) + H2SO4(aq) → NiSO4(aq) + H2O(l)   (laterite as (Ni,Co)O·xH2O + Mg silicates)
5. REACTANTS: 1 mol NiO (in limonite/saprolite laterite); 1 mol H2SO4
6. PRODUCTS: 1 mol NiSO4 (leach liquor); 1 mol H2O; Fe/Al/Mg impurities
7. CONDITIONS: autoclave ~240–270 °C; ~4–5 MPa; sulfuric acid (unverified)
8. SOLVENT: aqueous H2SO4
9. CATALYST_OR_INITIATOR: none; high-P autoclave
10. TEMPERATURE: ~240–270 °C (unverified)
11. PRESSURE: ~4–5 MPa (unverified)
12. MECHANISM_LINK: acid dissolution of Ni/Co oxides; Fe/Al precipitate as hematite/goethite in autoclave
13. KINETICS: high-T kinetics; autoclave residence time
14. THERMODYNAMICS: exothermic acid dissolution; Fe precipitation favorable at high T
15. SELECTIVITY: Ni/Co leach; Fe/Al mostly rejected to residue; Mg partial
16. YIELD: Ni recovery ~90%+ typical (unverified)
17. SIDE_REACTIONS: Fe2(SO4)3 → Fe2O3 precipitation; MgSO4 stays; silica gel issues
18. LIMITATIONS: autoclave cost/maintenance; acid consumption; residue disposal
19. SAFETY: H2SO4 high-T corrosive; pressure vessel hazards; Ni compounds
20. REPRESENTATIVE_SCOPE: laterite nickel (New Caledonia, Indonesia, Philippines)
21. HISTORICAL_NOTE: HPAL commercialized 1950s (Mo-tal); modern plants since 2010s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: route for laterite ores (no matte smelting)
23. RELATED_REACTIONS: RXN-000106 (Mond refining), RXN-000153 (SX analog)
24. RELATED_MECHANISMS: high-T acid leaching
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036

### RXN-000158 — Aluminothermic chromium reduction
1. RXN_ID: RXN-000158
2. NAME: Aluminothermy of chromia: Cr2O3 + 2Al → 2Cr + Al2O3
3. CLASSIFICATION: inorganic; industrial thermite reduction; chromium production
4. BALANCED_EQUATION: Cr2O3(s) + 2 Al(s) → 2 Cr(l) + Al2O3(l)   (ΔH° ≈ −540 kJ per mol Cr2O3, unverified)
5. REACTANTS: 1 mol Cr2O3; 2 mol Al
6. PRODUCTS: 2 mol Cr (molten metal); 1 mol Al2O3 (slag)
7. CONDITIONS: thermite ignition; adiabatic flame ~2500–3000 °C (unverified); crucible/retort
8. SOLVENT: none (molten)
9. CATALYST_OR_INITIATOR: ignition via BaO2/KClO4 starter (unverified detail)
10. TEMPERATURE: ~2500–3000 °C flame (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: highly exothermic displacement; Al reduces Cr2O3; Al2O3 separates as slag
13. KINETICS: self-propagating; very fast
14. THERMODYNAMICS: strongly exothermic (thermite)
15. SELECTIVITY: Cr selective; Al2O3 slag; unreacted Al if off-stoichiometry
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: Al4C3/nitride impurities if N2/C present; Cr3C formation possible
18. LIMITATIONS: batch process; product needs refining (C, S removal)
19. SAFETY: thermite burns intensely; molten metal splash; ignition hazard; Cr(VI) not formed but dust toxic
20. REPRESENTATIVE_SCOPE: ferrochrome production; Cr metal for alloys/specialty
21. HISTORICAL_NOTE: Goldschmidt aluminothermy ~1895–1900; chromium production standard
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: produces low-C ferrochrome/chromium
23. RELATED_REACTIONS: RXN-000028 (thermite Fe2O3+Al), RXN-000159/160 (Kroll analogs)
24. RELATED_MECHANISMS: thermite displacement
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; metallurgy references

### RXN-000159 — Kroll process: titanium tetrachloride reduction
1. RXN_ID: RXN-000159
2. NAME: Kroll process: TiCl4 + 2Mg → Ti + 2MgCl2 (titanium sponge)
3. CLASSIFICATION: inorganic; industrial metallothermic reduction
4. BALANCED_EQUATION: TiCl4(g) + 2 Mg(l) → Ti(s) + 2 MgCl2(l)
5. REACTANTS: 1 mol TiCl4 (distilled); 2 mol Mg
6. PRODUCTS: 1 mol Ti sponge; 2 mol MgCl2 (leached waste)
7. CONDITIONS: steel retort, ~800–1000 °C; Mg added gradually; vacuum/argon (unverified)
8. SOLVENT: none (molten chloride)
9. CATALYST_OR_INITIATOR: none; Mg is the reductant
10. TEMPERATURE: ~800–1000 °C (unverified)
11. PRESSURE: ~inert/vacuum (unverified)
12. MECHANISM_LINK: Mg reduces TiCl4 stepwise via lower chlorides; Ti nucleates as sponge
13. KINETICS: controlled Mg addition prevents runaway; batch campaign
14. THERMODYNAMICS: strongly exothermic
15. SELECTIVITY: Ti selective; MgCl2 slag; unreacted MgCl2 intermediates
16. YIELD: "not reported (unverified)" — batch yield high
17. SIDE_REACTIONS: TiCl3/TiCl2 intermediates; Mg vapor loss; residual Mg in sponge (vacuum distillation removes)
18. LIMITATIONS: batch; MgCl2 waste; vacuum distillation step; sponge needs melting (VAR/EB)
19. SAFETY: TiCl4 violently hydrolyzes (HCl fumes); Mg fires; high T; chlorine compounds
20. REPRESENTATIVE_SCOPE: all primary titanium production; aerospace Ti
21. HISTORICAL_NOTE: Kroll 1932–1940s; still dominant Ti route
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: titanium for aerospace/medical; MgCl2 byproduct
23. RELATED_REACTIONS: RXN-000160 (Zr analog), RXN-000158 (aluminothermic alternative)
24. RELATED_MECHANISMS: metallothermic reduction
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; titanium metallurgy references

### RXN-000160 — Kroll process for zirconium
1. RXN_ID: RXN-000160
2. NAME: Kroll process (zirconium): ZrCl4 + 2Mg → Zr + 2MgCl2
3. CLASSIFICATION: inorganic; industrial metallothermic reduction
4. BALANCED_EQUATION: ZrCl4(g) + 2 Mg(l) → Zr(s) + 2 MgCl2(l)
5. REACTANTS: 1 mol ZrCl4 (from ZrO2 chlorination); 2 mol Mg
6. PRODUCTS: 1 mol Zr sponge; 2 mol MgCl2
7. CONDITIONS: steel retort ~800–1000 °C; Mg addition control; inert atmosphere (unverified)
8. SOLVENT: none (molten chloride)
9. CATALYST_OR_INITIATOR: none; Mg reductant
10. TEMPERATURE: ~800–1000 °C (unverified)
11. PRESSURE: ~inert/vacuum (unverified)
12. MECHANISM_LINK: analogous to Ti Kroll; ZrCl4 reduction via lower chlorides
13. KINETICS: batch; controlled exotherm
14. THERMODYNAMICS: strongly exothermic
15. SELECTIVITY: Zr selective; MgCl2 slag
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: ZrCl3 intermediates; Hf co-reduction if present (Hf/Zr separation upstream critical for nuclear grade)
18. LIMITATIONS: batch; MgCl2 waste; vacuum distillation; sponge melting (EB/VIM)
19. SAFETY: ZrCl4 hydrolysis hazard; Mg fire; high T
20. REPRESENTATIVE_SCOPE: zirconium for nuclear cladding/alloys; hafnium separation critical
21. HISTORICAL_NOTE: Kroll 1940s; dominant Zr route; Hf/Zr separation via fractional distillation of chlorides
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: nuclear-grade Zr/Hf separation is strategic
23. RELATED_REACTIONS: RXN-000159 (Ti analog)
24. RELATED_MECHANISMS: metallothermic reduction
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; nuclear materials references

### RXN-000161 — Uranium ore acid leaching
1. RXN_ID: RXN-000161
2. NAME: Uranium leaching: UO2 + 4HNO3 → UO2(NO3)2 + 2NO2 + 2H2O (acid route)
3. CLASSIFICATION: inorganic; hydrometallurgy; uranium extraction
4. BALANCED_EQUATION: UO2(s) + 4 HNO3(aq) → UO2(NO3)2(aq) + 2 NO2(g) + 2 H2O(l)
5. REACTANTS: 1 mol UO2 (uraninite); 4 mol HNO3
6. PRODUCTS: 1 mol UO2(NO3)2 (uranyl nitrate); 2 mol NO2; 2 mol H2O
7. CONDITIONS: agitated leach; ~40–60 °C; nitric acid (unverified)
8. SOLVENT: aqueous HNO3
9. CATALYST_OR_INITIATOR: none; oxidizing acid
10. TEMPERATURE: ~40–60 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: U(IV) oxidized to U(VI) uranyl by HNO3; nitrate complexation solubilizes
13. KINETICS: leach kinetics; particle size; oxidant concentration
14. THERMODYNAMICS: oxidation favorable; uranyl nitrate soluble
15. SELECTIVITY: U leaches; Th/rare earths partially co-leach; vanadium interferes
16. YIELD: U recovery ~90–95% typical (unverified)
17. SIDE_REACTIONS: NO/NO2 evolution; Th co-leaching; V interference
18. LIMITATIONS: acid consumption; impurity separation downstream (SX/IX)
19. SAFETY: HNO3 oxidizer; NO2 toxic; U compounds radiotoxic; NOx fumes
20. REPRESENTATIVE_SCOPE: conventional uranium milling; ISL uses bicarbonate/O2 variant
21. HISTORICAL_NOTE: acid leach standard for hard-rock ores; carbonate leach for sandstone
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: first step of U fuel cycle
23. RELATED_REACTIONS: RXN-000162 (PUREX extraction), ISL bicarbonate route
24. RELATED_MECHANISMS: oxidative acid leaching
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; nuclear fuel cycle references

### RXN-000162 — PUREX uranium/plutonium solvent extraction (schematic)
1. RXN_ID: RXN-000162
2. NAME: PUREX process: uranyl/plutonium nitrate extraction into TBP (schematic)
3. CLASSIFICATION: inorganic; nuclear reprocessing; solvent extraction
4. BALANCED_EQUATION: UO2(NO3)2(aq) + 2 TBP(org) → UO2(NO3)2·2TBP(org)   (Pu4+ co-extracts; separated via reduction/strip steps)
5. REACTANTS: uranyl nitrate + Pu nitrate in nitric acid feed; TBP in kerosene diluent
6. PRODUCTS: loaded organic (U+Pu); stripped separately as UO2(NO3)2 and Pu nitrate streams
7. CONDITIONS: countercurrent mixer–settler; ~3–4 M HNO3; TBP ~30 vol% in kerosene (unverified)
8. SOLVENT: TBP/kerosene organic phase; aqueous nitrate
9. CATALYST_OR_INITIATOR: none; extractant chemistry
10. TEMPERATURE: ambient ~20–30 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: nitrate complex + TBP solvation; Pu(IV)/U(VI) co-extraction; Pu(III) rejection via reductant strip
13. KINETICS: fast extraction; stage efficiency high; crud management
14. THERMODYNAMICS: favorable at high nitrate/HNO3; stripping with dilute acid
15. SELECTIVITY: U/Pu extracted; fission products (Ru, Tc) mostly rejected; Zr/Nb interference managed
16. YIELD: >99% U/Pu recovery typical (unverified)
17. SIDE_REACTIONS: Ru nitrosyl complex formation (crud); TBP degradation; third-phase formation
18. LIMITATIONS: solvent degradation; high-hazard facility; proliferation-sensitive
19. SAFETY: radiological hazards; nitric acid; TBP flammability; criticality control required
20. REPRESENTATIVE_SCOPE: spent fuel reprocessing; PUREX variants (UREX, COEX)
21. HISTORICAL_NOTE: PUREX developed 1950s (US AEC); standard for decades
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: recovers U/Pu from spent fuel; proliferation concern
23. RELATED_REACTIONS: RXN-000161 (leach), RXN-000163 (Li2CO3 precipitation analog)
24. RELATED_MECHANISMS: solvent extraction; actinide speciation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: nuclear engineering references; D093 safety

### RXN-000163 — Lithium carbonate precipitation
1. RXN_ID: RXN-000163
2. NAME: Lithium carbonate manufacture: 2LiCl + Na2CO3 → Li2CO3↓ + 2NaCl (brine/spodumene liquor)
3. CLASSIFICATION: inorganic; industrial precipitation; lithium production
4. BALANCED_EQUATION: 2 LiCl(aq) + Na2CO3(aq) → Li2CO3(s) + 2 NaCl(aq)
5. REACTANTS: 2 mol LiCl (from brine/spodumene leach); 1 mol Na2CO3
6. PRODUCTS: 1 mol Li2CO3 (battery-grade after purification); 2 mol NaCl (recycle)
7. CONDITIONS: ~80–100 °C precipitation; soda ash added to lithium liquor; filtration
8. SOLVENT: aqueous chloride liquor
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~80–100 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: Li2CO3 low solubility drives precipitation; NaCl stays dissolved
13. KINETICS: precipitation kinetics; aging improves purity
14. THERMODYNAMICS: Li2CO3 Ksp small → favorable precipitation
15. SELECTIVITY: Li2CO3 selective; Na2CO3 excess controlled; Mg/Ca impurities co-precipitate if present
16. YIELD: Li recovery ~90%+ typical (unverified)
17. SIDE_REACTIONS: Na2CO3 carryover; Mg(OH)2/CaCO3 co-precipitation from impurities
18. LIMITATIONS: Li2CO3 vs LiOH product split; purification to battery grade (boron removal key)
19. SAFETY: Li compounds irritant; Na2CO3 caustic; high T
20. REPRESENTATIVE_SCOPE: Salar de Atacama brine; spodumene conversion; clay (hectorite)
21. HISTORICAL_NOTE: lithium carbonate dominant Li product since mid-20th c.; battery demand surge post-2010
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: feedstock for Li-ion batteries, ceramics, glass
23. RELATED_REACTIONS: RXN-000019 (Na2CO3 source), RXN-000020
24. RELATED_MECHANISMS: precipitation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; lithium literature

### RXN-000164 — Downs process: molten NaCl electrolysis
1. RXN_ID: RXN-000164
2. NAME: Downs process: 2NaCl(l) → 2Na(l) + Cl2(g) (calcium chloride flux)
3. CLASSIFICATION: inorganic; electrolysis; industrial sodium production
4. BALANCED_EQUATION: 2 NaCl(l) → 2 Na(l) + Cl2(g)
5. REACTANTS: 2 mol NaCl; CaCl2 flux (~58 wt% mixture lowers mp to ~605 °C)
6. PRODUCTS: 2 mol Na(l); 1 mol Cl2(g)
7. CONDITIONS: Downs cell; iron gauze cathode; graphite anode; ~600 °C (unverified)
8. SOLVENT: molten NaCl/CaCl2
9. CATALYST_OR_INITIATOR: none; CaCl2 flux
10. TEMPERATURE: ~600 °C (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: molten-salt electrolysis; Na+ reduction, Cl− oxidation
13. KINETICS: current-limited; Na separation by density/collection
14. THERMODYNAMICS: energy-intensive; E° ~+3 V
15. SELECTIVITY: Na/Cl2 selective; CaCl2 flux inert
16. YIELD: current efficiency ~85–90% typical (unverified)
17. SIDE_REACTIONS: Na vapor loss; back reaction on electrode; Ca reduction trace
18. LIMITATIONS: energy; Na reactivity; CaCl2 flux management
19. SAFETY: molten Na–water explosion; Cl2 toxic; high T/voltage
20. REPRESENTATIVE_SCOPE: sodium metal production; Na for NaOH/chlorate/TiCl4 (Kroll feed)
21. HISTORICAL_NOTE: Downs 1924; standard Na route for a century
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: sodium for chemicals/Ti/Zr production
23. RELATED_REACTIONS: RXN-000125 (Castner–Kellner variant), RXN-000159 (Na→Mg reductant analog)
24. RELATED_MECHANISMS: molten electrolysis
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D028; D036

### RXN-000165 — Pidgeon process: ferrosilicon reduction of MgO
1. RXN_ID: RXN-000165
2. NAME: Pidgeon/ferrosilicon process: 2MgO + Si → 2Mg + SiO2
3. CLASSIFICATION: inorganic; industrial carbothermal/metallothermic reduction
4. BALANCED_EQUATION: 2 MgO(s) + Si(s) → 2 Mg(g) + SiO2(s)   (ferrosilicon reductant; Mg vapor distilled)
5. REACTANTS: 2 mol MgO (calcined magnesite/dolomite); 1 mol Si (as FeSi)
6. PRODUCTS: 2 mol Mg vapor (condensed); 1 mol SiO2 (slag with Fe)
7. CONDITIONS: vacuum retort ~1200 °C; Mg vapor condensed; batch (unverified)
8. SOLVENT: none (solid/molten)
9. CATALYST_OR_INITIATOR: none; FeSi reductant activity depends on Fe content
10. TEMPERATURE: ~1100–1200 °C (unverified)
11. PRESSURE: high vacuum (~1–10 Pa, unverified) to shift Mg vapor
12. MECHANISM_LINK: Si reduces MgO; MgO + Si → Mg + SiO2; equilibrium driven by Mg vapor removal
13. KINETICS: batch retort; vacuum essential for yield
14. THERMODYNAMICS: endothermic; vacuum shifts equilibrium via Mg vapor
15. SELECTIVITY: Mg selective; SiO2 slag; Fe report
16. YIELD: "not reported (unverified)" — batch yield ~80–90% typical (unverified)
17. SIDE_REACTIONS: SiO2 + MgO → Mg2SiO4 (forsterite) consumes MgO if conditions off; Mg loss
18. LIMITATIONS: batch energy intensity; vacuum; Mg vapor handling; China-dominated production
19. SAFETY: Mg vapor flammable; high T; vacuum hazards; FeSi handling
20. REPRESENTATIVE_SCOPE: primary magnesium production (dominant in China)
21. HISTORICAL_NOTE: Pidgeon 1940s; revived 1980s in China; dominant route today
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: produces structural Mg for automotive/aerospace
23. RELATED_REACTIONS: RXN-000166 (electrolytic alternative), RXN-000159 (Mg reductant product)
24. RELATED_MECHANISMS: vacuum metallothermic reduction
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; magnesium metallurgy references

### RXN-000166 — Electrolytic calcium production
1. RXN_ID: RXN-000166
2. NAME: Calcium electrolysis: CaCl2(l) → Ca(l) + Cl2(g)
3. CLASSIFICATION: inorganic; electrolysis; industrial calcium production
4. BALANCED_EQUATION: CaCl2(l) → Ca(l) + Cl2(g)
5. REACTANTS: 1 mol CaCl2 (molten)
6. PRODUCTS: 1 mol Ca(l); 1 mol Cl2(g)
7. CONDITIONS: Downs-type cell; ~800–850 °C; steel cathode collects Ca (unverified)
8. SOLVENT: molten CaCl2
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~800–850 °C (unverified)
11. PRESSURE: near-atmospheric; Cl2 collected
12. MECHANISM_LINK: molten-salt electrolysis; Ca2+ + 2e− → Ca; 2Cl− → Cl2 + 2e−
13. KINETICS: current-limited; Ca collection by density
14. THERMODYNAMICS: energy-intensive; E° ~+3.4 V
15. SELECTIVITY: Ca/Cl2 selective; Na/K impurities if present
16. YIELD: "not reported (unverified)"
17. SIDE_REACTIONS: Ca vapor loss; back reaction; alkali metal impurities from feed
18. LIMITATIONS: high energy; Ca reactivity; small market
19. SAFETY: molten Ca–water explosion; Cl2 toxic; high T/voltage
20. REPRESENTATIVE_SCOPE: calcium metal for desulfurization, alloys, batteries
21. HISTORICAL_NOTE: commercial since early 20th c.; niche market
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: Ca for steel deoxidation/desulfurization
23. RELATED_REACTIONS: RXN-000164 (Na analog), RXN-000165
24. RELATED_MECHANISMS: molten electrolysis
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D028; D036

## D. Synthetic/heavy element production (descriptive records)

### RXN-000167 — Fluorine production: electrolytic HF decomposition
1. RXN_ID: RXN-000167
2. NAME: Fluorine manufacture: 2HF(l) → H2(g) + F2(g) (Moissan electrolysis)
3. CLASSIFICATION: inorganic; electrolysis; fluorine production
4. BALANCED_EQUATION: 2 HF(l) → H2(g) + F2(g)   (electrolyte: KHF2·nHF or anhydrous HF with KF)
5. REACTANTS: 2 mol HF (anhydrous, from RXN-000128); KF electrolyte
6. PRODUCTS: 1 mol H2; 1 mol F2
7. CONDITIONS: electrolytic cell; ~70–130 °C; carbon anode, Monel/copper cathode (unverified); HF vapor pressure managed
8. SOLVENT: molten/anhydrous HF + KF
9. CATALYST_OR_INITIATOR: none; electrochemical oxidation of F−
10. TEMPERATURE: ~70–130 °C (unverified)
11. PRESSURE: near-atmospheric; F2 collected dry
12. MECHANISM_LINK: F− oxidation to F2 at anode; H+ reduction to H2 at cathode; passivation of electrodes critical
13. KINETICS: current-limited; current efficiency ~80–90% (unverified)
14. THERMODYNAMICS: energy-intensive; fluorine overpotential high
15. SELECTIVITY: F2/H2 selective; COF2 from carbon anode minor
16. YIELD: current efficiency ~80–90% typical (unverified)
17. SIDE_REACTIONS: COF2 formation; HF carryover; electrode corrosion
18. LIMITATIONS: extreme corrosivity; fluorine handling; small market (~20 kt/y, unverified)
19. SAFETY: F2 most reactive element — ignites water/organics; HF corrosive; extreme hazards
20. REPRESENTATIVE_SCOPE: F2 for UF6 (nuclear fuel), fluorochemicals, etchants
21. HISTORICAL_NOTE: Moissan 1886 first isolation; industrial electrolysis since ~1940s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: enables nuclear fuel cycle (UF6) and fluorine chemistry
23. RELATED_REACTIONS: RXN-000128 (HF feed)
24. RELATED_MECHANISMS: fluoride electrochemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; D093 safety

### RXN-000168 — Technetium-99m production (molybdenum neutron activation)
1. RXN_ID: RXN-000168
2. NAME: Technetium-99m production: ⁹⁸Mo(n,γ)⁹⁹Mo →β⁻ ⁹⁹ᵐTc →isomeric transition → ⁹⁹Tc
3. CLASSIFICATION: nuclear; radiochemistry; medical isotope production
4. BALANCED_EQUATION: ⁹⁸Mo + n → ⁹⁹Mo; ⁹⁹Mo → ⁹⁹ᵐTc + β⁻ + ν̄ (T½ ~66 h); ⁹⁹ᵐTc → ⁹⁹Tc + γ (T½ ~6.0 h)
5. REACTANTS: ⁹⁸Mo target (enriched Mo-98, (n,γ) route); neutrons (reactor)
6. PRODUCTS: ⁹⁹ᵐTc (generator eluate); ⁹⁹Tc (decay product)
7. CONDITIONS: reactor neutron irradiation; Mo-99/Tc-99m generator (molybdenum breakthrough controlled); ~weekly elution
8. SOLVENT: MoO3/alumina column (fission product Mo-99 route); Mo-98 target solution for (n,γ)
9. CATALYST_OR_INITIATOR: none; nuclear transmutation
10. TEMPERATURE: ambient handling; reactor target T varies (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: neutron capture → β⁻ decay → isomeric transition; generator chemistry (alumina column)
13. KINETICS: governed by half-lives; secular equilibrium in generator
14. THERMODYNAMICS: nuclear decay energetics; 140 keV γ for Tc-99m
15. SELECTIVITY: Tc-99m selective via generator chemistry; Mo breakthrough monitored
16. YIELD: "not reported (unverified)" — MBq-scale per generator
17. SIDE_REACTIONS: Mo-99 breakthrough; Tc-99 (long-lived) accumulation; other fission products in Mo-99 route
18. LIMITATIONS: Mo-99 supply chain fragility; Tc-99m 6 h half-life logistics
19. SAFETY: ionizing radiation; generator shielding; Mo breakthrough testing; Tc-99 long-term waste
20. REPRESENTATIVE_SCOPE: ~80% of nuclear medicine diagnostic scans; SPECT imaging
21. HISTORICAL_NOTE: Tc-99m identified 1938; generator concept 1960s; dominant medical isotope
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: highest-impact medical radionuclide; supply chain criticality
23. RELATED_REACTIONS: RXN-000169 (At-211 analog)
24. RELATED_MECHANISMS: nuclear transmutation; generator equilibria
25. STATUS_AND_EVIDENCE: established; clinical standard
26. REFERENCES_OR_CROSS_REFS: nuclear medicine references; D100

### RXN-000169 — Astatine-211 production (bismuth alpha bombardment)
1. RXN_ID: RXN-000169
2. NAME: Astatine-211 production: ²⁰⁹Bi(α,2n)²¹¹At
3. CLASSIFICATION: nuclear; radiochemistry; alpha-therapy isotope production
4. BALANCED_EQUATION: ²⁰⁹Bi + ⁴He(α) → ²¹¹At + 2n   (Z: 83+2=85 At; A: 209+4−2=211)
5. REACTANTS: ²⁰⁹Bi target; α-particle beam (cyclotron ~28–30 MeV, unverified)
6. PRODUCTS: ²¹¹At (α-emitter, T½ ~7.2 h)
7. CONDITIONS: cyclotron irradiation; radiochemical separation from Bi target (distillation/dry or wet chemistry)
8. SOLVENT: Bi target matrix; separation chemistry varies
9. CATALYST_OR_INITIATOR: none; charged-particle transmutation
10. TEMPERATURE: beam heating (unverified); separation ambient
11. PRESSURE: vacuum beamline; ~atmospheric chemistry
12. MECHANISM_LINK: compound nucleus → evaporation of neutrons → At residue; recoil chemistry
13. KINETICS: beam current limited; production ~GBq-scale per run (unverified)
14. THERMODYNAMICS: nuclear reaction energetics
15. SELECTIVITY: At-211 selective; other activation products separated radiochemically
16. YIELD: "not reported (unverified)" — production-limited by beam time
17. SIDE_REACTIONS: other Bi activation products; At recoil chemistry; target degradation
18. LIMITATIONS: production capacity severely limited; alpha half-life logistics; supply bottleneck for clinical trials
19. SAFETY: α-radiation extreme hazard; target handling; containment critical
20. REPRESENTATIVE_SCOPE: targeted alpha therapy research; ²¹¹At-PSMA etc. trials
21. HISTORICAL_NOTE: At-211 proposed for therapy 1980s; clinical trials ongoing
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: promising alpha-therapy isotope; supply-constrained
23. RELATED_REACTIONS: RXN-000168 (Tc-99m medical isotope analog)
24. RELATED_MECHANISMS: charged-particle activation; recoil separation
25. STATUS_AND_EVIDENCE: established production; clinical research stage
26. REFERENCES_OR_CROSS_REFS: nuclear medicine; D100

### RXN-000170 — Francium-223 production (actinium decay)
1. RXN_ID: RXN-000170
2. NAME: Francium-223 production: ²²⁷Ac →α ²²³Fr
3. CLASSIFICATION: nuclear; radiochemistry; alpha-therapy isotope production
4. BALANCED_EQUATION: ²²⁷Ac → ²²³Fr + ⁴He(α)   (T½ Ac-227 ~21.8 y; Fr-223 T½ ~22 min)
5. REACTANTS: ²²⁷Ac (from ²²⁶Ra neutron activation: ²²⁶Ra(n,γ)²²⁷Ra →β⁻ ²²⁷Ac)
6. PRODUCTS: ²²³Fr (α-emitter)
7. CONDITIONS: Ac-227 source decay; continuous ingrowth/elution of Fr (generator or direct decay)
8. SOLVENT: none (nuclear decay)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ambient
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: α-decay chain; Fr chemically analogous to Cs/K — ion-exchange/emanation chemistry
13. KINETICS: governed by half-lives; Fr-223 short T½ limits use
14. THERMODYNAMICS: nuclear decay energetics (~6.6 MeV α, unverified)
15. SELECTIVITY: Fr-223 from Ac-227 decay selective; other daughters separated chemically
16. YIELD: "not reported (unverified)" — research scale
17. SIDE_REACTIONS: daughter products (At, Bi, Pb isotopes) accumulate; target chemistry complex
18. LIMITATIONS: production microgram-scale; handling extreme; clinical use speculative
19. SAFETY: α-radiation; chemical toxicity; extreme radiological hazard
20. REPRESENTATIVE_SCOPE: fundamental research; potential targeted therapy exploration
21. HISTORICAL_NOTE: francium discovered 1939 (Marguerite Perey); Ac-227 route post-2000
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: research isotope; no industrial use
23. RELATED_REACTIONS: RXN-000171 (Ra production), RXN-000172 (Po analog)
24. RELATED_MECHANISMS: α-decay; generator chemistry
25. STATUS_AND_EVIDENCE: established production; research stage
26. REFERENCES_OR_CROSS_REFS: nuclear chemistry references; D100

### RXN-000171 — Radium-226 production (uranium ore decay)
1. RXN_ID: RXN-000171
2. NAME: Radium-226 production: ²³⁸U decay chain (via ²³⁰Th, ²²⁶Ra)
3. CLASSIFICATION: nuclear; radiochemistry; historical production
4. BALANCED_EQUATION: ²³⁸U → ²³⁴Th → ²³⁴Pa → ²³⁴U → ²³⁰Th → ²²⁶Ra   (multi-step α/β⁻ decay chain; net secular equilibrium)
5. REACTANTS: ²³⁸U ore (pitchblende); time (decay)
6. PRODUCTS: ²²⁶Ra (T½ ~1600 y; α-emitter)
7. CONDITIONS: ore processing; radium separated from uranium/thorium by fractional crystallization/ion exchange (historical)
8. SOLVENT: aqueous processing liquors
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ambient processing
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: secular equilibrium in U-238 series; Ra co-precipitates with BaSO4 (historical method)
13. KINETICS: governed by ²³⁰Th (T½ ~75 ky) intermediate — slow ingrowth limits yield
14. THERMODYNAMICS: nuclear decay chain energetics
15. SELECTIVITY: Ra separated as RaSO4/BaSO4 coprecipitate historically; ion exchange modern
16. YIELD: "not reported (unverified)" — historic gram-scale production
17. SIDE_REACTIONS: daughter ingrowth (Rn-222, etc.); Th/U contamination
18. LIMITATIONS: extremely low yield (ore → trace Ra); radiological hazard; historical only
19. SAFETY: extreme α/γ radiological hazard; historical radium dial painters' tragedy
20. REPRESENTATIVE_SCOPE: historical radium production; neutron sources (Ra-Be); radioluminescent paint
21. HISTORICAL_NOTE: Curies 1898–1902; gram-scale production by US/European plants pre-1940
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical; superseded by reactor-produced isotopes; still used in neutron sources
23. RELATED_REACTIONS: RXN-000170 (Fr from Ra), RXN-000172 (Po from U chain)
24. RELATED_MECHANISMS: decay chains; secular equilibrium
25. STATUS_AND_EVIDENCE: established historically; superseded
26. REFERENCES_OR_CROSS_REFS: nuclear chemistry; D016 history

### RXN-000172 — Polonium-210 production (bismuth neutron activation)
1. RXN_ID: RXN-000172
2. NAME: Polonium-210 production: ²⁰⁹Bi(n,γ)²¹⁰Bi →β⁻ ²¹⁰Po
3. CLASSIFICATION: nuclear; radiochemistry; alpha-source production
4. BALANCED_EQUATION: ²⁰⁹Bi + n → ²¹⁰Bi; ²¹⁰Bi → ²¹⁰Po + β⁻ + ν̄   (²¹⁰Po T½ ~138 d; α ~5.3 MeV)
5. REACTANTS: ²⁰⁹Bi target (natural Bi ~100% Bi-209); reactor neutrons
6. PRODUCTS: ²¹⁰Po (α-emitter)
7. CONDITIONS: reactor irradiation; Bi target in solution/powder; chemical separation of Po from Bi (plating/solvent extraction)
8. SOLVENT: aqueous processing
9. CATALYST_OR_INITIATOR: none; nuclear activation
10. TEMPERATURE: reactor target T (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: neutron capture → β⁻ decay → Po; Po chemistry (metallic, chalcophile) separates from Bi
13. KINETICS: Bi-210 T½ ~5 d limits ingrowth; Po-210 T½ ~138 d
14. THERMODYNAMICS: nuclear energetics
15. SELECTIVITY: Po separated from Bi by electrodeposition/plating or solvent extraction
16. YIELD: "not reported (unverified)" — milligram–gram scale
17. SIDE_REACTIONS: Bi-210 contamination; other activation products
18. LIMITATIONS: production capacity; polonium volatility; extreme hazard
19. SAFETY: α-radiation extreme; Po compounds volatile; contamination control critical
20. REPRESENTATIVE_SCOPE: α-particle sources; spacecraft RTGs (historical); poison cases (Litvinenko)
21. HISTORICAL_NOTE: Marie Curie 1898; Po-210 from Bi-210 route since 1940s; Litvinenko 2006
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: α-source applications; extremely hazardous material
23. RELATED_REACTIONS: RXN-000171 (U-chain Po), RXN-000169 (At analog)
24. RELATED_MECHANISMS: neutron activation; radiochemistry
25. STATUS_AND_EVIDENCE: established production
26. REFERENCES_OR_CROSS_REFS: nuclear chemistry; safety D093; D100

### RXN-000173 — Actinium-227 production (radium neutron activation)
1. RXN_ID: RXN-000173
2. NAME: Actinium-227 production: ²²⁶Ra(n,γ)²²⁷Ra →β⁻ ²²⁷Ac
3. CLASSIFICATION: nuclear; radiochemistry; alpha-therapy isotope production
4. BALANCED_EQUATION: ²²⁶Ra + n → ²²⁷Ra; ²²⁷Ra → ²²⁷Ac + β⁻ + ν̄   (²²⁷Ac T½ ~21.8 y; α ~5.8 MeV)
5. REACTANTS: ²²⁶Ra target (from RXN-000171 supply); reactor neutrons
6. PRODUCTS: ²²⁷Ac (α-emitter)
7. CONDITIONS: reactor irradiation; Ra target handling extreme; Ac separated from Ra/Th (ion exchange/solvent extraction)
8. SOLVENT: aqueous processing
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: reactor target T (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: neutron capture → β⁻ decay → Ac; Ac(III) chemistry separates from Ra(II)
13. KINETICS: Ra-227 T½ ~42 y limits rate; Ac-227 long T½
14. THERMODYNAMICS: nuclear energetics
15. SELECTIVITY: Ac separated by ion exchange/solvent extraction from Ra/Th impurities
16. YIELD: "not reported (unverified)" — microgram-scale production
17. SIDE_REACTIONS: Ra breakthrough; Th contamination; daughter ingrowth (Fr-223, At-219)
18. LIMITATIONS: production severely constrained by Ra-226 supply; extreme hazard
19. SAFETY: α-radiation; Ra/Ac compounds; containment critical
20. REPRESENTATIVE_SCOPE: Ac-227 targeted alpha therapy (Xofigo approved for bone mets)
21. HISTORICAL_NOTE: Ac-227 identified 1902 (Debierne/Giesel); therapeutic use approved 2013 (Xofigo)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: approved radiopharmaceutical; supply-critical alpha emitter
23. RELATED_REACTIONS: RXN-000170 (Fr from Ac), RXN-000171 (Ra feed)
24. RELATED_MECHANISMS: neutron activation; actinide chemistry
25. STATUS_AND_EVIDENCE: established production; clinical use approved
26. REFERENCES_OR_CROSS_REFS: nuclear medicine; D100

### RXN-000174 — Protactinium-231 production (thorium neutron activation)
1. RXN_ID: RXN-000174
2. NAME: Protactinium-231 production: ²³²Th(n,γ)²³³Th →β⁻ ²³³Pa
3. CLASSIFICATION: nuclear; radiochemistry; research isotope production
4. BALANCED_EQUATION: ²³²Th + n → ²³³Th; ²³³Th → ²³³Pa + β⁻ + ν̄   (²³³Pa T½ ~27 d; longer-lived ²³¹Pa T½ ~32.5 ky from ²³³Pa decay chain)
5. REACTANTS: ²³²Th target (monazite-derived); reactor neutrons
6. PRODUCTS: ²³³Pa (and ²³¹Pa via decay chain)
7. CONDITIONS: reactor irradiation; Pa separated from Th matrix (solvent extraction/ion exchange)
8. SOLVENT: aqueous processing
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: reactor target T (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: neutron capture → β⁻ decay → Pa; Pa(V) chemistry (phosphate/fluoride complexes)
13. KINETICS: Th-233 T½ ~22 min; Pa-233 T½ ~27 d
14. THERMODYNAMICS: nuclear energetics
15. SELECTIVITY: Pa separated from Th by solvent extraction (TBP) or ion exchange
16. YIELD: "not reported (unverified)" — research scale
17. SIDE_REACTIONS: Th breakthrough; other activation products; Pa-231 ingrowth slow
18. LIMITATIONS: research quantities only; Pa extremely toxic/radiotoxic
19. SAFETY: α-radiation; Pa compounds highly toxic; containment critical
20. REPRESENTATIVE_SCOPE: research isotope; nuclear data; limited applications
21. HISTORICAL_NOTE: Pa discovered 1913/1917 (Fajans/Göhring, Hahn/Meitner); ²³¹Pa from Th decay
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: research only; extremely rare/toxic
23. RELATED_REACTIONS: RXN-000161 (U analog), RXN-000175 (Np analog)
24. RELATED_MECHANISMS: neutron activation; actinide chemistry
25. STATUS_AND_EVIDENCE: established production; research stage
26. REFERENCES_OR_CROSS_REFS: nuclear chemistry references; D100

### RXN-000175 — Neptunium-237 production (uranium neutron activation)
1. RXN_ID: RXN-000175
2. NAME: Neptunium-237 production: ²³⁸U(n,2n)²³⁷U →β⁻ ²³⁷Np
3. CLASSIFICATION: nuclear; radiochemistry; actinide production
4. BALANCED_EQUATION: ²³⁸U + n → ²³⁷U + 2n; ²³⁷U → ²³⁷Np + β⁻ + ν̄   (²³⁷Np T½ ~2.14 My; α ~4.8 MeV)
5. REACTANTS: ²³⁸U target (enriched/depleted); fast neutrons (reactor)
6. PRODUCTS: ²³⁷Np (first transuranium element; trace quantities)
7. CONDITIONS: reactor irradiation (fast neutron spectrum); Np separated from U matrix (solvent extraction/ion exchange)
8. SOLVENT: aqueous processing
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: reactor target T (unverified)
11. PRESSURE: near-atmospheric
12. MECHANISM_LINK: (n,2n) reaction → U-237 β⁻ decay → Np-237; Np(VI/V) redox chemistry in separation
13. KINETICS: U-237 T½ ~6.75 d; Np-237 long T½; production limited by neutron flux
14. THERMODYNAMICS: nuclear energetics
15. SELECTIVITY: Np separated from U by redox-controlled solvent extraction
16. YIELD: "not reported (unverified)" — milligram-scale production
17. SIDE_REACTIONS: U-238 (n,γ) → U-239 → Pu-239 co-production; other actinides
18. LIMITATIONS: production capacity tiny; extreme radiological hazard
19. SAFETY: α-radiation; Np compounds toxic; containment critical
20. REPRESENTATIVE_SCOPE: research isotope; nuclear data; trace actinide chemistry
21. HISTORICAL_NOTE: Np discovered 1940 (McMillan/Abelson); first transuranium element
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: research only; precursor to Pu production chemistry
23. RELATED_REACTIONS: RXN-000162 (PUREX), RXN-000174 (Pa analog)
24. RELATED_MECHANISMS: neutron activation; actinide redox chemistry
25. STATUS_AND_EVIDENCE: established production; research stage
26. REFERENCES_OR_CROSS_REFS: nuclear chemistry references; D100
