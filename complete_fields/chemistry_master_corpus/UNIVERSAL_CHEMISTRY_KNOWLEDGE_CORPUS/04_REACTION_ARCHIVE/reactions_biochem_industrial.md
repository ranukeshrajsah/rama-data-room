---
title: "Reaction Archive — Biochemical & Industrial Reactions (Part B)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/04_REACTION_ARCHIVE/reactions_biochem_industrial.md
document_type: document
last_reviewed: 2026-11-24
---
# Reaction Archive — Biochemical & Industrial Reactions (Part B)
- Archive ID: RXN-BIOIND
- Authoring agent: W
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: RXN-000081 – RXN-000110 (continues RXN numbering)
- Companion files: `reactions_inorganic.md`, `reactions_organic.md`







## REACTION RECORD SCHEMA (26 fields)
1 RXN_ID · 2 NAME · 3 CLASSIFICATION · 4 BALANCED_EQUATION (atoms AND charge) ·
5 REACTANTS (coefficients) · 6 PRODUCTS (coefficients) · 7 CONDITIONS ·
8 SOLVENT · 9 CATALYST_OR_INITIATOR · 10 TEMPERATURE · 11 PRESSURE ·
12 MECHANISM_LINK · 13 KINETICS · 14 THERMODYNAMICS · 15 SELECTIVITY ·
16 YIELD (sourced only; else "not reported (unverified)") · 17 SIDE_REACTIONS ·
18 LIMITATIONS · 19 SAFETY · 20 REPRESENTATIVE_SCOPE · 21 HISTORICAL_NOTE ·
22 INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE · 23 RELATED_REACTIONS ·
24 RELATED_MECHANISMS · 25 STATUS_AND_EVIDENCE · 26 REFERENCES_OR_CROSS_REFS

## NOTE ON BIOCHEMICAL EQUATIONS (RXN-000081–093)
Cofactor-heavy enzyme reactions use biochemical shorthand: ATP/ADP written as
ATP4−/ADP3− (C10H12N5O13P3^4− / C10H12N5O10P2^3−), inorganic phosphate as
HPO4^2−, NAD+/NADH and CoA written symbolically. Where full formulas are
given, equations balance atoms AND charge at the stated reference protonation
state (biochemical standard, ~pH 7). Cofactor redox bookkeeping follows D031.

<!-- APPEND -->

### RXN-000081 — Photosynthesis (overall light reaction net equation)
1. RXN_ID: RXN-000081
2. NAME: Oxygenic photosynthesis — net carbon fixation equation
3. CLASSIFICATION: biochemical; photosynthesis; carbon fixation
4. BALANCED_EQUATION: 6 CO2 + 6 H2O → C6H12O6 + 6 O2   (atoms: C6 H12 O18 → C6 H12 O6+12=18 ✓; charge neutral)
   (light energy + chlorophyll; light reactions supply ATP/NADPH to Calvin cycle)
5. REACTANTS: 6 mol CO2; 6 mol H2O
6. PRODUCTS: 1 mol glucose; 6 mol O2
7. CONDITIONS: light (photosynthetically active radiation ~400–700 nm); chloroplast stroma/thyla-koid membranes; CO2 + H2O supplied
8. SOLVENT: aqueous (cellular)
9. CATALYST_OR_INITIATOR: none (photochemical); photosystems I & II + RuBisCO
10. TEMPERATURE: ~15–35 °C biological range (species-dependent, unverified)
11. PRESSURE: ~1 atm CO2/O2 exchange
12. MECHANISM_LINK: light reactions (PSII water oxidation → plastoquinone → cyt b6f → PSI → NADPH) + Calvin cycle (RuBisCO carboxylation); see MECH-PSII-OEC, MECH-RuBisCO
13. KINETICS: RuBisCO carboxylation rate-limiting (~3–10 CO2/s/enzyme, unverified range); oxygenation side reaction ~25% of events (unverified)
14. THERMODYNAMICS: strongly endergonic (ΔG°′ ≈ +2870 kJ/mol glucose class, unverified); driven by photon energy (~8 photons per CO2 fixed class, unverified)
15. SELECTIVITY: RuBisCO oxygenates RuBP ~25–30% of the time → photorespiration loss (C2 pathway)
16. YIELD: quantum yield ~8–10 photons/CO2 fixed maximum theoretical (unverified)
17. SIDE_REACTIONS: photorespiration (RuBisCO oxygenase activity → 2-phosphoglycolate → CO2 loss); ROS formation at PSI/PSII under stress
18. LIMITATIONS: RuBisCO slow + oxygenase side activity; C3 plants lose ~25–30% fixed carbon to photorespiration under hot/dry conditions
19. SAFETY: none at organism level; laboratory photosynthesis studies standard precautions
20. REPRESENTATIVE_SCOPE: all oxygenic photoautotrophs — cyanobacteria, algae, plants; anoxygenic variants (green/ purple bacteria) use H2S etc. instead of H2O
21. HISTORICAL_NOTE: Priestley/Scheele oxygen discovery 1770s; Calvin cycle elucidated 1950s (Calvin Nobel 1961)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: foundation of nearly all food chains; global primary productivity; artificial photosynthesis research for solar fuels
23. RELATED_REACTIONS: RXN-000090 (nitrogenase — other N2 fixation), RXN-000002 (water splitting reverse)
24. RELATED_MECHANISMS: MECH-PSII-OEC; MECH-RuBisCO; light-harvesting complexes
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031 biochemistry; D082 metabolism; D074 solar fuels

### RXN-000082 — Hexokinase: glucose phosphorylation
1. RXN_ID: RXN-000082
2. NAME: Hexokinase reaction — glucose → glucose-6-phosphate
3. CLASSIFICATION: biochemical; glycolysis; kinase
4. BALANCED_EQUATION: C6H12O6 + ATP4− (C10H12N5O13P3^4−) → glucose-6-phosphate^2− (C6H11O9P^2−) + ADP3− (C10H12N5O10P2^3−) + H+
   (atoms verified: C16 H24 N5 O19 P3, charge −4 both sides)
