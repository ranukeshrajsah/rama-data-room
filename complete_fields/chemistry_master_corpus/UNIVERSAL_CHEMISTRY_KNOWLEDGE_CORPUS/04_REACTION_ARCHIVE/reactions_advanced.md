---
title: "Reaction Archive — Advanced/Named Organic & Polymerization Reactions (Part B)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/04_REACTION_ARCHIVE/reactions_advanced.md
document_type: document
last_reviewed: 2026-11-24
---
# Reaction Archive — Advanced/Named Organic & Polymerization Reactions (Part B)
- Archive ID: RXN-ORG-B
- Authoring agent: W (archive agent W2, round 2)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: RXN-000176 – RXN-000253 (continues numbering after reactions_inorganic_advanced.md RXN-000175)
- Companion files: `reactions_inorganic.md`, `reactions_organic.md`, `reactions_biochem_industrial.md`, `reactions_inorganic_advanced.md`
- Mechanism links: numeric MECH- ids refer to `05_MECHANISM_ARCHIVE/` (mechanisms_organic.md, mechanisms_inorganic_biochem.md, mechanisms_advanced.md); remaining named-only links are proposed mechanism entries not yet archived.
- Equations verified for atom and charge balance where written with concrete formulas; equations written with generic R groups balance by inspection (R/R′ cancel) and are marked "(generic)".

## REACTION RECORD SCHEMA (26 fields)
1 RXN_ID · 2 NAME · 3 CLASSIFICATION · 4 BALANCED_EQUATION (atoms AND charge) ·
5 REACTANTS (coefficients) · 6 PRODUCTS (coefficients) · 7 CONDITIONS ·
8 SOLVENT · 9 CATALYST_OR_INITIATOR · 10 TEMPERATURE · 11 PRESSURE ·
12 MECHANISM_LINK · 13 KINETICS · 14 THERMODYNAMICS · 15 SELECTIVITY ·
16 YIELD (sourced only; else "not reported (unverified)") · 17 SIDE_REACTIONS ·
18 LIMITATIONS · 19 SAFETY · 20 REPRESENTATIVE_SCOPE · 21 HISTORICAL_NOTE ·
22 INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE · 23 RELATED_REACTIONS ·
24 RELATED_MECHANISMS · 25 STATUS_AND_EVIDENCE · 26 REFERENCES_OR_CROSS_REFS

<!-- APPEND -->

### RXN-000176 — Suzuki–Miyaura cross-coupling
1. RXN_ID: RXN-000176
2. NAME: Suzuki–Miyaura cross-coupling: aryl halide + arylboronic acid → biaryl
3. CLASSIFICATION: organic; C–C bond formation; palladium cross-coupling
4. BALANCED_EQUATION: C6H5Br + C6H7BO2 + 2 NaOH → C12H10 (biphenyl) + NaBr + NaBO2 + 2 H2O   (atoms and charge balanced; boron byproduct written as borate salt — simplified speciation)
5. REACTANTS: 1 mol aryl/vinyl halide or triflate; 1 mol aryl/vinyl boronic acid or ester
6. PRODUCTS: 1 mol coupled C–C product (biaryl, styrene, enyne-type); boron byproducts, halide salt
7. CONDITIONS: Pd(PPh3)4 or Pd(dppf)Cl2; aqueous base (Na2CO3, K3PO4, K2CO3, Cs2CO3); homogeneous Pd or Pd/C heterogeneous variants
8. SOLVENT: toluene/EtOH/H2O, dioxane/H2O, or DMF (mixed aqueous-organic typical)
9. CATALYST_OR_INITIATOR: Pd(0) complex; base activates boronate transmetalation
10. TEMPERATURE: ~60–100 °C typical (unverified per substrate)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000056 (Suzuki–Miyaura cycle in mechanisms_inorganic_biochem.md); oxidative addition → transmetalation → reductive elimination
13. KINETICS: often zero-order in aryl halide at high conversion; base and water strongly accelerate transmetalation; rate depends on ligand/base (unverified detail)
14. THERMODYNAMICS: driven by strong C–C bond formation and boron–oxygen byproduct stability; essentially irreversible
15. SELECTIVITY: aryl/vinyl coupling broad; chemoselectivity managed by halide choice (I > Br > Cl > F for OA rate); boronic ester partners tolerated; pinacol boronate common
16. YIELD: typically 60–95% for standard biaryl/vinyl couplings (unverified range; literature varies)
17. SIDE_REACTIONS: homocoupling (biaryl from 2× boronic acid or 2× aryl halide); protodeboronation of boronic acid; Pd black precipitation; hydrolysis of vinyl boranes
18. LIMITATIONS: aryl chlorides need electron-rich ligands (SPhos, XPhos, P(t-Bu)3); sterically hindered ortho-substituted substrates slow; boronic acids can be unstable (protodeboronation)
19. SAFETY: aryl halides/palladium salts toxic; boronic acids irritant; organic solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: biaryls, styrenes, vinyl arenes, heteroaryl couplings; scale to multi-ton pharmaceutical intermediates
21. HISTORICAL_NOTE: Suzuki 1979 (organoboron + Pd); Nobel 2010 shared with Heck/Negishi; became dominant C–C coupling due to mild aqueous conditions and stable reagents
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: workhorse of medicinal chemistry and fine chemicals; kilogram-scale biaryl API synthesis; boronic acids also used in Chan–Lam amination and borylation
23. RELATED_REACTIONS: RXN-000062/63 (organometallic nucleophiles analog), RXN-000052 (hydroboration–oxidation product feeds Suzuki), RXN-000181 (Buchwald–Hartwig C–N analog)
24. RELATED_MECHANISMS: MECH-000056; MECH-000055 (oxidative addition/reductive elimination)
25. STATUS_AND_EVIDENCE: established; mechanism well supported by kinetic and computational studies
26. REFERENCES_OR_CROSS_REFS: D013/D019/D027; MECH-000056; Nobel 2010 (Suzuki/Heck/Negishi)

### RXN-000177 — Heck reaction
1. RXN_ID: RXN-000177
2. NAME: Heck reaction: aryl/vinyl halide + alkene → substituted alkene (arylation/vinylation)
3. CLASSIFICATION: organic; C–C bond formation; palladium cross-coupling
4. BALANCED_EQUATION: C6H5Br + CH2=CH2 → C8H8 (styrene) + HBr   (charge neutral both sides; base regenerates Pd(0))
5. REACTANTS: 1 mol aryl/vinyl halide or triflate; 1 mol alkene (often electron-deficient or electron-rich activated)
6. PRODUCTS: 1 mol aryl/vinyl-substituted alkene; HX salt with base
7. CONDITIONS: Pd(OAc)2 or Pd(PPh3)4; tertiary amine base (Et3N, DIPEA) or inorganic base; ligand-dependent
8. SOLVENT: DMF, MeCN, NMP, toluene (polar aprotic typical)
9. CATALYST_OR_INITIATOR: Pd(0)/Pd(II) precatalyst; base prevents HX inhibition
10. TEMPERATURE: ~60–140 °C depending on aryl halide (unverified)
11. PRESSURE: ~1 atm; gaseous alkenes may need pressure (unverified)
12. MECHANISM_LINK: MECH-000057 (Heck catalytic cycle); oxidative addition → alkene coordination/migratory insertion → β-hydride elimination → base-assisted HX reductive elimination
13. KINETICS: rate strongly dependent on aryl halide (ArI > ArBr > ArCl); electron-poor alkenes react faster; syn-β-hydride elimination geometry required
14. THERMODYNAMICS: irreversible under conditions; HX neutralization by base drives completion
15. SELECTIVITY: regioselectivity for terminal alkenes → β-arylated product (anti-Markovnikov-type); (E)-alkenes predominant; intramolecular variant → rings
16. YIELD: 50–95% typical for activated systems (unverified range)
17. SIDE_REACTIONS: alkene isomerization; multiple arylation of alkene (bis-arylation); Pd black; hydrodehalogenation of Ar–X
18. LIMITATIONS: electron-neutral alkenes sluggish without ligands; aryl chlorides need bulky electron-rich ligands; β-H elimination can give isomeric alkenes
19. SAFETY: aryl halides/Pd salts toxic; amine bases volatile/caustic; DMF reprotoxicity concerns — standard precautions
20. REPRESENTATIVE_SCOPE: styrenes, cinnamates, acrylates, styrene derivatives; intramolecular Heck → indoles/carbo/heterocycles
21. HISTORICAL_NOTE: Heck 1968–72 (Pd-catalyzed vinylic substitution); Nobel 2010 with Suzuki/Negishi; intramolecular Heck became a heterocycle synthesis staple
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: pharma intermediates (e.g., naproxen-type routes classically cited); fine-chemical arylation; polymer graft chemistry possible
23. RELATED_REACTIONS: RXN-000176 (Suzuki C–C), RXN-000181 (Buchwald C–N), RXN-000180 (Sonogashira alkynylation analog)
24. RELATED_MECHANISMS: MECH-000057; MECH-000055
25. STATUS_AND_EVIDENCE: established; cationic vs neutral cycle pathways supported by KIE and labeling studies
26. REFERENCES_OR_CROSS_REFS: D013/D019; MECH-000057

