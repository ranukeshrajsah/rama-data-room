---
title: "Reaction Archive — Inorganic Reactions (Part A)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/04_REACTION_ARCHIVE/reactions_inorganic.md
document_type: document
last_reviewed: 2026-11-24
---
# Reaction Archive — Inorganic Reactions (Part A)
- Archive ID: RXN-INORG
- Authoring agent: W
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: RXN-000001 – RXN-000036
- Companion files: `reactions_organic.md`, `reactions_biochem_industrial.md`
- Mechanism links refer to `05_MECHANISM_ARCHIVE/` (MECH- ids).

## REACTION RECORD SCHEMA (26 fields)
1 RXN_ID · 2 NAME · 3 CLASSIFICATION · 4 BALANCED_EQUATION (atoms AND charge) ·
5 REACTANTS (coefficients) · 6 PRODUCTS (coefficients) · 7 CONDITIONS ·
8 SOLVENT · 9 CATALYST_OR_INITIATOR · 10 TEMPERATURE · 11 PRESSURE ·
12 MECHANISM_LINK · 13 KINETICS · 14 THERMODYNAMICS · 15 SELECTIVITY ·
16 YIELD (sourced only; else "not reported (unverified)") · 17 SIDE_REACTIONS ·
18 LIMITATIONS · 19 SAFETY · 20 REPRESENTATIVE_SCOPE · 21 HISTORICAL_NOTE ·
22 INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE · 23 RELATED_REACTIONS ·
24 RELATED_MECHANISMS · 25 STATUS_AND_EVIDENCE · 26 REFERENCES_OR_CROSS_REFS

Values carry units and conditions where applicable. Unconfirmed values are
marked `(unverified)`; missing yields are marked "not reported (unverified)".
No operational detail for hazardous chemistry is given.

<!-- APPEND -->

### RXN-000001 — Synthesis of water from the elements (hydrogen combustion)
1. RXN_ID: RXN-000001
2. NAME: Synthesis of water from the elements
3. CLASSIFICATION: inorganic; redox; combustion; gas-phase
4. BALANCED_EQUATION: 2 H2(g) + O2(g) → 2 H2O(l)
5. REACTANTS: 2 mol H2; 1 mol O2
6. PRODUCTS: 2 mol H2O
7. CONDITIONS: ignition source required; stoichiometric mixture most favorable
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: none; spark/flame initiates radical chain
10. TEMPERATURE: >~570 °C autoignition of H2 in air (unverified); flame >2000 °C
11. PRESSURE: 1 atm typical; detonable over wide range
12. MECHANISM_LINK: radical chain oxidation (H·/·OH/·HO2); see D030 photochemistry notes
13. KINETICS: overall order ~2 in H2 at low pressure (chain regime, unverified)
14. THERMODYNAMICS: ΔH°(l) ≈ −285.8 kJ/mol H2O formed; ΔG° ≈ −237.1 kJ/mol (25 °C)
15. SELECTIVITY: complete combustion to H2O; no organic byproducts possible
16. YIELD: quantitative under complete combustion; "not reported (unverified)" as isolated yield
17. SIDE_REACTIONS: none significant; incomplete combustion impossible for H/O only system
18. LIMITATIONS: explosive hazard; requires careful mixture control
19. SAFETY: H2 flammable (4–75 vol% in air); explosion risk; static ignition
20. REPRESENTATIVE_SCOPE: any H2/O2 mixture; basis of H2 fuel-cell anode chemistry
21. HISTORICAL_NOTE: water synthesis first achieved quantitatively by Cavendish (1781, "inflammable air" combustion)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: defines H2 calorific value; fuel cells reverse this reaction
23. RELATED_REACTIONS: RXN-000002 (electrolytic water splitting, reverse); fuel-cell reactions in reactions_biochem_industrial.md
24. RELATED_MECHANISMS: radical chain mechanisms in 05_MECHANISM_ARCHIVE
25. STATUS_AND_EVIDENCE: established; textbook combustion reaction
26. REFERENCES_OR_CROSS_REFS: D001; D030; standard thermochemical tables (NIST/JANAF)

