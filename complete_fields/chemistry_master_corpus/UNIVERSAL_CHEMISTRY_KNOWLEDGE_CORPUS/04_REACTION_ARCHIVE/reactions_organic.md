---
title: "Reaction Archive — Organic Reactions (Part A)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/04_REACTION_ARCHIVE/reactions_organic.md
document_type: document
last_reviewed: 2026-11-24
---
# Reaction Archive — Organic Reactions (Part A)
- Archive ID: RXN-ORG
- Authoring agent: W
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: RXN-000037 – RXN-000080 (continues RXN numbering from reactions_inorganic.md)
- Companion files: `reactions_inorganic.md`, `reactions_biochem_industrial.md`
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

<!-- APPEND -->

### RXN-000037 — SN2 alkylation: hydroxide + methyl bromide
1. RXN_ID: RXN-000037
2. NAME: Bimolecular nucleophilic substitution (SN2), example: CH3Br + OH− → CH3OH + Br−
3. CLASSIFICATION: organic; nucleophilic substitution; aliphatic
4. BALANCED_EQUATION: CH3Br + OH−(aq) → CH3OH + Br−(aq)   (charge −1 both sides)
5. REACTANTS: 1 mol CH3Br; 1 mol OH−
6. PRODUCTS: 1 mol CH3OH; 1 mol Br−
7. CONDITIONS: aqueous or alcoholic KOH/NaOH; ambient to reflux (unverified)
8. SOLVENT: H2O or ethanol/H2O
9. CATALYST_OR_INITIATOR: none; strong nucleophile required
10. TEMPERATURE: ambient typical; heating accelerates (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-SN2 (backside attack, Walden inversion, single TS)
13. KINETICS: second order overall — rate = k[RX][Nu−]; primary KIE when Nu = H/D donor (unverified detail)
14. THERMODYNAMICS: ΔG negative under basic conditions; equilibrium shifted by OH− consumption
15. SELECTIVITY: methyl > primary >> secondary >> tertiary (tertiary does not undergo SN2); inversion of configuration (Walden)
16. YIELD: near-quantitative for methyl/primary substrates (not isolated yield, unverified)
17. SIDE_REACTIONS: E2 competition with secondary/tertiary substrates and strong base/heat; solvolysis minor
18. LIMITATIONS: requires backside access — sterically hindered or bridgehead substrates fail
19. SAFETY: alkyl halides toxic/volatile; KOH corrosive; methanol toxic — standard lab precautions
20. REPRESENTATIVE_SCOPE: methyl, primary, unhindered secondary alkyl halides with strong Nu (OH−, CN−, N3−, RS−, halides)
21. HISTORICAL_NOTE: Walden inversion (1896) discovered via (−)-malic acid series; Ingold SN1/SN2 framework 1920s–30s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: fundamental C–X activation; SN2 basis of Williamson ether synthesis, cyanide/nitrile routes; enzymatic methyltransferases use SN2-like chemistry
23. RELATED_REACTIONS: RXN-000038 (SN1 contrast), RXN-000044 (Williamson uses SN2)
24. RELATED_MECHANISMS: MECH-SN2
25. STATUS_AND_EVIDENCE: established; among best-understood elementary organic reactions
26. REFERENCES_OR_CROSS_REFS: D016/D017/D027; Ingold mechanistic literature

### RXN-000038 — SN1 solvolysis: tert-butyl chloride in water
1. RXN_ID: RXN-000038
2. NAME: Unimolecular nucleophilic substitution (SN1), example: tert-butyl chloride solvolysis
3. CLASSIFICATION: organic; nucleophilic substitution; solvolysis
4. BALANCED_EQUATION: (CH3)3C–Cl + H2O → (CH3)3C–OH + H+ + Cl−   (atoms and charge balanced; net neutral overall)
5. REACTANTS: 1 mol tert-butyl chloride; solvent H2O (large excess)
6. PRODUCTS: 1 mol tert-butanol; 1 mol H+; 1 mol Cl−
7. CONDITIONS: polar protic solvent; water or aqueous ethanol; ambient typical
8. SOLVENT: H2O / aqueous EtOH (polar protic favors SN1)
9. CATALYST_OR_INITIATOR: none required; ionization spontaneous in polar solvent
10. TEMPERATURE: ambient; rate strongly T-dependent (unverified Ea ~80 kJ/mol class)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-SN1 (ionization → carbocation → nucleophile capture)
13. KINETICS: first order — rate = k[RX]; zero order in nucleophile/solvent (classic diagnostic)
14. THERMODYNAMICS: ionization uphill but solvent stabilization + fast capture drives net reaction; ΔG negative overall
15. SELECTIVITY: tertiary >> secondary >> primary; racemization at stereocenter (partial inversion possible via ion pair — unverified extent)
16. YIELD: quantitative solvolysis product distribution; "not reported (unverified)" as isolated yield
17. SIDE_REACTIONS: E1 elimination → isobutene (competes, favored by heat/weak nucleophile); rearranged carbocation products for unsymmetrical substrates
18. LIMITATIONS: only substrates forming stable carbocations; rearrangements scramble structure
19. SAFETY: tert-butyl chloride flammable/irritant; HCl fumes; standard precautions
20. REPRESENTATIVE_SCOPE: tertiary, allylic, benzylic halides; sulfonates ionize more readily
21. HISTORICAL_NOTE: Winstein ion-pair mechanism refined SN1 picture (1950s)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: solvolysis model for ester/amide chemistry; carbocation intermediates in terpene/enzyme chemistry
23. RELATED_REACTIONS: RXN-000037 (SN2 contrast), RXN-000040 (E1 elimination parallel)
24. RELATED_MECHANISMS: MECH-SN1; MECH-E1; carbocation rearrangement
25. STATUS_AND_EVIDENCE: established; ion-pair refinements well supported
26. REFERENCES_OR_CROSS_REFS: D016/D017/D027

### RXN-000039 — E2 dehydrohalogenation of bromoethane
1. RXN_ID: RXN-000039
2. NAME: Bimolecular elimination (E2), example: bromoethane + hydroxide → ethene
3. CLASSIFICATION: organic; elimination; aliphatic
4. BALANCED_EQUATION: CH3CH2Br + OH−(aq) → CH2=CH2 + H2O + Br−   (charge −1 both sides)
5. REACTANTS: 1 mol bromoethane; 1 mol OH−
6. PRODUCTS: 1 mol ethene; 1 mol H2O; 1 mol Br−
7. CONDITIONS: alcoholic KOH (classic); aqueous base also works for primary halides
8. SOLVENT: ethanol (favors E2 over SN2 vs aqueous OH−)
9. CATALYST_OR_INITIATOR: strong base required
10. TEMPERATURE: reflux typical (unverified); heat favors elimination over substitution
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-E2 (concerted anti-periplanar H/C–X abstraction)
13. KINETICS: second order — rate = k[RX][Base−]; primary KIE kH/kD ≈ 3–8 (unverified range)
14. THERMODYNAMICS: alkene formation favorable with base; reversible hydration possible without base drive
15. SELECTIVITY: anti (E) vs syn elimination geometry; Zaitsev (more substituted alkene) major for acyclic systems; Hofmann with bulky base (t-BuOK)
16. YIELD: near-quantitative gas evolution for simple halides (not isolated, unverified)
17. SIDE_REACTIONS: SN2 substitution competes (ethanol → ethyl ether); with secondary/tertiary, E1/SN1 parallel pathways
18. LIMITATIONS: needs anti-periplanar β-H — cyclic systems restricted; no β-H → no E2
19. SAFETY: alkyl halide toxicity; KOH corrosive; ethene flammable — standard precautions
20. REPRESENTATIVE_SCOPE: 2°/3° alkyl halides with strong bulky base; cyclohexyl systems axial-E requirement
21. HISTORICAL_NOTE: Ingold E1/E2 nomenclature 1930s; anti-periplanar stereochemistry established by Winstein/Hughes–Ingold studies
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: dehydration/dehydrohalogenation routes to alkenes; biochemical E2-like eliminations rare (PLP enzymes use different chemistry)
23. RELATED_REACTIONS: RXN-000037 (SN2 competition), RXN-000040 (E1 analog), RXN-000048/49 (addition reverse)
24. RELATED_MECHANISMS: MECH-E2; MECH-SN2 competition
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D017/D027/D018 stereochemistry

### RXN-000040 — E1 dehydration of tert-butanol
1. RXN_ID: RXN-000040
2. NAME: Unimolecular elimination (E1), example: tert-butanol dehydration
3. CLASSIFICATION: organic; elimination; acid-catalyzed
4. BALANCED_EQUATION: (CH3)3C–OH + H+ → (CH3)2C=CH2 + H2O + H+   (net: C4H10O → C4H8 + H2O)
5. REACTANTS: 1 mol tert-butanol; catalytic H+ (H2SO4 or H3PO4)
6. PRODUCTS: 1 mol isobutene (2-methylpropene); 1 mol H2O; H+ regenerated
7. CONDITIONS: concentrated H2SO4 or H3PO4; distillation to remove alkene; ~80–100 °C class (unverified)
8. SOLVENT: neat acid / minimal water
9. CATALYST_OR_INITIATOR: strong acid protonates OH → H2O leaving group
10. TEMPERATURE: ~80–100 °C typical lab (unverified)
11. PRESSURE: ~1 atm; alkene distilled off drives equilibrium
12. MECHANISM_LINK: MECH-E1 (protonation → water loss → carbocation → deprotonation)
13. KINETICS: first order in alcohol; zero order in acid/base (classic SN1/E1 signature)
14. THERMODYNAMICS: equilibrium shifted by alkene removal (Le Chatelier); ΔG mildly negative with distillation
15. SELECTIVITY: Zaitsev alkene major; carbocation rearrangements possible for unsymmetrical substrates; E vs SN1 ratio depends on nucleophile (water → substitution product tert-butyl ether minor)
16. YIELD: moderate-high for tertiary alcohols; "not reported (unverified)" as isolated yield
17. SIDE_REACTIONS: SN1 → tert-butyl hydrogen sulfate/ether; polymerization of isobutene at high T/acid
18. LIMITATIONS: tertiary/secondary only practically; rearrangements; strong acid required
19. SAFETY: conc. H2SO4 severe burns; isobutene flammable; hot acid handling — standard precautions only
20. REPRESENTATIVE_SCOPE: 3° alcohols (tert-butanol classic); also dehydration of aldols to enals industrially
21. HISTORICAL_NOTE: classic E1 demonstration alongside SN1; acid-catalyzed dehydrations ancient in alcohol chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: dehydration of ethanol → ethene industrially (H2SO4/Al2O3); alkene feedstocks
23. RELATED_REACTIONS: RXN-000047 (reverse hydration), RXN-000060 (aldol dehydration)
24. RELATED_MECHANISMS: MECH-E1; MECH-SN1 competition; carbocation rearrangement
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D017; D037 polymer chemistry (isobutene rubber)

### RXN-000041 — Fischer esterification (carboxylic acid + alcohol)
1. RXN_ID: RXN-000041
2. NAME: Fischer esterification: acetic acid + ethanol ⇌ ethyl acetate + water
3. CLASSIFICATION: organic; condensation; carboxylic acid chemistry
4. BALANCED_EQUATION: CH3COOH + C2H5OH ⇌ CH3COOC2H5 + H2O   (reversible)
5. REACTANTS: 1 mol acetic acid; 1 mol ethanol (excess alcohol typical to drive equilibrium)
6. PRODUCTS: 1 mol ethyl acetate; 1 mol water
7. CONDITIONS: concentrated H2SO4 catalyst (few drops to ~1 equiv); reflux with Dean–Stark water removal for high yield
8. SOLVENT: neat or excess alcohol (solvent = reactant)
9. CATALYST_OR_INITIATOR: H2SO4 or HCl (acid catalysis); p-TsOH common lab choice
10. TEMPERATURE: reflux ~77 °C (EtOH bp); higher-boiling alcohols need higher T
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-FischerEsterification (AAC2: protonated carbonyl, alcohol attack, tetrahedral intermediate, collapse)
13. KINETICS: slow without catalyst; rate ∝ [acid][alcohol][H+] roughly; equilibrium K ≈ 3–4 for simple systems (unverified range)
14. THERMODYNAMICS: mildly exergonic but reversible; K modest → drive with excess alcohol or water removal
15. SELECTIVITY: ester selective; transesterification of other esters minor; no rearrangement risk
16. YIELD: equilibrium-limited ~60–70% without removal; >90% with Dean–Stark/excess alcohol (unverified typical values)
17. SIDE_REACTIONS: acid-catalyzed dehydration of alcohol to alkene (E1); ether formation minor; hydrolysis back-reaction
18. LIMITATIONS: reversible; tertiary alcohols give E1 competition; phenols need different activation (acyl chlorides/anhydrides)
19. SAFETY: conc. H2SO4 corrosive; ethyl acetate flammable; acetic acid pungent — standard precautions
20. REPRESENTATIVE_SCOPE: carboxylic acids + primary/secondary alcohols; intramolecular version → lactones
21. HISTORICAL_NOTE: Fischer 1895 systematic study; named reaction in every organic textbook
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ester production (solvents, flavors, biodiesel transesterification variant); biological ester formation via activated acyl donors, not Fischer route
23. RELATED_REACTIONS: RXN-000042 (saponification reverse under base), RXN-000043 (transesterification)
24. RELATED_MECHANISMS: MECH-AAC2 acyl substitution; tetrahedral intermediate
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Ullmann's ester manufacture

### RXN-000042 — Saponification (base hydrolysis of ester)
1. RXN_ID: RXN-000042
2. NAME: Alkaline ester hydrolysis: ethyl acetate + NaOH → sodium acetate + ethanol
3. CLASSIFICATION: organic; hydrolysis; carboxylic acid chemistry
4. BALANCED_EQUATION: CH3COOC2H5 + NaOH → CH3COONa + C2H5OH   (irreversible — carboxylate product)
5. REACTANTS: 1 mol ethyl acetate; 1 mol NaOH
6. PRODUCTS: 1 mol sodium acetate; 1 mol ethanol
7. CONDITIONS: aqueous NaOH; reflux or warm (unverified); soap-making uses concentrated alkali + fats
8. SOLVENT: water (or aqueous ethanol)
9. CATALYST_OR_INITIATOR: none — hydroxide is stoichiometric reagent
10. TEMPERATURE: ~50–100 °C (unverified); faster with heat
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-BAC2 (bimolecular acyl-oxygen cleavage; hydroxide attack on carbonyl)
13. KINETICS: second order — rate = k[ester][OH−]; pseudo-first-order with excess base; irreversible sink drives completion
14. THERMODYNAMICS: essentially irreversible because carboxylate cannot be attacked by alkoxide-equivalent; ΔG strongly negative
15. SELECTIVITY: acyl–O cleavage (no C–O alkyl cleavage for normal esters); stereospecific at acyl center
16. YIELD: quantitative with excess OH− (not isolated yield, unverified)
17. SIDE_REACTIONS: none significant; with hindered esters slower but same pathway; β-lactones may undergo alkyl–O cleavage (unverified exception)
18. LIMITATIONS: requires saponifiable ester; polyesters/triacylglycerols need longer times/more base
19. SAFETY: NaOH corrosive; ethanol flammable; soap-making caustic handling — standard precautions
20. REPRESENTATIVE_SCOPE: acetate/propionate/lactone esters, triglycerides (soap manufacture), polyesters
21. HISTORICAL_NOTE: term "saponification" from soap (Latin sapon-, soap) manufacture — ancient alkali + fat process
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: soap manufacture (fat + NaOH); biodiesel alkaline transesterification related; enzymatic esterases use analogous acyl-enzyme mechanism
23. RELATED_REACTIONS: RXN-000041 (reverse acid hydrolysis), RXN-000043
24. RELATED_MECHANISMS: MECH-BAC2; tetrahedral intermediate; carboxylate irreversibility
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; soap/detergent literature

### RXN-000043 — Transesterification (ester exchange)
1. RXN_ID: RXN-000043
2. NAME: Transesterification: ethyl acetate + methanol ⇌ methyl acetate + ethanol
3. CLASSIFICATION: organic; acyl substitution; equilibrium process
4. BALANCED_EQUATION: CH3COOC2H5 + CH3OH ⇌ CH3COOCH3 + C2H5OH   (catalyzed, equilibrium)
5. REACTANTS: 1 mol ethyl acetate; excess methanol (solvent + reactant)
6. PRODUCTS: 1 mol methyl acetate; 1 mol ethanol
7. CONDITIONS: acid (H2SO4, HCl) or base (NaOCH3/NaOH) catalyst; methanol reflux typical for biodiesel
8. SOLVENT: methanol (large excess)
9. CATALYST_OR_INITIATOR: H2SO4 or NaOCH3 (base gives alkoxide attack pathway)
10. TEMPERATURE: methanol reflux ~65 °C; biodiesel ~60–70 °C with KOH/NaOH (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: AAC2 (acid) or BAC2 (base) — same acyl-oxygen cleavage as hydrolysis but with alkoxide instead of OH−
13. KINETICS: equilibrium-limited; base-catalyzed faster but saponifies if water present; methanol excess drives equilibrium
14. THERMODYNAMICS: K ≈ 1–4 depending on alcohol pair (unverified); removal of product alcohol (ethanol distillation) shifts yield
15. SELECTIVITY: acyl–O cleavage; no rearrangement; regioselective for unsymmetrical diols depends on catalyst
16. YIELD: biodiesel ~96–98% ester content typical spec (unverified); equilibrium-limited lab yields vary
17. SIDE_REACTIONS: base catalyst + free fatty acids → soap (saponification); water → hydrolysis back to acid + alcohol
18. LIMITATIONS: equilibrium ceiling; methanol recovery energy; glycerol byproduct in triglyceride version
19. SAFETY: methanol toxic; NaOH/KOH corrosive; biodiesel handling flammable — standard precautions
20. REPRESENTATIVE_SCOPE: methyl/ethyl acetate exchange; triglyceride + methanol → FAME biodiesel + glycerol
21. HISTORICAL_NOTE: biodiesel transesterification industrialized 1990s–2000s; chemistry same as textbook ester exchange
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: biodiesel (FAME/FAME-equivalent) production is largest transesterification application; flavor ester synthesis
23. RELATED_REACTIONS: RXN-000041, RXN-000042
24. RELATED_MECHANISMS: MECH-AAC2 / MECH-BAC2 variants
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D049 green chemistry (biodiesel); D077 food chemistry

### RXN-000044 — Williamson ether synthesis
1. RXN_ID: RXN-000044
2. NAME: Williamson ether synthesis: sodium methoxide + bromoethane → ethyl methyl ether
3. CLASSIFICATION: organic; ether synthesis; SN2
4. BALANCED_EQUATION: CH3ONa + CH3CH2Br → CH3OCH2CH3 + NaBr
5. REACTANTS: 1 mol sodium methoxide; 1 mol bromoethane
6. PRODUCTS: 1 mol ethyl methyl ether; 1 mol NaBr
7. CONDITIONS: dry ethanol or DMF solvent; alkoxide + alkyl halide; ~50–80 °C (unverified)
8. SOLVENT: ethanol, DMF, or acetone (dipolar aprotic accelerates SN2)
9. CATALYST_OR_INITIATOR: none; alkoxide prepared from alcohol + NaH or Na metal
10. TEMPERATURE: ~25–80 °C depending on halide (unverified)
11. PRESSURE: ~1 atm; ether product volatile — reflux/collection care
12. MECHANISM_LINK: MECH-SN2 (alkoxide oxygen backside attack on C–Br)
13. KINETICS: second order — rate = k[RO−][R′X]; SN2 scope limits apply
14. THERMODYNAMICS: driven by NaBr precipitation/strong C–O bond; essentially irreversible
15. SELECTIVITY: use less-hindered halide as electrophile; alkoxide from more-hindered alcohol OK; inversion at attacked carbon
16. YIELD: high for primary substrates (not isolated yield, unverified); industrial ethers via this or direct hydration routes
17. SIDE_REACTIONS: E2 elimination if base strong + secondary/tertiary halide; ether cleavage needs strong HI/HBr (separate reaction)
18. LIMITATIONS: tertiary halides give elimination; phenoxide + aryl halide requires Pd coupling (not Williamson); intramolecular → epoxides (different conditions)
19. SAFETY: alkoxides pyrophoric when dry (NaH/Na prep); bromoethane toxic; ethers flammable/peroxide-forming — standard precautions
20. REPRESENTATIVE_SCOPE: symmetrical and mixed ethers from RO− + R′X; crown-ether-type cyclic variants; phenetole, anisole-type aryl ethers
21. HISTORICAL_NOTE: Williamson 1850; still the standard laboratory ether synthesis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ethers as solvents/fuel additives; MTBE historically; biological ether linkages (methyl ethers in lignin, glycosides) formed enzymatically via different chemistry
23. RELATED_REACTIONS: RXN-000037 (SN2 parent), RXN-000055 (epoxidation related epoxide ring systems)
24. RELATED_MECHANISMS: MECH-SN2; alkoxide nucleophilicity
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Ullmann's ethers

### RXN-000045 — Amide formation from acid chloride + ammonia
1. RXN_ID: RXN-000045
2. NAME: Nucleophilic acyl substitution: acetyl chloride + ammonia → acetamide + ammonium chloride
3. CLASSIFICATION: organic; acyl substitution; amide synthesis
4. BALANCED_EQUATION: CH3COCl + 2 NH3 → CH3CONH2 + NH4Cl
5. REACTANTS: 1 mol acetyl chloride; 2 mol NH3 (1 equiv reacts, 1 neutralizes HCl)
6. PRODUCTS: 1 mol acetamide; 1 mol NH4Cl
7. CONDITIONS: excess ammonia (gas or conc. aqueous/alcoholic); 0–25 °C typical (unverified)
8. SOLVENT: excess NH3 or aqueous NH3/ethanol
9. CATALYST_OR_INITIATOR: none; NH3 is both nucleophile and base
10. TEMPERATURE: 0–25 °C (unverified)
11. PRESSURE: ~1 atm; NH3 gas handling needs ventilation
12. MECHANISM_LINK: MECH-AcylSubstitution (addition–elimination; tetrahedral intermediate; NH2− attack, Cl− leaves)
13. KINETICS: fast for acid chlorides; rate ∝ [RCOCl][NH3]; no catalyst needed
14. THERMODYNAMICS: strongly exergonic (HCl neutralized by second NH3); irreversible under conditions
15. SELECTIVITY: primary amide from NH3; with RNH2 → secondary amide; steric hindrance slows but acid chlorides remain reactive
16. YIELD: near-quantitative (not isolated yield, unverified); Schotten–Baumann variant in aqueous base standard
17. SIDE_REACTIONS: HCl must be scavenged (excess NH3 or NaOH); with aqueous conditions hydrolysis back to acid competes slightly
18. LIMITATIONS: acid chlorides moisture-sensitive; for milder substrates use activated esters/anhydrides; uncontrolled exotherm
19. SAFETY: acetyl chloride lacrymator/reacts violently with water; NH3 toxic; HCl fumes — standard precautions
20. REPRESENTATIVE_SCOPE: all acid chlorides + NH3/RNH2/R2NH; peptide coupling chemistry analogous
21. HISTORICAL_NOTE: Schotten–Baumann reaction (1880s) standard for amide/ester synthesis in aqueous base
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: amide synthesis route; peptide bond formation biology uses activated carboxyl + amine (ATP-driven); nylon-6,6 via diamine + diacid chloride analogs
23. RELATED_REACTIONS: RXN-000046 (nitrile hydrolysis to amide), RXN-000041 (esterification analog)
24. RELATED_MECHANISMS: MECH-AcylSubstitution addition–elimination
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; peptide chemistry literature

### RXN-000046 — Nitrile hydrolysis to carboxylic acid
1. RXN_ID: RXN-000046
2. NAME: Hydrolysis of acetonitrile to acetic acid (+ NH3)
3. CLASSIFICATION: organic; hydrolysis; nitrile chemistry
4. BALANCED_EQUATION: CH3CN + 2 H2O → CH3COOH + NH3   (acid-catalyzed; base gives CH3COO− + NH3)
5. REACTANTS: 1 mol acetonitrile; 2 mol H2O
6. PRODUCTS: 1 mol acetic acid; 1 mol NH3 (or NH4+ under acid conditions)
7. CONDITIONS: aqueous acid (HCl/H2SO4) or base (NaOH) hydrolysis; reflux ~100–120 °C (unverified)
8. SOLVENT: water (+ acid or base)
9. CATALYST_OR_INITIATOR: H+ or OH− catalysis; enzyme nitrilases in biology
10. TEMPERATURE: reflux typical (unverified)
11. PRESSURE: ~1 atm; NH3 may evolve — ventilation
12. MECHANISM_LINK: MECH-NitrileHydrolysis (nucleophilic addition to C≡N → imidic acid → amide → acid; established)
13. KINETICS: acid-catalyzed slow without heat; base faster; stepwise via amide intermediate (CH3CONH2 detectable)
14. THERMODYNAMICS: hydrolysis favorable; acid conditions protonate NH3 → NH4+, pulling equilibrium
15. SELECTIVITY: goes through amide stage — controlled partial hydrolysis gives amide (RXN-000080); no rearrangement
16. YIELD: quantitative with forcing conditions (not isolated yield, unverified)
17. SIDE_REACTIONS: amide intermediate accumulates if conditions mild; base hydrolysis yields carboxylate salt requiring acidification
18. LIMITATIONS: requires aqueous acid/base and heat; nitriles with α-H can have side chemistry under strong base (unverified)
19. SAFETY: nitriles toxic; NH3; strong acids/bases — standard precautions
20. REPRESENTATIVE_SCOPE: alkyl/aryl nitriles; α,β-unsaturated nitriles; malononitrile derivatives
21. HISTORICAL_NOTE: standard nitrile degradation since 19th c.; Strecker synthesis uses nitrile intermediates
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: nitrile → acid route in synthesis; acrylonitrile → acrylamide/acrylic acid industrially; nitrilase enzymes in cyanide detoxification
23. RELATED_REACTIONS: RXN-000080 (partial hydrolysis to amide), RXN-000045 (amide formation)
24. RELATED_MECHANISMS: MECH-NitrileHydrolysis; addition–elimination on C≡N
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Ullmann's nitriles

### RXN-000047 — Acid-catalyzed hydration of ethene
1. RXN_ID: RXN-000047
2. NAME: Acid-catalyzed alkene hydration: ethene + water → ethanol
3. CLASSIFICATION: organic; addition; alkene chemistry
4. BALANCED_EQUATION: CH2=CH2 + H2O → CH3CH2OH   (H3PO4 or H2SO4 catalyst)
5. REACTANTS: 1 mol ethene; 1 mol water (steam)
6. PRODUCTS: 1 mol ethanol
7. CONDITIONS: concentrated H3PO4 on silica or H2SO4; ~300 °C, ~60–70 bar industrially (unverified); lab: dilute H2SO4/H3PO4 + HgSO4 for acetylene analog
8. SOLVENT: water/steam; acid catalyst on support
9. CATALYST_OR_INITIATOR: H3PO4/SiO2 (industrial), H2SO4 (lab), Hg2+ salts for acetylene hydration
10. TEMPERATURE: industrial ~250–300 °C (unverified)
11. PRESSURE: ~60–70 bar industrial to keep ethene dissolved/reactive (unverified)
12. MECHANISM_LINK: MECH-AcidHydration (protonation → carbocation/oxocarbenium → water capture → deprotonation; established)
13. KINETICS: first order in alkene (protonation rate-limiting); equilibrium-limited — high P needed
14. THERMODYNAMICS: mildly exothermic but equilibrium unfavorable in gas phase → pressure/temperature chosen for liquid-phase contact; K modest (unverified)
15. SELECTIVITY: Markovnikov OH placement (2° carbocation for propene → 2-propanol); rearrangements possible for unsymmetrical alkenes
16. YIELD: industrial ethanol ~95%+ selectivity (unverified); equilibrium conversion limited per pass
17. SIDE_REACTIONS: alkene polymerization at high T/acid; ether formation (diethyl ether) minor; isomerization of product alkene
18. LIMITATIONS: equilibrium-limited; only works well for ethene/propene; higher alkenes give mixtures + rearrangement
19. SAFETY: conc. H2SO4 corrosive; high P; ethanol flammable — standard precautions
20. REPRESENTATIVE_SCOPE: ethene → ethanol (industrial), propene → 2-propanol, isobutene → tert-butanol
21. HISTORICAL_NOTE: industrial ethene hydration (Union Carbide/Taylor process 1947+) — landmark petrochemical process
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ethanol fuel/chemical feedstock; acetaldehyde via acetylene hydration (older route); enzymatic hydration rare (fumarase adds water to fumarate — see biochem file)
23. RELATED_REACTIONS: RXN-000052 (hydroboration anti-Markovnikov), RXN-000040 (reverse E1 dehydration)
24. RELATED_MECHANISMS: MECH-AcidHydration; carbocation stability; Markovnikov rule origin
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Ullmann's ethanol manufacture

### RXN-000048 — Markovnikov addition of HBr to propene
1. RXN_ID: RXN-000048
2. NAME: Electrophilic addition of HBr to propene (Markovnikov): → 2-bromopropane
3. CLASSIFICATION: organic; addition; alkene chemistry
4. BALANCED_EQUATION: CH2=CHCH3 + HBr → CH3CHBrCH3   (2-bromopropane)
5. REACTANTS: 1 mol propene; 1 mol HBr
6. PRODUCTS: 1 mol 2-bromopropane
7. CONDITIONS: anhydrous HBr gas or conc. HBr solution; no peroxide; ambient to reflux (unverified)
8. SOLVENT: acetic acid, or neat HBr/propene gas-phase
9. CATALYST_OR_INITIATOR: none needed (HBr self-initiates); radical path only with peroxide + light (anti-Markovnikov, RXN-000049)
10. TEMPERATURE: ambient typical; gas-phase industrially higher (unverified)
11. PRESSURE: ~1 atm lab; pressurized industrial (unverified)
12. MECHANISM_LINK: MECH-ElectrophilicAddition (protonation → 2° carbocation → Br− capture; Markovnikov)
13. KINETICS: second order overall — rate = k[alkene][HBr]; carbocation stability controls regioselectivity
14. THERMODYNAMICS: strongly exothermic; essentially irreversible
15. SELECTIVITY: Markovnikov 2-bromopropane major (~90%+ for propene, unverified exact); rearranged products for unsymmetrical acyclic alkenes minor
16. YIELD: high (not isolated yield, unverified)
17. SIDE_REACTIONS: carbocation rearrangement for higher alkenes; polymerization at high T; peroxide contamination flips to anti-Mark selectivity
18. LIMITATIONS: only reliable for simple alkenes; conjugated dienes give 1,2/1,4 mixtures
19. SAFETY: HBr corrosive/toxic gas; alkene flammable — standard precautions
20. REPRESENTATIVE_SCOPE: propene, isobutene → tert-butyl bromide, styrene → 1-bromo-1-phenylethane (benzylic)
21. HISTORICAL_NOTE: Markovnikov rule 1869/1870 from addition orientation observations
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: alkyl bromide synthesis; HBr addition to alkenes foundational in petroleum chemistry (unverified industrial share)
23. RELATED_REACTIONS: RXN-000049 (peroxide anti-Markovnikov), RXN-000050 (Br2 addition)
24. RELATED_MECHANISMS: MECH-ElectrophilicAddition; carbocation rearrangement; MECH-RadicalAddition (peroxide effect, Kharasch)
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D017/D019

### RXN-000049 — Anti-Markovnikov HBr addition (peroxide effect)
1. RXN_ID: RXN-000049
2. NAME: Radical addition of HBr to propene (peroxide effect): → 1-bromopropane
3. CLASSIFICATION: organic; addition; radical chemistry
4. BALANCED_EQUATION: CH2=CHCH3 + HBr →(peroxide, hν) CH3CH2CH2Br   (1-bromopropane)
5. REACTANTS: 1 mol propene; 1 mol HBr; catalytic peroxide (ROOR)
6. PRODUCTS: 1 mol 1-bromopropane
7. CONDITIONS: peroxide initiator + light/heat; anti-Markovnikov orientation
8. SOLVENT: inert solvent or neat; O2 must be excluded? (trace O2 retards/inhibits — unverified detail)
9. CATALYST_OR_INITIATOR: organic peroxide or AIBN; hv or Δ
10. TEMPERATURE: ambient to ~50 °C (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-RadicalAddition (Kharasch peroxide effect: Br· adds to less-substituted carbon → more stable carbon radical)
13. KINETICS: chain radical mechanism; propagation fast; Br· selectivity for terminal C gives anti-Mark orientation
14. THERMODYNAMICS: exothermic; radical chain driven
15. SELECTIVITY: anti-Markovnikov for HBr only — HCl/HI do NOT show peroxide effect (H–Cl bond too strong, HI chain too slow)
16. YIELD: high for terminal alkenes (not isolated yield, unverified)
17. SIDE_REACTIONS: radical oligomerization; Br2 formation if HBr oxidized; polymerization with conjugated dienes
18. LIMITATIONS: only HBr; only terminal/simple alkenes cleanly; oxygen inhibition; anti-Mark not universal (internal alkenes give mixtures)
19. SAFETY: HBr corrosive; peroxides shock-sensitive; radicals — standard precautions
20. REPRESENTATIVE_SCOPE: terminal alkenes (1-alkenes) → primary bromides; industrially important for linear alkyl bromides
21. HISTORICAL_NOTE: Kharasch & Mayo 1933 discovery; first recognized radical chain addition
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: primary alkyl bromide production; demonstrates radical vs ionic pathways
23. RELATED_REACTIONS: RXN-000048 (ionic contrast), RXN-000071 (radical chlorination)
24. RELATED_MECHANISMS: MECH-RadicalAddition; radical chain kinetics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D063 radical chemistry; Kharasch–Mayo 1933 JACS

### RXN-000050 — Bromine addition to ethene
1. RXN_ID: RXN-000050
2. NAME: Electrophilic addition of Br2 to ethene: → 1,2-dibromoethane
3. CLASSIFICATION: organic; addition; halogenation
4. BALANCED_EQUATION: CH2=CH2 + Br2 → BrCH2CH2Br   (C2H4Br2 balanced)
5. REACTANTS: 1 mol ethene; 1 mol Br2 (in CCl4 or CH2Cl2)
6. PRODUCTS: 1 mol 1,2-dibromoethane
7. CONDITIONS: Br2 solution in inert solvent; decolorization indicates reaction; ambient (unverified)
8. SOLVENT: CCl4 (classic), CH2Cl2, or acetic acid
9. CATALYST_OR_INITIATOR: none; Br2 self-electrophilic via polarization/Br3− formation
10. TEMPERATURE: ambient typical
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-ElectrophilicAddition (bromonium ion intermediate → anti opening; established)
13. KINETICS: second order — rate = k[alkene][Br2]; bromonium formation rate-limiting
14. THERMODYNAMICS: exothermic; irreversible
15. SELECTIVITY: anti addition (trans-diaxial/diequatorial opening of bromonium); no rearrangement (bromonium blocks carbocation)
16. YIELD: quantitative decolorization (not isolated yield, unverified)
17. SIDE_REACTIONS: ionic strength/solvent affects rate (added salts accelerate — unverified detail); with alkenes bearing allylic H, allylic bromination competes under radical conditions only
18. LIMITATIONS: Br2 handling; solvent choice affects rate not selectivity
19. SAFETY: Br2 severe burns/toxic vapor; CCl4 carcinogen — modern labs substitute CH2Cl2; ethene flammable
20. REPRESENTATIVE_SCOPE: all alkenes → vicinal dibromides; diagnostic test for unsaturation (bromine water)
21. HISTORICAL_NOTE: bromine addition classic since 19th c.; bromonium mechanism established by Roberts (1950s isotope/kinetic studies)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: 1,2-dibromoethane historical lead scavenger in gasoline (phased out); analytical unsaturation test; halogen addition fundamental
23. RELATED_REACTIONS: RXN-000048 (HX addition), RXN-000051 (halohydrin with water)
24. RELATED_MECHANISMS: MECH-ElectrophilicAddition; bromonium/halonium ion; anti stereochemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D017/D018

### RXN-000051 — Halohydrin formation (Cl2 + H2O to ethene)
1. RXN_ID: RXN-000051
2. NAME: Halohydrin formation: ethene + Cl2/H2O → 2-chloroethanol + HCl
3. CLASSIFICATION: organic; addition; halohydrin chemistry
4. BALANCED_EQUATION: CH2=CH2 + Cl2 + H2O → ClCH2CH2OH + HCl
5. REACTANTS: 1 mol ethene; 1 mol Cl2; 1 mol H2O
6. PRODUCTS: 1 mol 2-chloroethanol; 1 mol HCl
7. CONDITIONS: aqueous Cl2 (chlorine water); ambient; industrial propylene chlorohydrin ~40–60 °C, ~7 bar (unverified)
8. SOLVENT: water
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: ambient lab; industrial propylene process heated/pressurized (unverified)
11. PRESSURE: ~1 atm lab; ~7 bar industrial (unverified)
12. MECHANISM_LINK: MECH-ElectrophilicAddition (chloronium ion → H2O opens at more substituted C → anti halohydrin)
13. KINETICS: second order in alkene/chlorine; regioselectivity follows Markovnikov for OH
14. THERMODYNAMICS: exothermic; HCl byproduct
15. SELECTIVITY: anti addition; OH to more substituted carbon (Markovnikov-like); rearrangement-free via chloronium
16. YIELD: industrial propylene chlorohydrin high (unverified); lab qualitative
17. SIDE_REACTIONS: dichloride byproduct (Cl2 adds twice); HCl corrosion; chlorinated byproducts
18. LIMITATIONS: requires aqueous Cl2 handling; industrial process has dichloropropane/byproduct management
19. SAFETY: Cl2 toxic; HCl corrosive; 2-chloroethanol toxic — standard precautions
20. REPRESENTATIVE_SCOPE: propene → 1-chloro-2-propanol (propylene chlorohydrin → propylene oxide route); ethene → ethylene chlorohydrin
21. HISTORICAL_NOTE: propylene chlorohydrin process for propylene oxide since 1910s–40s; still major PO route with HPPO competing
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: propylene oxide manufacture (polyols, detergents); ethylene chlorohydrin for ethylene oxide historically
23. RELATED_REACTIONS: RXN-000050 (Br2 analog), RXN-000055 (epoxidation alternative)
24. RELATED_MECHANISMS: MECH-ElectrophilicAddition; chloronium ion; regioselective water opening
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Ullmann's propylene oxide

### RXN-000052 — Hydroboration–oxidation of propene
1. RXN_ID: RXN-000052
2. NAME: Hydroboration–oxidation: propene → 1-propanol (anti-Markovnikov hydration)
3. CLASSIFICATION: organic; addition; organoborane chemistry
4. BALANCED_EQUATION: CH2=CHCH3 + BH3·THF (then H2O2, NaOH) → CH3CH2CH2OH + boric acid byproducts
   net for alkene: C3H6 + H2O → C3H8O
5. REACTANTS: 1 mol propene; 1 mol BH3 equivalent (or 1/3 B2H6); then H2O2 + NaOH
6. PRODUCTS: 1 mol 1-propanol; boric acid/borate salts
7. CONDITIONS: BH3·THF or 9-BBN at 0–25 °C; oxidation step H2O2/NaOH ~0–25 °C (unverified)
8. SOLVENT: THF (hydroboration); aqueous base (oxidation)
9. CATALYST_OR_INITIATOR: none; hydroboration spontaneous, oxidation base-assisted
10. TEMPERATURE: 0–25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Hydroboration (concerted syn B–H addition via 4-center TS; boron to less substituted C); oxidation = MECH-BoraneOxidation (H2O2/NaOH replaces B with OH retention)
13. KINETICS: hydroboration fast, regioselective (B → less hindered C); oxidation fast
14. THERMODYNAMICS: overall hydration favorable; B–O bond formation drives oxidation step
15. SELECTIVITY: anti-Markovnikov OH; syn addition of B and H; oxidation retains C–B stereochemistry → net syn hydration
16. YIELD: high for terminal alkenes (not isolated yield, unverified); sterically hindered alkenes slower with BH3, 9-BBN more selective
17. SIDE_REACTIONS: over-hydroboration to trialkylborane with excess alkene; oxidation of other oxidizable groups by H2O2
18. LIMITATIONS: boranes air/moisture sensitive; H2O2 oxidation needs base; not for acid-sensitive substrates
19. SAFETY: BH3 pyrophoric/toxic; H2O2 oxidizer; THF flammable — standard precautions
20. REPRESENTATIVE_SCOPE: terminal alkenes → primary alcohols; cyclic alkenes → trans/cis diols via dihydroboration; 9-BBN for selectivity
21. HISTORICAL_NOTE: Brown hydroboration (1950s–60s, Nobel 1979); became standard anti-Mark hydration
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: regioselective alcohol synthesis; organoboranes in Suzuki coupling (see MECH-Suzuki); asymmetric hydroboration research
23. RELATED_REACTIONS: RXN-000047 (acid hydration Markovnikov), RXN-000040 (dehydration reverse)
24. RELATED_MECHANISMS: MECH-Hydroboration; MECH-BoraneOxidation; Suzuki coupling uses organoboranes
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019/D064 asymmetric; Brown Nobel lecture

### RXN-000053 — Catalytic hydrogenation of ethene
1. RXN_ID: RXN-000053
2. NAME: Heterogeneous catalytic hydrogenation: ethene + H2 → ethane
3. CLASSIFICATION: organic; reduction; heterogeneous catalysis
4. BALANCED_EQUATION: CH2=CH2 + H2 → CH3CH3   (Pd/C typical)
5. REACTANTS: 1 mol ethene; 1 mol H2
6. PRODUCTS: 1 mol ethane
7. CONDITIONS: H2 (1–4 bar typical lab), Pd/C or PtO2 or Ni; solvent EtOH/EtOAc/hexane (unverified)
8. SOLVENT: ethanol, ethyl acetate, or hexane; neat possible
9. CATALYST_OR_INITIATOR: Pd/C (5–10 wt%), PtO2 (Adams), Raney Ni
10. TEMPERATURE: ambient to ~50 °C (unverified)
11. PRESSURE: ~1–4 bar H2 (unverified)
12. MECHANISM_LINK: MECH-CatalyticHydrogenation (H2 dissociative adsorption → surface H atoms add to adsorbed alkene → alkane desorption; Horiuti–Polanyi mechanism)
13. KINETICS: rate depends on H2 pressure, catalyst surface, alkene adsorption; zero/first order regimes
14. THERMODYNAMICS: strongly exothermic (ΔH ≈ −136 kJ/mol ethene, unverified exact); essentially irreversible at ambient
15. SELECTIVITY: syn addition (both H same face); chemoselective for C=C over many groups; Lindlar catalyst gives cis-alkene stopping point (RXN-000054)
16. YIELD: quantitative with excess H2/catalyst (not isolated yield, unverified)
17. SIDE_REACTIONS: over-reduction of sensitive groups (benzyl ethers hydrogenolyze, C–S cleaves); catalyst poisoning by S/N compounds
18. LIMITATIONS: catalyst cost/recovery; functional-group tolerance issues; mass-transfer in slurries
19. SAFETY: H2 flammable (4–75% air); Pd/C pyrophoric when dry; pressurized gas handling — standard precautions
20. REPRESENTATIVE_SCOPE: alkenes → alkanes; alkynes → alkenes (Lindlar) or alkanes (full); nitro → amine (with care), benzyl groups → debenzylation
21. HISTORICAL_NOTE: Sabatier hydrogenation (Nobel 1912); industrial hydrogenation since early 20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICENCE: margarine/fat hydrogenation; fine chemicals; asymmetric hydrogenation (Noyori, Knowles — Nobel 2001) under MECH-AsymmetricHydrogenation
23. RELATED_REACTIONS: RXN-000054 (Lindlar selective), RXN-000077 (chemical reduction alternative)
24. RELATED_MECHANISMS: MECH-CatalyticHydrogenation; Horiuti–Polanyi; asymmetric variants
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019/D064/D067 organometallic catalysis

### RXN-000054 — Lindlar reduction of acetylene
1. RXN_ID: RXN-000054
2. NAME: Lindlar catalytic reduction: acetylene → ethene (cis selective)
3. CLASSIFICATION: organic; reduction; selective heterogeneous catalysis
4. BALANCED_EQUATION: C2H2 + H2 →(Lindlar) CH2=CH2   (cis addition; stops at alkene)
5. REACTANTS: 1 mol acetylene; 1 mol H2
6. PRODUCTS: 1 mol ethene
7. CONDITIONS: Lindlar catalyst = Pd/CaCO3 poisoned with Pb(OAc)2 + quinoline; ~1 atm H2, ambient (unverified)
8. SOLVENT: ethanol, hexane, or neat gas
9. CATALYST_OR_INITIATOR: Lindlar Pd/CaCO3/Pb(OAc)2/quinoline
10. TEMPERATURE: ambient typical (unverified)
11. PRESSURE: ~1 atm H2
12. MECHANISM_LINK: MECH-CatalyticHydrogenation variant — poisoned Pd surface lowers alkene adsorption so alkene desorbs before further hydrogenation
13. KINETICS: alkynes adsorb/activate faster than alkenes on Pd → selective partial reduction; poisoning reduces alkene binding
14. THERMODYNAMICS: first hydrogenation step favorable; second step suppressed by catalyst poisoning + product desorption
15. SELECTIVITY: cis (syn) addition → Z-alkene; internal alkynes → cis/Z alkenes selectively
16. YIELD: high for terminal/internal alkynes (not isolated yield, unverified)
17. SIDE_REACTIONS: over-reduction if catalyst unpoisoned or H2 excess; isomerization to trans minor (unverified)
18. LIMITATIONS: catalyst preparation variability affects selectivity; cannot reduce isolated C=C (chemoselective for C≡C)
19. SAFETY: acetylene unstable under pressure (polymerization/acetylide risk); H2 flammable; Pd handling — standard precautions
20. REPRESENTATIVE_SCOPE: alkynes → cis-alkenes; used before full hydrogenation or for stereodefined alkenes
21. HISTORICAL_NOTE: Lindlar catalyst 1952 (Lindlar, working with Reppe group); Nobel-adjacent era alkyne chemistry
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: selective alkyne semi-hydrogenation; niche in fine chemical synthesis; alternatives: Ni2B (P-2), Wilkinson homogeneous catalysts
23. RELATED_REACTIONS: RXN-000053 (full hydrogenation contrast)
24. RELATED_MECHANISMS: MECH-CatalyticHydrogenation; surface poisoning chemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Reppe alkyne chemistry history

### RXN-000055 — Epoxidation of ethene with peracid
1. RXN_ID: RXN-000055
2. NAME: Peracid epoxidation: ethene + peroxyacid → ethylene oxide + carboxylic acid
3. CLASSIFICATION: organic; oxidation; epoxide synthesis
4. BALANCED_EQUATION: CH2=CH2 + RCO3H → C2H4O (oxirane) + RCO2H
   example: CH2=CH2 + C6H5CO3H → C2H4O + C6H5CO2H
5. REACTANTS: 1 mol ethene; 1 mol peracid (mCPBA or perbenzoic acid)
6. PRODUCTS: 1 mol ethylene oxide; 1 mol carboxylic acid (m-chlorobenzoic acid for mCPBA)
7. CONDITIONS: CH2Cl2 or CHCl3 solvent; 0–25 °C typical (unverified); mCPBA standard lab reagent
8. SOLVENT: CH2Cl2, CHCl3, or benzene (classic, now avoided), toluene
9. CATALYST_OR_INITIATOR: none; peracid is stoichiometric oxidant
10. TEMPERATURE: 0–25 °C typical (unverified)
11. PRESSURE: ~1 atm; ethylene oxide bp 10.7 °C — sealed/cold handling for gas alkene
12. MECHANISM_LINK: MECH-Epoxidation (concerted "butterfly" transition state; O-atom transfer; syn stereospecific)
13. KINETICS: second order — rate = k[alkene][peracid]; electron-rich alkenes faster; stereospecific syn
14. THERMODYNAMICS: exothermic; peracid O–O bond cleavage drives; essentially irreversible
15. SELECTIVITY: syn epoxidation — alkene geometry preserved in epoxide (cis-alkene → cis-epoxide); chemoselective for electron-rich C=C
16. YIELD: high for simple alkenes (not isolated yield, unverified); sensitive groups (amines, sulfides) compete for oxidant
17. SIDE_REACTIONS: Baeyer–Villiger oxidation of ketones if present; amine N-oxidation; over-oxidation of electron-rich alkenes slow
18. LIMITATIONS: peracid handling (shock-sensitive when concentrated); acid-sensitive substrates may rearrange epoxide
19. SAFETY: mCPBA explosive when dry/concentrated; peracids oxidize; ethylene oxide flammable/carcinogen — standard precautions
20. REPRESENTATIVE_SCOPE: alkenes → epoxides; propene → propylene oxide (with care); cyclohexene → cyclohexene oxide; enones need H2O2/base (Weitz–Scheffer) instead
21. HISTORICAL_NOTE: Prilezhaev epoxidation (1909); Baeyer–Villiger context; mCPBA standard since 1970s–80s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: epoxide synthesis for ring-opening chemistry; propylene oxide via chlorohydrin/HPPO industrially (peracid route niche); enzymatic epoxidation (monooxygenases) biological analog
23. RELATED_REACTIONS: RXN-000051 (chlorohydrin route), RXN-000074 (Baeyer–Villiger different oxidation)
24. RELATED_MECHANISMS: MECH-Epoxidation butterfly TS; MECH-BaeyerVilliger (competing O-insertion)
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; peracid chemistry reviews

### RXN-000056 — Ozonolysis of 2-butene
1. RXN_ID: RXN-000056
2. NAME: Ozonolysis of cis/trans-2-butene → 2 acetaldehyde (reductive workup)
3. CLASSIFICATION: organic; oxidative cleavage; alkene structure determination
4. BALANCED_EQUATION: CH3CH=CHCH3 + O3 → C4H8O3 (1,2,4-trioxolane ozonide);
   reductive workup (Me2S): C4H8O3 + (CH3)2S → 2 CH3CHO + (CH3)2SO
   net: C4H8 + O3 + (CH3)2S → 2 C2H4O + (CH3)2SO  (atoms and charge balance)
5. REACTANTS: 1 mol 2-butene; 1 mol O3 (generated in situ); reductant workup (Zn/AcOH or Me2S)
6. PRODUCTS: 2 mol acetaldehyde
7. CONDITIONS: O3/O2 gas bubbled through alkene solution at −78 °C (unverified); warm to decompose ozonide; reductive workup
8. SOLVENT: CH2Cl2 or CHCl3 typical
9. CATALYST_OR_INITIATOR: ozone generator; no catalyst
10. TEMPERATURE: −78 °C for ozonide formation (dry ice/acetone); workup ambient (unverified)
11. PRESSURE: ~1 atm O3/O2 stream
12. MECHANISM_LINK: MECH-Ozonolysis (1,3-dipolar cycloaddition → primary ozonide → carbonyl oxide + carbonyl → ozonide; reductive cleavage to carbonyls)
13. KINETICS: cycloaddition fast; ozonide formation; reductive workup determines product set
14. THERMODYNAMICS: oxidative cleavage strongly favorable; workup choice decides aldehyde vs carboxylic acid products
15. SELECTIVITY: cleavage at C=C; each alkene carbon → carbonyl; terminal =CH2 → formaldehyde; reductive workup → aldehydes, oxidative → acids
16. YIELD: quantitative cleavage (not isolated yield, unverified); yields depend on workup/conditions
17. SIDE_REACTIONS: oxidative workup (H2O2) over-oxidizes aldehydes to acids; polymerization of carbonyl oxide possible; ozonides explosive if isolated dry
18. LIMITATIONS: O3 toxic; ozonides shock-sensitive; only for isolated C=C (conjugated systems cleave too)
19. SAFETY: O3 toxic oxidizer; ozonides explosive; CH2Cl2 concerns — standard precautions
20. REPRESENTATIVE_SCOPE: acyclic alkenes → carbonyl fragments (structure proof); cycloalkenes → dialdehydes/dicarbonyls; used in synthesis (e.g., vitamin routes)
21. HISTORICAL_NOTE: ozonolysis discovered by Schönbein (1840); Criegee mechanism 1953; standard analytical method
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: alkene structure determination; fine-chemical synthesis; rubber analysis; biological ozone reactions (lung damage chemistry)
23. RELATED_REACTIONS: RXN-000057 (pericyclic cycloaddition first step), RXN-000050 (alternative alkene cleavage via Br2/H2O)
24. RELATED_MECHANISMS: MECH-Ozonolysis; 1,3-dipolar cycloaddition; carbonyl oxide
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D027; Criegee 1953 Angew. Chem.

### RXN-000057 — Diels–Alder: butadiene + ethene
1. RXN_ID: RXN-000057
2. NAME: Diels–Alder cycloaddition: 1,3-butadiene + ethene → cyclohexene
3. CLASSIFICATION: organic; pericyclic; cycloaddition
4. BALANCED_EQUATION: CH2=CH–CH=CH2 + CH2=CH2 → cyclohexene (C6H10)
   (C4H6 + C2H4 = C6H10 ✓)
5. REACTANTS: 1 mol 1,3-butadiene; 1 mol ethene (dienophile — weak, needs forcing)
6. PRODUCTS: 1 mol cyclohexene
7. CONDITIONS: heat required (~150–200 °C for unactivated ethene, unverified); pressure helps gas-phase; activated dienophiles (maleic anhydride) react at lower T
8. SOLVENT: neat or high-boiling solvent; often no solvent for activated pairs
9. CATALYST_OR_INITIATOR: none (thermal pericyclic); Lewis acids accelerate polar DA variants (unverified)
10. TEMPERATURE: ~150–200 °C for ethene + butadiene (unverified); ~25–100 °C for activated dienophiles
11. PRESSURE: autogenous/pressurized for gaseous reactants (unverified)
12. MECHANISM_LINK: MECH-DielsAlder (concerted suprafacial [4+2]; two new σ bonds form simultaneously; cyclic TS)
13. KINETICS: second order overall — rate = k[diene][dienophile]; substituents accelerate via FMO lowering of LUMO(dienophile)/raising HOMO(diene)
14. THERMODYNAMICS: exothermic (two π bonds → two σ + one π retained); equilibrium driven by heat removal; irreversible for most cases
15. SELECTIVITY: suprafacial-suprafacial → stereospecific (cis dienophile substituents → cis product); endo rule (kinetic, secondary orbital overlap); regioselectivity predictable by FMO
16. YIELD: low for ethene + butadiene (unactivated); high for activated pairs (maleic anhydride etc., unverified)
17. SIDE_REACTIONS: diene polymerization at high T; [2+2] forbidden thermally; retro-DA at high T for strained products
18. LIMITATIONS: needs electron-poor dienophile + electron-rich diene (normal electron demand); unactivated pairs need forcing conditions; s-cis diene conformation required
19. SAFETY: flammable gases; high T/pressure — standard precautions; no special hazards for activated pairs
20. REPRESENTATIVE_SCOPE: cyclic dienes (cyclopentadiene) extremely reactive; hetero-DA variants (aza-, oxo-); intramolecular DA powerful in synthesis
21. HISTORICAL_NOTE: Diels & Alder 1928 (Nobel 1950); cornerstone of modern synthesis; Woodward's reserpine/strychnine syntheses exploited it
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: steroids/terpenes biosynthesis is enzymatic DA-like (e.g., solanapyrone? actually many natural products use DA); synthetic routes to norbornene, steroids, insect pheromones
23. RELATED_REACTIONS: RXN-000058 (activated dienophile example), RXN-000056 (first cycloaddition step mechanistically related)
24. RELATED_MECHANISMS: MECH-DielsAlder; FMO theory; endo/exo stereochemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D017/D027; Woodward Nobel lecture; Fleming "Pericyclic Reactions"

### RXN-000058 — Diels–Alder: butadiene + maleic anhydride
1. RXN_ID: RXN-000058
2. NAME: Diels–Alder with activated dienophile: butadiene + maleic anhydride → 1,2,3,6-tetrahydrophthalic anhydride
3. CLASSIFICATION: organic; pericyclic; cycloaddition (activated example)
4. BALANCED_EQUATION: CH2=CH–CH=CH2 + C4H2O3 (maleic anhydride) → C8H8O3
5. REACTANTS: 1 mol 1,3-butadiene; 1 mol maleic anhydride
6. PRODUCTS: 1 mol cis-1,2,3,6-tetrahydrophthalic anhydride (carbic anhydride)
7. CONDITIONS: maleic anhydride melts ~52 °C; reaction often neat at ~100–120 °C or in toluene/xylene reflux (unverified); endo adduct kinetic product
8. SOLVENT: neat or toluene/xylene
9. CATALYST_OR_INITIATOR: none (thermal); Lewis acid (AlCl3, BF3·Et2O) accelerates and improves endo selectivity (unverified)
10. TEMPERATURE: ~100–150 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-DielsAlder — normal electron demand: HOMO(butadiene)/LUMO(maleic anhydride); endo TS favored kinetically
13. KINETICS: fast for activated pair; endo/exo ratio kinetic (~endo major initially, unverified ratio); exo thermodynamically more stable for some systems
14. THERMODYNAMICS: exothermic; endo kinetic vs exo thermodynamic distinction classic
15. SELECTIVITY: cis ring fusion fixed; endo rule gives endo adduct as kinetic major; subsequent isomerization → exo possible at high T
16. YIELD: high (70–95% class for this classic prep, unverified exact)
17. SIDE_REACTIONS: exo adduct formation; retro-DA at high T; polymerization minor
18. LIMITATIONS: product anhydride hydrolyzes easily (handle dry); endo/exo mixture needs separation if pure isomer needed
19. SAFETY: maleic anhydride irritant/sensitizer; flammable solvents — standard precautions
20. REPRESENTATIVE_SCOPE: maleic anhydride, acrylates, acrolein, quinones as dienophiles; cyclopentadiene + maleic anhydride → norbornene-5,6-dicarboxylic anhydride (carbic anhydride classic)
21. HISTORICAL_NOTE: classic undergraduate DA experiment (cyclopentadiene + maleic anhydride); textbook proof of endo rule
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: model for steroid synthesis; fine-chemical building blocks; demonstrates FMO-predictable reactivity
23. RELATED_REACTIONS: RXN-000057 (parent DA), RXN-000055 (oxidation chemistry of anhydride possible)
24. RELATED_MECHANISMS: MECH-DielsAlder; endo/exo analysis; FMO
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D018/D027; Fleming pericyclic textbook

### RXN-000059 — Aldol addition (acetaldehyde self-condensation)
1. RXN_ID: RXN-000059
2. NAME: Aldol addition: 2 acetaldehyde → 3-hydroxybutanal
3. CLASSIFICATION: organic; carbonyl condensation; enolate chemistry
4. BALANCED_EQUATION: 2 CH3CHO → CH3CH(OH)CH2CHO   (C4H8O2; atoms balance)
5. REACTANTS: 2 mol acetaldehyde
6. PRODUCTS: 1 mol 3-hydroxybutanal (aldol)
7. CONDITIONS: dilute NaOH or Ba(OH)2 (classic); ~10–25 °C (unverified); concentrated base favors dehydration instead
8. SOLVENT: water/ethanol
9. CATALYST_OR_INITIATOR: NaOH, Ba(OH)2, or piperidine (organocatalytic variant)
10. TEMPERATURE: low T favors aldol addition; higher T + strong base → dehydration (RXN-000060)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-AldolAddition (enolate formation → nucleophilic attack on second aldehyde C=O → alkoxide protonated)
13. KINETICS: rate = k[CH3CHO]²[base] roughly; enolate concentration tiny but reactive; dehydration follows
14. THERMODYNAMICS: C–C bond formation favorable; β-hydroxy carbonyl stable at low T; dehydration → α,β-unsaturated favorable with heat/base
15. SELECTIVITY: self-condensation for identical aldehydes; crossed aldol needs one non-enolizable partner (e.g., benzaldehyde) for selectivity
16. YIELD: moderate for self-condensation (equilibrium + side reactions); "not reported (unverified)" as isolated yield
17. SIDE_REACTIONS: dehydration to crotonaldehyde (RXN-000060); retro-aldol; polymerization of acetaldehyde (paraldehyde formation acid-catalyzed)
18. LIMITATIONS: equilibrium-limited; self-condensation gives single product but yield modest; ketones less reactive (steric)
19. SAFETY: acetaldehyde flammable/toxic; NaOH corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: aldehydes with α-H; formaldehyde (no α-H) → hydroxymethylation only; intramolecular → cyclic aldols
21. HISTORICAL_NOTE: Wurtz 1872 aldol reaction; Claisen variants; named for "aldehyde-alcohol" product
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: C–C bond-forming workhorse in synthesis; biological aldolases (Class I Schiff-base, Class II Zn2+) — see MECH-Aldolase
23. RELATED_REACTIONS: RXN-000060 (condensation/dehydration), RXN-000061 (Claisen ester analog)
24. RELATED_MECHANISMS: MECH-AldolAddition; enolate chemistry; crossed-aldol selectivity
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019/D031 biochemistry (aldolases)

### RXN-000060 — Aldol condensation (dehydration of aldol product)
1. RXN_ID: RXN-000060
2. NAME: Aldol condensation: 2 acetaldehyde → crotonaldehyde + water
3. CLASSIFICATION: organic; condensation; enone synthesis
4. BALANCED_EQUATION: 2 CH3CHO → CH3CH=CHCHO + H2O   (C4H8O2 → C4H6O + H2O ✓)
5. REACTANTS: 2 mol acetaldehyde
6. PRODUCTS: 1 mol crotonaldehyde (2-butenal); 1 mol water
7. CONDITIONS: stronger base (NaOH aq, or Ba(OH)2) + heat; often driven by distillation of product (unverified)
8. SOLVENT: water/ethanol
9. CATALYST_OR_INITIATOR: NaOH or Ba(OH)2; acid-catalyzed variant possible
10. TEMPERATURE: ~60–100 °C or reflux (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-AldolCondensation (aldol addition then E1cb dehydration: OH leaves as water, α-H removed by base → conjugated enal)
13. KINETICS: dehydration rate-limiting; conjugated product thermodynamic sink; often follows addition rapidly at higher T
14. THERMODYNAMICS: conjugation (C=C–C=O) stabilizes product; water loss drives; effectively irreversible with heat
15. SELECTIVITY: E (trans) enal major for acyclic systems; crossed condensations need non-enolizable partner; intramolecular → cyclic enones (Robinson annulation component)
16. YIELD: moderate (not isolated yield, unverified); equilibrium considerations limit self-condensation
17. SIDE_REACTIONS: polymerization of enal product; retro-aldol at high dilution; Cannizzaro of formaldehyde analogs not applicable here
18. LIMITATIONS: ketone substrates sluggish; steric hindrance; product purification from catalyst
19. SAFETY: crotonaldehyde toxic/irritant; NaOH corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: aldehydes with α-H; benzaldehyde crossed → chalcone-type enones; cinnamaldehyde natural product analog
21. HISTORICAL_NOTE: aldol condensation central to early synthesis; Robinson annulation (1935) Nobel-winning application
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: enone synthesis; cinnamaldehyde (cinnamon flavor); Robinson annulation in steroid synthesis; biological aldol condensation rare (type II PKS uses different chemistry)
23. RELATED_REACTIONS: RXN-000059 (addition precursor), RXN-000040 (dehydration mechanistic parallel)
24. RELATED_MECHANISMS: MECH-AldolCondensation; E1cb; conjugation thermodynamics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019/D031; Robinson annulation literature

### RXN-000061 — Claisen condensation (ethyl acetate self-condensation)
1. RXN_ID: RXN-000061
2. NAME: Claisen condensation: 2 ethyl acetate → ethyl acetoacetate + ethanol
3. CLASSIFICATION: organic; carbonyl condensation; ester enolate chemistry
4. BALANCED_EQUATION: 2 CH3COOC2H5 → CH3COCH2COOC2H5 + C2H5OH
   (C8H16O4 → C6H10O3 + C2H6O ✓)
5. REACTANTS: 2 mol ethyl acetate
6. PRODUCTS: 1 mol ethyl acetoacetate (ethyl 3-oxobutanoate); 1 mol ethanol
7. CONDITIONS: NaOEt in EtOH (stoichiometric base needed — enolate of product deprotonates, pulling equilibrium); reflux ~78 °C (unverified)
8. SOLVENT: ethanol (solvent = alcohol component)
9. CATALYST_OR_INITIATOR: NaOEt stoichiometric (catalytic fails — product β-ketoester enolate sequesters base)
10. TEMPERATURE: reflux ~78 °C (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-ClaisenCondensation (ester enolate attacks second ester carbonyl → tetrahedral intermediate → EtO− leaves → β-ketoester enolate → protonation on workup)
13. KINETICS: slow; equilibrium driven by enolate formation of product (pKa ~11 β-ketoester vs EtOH ~16); requires stoichiometric base
14. THERMODYNAMICS: equilibrium unfavorable until product enolate forms — Le Chatelier pull; overall favorable with workup
15. SELECTIVITY: β-ketoester product; crossed Claisen needs one non-enolizable ester (e.g., benzoate + acetate); intramolecular → Dieckmann cyclization
16. YIELD: modest self-condensation yield (equilibrium-limited); "not reported (unverified)" as isolated yield
17. SIDE_REACTIONS: ketonic hydrolysis on workup (β-ketoester → acetone + ester); transesterification minor
18. LIMITATIONS: only esters with α-H on both partners; stoichiometric base generates EtOH waste; equilibrium ceiling
19. SAFETY: NaOEt pyrophoric when dry; EtOH flammable; ethyl acetoacetate irritant — standard precautions
20. REPRESENTATIVE_SCOPE: ethyl acetate classic; diethyl adipate → 2-carbethoxycyclopentanone (Dieckmann); aromatic esters crossed versions
21. HISTORICAL_NOTE: Claisen 1887; Dieckmann variant for rings; β-ketoester chemistry foundation
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: β-ketoester intermediates (malonic ester synthesis analog); acetoacetic ester classic synthesis teaching; industrial ethyl acetoacetate niche
23. RELATED_REACTIONS: RXN-000059 (aldol analog), RXN-000060 (dehydration of β-ketoester → crotonate)
24. RELATED_MECHANISMS: MECH-ClaisenCondensation; enolate stability; Dieckmann cyclization
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; acetoacetic ester synthesis literature

### RXN-000062 — Grignard reagent formation
1. RXN_ID: RXN-000062
2. NAME: Grignard reagent preparation: methyl iodide + Mg → methylmagnesium iodide
3. CLASSIFICATION: organic; organometallic synthesis; metal insertion
4. BALANCED_EQUATION: CH3I + Mg(s) → CH3MgI   (in dry ether; initiation requires activation)
5. REACTANTS: 1 mol methyl iodide; excess Mg turnings (stoichiometric excess typical)
6. PRODUCTS: 1 mol CH3MgI (in ether solution)
7. CONDITIONS: absolutely dry diethyl ether or THF; Mg activated (iodine crystal, heat, or stirring); initiation slow then exothermic (unverified details)
8. SOLVENT: diethyl ether (classic) or THF (faster initiation, higher bp)
9. CATALYST_OR_INITIATOR: trace I2 or heat activates Mg surface; moisture must be excluded absolutely
10. TEMPERATURE: initiation may need gentle warming (~30–40 °C); then exothermic (unverified)
11. PRESSURE: ~1 atm; ether flammable vapor
12. MECHANISM_LINK: MECH-GrignardFormation (radical surface mechanism proposed: Mg· electron transfer, R· + MgX· → RMgX; established overall, mechanism partly proposed)
13. KINETICS: induction period then autocatalytic; surface-area dependent; ether coordination essential
14. THERMODYNAMICS: highly exergonic Mg–C bond formation; ether solvation stabilizes reagent
15. SELECTIVITY: quantitative for alkyl/aryl/vinyl halides with Mg turnings; allylic rearrangements possible for unsymmetrical halides (unverified)
16. YIELD: near-quantitative titration (not isolated; reagent used in situ)
17. SIDE_REACTIONS: Wurtz-type coupling 2 RX + Mg → R–R + MgX2 (especially with iodides and heat); ether cleavage by Grignard at high T (industrial hazard); moisture → RH + Mg(OH)X
18. LIMITATIONS: moisture/oxygen sensitivity absolute; secondary/tertiary halides sluggish; alkyl fluorides unreactive
19. SAFETY: Grignards pyrophoric with water; ether flammable/peroxide-forming; Mg turnings — standard precautions; never quench with water
20. REPRESENTATIVE_SCOPE: RI/RBr/RCl + Mg in ether → RMgX; aryl/vinyl halides slower but workable; used in situ immediately
21. HISTORICAL_NOTE: Grignard 1900 (Nobel 1912); transformed organic synthesis; "Grignard reaction" generic term
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: carbonyl additions, CO2 carboxylation, epoxide openings — ubiquitous in synthesis; industrial scale limited by ether handling but used in fine chemicals
23. RELATED_REACTIONS: RXN-000063 (Grignard + aldehyde), RXN-000064 (Grignard + CO2)
24. RELATED_MECHANISMS: MECH-GrignardFormation; MECH-GrignardAddition (carbonyl attack)
25. STATUS_AND_EVIDENCE: established; surface mechanism partially proposed
26. REFERENCES_OR_CROSS_REFS: D016/D019; Grignard Nobel lecture

### RXN-000063 — Grignard addition to formaldehyde (primary alcohol synthesis)
1. RXN_ID: RXN-000063
2. NAME: Grignard reaction: methylmagnesium bromide + formaldehyde → ethanol (after workup)
3. CLASSIFICATION: organic; carbonyl addition; organometallic
4. BALANCED_EQUATION: CH3MgBr + CH2O → CH3CH2OMgBr ; then CH3CH2OMgBr + H2O → CH3CH2OH + MgBr(OH)
   net: CH3MgBr + CH2O + H2O → CH3CH2OH + MgBr(OH)  (overall: R–MgX adds R to CH2O → primary alcohol)
5. REACTANTS: 1 mol CH3MgBr; 1 mol formaldehyde (as paraformaldehyde or solution); acidic workup H3O+
6. PRODUCTS: 1 mol ethanol; magnesium salts
7. CONDITIONS: dry ether/THF; formaldehyde added to Grignard or vice versa at 0–25 °C; then NH4Cl or dilute HCl workup (unverified)
8. SOLVENT: diethyl ether or THF (anhydrous); aqueous workup after reaction
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: 0–25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-GrignardAddition (nucleophilic R− equivalent attacks carbonyl C; alkoxide Mg complex; acidic workup protonates alkoxide)
13. KINETICS: fast addition; workup controls isolation; overall quantitative for simple cases
14. THERMODYNAMICS: strongly exergonic C–C bond formation; alkoxide protonation drives workup
15. SELECTIVITY: formaldehyde → primary alcohol; other aldehydes → secondary; ketones → tertiary; ester chlorides add twice → tertiary alcohol
16. YIELD: high for simple Grignards (not isolated yield, unverified)
17. SIDE_REACTIONS: Grignard + water/CO2 impurities consume reagent (must exclude); formaldehyde polymerization; workup exotherm
18. LIMITATIONS: substrate must lack acidic protons (OH/NH/SH destroy Grignard); sterically hindered carbonyls slower
19. SAFETY: formaldehyde carcinogen; Grignard pyrophoric with water; ether flammable — standard precautions
20. REPRESENTATIVE_SCOPE: RMgX + HCHO → RCH2OH (chain extension by one C); industrial analog: formaldehyde + RMgX route to primary alcohols
21. HISTORICAL_NOTE: Grignard's own 1900 paper demonstrated CO2 and carbonyl additions; Nobel 1912
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: chain extension by one carbon; precursor to alcohols used in flavors/fragrances; industrial use limited by stoichiometric Mg
23. RELATED_REACTIONS: RXN-000064 (CO2 carboxylation), RXN-000062 (reagent prep)
24. RELATED_MECHANISMS: MECH-GrignardAddition; alkoxide formation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019

### RXN-000064 — Grignard carboxylation (CO2 → carboxylic acid)
1. RXN_ID: RXN-000064
2. NAME: Grignard reaction with CO2: methylmagnesium bromide → acetic acid (after workup)
3. CLASSIFICATION: organic; carbonyl addition; carboxylation
4. BALANCED_EQUATION: CH3MgBr + CO2 → CH3C(=O)OMgBr ; then CH3C(=O)OMgBr + H2O → CH3COOH + MgBr(OH)
   net: CH3MgBr + CO2 + H2O → CH3COOH + MgBr(OH)
5. REACTANTS: 1 mol CH3MgBr; 1 mol CO2 (dry ice or gas); acidic workup
6. PRODUCTS: 1 mol acetic acid; magnesium salts
7. CONDITIONS: dry ether; CO2 bubbled or added as solid CO2; then NH4Cl/dilute acid workup (unverified)
8. SOLVENT: diethyl ether or THF (anhydrous)
9. CATALYST_OR_INITIATOR: none
10. TEMPERATURE: 0–25 °C typical (unverified)
11. PRESSURE: ~1 atm CO2
12. MECHANISM_LINK: MECH-GrignardAddition variant — R− attacks CO2 carbon → carboxylate magnesium salt → acidic workup gives carboxylic acid
13. KINETICS: fast CO2 addition; workup determines acid form; quantitative overall
14. THERMODYNAMICS: strong driving force (C–C bond + carboxylate stabilization); workup neutralizes
15. SELECTIVITY: adds one carbon as COOH; works with alkyl/aryl/vinyl Grignards; no rearrangement typically
16. YIELD: high (not isolated yield, unverified)
17. SIDE_REACTIONS: atmospheric CO2/H2O must be excluded before quench; excess CO2 → no over-addition (unlike esters); workup exotherm
18. LIMITATIONS: same Grignard substrate restrictions (acidic H incompatible); CO2 purity matters
19. SAFETY: dry ice/CO2 handling; Grignard reactivity; acid workup exotherm — standard precautions
20. REPRESENTATIVE_SCOPE: RMgX + CO2 → RCOOH; homologation of halides to acids; aryl Grignards → aryl acids
21. HISTORICAL_NOTE: Grignard 1900 demonstrated CO2 addition — "carboxylation" became named reaction
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: one-carbon homologation; synthesis of arylacetic acids etc.; industrial niche (Grignard scale-up limited)
23. RELATED_REACTIONS: RXN-000063 (carbonyl addition contrast)
24. RELATED_MECHANISMS: MECH-GrignardAddition; carboxylate formation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019

### RXN-000065 — Wittig olefination
1. RXN_ID: RXN-000065
2. NAME: Wittig reaction: methylenetriphenylphosphorane + acetaldehyde → propene + triphenylphosphine oxide
3. CLASSIFICATION: organic; olefination; phosphorus ylide chemistry
4. BALANCED_EQUATION: Ph3P=CH2 + CH3CHO → CH2=CHCH3 + Ph3P=O
   (C19H17P + C2H4O → C3H6 + C18H15OP; atoms balance ✓)
5. REACTANTS: 1 mol ylide Ph3P=CH2; 1 mol acetaldehyde
6. PRODUCTS: 1 mol propene; 1 mol triphenylphosphine oxide (Ph3P=O)
7. CONDITIONS: dry THF or ether; ylide prepared from Ph3P + CH3Br then BuLi/NaHMDS; 0–25 °C typical (unverified)
8. SOLVENT: THF or diethyl ether (anhydrous)
9. CATALYST_OR_INITIATOR: none; strong base needed for ylide formation (BuLi, NaHMDS)
10. TEMPERATURE: −78 to 25 °C depending on ylide stability (unverified)
11. PRESSURE: ~1 atm; product alkene may be gas — collection care
12. MECHANISM_LINK: MECH-WittigReaction (nucleophilic ylide C attacks carbonyl → betaine → oxaphosphetane → syn elimination to alkene + Ph3P=O)
13. KINETICS: fast for stabilized ylides; unstabilized ylides slower, give more Z-selectivity issues
14. THERMODYNAMICS: driven by very strong P=O bond formation (ΔG ~ −120 kJ/mol class, unverified); essentially irreversible
15. SELECTIVITY: alkene geometry — unstabilized ylides → Z (cis) selective under kinetic conditions; stabilized (EWG) ylides → E (trans) selective; no rearrangement of carbon skeleton
16. YIELD: high for aldehydes/ketones (not isolated yield, unverified); aldehydes more reactive than ketones
17. SIDE_REACTIONS: ylide + water/CO2 consumes reagent; Wittig-Horner variant (phosphonate) gives E-selective; Schlosser modification for Z
18. LIMITATIONS: Ph3P=O byproduct waste (atom economy poor); ylide preparation air/moisture sensitive; α-branched carbonyls sluggish
19. SAFETY: BuLi pyrophoric; ylides moisture-sensitive; Ph3P odor/toxicity; THF flammable — standard precautions
20. REPRESENTATIVE_SCOPE: aldehydes + non-stabilized ylides → Z-alkenes; ketones + stabilized ylides → E-alkenes; homologation R2C=O → R2C=CHR′
21. HISTORICAL_NOTE: Wittig & Geissler 1953; Wittig Nobel 1979; became standard C=C forming method
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: fine-chemical alkene synthesis; vitamin A synthesis classic application; industrial scale limited by P waste
23. RELATED_REACTIONS: RXN-000047/48 (addition alternatives), RXN-000040 (elimination reverse conceptually)
24. RELATED_MECHANISMS: MECH-WittigReaction; betaine/oxaphosphetane; FMO-stabilized ylide analysis
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Wittig Nobel lecture; Carey/Sundberg

### RXN-000066 — Friedel–Crafts alkylation
1. RXN_ID: RXN-000066
2. NAME: Friedel–Crafts alkylation: benzene + methyl chloride → toluene + HCl
3. CLASSIFICATION: organic; electrophilic aromatic substitution; C–C bond formation
4. BALANCED_EQUATION: C6H6 + CH3Cl →(AlCl3) C6H5CH3 + HCl
5. REACTANTS: 1 mol benzene; 1 mol methyl chloride (or other alkyl halide)
6. PRODUCTS: 1 mol toluene; 1 mol HCl
7. CONDITIONS: anhydrous AlCl3 catalyst; ~40–80 °C typical for alkyl chlorides (unverified); solvent often the aromatic itself or CS2/CH2Cl2
8. SOLVENT: benzene/neat aromatic, CS2, or CH2Cl2; must be dry
9. CATALYST_OR_INITIATOR: AlCl3 (classic); BF3, FeCl3, HF, zeolites, ionic liquids variants
10. TEMPERATURE: ~40–80 °C (unverified)
11. PRESSURE: ~1 atm; HCl gas evolved
12. MECHANISM_LINK: MECH-FriedelCraftsAlkylation (Lewis acid generates carbocation/electrophile → σ-complex → deprotonation restores aromaticity)
13. KINETICS: electrophile generation rate-limiting; polyalkylation common (product more reactive than benzene)
14. THERMODYNAMICS: exothermic; HCl removal not needed but excess alkyl halide drives polyalkylation
15. SELECTIVITY: ortho/para director (alkyl groups activating); polyalkylation unavoidable; carbocation rearrangement for propyl+ halides → isopropyl product
16. YIELD: moderate with careful control (monoalkylation hard); "not reported (unverified)" as isolated yield
17. SIDE_REACTIONS: polyalkylation; rearranged alkyl group; catalyst deactivation by water; tar formation with reactive halides
18. LIMITATIONS: fails on deactivated aromatics (nitrobenzene unreactive); rearrangements; polyalkylation; anhydrous conditions critical
19. SAFETY: AlCl3 moisture-reactive/corrosive fumes; alkyl halides toxic; HCl — standard precautions
20. REPRESENTATIVE_SCOPE: benzene/toluene + RX → alkylbenzenes; intramolecular → tetralin-type; limited to activated or neutral aromatics
21. HISTORICAL_NOTE: Friedel & Crafts 1877; industrially important for alkylbenzene production (with zeolite catalysts modern)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: alkylbenzene manufacture (LAB for detergents via linear alkylation variants); zeolite-catalyzed versions industrial; biological C–C aromatic alkylation rare (radical SAM enzymes different chemistry)
23. RELATED_REACTIONS: RXN-000067 (acylation analog — better control), RXN-000068/69/70 (other EAS)
24. RELATED_MECHANISMS: MECH-FriedelCraftsAlkylation; σ-complex; carbocation rearrangement
25. STATUS_AND_EVIDENCE: established; industrial variants well characterized
26. REFERENCES_OR_CROSS_REFS: D016/D019/D029; Ullmann's alkylbenzene

### RXN-000067 — Friedel–Crafts acylation
1. RXN_ID: RXN-000067
2. NAME: Friedel–Crafts acylation: benzene + acetyl chloride → acetophenone + HCl
3. CLASSIFICATION: organic; electrophilic aromatic substitution; C–C bond formation
4. BALANCED_EQUATION: C6H6 + CH3COCl →(AlCl3) C6H5COCH3 + HCl
5. REACTANTS: 1 mol benzene; 1 mol acetyl chloride
6. PRODUCTS: 1 mol acetophenone; 1 mol HCl
7. CONDITIONS: anhydrous AlCl3; ~40–80 °C (unverified); acyl chloride added slowly to avoid runaway
8. SOLVENT: benzene/neat or CH2Cl2/CS2; dry conditions essential
9. CATALYST_OR_INITIATOR: AlCl3; BF3·Et2O, SnCl4, zeolites, polyphosphoric acid variants
10. TEMPERATURE: ~40–80 °C (unverified)
11. PRESSURE: ~1 atm; HCl evolved
12. MECHANISM_LINK: MECH-FriedelCraftsAcylation (acylium ion or polarized acyl chloride–AlCl3 complex → σ-complex → deprotonation; acylium ion resonance stabilized)
13. KINETICS: slower than alkylation (less reactive electrophile); product ketone deactivates ring → monoacylation easier than monoalkylation
14. THERMODYNAMICS: exothermic; ketone product less reactive → polyacylation suppressed naturally
15. SELECTIVITY: meta director — the acyl group (–COR) is electron-withdrawing by resonance and deactivates the ring; meta attack predominates (e.g., nitration of acetophenone gives m-nitroacetophenone); product ketone deactivates ring → monoacylation naturally favored
16. YIELD: moderate-high with control (unverified); better than alkylation for mono-substitution
17. SIDE_REACTIONS: HCl complexation with AlCl3 (catalyst-poisoning adduct); anhydride formation from acyl chloride + carboxylate traces; polyacylation rare
18. LIMITATIONS: anhydrous conditions; catalyst handling; fails on strongly deactivated rings (nitrobenzene)
19. SAFETY: acyl chlorides lacrymators/moisture-reactive; AlCl3 corrosive; HCl — standard precautions
20. REPRESENTATIVE_SCOPE: benzene/activated aromatics + RCOCl/RCOOH anhydride → aryl ketones; intramolecular → cyclic ketones (naphthol → phenanthrene type cyclizations)
21. HISTORICAL_NOTE: Friedel–Crafts acylation alongside alkylation 1877; industrial acetophenone/methyl vinyl ketone routes
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: aryl ketone synthesis; MVK production; pharmaceutical intermediates; better control than alkylation made it preferred method
23. RELATED_REACTIONS: RXN-000066 (alkylation contrast — mono vs poly)
24. RELATED_MECHANISMS: MECH-FriedelCraftsAcylation; acylium ion; σ-complex
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019

### RXN-000068 — Nitration of benzene
1. RXN_ID: RXN-000068
2. NAME: Electrophilic aromatic nitration: benzene + HNO3 → nitrobenzene + water
3. CLASSIFICATION: organic; electrophilic aromatic substitution; nitro group introduction
4. BALANCED_EQUATION: C6H6 + HNO3 →(H2SO4) C6H5NO2 + H2O
5. REACTANTS: 1 mol benzene; ~1.3–2 mol mixed acid (HNO3:H2SO4 ≈ 1:1 to 1:2 w/w, unverified)
6. PRODUCTS: 1 mol nitrobenzene; 1 mol water (sulfuric acid regenerated/catalytic-ish)
7. CONDITIONS: mixed acid added slowly to benzene at 45–55 °C (unverified); temperature control critical to avoid dinitration
8. SOLVENT: benzene/neat or inert solvent; two-phase system typical
9. CATALYST_OR_INITIATOR: H2SO4 generates NO2+ electrophile from HNO3
10. TEMPERATURE: 45–55 °C controlled (unverified); exothermic — cooling required
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-EAS-Nitration (HNO3 + H2SO4 → NO2+ nitronium → σ-complex → deprotonation)
13. KINETICS: rate ∝ [benzene][NO2+]; nitronium formation fast equilibrium; nitration irreversible (no reverse unlike sulfonation)
14. THERMODYNAMICS: exothermic; irreversible (unlike sulfonation) — NO2+ not regenerated; dinitration needs harsher conditions
15. SELECTIVITY: meta director (NO2 deactivating meta director); mono-nitration controlled by temperature/acid strength
16. YIELD: high for benzene (not isolated yield, unverified); industrial continuous nitration gives >95% selectivity to mononitrobenzene (unverified)
17. SIDE_REACTIONS: dinitrobenzene at high T/strong acid; oxidation of aromatic ring by hot mixed acid (tar); picric acid if forced
18. LIMITATIONS: strongly deactivated rings (nitrobenzene) hard to nitrated further; mixed acid handling dangerous; temperature control essential
19. SAFETY: mixed acid extremely corrosive; nitrobenzene toxic (absorbed through skin); HNO3 oxidizer; NOx fumes — standard precautions
20. REPRESENTATIVE_SCOPE: benzene, toluene → o/p-nitrotoluene, chlorobenzene → p-chloronitrobenzene; aniline requires protection (acetylation) before nitration
21. HISTORICAL_NOTE: nitrobenzene discovery 1834 (Mitscherlich); aniline production via nitrobenzene reduction (RXN-000077 analog)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: nitrobenzene → aniline (~major route) → dyes, pharmaceuticals, MDI precursor; explosives precursor (regulated); nitroaromatic pollutants environmental concern
23. RELATED_REACTIONS: RXN-000069 (sulfonation), RXN-000077 (reduction to aniline), RXN-000079 (Sandmeyer from diazonium)
24. RELATED_MECHANISMS: MECH-EAS-Nitration; nitronium ion; σ-complex
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019/D041 (nitroaromatic pollution); Ullmann's nitro compounds

### RXN-000069 — Sulfonation of benzene
1. RXN_ID: RXN-000069
2. NAME: Electrophilic aromatic sulfonation: benzene + H2SO4 → benzenesulfonic acid + water
3. CLASSIFICATION: organic; electrophilic aromatic substitution; sulfonic acid synthesis
4. BALANCED_EQUATION: C6H6 + H2SO4 →(heat) C6H5SO3H + H2O
5. REACTANTS: 1 mol benzene; excess conc. H2SO4 or oleum (SO3 in H2SO4) typical (unverified)
6. PRODUCTS: 1 mol benzenesulfonic acid; 1 mol water
7. CONDITIONS: conc. H2SO4 ~100–160 °C or oleum ~40 °C (unverified); reversible — steam distillation removes product to drive forward
8. SOLVENT: conc. sulfuric acid / oleum
9. CATALYST_OR_INITIATOR: none needed (H2SO4 is reagent + medium); SO3 is active electrophile
10. TEMPERATURE: ~40–160 °C depending on reagent strength (unverified)
11. PRESSURE: ~1 atm; steam distillation uses reduced P
12. MECHANISM_LINK: MECH-EAS-Sulfonation (SO3 or HSO3+ electrophile → σ-complex → deprotonation; REVERSIBLE)
13. KINETICS: reversible — sulfonation/desulfonation equilibrium; rate depends on SO3 activity; steam distillation drives completion
14. THERMODYNAMICS: equilibrium — unlike nitration, sulfonation is reversible; dilute acid + heat → desulfonation (blocking group strategy)
15. SELECTIVITY: ortho/para director (SO3H o/p director though deactivating); para major sterically; reversible blocking group use classic
16. YIELD: equilibrium-limited; high with product removal (steam distillation) — not isolated yield (unverified)
17. SIDE_REACTIONS: desulfonation on workup with hot dilute acid; polysulfonation with oleum; charring with excess heat
18. LIMITATIONS: reversibility complicates isolation; strong acid conditions; oleum handling hazardous
19. SAFETY: conc. H2SO4/oleum severe burns; SO3 fumes; benzenesulfonic acid corrosive — standard precautions
20. REPRESENTATIVE_SCOPE: benzene, toluene → p-toluenesulfonic acid; naphthalene → 1/2-naphthalenesulfonic acids (isomer control critical); used as blocking/directing groups
21. HISTORICAL_NOTE: sulfonation among oldest organic reactions; used historically for phenol production (alkali fusion of benzenesulfonate — obsolete route)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: sulfonic acids → detergents (alkylbenzene sulfonates), ion-exchange resins, pharmaceuticals; blocking-group strategy in synthesis; p-TsCl for tosylation
23. RELATED_REACTIONS: RXN-000068 (nitration irreversible contrast), RXN-000070 (halogenation)
24. RELATED_MECHANISMS: MECH-EAS-Sulfonation; reversible σ-complex; SO3 electrophile
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Ullmann's sulfonic acids

### RXN-000070 — Bromination of benzene
1. RXN_ID: RXN-000070
2. NAME: Electrophilic aromatic bromination: benzene + Br2 → bromobenzene + HBr
3. CLASSIFICATION: organic; electrophilic aromatic substitution; halogenation
4. BALANCED_EQUATION: C6H6 + Br2 →(FeBr3) C6H5Br + HBr
5. REACTANTS: 1 mol benzene; 1 mol Br2 (liquid); catalytic FeBr3 or Fe filings
6. PRODUCTS: 1 mol bromobenzene; 1 mol HBr
7. CONDITIONS: anhydrous conditions; FeBr3 catalyst; ambient to mild warming (unverified); Br2 added carefully (exothermic)
8. SOLVENT: benzene/neat or CS2/CH2Cl2; dry conditions essential
9. CATALYST_OR_INITIATOR: FeBr3 (generated in situ from Fe + Br2); AlBr3, Fe filings variants
10. TEMPERATURE: ambient typical (unverified)
11. PRESSURE: ~1 atm; HBr gas evolved — ventilation
12. MECHANISM_LINK: MECH-EAS-Halogenation (Br2 + FeBr3 → Br+ equivalent polarized complex → σ-complex → deprotonation)
13. KINETICS: electrophilic aromatic substitution; rate ∝ [ArH][Br2][FeBr3] roughly; slower than nitration
14. THERMODYNAMICS: exothermic; HBr evolution; essentially irreversible
15. SELECTIVITY: ortho/para director (Br o/p director); bromobenzene deactivated → mono-bromination easier than alkylation; para major sterically for toluene
16. YIELD: moderate-high (not isolated yield, unverified)
17. SIDE_REACTIONS: dibromobenzene minor; FeBr3 hydrolyzes with moisture (must be anhydrous); Br2 vapor handling hazard
18. LIMITATIONS: anhydrous catalyst essential; deactivated rings slow; polybromination possible with excess Br2/heat
19. SAFETY: Br2 severe burns/toxic vapor; FeBr3 moisture-reactive; benzene carcinogen — modern labs use toluene/other solvents
20. REPRESENTATIVE_SCOPE: benzene → bromobenzene; toluene → p-bromotoluene; phenol → tribromophenine instantly (no catalyst needed — activated ring)
21. HISTORICAL_NOTE: bromobenzene classic EAS example; Grignard precursor historically important
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: bromobenzene → Grignard, phenyl lithium; agrochemical/pharma intermediates; brominated aromatics environmental concern (PBDEs related)
23. RELATED_REACTIONS: RXN-000068/69 (other EAS), RXN-000062 (Grignard from aryl bromide)
24. RELATED_MECHANISMS: MECH-EAS-Halogenation; σ-complex; Lewis acid polarization of Br2
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Ullmann's bromoaromatics

### RXN-000071 — Radical chlorination of methane
1. RXN_ID: RXN-000071
2. NAME: Free-radical chlorination: methane + Cl2 → chloromethane + HCl
3. CLASSIFICATION: organic; radical substitution; alkane functionalization
4. BALANCED_EQUATION: CH4 + Cl2 →(hν or heat) CH3Cl + HCl
5. REACTANTS: 1 mol methane; 1 mol Cl2 (controlled ratio limits over-chlorination)
6. PRODUCTS: 1 mol chloromethane; 1 mol HCl
7. CONDITIONS: UV light (hν) or heat ~300–400 °C; Cl2:CH4 ratio controls product distribution; industrial ~400–500 °C thermal (unverified)
8. SOLVENT: none (gas phase) or inert solvent
9. CATALYST_OR_INITIATOR: hν or heat initiates Cl· chain; radical chain propagates
10. TEMPERATURE: ~300–500 °C industrial thermal; UV at ambient lab (unverified)
11. PRESSURE: ~1 atm gas phase; industrial slightly pressurized (unverified)
12. MECHANISM_LINK: MECH-RadicalHalogenation (initiation Cl2 → 2Cl·; propagation: Cl· + CH4 → HCl + CH3·; CH3· + Cl2 → CH3Cl + Cl·; termination)
13. KINETICS: chain kinetics; rate depends on Cl2/CH4 ratio, T, pressure; product distribution statistical per C–H equivalence
14. THERMODYNAMICS: exothermic each propagation step (~−100 kJ/mol class, unverified); overall favorable
15. SELECTIVITY: chlorination unselective — CH3Cl, CH2Cl2, CHCl3, CCl4 all form; product distribution set by Cl2:CH4 ratio and conversion; Br2 far more selective (3° > 2° > 1° > CH3)
16. YIELD: industrial yields per product tuned by ratio/conversion (unverified specifics); lab qualitative mixture
17. SIDE_REACTIONS: over-chlorination to CCl4; HCl byproduct; radical recombination; at high conversion heavy chlorides dominate
18. LIMITATIONS: unselective for chlorination (unlike bromination); product separation energy-intensive; methane activation requires energy input
19. SAFETY: Cl2 toxic; HCl corrosive; chlorinated solvents various hazards — standard precautions; UV/heat initiation
20. REPRESENTATIVE_SCOPE: methane → methyl chloride (industrial feedstock); ethane/propane → chloroalkanes; bromination analog more selective for 2°/3° positions
21. HISTORICAL_NOTE: chlorination of methane known since 19th c.; industrial methyl chloride since early 20th c.; mechanism established mid-20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: methyl chloride → silicones (direct process), MTBE precursor; chloroform historically anesthetic; chlorinated solvents major industrial chemicals
23. RELATED_REACTIONS: RXN-000072 (selective bromination contrast), RXN-000049 (radical addition analog)
24. RELATED_MECHANISMS: MECH-RadicalHalogenation; chain kinetics; selectivity Cl vs Br
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D063 radical chemistry; Ullmann's chloromethanes

### RXN-000072 — Radical bromination of isobutane
1. RXN_ID: RXN-000072
2. NAME: Selective radical bromination: isobutane + Br2 → tert-butyl bromide + HBr
3. CLASSIFICATION: organic; radical substitution; selective functionalization
4. BALANCED_EQUATION: (CH3)3CH + Br2 →(hν) (CH3)3CBr + HBr
5. REACTANTS: 1 mol isobutane; 1 mol Br2
6. PRODUCTS: ~90% tert-butyl bromide (major); ~10% isobutyl bromide (minor) — selectivity ~9:1 classically (unverified exact)
7. CONDITIONS: UV light or heat ~125–150 °C; Br2 slow addition; low Br2 concentration favors selectivity (unverified)
8. SOLVENT: neat or inert solvent; gas/liquid phase
9. CATALYST_OR_INITIATOR: hν or heat; Br· chain
10. TEMPERATURE: ~125–150 °C or UV (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-RadicalHalogenation — Br· abstracts tertiary H preferentially (weakest C–H bond, most stable 3° radical) → high selectivity unlike chlorination
13. KINETICS: propagation rates differ per C–H type: 3° >> 2° > 1° > primary; statistical factor partially offsets (9 primary H vs 1 tertiary H) → ~9:1 observed selectivity
14. THERMODYNAMICS: HBr elimination favorable; bromination less exothermic than chlorination → more selective (later TS, more product-like, more C–H bond strength sensitivity)
15. SELECTIVITY: tert-butyl bromide major ~90% (unverified exact); demonstrates bromine selectivity principle
16. YIELD: high conversion possible with controlled Br2 (not isolated yield, unverified)
17. SIDE_REACTIONS: minor isobutyl bromide; Br2 addition to product minor; radical recombination
18. LIMITATIONS: still gives mixture (not perfectly selective); Br2 handling; radical chain control needed
19. SAFETY: Br2 toxic/corrosive; tert-butyl bromide irritant; UV/heat — standard precautions
20. REPRESENTATIVE_SCOPE: alkanes with distinct C–H types → selective bromination; cyclohexane → bromocyclohexane; methane → methyl bromide (only product, no selectivity issue)
21. HISTORICAL_NOTE: bromination selectivity known since mid-20th c.; basis of modern C–H functionalization selectivity arguments
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: tert-butyl bromide → tert-butyl lithium (organometallic); selective functionalization model; biological radical bromination rare (vanadium haloperoxidases make organobromides naturally — see biochem file)
23. RELATED_REACTIONS: RXN-000071 (chlorination unselective contrast), RXN-000048/49 (addition vs substitution)
24. RELATED_MECHANISMS: MECH-RadicalHalogenation; C–H bond strength selectivity
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D063; radical selectivity literature

### RXN-000073 — Cannizzaro reaction (formaldehyde disproportionation)
1. RXN_ID: RXN-000073
2. NAME: Cannizzaro reaction: 2 formaldehyde + NaOH → methanol + sodium formate
3. CLASSIFICATION: organic; redox disproportionation; carbonyl chemistry
4. BALANCED_EQUATION: 2 CH2O + NaOH → CH3OH + HCOONa   (charge −1 both sides)
5. REACTANTS: 2 mol formaldehyde; 1 mol NaOH (concentrated ~50%, classic conditions)
6. PRODUCTS: 1 mol methanol; 1 mol sodium formate
7. CONDITIONS: concentrated NaOH (~50%); formaldehyde solution; ambient to ~60 °C (unverified); industrial uses Ca(OH)2 sometimes
8. SOLVENT: water (concentrated alkali)
9. CATALYST_OR_INITIATOR: none; OH− initiates hydride transfer
10. TEMPERATURE: ambient to 60 °C (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Cannizzaro (OH− adds to carbonyl → tetrahedral alkoxide; hydride transfer to second formaldehyde via 6-membered TS → formate + methoxide)
13. KINETICS: second order in formaldehyde roughly; rate depends on OH−; mechanism established (hydride transfer not radical)
14. THERMODYNAMICS: disproportionation driven by formate stability; essentially irreversible under conditions
15. SELECTIVITY: only non-enolizable aldehydes (no α-H) undergo Cannizzaro — formaldehyde classic; benzaldehyde → benzyl alcohol + benzoate
16. YIELD: quantitative for formaldehyde (not isolated yield, unverified); industrially important for methanol/formate co-production
17. SIDE_REACTIONS: crossed Cannizzaro with other non-enolizable aldehydes; enolizable aldehydes undergo aldol instead (mutually exclusive pathways)
18. LIMITATIONS: only non-enolizable carbonyls; concentrated base required; formaldehyde polymerization competes at high T
19. SAFETY: formaldehyde carcinogen; NaOH corrosive; methanol toxic — standard precautions
20. REPRESENTATIVE_SCOPE: HCHO → methanol + formate; benzaldehyde, furfural analogs; industrial formaldehyde valorization
21. HISTORICAL_NOTE: Cannizzaro 1853; mechanism debated for decades — hydride transfer established later (Bunton/Tudhope 1950s)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: formaldehyde → methanol/formate industrial route (historical); crossed Cannizzaro synthetic utility; biological Cannizzaro-like chemistry rare
23. RELATED_REACTIONS: RXN-000059 (aldol competition for enolizable aldehydes), RXN-000076 (oxidation alternative)
24. RELATED_MECHANISMS: MECH-Cannizzaro; hydride transfer TS; crossed Cannizzaro selectivity
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Cannizzaro mechanism reviews

### RXN-000074 — Baeyer–Villiger oxidation of cyclohexanone
1. RXN_ID: RXN-000074
2. NAME: Baeyer–Villiger oxidation: cyclohexanone → ε-caprolactone (ring expansion)
3. CLASSIFICATION: organic; oxidation; lactone synthesis
4. BALANCED_EQUATION: C6H10O + C6H5CO3H → C6H10O2 + C6H5CO2H
   (mCPBA as oxidant; peracid → carboxylic acid byproduct; O inserted between C=O carbon and α-carbon)
5. REACTANTS: 1 mol cyclohexanone; 1 mol mCPBA (or peracetic acid, TFDO, H2O2/base variants)
6. PRODUCTS: 1 mol ε-caprolactone; 1 mol m-chlorobenzoic acid (or acetic acid for peracetic)
7. CONDITIONS: CH2Cl2 solvent; 0–25 °C typical; reaction often slow for cyclohexanone (unverified)
8. SOLVENT: CH2Cl2 or CHCl3 typical
9. CATALYST_OR_INITIATOR: none; peracid stoichiometric oxidant
10. TEMPERATURE: 0–25 °C typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-BaeyerVilliger (Criegee intermediate: peracid adds to C=O → Criegee TS → O-insertion with group migration; migration aptitude H > 3° > 2° ~ phenyl > 1° > methyl)
13. KINETICS: rate depends on migratory aptitude; cyclic ketones give ring-expanded lactones; unsymmetrical ketones → regioselective insertion
14. THERMODYNAMICS: exothermic; peracid O–O cleavage drives; irreversible
15. SELECTIVITY: group migration order predictable; cyclic ketones always expand ring (C–C migration); stereochemistry at migrating center retained (suprafacial)
16. YIELD: moderate for cyclohexanone (unverified); high for activated/strained systems
17. SIDE_REACTIONS: Baeyer–Villiger of other carbonyls if present; over-oxidation minor; acid-sensitive substrates may hydrolyze lactone on workup
18. LIMITATIONS: peracid handling; slow for unactivated ketones; regioisomers possible for unsymmetrical acyclic ketones
19. SAFETY: mCPBA explosive when dry; peracids oxidize; caprolactone irritant — standard precautions
20. REPRESENTATIVE_SCOPE: cyclic ketones → lactones (ring expansion); cyclobutanone → β-propiolactone; steroids → lactone ring expansion; industrial caprolactone route alternative
21. HISTORICAL_NOTE: Baeyer & Villiger 1899; mechanism (Criegee) 1970s; Nobel-worthy classic oxidation
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ε-caprolactone → nylon-6 monomer alternative route; steroid chemistry applications; enzymatic BV monooxygenases (natural product biosynthesis)
23. RELATED_REACTIONS: RXN-000055 (epoxidation — different peracid reaction), RXN-000076 (alcohol oxidation contrast)
24. RELATED_MECHANISMS: MECH-BaeyerVilliger; Criegee intermediate; migratory aptitude
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019/D020 natural products; BV monooxygenase literature

### RXN-000075 — Oxidation of primary alcohol to aldehyde (PCC)
1. RXN_ID: RXN-000075
2. NAME: Alcohol oxidation to aldehyde: ethanol + PCC → acetaldehyde
3. CLASSIFICATION: organic; oxidation; alcohol chemistry
4. BALANCED_EQUATION: CH3CH2OH + [O] → CH3CHO + H2O   (PCC = pyridinium chlorochromate, CrO3·pyridine·HCl)
5. REACTANTS: 1 mol ethanol; ~1.5 equiv PCC (stoichiometric oxidant)
6. PRODUCTS: 1 mol acetaldehyde; Cr(III) byproducts; pyridine salts
7. CONDITIONS: CH2Cl2 solvent; 0–25 °C typical; PCC stops at aldehyde (unlike Jones which goes to acid)
8. SOLVENT: CH2Cl2 (anhydrous required)
9. CATALYST_OR_INITIATOR: none; PCC is stoichiometric oxidant
10. TEMPERATURE: 0–25 °C typical (unverified)
11. PRESSURE: ~1 atm; acetaldehyde volatile — collection care
12. MECHANISM_LINK: MECH-AlcoholOxidation (chromate ester formation → E2-like elimination of α-H → aldehyde; Cr(VI)→Cr(III))
13. KINETICS: fast for 1°/2° alcohols; aldehyde not over-oxidized because PCC anhydrous (no water for hydrate formation → no further oxidation)
14. THERMODYNAMICS: exothermic; Cr(VI) reduction drives; aldehyde hydration absent → stops at aldehyde
15. SELECTIVITY: primary alcohol → aldehyde; secondary → ketone; PCC chemoselective for 1°/2° OH in presence of many groups
16. YIELD: high for simple alcohols (not isolated yield, unverified); workup through silica/sodium bicarbonate standard
17. SIDE_REACTIONS: over-oxidation only if water present (hydrate → acid); PCC incompatibility with acid-sensitive groups (acetals hydrolyze); chromium waste handling
18. LIMITATIONS: stoichiometric Cr waste; anhydrous conditions; not for acid-sensitive substrates; PCC can oxidize some amines/thiols
19. SAFETY: PCC contains Cr(VI) (carcinogen); pyridine toxic; CH2Cl2 concerns — standard precautions; chromium waste regulated
20. REPRESENTATIVE_SCOPE: 1° alcohols → aldehydes; 2° → ketones; allylic/benzylic alcohols fast; used in total synthesis routinely
21. HISTORICAL_NOTE: PCC introduced by Corey & Suggs 1975; became standard mild alcohol oxidant replacing Collins/Jones for aldehyde stop
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: laboratory oxidation standard; industrial alcohol oxidation uses catalytic routes (Cu dehydrogenation, Ag/Au aerobic); biological alcohol dehydrogenases (NAD+-dependent) — see biochem file
23. RELATED_REACTIONS: RXN-000076 (over-oxidation to acid with aqueous oxidants), RXN-000077 (reduction reverse)
24. RELATED_MECHANISMS: MECH-AlcoholOxidation; chromate ester; E2 elimination
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Corey–Suggs 1975 Tetrahedron Lett.

### RXN-000076 — Oxidation of primary alcohol to carboxylic acid
1. RXN_ID: RXN-000076
2. NAME: Alcohol oxidation to acid: ethanol + KMnO4 (or Jones) → acetic acid
3. CLASSIFICATION: organic; oxidation; alcohol chemistry
4. BALANCED_EQUATION: CH3CH2OH + 2 [O] → CH3COOH + H2O   (KMnO4 or Jones reagent CrO3/H2SO4/H2O)
5. REACTANTS: 1 mol ethanol; oxidant in excess (KMnO4 ~1.2 equiv or Jones ~2 equiv class)
6. PRODUCTS: 1 mol acetic acid; reduced oxidant byproducts (MnO2 or Cr(III))
7. CONDITIONS: aqueous acidic oxidant; reflux/heat typical; KMnO4 basic/neutral variants exist (unverified)
8. SOLVENT: water + acid (Jones) or aqueous KMnO4
9. CATALYST_OR_INITIATOR: none; oxidant stoichiometric/excess
10. TEMPERATURE: ~60–100 °C reflux typical (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-AlcoholOxidation extended — aldehyde hydrate forms in water → further oxidized to carboxylic acid; established
13. KINETICS: two-stage (alcohol → aldehyde → acid); second stage requires aqueous conditions for hydrate formation
14. THERMODYNAMICS: strongly exothermic; acid product stable; essentially irreversible
15. SELECTIVITY: 1° alcohol → carboxylic acid; 2° → ketone (stops — no further oxidation); chemoselectivity issues with other oxidizable groups
16. YIELD: high for simple alcohols (not isolated yield, unverified)
17. SIDE_REACTIONS: oxidative cleavage of C–C in vigorous KMnO4 for some substrates; MnO2/Cr(III) sludge; esterification of acid with alcohol under acid conditions minor
18. LIMITATIONS: aqueous conditions required → acid-sensitive groups suffer; stoichiometric metal waste; KMnO4 can cleave alkenes/alkynes
19. SAFETY: KMnO4 strong oxidizer (fire risk with organics); Cr(VI) carcinogen (Jones); concentrated acids — standard precautions
20. REPRESENTATIVE_SCOPE: 1° alcohols → acids (ethanol → acetic acid classic); used in qualitative analysis (Baeyer test context); benzylic alcohols → benzoic acids
21. HISTORICAL_NOTE: alcohol oxidation among oldest organic transformations; KMnO4 standard reagent since 19th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: acetic acid production historically (ethanol oxidation obsolete industrially — methanol carbonylation dominant); biological alcohol → aldehyde → acid via ADH/ALDH enzymes — see biochem file
23. RELATED_REACTIONS: RXN-000075 (PCC aldehyde stop contrast), RXN-000073 (Cannizzaro alternative fate of aldehyde)
24. RELATED_MECHANISMS: MECH-AlcoholOxidation; aldehyde hydrate oxidation
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Ullmann's acetic acid

### RXN-000077 — Reduction of aldehyde to alcohol (NaBH4)
1. RXN_ID: RXN-000077
2. NAME: Aldehyde reduction: acetaldehyde + NaBH4 → ethanol
3. CLASSIFICATION: organic; reduction; carbonyl chemistry
4. BALANCED_EQUATION: 4 CH3CHO + NaBH4 + 4 H2O → 4 CH3CH2OH + NaB(OH)4
   (balanced: C8H16O4 + NaBH4 + H8O4 → C8H24O4 + NaBO4H4; atoms and charge check out)
5. REACTANTS: 4 mol acetaldehyde; 1 mol NaBH4 (4 equiv hydride); water/protic solvent
6. PRODUCTS: 4 mol ethanol; sodium borate NaB(OH)4
7. CONDITIONS: MeOH or EtOH solvent (protic); 0–25 °C typical; NaBH4 added slowly to control exotherm (unverified)
8. SOLVENT: methanol or ethanol (protic required for workup/proton source)
9. CATALYST_OR_INITIATOR: none; NaBH4 is stoichiometric reductant
10. TEMPERATURE: 0–25 °C typical; exothermic — ice bath for large scale (unverified)
11. PRESSURE: ~1 atm; H2 may evolve slowly (unverified minor)
12. MECHANISM_LINK: MECH-HydrideReduction (BH4− delivers H− to carbonyl C → tetrahedral alkoxide → protonation by solvent → alcohol; four hydrides per borohydride)
13. KINETICS: fast for aldehydes/ketones; chemoselective — does NOT reduce esters/amides/acids (unlike LiAlH4); rate depends on carbonyl electrophilicity
14. THERMODYNAMICS: exothermic hydride transfer; borate formation drives; essentially irreversible
15. SELECTIVITY: aldehydes > ketones > some activated groups; 1,2-reduction only (no conjugate reduction for enones unlike LiAlH4 sometimes); diastereoselectivity via Felkin–Anh/Cram chelation models
16. YIELD: quantitative with excess NaBH4 (not isolated yield, unverified); workup acidification standard
17. SIDE_REACTIONS: NaBH4 + protic solvent slow H2 evolution (must use MeOH/EtOH not water); α,β-unsaturated carbonyls may give allylic alcohol (1,2) selectively
18. LIMITATIONS: cannot reduce esters/amides/carboxylic acids (use LiAlH4); moisture sensitivity moderate; scale-up exotherm management
19. SAFETY: NaBH4 moisture-sensitive (H2 evolution); methanol toxic; aldehydes irritant — standard precautions
20. REPRESENTATIVE_SCOPE: aldehydes → 1° alcohols; ketones → 2° alcohols; imines → amines (with care); α-ketoesters → α-hydroxyesters
21. HISTORICAL_NOTE: NaBH4 introduced 1940s–50s; became standard mild reductant replacing LiAlH4 for simple carbonyls
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: laboratory reduction standard; industrial reductions often catalytic hydrogenation (RXN-000053); biological NADH/NADPH hydride transfers — same principle enzymatic (see biochem file)
23. RELATED_REACTIONS: RXN-000075/76 (oxidation reverse), RXN-000053 (catalytic hydrogenation alternative)
24. RELATED_MECHANISMS: MECH-HydrideReduction; tetrahedral intermediate; stereoselectivity models
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; Brown NaBH4 chemistry

### RXN-000078 — Haloform reaction (iodoform test / cleavage)
1. RXN_ID: RXN-000078
2. NAME: Haloform reaction: acetone + iodine + NaOH → iodoform + sodium acetate
3. CLASSIFICATION: organic; oxidation; C–C bond cleavage
4. BALANCED_EQUATION: CH3COCH3 + 3 I2 + 4 NaOH → CHI3 + CH3COONa + 3 NaI + 3 H2O
   (atoms: C3 H10? — verify: LHS H = 6+4 = 10, O = 1+4 = 5, Na = 4, I = 6;
    RHS H = 1+3+6 = 10, C3, I = 3+3 = 6, Na = 1+3 = 4, O = 2+3 = 5 ✓; charge neutral both sides)
5. REACTANTS: 1 mol acetone (or any methyl ketone RCOCH3); 3 mol I2 (or Cl2/Br2); 4 mol NaOH
6. PRODUCTS: 1 mol iodoform (CHI3, yellow precipitate); 1 mol carboxylate salt (acetate here); NaI; water
7. CONDITIONS: aqueous NaOH + halogen (I2/NaI or Cl2/NaCl); 0–60 °C (unverified); qualitative test uses warm conditions
8. SOLVENT: water (aqueous alkali)
9. CATALYST_OR_INITIATOR: none; OH− initiates enolate halogenation sequence
10. TEMPERATURE: ambient to ~60 °C (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Haloform (repeated α-halogenation of methyl ketone → CX3 group → OH− cleaves C–C bond → carboxylate + CHX3)
13. KINETICS: three successive α-halogenations (each faster than last due to halogen electron withdrawal); cleavage step base-promoted
14. THERMODYNAMICS: driven by stable carboxylate + insoluble CHI3 precipitation (yellow solid drives equilibrium)
15. SELECTIVITY: only methyl ketones (RCOCH3) or acetaldehyde/ethanol give positive iodoform test; CH3CH(OH)R also positive (oxidized in situ); esters of acetic acid (CH3COOR) positive
16. YIELD: quantitative for simple methyl ketones (not isolated yield, unverified); iodoform is characteristic yellow precipitate
17. SIDE_REACTIONS: over-halogenation to CX4 impossible (cleavage intervenes); secondary reactions with other oxidizable groups if strong conditions
18. LIMITATIONS: only CH3CO– group responds; bulky ketones slow; I2 cost vs Cl2/Br2 for preparative use
19. SAFETY: I2 stains/toxic vapor; NaOH corrosive; iodoform itself toxic/irritant — standard precautions
20. REPRESENTATIVE_SCOPE: methyl ketones (acetone classic); ethanol/acetaldehyde secondary alcohols/aldehydes (oxidized first); acetic acid esters; used qualitatively for methyl ketone detection
21. HISTORICAL_NOTE: Lieben iodoform test 1870s; mechanism elucidated 20th c.; classic qualitative organic analysis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: qualitative test for methyl ketones (historically important in analysis); iodoform antiseptic historically; preparative haloform cleavage of methyl ketones to acids
23. RELATED_REACTIONS: RXN-000075/76 (oxidation context for ethanol case), RXN-000045 (carboxylate product chemistry)
24. RELATED_MECHANISMS: MECH-Haloform; enolate halogenation sequence; C–C cleavage
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019/D021 analytical chemistry

### RXN-000079 — Sandmeyer reaction (diazonium → chlorobenzene)
1. RXN_ID: RXN-000079
2. NAME: Sandmeyer reaction: benzenediazonium chloride + CuCl → chlorobenzene + N2
3. CLASSIFICATION: organic; substitution; aryl halide synthesis
4. BALANCED_EQUATION: C6H5N2+ + CuCl → C6H5Cl + N2 + Cu+   (charge +1 both sides)
5. REACTANTS: 1 mol benzenediazonium salt; 1 mol CuCl (or Cu powder + HCl generates CuCl in situ)
6. PRODUCTS: 1 mol chlorobenzene; 1 mol N2 gas; Cu(I) byproduct
7. CONDITIONS: 0–25 °C; CuCl solution or Cu/HCl; diazonium freshly prepared (unstable above ~5 °C) (unverified)
8. SOLVENT: aqueous HCl typical
9. CATALYST_OR_INITIATOR: Cu(I) salt (CuCl, CuBr, CuCN) — radical chain carrier
10. TEMPERATURE: 0–25 °C (unverified); diazonium unstable warm
11. PRESSURE: ~1 atm; N2 evolves
12. MECHANISM_LINK: MECH-Sandmeyer (Cu(I) single-electron transfer → aryl radical + N2 → radical captures X− from Cu(II)X2 → product; radical chain)
13. KINETICS: fast once initiated; N2 loss driving force; radical chain propagation
14. THERMODYNAMICS: N2 gas evolution drives irreversibly; C–Cl bond formation favorable
15. SELECTIVITY: Cl, Br, CN (via CuCN), I (via KI directly no Cu needed) accessible; F via Balz–Schiemann (separate); NO2 via Cu(NO2)2 variant
16. YIELD: moderate-high (not isolated yield, unverified); diazonium stability limits scale
17. SIDE_REACTIONS: diazonium decomposition to phenol (water capture) if slow; Cu(II) oxidizes aryl radical competing; tar formation
18. LIMITATIONS: diazonium must be fresh/cold; Cu(I) must be maintained (oxidation to Cu(II) stops catalysis); scale-up hazardous (diazonium explosives class)
19. SAFETY: diazonium salts potentially explosive; Cu salts; HCl — standard precautions; no large-scale prep detail
20. REPRESENTATIVE_SCOPE: aryl diazonium salts → aryl chlorides/bromides/iodides/cyanides/nitro compounds; heterocyclic diazoniums analogous
21. HISTORICAL_NOTE: Sandmeyer 1884; mechanism radical established later (mid-20th c.); named reaction in every synthesis text
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: aryl halide/nitrile/nitro synthesis from anilines; dye/pharma intermediates; biological diazonium rare (not standard biochemistry)
23. RELATED_REACTIONS: RXN-000068 (nitration → amine → diazonium route), RXN-000070 (alternative aryl halide route)
24. RELATED_MECHANISMS: MECH-Sandmeyer; aryl radical; Cu redox catalysis
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019; named reaction reviews

### RXN-000080 — Partial nitrile hydrolysis to amide
1. RXN_ID: RXN-000080
2. NAME: Controlled nitrile hydration: acetonitrile + water → acetamide
3. CLASSIFICATION: organic; hydrolysis; nitrile chemistry (partial)
4. BALANCED_EQUATION: CH3CN + H2O → CH3CONH2   (H+ or enzyme catalyzed; mild conditions stop at amide)
5. REACTANTS: 1 mol acetonitrile; 1 mol water (excess solvent water typical)
6. PRODUCTS: 1 mol acetamide
7. CONDITIONS: mild acid or base catalysis; H2O2/base (Payne oxidation) or enzyme nitrile hydratase; ~25–60 °C (unverified)
8. SOLVENT: water
9. CATALYST_OR_INITIATOR: H+ (dilute acid), OH− (dilute base), or nitrile hydratase enzyme
10. TEMPERATURE: ambient to ~60 °C (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-NitrileHydrolysis first step only — nucleophilic addition to C≡N gives imidic acid → tautomerizes to amide; stopping before second hydrolysis
13. KINETICS: first hydration faster than second under mild conditions; enzyme nitrile hydratases highly selective
14. THERMODYNAMICS: hydration favorable; amide stable to further hydrolysis under mild conditions (needs forcing for acid)
15. SELECTIVITY: amide selective; further hydrolysis to acid requires stronger conditions (RXN-000046); enzyme gives exclusive amide
16. YIELD: high with controlled conditions (not isolated yield, unverified)
17. SIDE_REACTIONS: over-hydrolysis to carboxylic acid if conditions too strong; nitrile polymerization under strong base minor
18. LIMITATIONS: equilibrium/kinetic control delicate; industrial acrylonitrile → acrylamide uses Cu catalyst specifically for hydration selectivity
19. SAFETY: acrylonitrile-class nitriles toxic; amides irritant — standard precautions
20. REPRESENTATIVE_SCOPE: nitriles → amides; acrylonitrile → acrylamide (major industrial application); benzonitrile → benzamide
21. HISTORICAL_NOTE: acrylamide process (Sohio 1970s) uses Cu-catalyzed selective hydration — industrial landmark
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: acrylamide production (~several Mt/yr class, unverified) for polyacrylamide flocculants; enzymatic nitrile hydratases in industrial biocatalysis
23. RELATED_REACTIONS: RXN-000046 (full hydrolysis), RXN-000045 (amide formation alternative)
24. RELATED_MECHANISMS: MECH-NitrileHydrolysis; enzyme nitrile hydratase mechanism
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D016/D019/D031; Ullmann's acrylamide

<!-- APPEND -->