5. REACTANTS: 1 mol glucose; 1 mol ATP4−; Mg2+ cofactor (enzyme-bound)
6. PRODUCTS: 1 mol glucose-6-phosphate; 1 mol ADP3−; 1 mol H+
7. CONDITIONS: cytosolic pH ~7; Mg2+ required; product inhibited by G6P (feedback)
8. SOLVENT: aqueous cytosol
9. CATALYST_OR_INITIATOR: hexokinase I–IV isozymes (Mg2+-dependent)
10. TEMPERATURE: ~37 °C physiological (species range, unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-KinaseMechanism (ATP γ-phosphoryl transfer via associative or dissociative pathway — hexokinases use associative-like; see MECH notes)
13. KINETICS: Michaelis–Menten; Km(glucose) ~0.1 mM class for hexokinase I (unverified); inhibited by glucose-6-phosphate
14. THERMODYNAMICS: ΔG°′ ≈ −16.7 kJ/mol (near-equilibrium but pulled forward by low G6P); cellular ΔG ≈ −33 kJ/mol (unverified figures)
15. SELECTIVITY: phosphorylates glucose, mannose, fructose (hexokinase I); glucokinase (IV) specific for glucose, high Km
16. YIELD: quantitative conversion under cellular conditions
17. SIDE_REACTIONS: ATP hydrolysis uncoupled minor; hexokinase dead-end complexes with glucose-6-P
18. LIMITATIONS: rate-limited by glucose availability; allosteric regulation tissue-specific
19. SAFETY: none (physiological)
20. REPRESENTATIVE_SCOPE: first committed step of glycolysis; also galactose metabolism via galactokinase parallel
21. HISTORICAL_NOTE: Meyerhof/Embden glycolysis work 1920s–30s; hexokinase discovered 1927 (Batelli)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: universal first step of glucose utilization; diagnostic enzyme (glucose-6-phosphate dehydrogenase deficiency context); target of metabolic research
23. RELATED_REACTIONS: RXN-000083 (PFK next step), RXN-000084 (GAPDH)
24. RELATED_MECHANISMS: MECH-KinaseMechanism; phosphoryl transfer transition state
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D082; Lehninger Principles of Biochemistry

### RXN-000083 — Phosphofructokinase: committed glycolysis step
1. RXN_ID: RXN-000083
2. NAME: Phosphofructokinase-1 (PFK-1): fructose-6-phosphate → fructose-1,6-bisphosphate
3. CLASSIFICATION: biochemical; glycolysis; kinase (rate-limiting)
4. BALANCED_EQUATION: fructose-6-phosphate^2− + ATP4− → fructose-1,6-bisphosphate^4− + ADP3− + H+
   (protonation states per file note; atom/charge balance verified analogously to RXN-000082)
5. REACTANTS: 1 mol fructose-6-phosphate; 1 mol ATP4−; Mg2+
6. PRODUCTS: 1 mol fructose-1,6-bisphosphate; 1 mol ADP3−; 1 mol H+
7. CONDITIONS: cytosolic; allosterically regulated (ATP/AMP/citrate/F2,6BP); irreversible committed step
8. SOLVENT: aqueous cytosol
9. CATALYST_OR_INITIATOR: PFK-1 (Mg2+ or Mn2+ dependent)
10. TEMPERATURE: ~37 °C physiological
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-KinaseMechanism; allosteric regulation via quaternary structure changes (R/T states)
13. KINETICS: Michaelis–Menten with allosteric sigmoid kinetics; major flux-control point of glycolysis
14. THERMODYNAMICS: ΔG°′ ≈ −14.2 kJ/mol (unverified); cellular ΔG large negative — essentially irreversible
15. SELECTIVITY: phosphorylates F6P C-1 specifically; PFK-2 makes F2,6BP (different enzyme)
16. YIELD: quantitative under cellular conditions
17. SIDE_REACTIONS: none significant; regulatory metabolites modulate not consume
18. LIMITATIONS: single point of no return — committed to glycolysis; regulated by energy charge
19. SAFETY: none
20. REPRESENTATIVE_SCOPE: PFK-1 in glycolysis; PFK-2 in gluconeogenesis regulation (makes F2,6BP activator)
21. HISTORICAL_NOTE: Cori & Cori demonstrated irreversibility 1930s; allosteric regulation elucidated 1960s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: primary regulatory enzyme of glycolysis; metabolic disease target (PFK deficiency → glycogen storage disease type VII)
23. RELATED_REACTIONS: RXN-000082 (prior step), RXN-000084 (aldolase next)
24. RELATED_MECHANISMS: MECH-KinaseMechanism; allosteric regulation; F2,6BP signaling
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D082; metabolic regulation texts

### RXN-000084 — Glyceraldehyde-3-phosphate dehydrogenase (GAPDH)
1. RXN_ID: RXN-000084
2. NAME: GAPDH: glyceraldehyde-3-phosphate → 1,3-bisphosphoglycerate (NAD+ reduction)
3. CLASSIFICATION: biochemical; glycolysis; dehydrogenase
4. BALANCED_EQUATION: glyceraldehyde-3-phosphate + NAD+ + HPO4^2− → 1,3-bisphosphoglycerate + NADH + H+
   (cofactor formulas per file note; organic moiety and phosphate balance verified)
5. REACTANTS: 1 mol G3P; 1 mol NAD+; 1 mol inorganic phosphate (Pi); enzyme-bound Cys residue
6. PRODUCTS: 1 mol 1,3-bisphosphoglycerate; 1 mol NADH; 1 mol H+
7. CONDITIONS: cytosolic; NAD+ availability links glycolysis to redox state; reversible
8. SOLVENT: aqueous cytosol
9. CATALYST_OR_INITIATOR: GAPDH (NAD+-dependent isozyme; also NADP+-dependent variants)
10. TEMPERATURE: ~37 °C physiological
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-GAPDHMechanism (Cys-SH forms thiohemiacetal → hydride transfer to NAD+ → thioester → Pi attack → acyl phosphate; covalent catalysis)
13. KINETICS: ping-pong bi-bi mechanism; Km values micromolar–millimolar (unverified); inhibited by NADH
14. THERMODYNAMICS: ΔG°′ ≈ +6.3 kJ/mol (near equilibrium, pulled forward by phosphoglycerate kinase + low product)
15. SELECTIVITY: specific for aldehyde-3-P (also glyceraldehyde); NAD+ vs NADP+ isozyme selectivity
16. YIELD: quantitative under cellular conditions
17. SIDE_REACTIONS: oxidative stress → GAPDH inactivation by ROS (Cys oxidation); moonlighting functions (DNA repair, membrane trafficking)
18. LIMITATIONS: NAD+ regeneration required (LDH or ETC); oxidative inactivation in disease
19. SAFETY: none
20. REPRESENTATIVE_SCOPE: glycolysis step 6; Calvin cycle reverse reaction (GAPDH works both directions); gluconeogenesis reverse
21. HISTORICAL_NOTE: Warburg/NAD+ discovery context; GAPDH mechanism (thioester) established 1950s–60s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: first NADH-generating glycolytic step; ubiquitous housekeeping enzyme; clinical biomarker (serum GAPDH in cell lysis)
23. RELATED_REACTIONS: RXN-000085 (LDH regenerates NAD+), RXN-000087 (citrate synthase uses acetyl-CoA downstream)
24. RELATED_MECHANISMS: MECH-GAPDHMechanism; hydride transfer to NAD+; thioester intermediate
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D082; enzyme mechanism reviews

### RXN-000085 — Lactate dehydrogenase
1. RXN_ID: RXN-000085
2. NAME: LDH: pyruvate + NADH + H+ → lactate + NAD+ (anaerobic NAD+ regeneration)
3. CLASSIFICATION: biochemical; glycolysis; dehydrogenase
4. BALANCED_EQUATION: pyruvate (C3H3O3−) + NADH + H+ → lactate (C3H5O3−) + NAD+   (organic moiety balanced; cofactors per file note)
5. REACTANTS: 1 mol pyruvate; 1 mol NADH; 1 mol H+
6. PRODUCTS: 1 mol lactate; 1 mol NAD+
7. CONDITIONS: cytosolic; anaerobic conditions favor forward; equilibrium near unity (ΔG°′ ≈ −25 kJ/mol class but cellular ratio decides direction, unverified)
8. SOLVENT: aqueous cytosol
9. CATALYST_OR_INITIATOR: LDH-A (muscle) / LDH-B (heart) isozymes
10. TEMPERATURE: ~37 °C physiological
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-DehydrogenaseMechanism (hydride transfer from NADH to pyruvate C=O → lactate; His residue protonates alkoxide)
13. KINETICS: Michaelis–Menten; Km(pyruvate) ~mM, Km(NADH) ~μM (unverified); product inhibited by lactate/NAD+
14. THERMODYNAMICS: near-equilibrium — direction set by NADH/NAD+ and pyruvate/lactate ratios (mass action)
15. SELECTIVITY: specific for pyruvate/lactate; also reduces α-ketoacids weakly; isozyme tissue distribution diagnostic (LDH flip in MI)
16. YIELD: quantitative under cellular conditions
17. SIDE_REACTIONS: none significant; LDH isozyme pattern clinical diagnostic
18. LIMITATIONS: only regenerates NAD+ anaerobically; lactate export via MCT transporters
19. SAFETY: none
20. REPRESENTATIVE_SCOPE: anaerobic glycolysis endpoint (muscle exertion); Cori cycle lactate shuttle liver↔muscle; cancer Warburg metabolism elevated LDH-A
21. HISTORICAL_NOTE: LDH isozyme discovery (Appella & Markert 1961) diagnostic milestone
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: anaerobic ATP generation; lactate clinical biomarker; cancer metabolism marker; enzymatic synthesis of chiral alcohols uses engineered LDH (industrial biocatalysis)
23. RELATED_REACTIONS: RXN-000084 (GAPDH produces NADH consumed here)
24. RELATED_MECHANISMS: MECH-DehydrogenaseMechanism; hydride transfer stereochemistry (A-side of NADH)
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D082; clinical enzymology

### RXN-000086 — Alcohol dehydrogenase
1. RXN_ID: RXN-000086
2. NAME: ADH: ethanol + NAD+ → acetaldehyde + NADH + H+
3. CLASSIFICATION: biochemical; fermentation; dehydrogenase
4. BALANCED_EQUATION: ethanol (C2H6O) + NAD+ → acetaldehyde (C2H4O) + NADH + H+   (organic moiety balanced; cofactors per file note)
5. REACTANTS: 1 mol ethanol; 1 mol NAD+
6. PRODUCTS: 1 mol acetaldehyde; 1 mol NADH; 1 mol H+
7. CONDITIONS: cytosolic (liver, yeast); zinc-dependent ADH I class; reversible
8. SOLVENT: aqueous cytosol
9. CATALYST_OR_INITIATOR: alcohol dehydrogenase (Zn2+-dependent; also iron-dependent in some organisms)
10. TEMPERATURE: ~37 °C physiological
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-DehydrogenaseMechanism (Zn2+ polarizes alcohol O; hydride transfer to NAD+; reverse direction reduces acetaldehyde)
13. KINETICS: Michaelis–Menten; Km(ethanol) ~mM class (unverified); methanol is also an ADH substrate (oxidized to formaldehyde — the toxic intermediate in methanol poisoning)
14. THERMODYNAMICS: ΔG°′ ≈ +25 kJ/mol favors ethanol oxidation? direction depends on NAD+/NADH ratio — in liver favors acetaldehyde formation (detoxification)
15. SELECTIVITY: primary alcohols preferred; methanol/ethanol/isopropanol substrates; secondary slower
16. YIELD: quantitative enzymatic conversion
17. SIDE_REACTIONS: acetaldehyde toxic intermediate (carcinogen); formaldehyde from methanol more toxic
18. LIMITATIONS: NAD+ supply limits rate; acetaldehyde accumulation causes flushing (ALDH2 deficiency)
19. SAFETY: ethanol/acetaldehyde handled per alcohol safety; enzyme itself benign
20. REPRESENTATIVE_SCOPE: ethanol metabolism (liver ADH → acetaldehyde → ALDH → acetate); yeast fermentation reverse (ADH reduces acetaldehyde to ethanol)
21. HISTORICAL_NOTE: ADH among first enzymes crystallized (Neelin 1920s–30s); isozyme polymorphism discovered later
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ethanol detoxification; fermentation ethanol production (yeast ADH); industrial biocatalysis for chiral alcohols; forensic alcohol metabolism
23. RELATED_REACTIONS: RXN-000085 (LDH parallel), RXN-000076 (chemical oxidation contrast)
24. RELATED_MECHANISMS: MECH-DehydrogenaseMechanism; Zn2+ Lewis acid catalysis
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D085 toxicology; D077 food chemistry

### RXN-000087 — Citrate synthase
1. RXN_ID: RXN-000087
2. NAME: Citrate synthase: acetyl-CoA + oxaloacetate + H2O → citrate + CoA-SH
3. CLASSIFICATION: biochemical; TCA cycle; acyl transfer
4. BALANCED_EQUATION: acetyl-CoA + oxaloacetate + H2O → citrate + CoA-SH   (CoA formulas abbreviated per file note; carbon skeleton balanced: C2+C4→C6)
5. REACTANTS: 1 mol acetyl-CoA; 1 mol oxaloacetate; 1 mol H2O
6. PRODUCTS: 1 mol citrate; 1 mol CoA-SH
7. CONDITIONS: mitochondrial matrix; NADH/ATP inhibit, ADP stimulates; highly exergonic committed step
8. SOLVENT: aqueous matrix
9. CATALYST_OR_INITIATOR: citrate synthase (dimeric; His residue base catalysis)
10. TEMPERATURE: ~37 °C physiological
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-CitrateSynthase (acetyl-CoA enolate-like attack on oxaloacetate C=O → citryl-CoA → hydrolysis releases citrate + CoA; ordered bi-bi mechanism)
13. KINETICS: ordered bi-bi; Km(oxaloacetate) μM, Km(acetyl-CoA) mM class (unverified); near-irreversible physiologically
14. THERMODynamics: ΔG°′ ≈ −31.5 kJ/mol (unverified); cellular ΔG large negative — pulls TCA cycle
15. SELECTIVITY: specific condensation; citrate then isomerized to isocitrate by aconitase
16. YIELD: quantitative under cellular conditions
17. SIDE_REACTIONS: none significant; inhibited by NADH, ATP, succinyl-CoA, citrate
18. LIMITATIONS: acetyl-CoA availability (from pyruvate dehydrogenase or fatty acid oxidation)
19. SAFETY: none
20. REPRESENTATIVE_SCOPE: first committed TCA step; also glyoxylate cycle variant (isocitrate lyase bypass for gluconeogenesis from acetate)
21. HISTORICAL_NOTE: citrate synthase mechanism (Ping-Pong vs ternary) debated historically; ordered bi-bi established
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: entry point of acetyl units into TCA; rate-limiting; metabolic disease biomarker
23. RELATED_REACTIONS: RXN-000084 (GAPDH supplies NADH), RXN-000082/83 (glycolysis feeds pyruvate→acetyl-CoA)
24. RELATED_MECHANISMS: MECH-CitrateSynthase; thioester enolate chemistry; ordered bi-bi kinetics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D082; TCA cycle reviews

### RXN-000088 — ATP synthase (chemiosmotic phosphorylation)
1. RXN_ID: RXN-000088
2. NAME: ATP synthase: ADP + Pi + H+ → ATP + H2O (simplified single-proton form)
3. CLASSIFICATION: biochemical; oxidative phosphorylation; bioenergetics
4. BALANCED_EQUATION: ADP3− (C10H12N5O10P2^3−) + HPO4^2− + H+ → ATP4− (C10H12N5O13P3^4−) + H2O
   (atoms: C10 H14? verify: LHS H = 12+1+1 = 14, O = 10+4 = 14? ADP O10 + Pi O4 = O14; RHS ATP O13 + H2O O1 = O14 ✓; charge LHS −3−2+1 = −4, RHS −4 ✓)
5. REACTANTS: 1 mol ADP3−; 1 mol HPO4^2−; 1 mol H+ (delivered via proton motive force; stoichiometry ~3–4 H+/ATP including transport, unverified)
6. PRODUCTS: 1 mol ATP4−; 1 mol H2O
7. CONDITIONS: inner mitochondrial (or thylakoid/chloroplast) membrane; proton gradient Δp ~150–200 mV (unverified); rotational catalysis
8. SOLVENT: membrane-bound; aqueous phases both sides
9. CATALYST_OR_INITIATOR: ATP synthase F1Fo complex (c-ring rotor, γ-shaft, ε/δ/α3β3 stator)
10. TEMPERATURE: ~37 °C physiological
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-ATPSynthase (proton flow through Fo drives c-ring rotation → γ-shaft rotation → catalytic site conformational cycling L→T→O states; binding-change mechanism — established)
13. KINETICS: ~100–400 ATP/s/enzyme turnover class (unverified); reversible — can hydrolyze ATP to pump protons when gradient absent
14. THERMODYNAMICS: ΔG for synthesis ≈ +30.5 kJ/mol ATP at cellular concentrations (unverified); driven by proton motive force
15. SELECTIVITY: synthesizes ATP specifically; Fo conducts only H+ (some organisms Na+)
16. YIELD: ~3–4 H+/ATP translocated (unverified range; c-ring stoichiometry varies by species)
17. SIDE_REACTIONS: ATP hydrolysis mode when uncoupled (oligomycin-sensitive); proton leak bypasses synthase (uncoupling proteins)
18. LIMITATIONS: depends entirely on upstream proton gradient (ETC or photosynthesis); inhibited by oligomycin
19. SAFETY: none
20. REPRESENTATIVE_SCOPE: mitochondria (oxidative phosphorylation), chloroplasts (photophosphorylation), bacteria; V-type and P-type ATPases related but different
21. HISTORICAL_NOTE: Mitchell chemiosmotic hypothesis 1961 (Nobel 1978); Boyer binding-change mechanism (Nobel 1997); Walker structure 1994
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: produces ~>90% of cellular ATP in aerobic organisms; rotatory motor paradigm in nanotechnology (molecular machines — see D098)
23. RELATED_REACTIONS: RXN-000081 (photosynthesis supplies gradient), ETC records in biochem file
24. RELATED_MECHANISMS: MECH-ATPSynthase; chemiosmosis; binding-change catalysis
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D028; Mitchell Nobel lecture; Boyer reviews

### RXN-000089 — Carbonic anhydrase reaction
1. RXN_ID: RXN-000089
2. NAME: Carbonic anhydrase: CO2 + H2O ⇌ HCO3− + H+
3. CLASSIFICATION: biochemical; acid–base; metalloenzyme
4. BALANCED_EQUATION: CO2 + H2O ⇌ HCO3− + H+   (atoms: C1 O3 H2 → HCO3 C1 H1 O3 + H+ → H2 ✓; charge 0 = −1+1 ✓)
5. REACTANTS: 1 mol CO2; 1 mol H2O
6. PRODUCTS: 1 mol bicarbonate; 1 mol H+ (reversible)
7. CONDITIONS: cytosol/RBC/renal tubule; Zn2+ active site; pH-dependent direction
8. SOLVENT: aqueous
9. CATALYST_OR_INITIATOR: carbonic anhydrase II (Zn2+-dependent); also α/β/γ classes (some Fe2+/Mn2+)
10. TEMPERATURE: ~37 °C physiological
11. PRESSURE: ~1 atm CO2
12. MECHANISM_LINK: MECH-CarbonicAnhydrase (Zn2+-OH nucleophile attacks CO2 → zinc-bound bicarbonate → proton transfer via His shuttle → release; two-step mechanism established)
13. KINETICS: among fastest known enzymes — kcat ~10^6 s−1 class for CA II (unverified exact); diffusion-limited regime approached
14. THERMODYNAMICS: equilibrium pKa ~6.3 for H2CO3/HCO3− apparent (includes dissolved CO2); direction follows pH/CO2 gradients
15. SELECTIVITY: specific CO2 hydration; also esterase activity minor (physiological relevance debated)
16. YIELD: catalytic — enzyme not consumed
17. SIDE_REACTIONS: metal ion inhibition (acetazolamide sulfonamide drugs); CO2 escape to air competes in RBC (carbon monoxide also binds Zn weakly)
18. LIMITATIONS: requires Zn2+ (chelator sensitivity); product inhibition by bicarbonate/sulfonamides
19. SAFETY: none (physiological); inhibitor drugs (acetazolamide) used therapeutically
20. REPRESENTATIVE_SCOPE: CO2 transport (RBC), renal bicarbonate reabsorption, gastric acid secretion (parietal cells), bone remodeling, photosynthesis CO2 supply
21. HISTORICAL_NOTE: discovered 1939 (Meldrum & Mann); fastest-enzyme status classic biochemistry demonstration; sulfonamide drugs (Mann & Keilin work)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: essential for CO2 transport/buffering; drug target (glaucoma, altitude sickness, epilepsy); biomimetic CO2 capture catalysts research
23. RELATED_REACTIONS: RXN-000081 (photosynthesis CO2 supply), RXN-000090 (nitrogenase context)
24. RELATED_MECHANISMS: MECH-CarbonicAnhydrase; Zn2+ Lewis acid activation; proton shuttle
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D014 bioinorganic; D080 water/CO2 chemistry

### RXN-000090 — Nitrogenase reaction
1. RXN_ID: RXN-000090
2. NAME: Nitrogenase: N2 reduction to ammonia (biological nitrogen fixation)
3. CLASSIFICATION: biochemical; nitrogen fixation; metalloenzyme
4. BALANCED_EQUATION: N2 + 8 H+ + 8 e− + 16 ATP → 2 NH3 + H2 + 16 ADP + 16 Pi
   (cofactor notation per file note; redox balance: N2 gains 6 e−, 2 e− lost to H2 — consistent with equation; ATP/ADP shorthand)
5. REACTANTS: 1 mol N2; 8 mol H+; 8 mol e− (ferredoxin/flavodoxin); 16 mol ATP
6. PRODUCTS: 2 mol NH3; 1 mol H2; 16 mol ADP; 16 mol Pi
7. CONDITIONS: anaerobic (nitrogenase O2-labile); FeMo-cofactor active site; Mg2+/ATP required; reducing equivalents from ferredoxin
8. SOLVENT: aqueous cytoplasm (bacteria) / heterocyst (cyanobacteria)
9. CATALYST_OR_INITIATOR: MoFe nitrogenase (NifDK) + Fe protein (NifH) cycle
10. TEMPERATURE: ~25–30 °C mesophilic (unverified); very slow enzyme (~5 s per N2 turnover class, unverified)
11. PRESSURE: ~1 atm N2
12. MECHANISM_LINK: MECH-Nitrogenase (Thorneley–Lowe kinetic scheme: Fe protein binds/dissociates per electron transfer; E1–E8 states with H2 release obligatory; mechanism partly established, detailed E-state chemistry debated)
13. KINETICS: ~2 ATP/e− (16 ATP/N2); rate ~2–5 s−1 per FeMo-cofactor class (unverified); inhibited by O2, ADP, NH3
14. THERMODYNAMICS: highly endergonic (ATP-driven); H2 evolution obligatory (~25% electron loss to H2)
15. SELECTIVITY: N2 → NH3 selective vs other substrates; also reduces C2H2 (acetylene reduction assay diagnostic), CO, N3−
16. YIELD: catalytic; ~75% electron efficiency to NH3 (25% to H2 obligatory)
17. SIDE_REACTIONS: obligatory H2 evolution (unavoidable); O2 inactivation requires protection mechanisms (heterocysts, leghemoglobin)
18. LIMITATIONS: extreme O2 sensitivity; very slow; ATP cost high (compared to Haber–Bosch energy but renewable-driven)
19. SAFETY: none (physiological); laboratory nitrogenase assays standard precautions
20. REPRESENTATIVE_SCOPE: diazotrophic bacteria (Rhizobium-legume symbiosis, free-living Azotobacter, cyanobacteria); alternative nitrogenases (V, Fe-only) in some organisms
21. HISTORICAL_NOTE: nitrogen fixation demonstrated 1880s–1890s; nitrogenase purified 1960 (Mortenson/Bulen/LeComte); FeMo-cofactor structure 1990s–2000s (Rees, Hoffman, Dean)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: biological N2 fixation supplies ~40–50% of reactive nitrogen for agriculture class (unverified); Haber–Bosch ~50–60%; biofertilizer research; artificial nitrogenase catalysts research frontier
23. RELATED_REACTIONS: RXN-000003 (Haber–Bosch industrial analog)
24. RELATED_MECHANISMS: MECH-Nitrogenase; Thorneley–Lowe scheme; FeMo-cofactor E-states
25. STATUS_AND_EVIDENCE: established overall; detailed elementary mechanism partially proposed
26. REFERENCES_OR_CROSS_REFS: D031/D014 bioinorganic; Hoffman/Rees reviews; Burgess "The Nitrogen Cycle"

### RXN-000091 — Amylase starch hydrolysis
1. RXN_ID: RXN-000091
2. NAME: α-Amylase hydrolysis of starch → maltose/glucose
3. CLASSIFICATION: biochemical; carbohydrate metabolism; hydrolase
4. BALANCED_EQUATION: (C6H10O5)n + n H2O → ~n C6H12O6   (approximation — actual products are maltose (C12H22O11), glucose, and limit dextrins; written for average glucose-unit stoichiometry)
5. REACTANTS: 1 mol starch glucan unit; 1 mol H2O per glycosidic bond cleaved
6. PRODUCTS: maltose, glucose, maltotriose, limit dextrins (product mix enzyme-dependent)
7. CONDITIONS: salivary/pancreatic α-amylase pH ~6.7–7.0; needs Ca2+/Cl−; 37 °C physiological
8. SOLVENT: aqueous
9. CATALYST_OR_INITIATOR: α-amylase (endo-acting); requires Ca2+ cofactor
10. TEMPERATURE: ~37 °C physiological
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-GlycosidaseMechanism (retaining glycosidase: Asp nucleophile → covalent glycosyl-enzyme intermediate → water attacks → product; two-step Koshland mechanism)
13. KINETICS: Michaelis–Menten; endo-acting random cleavage of α-1,4 linkages; product profile depends on substrate structure
14. THERMODYNAMICS: hydrolysis favorable (ΔG ≈ −15 to −20 kJ/mol per bond class, unverified)
15. SELECTIVITY: α-1,4-glucosidic bonds only; does NOT cleave α-1,6 branch points (pullulanase/isoamylase needed) or β linkages (cellulase)
16. YIELD: quantitative starch digestion; final glucose via maltase/brush-border enzymes
17. SIDE_REACTIONS: none; resistant starch (RS3 retrograded amylose) escapes digestion — nutritional significance
18. LIMITATIONS: cannot cleave α-1,6 or β bonds; limit dextrins need debranching enzymes
19. SAFETY: none (food-grade enzyme)
20. REPRESENTATIVE_SCOPE: dietary starch digestion (salivary + pancreatic amylase); industrial starch saccharification (glucose syrups, high-fructose corn syrup via glucoamylase + glucose isomerase)
21. HISTORICAL_NOTE: amylase one of first enzymes studied (Payen & Persoz 1833); industrial enzyme since 19th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: starch → fermentable sugars for brewing/bioethanol; HFCS production; clinical amylase blood test (pancreatitis marker)
23. RELATED_REACTIONS: RXN-000092 (protease parallel), RXN-000081 (photosynthesis makes starch)
24. RELATED_MECHANISMS: MECH-GlycosidaseMechanism; retaining vs inverting glycosidases; glycosylation chemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D077 food chemistry; enzyme technology reviews

### RXN-000092 — Serine protease peptide hydrolysis (generic)
1. RXN_ID: RXN-000092
2. NAME: Serine protease catalysis: peptide bond + H2O → cleaved peptides
3. CLASSIFICATION: biochemical; proteolysis; hydrolase (covalent catalysis)
4. BALANCED_EQUATION: R–CO–NH–CHR′–CO–NR″ + H2O → R–COOH + H2N–CHR′–CO–NR″   (generic peptide hydrolysis; atoms balanced by inspection — peptide bond C–N + H2O → COOH + NH)
5. REACTANTS: 1 mol peptide bond; 1 mol H2O; catalytic triad Ser–His–Asp
6. PRODUCTS: 2 mol peptide fragments (C-terminal acid + N-terminal amine)
7. CONDITIONS: pH ~7–8 physiological; trypsin/chymotrypsin/elastase family examples
8. SOLVENT: aqueous
9. CATALYST_OR_INITIATOR: serine protease (catalytic triad); zymogen regulation (trypsinogen → trypsin)
10. TEMPERATURE: ~37 °C physiological
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-SerineProtease (His activates Ser → Ser-O− attacks peptide C=O → tetrahedral intermediate → collapse expels amine → acyl-enzyme intermediate → water deacylates → product; two-step covalent catalysis — established)
13. KINETICS: Michaelis–Menten; kcat/Km specificity constants; trypsin cleaves after Lys/Arg, chymotrypsin after aromatics
14. THERMODYNAMICS: hydrolysis favorable; essentially irreversible under physiological conditions
15. SELECTIVITY: residue-specific (trypsin = Lys/Arg C-side; chymotrypsin = Phe/Tyr/Trp; elastase = Ala/Val/Gly)
16. YIELD: catalytic; complete digestion with protease cocktail
17. SIDE_REACTIONS: autolysis if zymogen control fails (pancreatitis); inhibitor sensitivity (serpins — α1-antitrypsin)
18. LIMITATIONS: specific cleavage only; disulfide-rich proteins need pretreatment (DTT/heat); membrane proteins need solubilization
19. SAFETY: trypsin powder irritant; digestive enzymes physiological — standard precautions
20. REPRESENTATIVE_SCOPE: digestive proteases (pepsin, trypsin, chymotrypsin); blood clotting cascade (thrombin, factor Xa); complement system; apoptosis caspases (cysteine proteases related)
21. HISTORICAL_NOTE: chymotrypsin mechanism established 1950s (Northrop, Walsh, Neurath); serine protease paradigm for covalent catalysis
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: protein digestion; blood coagulation; complement immunity; industrial proteases (detergents, leather, brewing); drug targets (anticoagulants)
23. RELATED_REACTIONS: RXN-000091 (glycosidase parallel), RXN-000046 (nitrile hydrolysis chemical analog)
24. RELATED_MECHANISMS: MECH-SerineProtease; MECH-AcylSubstitution enzyme variant; oxyanion hole
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D083; enzyme mechanism classics

### RXN-000093 — Transamination (alanine aminotransferase)
1. RXN_ID: RXN-000093
2. NAME: Transamination: alanine + α-ketoglutarate ⇌ pyruvate + glutamate
3. CLASSIFICATION: biochemical; amino acid metabolism; aminotransferase
4. BALANCED_EQUATION: alanine (C3H7NO2) + α-ketoglutarate (C5H6O5) ⇌ pyruvate (C3H4O3) + glutamate (C5H9NO4)
   (atoms: C8 H13 N O7 both sides ✓; charge −2 both sides at biochemical protonation)
5. REACTANTS: 1 mol alanine; 1 mol α-ketoglutarate; PLP cofactor (enzyme-bound)
6. PRODUCTS: 1 mol pyruvate; 1 mol glutamate
7. CONDITIONS: cytosolic; PLP-dependent aminotransferase; near-equilibrium (direction by mass action)
8. SOLVENT: aqueous cytosol
9. CATALYST_OR_INITIATOR: alanine aminotransferase (ALT/SGPT); PLP coenzyme
10. TEMPERATURE: ~37 °C physiological
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: MECH-Transaminase (PLP forms external aldimine with amino acid → α-proton abstraction → quinonoid intermediate → ketimine hydrolysis releases keto acid → PMP transfers amino group to α-ketoglutarate; double-displacement ping-pong)
13. KINETICS: ping-pong bi-bi; ALT elevated in liver damage (clinical biomarker SGPT/ALT)
14. THERMODYNAMICS: near-equilibrium; ΔG°′ ≈ +0.3 kJ/mol class (unverified) — direction depends on substrate/product ratios
15. SELECTIVITY: transfers amino group between amino acids and α-keto acids; links amino acid catabolism to TCA (α-KG/glutamate hub)
16. YIELD: catalytic; near-equilibrium conversion
17. SIDE_REACTIONS: none significant; PLP cofactor tightly bound; requires B6 vitamin status
18. LIMITATIONS: equilibrium not complete conversion; requires α-keto acid partner
19. SAFETY: none
20. REPRESENTATIVE_SCOPE: amino acid catabolism entry; glucose-alanine cycle (muscle→liver nitrogen shuttle); clinical ALT/AST liver function tests
21. HISTORICAL_NOTE: transamination discovered 1930 (Braunstein & Kritzmann); PLP mechanism elucidated 1960s (Eisenberg, Kisluik, Christiansen)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: links amino acid metabolism to energy metabolism; nitrogen disposal via glutamate → urea cycle; clinical diagnostic cornerstone
23. RELATED_REACTIONS: RXN-000087 (citrate synthase — α-KG feeds TCA), RXN-000082 (glycolysis supplies pyruvate)
24. RELATED_MECHANISMS: MECH-Transaminase; PLP chemistry (quinonoid intermediate); ping-pong kinetics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D031/D082/D085; clinical enzymology

### RXN-000094 — Hydrogen–oxygen fuel cell (PEMFC overall)
1. RXN_ID: RXN-000094
2. NAME: Proton-exchange membrane fuel cell overall reaction: H2 + ½O2 → H2O + electricity
3. CLASSIFICATION: industrial; electrochemistry; energy conversion
4. BALANCED_EQUATION: 2 H2(g) + O2(g) → 2 H2O(l)   (electricity + heat generated; written as 2H2 + O2 → 2H2O)
   anode: H2 → 2H+ + 2e−; cathode: ½O2 + 2H+ + 2e− → H2O
5. REACTANTS: 2 mol H2; 1 mol O2
6. PRODUCTS: 2 mol H2O; electrical work + heat
7. CONDITIONS: PEMFC: H2 anode, air/O2 cathode, Nafion membrane ~80 °C; alkaline variants possible
8. SOLVENT: solid polymer electrolyte membrane
9. CATALYST_OR_INITIATOR: Pt/C electrocatalysts both electrodes (~0.025–0.05 mg Pt/cm2 class, unverified)
10. TEMPERATURE: ~60–90 °C PEMFC operating (unverified)
11. PRESSURE: ~1–3 bar H2/air typical (unverified)
12. MECHANISM_LINK: H2 oxidation (HOR) at Pt anode + O2 reduction (ORR) at Pt cathode; see MECH-HER/OER analog notes in mechanisms_inorganic_biochem.md
13. KINETICS: ORR sluggish (Tafel slope ~60–120 mV/dec, 4e− pathway); HOR fast; mass transport limits at high current
14. THERMODYNAMICS: ΔG = −237.1 kJ/mol H2O → max theoretical efficiency ~83% (ΔG/ΔH); practical stack ~40–60% (unverified)
15. SELECTIVITY: ORR → H2O selective vs H2O2 2e− pathway (Pt favors 4e−); fuel crossover through membrane minor
16. YIELD: electrical efficiency ~40–60% practical; heat recoverable (CHP systems)
17. SIDE_REACTIONS: H2O2 intermediate at cathode (2e− pathway minority); Pt dissolution at high potentials; carbon corrosion at cathode during start/stop
18. LIMITATIONS: Pt cost/loading; H2 storage/transport infrastructure; membrane durability; water management critical
19. SAFETY: H2 flammable; high-pressure gas; Pt catalyst handling — standard fuel-cell precautions
20. REPRESENTATIVE_SCOPE: PEMFC (vehicles, stationary); alkaline fuel cells (spacecraft heritage — Apollo); DMFC (methanol); SOFC (solid oxide, high T)
21. HISTORICAL_NOTE: Bacon alkaline fuel cell 1950s–60s; PEMFC Gemini/Apollo; modern automotive FCVs since 2014 (Mirai, Nexo)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: zero-emission power for vehicles/buses/generators; green-H2 end-use; research toward cheaper catalysts (non-Pt ORR)
23. RELATED_REACTIONS: RXN-000002 (electrolysis reverse), RXN-000096 (SMR H2 supply)
24. RELATED_MECHANISMS: ORR/HOR mechanisms; membrane proton conduction (Grotthuss)
25. STATUS_AND_EVIDENCE: established; commercial deployment growing
26. REFERENCES_OR_CROSS_REFS: D040 energy chemistry; D028 electrochemistry; D073 batteries/fuel cells

### RXN-000095 — Steam methane reforming (syngas production)
1. RXN_ID: RXN-000095
2. NAME: Steam methane reforming: CH4 + H2O → CO + 3 H2
3. CLASSIFICATION: industrial; heterogeneous catalysis; syngas
4. BALANCED_EQUATION: CH4(g) + H2O(g) → CO(g) + 3 H2(g)   (Δn = +2)
5. REACTANTS: 1 mol CH4; 1 mol H2O (steam)
6. PRODUCTS: 1 mol CO; 3 mol H2 (syngas, then WGS → more H2, see RXN-000096)
7. CONDITIONS: Ni/Al2O3 catalyst; ~700–900 °C; ~15–30 bar (unverified); sulfur-free feed required
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: Ni-based catalyst (Ni/Al2O3, Ni/MgAl2O4); precious-metal alternatives
10. TEMPERATURE: ~700–900 °C (unverified)
11. PRESSURE: ~15–30 bar typical (unverified)
12. MECHANISM_LINK: surface-mediated CH4 activation on Ni (C–H cleavage → CHx species → reaction with adsorbed O/H2O → CO + H2); mechanism partly established, details debated (unverified specifics)
13. KINETICS: endothermic; high T needed; equilibrium-limited; coke formation on Ni at low steam:carbon ratio
14. THERMODYNAMICS: ΔH° ≈ +206 kJ/mol CH4 (strongly endothermic); high T + low P favored; equilibrium conversion ~high at operating conditions
15. SELECTIVITY: CO + H2 selective vs CO2 (WGS shifts downstream); trace CH4 slip, coke, higher hydrocarbons
16. YIELD: CH4 conversion >90% typical industrial (unverified); syngas H2:CO ratio ~3:1 pre-WGS
17. SIDE_REACTIONS: coke deposition (C + H2O → CO + H2 gasification reverse); methanation reverse at low T; sintering of Ni catalyst
18. LIMITATIONS: endothermic energy demand; coke sensitivity to S/Cl poisons; equilibrium CH4 slip requires recycle/PSA
19. SAFETY: H2/CO flammable+toxic; high T; pressurized; Ni dust pyrophoric — standard precautions
20. REPRESENTATIVE_SCOPE: natural gas → syngas for ammonia (Haber feed), methanol, FT fuels, H2 production
21. HISTORICAL_NOTE: SMR industrialized early 20th c. alongside Haber; still dominant H2/syngas route (>95% of H2 class, unverified)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: primary route to H2 for ammonia, refining, fuel cells; syngas platform for chemicals; blue-H2 with CCS variant
23. RELATED_REACTIONS: RXN-000096 (WGS), RXN-000003 (Haber consumes H2), RXN-000097 (FT downstream)
24. RELATED_MECHANISMS: Ni surface catalysis; C–H activation; coke gasification
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036/D071; Ullmann's syngas; D072 petroleum

### RXN-000096 — Water–gas shift reaction
1. RXN_ID: RXN-000096
2. NAME: Water–gas shift: CO + H2O → CO2 + H2
3. CLASSIFICATION: industrial; heterogeneous catalysis; syngas upgrading
4. BALANCED_EQUATION: CO(g) + H2O(g) ⇌ CO2(g) + H2(g)   (exothermic, mildly; Δn = 0)
5. REACTANTS: 1 mol CO; 1 mol H2O (steam)
6. PRODUCTS: 1 mol CO2; 1 mol H2
7. CONDITIONS: two stages industrially — high-T shift ~350–450 °C (Fe3O4/Cr2O3 catalyst) then low-T shift ~200–250 °C (Cu/ZnO/Al2O3) for max conversion (unverified)
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: iron oxide (HT), copper-based (LT); ZnO promotion prevents sintering
10. TEMPERATURE: ~200–450 °C two-stage (unverified)
11. PRESSURE: ~10–40 bar (unverified)
12. MECHANISM_LINK: surface redox — CO oxidation + H2O reduction on catalyst; proposed mechanisms include associative carboxyl (formate) pathway on Cu (partly established, debated)
13. KINETICS: exothermic → low T thermodynamically favored but kinetically slow → two-stage design; rate inhibited by CO2/H2S poisons
14. THERMODYNAMICS: ΔH° ≈ −41 kJ/mol CO; K decreases with T; low-T stage approaches equilibrium
15. SELECTIVITY: CO → CO2 + H2 selective; trace CH4 methanation at LT stage (undesired); H2S poisons Cu catalyst
16. YIELD: overall CO conversion >99% after two stages + PSA (unverified)
17. SIDE_REACTIONS: methanation CO + 3H2 → CH4 + H2O at LT (minor); Boudouard carbon deposition on Fe catalyst if cooled improperly
18. LIMITATIONS: equilibrium-limited per stage; catalyst poisoning by S/Cl; heat integration (exotherm recovered as steam)
19. SAFETY: CO toxic; H2 flammable; pressurized hot gas; catalyst pyrophoric — standard precautions
20. REPRESENTATIVE_SCOPE: SMR syngas → H2-rich stream for NH3, methanol (needs CO-rich so partial shift), fuel cells
21. HISTORICAL_NOTE: WGS discovered 1780s (Fontana); industrial two-stage process mid-20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: converts CO to H2+CO2 — key H2 enrichment step; CO2 then captured (blue H2) or used in urea/methanol; fuel-cell CO cleanup (PROX variant for fuel processors)
23. RELATED_REACTIONS: RXN-000095 (SMR upstream), RXN-000003 (Haber), RXN-000108 (urea uses CO2)
24. RELATED_MECHANISMS: surface redox catalysis; formate mechanism (proposed for Cu)
25. STATUS_AND_EVIDENCE: established; mechanistic details partly proposed
26. REFERENCES_OR_CROSS_REFS: D036/D071; Ullmann's WGS

### RXN-000097 — Fischer–Tropsch synthesis (generic)
1. RXN_ID: RXN-000097
2. NAME: Fischer–Tropsch: syngas → hydrocarbons + water
3. CLASSIFICATION: industrial; heterogeneous catalysis; fuel synthesis
4. BALANCED_EQUATION: n CO + (2n+1) H2 → CnH2n+2 + n H2O   (alkane product; generic n; example n=8: 8CO + 17H2 → C8H18 + 8H2O)
   olefin variant: n CO + 2n H2 → CnH2n + n H2O
5. REACTANTS: n mol CO; (2n+1) mol H2 per mol alkane (syngas H2:CO ≈ 2:1)
6. PRODUCTS: CnH2n+2 (linear alkanes, α-olefins minor); n mol H2O
7. CONDITIONS: Fe or Co catalyst; ~200–350 °C; ~20–60 bar (unverified); slurry/ fixed-bed reactors
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: precipitated Fe (high-temp FT, Sasol) or supported Co (low-temp FT, Shell middle distillates)
10. TEMPERATURE: ~200–350 °C depending on catalyst/product slate (unverified)
11. PRESSURE: ~20–60 bar (unverified)
12. MECHANISM_LINK: CO dissociation on metal surface → CHx monomers → chain growth via alkyl mechanism (established overall); carbide vs CO-insertion initiation debated (partly proposed)
13. KINETICS: chain-growth polymerization-like kinetics; α of chain growth ~0.5–0.9 (Schulz–Flory distribution, unverified); rate ∝ CO·H2 ratio-dependent
14. THERMODYNAMICS: exothermic (~−165 kJ/mol CO class for alkane product, unverified); heat removal critical
15. SELECTIVITY: product slate tuned by catalyst (Fe → olefins/oxygenates; Co → waxes/diesel); methane always co-produced
16. YIELD: carbon efficiency high (~80–90% class, unverified); water co-product
17. SIDE_REACTIONS: methane + light hydrocarbons (Schulz–Flory tail); CO2 via WGS on catalyst; carbon deposition minor; oxygenates (alcohols/aldehydes) few %
18. LIMITATIONS: complex product mixture needs upgrading (hydrocracking/isomerization); cobalt cost; syngas supply; capital-intensive
19. SAFETY: CO toxic; H2 flammable; high P/T; wax handling — standard precautions
20. REPRESENTATIVE_SCOPE: coal-to-liquids (Sasol), gas-to-liquids (Shell GTL), biomass-to-liquids; synthetic diesel/kerosene/olefins
21. HISTORICAL_NOTE: Fischer & Tropsch 1923; German WWII fuel program; Sasol commercial since 1955; GTL niche revival 2000s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: converts stranded gas/coal/biomass to transport fuels; ~300 kbbl/day class GTL capacity (unverified); e-fuel synthesis research
23. RELATED_REACTIONS: RXN-000095/96 (syngas supply), RXN-000100 (ethylene cracking contrast)
24. RELATED_MECHANISMS: surface polymerization-like chain growth; CO hydrogenation steps
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036/D072; Dry's FT review (Catal. Rev. 2002)

### RXN-000098 — Ethylene oxide manufacture (direct oxidation)
1. RXN_ID: RXN-000098
2. NAME: Ethylene epoxidation: ethene + O2 → ethylene oxide (Ag catalyst)
3. CLASSIFICATION: industrial; heterogeneous catalysis; epoxide
4. BALANCED_EQUATION: 2 C2H4 + O2 → 2 C2H4O   (Ag catalyst; ~10–15% O2 in ethylene, unverified)
5. REACTANTS: 2 mol ethene; 1 mol O2 (in N2 diluent ~40% ethene typical feed, unverified)
6. PRODUCTS: 2 mol ethylene oxide (oxirane)
7. CONDITIONS: Ag/α-Al2O3 catalyst with alkali/halide promoters; ~250–300 °C; ~15–30 bar (unverified); fluidized-bed reactor
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: Ag nanoparticles on alumina; Cs/Rb promoters; Cl moderator suppresses total oxidation
10. TEMPERATURE: ~250–300 °C (unverified)
11. PRESSURE: ~15–30 bar (unverified)
12. MECHANISM_LINK: molecular O2 adsorption/dissociation on Ag → atomic O inserts into C=C (epoxidation) vs O2 combustion to CO2/H2O (competing); mechanism partially established, debated (unverified specifics)
13. KINETICS: selectivity ~80–90% to EO typical (unverified); Cl moderator balances epoxidation vs combustion; heat removal critical
14. THERMODYNAMICS: exothermic (~−105 kJ/mol EO class, unverified); high selectivity maintained by dilution/moderator
15. SELECTIVITY: ethylene oxide selective; CO2 + H2O + acetaldehyde/ethylene glycol byproducts; ethylene fully combusted fraction
16. YIELD: EO selectivity ~80–90% per pass (unverified); unreacted ethylene recycled
17. SIDE_REACTIONS: total oxidation to CO2/H2O (main loss); ethylene glycol/aldehyde byproducts; catalyst deactivation by Cl over time
18. LIMITATIONS: explosion limits of ethylene/O2 mixture — inert diluent mandatory; EO extreme toxicity requires closed systems; Ag catalyst cost
19. SAFETY: ethylene oxide carcinogen/mutagen, flammable; ethylene flammable; pressurized reactor — major hazard chemical; strict industrial controls (reference only)
20. REPRESENTATIVE_SCOPE: ethylene → EO → ethylene glycol, surfactants (ethoxylates), sterilants; propylene oxide via chlorohydrin (RXN-000051) or HPPO competing
21. HISTORICAL_NOTE: ethylene oxide discovered 1859 (Wurtz); industrial Ag process since 1930s–40s (Union Carbide)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: EO ~20+ Mt/yr class production (unverified); glycol ethers/surfactants/sterilization; chlorohydrin PO route historically dominant, HPPO growing
23. RELATED_REACTIONS: RXN-000051 (chlorohydrin propylene analog), RXN-000055 (peracid epoxidation lab analog)
24. RELATED_MECHANISMS: Ag surface O-atom insertion; competing combustion pathway
25. STATUS_AND_EVIDENCE: established; mechanism details partly proposed
26. REFERENCES_OR_CROSS_REFS: D036; Ullmann's ethylene oxide; D093 safety

### RXN-000099 — Steam cracking of ethane
1. RXN_ID: RXN-000099
2. NAME: Steam cracking: ethane → ethene + hydrogen
3. CLASSIFICATION: industrial; thermal cracking; olefin manufacture
4. BALANCED_EQUATION: C2H6 → C2H4 + H2   (overall; also C2H6 + H2O → CO + 3H2 side at high severity, unverified)
5. REACTANTS: 1 mol ethane (ethane/propane/naphtha feed varies)
6. PRODUCTS: 1 mol ethene; 1 mol H2 (plus ethylene, propylene, butadiene, aromatics depending on feed/severity)
7. CONDITIONS: steam dilution ~0.3–0.5 kg steam/kg hydrocarbon (unverified); ~750–900 °C; ~0.2–0.3 s residence (unverified); pyrolysis furnace coils
8. SOLVENT: steam (heat carrier + suppresses coking)
9. CATALYST_OR_INITIATOR: none — free-radical thermal cracking
10. TEMPERATURE: ~750–900 °C (unverified)
11. PRESSURE: ~1.5–2.5 bar hydrocarbon partial pressure (unverified)
12. MECHANISM_LINK: MECH-SteamCracking (initiation C–C/C–H homolysis → radical chain isomerization/β-scission → olefins + H2; chain-transfer via H abstraction; established radical mechanism)
13. KINETICS: radical chain; conversion ~60–80% per pass with recycle (unverified); ethylene/propylene selectivity set by severity
14. THERMODYNAMICS: strongly endothermic (~+136 kJ/mol ethane → ethene+H2 class, unverified); heat supplied by furnace firing
15. SELECTIVITY: ethene/propylene main products; feedstock-dependent slate (ethane → mostly ethene; naphtha → mixed C2–C4 aromatics)
16. YIELD: ethylene yield ~80%+ on ethane feed typical (unverified)
17. SIDE_REACTIONS: coke formation (managed by steam dilution/decoking cycles); methane + heavier byproducts; allene/propyne traces
18. LIMITATIONS: energy-intensive; coke management; feedstock cost dominates; CO2 emissions from furnace firing
19. SAFETY: hydrocarbon flammable; high T coils; steam; pyrolysis gas H2/CO — standard precautions
20. REPRESENTATIVE_SCOPE: ethane → ethylene (largest olefin route); propane → propylene; naphtha → mixed olefins/aromatics; LPG feedstocks
21. HISTORICAL_NOTE: steam cracking developed 1920s–30s (Standard Oil); dominant olefin route since mid-20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ethylene/propylene are platform chemicals (~200+ Mt/yr olefins class, unverified); plastics, solvents, antifreeze; steam cracking furnaces major energy users
23. RELATED_REACTIONS: RXN-000047 (ethanol dehydration alternative ethene route), RXN-000097 (FT alternative olefins)
24. RELATED_MECHANISMS: MECH-SteamCracking; radical β-scission; chain kinetics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036/D071/D072; Ullmann's ethylene; pyrolysis modeling literature

### RXN-000100 — Catalytic oxidation of o-xylene to phthalic anhydride
1. RXN_ID: RXN-000100
2. NAME: o-Xylene oxidation: o-xylene + O2 → phthalic anhydride + water
3. CLASSIFICATION: industrial; heterogeneous catalysis; aromatic oxidation
4. BALANCED_EQUATION: C8H10 + 3 O2 → C8H4O3 + 3 H2O   (phthalic anhydride C8H4O3)
   (atoms: C8 H10 O6 → C8 H4+6=10 O3+3=6 ✓)
5. REACTANTS: 1 mol o-xylene; 3 mol O2 (excess air typical)
6. PRODUCTS: 1 mol phthalic anhydride; 3 mol H2O
7. CONDITIONS: V2O5/TiO2 catalyst; ~350–400 °C; ~1–3 bar; multitubular reactor with salt bath cooling (unverified)
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: V2O5 on TiO2 (anatase); alkali promoters
10. TEMPERATURE: ~350–400 °C (unverified)
11. PRESSURE: ~1–3 bar (unverified)
12. MECHANISM_LINK: surface oxidation — o-xylene → o-tolualdehyde → phthalide → phthalic anhydride sequence on V5+/V4+ redox couple; mechanism substantially established (unverified intermediate details)
13. KINETICS: high selectivity ~75–80 mol% typical modern (unverified); maleic anhydride + CO/CO2 byproducts; hot-spot management critical
14. THERMODYNAMICS: strongly exothermic; selectivity maintained by rapid heat removal (salt bath)
15. SELECTIVITY: phthalic anhydride selective; maleic anhydride, benzoic anhydride, CO/CO2 byproducts
16. YIELD: xylene conversion ~100%, PA selectivity ~75–80% class (unverified)
17. SIDE_REACTIONS: combustion to CO/CO2/H2O (selectivity loss); maleic anhydride formation; catalyst deactivation by organics
18. LIMITATIONS: fixed-bed heat removal limits capacity; PA solidification handling; catalyst lifetime management
19. SAFETY: o-xylene flammable/toxic; V2O5 dust; PA irritant — standard precautions
20. REPRESENTATIVE_SCOPE: o-xylene (or naphthalene feed → PA); plasticizer precursor; also naphthalene oxidation route historically
21. HISTORICAL_NOTE: phthalic anhydride from naphthalene oxidation since 1900s (Riedel); o-xylene route since 1970s feed shift
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: PA → phthalate plasticizers (DEHP etc.) for PVC — largest plasticizer class; alkyd resins; quinizarin dyes historically
23. RELATED_REACTIONS: RXN-000007 (SO2 oxidation — same V2O5 chemistry class), RXN-000078 (haloform contrast)
24. RELATED_MECHANISMS: V2O5 Mars–van Krevelen surface oxidation; partial oxidation selectivity
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; Ullmann's phthalic anhydride

### RXN-000101 — Cumene process: cumene hydroperoxide cleavage
1. RXN_ID: RXN-000101
2. NAME: Cumene hydroperoxide cleavage: → phenol + acetone
3. CLASSIFICATION: industrial; oxidation/cleavage; phenol manufacture
4. BALANCED_EQUATION: C6H5C(CH3)2OOH (cumene hydroperoxide, C9H12O2) → C6H5OH (phenol) + CH3COCH3 (acetone)
   (atoms: C9 H12 O2 → C6H6O + C3H6O = C9 H12 O2 ✓)
5. REACTANTS: 1 mol cumene hydroperoxide (from cumene + O2 over cumene hydroperoxide catalyst, ~90–100 °C, ~3–5 bar air, unverified)
6. PRODUCTS: 1 mol phenol; 1 mol acetone
7. CONDITIONS: ~50–70% H2SO4 or acidic ion-exchange resin catalyst; ~50–80 °C; acidic cleavage (unverified)
8. SOLVENT: phenol/acetone product mixture (neat cleavage)
9. CATALYST_OR_INITIATOR: H2SO4 or solid acid (Amberlyst); radical initiators for hydroperoxide formation step
10. TEMPERATURE: cleavage ~50–80 °C (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: acid-catalyzed O–O heterolysis → cumyloxy cation/phenol + acetone via rearrangement; mechanism substantially established (unverified details)
13. KINETICS: fast acid-catalyzed cleavage; selectivity high ~95%+ phenol+acetone (unverified)
14. THERMODYNAMICS: exothermic cleavage; driven by stable phenol + acetone
15. SELECTIVITY: phenol + acetone near-quantitative; minor byproducts (cumyl alcohol, mesityl oxide from acetone condensation, dimethylbenzyl alcohol)
16. YIELD: ~90%+ combined phenol+acetone yield typical (unverified)
17. SIDE_REACTIONS: acetone self-condensation → mesityl oxide/diacetone alcohol; cumene hydroperoxide decomposition hazards if concentrated
18. LIMITATIONS: two-step process (oxidation + cleavage); cumene hydroperoxide shock-sensitive concentrate; phenol/acetone separation energy
19. SAFETY: cumene hydroperoxide explosive when concentrated; H2SO4 corrosive; phenol toxic — standard precautions
20. REPRESENTATIVE_SCOPE: cumene → phenol + acetone (dominant phenol route ~>90% class, unverified); also p-cymene → p-cresol analog
21. HISTORICAL_NOTE: Hock process (cumene route) developed 1940s (Hock & Lang); replaced sulfonation/alkali-fusion routes by 1960s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: phenol → bisphenol-A → polycarbonate/epoxy; acetone co-product; cumene process ~most important phenol source globally
23. RELATED_REACTIONS: RXN-000069 (sulfonation — obsolete phenol route), RXN-000074 (Baeyer–Villiger mechanistic cousin)
24. RELATED_MECHANISMS: hydroperoxide O–O cleavage; cationic rearrangement (Hock rearrangement)
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; Ullmann's phenol; Hock 1944 patent

### RXN-000102 — Hall–Héroult aluminum electrolysis
1. RXN_ID: RXN-000102
2. NAME: Electrolytic reduction of alumina: Al2O3 → Al + O2 (cryolite bath)
3. CLASSIFICATION: industrial; electrolysis; light-metal production
4. BALANCED_EQUATION: 2 Al2O3(s) →(electrolysis, cryolite) 4 Al(l) + 3 O2(g)
   cathode: Al3+ + 3e− → Al; anode: 2 O2− → O2 + 4e− (net as written)
5. REACTANTS: 2 mol Al2O3 (dissolved ~2–6 wt% in cryolite Na3AlF6 + AlF3, unverified)
6. PRODUCTS: 4 mol Al (molten ~960 °C); 3 mol O2 (reacts with anode carbon → CO2)
7. CONDITIONS: ~950–970 °C; ~4–5 V cell voltage; prebaked carbon anodes; ~150–400 kA cells (unverified)
8. SOLVENT: molten cryolite bath (Na3AlF6)
9. CATALYST_OR_INITIATOR: none; electrochemical reduction
10. TEMPERATURE: ~950–970 °C (unverified)
11. PRESSURE: ~1 atm + anode gas overpressure
12. MECHANISM_LINK: Al3+ discharge at cathode; oxide oxidation at carbon anode → CO2 (anode consumption ~0.4–0.5 kg C/kg Al class, unverified); cryolite lowers melting point
13. KINETICS: current efficiency ~90–95% typical (unverified); energy ~13–15 MWh/t Al class (unverified)
14. THERMODYNAMICS: ΔG° ≈ +977 kJ per mol Al2O3 decomposed (≈ +8.1 V equivalent per Al atom; unverified exact value)
15. SELECTIVITY: Al selective; impurities (Fe, Si) co-reduce minor; anode CO2/CO mix
16. YIELD: ~90–95% current efficiency (unverified); metal purity ~99.7–99.8% typical
17. SIDE_REACTIONS: anode oxidation C + O2− → CO2/CO; fluoride emissions (CF4, C2F6 potent GHGs); alumina feeding alumina crust management
18. LIMITATIONS: energy-intensive (~2% of global electricity class, unverified); anode consumption; fluoride handling; capital-intensive continuous process
19. SAFETY: molten metal/cryolite severe burns; HF fluoride risk; CO/CO2; high current DC — major hazard process; reference only
20. REPRESENTATIVE_SCOPE: bauxite → alumina (Bayer process upstream) → aluminum; also magnesium electrolysis analog (MgCl2 electrolysis)
21. HISTORICAL_NOTE: Hall (US) & Héroult (France) independent 1886; commercial since 1888; still dominant Al process
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: ~65 Mt/yr primary Al (unverified); construction, transport, packaging; recycling saves ~95% energy vs primary
23. RELATED_REACTIONS: RXN-000009 (chlor-alkali electrolysis analog), RXN-000095 (energy-intensive reduction analog)
24. RELATED_MECHANISMS: molten-salt electrochemistry; cryolite flux chemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036/D040; Ullmann's aluminum; Hall–Héroult history D091

### RXN-000103 — Calcium carbide manufacture
1. RXN_ID: RXN-000103
2. NAME: Carbothermal reduction of lime: CaO + 3 C → CaC2 + CO
3. CLASSIFICATION: industrial; carbothermic reduction; carbide chemistry
4. BALANCED_EQUATION: CaO(s) + 3 C(s) → CaC2(s) + CO(g)
   (atoms: Ca1 O1 C3 → CaC2 + CO = Ca1 C3 O1 ✓)
5. REACTANTS: 1 mol CaO (quicklime); 3 mol C (coke/anthracite)
6. PRODUCTS: 1 mol calcium carbide; 1 mol CO
7. CONDITIONS: electric arc furnace ~2000–2200 °C; lime/coke ratio controlled; ~1 atm CO evolved (unverified)
8. SOLVENT: none
9. CATALYST_OR_INITIATOR: electric arc heating (no catalyst)
10. TEMPERATURE: ~2000–2200 °C arc zone (unverified)
11. PRESSURE: ~1 atm CO
12. MECHANISM_LINK: carbothermic reduction at extreme T; CaO + 3C → CaC2 + CO established; intermediate CaC/Ca2C3 possible at lower T (unverified details)
13. KINETICS: endothermic; energy-intensive (~3 MWh/t CaC2 class, unverified); yield depends on lime/coke quality and T
14. THERMODYNAMICS: strongly endothermic; high T drives; CO evolution removes oxygen
15. SELECTIVITY: CaC2 selective vs CaO excess → unreacted lime; free carbon minor
16. YIELD: ~80–90% typical industrial (unverified)
17. SIDE_REACTIONS: Ca2C3 (calcium sesquicarbide) impurity; lime over-reduction minor; CO gas handling
18. LIMITATIONS: energy-intensive; declining demand (acetylene replaced by ethylene routes); still used in ferroalloys (CaC2 desulfurizer)
19. SAFETY: CaC2 + water → acetylene (flammable); arc furnace; CO toxic — standard precautions
20. REPRESENTATIVE_SCOPE: CaO + C → CaC2; acetylene generation CaC2 + 2H2O → C2H2 + Ca(OH)2 (historical); steel desulfurization CaC2 injection
21. HISTORICAL_NOTE: Moissan/Wilson 1892 industrial process; acetylene era chemistry (welding, lamps) mid-20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: declining but persistent niche — steelmaking desulfurizer, niche acetylene, PVC historically; energy transition reducing demand
23. RELATED_REACTIONS: RXN-000013 (CaO source), RXN-000017 (Boudouard-related carbothermic)
24. RELATED_MECHANISMS: carbothermic reduction thermodynamics; arc-furnace kinetics
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; Ullmann's calcium carbide

### RXN-000104 — Raschig process: hydrazine synthesis
1. RXN_ID: RXN-000104
2. NAME: Raschig hydrazine synthesis: ammonia + sodium hypochlorite → hydrazine
3. CLASSIFICATION: industrial; inorganic redox; hydrazine manufacture
4. BALANCED_EQUATION: 2 NH3 + NaOCl → N2H4 + NaCl + H2O
   (atoms: N2 H6 Na1 O1 Cl1 → N2H4 + NaCl + H2O: H6 → 4+2=6 ✓ O1→1 ✓; charge neutral)
5. REACTANTS: 2 mol NH3; 1 mol NaOCl
6. PRODUCTS: 1 mol hydrazine (N2H4); 1 mol NaCl; 1 mol H2O
7. CONDITIONS: excess NH3 critical; ~60–80 °C typical (unverified); ketazine-forming ketone (MEK/acetone) often added to protect N2H4 as hydrazone then hydrolyze (unverified process variants)
8. SOLVENT: aqueous ammonia solution
9. CATALYST_OR_INITIATOR: none; excess NH3 suppresses chloramine decomposition side
10. TEMPERATURE: ~60–80 °C (unverified)
11. PRESSURE: ~1 atm
12. MECHANISM_LINK: NH3 + OCl− → NH2Cl (chloramine) → NH2Cl + NH3 → N2H4 + H2O + Cl−-related steps; mechanism substantially established via chloramine intermediate (unverified detailed steps)
13. KINETICS: fast; excess NH3 essential to minimize side reactions; hydrazine yield ~50–60% class (unverified)
14. THERMODYNAMICS: exergonic disproportionation-like redox (N −3 → −2 average in N2H4)
15. SELECTIVITY: N2H4 selective vs N2, NH4Cl side products; ketazine protection improves recovery
16. YIELD: ~50–60% molar class before ketazine recovery step (unverified)
17. SIDE_REACTIONS: chloramine decomposition → N2 + NH4Cl; hydrazine oxidation by excess OCl− → N2; ammonia volatilization loss
18. LIMITATIONS: moderate yield; excess NH3 handling; hydrazine toxic; process being displaced by peroxide-based routes (Raschig still used for some grades)
19. SAFETY: hydrazine toxic/carcinogen suspect; NaOCl oxidizer; NH3 — standard precautions; reference only
20. REPRESENTATIVE_SCOPE: NaOCl + NH3 aqueous; alternative: H2O2 oxidation of urea (peroxide process, greener)
21. HISTORICAL_NOTE: Raschig process 1907; hydrazine first made by Curtius 1890; industrial since early 20th c.
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: hydrazine → rocket propellant (N2H4 derivatives, MMH/UDMH), blowing agents, pharmaceuticals, water treatment (oxygen scavenger); ~tens of kt/yr class (unverified)
23. RELATED_REACTIONS: RXN-000009 (NaOCl source), RXN-000108 (urea-based alternative feedstock)
24. RELATED_MECHANISMS: chloramine chemistry; N–N bond formation via nucleophilic substitution
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036; Ullmann's hydrazine

### RXN-000105 — Ammonium sulfate manufacture (acid + ammonia)
1. RXN_ID: RXN-000105
2. NAME: Ammonium sulfate formation: ammonia neutralization of sulfuric acid
3. CLASSIFICATION: industrial; acid–base; fertilizer chemistry
4. BALANCED_EQUATION: 2 NH3 + H2SO4 → (NH4)2SO4
   (atoms: N2 H6+2=8? verify: LHS 2NH3 = N2H6 + H2SO4 = H2S1O4 → N2 H8 S1 O4; RHS (NH4)2SO4 = N2H8SO4 ✓)
5. REACTANTS: 2 mol NH3; 1 mol H2SO4
6. PRODUCTS: 1 mol ammonium sulfate ((NH4)2SO4)
7. CONDITIONS: ammonia gas absorbed into ~40–60% H2SO4 (unverified); crystallization/evaporation
8. SOLVENT: aqueous sulfuric acid
9. CATALYST_OR_INITIATOR: none; simple neutralization
10. TEMPERATURE: ambient to ~60 °C crystallization (unverified)
11. PRESSURE: ~1 atm NH3
12. MECHANISM_LINK: straightforward Brønsted acid–base neutralization; ammonium bisulfate intermediate NH4HSO4 then second NH3 → (NH4)2SO4
13. KINETICS: fast neutralization; crystallization kinetics control product size
14. THERMODYNAMICS: strongly exothermic neutralization; salt crystallization drives recovery
15. SELECTIVITY: (NH4)2SO4 selective; excess NH3 → NH3 slip; excess acid → NH4HSO4 impurity
16. YIELD: near-quantitative (not isolated yield, unverified)
17. SIDE_REACTIONS: bisulfate intermediate; ammonia emission if base excess; corrosion of equipment by acid
18. LIMITATIONS: product grade depends on acid purity; caprolactam-grade AS uses recovered sulfuric acid (integrated plants)
19. SAFETY: H2SO4 corrosive; NH3 toxic; AS fertilizer oxidizer-ish dust — standard precautions
20. REPRESENTATIVE_SCOPE: H2SO4 + NH3 → AS; also gypsum → ammonium sulfate byproduct in fertilizer plants; caprolactam ammonium sulfate co-product
21. HISTORICAL_NOTE: AS fertilizer since early 20th c.; caprolactam-AS integrated route since 1950s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: N+S dual-nutrient fertilizer (~4–5 Mt/yr class, unverified); sulfur supplement for soils; caprolactam waste stream valorization
23. RELATED_REACTIONS: RXN-000003 (NH3 source), RXN-000008 (H2SO4 source)
24. RELATED_MECHANISMS: acid–base neutralization; crystallization
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036/D076 agricultural chemistry

### RXN-000106 — Mond nickel refining (carbonyl formation)
1. RXN_ID: RXN-000106
2. NAME: Mond process: nickel + CO → nickel tetracarbonyl → Ni (decomposition)
3. CLASSIFICATION: industrial; organometallic; purification
4. BALANCED_EQUATION: Ni(s) + 4 CO(g) → Ni(CO)4(g)   (50–60 °C); then Ni(CO)4(g) → Ni(s) + 4 CO(g) (180–200 °C)
5. REACTANTS: 1 mol impure Ni; 4 mol CO (for carbonyl step); heat for decomposition step
6. PRODUCTS: 1 mol pure Ni; 4 mol CO (recycled)
7. CONDITIONS: step 1: ~50–60 °C, ~1 atm CO over impure Ni; step 2: ~180–200 °C decomposition on pellets (unverified)
8. SOLVENT: none (gas phase)
9. CATALYST_OR_INITIATOR: none; temperature swing drives cycle
10. TEMPERATURE: ~50–60 °C carbonylation; ~180–200 °C decomposition (unverified)
11. PRESSURE: ~1 atm CO (unverified)
12. MECHANISM_LINK: oxidative addition of CO to Ni surface → Ni(CO)4 volatile; impurities (Cu, Fe) don't carbonylate under conditions → separation; mechanism established surface chemistry
13. KINETICS: carbonylation rate depends on Ni surface area, CO purity (sulfur poisons); decomposition fast at higher T
14. THERMODYNAMICS: Ni(CO)4 formation favorable at low T; decomposition favorable at high T (ΔH ~ −160 kJ/mol formation class, unverified)
15. SELECTIVITY: Ni carbonyls selectively; Cu forms Cu(CO) only at high CO pressure; Fe/Co carbonyls need different conditions — separation exploited
16. YIELD: near-quantitative Ni recovery (not isolated yield, unverified); purity >99.9% achievable
17. SIDE_REACTIONS: Fe(CO)5 formation if conditions wrong; carbonyl poisoning by S compounds; Ni(CO)4 extreme toxicity
18. LIMITATIONS: Ni(CO)4 highly toxic (carbonyl poisoning); CO handling; largely displaced by hydrometallurgical refining for most Ni; still used for high-purity Ni powders
19. SAFETY: Ni(CO)4 extremely toxic volatile (TLV very low); CO toxic; Ni dust — major hazard; reference only
20. REPRESENTATIVE_SCOPE: impure Ni matte/anode → pure Ni; also copper purification variant (not commercial); analytical carbonyl chemistry
21. HISTORICAL_NOTE: Mond 1890 discovery; Mond process commercialized 1900s–mid-20th c.; largely replaced by SX-EW/hydrometallurgy since 1970s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: historical Ni refining; niche high-purity Ni; carbonyl chemistry demonstration (metal carbonyls fundamental organometallics)
23. RELATED_REACTIONS: RXN-000025 (CO ligand chemistry contrast), RXN-000032 (metal purification analog)
24. RELATED_MECHANISMS: metal carbonyl formation/decomposition; oxidative addition on metal surfaces
25. STATUS_AND_EVIDENCE: established (declining industrial use)
26. REFERENCES_OR_CROSS_REFS: D067 organometallic; D091 history; safety archive for Ni(CO)4

### RXN-000107 — Gold cyanidation (Elsner equation)
1. RXN_ID: RXN-000107
2. NAME: Gold dissolution by cyanide: Elsner equation
3. CLASSIFICATION: industrial; hydrometallurgy; oxidative leaching
4. BALANCED_EQUATION: 4 Au + 8 CN− + O2 + 2 H2O → 4 [Au(CN)2]− + 4 OH−
   (atoms: Au4 C8 N8; O: 2+2=4 → 4OH O4 ✓; H4→4 ✓; charge LHS −8, RHS −8 ✓)
5. REACTANTS: 4 mol Au; 8 mol CN− (as NaCN/Ca(CN)2); 1 mol O2; 2 mol H2O
6. PRODUCTS: 4 mol dicyanoaurate [Au(CN)2]−; 4 mol OH−
7. CONDITIONS: ~0.01–0.05% NaCN solution (unverified); pH ~10–11 maintained with lime (cyanide safety); ~20–25 °C ambient leach (unverified)
8. SOLVENT: aqueous cyanide (heap/agitator leach)
9. CATALYST_OR_INITIATOR: dissolved O2 is oxidant; no catalyst; pH control essential
10. TEMPERATURE: ambient ~20–25 °C typical (unverified)
11. PRESSURE: ~1 atm air/O2
12. MECHANISM_LINK: electrochemical corrosion mechanism — Au oxidizes anodically while O2 reduces cathodically on gold surface; CN− complexes Au+ stabilizing dissolution; mechanism substantially established (mixed-potential)
13. KINETICS: rate ∝ [CN−]^~1, pO2^~0.5-ish (unverified exponents); slow — days for heap leach
14. THERMODYNAMICS: favorable with CN− complexation (β2 ~10^39 class for [Au(CN)2]−, unverified exact); O2 provides driving force
15. SELECTIVITY: Au selective; Ag also dissolves as [Ag(CN)2]−; base metals (Cu, Zn, Fe) dissolve too — need downstream separation
16. YIELD: >95% Au extraction typical modern circuits (unverified)
17. SIDE_REACTIONS: cyanide oxidation by O2 (WAD — weak acid dissociable cyanide losses); copper/zinc co-dissolution consumes CN−; thiocyanate formation from sulfide ores
18. LIMITATIONS: extreme cyanide toxicity; environmental regulations (International Cyanide Management Code); preg-robbing by organic carbon/graphite; silver competition
19. SAFETY: cyanide lethal; pH control prevents HCN gas (pKa ~9.2); tailings containment critical — reference only, no operational detail
20. REPRESENTATIVE_SCOPE: gold ores low-grade heap leach; silver co-recovery; historical since MacArthur–Forrest 1887 ( Witwatersrand )
21. HISTORICAL_NOTE: MacArthur–Forrest process 1887 enabled Witwatersrand gold boom; still dominant gold extraction (>80% class, unverified)
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: bulk of world gold production; cyanide management major environmental issue; alternatives research (thiosulfate, glycine)
23. RELATED_REACTIONS: RXN-000025 (aqua regia contrast), RXN-000034 (AgCl + NH3 complex analog)
24. RELATED_MECHANISMS: mixed-potential electrochemical leaching; cyanide complex stability
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036/D041; International Cyanide Management Code; Marsden & House "Chemistry of Gold Extraction"

### RXN-000108 — Urea synthesis (Bosch–Meiser)
1. RXN_ID: RXN-000108
2. NAME: Urea manufacture: ammonia + carbon dioxide → urea + water
3. CLASSIFICATION: industrial; condensation; fertilizer chemistry
4. BALANCED_EQUATION: 2 NH3 + CO2 → CO(NH2)2 + H2O
   (atoms: N2 H6 C1 O2 → urea CH4N2O + H2O: H6 ✓ O2 ✓; charge neutral)
5. REACTANTS: 2 mol NH3; 1 mol CO2 (from SMR/WGS off-gas or recovered)
6. PRODUCTS: 1 mol urea; 1 mol water
7. CONDITIONS: ~150–200 °C, ~150–250 bar (unverified); two-step: ammonium carbamate intermediate NH2COONH4 → urea + H2O
8. SOLVENT: none/neat melt; stripper recovers unreacted
9. CATALYST_OR_INITIATOR: none (high-P chemistry); stripper conditions control equilibrium
10. TEMPERATURE: ~150–200 °C (unverified)
11. PRESSURE: ~150–250 bar (unverified)
12. MECHANISM_LINK: NH3 + CO2 → ammonium carbamate (fast) → carbamate dehydration → urea (rate-limiting, needs high T/P); mechanism established industrial chemistry
13. KINETICS: equilibrium-limited (~60–70% per pass class, unverified); stripper removes NH3/CO2 driving completion; overall >95% yield with recycle
14. THERMODYNAMICS: mildly exothermic overall; equilibrium requires high P to keep reactants condensed/drive dehydration
15. SELECTIVITY: urea selective; biuret NH2CONHCONH2 forms on overheating/dehydration — controlled by residence time/T
16. YIELD: overall >95% with recycle (unverified figure)
17. SIDE_REACTIONS: biuret formation; ammonium carbamate corrosion; ammonia slip handled by stripper
18. LIMITATIONS: high-pressure equipment; energy for compression; biuret control critical for fertilizer grade (max ~1% spec typical)
19. SAFETY: NH3 toxic; CO2 asphyxiant; high pressure — standard precautions
20. REPRESENTATIVE_SCOPE: NH3 + CO2 → urea; integrated with SMR (CO2 source) and nitrate plants (NH3 source); urea ammonium nitrate solution (UAN) fertilizer
21. HISTORICAL_NOTE: Bosch–Meiser process 1913 (BASF); first industrial high-pressure process; still dominant urea route
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: urea ~180 Mt/yr class production (unverified) — largest N fertilizer; also urea-formaldehyde resins, AdBlue (diesel SCR reductant), biuret-free grades
23. RELATED_REACTIONS: RXN-000003 (NH3 source), RXN-000095/96 (CO2 source), RXN-000110 (SCR uses urea-derived NH3)
24. RELATED_MECHANISMS: carbamate intermediate; high-pressure equilibrium chemistry
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036/D076; Ullmann's urea; Bosch–Meiser history D091

### RXN-000109 — Three-way catalytic converter
1. RXN_ID: RXN-000109
2. NAME: Catalytic converter NOx reduction + CO oxidation: 2 CO + 2 NO → 2 CO2 + N2
3. CLASSIFICATION: industrial; heterogeneous catalysis; emission control
4. BALANCED_EQUATION: 2 CO(g) + 2 NO(g) → 2 CO2(g) + N2(g)
   (atoms: C2 O4 N2 → C2 O4 N2 ✓; also HC + NOx and O2 chemistry co-occur)
5. REACTANTS: 2 mol CO; 2 mol NO (from engine exhaust; actual exhaust also contains HC, O2, CO2, H2O)
6. PRODUCTS: 2 mol CO2; 1 mol N2; (parallel: 2HC + 5/2O2 → ... hydrocarbon oxidation also occurs)
7. CONDITIONS: Pt/Rh/Pd washcoat on cordierite monolith; ~300–900 °C light-off window; λ≈1 stoichiometric exhaust (unverified)
8. SOLVENT: none (gas phase through monolith channels)
9. CATALYST_OR_INITIATOR: Pt (oxidation), Rh (NOx reduction), Pd (both); CeO2 oxygen storage promoter
10. TEMPERATURE: light-off ~200–300 °C; operating ~400–800 °C (unverified)
11. PRESSURE: exhaust backpressure ~few kPa (unverified)
12. MECHANISM_LINK: CO/HC oxidation on Pt/Pd + NOx reduction on Rh (NO dissociation → N atoms recombine → N2; CO/HC consume O2 enabling reduction window); mechanism substantially established (unverified surface details)
13. KINETICS: conversion efficiency >95% for CO/HC/NOx at stoichiometric λ (unverified); oxygen storage buffer handles transient λ
14. THERMODYNAMICS: CO oxidation strongly exothermic; NOx reduction driven by CO/HC consumption of O2; N2 thermodynamically favored product vs NO
15. SELECTIVITY: N2 selective vs N2O (minor byproduct under rich conditions); NH3 slip under very rich conditions (unverified minor)
16. YIELD: >95% pollutant conversion at stoichiometric operation (unverified; degrades with age/poisoning)
17. SIDE_REACTIONS: N2O formation minor; NH3 slip under rich; SO2 poisoning from fuel sulfur; phosphorus poisoning from oil additives
18. LIMITATIONS: requires λ≈1 window; cold-start emissions uncontrolled until light-off; catalyst aging (thermal sintering, poisoning); PGM cost/recycling
19. SAFETY: exhaust hot; PGM handling; reference only
20. REPRESENTATIVE_SCOPE: gasoline/diesel passenger vehicles; heavy-duty variants; stationary engines; λ-sensor closed-loop control essential
21. HISTORICAL_NOTE: catalytic converter mandated US 1975 (Clean Air Act); PGM washcoat chemistry refined since 1970s–80s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: largest air-pollution control device globally (~hundreds of millions vehicles class, unverified); enables low-emission vehicles; PGM demand driver
23. RELATED_REACTIONS: RXN-000110 (SCR — alternative NOx strategy for diesels), RXN-000096 (WGS NOx chemistry)
24. RELATED_MECHANISMS: PGM surface redox; oxygen storage (CeO2); NO dissociation/recombination
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036/D041; Ullmann's emission control; vehicle regulations D094

### RXN-000110 — Selective catalytic reduction (SCR) of NOx with ammonia
1. RXN_ID: RXN-000110
2. NAME: SCR: NOx reduction by ammonia over vanadia/titania: 4 NO + 4 NH3 + O2 → 4 N2 + 6 H2O
3. CLASSIFICATION: industrial; heterogeneous catalysis; emission control
4. BALANCED_EQUATION: 4 NO(g) + 4 NH3(g) + O2(g) → 4 N2(g) + 6 H2O(g)
   (atoms: N8 H12 O:4+2=6 → 4N2 + 6H2O: N8 H12 O6 ✓; charge neutral)
   variant: NO2 also reduced: 2 NO2 + 4 NH3 → ... (fast SCR pathway)
5. REACTANTS: 4 mol NO (or NO2); 4 mol NH3 (from urea hydrolysis — AdBlue); 1 mol O2
6. PRODUCTS: 4 mol N2; 6 mol H2O
7. CONDITIONS: V2O5-WO3/TiO2 catalyst; ~300–400 °C optimal window; ~1 atm; urea solution injected upstream, hydrolyzes to NH3 + isocyanic acid (unverified details)
8. SOLVENT: none (gas phase through monolith)
9. CATALYST_OR_INITIATOR: vanadia on titania (Cu-zeolite for mobile diesels at higher T); ammonia dosing control critical
10. TEMPERATURE: ~300–400 °C optimal; mobile Cu-zeolite ~200–550 °C (unverified)
11. PRESSURE: ~1 atm exhaust
12. MECHANISM_LINK: adsorbed NH3 reacts with adsorbed NOx on V5+ sites → N2 + H2O via NH2/NO intermediates; mechanism substantially established (Eley–Rideal/Langmuir–Hinshelwood debate — partly proposed details)
13. KINETICS: >90% NOx conversion at proper NH3: NOx ratio (~1:1 stoich, unverified); NH3 slip if overdosed — controlled by dosing
14. THERMODYNAMICS: strongly exothermic; N2 thermodynamically favored; O2 needed for standard SCR pathway
15. SELECTIVITY: N2 selective; N2O minor; NH3 slip major concern; SO2 → ammonium bisulfate poisoning
16. YIELD: >90% NOx reduction typical stationary; >90% diesel mobile (unverified)
17. SIDE_REACTIONS: N2O formation at low T; NH3 slip; sulfate formation from SO2; catalyst deactivation by alkali/poisons
18. LIMITATIONS: narrow T window for V2O5 (sintering >400 °C); NH3 slip management; urea infrastructure (AdBlue distribution)
19. SAFETY: NH3 toxic; urea solution handling; hot exhaust — standard precautions
20. REPRESENTATIVE_SCOPE: diesel trucks/buses/generators (Cu-zeolite SCR); power plants/industrial boilers (stationary V2O5/TiO2); marine engines
21. HISTORICAL_NOTE: SCR developed Japan 1970s–80s (Mitsubishi); urea-SCR (AdBlue) commercialized 1990s–2000s
22. INDUSTRIAL_OR_BIOLOGICAL_SIGNIFICANCE: enables Tier 4/Euro VI diesel emission standards; ~tens of Mt/yr urea for AdBlue class (unverified); stationary power NOx control
23. RELATED_REACTIONS: RXN-000108 (urea → NH3 supply), RXN-000003 (Haber NH3 source), RXN-000109 (TWC alternative)
24. RELATED_MECHANISMS: V2O5 surface redox; NH3 activation on acid sites; Cu-zeolite Cu2+/Cu+ redox cycle
25. STATUS_AND_EVIDENCE: established
26. REFERENCES_OR_CROSS_REFS: D036/D041; Ullmann's SCR; emission regulations D094

<!-- APPEND -->
