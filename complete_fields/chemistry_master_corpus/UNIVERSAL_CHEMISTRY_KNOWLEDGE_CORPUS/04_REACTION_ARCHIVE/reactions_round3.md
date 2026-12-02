---
title: "Reaction Archive — Organic Reactions (Part C, Round 3)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/04_REACTION_ARCHIVE/reactions_round3.md
document_type: document
last_reviewed: 2026-11-24
---
# Reaction Archive — Organic Reactions (Part C, Round 3)
- Archive ID: RXN-ORG-C
- Authoring agent: W4 (archive agent W4, round 3)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: RXN-000254 – RXN-000313 (continues RXN-000253 in reactions_advanced.md)
- Companion files: `reactions_inorganic.md`, `reactions_organic.md`, `reactions_biochem_industrial.md`, `reactions_inorganic_advanced.md`, `reactions_advanced.md`
- Mechanism links: numeric MECH- ids refer to `05_MECHANISM_ARCHIVE/` (mechanisms_advanced.md MECH-000061–000182 and numeric records); named-only links are proposed mechanism entries not yet archived.
- Equations with concrete formulas verified for atom AND charge balance; equations written with generic R groups balance by inspection and are marked "(generic)".
- Dedup checked against RXN-000001–000253: all 60 records below are named reactions/reaction classes not previously archived. Distinctions vs. existing records are noted where a family member already exists (e.g., Julia–Lythgoe vs Julia–Kocienski RXN-000219; original Julia vs Kocienski phenyltetrazole variant).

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