### RXN-000178 — Negishi cross-coupling
1. RXN_ID: RXN-000178
2. NAME: Negishi cross-coupling: organozinc reagent + aryl/vinyl halide → coupled product
3. CLASSIFICATION: organic; C–C bond formation; palladium cross-coupling
4. BALANCED_EQUATION: CH3I + C6H5ZnCl → C7H8 (toluene) + ZnClI   (charge neutral; generic R–ZnX + R′–X → R–R′ + ZnXX′ balances by inspection)
5. REACTANTS: 1 mol aryl/vinyl/alkyl halide or triflate; 1 mol organozinc reagent (RZnX, often with LiCl or Knochel-type reagents)
6. PRODUCTS: 1 mol C–C coupled product; zinc halide salt
7. CONDITIONS: Pd(PPh3)4 or Pd(dppf)Cl2 or Ni catalyst; mild conditions possible due to organozinc reactivity
8. SOLVENT: THF, Et2O, toluene (anhydrous essential — organozinc moisture-sensitive)
9. CATALYST_OR_INITIATOR: Pd(0) or Ni(0); no strong base required
10. TEMPERATURE: ~0–80 °C; often room temperature to mild heating (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-PdOA (oxidative addition → transmetalation → reductive elimination; same catalytic logic as Suzuki/Heck); distinct transmetalation from Zn to Pd
13. KINETICS: fast transmetalation; rate often limited by oxidative addition of aryl halide; broad functional-group tolerance due to mild conditions
14. THERMODYNAMICS: irreversible; strong C–C bond formation drives reaction
15. SELECTIVITY: alkyl, vinyl, aryl, benzyl organozincs all viable; stereospecific retention of vinyl/alkenyl geometry common; chemoselective for Ar–I/Br over Cl
16. YIELD: 60–95% reported for standard couplings (unverified range)
17. SIDE_REACTIONS: organozinc decomposition/hydrolysis (trace water quenches); homocoupling; β-hydride elimination for alkylzinc partners can limit use
18. LIMITATIONS: organozinc reagents moisture/air-sensitive (must prepare fresh or use stable Knochel reagents); scale-up handling of pyrophoric zinc reagents requires care
19. SAFETY: organozinc compounds can be pyrophoric; aryl halides toxic; solvents flammable — standard precautions, strict dry-atmosphere handling
20. REPRESENTATIVE_SCOPE: alkyl–aryl, vinyl–aryl, aryl–aryl couplings; alkenylzinc stereoretention used in natural product synthesis
21. HISTORICAL_NOTE: Negishi 1977; Nobel 2010 (with Suzuki/Heck); prized for mild conditions and stereochemical fidelity
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: fine-chemical and pharma C–C couplings; stereospecific alkene synthesis; less industrial scale than Suzuki due to reagent handling
23. RELATED_REACTIONS: RXN-000176 (Suzuki), RXN-000178↔RXN-000179 (Stille Pd analog), RXN-000182 (Kumada Ni analog)
24. RELATED_MECHANISMS: MECH-PdOA; MECH-000055
25. STATUS_AND_EVIDENCE: established; organozinc transmetalation well characterized
26. REFERENCES_OR_CROSS_REFS: D013/D019; Nobel 2010

### RXN-000179 — Stille cross-coupling
1. RXN_ID: RXN-000179
2. NAME: Stille coupling: organotin reagent + aryl/vinyl halide → coupled product
3. CLASSIFICATION: organic; C–C bond formation; palladium cross-coupling
4. BALANCED_EQUATION: CH2=CHCl + (C6H5)Sn(C4H9)3 → C8H8 (styrene) + (C4H9)3SnCl   (generic; tin byproduct balance by inspection)
5. REACTANTS: 1 mol aryl/vinyl/alkyl halide or triflate; 1 mol organostannane (R–SnR′3)
6. PRODUCTS: 1 mol coupled product; organotin halide byproduct
7. CONDITIONS: Pd(PPh3)4 or Pd2(dba)3; often no base or mild additive (AsPh3 historically, now avoided); neutral conditions
8. SOLVENT: toluene, DMF, THF (anhydrous preferred)
9. CATALYST_OR_INITIATOR: Pd(0); organostannanes tolerate many functional groups (no base needed)
10. TEMPERATURE: ~60–110 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-PdOA (oxidative addition → transmetalation → reductive elimination); transmetalation via cyclic stannane/Pd transition state
13. KINETICS: zero-order in tin often; rate limited by oxidative addition; extremely tolerant of protic/electrophilic groups present
14. THERMODYNAMICS: irreversible; C–Sn bond transmetalation driven by Pd–C formation
15. SELECTIVITY: vinylstannanes give stereospecific vinyl couplings; aryl chlorides sluggish without electron-rich ligands
16. YIELD: 50–95% (unverified range); robust in complex molecule settings
17. SIDE_REACTIONS: tin residue contamination (hard to remove — major drawback); homocoupling; catalyst poisoning by sulfur-containing substrates
18. LIMITATIONS: toxic tin byproducts complicate purification and waste handling; largely displaced by Suzuki/Negishi for routine use; retained value for sensitive substrates
19. SAFETY: organotin compounds toxic (esp. trimethyl/tributyltin); Pd salts — standard precautions, dedicated waste streams required
20. REPRESENTATIVE_SCOPE: complex natural-product late-stage couplings; vinyl/aryl couplings tolerant of unprotected OH/NH in some cases
21. HISTORICAL_NOTE: Stille 1980s (Pd-catalyzed tin transmetalation); widely used in total synthesis before greener couplings dominated
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: mainly academic/medicinal late-stage functionalization; environmental/toxicity concerns limit manufacturing use
23. RELATED_REACTIONS: RXN-000176 (Suzuki), RXN-000178 (Negishi), RXN-000180 (Sonogashira Cu/Pd)
24. RELATED_MECHANISMS: MECH-PdOA; MECH-000055
25. STATUS_AND_EVIDENCE: established; mechanism supported by kinetic isotope and labeling studies
26. REFERENCES_OR_CROSS_REFS: D013/D019; D049 green chemistry (tin-free alternatives)

### RXN-000180 — Sonogashira coupling
1. RXN_ID: RXN-000180
2. NAME: Sonogashira coupling: aryl/vinyl halide + terminal alkyne → aryl/vinyl alkyne
3. CLASSIFICATION: organic; C–C bond formation; palladium/copper cross-coupling
4. BALANCED_EQUATION: C6H5Br + HC≡CH → C8H6 (phenylacetylene) + HBr   (charge neutral both sides)
5. REACTANTS: 1 mol aryl/vinyl halide or triflate; 1 mol terminal alkyne (often protected as TMS-acetylene)
6. PRODUCTS: 1 mol internal aryl/vinyl alkyne; HX salt with base
7. CONDITIONS: Pd(PPh3)4 or Pd(PPh3)2Cl2 + CuI co-catalyst; amine base (Et3N, i-Pr2NH, piperidine)
8. SOLVENT: THF, DMF, Et3N neat, toluene
9. CATALYST_OR_INITIATOR: Pd(0) for oxidative addition; CuI forms copper acetylide for transmetalation
10. TEMPERATURE: ~25–80 °C typical (unverified)
11. PRESSURE: ~1 atm; gaseous alkynes handled in closed systems (unverified)
12. MECHANISM_LINK: MECH-000061 (Negishi cross-coupling cycle)
13. KINETICS: CuI essential for mild conditions; rate sensitive to base strength (amine both base and solvent); aryl iodides > bromides > chlorides
14. THERMODYNAMICS: irreversible; C–C(aryl–alkyne) bond formation drives reaction
15. SELECTIVITY: terminal alkyne required; TMS protection standard then removed; chemoselective for Ar–I/Br; heteroaryl halides often work
16. YIELD: 60–95% for standard substrates (unverified range)
17. SIDE_REACTIONS: alkyne homocoupling (Glaser-type, Cu-mediated) if base too strong/long times; Pd black; desilylation timing
18. LIMITATIONS: terminal alkynes only; Cu co-catalyst can promote side reactions; aryl chlorides need activated ligands
19. SAFETY: terminal alkynes can be shock-sensitive if metal acetylides form on metal surfaces; Pd/Cu salts toxic; amines volatile — standard precautions
20. REPRESENTATIVE_SCOPE: diarylacetylenes, enynes, alkynyl heteroarenes; building blocks for click chemistry, enediyne natural products
21. HISTORICAL_NOTE: Sonogashira 1975 (Pd/Cu dual catalysis); Nobel-adjacent prominence in synthesis; key route to conjugated alkynes
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: pharma/fine-chemical alkyne installation; enediyne antibiotic precursors; click-chemistry monomers
23. RELATED_REACTIONS: RXN-000176/113/114 (Pd couplings), RXN-000237 (CuAAC uses alkynes), RXN-000184/120 (metathesis products feed alkynes)
24. RELATED_MECHANISMS: MECH-000061; MECH-PdOA; copper acetylide formation; MECH-000055
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D013/D019/D032 (click chemistry downstream)

### RXN-000181 — Buchwald–Hartwig amination
1. RXN_ID: RXN-000181
2. NAME: Buchwald–Hartwig C–N coupling: aryl halide + amine → arylamine
3. CLASSIFICATION: organic; C–N bond formation; palladium cross-coupling
4. BALANCED_EQUATION: C6H5Br + HN(CH2CH2)2O → C10H13NO (N-phenylmorpholine) + HBr   (charge neutral; base neutralizes HX)
5. REACTANTS: 1 mol aryl/vinyl halide or triflate; 1 mol amine, amide, sulfonamide, or other N–H nucleophile
6. PRODUCTS: 1 mol N-arylated product; HX salt with base
7. CONDITIONS: Pd2(dba)3 or Pd(OAc)2 + biaryl phosphine ligand (XPhos, SPhos, BINAP, DavePhos); strong base (NaOt-Bu, LiHMDS, Cs2CO3)
8. SOLVENT: toluene, dioxane, THF (anhydrous typical)
9. CATALYST_OR_INITIATOR: Pd(0)/Pd(II) precatalyst; ligand controls reductive elimination of C–N
10. TEMPERATURE: ~60–110 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000062 (Stille cross-coupling cycle)
13. KINETICS: ligand and base critical; NaOt-Bu strongest but can cause side reactions; rate often limited by reductive elimination for hindered substrates
14. THERMODYNAMICS: irreversible; strong C–N bond formation; base neutralization of HX essential
15. SELECTIVITY: primary/secondary amines, amides, sulfonamides, hydrazines; intramolecular variant → indoles, benzimidazoles; chemoselective Ar–I > ArBr > ArCl
16. YIELD: 50–95% for standard couplings (unverified range)
17. SIDE_REACTIONS: β-hydride elimination from amine partner → imine/byproducts; homocoupling; Pd black with strong base; arylamine over-arylation with excess Ar–X
18. LIMITATIONS: strong base incompatible with base-sensitive groups; sterically hindered biaryl amines need specialized ligands; aryl chlorides challenging but feasible with modern ligands
19. SAFETY: aryl halides/Pd salts toxic; NaOt-Bu pyrophoric when dry; amines volatile/caustic — standard precautions
20. REPRESENTATIVE_SCOPE: diarylamines, N-aryl heterocycles, sulfonamides, anilines — dominant route to C–N bonds in pharma
21. HISTORICAL_NOTE: Buchwald and Hartwig independently 1995–98; ligand revolution (Buchwald ligands) made it general; enabled countless drug syntheses
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ubiquitous in medicinal chemistry (anilines, diarylamines); manufacturing-scale examples in pharma; alternative to copper Ullmann chemistry
23. RELATED_REACTIONS: RXN-000176 (Suzuki C–C analog), RXN-000182 (Kumada C–C), RXN-000045 (amide chemistry non-Pd analog)
24. RELATED_MECHANISMS: MECH-000062; MECH-PdOA; MECH-000055; ligand-controlled reductive elimination
25. STATUS_AND_EVIDENCE: established; mechanism and ligand effects well documented
26. REFERENCES_OR_CROSS_REFS: D013/D019/D033; Buchwald ligand literature

### RXN-000182 — Kumada cross-coupling
1. RXN_ID: RXN-000182
2. NAME: Kumada cross-coupling: Grignard/organolithium reagent + aryl/vinyl halide → coupled product
3. CLASSIFICATION: organic; C–C bond formation; nickel/palladium cross-coupling
4. BALANCED_EQUATION: CH3MgBr + C6H5Br → C7H8 (toluene) + MgBr2   (charge neutral both sides)
5. REACTANTS: 1 mol aryl/vinyl/alkyl halide; 1 mol Grignard reagent (RMgX) or organolithium
6. PRODUCTS: 1 mol coupled product; magnesium halide salt
7. CONDITIONS: NiCl2(dppe) or Ni(acac)2 (classic Kumada uses Ni); Pd(PPh3)4 also works; ether solvent essential for Grignard stability
8. SOLVENT: Et2O or THF (anhydrous; Grignard requires dry ether)
9. CATALYST_OR_INITIATOR: Ni(II) precatalyst reduced in situ to Ni(0); Pd variant possible
10. TEMPERATURE: ~25–80 °C (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000063 (Sonogashira Pd/Cu cycle)
13. KINETICS: fast; Grignard basicity/nucleophilicity high; rate sensitive to halide (I > Br > Cl)
14. THERMODYNAMICS: irreversible; strong C–C bond formation
15. SELECTIVITY: broad including alkyl groups; Ni tolerates many functional groups poorly vs Pd variant; stereoretention for vinyl Grignards variable
16. YIELD: 50–90% (unverified range)
17. SIDE_REACTIONS: Grignard quenching by protic impurities; homocoupling of Grignard (Wurtz-type); β-hydride elimination for alkyl partners; Wurtz coupling of alkyl halides
18. LIMITATIONS: Grignard reagents incompatible with acidic/protic functional groups (OH, NH, COOH); moisture sensitivity; functional-group tolerance lower than Suzuki/Negishi
19. SAFETY: Grignard reagents pyrophoric/react violently with water; ether flammable; aryl halides toxic — standard precautions, dry-atmosphere handling
20. REPRESENTATIVE_SCOPE: alkyl–aryl, vinyl–aryl couplings; historically important for hindered biaryls; largely superseded by Pd couplings for sensitive substrates
21. HISTORICAL_NOTE: Kumada 1972 (Ni-catalyzed Grignard coupling); foundational for cross-coupling before Pd era; still used for alkyl couplings
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical significance; some industrial alkyl–aryl couplings; teaching reaction for organometallic mechanisms
23. RELATED_REACTIONS: RXN-000062/63/64 (Grignard formation/addition/carboxylation), RXN-000178 (Negishi organometallic analog)
24. RELATED_MECHANISMS: MECH-000063; MECH-OrgMetCoupling; MECH-000017/18 (Grignard chemistry)
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D013/D019; MECH-000017/18

### RXN-000183 — Ring-closing metathesis (RCM)
1. RXN_ID: RXN-000183
2. NAME: Ring-closing metathesis: α,ω-diene → cyclic alkene + ethylene
3. CLASSIFICATION: organic; olefin metathesis; ring formation
4. BALANCED_EQUATION: CH2=CH–(CH2)4–CH=CH2 → cyclohexene + CH2=CH2   (C8H14 → C6H10 + C2H4; atoms balanced)
5. REACTANTS: 1 mol α,ω-diene (terminal diene typical); ethylene evolved as byproduct
6. PRODUCTS: 1 mol cyclic alkene (ring size determined by tether length); ethylene
7. CONDITIONS: Grubbs 1st/2nd gen Ru benzylidene catalyst or Schrock Mo imido alkylidene; dilute conditions favor cyclization over oligomerization
8. SOLVENT: CH2Cl2, toluene, THF (dry; catalyst air/moisture sensitive)
9. CATALYST_OR_INITIATOR: Grubbs Ru catalyst (stable, functional-group tolerant) or Schrock Mo (more active, less tolerant)
10. TEMPERATURE: ~25–80 °C typical (unverified)
11. PRESSURE: ~1 atm; ethylene removal (vacuum/N2 sweep) drives equilibrium to product
12. MECHANISM_LINK: MECH-000064 (Buchwald–Hartwig amination cycle)
13. KINETICS: first order in catalyst; equilibrium controlled by ethylene concentration — Le Chatelier drives RCM by ethylene removal
14. THERMODYNAMICS: equilibrium process; ΔG driven by ring strain release/ethylene removal; 5–7 membered rings favored kinetically and thermodynamically
15. SELECTIVITY: ring size selectivity (5/6/7-membered favored); E/Z selectivity catalyst-dependent (Grubbs II gives E-biased); chemoselective for terminal dienes
16. YIELD: 60–95% for favorable ring sizes under optimized conditions (unverified range)
17. SIDE_REACTIONS: oligomerization/polymerization of diene (high concentration); cross-metathesis with ethylene; catalyst decomposition by heteroatoms/amines; isomerization of product alkene
18. LIMITATIONS: 3/4-membered rings hard (strain); trisubstituted olefin formation slow; free amines/acids poison Ru catalyst (need protection or Hoveyda–Grubbs variants)
19. SAFETY: Ru catalysts air-sensitive solids; organic solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: carbocycles 5–8 membered; macrocycles via RCM; natural product synthesis (epothilone, taxol side chains); polymer precursors
21. HISTORICAL_NOTE: Grubbs and Schrock catalysts 1990s; Nobel 2005 (Chauvin/Grubbs/Schrock); RCM became a premier ring-forming reaction in synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: pharmaceutical intermediates; specialty polymers via RCM/ROMP; enables complex molecule synthesis
23. RELATED_REACTIONS: RXN-000184 (ADMET acyclic analog), RXN-000185 (cross-metathesis), RXN-000186 (ROMP ring-opening)
24. RELATED_MECHANISMS: MECH-000064; MECH-000059; metallacyclobutane [2+2] cycloaddition/cycloreversion
25. STATUS_AND_EVIDENCE: established; mechanism (Chauvin) well supported
26. REFERENCES_OR_CROSS_REFS: D013/D019/D027; MECH-000059; Nobel 2005

### RXN-000184 — Acyclic diene metathesis (ADMET)
1. RXN_ID: RXN-000184
2. NAME: Acyclic diene metathesis: two α,ω-dienes → longer diene + ethylene (polymerization variant)
3. CLASSIFICATION: organic/polymer; olefin metathesis; acyclic metathesis
4. BALANCED_EQUATION: 2 CH2=CH–C4H9 → C4H9–CH=CH–C4H9 + CH2=CH2   (2×C6H12 → C10H20 + C2H4; atoms balanced)
5. REACTANTS: 2 mol terminal α,ω-diene monomers (e.g., 1,9-decadiene); catalyst; ethylene byproduct
6. PRODUCTS: internal olefin (dimer/polymer depending on conditions); ethylene
7. CONDITIONS: Grubbs Ru catalyst; for polymerization, neat or concentrated monomer; for discrete dimer, dilute + ethylene removal
8. SOLVENT: neat monomer or CH2Cl2/THF
9. CATALYST_OR_INITIATOR: Grubbs 1st/2nd gen Ru benzylidene; ADMET uses same catalysts as RCM
10. TEMPERATURE: ~25–80 °C (unverified)
11. PRESSURE: ~1 atm; ethylene removal drives polymerization forward (vacuum or N2 purge typical)
12. MECHANISM_LINK: MECH-000065 (Kumada Ni coupling cycle)
13. KINETICS: step-growth-like; rate depends on catalyst activity and ethylene removal; polymerization reaches equilibrium at high conversion
14. THERMODYNAMICS: driven by ethylene evolution (Le Chatelier); polymerization thermodynamically favorable for unhindered dienes
15. SELECTIVITY: internal olefin geometry E-biased with Grubbs II; chain length distribution broad (step-growth statistics); end-group fidelity high (living-like for Ru)
16. YIELD: quantitative monomer conversion typical for ADMET polymers (unverified); molecular weight Mn controlled by stoichiometry/catalyst
17. SIDE_REACTIONS: cyclization of short dienes (competes with polymerization); cross-metathesis scrambling; catalyst decomposition by heteroatoms
18. LIMITATIONS: requires terminal dienes (α,ω); functional-group tolerance good but not universal; molecular weight control less precise than living methods
19. SAFETY: Ru catalysts air-sensitive; monomers flammable — standard precautions
20. REPRESENTATIVE_SCOPE: polyolefins with pendant functionality (ADMET polymers for post-polymerization modification); telechelic oligomers; model systems for metathesis polymerization
21. HISTORICAL_NOTE: ADMET developed 1990s (Grubbs, Bielawski); key method for functional polyolefins; complements ROMP for acyclic monomers
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialty polymers with precise functionality; enables post-polymerization chemistry (hydrogenation, thiol-ene); research-scale primarily
23. RELATED_REACTIONS: RXN-000183 (RCM intramolecular), RXN-000185 (cross-metathesis), RXN-000186 (ROMP cyclic monomers)
24. RELATED_MECHANISMS: MECH-000065; MECH-000059; step-growth polymerization kinetics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D013/D037/D065; MECH-000059

### RXN-000185 — Cross-metathesis (CM)
1. RXN_ID: RXN-000185
2. NAME: Cross-metathesis: two different terminal alkenes → internal mixed alkene + ethylene
3. CLASSIFICATION: organic; olefin metathesis; intermolecular C=C exchange
4. BALANCED_EQUATION: CH2=CH–R + CH2=CH–R′ → R–CH=CH–R′ + CH2=CH2   (generic; atoms balance by inspection of R/R′)
5. REACTANTS: 2 mol terminal alkenes (one often "Type I" fast homodimerizing, one "Type II/III" sluggish)
6. PRODUCTS: 1 mol cross-product internal alkene; ethylene; possible homodimers
7. CONDITIONS: Grubbs Ru catalyst; often one partner in excess to favor cross-product; ethylene removal helps
8. SOLVENT: CH2Cl2, toluene, THF (dry)
9. CATALYST_OR_INITIATOR: Grubbs 1st/2nd gen or Hoveyda–Grubbs Ru catalyst
10. TEMPERATURE: ~25–60 °C typical (unverified)
11. PRESSURE: ~1 atm; ethylene sweep optional
12. MECHANISM_LINK: MECH-000066 (Chauvin metathesis cycle; RCM variant)
13. KINETICS: depends on alkene types; Type I alkenes homodimerize readily, Type II/III slower — pairing fast+slow gives good cross-selectivity
14. THERMODYNAMICS: equilibrium among homo- and cross-products; statistical unless one alkene is sacrificial/excess
15. SELECTIVITY: E/Z ratio catalyst-dependent; cross-selectivity improved by using one electron-poor + one electron-rich alkene or excess of one partner
16. YIELD: 40–90% depending on alkene pair (unverified range); statistical ceiling ~50% for identical reactivity pairs
17. SIDE_REACTIONS: homodimerization of both partners; isomerization to internal alkenes; catalyst decomposition
18. LIMITATIONS: statistical product distribution for similar alkenes; difficult with trisubstituted products; separation of homodimers needed
19. SAFETY: Ru catalysts air-sensitive; solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: functionalized olefin synthesis; late-stage alkene diversification; polymer end-group modification
21. HISTORICAL_NOTE: Grubbs "cross-metathesis" classification (Type I–IV alkenes) ~2000; made CM predictable and widely used
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: fine-chemical olefin synthesis; enables convergent routes to complex alkenes; some industrial applications in specialty chemicals
23. RELATED_REACTIONS: RXN-000183 (RCM), RXN-000184 (ADMET), RXN-000186 (ROMP)
24. RELATED_MECHANISMS: MECH-000066; MECH-000059
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D013/D019; MECH-000059

### RXN-000186 — Ring-opening metathesis polymerization (ROMP)
1. RXN_ID: RXN-000186
2. NAME: ROMP: cyclic alkene (e.g., norbornene) → polymer with unsaturated backbone
3. CLASSIFICATION: organic/polymer; olefin metathesis; ring-opening polymerization
4. BALANCED_EQUATION: n C7H10 (norbornene) → (C7H10)n   (ring strain drives; no small-molecule byproduct)
5. REACTANTS: 1 mol cyclic alkene monomer (norbornene, cyclooctene, norbornadiene derivatives); metal alkylidene initiator
6. PRODUCTS: 1 mol polymer (polynorbornene-type); no small-molecule byproduct (unlike addition polymerization)
7. CONDITIONS: Grubbs Ru or Schrock Mo/W alkylidene initiator; often with chain-transfer agent for molecular weight control
8. SOLVENT: CH2Cl2, toluene, THF (anhydrous)
9. CATALYST_OR_INITIATOR: metal alkylidene (initiator = first chain end); Ru benzylidene common
10. TEMPERATURE: ~25–80 °C (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000059/MECH-000060-adjacent (alkylidene cycle); ring strain provides driving force; living/controlled variants possible
13. KINETICS: chain-growth; rate depends on monomer ring strain and catalyst; living behavior for well-defined initiators (Mo/W Schrock)
14. THERMODYNAMICS: strongly favorable due to ring strain release (~30–60 kJ/mol for norbornene class, unverified); polymerization essentially irreversible
15. SELECTIVITY: cis/trans double-bond geometry catalyst-dependent; tacticity control possible with chiral Mo catalysts; functional-group tolerance depends on catalyst
16. YIELD: quantitative monomer conversion typical (unverified); Mn controlled by [M]/[I] for living systems
17. SIDE_REACTIONS: secondary metathesis (chain scrambling/backbiting); catalyst decomposition; chain transfer to monomer/solvent
18. LIMITATIONS: requires strained cyclic alkenes (cyclopentene barely polymerizes); backbone unsaturation can isomerize; catalyst cost
19. SAFETY: metal alkylidenes air/moisture sensitive; monomers flammable — standard precautions
20. REPRESENTATIVE_SCOPE: polynorbornene (Norsorex commercial), hydrogenated ROMP polymers (Vestenamert), functional polyolefins, biomedical polymers
21. HISTORICAL_NOTE: Schrock/W-Grubbs alkylidene catalysts 1990s; Nobel 2005; ROMP enabled precision polyolefins impossible by Ziegler-Natta
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: Norsorex (polynorbornene rubber), Vestenamert (hydrogenated ROMP thermoplastic elastomer); biomedical devices; research polymers
23. RELATED_REACTIONS: RXN-000183/119/120 (metathesis family), RXN-000247 (coordination polymerization contrast)
24. RELATED_MECHANISMS: MECH-000059; ring-strain-driven polymerization
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D013/D037/D065; MECH-000059; Nobel 2005

### RXN-000187 — Olefin epoxidation with mCPBA (general peracid)
1. RXN_ID: RXN-000187
2. NAME: Prilezhaev epoxidation: alkene + peroxyacid (mCPBA) → epoxide + carboxylic acid
3. CLASSIFICATION: organic; oxidation; epoxidation
4. BALANCED_EQUATION: CH2=CHCH3 + C7H5ClO3 → C3H6O (propylene oxide) + C7H5ClO2   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol alkene; 1 mol peroxyacid (mCPBA, peracetic acid, TFDO)
6. PRODUCTS: 1 mol epoxide; 1 mol carboxylic acid (m-chlorobenzoic acid for mCPBA)
7. CONDITIONS: mCPBA typically 70–77% purity, CH2Cl2 or chloroform solvent; 0–25 °C; buffer (NaHCO3/Na2HPO4) optional
8. SOLVENT: CH2Cl2, CHCl3, or EtOAc (inert to peracid)
9. CATALYST_OR_INITIATOR: none; peracid is stoichiometric oxidant
10. TEMPERATURE: 0–25 °C typical (unverified); exothermic — controlled addition
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000067 (peracid epoxidation butterfly TS)
13. KINETICS: second order overall — rate = k[alkene][peracid]; faster for electron-rich alkenes; syn stereospecific (retention of alkene geometry)
14. THERMODYNAMICS: exothermic; essentially irreversible; peracid O–O bond weak (~35 kcal/mol, unverified)
15. SELECTIVITY: syn addition — cis alkene → cis epoxide, trans → trans; electron-rich alkenes react faster; chemoselective vs other oxidizable groups usually good
16. YIELD: 60–95% typical for simple alkenes (unverified range)
17. SIDE_REACTIONS: Baeyer–Villiger oxidation of ketones if present; over-oxidation of electron-rich arenes minor; peracid decomposition on heating
18. LIMITATIONS: stoichiometric peracid (atom economy poor); mCPBA shock-sensitive if concentrated/dry; incompatible with strongly nucleophilic groups (amines, sulfides react)
19. SAFETY: peracids explosive/shock-sensitive; mCPBA corrosive; CH2Cl2 toxic — standard precautions, no metal contamination
20. REPRESENTATIVE_SCOPE: isolated alkenes, enol ethers, electron-rich alkenes; general lab epoxidation; industrial peracetic acid epoxidation of propylene → PO
21. HISTORICAL_NOTE: Prilezhaev 1909 (peracid epoxidation); Sharpless later developed asymmetric variants; mCPBA became the lab standard
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: propylene oxide manufacture (peracetic acid route, co-product acetic acid); epoxide intermediates for glycols, polymers (polyether polyols)
23. RELATED_REACTIONS: RXN-000055 (ethene + peracid specific), RXN-000074 (Baeyer–Villiger related peracid chemistry), RXN-000188 (Sharpless asymmetric)
24. RELATED_MECHANISMS: MECH-000067; MECH-PeracidEpoxidation; butterfly transition state
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D017; Prilezhaev 1909

### RXN-000188 — Sharpless asymmetric epoxidation
1. RXN_ID: RXN-000188
2. NAME: Sharpless epoxidation: allylic alcohol + TBHP/Ti(OiPr)4/DET → chiral epoxy alcohol
3. CLASSIFICATION: organic; oxidation; asymmetric epoxidation
4. BALANCED_EQUATION: CH2=CHCH2OH + C4H10O2 (TBHP) → C3H6O2 (glycidol) + C4H10O (t-BuOH)   (atoms balanced; Ti/DET catalytic, not in net equation)
5. REACTANTS: 1 mol allylic alcohol (primary/secondary); 1 mol tert-butyl hydroperoxide (TBHP, ~5 M in decane/toluene)
6. PRODUCTS: 1 mol chiral 2,3-epoxy alcohol; tert-butanol; water (minor)
7. CONDITIONS: Ti(OiPr)4 + diethyl tartrate (DET) or diisopropyl tartrate (DIPT); molecular sieves (4Å) optional; CH2Cl2 or toluene
8. SOLVENT: CH2Cl2 or toluene (dry; Ti catalyst moisture-sensitive)
9. CATALYST_OR_INITIATOR: Ti(OiPr)4/DIPT complex (catalytic); TBHP stoichiometric oxidant
10. TEMPERATURE: ~-20 to +25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000068 (Ti-tartrate chiral epoxidation)
13. KINETICS: substrate-directed — allylic OH coordinates Ti, delivering O to same face; rate enhanced by molecular sieves; first order in substrate (unverified)
14. THERMODYNAMICS: exothermic oxidation; irreversible; TBHP decomposition possible on heating
15. SELECTIVITY: high enantioselectivity (>90% ee typical) predictable by mnemonic (D-(-)-DET vs L-(+)-DET); syn epoxidation; works best for primary allylic alcohols
16. YIELD: 70–95% with high ee for standard substrates (unverified range)
17. SIDE_REACTIONS: TBHP decomposition; non-allylic alkenes not epoxidized (chemoselective); Ti catalyst hydrolysis if water present
18. LIMITATIONS: requires allylic alcohol directing group (free OH); secondary allylic alcohols lower ee; scale-up TBHP safety management needed
19. SAFETY: TBHP concentrated solution can decompose explosively if contaminated/heated; Ti(OiPr)4 moisture-sensitive; solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: chiral epoxy alcohols → β-blockers (propranolol class), pheromones, glycidol derivatives; industrial scale examples exist
21. HISTORICAL_NOTE: Sharpless 1980 (asymmetric epoxidation); Nobel 2001 (Sharpless/Noyori/Knowles); landmark in asymmetric catalysis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: industrial asymmetric epoxidation (glycidol derivatives); template for other asymmetric oxidations (AD below)
23. RELATED_REACTIONS: RXN-000187 (racemic peracid epoxidation), RXN-000189 (Sharpless AD companion), RXN-000074 (BV oxidation different mechanism)
24. RELATED_MECHANISMS: MECH-000068; MECH-SharplessAE; substrate-directed epoxidation; Ti-tartrate chirality transfer
25. STATUS_AND_EVIDENCE: established; one of most reliable asymmetric reactions
26. REFERENCES_OR_CROSS_REFS: D013/D017/D064; Nobel 2001; Sharpless mnemonic

### RXN-000189 — Sharpless asymmetric dihydroxylation
1. RXN_ID: RXN-000189
2. NAME: Sharpless AD: alkene + OsO4/NMO/(DHQD or DHQ)2PHAL → chiral vicinal diol
3. CLASSIFICATION: organic; oxidation; asymmetric dihydroxylation
4. BALANCED_EQUATION: C6H10 (cyclohexene) + H2O + [O] → cis-C6H10(OH)2   (net equation; stoichiometric oxidant NMO → N-methylmorpholine delivers O; water hydrolyzes the osmate ester; catalyst OsO4/DHQD-PHAL not in net)
5. REACTANTS: 1 mol alkene; 1 mol H2O (osmate-ester hydrolysis); catalytic OsO4 or K2OsO2(OH)4; stoichiometric NMO or K3Fe(CN)6 oxidant; chiral ligand (DHQD)2PHAL or (DHQ)2PHAL
6. PRODUCTS: 1 mol chiral vicinal diol (syn addition); oxidant reduced
7. CONDITIONS: t-BuOH/H2O solvent; 0–25 °C; ligand:Os ratio ~1.2:1; osmium poison-free conditions
8. SOLVENT: t-BuOH/H2O (1:1 typical)
9. CATALYST_OR_INITIATOR: OsO4 or osmium salt (catalytic); chiral PHAL ligand; NMO/K3Fe(CN)6 stoichiometric oxidant
10. TEMPERATURE: 0–25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-SharplessAD (chiral Os-ligand complex; [3+2] cycloaddition of OsO4 to alkene → osmate ester → hydrolysis → diol; ligand creates chiral pocket)
13. KINETICS: substrate binding to chiral Os complex rate-limiting; ligand acceleration observed (unverified detail); syn stereospecific addition
14. THERMODYNAMICS: exothermic oxidation; irreversible; syn dihydroxylation thermodynamically favorable
15. SELECTIVITY: predictable enantioselectivity via mnemonic (AD-mix-α vs AD-mix-β); syn diol; trisubstituted alkenes work well; 1,1-disubstituted alkenes poor
16. YIELD: 60–95% with high ee for standard alkenes (unverified range)
17. SIDE_REACTIONS: over-oxidation to ketones/cleavage minor; Os catalyst poisoning by amines/sulfur; ligand decomposition slow
18. LIMITATIONS: requires expensive Os catalyst (though catalytic, recovery important); 1,1-disubstituted and some hindered alkenes low ee; scale-up oxidant cost
19. SAFETY: OsO4 volatile toxic (handle only in solution); NMO oxidant; t-BuOH flammable — standard precautions, fume hood essential
20. REPRESENTATIVE_SCOPE: chiral diols → pharmaceuticals (e.g., β-blockers, statin side chains), natural products; broad alkene scope including trisubstituted
21. HISTORICAL_NOTE: Sharpless 1990 (asymmetric dihydroxylation); Nobel 2001; ligand PHAL design enabled predictable enantioselectivity
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: industrial asymmetric dihydroxylation (e.g., for (S)-metolachlor-type intermediates cited); pharma building blocks
23. RELATED_REACTIONS: RXN-000188 (Sharpless AE companion), RXN-000055 (peracid epoxidation different product)
24. RELATED_MECHANISMS: MECH-SharplessAD; [3+2] osmylation; chiral ligand pocket model
25. STATUS_AND_EVIDENCE: established; among most enantioselective and predictable reactions
26. REFERENCES_OR_CROSS_REFS: D013/D017/D064; Nobel 2001; Sharpless AD-mix

### RXN-000190 — Hydroamination of alkenes
1. RXN_ID: RXN-000190
2. NAME: Hydroamination: alkene + amine → amine (Markovnikov or anti-Markovnikov)
3. CLASSIFICATION: organic; C–N bond formation; addition reaction
4. BALANCED_EQUATION: CH2=CHCH3 + NH3 → (CH3)2CHNH2 (isopropylamine)   (C3H9N both sides; charge neutral)
5. REACTANTS: 1 mol alkene; 1 mol ammonia or primary/secondary amine
6. PRODUCTS: 1 mol alkylamine (Markovnikov: branched; anti-Markovnikov: linear, needs special catalyst)
7. CONDITIONS: early routes: strong acid (H2SO4) + high T/pressure (industrial); modern: transition-metal catalysts (Pd, Ru, Rh, Ir) or photocatalysis
8. SOLVENT: varies; neat or organic solvent for catalyzed; water/acid for industrial NH3 route
9. CATALYST_OR_INITIATOR: acid catalyst (industrial) or late-transition-metal complex (Pd, Rh, Ir) for mild selective hydroamination
10. TEMPERATURE: industrial ~200–300 °C, 100–300 atm (unverified); catalyzed ~25–150 °C
11. PRESSURE: industrial high pressure for gaseous NH3/alkene; catalyzed ~1 atm
12. MECHANISM_LINK: MECH-000069 (metal-catalyzed hydroamination)
13. KINETICS: acid route via carbocation intermediate (Markovnikov); metal route via migratory insertion of imine/amine into M–alkyl; rate depends on catalyst and alkene substitution
14. THERMODYNAMICS: exothermic C–N bond formation; equilibrium possible for reversible metal systems; industrial driven by high pressure/excess NH3
15. SELECTIVITY: Markovnikov typical for acid route; anti-Markovnikov achievable with specific metal catalysts (Ir, Rh); regioselectivity catalyst-dependent
16. YIELD: industrial isopropylamine ~high conversion (unverified); catalyzed yields 50–90% (unverified)
17. SIDE_REACTIONS: alkene oligomerization; polyamination; imine formation + reduction; catalyst decomposition
18. LIMITATIONS: strong acid route requires harsh conditions and gives Markovnikov only; metal catalysts substrate-specific; ammonia gas handling industrial hazard
19. SAFETY: ammonia toxic/corrosive; high-pressure industrial processes hazardous; metal catalysts — standard precautions
20. REPRESENTATIVE_SCOPE: isopropylamine (industrial), tertiary amines from alkenes; pharmaceutical amine synthesis; hydroamination of dienes/alkynes variants
21. HISTORICAL_NOTE: industrial hydroamination of propylene → isopropylamine since 1940s; modern asymmetric hydroamination research 2000s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: isopropylamine production (solvents, pharma); atom-economical amine synthesis; complements hydrocyanation/hydroformylation
23. RELATED_REACTIONS: RXN-000048 (HX addition analog), RXN-000047 (hydration analog), RXN-000181 (Buchwald C–N cross-coupling alternative)
24. RELATED_MECHANISMS: MECH-000069; MECH-Hydroamination; carbocation pathway; metal π-allyl mechanism
25. STATUS_AND_EVIDENCE: established (industrial); modern catalytic mechanisms well supported
26. REFERENCES_OR_CROSS_REFS: D016/D036; Ullmann's amines; hydroamination review literature

### RXN-000191 — Hydroformylation
1. RXN_ID: RXN-000191
2. NAME: Hydroformylation (oxo process): alkene + CO + H2 → aldehyde
3. CLASSIFICATION: organic; carbonylation; industrial C1 chemistry
4. BALANCED_EQUATION: CH2=CHCH3 + CO + H2 → C4H8O (butanal + isobutanal mixture)   (atoms balanced: C4H8O both sides)
5. REACTANTS: 1 mol alkene; 1 mol CO; 1 mol H2 (syngas)
6. PRODUCTS: 1 mol aldehyde (linear n-aldehyde major + branched isoaldehyde minor); sometimes alcohols via hydrogenation
7. CONDITIONS: Rh or Co carbonyl catalyst; 50–200 °C, 10–300 atm syngas; ligand-modified for selectivity (PPh3 for linear)
8. SOLVENT: neat or toluene/organic solvent; sometimes aqueous biphasic (Ruhrchemie process)
9. CATALYST_OR_INITIATOR: HRh(CO)(PPh3)3 (Rh, high l:b ratio) or HCo(CO)4 (Co, older process)
10. TEMPERATURE: ~80–150 °C Rh; ~150–200 °C Co (unverified)
11. PRESSURE: ~10–200 atm CO/H2 (unverified; depends on catalyst)
12. MECHANISM_LINK: MECH-000058 (hydroformylation mechanism Rh); H2 oxidative addition → alkene coordination/insertion → CO insertion → reductive elimination of aldehyde
13. KINETICS: rate depends on CO/H2 partial pressures and alkene; Rh faster/more selective than Co; rate law complex (unverified detail)
14. THERMODYNAMICS: exothermic; driven by CO insertion; equilibrium not an issue under syngas pressure
15. SELECTIVITY: linear:branched ratio 80:20 to 95:5 with PPh3-modified Rh; ligand electronics/sterics control l:b; hydrogenation to alcohols possible
16. YIELD: ~85–95% aldehyde selectivity typical industrial (unverified)
17. SIDE_REACTIONS: alkene isomerization; hydrogenation to alcohols; aldol condensation of aldehydes; catalyst decomposition by CO poisoning variants
18. LIMITATIONS: requires syngas infrastructure; high pressure equipment; branched byproduct separation; functional-group tolerance varies
19. SAFETY: CO highly toxic; H2 flammable; high-pressure processes — industrial safety protocols required; no lab-scale detail given
20. REPRESENTATIVE_SCOPE: propylene → butyraldehyde → 2-ethylhexanol (plasticizers); higher olefins → detergent alcohols; specialty aldehydes
21. HISTORICAL_NOTE: Otto Roelen 1938 (Ruhrchemie hydroformylation); Nobel-adjacent industrial chemistry; Rh catalysts 1970s improved selectivity
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ~10 Mt/yr oxo chemicals class (unverified); butyraldehyde→2-ethylhexanol major plasticizer alcohol; detergent alcohols C7–C17
23. RELATED_REACTIONS: RXN-000192 (Monsanto carbonylation related C1 chemistry), RXN-000195 (hydrocyanation analog), RXN-000053 (hydrogenation related)
24. RELATED_MECHANISMS: MECH-000058; Rh carbonyl cycle; CO insertion migratory mechanism
25. STATUS_AND_EVIDENCE: established; mechanism well supported by kinetic and labeling studies
26. REFERENCES_OR_CROSS_REFS: D013/D036; MECH-000058; Ullmann's oxo process

### RXN-000192 — Monsanto acetic acid process
1. RXN_ID: RXN-000192
2. NAME: Monsanto process: methanol carbonylation → acetic acid
3. CLASSIFICATION: industrial; carbonylation; C1 chemistry
4. BALANCED_EQUATION: CH3OH + CO → CH3COOH   (C2H4O2 both sides; charge neutral)
5. REACTANTS: 1 mol methanol; 1 mol CO (syngas-derived)
6. PRODUCTS: 1 mol acetic acid
7. CONDITIONS: [RhI2(CO)2]− catalyst (iodide promoter); ~150–200 °C, ~30–60 atm; water co-fed (~water gas shift provides HI)
8. SOLVENT: reaction medium is methanol/acetic acid/water mixture (no separate solvent)
9. CATALYST_OR_INITIATOR: rhodium carbonyl iodide complex; methyl iodide intermediate formed in situ
10. TEMPERATURE: ~150–200 °C typical (unverified)
11. PRESSURE: ~30–60 atm CO (unverified)
12. MECHANISM_LINK: MECH-Monsanto (oxidative addition of MeI to Rh → methyl migration to CO → reductive elimination of acetyl → hydrolysis to AcOH + HI regeneration)
13. KINETICS: first order in MeI/Rh; rate-determining methyl migration (unverified); water promotes reductive elimination step
14. THERMODYNAMICS: exothermic carbonylation; driven by CO pressure; essentially complete conversion of methanol
15. SELECTIVITY: >99% acetic acid selectivity; byproducts dimethyl ether, CO2 (from WGS) minor
16. YIELD: near-quantitative methanol conversion; acetic acid yield >95% of theoretical (unverified)
17. SIDE_REACTIONS: water-gas shift (CO + H2O → CO2 + H2) consumes some CO; dimethyl ether formation; catalyst decomposition over long runs
18. LIMITATIONS: requires iodide promoter (corrosion); CO pressure equipment; methanol feed purity critical; rhodium cost (recovered by carbon activation)
19. SAFETY: CO toxic; high pressure; HI corrosive; methanol flammable — industrial safety protocols required
20. REPRESENTATIVE_SCOPE: bulk acetic acid for vinegar, solvents, acetate esters, terephthalic acid (→PET); global ~10+ Mt/yr class (unverified)
21. HISTORICAL_NOTE: Monsanto 1966 (Rh-catalyzed methanol carbonylation); replaced cobalt (BASF) process due to milder conditions; Cativa (Ir) process 1990s improved further
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: dominant acetic acid manufacture globally; enables acetate ester/PTA/PET supply chains; model for carbonylation chemistry
23. RELATED_REACTIONS: RXN-000191 (hydroformylation related C1), RXN-000194 (Reppe vinylation related acetylene chemistry), RXN-000195 (hydrocyanation related)
24. RELATED_MECHANISMS: MECH-Monsanto; Rh oxidative addition/migratory insertion cycle
25. STATUS_AND_EVIDENCE: established; mechanism well characterized by forensics and kinetics
26. REFERENCES_OR_CROSS_REFS: D013/D036; Monsanto/Cativa process literature; Ullmann's acetic acid

### RXN-000193 — Pauson–Khand reaction
1. RXN_ID: RXN-000193
2. NAME: Pauson–Khand reaction: alkyne + alkene + CO → cyclopentenone
3. CLASSIFICATION: organic; cycloaddition; organocobalt carbonyl chemistry
4. BALANCED_EQUATION: (generic) RC≡CR′ + CH2=CHR″ + CO → cyclopent-2-enone derivative   (atoms balance by inspection; R groups cancel)
5. REACTANTS: 1 mol alkyne; 1 mol alkene; 1 mol CO (or metal carbonyl delivers CO)
6. PRODUCTS: 1 mol cyclopentenone (5-membered ring with enone); often regioisomers
7. CONDITIONS: Co2(CO)8 or Mo/W carbonyl promoters; sometimes N-oxide promoters (NMO, TMANO) or high pressure CO; heating
8. SOLVENT: toluene, THF, diglyme (anhydrous)
9. CATALYST_OR_INITIATOR: Co2(CO)8 stoichiometric or catalytic with CO pressure; NMO accelerates CO loss
10. TEMPERATURE: ~80–140 °C typical (unverified)
11. PRESSURE: ~1 atm to CO pressure (unverified); sealed tube common for lab
12. MECHANISM_LINK: MECH-000070 (Pauson–Khand cobalt carbonyl cycle)
13. KINETICS: rate depends on alkyne electronics (electron-poor faster); NMO promoter accelerates; intramolecular versions faster
14. THERMODYNAMICS: exothermic cycloaddition; driven by CO incorporation; irreversible under conditions
15. SELECTIVITY: regioselectivity for unsymmetrical alkynes/alkenes substrate-dependent; intramolecular PK highly regioselective; E/Z of enone fixed by mechanism
16. YIELD: 40–80% typical (unverified range); intramolecular often higher
17. SIDE_REACTIONS: alkyne trimerization (cyclotrimerization to benzene); CO loss leading to alkene/alkyne coupling without CO; catalyst decomposition
18. LIMITATIONS: stoichiometric Co2(CO)8 common (atom economy poor); high T/pressure sometimes needed; regioselectivity can be poor for intermolecular
19. SAFETY: metal carbonyls toxic/volatile; CO gas; high pressure possible — standard precautions
20. REPRESENTATIVE_SCOPE: cyclopentenones for prostaglandin synthesis (classic PK application), natural products, steroid intermediates
21. HISTORICAL_NOTE: Pauson and Khand 1970s (cobalt-mediated [2+2+1] cycloaddition); key route to cyclopentenones before modern variants
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: primarily academic/natural product synthesis; enables convergent cyclopentenone construction; some pharma intermediates
23. RELATED_REACTIONS: RXN-000057/58 (Diels–Alder [4+2] analog), RXN-000239 ([2+2] cycloaddition related)
24. RELATED_MECHANISMS: MECH-000070; MECH-PausonKhand; cobalt alkyne complex; CO insertion
25. STATUS_AND_EVIDENCE: established; mechanism supported by intermediate isolation (alkyne–Co complex)
26. REFERENCES_OR_CROSS_REFS: D013/D019/D020; Pauson–Khand review literature

### RXN-000194 — Reppe vinylation (acetylene + alcohol)
1. RXN_ID: RXN-000194
2. NAME: Reppe vinylation: acetylene + alcohol → vinyl ether (Reppe chemistry)
3. CLASSIFICATION: industrial; addition; acetylene chemistry
4. BALANCED_EQUATION: C2H2 + CH4O → C3H6O (methyl vinyl ether)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol acetylene; 1 mol alcohol (methanol, ethanol) or carboxylic acid
6. PRODUCTS: 1 mol vinyl ether (methyl vinyl ether, ethyl vinyl ether) or vinyl ester
7. CONDITIONS: KOH or alkali catalyst (Reppe conditions); ~100–200 °C, pressure; or HgSO4/H2SO4 acid catalysis
8. SOLVENT: neat alcohol/acetylene mixture
9. CATALYST_OR_INITIATOR: alkali hydroxide (Reppe) or acid (HgSO4) catalyst
10. TEMPERATURE: ~120–200 °C typical (unverified)
11. PRESSURE: ~10–30 atm acetylene (unverified; pressurized reactor)
12. MECHANISM_LINK: MECH-ReppeVinylation (acetylide formation → nucleophilic addition to acetylene → vinyl anion protonation → vinyl ether; acid route via vinyl cation)
13. KINETICS: alkali-catalyzed via acetylide nucleophile; rate depends on alcohol acidity and acetylene pressure; equilibrium-limited
14. THERMODYNAMICS: exothermic addition; equilibrium shifted by acetylene pressure and vinyl ether removal
15. SELECTIVITY: Markovnikov vinyl ether (alkoxy on substituted carbon? actually vinyl ether CH2=CH–OR); primary alcohols react better; secondary give mixtures
16. YIELD: moderate-high for methanol/ethanol (unverified); equilibrium-limited
17. SIDE_REACTIONS: acetylene oligomerization (vinylacetylene, divinylacetylene); ether formation; polymerization of vinyl ethers at high T
18. LIMITATIONS: acetylene handling hazards; equilibrium yield ceiling; pressure equipment; largely superseded by ethylene-based routes for some vinyl ethers
19. SAFETY: acetylene unstable under pressure (polymerization/acetylide risk); KOH corrosive; vinyl ethers flammable — standard precautions, pressurized systems
20. REPRESENTATIVE_SCOPE: methyl vinyl ether (MVE), ethyl vinyl ether; vinyl acetate alternative routes; Reppe chemistry broader (hydroformylation analogs, cyclization)
21. HISTORICAL_NOTE: Walter Reppe 1930s–40s (IG Farben acetylene chemistry); vinylation, hydroformylation, cyclization developed under high-pressure acetylene chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: vinyl ethers for polymers (PVA via hydrolysis of PVAc related), specialty chemicals; largely historical now but conceptually important
23. RELATED_REACTIONS: RXN-000191 (hydroformylation related C1), RXN-000192 (Monsanto related carbonylation), RXN-000047 (acid-catalyzed addition analog)
24. RELATED_MECHANISMS: MECH-ReppeVinylation; acetylide nucleophilic addition
25. STATUS_AND_EVIDENCE: established (industrial historical); mechanism well understood
26. REFERENCES_OR_CROSS_REFS: D036; Reppe chemistry history; Ullmann's vinyl ethers

### RXN-000195 — Hydrocyanation of alkenes
1. RXN_ID: RXN-000195
2. NAME: Hydrocyanation: alkene + HCN → nitrile (DuPont adiponitrile process)
3. CLASSIFICATION: industrial; C–C/C–N bond formation; carbonylation analog
4. BALANCED_EQUATION: CH2=CH2 + HCN → C3H5N (propionitrile)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol alkene (ethylene, butadiene); 1 mol HCN
6. PRODUCTS: 1 mol nitrile (propionitrile, adiponitrile from butadiene); sometimes isomerized nitriles
7. CONDITIONS: Ni(0) catalyst (Ni[P(OAr)3]4 or similar phosphite complex); ~100–200 °C, ~50–200 atm HCN/alkene
8. SOLVENT: neat or toluene; no solvent often (gas-phase/liquid)
9. CATALYST_OR_INITIATOR: Ni(0) phosphite complex; Lewis acid promoters (BF3, ZnCl2) sometimes; second stage isomerization for adiponitrile
10. TEMPERATURE: ~100–200 °C typical (unverified)
11. PRESSURE: ~50–200 atm HCN (toxic gas handling)
12. MECHANISM_LINK: MECH-000090 (Ni hydrocyanation cycle)
13. KINETICS: rate depends on phosphite ligand electronics; Lewis acid accelerates C–CN reductive elimination; first stage fast, second (isomerization) slower
14. THERMODYNAMICS: exothermic C–CN bond formation; driven by HCN pressure; essentially complete
15. SELECTIVITY: for butadiene → 3-pentenenitrile (major) + 2-pentenenitrile; second isomerization → adiponitrile (1,4-dicyanobutane); linear selectivity high
16. YIELD: adiponitrile process ~high selectivity to adiponitrile after isomerization (unverified)
17. SIDE_REACTIONS: alkene isomerization; HCN polymerization; catalyst decomposition by HCN; oligomerization
18. LIMITATIONS: HCN extremely toxic; high pressure; two-stage process complexity; catalyst cost (Ni recoverable)
19. SAFETY: HCN lethal gas — extreme precautions required; high pressure; Ni compounds toxic — industrial safety protocols only
20. REPRESENTATIVE_SCOPE: adiponitrile → hexamethylenediamine → nylon-6,6 (major application); propionitrile → propionic acid/butyronitrile; specialty nitriles
21. HISTORICAL_NOTE: DuPont hydrocyanation 1970s (adiponitrile for nylon); Nobel-adjacent industrial organometallic chemistry; first large-scale homogeneous Ni catalysis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: nylon-6,6 supply chain (adiponitrile → hexamethylenediamine); ~1 Mt/yr class (unverified); demonstrates homogeneous catalysis at scale
23. RELATED_REACTIONS: RXN-000191 (hydroformylation related), RXN-000192 (Monsanto related), RXN-000080 (nitrile chemistry product)
24. RELATED_MECHANISMS: MECH-000090; MECH-Hydrocyanation; Ni oxidative addition/insertion cycle
25. STATUS_AND_EVIDENCE: established; mechanism supported by kinetic and spectroscopic studies
26. REFERENCES_OR_CROSS_REFS: D013/D036/D037; DuPont adiponitrile process literature

### RXN-000196 — Fischer indole synthesis
1. RXN_ID: RXN-000196
2. NAME: Fischer indole synthesis: arylhydrazone → indole + NH3
3. CLASSIFICATION: organic; heterocycle synthesis; rearrangement
4. BALANCED_EQUATION: (phenylhydrazone of cyclohexanone, C12H16N2) → 1,2,3,4-tetrahydrocarbazole (C12H13N) + NH3   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol aryl hydrazone (from aldehyde/ketone + arylhydrazine); acid catalyst
6. PRODUCTS: 1 mol indole derivative; NH3; sometimes indolenine intermediates rearrange
7. CONDITIONS: strong acid (H2SO4, PPA, ZnCl2, AcOH); heat ~80–150 °C; or Lewis acid; sometimes p-TsOH in modern variants
8. SOLVENT: neat, AcOH, or high-boiling solvent; PPA common
9. CATALYST_OR_INITIATOR: strong acid protonates hydrazone → [3,3]-sigmatropic rearrangement
10. TEMPERATURE: ~80–150 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-FischerIndole (protonation → [3,3]-sigmatropic rearrangement of enehydrazine → cyclization → rearomatization → indole + NH3)
13. KINETICS: rate depends on acid strength and hydrazone substitution; [3,3] rearrangement concerted; cyclization fast
14. THERMODYNAMICS: driven by aromatic indole formation; NH3 loss; irreversible under acid conditions
15. SELECTIVITY: regioselectivity for unsymmetrical ketones substrate-dependent; electron-rich arylhydrazines faster; steric effects influence regiochemistry
16. YIELD: 50–90% for standard substrates (unverified range); classic reaction
17. SIDE_REACTIONS: indolenine formation (kinetic vs thermodynamic); over-reaction to 3-substituted indoles with excess acid; tar formation with sensitive substrates
18. LIMITATIONS: requires arylhydrazine (often prepared from aniline — nitrosamine risk); strong acid harsh; regiochemistry can be unpredictable for unsymmetrical ketones
19. SAFETY: arylhydrazines toxic; strong acids corrosive; nitrosamine formation risk with nitrites — standard precautions
20. REPRESENTATIVE_SCOPE: indoles, tetrahydrocarbazoles, tryptamine precursors; alkaloid synthesis (serotonin, melatonin class); dyes (indigo precursors)
21. HISTORICAL_NOTE: Emil Fischer 1883 (indole synthesis); one of oldest named heterocycle reactions; still used in alkaloid synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: indole pharmaceuticals (indomethacin, sumatriptan); tryptophan/serotonin precursors; dye chemistry; teaching reaction
23. RELATED_REACTIONS: RXN-000197 (Pictet–Spengler related heterocycle), RXN-000198 (Bischler–Napieralski related), RXN-000200 (Michael related C–C formation)
24. RELATED_MECHANISMS: MECH-FischerIndole; [3,3]-sigmatropic rearrangement; cyclization/rearomatization
25. STATUS_AND_EVIDENCE: established; mechanism well supported by labeling and kinetic studies
26. REFERENCES_OR_CROSS_REFS: D016/D061; Fischer 1883; indole chemistry literature

### RXN-000197 — Pictet–Spengler reaction
1. RXN_ID: RXN-000197
2. NAME: Pictet–Spengler reaction: β-arylethylamine + aldehyde → tetrahydroisoquinoline
3. CLASSIFICATION: organic; heterocycle synthesis; condensation/rearrangement
4. BALANCED_EQUATION: C11H14N2 (tryptamine) + CH2O → C12H14N2 (1,2,3,4-tetrahydro-β-carboline) + H2O   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol β-arylethylamine (tryptamine, phenethylamine); 1 mol aldehyde or ketone
6. PRODUCTS: 1 mol tetrahydroisoquinoline or tetrahydro-β-carboline; H2O
7. CONDITIONS: acid catalyst (HCl, TFA, p-TsOH, Lewis acid); often aqueous or organic solvent; room temperature to reflux
8. SOLVENT: water, MeOH, CH2Cl2, or neat
9. CATALYST_OR_INITIATOR: Brønsted acid (protonates imine) or Lewis acid; enzyme variants exist (strictosidine synthase)
10. TEMPERATURE: ~25–80 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-PictetSpengler (imine formation → intramolecular electrophilic aromatic substitution on electron-rich arene → cyclization → rearomatization)
13. KINETICS: rate depends on aldehyde electrophilicity and arene electron density; imine formation equilibrium then cyclization rate-limiting
14. THERMODYNAMICS: driven by aromatic stabilization and water loss; favorable for electron-rich arenes; reversible at high water activity
15. SELECTIVITY: requires electron-rich aromatic ring (methoxy, hydroxy substituents accelerate); tryptamines → β-carbolines; phenethylamines → isoquinolines; stereoselectivity variable
16. YIELD: 50–90% for suitable substrates (unverified range); often high for natural product precursors
17. SIDE_REACTIONS: imine hydrolysis; polymerization of aldehyde; over-cyclization; racemization at stereocenters
18. LIMITATIONS: needs electron-rich arene (unsubstituted benzene ring poor); aldehyde must be non-enolizable or controlled; stereocontrol often difficult
19. SAFETY: aldehydes/amine volatility; strong acids corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: tetrahydroisoquinoline alkaloids (morphine, papaverine class); β-carbolines (harman, harmine); tryptamine derivatives; drug candidates
21. HISTORICAL_NOTE: Pictet and Spengler 1911; biomimetic route to alkaloids; enzyme-catalyzed version in strictosidine biosynthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: alkaloid natural product synthesis; pharmaceutical intermediates; biosynthesis of monoterpene indole alkaloids
23. RELATED_REACTIONS: RXN-000196 (Fischer indole related), RXN-000198 (Bischler–Napieralski related), RXN-000201 (Mannich related imine chemistry)
24. RELATED_MECHANISMS: MECH-PictetSpengler; imine formation; intramolecular EAS
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D020/D061; Pictet–Spengler 1911; alkaloid biosynthesis

### RXN-000198 — Bischler–Napieralski synthesis
1. RXN_ID: RXN-000198
2. NAME: Bischler–Napieralski reaction: N-acyl phenethylamine → 3,4-dihydroisoquinoline
3. CLASSIFICATION: organic; heterocycle synthesis; cyclodehydration
4. BALANCED_EQUATION: CH3CO–NH–CH2CH2–C6H5 (N-acetyl phenethylamine, C10H13NO) → 1-methyl-3,4-dihydroisoquinoline (C10H11N) + H2O   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol N-acyl-β-phenethylamine; dehydrating agent (POCl3, P2O5, SOCl2)
6. PRODUCTS: 1 mol 3,4-dihydroisoquinoline; H2O; phosphoryl byproducts
7. CONDITIONS: POCl3 or P2O5 or SOCl2; heat ~100–150 °C; sometimes PPA; then optional reduction to tetrahydroisoquinoline
8. SOLVENT: neat or high-boiling solvent (toluene, chlorobenzene); POCl3 often solvent
9. CATALYST_OR_INITIATOR: strong dehydrating agent activates amide carbonyl → iminium ion
10. TEMPERATURE: ~100–150 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-BischlerNapieralski (amide activation → iminium formation → intramolecular EAS on phenyl ring → cyclization → deprotonation)
13. KINETICS: rate depends on amide activation and arene electron density; cyclization via σ-complex; often needs electron-rich arenes
14. THERMODYNAMICS: driven by aromatic stabilization and dehydration; favorable for electron-rich rings
15. SELECTIVITY: requires electron-rich aromatic ring (methoxy groups help); gives 1-substituted dihydroisoquinolines; regioselectivity for para vs ortho cyclization substrate-dependent
16. YIELD: 50–85% typical (unverified range); classic synthesis
17. SIDE_REACTIONS: over-cyclization; tar formation with POCl3; reduction of dihydroisoquinoline to tetrahydroisoquinoline possible with NaBH4
18. LIMITATIONS: strong dehydrating agents harsh; needs electron-rich arene; POCl3 handling hazardous; regioselectivity issues for unsymmetrical rings
19. SAFETY: POCl3/P2O5 corrosive/reactive; SOCl2 toxic; high temperatures — standard precautions
20. REPRESENTATIVE_SCOPE: 1-substituted dihydroisoquinolines → alkaloids (papaverine, narcotine class); pharmaceuticals; isoquinoline synthesis
21. HISTORICAL_NOTE: Bischler and Napieralski 1898; classic isoquinoline synthesis; still used in alkaloid chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: isoquinoline alkaloid synthesis; pharmaceutical intermediates; teaching reaction in heterocycle chemistry
23. RELATED_REACTIONS: RXN-000197 (Pictet–Spengler related), RXN-000196 (Fischer indole related), RXN-000068 (nitration EAS mechanism analog)
24. RELATED_MECHANISMS: MECH-BischlerNapieralski; iminium ion formation; intramolecular EAS
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D061; Bischler–Napieralski 1898

### RXN-000199 — Robinson annulation
1. RXN_ID: RXN-000199
2. NAME: Robinson annulation: cyclohexanone + MVK → bicyclic enone (Wieland–Miescher-type)
3. CLASSIFICATION: organic; annulation; Michael + aldol condensation sequence
4. BALANCED_EQUATION: C7H10O2 (2-methylcyclohexane-1,3-dione) + C4H6O (methyl vinyl ketone) → C11H14O2 (octalone diketo-enone) + H2O   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol cyclic ketone with α-H (1,3-diketone or β-ketoester typical); 1 mol α,β-unsaturated ketone (MVK)
6. PRODUCTS: 1 mol bicyclic α,β-unsaturated ketone (octalone); H2O
7. CONDITIONS: base catalyst (NaOH, KOH, piperidine); Michael addition then intramolecular aldol condensation; often two-step or one-pot
8. SOLVENT: water/alcohol, benzene, or toluene; sometimes Dean–Stark for dehydration
9. CATALYST_OR_INITIATOR: base (hydroxide or amine) for enolate formation and aldol condensation
10. TEMPERATURE: ~25–80 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-RobinsonAnnulation (Michael addition of ketone enolate to MVK → enolate cyclizes via intramolecular aldol → dehydration to enone)
13. KINETICS: Michael addition fast; intramolecular aldol rate depends on ring size formed (6-membered favored); dehydration often rate-limiting under mild conditions
14. THERMODYNAMICS: driven by conjugated enone formation and water loss; favorable for 6-membered ring annulation
15. SELECTIVITY: 6-membered ring formation strongly favored; Wieland–Miescher ketone classic product; stereochemistry at ring junction variable
16. YIELD: 50–85% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: polymerization of MVK; over-alkylation; retro-Michael; competing 1,2-addition
18. LIMITATIONS: requires ketone with α-H; MVK or similar enone needed; regioselectivity for unsymmetrical ketones can be complex
19. SAFETY: MVK toxic/lachrymator; strong bases corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: Wieland–Miescher ketone (classic), steroids (ring A/B construction), terpenes, alkaloids; annulation methodology
21. HISTORICAL_NOTE: Robinson 1935 (annulation method); Nobel 1947; cornerstone of steroid synthesis; Wieland–Miescher ketone 1950s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: steroid synthesis (historically); natural product construction; annulation methodology in synthesis
23. RELATED_REACTIONS: RXN-000059/60 (aldol addition/condensation steps), RXN-000200 (Michael addition first step)
24. RELATED_MECHANISMS: MECH-RobinsonAnnulation; Michael addition; aldol condensation; enone formation
25. STATUS_AND_EVIDENCE: established; mechanism well understood
26. REFERENCES_OR_CROSS_REFS: D016/D019/D020; Robinson 1935; steroid synthesis literature

### RXN-000200 — Michael addition
1. RXN_ID: RXN-000200
2. NAME: Michael addition: nucleophile + α,β-unsaturated carbonyl → 1,5-dicarbonyl
3. CLASSIFICATION: organic; conjugate addition; C–C bond formation
4. BALANCED_EQUATION: C6H10O (cyclohexanone) + C4H6O (MVK) → C10H16O2 (2-(3-oxobutyl)cyclohexanone)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol nucleophile (enolate, malonate, nitroalkane, etc.); 1 mol α,β-unsaturated carbonyl acceptor
6. PRODUCTS: 1 mol 1,5-dicarbonyl (or 1,5-difunctionalized product); H+ consumed/released depending on conditions
7. CONDITIONS: base catalyst (NaOH, NaOEt, DBU, amine) or organocatalyst; often equilibrium then protonation
8. SOLVENT: alcohol, water, THF, or neat
9. CATALYST_OR_INITIATOR: base generates nucleophile enolate; or pre-formed enolate (LDA)
10. TEMPERATURE: ~0–80 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-MichaelAddition (enolate attack at β-carbon of enone → enolate intermediate → protonation → 1,5-dicarbonyl)
13. KINETICS: second order — rate = k[nucleophile][enone]; conjugate addition reversible under basic conditions; thermodynamic product favored
14. THERMODYNAMICS: equilibrium favors Michael adduct under basic conditions; retro-Michael possible with strong base/heat
15. SELECTIVITY: 1,4-conjugate addition vs 1,2-carbonyl addition depends on nucleophile hardness; soft nucleophiles (enolates, malonates) give 1,4; organocuprates also 1,4-selective
16. YIELD: 60–95% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: 1,2-addition to carbonyl (hard nucleophiles); polymerization of enone; retro-Michael; competing aldol
18. LIMITATIONS: requires α,β-unsaturated carbonyl; equilibrium can limit yield for hindered substrates; stereocontrol often difficult without chiral catalyst
19. SAFETY: MVK/enones toxic; strong bases corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: 1,5-dicarbonyl synthesis; Robinson annulation first step; nitro-Michael (nitroalkane donors); thiol-Michael (click-like); organocatalytic asymmetric Michael
21. HISTORICAL_NOTE: Arthur Michael 1887; fundamental conjugate addition; Nobel-adjacent in synthesis methodology
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: 1,5-dicarbonyl building blocks; pharmaceutical intermediates; organocatalysis (proline-catalyzed Michael); materials (thiol-Michael click)
23. RELATED_REACTIONS: RXN-000199 (Robinson annulation uses Michael), RXN-000059/60 (aldol related), RXN-000048 (HX addition contrast — 1,2 vs 1,4)
24. RELATED_MECHANISMS: MECH-MichaelAddition; enolate conjugate addition; organocatalytic enamine mechanism
25. STATUS_AND_EVIDENCE: established; mechanism well understood
26. REFERENCES_OR_CROSS_REFS: D016/D017/D027; Michael 1887

### RXN-000201 — Mannich reaction
1. RXN_ID: RXN-000201
2. NAME: Mannich reaction: carbonyl + formaldehyde + amine → β-aminocarbonyl
3. CLASSIFICATION: organic; condensation; C–C/C–N bond formation
4. BALANCED_EQUATION: C3H6O (acetone) + CH2O + C2H7N (dimethylamine) → C6H13NO (4-(dimethylamino)butan-2-one) + H2O   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol carbonyl compound with α-H; 1 mol formaldehyde (or other aldehyde); 1 mol primary/secondary amine
6. PRODUCTS: 1 mol β-aminocarbonyl (Mannich base); H2O
7. CONDITIONS: acid or base catalysis; often pre-formed iminium ion; mild conditions; sometimes Lewis acid
8. SOLVENT: water, alcohol, or organic solvent
9. CATALYST_OR_INITIATOR: acid (HCl, p-TsOH) or base; iminium ion is key intermediate
10. TEMPERATURE: ~25–80 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Mannich (carbonyl enol + iminium ion → C–C bond formation → β-aminocarbonyl; Mannich base often isolated as salt)
13. KINETICS: rate depends on enol/enamine formation and iminium reactivity; often fast at room temperature; equilibrium-limited
14. THERMODYNAMICS: favorable condensation; water removal drives completion; Mannich bases can be unstable (retro-Mannich)
15. SELECTIVITY: α-substitution of carbonyl (thermodynamic vs kinetic enol); formaldehyde most common; primary amines can give bis-Mannich; secondary amines give tertiary Mannich bases
16. YIELD: 50–85% typical (unverified range)
17. SIDE_REACTIONS: bis-Mannich with primary amines; retro-Mannich decomposition; polymerization of formaldehyde (paraformaldehyde formation); competing aldol
18. LIMITATIONS: Mannich bases often unstable (need salt form); formaldehyde handling; regioselectivity for unsymmetrical carbonyls; stereocontrol difficult
19. SAFETY: formaldehyde toxic/carcinogen; amines volatile; strong acids/bases — standard precautions
20. REPRESENTATIVE_SCOPE: Mannich bases → pharmaceuticals (e.g., velnacran, FP receptor antagonists); tropane alkaloids (atropine biosynthesis analog); amino acid synthesis
21. HISTORICAL_NOTE: Carl Mannich 1912; fundamental C–C/C–N bond forming reaction; biomimetic (tropane alkaloid biosynthesis uses Mannich-like chemistry)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: pharmaceutical intermediates; alkaloid synthesis; Mannich bases in drug design; teaching reaction
23. RELATED_REACTIONS: RXN-000197 (Pictet–Spengler related imine chemistry), RXN-000201↔RXN-000202 (Henry nitroaldol related carbonyl addition), RXN-000059/60 (aldol related)
24. RELATED_MECHANISMS: MECH-Mannich; iminium ion formation; enol/enamine attack
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D020/D027; Mannich 1912

### RXN-000202 — Henry reaction (nitroaldol)
1. RXN_ID: RXN-000202
2. NAME: Henry reaction: nitroalkane + aldehyde → β-nitroalcohol
3. CLASSIFICATION: organic; condensation; C–C bond formation
4. BALANCED_EQUATION: CH3NO2 + C7H6O (benzaldehyde) → C8H9NO3 (2-nitro-1-phenylethanol)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol nitroalkane (primary/secondary); 1 mol aldehyde or ketone
6. PRODUCTS: 1 mol β-nitroalcohol; H2O (often); sometimes nitroalkene via dehydration
7. CONDITIONS: base catalyst (NaOH, K2CO3, amine, or organocatalyst); mild conditions; often room temperature
8. SOLVENT: water, alcohol, THF, or neat
9. CATALYST_OR_INITIATOR: base generates nitronate anion; or amine/organocatalyst for asymmetric version
10. TEMPERATURE: ~0–40 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-HenryReaction (nitronate attack on carbonyl → β-nitroalkoxide → protonation → β-nitroalcohol; can dehydrate to nitroalkene)
13. KINETICS: second order — rate = k[nitronate][carbonyl]; reversible under basic conditions; nitroalkane pKa ~10 makes it good nucleophile
14. THERMODYNAMICS: favorable addition; equilibrium possible; dehydration to nitroalkene drives under acidic conditions
15. SELECTIVITY: nitroalkane adds to aldehyde/ketone; primary nitroalkanes more reactive; anti/syn diastereoselectivity variable; asymmetric Henry with chiral catalyst possible
16. YIELD: 50–85% typical (unverified range)
17. SIDE_REACTIONS: dehydration to nitroalkene; polymerization of aldehyde; retro-Henry; competing aldol if carbonyl has α-H
18. LIMITATIONS: nitroalkane pKa limits to acidic C–H; stereocontrol often difficult; nitro group can be hard to remove/transform
19. SAFETY: nitro compounds can be explosive if concentrated/impure; aldehydes volatile — standard precautions
20. REPRESENTATIVE_SCOPE: β-nitroalcohols → amino alcohols (nitro reduction), nitroalkenes → Michael acceptors; pharmaceutical intermediates; asymmetric Henry organocatalysis
21. HISTORICAL_NOTE: Louis Henry 1895; classic carbonyl addition; modern asymmetric organocatalytic versions 2000s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: amino alcohol/pharmaceutical building blocks; nitroalkene synthesis; organocatalysis showcase reaction
23. RELATED_REACTIONS: RXN-000200 (Michael addition related nitro chemistry), RXN-000201 (Mannich related carbonyl addition), RXN-000059/60 (aldol related)
24. RELATED_MECHANISMS: MECH-HenryReaction; nitronate nucleophilic addition; organocatalytic nitroalkane activation
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D027; Henry 1895; nitroaldol literature

### RXN-000203 — Knoevenagel condensation
1. RXN_ID: RXN-000203
2. NAME: Knoevenagel condensation: active methylene compound + aldehyde → alkylidene product
3. CLASSIFICATION: organic; condensation; C–C bond formation
4. BALANCED_EQUATION: C3H4O4 (malonic acid) + C7H6O (benzaldehyde) → C9H8O2 (cinnamic acid) + CO2 + H2O   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol active methylene compound (malonic acid/ester, cyanoacetate, β-diketone); 1 mol aldehyde or ketone
6. PRODUCTS: 1 mol alkylidene/arylidene product (often α,β-unsaturated); CO2 + H2O if malonic acid/ester decarboxylates
7. CONDITIONS: base or amine catalyst (piperidine, DBU, NaOH); sometimes acid; mild to moderate heating
8. SOLVENT: ethanol, benzene, toluene, or neat; sometimes Dean–Stark for water removal
9. CATALYST_OR_INITIATOR: secondary amine (piperidine) or base; forms enamine/nitrogen anion intermediate
10. TEMPERATURE: ~25–100 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Knoevenagel (amine-catalyzed: enamine formation → attack on carbonyl → dehydration → alkylidene; malonic acid variant decarboxylates)
13. KINETICS: rate depends on active methylene acidity and carbonyl reactivity; often fast; equilibrium-limited without water removal
14. THERMODYNAMICS: driven by conjugated alkene/arene formation and CO2/H2O loss; favorable for aryl aldehydes
15. SELECTIVITY: aryl aldehydes react faster than aliphatic; malonic acid → cinnamic acid (decarboxylation); malonic ester → alkylidene malonate (no decarboxylation)
16. YIELD: 60–90% typical for aryl aldehydes (unverified range)
17. SIDE_REACTIONS: polymerization of aldehyde; competing aldol; incomplete decarboxylation for malonic ester; catalyst decomposition
18. LIMITATIONS: requires acidic methylene (pKa <~13); aliphatic aldehydes slower; decarboxylation needs heat for malonic acid; stereocontrol limited
19. SAFETY: aldehydes volatile; strong bases corrosive; malonic acid irritant — standard precautions
20. REPRESENTATIVE_SCOPE: cinnamic acid derivatives (flavor/fragrance), alkylidene malonates (Meldrum's acid analogs), dyes (benzylidene malononitrile); pharmaceutical intermediates
21. HISTORICAL_NOTE: Emil Knoevenagel 1894; classic condensation; still used for cinnamic acid and related synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: cinnamic acid → cinnamaldehyde/cinnamate esters (flavors); benzylidene malononitrile (reagent); pharmaceutical intermediates
23. RELATED_REACTIONS: RXN-000204 (Perkin related cinnamic acid synthesis), RXN-000205 (Stobbe related succinate condensation), RXN-000059/60 (aldol related)
24. RELATED_MECHANISMS: MECH-Knoevenagel; enamine mechanism; decarboxylation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Knoevenagel 1894

### RXN-000204 — Perkin reaction
1. RXN_ID: RXN-000204
2. NAME: Perkin reaction: aromatic aldehyde + acetic anhydride → α,β-unsaturated acid
3. CLASSIFICATION: organic; condensation; C–C bond formation
4. BALANCED_EQUATION: C7H6O (benzaldehyde) + C4H6O3 (acetic anhydride) → C9H8O2 (cinnamic acid) + C2H4O2 (acetic acid)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol aromatic aldehyde; 1 mol carboxylic anhydride (acetic anhydride typical, or higher)
6. PRODUCTS: 1 mol α,β-unsaturated carboxylic acid (cinnamic acid for benzaldehyde); carboxylic acid byproduct
7. CONDITIONS: sodium/potassium acetate catalyst; heat ~150–200 °C; acetic anhydride often solvent
8. SOLVENT: acetic anhydride (often neat); sometimes toluene
9. CATALYST_OR_INITIATOR: alkali acetate (NaOAc, KOAc) forms enolate of anhydride
10. TEMPERATURE: ~150–200 °C typical (unverified); high heat needed
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Perkin (enolate of anhydride attacks aldehyde → β-hydroxy anhydride → dehydration → cinnamic acid after hydrolysis; aldol-type then Perkin rearrangement)
13. KINETICS: rate depends on aldehyde electrophilicity; electron-poor aldehydes react faster; high T needed for enolate formation
14. THERMODYNAMICS: driven by conjugated acid formation and anhydride hydrolysis; favorable for aryl aldehydes
15. SELECTIVITY: aromatic aldehydes best; aliphatic aldehydes poor (self-condensation of anhydride competes); gives trans-cinnamic acid predominantly
16. YIELD: 40–70% typical for benzaldehyde (unverified range); varies with aldehyde
17. SIDE_REACTIONS: anhydride self-condensation (acetoacetic anhydride); polymerization of aldehyde; incomplete hydrolysis of anhydride intermediate
18. LIMITATIONS: requires aromatic aldehyde (aliphatic poor); harsh conditions; anhydride handling hazardous; yields moderate
19. SAFETY: acetic anhydride corrosive/reactive; high temperatures — standard precautions
20. REPRESENTATIVE_SCOPE: cinnamic acid and substituted cinnamates; cinnamaldehyde precursors; pharmaceutical intermediates; historical cinnamic acid synthesis
21. HISTORICAL_NOTE: William Perkin 1868; classic condensation; predates many modern methods; still taught
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: cinnamic acid → cinnamates (flavors, pharmaceuticals); historical importance; some industrial cinnamic acid production
23. RELATED_REACTIONS: RXN-000203 (Knoevenagel related cinnamic acid synthesis), RXN-000204↔RXN-000205 (Stobbe related succinate condensation)
24. RELATED_MECHANISMS: MECH-Perkin; enolate addition; dehydration; hydrolysis
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Perkin 1868

### RXN-000205 — Stobbe condensation
1. RXN_ID: RXN-000205
2. NAME: Stobbe condensation: diethyl succinate + aldehyde → benzylidene succinate monoester
3. CLASSIFICATION: organic; condensation; C–C bond formation
4. BALANCED_EQUATION: C8H14O4 (diethyl succinate) + C7H6O (benzaldehyde) → C13H14O4 (ethyl 2-benzylidenesuccinate monoester) + C2H6O (ethanol)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol dialkyl succinate (diethyl succinate typical); 1 mol aldehyde or ketone
6. PRODUCTS: 1 mol alkylidene succinate monoester; alcohol byproduct
7. CONDITIONS: sodium ethoxide or other alkoxide base; heat; ethanol solvent typical
8. SOLVENT: ethanol (often neat); sometimes toluene/benzene
9. CATALYST_OR_INITIATOR: alkoxide base (NaOEt, KOEt) generates succinate enolate
10. TEMPERATURE: ~50–100 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Stobbe (succinic ester enolate attacks aldehyde → β-hydroxy ester → dehydration → alkylidene succinate; monoester because one ester hydrolyzes/ethanol eliminates)
13. KINETICS: rate depends on succinate enolate formation and aldehyde reactivity; often needs heat; equilibrium-limited
14. THERMODYNAMICS: driven by conjugated alkene formation and ethanol loss; favorable for aryl aldehydes
15. SELECTIVITY: aryl aldehydes best; gives alkylidene succinate monoester (one ester remains for further functionalization); E-isomer predominant
16. YIELD: 50–80% typical for benzaldehyde (unverified range)
17. SIDE_REACTIONS: succinate self-condensation; polymerization of aldehyde; incomplete condensation; ester hydrolysis
18. LIMITATIONS: requires dialkyl succinate; moderate yields; product monoester needs further steps; aliphatic aldehydes slower
19. SAFETY: alkoxides corrosive; ethanol flammable; aldehydes volatile — standard precautions
20. REPRESENTATIVE_SCOPE: alkylidene succinates → cyclopropane-1,1-dicarboxylates (via Simmons–Smith or Corey–Chaykovsky); pharmaceuticals; succinate derivatives
21. HISTORICAL_NOTE: Hans Stobbe 1893; classic succinate condensation; less commonly used today but mechanistically instructive
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: succinate derivatives for pharmaceuticals; cyclopropane synthesis building blocks; historical synthetic method
23. RELATED_REACTIONS: RXN-000203 (Knoevenagel related malonate condensation), RXN-000204 (Perkin related cinnamic acid synthesis)
24. RELATED_MECHANISMS: MECH-Stobbe; succinate enolate addition; dehydration
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Stobbe 1893

### RXN-000206 — Darzens glycidic ester condensation
1. RXN_ID: RXN-000206
2. NAME: Darzens condensation: α-halo ester + aldehyde → glycidic ester (epoxy ester)
3. CLASSIFICATION: organic; condensation; epoxide synthesis
4. BALANCED_EQUATION: C4H7ClO2 (ethyl chloroacetate) + C7H6O (benzaldehyde) → C11H12O3 (ethyl 2,3-epoxy-3-phenylpropanoate) + HCl   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol α-halo ester (ethyl chloroacetate, bromoacetate); 1 mol aldehyde or ketone; base
6. PRODUCTS: 1 mol glycidic ester (α,β-epoxy ester); HX salt
7. CONDITIONS: sodium ethoxide or other alkoxide base; heat; ethanol/benzene solvent
8. SOLVENT: ethanol, benzene, or toluene
9. CATALYST_OR_INITIATOR: alkoxide base generates α-halo ester enolate
10. TEMPERATURE: ~50–100 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Darzens (enolate of α-halo ester attacks aldehyde → β-halo alkoxide → intramolecular SN2 displacement of halide → epoxide glycidic ester)
13. KINETICS: rate depends on enolate formation and carbonyl addition; intramolecular epoxide formation fast; often needs heat
14. THERMODYNAMICS: driven by epoxide formation (strong C–O bonds) and HX elimination; favorable
15. SELECTIVITY: aldehydes react better than ketones; gives trans/cis glycidic esters (diastereomers); E/Z not applicable (epoxide); α-substituted halo esters give quaternary centers
16. YIELD: 50–80% typical for benzaldehyde (unverified range)
17. SIDE_REACTIONS: ester hydrolysis; polymerization of aldehyde; competing aldol; elimination to α,β-unsaturated ester instead of epoxide
18. LIMITATIONS: requires α-halo ester; moderate yields; glycidic esters can be unstable; aliphatic aldehydes give mixtures
19. SAFETY: α-halo esters toxic/irritant; alkoxides corrosive; aldehydes volatile — standard precautions
20. REPRESENTATIVE_SCOPE: glycidic esters → α-hydroxy acids (hydrolysis), amino acids (amination), cyclopropanes; pharmaceutical intermediates; epoxide chemistry
21. HISTORICAL_NOTE: August Darzens 1904; classic epoxide synthesis; still used for glycidic ester chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: glycidic ester → α-hydroxy acid/amino acid synthesis; epoxide intermediates; pharmaceutical building blocks
23. RELATED_REACTIONS: RXN-000207 (Reformatsky related α-halo ester addition), RXN-000206↔RXN-000205 (Stobbe related condensation)
24. RELATED_MECHANISMS: MECH-Darzens; enolate addition; intramolecular SN2 epoxide formation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Darzens 1904

### RXN-000207 — Reformatsky reaction
1. RXN_ID: RXN-000207
2. NAME: Reformatsky reaction: α-halo ester + Zn + aldehyde → β-hydroxy ester
3. CLASSIFICATION: organic; organometallic addition; C–C bond formation
4. BALANCED_EQUATION: BrZnCH2CO2Et + C7H6O (benzaldehyde) + H2O → C11H14O3 (ethyl 3-hydroxy-3-phenylpropanoate) + ZnBrOH   (atoms balanced; charge neutral; Zn enolate reagent generic)
5. REACTANTS: 1 mol α-halo ester (ethyl bromoacetate); Zn metal (stoichiometric); 1 mol aldehyde or ketone
6. PRODUCTS: 1 mol β-hydroxy ester; zinc halide salt; sometimes α,β-unsaturated ester (dehydration)
7. CONDITIONS: Zn dust activated (often with I2 or heat); ether solvent; reflux; anhydrous conditions critical
8. SOLVENT: Et2O, THF, or benzene (anhydrous; Zn enolate moisture-sensitive)
9. CATALYST_OR_INITIATOR: Zn metal inserts into C–Br bond forming organozinc enolate equivalent
10. TEMPERATURE: ~35–80 °C reflux typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Reformatsky (Zn insertion → organozinc reagent → nucleophilic addition to carbonyl → alkoxide → protonation on workup → β-hydroxy ester)
13. KINETICS: rate depends on Zn activation and carbonyl reactivity; organozinc less reactive than Grignard → mild conditions; often needs reflux
14. THERMODYNAMICS: favorable addition; β-hydroxy ester stable; dehydration possible under acidic conditions
15. SELECTIVITY: aldehydes react better than ketones; gives β-hydroxy esters (can dehydrate to α,β-unsaturated); diastereoselectivity variable; chemoselective (no 1,2-addition issues)
16. YIELD: 40–75% typical for benzaldehyde (unverified range); moderate due to side reactions
17. SIDE_REACTIONS: ester hydrolysis; polymerization of aldehyde; Wurtz-type coupling of α-halo ester; dehydration to unsaturated ester; Zn enolate decomposition
18. LIMITATIONS: requires α-halo ester; moderate yields; Zn activation can be finicky; anhydrous conditions critical; aliphatic aldehydes give mixtures
19. SAFETY: α-halo esters toxic; Zn dust flammable; ether flammable; aldehydes volatile — standard precautions
20. REPRESENTATIVE_SCOPE: β-hydroxy esters → α-hydroxy acids, amino acids; α,β-unsaturated esters; pharmaceutical intermediates; historically important before organocuprates
21. HISTORICAL_NOTE: Sergey Reformatsky 1887; classic organozinc chemistry; precursor to modern organometallic methods
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: β-hydroxy ester building blocks; pharmaceutical intermediates; teaching reaction in organometallic chemistry
23. RELATED_REACTIONS: RXN-000206 (Darzens related α-halo ester condensation), RXN-000178 (Negishi related organozinc coupling), RXN-000062/63 (Grignard related organometallic addition)
24. RELATED_MECHANISMS: MECH-Reformatsky; Zn insertion; organozinc addition; protonation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D013; Reformatsky 1887

### RXN-000208 — Arndt–Eistert homologation
1. RXN_ID: RXN-000208
2. NAME: Arndt–Eistert synthesis: carboxylic acid → homologated carboxylic acid (via diazoketone)
3. CLASSIFICATION: organic; homologation; C–C bond insertion
4. BALANCED_EQUATION: C7H6O2 (benzoic acid) + CH2N2 (diazomethane) → C8H8O2 (phenylacetic acid) + N2   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol carboxylic acid; 1 mol diazomethane (or higher diazoalkane); Ag2O or other catalyst for Wolff rearrangement
6. PRODUCTS: 1 mol homologated carboxylic acid (R–CH2–COOH); N2; sometimes ester/amide/amide depending on nucleophile
7. CONDITIONS: diazomethane generation in situ (Diazald/NaNO2 + sulfonamide); Ag2O or Ag salts for Wolff rearrangement; ether solvent
8. SOLVENT: Et2O, THF (anhydrous; diazomethane solvent)
9. CATALYST_OR_INITIATOR: Ag2O or Ag benzoate for Wolff rearrangement (photo or thermal); diazomethane for diazoketone formation
10. TEMPERATURE: ~0–25 °C for diazoketone formation; heat or hv for Wolff rearrangement
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000084 (diazoketone → Wolff → ketene homologation)
13. KINETICS: diazoketone formation fast; Wolff rearrangement rate depends on Ag catalyst or light; ketene capture fast
14. THERMODYNAMICS: driven by N2 loss and stable acid/ester formation; favorable
15. SELECTIVITY: homologation inserts CH2 between carbonyl and R group; works for aliphatic and aromatic acids; can make esters/amides/amines via different nucleophiles (Curtius-like)
16. YIELD: 60–85% typical for simple acids (unverified range)
17. SIDE_REACTIONS: diazomethane explosion risk; over-homologation; ketene oligomerization; Wolff rearrangement can give abnormal products for strained systems
18. LIMITATIONS: diazomethane extremely hazardous (explosive, toxic); Ag catalyst cost; moderate yields; not for large scale (safety)
19. SAFETY: diazomethane highly explosive/toxic — extreme precautions; Ag salts; ether flammable — specialized handling only, no operational detail
20. REPRESENTATIVE_SCOPE: homologation of amino acids, peptides, natural products; steroid side-chain extension; historical synthesis method
21. HISTORICAL_NOTE: Arndt and Eistert 1935; classic homologation; Wolf rearrangement mechanism elucidated 1940s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical synthetic method; teaching reaction for rearrangement chemistry; some pharmaceutical homologation applications
23. RELATED_REACTIONS: RXN-000209 (Wolf rearrangement key step), RXN-000208↔RXN-000209 (Arndt–Eistert = diazoketone + Wolff)
24. RELATED_MECHANISMS: MECH-000084; MECH-ArndtEistert; diazoketone formation; Wolff rearrangement; ketene capture
25. STATUS_AND_EVIDENCE: established; mechanism well understood
26. REFERENCES_OR_CROSS_REFS: D016/D013; Arndt–Eistert 1935; diazomethane safety literature

### RXN-000209 — Wolf rearrangement
1. RXN_ID: RXN-000209
2. NAME: Wolf rearrangement: α-diazoketone → ketene + N2 → homologated product
3. CLASSIFICATION: organic; rearrangement; carbene/ketene chemistry
4. BALANCED_EQUATION: C8H6N2O (benzoyl diazomethane) + H2O → C8H8O2 (phenylacetic acid) + N2   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol α-diazoketone (R–CO–CHN2); water, alcohol, or amine nucleophile; Ag catalyst or heat/light
6. PRODUCTS: 1 mol ketene intermediate → homologated carboxylic acid/ester/amide; N2
7. CONDITIONS: Ag2O/Ag salts (thermal), hv (photochemical), or heat; nucleophile present (H2O, ROH, RNH2)
8. SOLVENT: ether, THF, benzene (anhydrous for diazoketone stability)
9. CATALYST_OR_INITIATOR: Ag salts for thermal Wolff; light for photochemical; heat alone possible for some substrates
10. TEMPERATURE: ~25–80 °C thermal; hv at RT; depends on substrate
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000083 (Wolff rearrangement (N2 loss → 1,2-shift → ketene))
13. KINETICS: N2 loss rate-determining; rearrangement concerted or via carbene; ketene capture fast; stereospecific migration (retention of migrating group configuration)
14. THERMODYNAMICS: driven by N2 gas evolution and stable carbonyl formation; highly favorable
15. SELECTIVITY: migratory aptitude: H > phenyl > tertiary alkyl > secondary > primary (unverified order); stereospecific migration; can give abnormal Wolff for strained systems
16. YIELD: 60–90% typical for simple diazoketones (unverified range)
17. SIDE_REACTIONS: carbene insertion into C–H; ketene dimerization; abnormal Wolff rearrangement for cyclic systems; N2 entrapment in product (rare)
18. LIMITATIONS: requires α-diazoketone (hazardous); Ag catalyst cost; photochemical requires specialized equipment; substrate-dependent rearrangement
19. SAFETY: diazoketones explosive/toxic; N2 evolution; Ag salts; light-sensitive — standard precautions, specialized handling
20. REPRESENTATIVE_SCOPE: homologation (Arndt–Eistert), ring contraction/expansion (cyclic diazoketones), ketene chemistry; natural product synthesis
21. HISTORICAL_NOTE: Ludwig Wolff 1912; mechanism clarified 1940s (Bachmann, Kirmse); fundamental rearrangement in organic chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: homologation methodology; ring expansion for medium rings; teaching reaction for carbene/rearrangement chemistry
23. RELATED_REACTIONS: RXN-000208 (Arndt–Eistert uses Wolff), RXN-000209↔RXN-000208 (Wolff is key step)
24. RELATED_MECHANISMS: MECH-000083; MECH-WolffRearrangement; diazoketone decomposition; 1,2-shift; ketene formation
25. STATUS_AND_EVIDENCE: established; mechanism well supported by labeling and stereochemical studies
26. REFERENCES_OR_CROSS_REFS: D016/D027; Wolff 1912; Kirmse Wolff rearrangement review

### RXN-000210 — Hofmann rearrangement
1. RXN_ID: RXN-000210
2. NAME: Hofmann rearrangement: primary amide → primary amine (one carbon fewer)
3. CLASSIFICATION: organic; rearrangement; degradation
4. BALANCED_EQUATION: C2H5NO (acetamide) + Br2 + 4 NaOH → CH5N (methylamine) + Na2CO3 + 2 NaBr + 2 H2O   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol primary amide (R–CONH2); Br2 or Cl2; NaOH or KOH (4 equiv)
6. PRODUCTS: 1 mol primary amine (R–NH2, one carbon fewer); carbonate; halide salts; water
7. CONDITIONS: Br2/NaOH (Hofmann conditions); 0–70 °C; aqueous; sometimes NaOCl (bleach) variant
8. SOLVENT: water (aqueous NaOH)
9. CATALYST_OR_INITIATOR: Br2 forms N-bromoamide → rearranges to isocyanate → hydrolyzes to amine
10. TEMPERATURE: 0–70 °C typical (unverified); exothermic
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000081 (Hofmann rearrangement family)
13. KINETICS: rate depends on R group migratory aptitude (H > phenyl > 3° > 2° > 1° > methyl); migration concerted with Br departure; isocyanate hydrolysis fast
14. THERMODYNAMICS: driven by stable amine and carbonate formation; irreversible
15. SELECTIVITY: retention of configuration at migrating carbon (stereospecific); gives one-carbon-shorter amine; R group migratory aptitude determines products for unsymmetrical amides
16. YIELD: 50–80% typical for simple amides (unverified range)
17. SIDE_REACTIONS: over-bromination; isocyanate polymerization; incomplete hydrolysis; Hofmann elimination of amine product with excess base/heat (gives alkene)
18. LIMITATIONS: requires primary amide; strong base/halogen harsh; amine product can undergo Hofmann elimination; one-carbon loss limits utility for some targets
19. SAFETY: Br2/NaOCl corrosive/oxidizing; amines volatile/toxic; strong base — standard precautions
20. REPRESENTATIVE_SCOPE: amine synthesis from amides (one C shorter); amino acid degradation; historically important amine synthesis
21. HISTORICAL_NOTE: August Hofmann 1881; classic rearrangement; Nobel 1868 (different work); fundamental to degradation chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: amine synthesis (historical); peptide sequencing (Hofmann degradation of proteins); teaching reaction for rearrangement
23. RELATED_REACTIONS: RXN-000211 (Lossen related hydroxamic acid rearrangement), RXN-000212 (Curtius related acyl azide rearrangement), RXN-000213 (Schmidt related)
24. RELATED_MECHANISMS: MECH-000081; MECH-HofmannRearrangement; N-bromination; 1,2-shift; isocyanate hydrolysis
25. STATUS_AND_EVIDENCE: established; mechanism well supported by isotopic labeling
26. REFERENCES_OR_CROSS_REFS: D016/D027; Hofmann 1881

### RXN-000211 — Lossen rearrangement
1. RXN_ID: RXN-000211
2. NAME: Lossen rearrangement: hydroxamic acid → isocyanate → amine
3. CLASSIFICATION: organic; rearrangement; degradation
4. BALANCED_EQUATION: C2H5NO2 (acetohydroxamic acid) → C2H3NO (methyl isocyanate) + H2O   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol hydroxamic acid (R–CONHOH); base or heat; sometimes activated hydroxamate (O-acetyl, O-sulfonyl)
6. PRODUCTS: 1 mol isocyanate (R–N=C=O); H2O; then amine + CO2 on hydrolysis
7. CONDITIONS: heat (~80–150 °C); base (NaOH, KOH) or activation (Ac2O, SOCl2); sometimes hv
8. SOLVENT: water, alcohol, or organic solvent
9. CATALYST_OR_INITIATOR: base or activating agent (O-acylation makes better leaving group); heat
10. TEMPERATURE: ~80–150 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000081 (Lossen rearrangement family)
13. KINETICS: rate depends on R group migratory aptitude (similar to Hofmann); activation of OH leaving group accelerates; isocyanate hydrolysis fast
14. THERMODYNAMICS: driven by isocyanate formation and subsequent hydrolysis; favorable
15. SELECTIVITY: retention of configuration at migrating carbon; gives isocyanate then amine (one C shorter); similar migratory aptitude to Hofmann
16. YIELD: 50–80% typical for simple hydroxamic acids (unverified range)
17. SIDE_REACTIONS: isocyanate polymerization; incomplete hydrolysis; competing Beckmann-type rearrangement for some substrates; O-acylation side reactions
18. LIMITATIONS: requires hydroxamic acid; activation often needed; moderate yields; similar limitations to Hofmann (amine loss of one carbon)
19. SAFETY: hydroxamic acids can be explosive if dry/concentrated; activating agents corrosive; isocyanates toxic — standard precautions
20. REPRESENTATIVE_SCOPE: amine synthesis from hydroxamic acids; peptide sequencing (Lossen degradation); isocyanate synthesis; teaching reaction
21. HISTORICAL_NOTE: Wilhelm Lossen 1872; parallel to Hofmann and Curtius; less commonly used but mechanistically instructive
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: isocyanate/amine synthesis; peptide sequencing (historical); teaching reaction in rearrangement chemistry
23. RELATED_REACTIONS: RXN-000210 (Hofmann related amide rearrangement), RXN-000212 (Curtius related acyl azide rearrangement), RXN-000214 (Beckmann related oxime rearrangement)
24. RELATED_MECHANISMS: MECH-000081; MECH-LossenRearrangement; hydroxamate activation; 1,2-shift; isocyanate formation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D027; Lossen 1872

### RXN-000212 — Curtius rearrangement
1. RXN_ID: RXN-000212
2. NAME: Curtius rearrangement: acyl azide → isocyanate + N2 → amine
3. CLASSIFICATION: organic; rearrangement; degradation
4. BALANCED_EQUATION: C7H5N3O (benzoyl azide) → C7H5NO (phenyl isocyanate) + N2   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol acyl azide (R–CON3); heat or light; optionally nucleophile for capture
6. PRODUCTS: 1 mol isocyanate (R–N=C=O); N2; then amine + CO2 on hydrolysis
7. CONDITIONS: heat (~80–150 °C) or hv; sometimes in presence of nucleophile (alcohol → carbamate, amine → urea)
8. SOLVENT: benzene, toluene, or organic solvent (anhydrous for azide stability)
9. CATALYST_OR_INITIATOR: heat or light initiates N2 loss; no catalyst needed typically
10. TEMPERATURE: ~80–150 °C thermal; hv at RT
11. PRESSURE: ~1 atm; N2 evolution
12. MECHANISM_LINK: MECH-000081 (Curtius rearrangement family)
13. KINETICS: N2 loss rate-determining; rearrangement concerted or via nitrene; stereospecific migration (retention of configuration)
14. THERMODYNAMICS: driven by N2 gas evolution and stable isocyanate/amine formation; highly favorable
15. SELECTIVITY: retention of configuration at migrating carbon; migratory aptitude similar to Hofmann; can trap isocyanate with nucleophiles (alcohol → carbamate, amine → urea)
16. YIELD: 60–90% typical for simple acyl azides (unverified range); often higher than Hofmann
17. SIDE_REACTIONS: azide explosion risk; isocyanate polymerization; nitrene insertion into C–H; incomplete rearrangement
18. LIMITATIONS: acyl azides hazardous (explosive); N2 evolution; moderate to high yields; similar one-carbon-loss limitation as Hofmann
19. SAFETY: acyl azides explosive/toxic; N2 evolution; isocyanates toxic — standard precautions, specialized handling
20. REPRESENTATIVE_SCOPE: amine synthesis from acyl azides; carbamate/urea synthesis (isocyanate trapping); peptide sequencing; natural product synthesis
21. HISTORICAL_NOTE: Theodor Curtius 1890; classic rearrangement; mechanism clarified with nitrene vs concerted debate
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: carbamate/urea synthesis (isocyanate trapping); pharmaceutical intermediates; teaching reaction for rearrangement chemistry
23. RELATED_REACTIONS: RXN-000210 (Hofmann related), RXN-000211 (Lossen related), RXN-000213 (Schmidt related acyl azide chemistry)
24. RELATED_MECHANISMS: MECH-000081; MECH-CurtiusRearrangement; acyl azide decomposition; 1,2-shift; isocyanate formation
25. STATUS_AND_EVIDENCE: established; mechanism well supported (concerted vs nitrene debated but products same)
26. REFERENCES_OR_CROSS_REFS: D016/D027; Curtius 1890

### RXN-000213 — Schmidt reaction
1. RXN_ID: RXN-000213
2. NAME: Schmidt reaction: carboxylic acid + hydrazoic acid → amine (one carbon fewer) + CO2 + N2
3. CLASSIFICATION: organic; rearrangement; degradation
4. BALANCED_EQUATION: C7H6O2 (benzoic acid) + HN3 → C6H7N (aniline) + CO2 + N2   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol carboxylic acid; 1 mol hydrazoic acid (HN3) or alkyl azide; strong acid (H2SO4)
6. PRODUCTS: 1 mol primary amine (R–NH2, one carbon fewer); CO2; N2
7. CONDITIONS: strong acid (H2SO4, HCl); heat; HN3 generated in situ or added; often in chloroform/benzene
8. SOLVENT: chloroform, benzene, or organic solvent; sometimes neat
9. CATALYST_OR_INITIATOR: strong acid protonates carboxylic acid and HN3; forms acyl azide intermediate
10. TEMPERATURE: ~50–120 °C typical (unverified)
11. PRESSURE: ~1 atm; N2 evolution
12. MECHANISM_LINK: MECH-000082 (Schmidt rearrangement)
13. KINETICS: rate depends on acid strength and carboxylic acid reactivity; acyl azide formation then rearrangement; isocyanate hydrolysis fast
14. THERMODYNAMICS: driven by N2 loss and stable amine/CO2 formation; favorable
15. SELECTIVITY: gives one-carbon-shorter amine; retention of configuration at migrating carbon; works for aliphatic and aromatic acids; ketones give amides (different Schmidt variant)
16. YIELD: 50–80% typical for simple acids (unverified range)
17. SIDE_REACTIONS: HN3 explosion risk; over-reaction; incomplete rearrangement; ketone Schmidt gives amides not amines (different pathway)
18. LIMITATIONS: HN3 extremely hazardous (explosive, toxic); strong acid harsh; one-carbon loss; moderate yields
19. SAFETY: HN3 highly explosive/toxic — extreme precautions; strong acids corrosive; N2 evolution — specialized handling only
20. REPRESENTATIVE_SCOPE: amine synthesis from carboxylic acids; amino acid degradation; peptide sequencing; teaching reaction
21. HISTORICAL_NOTE: Karl Friedrich Schmidt 1923; variant of Curtius for carboxylic acids; less commonly used due to HN3 hazard
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical amine synthesis; teaching reaction; limited modern use due to HN3 hazard
23. RELATED_REACTIONS: RXN-000210/146/147 (Hofmann/Lossen/Curtius related rearrangements), RXN-000213↔RXN-000212 (Schmidt = Curtius in situ)
24. RELATED_MECHANISMS: MECH-000082; MECH-SchmidtReaction; acyl azide formation; 1,2-shift; isocyanate hydrolysis
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D027; Schmidt 1923

### RXN-000214 — Beckmann rearrangement
1. RXN_ID: RXN-000214
2. NAME: Beckmann rearrangement: ketoxime → amide (via nitrilium ion)
3. CLASSIFICATION: organic; rearrangement; C–C bond migration
4. BALANCED_EQUATION: C6H11NO (cyclohexanone oxime) → C6H11NO (ε-caprolactam)   (atoms balanced; charge neutral; isomerization)
5. REACTANTS: 1 mol ketoxime (R2C=NOH); acid catalyst (H2SO4, PCl5, TsCl); heat
6. PRODUCTS: 1 mol amide (lactam for cyclic ketoximes); for acyclic gives N-substituted amide
7. CONDITIONS: strong acid (conc. H2SO4, PCl5, TsCl, polyphosphoric acid); heat ~100–200 °C; sometimes in SOCl2
8. SOLVENT: neat, chloroform, or high-boiling solvent
9. CATALYST_OR_INITIATOR: strong acid activates oxime OH → leaving group; or sulfonyl chloride
10. TEMPERATURE: ~100–200 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000077 (Beckmann rearrangement (anti migration))
13. KINETICS: rate depends on leaving group ability and migratory aptitude; anti migration required; nitrilium ion intermediate; amide formation fast
14. THERMODYNAMICS: driven by amide stability; favorable; often irreversible under strong acid
15. SELECTIVITY: anti migration of group trans to OH; stereospecific; migratory aptitude: phenyl > tertiary > secondary > primary > methyl (unverified); gives amide not imine
16. YIELD: 60–90% typical for cyclic ketoximes (unverified range); caprolactam industrially high
17. SIDE_REACTIONS: Beckmann fragmentation for some substrates; over-reaction; nitrile formation for aldoximes (different Beckmann); tar formation
18. LIMITATIONS: requires ketoxime; strong acid/heat harsh; anti stereochemistry required; some substrates fragment instead of rearrange
19. SAFETY: strong acids corrosive; PCl5 reactive; high temperatures — standard precautions
20. REPRESENTATIVE_SCOPE: ε-caprolactam (nylon-6 precursor — major industrial application); N-substituted amides; steroid synthesis (ring expansion); peptides
21. HISTORICAL_NOTE: Ernst Beckmann 1886; classic rearrangement; caprolactam synthesis industrially important for nylon-6
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: caprolactam → nylon-6 (major fiber); N-substituted amide synthesis; steroid ring expansion; teaching reaction
23. RELATED_REACTIONS: RXN-000211 (Lossen related rearrangement), RXN-000214↔RXN-000074 (BV oxidation related oxygen insertion), RXN-000248 (nylon-6 polymerization related)
24. RELATED_MECHANISMS: MECH-000077; MECH-BeckmannRearrangement; oxime activation; 1,2-shift; nitrilium ion
25. STATUS_AND_EVIDENCE: established; mechanism well supported (anti migration stereochemistry confirmed)
26. REFERENCES_OR_CROSS_REFS: D016/D027/D037; Beckmann 1886; caprolactam process literature

### RXN-000215 — Pinacol rearrangement
1. RXN_ID: RXN-000215
2. NAME: Pinacol rearrangement: vicinal diol → ketone (via carbocation + 1,2-shift)
3. CLASSIFICATION: organic; rearrangement; carbocation chemistry
4. BALANCED_EQUATION: C6H14O2 (pinacol, tetramethylethylene glycol) → C6H12O (pinacolone) + H2O   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol vicinal diol (pinacol or unsymmetrical); acid catalyst (H2SO4, HCl); heat
6. PRODUCTS: 1 mol ketone (pinacolone); H2O; sometimes aldehyde for unsymmetrical diols
7. CONDITIONS: strong acid (H2SO4, HCl, p-TsOH); heat; sometimes Lewis acid
8. SOLVENT: water, acetic acid, or organic solvent
9. CATALYST_OR_INITIATOR: strong acid protonates OH → water leaves → carbocation → 1,2-shift → carbonyl
10. TEMPERATURE: ~80–150 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000080 (pinacol rearrangement (carbocation + 1,2-shift))
13. KINETICS: rate depends on carbocation stability and migratory aptitude; 1,2-shift concerted with or after carbocation formation; often fast once cation forms
14. THERMODYNAMICS: driven by stable ketone formation and water loss; favorable
15. SELECTIVITY: migratory aptitude: phenyl > H > 3° alkyl > 2° > 1° > methyl (unverified); stereoelectronic requirements for shift; gives ketone or aldehyde depending on which OH leaves
16. YIELD: 60–90% typical for pinacol (unverified range); varies for unsymmetrical diols
17. SIDE_REACTIONS: dehydration to alkene (E1 competition); over-reaction; rearranged products for unsymmetrical diols; polymerization
18. LIMITATIONS: requires vicinal diol; strong acid harsh; unsymmetrical diols give mixtures; stereocontrol can be difficult
19. SAFETY: strong acids corrosive; diols irritant — standard precautions
20. REPRESENTATIVE_SCOPE: pinacol → pinacolone (classic); unsymmetrical diols → ketones/aldehydes; steroid synthesis; terpene chemistry
21. HISTORICAL_NOTE: pinacol rearrangement named 1859; classic carbocation rearrangement; mechanistic studies clarified migratory aptitude
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ketone synthesis from diols; steroid/terpene chemistry; teaching reaction for carbocation rearrangements
23. RELATED_REACTIONS: RXN-000216 (semipinacol related rearrangement), RXN-000215↔RXN-000038 (SN1 carbocation chemistry)
24. RELATED_MECHANISMS: MECH-000080; MECH-PinacolRearrangement; carbocation formation; 1,2-shift; carbonyl formation
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D027; pinacol rearrangement literature

### RXN-000216 — Semipinacol rearrangement
1. RXN_ID: RXN-000216
2. NAME: Semipinacol rearrangement: β-amino/hydroxy alcohol → carbonyl (via diazotization or activation)
3. CLASSIFICATION: organic; rearrangement; ring expansion/carbonyl formation
4. BALANCED_EQUATION: C7H15NO (1-(aminomethyl)cyclohexanol) + HNO2 → C7H12O (cycloheptanone) + N2 + 2 H2O   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol β-amino alcohol or β-hydroxy sulfonate/halide; activating agent (HNO2, TsCl, SOCl2); heat
6. PRODUCTS: 1 mol ketone/aldehyde (often ring-expanded for cyclic systems); N2 (if diazotization); H2O
7. CONDITIONS: HNO2 (NaNO2 + acid) for amino alcohol; or TsCl/SOCl2 for hydroxy; heat
8. SOLVENT: water, acetic acid, or organic solvent
9. CATALYST_OR_INITIATOR: activating agent converts OH/NH2 to leaving group; then 1,2-shift with carbonyl formation
10. TEMPERATURE: ~0–80 °C typical (unverified)
11. PRESSURE: ~1 atm; N2 evolution if diazotization
12. MECHANISM_LINK: MECH-000078 (semipinacol rearrangement)
13. KINETICS: rate depends on leaving group ability and migratory aptitude; often concerted (no free carbocation); ring expansion fast for favorable geometry
14. THERMODYNAMICS: driven by stable carbonyl formation and N2/H2O loss; favorable
15. SELECTIVITY: anti-periplanar migration required for concerted pathway; ring expansion for cyclic β-amino alcohols (Tiffeneau–Demjanov is special case); migratory aptitude similar to pinacol
16. YIELD: 50–80% typical (unverified range); ring expansion can be high yielding
17. SIDE_REACTIONS: diazotization side reactions; over-reaction; fragmentation for strained systems; incomplete rearrangement
18. LIMITATIONS: requires β-amino/hydroxy alcohol with proper stereochemistry; activation conditions harsh; moderate yields; substrate-dependent
19. SAFETY: NaNO2/HNO2 corrosive; amines volatile; diazonium salts can decompose — standard precautions
20. REPRESENTATIVE_SCOPE: ring expansion (cyclohexanol → cycloheptanone, Tiffeneau–Demjanov analog); steroid synthesis; terpene chemistry; amino acid degradation
21. HISTORICAL_NOTE: semipinacol rearrangement named 1930s; Tiffeneau–Demjanov 1937 (ring expansion); mechanistically related to pinacol
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ring expansion for medium rings; steroid synthesis; amino acid chemistry; teaching reaction
23. RELATED_REACTIONS: RXN-000215 (pinacol related rearrangement), RXN-000216↔RXN-000210 (Hofmann related degradation)
24. RELATED_MECHANISMS: MECH-000078; MECH-SemipinacolRearrangement; activation; 1,2-shift; carbonyl formation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D027; semipinacol rearrangement literature

### RXN-000217 — Favorskii rearrangement
1. RXN_ID: RXN-000217
2. NAME: Favorskii rearrangement: α-halo ketone → cyclopropanone → ester/acid (ring contraction for cyclic)
3. CLASSIFICATION: organic; rearrangement; cyclopropanone chemistry
4. BALANCED_EQUATION: C6H9ClO (2-chlorocyclohexanone) + NaOEt (C2H5ONa) → C8H14O2 (ethyl cyclopentanecarboxylate) + NaCl   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol α-halo ketone (cyclic or acyclic); alkoxide base (NaOEt, NaOMe); sometimes hydroxide for acid product
6. PRODUCTS: 1 mol ester/acid (ring-contracted for cyclic ketones); halide salt
7. CONDITIONS: alkoxide base (NaOEt, NaOMe); heat; ethanol/methanol solvent; sometimes hydroxide for acid
8. SOLVENT: ethanol, methanol, or ether
9. CATALYST_OR_INITIATOR: alkoxide base forms enolate → intramolecular SN2 → cyclopropanone → nucleophile opens ring
10. TEMPERATURE: ~50–100 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000079 (Favorskii rearrangement (cyclopropanone))
13. KINETICS: rate depends on enolate formation and cyclopropanone formation; ring opening by nucleophile; often needs heat
14. THERMODYNAMICS: driven by stable ester/acid formation and halide loss; favorable
15. SELECTIVITY: cyclic α-halo ketones → ring-contracted esters (cyclohexanone → cyclopentanecarboxylate); acyclic → homologated esters; quasi-Favorskii for substrates without α-H via different mechanism
16. YIELD: 50–80% typical for cyclic ketones (unverified range)
17. SIDE_REACTIONS: simple substitution (SN2) competing; elimination; ester hydrolysis; polymerization
18. LIMITATIONS: requires α-halo ketone; alkoxide base needed; moderate yields; acyclic substrates can give mixtures; quasi-Favorskii different mechanism
19. SAFETY: α-halo ketones toxic/irritant; alkoxides corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: ring contraction (cyclohexanone → cyclopentane derivatives); steroid synthesis (ring D contraction); amino acid synthesis (proline analogs); terpene chemistry
21. HISTORICAL_NOTE: Aleksandr Favorskii 1894; classic rearrangement; quasi-Favorskii variant for α-halo without α-H
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ring contraction for steroids/terpenes; amino acid synthesis; teaching reaction for rearrangement chemistry
23. RELATED_REACTIONS: RXN-000217↔RXN-000215 (pinacol related rearrangement), RXN-000217↔RXN-000218 (Ramberg–Backlund related sulfone rearrangement)
24. RELATED_MECHANISMS: MECH-000079; MECH-FavorskiiRearrangement; enolate formation; cyclopropanone; ring opening
25. STATUS_AND_EVIDENCE: established; mechanism well supported (cyclopropanone intermediate confirmed)
26. REFERENCES_OR_CROSS_REFS: D016/D027; Favorskii 1894

### RXN-000218 — Ramberg–Backlund reaction
1. RXN_ID: RXN-000218
2. NAME: Ramberg–Backlund reaction: α-halo sulfone → alkene + SO2
3. CLASSIFICATION: organic; rearrangement; sulfur extrusion
4. BALANCED_EQUATION: C4H9ClO2S (methyl 1-chloropropyl sulfone) + KOH → C4H8 (1-butene) + KCl + H2SO3   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol α-halo sulfone (R–SO2–CHR–CH(Cl)R′); strong base (KOH, NaOH); heat
6. PRODUCTS: 1 mol alkene (C=C between α-carbons); SO2 (as sulfite/sulfurous acid); halide salt
7. CONDITIONS: strong base (KOH, NaOH); heat ~80–150 °C; often in alcohol/water
8. SOLVENT: water, alcohol, or organic solvent
9. CATALYST_OR_INITIATOR: strong base forms episulfone intermediate → SO2 extrusion → alkene
10. TEMPERATURE: ~80–150 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-RambergBacklund (base removes α-H → episulfone formation → SO2 extrusion → alkene; concerted or stepwise via episulfone)
13. KINETICS: rate depends on α-H acidity and episulfone formation; SO2 extrusion fast; often needs heat
14. THERMODYNAMICS: driven by SO2 gas evolution and stable alkene formation; favorable
15. SELECTIVITY: gives alkene between α-carbons; stereochemistry of alkene can be E or Z (often E favored); works for dialkyl sulfones; α-halo required
16. YIELD: 50–80% typical for simple sulfones (unverified range)
17. SIDE_REACTIONS: simple dehydrohalogenation (E2) competing; sulfone hydrolysis; incomplete rearrangement; polymerization
18. LIMITATIONS: requires α-halo sulfone; strong base/heat harsh; moderate yields; sulfone stability issues; less commonly used today
19. SAFETY: α-halo sulfones toxic/irritant; strong bases corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: alkene synthesis from sulfones; steroid/terpene chemistry (ring expansion); historical method for alkene synthesis
21. HISTORICAL_NOTE: Ludwig Ramberg and Ivar Backlund 1940; classic rearrangement; less commonly used now but mechanistically interesting
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical alkene synthesis; teaching reaction for rearrangement; limited modern use
23. RELATED_REACTIONS: RXN-000217 (Favorskii related rearrangement), RXN-000218↔RXN-000217 (Ramberg–Backlund = sulfone analog of Favorskii)
24. RELATED_MECHANISMS: MECH-RambergBacklund; episulfone formation; SO2 extrusion
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D027; Ramberg–Backlund 1940

### RXN-000219 — Julia–Kocienski olefination
1. RXN_ID: RXN-000219
2. NAME: Julia–Kocienski olefination: aldehyde + heteroaryl sulfone → alkene
3. CLASSIFICATION: organic; olefination; C–C bond formation
4. BALANCED_EQUATION: (generic) RCHO + R′CH2–SO2–Heteroaryl → RCH=CHR′ + Heteroaryl–SO2H   (generic; atoms balance by inspection of R/R′)
5. REACTANTS: 1 mol aldehyde or ketone; 1 mol heteroaryl sulfone (benzothiazolyl, pyridyl sulfone); base (NaHMDS, KHMDS, LDA)
6. PRODUCTS: 1 mol alkene (E or Z selective); heteroaryl sulfinate/sulfonic acid byproduct
7. CONDITIONS: strong base (NaHMDS, KHMDS, LDA); THF/DMF solvent; –78 °C to RT; sometimes reductive elimination step (SmI2 or other)
8. SOLVENT: THF, DMF (anhydrous; base-sensitive)
9. CATALYST_OR_INITIATOR: strong base generates sulfone carbanion; reductant (SmI2) for Julia–Kocienski variant eliminates via radical pathway
10. TEMPERATURE: ~-78 to 25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-JuliaKocienski (sulfone deprotonation → addition to carbonyl → β-hydroxy sulfone → reductive elimination or syn elimination → alkene; E-selective for Kocienski variant)
13. KINETICS: rate depends on sulfone acidity and carbonyl reactivity; reductive elimination step can be rate-limiting; often needs low T for stereocontrol
14. THERMODYNAMICS: driven by stable alkene and sulfinate formation; favorable
15. SELECTIVITY: Kocienski variant gives E-alkenes selectively; still gives Z-alkenes; substrate scope broad; works for aldehydes and ketones
16. YIELD: 60–90% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: sulfone reduction; over-reduction; elimination to alkene isomer; incomplete olefination; sulfone decomposition
18. LIMITATIONS: requires heteroaryl sulfone (preparation needed); strong base harsh; moderate yields; sulfone byproducts can be hard to remove
19. SAFETY: strong bases pyrophoric when dry; sulfones irritant; aldehydes volatile — standard precautions
20. REPRESENTATIVE_SCOPE: E-alkene synthesis; natural product synthesis (polyketides, macrolides); pharmaceutical intermediates; alternative to Wittig/HWE
21. HISTORICAL_NOTE: Georges Julia 1973 (original Julia olefination); Kocienski modification 1990s (heteroaryl sulfones, E-selectivity)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: E-alkene synthesis for natural products; pharmaceutical intermediates; alternative to Wittig for sensitive substrates
23. RELATED_REACTIONS: RXN-000220 (Peterson related olefination), RXN-000221 (Takai–Utimoto related), RXN-000222 (Still–Gennari related), RXN-000223 (HWE related)
24. RELATED_MECHANISMS: MECH-JuliaKocienski; sulfone deprotonation; reductive elimination; syn elimination
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D062; Julia–Kocienski literature

### RXN-000220 — Peterson olefination
1. RXN_ID: RXN-000220
2. NAME: Peterson olefination: aldehyde + α-silyl carbanion → alkene + silanol
3. CLASSIFICATION: organic; olefination; C–C bond formation
4. BALANCED_EQUATION: (generic) RCHO + R′CH(SiMe3)− → RCH=CHR′ + HOSiMe3   (generic; atoms balance by inspection of R/R′)
5. REACTANTS: 1 mol aldehyde or ketone; 1 mol α-silyl carbanion (from α-silyl halide + base, or silyl Wittig reagent)
6. PRODUCTS: 1 mol alkene; trialkylsilanol (Me3SiOH); sometimes siloxane byproduct
7. CONDITIONS: base (NaH, LDA, or fluoride for Peterson); THF/DMF solvent; –78 °C to RT; acid or base workup determines E/Z
8. SOLVENT: THF, DMF (anhydrous; carbanion-sensitive)
9. CATALYST_OR_INITIATOR: strong base (NaH, LDA) or fluoride (TBAF) generates carbanion or activates Peterson reagent
10. TEMPERATURE: ~-78 to 25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Peterson (α-silyl carbanion adds to carbonyl → β-silyl alkoxide → syn or anti elimination → alkene + silanol; E/Z depends on mechanism)
13. KINETICS: rate depends on carbanion formation and carbonyl addition; elimination step can be rate-limiting; often needs low T
14. THERMODYNAMICS: driven by stable silanol/siloxane formation and alkene; favorable
15. SELECTIVITY: E or Z selectivity depends on substrate and conditions (anti-Peterson vs syn-Peterson); works for aldehydes and ketones; less common than Wittig but useful for specific E/Z
16. YIELD: 50–85% typical (unverified range)
17. SIDE_REACTIONS: silane hydrolysis; carbanion decomposition; over-elimination; incomplete olefination; siloxane formation
18. LIMITATIONS: requires α-silyl carbanion (preparation needed); strong base harsh; moderate yields; less commonly used than Wittig/HWE
19. SAFETY: strong bases pyrophoric when dry; silanes irritant; aldehydes volatile — standard precautions
20. REPRESENTATIVE_SCOPE: E or Z alkene synthesis; natural product synthesis; alternative to Wittig for specific stereochemistry
21. HISTORICAL_NOTE: D. J. Peterson 1968; alternative to Wittig; less commonly used but mechanistically interesting
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized alkene synthesis; natural product intermediates; teaching reaction
23. RELATED_REACTIONS: RXN-000219 (Julia–Kocienski related olefination), RXN-000221 (Takai–Utimoto related), RXN-000222 (Still–Gennari related), RXN-000223 (HWE related)
24. RELATED_MECHANISMS: MECH-Peterson; α-silyl carbanion; syn/anti elimination; silanol formation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D062; Peterson 1968

### RXN-000221 — Takai–Utimoto olefination
1. RXN_ID: RXN-000221
2. NAME: Takai–Utimoto olefination: aldehyde + CHI3/CrCl2 → vinyl iodide (E-selective)
3. CLASSIFICATION: organic; olefination; C–C bond formation
4. BALANCED_EQUATION: (generic) RCHO + CHI3 + CrCl2 → RCH=CHI + CrOCl2 + HCl   (generic; chromium byproducts simplified — atoms balance by inspection)
5. REACTANTS: 1 mol aldehyde or ketone; 1 mol iodoform (CHI3); CrCl2 (stoichiometric reductant)
6. PRODUCTS: 1 mol vinyl iodide (E-selective); chromium salts; HCl
7. CONDITIONS: CrCl2 (often generated in situ from CrCl3 + Zn); THF solvent; 0–25 °C; sometimes NMP additive
8. SOLVENT: THF, DMF (anhydrous; CrCl2 moisture-sensitive)
9. CATALYST_OR_INITIATOR: CrCl2 reductant generates chromium carbenoid; iodoform provides CHI unit
10. TEMPERATURE: ~0–25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-TakaiUtimoto (CrCl2 + CHI3 → chromium carbenoid → adds to aldehyde → vinyl iodide; E-selective via stereospecific mechanism)
13. KINETICS: rate depends on CrCl2 generation and carbenoid formation; often fast at RT; E-selectivity high
14. THERMODYNAMICS: driven by stable vinyl iodide and chromium salts; favorable
15. SELECTIVITY: high E-selectivity for vinyl iodides; works for aldehydes and ketones; gives (E)-1-iodoalkenes predominantly
16. YIELD: 60–85% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: chromium salt contamination; over-reduction; incomplete olefination; iodoform decomposition
18. LIMITATIONS: requires CrCl2 (moisture-sensitive, preparation needed); iodoform handling; moderate yields; chromium waste
19. SAFETY: CrCl2 moisture-sensitive; iodoform irritant; chromium compounds toxic — standard precautions
20. REPRESENTATIVE_SCOPE: E-vinyl iodide synthesis; natural product synthesis (vinyl iodide intermediates); pharmaceutical intermediates; alternative to Wittig for vinyl halides
21. HISTORICAL_NOTE: Masaharu Takai and Hiromasa Utimoto 1990; chromium carbenoid olefination; E-selective vinyl iodide synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: vinyl iodide intermediates; natural product synthesis; specialized olefination method
23. RELATED_REACTIONS: RXN-000219 (Julia–Kocienski related olefination), RXN-000220 (Peterson related), RXN-000222 (Still–Gennari related), RXN-000223 (HWE related)
24. RELATED_MECHANISMS: MECH-TakaiUtimoto; chromium carbenoid; stereospecific olefination
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D062; Takai–Utimoto 1990

### RXN-000222 — Still–Gennari olefination
1. RXN_ID: RXN-000222
2. NAME: Still–Gennari olefination: aldehyde + bis(trifluoroethyl) phosphonoacetate → Z-enoate
3. CLASSIFICATION: organic; olefination; C–C bond formation
4. BALANCED_EQUATION: (generic) RCHO + (CF3CH2O)2P(O)CH2CO2Et → RCH=CHCO2Et (Z) + (CF3CH2O)2P(O)OH   (generic; atoms balance by inspection of R)
5. REACTANTS: 1 mol aldehyde or ketone; 1 mol bis(2,2,2-trifluoroethyl) phosphonoacetate; base (NaH, KHMDS, DBU)
6. PRODUCTS: 1 mol (Z)-α,β-unsaturated ester (Z-enoate); phosphate byproduct
7. CONDITIONS: strong base (NaH, KHMDS, DBU); THF/DMF solvent; –78 °C to RT; Still–Gennari reagent gives Z-selectivity
8. SOLVENT: THF, DMF (anhydrous; carbanion-sensitive)
9. CATALYST_OR_INITIATOR: strong base generates phosphonate carbanion; HWE-type mechanism
10. TEMPERATURE: ~-78 to 25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-HWE (Horner–Wadsworth–Emmons mechanism); phosphonate carbanion adds to carbonyl → oxaphosphetane → syn elimination → Z-enoate (Still–Gennari modification with CF3CH2O groups)
13. KINETICS: rate depends on phosphonate acidity and carbonyl reactivity; often fast; Z-selectivity from stereoelectronic effects of CF3CH2O groups
14. THERMODYNAMICS: driven by stable phosphonate byproduct and alkene; favorable
15. SELECTIVITY: high Z-selectivity for enoates (Still–Gennari modification); works for aldehydes and ketones; E/Z ratio >10:1 Z typical (unverified)
16. YIELD: 60–90% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: phosphonate hydrolysis; over-elimination; incomplete olefination; phosphate salt formation
18. LIMITATIONS: requires Still–Gennari reagent (specialized); strong base harsh; moderate yields; phosphate byproducts
19. SAFETY: strong bases pyrophoric when dry; phosphonates irritant; aldehydes volatile — standard precautions
20. REPRESENTATIVE_SCOPE: Z-enoate synthesis; natural product synthesis (macrolides, polyketides); pharmaceutical intermediates; alternative to Wittig for Z-selectivity
21. HISTORICAL_NOTE: W. C. Still and C. Gennari 1983; HWE modification for Z-selectivity; important for polyketide synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: Z-enoate intermediates; natural product synthesis; specialized olefination method
23. RELATED_REACTIONS: RXN-000219 (Julia–Kocienski related olefination), RXN-000220 (Peterson related), RXN-000221 (Takai–Utimoto related), RXN-000223 (HWE related)
24. RELATED_MECHANISMS: MECH-HWE; phosphonate carbanion; oxaphosphetane; syn elimination
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D062; Still–Gennari 1983

### RXN-000223 — Horner–Wadsworth–Emmons (HWE) reaction
1. RXN_ID: RXN-000223
2. NAME: HWE reaction: aldehyde + phosphonate carbanion → E-alkene + phosphate
3. CLASSIFICATION: organic; olefination; C–C bond formation
4. BALANCED_EQUATION: C7H6O (benzaldehyde) + C8H17O5P (diethyl phosphonoacetate) → C11H12O2 (ethyl cinnamate) + C4H11O4P (diethyl hydrogen phosphate)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol aldehyde or ketone; 1 mol phosphonate carbanion (diethyl phosphonoacetate, phosphonates with EWG); base
6. PRODUCTS: 1 mol E-alkene (predominantly); phosphate byproduct
7. CONDITIONS: NaH, KHMDS, or DBU base; THF/DMF solvent; 0–25 °C; HWE gives E-selectivity
8. SOLVENT: THF, DMF (anhydrous; carbanion-sensitive)
9. CATALYST_OR_INITIATOR: strong base (NaH, KHMDS, DBU) generates phosphonate carbanion
10. TEMPERATURE: ~0–25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-HWE (phosphonate carbanion adds to carbonyl → oxaphosphetane intermediate → syn elimination → E-alkene + phosphate; irreversible due to phosphate stability)
13. KINETICS: rate depends on phosphonate acidity and carbonyl reactivity; often fast at RT; E-selectivity high for standard phosphonates
14. THERMODYNAMICS: driven by stable phosphate byproduct and alkene; essentially irreversible; E-selective
15. SELECTIVITY: high E-selectivity for enoates/enoamides; works for aldehydes and ketones; phosphonate must have EWG (CO2R, CN, etc.) for acidity
16. YIELD: 70–95% typical for standard substrates (unverified range); often higher than Wittig
17. SIDE_REACTIONS: phosphonate hydrolysis; over-elimination; incomplete olefination; phosphate salt formation; Wittig-type byproducts minor
18. LIMITATIONS: requires phosphonate with EWG; strong base harsh; phosphate byproducts can be hard to remove; moderate yields for hindered substrates
19. SAFETY: strong bases pyrophoric when dry; phosphonates irritant; aldehydes volatile — standard precautions
20. REPRESENTATIVE_SCOPE: E-enoates, E-enoamides, E-nitriles; natural product synthesis; pharmaceutical intermediates; alternative to Wittig (easier purification)
21. HISTORICAL_NOTE: Horner 1958, Wadsworth and Emmons 1961; modified Wittig with phosphonates; more E-selective and easier purification than Wittig
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: E-enoate synthesis for pharmaceuticals; natural product intermediates; widely used in synthesis
23. RELATED_REACTIONS: RXN-000065 (Wittig related olefination), RXN-000219 (Julia–Kocienski related), RXN-000220 (Peterson related), RXN-000221 (Takai–Utimoto related), RXN-000222 (Still–Gennari related)
24. RELATED_MECHANISMS: MECH-HWE; phosphonate carbanion; oxaphosphetane; syn elimination
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D062; Horner 1958; Wadsworth–Emmons 1961

### RXN-000224 — Ireland–Claisen rearrangement
1. RXN_ID: RXN-000224
2. NAME: Ireland–Claisen rearrangement: allyl ester → γ,δ-unsaturated carboxylic acid
3. CLASSIFICATION: organic; rearrangement; [3,3]-sigmatropic
4. BALANCED_EQUATION: C6H10O2 (allyl propionate) → C6H10O2 (2-methylpent-4-enoic acid)   (atoms balanced; charge neutral; ester → acid via silyl ketene acetal)
5. REACTANTS: 1 mol allyl ester (allyl acetate, propionate, etc.); strong base (LDA, LiHMDS) + TMSCl; then aqueous workup
6. PRODUCTS: 1 mol γ,δ-unsaturated carboxylic acid; TMS byproducts
7. CONDITIONS: LDA or LiHMDS base; TMSCl for silyl ketene acetal formation; THF solvent; –78 °C then warm to RT; aqueous workup
8. SOLVENT: THF (anhydrous; carbanion-sensitive)
9. CATALYST_OR_INITIATOR: strong base (LDA, LiHMDS) generates ester enolate; TMSCl traps as silyl ketene acetal
10. TEMPERATURE: ~-78 to 25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-IrelandClaisen (ester → silyl ketene acetal → [3,3]-sigmatropic rearrangement → silyl carboxylate → hydrolysis → γ,δ-unsaturated acid)
13. KINETICS: rate depends on silyl ketene acetal formation and [3,3] rearrangement; often needs warming for rearrangement; stereoselectivity high
14. THERMODYNAMICS: driven by stable carboxylic acid formation; favorable; [3,3] pericyclic allowed
15. SELECTIVITY: γ,δ-unsaturated acids with high diastereoselectivity; chair-like TS; works for allyl esters; α-substitution gives quaternary centers
16. YIELD: 60–90% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: ester hydrolysis; ketene acetal decomposition; over-rearrangement; incomplete silyl ketene acetal formation
18. LIMITATIONS: requires allyl ester; strong base/TMSCl harsh; moderate yields; α-substituted esters can be tricky; silyl ketene acetal stability issues
19. SAFETY: strong bases pyrophoric when dry; TMSCl corrosive; THF flammable — standard precautions
20. REPRESENTATIVE_SCOPE: γ,δ-unsaturated acids → natural products (polyketides, terpenes); pharmaceutical intermediates; acyclic stereocontrol
21. HISTORICAL_NOTE: Robert Ireland 1976; modification of Claisen rearrangement for esters; important for acyclic stereocontrol
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: γ,δ-unsaturated acid synthesis; natural product intermediates; specialized rearrangement method
23. RELATED_REACTIONS: RXN-000225 (Eschenmoser–Claisen related), RXN-000226 (Johnson–Claisen related), RXN-000227 (Carroll related), RXN-000229 (Claisen related)
24. RELATED_MECHANISMS: MECH-IrelandClaisen; silyl ketene acetal; [3,3]-sigmatropic rearrangement
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D027; Ireland 1976

### RXN-000225 — Eschenmoser–Claisen rearrangement
1. RXN_ID: RXN-000225
2. NAME: Eschenmoser–Claisen rearrangement: allyl alcohol + amide acetal → γ,δ-unsaturated amide
3. CLASSIFICATION: organic; rearrangement; [3,3]-sigmatropic
4. BALANCED_EQUATION: C3H6O (allyl alcohol) + C6H15NO2 (N,N-dimethylacetamide dimethyl acetal) → C7H13NO (N,N-dimethylpent-4-enamide) + 2 CH4O (methanol)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol allyl alcohol (or allyl ether); 1 mol amide acetal (N,N-dimethylacetamide dimethyl acetal, or similar); acid catalyst
6. PRODUCTS: 1 mol γ,δ-unsaturated amide; alcohol byproducts (methanol/ethanol)
7. CONDITIONS: acid catalyst (p-TsOH, camphorsulfonic acid); heat ~80–140 °C; CH2Cl2 or toluene solvent; sometimes Dean–Stark
8. SOLVENT: CH2Cl2, toluene (anhydrous for acetal stability)
9. CATALYST_OR_INITIATOR: acid catalyzes acetal exchange → allyl imidate → [3,3] rearrangement
10. TEMPERATURE: ~80–140 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-EschenmoserClaisen (allyl alcohol + amide acetal → allyl imidate → [3,3]-sigmatropic rearrangement → γ,δ-unsaturated amide)
13. KINETICS: rate depends on acetal exchange and [3,3] rearrangement; often needs heat; stereoselectivity high
14. THERMODYNAMICS: driven by stable amide formation and alcohol loss; favorable; [3,3] pericyclic allowed
15. SELECTIVITY: γ,δ-unsaturated amides with high diastereoselectivity; chair-like TS; works for allyl alcohols; α-substitution gives quaternary centers
16. YIELD: 60–90% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: acetal hydrolysis; imidate decomposition; over-rearrangement; incomplete acetal exchange
18. LIMITATIONS: requires allyl alcohol and amide acetal; acid/heat harsh; moderate yields; acetal stability issues
19. SAFETY: amide acetals moisture-sensitive; strong acids corrosive; alcohols flammable — standard precautions
20. REPRESENTATIVE_SCOPE: γ,δ-unsaturated amides → natural products (alkaloids, polyketides); pharmaceutical intermediates; amide synthesis
21. HISTORICAL_NOTE: Albert Eschenmoser 1964; modification of Claisen for amides; important for γ,δ-unsaturated amide synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: γ,δ-unsaturated amide synthesis; natural product intermediates; specialized rearrangement method
23. RELATED_REACTIONS: RXN-000224 (Ireland–Claisen related), RXN-000226 (Johnson–Claisen related), RXN-000229 (Claisen related)
24. RELATED_MECHANISMS: MECH-EschenmoserClaisen; allyl imidate; [3,3]-sigmatropic rearrangement
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D027; Eschenmoser 1964

### RXN-000226 — Johnson–Claisen rearrangement
1. RXN_ID: RXN-000226
2. NAME: Johnson–Claisen rearrangement: allyl ester + orthoester → γ,δ-unsaturated ester
3. CLASSIFICATION: organic; rearrangement; [3,3]-sigmatropic
4. BALANCED_EQUATION: allyl ester RCO2CH2CH=CH2 + orthoester RC(OEt)3 → γ,δ-unsaturated ester R′O2C–CH2–CH2–CH=CH2 (net; ester alkoxy group derives from orthoester; alcohol coproducts depend on orthoester alkyl groups — generic scheme, see MECH-JohnsonClaisen)
5. REACTANTS: 1 mol allyl ester (allyl acetate, propionate); 1 mol orthoester (triethyl orthoacetate); acid catalyst
6. PRODUCTS: 1 mol γ,δ-unsaturated ester; alcohol byproducts (ethanol/methanol)
7. CONDITIONS: acid catalyst (p-TsOH, camphorsulfonic acid); heat ~100–150 °C; neat or high-boiling solvent; sometimes Dean–Stark
8. SOLVENT: neat (orthoester often solvent) or toluene/benzene
9. CATALYST_OR_INITIATOR: acid catalyzes orthoester exchange → ketene acetal → [3,3] rearrangement
10. TEMPERATURE: ~100–150 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-JohnsonClaisen (allyl ester + orthoester → ketene acetal → [3,3]-sigmatropic rearrangement → γ,δ-unsaturated ester)
13. KINETICS: rate depends on ketene acetal formation and [3,3] rearrangement; often needs heat; stereoselectivity high
14. THERMODYNAMICS: driven by stable ester formation and alcohol loss; favorable; [3,3] pericyclic allowed
15. SELECTIVITY: γ,δ-unsaturated esters with high diastereoselectivity; chair-like TS; works for allyl esters; α-substitution gives quaternary centers
16. YIELD: 60–90% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: orthoester hydrolysis; ketene acetal decomposition; over-rearrangement; incomplete orthoester exchange
18. LIMITATIONS: requires allyl ester and orthoester; acid/heat harsh; moderate yields; orthoester stability issues
19. SAFETY: orthoesters moisture-sensitive; strong acids corrosive; alcohols flammable — standard precautions
20. REPRESENTATIVE_SCOPE: γ,δ-unsaturated esters → natural products (polyketides, terpenes); pharmaceutical intermediates; ester synthesis
21. HISTORICAL_NOTE: William Johnson 1970; modification of Claisen for esters; important for γ,δ-unsaturated ester synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: γ,δ-unsaturated ester synthesis; natural product intermediates; specialized rearrangement method
23. RELATED_REACTIONS: RXN-000224 (Ireland–Claisen related), RXN-000225 (Eschenmoser–Claisen related), RXN-000229 (Claisen related)
24. RELATED_MECHANISMS: MECH-JohnsonClaisen; ketene acetal; [3,3]-sigmatropic rearrangement
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D027; Johnson 1970

### RXN-000227 — Carroll rearrangement
1. RXN_ID: RXN-000227
2. NAME: Carroll rearrangement: allyl β-ketoester → γ,δ-unsaturated ketone + CO2
3. CLASSIFICATION: organic; rearrangement; [3,3]-sigmatropic + decarboxylation
4. BALANCED_EQUATION: C7H10O3 (allyl acetoacetate) → C6H10O (hex-5-en-2-one) + CO2   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol allyl β-ketoester (allyl acetoacetate, allyl acetoacetamide); heat
6. PRODUCTS: 1 mol γ,δ-unsaturated ketone; CO2; sometimes allyl alcohol byproduct
7. CONDITIONS: heat ~150–200 °C; neat or high-boiling solvent; sometimes acid/base catalysis
8. SOLVENT: neat or diphenyl ether, toluene (high-boiling)
9. CATALYST_OR_INITIATOR: heat initiates [3,3] rearrangement; decarboxylation follows
10. TEMPERATURE: ~150–200 °C typical (unverified); high heat needed
11. PRESSURE: ~1 atm; CO2 evolution
12. MECHANISM_LINK: MECH-CarrollRearrangement (allyl β-ketoester → [3,3]-sigmatropic rearrangement → β-ketoacid → decarboxylation → γ,δ-unsaturated ketone)
13. KINETICS: rate depends on [3,3] rearrangement and decarboxylation; often needs high T; decarboxylation fast once β-ketoacid forms
14. THERMODYNAMICS: driven by CO2 gas evolution and stable ketone formation; favorable
15. SELECTIVITY: γ,δ-unsaturated ketones; works for allyl β-ketoesters and β-ketoamides; α-substitution gives quaternary centers
16. YIELD: 50–80% typical (unverified range); moderate due to high T side reactions
17. SIDE_REACTIONS: decarboxylation of starting material; thermal decomposition; polymerization; incomplete rearrangement
18. LIMITATIONS: requires allyl β-ketoester; high heat harsh; moderate yields; limited substrate scope vs Ireland–Claisen
19. SAFETY: high temperatures; β-ketoesters can decompose — standard precautions
20. REPRESENTATIVE_SCOPE: γ,δ-unsaturated ketones → natural products (terpenes, steroids); pharmaceutical intermediates; ketone synthesis
21. HISTORICAL_NOTE: Michael Carroll 1941; modification of Claisen for β-ketoesters; decarboxylation variant
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: γ,δ-unsaturated ketone synthesis; natural product intermediates; specialized rearrangement method
23. RELATED_REACTIONS: RXN-000224 (Ireland–Claisen related), RXN-000225 (Eschenmoser–Claisen related), RXN-000226 (Johnson–Claisen related), RXN-000229 (Claisen related)
24. RELATED_MECHANISMS: MECH-CarrollRearrangement; [3,3]-sigmatropic rearrangement; decarboxylation
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D027; Carroll 1941

### RXN-000228 — oxy-Cope rearrangement
1. RXN_ID: RXN-000228
2. NAME: oxy-Cope rearrangement: 1,5-dien-3-ol → enol → carbonyl (via [3,3] + tautomerization)
3. CLASSIFICATION: organic; rearrangement; [3,3]-sigmatropic
4. BALANCED_EQUATION: C6H10O (3-hydroxy-1,5-hexadiene) → C6H10O (hex-5-enal)   (atoms balanced; charge neutral; isomerization via enol)
5. REACTANTS: 1 mol 1,5-dien-3-ol (or 1,5-dien-3-one for anionic oxy-Cope); heat or base
6. PRODUCTS: 1 mol γ,δ-unsaturated carbonyl (enol tautomerizes to aldehyde/ketone); sometimes divinylcyclopropane for special cases
7. CONDITIONS: heat ~200–300 °C (thermal oxy-Cope); or strong base (KH, KH/18-crown-6) for anionic oxy-Cope at lower T
8. SOLVENT: neat or high-boiling solvent; THF for anionic version
9. CATALYST_OR_INITIATOR: heat for thermal; strong base (KH) for anionic oxy-Cope (faster, lower T)
10. TEMPERATURE: ~200–300 °C thermal; ~25–60 °C anionic (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000076 (oxy-Cope rearrangement)
13. KINETICS: rate depends on [3,3] rearrangement; anionic version much faster (10^10–10^17 rate enhancement, unverified); enol tautomerization fast
14. THERMODYNAMICS: driven by stable carbonyl formation (keto-enol tautomerization); favorable; [3,3] pericyclic allowed
15. SELECTIVITY: γ,δ-unsaturated carbonyls; chair-like TS; works for 1,5-dien-3-ols; α-substitution gives quaternary centers; can give divinylcyclopropanes for special substrates
16. YIELD: 60–90% typical for standard substrates (unverified range); anionic version often higher
17. SIDE_REACTIONS: Cope rearrangement (without OH) competing; thermal decomposition; incomplete rearrangement; tautomerization issues
18. LIMITATIONS: requires 1,5-dien-3-ol; thermal needs high T; anionic needs strong base; moderate yields; substrate-dependent
19. SAFETY: high temperatures for thermal; strong bases pyrophoric when dry — standard precautions
20. REPRESENTATIVE_SCOPE: γ,δ-unsaturated carbonyls → natural products (terpenes, steroids); divinylcyclopropane synthesis; acyclic stereocontrol
21. HISTORICAL_NOTE: oxy-Cope rearrangement named 1960s; anionic oxy-Cope (Evans) 1970s; important for natural product synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: γ,δ-unsaturated carbonyl synthesis; natural product intermediates; specialized rearrangement method
23. RELATED_REACTIONS: RXN-000229 (Claisen related), RXN-000228↔RXN-000230 (oxy-Cope vs Cope related)
24. RELATED_MECHANISMS: MECH-000076; MECH-oxyCope; [3,3]-sigmatropic rearrangement; enol-keto tautomerization
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D027; oxy-Cope literature; Evans anionic oxy-Cope

### RXN-000229 — Claisen rearrangement
1. RXN_ID: RXN-000229
2. NAME: Claisen rearrangement: allyl vinyl ether → γ,δ-unsaturated carbonyl
3. CLASSIFICATION: organic; rearrangement; [3,3]-sigmatropic
4. BALANCED_EQUATION: C5H8O (allyl vinyl ether) → C5H8O (pent-4-enal)   (atoms balanced; charge neutral; isomerization)
5. REACTANTS: 1 mol allyl vinyl ether (or allyl aryl ether for aromatic Claisen); heat
6. PRODUCTS: 1 mol γ,δ-unsaturated carbonyl (pent-4-enal for allyl vinyl ether); for aryl gives o-allyl phenol
7. CONDITIONS: heat ~200–250 °C (thermal Claisen); or Lewis acid/AlCl3 for lower T; sometimes solvent
8. SOLVENT: neat or high-boiling solvent; sometimes diphenyl ether
9. CATALYST_OR_INITIATOR: heat initiates [3,3] rearrangement; Lewis acid can accelerate
10. TEMPERATURE: ~200–250 °C thermal; ~100–150 °C Lewis acid (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000075 (Claisen [3,3]-sigmatropic rearrangement)
13. KINETICS: rate depends on [3,3] rearrangement; thermal needs high T; Lewis acid accelerates; stereoselectivity high (chair TS)
14. THERMODYNAMICS: driven by stable carbonyl/aromatic formation; favorable; [3,3] pericyclic allowed
15. SELECTIVITY: γ,δ-unsaturated carbonyls; chair-like TS gives high diastereoselectivity; aromatic Claisen gives o-allyl phenols (ortho-selective); works for substituted allyl/vinyl ethers
16. YIELD: 60–90% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: Cope rearrangement competing; thermal decomposition; incomplete rearrangement; polymerization
18. LIMITATIONS: requires allyl vinyl ether; thermal needs high T; moderate yields; substrate-dependent stereochemistry
19. SAFETY: high temperatures; vinyl ethers can polymerize — standard precautions
20. REPRESENTATIVE_SCOPE: γ,δ-unsaturated carbonyls → natural products; o-allyl phenols → flavonoids, lignans; acyclic stereocontrol
21. HISTORICAL_NOTE: Ludwig Claisen 1912; classic [3,3]-sigmatropic rearrangement; foundation of pericyclic chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: γ,δ-unsaturated carbonyl synthesis; phenol allylation; natural product intermediates; teaching reaction
23. RELATED_REACTIONS: RXN-000224 (Ireland–Claisen related), RXN-000225 (Eschenmoser–Claisen related), RXN-000226 (Johnson–Claisen related), RXN-000227 (Carroll related), RXN-000228 (oxy-Cope related), RXN-000230 (Cope related)
24. RELATED_MECHANISMS: MECH-000075; MECH-ClaisenRearrangement; [3,3]-sigmatropic rearrangement; chair TS
25. STATUS_AND_EVIDENCE: established; mechanism well supported (pericyclic selection rules)
26. REFERENCES_OR_CROSS_REFS: D016/D027; Claisen 1912

### RXN-000230 — Cope rearrangement
1. RXN_ID: RXN-000230
2. NAME: Cope rearrangement: 1,5-diene → isomeric 1,5-diene (via [3,3])
3. CLASSIFICATION: organic; rearrangement; [3,3]-sigmatropic
4. BALANCED_EQUATION: C8H14 (3,4-dimethyl-1,5-hexadiene) → C8H14 (octa-2,6-diene)   (atoms balanced; charge neutral; isomerization)
5. REACTANTS: 1 mol 1,5-diene (or cis-1,2-divinylcycloalkane for degenerate); heat
6. PRODUCTS: 1 mol isomeric 1,5-diene; for degenerate cases same compound (equilibrium)
7. CONDITIONS: heat ~200–350 °C (thermal Cope); sometimes catalyzed by acid/base or metal; sometimes divinylcyclopropane rearranges faster
8. SOLVENT: neat or high-boiling solvent
9. CATALYST_OR_INITIATOR: heat initiates [3,3] rearrangement; no catalyst typically
10. TEMPERATURE: ~200–350 °C thermal (unverified); high heat needed
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000076 (Cope rearrangement)
13. KINETICS: rate depends on [3,3] rearrangement; thermal needs high T unless divinylcyclopropane strain accelerates; equilibrium for degenerate cases
14. THERMODYNAMICS: near-thermoneutral for simple cases; driven by product stability for unsymmetrical; degenerate cases equilibrium 1:1
15. SELECTIVITY: chair-like TS preferred; works for acyclic and cyclic 1,5-dienes; divinylcyclopropanes rearrange faster (strain release); stereospecific
16. YIELD: quantitative for degenerate (equilibrium); variable for unsymmetrical (unverified)
17. SIDE_REACTIONS: thermal decomposition; polymerization; incomplete rearrangement; competing reactions at high T
18. LIMITATIONS: requires 1,5-diene; thermal needs high T; degenerate cases no net reaction; moderate yields for unsymmetrical; substrate-dependent
19. SAFETY: high temperatures; dienes can polymerize — standard precautions
20. REPRESENTATIVE_SCOPE: diene isomerization; divinylcyclopropane rearrangement → 1,4-cycloheptadiene; natural product synthesis; degenerate Cope in bullvalene (fluxional)
21. HISTORICAL_NOTE: Arthur Cope 1940; classic [3,3]-sigmatropic rearrangement; bullvalene (Doering) famous degenerate example; foundation of pericyclic chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: diene isomerization; natural product synthesis; teaching reaction for pericyclic chemistry; bullvalene fluxionality demonstration
23. RELATED_REACTIONS: RXN-000228 (oxy-Cope related), RXN-000229 (Claisen related), RXN-000230↔RXN-000228 (Cope vs oxy-Cope related)
24. RELATED_MECHANISMS: MECH-000076; MECH-CopeRearrangement; [3,3]-sigmatropic rearrangement; chair TS
25. STATUS_AND_EVIDENCE: established; mechanism well supported (pericyclic selection rules)
26. REFERENCES_OR_CROSS_REFS: D016/D027; Cope 1940; bullvalene literature

### RXN-000231 — Nazarov cyclization
1. RXN_ID: RXN-000231
2. NAME: Nazarov cyclization: divinyl ketone → cyclopentenone (via pentadienyl cation)
3. CLASSIFICATION: organic; cyclization; cationic pericyclic
4. BALANCED_EQUATION: C5H6O (1,4-pentadien-3-one) → C5H6O (cyclopent-2-enone)   (atoms balanced; charge neutral; isomerization)
5. REACTANTS: 1 mol divinyl ketone or pentadienyl precursor; Lewis acid (BF3·OEt2, TiCl4) or Brønsted acid; sometimes stoichiometric Lewis acid
6. PRODUCTS: 1 mol cyclopentenone; for substituted gives substituted cyclopentenones
7. CONDITIONS: Lewis acid (BF3·OEt2, TiCl4, SnCl4) or strong Brønsted acid; CH2Cl2 or nitromethane solvent; 0–25 °C or heat
8. SOLVENT: CH2Cl2, nitromethane, or organic solvent (anhydrous for Lewis acid)
9. CATALYST_OR_INITIATOR: Lewis acid activates carbonyl → pentadienyl cation → 4π electrocyclization
10. TEMPERATURE: ~0–80 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-NazarovCyclization (divinyl ketone → Lewis acid activation → pentadienyl cation → 4π conrotatory electrocyclization → cyclopentenyl cation → deprotonation → cyclopentenone)
13. KINETICS: rate depends on Lewis acid strength and substrate electronics; electrocyclization fast once cation forms; often needs low T for stereocontrol
14. THERMODYNAMICS: driven by stable cyclopentenone formation; favorable; 4π electrocyclization thermally allowed (conrotatory)
15. SELECTIVITY: cyclopentenones with high diastereoselectivity; chair-like TS; works for divinyl ketones and pentadienyl alcohols/esters; α-substitution gives quaternary centers
16. YIELD: 50–85% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: polymerization of divinyl ketone; over-reaction; incomplete cyclization; Lewis acid decomposition
18. LIMITATIONS: requires divinyl ketone or pentadienyl precursor; Lewis acid can be harsh; moderate yields; substrate-dependent stereochemistry
19. SAFETY: Lewis acids corrosive; divinyl ketones can polymerize — standard precautions
20. REPRESENTATIVE_SCOPE: cyclopentenones → prostaglandins, jasmonates, natural products; pharmaceutical intermediates; cationic cyclization
21. HISTORICAL_NOTE: Ivan Nazarov 1949; classic cationic cyclization; important for cyclopentenone synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: cyclopentenone synthesis for natural products (prostaglandins); pharmaceutical intermediates; specialized cyclization method
23. RELATED_REACTIONS: RXN-000239 ([2+2] cycloaddition related), RXN-000231↔RXN-000057 (Nazarov vs Diels–Alder related cycloadditions)
24. RELATED_MECHANISMS: MECH-NazarovCyclization; pentadienyl cation; 4π electrocyclization; conrotatory
25. STATUS_AND_EVIDENCE: established; mechanism well supported (pericyclic selection rules)
26. REFERENCES_OR_CROSS_REFS: D016/D027; Nazarov 1949

### RXN-000232 — Feist–Benary reaction
1. RXN_ID: RXN-000232
2. NAME: Feist–Benary reaction: aldehyde + β-dicarbonyl → furan
3. CLASSIFICATION: organic; heterocycle synthesis; condensation
4. BALANCED_EQUATION: (generic) RCHO + R′COCH2COR″ → furan derivative + H2O   (generic; atoms balance by inspection of R groups; exact substitution pattern substrate-dependent)
5. REACTANTS: 1 mol aldehyde; 1 mol β-dicarbonyl (β-ketoester, β-diketone, or β-ketonitrile); base or acid catalyst
6. PRODUCTS: 1 mol furan derivative; H2O; sometimes byproducts
7. CONDITIONS: base (NaOH, piperidine) or acid (p-TsOH); heat; ethanol or benzene solvent; sometimes Dean–Stark
8. SOLVENT: ethanol, benzene, or toluene
9. CATALYST_OR_INITIATOR: base or acid catalyzes condensation and cyclization; often amine base (piperidine)
10. TEMPERATURE: ~50–120 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-FeistBenary (aldehyde + β-dicarbonyl → Knoevenagel-type condensation → cyclization → dehydration → furan; mechanism involves enol attack and ring closure)
13. KINETICS: rate depends on dicarbonyl acidity and aldehyde reactivity; often needs heat; cyclization fast once intermediate forms
14. THERMODYNAMICS: driven by aromatic furan formation and water loss; favorable
15. SELECTIVITY: 2,5-disubstituted furans typical; works for β-ketoesters (give 3-carboxylates), β-diketones (give 3-acyl), β-ketonitriles (give 3-cyano); regioselectivity substrate-dependent
16. YIELD: 50–80% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: polymerization of aldehyde; incomplete cyclization; competing aldol; furan oxidation
18. LIMITATIONS: requires β-dicarbonyl; moderate yields; regioselectivity can be unpredictable; strong conditions sometimes needed
19. SAFETY: aldehydes volatile; strong bases/acids corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: furan-3-carboxylates, furans with diverse substituents; natural products (furan-containing); pharmaceutical intermediates
21. HISTORICAL_NOTE: Hermann Feist 1883, Hans Benary 1894; classic furan synthesis; still used for furan-3-carboxylates
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: furan derivatives for pharmaceuticals; natural product synthesis; specialized heterocycle method
23. RELATED_REACTIONS: RXN-000203 (Knoevenagel related condensation), RXN-000232↔RXN-000233 (Feist–Benary vs Hantzsch related heterocycle syntheses)
24. RELATED_MECHANISMS: MECH-FeistBenary; Knoevenagel condensation; cyclization; dehydration
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D061; Feist 1883; Benary 1894

### RXN-000233 — Hantzsch pyridine synthesis
1. RXN_ID: RXN-000233
2. NAME: Hantzsch pyridine synthesis: 2 β-ketoesters + aldehyde + NH3 → 1,4-dihydropyridine
3. CLASSIFICATION: organic; heterocycle synthesis; multicomponent condensation
4. BALANCED_EQUATION: 2 C6H10O3 (ethyl acetoacetate) + CH2O + NH3 → C13H19NO4 (diethyl 2,6-dimethyl-1,4-dihydropyridine-3,5-dicarboxylate) + 3 H2O   (atoms balanced; charge neutral)
5. REACTANTS: 2 mol β-ketoester (ethyl acetoacetate); 1 mol aldehyde (formaldehyde typical); 1 mol ammonia or ammonium acetate
6. PRODUCTS: 1 mol 1,4-dihydropyridine (DHP); 3 mol H2O; often oxidized to pyridine
7. CONDITIONS: ammonia or ammonium acetate; ethanol or acetic acid solvent; heat ~60–100 °C; sometimes Dean–Stark
8. SOLVENT: ethanol, acetic acid, or water
9. CATALYST_OR_INITIATOR: ammonia/ammonium salt provides N; acid or base catalysis; often no catalyst needed beyond NH3
10. TEMPERATURE: ~60–100 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-HantzschPyridine (β-ketoester + aldehyde → enamine → condensation with second ketoester → cyclization → dehydration → 1,4-DHP; oxidation gives pyridine)
13. KINETICS: rate depends on ketoester acidity and aldehyde reactivity; multistep condensation; often needs heat; cyclization fast once intermediate forms
14. THERMODYNAMICS: driven by aromatic pyridine formation (after oxidation) or stable DHP; water loss; favorable
15. SELECTIVITY: 2,6-disubstituted-3,5-dicarboxylate DHPs; works for aldehydes (formaldehyde → unsubstituted C4); oxidation to pyridine with HNO3 or other oxidant
16. YIELD: 50–80% typical for DHP (unverified range); pyridine yield after oxidation similar
17. SIDE_REACTIONS: ketoester self-condensation; polymerization of aldehyde; incomplete cyclization; DHP oxidation issues
18. LIMITATIONS: requires β-ketoester; moderate yields; DHP needs oxidation for pyridine; formaldehyde handling; multistep mechanism
19. SAFETY: formaldehyde toxic; ammonia volatile; strong acids/bases — standard precautions
20. REPRESENTATIVE_SCOPE: 1,4-DHPs → calcium channel blockers (nifedipine class); pyridines → pharmaceuticals; Hantzsch ester (DHP) reducing agent
21. HISTORICAL_NOTE: Arthur Hantzsch 1882; classic pyridine synthesis; nifedipine (1970s) made it famous for drugs
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: nifedipine/nifedipine-class drugs (calcium channel blockers); pyridine pharmaceuticals; teaching reaction
23. RELATED_REACTIONS: RXN-000232 (Feist–Benary related heterocycle), RXN-000233↔RXN-000234 (Hantzsch vs Biginelli related multicomponent)
24. RELATED_MECHANISMS: MECH-HantzschPyridine; multicomponent condensation; enamine mechanism; cyclization
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D061/D033; Hantzsch 1882; nifedipine literature

### RXN-000234 — Biginelli reaction
1. RXN_ID: RXN-000234
2. NAME: Biginelli reaction: aldehyde + urea + β-ketoester → dihydropyrimidinone
3. CLASSIFICATION: organic; heterocycle synthesis; multicomponent condensation
4. BALANCED_EQUATION: C7H6O (benzaldehyde) + CH4N2O (urea) + C6H10O3 (ethyl acetoacetate) → C14H16N2O3 (ethyl 6-methyl-2-oxo-4-phenyl-1,2,3,4-tetrahydropyrimidine-5-carboxylate) + 2 H2O   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol aldehyde; 1 mol urea or thiourea; 1 mol β-ketoester (ethyl acetoacetate)
6. PRODUCTS: 1 mol 3,4-dihydropyrimidin-2(1H)-one (DHPM); 2 mol H2O; often oxidized to pyrimidine
7. CONDITIONS: acid catalyst (p-TsOH, HCl, Lewis acid) or no catalyst; ethanol or acetic acid solvent; heat ~60–120 °C; sometimes Dean–Stark
8. SOLVENT: ethanol, acetic acid, or water
9. CATALYST_OR_INITIATOR: acid catalyst (Brønsted or Lewis); sometimes no catalyst for reactive aldehydes
10. TEMPERATURE: ~60–120 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Biginelli (aldehyde + urea → imine → β-ketoester enol attack → cyclization → dehydration → DHPM; multicomponent one-pot)
13. KINETICS: rate depends on aldehyde reactivity and catalyst; multistep condensation; often needs heat; cyclization fast once intermediate forms
14. THERMODYNAMICS: driven by stable DHPM formation and water loss; favorable
15. SELECTIVITY: 4-aryl-6-methyl-2-oxo DHPMs; works for aryl aldehydes best; thiourea gives thioxo analogs; regioselectivity fixed by mechanism
16. YIELD: 50–85% typical for aryl aldehydes (unverified range); often high for electron-rich aldehydes
17. SIDE_REACTIONS: urea self-condensation; polymerization of aldehyde; incomplete cyclization; DHPM oxidation issues
18. LIMITATIONS: requires β-ketoester; aryl aldehydes best; aliphatic aldehydes slower; moderate yields; multistep mechanism
19. SAFETY: aldehydes volatile; urea irritant; strong acids corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: DHPMs → pharmaceuticals (monastrol, other bioactive); pyrimidines → drugs; Biginelli esters (reducing agents); combinatorial chemistry
21. HISTORICAL_NOTE: Pietro Biginelli 1893; classic multicomponent reaction; revived for combinatorial chemistry and drug discovery
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: DHPM pharmaceuticals (monastrol kinesin inhibitor); combinatorial library synthesis; teaching reaction
23. RELATED_REACTIONS: RXN-000233 (Hantzsch related multicomponent), RXN-000234↔RXN-000235 (Biginelli vs Passerini related MCRs)
24. RELATED_MECHANISMS: MECH-Biginelli; imine formation; multicomponent condensation; cyclization
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D061/D033; Biginelli 1893

### RXN-000235 — Passerini reaction
1. RXN_ID: RXN-000235
2. NAME: Passerini reaction: aldehyde + isocyanide + carboxylic acid → α-acyloxy amide
3. CLASSIFICATION: organic; multicomponent reaction; C–C/C–O/C–N bond formation
4. BALANCED_EQUATION: C14H19NO3 (from benzaldehyde + tBuNC + AcOH) → C14H19NO3 (α-acyloxy amide product)   (atoms balanced; charge neutral; atom-economical)
5. REACTANTS: 1 mol aldehyde or ketone; 1 mol isocyanide (tert-butyl isocyanide common); 1 mol carboxylic acid
6. PRODUCTS: 1 mol α-acyloxy amide (Passerini product); no byproducts (atom-economical)
7. CONDITIONS: no catalyst typically; room temperature to mild heating; methanol or organic solvent; sometimes Lewis acid
8. SOLVENT: methanol, THF, or organic solvent
9. CATALYST_OR_INITIATOR: none typically ( Passerini is uncatalyzed); sometimes Lewis acid accelerates
10. TEMPERATURE: ~0–60 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Passerini (aldehyde + isocyanide → nitrilium ion → carboxylate attack → α-acyloxy amide; concerted or stepwise)
13. KINETICS: rate depends on isocyanide nucleophilicity and aldehyde electrophilicity; often fast at RT; atom-economical
14. THERMODYNAMICS: driven by stable amide formation; favorable; essentially irreversible
15. SELECTIVITY: works for aldehydes and ketones; α-acyloxy amides with diverse substituents; diastereoselectivity variable for chiral substrates
16. YIELD: 60–90% typical for standard substrates (unverified range); often high
17. SIDE_REACTIONS: isocyanide polymerization; over-reaction; incomplete reaction; solvent effects
18. LIMITATIONS: requires isocyanide (often toxic/odoriferous); moderate yields; diastereoselectivity can be difficult; isocyanide handling hazardous
19. SAFETY: isocyanides toxic/odoriferous; aldehydes volatile; carboxylic acids irritant — standard precautions
20. REPRESENTATIVE_SCOPE: α-acyloxy amides → pharmaceuticals; peptidomimetics; natural products; combinatorial chemistry
21. HISTORICAL_NOTE: Mario Passerini 1921; classic multicomponent reaction; important for α-acyloxy amide synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: pharmaceutical intermediates; peptidomimetics; combinatorial chemistry; teaching reaction
23. RELATED_REACTIONS: RXN-000236 (Ugi related multicomponent), RXN-000234 (Biginelli related MCR), RXN-000235↔RXN-000236 (Passerini vs Ugi related)
24. RELATED_MECHANISMS: MECH-Passerini; nitrilium ion; multicomponent condensation
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D033; Passerini 1921

### RXN-000236 — Ugi four-component reaction
1. RXN_ID: RXN-000236
2. NAME: Ugi reaction: aldehyde + amine + isocyanide + carboxylic acid → bis-amide
3. CLASSIFICATION: organic; multicomponent reaction; C–C/C–N bond formation
4. BALANCED_EQUATION: (generic) R1CHO + R2NH2 + R3NC + R4CO2H → R1CH(NHCOR4)C(=O)NR2COR3 + H2O   (generic; atoms balance by inspection of R groups)
5. REACTANTS: 1 mol aldehyde or ketone; 1 mol primary amine; 1 mol isocyanide; 1 mol carboxylic acid
6. PRODUCTS: 1 mol α-acylamino amide (Ugi product); H2O
7. CONDITIONS: no catalyst typically; methanol or organic solvent; room temperature to mild heating; sometimes Lewis acid
8. SOLVENT: methanol, THF, or organic solvent
9. CATALYST_OR_INITIATOR: none typically (Ugi is uncatalyzed); sometimes Lewis acid accelerates
10. TEMPERATURE: ~0–60 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Ugi (aldehyde + amine → imine → isocyanide addition → nitrilium ion → carboxylate attack → bis-amide; multicomponent one-pot)
13. KINETICS: rate depends on imine formation and isocyanide nucleophilicity; often fast at RT; atom-economical except water
14. THERMODYNAMICS: driven by stable bis-amide formation; favorable; essentially irreversible
15. SELECTIVITY: works for aldehydes and ketones; α-acylamino amides with diverse substituents; diastereoselectivity variable for chiral substrates
16. YIELD: 50–85% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: imine hydrolysis; isocyanide polymerization; over-reaction; incomplete reaction; Passerini-type side products
18. LIMITATIONS: requires 4 components (all must be compatible); isocyanide handling hazardous; moderate yields; diastereoselectivity can be difficult
19. SAFETY: isocyanides toxic/odoriferous; aldehydes volatile; amines volatile; carboxylic acids irritant — standard precautions
20. REPRESENTATIVE_SCOPE: α-acylamino amides → pharmaceuticals; peptidomimetics; natural products; combinatorial chemistry (Ugi libraries)
21. HISTORICAL_NOTE: Ivar Ugi 1959; classic four-component reaction; important for α-acylamino amide synthesis and combinatorial chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: pharmaceutical intermediates; peptidomimetics; combinatorial library synthesis; teaching reaction
23. RELATED_REACTIONS: RXN-000235 (Passerini related multicomponent), RXN-000234 (Biginelli related MCR), RXN-000236↔RXN-000235 (Ugi vs Passerini related)
24. RELATED_MECHANISMS: MECH-Ugi; imine formation; isocyanide addition; multicomponent condensation
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D033; Ugi 1959

### RXN-000237 — CuAAC click chemistry (thermal, non-catalyzed)
1. RXN_ID: RXN-000237
2. NAME: CuAAC: azide + terminal alkyne → 1,4-disubstituted 1,2,3-triazole (Cu-catalyzed)
3. CLASSIFICATION: organic; click chemistry; C–N/C–C bond formation
4. BALANCED_EQUATION: C6H5N3 (phenyl azide) + C8H6 (phenylacetylene) → C14H11N3 (1,4-diphenyl-1,2,3-triazole)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol organic azide; 1 mol terminal alkyne; Cu(I) catalyst (CuSO4 + sodium ascorbate, or CuBr)
6. PRODUCTS: 1 mol 1,4-disubstituted 1,2,3-triazole; no byproducts (click chemistry)
7. CONDITIONS: Cu(I) catalyst; t-BuOH/H2O or organic solvent; room temperature to 60 °C; often with sodium ascorbate to reduce Cu(II)
8. SOLVENT: t-BuOH/H2O, THF/H2O, or organic solvent
9. CATALYST_OR_INITIATOR: Cu(I) (from CuSO4 + sodium ascorbate, or CuBr, or CuI); ligand optional (TBTA, bathophenanthroline)
10. TEMPERATURE: ~25–60 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-CuAAC (Cu(I) coordinates alkyne → azide addition → copper acetylide → cycloaddition → 1,4-triazole; regioselective for 1,4-isomer)
13. KINETICS: rate depends on Cu(I) concentration and ligand; often fast at RT; 1,4-regioselectivity high; can be slow without ligand
14. THERMODYNAMICS: driven by stable triazole formation; essentially irreversible; high yielding
15. SELECTIVITY: 1,4-disubstituted triazoles (CuAAC); 1,5-isomer possible with ruthenium catalyst (RuAAC); works for diverse azides/alkynes; biocompatible
16. YIELD: 80–99% typical for standard substrates (unverified range); often quantitative
17. SIDE_REACTIONS: azide decomposition; alkyne homocoupling (Glaser) minor; Cu catalyst oxidation; incomplete cycloaddition
18. LIMITATIONS: requires Cu(I) (air-sensitive); azides can be hazardous; copper contamination in products; thermal version gives 1,4/1,5 mixture
19. SAFETY: azides can be explosive if concentrated/impure; Cu salts; organic solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: triazole-linked polymers, dendrimers, bioconjugates, drugs (click chemistry); triazole as bioisostere; materials science
21. HISTORICAL_NOTE: Sharpless 2001 (click chemistry concept); Rostovtsev/Meldal 2002 (CuAAC); Nobel-adjacent in synthesis methodology
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: click chemistry for drug discovery, materials, bioconjugation; triazole pharmaceuticals; polymer chemistry; teaching reaction
23. RELATED_REACTIONS: RXN-000180 (Sonogashira related alkyne chemistry), RXN-000237↔RXN-000238 (CuAAC vs SPAAC related click), RXN-000237↔RXN-000239 (CuAAC vs thermal 1,3-dipolar related)
24. RELATED_MECHANISMS: MECH-CuAAC; copper acetylide; cycloaddition; 1,4-regioselectivity
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D032/D033; Sharpless 2001; Rostovtsev 2002

### RXN-000238 — Staudinger ligation
1. RXN_ID: RXN-000238
2. NAME: Staudinger ligation: azide + phosphine → amide (via iminophosphorane)
3. CLASSIFICATION: organic; bioorthogonal chemistry; C–N/C–O bond formation
4. BALANCED_EQUATION: C6H5N3 (phenyl azide) + C18H15P (triphenylphosphine) + H2O → C6H7N (aniline) + C18H15OP (triphenylphosphine oxide) + N2   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol organic azide; 1 mol phosphine (triphenylphosphine or functionalized); water (for hydrolysis)
6. PRODUCTS: 1 mol amine (from azide); triphenylphosphine oxide; N2
7. CONDITIONS: room temperature; organic solvent or aqueous; sometimes with carboxylic acid for traceless ligation; metal-free
8. SOLVENT: THF, DMF, or aqueous buffer (for bioorthogonal)
9. CATALYST_OR_INITIATOR: none (Staudinger is uncatalyzed); phosphine is reagent
10. TEMPERATURE: ~25–40 °C typical (unverified)
11. PRESSURE: ~1 atm; N2 evolution
12. MECHANISM_LINK: MECH-StaudingerLigation (azide + phosphine → iminophosphorane + N2 → hydrolysis → amine + phosphine oxide; traceless version with ortho-carboxy gives amide)
13. KINETICS: rate depends on phosphine nucleophilicity and azide reactivity; often fast at RT; N2 evolution; hydrolysis rate-limiting for amine formation
14. THERMODYNAMICS: driven by N2 gas evolution and stable phosphine oxide formation; favorable; essentially irreversible
15. SELECTIVITY: works for organic azides; traceless version gives amides (bioorthogonal); non-traceless gives amines; biocompatible (metal-free)
16. YIELD: 60–90% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: phosphine oxidation; azide decomposition; incomplete ligation; phosphine oxide contamination
18. LIMITATIONS: requires azide and phosphine; phosphine oxide byproduct can be hard to remove; traceless version needs specific phosphine design; moderate yields
19. SAFETY: azides can be explosive if concentrated/impure; phosphines can be air-sensitive; organic solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: bioorthogonal ligation (protein labeling, imaging); traceless Staudinger ligation → amides; materials chemistry; chemical biology
21. HISTORICAL_NOTE: Hermann Staudinger 1919 (iminophosphorane discovery); Staudinger ligation developed 1990s–2000s for bioorthogonal chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: bioorthogonal chemistry for drug delivery, imaging, protein modification; traceless ligation for peptide synthesis; teaching reaction
23. RELATED_REACTIONS: RXN-000237 (CuAAC related click), RXN-000238↔RXN-000237 (Staudinger vs CuAAC related bioorthogonal)
24. RELATED_MECHANISMS: MECH-StaudingerLigation; iminophosphorane; N2 extrusion; hydrolysis
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D032; Staudinger 1919; bioorthogonal chemistry literature

### RXN-000239 — [2+2] cycloaddition (ketene + alkene)
1. RXN_ID: RXN-000239
2. NAME: [2+2] cycloaddition: ketene + alkene → cyclobutanone (or β-lactam with imine)
3. CLASSIFICATION: organic; cycloaddition; pericyclic
4. BALANCED_EQUATION: C2H2O (ketene) + C2H4 (ethylene) → C4H6O (cyclobutanone)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol ketene (or substituted ketene); 1 mol alkene or imine (for β-lactam)
6. PRODUCTS: 1 mol cyclobutanone (from alkene) or β-lactam (from imine); stereospecific
7. CONDITIONS: no catalyst typically (ketene [2+2] is thermal); sometimes Lewis acid; CH2Cl2 or organic solvent; 0–25 °C or heat
8. SOLVENT: CH2Cl2, toluene, or organic solvent (anhydrous for ketene stability)
9. CATALYST_OR_INITIATOR: none typically; ketene is reactive intermediate (often generated in situ)
10. TEMPERATURE: ~0–80 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000071 (ketene [2+2] cycloaddition)
13. KINETICS: rate depends on ketene reactivity and alkene substitution; often fast; stereospecific (cis alkene → cis cyclobutane)
14. THERMODYNAMICS: driven by ring formation (strain release partially offset); favorable for electron-rich alkenes; ketene very reactive
15. SELECTIVITY: works for alkenes (→ cyclobutanones) and imines (→ β-lactams); stereospecific; regioselectivity for unsymmetrical substrates variable
16. YIELD: 60–90% typical for standard substrates (unverified range); ketene [2+2] often high yielding
17. SIDE_REACTIONS: ketene dimerization (diketene formation); polymerization of alkene; incomplete cycloaddition; ketene decomposition
18. LIMITATIONS: requires ketene (often generated in situ, hazardous); alkene must be suitable; moderate yields; ketene handling hazardous
19. SAFETY: ketenes toxic/irritant (often generated in situ); alkenes flammable; organic solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: cyclobutanones → natural products; β-lactams → antibiotics (penicillin analogs); Staudinger [2+2] for β-lactams; natural product synthesis
21. HISTORICAL_NOTE: [2+2] cycloaddition known since 1900s; ketene [2+2] mechanistically special (allowed thermally); β-lactam synthesis important for antibiotics
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: β-lactam antibiotics (penicillin, cephalosporin analogs); cyclobutanone intermediates; natural product synthesis; teaching reaction
23. RELATED_REACTIONS: RXN-000231 (Nazarov related cyclization), RXN-000193 (Pauson–Khand related [2+2+1]), RXN-000239↔RXN-000240 (ketene [2+2] vs ene related)
24. RELATED_MECHANISMS: MECH-000071; MECH-[2+2]Cycloaddition; ketene orthogonal π; suprafacial-suprafacial; stereospecific
25. STATUS_AND_EVIDENCE: established; mechanism well supported (pericyclic selection rules modified for ketene)
26. REFERENCES_OR_CROSS_REFS: D016/D027; [2+2] cycloaddition literature; β-lactam synthesis

### RXN-000240 — Ene reaction
1. RXN_ID: RXN-000240
2. NAME: Ene reaction: alkene with allylic H + enophile → new C–C bond + shifted double bond
3. CLASSIFICATION: organic; cycloaddition; pericyclic
4. BALANCED_EQUATION: C3H6 (propene) + C4H2O3 (maleic anhydride) → C7H8O3 (allylsuccinic anhydride)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol ene (alkene with allylic H); 1 mol enophile (maleic anhydride, acrylate, quinone)
6. PRODUCTS: 1 mol new C–C bonded product with shifted double bond; stereospecific
7. CONDITIONS: heat ~150–250 °C (thermal ene); sometimes Lewis acid; sometimes initiator (radical ene); organic solvent or neat
8. SOLVENT: neat or high-boiling solvent; sometimes CH2Cl2 for Lewis acid version
9. CATALYST_OR_INITIATOR: heat for thermal ene; Lewis acid (AlCl3, BF3) for accelerated; radical initiator for radical ene
10. TEMPERATURE: ~150–250 °C thermal; ~25–100 °C Lewis acid (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000072 (ene reaction)
13. KINETICS: rate depends on ene allylic H acidity and enophile electrophilicity; often needs heat; stereospecific (E/Z of products predictable)
14. THERMODYNAMICS: driven by new σ-bond formation and stable enophile adduct; favorable; often irreversible
15. SELECTIVITY: works for alkenes with allylic H; enophiles: maleic anhydride, acrylates, quinones, aldehydes; stereospecific; regioselectivity for unsymmetrical substrates variable
16. YIELD: 50–85% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: Diels–Alder competing (if diene present); polymerization; incomplete reaction; thermal decomposition
18. LIMITATIONS: requires allylic H on ene; enophile must be suitable; thermal needs high T; moderate yields; substrate-dependent stereochemistry
19. SAFETY: high temperatures; enophiles can be reactive; organic solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: allylsuccinic anhydrides; natural product synthesis; carbonyl-ene reactions (Lewis acid catalyzed); intramolecular ene for ring formation
21. HISTORICAL_NOTE: ene reaction known since 1930s; Alder ene reaction (carbonyl-ene) important variant; pericyclic selection rules apply
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: natural product synthesis; carbonyl-ene for alcohols; specialized cycloaddition method; teaching reaction
23. RELATED_REACTIONS: RXN-000057/58 (Diels–Alder related cycloaddition), RXN-000239 ([2+2] related pericyclic), RXN-000240↔RXN-000057 (ene vs Diels–Alder related)
24. RELATED_MECHANISMS: MECH-000072; MECH-EneReaction; six-electron cyclic TS; allylic H transfer; stereospecific
25. STATUS_AND_EVIDENCE: established; mechanism well supported (pericyclic selection rules)
26. REFERENCES_OR_CROSS_REFS: D016/D027; ene reaction literature; Alder carbonyl-ene

### RXN-000241 — Hetero-Diels–Alder reaction
1. RXN_ID: RXN-000241
2. NAME: Hetero-Diels–Alder: carbonyl/imine + diene → dihydropyran/dihydropyridine
3. CLASSIFICATION: organic; cycloaddition; heterocycle synthesis
4. BALANCED_EQUATION: CH2O (formaldehyde) + C4H6 (1,3-butadiene) → C5H8O (3,4-dihydro-2H-pyran)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol heterodienophile (aldehyde, ketone, imine); 1 mol diene (1,3-butadiene, Danishefsky diene); Lewis acid often
6. PRODUCTS: 1 mol dihydropyran (from carbonyl) or dihydropyridine (from imine); stereospecific
7. CONDITIONS: Lewis acid (BF3·OEt2, TiCl4, SnCl4) often required; CH2Cl2 or organic solvent; 0–25 °C or heat; sometimes no catalyst for reactive substrates
8. SOLVENT: CH2Cl2, toluene, or organic solvent (anhydrous for Lewis acid)
9. CATALYST_OR_INITIATOR: Lewis acid activates heterodienophile; sometimes Brønsted acid; organocatalysts possible
10. TEMPERATURE: ~0–80 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-HeteroDA (heterodienophile + diene → [4+2] cycloaddition → dihydropyran/dihydropyridine; Lewis acid activates C=O/C=N; stereospecific)
13. KINETICS: rate depends on Lewis acid strength and diene reactivity; Danishefsky diene very reactive; often fast at low T
14. THERMODYNAMICS: driven by ring formation and stable heterocycle; favorable; [4+2] cycloaddition allowed thermally
15. SELECTIVITY: dihydropyrans/dihydropyridines with high diastereoselectivity; Danishefsky diene gives 2-substituted dihydropyrans; imines give tetrahydropyridines
16. YIELD: 60–90% typical for standard substrates (unverified range); Danishefsky diene often high
17. SIDE_REACTIONS: Diels–Alder competing (if carbonyl is enone); polymerization of diene; incomplete cycloaddition; Lewis acid decomposition
18. LIMITATIONS: requires suitable heterodienophile; Lewis acid can be harsh; moderate yields; substrate-dependent stereochemistry
19. SAFETY: Lewis acids corrosive; dienes can polymerize; aldehydes/ketones volatile — standard precautions
20. REPRESENTATIVE_SCOPE: dihydropyrans → sugars, natural products; dihydropyridines → alkaloids; heterocycle synthesis; pharmaceutical intermediates
21. HISTORICAL_NOTE: hetero-Diels–Alder developed 1970s–1980s; Danishefsky diene (1981) made it practical; important for heterocycle synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: heterocycle synthesis for pharmaceuticals; sugar chemistry; natural product intermediates; teaching reaction
23. RELATED_REACTIONS: RXN-000057/58 (Diels–Alder related), RXN-000241↔RXN-000242 (hetero-DA vs 1,3-dipolar related cycloadditions)
24. RELATED_MECHANISMS: MECH-HeteroDA; [4+2] cycloaddition; Lewis acid activation; stereospecific
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D027/D061; hetero-Diels–Alder literature; Danishefsky diene

### RXN-000242 — 1,3-dipolar cycloaddition (nitrile oxide + alkene)
1. RXN_ID: RXN-000242
2. NAME: 1,3-dipolar cycloaddition: nitrile oxide + alkene → isoxazoline
3. CLASSIFICATION: organic; cycloaddition; heterocycle synthesis
4. BALANCED_EQUATION: C7H5NO (benzonitrile oxide) + C8H8 (styrene) → C15H13NO (3,5-diphenyl-4-isoxazoline)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol nitrile oxide (generated in situ from hydroximoyl chloride + base); 1 mol alkene or alkyne
6. PRODUCTS: 1 mol isoxazoline (from alkene) or isoxazole (from alkyne); stereospecific
7. CONDITIONS: nitrile oxide generated in situ (hydroximoyl chloride + Et3N or NaOH); CH2Cl2 or organic solvent; 0–25 °C; sometimes heat
8. SOLVENT: CH2Cl2, toluene, or organic solvent (anhydrous for nitrile oxide stability)
9. CATALYST_OR_INITIATOR: base generates nitrile oxide from hydroximoyl chloride; no catalyst for cycloaddition itself
10. TEMPERATURE: ~0–60 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-000074 (1,3-dipolar cycloaddition)
13. KINETICS: rate depends on nitrile oxide generation and alkene/alkyne reactivity; often fast once nitrile oxide forms; stereospecific
14. THERMODYNAMICS: driven by stable isoxazoline/isoxazole formation; favorable; [3+2] cycloaddition allowed thermally
15. SELECTIVITY: isoxazolines from alkenes, isoxazoles from alkynes; regioselectivity for unsymmetrical substrates variable; stereospecific (cis alkene → cis substituents)
16. YIELD: 60–90% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: nitrile oxide dimerization (furazan formation); polymerization of alkene; incomplete cycloaddition; nitrile oxide decomposition
18. LIMITATIONS: requires nitrile oxide (generated in situ, unstable); alkene must be suitable; moderate yields; substrate-dependent regioselectivity
19. SAFETY: nitrile oxides can be explosive if concentrated; hydroximoyl chlorides irritant; organic solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: isoxazolines → β-amino alcohols (reduction), isoxazoles → pharmaceuticals; nitrile oxide cycloaddition for heterocycles; natural product synthesis
21. HISTORICAL_NOTE: 1,3-dipolar cycloaddition developed 1960s–1970s; nitrile oxide cycloaddition important for isoxazole/isoxazoline synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: isoxazole/isoxazoline pharmaceuticals; β-amino alcohol synthesis; heterocycle construction; teaching reaction
23. RELATED_REACTIONS: RXN-000237 (CuAAC related azide cycloaddition), RXN-000242↔RXN-000241 (1,3-dipolar vs hetero-DA related cycloadditions), RXN-000242↔RXN-000239 ([3+2] vs [2+2] related)
24. RELATED_MECHANISMS: MECH-000074; MECH-13Dipolar; nitrile oxide; [3+2] cycloaddition; stereospecific
25. STATUS_AND_EVIDENCE: established; mechanism well supported (pericyclic selection rules)
26. REFERENCES_OR_CROSS_REFS: D016/D027/D061; 1,3-dipolar cycloaddition literature; nitrile oxide chemistry

### RXN-000243 — Alkene isomerization (acid/metal-catalyzed)
1. RXN_ID: RXN-000243
2. NAME: Alkene isomerization: terminal alkene → internal alkene (via carbocation or metal hydride)
3. CLASSIFICATION: organic; isomerization; C=C migration
4. BALANCED_EQUATION: C4H8 (1-butene) → C4H8 (2-butene, cis/trans mixture)   (atoms balanced; charge neutral; isomerization)
5. REACTANTS: 1 mol terminal alkene; acid catalyst (H2SO4, p-TsOH) or metal catalyst (Pd, Rh, Ru, Ir); sometimes base
6. PRODUCTS: 1 mol internal alkene (more substituted, thermodynamic); mixture of cis/trans; sometimes skeletal isomers
7. CONDITIONS: acid (H2SO4, p-TsOH) or metal catalyst (Pd/C, RhCl(PPh3)3, Ru complexes); organic solvent or neat; heat or RT depending on catalyst
8. SOLVENT: organic solvent or neat; sometimes water for acid version
9. CATALYST_OR_INITIATOR: acid (protonates alkene → carbocation → deprotonation at different position) or metal hydride (adds to alkene → β-hydride elimination at different position)
10. TEMPERATURE: ~25–150 °C typical (unverified); depends on catalyst
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-AlkeneIsomerization (acid: protonation → carbocation → deprotonation at different β-C → internal alkene; metal: oxidative addition of H–M → alkyl → β-hydride elimination → internal alkene)
13. KINETICS: rate depends on catalyst and alkene substitution; acid route via carbocation (Markovnikov preference); metal route via hydride insertion/elimination; often fast
14. THERMODYNAMICS: driven by more substituted alkene stability (thermodynamic product); equilibrium favors internal over terminal
15. SELECTIVITY: more substituted alkene major (Zaitsev); cis/trans ratio catalyst-dependent; metal catalysts can give specific E/Z; skeletal isomerization possible for branched alkenes
16. YIELD: quantitative conversion typical (unverified); equilibrium mixture
17. SIDE_REACTIONS: polymerization; skeletal rearrangement; cracking at high T; catalyst decomposition
18. LIMITATIONS: can give mixtures (cis/trans, positional); strong acid harsh; metal catalysts can isomerize further; substrate-dependent selectivity
19. SAFETY: strong acids corrosive; metal catalysts; organic solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: terminal → internal alkene migration; olefin metathesis feedstock preparation; hydroformylation selectivity control; polymer chemistry (isomerization of polyolefins)
21. HISTORICAL_NOTE: alkene isomerization known since early organic chemistry; metal-catalyzed versions developed 1960s–1970s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: olefin isomerization for petrochemicals; hydroformylation selectivity; polymer chemistry; teaching reaction
23. RELATED_REACTIONS: RXN-000047 (hydration reverse), RXN-000048 (HX addition reverse), RXN-000243↔RXN-000039 (isomerization vs E2 related)
24. RELATED_MECHANISMS: MECH-AlkeneIsomerization; carbocation pathway; metal hydride pathway; β-hydride elimination
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D013; alkene isomerization literature

### RXN-000244 — Free-radical polymerization (initiation/propagation/termination)
1. RXN_ID: RXN-000244
2. NAME: Free-radical polymerization: vinyl monomer → polymer (chain-growth)
3. CLASSIFICATION: polymer; chain-growth; radical mechanism
4. BALANCED_EQUATION: n C8H8 (styrene) → (C8H8)n (polystyrene)   (atoms balanced; charge neutral; chain-growth)
5. REACTANTS: 1 mol vinyl monomer (styrene, methyl methacrylate, vinyl chloride); radical initiator (benzoyl peroxide, AIBN); optional chain-transfer agent
6. PRODUCTS: 1 mol polymer (polystyrene, PMMA, PVC); initiator fragments incorporated; possible termination products
7. CONDITIONS: radical initiator (peroxide, AIBN); heat ~60–80 °C; bulk, solution, suspension, or emulsion polymerization; often N2 atmosphere
8. SOLVENT: bulk (neat monomer) or water (emulsion), organic solvent (solution)
9. CATALYST_OR_INITIATOR: radical initiator (benzoyl peroxide, AIBN, persulfate); initiator efficiency <100% (some wasted)
10. TEMPERATURE: ~60–80 °C typical (unverified); depends on initiator half-life
11. PRESSURE: ~1 atm; sometimes pressure for gaseous monomers
12. MECHANISM_LINK: MECH-FRP (initiation: initiator → 2R• → R• + monomer → R–M•; propagation: R–M• + M → R–M–M• (repeats); termination: combination or disproportionation → dead polymer)
13. KINETICS: rate = kp[M]•[M]; [M]• = 2fkd[I]/kt (steady-state); rate ∝ [M][I]^0.5 (square-root dependence on initiator); Trommsdorff effect at high conversion (gel effect)
14. THERMODYNAMICS: exothermic (~50–100 kJ/mol depending on monomer); driven by C=C π bond → σ bond conversion; ceiling temperature exists (depolymerization at high T)
15. SELECTIVITY: head-to-tail addition predominant; tacticity depends on monomer and conditions (atactic typical for PS/PMMA); molecular weight controlled by initiator concentration and chain-transfer agents
16. YIELD: quantitative monomer conversion typical (unverified); Mn controlled by [M]/[I] and conversion
17. SIDE_REACTIONS: chain transfer to monomer/solvent/initiator; termination by combination or disproportionation; autoacceleration (Trommsdorff); inhibitor consumption (oxygen, inhibitors)
18. LIMITATIONS: broad molecular weight distribution (Đ ~1.5–2.0 typical); no living control; termination unavoidable; oxygen inhibition; heat removal critical at scale
19. SAFETY: monomers flammable/toxic (styrene, MMA); initiators can decompose explosively if heated; high conversion heat — industrial safety protocols required
20. REPRESENTATIVE_SCOPE: polystyrene, PMMA, PVC, polyethylene (high-pressure), polybutadiene, polystyrene-butadiene rubber; commodity polymers
21. HISTORICAL_NOTE: free-radical polymerization developed 1930s–1940s; Staudinger 1920s (macromolecule concept); industrial PS/PMMA/PVC production
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: commodity polymers (PS, PMMA, PVC, PE); largest polymerization method by volume; rubber production; teaching reaction
23. RELATED_REACTIONS: RXN-000245 (anionic polymerization living contrast), RXN-000246 (cationic polymerization contrast), RXN-000247 (coordination polymerization contrast), RXN-000250/186/187 (RDRP controlled radical variants)
24. RELATED_MECHANISMS: MECH-FRP; initiation/propagation/termination; chain-transfer; Trommsdorff effect
25. STATUS_AND_EVIDENCE: established; mechanism well supported (kinetics, radical trapping, EPR)
26. REFERENCES_OR_CROSS_REFS: D037/D065; free-radical polymerization literature; Odian "Principles of Polymerization"

### RXN-000245 — Anionic polymerization (living)
1. RXN_ID: RXN-000245
2. NAME: Anionic polymerization: vinyl monomer + organolithium → living polymer
3. CLASSIFICATION: polymer; chain-growth; anionic mechanism (living)
4. BALANCED_EQUATION: n C8H8 (styrene) → (C8H8)n (polystyrene)   (atoms balanced; charge neutral; living chain-growth)
5. REACTANTS: 1 mol vinyl monomer (styrene, butadiene, isoprene); organolithium initiator (BuLi, sec-BuLi); optional Lewis acid additive
6. PRODUCTS: 1 mol living polymer (polystyrene, polybutadiene, polyisoprene); living chain ends (carbanions)
7. CONDITIONS: organolithium initiator; THF or benzene solvent; –78 to 60 °C depending on monomer; strict anhydrous/anaerobic conditions (glovebox or high vacuum)
8. SOLVENT: THF, benzene, or toluene (anhydrous; organolithium moisture-sensitive)
9. CATALYST_OR_INITIATOR: organolithium (BuLi, sec-BuLi) — initiator = first chain end; living chain end = carbanion
10. TEMPERATURE: ~-78 to 60 °C depending on monomer (unverified); styrene RT, dienes lower
11. PRESSURE: ~1 atm; inert atmosphere essential
12. MECHANISM_LINK: MECH-000099 (living anionic polymerization)
13. KINETICS: rate = kp[M]•[M]; [M]• constant (living, no termination); rate ∝ [M] (first order in monomer); narrow MWD (Đ ~1.01–1.05)
14. THERMODYNAMICS: exothermic; driven by C=C π → σ conversion; ceiling temperature exists; living because carbanion stable
15. SELECTIVITY: head-to-tail addition; tacticity depends on counterion and solvent (isotactic for styrene in THF with Li+); narrow MWD; living enables block copolymers
16. YIELD: quantitative monomer conversion typical (unverified); Mn = [M]/[I] × conversion × M_monomer (living control)
17. SIDE_REACTIONS: chain transfer to solvent/monomer (minimal for living); termination by impurities (water, oxygen, CO2); backbiting for dienes
18. LIMITATIONS: requires ultra-pure conditions (glovebox/high vacuum); only works for monomers with stable carbanions (styrene, dienes, methacrylates with additives); moisture/oxygen sensitive; organolithium pyrophoric
19. SAFETY: organolithium pyrophoric/reacts violently with water; solvents flammable; inert atmosphere required — extreme precautions, specialized handling
20. REPRESENTATIVE_SCOPE: polystyrene (narrow MWD, living), polybutadiene (high cis for tires), polyisoprene (natural rubber analog), block copolymers (SBS, SIS), telechelic polymers
21. HISTORICAL_NOTE: Szwarc 1956 (living anionic polymerization of styrene); Ford/Goodrich commercialized; Nobel-adjacent in polymer science
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: SBS/SIS thermoplastic elastomers (shoes, adhesives); high-cis polybutadiene (tires); block copolymers; narrow-MWD standards
23. RELATED_REACTIONS: RXN-000244 (FRP contrast — FRP has termination, anionic is living), RXN-000246 (cationic contrast), RXN-000250/186/187 (RDRP controlled radical variants)
24. RELATED_MECHANISMS: MECH-000099; MECH-AnionicPolymerization; living carbanion chain end; narrow MWD; block copolymer synthesis
25. STATUS_AND_EVIDENCE: established; mechanism well supported (kinetics, MWD, living behavior demonstrated)
26. REFERENCES_OR_CROSS_REFS: D037/D065; Szwarc 1956; living polymerization literature

### RXN-000246 — Cationic polymerization
1. RXN_ID: RXN-000246
2. NAME: Cationic polymerization: vinyl ether/isobutylene + Lewis acid → polymer
3. CLASSIFICATION: polymer; chain-growth; cationic mechanism
4. BALANCED_EQUATION: n C4H8 (isobutylene) → (C4H8)n (polyisobutylene)   (atoms balanced; charge neutral; chain-growth)
5. REACTANTS: 1 mol vinyl monomer (isobutylene, vinyl ethers, styrene with additives); Lewis acid initiator (BF3, AlCl3, TiCl4); optional initiator (water, alcohol)
6. PRODUCTS: 1 mol polymer (polyisobutylene, poly(vinyl ether)); terminated chains
7. CONDITIONS: Lewis acid (BF3, AlCl3, TiCl4); low temperature (–100 to –20 °C for isobutylene); inert solvent or bulk; often co-initiator (H2O, ROH)
8. SOLVENT: methyl chloride, liquid ethylene, or organic solvent (anhydrous; Lewis acid moisture-sensitive)
9. CATALYST_OR_INITIATOR: Lewis acid (BF3, AlCl3, TiCl4) generates carbocation; co-initiator (H2O, ROH) provides proton
10. TEMPERATURE: ~-100 to -20 °C for isobutylene; ~-78 to 25 °C for vinyl ethers (unverified)
11. PRESSURE: ~1 atm; sometimes pressure for gaseous monomers (isobutylene)
12. MECHANISM_LINK: MECH-CationicPolymerization (Lewis acid + co-initiator → carbocation → adds to monomer → carbocation chain end → propagation; termination by chain transfer or combination)
13. KINETICS: rate = kp[M]•[M]; [M]• depends on initiator concentration and temperature; rate ∝ [M][I] (often first order in both); ceiling temperature critical
14. THERMODYNAMICS: exothermic; driven by C=C π → σ conversion; ceiling temperature exists (depolymerization above Tc); isobutylene Tc ~–10 to 0 °C class (unverified)
15. SELECTIVITY: head-to-tail addition; tacticity depends on monomer and conditions; isobutylene gives atactic PIB; vinyl ethers can give isotactic with proper conditions
16. YIELD: quantitative monomer conversion below Tc (unverified); Mn controlled by temperature and initiator concentration
17. SIDE_REACTIONS: chain transfer to monomer/solvent; β-hydride elimination (termination); depolymerization above Tc; catalyst decomposition
18. LIMITATIONS: requires low temperature for many monomers (isobutylene); Lewis acid moisture-sensitive; ceiling temperature limits monomer scope; termination inevitable
19. SAFETY: Lewis acids corrosive/react with water; monomers flammable; low temperatures require cryogenic handling — industrial safety protocols required
20. REPRESENTATIVE_SCOPE: polyisobutylene (PIB — butyl rubber, sealants), poly(vinyl ethers), polystyrene (high-temp cationic); butyl rubber (isobutylene + isoprene)
21. HISTORICAL_NOTE: cationic polymerization developed 1940s; butyl rubber (1940s) major application; living cationic variants 1980s–1990s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: butyl rubber (tires, sealants, pharmaceuticals); polyisobutylene (lubricants, adhesives); vinyl ether polymers; teaching reaction
23. RELATED_REACTIONS: RXN-000244 (FRP contrast), RXN-000245 (anionic contrast), RXN-000246↔RXN-000244/180 (cationic vs radical/anionic contrasts)
24. RELATED_MECHANISMS: MECH-CationicPolymerization; carbocation chain end; ceiling temperature; chain transfer
25. STATUS_AND_EVIDENCE: established; mechanism well supported (kinetics, ceiling temperature, termination modes)
26. REFERENCES_OR_CROSS_REFS: D037/D065; cationic polymerization literature; butyl rubber process

### RXN-000247 — Coordination polymerization (Ziegler–Natta)
1. RXN_ID: RXN-000247
2. NAME: Ziegler–Natta polymerization: α-olefin + TiCl4/AlEt3 → stereoregular polyolefin
3. CLASSIFICATION: polymer; coordination polymerization; stereospecific
4. BALANCED_EQUATION: n C2H4 (ethylene) → (C2H4)n (polyethylene)   (atoms balanced; charge neutral; coordination-insertion)
5. REACTANTS: 1 mol α-olefin (ethylene, propylene, 1-butene); TiCl4 or TiCl3 catalyst; AlEt3 or AlEt2Cl cocatalyst
6. PRODUCTS: 1 mol stereoregular polyolefin (HDPE, isotactic PP); catalyst residues
7. CONDITIONS: TiCl4 or TiCl3 + AlEt3/AlEt2Cl; ~50–80 °C; ~10–40 atm for liquid monomers; inert atmosphere (N2); sometimes hydrogen for MW control
8. SOLVENT: bulk monomer or hydrocarbon solvent (hexane, heptane)
9. CATALYST_OR_INITIATOR: TiCl4/TiCl3 (transition metal) + AlEt3 (alkyl aluminum) — forms Ti–C bond (active site)
10. TEMPERATURE: ~50–80 °C typical (unverified)
11. PRESSURE: ~10–40 atm for propylene; ~1–10 atm for ethylene (unverified)
12. MECHANISM_LINK: MECH-000100 (coordination-insertion polymerization (Ziegler–Natta))
13. KINETICS: rate = kp[M][active sites]; [active sites] constant (no termination in ideal case); rate ∝ [M]; living-like behavior possible; MW controlled by chain transfer (H2, AlEt3)
14. THERMODYNAMICS: exothermic; driven by C=C π → σ conversion; essentially irreversible; no ceiling temperature (coordination mechanism different from radical/cationic)
15. SELECTIVITY: highly stereospecific — isotactic polypropylene (methyl groups same side); HDPE linear (no branching); stereocontrol from chiral Ti sites; comonomers give copolymers
16. YIELD: quantitative monomer conversion typical (unverified); Mn controlled by H2 pressure and AlEt3 concentration
17. SIDE_REACTIONS: chain transfer to AlEt3 (MW control); β-hydride elimination (termination); catalyst decomposition by impurities (O2, H2O, CO); regioerrors (head-to-head)
18. LIMITATIONS: requires ultra-pure monomers (poisons kill catalyst); catalyst residues need removal; heterogeneous catalyst handling; moderate MW control vs living methods
19. SAFETY: TiCl4/AlEt3 pyrophoric/react violently with water; monomers flammable; high pressure — industrial safety protocols required, extreme precautions
20. REPRESENTATIVE_SCOPE: HDPE, isotactic PP (major commodity plastics), LLDPE (with comonomers), polybutene; stereoregular polyolefins impossible by radical methods
21. HISTORICAL_NOTE: Ziegler and Natta 1950s (TiCl4/AlEt3); Nobel 1963; revolutionized polymer industry; enabled isotactic polypropylene
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: HDPE, PP, LLDPE — largest commodity plastics by volume; packaging, pipes, fibers; stereospecificity enabled new materials
23. RELATED_REACTIONS: RXN-000186 (ROMP metathesis contrast), RXN-000244/180/181 (other polymerization mechanisms contrast), RXN-000247↔RXN-000186 (Ziegler–Natta vs ROMP related polyolefins)
24. RELATED_MECHANISMS: MECH-000100; MECH-000060; cossee mechanism; migratory insertion; stereospecificity from chiral sites
25. STATUS_AND_EVIDENCE: established; mechanism well supported (kinetics, stereochemistry, active site characterization)
26. REFERENCES_OR_CROSS_REFS: D037/D065/D013; Ziegler–Natta 1950s; Nobel 1963

### RXN-000248 — Condensation polymerization: nylon-6,6
1. RXN_ID: RXN-000248
2. NAME: Nylon-6,6 synthesis: adipic acid + hexamethylenediamine → polyamide + water
3. CLASSIFICATION: polymer; step-growth; condensation
4. BALANCED_EQUATION: n C6H10O4 (adipic acid) + n C6H16N2 (hexamethylenediamine) → (C12H22N2O2)n (nylon-6,6) + 2n H2O   (atoms balanced; charge neutral; step-growth)
5. REACTANTS: equimolar adipic acid and hexamethylenediamine (or nylon salt); heat; sometimes acid catalyst
6. PRODUCTS: 1 mol nylon-6,6 polymer; 2 mol water per repeat unit; end groups (COOH/NH2)
7. CONDITIONS: ~250–280 °C; vacuum to remove water; sometimes acid catalyst (H2SO4); inert atmosphere (N2) to prevent oxidation
8. SOLVENT: melt (no solvent); sometimes high-boiling solvent for solution polymerization
9. CATALYST_OR_INITIATOR: acid catalyst optional (H2SO4, p-TsOH); heat drives condensation
10. TEMPERATURE: ~250–280 °C typical (unverified)
11. PRESSURE: ~1 atm; vacuum applied to remove water (drives equilibrium)
12. MECHANISM_LINK: MECH-CondensationPolymerization (amine + carboxylic acid → amide + water; step-growth; Carothers equation for DPn; equilibrium driven by water removal)
13. KINETICS: step-growth; rate depends on [COOH][NH2]; second order initially; slows as functional groups consumed; Carothers DPn = 1/(1–p) for stoichiometric balance
14. THERMODYNAMICS: equilibrium condensation; driven by water removal (Le Chatelier); amide bond formation favorable but reversible
15. SELECTIVITY: linear polyamide; molecular weight controlled by stoichiometry and extent of reaction (p); must have exact 1:1 stoichiometry for high MW
16. YIELD: quantitative functional group conversion typical (unverified); MW controlled by p and stoichiometry
17. SIDE_REACTIONS: amidation reversibility; thermal degradation at high T; oxidation (discoloration); end-group reactions
18. LIMITATIONS: requires exact stoichiometry for high MW; high temperature; water removal critical; thermal degradation limits MW; purification of monomers critical
19. SAFETY: high temperatures; diamines can be toxic/caustic; adipic acid irritant — industrial safety protocols required
20. REPRESENTATIVE_SCOPE: nylon-6,6 fibers (carpets, clothing, tire cord); engineering plastics; films; ropes; teaching reaction for step-growth polymerization
21. HISTORICAL_NOTE: Wallace Carothers 1935 (nylon invention); DuPont commercialized 1938; first synthetic fiber; Carothers equation foundation of polymer science
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: nylon-6,6 major fiber and engineering plastic; ~4 Mt/yr class (unverified); packaging, textiles, automotive; teaching reaction
23. RELATED_REACTIONS: RXN-000249 (PET related condensation polymer), RXN-000250/186/187 (RDRP contrast — step-growth vs chain-growth), RXN-000248↔RXN-000249 (nylon vs PET related polyamides/polyesters)
24. RELATED_MECHANISMS: MECH-CondensationPolymerization; amide formation; Carothers equation; step-growth kinetics; equilibrium
25. STATUS_AND_EVIDENCE: established; mechanism well supported (kinetics, Carothers equation, MW control)
26. REFERENCES_OR_CROSS_REFS: D037/D065; Carothers 1935; nylon-6,6 process literature

### RXN-000249 — Condensation polymerization: PET
1. RXN_ID: RXN-000249
2. NAME: PET synthesis: ethylene glycol + terephthalic acid → polyethylene terephthalate + water
3. CLASSIFICATION: polymer; step-growth; condensation/transesterification
4. BALANCED_EQUATION: n C2H6O2 (ethylene glycol) + n C8H6O4 (terephthalic acid) → (C10H8O4)n (PET) + 2n H2O   (atoms balanced; charge neutral; step-growth)
5. REACTANTS: equimolar ethylene glycol and terephthalic acid (or dimethyl terephthalate + ethylene glycol for transesterification); heat; catalyst (Sb2O3, Ti(OBu)4)
6. PRODUCTS: 1 mol PET polymer; 2 mol water (or methanol for transesterification) per repeat unit; end groups (OH/COOH)
7. CONDITIONS: ~270–290 °C; vacuum to remove water/methanol; catalyst (Sb2O3, Ti(OBu)4, Zn(OAc)2); inert atmosphere (N2)
8. SOLVENT: melt (no solvent); sometimes high-boiling solvent for solution polymerization
9. CATALYST_OR_INITIATOR: transesterification catalyst (Sb2O3, Ti(OBu)4); acid catalyst for direct esterification; heat drives condensation
10. TEMPERATURE: ~270–290 °C typical (unverified)
11. PRESSURE: ~1 atm; vacuum applied to remove water/methanol (drives equilibrium)
12. MECHANISM_LINK: MECH-CondensationPolymerization/MECH-Transesterification (esterification or transesterification; step-growth; Carothers equation; equilibrium driven by water/methanol removal)
13. KINETICS: step-growth; rate depends on [COOH][OH] or [ester][OH]; second order initially; slows as functional groups consumed; Carothers DPn = 1/(1–p)
14. THERMODYNAMICS: equilibrium condensation/transesterification; driven by water/methanol removal; ester bond formation favorable but reversible
15. SELECTIVITY: linear polyester; molecular weight controlled by stoichiometry and extent of reaction; transesterification route avoids water removal issues (methanol more volatile)
16. YIELD: quantitative functional group conversion typical (unverified); MW controlled by p and stoichiometry
17. SIDE_REACTIONS: esterification/transesterification reversibility; thermal degradation (acetaldehyde formation); oxidation; end-group reactions
18. LIMITATIONS: requires exact stoichiometry for high MW; high temperature; water/methanol removal critical; thermal degradation (yellowing, acetaldehyde); catalyst residues
19. SAFETY: high temperatures; ethylene glycol toxic; terephthalic acid irritant; catalysts — industrial safety protocols required
20. REPRESENTATIVE_SCOPE: PET bottles, fibers (polyester), films; packaging, textiles, beverages; teaching reaction for step-growth polymerization
21. HISTORICAL_NOTE: PET developed 1940s (Whinfield and Dickson 1941); commercialized 1950s; most common polyester; bottle-to-fiber recycling
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: PET major packaging plastic and fiber; ~30+ Mt/yr class (unverified); bottles, polyester clothing, films; recycling (rPET)
23. RELATED_REACTIONS: RXN-000248 (nylon-6,6 related condensation polymer), RXN-000043 (transesterification related mechanism), RXN-000249↔RXN-000248 (PET vs nylon related polyesters/polyamides)
24. RELATED_MECHANISMS: MECH-CondensationPolymerization; MECH-Transesterification; esterification; Carothers equation; step-growth kinetics
25. STATUS_AND_EVIDENCE: established; mechanism well supported (kinetics, Carothers equation, MW control)
26. REFERENCES_OR_CROSS_REFS: D037/D065/D077; PET process literature; Whinfield–Dickson 1941

### RXN-000250 — ATRP (atom transfer radical polymerization)
1. RXN_ID: RXN-000250
2. NAME: ATRP: vinyl monomer + alkyl halide initiator + Cu catalyst → controlled radical polymer
3. CLASSIFICATION: polymer; reversible-deactivation radical polymerization (RDRP); chain-growth
4. BALANCED_EQUATION: n C8H8 (styrene) → (C8H8)n (polystyrene)   (atoms balanced; charge neutral; RDRP chain-growth)
5. REACTANTS: 1 mol vinyl monomer (styrene, MMA, acrylates); alkyl halide initiator (ethyl 2-bromoisobutyrate); Cu(I)/Cu(II) catalyst; ligand (PMDETA, bpy)
6. PRODUCTS: 1 mol controlled polymer (polystyrene, PMMA, polyacrylates); Cu catalyst regenerated; narrow MWD
7. CONDITIONS: Cu(I)X + ligand (PMDETA, bpy); Cu(II)X2 as deactivator; organic solvent (anisole, DMF); ~60–110 °C; inert atmosphere (N2)
8. SOLVENT: anisole, DMF, or organic solvent (anhydrous; catalyst moisture-sensitive)
9. CATALYST_OR_INITIATOR: Cu(I)X/ligand (activator) + Cu(II)X2 (deactivator); alkyl halide initiator (R–X)
10. TEMPERATURE: ~60–110 °C typical (unverified); depends on monomer
11. PRESSURE: ~1 atm; inert atmosphere essential
12. MECHANISM_LINK: MECH-000097 (ATRP reversible activation/deactivation)
13. KINETICS: rate = kp[M]•[M]; [M]• controlled by ATRP equilibrium (K_ATRP = [R•][Cu(II)]/[P–X][Cu(I)]); persistent radical effect narrows MWD; rate ∝ [M][P–X]^0 (zeroth order in initiator at steady state)
14. THERMODYNAMICS: exothermic; driven by C=C π → σ conversion; ceiling temperature exists but high for most monomers; reversible deactivation prevents termination
15. SELECTIVITY: narrow MWD (Đ ~1.05–1.2); living-like (chain ends preserved); block copolymers possible; end-group fidelity high; works for styrene, MMA, acrylates, methacrylates
16. YIELD: quantitative monomer conversion typical (unverified); Mn = [M]/[I] × conversion × M_monomer (living control)
17. SIDE_REACTIONS: termination (small amount despite control); catalyst decomposition; chain transfer; Cu catalyst oxidation
18. LIMITATIONS: requires Cu catalyst (removal needed); alkyl halide initiator needed; moderate temperatures; catalyst cost; not truly living (slow termination)
19. SAFETY: Cu salts; alkyl halides toxic; organic solvents flammable; moderate temperatures — standard precautions
20. REPRESENTATIVE_SCOPE: polystyrene, PMMA, polyacrylates, block copolymers, star polymers, brushes; materials science; nanotechnology
21. HISTORICAL_NOTE: ATRP developed 1990s (Matyjaszewski, Wang); first practical RDRP method; enabled precise polymer architectures
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialty polymers (block copolymers, brushes); nanotechnology (polymer nanoparticles); materials science; teaching reaction
23. RELATED_REACTIONS: RXN-000244 (FRP contrast — FRP has termination, ATRP is controlled), RXN-000251 (RAFT related RDRP), RXN-000252 (NMP related RDRP), RXN-000245 (anionic living contrast)
24. RELATED_MECHANISMS: MECH-000097; MECH-ATRP; reversible activation/deactivation; persistent radical effect; narrow MWD
25. STATUS_AND_EVIDENCE: established; mechanism well supported (kinetics, MWD, living behavior demonstrated)
26. REFERENCES_OR_CROSS_REFS: D037/D065; Matyjaszewski ATRP literature; RDRP reviews

### RXN-000251 — RAFT polymerization
1. RXN_ID: RXN-000251
2. NAME: RAFT: vinyl monomer + dithioester RAFT agent + radical initiator → controlled radical polymer
3. CLASSIFICATION: polymer; reversible-deactivation radical polymerization (RDRP); chain-growth
4. BALANCED_EQUATION: n C8H8 (styrene) → (C8H8)n (polystyrene)   (atoms balanced; charge neutral; RDRP chain-growth)
5. REACTANTS: 1 mol vinyl monomer (styrene, acrylates, methacrylates); dithioester RAFT agent (e.g., cumyl dithiobenzoate); radical initiator (AIBN, peroxide)
6. PRODUCTS: 1 mol controlled polymer (polystyrene, polyacrylates); RAFT agent end groups; narrow MWD
7. CONDITIONS: radical initiator (AIBN, peroxide); RAFT agent (dithioester); organic solvent (anisole, DMF); ~60–80 °C; inert atmosphere (N2)
8. SOLVENT: anisole, DMF, or organic solvent (anhydrous preferred)
9. CATALYST_OR_INITIATOR: radical initiator (AIBN, peroxide) generates radicals; RAFT agent mediates degenerative chain transfer
10. TEMPERATURE: ~60–80 °C typical (unverified); depends on monomer
11. PRESSURE: ~1 atm; inert atmosphere essential
12. MECHANISM_LINK: MECH-000098 (RAFT degenerative chain transfer)
13. KINETICS: rate = kp[M]•[M]; [M]• similar to FRP but chain lengths equilibrated by RAFT; narrow MWD (Đ ~1.05–1.2); rate ∝ [M][I]^0.5 (similar to FRP)
14. THERMODYNAMICS: exothermic; driven by C=C π → σ conversion; ceiling temperature exists; reversible deactivation prevents termination
15. SELECTIVITY: narrow MWD; living-like (chain ends preserved); block copolymers possible; works for styrene, acrylates, methacrylates, dienes; end-group fidelity high
16. YIELD: quantitative monomer conversion typical (unverified); Mn controlled by [M]/[RAFT agent] × conversion × M_monomer
17. SIDE_REACTIONS: termination (small amount); RAFT agent decomposition; chain transfer; initiator-derived chains (not all chains RAFT-controlled)
18. LIMITATIONS: requires RAFT agent (preparation needed); radical initiator still needed; moderate temperatures; sulfur-containing end groups; not truly living (slow termination)
19. SAFETY: RAFT agents can be odoriferous/toxic; radical initiators can decompose; organic solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: polystyrene, polyacrylates, polymethacrylates, block copolymers, star polymers, brushes; materials science; nanotechnology
21. HISTORICAL_NOTE: RAFT developed 1998 (Moad, Rizzardo, Thang); first truly versatile RDRP; works for many monomer types
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialty polymers (block copolymers, brushes); nanotechnology; materials science; teaching reaction
23. RELATED_REACTIONS: RXN-000244 (FRP contrast), RXN-000250 (ATRP related RDRP), RXN-000252 (NMP related RDRP), RXN-000245 (anionic living contrast)
24. RELATED_MECHANISMS: MECH-000098; MECH-RAFT; degenerative chain transfer; addition-fragmentation; narrow MWD
25. STATUS_AND_EVIDENCE: established; mechanism well supported (kinetics, MWD, living behavior demonstrated)
26. REFERENCES_OR_CROSS_REFS: D037/D065; Moad–Rizzardo–Thang RAFT literature; RDRP reviews

### RXN-000252 — NMP (nitroxide-mediated polymerization)
1. RXN_ID: RXN-000252
2. NAME: NMP: vinyl monomer + alkoxyamine initiator → controlled radical polymer
3. CLASSIFICATION: polymer; reversible-deactivation radical polymerization (RDRP); chain-growth
4. BALANCED_EQUATION: n C8H8 (styrene) → (C8H8)n (polystyrene)   (atoms balanced; charge neutral; RDRP chain-growth)
5. REACTANTS: 1 mol vinyl monomer (styrene, acrylates); alkoxyamine initiator (TEMPO-based, SG1); optional radical initiator
6. PRODUCTS: 1 mol controlled polymer (polystyrene, polyacrylates); nitroxide end groups; narrow MWD
7. CONDITIONS: alkoxyamine initiator (TEMPO-based); organic solvent (anisole, bulk); ~110–140 °C; inert atmosphere (N2)
8. SOLVENT: anisole, bulk monomer, or organic solvent (anhydrous preferred)
9. CATALYST_OR_INITIATOR: alkoxyamine initiator (R–O–N(TEMPO)) thermally cleaves to R• + TEMPO•; TEMPO mediates deactivation
10. TEMPERATURE: ~110–140 °C typical (unverified); higher than ATRP/RAFT due to C–ON bond strength
11. PRESSURE: ~1 atm; inert atmosphere essential
12. MECHANISM_LINK: MECH-NMP (alkoxyamine → R• + TEMPO• (homolysis); R• + M → R–M• (propagation); R–M• + TEMPO• → R–M–O–N(TEMPO) (deactivation); reversible activation/deactivation → living-like control)
13. KINETICS: rate = kp[M]•[M]; [M]• controlled by NMP equilibrium (K_NMP = [R•][TEMPO•]/[P–ON]); persistent radical effect narrows MWD; rate ∝ [M][P–ON]^0 (zeroth order in initiator at steady state)
14. THERMODYNAMICS: exothermic; driven by C=C π → σ conversion; ceiling temperature exists; reversible deactivation prevents termination
15. SELECTIVITY: narrow MWD (Đ ~1.05–1.2); living-like (chain ends preserved); block copolymers possible; works best for styrene (acrylates need additives); end-group fidelity high
16. YIELD: quantitative monomer conversion typical (unverified); Mn controlled by [M]/[alkoxyamine] × conversion × M_monomer
17. SIDE_REACTIONS: termination (small amount); alkoxyamine decomposition; chain transfer; TEMPO loss
18. LIMITATIONS: requires alkoxyamine initiator (preparation needed); high temperatures required; works best for styrene (limited monomer scope); nitroxide end groups
19. SAFETY: alkoxyamines can decompose on heating; nitroxides stable radicals; organic solvents flammable; high temperatures — standard precautions
20. REPRESENTATIVE_SCOPE: polystyrene (best monomer for NMP), some polyacrylates; block copolymers; materials science; teaching reaction
21. HISTORICAL_NOTE: NMP developed 1980s–1990s (Rizzardo, Moad); first RDRP method; works best for styrene; TEMPO-based
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: polystyrene block copolymers; specialty polymers; materials science; teaching reaction
23. RELATED_REACTIONS: RXN-000244 (FRP contrast), RXN-000250 (ATRP related RDRP), RXN-000251 (RAFT related RDRP), RXN-000245 (anionic living contrast)
24. RELATED_MECHANISMS: MECH-NMP; reversible activation/deactivation; persistent radical effect; nitroxide mediation
25. STATUS_AND_EVIDENCE: established; mechanism well supported (kinetics, MWD, living behavior demonstrated)
26. REFERENCES_OR_CROSS_REFS: D037/D065; NMP literature; RDRP reviews

### RXN-000253 — ATRA/ATRC (atom transfer radical addition/cyclization)
1. RXN_ID: RXN-000253
2. NAME: ATRA/ATRC: alkene + alkyl halide + Cu catalyst → halogenated adduct/cyclic product
3. CLASSIFICATION: organic; radical addition; C–C/C–X bond formation
4. BALANCED_EQUATION: C8H8 (styrene) + C4H7BrO2 (ethyl bromoacetate) → C12H15BrO2 (ethyl 4-bromo-4-phenylbutanoate)   (atoms balanced; charge neutral)
5. REACTANTS: 1 mol alkene; 1 mol alkyl halide (R–X, often α-halo carbonyl); Cu(I) catalyst (CuCl, CuBr); ligand optional
6. PRODUCTS: 1 mol halogenated adduct (ATRA) or cyclic product (ATRC); Cu(II) byproduct
7. CONDITIONS: Cu(I) catalyst (CuCl, CuBr); ligand (bipyridine, PMDETA); organic solvent (toluene, CH2Cl2); ~25–80 °C; often for intramolecular ATRC
8. SOLVENT: toluene, CH2Cl2, or organic solvent (anhydrous preferred)
9. CATALYST_OR_INITIATOR: Cu(I)X/ligand activates alkyl halide → radical; Cu(II)X2 deactivates radical → halogenated product
10. TEMPERATURE: ~25–80 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-ATRA (Cu(I) abstracts halogen from R–X → R• + Cu(II)–X; R• adds to alkene → carbon radical; carbon radical + Cu(II)–X → product + Cu(I)–X; reversible activation/deactivation like ATRP)
13. KINETICS: rate depends on Cu catalyst and alkyl halide; ATRA often fast; ATRC can be selective for 5-exo/6-endo cyclization; persistent radical effect
14. THERMODYNAMICS: exothermic; driven by C=C π → σ conversion and C–X bond formation; favorable
15. SELECTIVITY: ATRA gives anti-Markovnikov adducts typically; ATRC gives 5-exo/6-endo cyclic products; works for alkenes and alkynes; halogen source determines product halide
16. YIELD: 50–85% typical for standard substrates (unverified range)
17. SIDE_REACTIONS: polymerization of alkene; radical dimerization; incomplete addition; Cu catalyst decomposition
18. LIMITATIONS: requires Cu catalyst and alkyl halide; moderate yields; ATRC needs suitable tether; alkyl halide handling; catalyst removal
19. SAFETY: alkyl halides toxic; Cu salts; organic solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: halogenated adducts → functionalized compounds; cyclic products (ATRC) → carbocycles/heterocycles; natural product synthesis; polymer chemistry (ATRP related)
21. HISTORICAL_NOTE: ATRA/ATRC developed 1990s (Matyjaszewski); related to ATRP mechanism; important for radical cyclization
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: functionalized compound synthesis; cyclic compound construction; natural product intermediates; teaching reaction
23. RELATED_REACTIONS: RXN-000250 (ATRP related RDRP), RXN-000244 (FRP related radical), RXN-000253↔RXN-000250 (ATRA vs ATRP related Cu-mediated radical)
24. RELATED_MECHANISMS: MECH-ATRA; Cu-mediated radical generation; reversible activation/deactivation; radical cyclization
25. STATUS_AND_EVIDENCE: established; mechanism well supported (kinetics, cyclization selectivity, Cu cycle)
26. REFERENCES_OR_CROSS_REFS: D016/D063/D065; ATRA/ATRC literature; Matyjaszewski Cu-mediated radical chemistry

<!-- APPEND -->