### RXN-000002 — Electrolysis of water (H2 evolution + O2 evolution)
1. RXN_ID: RXN-000002
2. NAME: Electrolytic decomposition of water
3. CLASSIFICATION: inorganic; redox; electrolysis
4. BALANCED_EQUATION: 2 H2O(l) → 2 H2(g) + O2(g)  (electrolytic, charge balanced: 4 e− transferred)
5. REACTANTS: 2 mol H2O (+ inert electrolyte, e.g., H2SO4 or KOH)
6. PRODUCTS: 2 mol H2 (cathode); 1 mol O2 (anode)
7. CONDITIONS: external DC source; Pt or Ni electrodes typical
8. SOLVENT: water + supporting electrolyte
9. CATALYST_OR_INITIATOR: Pt-group catalysts improve HER/OER kinetics
10. TEMPERATURE: ambient typical; elevated T increases conductivity and kinetics
11. PRESSURE: near-atmospheric product collection typical
12. MECHANISM_LINK: HER (Volmer–Heyrovsky/Tafel) and OER (adsorbate AEM/LOM); see MECH notes in mechanisms_inorganic_biochem.md
13. KINETICS: HER ~first order in H+ at low overpotential (unverified); OER Tafel slope ~60–120 mV/dec
14. THERMODYNAMICS: ΔG° = +237.1 kJ/mol H2O split at 25 °C (1.23 V reversible)
15. SELECTIVITY: Faradaic efficiency ~100% for H2/O2 with pure water; side oxidation possible on anode
16. YIELD: quantitative by charge passed (Faraday's laws)
17. SIDE_REACTIONS: chloride oxidation to Cl2 if brine used (see chlor-alkali RXN-000009); metal anode corrosion
18. LIMITATIONS: energy-intensive; overpotentials ~0.3–0.5 V typical (unverified)
19. SAFETY: H2/O2 explosive mixture; Pt dissolution if anode reversed
20. REPRESENTATIVE_SCOPE: pure water electrolysis; alkaline/PEM electrolyzers; chlor-alkali cell
21. HISTORICAL_NOTE: Nicholson & Carlisle electrolyzed water (1800); industrial H2 by water electrolysis since early 20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: green-H2 production route; photosynthesis is the biological analog
23. RELATED_REACTIONS: RXN-000001; RXN-000025 (chlor-alkali co-electrolysis)
24. RELATED_MECHANISMS: HER/OER mechanisms (proposed vs established status noted in MECH archive)
25. STATUS_AND_EVIDENCE: established industrial/electrochemical process
26. REFERENCES_OR_CROSS_REFS: D028 electrochemistry; D040 energy chemistry

### RXN-000003 — Haber–Bosch ammonia synthesis
1. RXN_ID: RXN-000003
2. NAME: Ammonia synthesis (Haber process)
3. CLASSIFICATION: inorganic; redox; industrial gas-phase catalysis
4. BALANCED_EQUATION: N2(g) + 3 H2(g) ⇌ 2 NH3(g)  (Δn = −2)
5. REACTANTS: 1 mol N2; 3 mol H2 (stoichiometric; industrial feed ~3:1 H2:N2)
6. PRODUCTS: 2 mol NH3 (gas)
7. CONDITIONS: high pressure, elevated T, Fe-based catalyst; recycle of unreacted gas
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: α-Fe with K2O/Al2O3/CaO promoters; Ru-based catalysts for milder conditions
10. TEMPERATURE: ~400–500 °C industrial (unverified exact per plant)
11. PRESSURE: ~150–300 atm (≈15–30 MPa) industrial (unverified)
12. MECHANISM_LINK: associative N2 dissociation on Fe(111) terraces; see MECH-Haber in mechanisms_inorganic_biochem.md
13. KINETICS: rate-determining N≡N dissociation; first order in N2, ~negative order in NH3 (inhibition); apparent Ea ~70–100 kJ/mol (unverified range)
14. THERMODYNAMICS: ΔH° ≈ −92.4 kJ/mol NH3; exothermic → high P and low T thermodynamically favored; equilibrium-limited single-pass conversion
15. SELECTIVITY: NH3 overwhelmingly selective; trace N2H4 possible at high pressure (unverified)
16. YIELD: single-pass conversion modest (~10–20% typical industrial, unverified); total yield >95% with recycle
17. SIDE_REACTIONS: methanation of CO traces; nitride formation on catalyst over time
18. LIMITATIONS: equilibrium-limited; energy-intensive compression; catalyst poisoning by O2/S compounds
19. SAFETY: H2/NH3 flammable/toxic; high-pressure operation; NH3 toxic gas
20. REPRESENTATIVE_SCOPE: fixed N2 + H2 feed; CH4-derived syngas feedstock upstream
21. HISTORICAL_NOTE: Haber 1909 laboratory; Bosch industrialization (BASF, 1913)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: anchor of nitrogen fertilizer industry; ~1–2% of global energy use (unverified figure)
23. RELATED_REACTIONS: RXN-000004 (Ostwald step 1); urea synthesis RXN-000108 (biochem/industrial file)
24. RELATED_MECHANISMS: MECH Haber–Bosch cycle; nitrogenase mechanism MECH-000051
25. STATUS_AND_EVIDENCE: established; among most-studied industrial catalytic reactions
26. REFERENCES_OR_CROSS_REFS: D029 catalysis; D071 reaction engineering; Haber (1918) Nobel lecture

### RXN-000004 — Ostwald process: NH3 catalytic oxidation to NO
1. RXN_ID: RXN-000004
2. NAME: Ammonia oxidation to nitric oxide (Ostwald process, step 1)
3. CLASSIFICATION: inorganic; redox; heterogeneous catalysis
4. BALANCED_EQUATION: 4 NH3(g) + 5 O2(g) → 4 NO(g) + 6 H2O(g)
5. REACTANTS: 4 mol NH3; 5 mol O2
6. PRODUCTS: 4 mol NO; 6 mol H2O
7. CONDITIONS: NH3/O2 mixture ~9–11 vol% NH3 in air; short contact time
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: Pt–Rh gauze (10–13% Rh typical, unverified); Pd alternatives
10. TEMPERATURE: ~850–900 °C at catalyst (unverified)
11. PRESSURE: near-atmospheric to ~9 bar depending on plant (unverified)
12. MECHANISM_LINK: N–H activation, NO desorption from Pt; see MECH-Ostwald
13. KINETICS: first order in NH3 at low conversion; catalyst light-off; Ea strongly negative apparent due to adsorption
14. THERMODYNAMICS: ΔH° ≈ −905 kJ per 4 mol NH3 (per mole NH3 ≈ −226 kJ); strongly exothermic, self-heating
15. SELECTIVITY: NO selectivity ~95–98% typical; N2 byproduct via NH3 decomposition; N2O trace
16. YIELD: NO yield ~95%+ per pass typical (unverified); unreacted NH3 recovered
17. SIDE_REACTIONS: 4 NH3 + 3 O2 → 2 N2 + 6 H2O (undesired decomposition); N2O formation minor
18. LIMITATIONS: Pt loss by volatilization; NH3 slip must be controlled; hot NO corrosion downstream
19. SAFETY: NH3 toxic; NO/NO2 toxic oxidants; Pt gauze ignition hazard; high T
20. REPRESENTATIVE_SCOPE: concentrated NH3 in air; feed preheated
21. HISTORICAL_NOTE: Ostwald 1902; commercialized ~1906 (first nitric acid plant, Weissenstein)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: first step of nitric acid and nitrate fertilizer production
23. RELATED_REACTIONS: RXN-000005 (NO→NO2), RXN-000006 (NO2→HNO3)
24. RELATED_MECHANISMS: MECH-Ostwald Pt cycle; Eley–Rideal surface steps
25. STATUS_AND_EVIDENCE: established; one of oldest large-scale catalytic processes still running
26. REFERENCES_OR_CROSS_REFS: D029; D036 industrial chemistry

### RXN-000005 — NO oxidation to NO2
1. RXN_ID: RXN-000005
2. NAME: Oxidation of nitric oxide to nitrogen dioxide
3. CLASSIFICATION: inorganic; redox; gas-phase
4. BALANCED_EQUATION: 2 NO(g) + O2(g) → 2 NO2(g)
5. REACTANTS: 2 mol NO; 1 mol O2
6. PRODUCTS: 2 mol NO2
7. CONDITIONS: gas mixture cooled below ~150 °C for appreciable rate in absorber context
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: none required; homogeneous gas-phase radical mechanism
10. TEMPERATURE: rate strongly T-dependent; fast below ~150 °C, slow at Ostwald exit T
11. PRESSURE: higher P favors rate and absorption
12. MECHANISM_LINK: N2O3-mediated termolecular path at low T; radical chain at high T; see MECH-NOx chemistry notes
13. KINETICS: third order overall (2 in NO, 1 in O2) at low T: rate ∝ [NO]²[O2] (established textbook form)
14. THERMODYNAMICS: ΔH° ≈ −114 kJ per mol NO2 formed; exothermic, favors low T kinetically but equilibrium favors NO2 at low T
15. SELECTIVITY: NO2 quantitative; N2O4 dimer equilibrium below ~140 °C: 2 NO2 ⇌ N2O4
16. YIELD: effectively quantitative in absorber columns
17. SIDE_REACTIONS: N2O4 formation; NO2 hydrolysis begins in water (see RXN-000006)
18. LIMITATIONS: reversibility at high T; N2O4 complicates absorption design
19. SAFETY: NO/NO2 toxic brown gas; supports combustion; corrosion of metals by HNO3 formed downstream
20. REPRESENTATIVE_SCOPE: Ostwald off-gas; flue NOx; environmental NOx chemistry
21. HISTORICAL_NOTE: mechanism debated (N2O3 vs radical) for decades; current consensus mixed regime (unverified detail)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: links ammonia oxidation to nitric acid absorption; environmental NOx → acid rain chemistry
23. RELATED_REACTIONS: RXN-000004 (Ostwald step 1), RXN-000006 (NO2 absorption)
24. RELATED_MECHANISMS: termolecular N2O3 mechanism (proposed historically; mixed evidence)
25. STATUS_AND_EVIDENCE: established overall; mechanistic details (termolecular vs radical) partly contested
26. REFERENCES_OR_CROSS_REFS: D026 kinetics; D041 environmental; D043 atmospheric

### RXN-000006 — Absorption of NO2 in water to nitric acid
1. RXN_ID: RXN-000006
2. NAME: Nitric acid manufacture by NO2 absorption (Ostwald process, step 2)
3. CLASSIFICATION: inorganic; disproportionation; industrial absorption
4. BALANCED_EQUATION: 3 NO2(g) + H2O(l) → 2 HNO3(aq) + NO(g)
5. REACTANTS: 3 mol NO2; 1 mol H2O
6. PRODUCTS: 2 mol HNO3; 1 mol NO (recycled to RXN-000005)
7. CONDITIONS: countercurrent absorption tower; dilute acid product
8. SOLVENT: water
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: near-ambient to ~30 °C (unverified)
11. PRESSURE: ~1 atm; pressurized variants exist
12. MECHANISM_LINK: NO2 + N2O4 hydrolysis through HNO2/HNO3 intermediates; established absorption chemistry
13. KINETICS: fast gas-liquid absorption; rate limited by mass transfer and NO re-oxidation downstream
14. THERMODYNAMICS: disproportionation; ΔH mildly exothermic (unverified exact); NO recycling makes overall NO2→HNO3 efficient
15. SELECTIVITY: HNO3 selective; NO byproduct recycled; trace HNO2 possible
16. YIELD: overall >95% NO→HNO3 with recycle loop (unverified figure)
17. SIDE_REACTIONS: NO escape (recovered); nitrous acid traces; tail-gas NOx requires abatement
18. LIMITATIONS: dilute acid product requires concentration step; NO recycle adds compressor duty
19. SAFETY: HNO3 strong oxidizer/corrosive; NOx toxic; brown NO2 fumes
20. REPRESENTATIVE_SCOPE: Ostwald plant tail gas; laboratory prep of dilute HNO3 from NO2
21. HISTORICAL_NOTE: Ostwald absorption process commercialized early 20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: completes nitric acid route to fertilizers, explosives precursors (regulated), nitrates
23. RELATED_REACTIONS: RXN-000004, RXN-000005
24. RELATED_MECHANISMS: N2O4/NO2 hydrolysis; nitrous acid intermediates
25. STATUS_AND_EVIDENCE: established industrial process
26. REFERENCES_OR_CROSS_REFS: D036; inorganic acid manufacture reviews

### RXN-000007 — Contact process: SO2 oxidation to SO3
1. RXN_ID: RXN-000007
2. NAME: Sulfuric acid manufacture — SO2 catalytic oxidation (Contact process)
3. CLASSIFICATION: inorganic; redox; heterogeneous catalysis
4. BALANCED_EQUATION: 2 SO2(g) + O2(g) ⇌ 2 SO3(g)
5. REACTANTS: 2 mol SO2; 1 mol O2
6. PRODUCTS: 2 mol SO3 (absorbed downstream as oleum/H2SO4)
7. CONDITIONS: excess air (O2/SO2 ~1.5–2.5), recycle of unconverted gas
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: V2O5 on silica/silicate carrier (alkali-promoted); Pt historically
10. TEMPERATURE: ~430–450 °C converter inlet (unverified)
11. PRESSURE: ~1 atm modern; older plants pressurized
12. MECHANISM_LINK: Mars–van Krevelen redox over V5+/V4+; see MECH-Contact V2O5 cycle
13. KINETICS: first order in SO2, ~0.5–1 order in O2 depending on regime (unverified); light-off
14. THERMODYNAMICS: ΔH° ≈ −198 kJ per mol SO2; exothermic → equilibrium-limited at high T; low T kinetically limited → multi-bed adiabatic converters
15. SELECTIVITY: SO3 selective >99%; SO2 slip controlled by absorber
16. YIELD: per-pass SO2 conversion ~99%+ in modern double-contact plants (unverified); overall ~99.7%
17. SIDE_REACTIONS: SO3 + H2O direct hydration avoided (acid mist); catalyst sulfation deactivation
18. LIMITATIONS: equilibrium-limited; SO3 hydration thermodynamics favors oleum route; V2O5 deactivates if feed has As/halides
19. SAFETY: SO2 toxic; SO3 violently reactive with water; H2SO4 corrosive
20. REPRESENTATIVE_SCOPE: smelter off-gas; sulfur-burning plants; flue desulfurization feed
21. HISTORICAL_NOTE: vanadium catalyst introduced ~1920 (Schmiedel/Schmidt-Mailer); still dominant chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: H2SO4 is the highest-volume industrial chemical; battery acid, fertilizer (superphosphate), pickling
23. RELATED_REACTIONS: RXN-000008 (SO3 + H2O → H2SO4)
24. RELATED_MECHANISMS: Mars–van Krevelen mechanism; surface redox cycles
25. STATUS_AND_EVIDENCE: established; one of largest catalytic processes globally
26. REFERENCES_OR_CROSS_REFS: D029; D036; Ullmann's Encyclopedia of Industrial Chemistry

### RXN-000008 — SO3 hydration to sulfuric acid (oleum route)
1. RXN_ID: RXN-000008
2. NAME: Sulfuric acid formation from SO3 (contact-process absorption)
3. CLASSIFICATION: inorganic; acid formation; industrial absorption
4. BALANCED_EQUATION: SO3(g) + H2O(l) → H2SO4(l)   (overall; implemented via oleum: SO3 + H2SO4 → H2S2O7, then + H2O → 2 H2SO4)
5. REACTANTS: 1 mol SO3; 1 mol H2O
6. PRODUCTS: 1 mol H2SO4
7. CONDITIONS: SO3 absorbed into circulating 98–99% H2SO4 forming oleum; diluted afterward
8. SOLVENT: concentrated H2SO4 (circulating acid)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: absorber ~40–80 °C (unverified); dilution exothermic — controlled
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: H2S2O7 (disulfuric acid) intermediate; established absorption chemistry
13. KINETICS: gas-liquid mass transfer limited; heat removal controls mist formation
14. THERMODYNAMICS: direct SO3+H2O gas hydration thermodynamically fine but kinetically gives stable mist; oleum route avoids mist
15. SELECTIVITY: H2SO4 selective; SO3 slip recycled
16. YIELD: >99% overall SO2→H2SO4 (unverified figure)
17. SIDE_REACTIONS: oleum formation; heat of dilution hazard if uncontrolled
18. LIMITATIONS: acid mist/fume handling; heat integration critical
19. SAFETY: SO3 and oleum violently reactive with water; severe burns; mist respirator required
20. REPRESENTATIVE_SCOPE: all contact plants; oleum transport and subsequent dilution
21. HISTORICAL_NOTE: oleum absorption standard since mid-20th c. replacing direct hydration towers
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: finishes H2SO4 manufacture — largest-volume chemical commodity
23. RELATED_REACTIONS: RXN-000007
24. RELATED_MECHANISMS: none beyond surface/absorption chemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; Ullmann's

### RXN-000009 — Chlor-alkali: brine electrolysis
1. RXN_ID: RXN-000009
2. NAME: Electrolysis of sodium chloride solution (chlor-alkali process)
3. CLASSIFICATION: inorganic; electrolysis; industrial redox
4. BALANCED_EQUATION: 2 NaCl(aq) + 2 H2O(l) → 2 NaOH(aq) + Cl2(g) + H2(g)
5. REACTANTS: 2 mol NaCl; 2 mol H2O
6. PRODUCTS: 2 mol NaOH; 1 mol Cl2; 1 mol H2 (co-products at separate electrodes)
7. CONDITIONS: ~3–4 mol/L brine; membrane or (legacy) mercury cell
8. SOLVENT: aqueous NaCl brine
9. CATALYST_OR_INITIATOR: dimensionally stable anode (DSA: RuO2/IrO2 on Ti); cathode Ni or Hg
10. TEMPERATURE: ~80–90 °C (unverified)
11. PRESSURE: ~1–3 bar Cl2 collection (unverified)
12. MECHANISM_LINK: Cl− oxidation to Cl2 at anode; water reduction to H2 at cathode; membrane blocks Cl2/OH− mixing
13. KINETICS: current efficiency >96% Cl2 typical; cell voltage ~3.0–3.5 V incl. overpotentials (unverified)
14. THERMODYNAMICS: ΔG ≈ +2 × 421.7 kJ per 2 mol NaCl (≈2.18 V reversible; overpotential raises actual)
15. SELECTIVITY: Cl2 selective at anode only if cathode/anolyte separated; O2 byproduct if anolyte depleted
16. YIELD: quantitative by charge; cell current efficiency reported per plant
17. SIDE_REACTIONS: anode O2 evolution when NaCl depleted; mercury-cell amalgam chemistry (legacy); membrane fouling
18. LIMITATIONS: salt consumption; mercury-cell phase-out; energy-intensive (~2.2–2.4 MWh/t NaOH, unverified)
19. SAFETY: Cl2 toxic oxidizer; H2 flammable; mercury-cell legacy hazard; NaOH corrosive
20. REPRESENTATIVE_SCOPE: saturated brine; membrane cells dominate new capacity
21. HISTORICAL_NOTE: Castner–Kellner mercury process (1892); membrane cells dominant since ~1980s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: major source of NaOH, Cl2, H2; Cl2 → PVC, bleach, water treatment
23. RELATED_REACTIONS: RXN-000010 (Cl2 + NaOH cold → bleach), RXN-000011 (bleaching powder)
24. RELATED_MECHANISMS: chlorine evolution mechanism on DSA (adsorbed Cl coverage)
25. STATUS_AND_EVIDENCE: established; textbook industrial electrolysis
26. REFERENCES_OR_CROSS_REFS: D028; D036; Ullmann's Chlor-Alkali

### RXN-000010 — Chlorine disproportionation in cold dilute alkali (bleach liquor)
1. RXN_ID: RXN-000010
2. NAME: Cold alkaline disproportionation of chlorine (sodium hypochlorite formation)
3. CLASSIFICATION: inorganic; disproportionation; halogen chemistry
4. BALANCED_EQUATION: Cl2(g) + 2 NaOH(aq) → NaCl(aq) + NaOCl(aq) + H2O(l)
5. REACTANTS: 1 mol Cl2; 2 mol NaOH (cold, dilute)
6. PRODUCTS: 1 mol NaCl; 1 mol NaOCl; 1 mol H2O
7. CONDITIONS: cold (0–20 °C, unverified) dilute NaOH; fast mixing
8. SOLVENT: aqueous NaOH (~10–15 wt%, unverified)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: keep cold; heat shifts product distribution toward chlorate
11. PRESSURE: ~1 atm Cl2 feed
12. MECHANISM_LINK: Cl2 + OH− → HOCl + Cl− then HOCl + OH− → OCl− + H2O; established
13. KINETICS: fast ionic reaction; limited by Cl2 dissolution/mass transfer
14. THERMODYNAMICS: disproportionation driven by HOCl acidity (pKa ~7.5); cold conditions suppress chlorate pathway
15. SELECTIVITY: OCl− selective at low T; ClO3− appears on heating (see RXN-000011)
16. YIELD: near-quantitative conversion of Cl2 to OCl− under controlled cold conditions
17. SIDE_REACTIONS: 3 NaOCl → NaClO3 + 2 NaCl on warming (RXN-000011); OCl− decomposition 2 OCl− → 2 Cl− + O2 (catalyzed)
18. LIMITATIONS: OCl− unstable with heat/metal ions/light; must keep dilute and cold
19. SAFETY: Cl2 toxic; NaOCl oxidizer/corrosive; incompatible with acids (Cl2 release)
20. REPRESENTATIVE_SCOPE: bleach manufacture; on-site generation; water chlorination
21. HISTORICAL_NOTE: Berthollet's 1785 preparation of "eau de Javel"; industrial bleach since 19th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: sodium hypochlorite — top-volume disinfectant/bleach chemical
23. RELATED_REACTIONS: RXN-000009 (Cl2 source), RXN-000011 (chlorate on heating)
24. RELATED_MECHANISMS: disproportionation; HOCl/OCl− acid-base equilibrium
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D011 general inorganic; water-treatment literature

### RXN-000011 — Hypochlorite disproportionation to chlorate on heating
1. RXN_ID: RXN-000011
2. NAME: Thermal disproportionation of hypochlorite to chlorate
3. CLASSIFICATION: inorganic; disproportionation; halogen oxoanion chemistry
4. BALANCED_EQUATION: 3 NaOCl(aq) → NaClO3(aq) + 2 NaCl(aq)  (on heating)
5. REACTANTS: 3 mol NaOCl
6. PRODUCTS: 1 mol NaClO3; 2 mol NaCl
7. CONDITIONS: heating of concentrated OCl− solution (typically >~50–60 °C, unverified); slow disproportionation
8. SOLVENT: aqueous
9. CATALYST_OR_INITIATOR: metal-ion impurities (Ni2+, Cu2+, Co2+) catalyze; chloride inhibits (unverified details)
10. TEMPERATURE: elevated; rate increases strongly with T
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: successive disproportionation via ClO·/ClO2− intermediates; partially elucidated
13. KINETICS: complex autocatalytic behavior reported (unverified); first-order-ish OCl− decay after induction
14. THERMODYNAMICS: disproportionation to stable ClO3− + Cl−; thermodynamically favorable on heating
15. SELECTIVITY: ClO3− forms at expense of OCl−; O2 evolution competes: 2 OCl− → 2 Cl− + O2
16. YIELD: stoichiometric per equation; actual yields depend on conditions (unverified)
17. SIDE_REACTIONS: O2 evolution; possible perchlorate traces at extreme conditions (unverified)
18. LIMITATIONS: hypochlorite bleach must be kept cold; chlorate is regulated impurity (drinking water limits)
19. SAFETY: NaClO3 strong oxidizer; mixing with organics/acid hazardous; O2 release
20. REPRESENTATIVE_SCOPE: bleach liquor storage upsets; chlorate production routes (modified)
21. HISTORICAL_NOTE: chlorate manufacture historically via this disproportionation (Mathieson process)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: chlorate → ClO2 (paper pulp bleaching), KClO3 explosives precursor (regulated)
23. RELATED_REACTIONS: RXN-000010
24. RELATED_MECHANISMS: chlorine oxoanion redox ladder
25. STATUS_AND_EVIDENCE: established disproportionation; detailed mechanism still debated (proposed)
26. REFERENCES_OR_CROSS_REFS: Greenwood & Earnshaw Chemistry of the Elements; pulp-bleaching literature

### RXN-000012 — Bleaching powder manufacture
1. RXN_ID: RXN-000012
2. NAME: Formation of calcium hypochlorite/chloride (bleaching powder, "chlorinated lime")
3. CLASSIFICATION: inorganic; halogen chemistry; industrial preparation
4. BALANCED_EQUATION: Ca(OH)2(s) + Cl2(g) → CaOCl2(s) + H2O(l)
   (CaOCl2 = Ca(OCl)Cl, calcium chloro-hypochlorite)
5. REACTANTS: 1 mol Ca(OH)2; 1 mol Cl2
6. PRODUCTS: 1 mol CaOCl2; 1 mol H2O
7. CONDITIONS: dry slaked lime contacted with Cl2 gas; excess lime used to limit moisture
8. SOLVENT: none (solid–gas reaction)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ambient to ~40 °C (unverified)
11. PRESSURE: ~1 atm Cl2
12. MECHANISM_LINK: Cl2 disproportionation on basic solid surface; established qualitative chemistry
13. KINETICS: gas–solid diffusion limited; complete with excess lime
14. THERMODYNAMICS: exothermic disproportionation on basic substrate; favorable
15. SELECTIVITY: mixed Ca(OCl)Cl product; CaCl2/Ca(OCl)2 mixtures depending on stoichiometry (unverified distribution)
16. YIELD: "available chlorine" assay ~35% typical commercial product (unverified figure)
17. SIDE_REACTIONS: moisture → Ca(OCl)2 + CaCl2 mixtures; Ca(OCl)2 decomposition on storage
18. LIMITATIONS: inferior to liquid NaOCl for most modern uses; storage instability; dust hazard
19. SAFETY: oxidizer; incompatible with acids/organics; Cl2 exposure during manufacture
20. REPRESENTATIVE_SCOPE: lime + chlorine gas; historical water treatment and bleaching
21. HISTORICAL_NOTE: Tennant's bleaching powder (1799/1800); first industrial chlorine chemical product
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical disinfectant; largely displaced by NaOCl/Ca(OCl)2
23. RELATED_REACTIONS: RXN-000010, RXN-000009
24. RELATED_MECHANISMS: solid-state disproportionation of Cl2
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: history of chemistry D091; Greenwood & Earnshaw

### RXN-000013 — Thermal decomposition of limestone (calcination)
1. RXN_ID: RXN-000013
2. NAME: Calcination of calcium carbonate to quicklime
3. CLASSIFICATION: inorganic; thermal decomposition; pyrometallurgical
4. BALANCED_EQUATION: CaCO3(s) → CaO(s) + CO2(g)
5. REACTANTS: 1 mol CaCO3 (limestone/chalk/marble)
6. PRODUCTS: 1 mol CaO; 1 mol CO2
7. CONDITIONS: kiln ~900–1100 °C; countercurrent heat recovery typical
8. SOLVENT: none
9. CATALYST_OR_INITIATOR: none (endothermic decomposition)
10. TEMPERATURE: decomposition onset ~600 °C at pCO2=1 atm; industrial ~900–1100 °C
11. PRESSURE: ~1 atm; CO2 partial pressure matters for equilibrium
12. MECHANISM_LINK: nucleation-and-growth decomposition; interface-controlled (established general solid-state kinetics)
13. KINETICS: rate depends on T, pCO2, particle size; shrinking-core model fits well (unverified for specific ore)
14. THERMODYNAMICS: ΔH° ≈ +178 kJ/mol; ΔG° = 0 near T ≈ 894 °C at pCO2 = 1 atm (thermodynamic decomposition temperature)
15. SELECTIVITY: CaO selective; MgCO3 impurity decomposes similarly at higher T; SiO2 inert
16. YIELD: ~95–98% CaO yield typical industrial (unverified figure)
17. SIDE_REACTIONS: overburning reduces reactivity; undersintering wastes fuel
18. LIMITATIONS: energy-intensive; CO2 emissions; product quality depends on feed purity
19. SAFETY: CaO exothermic hydration hazard (lime burns); kiln dust; CO2 asphyxiation in enclosed areas
20. REPRESENTATIVE_SCOPE: limestone, chalk, marble; also MgCO3, SrCO3, BaCO3 analogs
21. HISTORICAL_NOTE: lime burning — one of oldest chemical industries (Roman concrete, mortar)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: CaO → mortar, steel flux, glass, Ca(OH)2, calcium carbide
23. RELATED_REACTIONS: RXN-000014 (CaO + SiO2), RXN-000035 (CaCO3 precipitation reverse, lime softening)
24. RELATED_MECHANISMS: solid-state decomposition kinetics (Avrami/Erofeev models)
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D039 ceramics/cement; D076 soil chemistry (lime amendment)

### RXN-000014 — Silicate formation (CaO + SiO2 slag)
1. RXN_ID: RXN-000014
2. NAME: Formation of calcium silicate (metallurgical slag / cement chemistry)
3. CLASSIFICATION: inorganic; oxide combination; high-T materials chemistry
4. BALANCED_EQUATION: CaO(s) + SiO2(s) → CaSiO3(s)   (also: 2 CaO + SiO2 → Ca2SiO4; 3 CaO + SiO2 → Ca3SiO5)
5. REACTANTS: 1 mol CaO; 1 mol SiO2
6. PRODUCTS: 1 mol CaSiO3 (wollastonite-type metasilicate)
7. CONDITIONS: high T (~>1200 °C in slag/blast furnace); slow solid-state diffusion
8. SOLVENT: none (solid-state)
9. CATALYST_OR_INITIATOR: none; liquid slag accelerates mixing
10. TEMPERATURE: >1200 °C typical slag; cement clinker ~1450 °C for alite/belite formation (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: solid-state diffusion/reaction at oxide interfaces; liquid-phase assisted in slag
13. KINETICS: diffusion-limited; parabolic growth of product layer (typical ceramic kinetics, unverified specifics)
14. THERMODYNAMICS: ΔG becomes negative at high T; Ca2SiO4 and Ca3SiO5 also stable depending on CaO:SiO2 ratio
15. SELECTIVITY: phase assemblage depends on bulk CaO/SiO2 ratio and T (CaO–SiO2 phase diagram governs)
16. YIELD: "not reported (unverified)" as isolated yield; slag is complex multiphase
17. SIDE_REACTIONS: formation of Ca2SiO4, Ca3SiO5, Ca-silicate solid solutions; MgO/Al2O3 incorporation
18. LIMITATIONS: requires high T and intimate mixing; metastable phases common in cement
19. SAFETY: molten slag severe burn hazard; dust
20. REPRESENTATIVE_SCOPE: blast-furnace slag; cement clinker (alite Ca3SiO5, belite Ca2SiO4); wollastonite synthesis
21. HISTORICAL_NOTE: cement chemistry (Vicat 1818, Aspdin Portland cement 1824) exploits CaO–SiO2 system
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: cement is most-used construction material; slag cement and aggregates
23. RELATED_REACTIONS: RXN-000013 (CaO source); cement hydration chemistry deferred to D039 treatise
24. RELATED_MECHANISMS: solid-state reaction kinetics; cement hydration mechanisms (to be expanded in D039)
25. STATUS_AND_EVIDENCE: established; phase equilibria well characterized
26. REFERENCES_OR_CROSS_REFS: D039 ceramics/glass/cement; phase-diagram texts (Ehlers "The Interpretation of Geological Phase Diagrams")

### RXN-000015 — Roasting of zinc sulfide
1. RXN_ID: RXN-000015
2. NAME: Oxidative roasting of sphalerite (ZnS) to ZnO
3. CLASSIFICATION: inorganic; pyrometallurgy; heterogeneous oxidation
4. BALANCED_EQUATION: 2 ZnS(s) + 3 O2(g) → 2 ZnO(s) + 2 SO2(g)
5. REACTANTS: 2 mol ZnS; 3 mol O2
6. PRODUCTS: 2 mol ZnO; 2 mol SO2
7. CONDITIONS: fluidized-bed or hearth roaster; ~900–1000 °C (unverified)
8. SOLVENT: none
9. CATALYST_OR_INITIATOR: none; excess air ensures complete sulfide oxidation
10. TEMPERATURE: ~900–1000 °C to keep ZnO sinter-free and SO2 oxidizable
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: sulfide oxidation at particle surfaces; shrinking-core kinetics; SO2→SO3 downstream via Contact (RXN-000007)
13. KINETICS: mixed chemical-diffusion control; particle size critical; roasting rate studies classical (unverified specifics)
14. THERMODYNAMICS: strongly exothermic; ΔH° ≈ −879 kJ per 2 mol ZnS (per mol ZnS ≈ −439 kJ, unverified exact)
15. SELECTIVITY: ZnO selective; ZnSO4 forms if temperature too low (<~650 °C, unverified); iron impurities report to cinder
16. YIELD: Zn recovery >95% typical modern roasters (unverified)
17. SIDE_REACTIONS: ZnO + SO2 ⇌ ZnSO4 (reverse, at lower T); Pb/Ag impurities oxidize
18. LIMITATIONS: SO2 must be captured (acid plant or scrubbing); dust losses; energy demand
19. SAFETY: SO2 toxic; ZnO fume → metal-fume fever on acute inhalation; dust explosion risk for sulfide concentrates
20. REPRESENTATIVE_SCOPE: ZnS concentrates; PbS (galena) roast → PbO + SO2 analog
21. HISTORICAL_NOTE: roasting practice ancient for copper/lead; modern fluidized-bed roasters mid-20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: Zn production (~13–14 Mt/yr class, unverified); SO2 → sulfuric acid co-product credit
23. RELATED_REACTIONS: RXN-000016 (ZnO reduction), RXN-000007 (SO2 use)
24. RELATED_MECHANISMS: sulfide oxidation kinetics; shrinking-core model
25. STATUS_AND_EVIDENCE: established pyrometallurgical process
26. REFERENCES_OR_CROSS_REFS: D067 transition-metal extraction; Ullmann's Zinc

### RXN-000016 — Carbothermic reduction of ZnO
1. RXN_ID: RXN-000016
2. NAME: Zinc oxide reduction by coke (imperial smelting / retort)
3. CLASSIFICATION: inorganic; pyrometallurgy; carbothermic reduction
4. BALANCED_EQUATION: ZnO(s) + C(s) → Zn(g) + CO(g)   (at ~1000–1100 °C; CO2 path possible at lower T)
5. REACTANTS: 1 mol ZnO; 1 mol C
6. PRODUCTS: 1 mol Zn (vapor); 1 mol CO
7. CONDITIONS: ~1000–1100 °C; Zn distilled off as vapor, condensed
8. SOLVENT: none
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: >~977 °C (Zn boiling point 907 °C) to keep Zn gaseous; industrial ~1000–1100 °C (unverified)
11. PRESSURE: ~1 atm; slight vacuum aids Zn removal (unverified)
12. MECHANISM_LINK: Boudouard equilibrium supplies CO; ZnO + CO → Zn + CO2 then CO2 + C → 2 CO; see RXN-000017
13. KINETICS: gas–solid reduction; CO/CO2 ratio governed by Boudouard equilibrium at T
14. THERMODYNAMICS: endothermic; requires high T; Zn volatility is the separation driver
15. SELECTIVITY: Zn selective; Pb/Cd co-distill ( Cd more volatile) — separation by condensation temperature
16. YIELD: Zn recovery ~90–95% typical (unverified)
17. SIDE_REACTIONS: ZnO + CO2 → Zn + 2 CO2 is not balanced — actual competing path is ZnO + CO → Zn + CO2 already in main equation; reoxidation of Zn vapor if product gas contacts air on cooling
18. LIMITATIONS: energy-intensive; Zn vapor handling; fume collection
19. SAFETY: Zn fume hazard; CO toxic; high-T equipment
20. REPRESENTATIVE_SCOPE: roasted ZnO; also PbO→Pb, CdO→Cd carbothermic reductions
21. HISTORICAL_NOTE: retort process ancient for zinc; electrothermal process mid-20th c. reduced energy
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: metallic Zn for galvanizing (~50% of use, unverified), brass, die-casting
23. RELATED_REACTIONS: RXN-000015, RXN-000017 (Boudouard)
24. RELATED_MECHANISMS: Boudouard equilibrium; gas–solid reduction kinetics
25. STATUS_AND_EVIDENCE: established; modern variant = Imperial Smelting Furnace (ISF)
26. REFERENCES_OR_CROSS_REFS: D067; Ullmann's Zinc

### RXN-000017 — Boudouard reaction (carbon gasification equilibrium)
1. RXN_ID: RXN-000017
2. NAME: Boudouard equilibrium: C + CO2 ⇌ 2 CO
3. CLASSIFICATION: inorganic; gas–solid equilibrium; blast-furnace chemistry
4. BALANCED_EQUATION: C(s) + CO2(g) ⇌ 2 CO(g)   (Δn = +1)
5. REACTANTS: 1 mol C (coke/coal char); 1 mol CO2
6. PRODUCTS: 2 mol CO
7. CONDITIONS: >~700 °C appreciable forward rate; equilibrium CO% rises with T
8. SOLVENT: none
9. CATALYST_OR_INITIATOR: alkali/alkaline-earth impurities catalyze; Fe surfaces catalyze
10. TEMPERATURE: ~700–1000 °C typical furnace zone (unverified)
11. PRESSURE: furnace pressure ~1–3 bar; lower P favors CO
12. MECHANISM_LINK: surface oxygen exchange at carbon edges/defects; established general mechanism, details debated (unverified specifics)
13. KINETICS: first order in CO2 at low conversion; pore-diffusion limited in char (classical kinetics)
14. THERMODYNAMICS: endothermic ΔH° ≈ +172 kJ/mol; equilibrium strongly T- and P-dependent (Ellingham analysis)
15. SELECTIVITY: CO selective above ~700 °C; below, CO2 + 2 C → ? back-reaction deposits carbon (soot)
16. YIELD: equilibrium-limited; approach to equilibrium in bosh hearth fast, shaft slower
17. SIDE_REACTIONS: carbon deposition (coking) on cooling; CO disproportionation 2 CO → C + CO2 below ~500 °C
18. LIMITATIONS: requires high T and reactive carbon surface; ash impurities inhibit
19. SAFETY: CO toxic; high-T furnace; dust
20. REPRESENTATIVE_SCOPE: coke, charcoal, coal char; blast furnace, gasifiers, reduction processes
21. HISTORICAL_NOTE: Boudouard 1905 equilibrium measurement; cornerstone of Ellingham diagrams (1910s)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: sets CO/CO2 ratio for all carbothermic metallurgy and gasification
23. RELATED_REACTIONS: RXN-000016, RXN-000018 (indirect Fe2O3 reduction)
24. RELATED_MECHANISMS: surface exchange kinetics; Ellingham thermodynamics
25. STATUS_AND_EVIDENCE: established; equilibrium well known, mechanism partially contested
26. REFERENCES_OR_CROSS_REFS: D067; metallurgical thermodynamics texts

### RXN-000018 — Indirect reduction of hematite by CO (blast furnace)
1. RXN_ID: RXN-000018
2. NAME: Reduction of iron(III) oxide by carbon monoxide (blast furnace)
3. CLASSIFICATION: inorganic; pyrometallurgy; gas–solid reduction
4. BALANCED_EQUATION: Fe2O3(s) + 3 CO(g) → 2 Fe(s) + 3 CO2(g)   (in practice via Fe3O4/FeO intermediates and direct C reduction)
5. REACTANTS: 1 mol Fe2O3; 3 mol CO (overall)
6. PRODUCTS: 2 mol Fe (pig iron); 3 mol CO2 (top gas)
7. CONDITIONS: blast furnace ~2000 °C flame zone / ~1000–1500 °C shaft; CO-rich ascending gas
8. SOLVENT: none
9. CATALYST_OR_INITIATOR: coke combustion provides heat and CO; limestone flux (see RXN-000014)
10. TEMPERATURE: hearth ~1500–2000 °C; reduction zone ~800–1100 °C (unverified)
11. PRESSURE: slight positive pressure ~1–2 bar (unverified)
12. MECHANISM_LINK: stepwise Fe2O3→Fe3O4→FeO→Fe; gas–solid and direct carbon reduction parallel paths
13. KINETICS: indirect path fast at high CO/CO2 ratio; direct reduction C + FeO → Fe + CO at high T (unverified partition)
14. THERMODYNAMICS: exothermic indirect reduction; Ellingham analysis shows FeO reducible by CO below ~850 °C (unverified exact crossover with C)
15. SELECTIVITY: Fe metal; gangue reports to slag; Si/Mn/P co-reduced into hot metal
16. YIELD: Fe yield high (~95%+, unverified); hot metal Si content set by furnace conditions
17. SIDE_REACTIONS: direct reduction FeO + C → Fe + CO; CO Boudouard; endothermic direct path cools furnace
18. LIMITATIONS: coke/coal consumption and CO2 emissions (~1.4–2 t CO2/t hot metal class, unverified); ore quality dependence
19. SAFETY: molten iron/slag, CO, dust, high T — among most hazardous industrial operations
20. REPRESENTATIVE_SCOPE: hematite/magnetite ores; also PbO, Cu2O, NiO reductions analogous
21. HISTORICAL_NOTE: blast furnace ~14th c. Europe; modern basic oxygen furnace steelmaking 1950s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ~1.8–1.9 Bt/yr crude steel (unverified); CO2 mitigation is major research area (green steel)
23. RELATED_REACTIONS: RXN-000017 (CO supply), RXN-000014 (slag)
24. RELATED_MECHANISMS: gas–solid reduction kinetics; Ellingham diagram analysis
25. STATUS_AND_EVIDENCE: established; one of oldest continuous industrial processes
26. REFERENCES_OR_CROSS_REFS: D036/D067; World Steel Association statistics

### RXN-000019 — Solvay process: sodium carbonate from brine + ammonia + CO2
1. RXN_ID: RXN-000019
2. NAME: Solvay (ammonia-soda) process — NaHCO3 precipitation step
3. CLASSIFICATION: inorganic; precipitation; industrial solution chemistry
4. BALANCED_EQUATION: NaCl(aq) + NH3(aq) + CO2(g) + H2O(l) → NaHCO3(s) + NH4Cl(aq)
5. REACTANTS: 1 mol NaCl; 1 mol NH3; 1 mol CO2; 1 mol H2O
6. PRODUCTS: 1 mol NaHCO3 (precipitate); 1 mol NH4Cl (mother liquor, NH3 regenerated)
7. CONDITIONS: concentrated brine carbonated with CO2 in presence of NH3; ~30–40 °C (unverified)
8. SOLVENT: aqueous brine/ammonia solution
9. CATALYST_OR_INITIATOR: none; high NH4+ common-ion effect drives NaHCO3 precipitation
10. TEMPERATURE: ~20–40 °C (unverified)
11. PRESSURE: ~1 atm CO2
12. MECHANISM_LINK: equilibrium cascade: CO2 + NH3 → NH4+ + HCO3−; NaHCO3 least soluble → precipitates; NH3 recycled from NH4Cl + Ca(OH)2
13. KINETICS: precipitation rate and crystal size matter for filtration; ion-exchange variant exists (unverified)
14. THERMODYNAMICS: driven by NaHCO3 low solubility and common-ion NH4+; overall process near-closed loop on NH3
15. SELECTIVITY: NaHCO3 selective; Na2CO3 forms only after calcination of bicarbonate (RXN-000020)
16. YIELD: >95% NaCl conversion typical with recycle (unverified figure)
17. SIDE_REACTIONS: CaCl2 waste liquor (Ca(OH)2 + 2 NH4Cl → 2 NH3 + CaCl2 + 2 H2O); trace NaHCO3 in product handled by washing
18. LIMITATIONS: CaCl2 waste disposal; salt consumption; energy for CO2/lime regeneration; being displaced by trona mining + anthracite process
19. SAFETY: NH3 toxic; CO2 asphyxiation; high-salinity brine; Ca(OH)2 corrosive
20. REPRESENTATIVE_SCOPE: NaCl brine, NH3, CO2 (lime kiln or steam reformer)
21. HISTORICAL_NOTE: Solvay 1861/1863; Became dominant Na2CO3 route vs Leblanc (1791)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: Na2CO3 → glass, detergents, pulp; NaHCO3 → baking powder, flue-gas desulfurization
23. RELATED_REACTIONS: RXN-000020 (NaHCO3 → Na2CO3); RXN-000013 (lime supply)
24. RELATED_MECHANISMS: common-ion precipitation; coupled equilibrium system
25. STATUS_AND_EVIDENCE: established; declining share vs natural trona
26. REFERENCES_OR_CROSS_REFS: D036; Ullmann's Soda Ash

### RXN-000020 — Calcination of sodium bicarbonate to sodium carbonate
1. RXN_ID: RXN-000020
2. NAME: Thermal decomposition of sodium bicarbonate (Solvay product workup)
3. CLASSIFICATION: inorganic; thermal decomposition
4. BALANCED_EQUATION: 2 NaHCO3(s) → Na2CO3(s) + H2O(g) + CO2(g)
5. REACTANTS: 2 mol NaHCO3
6. PRODUCTS: 1 mol Na2CO3 (soda ash); 1 mol H2O; 1 mol CO2 (CO2 recycled to carbonator)
7. CONDITIONS: ~150–200 °C in rotary calciner (unverified)
8. SOLVENT: none
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ~150–200 °C; decomposition begins ~50–100 °C slowly (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: solid-state decomposition via intermediate Na2CO3 surface layer; established
13. KINETICS: nucleation–growth; particle size and T dependent (unverified specifics)
14. THERMODYNAMICS: endothermic; equilibrium pCO2 low at operating T → decomposition favorable; H2O co-evolved
15. SELECTIVITY: Na2CO3 selective; residual moisture/CO2 removed by calcination temperature choice
16. YIELD: quantitative per equation
17. SIDE_REACTIONS: none major; product hygroscopic — stored dry
18. LIMITATIONS: energy use; CO2 recycle essential to Solvay economics
19. SAFETY: hot solids; CO2; dust; NaHCO3 itself low hazard
20. REPRESENTATIVE_SCOPE: NaHCO3, KHCO3, (NH4)HCO3 analogs decompose similarly
21. HISTORICAL_NOTE: standard Solvay finishing step since 1860s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: produces commercial soda ash; also baking-soda thermal decomposition in food/chemistry
23. RELATED_REACTIONS: RXN-000019, RXN-000013 (analogous carbonate calcination)
24. RELATED_MECHANISMS: solid-state decomposition kinetics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; D077 food chemistry (baking soda)

### RXN-000021 — Alkali metal + water
1. RXN_ID: RXN-000021
2. NAME: Reaction of sodium/potassium with water (alkali metal hydrolysis)
3. CLASSIFICATION: inorganic; redox; metal–water reaction
4. BALANCED_EQUATION: 2 Na(s) + 2 H2O(l) → 2 NaOH(aq) + H2(g)   (K, Li, Rb, Cs analogous; Li slower)
5. REACTANTS: 2 mol Na; 2 mol H2O
6. PRODUCTS: 2 mol NaOH; 1 mol H2
7. CONDITIONS: metal surface contact with water; reaction self-accelerates as metal melts (mp 97.8 °C)
8. SOLVENT: water
9. CATALYST_OR_INITIATOR: none; surface oxide removal triggers vigorous run
10. TEMPERATURE: starts ambient; metal melts and reaction intensifies
11. PRESSURE: ~1 atm H2
12. MECHANISM_LINK: metal oxidation + water reduction at metal–water interface; established electrochemical surface mechanism
13. KINETICS: extremely fast once oxide layer breached; H2 ignition can occur
14. THERMODYNAMICS: ΔH° ≈ −368 kJ per 2 mol Na (≈−184 kJ/mol Na, unverified exact); violent exotherm
15. SELECTIVITY: NaOH + H2 selective; K gives KOH; Li reacts slower, less violently
16. YIELD: quantitative per equation
17. SIDE_REACTIONS: H2 ignition/explosion; molten NaOH aerosol; peroxide traces with K (KO2) at high T (unverified detail)
18. LIMITATIONS: storage under oil required; violent with water; scale-up inherently hazardous — never attempted
19. SAFETY: severe fire/explosion hazard; NaOH corrosive; H2 flammable; Class D fire extinguisher only
20. REPRESENTATIVE_SCOPE: Na, K, Li, Rb, Cs + water; heavier alkali analogs more violent
21. HISTORICAL_NOTE: Davy's isolation of alkali metals (1807–08) immediately demonstrated violent water reactivity
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: fundamental demonstration of alkali-metal reducing power; Na metal used as desiccant/reductant (handled under inert atmosphere)
23. RELATED_REACTIONS: RXN-000024 (Zn + acid), RXN-000031 (Zn + Cu2+ displacement)
24. RELATED_MECHANISMS: metal–water interface electrochemistry
25. STATUS_AND_EVIDENCE: established; among most exothermic simple inorganic reactions
26. REFERENCES_OR_CROSS_REFS: D011 general inorganic; Greenwood & Earnshaw

### RXN-000022 — Halogen displacement: chlorine + bromide
1. RXN_ID: RXN-000022
2. NAME: Halogen displacement reaction (Cl2 + 2 KBr → 2 KCl + Br2)
3. CLASSIFICATION: inorganic; redox; halogen chemistry
4. BALANCED_EQUATION: Cl2(g) + 2 KBr(aq) → 2 KCl(aq) + Br2(l or aq)
5. REACTANTS: 1 mol Cl2; 2 mol KBr
6. PRODUCTS: 2 mol KCl; 1 mol Br2 (dissolved/bromine water)
7. CONDITIONS: aqueous solution; room temperature typical
8. SOLVENT: water
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ambient; rate increases with T (unverified kinetics)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: electron transfer via X2 + X′− → X2− + X′ elementary steps; established halogen redox chemistry
13. KINETICS: ionic redox; fast; equilibrium lies far right for Cl2/Br− pair (E°(Cl2/Cl−)=+1.36 V > Br2/Br−=+1.07 V)
14. THERMODYNAMICS: ΔG° ≈ −2F(0.29 V) ≈ −56 kJ for the equation as written (unverified exact)
15. SELECTIVITY: complete displacement direction governed by standard potentials; reverse (Br2 + KCl) does not proceed
16. YIELD: quantitative
17. SIDE_REACTIONS: Br2 hydrolysis Br2 + H2O ⇌ HOBr + HBr (minor); Cl2 excess escapes as gas
18. LIMITATIONS: aqueous Br2 handling; equilibrium formalism with Br2(aq) activity
19. SAFETY: Cl2 and Br2 toxic/corrosive vapors; KCl benign
20. REPRESENTATIVE_SCOPE: halogen displacement series Cl2 > Br2 > I2; used for Br2 generation
21. HISTORICAL_NOTE: classic proof of halogen reactivity series in 19th-c. textbooks
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: demonstrates redox ladder used in halogen chemistry; bromine recovery processes
23. RELATED_REACTIONS: RXN-000023 (MnO2 + HCl, same direction of Cl2 evolution)
24. RELATED_MECHANISMS: outer-sphere electron transfer; comproportionation/disproportionation ladder
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D011; Greenwood & Earnshaw halogen chapter

### RXN-000023 — Manganese dioxide oxidation of hydrochloric acid
1. RXN_ID: RXN-000023
2. NAME: Laboratory preparation of chlorine from MnO2 + HCl
3. CLASSIFICATION: inorganic; redox; non-aqueous-gas generation (academic)
4. BALANCED_EQUATION: MnO2(s) + 4 HCl(aq) → MnCl2(aq) + Cl2(g) + 2 H2O(l)
5. REACTANTS: 1 mol MnO2; 4 mol HCl
6. PRODUCTS: 1 mol MnCl2; 1 mol Cl2; 2 mol H2O
7. CONDITIONS: concentrated HCl heated gently with MnO2; standard lab prep (academic demonstration)
8. SOLVENT: aqueous HCl
9. CATALYST_OR_INITIATOR: none; heating required
10. TEMPERATURE: ~50–80 °C gentle warming (unverified)
11. PRESSURE: ~1 atm Cl2 collected over water/upward displacement
12. MECHANISM_LINK: Mn(IV)→Mn(II) reduction coupled to Cl− oxidation; heterogeneous surface redox
13. KINETICS: surface reaction; Cl2 evolution visible; rate depends on acid concentration and T
14. THERMODYNAMICS: ΔE° ≈ E°(MnO2/Mn2+) − E°(Cl2/Cl−) ≈ 1.23 − 1.36 ≈ −0.13 V — near-unfavorable in standard state but driven by Cl2 gas removal and concentrated HCl (high [Cl−] activity, unverified thermodynamic subtlety)
15. SELECTIVITY: Cl2 selective vs H2 (MnO2 too weak an oxidant for H+); residual MnO2 incomplete
16. YIELD: moderate in practice; "not reported (unverified)" as isolated yield
17. SIDE_REACTIONS: MnO2 impurities (Mn2O3) alter rate; Cl2 dissolves in water → HOCl/HCl
18. LIMITATIONS: Cl2 contaminated with O2/HCl if impure MnO2; slow; academic scale only
19. SAFETY: Cl2 toxic; conc. HCl corrosive; MnO2 dust; perform only in fume hood — no operational detail beyond this
20. REPRESENTATIVE_SCOPE: MnO2 + conc. HCl; alternative oxidants (K2Cr2O7, KMnO4) give purer Cl2 routes
21. HISTORICAL_NOTE: Scheele's chlorine discovery (1774) used MnO2 + HCl-type mixtures
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical chlorine source; obsolete industrially (membrane cells now)
23. RELATED_REACTIONS: RXN-000022 (Cl2 as product/oxidant elsewhere), RXN-000009 (industrial Cl2)
24. RELATED_MECHANISMS: heterogeneous redox at oxide surface
25. STATUS_AND_EVIDENCE: established textbook preparation
26. REFERENCES_OR_CROSS_REFS: standard inorganic prep texts (e.g., inorganic syntheses manuals — details deferred to 09_EXPERIMENTAL_METHODS)

### RXN-000024 — Metal + dilute acid (Zn + H2SO4)
1. RXN_ID: RXN-000024
2. NAME: Zinc dissolution in dilute sulfuric acid (H2 evolution)
3. CLASSIFICATION: inorganic; redox; metal–acid reaction
4. BALANCED_EQUATION: Zn(s) + H2SO4(aq, dilute) → ZnSO4(aq) + H2(g)
   net ionic: Zn + 2 H+ → Zn2+ + H2
5. REACTANTS: 1 mol Zn; 1 mol H2SO4 (dilute; 1 mol H+ per mol Zn effectively 2)
6. PRODUCTS: 1 mol ZnSO4; 1 mol H2
7. CONDITIONS: dilute acid; ambient T typical; vigorous bubbling
8. SOLVENT: aqueous H2SO4 (dilute)
9. CATALYST_OR_INITIATOR: none; acid concentration drives rate
10. TEMPERATURE: ambient; exothermic — warms
11. PRESSURE: ~1 atm H2
12. MECHANISM_LINK: anodic Zn oxidation / cathodic H+ reduction on metal surface; mixed-potential corrosion-type mechanism
13. KINETICS: approximately first order in acid for clean Zn; inhibited by ZnSO4 film/passivation layers (unverified)
14. THERMODYNAMICS: ΔG° ≈ −147 kJ/mol Zn (E° Zn2+/Zn = −0.76 V vs SHE); strongly spontaneous
15. SELECTIVITY: H2 selective; concentrated H2SO4 gives SO2/S instead (different pathway — see safety note)
16. YIELD: quantitative Zn dissolution if acid in excess
17. SIDE_REACTIONS: with conc. H2SO4: Zn + 2 H2SO4 → ZnSO4 + SO2 + 2 H2O; H2 absorption into Zn negligible
18. LIMITATIONS: passivation by silicates/sulfate films slows; acid stoichiometry controls gas volume
19. SAFETY: H2 flammable; conc. H2SO4 case gives toxic SO2 — dilute only; ZnSO4 irritant
20. REPRESENTATIVE_SCOPE: Zn, Fe, Mg + dilute mineral acids; Cu/Ag below H do not react (E° positive)
21. HISTORICAL_NOTE: quantitative H2 evolution used since Cavendish for gas volume studies
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: H2 generation demonstration; metal reactivity series anchor; Zn–air battery chemistry related
23. RELATED_REACTIONS: RXN-000032 (Zn + Cu2+ displacement), RXN-000021 (Na + H2O more violent)
24. RELATED_MECHANISMS: mixed-potential electrochemical dissolution
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D011; electrochemistry series potentials

### RXN-000025 — Aqua regia dissolution of gold
1. RXN_ID: RXN-000025
2. NAME: Gold dissolution in aqua regia (HNO3 + HCl mixture)
3. CLASSIFICATION: inorganic; oxidative dissolution; precious-metal chemistry
4. BALANCED_EQUATION: Au(s) + HNO3(aq) + 4 HCl(aq) → HAuCl4(aq) + NO(g) + 2 H2O(l)
5. REACTANTS: 1 mol Au; 1 mol HNO3; 4 mol HCl (fresh 1:3 v/v aqua regia typical)
6. PRODUCTS: 1 mol HAuCl4 (chloroauric acid); 1 mol NO; 2 mol H2O
7. CONDITIONS: freshly mixed aqua regia (HNO3 + 3 vol HCl); mild warming accelerates (unverified)
8. SOLVENT: aqua regia (HNO3/HCl/H2O mixture)
9. CATALYST_OR_INITIATOR: HNO3 oxidizes Au to Au3+; Cl− complexes as AuCl4−, shifting equilibrium
10. TEMPERATURE: ambient to ~50–60 °C gentle heat (unverified)
11. PRESSURE: ~1 atm; NO evolves
12. MECHANISM_LINK: coupled redox — nitrate reduced to NO, Au oxidized to Au(III) stabilized as AuCl4−; established qualitative mechanism
13. KINETICS: slow without heat; Cl− concentration critical (complexation drives dissolution)
14. THERMODYNAMICS: E°(AuCl4−/Au) ≈ +1.0 V; nitrate/NO couple provides driving force only because AuCl4− complex lowers Au(III) activity (unverified exact potentials)
15. SELECTIVITY: Au dissolves; Pt/Pd partially resist; AgCl precipitates passivating Ag surfaces
16. YIELD: quantitative for pure Au given sufficient acid and time; "not reported (unverified)" as isolated yield
17. SIDE_REACTIONS: NO further oxidized to NO2 by excess HNO3; HAuCl4 reduction risk on prolonged heating
18. LIMITATIONS: aqua regia decomposes on standing (Cl2/NOCl off-gassing); silver passivates via AgCl
19. SAFETY: aqua regia violently reactive with organics/reductants; NOx toxic; chloroauric acid corrosive; handle per SDS only
20. REPRESENTATIVE_SCOPE: Au, Pt-group partial dissolution; analytical gold dissolution; refining feed
21. HISTORICAL_NOTE: known since medieval alchemists ( aqua regia name); quantitative analysis standard since 19th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: gold refining/recovery; assay digestion; electronics recycling
23. RELATED_REACTIONS: RXN-000022 (oxidizing power comparisons); gold cyanidation in reactions_biochem_industrial.md
24. RELATED_MECHANISMS: complexation-driven redox (Nernst coupling)
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D011; precious-metal refining literature

### RXN-000026 — Thermal decomposition of potassium chlorate
1. RXN_ID: RXN-000026
2. NAME: Decomposition of KClO3 to KCl + O2 (catalyzed)
3. CLASSIFICATION: inorganic; thermal decomposition; oxidizer chemistry
4. BALANCED_EQUATION: 2 KClO3(s) → 2 KCl(s) + 3 O2(g)
5. REACTANTS: 2 mol KClO3
6. PRODUCTS: 2 mol KCl; 3 mol O2
7. CONDITIONS: MnO2 catalyst lowers decomposition T dramatically (~200 °C vs ~400 °C uncatalyzed, unverified); gentle heating
8. SOLVENT: none
9. CATALYST_OR_INITIATOR: MnO2 (classic); also Pt, Fe2O3
10. TEMPERATURE: ~200 °C with MnO2; ~400 °C slow uncatalyzed (unverified)
11. PRESSURE: ~1 atm O2
12. MECHANISM_LINK: Cl–O bond cleavage chain via ClO·/ClO2· radicals; catalysis by MnO2 surface oxygen transfer; established qualitatively
13. KINETICS: autocatalytic tendencies reported in chlorate melts (unverified); solid-state decomposition with gas evolution
14. THERMODYNAMICS: endothermic ΔH° ≈ +39.7 kJ per mol KClO3 (unverified); entropy-driven at high T (gas product)
15. SELECTIVITY: KCl + O2 selective; KClO4/perchlorate trace at extreme T (unverified)
16. YIELD: quantitative per equation
17. SIDE_REACTIONS: O2-rich atmosphere accelerates organics nearby; thermal runaway if confined
18. LIMITATIONS: shock-sensitive mixtures; MnO2 contamination acceptable in prep but must be controlled in storage
19. SAFETY: KClO3 powerful oxidizer; mixtures with C/S/P/organics are explosive — reference only, no preparative detail
20. REPRESENTATIVE_SCOPE: KClO3, NaClO3, KNO3 (analogous but less energetic), AgClO3 (unstable)
21. HISTORICAL_NOTE: Berthollet's 1786–88 discovery; early oxidizer chemistry; match-head oxidant historically
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: laboratory O2 generation historically; chlorate now used for ClO2 (paper bleaching); explosives precursor (regulated)
23. RELATED_REACTIONS: RXN-000027 (H2O2 decomposition), RXN-000011 (chlorate formation)
24. RELATED_MECHANISMS: radical chain decomposition; catalysis by transition-metal oxides
25. STATUS_AND_EVIDENCE: established decomposition; mechanistic details partially proposed
26. REFERENCES_OR_CROSS_REFS: Greenwood & Earnshaw; safety files under 15_SAFETY_AND_TOXICOLOGY

### RXN-000027 — Catalytic decomposition of hydrogen peroxide
1. RXN_ID: RXN-000027
2. NAME: Decomposition of H2O2 to water + oxygen
3. CLASSIFICATION: inorganic; redox; catalytic decomposition
4. BALANCED_EQUATION: 2 H2O2(l or aq) → 2 H2O(l) + O2(g)
5. REACTANTS: 2 mol H2O2
6. PRODUCTS: 2 mol H2O; 1 mol O2
7. CONDITIONS: pure H2O2 decomposes slowly; catalysts (MnO2, Pt, catalase, Fe3+, Cr3+) accelerate violently
8. SOLVENT: none or aqueous
9. CATALYST_OR_INITIATOR: MnO2, Pt black, catalase enzyme, transition-metal ions
10. TEMPERATURE: decomposition exothermic — self-accelerating; refrigerated storage used
11. PRESSURE: ~1 atm O2
12. MECHANISM_LINK: two-electron vs one-electron pathways; OH·/HO2· radical intermediates; established radical mechanism for catalase/metal-catalyzed paths
13. KINETICS: first order in H2O2 with most catalysts; catalase diffusion-limited (kcat ~10^7 s−1 class, unverified exact)
14. THERMODYNAMICS: ΔH° ≈ −196 kJ per 2 mol H2O2 (per mol ≈ −98 kJ); ΔG° ≈ −117 kJ per mol; strongly spontaneous — kinetic stability only
15. SELECTIVITY: H2O + O2 selective
16. YIELD: quantitative decomposition
17. SIDE_REACTIONS: with organics → peroxidation/explosion risk; metal-ion contamination catastrophic
18. LIMITATIONS: stabilized with phosphates/phenols; concentration limits for safe storage; incompatible with many substances
19. SAFETY: strong oxidizer; concentrated H2O2 causes severe burns; "oxygen bleach" hazards; never mix with organics/reductants
20. REPRESENTATIVE_SCOPE: aqueous H2O2 (3–35%), stabilized "high-test" peroxide (unverified grades)
21. HISTORICAL_NOTE: Thenard 1818 discovery; commercial since 20th c.; used in rockets (RP-1/H2O2 monopropellant)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: green oxidant (paper pulp, wastewater, electronics cleaning); biological ROS signaling and catalase defense
23. RELATED_REACTIONS: RXN-000026 (analogous chlorate decomposition), Fenton RXN-000035
24. RELATED_MECHANISMS: radical chain; enzyme catalase mechanism (see MECH file)
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D030 photochemistry; D014 bioinorganic ROS chemistry; safety archive

### RXN-000028 — Thermite reaction (iron oxide + aluminum)
1. RXN_ID: RXN-000028
2. NAME: Aluminothermic reduction of iron(III) oxide
3. CLASSIFICATION: inorganic; pyrometallurgy; highly exothermic solid-state reaction
4. BALANCED_EQUATION: Fe2O3(s) + 2 Al(s) → Al2O3(s) + 2 Fe(l)
5. REACTANTS: 1 mol Fe2O3; 2 mol Al (powdered)
6. PRODUCTS: 1 mol Al2O3 (corundum); 2 mol Fe (molten, ~2400 °C class)
7. CONDITIONS: ignition required (Mg ribbon/fuse); self-sustaining once initiated
8. SOLVENT: none
9. CATALYST_OR_INITIATOR: heat of ignition (Mg ribbon typical); reaction self-propagates
10. TEMPERATURE: adiabatic flame ~2400–2500 °C (unverified exact)
11. PRESSURE: ~1 atm; molten product ejection hazard
12. MECHANISM_LINK: solid-state combustion wave; Al oxidation coupled to Fe3+ reduction; established combustion physics
13. KINETICS: propagation velocity depends on particle size, packing density, oxidizer (unverified values); SHS (self-propagating high-temperature synthesis) literature
14. THERMODYNAMICS: ΔH° ≈ −851 kJ per mol Fe2O3 (≈−425 kJ/mol Al2O3 formed, unverified exact); near-adiabatic
15. SELECTIVITY: Fe + Al2O3 selective; product separation by density/slag
16. YIELD: quantitative per equation; weld quality depends on stoichiometry
17. SIDE_REACTIONS: Fe3O4/FeO intermediates possible in substoichiometric Al (unverified); Al2O3 polymorph variants (γ→α transition)
18. LIMITATIONS: violent; cannot be stopped once ignited; product mixing with Al2O3 slag
19. SAFETY: extreme heat, molten metal ejection, UV/IR radiation, fire risk — academic/demonstration context only; no operational detail
20. REPRESENTATIVE_SCOPE: Fe2O3, Fe3O4, Cr2O3, MnO2, CuO analogs; railway welding (thermite welds still used)
21. HISTORICAL_NOTE: Goldschmidt thermite process 1893–99; welding application since early 20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: thermite welding of rails; SHS synthesis of ceramics/intermetallics (research)
23. RELATED_REACTIONS: RXN-000029 (Mg + SiO2 analog)
24. RELATED_MECHANISMS: SHS combustion wave theory
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D038 materials; combustion literature; safety archive

### RXN-000029 — Magnesium reduction of silica
1. RXN_ID: RXN-000029
2. NAME: Carbothermic-class reduction of SiO2 by Mg (ferrosilicon/metal-silicon chemistry; Pidgeon analog)
3. CLASSIFICATION: inorganic; pyrometallurgy; metallothermic reduction
4. BALANCED_EQUATION: SiO2(s) + 2 Mg(s) → Si(s or Mg-silicide) + 2 MgO(s)
   (overall for metallurgical Si production; actual product is Mg2Si intermediate then carbothermic/heat treatment)
5. REACTANTS: 1 mol SiO2; 2 mol Mg
6. PRODUCTS: 1 mol Si (or silicide); 2 mol MgO
7. CONDITIONS: ~800–1000 °C under inert atmosphere in Pidgeon-type process for solar-grade Si (unverified)
8. SOLVENT: none; Ar/H2 atmosphere
9. CATALYST_OR_INITIATOR: none; Mg ignition risk
10. TEMPERATURE: ~800–1000 °C (unverified)
11. PRESSURE: ~1 atm inert gas
12. MECHANISM_LINK: Mg reduces SiO2 → Mg2Si + SiO? net Mg2Si intermediate; subsequent acid/carbochlorination refining; partially established mechanism (unverified details)
13. KINETICS: solid–solid reduction limited by diffusion; product Si purity refined downstream
14. THERMODYNAMICS: exothermic; MgO formation drives reaction (very negative ΔG)
15. SELECTIVITY: Si in Mg2Si; separation requires subsequent step — overall process yields 99%+ Si (unverified)
16. YIELD: "not reported (unverified)" as isolated yield; metallurgical-grade Si ~98–99%, solar grade refined further
17. SIDE_REACTIONS: silicide formation; MgO slag; SiO volatile intermediate possible (unverified)
18. LIMITATIONS: Mg cost and handling; multi-step refining; competing carbothermic route cheaper for metallurgical Si
19. SAFETY: Mg ignites violently; SiO2 dust; high T; inert-atmosphere requirements
20. REPRESENTATIVE_SCOPE: SiO2 + Mg; analogous aluminothermic Si (Al + SiO2 → Al2O3 + Si)
21. HISTORICAL_NOTE: Pidgeon process (1940s) for Mg reduction; revived for solar-grade Si research
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: Si production (carbothermic dominant; metallothermic niche for high-purity)
23. RELATED_REACTIONS: RXN-000028 (thermite analog)
24. RELATED_MECHANISMS: metallothermic reduction thermodynamics
25. STATUS_AND_EVIDENCE: established chemistry; process details partly proposed
26. REFERENCES_OR_CROSS_REFS: D067; silicon metallurgy literature

### RXN-000030 — Lead-acid battery discharge
1. RXN_ID: RXN-000030
2. NAME: Discharge reaction of the lead-acid cell
3. CLASSIFICATION: inorganic; electrochemistry; energy storage
4. BALANCED_EQUATION: Pb(s) + PbO2(s) + 2 H2SO4(aq) → 2 PbSO4(s) + 2 H2O(l)
   (anode: Pb + SO4^2− → PbSO4 + 2e−; cathode: PbO2 + SO4^2− + 4H+ + 2e− → PbSO4 + 2H2O)
5. REACTANTS: 1 mol Pb; 1 mol PbO2; 2 mol H2SO4
6. PRODUCTS: 2 mol PbSO4; 2 mol H2O (both electrodes convert to PbSO4 — "sulfation")
7. CONDITIONS: ~2 M H2SO4 electrolyte; discharge at C/10–C/20 typical automotive duty cycle (unverified)
8. SOLVENT: aqueous H2SO4
9. CATALYST_OR_INITIATOR: none; Pb alloys (Ca/Sn/Ag) improve plate life
10. TEMPERATURE: −20 to +50 °C operating class; capacity falls at extremes
11. PRESSURE: ~1 atm (gassing on overcharge)
12. MECHANISM_LINK: double-sulfate electrode mechanism; PbSO4 nucleation/growth on both plates; established
13. KINETICS: capacity limited by PbSO4 passivation and acid diffusion; Peukert exponent ~1.1–1.3 (unverified)
14. THERMODYNAMICS: E°cell ≈ +2.04 V nominal; ~2.1 V/cell open circuit (~12.6 V 6-cell battery, unverified exact)
15. SELECTIVITY: PbSO4 + H2O selective; side O2/H2 gassing only on overcharge
16. YIELD: energy efficiency ~70–85% round trip typical (unverified range)
17. SIDE_REACTIONS: hydrogen evolution on overcharge; grid corrosion; antimony migration (legacy alloys)
18. LIMITATIONS: ~50–70% depth-of-discharge practical limit; sulfation if stored discharged; weight/energy density low vs Li-ion
19. SAFETY: H2SO4 corrosive; Pb toxic; H2/O2 gassing explosive risk on charge
20. REPRESENTATIVE_SCOPE: SLI automotive, UPS, motive power; recharge reverses equation
21. HISTORICAL_NOTE: Planté 1859 lead-acid cell; still ~>90% of lead-acid production for batteries (unverified figure)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: most-recycled battery chemistry; backup power; automotive starting
23. RELATED_REACTIONS: recharge = exact reverse (electrolytic PbSO4 splitting)
24. RELATED_MECHANISMS: electrodeposition of PbSO4; double-sulfate mechanism
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D028 electrochemistry; D073 batteries

### RXN-000031 — Recharge of lead-acid cell (electrolytic)
1. RXN_ID: RXN-000031
2. NAME: Charging reaction of the lead-acid cell
3. CLASSIFICATION: inorganic; electrochemistry; energy storage (reverse of RXN-000030)
4. BALANCED_EQUATION: 2 PbSO4(s) + 2 H2O(l) → Pb(s) + PbO2(s) + 2 H2SO4(aq)
   (anode: PbSO4 + 2H2O → PbO2 + SO4^2− + 4H+ + 2e−; cathode: PbSO4 + 2e− → Pb + SO4^2−)
5. REACTANTS: 2 mol PbSO4; 2 mol H2O
6. PRODUCTS: 1 mol Pb; 1 mol PbO2; 2 mol H2SO4
7. CONDITIONS: DC charge ~2.3–2.5 V/cell; gassing voltage ~2.4–2.45 V limits full charge (unverified)
8. SOLVENT: aqueous H2SO4 (density rises with state of charge — hydrometer diagnostic)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: charging exothermic; ~35–45 °C limits (unverified)
11. PRESSURE: ~1 atm with gas venting
12. MECHANISM_LINK: reverse double-sulfate electrode mechanism; O2 evolution at positive plate and H2 at negative on overcharge
13. KINETICS: charge acceptance falls near full SOC; sulfation irreversible if left discharged long
14. THERMODYNAMICS: reverse of discharge; driven by applied voltage above ~2.05 V/cell reversible
15. SELECTIVITY: Pb + PbO2 + H2SO4 selective; O2/H2 side gassing on overcharge reduces efficiency (~5–15% unverified)
16. YIELD: coulombic efficiency ~80–90% typical (unverified)
17. SIDE_REACTIONS: water electrolysis (gassing); positive-grid corrosion; antimony outgassing legacy
18. LIMITATIONS: charge time; sulfation; equalization charges required in strings
19. SAFETY: H2 explosive gas on overcharge; H2SO4 mist; Pb exposure
20. REPRESENTATIVE_SCOPE: all lead-acid batteries; float vs cyclic duty differ in charge profile
21. HISTORICAL_NOTE: same Planté chemistry since 1859
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: enables battery reuse cycles (~300–800 cycles unverified); recycling loop closes Pb economy
23. RELATED_REACTIONS: RXN-000030
24. RELATED_MECHANISMS: electrodeposition/dissolution of PbSO4; oxygen recombination cycle
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D028; D073

### RXN-000032 — Single displacement: zinc + copper(II) ion
1. RXN_ID: RXN-000032
2. NAME: Galvanic displacement: Zn + CuSO4 → ZnSO4 + Cu
3. CLASSIFICATION: inorganic; redox; electrochemical displacement
4. BALANCED_EQUATION: Zn(s) + CuSO4(aq) → ZnSO4(aq) + Cu(s)
   net ionic: Zn + Cu2+ → Zn2+ + Cu   (charge: +2 both sides)
5. REACTANTS: 1 mol Zn; 1 mol CuSO4
6. PRODUCTS: 1 mol ZnSO4; 1 mol Cu (cemented/deposited)
7. CONDITIONS: aqueous solution; ambient; exothermic — solution warms
8. SOLVENT: water
9. CATALYST_OR_INITIATOR: none; clean metal surfaces react fastest
10. TEMPERATURE: ambient; ΔT modest
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: Zn corrodes anodically while Cu2+ reduces and deposits cathodically — spatially separated on same metal (mixed-potential cell); established
13. KINETICS: fast initially; passivates as Cu deposits cover Zn; rate ∝ surface area
14. THERMODYNAMICS: E°cell = −0.76 − (+0.34) = −1.10 V → ΔG° ≈ −212 kJ/mol; very spontaneous
15. SELECTIVITY: Cu selective deposition; Zn in excess gives Cu cement quality dependent on conditions
16. YIELD: quantitative Cu precipitation given excess Zn; cement copper used in hydrometallurgy
17. SIDE_REACTIONS: H2 evolution competes (Zn + 2H+ → Zn2+ + H2) lowering current efficiency (unverified %)
18. LIMITATIONS: product is cement copper (impure) requiring refining; H2 loss
19. SAFETY: CuSO4 toxic to aquatic life; Zn dust; H2 minor
20. REPRESENTATIVE_SCOPE: Zn/Fe/Al + Cu2+, Ag+, AuCl4− etc. — metal reactivity series demonstration
21. HISTORICAL_NOTE: Volta's pile (1800) exploited Zn/Cu couple; cementation ancient for copper recovery
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: cement copper in leach circuits; sacrificial anodes; metal recovery
23. RELATED_REACTIONS: RXN-000024 (Zn + acid analog), RXN-000021 (alkali metal displacement)
24. RELATED_MECHANISMS: mixed-potential electrochemistry; cementation kinetics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D028; hydrometallurgy texts

### RXN-000033 — Precipitation of silver chloride
1. RXN_ID: RXN-000033
2. NAME: Precipitation of AgCl from Ag+ + Cl−
3. CLASSIFICATION: inorganic; precipitation; analytical chemistry
4. BALANCED_EQUATION: AgNO3(aq) + NaCl(aq) → AgCl(s)↓ + NaNO3(aq)
   net ionic: Ag+ + Cl− → AgCl(s)
5. REACTANTS: 1 mol AgNO3; 1 mol NaCl
6. PRODUCTS: 1 mol AgCl (white curdy precipitate); 1 mol NaNO3
7. CONDITIONS: aqueous solutions mixed; immediate precipitation
8. SOLVENT: water
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ambient; solubility minimum ~25 °C? (AgCl solubility low, slight T dependence — unverified detail)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: ionic association driven by Ksp ≈ 1.8×10−10 (25 °C, unverified exact); established solubility equilibrium
13. KINETICS: instantaneous on mixing; coagulation affects filterability
14. THERMODYNAMICS: ΔG° ≈ −RT ln(1/Ksp) ≈ −55 kJ/mol (unverified exact); very favorable
15. SELECTIVITY: AgCl selective vs other halides? Br−/I− precipitate more strongly (lower Ksp); Pb2+ also precipitates Cl−
16. YIELD: quantitative under excess Cl−; gravimetric Ag determination classical method
17. SIDE_REACTIONS: AgCl photodecomposition to Ag (violet color) on light exposure — stored in amber bottles
18. LIMITATIONS: AgCl soluble in NH3 (see RXN-000034), thiosulfate, CN−; not for those matrices
19. SAFETY: AgNO3 stains skin/caustic; AgCl light-sensitive; low toxicity otherwise
20. REPRESENTATIVE_SCOPE: halide qualitative analysis; gravimetric silver; photographic chemistry
21. HISTORICAL_NOTE: gravimetric AgCl method standard since 19th c.; photography AgCl/AgBr emulsion
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: analytical chemistry staple; photographic film chemistry (declining); Ag recovery
23. RELATED_REACTIONS: RXN-000034 (NH3 dissolution); gold cyanidation in reactions_biochem_industrial.md (contrast: CN− dissolves Ag too)
24. RELATED_MECHANISMS: solubility product equilibrium; nucleation of ionic solids
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D021 analytical chemistry; D024 separation

### RXN-000034 — Dissolution of AgCl in ammonia (complex formation)
1. RXN_ID: RXN-000034
2. NAME: Complexation of silver chloride by ammonia
3. CLASSIFICATION: inorganic; coordination chemistry; qualitative analysis
4. BALANCED_EQUATION: AgCl(s) + 2 NH3(aq) → [Ag(NH3)2]Cl(aq)
5. REACTANTS: 1 mol AgCl; 2 mol NH3
6. PRODUCTS: 1 mol diamminesilver(I) chloride [Ag(NH3)2]+ Cl−
7. CONDITIONS: concentrated ammonia solution; AgCl dissolves; reprecipitates on acidification
8. SOLVENT: aqueous NH3
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ambient
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: stepwise ligand substitution Cl− → NH3 forming linear [Ag(NH3)2]+; β2 ≈ 1.6×10^7 class (unverified exact)
13. KINETICS: fast; equilibrium favors complex at high [NH3]
14. THERMODYNAMICS: complexation lowers free Ag+ activity → dissolves AgCl despite low Ksp
15. SELECTIVITY: distinguishes AgCl (dissolves) from AgBr/AgI? Actually AgBr also dissolves slowly in conc. NH3; AgI does not (unverified boundary)
16. YIELD: quantitative dissolution in sufficient NH3
17. SIDE_REACTIONS: reduction to Ag metal if reducing agents present; reprecipitation on dilution/acid
18. LIMITATIONS: NH3 odor/toxicity; complex decomposes in acid — classic confirmatory test
19. SAFETY: NH3 toxic/irritant; Ag compounds stain; handle in fume hood
20. REPRESENTATIVE_SCOPE: AgCl, AgBr partial; qualitative halide scheme; Tollens' reagent chemistry ([Ag(NH3)2]+ oxidant)
21. HISTORICAL_NOTE: central to 19th-c. cation qualitative analysis schemes
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: photographic fixing (thiosulfate analog), Tollens silver mirror, electrode silver complexes
23. RELATED_REACTIONS: RXN-000033; Tollens' reagent chemistry (aldehyde reduction by [Ag(NH3)2]+) — see biochem/industrial file
24. RELATED_MECHANISMS: ligand substitution equilibria; trans effect context
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D012 coordination; D021 analytical

### RXN-000035 — Lime softening of temporary hardness
1. RXN_ID: RXN-000035
2. NAME: Removal of temporary hardness by lime addition
3. CLASSIFICATION: inorganic; precipitation; water treatment
4. BALANCED_EQUATION: Ca(HCO3)2(aq) + Ca(OH)2(aq) → 2 CaCO3(s)↓ + 2 H2O(l)
5. REACTANTS: 1 mol Ca(HCO3)2; 1 mol Ca(OH)2
6. PRODUCTS: 2 mol CaCO3 (precipitate); 2 mol H2O
7. CONDITIONS: stoichiometric lime dose; mix and settle; recarbonation optional
8. SOLVENT: water
9. CATALYST_OR_INITIATOR: none; alkalinity drives precipitation
10. TEMPERATURE: ambient; warm water speeds precipitation (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: HCO3− neutralized to CO3^2− exceeding CaCO3 Ksp; CaCO3 heterogeneous nucleation/growth; established
13. KINETICS: precipitation + flocculation kinetics control; seed crystals (sand) accelerate (unverified details)
14. THERMODYNAMICS: favorable; solubility of CaCO3 ~0.013 g/L at 25 °C (unverified); common-ion effect strong
15. SELECTIVITY: CaCO3 selective; Mg(OH)2 precipitates only at pH >~10.5 (separate lime dose needed for Mg hardness)
16. YIELD: near-quantitative hardness removal at correct dose; overdosing raises Ca residual
17. SIDE_REACTIONS: excess Ca(OH)2 raises pH/alkalinity; post-precipitation of Mg(OH)2; CO2 degassing shifts equilibria
18. LIMITATIONS: only temporary hardness (bicarbonates); permanent hardness needs soda ash or ion exchange; sludge disposal
19. SAFETY: Ca(OH)2 corrosive/irritant; fine CaCO3 dust; high pH effluent
20. REPRESENTATIVE_SCOPE: Ca(HCO3)2, Mg(HCO3)2 waters; municipal softening historically before IX
21. HISTORICAL_NOTE: lime softening ancient (lime-treated water); still used for boiler feed pretreatment
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: protects boilers/heat exchangers; municipal treatment; swimming pools
23. RELATED_REACTIONS: RXN-000013 (CaCO3 formation reverse), RXN-000020 (Na2CO3 workup analog)
24. RELATED_MECHANISMS: carbonate equilibria; heterogeneous nucleation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D080 water chemistry; D041 environmental

### RXN-000036 — Fenton reaction (Fe2+ + H2O2)
1. RXN_ID: RXN-000036
2. NAME: Fenton oxidation: Fe2+ catalyzed H2O2 decomposition to hydroxyl radical
3. CLASSIFICATION: inorganic; redox; advanced oxidation (environmental/analytical)
4. BALANCED_EQUATION: Fe2+(aq) + H2O2(aq) → Fe3+(aq) + OH−(aq) + •OH(aq)
   (charge: +2 = +3 − 1 ✓; atoms balance: Fe1, O2, H2)
5. REACTANTS: 1 mol Fe2+; 1 mol H2O2
6. PRODUCTS: 1 mol Fe3+; 1 mol OH−; 1 mol hydroxyl radical •OH
7. CONDITIONS: acidic pH (~2.8–4 optimal classically, unverified); Fe2+ : H2O2 ratios vary by application
8. SOLVENT: aqueous
9. CATALYST_OR_INITIATOR: Fe2+ is the reagent/catalyst; regenerated by Fe3+ + H2O2 → Fe2+ + HO2· + H+ (secondary)
10. TEMPERATURE: ambient typical; rate increases with T (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: Fe2+ reduces H2O2 → OH− + •OH while oxidizing to Fe3+; established core step; radical chain/quenching details studied (unverified specifics)
13. KINETICS: •OH reacts at diffusion-controlled rates (~10^9–10^10 M−1 s−1 with most organics, unverified range); process complex network
14. THERMODYNAMICS: E°(Fe3+/Fe2+) = +0.77 V; H2O2/•OH couple drives •OH generation; subsequent •OH oxidations strongly exothermic
15. SELECTIVITY: •OH nonselective — oxidizes nearly any organic matter; selectivity achieved by •OH scavenger choice
16. YIELD: "not reported (unverified)" — radical yields application-dependent
17. SIDE_REACTIONS: •OH + H2O2 → HO2· + H2O; Fe3+ + H2O2 → Fe2+ + HO2· + H+ (recycles iron, produces superoxide); radical-radical recombination
18. LIMITATIONS: iron sludge; pH window narrow; •OH scavenged by carbonate/bicarbonate reducing efficiency
19. SAFETY: •OH handling implicit in strong oxidation; Fe salts low hazard; H2O2 oxidizer — standard precautions
20. REPRESENTATIVE_SCOPE: wastewater treatment, soil remediation, analytical oxidations, DNA damage studies (biological relevance)
21. HISTORICAL_NOTE: Fenton 1894; mechanism clarified by Haber–Weiss 1930s; environmental boom since 1990s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: advanced oxidation for recalcitrant pollutants; biological relevance in oxidative stress/Chemo Fenton-like chemistry
23. RELATED_REACTIONS: RXN-000027 (H2O2 decomposition), RXN-000035 (water chemistry context)
24. RELATED_MECHANISMS: one-electron redox chains; •OH reaction kinetics
25. STATUS_AND_EVIDENCE: established core chemistry; full mechanism network partly proposed
26. REFERENCES_OR_CROSS_REFS: D041 environmental; D032 chemical biology (ROS)

<!-- APPEND -->