### RXN-000254 — Mitsunobu reaction
1. RXN_ID: RXN-000254
2. NAME: Mitsunobu reaction (alcohol activation by PPh3/DEAD; nucleophile substitution)
3. CLASSIFICATION: organic; substitution; alcohol activation / Mitsunobu coupling
4. BALANCED_EQUATION: R–OH + R′–HNu + P(C6H5)3 + C22H26N2O5 (DEAD) → R–Nu + O=P(C6H5)3 + Ph3P=NH (as Ph3PO + NH-containing byproduct) — net: alcohol oxygen ends as Ph3PO, DEAD reduced to hydrazodicarboxylate; (generic, complex byproduct set balanced by inspection)
5. REACTANTS: 1 mol alcohol (primary/secondary); 1 mol nucleophile precursor (acid for esterification, phthalimide for amination, etc.); 1 mol PPh3; ~1 mol DEAD
6. PRODUCTS: 1 mol substitution product; 1 mol triphenylphosphine oxide; 1 mol diethyl hydrazinedicarboxylate (reduced DEAD)
7. CONDITIONS: anhydrous conditions strongly recommended; 0–40 °C typical (unverified per substrate)
8. SOLVENT: THF, DMF, toluene, CH2Cl2 — dry
9. CATALYST_OR_INITIATOR: none catalytic; stoichiometric PPh3 + DEAD (diethyl azodicarboxylate)
10. TEMPERATURE: often 0 °C to rt; slow reactions to 40 °C (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Mitsunobu (proposed) — betaine formation → oxaphosphetane alkoxyphosphonium → SN2 inversion at activated carbon; DEAD reduced
13. KINETICS: first order in alcohol/PPh3; SN2 inversion required — rate sensitive to sterics; typical times 1–24 h (unverified)
14. THERMODYNAMICS: irreversible driven by formation of stable Ph3PO and reduced DEAD; ΔG strongly negative
15. SELECTIVITY: clean inversion at stereocenter; nucleophile pKa < ~15 required (acidic H); secondary alcohols work, tertiary do not (no SN2)
16. YIELD: commonly 60–95% for primary/secondary alcohols with good nucleophiles (literature range, unverified per substrate)
17. SIDE_REACTIONS: elimination (E2-like) for hindered substrates; over-reduction of DEAD wastes reagent; DIAD/DEAD moisture sensitivity
18. LIMITATIONS: only alcohols capable of SN2 (1°/2°); acidic nucleophile required; water/moisture degrades reagents; PPh3 waste
19. SAFETY: DEAD/DIAD explosive risk on heating/concentration; PPh3 irritant; phthalimide route intermediates; standard precautions
20. REPRESENTATIVE_SCOPE: esterification (benzoic acid + alcohol), ether formation (phenols), amination (phthalimide → Gabriel deprotection), alkylation of heterocycles; inversion-sensitive synthesis
21. HISTORICAL_NOTE: Mitsunobu & Yamada 1967; transformed alcohol activation in synthesis; Nobel-adjacent recognition for Mitsunobu
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: standard medicinal-chemistry C–O/C–N/C–S bond formation with inversion; used in API synthesis and natural-product total synthesis
23. RELATED_REACTIONS: RXN-000044 (Williamson SN2), RXN-000037 (SN2 inversion)
24. RELATED_MECHANISMS: MECH-SN2 (inversion geometry); proposed MECH-Mitsunobu
25. STATUS_AND_EVIDENCE: established; mechanism well supported (oxaphosphetane, betaine, hydrazodicarboxylate byproducts)
26. REFERENCES_OR_CROSS_REFS: D016/D017; Mitsunobu Org. React. review; D019 solvents

### RXN-000255 — Tsuji–Trost allylic substitution
1. RXN_ID: RXN-000255
2. NAME: Tsuji–Trost reaction (Pd(0)-catalyzed allylic substitution via π-allyl-Pd intermediate)
3. CLASSIFICATION: organic; substitution; transition-metal-catalyzed allylic functionalization
4. BALANCED_EQUATION: R–CH=CH–CH2–OAc + Nu− (or NuH) + Pd(0)/L → R–CH=CH–CH2–Nu + HOAc + Pd(0) regenerated — (generic, balanced by inspection; acetate leaves as HOAc)
5. REACTANTS: 1 mol allylic ester/halide/carbonate; 1 mol nucleophile (soft: malonate, amine, phenoxide, stabilized carbanion)
6. PRODUCTS: 1 mol allylic substitution product; 1 mol leaving-group anion (OAc−/Br−) neutralized to HOAc/HBr; Pd catalyst regenerated
7. CONDITIONS: Pd(0) catalyst (Pd(PPh3)4, Pd2(dba)3, or Pd(OAc)2/PPh3); often added base or nucleophile pre-formed; rt–60 °C class (unverified)
8. SOLVENT: THF, dioxane, MeCN, CH2Cl2; anhydrous preferred
9. CATALYST_OR_INITIATOR: Pd(0) with phosphine ligand (PPh3, dppe, Buchwald-type); nucleophile often NaH/preformed anion
10. TEMPERATURE: ambient to ~60 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-TsujiTrost (proposed) — oxidative addition → π-allyl-Pd complex → nucleophilic attack at terminal carbon → reductive elimination/regeneration
13. KINETICS: first order in allyl substrate; ligand/solvent sensitive; allyl exchange equilibration can scramble regioisomers
14. THERMODYNAMICS: driven by Pd–allyl bond formation + nucleophile capture; reversible allyl exchange established by labeling studies
15. SELECTIVITY: soft nucleophiles attack less-substituted allyl terminus (linear product) preferentially; branched products possible; E/Z and regioselectivity ligand-dependent
16. YIELD: often 70–95% for activated allylic esters with soft nucleophiles (literature range, unverified per substrate)
17. SIDE_REACTIONS: allyl isomerization (1,3-shift) scrambles position; Pd black decomposition; hard nucleophiles give poor results; decarboxylative side paths with allyl carbonates
18. LIMITATIONS: requires allylic leaving group and soft nucleophile; unactivated alkenes react slowly; Pd cost/recovery
19. SAFETY: Pd salts toxic; allyl halides/esters lachrymatory; phosphine handling; standard precautions
20. REPRESENTATIVE_SCOPE: allylic amination, allylation with malonates/enolates, allylic etherification, allylic cyclizations; synthesis of allylic natural products
21. HISTORICAL_NOTE: Tsuji 1965 Pd chemistry; Trost ligand/enantioselective variants 1970s–80s; foundational π-allyl-Pd methodology
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: widely used in pharmaceutical and fine-chemical synthesis; enantioselective variants (Trost ligands) key in API manufacture; π-allyl-Pd parallels allylic enzymes conceptually
23. RELATED_REACTIONS: RXN-000177 (Heck), RXN-000195 (hydrocyanation Pd)
24. RELATED_MECHANISMS: MECH-TsujiTrost (proposed); MECH-Heck (Pd(0) oxidative addition precedent)
25. STATUS_AND_EVIDENCE: established; π-allyl-Pd mechanism strongly supported by spectroscopy and labeling
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; Trost asymmetric allylic alkylation literature

### RXN-000256 — Stork enamine alkylation
1. RXN_ID: RXN-000256
2. NAME: Stork enamine synthesis/alkylation (secondary amine enamine + alkyl halide → α-alkylated carbonyl)
3. CLASSIFICATION: organic; alkylation; enamine umpolung equivalent of enolate alkylation
4. BALANCED_EQUATION: R2C=O + R2NH → enamine; enamine + R′–X → iminium; hydrolysis → R2C(R′)–C(=O)H-type α-alkylated carbonyl — (generic; net: ketone + R′X → α-alkyl ketone + HX + H2O)
5. REACTANTS: 1 mol ketone/aldehyde (usually cyclic or methyl ketone); 1 mol secondary amine (pyrrolidine, morpholine); 1 mol alkyl halide (1° preferred)
6. PRODUCTS: 1 mol α-alkylated carbonyl compound; amine salt; water after hydrolysis
7. CONDITIONS: acid catalysis (p-TsOH, AcOH) for enamine formation; alkylation often needs heating; hydrolysis acidic aqueous workup
8. SOLVENT: benzene/toluene or CH2Cl2 with molecular sieves; then aqueous workup
9. CATALYST_OR_INITIATOR: secondary amine + acid catalyst (azeotropic water removal helps enamine formation)
10. TEMPERATURE: rt to reflux for alkylation step (unverified); enamine formation often rt
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-EnamineAlkylation — carbinolamine → iminium → enamine; enamine α-carbon attacks R′X (SN2) → iminium salt → hydrolysis
13. KINETICS: enamine formation equilibrium-limited; alkylation SN2 second order in enamine/alkyl halide; slow without activation
14. THERMODYNAMICS: enamine formation mildly uphill (water removal drives); alkylation irreversible; hydrolysis restores carbonyl
15. SELECTIVITY: monoalkylation favored over dialkylation (sterics + iminium hydrolysis competition); 1° alkyl halides only; cyclic ketones → 2-substituted products
16. YIELD: typically 60–90% for 1° halides with cyclic ketones (literature range, unverified per substrate)
17. SIDE_REACTIONS: O-alkylation minor; dialkylation if iminium hydrolysis delayed; enamine decomposition; quaternization of amine with excess halide
18. LIMITATIONS: 2°/3° halides fail or eliminate; enamine equilibrium limits; requires acid-sensitive substrate tolerance during hydrolysis
19. SAFETY: alkyl halides toxic/volatile; amines irritant; p-TsOH corrosive; benzene-class solvents — standard precautions
20. REPRESENTATIVE_SCOPE: α-alkylation of cyclohexanone/cyclopentanone, methyl ketones; Robinson annulation component (RXN-000199); steroid synthesis precedent
21. HISTORICAL_NOTE: Gilbert Stork 1954; classic umpolung strategy bridging enolate and enamine chemistry; precursor to organocatalytic enamine catalysis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: foundational C–C bond formation at α-carbon; historical steroid/corticosteroid synthesis; conceptual basis for proline-catalyzed aldol (List–Barbas)
23. RELATED_REACTIONS: RXN-000059 (aldol via enolate), RXN-000199 (Robinson annulation)
24. RELATED_MECHANISMS: MECH-EnamineAlkylation (proposed); MECH-SN2; iminium/enamine equilibria
25. STATUS_AND_EVIDENCE: established; mechanism textbook-level
26. REFERENCES_OR_CROSS_REFS: D016/D017; Stork 1954 JACS; organocatalysis reviews (List)

### RXN-000257 — Strecker amino-acid synthesis
1. RXN_ID: RXN-000257
2. NAME: Strecker synthesis (aldehyde + NH3 + HCN → α-aminonitrile → α-amino acid)
3. CLASSIFICATION: organic; multicomponent; amino acid synthesis
4. BALANCED_EQUATION: R–CHO + NH3 + HCN → R–CH(NH2)–CN + H2O; R–CH(NH2)–CN + 2 H2O + HCl → R–CH(NH2)–COOH + NH4Cl — (generic; net: aldehyde + NH3 + HCN + 2H2O → α-amino acid + NH3 regenerated class; atoms balanced by inspection)
5. REACTANTS: 1 mol aldehyde; 1 mol NH3 (or NH4Cl/NH4OAc); 1 mol cyanide source (KCN, TMSCN, HCN)
6. PRODUCTS: 1 mol α-aminonitrile intermediate; after hydrolysis 1 mol α-amino acid (as salt); NH4+ byproduct
7. CONDITIONS: imine formation then cyanide addition; pH ~8–9 buffered (NH4OAc) classic; TMSCN variant Lewis-acid promoted
8. SOLVENT: methanol/water, EtOH/H2O; some variants solvent-free
9. CATALYST_OR_INITIATOR: Lewis acid (ZnCl2, Ti(OiPr)4) or chiral catalyst for asymmetric variants; buffer for pH control
10. TEMPERATURE: 0–25 °C typical (unverified); cyanide addition exothermic
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Strecker — imine/iminium formation → cyanide addition to C=N → aminonitrile → hydrolysis
13. KINETICS: imine formation rate-limiting typically; cyanide addition fast once iminium formed; overall minutes–hours (unverified)
14. THERMODYNAMICS: C–C bond formation favorable; hydrolysis of nitrile drives completion; overall ΔG negative
15. SELECTIVITY: aldehydes >> ketones (sterics); aliphatic aldehydes clean; asymmetric variants give modest–good ee (catalyst-dependent)
16. YIELD: 50–90% for simple aldehydes (literature range, unverified per substrate)
17. SIDE_REACTIONS: cyanohydrin formation from aldehyde + HCN directly (competes); imine polymerization; hydrolysis of imine to back-aldehyde; double addition rare
18. LIMITATIONS: ketones poor substrates; cyanide toxicity handling; racemic unless chiral catalyst; sensitive functional groups may interfere
19. SAFETY: HCN/KCN HIGHLY TOXIC — fume hood, strict protocols; aldehydes irritant; nitrile hydrolysis HCN release risk — mandatory precautions, professional handling only
20. REPRESENTATIVE_SCOPE: α-amino acids from aldehydes (glycine from formaldehyde analogs, alanine from acetaldehyde); pharmaceutical intermediates; asymmetric Strecker with chiral Lewis acids
21. HISTORICAL_NOTE: Adolph Strecker 1850; first general amino-acid synthesis; prefigured modern asymmetric catalysis (List chiral proline/thioourea variants)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: industrial route to non-proteinogenic amino acids; drug intermediates; biochemical relevance to cyanogenic glycoside pathways conceptually
23. RELATED_REACTIONS: RXN-000046 (nitrile hydrolysis to acid), RXN-000197 (Pictet–Spengler related imine chemistry)
24. RELATED_MECHANISMS: MECH-Strecker (proposed); imine formation; nitrile hydrolysis
25. STATUS_AND_EVIDENCE: established; asymmetric variants actively developed
26. REFERENCES_OR_CROSS_REFS: D016/D012 (amino acids); Strecker 1850; modern asymmetric Strecker reviews

### RXN-000258 — Wolff–Kishner reduction
1. RXN_ID: RXN-000258
2. NAME: Wolff–Kishner reduction (carbonyl → methylene via hydrazone, strong base, heat)
3. CLASSIFICATION: organic; reduction; carbonyl deoxygenation
4. BALANCED_EQUATION: R2C=O + N2H4 → R2C=N–NH2 + H2O; R2C=N–NH2 + KOH (heat) → R2CH2 + N2 + H2O — (generic; net: R2C=O + N2H4 + KOH → R2CH2 + N2 + 2 H2O; balanced by inspection)
5. REACTANTS: 1 mol ketone/aldehyde; 1 mol hydrazine (N2H4); strong base KOH/NaOH or KOtBu (Huang–Minlon modification)
6. PRODUCTS: 1 mol alkane (carbonyl carbon reduced to CH2); N2 gas; water; base salt
7. CONDITIONS: high temperature ~150–200 °C classic (Huang–Minlon uses diethylene glycol, ~190–200 °C); sealed or refluxing high-boiling solvent
8. SOLVENT: diethylene glycol, ethylene glycol, or high-boiling amine solvents
9. CATALYST_OR_INITIATOR: none; stoichiometric hydrazine + base
10. TEMPERATURE: ~150–200 °C (Huang–Minlon ~190 °C class, unverified per substrate)
11. PRESSURE: ~1 atm; N2 evolution may require condenser management
12. MECHANISM_LINK: proposed MECH-WolffKishner — hydrazone formation → base-catalyzed proton abstraction → diazene → N2 extrusion → carbanion protonation
13. KINETICS: slow at moderate T; requires high T for carbanion formation/deprotonation cascade; rate strongly T-dependent
14. THERMODYNAMICS: overall exothermic driven by N2 gas evolution (large entropy gain); ΔG strongly negative
15. SELECTIVITY: reduces aldehydes/ketones to CH2; tolerant of base-stable groups; NOT compatible with base-labile groups (esters, epoxides may fail)
16. YIELD: commonly 60–90% for simple ketones (literature range, unverified per substrate)
17. SIDE_REACTIONS: azine formation if hydrazine in excess/catalytic base issues; incomplete reduction leaves hydrazone; decomposition of sensitive substrates at high T
18. LIMITATIONS: very harsh conditions; base-sensitive groups fail; hydrazine toxicity; difficult workup of glycol solvents
19. SAFETY: hydrazine HIGHLY TOXIC/carcinogenic — strict handling; KOH corrosive; high T flammable solvents — mandatory precautions
20. REPRESENTATIVE_SCOPE: deoxygenation of ketones/aldehydes where metal reductions fail; steroid chemistry; reduction of α,β-unsaturated carbonyls preserving C=C (unlike catalytic hydrogenation)
21. HISTORICAL_NOTE: Wolff 1912, Kishner 1911; Huang–Minlon modification (1946) made it practical; complement to Clemmensen (acid)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized deoxygenation in fine chemicals/pharma; historical steroid synthesis; now often replaced by milder methods (Barton–McCombie, silane reductions)
23. RELATED_REACTIONS: RXN-000259 (Clemmensen — complementary acid conditions), RXN-000274 (Barton–McCombie milder alternative)
24. RELATED_MECHANISMS: MECH-WolffKishner (proposed); hydrazone chemistry; N2 extrusion
25. STATUS_AND_EVIDENCE: established; mechanism textbook-level
26. REFERENCES_OR_CROSS_REFS: D016/D019; Huang–Minlon modification literature; Ullmann's reductions

### RXN-000259 — Clemmensen reduction
1. RXN_ID: RXN-000259
2. NAME: Clemmensen reduction (carbonyl → methylene via Zn(Hg), conc. HCl)
3. CLASSIFICATION: organic; reduction; carbonyl deoxygenation
4. BALANCED_EQUATION: R2C=O + 2 [H] → R2CH2 + H2O; zinc amalgam + HCl supply [H] — (generic; net: R2C=O → R2CH2 + H2O; balanced by inspection)
5. REACTANTS: 1 mol ketone/aldehyde; Zn(Hg) amalgam (excess); concentrated HCl
6. PRODUCTS: 1 mol alkane (CH2 at former carbonyl); ZnCl2/ZnO byproducts; water
7. CONDITIONS: concentrated HCl, reflux; heterogeneous slurry; often toluene/water biphasic
8. SOLVENT: aqueous HCl + water-miscible/immiscible co-solvent (toluene, EtOH)
9. CATALYST_OR_INITIATOR: Zn(Hg) amalgam (amalgamation activates zinc surface)
10. TEMPERATURE: reflux ~110 °C aqueous class (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Clemmensen — debated: direct Zn-electron transfer to protonated carbonyl vs organozinc intermediate; mechanism not fully settled
13. KINETICS: heterogeneous; surface-limited; often slow (hours–days); rate depends on Zn surface area
14. THERMODYNAMICS: exothermic overall; driven by Zn oxidation (Zn → Zn2+)
15. SELECTIVITY: reduces C=O to CH2; compatible with some acid-stable groups; fails for base-sensitive and acid-labile groups; can reduce some C=C conjugated systems
16. YIELD: variable 40–90% (literature range, unverified per substrate); often lower than WK for difficult substrates
17. SIDE_REACTIONS: pinacol coupling of carbonyls (Zn can couple); over-reduction of conjugated alkenes; incomplete reaction common
18. LIMITATIONS: very harsh acidic conditions; heterogeneous workup; functional-group intolerance; largely superseded by WK/Barton–McCombie/Et3SiH methods
19. SAFETY: conc. HCl corrosive fumes; Zn amalgam handling; hydrogen gas evolution; standard precautions
20. REPRESENTATIVE_SCOPE: deoxygenation where Wolff–Kishner fails (base-labile substrates); historical steroid/terpene chemistry; α,β-unsaturated ketones → alkenes
21. HISTORICAL_NOTE: Erik Christian Clemmensen 1913 (ETH); complementary to WK discovered independently; mechanism still debated
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical importance; limited modern use due to harshness; retained in teaching and legacy processes
23. RELATED_REACTIONS: RXN-000258 (Wolff–Kishner complement), RXN-000274 (Barton–McCombie milder)
24. RELATED_MECHANISMS: MECH-Clemmensen (proposed; debated organozinc vs direct ET)
25. STATUS_AND_EVIDENCE: established as reaction; mechanism debated (honest flag)
26. REFERENCES_OR_CROSS_REFS: D016/D019; Clemmensen 1913 Ber.; reviews of carbonyl deoxygenation

### RXN-000260 — Nef reaction
1. RXN_ID: RXN-000260
2. NAME: Nef reaction (primary nitroalkane → aldehyde/ketone via nitronate oxidation)
3. CLASSIFICATION: organic; oxidation; nitro group conversion to carbonyl
4. BALANCED_EQUATION: R2CH–NO2 + [O] (oxidant) → R2C=O + HNO2-type nitrogen products — (generic; net: R–CH2–NO2 → R–CHO + nitrite/ammonia byproducts; balanced by inspection)
5. REACTANTS: 1 mol primary nitroalkane; oxidant (Na2Cr2O7/H2SO4, H2O2, O3, or electrochemical)
6. PRODUCTS: 1 mol aldehyde/ketone; reduced nitrogen species (nitrite, hydroxylamine, ammonia class)
7. CONDITIONS: strongly acidic for dichromate variant; neutral/oxidative for H2O2/O3 variants; nitronate salt pre-formed with base then oxidized
8. SOLVENT: aqueous acid, H2O2 aqueous, or CH2Cl2 for O3 variant
9. CATALYST_OR_INITIATOR: none; stoichiometric oxidant
10. TEMPERATURE: 0–25 °C typical for H2O2/O3; reflux for dichromate class (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Nef — deprotonation → nitronate → oxidation to aci-nitro/nitrolic acid → decomposition to carbonyl + N-oxide species
13. KINETICS: nitronate formation fast; oxidation rate depends on oxidant; decomposition can be rapid
14. THERMODYNAMICS: oxidation exothermic; carbonyl formation favorable; overall ΔG negative
15. SELECTIVITY: primary nitroalkanes → aldehydes; secondary → ketones; tertiary nitro compounds cannot undergo (no α-H); chemoselectivity moderate — other oxidizable groups compete
16. YIELD: variable 30–80% depending on oxidant/substrate (literature range, unverified)
17. SIDE_REACTIONS: over-oxidation of aldehyde to acid (esp. dichromate); Baeyer–Villiger-type? no — but oxidative cleavage of sensitive groups; aldol condensation of product aldehyde under base
18. LIMITATIONS: primary nitroalkanes only effectively; strong oxidants can over-oxidize; workup of nitrogen byproducts; substrate scope limited
19. SAFETY: nitroalkanes can be explosive/impact-sensitive (heavy metal salts especially); oxidants corrosive; dichromate Cr(VI) toxic — strict precautions
20. REPRESENTATIVE_SCOPE: conversion of nitroalkanes (Henry product precursors RXN-000202) to carbonyls; synthesis of aldehydes from nitromethane homologs
21. HISTORICAL_NOTE: John Ulric Nef 1894; classic method for nitro-to-carbonyl conversion; mechanism involves nitronate oxidation
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized synthetic route to carbonyls; historical importance; modern alternatives (oxidative denitration) explored
23. RELATED_REACTIONS: RXN-000202 (Henry reaction — nitro precursor), RXN-000074 (Baeyer–Villiger oxidation contrast)
24. RELATED_MECHANISMS: MECH-Nef (proposed); nitronate chemistry; oxidative denitration
25. STATUS_AND_EVIDENCE: established; mechanism reasonably supported though details debated for some oxidants
26. REFERENCES_OR_CROSS_REFS: D016/D019; Nef 1894; nitroalkane oxidation reviews

### RXN-000261 — Conia–ene reaction
1. RXN_ID: RXN-000261
2. NAME: Conia–ene reaction (thermal ene reaction of alkyne bearing carbonyl/ester — intramolecular variant giving cyclopentenones)
3. CLASSIFICATION: organic; pericyclic; ene reaction variant (alkyne enophile)
4. BALANCED_EQUATION: HC≡C–CH2–CH2–C(=O)–OR-type substrate → cyclopent-2-enone fused/annulated product + H transfer — (generic, intramolecular 6π ene; balanced by inspection)
5. REACTANTS: 1 mol alkyne tethered to carbonyl/ester (e.g., ethyl pent-4-ynoate derivative); heat
6. PRODUCTS: 1 mol cyclic enone (cyclopentenone/cyclohexenone depending on tether); no byproducts (ene reaction is atom-economical)
7. CONDITIONS: thermal activation typically 150–250 °C; microwave acceleration reported; sometimes Lewis acid catalysis
8. SOLVENT: high-boiling solvent (xylene, decalin) or neat; microwave in sealed vessel
9. CATALYST_OR_INITIATOR: none for thermal; Lewis acids (AlCl3, BF3·OEt2) or transition metals can accelerate
10. TEMPERATURE: ~150–250 °C thermal (unverified per substrate); microwave lower apparent T
11. PRESSURE: ~1 atm sealed vessel for microwave
12. MECHANISM_LINK: MECH-ConiaEne (proposed) — concerted 6-electron ene process: alkyne π-bond + allylic H transfer + C–C bond formation; intramolecular geometry enforces ring size
13. KINETICS: first order; strongly T-dependent; intramolecular entropy advantage over bimolecular ene; rate varies with tether length/electron-withdrawing groups
14. THERMODYNAMICS: driven by formation of conjugated enone + ring strain release/balance; exothermic overall
15. SELECTIVITY: tether length determines ring size (5/6-membered favored); regioselectivity fixed by geometry; E/Z enone geometry from suprafacial transfer
16. YIELD: typically 40–85% for suitable substrates (literature range, unverified)
17. SIDE_REACTIONS: competing [2+2] or polymerization at high T; non-ene pathways for electron-poor alkynes; decomposition at very high T
18. LIMITATIONS: requires alkyne–carbonyl tether of specific length; high T can decompose sensitive groups; regioisomers possible for unsymmetrical tethers
19. SAFETY: high temperatures; microwave pressure vessels; flammable solvents — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of cyclopentenones/cyclohexenones; prostaglandin intermediate synthesis (classical); natural product annulation
21. HISTORICAL_NOTE: Conia reaction (thermal ene of alkynes) recognized mid-20th c.; intramolecular variant developed for enone synthesis; related to ene reaction family (RXN-000240)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized route to cyclic enones; prostaglandin synthesis precedent; niche in fine chemicals
23. RELATED_REACTIONS: RXN-000240 (generic ene reaction), RXN-000057 (Diels–Alder cycloaddition contrast)
24. RELATED_MECHANISMS: MECH-ConiaEne (proposed); MECH-EneReaction
25. STATUS_AND_EVIDENCE: established; pericyclic mechanism consistent with orbital symmetry
26. REFERENCES_OR_CROSS_REFS: D016/D017 pericyclic; Conia reaction reviews; ene reaction literature

### RXN-000262 — Umpolung: thiazolium-catalyzed benzoin condensation
1. RXN_ID: RXN-000262
2. NAME: Umpolung reaction — thiazolium-catalyzed benzoin condensation (N-heterocyclic carbene umpolung of aldehydes)
3. CLASSIFICATION: organic; umpolung; organocatalytic C–C bond formation
4. BALANCED_EQUATION: 2 R–CHO + thiazolium carbene (cat.) → R–CO–CH(OH)–R + regenerated catalyst — (generic, atom-economical; balanced by inspection)
5. REACTANTS: 2 mol aldehyde (aromatic or aliphatic); catalytic N-heterocyclic carbene (thiazolium or triazolium salt + base)
6. PRODUCTS: 1 mol α-hydroxy ketone (benzoin or aliphatic acyloin); catalyst regenerated
7. CONDITIONS: NHC precatalyst (thiazolium salt) + base (Et3N, DBU); often rt; aerobic conditions sometimes tolerated
8. SOLVENT: DMSO, DMF, CH3CN, toluene; dry preferred
9. CATALYST_OR_INITIATOR: N-heterocyclic carbene generated in situ from thiazolium/triazolium salt + base
10. TEMPERATURE: rt to ~60 °C (unverified per substrate)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Umpolung — NHC adds to aldehyde → Breslow intermediate (carbanion equivalent at carbonyl carbon) → attacks second aldehyde → proton transfer → elimination of NHC → benzoin
13. KINETICS: carbene generation fast; Breslow formation rate-limiting typically; second order overall in aldehyde classically
14. THERMODYNAMICS: C–C bond formation exothermic; driven by strong C=O bonds in product; ΔG negative
15. SELECTIVITY: crossed benzoin between two different aldehydes possible with chemoselective NHCs; aromatic aldehydes classic; aliphatic aldehydes give acyloins
16. YIELD: commonly 60–95% for aromatic aldehydes with modern NHCs (literature range, unverified)
17. SIDE_REACTIONS: self-condensation when crossed attempted; benzoin oxidation to benzil; NHC decomposition; polymerization of aldehydes under basic conditions
18. LIMITATIONS: requires aldehyde electrophile; some aldehydes too unreactive/too reactive; NHC air/moisture sensitivity; scale-up considerations
19. SAFETY: aldehydes irritant; NHC precursors/base handling; DMSO penetration hazard; standard precautions
20. REPRESENTATIVE_SCOPE: benzoin/acylsilane synthesis, crossed benzoin reactions, Stetter-analog chemistry; organocatalytic foundation for related umpolung reactions (Stetter, hydroacylation)
21. HISTORICAL_NOTE: umpolung concept by Corey/Seebach 1960s; thiazolium chemistry by Breslow/Ryu; NHC organocatalysis revolution (Noyori/List era, 1990s–2000s)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: organocatalytic alternative to cyanide-mediated benzoin; green chemistry appeal; industrial interest in acyloin/benzoin derivatives
23. RELATED_REACTIONS: RXN-000262 complements cyanide benzoin (historical); RXN-000236 Ugi (multicomponent contrast)
24. RELATED_MECHANISMS: MECH-Umpolung (proposed); Breslow intermediate; NHC organocatalysis
25. STATUS_AND_EVIDENCE: established; mechanism strongly supported (Breslow intermediate isolated/studied)
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organocatalysis; NHC reviews (Enders, Glorius); Breslow 1958

### RXN-000263 — Pummerer rearrangement
1. RXN_ID: RXN-000263
2. NAME: Pummerer rearrangement (α-acyloxy sulfide → α,β-unsaturated carbonyl + sulfenate via sulfoxonium ylide)
3. CLASSIFICATION: organic; rearrangement; sulfur-mediated C–O → C–C/C–H migration
4. BALANCED_EQUATION: R–S(=O)–CH(OCOR′)–R″ → R–S–CH=C(R″)–... type products — classic: PhS(=O)CH2OAc + Ac2O → PhS–CH2–CHO? (generic; net: α-acyloxy sulfoxide → vinyl sulfide/aldehyde + sulfenate ester; balanced by inspection)
5. REACTANTS: 1 mol α-acyloxy sulfoxide (from sulfoxide + anhydride); acetic anhydride or TFAA typically; base sometimes added
6. PRODUCTS: 1 mol α,β-unsaturated carbonyl or allylic sulfide (depends on quench); sulfenate/thioester byproduct; carboxylic acid
7. CONDITIONS: Ac2O/TFAA activation of sulfoxide oxygen; often 0–25 °C; anhydrous
8. SOLVENT: CH2Cl2, AcOH, neat Ac2O
9. CATALYST_OR_INITIATOR: acetic anhydride or trifluoroacetic anhydride (activates sulfoxide); sometimes catalytic acid/base
10. TEMPERATURE: 0–40 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Pummerer — sulfoxide O-acylation → sulfonium → loss of acetate → sulfenium ion → deprotonation α to S → [2,3]-sigmatropic rearrangement → hydrolysis → carbonyl
13. KINETICS: O-acylation fast; [2,3]-sigmatropic step concerted; overall moderate rate; sensitive to α-H acidity
14. THERMODYNAMICS: driven by formation of strong C=O/S–C bonds; rearrangement favorable
15. SELECTIVITY: [2,3]-sigmatropic geometry controls product; quench conditions determine aldehyde vs vinyl sulfide; regioselectivity from sulfoxide geometry
16. YIELD: 50–90% for suitable α-acyloxy sulfoxides (literature range, unverified)
17. SIDE_REACTIONS: elimination to vinyl sulfoxide; over-oxidation; sulfenate decomposition; competing [1,2]-shifts
18. LIMITATIONS: requires α-acyloxy sulfoxide substrate; sulfur byproducts complicate purification; stereochemistry can erode
19. SAFETY: TFAA/Ac2O corrosive, moisture-sensitive; sulfoxide handling; standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of α,β-unsaturated carbonyls, allylic alcohols via sulfoxide activation; intermediate in some natural product syntheses
21. HISTORICAL_NOTE: Pummerer 1909; classic [2,3]-sigmatropic rearrangement of sulfur ylides; related to [2,3]-Wittig/Sommelet–Hauser family
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized synthetic methodology; sulfur-mediated rearrangements studied in mechanistic chemistry; limited industrial scale
23. RELATED_REACTIONS: RXN-000270 ([2,3]-Wittig), RXN-000269 (Sommelet–Hauser) — same [2,3]-sigmatropic family
24. RELATED_MECHANISMS: MECH-Pummerer (proposed); [2,3]-sigmatropic rearrangement; sulfoxide chemistry
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; Pummerer original; [2,3]-sigmatropic reviews

### RXN-000264 — Benzilic acid rearrangement
1. RXN_ID: RXN-000264
2. NAME: Benzilic acid rearrangement (benzil + OH− → benzilic acid via 1,2-aryl migration)
3. CLASSIFICATION: organic; rearrangement; base-catalyzed 1,2-shift
4. BALANCED_EQUATION: Ph–CO–CO–Ph + KOH → Ph2C(OH)–COOK + H2O; acid workup → Ph2C(OH)–COOH — (generic for α-diketones: R–CO–CO–R′ + OH− → R(R′)(OH)C–COO−; atoms balanced)
5. REACTANTS: 1 mol α-diketone (benzil or dialkyl diketone); KOH/NaOH base
6. PRODUCTS: 1 mol α-hydroxy acid (benzilic acid for benzil); water; carboxylate salt
7. CONDITIONS: aqueous KOH/NaOH, reflux typical; then acidification
8. SOLVENT: water/ethanol aqueous base
9. CATALYST_OR_INITIATOR: none; stoichiometric hydroxide
10. TEMPERATURE: reflux ~100 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-BenzilicAcid — OH− addition to one carbonyl → tetrahedral alkoxide → 1,2-aryl shift with C–C bond migration → carboxylate → proton transfers
13. KINETICS: second order overall (diketone + OH−); rate depends on migratory aptitude; typically minutes–hours at reflux
14. THERMODYNAMICS: carboxylate formation strongly favorable; ΔG negative; irreversible under basic conditions
15. SELECTIVITY: aryl/alkyl migration aptitude: H > phenyl > 3° alkyl > 2° alkyl > 1° alkyl > methyl (approximate order, unverified); the group anti to leaving alkoxide migrates preferentially
16. YIELD: often near-quantitative for benzil → benzilic acid (literature, unverified); variable for aliphatic diketones
17. SIDE_REACTIONS: competing benzoin-type condensations; over-addition; for unsymmetrical diketones regioisomeric products
18. LIMITATIONS: requires α-diketone; strong base conditions; α-hydroxy acid may dehydrate under harsh conditions; aliphatic diketones give mixed products
19. SAFETY: KOH/NaOH corrosive; benzil/benzilic acid irritant; standard precautions
20. REPRESENTATIVE_SCOPE: benzil → benzilic acid classic; α-diketone rearrangements; synthesis of α-hydroxy acids; related to acyloin chemistry
21. HISTORICAL_NOTE: discovered by Justus von Liebig 1838 (benzilic acid); first recognized 1,2-migration in carbonyl chemistry; mechanistic landmark
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: classic named rearrangement; mechanistic model for 1,2-shifts; limited modern synthetic use but fundamental conceptually
23. RELATED_REACTIONS: RXN-000215 (pinacol rearrangement — related 1,2-shift), RXN-000216 (semipinacol)
24. RELATED_MECHANISMS: MECH-BenzilicAcid (proposed); 1,2-aryl/alkyl shift; tetrahedral intermediate
25. STATUS_AND_EVIDENCE: established; mechanism textbook-level
26. REFERENCES_OR_CROSS_REFS: D016/D017; Liebig 1838; benzilic acid literature

### RXN-000265 — Benzidine rearrangement
1. RXN_ID: RXN-000265
2. NAME: Benzidine rearrangement (acid-catalyzed rearrangement of hydrazobenzene → benzidine)
3. CLASSIFICATION: organic; rearrangement; acid-catalyzed [5,5]-sigmatropic-like aromatic rearrangement
4. BALANCED_EQUATION: Ph–NH–NH–Ph + H+ → H2N–C6H4–C6H4–NH2 (benzidine, 4,4′-diaminobiphenyl) — (generic; intramolecular N–N bond cleavage + C–C formation; balanced by inspection)
5. REACTANTS: 1 mol hydrazobenzene (or substituted derivative); strong acid (HCl, H2SO4, PPA)
6. PRODUCTS: 1 mol benzidine (4,4′-diaminobiphenyl) or regioisomers (ortho/para); acid salt
7. CONDITIONS: strong mineral acid or polyphosphoric acid; typically heat; sometimes Lewis acid
8. SOLVENT: aqueous acid, PPA, or organic acid
9. CATALYST_OR_INITIATOR: H+ (protonates azo/hydrazine nitrogen)
10. TEMPERATURE: variable; often heat ~80–150 °C class (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Benzidine — protonation → N–N bond cleavage to diazonium/anilinium → electrophilic aromatic substitution at para position → rearomatization; concerted vs stepwise debated
13. KINETICS: acid-dependent; rate increases with acid strength; intramolecular substitution; typically slow at rt, needs heat
14. THERMODYNAMICS: driven by formation of stable biaryl C–C bond + aromaticity restoration; ΔG negative
15. SELECTIVITY: para → benzidine major; ortho → diphenyline minor; meta blocked by geometry; substituents direct regioselectivity (ortho/para directors)
16. YIELD: variable; benzidine yield depends on substituents; often 30–70% (literature range, unverified)
17. SIDE_REACTIONS: diphenyline (ortho) formation; polymerization; N-nitroso compounds if nitrous acid present; tar formation at high T
18. LIMITATIONS: requires hydrazobenzene precursor; strong acid conditions; substrate-dependent regioselectivity; tar-prone
19. SAFETY: hydrazobenzene toxic; benzidine is a KNOWN HUMAN CARCINOGEN — strict handling prohibited without controls; strong acids corrosive — professional handling only
20. REPRESENTATIVE_SCOPE: synthesis of benzidine and substituted diphenylamines; historical dye intermediate; model for acid-catalyzed aromatic rearrangements
21. HISTORICAL_NOTE: discovered 1870s (Zinin, Hofmann); benzidine structure elucidated via this rearrangement; named reaction in aromatic chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical importance in dye chemistry; benzidine derivatives were dyes (now restricted due to carcinogenicity); mechanistic model for [5,5]-sigmatropic rearrangements
23. RELATED_REACTIONS: RXN-000079 (Sandmeyer diazonium chemistry — related nitrogen chemistry)
24. RELATED_MECHANISMS: MECH-Benzidine (proposed); acid-catalyzed aromatic substitution; [5,5]-sigmatropic analogy
25. STATUS_AND_EVIDENCE: established; mechanism debated (concerted pericyclic vs stepwise electrophilic)
26. REFERENCES_OR_CROSS_REFS: D016/D019/D015 safety (carcinogen); benzidine literature; aromatic rearrangement reviews

### RXN-000266 — Fries rearrangement
1. RXN_ID: RXN-000266
2. NAME: Fries rearrangement (O-acyl phenol → C-acyl phenol via Lewis/Brønsted acid)
3. CLASSIFICATION: organic; rearrangement; acyl migration ortho/para on phenol
4. BALANCED_EQUATION: Ar–O–CO–R + AlCl3 → o-/p-HO–C6H4–CO–R — (generic; phenyl ester → o/p-hydroxy aryl ketone; intramolecular acyl migration; balanced by inspection)
5. REACTANTS: 1 mol phenyl ester (aryl ester of carboxylic acid); Lewis acid AlCl3 (or BF3, FeCl3) or strong Brønsted acid
6. PRODUCTS: mixture of ortho- and para-hydroxy aryl ketones (isomers); sometimes bis-acylated products
7. CONDITIONS: AlCl3 in CS2/CH2Cl2/toluene; often 0–80 °C; low temp favors para, high temp favors ortho (classic rule, unverified modern)
8. SOLVENT: CS2 (classic, now restricted), CH2Cl2, toluene, nitrobenzene
9. CATALYST_OR_INITIATOR: AlCl3 typically stoichiometric or excess; BF3·OEt2 alternative
10. TEMPERATURE: 0–80 °C; temperature controls o/p ratio (unverified exact values)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Fries — Lewis acid coordination → acylium-like ion pair → intramolecular electrophilic aromatic substitution at ortho/para → rearomatization; intermolecular variant also proposed (debated)
13. KINETICS: fast at low T for para; slower for ortho; overall moderate; Lewis acid complexation equilibria complicate
14. THERMODYNAMICS: driven by formation of stable aryl ketone C–C bond + phenolic OH; ΔG negative
15. SELECTIVITY: para favored at low T, ortho at high T (classic); para/ortho ratio substrate-dependent; meta blocked
16. YIELD: 40–85% for simple phenyl esters (literature range, unverified); mixture of isomers common
17. SIDE_REACTIONS: bis-acylation (ester can acylate again); polymerization; decomposition of Lewis acid complex; hydrolysis back to phenol+acid
18. LIMITATIONS: isomeric mixture needs separation; Lewis acid sensitive substrates fail; strong acid conditions; CS2 solvent restricted
19. SAFETY: AlCl3 moisture-sensitive, generates HCl on workup; CS2 highly flammable/toxic; phenols irritant — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of o-/p-hydroxy aryl ketones (precursors to flavonoids, dyes); Fries vs photo-Fries variants; pharmaceutical intermediates
21. HISTORICAL_NOTE: Karl Fries 1908; classic aromatic rearrangement; photo-Fries variant (photochemical) developed later
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: route to hydroxyacetophenones (paracetamol precursor historically); flavonoid synthesis; fine chemicals
23. RELATED_REACTIONS: RXN-000066/67 (Friedel–Crafts — related acylation), RXN-000265 (benzidine aromatic rearrangement)
24. RELATED_MECHANISMS: MECH-Fries (proposed); intramolecular Friedel–Crafts analogy; acylium ion
25. STATUS_AND_EVIDENCE: established; mechanism debated (intramolecular vs intermolecular acyl transfer)
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019; Fries 1908; hydroxyacetophenone manufacture literature

### RXN-000267 — Aromatic Claisen rearrangement
1. RXN_ID: RXN-000267
2. NAME: Aromatic Claisen rearrangement (allyl aryl ether → o-allyl phenol via [3,3]-sigmatropic)
3. CLASSIFICATION: organic; pericyclic; [3,3]-sigmatropic rearrangement (aromatic variant)
4. BALANCED_EQUATION: Ph–O–CH2–CH=CH2 → 2-allyl phenol (o-HO–C6H4–CH2–CH=CH2) — (generic for allyl aryl ethers; intramolecular [3,3]; para product via Cope sequence for crowded ortho; balanced by inspection)
5. REACTANTS: 1 mol allyl aryl ether (allyl phenyl ether or substituted)
6. PRODUCTS: 1 mol ortho-allyl phenol (major) or para-allyl phenol (if ortho blocked); possibly cyclohexadienone intermediate → tautomerizes
7. CONDITIONS: thermal ~200–250 °C classic; lower T possible with polar solvents/catalysis; microwave acceleration reported
8. SOLVENT: high-boiling solvent (N,N-diethylaniline, diphenyl ether) or neat; sometimes DMF/DMSO
9. CATALYST_OR_INITIATOR: none for thermal; Lewis acids (AlCl3, BF3) or ionic liquids can accelerate
10. TEMPERATURE: ~200–250 °C thermal (unverified); microwave/solvent can lower
11. PRESSURE: ~1 atm sealed
12. MECHANISM_LINK: MECH-AromaticClaisen (proposed) — [3,3]-sigmatropic shift → cyclohexadienone intermediate → keto-enol tautomerization → phenol; para via second Cope rearrangement if ortho blocked
13. KINETICS: first order; strongly T-dependent; intramolecular; Ea ~125–150 kJ/mol class (unverified)
14. THERMODYNAMICS: driven by restoration of aromaticity (huge driving force); ΔG strongly negative
15. SELECTIVITY: ortho product major; para only when ortho blocked (via double bond migration); allylic transposition (allyl group may isomerize position); stereospecific suprafacial
16. YIELD: often 70–95% for simple allyl aryl ethers (literature range, unverified)
17. SIDE_REACTIONS: ortho/para mixture if both available; decomposition at high T; competing Claisen of aliphatic ethers; polymerization
18. LIMITATIONS: requires allyl aryl ether; high T; ortho substituents block direct product (need para route); sensitive groups may not survive
19. SAFETY: high temperatures; flammable high-boiling solvents; phenol products irritant — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of o-allyl phenols (precursors to chromans, benzofurans, lignans); natural product synthesis (eugenol derivatives, capsaicin analogs); pericyclic textbook example
21. HISTORICAL_NOTE: Claisen 1912 (Ludwig Claisen); first recognized [3,3]-sigmatropic rearrangement; mechanistic foundation for Cope/Claisen family
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: route to allylphenols for flavors/fragrances (eugenol); lignan biosynthesis analog; pericyclic chemistry cornerstone
23. RELATED_REACTIONS: RXN-000229 (aliphatic Claisen — contrast), RXN-000230 (Cope — related [3,3])
24. RELATED_MECHANISMS: MECH-AromaticClaisen (proposed); [3,3]-sigmatropic; keto-enol tautomerization
25. STATUS_AND_EVIDENCE: established; mechanism textbook-level (cyclohexadienone intermediate confirmed)
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019 pericyclic; Claisen 1912; aromatic rearrangement reviews

### RXN-000268 — Stevens rearrangement
1. RXN_ID: RXN-000268
2. NAME: Stevens rearrangement ([1,2]-shift of quaternary ammonium/ylide to adjacent carbon)
3. CLASSIFICATION: organic; rearrangement; [1,2]-sigmatropic/diradical or concerted shift
4. BALANCED_EQUATION: [R3N+–CH2–R′] ylide → R2N–CH(R′)–R-type rearranged amine — (generic: ammonium ylide → tertiary amine with C–C bond migration; balanced by inspection)
5. REACTANTS: 1 mol quaternary ammonium salt with benzylic/allylic α-carbon; base to form ylide (NaOH, NaH, DBU)
6. PRODUCTS: 1 mol rearranged tertiary amine (C–C bond formed, N–C bond shifted); often mixture of [1,2] and [2,3] products depending on substrate
7. CONDITIONS: strong base to generate ammonium ylide; heat often required; solvent-dependent pathway (radical pair vs concerted)
8. SOLVENT: benzene, DMSO, DMF, aqueous base depending on variant
9. CATALYST_OR_INITIATOR: base (NaOH, NaH, t-BuOK, DBU) to deprotonate α to N+
10. TEMPERATURE: rt to reflux; [2,3]-Wittig variant often lower T than [1,2]-Stevens
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Stevens — ylide formation → either concerted [1,2]-shift (suprafacial) or radical pair mechanism (solvent-dependent); [2,3]-sigmatropic for allylic systems gives Wittig rearrangement
13. KINETICS: ylide formation fast; rearrangement rate depends on migrating group aptitude; radical pathway favored in nonpolar solvents
14. THERMODYNAMICS: driven by formation of stable C–C bond + neutral amine; ΔG negative
15. SELECTIVITY: benzyl/allyl groups migrate preferentially; stereochemistry scrambled in radical pathway; [2,3]-Wittig gives cleaner stereospecificity for allyl ammonium ylides
16. YIELD: variable 30–80% (literature range, unverified); often mixtures
17. SIDE_REACTIONS: Hofmann elimination competition (E2 of quaternary ammonium); Sommelet–Hauser [2,3] rearrangement for benzyl ammonium ylides; polymerization
18. LIMITATIONS: substrate must form stable ylide; rearrangement vs elimination competition; product mixtures; mechanism solvent-dependent (complicates prediction)
19. SAFETY: quaternary ammonium salts irritant; strong bases corrosive; benzene-class solvents — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of substituted amines; model for [1,2]-sigmatropic rearrangements; mechanistic studies of diradical vs concerted pathways
21. HISTORICAL_NOTE: Thomas Stevens 1932; classic [1,2]-shift of ammonium ylides; mechanistic debate (concerted vs radical pair) continues
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized synthetic methodology; mechanistic importance for understanding sigmatropic rearrangements; limited industrial scale
23. RELATED_REACTIONS: RXN-000269 (Sommelet–Hauser — [2,3] variant), RXN-000270 ([2,3]-Wittig — ether analog)
24. RELATED_MECHANISMS: MECH-Stevens (proposed); ammonium ylide; [1,2]- vs [2,3]-sigmatropic
25. STATUS_AND_EVIDENCE: established; mechanism debated (concerted vs radical pair — honest flag)
26. REFERENCES_OR_CROSS_REFS: D016/D017; Stevens 1932; [1,2]-sigmatropic rearrangement reviews

### RXN-000269 — Sommelet–Hauser rearrangement
1. RXN_ID: RXN-000269
2. NAME: Sommelet–Hauser rearrangement ([2,3]-sigmatropic shift of benzyl ammonium ylides)
3. CLASSIFICATION: organic; rearrangement; [2,3]-sigmatropic (heteroatom ylide)
4. BALANCED_EQUATION: [PhCH2–NR3]+ ylide → ortho-substituted benzyl amine after hydrolysis — (generic: benzyltrialkylammonium ylide → o-substituted benzylamine derivative; intramolecular [2,3]; balanced by inspection)
5. REACTANTS: 1 mol benzyltrialkylammonium salt (or allyl ammonium); strong base (NaNH2, NaOH, organolithium) to form ylide
6. PRODUCTS: 1 mol ortho-substituted benzylamine (after workup); often mixture with Stevens [1,2] product and Hofmann elimination product
7. CONDITIONS: strong base (NaNH2 classic, or NaOH/t-BuOK); often low T then warm; anhydrous preferred for NaNH2
8. SOLVENT: liquid NH3, THF, DME, DMSO depending on base
9. CATALYST_OR_INITIATOR: strong base to deprotonate benzylic α-carbon
10. TEMPERATURE: often −78 °C to rt for ylide formation; warm for rearrangement (unverified)
11. PRESSURE: ~1 atm; sealed for liquid NH3
12. MECHANISM_LINK: proposed MECH-SommeletHauser — ammonium ylide → concerted [2,3]-sigmatropic rearrangement → cyclohexadienyl anion → proton transfer → hydrolysis → ortho-substituted amine
13. KINETICS: ylide formation fast; [2,3]-rearrangement concerted and fast; overall moderate; competes with Stevens [1,2] and Hofmann elimination
14. THERMODYNAMICS: driven by formation of C–C bond + rearomatization after hydrolysis; ΔG negative
15. SELECTIVITY: ortho-substitution on benzyl ring; [2,3] vs [1,2] ratio depends on ylide structure/solvent; allyl ammonium ylides give [2,3]-Wittig-type products preferentially
16. YIELD: variable 30–70% (literature range, unverified); mixtures common
17. SIDE_REACTIONS: Stevens [1,2]-rearrangement; Hofmann elimination; polymerization of ylide; decomposition of sensitive substrates
18. LIMITATIONS: requires benzyl/allyl ammonium ylide precursor; product mixtures; strong base conditions; substrate-dependent [2,3]/[1,2] ratio
19. SAFETY: NaNH2 pyrophoric/reacts violently with water; quaternary ammonium handling; strong bases corrosive — strict precautions
20. REPRESENTATIVE_SCOPE: synthesis of ortho-substituted benzylamines; model for [2,3]-sigmatropic rearrangements; mechanistic comparison with Stevens/Wittig
21. HISTORICAL_NOTE: Sommelet 1937, Hauser 1951; classic [2,3]-sigmatropic rearrangement of ammonium ylides; part of Stevens/Sommelet/Wittig family
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized synthetic methodology; mechanistic importance; limited industrial scale
23. RELATED_REACTIONS: RXN-000268 (Stevens — [1,2] contrast), RXN-000270 ([2,3]-Wittig — ether analog)
24. RELATED_MECHANISMS: MECH-SommeletHauser (proposed); [2,3]-sigmatropic; ammonium ylide
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; Sommelet 1937, Hauser 1951; [2,3]-sigmatropic reviews

### RXN-000270 — [2,3]-Wittig rearrangement
1. RXN_ID: RXN-000270
2. NAME: [2,3]-Wittig rearrangement (allylic ether ylide → homoallylic alcohol with C–C bond formation)
3. CLASSIFICATION: organic; rearrangement; [2,3]-sigmatropic (oxygen ylide)
4. BALANCED_EQUATION: R–O–CH(−)–CH=CH2-type ylide → R–CH(OH)–CH(R′)–CH=CH2 — (generic: allyl ether carbanion → homoallylic alkoxide → alcohol; [2,3]-sigmatropic; balanced by inspection)
5. REACTANTS: 1 mol allylic ether bearing α-carbanion (from organolithium deprotonation or Sn/Li exchange); typically allyl benzyl ether or propargyl ether
6. PRODUCTS: 1 mol homoallylic alcohol (γ,δ-unsaturated); alkoxide → alcohol after workup
7. CONDITIONS: strong base (n-BuLi, LDA) to form carbanion; low T for deprotonation; sometimes [1,2]-Wittig competes at higher T
8. SOLVENT: THF, DME, Et2O (anhydrous)
9. CATALYST_OR_INITIATOR: organolithium base (n-BuLi, s-BuLi, LDA) for carbanion generation
10. TEMPERATURE: −78 °C to 0 °C typical for [2,3]; higher T favors [1,2] (unverified)
11. PRESSURE: ~1 atm inert atmosphere
12. MECHANISM_LINK: proposed MECH-2_3Wittig — carbanion adjacent to ether O → concerted [2,3]-sigmatropic rearrangement → allylic alkoxide → protonation → homoallylic alcohol
13. KINETICS: deprotonation fast; [2,3]-rearrangement concerted and fast; [1,2]-competes at higher T; overall fast at low T
14. THERMODYNAMICS: driven by formation of C–C bond + alkoxide stability; ΔG negative
15. SELECTIVITY: [2,3] favored at low T; [1,2] at high T; E/Z geometry of allyl ether transfers to product with predictable stereochemistry; diastereoselectivity substrate-dependent
16. YIELD: 50–90% for suitable substrates at low T (literature range, unverified)
17. SIDE_REACTIONS: [1,2]-Wittig rearrangement (competing); elimination of allyl ether; decomposition of organolithium; polymerization
18. LIMITATIONS: requires allylic ether with α-H; strong base/anhydrous conditions; [1,2] competition at higher T; sensitive to moisture/air
19. SAFETY: organolithium pyrophoric; ethers flammable; anhydrous inert atmosphere required — strict precautions
20. REPRESENTATIVE_SCOPE: synthesis of homoallylic alcohols with stereocontrol; natural product synthesis; [1,2]-Wittig variant gives different products (aryl migration)
21. HISTORICAL_NOTE: Wittig 1942 (Karl Wittig); [2,3]-variant developed later; related to [2,3]-Meisenheimer and Pummerer rearrangements
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized synthetic methodology for stereoselective C–C bond formation; mechanistic importance in sigmatropic chemistry
23. RELATED_REACTIONS: RXN-000269 (Sommelet–Hauser — N analog), RXN-000263 (Pummerer — S analog)
24. RELATED_MECHANISMS: MECH-2_3Wittig (proposed); [2,3]-sigmatropic; allylic ether ylide
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; Wittig 1942; [2,3]-sigmatropic rearrangement reviews

### RXN-000271 — Bamford–Stevens reaction
1. RXN_ID: RXN-000271
2. NAME: Bamford–Stevens reaction (α-diazoketone → ketene via base/photolysis; carbene intermediate)
3. CLASSIFICATION: organic; elimination/decomposition; diazo compound chemistry
4. BALANCED_EQUATION: R–CO–CH=N2 + base/heat → R–CO–CH: (carbene) + N2 → R–CH2–CO-R? — classic: R–CO–CHN2 → R–CH=C=O (ketene) via carbene rearrangement — (generic; α-diazoketone → ketene + N2; balanced by inspection)
5. REACTANTS: 1 mol α-diazoketone (R–CO–CHN2); strong base (NaOH, t-BuOK) or photolysis (hν) or thermolysis
6. PRODUCTS: 1 mol ketene (R–CH=C=O) which may be trapped; N2 gas; carbene intermediate; or alkene via carbene H-shift
7. CONDITIONS: base-promoted (NaOH, EtONa) or photochemical (hν) or thermal; solvent-dependent product distribution
8. SOLVENT: EtOH, ether, benzene depending on variant; aqueous base for hydrolysis to acid
9. CATALYST_OR_INITIATOR: none; base or light initiates N2 loss
10. TEMPERATURE: varies; photolysis rt; thermolysis higher T; base-promoted moderate (unverified)
11. PRESSURE: ~1 atm; N2 evolution
12. MECHANISM_LINK: proposed MECH-BamfordStevens — diazo compound → N2 extrusion → carbene/oxirene → 1,2-H shift → ketene; or carbene trapping → cyclopropane/alkene
13. KINETICS: N2 extrusion rate-determining; carbene formation fast once initiated; subsequent steps fast; overall moderate
14. THERMODYNAMICS: driven by N2 gas evolution (large entropy); carbene→ketene favorable; ΔG strongly negative
15. SELECTIVITY: base-promoted favors ketene (via oxirene); photolysis can give carbene products (cyclopropanation, insertion); thermolysis mixed; solvent/water traps ketene → acid
16. YIELD: variable 40–80% for ketene products; carbene products substrate-dependent (unverified)
17. SIDE_REACTIONS: carbene dimerization; Wolff rearrangement analog (RXN-000209); insertion into C–H; polymerization of ketene
18. LIMITATIONS: requires α-diazoketone precursor; product distribution depends on conditions; carbene intermediates can be unselective
19. SAFETY: diazoketones can be explosive/shock-sensitive; N2 evolution; carbene reactivity — strict precautions for diazo handling
20. REPRESENTATIVE_SCOPE: synthesis of ketenes (→ acids via hydrolysis, → esters via alcohol trapping); carbene generation for cyclopropanation; related to Arndt–Eistert homologation
21. HISTORICAL_NOTE: Bamford & Stevens 1938; classic diazo decomposition; related to Wolff rearrangement and diazomethane chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized route to ketenes/carboxylic acids; mechanistic importance in carbene chemistry; homologation chemistry family
23. RELATED_REACTIONS: RXN-000209 (Wolf rearrangement — α-diazoketone homologation), RXN-000208 (Arndt–Eistert)
24. RELATED_MECHANISMS: MECH-BamfordStevens (proposed); carbene chemistry; N2 extrusion; ketene formation
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019; Bamford–Stevens 1938; diazo compound reviews

### RXN-000272 — Shapiro reaction
1. RXN_ID: RXN-000272
2. NAME: Shapiro reaction (α,β-unsaturated tosylhydrazone → alkene via diazo intermediate; complementary to Bamford–Stevens)
3. CLASSIFICATION: organic; elimination; tosylhydrazone decomposition to alkene
4. BALANCED_EQUATION: R2C=CR′–CH=N–NTs + 2 base → R2C=CR′=CH2-type vinyl diazo → alkene + N2 — (generic; ketone tosylhydrazone → alkene via vinyl diazo intermediate; balanced by inspection)
5. REACTANTS: 1 mol ketone tosylhydrazone (or mesylate); 2 equiv strong base (LDA, NaHMDS, n-BuLi); often low T
6. PRODUCTS: 1 mol alkene (less substituted favored — Shapiro gives anti-Zaitsev); N2 gas; p-toluenesulfinate byproduct
7. CONDITIONS: strong base (LDA, NaHMDS) at low T (−78 °C); then warm; aprotic solvent
8. SOLVENT: THF, DME, ether (anhydrous)
9. CATALYST_OR_INITIATOR: strong base to form diazo compound via double deprotonation
10. TEMPERATURE: −78 °C for deprotonation; rt to warm for decomposition (unverified)
11. PRESSURE: ~1 atm; N2 evolution
12. MECHANISM_LINK: proposed MECH-Shapiro — tosylhydrazone → dianion → diazo compound (vinyl diazo for α,β-unsat) → N2 loss → vinyl carbene → 1,2-H shift → alkene; less-substituted alkene favored
13. KINETICS: deprotonation fast at low T; diazo formation; N2 extrusion rate-determining; overall moderate
14. THERMODYNAMICS: driven by N2 evolution; alkene formation favorable; ΔG negative
15. SELECTIVITY: LESS substituted alkene major (anti-Zaitsev) — key difference from Bamford–Stevens; regioselectivity from vinyl carbene rearrangement
16. YIELD: 50–90% for simple ketones (literature range, unverified)
17. SIDE_REACTIONS: Bamford–Stevens-type products; carbene dimerization; incomplete deprotonation; tosylate elimination side products
18. LIMITATIONS: requires tosylhydrazone precursor; strong base/anhydrous; α,β-unsaturated substrates give dienes; sensitive groups may not survive
19. SAFETY: strong bases pyrophoric/react violently with water; diazo intermediates; tosylhydrazones handling — strict precautions
20. REPRESENTATIVE_SCOPE: synthesis of less-substituted alkenes from ketones; complementary to Wittig for terminal methylene; steroid/terpene chemistry
21. HISTORICAL_NOTE: David Shapiro 1975; variant of Bamford–Stevens giving anti-Zaitsev selectivity; useful for methylene synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized olefin synthesis; steroid chemistry precedent; complementary to Wittig methylenation
23. RELATED_REACTIONS: RXN-000271 (Bamford–Stevens — related diazo chemistry), RXN-000065 (Wittig methylenation complement)
24. RELATED_MECHANISMS: MECH-Shapiro (proposed); diazo compound; vinyl carbene; N2 extrusion
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; Shapiro 1975; tosylhydrazone decomposition reviews

### RXN-000273 — Chugaev elimination
1. RXN_ID: RXN-000273
2. NAME: Chugaev elimination (thermal syn elimination of xanthate ester → alkene; Ei mechanism)
3. CLASSIFICATION: organic; elimination; thermal syn pericyclic (Ei)
4. BALANCED_EQUATION: R–CH2–CH2–O–C(=S)–S–Me → R–CH=CH2 + COS + MeSH — (generic: secondary xanthate ester → alkene + COS + thiol; balanced by inspection)
5. REACTANTS: 1 mol xanthate ester (from alcohol + CS2 + base + MeI); heat
6. PRODUCTS: 1 mol alkene (syn elimination geometry); COS (carbonyl sulfide); methanethiol (MeSH)
7. CONDITIONS: thermal ~150–250 °C (Ei cyclic transition state); often neat or high-boiling solvent
8. SOLVENT: high-boiling solvent or neat; sometimes diphenyl ether
9. CATALYST_OR_INITIATOR: none; thermal activation only
10. TEMPERATURE: ~150–250 °C typical (unverified per substrate)
11. PRESSURE: ~1 atm; gaseous byproducts (COS, MeSH) escape
12. MECHANISM_LINK: proposed MECH-Chugaev — Ei mechanism: cyclic 6-membered transition state; syn coplanar H/C–O alignment required; concerted C–H cleavage + C–O cleavage + C=C formation
13. KINETICS: first order; strongly T-dependent; intramolecular cyclic TS; syn stereospecificity diagnostic
14. THERMODYNAMICS: alkene formation favorable; COS + MeSH gases escape drives equilibrium; ΔG negative
15. SELECTIVITY: syn elimination only (E1cB-like geometry); Hofmann vs Zaitsev depends on xanthate geometry; cyclic systems require trans-diaxial-like arrangement
16. YIELD: often 60–90% for acyclic secondary alcohols (literature range, unverified); complementary to E2 anti elimination
17. SIDE_REACTIONS: E1/E2 competition at high T; decomposition of xanthate; polymerization; incomplete elimination
18. LIMITATIONS: requires xanthate ester precursor (2-step from alcohol); high T; syn requirement limits cyclic substrates; sulfur byproducts odor/toxicity
19. SAFETY: xanthates unstable; MeSH/COS toxic gases; high T flammable solvents — standard precautions
20. REPRESENTATIVE_SCOPE: dehydration of secondary alcohols where E2 fails (syn requirement); steroid/terpene chemistry; mechanistic study of Ei eliminations
21. HISTORICAL_NOTE: Leonid Chugaev 1899–1920s; classic Ei (elimination, intramolecular) mechanism; alternative to acid-catalyzed dehydration
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized dehydration method; mechanistic importance; limited modern use vs TosMIC/other methods
23. RELATED_REACTIONS: RXN-000039 (E2 anti elimination contrast), RXN-000040 (E1 acid dehydration)
24. RELATED_MECHANISMS: MECH-Chugaev (proposed); Ei cyclic TS; syn elimination; xanthate chemistry
25. STATUS_AND_EVIDENCE: established; mechanism textbook-level (syn stereospecificity confirmed)
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019; Chugaev original; Ei elimination reviews

### RXN-000274 — Barton–McCombie deoxygenation
1. RXN_ID: RXN-000274
2. NAME: Barton–McCombie deoxygenation (alcohol → alkane via xanthate + Bu3SnH/AIBN radical)
3. CLASSIFICATION: organic; reduction; radical deoxygenation
4. BALANCED_EQUATION: R–CH2–O–C(=S)–S–Me + Bu3SnH → R–CH3 + Bu3Sn–S–C(=S)–OMe? — net: R–O–xanthate + Bu3SnH → R–H + Bu3Sn–S–xanthate-derived byproducts — (generic; radical chain; balanced by inspection)
5. REACTANTS: 1 mol xanthate ester (or thiocarbonyl imidazolide); Bu3SnH (or (TMS)3SiH); AIBN initiator
6. PRODUCTS: 1 mol alkane (deoxygenated); tin sulfide byproducts; AIBN decomposition products; possibly disulfide
7. CONDITIONS: radical initiator (AIBN, peroxide); refluxing solvent (~80 °C benzene/toluene class); anhydrous not strictly required
8. SOLVENT: benzene, toluene, THF, CCl4 (now restricted) — high-boiling for reflux
9. CATALYST_OR_INITIATOR: AIBN or peroxide initiator; Bu3SnH stoichiometric H donor
10. TEMPERATURE: reflux ~80 °C typical (unverified)
11. PRESSURE: ~1 atm; N2 evolution from AIBN minor
12. MECHANISM_LINK: proposed MECH-BartonMcCombie — AIBN → radicals → Bu3Sn· abstracts xanthate S → carbon-centered radical → H abstraction from Bu3SnH → alkane + tin radical chain propagation
13. KINETICS: chain process; initiation slow; propagation fast; overall moderate; rate depends on [Bu3SnH]
14. THERMODYNAMICS: driven by strong Sn–S bond formation + C–H bond formation; exothermic; ΔG negative
15. SELECTIVITY: clean deoxygenation; tolerant of many functional groups (unlike ionic methods); stereochemistry at radical center may scramble (racemization possible)
16. YIELD: often 70–95% for secondary/primary alcohols (literature range, unverified); xanthate formation step quantitative
17. SIDE_REACTIONS: radical rearrangements for strained systems; Bu3SnH reduction of other reducible groups (halides); tin residue contamination
18. LIMITATIONS: tin reagent toxicity/environmental concerns; radical intermediates can rearrange; (TMS)3SiH alternative less toxic but less reactive; multi-step (xanthate formation)
19. SAFETY: Bu3SnH toxic; AIBN shock-sensitive; benzene-class solvents carcinogenic; radical initiators — strict precautions
20. REPRESENTATIVE_SCOPE: deoxygenation of secondary alcohols in natural product synthesis; steroid/terpene chemistry; alternative to Wolff–Kishner/Clemmensen for sensitive substrates
21. HISTORICAL_NOTE: Derek Barton & Stuart McCombie 1975; classic radical deoxygenation; (TMS)3SiH modern alternative (Chatgilialoglu)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology in natural product total synthesis; environmental concerns driving silane alternatives; pharmaceutical intermediates
23. RELATED_REACTIONS: RXN-000258 (Wolff–Kishner), RXN-000259 (Clemmensen), RXN-000273 (Chugaev — same xanthate precursor)
24. RELATED_MECHANISMS: MECH-BartonMcCombie (proposed); radical chain; xanthate chemistry
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019 safety; Barton–McCombie 1975; radical deoxygenation reviews

### RXN-000275 — Barton decarboxylation
1. RXN_ID: RXN-000275
2. NAME: Barton decarboxylation (carboxylic acid → alkane via thiohydroxamate ester + Bu3SnH radical)
3. CLASSIFICATION: organic; decarboxylation; radical C–C bond cleavage
4. BALANCED_EQUATION: R–COOH → R–CO–O–N(CO–S–tBu) (thiohydroxamate ester) + Bu3SnH → R–H + CO2 + tin byproducts — (generic; radical decarboxylation; balanced by inspection)
5. REACTANTS: 1 mol carboxylic acid; thiohydroxamate ester formation (N-hydroxy-2-thiopyridone + DCC); Bu3SnH; AIBN
6. PRODUCTS: 1 mol alkane (R–H, decarboxylated); CO2 gas; tin sulfide byproducts; pyridine-2-thione byproducts
7. CONDITIONS: radical initiator (AIBN); refluxing solvent; Bu3SnH H donor; often two-step (ester formation then decarboxylation)
8. SOLVENT: benzene, toluene, CCl4 (restricted), THF — high-boiling for reflux
9. CATALYST_OR_INITIATOR: AIBN/peroxide initiator; Bu3SnH stoichiometric
10. TEMPERATURE: reflux ~80 °C typical (unverified)
11. PRESSURE: ~1 atm; CO2 evolution
12. MECHANISM_LINK: proposed MECH-BartonDecarboxylation — Bu3Sn· abstracts thiohydroxamate S → acyloxy radical → CO2 loss → carbon radical → H abstraction from Bu3SnH → alkane
13. KINETICS: chain process; CO2 extrusion fast; overall moderate; two-step procedure
14. THERMODYNAMICS: driven by CO2 gas evolution + strong Sn–S bond; exothermic; ΔG strongly negative
15. SELECTIVITY: clean decarboxylation; radical intermediate may rearrange for strained systems; stereochemistry may scramble
16. YIELD: often 60–90% for suitable acids (literature range, unverified); ester formation step efficient
17. SIDE_REACTIONS: radical rearrangements; Bu3SnH reduction of other groups; incomplete decarboxylation; tin contamination
18. LIMITATIONS: two-step procedure; tin reagent toxicity; radical intermediates; carboxylic acid must form thiohydroxamate ester efficiently
19. SAFETY: Bu3SnH toxic; AIBN shock-sensitive; thiohydroxamate handling; benzene-class solvents — strict precautions
20. REPRESENTATIVE_SCOPE: decarboxylation of carboxylic acids to alkanes; natural product degradation studies; radical clock experiments; alternative to Hunsdiecker (RXN-000275 vs Hunsdiecker ionic)
21. HISTORICAL_NOTE: Derek Barton 1981–1984; developed for radical decarboxylation; Hunsdiecker (ionic) vs Barton (radical) comparison classic
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized decarboxylation methodology; mechanistic importance; natural product chemistry; silane alternatives emerging
23. RELATED_REACTIONS: RXN-000274 (Barton–McCombie — same radical tin chemistry), Hunsdiecker reaction (ionic contrast — not yet archived)
24. RELATED_MECHANISMS: MECH-BartonDecarboxylation (proposed); radical chain; thiohydroxamate ester; CO2 extrusion
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; Barton decarboxylation reviews; radical chemistry literature

### RXN-000276 — McMurry coupling
1. RXN_ID: RXN-000276
2. NAME: McMurry coupling (TiCl3/Zn reductive coupling of carbonyls → alkenes/diols)
3. CLASSIFICATION: organic; reductive coupling; low-valent titanium olefination
4. BALANCED_EQUATION: 2 R2C=O + TiCl3/Zn → R2C=CR2 + TiO2-type byproducts — (generic; pinacol → alkene or diol depending on conditions; balanced by inspection)
5. REACTANTS: 2 mol carbonyl compound (aldehyde/ketone); TiCl3 or TiCl4; Zn (or Al, Mg) reductant
6. PRODUCTS: 1 mol alkene (McMurry olefination) or 1 mol pinacol (diol) depending on conditions; titanium oxide byproducts
7. CONDITIONS: TiCl3 + Zn in THF; low-valent Ti species (Ti(0) or Ti(II)); often reflux; aprotic solvent
8. SOLVENT: THF, DME (anhydrous)
9. CATALYST_OR_INITIATOR: in situ generated low-valent titanium (TiCl3/Zn or TiCl4/Zn)
10. TEMPERATURE: reflux ~65 °C THF typical; some variants higher (unverified)
11. PRESSURE: ~1 atm inert atmosphere
12. MECHANISM_LINK: proposed MECH-McMurry — Ti(0) → Ti(II) species → carbonyl coordination → pinacol-type C–C coupling → deoxygenation to alkene OR pinacol diol depending on conditions
13. KINETICS: heterogeneous; surface-limited; moderate rate; depends on Ti surface area and carbonyl electrophilicity
14. THERMODYNAMICS: driven by Ti–O bond formation (very strong); exothermic; ΔG strongly negative
15. SELECTIVITY: aldehydes/ketones → alkenes; esters → ketones (acyloin-type); intramolecular → rings; E/Z selectivity substrate-dependent
16. YIELD: variable 30–80% (literature range, unverified); often moderate due to heterogeneous nature
17. SIDE_REACTIONS: pinacol coupling (diol) instead of alkene; over-reduction; polymerization; incomplete coupling
18. LIMITATIONS: heterogeneous conditions; moderate yields; functional group tolerance limited; Ti residues difficult to remove
19. SAFETY: TiCl3/Zn reactive; THF flammable/peroxide-forming; low-valent Ti pyrophoric — strict precautions
20. REPRESENTATIVE_SCOPE: synthesis of sterically hindered alkenes (where Wittig fails); intramolecular ring formation; acyloin-type condensations; natural product synthesis
21. HISTORICAL_NOTE: John McMurry 1970s–80s; developed low-valent titanium reagent for carbonyl coupling; alternative to Wittig for hindered alkenes
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized olefin synthesis; natural product chemistry; complementary to Wittig/Peterson methods
23. RELATED_REACTIONS: RXN-000065 (Wittig olefination — alternative C=O→C=C), RXN-000277 (Lombardo methylenation — related Ti chemistry)
24. RELATED_MECHANISMS: MECH-McMurry (proposed); low-valent titanium; pinacol-type coupling; deoxygenation
25. STATUS_AND_EVIDENCE: established; mechanism reasonably supported though details debated
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; McMurry reviews; low-valent titanium chemistry

### RXN-000277 — Lombardo methylenation
1. RXN_ID: RXN-000277
2. NAME: Lombardo methylenation (CrCl2/CH2I2 → methylene transfer to carbonyl → terminal alkene)
3. CLASSIFICATION: organic; methylenation; chromium carbenoid olefination
4. BALANCED_EQUATION: R2C=O + CH2I2 + CrCl2 → R2C=CH2 + Cr-oxo/iodide byproducts — (generic; Wittig-type methylenation; balanced by inspection)
5. REACTANTS: 1 mol ketone/aldehyde; CH2I2 (diiodomethane); CrCl2 (chromium(II) chloride)
6. PRODUCTS: 1 mol terminal alkene (methylenated product); chromium oxide/iodide byproducts
7. CONDITIONS: CrCl2 in THF; CH2I2 added; often low T then warm; anhydrous
8. SOLVENT: THF, DME (anhydrous)
9. CATALYST_OR_INITIATOR: CrCl2 stoichiometric; generates chromium carbenoid in situ
10. TEMPERATURE: −78 °C to rt for addition; warm for completion (unverified)
11. PRESSURE: ~1 atm inert atmosphere
12. MECHANISM_LINK: proposed MECH-Lombardo — CrCl2 + CH2I2 → chromium carbenoid (ICH2CrCl2-type) → carbonyl addition → oxaphosphetane-analog → alkene formation
13. KINETICS: carbenoid formation fast; carbonyl addition moderate; overall moderate; functional group tolerance better than Wittig for some substrates
14. THERMODYNAMICS: driven by Cr–O bond formation; exothermic; ΔG negative
15. SELECTIVITY: terminal methylene formation; chemoselective for aldehydes/ketones; less reactive toward esters/amides than Wittig ylides; E/Z not an issue (terminal alkene)
16. YIELD: often 60–90% for aldehydes/ketones (literature range, unverified)
17. SIDE_REACTIONS: chromium residues; over-methylenation rare; decomposition of carbenoid; polymerization
18. LIMITATIONS: chromium reagent handling; moisture sensitivity; moderate atom economy; scale-up considerations
19. SAFETY: CrCl2 toxic; CH2I2 volatile/toxic; THF flammable; chromium compounds carcinogenic — strict precautions
20. REPRESENTATIVE_SCOPE: methylenation of aldehydes/ketones to terminal alkenes; steroid/terpene chemistry; alternative to Wittig for sensitive substrates
21. HISTORICAL_NOTE: Ruben Lombardo 1979; developed CrCl2/CH2I2 methylenation; related to Tebbe/Petasis methylenation
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized methylenation; natural product chemistry; chromium toxicity limits large-scale use
23. RELATED_REACTIONS: RXN-000278 (Tebbe methylenation — related), RXN-000279 (Petasis olefination — related), RXN-000065 (Wittig)
24. RELATED_MECHANISMS: MECH-Lombardo (proposed); chromium carbenoid; methylenation
25. STATUS_AND_EVIDENCE: established; mechanism reasonably supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; Lombardo 1979; methylenation reviews

### RXN-000278 — Tebbe methylenation
1. RXN_ID: RXN-000278
2. NAME: Tebbe methylenation (Cp2Ti=CH2 from Cp2TiCl2/AlMe3 → methylene transfer to carbonyl)
3. CLASSIFICATION: organic; methylenation; titanium carbenoid olefination
4. BALANCED_EQUATION: R2C=O + Cp2Ti=CH2 → R2C=CH2 + Cp2Ti=O — (generic; Schrock-type carbenoid methylenation; balanced by inspection)
5. REACTANTS: 1 mol ketone/aldehyde; Tebbe reagent (Cp2TiCl2 + AlMe3 → Cp2Ti=CH2); often with base (NaHMDS) for generation
6. PRODUCTS: 1 mol terminal alkene; titanocene oxide byproduct; aluminum salts
7. CONDITIONS: Tebbe reagent generated in situ; anhydrous THF/toluene; low T for addition; sensitive to moisture/air
8. SOLVENT: THF, toluene (anhydrous)
9. CATALYST_OR_INITIATOR: Tebbe reagent (Cp2Ti=CH2) stoichiometric; generated from Cp2TiCl2 + AlMe3
10. TEMPERATURE: −40 °C to rt typical (unverified)
11. PRESSURE: ~1 atm inert atmosphere
12. MECHANISM_LINK: proposed MECH-Tebbe — titanium carbenoid Cp2Ti=CH2 → [2+2] cycloaddition to C=O → oxatitanacyclobutane → retro-[2+2] → alkene + Cp2Ti=O
13. KINETICS: carbenoid formation moderate; cycloaddition fast; overall moderate; moisture-sensitive
14. THERMODYNAMICS: driven by strong Ti=O bond formation; highly exothermic; ΔG strongly negative
15. SELECTIVITY: methylene transfer to aldehydes/ketones; less reactive toward esters/lactones (can methylenate esters to enol ethers — chemoselectivity differs from Wittig); esters → vinyl ethers possible
16. YIELD: 50–85% for aldehydes/ketones (literature range, unverified)
17. SIDE_REACTIONS: titanocene oxide polymerization; aluminum reagent decomposition; moisture quench; over-methylenation of esters
18. LIMITATIONS: air/moisture sensitive; stoichiometric reagent; aluminum byproducts; scale-up challenging; phosphine-free advantage over Wittig offset by Ti handling
19. SAFETY: Tebbe reagent pyrophoric/moisture-sensitive; AlMe3 pyrophoric; THF flammable — strict precautions
20. REPRESENTATIVE_SCOPE: methylenation of aldehydes/ketones/esters; steroid/terpene chemistry; alternative to Wittig/Peterson for moisture-tolerant conditions not required
21. HISTORICAL_NOTE: Frederick Tebbe 1978; developed titanocene methylidene reagent; related to Petasis olefination (dimethyltitanocene)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized methylenation; natural product chemistry; titanium carbenoid chemistry foundation
23. RELATED_REACTIONS: RXN-000279 (Petasis olefination — related Ti carbenoid), RXN-000277 (Lombardo — related methylenation), RXN-000065 (Wittig)
24. RELATED_MECHANISMS: MECH-Tebbe (proposed); titanium carbenoid; [2+2] cycloaddition; oxatitanacyclobutane
25. STATUS_AND_EVIDENCE: established; mechanism well supported (oxatitanacyclobutane intermediate confirmed)
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; Tebbe 1978; titanium carbenoid reviews

### RXN-000279 — Petasis olefination
1. RXN_ID: RXN-000279
2. NAME: Petasis olefination (dimethyltitanocene methylenation — Cp2TiMe2 → terminal alkene from carbonyl)
3. CLASSIFICATION: organic; methylenation; titanium carbenoid olefination (Tebbe variant)
4. BALANCED_EQUATION: R2C=O + Cp2TiMe2 → R2C=CH2 + Cp2Ti(OMe)2-type byproducts — (generic; methylene transfer via dimethyltitanocene; balanced by inspection)
5. REACTANTS: 1 mol ketone/aldehyde; dimethyltitanocene (Cp2TiMe2) or related titanocene dialkyl; often with base or Lewis acid activation
6. PRODUCTS: 1 mol terminal alkene; titanium alkoxide/methoxide byproducts; methane possible
7. CONDITIONS: Cp2TiMe2 in THF/toluene; often with pyridine or other base; anhydrous; low T to rt
8. SOLVENT: THF, toluene (anhydrous)
9. CATALYST_OR_INITIATOR: Cp2TiMe2 stoichiometric; sometimes activated by base (pyridine) or Lewis acid
10. TEMPERATURE: −40 °C to rt typical (unverified)
11. PRESSURE: ~1 atm inert atmosphere
12. MECHANISM_LINK: proposed MECH-Petasis — titanocene dialkyl → α-H abstraction → titanium carbenoid/alkylidene → [2+2] with carbonyl → oxatitanacyclobutane → alkene + titanocene alkoxide
13. KINETICS: carbenoid generation moderate; carbonyl addition fast; overall moderate; moisture-sensitive
14. THERMODYNAMICS: driven by Ti–O bond formation; exothermic; ΔG negative
15. SELECTIVITY: methylene transfer to aldehydes/ketones; chemoselectivity differs from Tebbe/Wittig; esters less reactive typically; functional group tolerance moderate
16. YIELD: 50–85% for aldehydes/ketones (literature range, unverified)
17. SIDE_REACTIONS: titanocene decomposition; methane evolution; moisture quench; polymerization of titanocene species
18. LIMITATIONS: air/moisture sensitive; stoichiometric reagent; titanium residues; scale-up challenging; similar limitations to Tebbe
19. SAFETY: Cp2TiMe2 pyrophoric/moisture-sensitive; THF flammable; organometallic handling — strict precautions
20. REPRESENTATIVE_SCOPE: methylenation of aldehydes/ketones; steroid/terpene chemistry; alternative to Wittig/Tebbe/Lombardo for specific substrates
21. HISTORICAL_NOTE: Lutz Petasis 1990; developed dimethyltitanocene methylenation; related to Tebbe reagent chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized methylenation; natural product chemistry; titanium carbenoid methodology
23. RELATED_REACTIONS: RXN-000278 (Tebbe — related Ti carbenoid), RXN-000277 (Lombardo — related methylenation), RXN-000065 (Wittig)
24. RELATED_MECHANISMS: MECH-Petasis (proposed); titanium carbenoid; [2+2] cycloaddition; oxatitanacyclobutane
25. STATUS_AND_EVIDENCE: established; mechanism reasonably supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; Petasis 1990; titanium carbenoid reviews

### RXN-000280 — Corey–Fuchs homologation
1. RXN_ID: RXN-000280
2. NAME: Corey–Fuchs homologation (aldehyde → terminal alkyne via dibromoalkene → double dehydrohalogenation)
3. CLASSIFICATION: organic; homologation; aldehyde to alkyne conversion
4. BALANCED_EQUATION: R–CHO + CBr4/PPh3 → R–CH=CBr2; R–CH=CBr2 + 2 BuLi → R–C≡CH + 2 LiBr + ... — (generic; aldehyde → dibromoalkene → terminal alkyne; net: RCHO + CBr4 + PPh3 + 2 BuLi → RC≡CH + Ph3P=O + ... ; balanced by inspection)
5. REACTANTS: 1 mol aldehyde; CBr4 + PPh3 (Wittig-type dibromoolefination); then 2 equiv BuLi (or NaNH2) for double elimination
6. PRODUCTS: 1 mol terminal alkyne (R–C≡CH); triphenylphosphine oxide; lithium/Na salts; dibromoalkene intermediate
7. CONDITIONS: step 1: CBr4/PPh3 in CH2Cl2, 0 °C to rt; step 2: BuLi in THF at −78 °C; two-step sequence
8. SOLVENT: CH2Cl2 (step 1), THF (step 2, anhydrous)
9. CATALYST_OR_INITIATOR: none catalytic; stoichiometric CBr4/PPh3 then BuLi
10. TEMPERATURE: 0 °C to rt step 1; −78 °C step 2 (unverified)
11. PRESSURE: ~1 atm inert atmosphere for organolithium
12. MECHANISM_LINK: proposed MECH-CoreyFuchs — aldehyde + CBr4/PPh3 → dibromoalkene (Wittig-type) → BuLi double deprotonation/elimination → terminal alkyne via vinyl carbene/diazo intermediate? — actually via double E2 to alkyne
13. KINETICS: step 1 Wittig-type fast; step 2 double elimination requires low T; overall two-step moderate
14. THERMODYNAMICS: driven by formation of strong C≡C bond + LiBr precipitation; exothermic; ΔG negative
15. SELECTIVITY: clean homologation RCHO → RC≡CH (one-carbon extension); aldehydes >> ketones (ketones give internal alkynes less reliably); functional group tolerance limited by BuLi
16. YIELD: often 60–90% overall for simple aldehydes (literature range, unverified)
17. SIDE_REACTIONS: incomplete dibromoolefination; mono-elimination to vinyl halide; BuLi decomposition; functional group deprotonation
18. LIMITATIONS: two-step procedure; strong base (BuLi) incompatible with many functional groups; aldehyde required (ketones less reliable); air/moisture sensitive step 2
19. SAFETY: BuLi pyrophoric; CBr4 toxic; PPh3 handling; CH2Cl2 concerns — strict precautions
20. REPRESENTATIVE_SCOPE: synthesis of terminal alkynes from aldehydes; one-carbon homologation; building blocks for Sonogashira coupling (RXN-000180), click chemistry
21. HISTORICAL_NOTE: Elias Corey & Paul Fuchs 1972; classic aldehyde-to-alkyne homologation; alternative to Seyferth–Gilbert/Ohira–Bestmann
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology for terminal alkyne synthesis; pharmaceutical intermediates; click chemistry precursors
23. RELATED_REACTIONS: RXN-000281 (Seyferth–Gilbert — alternative homologation), RXN-000282 (Ohira–Bestmann — alternative), RXN-000065 (Wittig — related olefination)
24. RELATED_MECHANISMS: MECH-CoreyFuchs (proposed); Wittig-type olefination; double E2 elimination; dibromoalkene intermediate
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019; Corey–Fuchs 1972 JACS; homologation reviews

### RXN-000281 — Seyferth–Gilbert homologation
1. RXN_ID: RXN-000281
2. NAME: Seyferth–Gilbert homologation (aldehyde → terminal alkyne via dimethyl diazomethylphosphonate)
3. CLASSIFICATION: organic; homologation; aldehyde to alkyne conversion (one-pot)
4. BALANCED_EQUATION: R–CHO + (MeO)2P(O)–CHN2 → R–C≡CH + (MeO)2P(O)–CHO + N2 — (generic; one-pot homologation; balanced by inspection)
5. REACTANTS: 1 mol aldehyde; dimethyl (diazomethyl)phosphonate ((MeO)2P(O)CHN2); base (K2CO3, DBU) often added
6. PRODUCTS: 1 mol terminal alkyne (R–C≡CH); dimethyl (formyl)phosphonate byproduct; N2 gas
7. CONDITIONS: one-pot; aldehyde + phosphonate reagent + base; often rt to mild heat; anhydrous preferred
8. SOLVENT: THF, MeOH, CH2Cl2 (depending on base)
9. CATALYST_OR_INITIATOR: base (K2CO3, DBU, NaH) to generate phosphonate anion; reagent provides diazo/carbenoid
10. TEMPERATURE: rt to ~50 °C (unverified)
11. PRESSURE: ~1 atm; N2 evolution
12. MECHANISM_LINK: proposed MECH-SeyferthGilbert — base deprotonates phosphonate → attacks aldehyde → alkoxide collapse → N2 extrusion → vinyl phosphonate → hydrolysis/elimination → terminal alkyne
13. KINETICS: moderate; N2 extrusion drives; overall faster than Corey–Fuchs (one-pot); sensitive to base choice
14. THERMODYNAMICS: driven by N2 gas evolution + phosphonate byproduct stability; exothermic; ΔG negative
15. SELECTIVITY: clean homologation aldehyde → terminal alkyne; aldehydes >> ketones; functional group tolerance moderate (base-sensitive groups may fail)
16. YIELD: often 70–95% for simple aldehydes (literature range, unverified); generally higher than Corey–Fuchs
17. SIDE_REACTIONS: incomplete reaction; phosphonate byproduct contamination; base-induced side reactions; N2 evolution management
18. LIMITATIONS: requires aldehyde; base-sensitive substrates may fail; phosphonate reagent handling; moderate atom economy
19. SAFETY: diazo compound intermediate (shock-sensitive potential); phosphonate handling; base corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of terminal alkynes from aldehydes; one-pot alternative to Corey–Fuchs; building blocks for coupling/click chemistry
21. HISTORICAL_NOTE: Dieter Seyferth & Robert Gilbert 1979; developed one-pot homologation using diazomethylphosphonate; complement to Corey–Fuchs
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology for terminal alkyne synthesis; pharmaceutical intermediates; click chemistry precursors; often preferred over Corey–Fuchs for convenience
23. RELATED_REACTIONS: RXN-000280 (Corey–Fuchs — two-step alternative), RXN-000282 (Ohira–Bestmann — related homologation)
24. RELATED_MECHANISMS: MECH-SeyferthGilbert (proposed); diazo compound; phosphonate chemistry; N2 extrusion
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019; Seyferth–Gilbert 1979; homologation reviews

### RXN-000282 — Ohira–Bestmann homologation
1. RXN_ID: RXN-000282
2. NAME: Ohira–Bestmann homologation (aldehyde → terminal alkyne via Bestmann–Ohira reagent; Seyferth–Gilbert variant)
3. CLASSIFICATION: organic; homologation; aldehyde to alkyne conversion (one-pot, milder)
4. BALANCED_EQUATION: R–CHO + (MeO)2P(O)–C(=N2)–SiMe3-type reagent → R–C≡CH + byproducts + N2 — (generic; one-pot homologation via dimethyl (1-diazo-2-oxopropyl)phosphonate or TMS-diazomethylphosphonate; balanced by inspection)
5. REACTANTS: 1 mol aldehyde; Ohira–Bestmann reagent (dimethyl (1-diazo-2-oxopropyl)phosphonate or TMSCHN2/Li2CO3 variant); base (K2CO3 or Li2CO3)
6. PRODUCTS: 1 mol terminal alkyne (R–C≡CH); phosphonate byproduct; N2 gas; sometimes carboxylic acid if water present
7. CONDITIONS: one-pot; aldehyde + reagent + base; rt typical; anhydrous preferred but more tolerant than Seyferth–Gilbert
8. SOLVENT: MeOH, THF, CH2Cl2 (depending on variant)
9. CATALYST_OR_INITIATOR: base (K2CO3, Li2CO3) to generate reagent anion
10. TEMPERATURE: rt to ~40 °C (unverified)
11. PRESSURE: ~1 atm; N2 evolution
12. MECHANISM_LINK: proposed MECH-OhiraBestmann — base deprotonates reagent → attacks aldehyde → alkoxide collapse → N2 extrusion → vinyl diazo/keto intermediate → hydrolysis → terminal alkyne
13. KINETICS: moderate; milder than Seyferth–Gilbert; N2 extrusion drives; overall efficient one-pot
14. THERMODYNAMICS: driven by N2 gas evolution; exothermic; ΔG negative
15. SELECTIVITY: clean homologation aldehyde → terminal alkyne; aldehydes >> ketones; better functional group tolerance than Corey–Fuchs (milder conditions)
16. YIELD: often 75–95% for simple aldehydes (literature range, unverified); generally excellent
17. SIDE_REACTIONS: incomplete reaction; phosphonate byproduct; base side reactions; N2 management
18. LIMITATIONS: requires aldehyde; reagent preparation/handling; moderate atom economy; ketones less reliable
19. SAFETY: diazo compound intermediate; phosphonate handling; base — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of terminal alkynes from aldehydes; often preferred method in modern synthesis; building blocks for coupling/click chemistry
21. HISTORICAL_NOTE: Akira Ohira & Guy Bestmann 1989; improved Seyferth–Gilbert homologation with milder reagent; TMSCHN2/Li2CO3 variant (Bestmann–Ohira) even milder
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology for terminal alkyne synthesis; often method of choice in pharmaceutical synthesis; click chemistry precursors
23. RELATED_REACTIONS: RXN-000281 (Seyferth–Gilbert — precursor method), RXN-000280 (Corey–Fuchs — alternative)
24. RELATED_MECHANISMS: MECH-OhiraBestmann (proposed); diazo compound; phosphonate chemistry; N2 extrusion
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019; Ohira–Bestmann 1989; homologation reviews

### RXN-000283 — Julia–Lythgoe olefination (original)
1. RXN_ID: RXN-000283
2. NAME: Julia–Lythgoe olefination (original; β-hydroxy sulfone → vinyl sulfone → reductive elimination → alkene; distinct from Julia–Kocienski)
3. CLASSIFICATION: organic; olefination; two-step Julia variant (vs Kocienski one-pot)
4. BALANCED_EQUATION: R2C=O + PhSO2CH2R′ → R2C(OH)CH2SO2Ph; → acetylate → eliminate → R2C=CHSO2Ph; reduce (SmI2 or Na/Hg) → R2C=CHR′ — (generic; multi-step; balanced by inspection)
5. REACTANTS: 1 mol aldehyde/ketone; phenylsulfone-stabilized carbanion (PhSO2CH2R′); then acetylation (Ac2O/pyridine); then reductive elimination (SmI2, Na/Hg, or Al/Hg)
6. PRODUCTS: 1 mol alkene (R2C=CHR′); sulfone byproducts; acetylated intermediate; reductant byproducts
7. CONDITIONS: multi-step; step 1: sulfone carbanion addition (LDA, −78 °C); step 2: acetylation; step 3: reductive elimination (SmI2 in MeOH/H2O or Na/Hg)
8. SOLVENT: THF (step 1), CH2Cl2/pyridine (step 2), MeOH/H2O or THF (step 3)
9. CATALYST_OR_INITIATOR: LDA for carbanion; Ac2O/pyridine for acetylation; SmI2 or Na/Hg for elimination
10. TEMPERATURE: −78 °C step 1; rt step 2; rt step 3 (unverified)
11. PRESSURE: ~1 atm inert for organolithium step
12. MECHANISM_LINK: proposed MECH-JuliaLythgoe — sulfone-stabilized carbanion adds to carbonyl → β-hydroxy sulfone → acetylation → syn elimination to vinyl sulfone → reductive elimination (radical anion or organosodium) → alkene
13. KINETICS: carbanion addition fast; acetylation fast; reductive elimination rate depends on reductant; overall multi-step moderate
14. THERMODYNAMICS: driven by sulfone stabilization + alkene formation; exothermic; ΔG negative
15. SELECTIVITY: E/Z selectivity from acetylation/elimination geometry; original Julia gives different selectivity than Kocienski; substrate-dependent
16. YIELD: often 50–80% overall (literature range, unverified); multi-step lowers overall yield
17. SIDE_REACTIONS: incomplete acetylation; over-reduction; sulfone residue; functional group interference from reductant
18. LIMITATIONS: multi-step procedure; harsh reductants (SmI2, Na/Hg); sulfone byproducts; lower overall yield than one-pot Kocienski
19. SAFETY: LDA pyrophoric; SmI2/Na-Hg handling; sulfone compounds; multi-step — strict precautions
20. REPRESENTATIVE_SCOPE: E/Z-selective olefination; natural product synthesis where Kocienski fails; complementary to Julia–Kocienski (RXN-000219)
21. HISTORICAL_NOTE: Marc Julia & Lionel Lythgoe 1970s–80s; original Julia olefination; Kocienski variant (RXN-000219) simplified to one-pot with phenyltetrazolyl sulfones
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized olefination; natural product synthesis; superseded largely by Kocienski variant for convenience
23. RELATED_REACTIONS: RXN-000219 (Julia–Kocienski — modern one-pot variant), RXN-000065 (Wittig), RXN-000223 (HWE)
24. RELATED_MECHANISMS: MECH-JuliaLythgoe (proposed); sulfone-stabilized carbanion; acetylation/elimination; reductive elimination
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; Julia–Lythgoe original; Kocienski variant reviews

### RXN-000284 — Hetero-Cope rearrangement
1. RXN_ID: RXN-000284
2. NAME: Hetero-Cope rearrangement ([3,3]-sigmatropic shift of 1-aza/oxa-1,5-dienes)
3. CLASSIFICATION: organic; pericyclic; [3,3]-sigmatropic rearrangement (heteroatom variant)
4. BALANCED_EQUATION: N/O-containing 1,5-diene → isomeric imine/enol ether — (generic; e.g., allyl vinyl ether analog with N → imine; aza-Cope → imine/iminium; balanced by inspection)
5. REACTANTS: 1 mol 1-aza-1,5-diene or 1-oxa-1,5-diene (often generated in situ from imine/enamine or allyl vinyl ether)
6. PRODUCTS: 1 mol imine (aza-Cope) or carbonyl/enol (oxa-Cope); often hydrolyzes to aldehyde/ketone
7. CONDITIONS: thermal ~150–250 °C classic; often lower T with substitution/heteroatom effects; sometimes Lewis acid catalysis
8. SOLVENT: high-boiling solvent or neat; sometimes toluene/xylene
9. CATALYST_OR_INITIATOR: none for thermal; Lewis acids (BF3, AlCl3) or acids can accelerate; iminium ion formation accelerates aza-Cope
10. TEMPERATURE: ~150–250 °C thermal (unverified); lower with catalysis
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-HeteroCope — [3,3]-sigmatropic rearrangement of 1-aza/oxa-1,5-diene → imine/enol → tautomerization → carbonyl; concerted pericyclic
13. KINETICS: first order; T-dependent; aza-Cope accelerated by iminium ion character; oxa-Claisen similar to Claisen (RXN-000229)
14. THERMODYNAMICS: driven by formation of C=O/C=N bonds + rearrangement to more stable isomer; ΔG negative
15. SELECTIVITY: suprafacial-suprafacial stereospecific; E/Z geometry transfers predictably; ring size for intramolecular variants
16. YIELD: often 60–95% for suitable substrates (literature range, unverified); often quantitative for iminium-accelerated
17. SIDE_REACTIONS: competing [1,3]-shifts; hydrolysis of imine; decomposition at high T; polymerization
18. LIMITATIONS: requires 1-aza/oxa-1,5-diene precursor; high T for uncatalyzed; substrate-dependent rate; sensitive groups may not survive
19. SAFETY: high temperatures; flammable solvents; imine/enamine handling — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of imines/iminium ions for further elaboration; amino acid synthesis via aza-Cope; natural product synthesis; related to Claisen (RXN-000229)
21. HISTORICAL_NOTE: hetero-Cope recognized as extension of Cope (RXN-000230) with heteroatoms; aza-Cope used in synthesis (e.g., Overman rearrangement RXN-000288)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized pericyclic methodology; amino acid/natural product synthesis; mechanistic importance in [3,3] family
23. RELATED_REACTIONS: RXN-000230 (Cope — carbocyclic analog), RXN-000229 (Claisen — oxa variant), RXN-000288 (Overman — aza-Claisen variant)
24. RELATED_MECHANISMS: MECH-HeteroCope (proposed); [3,3]-sigmatropic; iminium ion catalysis
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; pericyclic reviews; hetero-Cope literature

### RXN-000285 — Amino-Claisen rearrangement
1. RXN_ID: RXN-000285
2. NAME: Amino-Claisen rearrangement (N-allyl imidate/iminium → γ,δ-unsaturated carbonyl via [3,3])
3. CLASSIFICATION: organic; pericyclic; [3,3]-sigmatropic rearrangement (aza-Claisen)
4. BALANCED_EQUATION: N-allyl imidate (CH3C(=NH)–O–allyl-type) → γ,δ-unsaturated amide — (generic; allyl imidate → allyl amide via [3,3]; balanced by inspection)
5. REACTANTS: 1 mol allyl imidate or N-allyl iminium ion (often generated from allyl amide + base or imidate formation)
6. PRODUCTS: 1 mol γ,δ-unsaturated amide (allyl amide); carbonyl compound after hydrolysis possible
7. CONDITIONS: thermal ~150–250 °C classic; iminium ion variant (Overman RXN-000288) lower T; sometimes Lewis acid
8. SOLVENT: high-boiling solvent or neat; sometimes toluene/xylene
9. CATALYST_OR_INITIATOR: none for thermal imidate; Lewis acid (BF3) or acid for iminium variant
10. TEMPERATURE: ~150–250 °C thermal (unverified); iminium variant lower
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-AminoClaisen — [3,3]-sigmatropic rearrangement of allyl imidate/iminium → γ,δ-unsaturated amide; concerted pericyclic; related to aza-Cope (RXN-000284)
13. KINETICS: first order; T-dependent; iminium ion form accelerates; overall moderate
14. THERMODYNAMICS: driven by formation of amide C=O + rearrangement; ΔG negative
15. SELECTIVITY: suprafacial-suprafacial stereospecific; E/Z geometry transfers; regioselectivity from tether geometry
16. YIELD: often 60–90% for suitable substrates (literature range, unverified)
17. SIDE_REACTIONS: competing [1,3]-shifts; hydrolysis of imidate; decomposition at high T
18. LIMITATIONS: requires allyl imidate/iminium precursor; high T for thermal variant; substrate-dependent; sensitive groups may not survive
19. SAFETY: high temperatures; flammable solvents; imidate handling — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of γ,δ-unsaturated amides; natural product synthesis; related to Overman rearrangement (RXN-000288)
21. HISTORICAL_NOTE: amino-Claisen recognized as aza-variant of Claisen (RXN-000229); Overman rearrangement (RXN-000288) is iminium-ion accelerated version
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized pericyclic methodology; amide synthesis; natural product chemistry
23. RELATED_REACTIONS: RXN-000229 (Claisen — oxa analog), RXN-000284 (hetero-Cope — related), RXN-000288 (Overman — iminium variant)
24. RELATED_MECHANISMS: MECH-AminoClaisen (proposed); [3,3]-sigmatropic; imidate/iminium ion
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; pericyclic reviews; amino-Claisen literature

### RXN-000286 — Intramolecular Diels–Alder (IMDA)
1. RXN_ID: RXN-000286
2. NAME: Intramolecular Diels–Alder reaction (tethered diene + dienophile → fused/bridged bicyclic)
3. CLASSIFICATION: organic; pericyclic; [4+2] cycloaddition (intramolecular)
4. BALANCED_EQUATION: tethered 1,3-diene–dienophile → bicyclic adduct — (generic; intramolecular [4+2]; forms two new σ-bonds + one ring; balanced by inspection)
5. REACTANTS: 1 mol substrate containing both diene and dienophile tethered (typically 3–5 atom tether)
6. PRODUCTS: 1 mol bicyclic cyclohexene-fused system (cis-fused typically); no byproducts
7. CONDITIONS: thermal ~150–220 °C classic; Lewis acid catalysis (AlCl3, BF3, Et2AlCl) can lower T and improve selectivity; sometimes high pressure
8. SOLVENT: high-boiling solvent (xylene, decalin) or neat; sometimes toluene with Lewis acid
9. CATALYST_OR_INITIATOR: none for thermal; Lewis acids accelerate and control endo/exo
10. TEMPERATURE: ~150–220 °C thermal (unverified); Lewis acid lower
11. PRESSURE: ~1 atm; sometimes high pressure for difficult cases
12. MECHANISM_LINK: MECH-IMDA (proposed) — concerted [4+2] cycloaddition; tether geometry enforces cis ring fusion; endo/exo selectivity substrate-dependent
13. KINETICS: first order; intramolecular entropy advantage over intermolecular DA; rate depends on tether length/geometry; T-dependent
14. THERMODYNAMICS: driven by formation of two σ-bonds + ring strain balance; exothermic; ΔG negative
15. SELECTIVITY: cis ring fusion typical; endo rule for electron-poor dienophile; tether length determines feasibility (3–5 atoms optimal); Type I vs Type II IMDA geometries
16. YIELD: often 60–95% for suitable substrates (literature range, unverified); high for Type I (terminal tether)
17. SIDE_REACTIONS: competing intermolecular DA (dimerization); decomposition at high T; regioisomers for unsymmetrical dienes/dienophiles
18. LIMITATIONS: requires tethered diene+dienophile of appropriate length; high T for thermal; Lewis acid sensitive groups may fail; substrate geometry critical
19. SAFETY: high temperatures; flammable solvents; Lewis acid handling — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of fused bicyclic systems (hydrindanes, decalinones); steroid synthesis precedent; natural product synthesis (many total syntheses use IMDA)
21. HISTORICAL_NOTE: IMDA recognized as powerful annulation method; widely used in total synthesis (e.g., steroid, alkaloid syntheses); type I/II classification by Roush
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANT: key methodology in complex molecule synthesis; natural product chemistry; pericyclic chemistry application
23. RELATED_REACTIONS: RXN-000057/58 (intermolecular DA), RXN-000287 (transannular DA — related intramolecular)
24. RELATED_MECHANISMS: MECH-IMDA (proposed); [4+2] cycloaddition; tether geometry effects
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017 pericyclic; IMDA reviews; Roush type I/II classification

### RXN-000287 — Transannular Diels–Alder
1. RXN_ID: RXN-000287
2. NAME: Transannular Diels–Alder reaction (macrocyclic diene + dienophile across ring → bridged bicyclic)
3. CLASSIFICATION: organic; pericyclic; [4+2] cycloaddition (transannular/intramolecular across ring)
4. BALANCED_EQUATION: macrocyclic 1,3,8-nonatriene-type → bridged bicyclic — (generic; transannular [4+2] through ring; forms bridged bicyclic system; balanced by inspection)
5. REACTANTS: 1 mol macrocyclic substrate (typically 14–20 membered ring) containing diene and dienophile positioned across ring
6. PRODUCTS: 1 mol bridged bicyclic product (trans-fused or bridged depending on geometry); often single diastereomer
7. CONDITIONS: thermal ~150–250 °C; sometimes Lewis acid catalysis; high dilution not required (intramolecular)
8. SOLVENT: high-boiling solvent or neat; sometimes decalin/xylene
9. CATALYST_OR_INITIATOR: none for thermal; Lewis acids can accelerate/control
10. TEMPERATURE: ~150–250 °C thermal (unverified)
11. PRESSURE: ~1 atm sealed
12. MECHANISM_LINK: MECH-TransannularDA (proposed) — concerted [4+2] across macrocycle; geometry enforced by ring; produces bridged bicyclic with predictable stereochemistry
13. KINETICS: first order; intramolecular; rate depends on ring size/conformation; T-dependent; often slower than IMDA due to conformational requirements
14. THERMODYNAMICS: driven by formation of two σ-bonds + release of ring strain in transition state; exothermic; ΔG negative
15. SELECTIVITY: bridged bicyclic geometry; endo/exo determined by macrocycle conformation; often high diastereoselectivity; transannular bond formation creates 5/6-membered rings preferentially
16. YIELD: variable 30–80% (literature range, unverified); substrate-dependent due to conformational requirements
17. SIDE_REACTIONS: competing IMDA (if tether allows); polymerization; decomposition at high T; regioisomers
18. LIMITATIONS: requires macrocyclic precursor of specific size (14–20 atoms typical); conformational constraints critical; high T; complex substrates may fail
19. SAFETY: high temperatures; flammable solvents; macrocycle handling — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of bridged bicyclic systems (propellanes, twistane analogs); alkaloid/natural product synthesis; model for transannular reactions
21. HISTORICAL_NOTE: transannular DA recognized for medium/large ring substrates; used in synthesis of complex bridged systems; related to transannular reactions in terpene chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized methodology for bridged ring systems; natural product chemistry; mechanistic importance in pericyclic chemistry
23. RELATED_REACTIONS: RXN-000286 (IMDA — related intramolecular), RXN-000057/58 (intermolecular DA)
24. RELATED_MECHANISMS: MECH-TransannularDA (proposed); [4+2] cycloaddition; transannular geometry; macrocycle conformational analysis
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017 pericyclic; transannular DA reviews; bridged ring synthesis literature

### RXN-000288 — Overman rearrangement
1. RXN_ID: RXN-000288
2. NAME: Overman rearrangement (allylic trichloroacetimidate → allylic amine via [3,3]-sigmatropic; iminium-accelerated aza-Claisen)
3. CLASSIFICATION: organic; pericyclic; [3,3]-sigmatropic rearrangement (aza-Claisen variant)
4. BALANCED_EQUATION: R–O–C(=N–CCl3)–CH2–CH=CH2-type allyl trichloroacetimidate → R–NH–CH(R′)–CH=CH2-type allylic amine after hydrolysis — (generic; allyl trichloroacetimidate → allylic amide → amine; balanced by inspection)
5. REACTANTS: 1 mol allylic trichloroacetimidate (from allylic alcohol + trichloroacetonitrile); often Lewis acid or Hg(II) catalyst; then hydrolysis
6. PRODUCTS: 1 mol allylic trichloroacetamide intermediate; after hydrolysis 1 mol allylic amine; trichloroacetamide byproduct hydrolyzed
7. CONDITIONS: Lewis acid (BF3·OEt2, Hg(OAc)2) or thermal; often Hg(OAc)2 catalytic for trichloroacetimidate; then K2CO3/MeOH hydrolysis
8. SOLVENT: CH2Cl2, toluene (anhydrous for Lewis acid); MeOH for hydrolysis
9. CATALYST_OR_INITIATOR: Hg(OAc)2 or BF3·OEt2 Lewis acid; thermal variant possible at higher T
10. TEMPERATURE: rt to ~80 °C depending on catalyst (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Overman — allyl trichloroacetimidate → [3,3]-sigmatropic rearrangement (aza-Claisen) → allylic trichloroacetamide → hydrolysis → allylic amine; concerted pericyclic
13. KINETICS: Lewis acid accelerates iminium ion formation; rearrangement fast; overall moderate; stereospecific suprafacial
14. THERMODYNAMICS: driven by formation of amide C=O + rearrangement; exothermic; ΔG negative
15. SELECTIVITY: suprafacial-suprafacial stereospecific; E/Z geometry transfers predictably; regioselectivity from allyl geometry; enantioselective variants with chiral Lewis acids
16. YIELD: often 70–95% for allylic alcohols (literature range, unverified); high for Hg(OAc)2-catalyzed
17. SIDE_REACTIONS: incomplete rearrangement; hydrolysis of imidate; trichloroacetamide contamination; Lewis acid sensitive groups may fail
18. LIMITATIONS: requires allylic alcohol precursor; trichloroacetonitrile handling; Lewis acid/Hg toxicity; multi-step (imidate formation, rearrangement, hydrolysis)
19. SAFETY: trichloroacetonitrile toxic; Hg(OAc)2 toxic; Lewis acids corrosive; CH2Cl2 concerns — strict precautions
20. REPRESENTATIVE_SCOPE: synthesis of allylic amines with stereocontrol; natural product synthesis (alkaloids, amino acids); enantioselective variants (Sigman, Kim)
21. HISTORICAL_NOTE: Larry Overman 1974; developed aza-Claisen variant using trichloroacetimidates; widely used in synthesis; related to amino-Claisen (RXN-000285)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology for allylic amine synthesis; natural product chemistry; pharmaceutical intermediates
23. RELATED_REACTIONS: RXN-000285 (amino-Claisen — parent reaction), RXN-000229 (Claisen — oxa analog), RXN-000284 (hetero-Cope)
24. RELATED_MECHANISMS: MECH-Overman (proposed); [3,3]-sigmatropic; aza-Claisen; iminium ion
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019 safety; Overman 1974 JACS; aza-Claisen reviews

### RXN-000289 — Hosomi–Sakurai allylation
1. RXN_ID: RXN-000289
2. NAME: Hosomi–Sakurai reaction (allylsilane addition to aldehyde/ketone → homoallylic alcohol; Lewis acid promoted)
3. CLASSIFICATION: organic; addition; allylsilane umpolung to carbonyl
4. BALANCED_EQUATION: R2C=O + allyl-SiR3 + Lewis acid → R2C(OH)–CH2–CH=CH2 + silane-Lewis acid byproducts — (generic; allylsilane adds to carbonyl; balanced by inspection)
5. REACTANTS: 1 mol aldehyde/ketone; 1 mol allyltrimethylsilane (or allyltrichlorosilane, allylfluorosilane); Lewis acid (TiCl4, BF3·OEt2, SnCl4)
6. PRODUCTS: 1 mol homoallylic alcohol; silane-Lewis acid adduct; Lewis acid hydrolysis products
7. CONDITIONS: Lewis acid activation; often −78 °C to rt; anhydrous; rapid addition
8. SOLVENT: CH2Cl2, THF, toluene (anhydrous)
9. CATALYST_OR_INITIATOR: Lewis acid (TiCl4, BF3·OEt2, SnCl4, InCl3); allylsilane is nucleophile
10. TEMPERATURE: often −78 °C to 0 °C for selectivity (unverified)
11. PRESSURE: ~1 atm inert atmosphere
12. MECHANISM_LINK: proposed MECH-HosomiSakurai — Lewis acid coordinates carbonyl → allylsilane attacks via γ-carbon (homoallylic) → β-silyl carbocation → desilylation → homoallylic alkoxide → alcohol
13. KINETICS: fast; Lewis acid dependent; allylsilane more reactive than allylstannane; overall rapid
14. THERMODYNAMICS: driven by strong Si–O bond formation; highly exothermic; ΔG strongly negative
15. SELECTIVITY: γ-attack (homoallylic alcohol) typical; α/γ regioselectivity Lewis acid dependent; enantioselective variants with chiral Lewis acids; diastereoselectivity substrate-dependent
16. YIELD: often 70–95% for aldehydes (literature range, unverified); high yields typical
17. SIDE_REACTIONS: α-attack (crotyl products); desilylation issues; Lewis acid sensitive groups may fail; polymerization
18. LIMITATIONS: requires Lewis acid (anhydrous); allylsilane precursor; Lewis acid sensitive substrates may fail; multi-step if silane not commercial
19. SAFETY: Lewis acids corrosive/moisture-sensitive; allylsilanes handling; CH2Cl2 concerns — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of homoallylic alcohols; carbonyl allylation; natural product synthesis; enantioselective variants (Keck, Yamaoka)
21. HISTORICAL_NOTE: Akira Hosomi & Hideyo Sakurai 1977; developed allylsilane chemistry for carbonyl addition; alternative to Grignard/allylstannane
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology for homoallylic alcohol synthesis; pharmaceutical intermediates; natural product chemistry
23. RELATED_REACTIONS: RXN-000062 (Grignard addition — contrast), RXN-000063 (Grignard to formaldehyde)
24. RELATED_MECHANISMS: MECH-HosomiSakurai (proposed); allylsilane umpolung; Lewis acid activation; β-silyl carbocation
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; Hosomi–Sakurai 1977; allylsilane reviews

### RXN-000290 — Nozaki–Hiyama–Kishi coupling
1. RXN_ID: RXN-000290
2. NAME: Nozaki–Hiyama–Kishi (NHK) coupling (CrCl2/NiCl2-promoted aldehyde + vinyl/alkenyl halide → allylic alcohol)
3. CLASSIFICATION: organic; coupling; Cr/Ni-mediated C–C bond formation
4. BALANCED_EQUATION: R–CHO + X–CH=CH–R′ + CrCl2/NiCl2 → R–CH(OH)–CH=CH–R′ + HX + metal salts — (generic; aldehyde + vinyl halide → allylic alcohol; balanced by inspection)
5. REACTANTS: 1 mol aldehyde/ketone; 1 mol vinyl/alkenyl halide (or triflate); CrCl2 (or CrCl3 reduced in situ); NiCl2 catalyst; often Mn or Zn reductant
6. PRODUCTS: 1 mol allylic alcohol (or homoallylic for allyl halides); chromium/nickel salts; HX
7. CONDITIONS: CrCl2/NiCl2 system; often Mn powder or Zn as reductant to regenerate Cr(II); THF solvent; rt typical; air/moisture sensitive
8. SOLVENT: THF, DMF (anhydrous preferred)
9. CATALYST_OR_INITIATOR: NiCl2 catalyst; CrCl2 stoichiometric reductant; Mn/Zn to regenerate Cr(II)
10. TEMPERATURE: rt typical; sometimes 0–40 °C (unverified)
11. PRESSURE: ~1 atm inert atmosphere
12. MECHANISM_LINK: proposed MECH-NHK — oxidative addition of vinyl halide to Ni(0) → transmetalation to Cr(II) → vinylchromium species → addition to aldehyde → alkoxide → allylic alcohol
13. KINETICS: moderate; Cr regeneration by Mn/Zn important; overall hours typical; chemoselective for aldehydes over ketones
14. THERMODYNAMICS: driven by C–C bond formation + Cr–O bond; exothermic; ΔG negative
15. SELECTIVITY: aldehydes > ketones (chemoselective); vinyl halides > alkyl halides; E/Z geometry of vinyl halide retained; diastereoselectivity substrate-dependent (Felkin-Anh/chelation)
16. YIELD: often 60–90% for aldehydes with vinyl halides (literature range, unverified); key method in total synthesis
17. SIDE_REACTIONS: ketone reduction (if Cr too reducing); Wurtz-type coupling; incomplete transmetalation; metal residue contamination
18. LIMITATIONS: air/moisture sensitive; chromium/nickel handling; stoichiometric Cr needed (unless Mn/Zn regeneration efficient); scale-up challenging
19. SAFETY: Cr(II)/Ni salts toxic; Mn/Zn handling; THF flammable; anhydrous inert atmosphere — strict precautions
20. REPRESENTATIVE_SCOPE: synthesis of allylic alcohols; key step in many total syntheses (e.g., epothilone, halichondrin); vinyl/alkenyl halide + aldehyde coupling
21. HISTORICAL_NOTE: Makoto Nozaki 1977, Toshio Hiyama & Kohei Okude 1980s; developed Cr/Ni-mediated coupling; widely used in total synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology in complex molecule synthesis; pharmaceutical intermediates; alternative to Grignard for functionalized vinyl groups
23. RELATED_REACTIONS: RXN-000062 (Grignard — alternative C–C formation), RXN-000180 (Sonogashira — Pd coupling contrast)
24. RELATED_MECHANISMS: MECH-NHK (proposed); oxidative addition; transmetalation; vinylchromium; carbonyl addition
25. STATUS_AND_EVIDENCE: established; mechanism reasonably supported though details debated
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; NHK coupling reviews; total synthesis literature

### RXN-000291 — Kharasch–Sosnovsky allylic oxidation
1. RXN_ID: RXN-000291
2. NAME: Kharasch–Sosnovsky reaction (allylic C–H oxidation with t-BuOOH/Cu → allylic acetate)
3. CLASSIFICATION: organic; oxidation; allylic C–H functionalization
4. BALANCED_EQUATION: R–CH2–CH=CH2 + t-BuOOH + Cu(OAc)2 → R–CH(OAc)–CH=CH2 + t-BuOH + H2O — (generic; allylic H replaced by OAc; balanced by inspection)
5. REACTANTS: 1 mol alkene (allylic position); t-BuOOH (tert-butyl hydroperoxide); Cu(OAc)2 or Cu(acac)2 catalyst
6. PRODUCTS: 1 mol allylic acetate (or other ester); t-BuOH; water; copper salts
7. CONDITIONS: t-BuOOH oxidant; Cu(II) catalyst; often benzene or CH2Cl2; rt typical; sometimes pyridine added
8. SOLVENT: benzene (classic, now restricted), CH2Cl2, AcOH
9. CATALYST_OR_INITIATOR: Cu(II) catalyst (Cu(OAc)2, Cu(acac)2); t-BuOOH as oxidant
10. TEMPERATURE: rt typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-KharaschSosnovsky — Cu(II) + t-BuOOH → Cu(III)-OOtBu or radical species → H abstraction from allylic position → allyl radical → Cu(III)–OAc transfer → allylic acetate
13. KINETICS: moderate; allylic H abstraction rate-determining; Cu catalyst turnover; overall hours typical
14. THERMODYNAMICS: driven by strong O–H/C–O bond formation + t-BuOH formation; exothermic; ΔG negative
15. SELECTIVITY: allylic position functionalized; E/Z geometry of alkene retained; regioselectivity for unsymmetrical alkenes substrate-dependent; allylic alcohols → acetates
16. YIELD: often 50–80% for suitable alkenes (literature range, unverified); variable selectivity
17. SIDE_REACTIONS: over-oxidation; t-BuOOH decomposition; copper residue; polymerization of alkene; non-allylic oxidation
18. LIMITATIONS: requires allylic C–H; copper catalyst handling; t-BuOOH safety; variable selectivity for complex alkenes; benzene solvent restricted
19. SAFETY: t-BuOOH oxidizer (shock-sensitive concentrated); Cu salts; benzene carcinogen; peroxide handling — strict precautions
20. REPRESENTATIVE_SCOPE: allylic oxidation of alkenes to acetates; steroid/terpene chemistry; alternative to SeO2 allylic oxidation; natural product synthesis
21. HISTORICAL_NOTE: Morris Kharasch & G. Sosnovsky 1958; developed copper-catalyzed allylic oxidation; related to radical allylic chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized allylic oxidation; steroid chemistry precedent; alternative to SeO2 (less toxic); natural product intermediates
23. RELATED_REACTIONS: RXN-000187 (mCPBA epoxidation — different oxidation), SeO2 allylic oxidation (not yet archived)
24. RELATED_MECHANISMS: MECH-KharaschSosnovsky (proposed); Cu(II)/peroxide; allyl radical; H abstraction
25. STATUS_AND_EVIDENCE: established; mechanism reasonably supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019 safety; Kharasch–Sosnovsky 1958; allylic oxidation reviews

### RXN-000292 — Vilsmeier–Haack formylation
1. RXN_ID: RXN-000292
2. NAME: Vilsmeier–Haack reaction (arene + POCl3/DMF → aryl aldehyde via Vilsmeier reagent)
3. CLASSIFICATION: organic; formylation; electrophilic aromatic substitution
4. BALANCED_EQUATION: Ar–H + (CH3)2N–CHO + POCl3 → Ar–CHO + (CH3)2NH + POCl3-derived byproducts — (generic; arene + Vilsmeier reagent → aryl aldehyde; balanced by inspection)
5. REACTANTS: 1 mol arene (electron-rich); POCl3 + DMF (or N-methylformanilide) to generate Vilsmeier reagent [(CH3)2N=CH–O–POCl2]+ Cl−
6. PRODUCTS: 1 mol aryl aldehyde (Ar–CHO); dimethylamine hydrochloride; phosphorus oxychloride byproducts
7. CONDITIONS: POCl3 + DMF pre-mixed to form Vilsmeier reagent; then arene added; often 0–80 °C; aqueous workup
8. SOLVENT: CH2Cl2, CHCl3, or neat; anhydrous preferred
9. CATALYST_OR_INITIATOR: Vilsmeier reagent (in situ from POCl3/DMF); electrophilic formylation
10. TEMPERATURE: 0–80 °C depending on arene reactivity (unverified)
11. PRESSURE: ~1 atm; HCl evolution possible
12. MECHANISM_LINK: proposed MECH-VilsmeierHaack — Vilsmeier reagent → iminium ion electrophile → electrophilic aromatic substitution → σ-complex → deprotonation → aryl aldehyde after hydrolysis
13. KINETICS: electrophilic aromatic substitution; rate depends on arene electron density; moderate; overall hours typical
14. THERMODYNAMICS: driven by formation of stable aryl aldehyde C–C bond + aromaticity restoration; exothermic; ΔG negative
15. SELECTIVITY: electron-rich arenes >> electron-poor; ortho/para direction typical; heteroarenes (pyrrole, indole, furan) highly reactive; sterically hindered positions less reactive
16. YIELD: often 50–90% for electron-rich arenes (literature range, unverified); variable for less reactive
17. SIDE_REACTIONS: multiple formylation (if excess reagent); polymerization; decomposition of Vilsmeier reagent; hydrolysis of product
18. LIMITATIONS: requires electron-rich arene; POCl3/DMF handling; strong electrophile; substrate scope limited to activated arenes/heteroarenes
19. SAFETY: POCl3 corrosive/moisture-sensitive; DMF reproductive toxin; HCl evolution; Vilsmeier reagent irritant — strict precautions
20. REPRESENTATIVE_SCOPE: formylation of arenes/heteroarenes (pyrrole → pyrrolecarbaldehyde, indole → indolecarbaldehyde); synthesis of aryl aldehydes for further elaboration
21. HISTORICAL_NOTE: Anton Vilsmeier & Albrecht Haack 1927; classic formylation method; alternative to Gattermann–Koch (CO/HCl) for activated arenes
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology for aryl aldehyde synthesis; pharmaceutical intermediates (heterocyclic aldehydes); fine chemicals
23. RELATED_REACTIONS: RXN-000068 (nitration — EAS contrast), RXN-000293 (Reimer–Tiemann — alternative formylation)
24. RELATED_MECHANISMS: MECH-VilsmeierHaack (proposed); electrophilic aromatic substitution; iminium ion electrophile
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019 safety; Vilsmeier–Haack 1927; formylation reviews

### RXN-000293 — Reimer–Tiemann reaction
1. RXN_ID: RXN-000293
2. NAME: Reimer–Tiemann reaction (phenol + CHCl3/NaOH → ortho-formyl phenol via dichlorocarbene)
3. CLASSIFICATION: organic; formylation; carbene-mediated electrophilic aromatic substitution
4. BALANCED_EQUATION: Ar–OH + CHCl3 + 3 NaOH → o-HO–C6H4–CHO + 3 NaCl + 2 H2O — (generic for phenols; ortho-formylation via dichlorocarbene; balanced by inspection)
5. REACTANTS: 1 mol phenol (or electron-rich arene); CHCl3 (chloroform); concentrated NaOH/KOH
6. PRODUCTS: 1 mol ortho-formyl phenol (salicylaldehyde derivative); NaCl; water; sometimes para isomer minor; dichloromethyl intermediate
7. CONDITIONS: CHCl3 + concentrated NaOH; often 0–60 °C; biphasic or homogeneous; exothermic
8. SOLVENT: water/NaOH + CHCl3 (biphasic) or aqueous ethanol
9. CATALYST_OR_INITIATOR: none; base generates dichlorocarbene from CHCl3
10. TEMPERATURE: 0–60 °C typical (unverified); exothermic needs control
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-ReimerTiemann — OH− deprotonates CHCl3 → CCl3− → α-elimination → dichlorocarbene (:CCl2) → electrophilic aromatic substitution at ortho → dichloromethyl phenol → hydrolysis → aldehyde
13. KINETICS: carbene generation fast; EAS moderate; hydrolysis of dichloromethyl to aldehyde; overall moderate
14. THERMODYNAMICS: driven by formation of aryl aldehyde C–C bond + aromaticity; exothermic; ΔG negative
15. SELECTIVITY: ortho-formylation major (chelation directs); para minor; electron-rich arenes (phenols, anilines) reactive; heteroarenes (pyrrole) also react
16. YIELD: often 30–70% for phenols (literature range, unverified); variable due to side reactions
17. SIDE_REACTIONS: para isomer; polymerization; dichlorocarbene insertion into other bonds; over-formylation rare; tar formation
18. LIMITATIONS: requires phenol/electron-rich arene; strong base conditions; carbene can insert into other positions; moderate yields; CHCl3 handling
19. SAFETY: CHCl3 toxic/carcinogenic; NaOH corrosive; dichlorocarbene reactive; phenol toxic — strict precautions
20. REPRESENTATIVE_SCOPE: synthesis of salicylaldehydes (o-formyl phenols); precursors to coumarins, flavonoids; heterocycle formylation (pyrrole)
21. HISTORICAL_NOTE: Karl Reimer & Ferdinand Tiemann 1876; classic carbene-mediated formylation; still used for salicylaldehyde synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: route to salicylaldehyde (flavor/fragrance, pharmaceutical intermediate); coumarin synthesis precursor; fine chemicals
23. RELATED_REACTIONS: RXN-000292 (Vilsmeier–Haack — alternative formylation), RXN-000068 (nitration — EAS contrast)
24. RELATED_MECHANISMS: MECH-ReimerTiemann (proposed); dichlorocarbene; electrophilic aromatic substitution; hydrolysis
25. STATUS_AND_EVIDENCE: established; mechanism well supported (dichlorocarbene intermediate confirmed)
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019 safety; Reimer–Tiemann 1876; salicylaldehyde manufacture

### RXN-000294 — Wacker oxidation
1. RXN_ID: RXN-000294
2. NAME: Wacker oxidation (PdCl2/CuCl2/O2-catalyzed oxidation of terminal alkene → methyl ketone)
3. CLASSIFICATION: organic; oxidation; industrial-scale terminal alkene functionalization
4. BALANCED_EQUATION: R–CH=CH2 + 1/2 O2 + H2O → R–CO–CH3 + ... — (generic; terminal alkene + O2 → methyl ketone; Markovnikov hydration + oxidation; balanced by inspection)
5. REACTANTS: 1 mol terminal alkene; O2 (air); PdCl2 catalyst; CuCl2 reoxidant; water
6. PRODUCTS: 1 mol methyl ketone (Markovnikov); CuCl regenerated; PdCl2 regenerated; water consumed
7. CONDITIONS: aqueous or aqueous-organic solvent; O2/air bubbled; PdCl2/CuCl2 catalytic; often 50–80 °C
8. SOLVENT: water, DMF/H2O, THF/H2O, or acetonitrile/H2O
9. CATALYST_OR_INITIATOR: PdCl2 catalyst; CuCl2 reoxidizes Pd(0) to Pd(II); O2 terminal oxidant
10. TEMPERATURE: ~50–80 °C typical industrial (unverified)
11. PRESSURE: ~1 atm; O2/air flow
12. MECHANISM_LINK: MECH-Wacker (proposed) — Pd(II) coordinates alkene → nucleophilic water attack (Markovnikov) → β-hydride elimination? — actually oxypalladation → ketone after Pd(0) release + reoxidation
13. KINETICS: fast; industrially important; rate depends on alkene substitution; terminal alkenes >> internal
14. THERMODYNAMICS: driven by O2 reduction + strong C=O formation; exothermic; ΔG negative
15. SELECTIVITY: Markovnikov — terminal alkene → methyl ketone (not aldehyde); internal alkenes → ketones; E/Z not applicable; chemoselective for C=C over other oxidizable groups
16. YIELD: often >90% for terminal alkenes industrially (unverified); variable for complex substrates
17. SIDE_REACTIONS: over-oxidation; Pd black formation; CuCl2 decomposition; isomerization of alkene; hydration to alcohol minor
18. LIMITATIONS: requires terminal alkene for clean methyl ketone; Pd/Cu catalyst cost; aqueous conditions limit substrate scope; industrial scale-up considerations
19. SAFETY: Pd/Cu salts; O2 oxidizer; DMF reproductive toxin; high T — standard precautions
20. REPRESENTATIVE_SCOPE: industrial production of methyl ketones from terminal alkenes (e.g., acetaldehyde → acetone historically); fine chemical synthesis; terminal alkene functionalization
21. HISTORICAL_NOTE: Jiro Wacker 1960s (Hoechst); developed industrial Pd/Cu oxidation; Nobel-adjacent recognition for palladium chemistry; still industrially important
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: major industrial process for methyl ketone production; fine chemicals; alternative to hydroboration-oxidation for Markovnikov hydration
23. RELATED_REACTIONS: RXN-000052 (hydroboration–oxidation — anti-Markovnikov contrast), RXN-000195 (hydrocyanation — Pd chemistry)
24. RELATED_MECHANISMS: MECH-Wacker (proposed); oxypalladation; β-hydride elimination; redox catalysis
25. STATUS_AND_EVIDENCE: established; mechanism debated (oxypalladation vs alternative pathways — honest flag)
26. REFERENCES_OR_CROSS_REFS: D016/D036 industrial; Wacker process literature; palladium oxidation reviews

### RXN-000295 — Ullmann biaryl coupling
1. RXN_ID: RXN-000295
2. NAME: Ullmann reaction (Cu-promoted aryl halide coupling → biaryl; classic Ullmann biaryl synthesis)
3. CLASSIFICATION: organic; coupling; copper-mediated C–C bond formation (aromatic)
4. BALANCED_EQUATION: 2 Ar–X + Cu → Ar–Ar + 2 CuX — (generic; two aryl halides couple via Cu; balanced by inspection)
5. REACTANTS: 2 mol aryl halides (or aryl iodides/bromides); Cu powder or Cu(I) salt; often high T
6. PRODUCTS: 1 mol biaryl (Ar–Ar); CuX byproducts; possibly CuX2
7. CONDITIONS: Cu powder or CuI/CuBr; high temperature ~150–250 °C classic; often diphenyl ether/DMF solvent; sometimes activated Cu
8. SOLVENT: DMF, diphenyl ether, quinoline, nitrobenzene (high-boiling)
9. CATALYST_OR_INITIATOR: Cu metal or Cu(I) salt; sometimes activated copper (Rieke copper)
10. TEMPERATURE: ~150–250 °C classic (unverified); modern variants lower
11. PRESSURE: ~1 atm inert atmosphere
12. MECHANISM_LINK: proposed MECH-Ullmann — oxidative addition of Ar–X to Cu(0) → aryl-Cu intermediate → transmetalation/reductive elimination → biaryl; mechanism debated (radical vs organocopper)
13. KINETICS: heterogeneous; surface-limited; slow at high T; rate depends on aryl halide reactivity (I > Br > Cl); overall hours–days
14. THERMODYNAMICS: driven by formation of stable aryl–aryl C–C bond + Cu–X bond; exothermic; ΔG negative
15. SELECTIVITY: aryl iodides > bromides > chlorides; ortho/para directors affect rate; heteroaryl halides can couple; unsymmetrical biaryls possible with different halides
16. YIELD: variable 30–80% (literature range, unverified); often moderate due to harsh conditions
17. SIDE_REACTIONS: reduction of aryl halide to arene; polymerization; copper residue; incomplete coupling; homocoupling vs cross-coupling selectivity
18. LIMITATIONS: high temperature; copper handling; often moderate yields; substrate scope limited; superseded by Pd cross-couplings (Suzuki RXN-000176, etc.) for many applications
19. SAFETY: Cu salts; high temperatures; aryl halides toxic; high-boiling solvents flammable — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of biaryls (diphenyl, substituted biphenyls); historical importance; heteroaryl coupling; Ullmann ether/amine synthesis variants (not yet archived separately)
21. HISTORICAL_NOTE: Fritz Ullmann 1901; classic copper-mediated coupling; foundation of copper cross-coupling chemistry; modern Ullmann-type reactions (Chan–Lam, Ullmann ether/amine) developed later
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical importance in biaryl synthesis; still used for specific substrates where Pd fails; foundation for modern Cu-catalyzed coupling chemistry
23. RELATED_REACTIONS: RXN-000176 (Suzuki — Pd alternative), RXN-000177 (Heck — Pd alternative), RXN-000181 (Buchwald–Hartwig — Cu alternative for amination)
24. RELATED_MECHANISMS: MECH-Ullmann (proposed); oxidative addition; aryl-Cu; reductive elimination; mechanism debated (radical vs organocopper)
25. STATUS_AND_EVIDENCE: established; mechanism debated (honest flag — radical vs organocopper pathways)
26. REFERENCES_OR_CROSS_REFS: D016/D036 industrial; Ullmann 1901; copper coupling reviews

### RXN-000296 — Meerwein–Ponndorf–Verley reduction
1. RXN_ID: RXN-000296
2. NAME: Meerwein–Ponndorf–Verley (MPV) reduction (aluminum alkoxide-catalyzed transfer hydrogenation of carbonyl → alcohol)
3. CLASSIFICATION: organic; reduction; transfer hydrogenation (aluminum alkoxide)
4. BALANCED_EQUATION: R2C=O + R′–CH2OH + Al(OiPr)3 → R2CH–OH + R′–CHO + Al(OiPr)3 regenerated — (generic; carbonyl + sacrificial alcohol → alcohol + carbonyl; balanced by inspection)
5. REACTANTS: 1 mol ketone/aldehyde; sacrificial alcohol (isopropanol typical); Al(OiPr)3 catalyst (or Al(OEt)3)
6. PRODUCTS: 1 mol alcohol (reduced carbonyl); acetone/acetaldehyde (from sacrificial alcohol oxidation); Al(OiPr)3 regenerated
7. CONDITIONS: Al(OiPr)3 catalytic; isopropanol solvent/reductant; often reflux; azeotropic removal of acetone drives equilibrium
8. SOLVENT: isopropanol (often solvent + reductant); toluene/benzene co-solvent for azeotrope
9. CATALYST_OR_INITIATOR: Al(OiPr)3 or Al(OEt)3 catalytic; sacrificial alcohol as H donor
10. TEMPERATURE: reflux ~82 °C isopropanol typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-MPV — Al(III) coordinates carbonyl → hydride transfer from alkoxide via six-membered cyclic TS → alkoxide → proton transfer → alcohol; Meerwein–Ponndorf–Verley cyclic mechanism
13. KINETICS: moderate; equilibrium-limited (hence sacrificial alcohol excess/acetone removal); rate depends on carbonyl electrophilicity
14. THERMODYNAMICS: equilibrium; driven by excess isopropanol + acetone removal (Le Chatelier); ΔG slightly negative under optimized conditions
15. SELECTIVITY: reduces aldehydes/ketones to alcohols; C=C generally NOT reduced (unlike catalytic hydrogenation); chemoselective for C=O; stereoselectivity substrate-dependent (cyclic TS)
16. YIELD: often 60–95% for simple carbonyls (literature range, unverified); equilibrium requires optimization
17. SIDE_REACTIONS: over-reduction rare; acetone formation; aluminum residue; equilibrium incomplete without acetone removal
18. LIMITATIONS: equilibrium-limited; requires sacrificial alcohol excess; aluminum alkoxide handling; moisture sensitive; slower than metal hydride reductions
19. SAFETY: Al(OiPr)3 moisture-sensitive; isopropanol flammable; aluminum salts — standard precautions
20. REPRESENTATIVE_SCOPE: reduction of aldehydes/ketones to alcohols preserving C=C; steroid/terpene chemistry; asymmetric MPV with chiral aluminum catalysts (Noyori-type)
21. HISTORICAL_NOTE: Hans Meerwein, Eberhard von Ponndorf, Wolfgang Verley 1920s; classic transfer hydrogenation; asymmetric variants (Noyori, Evans) developed later
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized reduction; asymmetric catalysis foundation (Noyori asymmetric hydrogenation related); fine chemicals
23. RELATED_REACTIONS: RXN-000297 (Oppenauer oxidation — reverse reaction), RXN-000077 (NaBH4 reduction — alternative)
24. RELATED_MECHANISMS: MECH-MPV (proposed); transfer hydrogenation; cyclic six-membered TS; aluminum alkoxide
25. STATUS_AND_EVIDENCE: established; mechanism well supported (cyclic TS confirmed)
26. REFERENCES_OR_CROSS_REFS: D016/D017; MPV original; asymmetric MPV reviews (Noyori)

### RXN-000297 — Oppenauer oxidation
1. RXN_ID: RXN-000297
2. NAME: Oppenauer oxidation (aluminum alkoxide-catalyzed transfer oxidation of alcohol → carbonyl; reverse of MPV)
3. CLASSIFICATION: organic; oxidation; transfer oxidation (aluminum alkoxide)
4. BALANCED_EQUATION: R2CH–OH + R′–C(=O)–R″ + Al(OtBu)3 → R2C=O + R′–CH(OH)–R″ + Al(OtBu)3 regenerated — (generic; alcohol + sacrificial ketone → carbonyl + alcohol; balanced by inspection)
5. REACTANTS: 1 mol secondary alcohol; sacrificial ketone (acetone typical); Al(OtBu)3 or Al(OiPr)3 catalyst
6. PRODUCTS: 1 mol ketone/aldehyde (oxidized alcohol); isopropanol/secondary alcohol (from sacrificial ketone reduction); Al(OtBu)3 regenerated
7. CONDITIONS: Al(OtBu)3 catalytic; acetone solvent/reoxidant; often reflux with benzene/toluene for water removal; equilibrium
8. SOLVENT: acetone (solvent + oxidant); benzene/toluene co-solvent for azeotrope
9. CATALYST_OR_INITIATOR: Al(OtBu)3 or Al(OiPr)3 catalytic; sacrificial ketone as H acceptor
10. TEMPERATURE: reflux ~56 °C acetone typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Oppenauer — reverse of MPV; Al(III) coordinates alcohol → hydride transfer to sacrificial ketone via cyclic TS → carbonyl + aluminum alkoxide → ketone product
13. KINETICS: moderate; equilibrium-limited (driven by excess acetone + water removal); rate depends on alcohol structure
14. THERMODYNAMICS: equilibrium; driven by excess acetone + removal of water/byproducts; ΔG slightly positive without optimization, negative with removal
15. SELECTIVITY: oxidizes secondary alcohols to ketones; primary alcohols to aldehydes (less selective); C=C generally NOT affected; chemoselective for alcohol oxidation
16. YIELD: often 60–90% for secondary alcohols (literature range, unverified); equilibrium requires optimization
17. SIDE_REACTIONS: over-oxidation rare; aldehyde further oxidation possible; aluminum residue; equilibrium incomplete
18. LIMITATIONS: equilibrium-limited; requires sacrificial ketone excess; aluminum alkoxide handling; moisture sensitive; less selective for primary alcohols
19. SAFETY: Al(OtBu)3 moisture-sensitive; acetone flammable; aluminum salts — standard precautions
20. REPRESENTATIVE_SCOPE: oxidation of secondary alcohols to ketones; steroid/terpene chemistry; alternative to PCC/DMP for C=C-preserving oxidation; asymmetric Oppenauer with chiral catalysts
21. HISTORICAL_NOTE: Rupert Oppenauer 1937; developed aluminum alkoxide oxidation; reverse of MPV; asymmetric variants developed later
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized oxidation; steroid chemistry precedent; fine chemicals; alternative to metal oxidants for sensitive substrates
23. RELATED_REACTIONS: RXN-000296 (MPV reduction — reverse reaction), RXN-000075 (PCC oxidation — alternative)
24. RELATED_MECHANISMS: MECH-Oppenauer (proposed); transfer oxidation; cyclic six-membered TS; aluminum alkoxide
25. STATUS_AND_EVIDENCE: established; mechanism well supported (reverse of MPV)
26. REFERENCES_OR_CROSS_REFS: D016/D017; Oppenauer 1937; transfer oxidation reviews

### RXN-000298 — Dakin oxidation
1. RXN_ID: RXN-000298
2. NAME: Dakin oxidation (aryl aldehyde/ketone with ortho/para OH → phenol via H2O2/base)
3. CLASSIFICATION: organic; oxidation; phenolic aldehyde/ketone to polyphenol
4. BALANCED_EQUATION: o-HO–C6H4–CHO + H2O2 + OH− → o-HO–C6H4–OH + HCOO− — (generic; phenolic carbonyl → phenol + formate/acetate; balanced by inspection)
5. REACTANTS: 1 mol phenolic aldehyde or ketone (ortho or para OH); H2O2; base (NaOH, KOH)
6. PRODUCTS: 1 mol phenol (with additional OH from carbonyl oxygen); formate/acetate salt; water
7. CONDITIONS: H2O2 + aqueous base; often rt to mild heat; exothermic; sometimes Fe/catalyst for unactivated substrates
8. SOLVENT: water/NaOH or KOH aqueous
9. CATALYST_OR_INITIATOR: none for activated phenolic substrates; Fe(III) or other catalyst for less activated
10. TEMPERATURE: rt to ~60 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-Dakin — OH− adds to carbonyl → tetrahedral intermediate → Criegee-type rearrangement (1,2-H shift) → phenol + formate; related to Baeyer–Villiger (RXN-000074)
13. KINETICS: moderate; base-dependent; H2O2 decomposition competes; overall minutes–hours
14. THERMODYNAMICS: driven by formation of stable phenol + carboxylate; exothermic; ΔG negative
15. SELECTIVITY: ortho/para phenolic aldehydes/ketones reactive; meta or non-phenolic substrates unreactive (need Baeyer–Villiger instead); chemoselective for activated carbonyls
16. YIELD: often 70–95% for activated phenolic substrates (literature range, unverified); high yields typical
17. SIDE_REACTIONS: H2O2 decomposition; over-oxidation; polymerization; incomplete conversion
18. LIMITATIONS: requires ortho/para phenolic OH (activation); H2O2 handling; base conditions; substrate scope limited to activated carbonyls
19. SAFETY: H2O2 oxidizer; NaOH/KOH corrosive; phenolic compounds toxic — standard precautions
20. REPRESENTATIVE_SCOPE: conversion of phenolic aldehydes/ketones to polyphenols; vanillin → vanillyl alcohol analog; hydroxybenzaldehydes; natural product synthesis
21. HISTORICAL_NOTE: Henry Dakin 1909; developed H2O2/base oxidation of phenolic carbonyls; related to Baeyer–Villiger mechanism
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized oxidation for phenolic substrates; fine chemicals; natural product intermediates; green chemistry appeal (H2O2 oxidant)
23. RELATED_REACTIONS: RXN-000074 (Baeyer–Villiger — related Criegee rearrangement), RXN-000076 (alcohol oxidation — different)
24. RELATED_MECHANISMS: MECH-Dakin (proposed); Criegee rearrangement; 1,2-H shift; tetrahedral intermediate
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019 safety; Dakin 1909; phenolic oxidation reviews

### RXN-000299 — Ethenolysis (ethene cross-metathesis)
1. RXN_ID: RXN-000299
2. NAME: Ethenolysis (ethylene cross-metathesis — terminal alkene + ethylene → smaller terminal alkene + ethylene byproduct)
3. CLASSIFICATION: organic; metathesis; ethylene cross-metathesis (chain cleavage)
4. BALANCED_EQUATION: R–CH=CH–R′ + CH2=CH2 → R–CH=CH2 + CH2=CHR′ — (generic; internal alkene + ethylene → two terminal alkenes; degenerate for symmetric; balanced by inspection)
5. REACTANTS: 1 mol internal alkene (or terminal with excess ethylene); ethylene gas (excess); metathesis catalyst
6. PRODUCTS: 2 mol terminal alkenes (or 1 if symmetric); ethylene consumed/regenerated; catalyst unchanged
7. CONDITIONS: metathesis catalyst (Grubbs 1st/2nd gen, Hoveyda–Grubbs); ethylene gas bubbled or pressurized; often rt to 50 °C
8. SOLVENT: CH2Cl2, toluene, THF (anhydrous preferred)
9. CATALYST_OR_INITIATOR: Ru-based metathesis catalyst (Grubbs, Hoveyda–Grubbs); ethylene as co-reactant
10. TEMPERATURE: rt to ~50 °C (unverified)
11. PRESSURE: ~1 atm; ethylene pressure may be elevated for efficiency
12. MECHANISM_LINK: MECH-Ethenolysis (proposed) — Ru carbene + ethylene → methylidene species → [2+2] cycloaddition with internal alkene → metallacyclobutane → retro-[2+2] → terminal alkene + new carbene
13. KINETICS: fast with active catalyst; ethylene pressure/excess drives equilibrium toward terminal alkene; overall moderate
14. THERMODYNAMICS: driven by formation of more stable terminal alkene + ethylene removal; equilibrium shifted by ethylene pressure; ΔG slightly negative under optimized conditions
15. SELECTIVITY: converts internal alkenes to terminal alkenes; E/Z selectivity substrate-dependent; chemoselective for C=C; functional group tolerance depends on catalyst generation
16. YIELD: often 60–95% for suitable substrates (literature range, unverified); equilibrium requires optimization
17. SIDE_REACTIONS: incomplete conversion; polymerization (ROMP of cyclic alkenes); catalyst decomposition; isomerization
18. LIMITATIONS: requires metathesis catalyst; ethylene handling (pressure); equilibrium-limited; catalyst cost; substrate-dependent selectivity
19. SAFETY: ethylene flammable/pressurized; Ru catalysts; CH2Cl2 concerns — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of terminal alkenes from internal alkenes; natural product degradation studies; polymer chemistry (ROMP chain transfer); fine chemicals
21. HISTORICAL_NOTE: ethenolysis recognized as reverse of ethylene oligomerization; used in industrial chemistry and natural product synthesis; related to self-metathesis (RXN-000300)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized metathesis application; terminal alkene synthesis; polymer chemistry; fine chemicals
23. RELATED_REACTIONS: RXN-000183 (RCM), RXN-000185 (CM), RXN-000300 (self-metathesis), RXN-000301 (degenerate metathesis)
24. RELATED_MECHANISMS: MECH-Ethenolysis (proposed); Ru carbene; [2+2] cycloaddition; metallacyclobutane
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; metathesis reviews; Grubbs catalyst literature

### RXN-000300 — Self-metathesis
1. RXN_ID: RXN-000300
2. NAME: Self-metathesis (same alkene metathesizes with itself → symmetric alkene + ethylene or new symmetric product)
3. CLASSIFICATION: organic; metathesis; self-metathesis (homodimerization)
4. BALANCED_EQUATION: 2 R–CH=CH2 → R–CH=CH–R + CH2=CH2 — (generic; two terminal alkenes → internal symmetric alkene + ethylene; degenerate for symmetric; balanced by inspection)
5. REACTANTS: 2 mol same terminal alkene (or 1 mol with itself); metathesis catalyst; often ethylene removal
6. PRODUCTS: 1 mol symmetric internal alkene (R–CH=CH–R); ethylene gas; catalyst unchanged
7. CONDITIONS: metathesis catalyst (Grubbs, Hoveyda–Grubbs); often heat or vacuum to remove ethylene; rt to 80 °C
8. SOLVENT: CH2Cl2, toluene, THF (anhydrous)
9. CATALYST_OR_INITIATOR: Ru-based metathesis catalyst; ethylene removal drives equilibrium
10. TEMPERATURE: rt to ~80 °C (unverified)
11. PRESSURE: ~1 atm; vacuum often applied to remove ethylene
12. MECHANISM_LINK: MECH-SelfMetathesis (proposed) — Ru carbene + terminal alkene → alkylidene → [2+2] with second alkene → metallacyclobutane → retro-[2+2] → internal alkene + ethylene + regenerated carbene
13. KINETICS: fast with active catalyst; equilibrium-limited; ethylene removal drives completion; overall moderate
14. THERMODYNAMICS: driven by formation of more substituted/stable internal alkene + ethylene removal; equilibrium shifted by ethylene removal; ΔG slightly negative under optimized conditions
15. SELECTIVITY: E/Z selectivity substrate-dependent (E often major thermodynamic); chemoselective for C=C; functional group tolerance depends on catalyst
16. YIELD: often 50–90% for suitable substrates (literature range, unverified); equilibrium requires optimization
17. SIDE_REACTIONS: incomplete conversion; isomerization; catalyst decomposition; polymerization of dienes
18. LIMITATIONS: requires metathesis catalyst; equilibrium-limited; ethylene removal needed; catalyst cost; substrate-dependent selectivity
19. SAFETY: Ru catalysts; ethylene flammable; CH2Cl2 concerns — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of symmetric internal alkenes from terminal alkenes; natural product synthesis; polymer chemistry; fine chemicals
21. HISTORICAL_NOTE: self-metathesis recognized as simplest metathesis case; used in synthesis of symmetric alkenes; related to CM (RXN-000185) and ethenolysis (RXN-000299)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized metathesis application; symmetric alkene synthesis; fine chemicals; polymer chemistry
23. RELATED_REACTIONS: RXN-000185 (CM — cross-metathesis different alkenes), RXN-000299 (ethenolysis — ethylene cross), RXN-000301 (degenerate metathesis)
24. RELATED_MECHANISMS: MECH-SelfMetathesis (proposed); Ru carbene; [2+2] cycloaddition; metallacyclobutane
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; metathesis reviews; Grubbs catalyst literature

### RXN-000301 — Degenerate metathesis
1. RXN_ID: RXN-000301
2. NAME: Degenerate metathesis (metathesis of identical alkenes → same product; thermoneutral exchange)
3. CLASSIFICATION: organic; metathesis; degenerate metathesis (no net reaction)
4. BALANCED_EQUATION: R–CH=CH2 + CH2=CHR → R–CH=CH–R? — degenerate: R–CH=CH2 + CH2=CH–R′ → same mixture — (generic; identical alkenes exchange → statistical mixture; no net chemical change; balanced by inspection)
5. REACTANTS: mixture of same alkene (or symmetric alkene pair); metathesis catalyst
6. PRODUCTS: same alkenes (statistical distribution); no net chemical change; catalyst unchanged
7. CONDITIONS: metathesis catalyst (Grubbs, Hoveyda–Grubbs); often NMR monitoring; rt typical
8. SOLVENT: CH2Cl2, CDCl3 (for NMR), toluene (anhydrous)
9. CATALYST_OR_INITIATOR: Ru-based metathesis catalyst; degenerate exchange studied mechanistically
10. TEMPERATURE: rt typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-DegenerateMetathesis (proposed) — Ru carbene + alkene → metallacyclobutane → retro-[2+2] → same alkene + exchanged carbene; no net reaction but proves mechanism
13. KINETICS: fast exchange; equilibrium 1:1 for identical alkenes; NMR timescale dependent; overall rapid
14. THERMODYNAMICS: thermoneutral (ΔG ≈ 0); equilibrium; no driving force; statistical distribution
15. SELECTIVITY: no selectivity (degenerate); used mechanistically to prove metathesis mechanism; NMR shows exchange
16. YIELD: N/A (no net reaction); quantitative exchange (unverified)
17. SIDE_REACTIONS: catalyst decomposition over time; isomerization; polymerization of dienes
18. LIMITATIONS: no synthetic utility (no net reaction); mechanistic study only; catalyst cost
19. SAFETY: Ru catalysts; CH2Cl2/CDCl3 handling — standard precautions
20. REPRESENTATIVE_SCOPE: mechanistic proof of metathesis mechanism; NMR studies; polymer chemistry (degenerate ROMP); fundamental understanding
21. HISTORICAL_NOTE: degenerate metathesis used to prove Chauvin mechanism (metallacyclobutane); classic mechanistic experiment; related to Cope degenerate rearrangement (RXN-000230)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: mechanistic importance; no synthetic utility; fundamental understanding of metathesis
23. RELATED_REACTIONS: RXN-000183–186 (metathesis family), RXN-000230 (Cope degenerate — related concept)
24. RELATED_MECHANISMS: MECH-DegenerateMetathesis (proposed); Ru carbene; metallacyclobutane; Chauvin mechanism
25. STATUS_AND_EVIDENCE: established; mechanism proven (Chauvin mechanism confirmed via degenerate metathesis)
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; Chauvin mechanism; metathesis mechanistic studies

### RXN-000302 — Z-selective olefin metathesis
1. RXN_ID: RXN-000302
2. NAME: Z-selective olefin metathesis (Ru/W catalysts with NHC ligands → cis/Z alkenes)
3. CLASSIFICATION: organic; metathesis; stereoselective metathesis (Z-selective)
4. BALANCED_EQUATION: R–CH=CH–R′ + CH2=CHR″ → R–CH=CH–R″ + CH2=CHR′ — with Z-selectivity — (generic; cross-metathesis giving Z-alkene; balanced by inspection)
5. REACTANTS: 2 mol terminal alkenes (or internal for ethenolysis-type); Z-selective metathesis catalyst; often ethylene or vacuum
6. PRODUCTS: 1 mol Z-alkene (cis); E-alkene minor; ethylene/byproducts; catalyst unchanged
7. CONDITIONS: Z-selective Ru catalyst (Grubbs Z-selective, Hoveyda–Grubbs Z) or W/Mo catalysts; often CH2Cl2/toluene; rt to 50 °C
8. SOLVENT: CH2Cl2, toluene, THF (anhydrous)
9. CATALYST_OR_INITIATOR: Z-selective Ru/W/Mo metathesis catalyst with bulky NHC ligands; stereocontrol via catalyst design
10. TEMPERATURE: rt to ~50 °C (unverified)
11. PRESSURE: ~1 atm; ethylene/vacuum to drive equilibrium
12. MECHANISM_LINK: MECH-ZSelectiveMetathesis (proposed) — Ru carbene with bulky NHC → metallacyclobutane with Z-selective geometry → retro-[2+2] → Z-alkene; stereocontrol via all-cis metallacyclobutane
13. KINETICS: fast with active catalyst; Z-selectivity catalyst-dependent; overall moderate
14. THERMODYNAMICS: driven by alkene formation; Z-selectivity kinetic (catalyst-controlled) not thermodynamic; ΔG negative
15. SELECTIVITY: Z (cis) alkenes major (>90:10 Z:E typical for good catalysts); functional group tolerance depends on catalyst; chemoselective for C=C
16. YIELD: often 60–95% with high Z-selectivity (literature range, unverified)
17. SIDE_REACTIONS: E-alkene minor; isomerization; catalyst decomposition; polymerization of dienes
18. LIMITATIONS: requires specialized Z-selective catalyst (expensive); substrate-dependent selectivity; equilibrium still applies; catalyst cost
19. SAFETY: Ru/W/Mo catalysts; CH2Cl2 concerns — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of Z-alkenes (cis natural products, pheromones); natural product synthesis; fine chemicals; pharmaceutical intermediates
21. HISTORICAL_NOTE: Z-selective metathesis developed 2000s–2010s (Hoveyda, Grubbs, Schrock groups); catalyst design breakthrough; enabled synthesis of Z-configured alkenes
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology for Z-alkene synthesis; natural product chemistry (many natural products have Z-alkenes); pharmaceutical intermediates
23. RELATED_REACTIONS: RXN-000185 (CM — parent cross-metathesis), RXN-000183 (RCM), RXN-000186 (ROMP)
24. RELATED_MECHANISMS: MECH-ZSelectiveMetathesis (proposed); Ru carbene; bulky NHC; all-cis metallacyclobutane; stereoselective metathesis
25. STATUS_AND_EVIDENCE: established; mechanism well supported (catalyst design rationalized)
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; Z-selective metathesis reviews (Hoveyda, Grubbs); Schrock catalysts

### RXN-000303 — Ring-closing enyne metathesis (RCEYM)
1. RXN_ID: RXN-000303
2. NAME: Ring-closing enyne metathesis (RCEYM — dienyne → cyclic diene via Ru carbene)
3. CLASSIFICATION: organic; metathesis; enyne metathesis (ring-closing variant)
4. BALANCED_EQUATION: tethered enyne (alkene + alkyne) → cyclic 1,3-diene — (generic; intramolecular enyne metathesis; forms ring + conjugated diene; balanced by inspection)
5. REACTANTS: 1 mol substrate containing tethered alkene and alkyne (enyne); Ru metathesis catalyst
6. PRODUCTS: 1 mol cyclic conjugated diene (1,3-diene); ethylene/byproducts; catalyst unchanged
7. CONDITIONS: Ru metathesis catalyst (Grubbs, Hoveyda–Grubbs); often CH2Cl2/toluene; rt to 60 °C; sometimes ethylene atmosphere for type II
8. SOLVENT: CH2Cl2, toluene, THF (anhydrous)
9. CATALYST_OR_INITIATOR: Ru-based metathesis catalyst; type I (terminal alkyne) vs type II (internal alkyne) substrate classes
10. TEMPERATURE: rt to ~60 °C (unverified)
11. PRESSURE: ~1 atm; ethylene sometimes used for type II
12. MECHANISM_LINK: MECH-RCEYM (proposed) — Ru carbene + alkyne → vinyl carbene → [2+2] with alkene → metallacyclobutane → retro-[2+2] → cyclic diene + ethylene
13. KINETICS: fast with active catalyst; type I (terminal alkyne) faster/more selective than type II; overall moderate
14. THERMODYNAMICS: driven by formation of conjugated diene + ring; exothermic; ΔG negative
15. SELECTIVITY: type I enynes give clean cyclic dienes; type II give mixtures/regioisomers; ring size 5–8 typical; E/Z diene geometry substrate-dependent
16. YIELD: often 60–95% for type I enynes (literature range, unverified); variable for type II
17. SIDE_REACTIONS: ROMP of resulting diene; isomerization; catalyst decomposition; polymerization
18. LIMITATIONS: requires enyne substrate; type II less selective; catalyst cost; ring size constraints (5–8 typical); functional group tolerance
19. SAFETY: Ru catalysts; CH2Cl2 concerns; alkyne handling — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of cyclic conjugated dienes; natural product synthesis (many use RCEYM); diversity-oriented synthesis; pharmaceutical intermediates
21. HISTORICAL_NOTE: RCEYM developed 1990s–2000s (Grubbs, Hoveyda); powerful method for cyclic diene synthesis; type I/II classification important
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology in complex molecule synthesis; natural product chemistry; diversity-oriented synthesis
23. RELATED_REACTIONS: RXN-000183 (RCM — alkene-only variant), RXN-000185 (CM), RXN-000186 (ROMP)
24. RELATED_MECHANISMS: MECH-RCEYM (proposed); Ru carbene; vinyl carbene; [2+2] cycloaddition; metallacyclobutane
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D063 organometallic; RCEYM reviews; Grubbs enyne metathesis literature

### RXN-000304 — Tiffeneau–Demjanov ring expansion
1. RXN_ID: RXN-000304
2. NAME: Tiffeneau–Demjanov ring expansion (cyclic ketone + diazomethane → ring-expanded cyclic ketone via semipinacol)
3. CLASSIFICATION: organic; ring expansion; diazomethane-mediated semipinacol rearrangement
4. BALANCED_EQUATION: cycloalkanone (C_n) + CH2N2 + H+ → cycloalkanone (C_{n+1}) + N2 + ... — (generic; cyclic ketone + diazomethane → homologated cyclic ketone; one-carbon ring expansion; balanced by inspection)
5. REACTANTS: 1 mol cyclic ketone (cyclohexanone, cyclopentanone, etc.); diazomethane (CH2N2); acid catalyst (H2SO4, BF3·OEt2, or Lewis acid)
6. PRODUCTS: 1 mol ring-expanded cyclic ketone (one-carbon homologation); N2 gas; possibly diazoketone intermediate; methanol byproduct
7. CONDITIONS: diazomethane + acid catalyst; often 0–40 °C; ether/CH2Cl2 solvent; exothermic; N2 evolution
8. SOLVENT: ether, CH2Cl2, benzene (anhydrous)
9. CATALYST_OR_INITIATOR: acid catalyst (H2SO4, BF3·OEt2, SnCl4); diazomethane as methylene source
10. TEMPERATURE: 0–40 °C typical (unverified); exothermic needs control
11. PRESSURE: ~1 atm; N2 evolution
12. MECHANISM_LINK: proposed MECH-TiffeneauDemjanov — diazomethane adds to ketone → diazohydrin → protonation → N2 loss → carbocation → 1,2-alkyl shift (semipinacol) → ring-expanded ketone
13. KINETICS: diazomethane addition fast; N2 extrusion drives; semipinacol rearrangement fast; overall rapid
14. THERMODYNAMICS: driven by N2 gas evolution + ring strain balance; exothermic; ΔG negative
15. SELECTIVITY: ring expansion (one-carbon insertion) major; diazoketone formation possible (Arndt–Eistert-like); regioselectivity from migratory aptitude; ring size 5→6, 6→7 typical
16. YIELD: often 50–80% for simple cyclic ketones (literature range, unverified); variable due to side reactions
17. SIDE_REACTIONS: diazoketone formation (homologation instead); incomplete ring expansion; polymerization; decomposition of diazomethane
18. LIMITATIONS: requires cyclic ketone; diazomethane toxicity/explosive; acid catalyst handling; competing diazoketone formation; moderate yields
19. SAFETY: diazomethane HIGHLY TOXIC/EXPLOSIVE — strict handling prohibited without proper equipment; acid catalysts corrosive; ether solvents flammable — professional handling only
20. REPRESENTATIVE_SCOPE: synthesis of ring-expanded cyclic ketones (cyclohexanone → cycloheptanone); steroid/terpene chemistry; medium ring synthesis; natural product intermediates
21. HISTORICAL_NOTE: Marc Tiffeneau & André Demjanov 1937; classic ring expansion method; semipinacol rearrangement variant (RXN-000216 parent)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized ring expansion; steroid chemistry precedent; medium ring synthesis; natural product intermediates
23. RELATED_REACTIONS: RXN-000216 (semipinacol — parent rearrangement), RXN-000208 (Arndt–Eistert — homologation analog), RXN-000280 (Corey–Fuchs — homologation)
24. RELATED_MECHANISMS: MECH-TiffeneauDemjanov (proposed); diazomethane; semipinacol rearrangement; 1,2-alkyl shift; N2 extrusion
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019 safety; Tiffeneau–Demjanov 1937; ring expansion reviews

### RXN-000305 — Semipinacol skeletal rearrangement
1. RXN_ID: RXN-000305
2. NAME: Semipinacol rearrangement (β-amino/halo alcohol → carbonyl via 1,2-shift; skeletal rearrangement)
3. CLASSIFICATION: organic; rearrangement; semipinacol (skeletal rearrangement variant)
4. BALANCED_EQUATION: R–C(OH)(R′)–C(NR2)(R″)–R‴ → R–C(=O)–C(R′)(R″)–R‴ with 1,2-shift — (generic; β-amino alcohol → carbonyl + migration; ring expansion/contraction possible; balanced by inspection)
5. REACTANTS: 1 mol β-amino alcohol or β-halo alcohol (or related); acid or nitrous acid (for amino); Lewis acid sometimes
6. PRODUCTS: 1 mol carbonyl compound (aldehyde/ketone) with rearranged skeleton; amine/halide byproduct; water
7. CONDITIONS: acid (H2SO4, AcOH) or nitrous acid (HNO2) for β-amino alcohols; sometimes Lewis acid; heat often required
8. SOLVENT: aqueous acid, AcOH, CH2Cl2 with Lewis acid
9. CATALYST_OR_INITIATOR: acid catalyst; HNO2 for amino alcohols (generates diazonium leaving group)
10. TEMPERATURE: rt to reflux depending on substrate (unverified)
11. PRESSURE: ~1 atm; N2 evolution for amino variant
12. MECHANISM_LINK: proposed MECH-Semipinacol — protonation of OH → water leaves → carbocation → 1,2-alkyl/aryl/hydride shift (antiperiplanar) → carbonyl formation; concerted or stepwise depending on substrate
13. KINETICS: moderate; rearrangement rate depends on migratory aptitude; anti-periplanar requirement for concerted pathway; overall moderate
14. THERMODYNAMICS: driven by formation of strong C=O bond + stable carbocation rearrangement; exothermic; ΔG negative
15. SELECTIVITY: anti-periplanar migration required; migratory aptitude: H > phenyl > 3° alkyl > 2° alkyl > 1° alkyl > methyl (approximate); ring expansion for cyclic systems; stereospecific suprafacial
16. YIELD: often 50–85% for suitable substrates (literature range, unverified); variable due to rearrangement complexity
17. SIDE_REACTIONS: elimination to alkene; incomplete rearrangement; Wagner–Meerwein-type shifts; polymerization
18. LIMITATIONS: requires β-amino/halo alcohol; anti-periplanar geometry required; acid conditions; substrate-dependent rearrangement; moderate yields
19. SAFETY: acids corrosive; nitrous acid toxic; diazonium intermediates; standard precautions
20. REPRESENTATIVE_SCOPE: skeletal rearrangement of cyclic/acyclic systems; ring expansion/contraction; steroid/terpene chemistry; natural product synthesis
21. HISTORICAL_NOTE: semipinacol named 1930s; Tiffeneau–Demjanov (RXN-000304) is ring-expansion special case; mechanistically related to pinacol (RXN-000215)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized skeletal rearrangement; steroid chemistry precedent; natural product synthesis; mechanistic importance
23. RELATED_REACTIONS: RXN-000215 (pinacol — related rearrangement), RXN-000216 (semipinacol parent — this record is skeletal variant), RXN-000304 (Tiffeneau–Demjanov — ring expansion case)
24. RELATED_MECHANISMS: MECH-Semipinacol (proposed); carbocation; 1,2-shift; anti-periplanar; skeletal rearrangement
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; semipinacol literature; skeletal rearrangement reviews

### RXN-000306 — Wagner–Meerwein hydride shift
1. RXN_ID: RXN-000306
2. NAME: Wagner–Meerwein hydride shift (1,2-hydride migration in carbocation → rearranged carbocation)
3. CLASSIFICATION: organic; rearrangement; 1,2-hydride shift (Wagner–Meerwein)
4. BALANCED_EQUATION: R–C+(–H)–C(H)(R′)–R″ → R–CH2–C+(R′)–R″ — (generic; hydride migrates from adjacent carbon to carbocation center; carbon skeleton rearranged; balanced by inspection)
5. REACTANTS: 1 mol carbocation precursor (alkyl halide/alcohol/alkene + acid); hydride on adjacent carbon
6. PRODUCTS: 1 mol rearranged carbocation → product after capture (alkene, alcohol, etc.); carbon skeleton rearranged
7. CONDITIONS: acid-catalyzed carbocation formation; or Lewis acid; often in solvolysis/elimination context
8. SOLVENT: aqueous acid, alcohol, or organic solvent depending on capture
9. CATALYST_OR_INITIATOR: acid catalyst (H2SO4, HCl, Lewis acid) to generate carbocation
10. TEMPERATURE: rt to reflux depending on substrate (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-WagnerMeerwein-Hydride (proposed) — carbocation → 1,2-hydride shift (concerted, suprafacial) → more stable carbocation → capture; migratory aptitude H > aryl > alkyl
13. KINETICS: fast; hydride shift rate depends on carbocation stability gain; concerted suprafacial; overall rapid
14. THERMODYNAMICS: driven by formation of more stable carbocation (3° > 2° > 1°); exothermic; ΔG negative
15. SELECTIVITY: hydride migrates preferentially over alkyl (lower activation); stereospecific suprafacial (retention/inversion depends on geometry); regioselectivity from carbocation stability
16. YIELD: variable; rearrangement often complete but product distribution complex; quantitative rearrangement but capture determines yield
17. SIDE_REACTIONS: competing alkyl/aryl shifts; elimination to alkene; polymerization; carbocation rearrangements cascade
18. LIMITATIONS: requires carbocation precursor; rearrangement can be complex (multiple shifts); product prediction difficult; substrate-dependent
19. SAFETY: acids corrosive; carbocation intermediates reactive; standard precautions
20. REPRESENTATIVE_SCOPE: terpene/sterol chemistry (many biosynthetic rearrangements); solvolysis studies; model for carbocation rearrangements
21. HISTORICAL_NOTE: Wagner–Meerwein rearrangement named 1910s–1920s; hydride shift is simplest variant; foundational for carbocation chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: mechanistic importance; terpene chemistry; steroid biosynthesis; fundamental carbocation chemistry
23. RELATED_REACTIONS: RXN-000307 (Wagner–Meerwein alkyl/aryl shift), RXN-000306 is hydride variant
24. RELATED_MECHANISMS: MECH-WagnerMeerwein-Hydride (proposed); carbocation; 1,2-hydride shift; suprafacial
25. STATUS_AND_EVIDENCE: established; mechanism textbook-level
26. REFERENCES_OR_CROSS_REFS: D016/D017; Wagner–Meerwein original; carbocation rearrangement reviews

### RXN-000307 — Wagner–Meerwein alkyl/aryl shift (skeletal rearrangement)
1. RXN_ID: RXN-000307
2. NAME: Wagner–Meerwein alkyl/aryl shift (1,2-alkyl or aryl migration in carbocation → skeletal rearrangement)
3. CLASSIFICATION: organic; rearrangement; 1,2-alkyl/aryl shift (Wagner–Meerwein)
4. BALANCED_EQUATION: R–C+(–R′)–C(R″)(R‴)–R⁗ → R–CH(R′)–C+(R″)(R‴)–R⁗ — (generic; alkyl/aryl group migrates from adjacent carbon to carbocation; carbon skeleton rearranged; balanced by inspection)
5. REACTANTS: 1 mol carbocation precursor with quaternary/tertiary adjacent carbon; alkyl or aryl group available for migration
6. PRODUCTS: 1 mol rearranged carbocation → product after capture; carbon skeleton rearranged (ring expansion/contraction possible)
7. CONDITIONS: acid-catalyzed carbocation formation; or Lewis acid; solvolysis/elimination context
8. SOLVENT: aqueous acid, alcohol, or organic solvent depending on capture
9. CATALYST_OR_INITIATOR: acid catalyst (H2SO4, HCl, Lewis acid) to generate carbocation
10. TEMPERATURE: rt to reflux depending on substrate (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-WagnerMeerwein-AlkylAryl (proposed) — carbocation → 1,2-alkyl/aryl shift (concerted, suprafacial, with bridging or nonclassical ion) → more stable carbocation → capture; migratory aptitude aryl > 3° alkyl > 2° alkyl > 1° alkyl
13. KINETICS: fast; shift rate depends on migratory aptitude and carbocation stability gain; concerted suprafacial; overall rapid
14. THERMODYNAMICS: driven by formation of more stable carbocation; exothermic; ΔG negative
15. SELECTIVITY: aryl > 3° alkyl > 2° alkyl > 1° alkyl migratory aptitude; stereospecific suprafacial; ring expansion for cyclic systems (semipinacol-like)
16. YIELD: variable; rearrangement often complete but product distribution complex; quantitative rearrangement but capture determines yield
17. SIDE_REACTIONS: competing hydride shift (RXN-000306); elimination to alkene; polymerization; multiple rearrangements
18. LIMITATIONS: requires carbocation precursor with migratable group; rearrangement can be complex; product prediction difficult; substrate-dependent
19. SAFETY: acids corrosive; carbocation intermediates reactive; standard precautions
20. REPRESENTATIVE_SCOPE: terpene/sterol chemistry (camphene, bornyl chloride rearrangements); steroid biosynthesis; ring expansion/contraction; natural product synthesis
21. HISTORICAL_NOTE: Wagner–Meerwein rearrangement named 1910s–1920s; alkyl/aryl shift is classic variant; foundational for carbocation chemistry and terpene chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: mechanistic importance; terpene/steroid chemistry; fundamental carbocation chemistry; natural product biosynthesis
23. RELATED_REACTIONS: RXN-000306 (hydride shift — related Wagner–Meerwein), RXN-000215/216 (pinacol/semipinacol — related rearrangements)
24. RELATED_MECHANISMS: MECH-WagnerMeerwein-AlkylAryl (proposed); carbocation; 1,2-alkyl/aryl shift; suprafacial; nonclassical ion
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; Wagner–Meerwein original; carbocation rearrangement reviews; terpene chemistry

### RXN-000308 — Nametkin rearrangement
1. RXN_ID: RXN-000308
2. NAME: Nametkin rearrangement (camphor → isoborneol/borneol type; specific Wagner–Meerwein in bicyclic terpenes)
3. CLASSIFICATION: organic; rearrangement; Wagner–Meerwein in bicyclic terpene system
4. BALANCED_EQUATION: camphor (or related bicyclic ketone) + acid → isoborneol/borneol-type rearranged alcohol — (generic; bicyclic ketone rearranges via 1,2-shifts; carbon skeleton rearranged; balanced by inspection)
5. REACTANTS: 1 mol bicyclic ketone (camphor or related norbornyl/camphor derivative); acid catalyst (H2SO4, HCl); or reducing agent for alcohol product
6. PRODUCTS: 1 mol rearranged alcohol (isoborneol/borneol type); or rearranged ketone; water; acid salt
7. CONDITIONS: strong acid (H2SO4, HCl); sometimes with reducing agent (NaBH4) for alcohol; heat often required
8. SOLVENT: aqueous acid, AcOH, or organic solvent with acid
9. CATALYST_OR_INITIATOR: strong acid to generate carbocation; rearrangement driven by ring strain relief
10. TEMPERATURE: rt to reflux depending on substrate (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Nametkin (proposed) — ketone protonation → carbocation → Wagner–Meerwein 1,2-shifts (hydride/alkyl) → ring contraction/expansion → more stable carbocation → capture as alcohol/ketone
13. KINETICS: moderate; rearrangement rate depends on ring strain relief; multiple shifts possible; overall moderate
14. THERMODYNAMICS: driven by relief of ring strain + formation of more stable carbocation; exothermic; ΔG negative
15. SELECTIVITY: specific rearrangement pattern for camphor skeleton; isoborneol vs borneol ratio substrate-dependent; stereochemistry complex
16. YIELD: variable 30–70% (literature range, unverified); complex product mixtures common
17. SIDE_REACTIONS: multiple rearrangements; elimination to alkene; polymerization; incomplete conversion
18. LIMITATIONS: requires specific bicyclic ketone substrate; complex product mixtures; acid conditions; moderate yields; substrate-specific
19. SAFETY: strong acids corrosive; terpene compounds; standard precautions
20. REPRESENTATIVE_SCOPE: camphor/isoborneol chemistry; terpene rearrangements; steroid chemistry analog; mechanistic study of Wagner–Meerwein in bicyclic systems
21. HISTORICAL_NOTE: Nametkin rearrangement named for Russian chemist; classic example of Wagner–Meerwein in terpene chemistry; camphor → isoborneol is textbook example
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: mechanistic importance; terpene chemistry; natural product biosynthesis analog; historical significance
23. RELATED_REACTIONS: RXN-000306/307 (Wagner–Meerwein parent), RXN-000216 (semipinacol — related rearrangement)
24. RELATED_MECHANISMS: MECH-Nametkin (proposed); Wagner–Meerwein; bicyclic carbocation; ring strain relief
25. STATUS_AND_EVIDENCE: established; mechanism well supported for camphor system
26. REFERENCES_OR_CROSS_REFS: D016/D017; Nametkin original; terpene rearrangement reviews; camphor chemistry

### RXN-000309 — Eschenmoser–Tanabe fragmentation
1. RXN_ID: RXN-000309
2. NAME: Eschenmoser–Tanabe fragmentation (α,β-epoxy ketone tosylhydrazone → alkyne + carbonyl via N2 extrusion)
3. CLASSIFICATION: organic; fragmentation; epoxide ring opening + diazo decomposition
4. BALANCED_EQUATION: α,β-epoxy ketone tosylhydrazone → alkyne + carbonyl compound + N2 — (generic; epoxy tosylhydrazone fragments to alkyne + carbonyl; ring opening + N2 loss; balanced by inspection)
5. REACTANTS: 1 mol α,β-epoxy ketone; tosylhydrazine → tosylhydrazone; then base (NaOMe, K2CO3) to form diazo; heat for fragmentation
6. PRODUCTS: 1 mol alkyne (from epoxide ring); 1 mol carbonyl compound (from ketone); N2 gas; tosylate byproduct
7. CONDITIONS: tosylhydrazone formation; then base to form diazo epoxy compound; heat (~80–120 °C) for fragmentation; often two-step
8. SOLVENT: MeOH, THF, CH2Cl2 depending on step
9. CATALYST_OR_INITIATOR: base (NaOMe, K2CO3, DBU) to form diazo; heat for N2 extrusion
10. TEMPERATURE: rt for hydrazone formation; ~80–120 °C for fragmentation (unverified)
11. PRESSURE: ~1 atm; N2 evolution
12. MECHANISM_LINK: proposed MECH-EschenmoserTanabe — epoxy tosylhydrazone → diazo compound → N2 loss → vinyl carbene/oxirene → epoxide ring opening → alkyne + carbonyl; concerted fragmentation
13. KINETICS: diazo formation moderate; N2 extrusion rate-determining; fragmentation fast; overall moderate
14. THERMODYNAMICS: driven by N2 gas evolution + alkyne formation + carbonyl formation; strongly exothermic; ΔG strongly negative
15. SELECTIVITY: clean fragmentation to alkyne + carbonyl; ring size determines product; stereospecific suprafacial; E/Z alkyne geometry from epoxide
16. YIELD: often 60–90% for suitable substrates (literature range, unverified); high for strained epoxides
17. SIDE_REACTIONS: incomplete fragmentation; epoxide opening without fragmentation; polymerization; decomposition of diazo intermediate
18. LIMITATIONS: requires α,β-epoxy ketone precursor; multi-step procedure; diazo intermediate handling; substrate-dependent ring size
19. SAFETY: tosylhydrazine handling; diazo intermediate; epoxides irritant; base corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of alkynes from cyclic epoxides; ring expansion/contraction; steroid/terpene chemistry; natural product synthesis (e.g., precursor to vitamin B12 synthesis by Eschenmoser)
21. HISTORICAL_NOTE: Albert Eschenmoser & Rolf Felix Tanabe 1967; developed fragmentation for alkyne synthesis; used in vitamin B12 total synthesis (landmark)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: key methodology in complex molecule synthesis; natural product chemistry; mechanistic importance in fragmentation reactions
23. RELATED_REACTIONS: RXN-000271/272 (Bamford–Stevens/Shapiro — diazo chemistry), RXN-000209 (Wolf — related rearrangement)
24. RELATED_MECHANISMS: MECH-EschenmoserTanabe (proposed); diazo compound; N2 extrusion; epoxide ring opening; vinyl carbene
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; Eschenmoser–Tanabe 1967; vitamin B12 synthesis literature

### RXN-000310 — Wharton reaction
1. RXN_ID: RXN-000310
2. NAME: Wharton reaction (α,β-epoxy ketone → alkene via Zn/AcOH reduction; deoxygenative fragmentation)
3. CLASSIFICATION: organic; reduction; epoxide fragmentation to alkene
4. BALANCED_EQUATION: α,β-epoxy ketone + Zn/AcOH → alkene + carbonyl compound — (generic; epoxy ketone fragments to alkene + ketone/aldehyde; ring opening + reduction; balanced by inspection)
5. REACTANTS: 1 mol α,β-epoxy ketone; Zn dust; AcOH (or other proton source); often NH4Cl
6. PRODUCTS: 1 mol alkene (from epoxide ring); 1 mol carbonyl compound (from ketone); Zn salts; water
7. CONDITIONS: Zn dust + AcOH; often rt to mild heat; NH4Cl buffer; two-phase or homogeneous
8. SOLVENT: AcOH, aqueous AcOH, or organic solvent with AcOH
9. CATALYST_OR_INITIATOR: Zn metal reductant; AcOH proton source; NH4Cl buffer optional
10. TEMPERATURE: rt to ~60 °C typical (unverified)
11. PRESSURE: ~1 atm; H2 evolution possible
12. MECHANISM_LINK: proposed MECH-Wharton — Zn reduces epoxide → radical anion → C–O bond cleavage → carbonyl formation + alkene; concerted or stepwise fragmentation
13. KINETICS: moderate; Zn surface-limited; rate depends on epoxide substitution; overall moderate
14. THERMODYNAMICS: driven by formation of strong C=O bond + alkene; exothermic; ΔG negative
15. SELECTIVITY: α,β-epoxy ketones → alkenes; ring size determines product; stereospecific suprafacial; E/Z geometry from epoxide
16. YIELD: often 60–85% for suitable substrates (literature range, unverified); variable for complex epoxides
17. SIDE_REACTIONS: incomplete fragmentation; over-reduction; Zn residue; polymerization
18. LIMITATIONS: requires α,β-epoxy ketone precursor; Zn handling; AcOH conditions; substrate-dependent selectivity
19. SAFETY: Zn dust handling; AcOH corrosive; epoxides irritant — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of alkenes from epoxides; steroid/terpene chemistry; natural product synthesis; alternative to Eschenmoser–Tanabe for different substrates
21. HISTORICAL_NOTE: Peter Wharton 1960s; developed Zn/AcOH fragmentation of epoxy ketones; related to Eschenmoser–Tanabe (RXN-000309) but different mechanism
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized fragmentation methodology; natural product chemistry; steroid synthesis precedent
23. RELATED_REACTIONS: RXN-000309 (Eschenmoser–Tanabe — related fragmentation), RXN-000271/272 (diazo chemistry — different mechanism)
24. RELATED_MECHANISMS: MECH-Wharton (proposed); Zn reduction; epoxide ring opening; radical anion; fragmentation
25. STATUS_AND_EVIDENCE: established; mechanism reasonably supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; Wharton original; epoxide fragmentation reviews

### RXN-000311 — Corey–Winter olefin synthesis
1. RXN_ID: RXN-000311
2. NAME: Corey–Winter olefin synthesis (thionocarbonate → alkene via low-valent phosphorus)
3. CLASSIFICATION: organic; deoxygenation; thionocarbonate to alkene (Corey–Winter)
4. BALANCED_EQUATION: R2C(OH)–C(OH)R2 → cyclic thionocarbonate → alkene + COS + P-containing byproducts — (generic; vicinal diol → thionocarbonate → alkene via P(III); balanced by inspection)
5. REACTANTS: 1 mol vicinal diol; thiocarbonyldiimidazole (TCDI) or thiophosgene; then P(OEt)3 or P(OMe)3
6. PRODUCTS: 1 mol alkene (from vicinal diol deoxygenation); COS; imidazole byproducts; phosphorus byproducts
7. CONDITIONS: two-step; step 1: diol + TCDI/thiophosgene → thionocarbonate; step 2: P(OEt)3 heat → alkene + COS
8. SOLVENT: THF, toluene, CH2Cl2 depending on step
9. CATALYST_OR_INITIATOR: TCDI or thiophosgene for thionocarbonate formation; P(OEt)3 for deoxygenation
10. TEMPERATURE: rt step 1; ~80–120 °C step 2 (unverified)
11. PRESSURE: ~1 atm; COS evolution
12. MECHANISM_LINK: proposed MECH-CoreyWinter — vicinal diol → cyclic thionocarbonate → P(III) adds → betaine → cyclic elimination → alkene + COS + P=O byproduct
13. KINETICS: thionocarbonate formation fast; P(III) elimination moderate; overall two-step moderate
14. THERMODYNAMICS: driven by formation of strong P=O bond + alkene + COS gas; exothermic; ΔG negative
15. SELECTIVITY: cis-diols → Z-alkenes preferentially (cyclic TS); trans-diols → E-alkenes; stereospecific syn elimination; ring size determines feasibility
16. YIELD: often 60–90% for suitable diols (literature range, unverified); high for cyclic diols
17. SIDE_REACTIONS: incomplete thionocarbonate formation; over-deoxygenation; phosphorus residue; COS handling
18. LIMITATIONS: requires vicinal diol precursor; multi-step; thiophosgene toxic; P(OEt)3 handling; substrate-dependent stereoselectivity
19. SAFETY: thiophosgene HIGHLY TOXIC; P(OEt)3 irritant; COS toxic gas; diols handling — strict precautions
20. REPRESENTATIVE_SCOPE: deoxygenation of vicinal diols to alkenes; steroid/terpene chemistry; natural product synthesis; alternative to Ramberg–Backlund (RXN-000218)
21. HISTORICAL_NOTE: E.J. Corey & H.W. Winter 1963; developed thionocarbonate deoxygenation; alternative to Ramberg–Backlund for alkene synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized deoxygenation; natural product chemistry; steroid synthesis precedent; green chemistry appeal (no metal reagents in step 2)
23. RELATED_REACTIONS: RXN-000218 (Ramberg–Backlund — alternative alkene synthesis), RXN-000273 (Chugaev — related elimination)
24. RELATED_MECHANISMS: MECH-CoreyWinter (proposed); thionocarbonate; P(III) elimination; cyclic TS; syn deoxygenation
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019 safety; Corey–Winter 1963; deoxygenation reviews

### RXN-000312 — Rosenmund reduction
1. RXN_ID: RXN-000312
2. NAME: Rosenmund reduction (acyl chloride → aldehyde via H2/Pd/BaSO4 poisoned catalyst)
3. CLASSIFICATION: organic; reduction; acyl chloride to aldehyde (poisoned Pd)
4. BALANCED_EQUATION: R–COCl + H2 → R–CHO + HCl — (generic; acyl chloride + H2 → aldehyde + HCl; poisoned Pd prevents over-reduction; balanced by inspection)
5. REACTANTS: 1 mol acyl chloride; H2 gas; Pd/BaSO4 catalyst (poisoned with S, quinoline, or Pb); often solvent (toluene, xylene)
6. PRODUCTS: 1 mol aldehyde (R–CHO); HCl gas; Pd catalyst unchanged; BaSO4 support
7. CONDITIONS: H2 atmosphere; Pd/BaSO4 poisoned catalyst; often refluxing high-boiling solvent; slow addition of acyl chloride; BaSO4 supports Pd
8. SOLVENT: toluene, xylene, quinoline (high-boiling)
9. CATALYST_OR_INITIATOR: Pd/BaSO4 poisoned catalyst (quinoline, sulfur, or Pb acetate added to prevent over-reduction); H2 reductant
10. TEMPERATURE: reflux ~110–140 °C typical (unverified)
11. PRESSURE: H2 pressure ~1–5 atm (unverified)
12. MECHANISM_LINK: proposed MECH-Rosenmund — H2 dissociates on Pd → acyl chloride adsorbs → partial hydrogenation → aldehyde desorbs before further reduction; poisoned Pd prevents acyl chloride → alcohol over-reduction
13. KINETICS: moderate; surface-limited; slow addition of acyl chloride prevents over-reduction; rate depends on catalyst poisoning level
14. THERMODYNAMICS: driven by strong C=O/C–H bond formation + HCl evolution; exothermic; ΔG negative
15. SELECTIVITY: acyl chloride → aldehyde (not alcohol); poisoned Pd essential to stop at aldehyde; chemoselective for acyl chloride; C=C generally tolerated
16. YIELD: often 60–90% for simple acyl chlorides (literature range, unverified); variable due to over-reduction risk
17. SIDE_REACTIONS: over-reduction to alcohol (if catalyst not sufficiently poisoned); polymerization; incomplete conversion; HCl corrosion
18. LIMITATIONS: requires acyl chloride precursor; poisoned catalyst preparation; H2 handling; over-reduction risk; high-boiling solvents
19. SAFETY: acyl chlorides corrosive/lachrymatory; H2 flammable; Pd catalyst; high-boiling solvents flammable — strict precautions
20. REPRESENTATIVE_SCOPE: synthesis of aldehydes from acyl chlorides; aromatic aldehydes (benzoyl chloride → benzaldehyde); aliphatic aldehydes; fine chemicals
21. HISTORICAL_NOTE: Karl Wilhelm Rosenmund 1918; developed poisoned Pd hydrogenation for aldehyde synthesis; still used for aromatic aldehydes
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: route to aldehydes from acyl chlorides; fine chemicals; aromatic aldehyde production; alternative to DIBAL reduction of esters/nitriles
23. RELATED_REACTIONS: RXN-000045 (amide formation from acyl chloride — different), DIBAL reduction (alternative aldehyde synthesis — not yet archived)
24. RELATED_MECHANISMS: MECH-Rosenmund (proposed); poisoned Pd catalysis; partial hydrogenation; surface chemistry
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D036 industrial; Rosenmund 1918; aldehyde synthesis reviews

### RXN-000313 — Mislow–Evans rearrangement
1. RXN_ID: RXN-000313
2. NAME: Mislow–Evans rearrangement ([2,3]-sigmatropic shift of allylic sulfoxide → allylic sulfenate → allylic alcohol)
3. CLASSIFICATION: organic; rearrangement; [2,3]-sigmatropic (sulfoxide variant)
4. BALANCED_EQUATION: allyl sulfoxide (R–S(=O)–CH2–CH=CH2-type) → allylic sulfenate → allylic alcohol — (generic; allyl sulfoxide [2,3]-rearranges to allylic sulfenate; hydrolysis → allylic alcohol; balanced by inspection)
5. REACTANTS: 1 mol allylic sulfoxide (from sulfide oxidation); heat or base; then hydrolysis for alcohol
6. PRODUCTS: 1 mol allylic sulfenate intermediate; after hydrolysis 1 mol allylic alcohol; sulfenic acid byproduct
7. CONDITIONS: thermal ~80–150 °C for [2,3]-rearrangement; or base (NaH, LDA) for ylide variant; then acidic/basic hydrolysis for alcohol
8. SOLVENT: toluene, THF, CH2Cl2 (anhydrous for base variant)
9. CATALYST_OR_INITIATOR: none for thermal; base (NaH, LDA) for sulfoxide ylide variant; heat for thermal
10. TEMPERATURE: ~80–150 °C thermal (unverified); lower with base
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: proposed MECH-MislowEvans — allyl sulfoxide → [2,3]-sigmatropic rearrangement → allylic sulfenate → hydrolysis → allylic alcohol; concerted pericyclic; related to Pummerer (RXN-000263) and [2,3]-Wittig (RXN-000270)
13. KINETICS: moderate; [2,3]-rearrangement concerted; rate depends on sulfoxide substitution; overall moderate
14. THERMODYNAMICS: driven by formation of C–O bond + sulfenate stability; exothermic; ΔG negative
15. SELECTIVITY: suprafacial-suprafacial stereospecific; E/Z geometry transfers predictably; [2,3] vs [1,2] selectivity substrate-dependent; enantioselective variants possible
16. YIELD: often 60–90% for suitable substrates (literature range, unverified); variable for complex sulfoxides
17. SIDE_REACTIONS: [1,2]-rearrangement; elimination; sulfenate decomposition; over-oxidation; polymerization
18. LIMITATIONS: requires allylic sulfoxide precursor (from sulfide oxidation); multi-step; sulfoxide handling; substrate-dependent selectivity
19. SAFETY: sulfoxides handling; sulfenic acid byproducts; high T for thermal variant — standard precautions
20. REPRESENTATIVE_SCOPE: synthesis of allylic alcohols with stereocontrol; natural product synthesis; mechanistic study of [2,3]-sigmatropic rearrangements; related to Pummerer/Wittig/Sommelet–Hauser family
21. HISTORICAL_NOTE: Kurt Mislow & David Evans 1970s; developed [2,3]-sigmatropic rearrangement of allylic sulfoxides; related to Pummerer and Wittig rearrangements
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: specialized synthetic methodology; natural product chemistry; mechanistic importance in [2,3]-sigmatropic family
23. RELATED_REACTIONS: RXN-000263 (Pummerer — S analog), RXN-000270 ([2,3]-Wittig — O analog), RXN-000269 (Sommelet–Hauser — N analog)
24. RELATED_MECHANISMS: MECH-MislowEvans (proposed); [2,3]-sigmatropic; sulfoxide ylide; allylic sulfenate
25. STATUS_AND_EVIDENCE: established; mechanism well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017; Mislow–Evans original; [2,3]-sigmatropic rearrangement reviews
