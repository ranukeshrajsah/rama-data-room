---
title: "Biochemistry Archive — Metabolic Pathways"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/12_BIOCHEMISTRY_ARCHIVE/biochem_pathways.md
document_type: document
last_reviewed: 2026-11-24
---
# Biochemistry Archive — Metabolic Pathways
- Archive ID: BIOCHEM-PATHWAYS
- Authoring agent: F3
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: PATH-000001 – PATH-000026
- Companion files: `biochem_enzymes.md` (ENZ- records), `../01_DEPARTMENT_TREATISES/D031_biochemistry.md` (or analogous D031 file), D082 metabolic chemistry, D081 enzymology
- Identifier note: `PATH-` and `ENZ-` are corpus extensions registered in `../00_MASTER_CONTROL/CONVENTIONS.md`.

## PATH RECORD SCHEMA
Each record uses: 1 PATH_ID · 2 NAME · 3 OVERVIEW · 4 KEY_ENZYMES (ENZ- links) ·
5 NET_STOICHIOMETRY · 6 REGULATION · 7 COMPARTMENTALIZATION ·
8 CROSS_REFERENCES (D031/D032/D081/D082 + RXN-/MECH- where applicable).

## Conventions on stoichiometry
ATP is written as ATP4−/ADP3−; NAD+/NADH, NADP+/NADPH, CoA/acetyl-CoA written
symbolically. Net equations are balanced for atoms AND charge where a
closed stoichiometry exists; where the pathway consumes cofactors
transferred from other modules, those cofactors are shown explicitly.
Approximate ΔG°′ values are marked (unverified) where from memory.

<!-- APPEND -->

### PATH-000001 — Glycolysis (Embden–Meyerhof–Parnas pathway)
1. PATH_ID: PATH-000001
2. NAME: Glycolysis — glucose → pyruvate (aerobic and anaerobic)
3. OVERVIEW: Ten-step cytosolic pathway converting one glucose (or glycogen
   residue) to two pyruvate, producing 2 ATP (substrate-level phosphorylation,
   net) and 2 NADH. Operates in virtually all cells; in anaerobes pyruvate is
   reduced to lactate/ethanol to regenerate NAD+ (see PATH-000024).
4. KEY_ENZYMES: ENZ-000001 hexokinase/glucokinase; ENZ-000002 PFK-1;
   ENZ-000003 pyruvate kinase; ENZ-000004 GAPDH; plus aldolase, TPI, PGM,
   ENO, LDH (anaerobic branch); glycogen phosphorylase (entry from glycogen).
5. NET_STOICHIOMETRY:
   Glucose + 2 NAD+ + 2 ADP3− + 2 Pi → 2 Pyruvate− + 2 NADH + 2 ATP4− + 2 H2O + 2 H+
   (from glycogen: Glycogen(n) + Pi + 2 ADP3− + 2 NAD+ → Glycogen(n−1) +
   2 Pyruvate− + 2 NADH + 2 ATP4−; no hexokinase ATP cost).
6. REGULATION: Three irreversible steps — hexokinase inhibited by
   glucose-6-phosphate; PFK-1 (rate-limiting, allosteric: inhibited by ATP and
   citrate, activated by AMP, ADP, fructose-2,6-bisphosphate) — ENZ-000002;
   pyruvate kinase inhibited by ATP, activated by F1,6BP (feedforward).
   Insulin/glucagon act via F2,6BP (PFK-2/FBPase-2 bifunctional enzyme).
7. COMPARTMENTALIZATION: Entirely cytosolic (except mitochondrial PDH that
   consumes pyruvate). Glycolytic enzymes often bind to mitochondria
   (metabolon/GAPDH moonlighting).
8. CROSS_REFERENCES: D031 (enzyme mechanisms, MM kinetics); D081 (kinetics);
   D082 (stoichiometry, ATP yield); RXN-000082; links to PATH-000002
   (gluconeogenesis — reciprocal control), PATH-000004 (PDH), PATH-000024
   (fermentation), PATH-000023 (serine/glycine from 3PG).

### PATH-000002 — Gluconeogenesis
1. PATH_ID: PATH-000002
2. NAME: Gluconeogenesis — pyruvate/lactate/amino acids → glucose
3. OVERVIEW: Synthesis of glucose from non-carbohydrate precursors
   (pyruvate, lactate, glycerol, glucogenic amino acids). Shares most
   glycolytic enzymes in reverse but bypasses the three irreversible steps
   with four dedicated enzymes: pyruvate carboxylase, PEP carboxykinase,
   F1,6-bisphosphatase, glucose-6-phosphatase.
4. KEY_ENZYMES: pyruvate carboxylase (biotin, mitochondrial); PEP
   carboxykinase (GTP); F1,6-bisphosphatase; glucose-6-phosphatase
   (ER); plus shared ENZ-000001/ENZ-000003/ENZ-000004 acting in reverse.
5. NET_STOICHIOMETRY (from 2 pyruvate, cytosol view):
   2 Pyruvate− + 2 HCO3− + 4 ATP4− + 2 GTP + 2 NADH + 2 H+ + 2 H2O →
   Glucose + 2 Pi + 4 ADP3− + 2 GDP + 2 NAD+ + 2 CO2
   (lactate entry: Lactate− + NAD+ → Pyruvate− + NADH in cytosol, then as
   above; net 6 high-energy phosphates per glucose).
6. REGULATION: Transcriptional (CREB, FOXO1) + allosteric (F1,6BPase
   activated by citrate, inhibited by AMP/F2,6BP; pyruvate carboxylase
   activated by acetyl-CoA — signals lipid oxidation/fed state). Reciprocal
   to glycolysis via F2,6BP. Tissue restriction: liver/kidney cortex only
   (no G6Pase in muscle/brain → glucose-6-phosphate trapped for glycolysis).
7. COMPARTMENTALIZATION: Pyruvate carboxylase + PEPCK (mitochondrial isoform
   in mammals; cytosolic in some species) in mitochondria; PEPCK export of
   OAA as malate/aspartate; F1,6BPase cytosolic; G6Pase on ER lumen with
   transporters (G6PT, G6PP).
8. CROSS_REFERENCES: D031, D081, D082; PATH-000001 (reciprocal regulation),
   PATH-000018 (Calvin cycle supplies triose-P), PATH-000004 (PDH
   irreversible direction), PATH-000016 (ketone bodies feed gluconeogenesis).

### PATH-000003 — Pentose phosphate pathway (hexose monophosphate shunt)
1. PATH_ID: PATH-000003
2. NAME: Pentose phosphate pathway — oxidative + non-oxidative arms
3. OVERVIEW: Cytosolic pathway with two phases. Oxidative arm oxidizes
   glucose-6-phosphate to ribulose-5-phosphate producing 2 NADPH + CO2 per
   G6P. Non-oxidative arm (transketolase/transaldolase) interconverts
   pentose phosphates back to F6P + G3P, or generates ribose-5-phosphate
   for nucleotide synthesis. Runs in all cells; quantitatively important in
   liver, adipose, adrenal cortex, RBCs, bone marrow.
4. KEY_ENZYMES: glucose-6-phosphate dehydrogenase (rate-limiting,
   NADP+-dependent); 6-phosphogluconate dehydrogenase; transketolase
   (TPP cofactor); transaldolase. Shares ENZ-000001 entry step.
5. NET_STOICHIOMETRY:
   Oxidative: G6P4− + 2 NADP+ + H2O → Ru5P2− + CO2 + 2 NADPH + 2 H+
   Full cycle (6 G6P → 5 G6P + 6 CO2 + 12 NADPH) when NADPH demand high.
6. REGULATION: G6PDH inhibited by NADPH and fatty acyl-CoA; activated by
   NADP+ availability. Transcriptional control via NRF2/oxidative stress.
   Non-oxidative arm equilibrates with glycolysis; net direction set by
   ribose-5-P demand.
7. COMPARTMENTALIZATION: Cytosolic; NADPH exported to other pathways
   (FA synthesis, antioxidant defense via glutathione reductase, steroid
  ogenesis).
8. CROSS_REFERENCES: D031, D081, D082; PATH-000001 (G6P/F6P/G3P junction),
   PATH-000009/000012 (ribose-5-P for nucleotide synthesis), PATH-000022
   context (NADPH for sulfate reduction).

### PATH-000004 — Pyruvate metabolism and the PDH complex (acetyl-CoA hub)
1. PATH_ID: PATH-000004
2. NAME: Pyruvate dehydrogenase complex + acetyl-CoA entry routes
3. OVERVIEW: Mitochondrial mega-complex (E1 pyruvate dehydrogenase,
   E2 dihydrolipoyl transacetylase, E3 dihydrolipoyl dehydrogenase;
   ~9–10 MDa in eukaryotes) oxidatively decarboxylates pyruvate to
   acetyl-CoA + CO2 + NADH. Entry point linking glycolysis to TCA, FA
   synthesis (via citrate export), ketogenesis, and acetylation chemistry.
   Alternative pyruvate fates: lactate (PATH-000024), alanine transamination,
   OAA via pyruvate carboxylase, ethanol (microbes).
4. KEY_ENZYMES: PDH complex (PDHA1/PDHB, DLAT, DLD); pyruvate carboxylase
   (PC); alanine aminotransferase (ALT) for nitrogen shunt.
5. NET_STOICHIOMETRY:
   Pyruvate− + CoA + NAD+ → Acetyl-CoA + CO2 + NADH + H+ (ΔG°′ ≈ −33.4 kJ/mol,
   unverified; essentially irreversible due to NADH reoxidation).
6. REGULATION: Product inhibition by acetyl-CoA and NADH; allosteric by
   CoA/CoASH ratio. Covalent regulation: phosphorylation by PDK1–4
   (inactivates) / dephosphorylation by PDP1–2 (activates); activated by
   insulin, inhibited by glucagon; PDK inhibited by pyruvate. Acetyl-CoA
   also feeds histone acetylation (epigenetic link — D032).
7. COMPARTMENTALIZATION: Matrix of mitochondria; acetyl-CoA cannot cross
   inner membrane — exported as citrate (ATP-citrate lyase in cytosol),
   or as acetylcarnitine via carnitine acetyltransferase.
8. CROSS_REFERENCES: D031, D081, D082, D032 (metabolic–epigenetic
   coupling); RXN biochem records; PATH-000001, PATH-000005, PATH-000013,
   PATH-000016.

### PATH-000005 — Tricarboxylic acid (TCA/Krebs) cycle
1. PATH_ID: PATH-000005
2. NAME: Citric acid cycle — mitochondrial oxidation of acetyl-CoA
3. OVERVIEW: Eight-step cyclic pathway oxidizing acetyl-CoA to 2 CO2,
   generating NADH, FADH2 (succinate), and GTP per turn; supplies
   intermediates for biosynthesis (anaplerosis/cataplerosis) and nitrogen
   metabolism (α-KG, OAA, glutamate). Amphibolic hub of central metabolism.
4. KEY_ENZYMES: ENZ-000006 citrate synthase; aconitase; ENZ-000007
   isocitrate dehydrogenase; ENZ-000008 α-ketoglutarate dehydrogenase;
   succinyl-CoA synthetase (substrate-level GTP); succinate dehydrogenase
   = complex II ENZ-000009; fumarase; malate dehydrogenase.
5. NET_STOICHIOMETRY (per acetyl-CoA):
   Acetyl-CoA + 3 NAD+ + FAD + GDP + Pi + 2 H2O →
   2 CO2 + CoA + 3 NADH + FADH2 + GTP + 2 H+
   (per glucose via 2 acetyl-CoA: 6 NADH, 2 FADH2, 2 GTP — plus glycolytic
   NADH; ~10 NADH/FADH2 per glucose total with PDH).
6. REGULATION: Three irreversible, highly regulated steps: citrate
   synthase (substrate availability, inhibited by ATP/citrate/succinyl-CoA);
   ICDH (NAD+-dependent in mammals; activated by ADP/Ca2+, inhibited by
   ATP/NADH); α-KGDH (inhibited by succinyl-CoA, NADH; Ca2+-activated).
   Ca2+ stimulates PDH, ICDH, α-KGDH in muscle contraction.
7. COMPARTMENTALIZATION: Matrix of mitochondria; intermediates for
   biosynthesis exported via specific transporters (citrate carrier,
   α-KG/malate exchangers, aspartate/glutamate shuttle components).
8. CROSS_REFERENCES: D031, D081, D082; RXN-000081-related energy balances;
   PATH-000004 (acetyl-CoA supply), PATH-000006 (glyoxylate bypass in
   plants/bacteria), PATH-000007 (downstream electron transport),
   PATH-000008 (urea — α-KG/NH3 linkage), PATH-000025 (isoprenoids from
   acetyl-CoA).

### PATH-000006 — Glyoxylate cycle (glyoxylate shunt)
1. PATH_ID: PATH-000006
2. NAME: Glyoxylate cycle — acetyl-CoA → succinate/malate (anaplerotic bypass)
3. OVERVIEW: Variant of TCA in plants, algae, fungi, and bacteria that
   bypasses the two decarboxylating steps (ICDH, α-KGDH), allowing net
   conversion of 2 acetyl-CoA to succinate (gluconeogenic precursor).
   Essential for growth on acetate/fatty acids; absent in mammals (no
   isocitrate lyase/malate synthase).
4. KEY_ENZYMES: isocitrate lyase (cleaves isocitrate → succinate +
   glyoxylate); malate synthase (glyoxylate + acetyl-CoA → malate); plus
   shared citrate synthase and malate dehydrogenase.
5. NET_STOICHIOMETRY:
   2 Acetyl-CoA + 2 H2O + NAD+ → Succinate2− + 2 CoA + NADH + 3 H+ (per
   cycle; net anaplerotic, no net NADH beyond MDH turnover; FAD/NAD
   bookkeeping per source reaction).
6. REGULATION: Transcriptionally induced by acetate/fatty-acid growth
   (in microbes); substrate-level control; compartmentalized in
   glyoxysomes (plants) or cytosol (bacteria) to keep acetyl-CoA from
   mitochondria.
7. COMPARTMENTALIZATION: Glyoxysomes (peroxisome-related organelles) in
   plants — physically separated from mitochondria; bacterial cytosol.
8. CROSS_REFERENCES: D031, D081, D082; PATH-000005 (TCA backbone),
   PATH-000002 (succinate → glucose via gluconeogenesis), PATH-000014
   (β-oxidation supplies acetyl-CoA), D069 (metalloenzyme/biogenesis
   context for glyoxysomal enzymes marked peroxisomal).

### PATH-000007 — Oxidative phosphorylation and the electron transport chain
1. PATH_ID: PATH-000007
2. NAME: ETC complexes I–IV + ATP synthase — proton-motive coupling
3. OVERVIEW: Inner mitochondrial membrane system coupling NADH/FADH2
   oxidation to O2 reduction with pumping of ~10 H+/NADH (4 complex I +
   4 complex III via Q-cycle ×2 + 2 complex IV) and ATP synthesis via
   chemiosmosis (FoF1). P/O ratio ≈ 2.5 (NADH) and ≈ 1.5 (FADH2)
   (modern consensus; older textbooks use 3/2 — flagged for QC).
4. KEY_ENZYMES: ENZ-000010 complex I; ENZ-000009 complex II (succinate
   dehydrogenase); complex III ENZ-000011; complex IV ENZ-000012;
   ATP synthase ENZ-000013; plus cytochrome c, ubiquinone/ubiquinol,
   mobile carriers (NADH dehydrogenase, ETF-QO, glycerol-3-P DH).
5. NET_STOICHIOMETRY (per NADH, modern P/O accounting):
   NADH + H+ + 1/2 O2 + ~2.5 ADP3− + ~2.5 Pi → NAD+ + H2O + ~2.5 ATP4−
   (complex III contributes 4 H+ per 2e− via Q-cycle; IV contributes 2;
   I contributes 4; total ~10 H+/2e−, ~4 H+/ATP incl. Pi/H+ symport cost).
6. REGULATION: Respiratory control — high ADP/ATP activates; uncouplers
   (DNP, FCCP) dissipate Δp as heat (thermogenesis in brown fat via UCP1);
   hypoxia stabilizes HIF-1α → metabolic reprogramming (Warburg effect).
   ROS production at complexes I/III; SOD/catalase manage (ENZ-000017/18).
7. COMPARTMENTALIZATION: Inner mitochondrial membrane (cristae); matrix
   side faces TCA; IMS side faces cytochrome c pool. Proton gradient
   Δp ≈ 150–200 mV across IMM (unverified range, conditions-dependent).
8. CROSS_REFERENCES: D031, D081 (redox enzymes, D014 bioinorganic Fe-S/
   heme chemistry), D082, D040 (fuel cells/batteries analogy), PATH-000005
   (TCA feeds NADH/FADH2), PATH-000024 (anaerobic fermentation bypasses).

### PATH-000008 — Urea cycle (ornithine cycle)
1. PATH_ID: PATH-000008
2. NAME: Urea cycle — hepatic disposal of excess nitrogen as urea
3. OVERVIEW: Five-reaction cyclic pathway in liver converting 2 NH4+ +
   HCO3− + aspartate to urea + fumarate, linking nitrogen metabolism to
   TCA anaplerosis (fumarate → malate → OAA). Defects cause hyperammonemia.
   Nitrogen enters as NH4+ (via glutamate dehydrogenase/urea cycle
   ammonia channel) and aspartate (transamination product).
4. KEY_ENZYMES: carbamoyl phosphate synthetase I (CPS I, rate-limiting,
   N-acetylglutamate-activated); ornithine transcarbamoylase (OTC);
   argininosuccinate synthetase (ASS, citrulline + aspartate →
   argininosuccinate); argininosuccinate lyase; arginase (arginine →
   urea + ornithine). Ornithine/citrulline transport via ORNT1.
5. NET_STOICHIOMETRY:
   2 NH4+ + HCO3− + Aspartate + 3 ATP + 2 H2O →
   Urea + Fumarate2− + 2 Pi + 2 ADP + AMP + PPi + 4 H+ (4 high-energy
   phosphates; ASS uses ATP→AMP+PPi).
6. REGULATION: CPS I activated by N-acetylglutamate (synthesized from
   acetyl-CoA + glutamate by NAGS). Long-term: dietary protein →
   transcriptional induction of urea cycle enzymes (FOXO). Kinetic
   compartmentation: CPS I + OTC in matrix, ASS/ASL in cytosol,
   arginase in cytosol (liver); ornithine shuttles.
7. COMPARTMENTALIZATION: Split across mitochondrial matrix and cytosol;
   ornithine/citrulline exchange via ORNT1 transporter. Kidney expresses
   arginase-2 (mitochondrial) for local arginine recycling.
8. CROSS_REFERENCES: D031, D081, D082; PATH-000005 (fumarate/OAA
   connection, anaplerosis), PATH-000021 (nitrogen assimilation contrast —
   GS/GOGAT for growth vs urea for disposal), PATH-000023 (glutamate
   precursor).

### PATH-000009 — Purine de novo synthesis
1. PATH_ID: PATH-000009
2. NAME: Purine de novo synthesis — IMP → AMP/IMP → GMP
3. OVERVIEW: Ten-step cytosolic assembly of inosine monophosphate (IMP)
   from CO2, formate (10-formyl-THF), glycine, aspartate, glutamine
   (2×), and PRPP, then branch to AMP (adenylosuccinate) or GMP
   (guanosine). Regulated at two committed steps. Major nitrogen sink.
4. KEY_ENZYMES: amidophosphoribosyltransferase (PRPP amidotransferase,
   rate-limiting, glutamine amidotransferase — D031 amidotransferase
   mechanisms); GAR synthetase; GAR transformylase (10-formyl-THF);
   FGAM synthetase; AIR synthetase; IMP cyclohydrolase/FAICAR
   synthetase/IMP cyclase bifunctional; adenylosuccinate synthetase;
   GMP synthetase (glutamine amidotransferase).
5. NET_STOICHIOMETRY (to IMP, approximate):
   PRPP + 5 Gln? — precise: PRPP + glutamine + glycine + 2 formyl-THF +
   CO2 + aspartate + glutamine + ATP×? Standard textbook balance:
   IMP costs ~6 ATP equivalents (incl. PRPP synthesis 2 ATP) and 2 Gln;
   see D082 for canonical stoichiometry (individual steps in RXN archive).
6. REGULATION: PRPP amidotransferase inhibited by IMP/GMP (product
   feedback); adenylosuccinate synthetase inhibited by AMP; GMP
   synthetase inhibited by GMP. Transcriptional induction in proliferating
   cells. PRPP synthetase (supplies PRPP) inhibited by purines.
7. COMPARTMENTALIZATION: Cytosol (enzymes); mitochondria import
   glycine/one-carbon units via SHMT2 in mitochondria feeding the
   pathway (compartmented folate metabolism, PATH-000023).
8. CROSS_REFERENCES: D031 (amidotransferases, D084 chemoproteomics
   targets), D081, D082; PATH-000003 (ribose-5-P/PRPP), PATH-000023
   (one-carbon donors), PATH-000010 (salvage competes), PATH-000011
   (catabolism).

### PATH-000010 — Purine salvage pathway
1. PATH_ID: PATH-000010
2. NAME: Purine salvage — hypoxanthine-guanine phosphoribosyltransferase (HGPRT) and adenosine kinase routes
3. OVERVIEW: Recycling of free purine bases to nucleotides, bypassing de
   novo synthesis. Two key phosphoribosyltransferases: HGPRT (hypoxanthine
   + PRPP → IMP; guanine + PRPP → GMP) and APRT (adenine + PRPP → AMP).
   Adenosine → AMP via adenosine kinase; deoxyribonucleotides via
   ribonucleotide reductase + kinases. Defects: Lesch–Nyhan
   (HGPRT deficiency → hyperuricemia, self-injury).
4. KEY_ENZYMES: HGPRT; APRT; adenosine kinase; purine nucleoside
   phosphorylase (PNP — reversible direction determines salvage vs
   catabolism); deoxyadenosine/AMP pathways; RNase/DNase (substrate
   supply from turnover).
5. NET_STOICHIOMETRY:
   Hypoxanthine + PRPP → IMP + PPi (HGPRT); Guanine + PRPP → GMP + PPi;
   Adenine + PRPP → AMP + PPi (APRT). Each salvage saves ~6 ATP vs de novo.
6. REGULATION: Salvage enzymes constitutively expressed; tissue-specific
   balance of PNP direction; elevated in tissues with high turnover
   (bone marrow, gut). Purine analog drugs (6-mercaptopurine, allopurinol
   target xanthine oxidase downstream) act here.
7. COMPARTMENTALIZATION: Cytosolic enzymes; PRPP from cytosolic PRPP
   synthetase; salvage nucleotides feed nuclear pools via transporters.
8. CROSS_REFERENCES: D031, D081, D082, D033 (purine analog drugs —
   mercaptopurine, azathioprine, allopurinol); PATH-000009 (de novo
   alternative), PATH-000011 (catabolism/urate link), PATH-000003
   (PRPP source).

### PATH-000011 — Purine catabolism → uric acid
1. PATH_ID: PATH-000011
2. NAME: Purine catabolism — GMP/AMP → xanthine → uric acid
3. OVERVIEW: Sequential deamination/oxidation of purine nucleotides to
   uric acid (humans, uricotelic) or allantoin (most mammals, via
   uricase). Key enzymes: 5′-nucleotidase, adenosine deaminase,
   purine nucleoside phosphorylase, xanthine oxidase. Defects → gout
   (hyperuricemia), SCID (ADA deficiency), Lesch–Nyhan.
4. KEY_ENZYMES: adenosine deaminase; purine nucleoside phosphorylase;
   xanthine oxidoreductase (xanthine oxidase/dehydrogenase — molybdo-
   pterin enzyme, D014 bioinorganic); uricase (absent in humans).
5. NET_STOICHIOMETRY:
   AMP → IMP → hypoxanthine → xanthine → uric acid (via xanthine oxidase,
   O2 consumed, H2O2 produced); GMP → guanine → xanthine converges.
   Uric acid: C5H4N4O3; further to allantoin (C4H6N4O3) in uricolytic
   species. H2O2 from xanthine oxidase contributes to oxidative stress.
6. REGULATION: Catabolic flux driven by nucleotide turnover and dietary
   purines; xanthine oxidase inhibited by allopurinol (drug target);
   urate excretion via renal URAT1 transporters.
7. COMPARTMENTALIZATION: Degradation mostly cytosolic; xanthine oxidase
   bound to peroxisomal/ER membranes producing H2O2 locally.
8. CROSS_REFERENCES: D031, D081, D082, D033 (allopurinol, febuxostat),
   D014 (molybdenum cofactor chemistry); PATH-000009/000010 upstream;
   PATH-000017/000023 tangential.

### PATH-000012 — Pyrimidine de novo synthesis
1. PATH_ID: PATH-000012
2. NAME: Pyrimidine de novo synthesis — UMP → UDP/CTP, dTMP
3. OVERVIEW: Six-step cytosolic pathway to UMP from bicarbonate, glutamine,
   and aspartate, then phosphorylation to UDP/UTP and CTP; dTMP via
   thymidylate synthase (folate-dependent) and ribonucleotide reductase.
   Regulated at the first committed step (CPS II, activated by PRPP,
   inhibited by UTP).
4. KEY_ENZYMES: carbamoyl phosphate synthetase II (CPS II — cytosolic,
   glutamine-dependent, distinct from mitochondrial CPS I); aspartate
   transcarbamoylase (ATCase, trimeric allosteric); dihydroorotase;
   dihydroorotate dehydrogenase (mitochondrial, ubiquinone-linked);
   orotate phosphoribosyltransferase; OMP decarboxylase; CTP synthetase;
   thymidylate synthase; ribonucleotide reductase.
5. NET_STOICHIOMETRY (to UMP, approximate):
   CO2 + Glutamine + Aspartate + PRPP + ATP → UMP + Glutamate + CO2 +
   Pi (dihydroorotate DH step produces ubiquinol/FADH2 equivalent;
   CTP adds ATP→ADP+Pi; dTMP adds methylene-THF).
6. REGULATION: CPS II inhibited by UTP, activated by PRPP and ATP;
   ATCase inhibited by CTP (end product), activated by ATP. Feedback
   coordinated with purine synthesis via shared PRPP pool. Chemotherapy:
   5-fluorouracil inhibits thymidylate synthase.
7. COMPARTMENTALIZATION: Enzymes split: CPS II–dihydroorotase cytosolic,
   dihydroorotate DH inner mitochondrial membrane (transports DHODH
   substrate across via ORNT transporter), later steps cytosolic.
8. CROSS_REFERENCES: D031, D081, D082, D033 (5-FU, leflunomide target
   DHODH); PATH-000003 (PRPP), PATH-000023 (folate-dependent dTMP),
   PATH-000009 (parallel purine logic), PATH-000020 context.

### PATH-000013 — Fatty acid synthesis (cytosolic, FAS)
1. PATH_ID: PATH-000013
2. NAME: De novo fatty acid synthesis — acetyl-CoA → palmitate
3. OVERVIEW: Cytosolic iterative pathway (in animals: multifunctional
   fatty acid synthase, FASN; in plants/bacteria: discrete enzymes)
   assembling palmitate (C16:0) from acetyl-CoA primer + 7 malonyl-CoA
   extender units. Requires NADPH (PPP, PATH-000003), ATP (ACC
   carboxylation), biotin. Produces saturated FAs up to ~C16–C18;
   desaturation/elongation occur later.
4. KEY_ENZYMES: acetyl-CoA carboxylase (ACC1/ACC2 — rate-limiting,
   biotin, citrate-activated, palmitoyl-CoA/AMPK-inhibited); fatty acid
   synthase (KS–MAT–DH–ER–KR–TE domains; enoyl-ACP reductase uses NADPH);
   in plants: KAS I–III, enoyl-ACP reductase (ENR — herbicide target).
5. NET_STOICHIOMETRY (to palmitate):
   8 Acetyl-CoA + 7 ATP + 14 NADPH + 7 H+ → Palmitate + 7 CO2 +
   14 NADP+ + 7 ADP + 7 Pi + 8 CoA (CO2 fixed by ACC released each
   cycle; net 8 acetyl-CoA → C16).
6. REGULATION: ACC inhibited by palmitoyl-CoA, activated by citrate,
   inhibited by AMPK phosphorylation (energy stress). Insulin induces
   FASN transcription; SREBP-1c master regulator. Citrate export via
   citrate shuttle supplies acetyl-CoA + NADPH-equivalent reducing power.
7. COMPARTMENTALIZATION: Cytosol (FASN); acetyl-CoA generated in
   mitochondria exported as citrate → cleaved by ATP-citrate lyase;
   NADPH from malic enzyme + PPP; product palmitate → lipid droplets/
   membranes via acyltransferases.
8. CROSS_REFERENCES: D031, D081, D082, D038 (materials/lipid chemistry);
   PATH-000003 (NADPH), PATH-000004 (acetyl-CoA export), PATH-000014
   (reciprocal β-oxidation), PATH-000015 (cholesterol shares acetyl-CoA).

### PATH-000014 — Fatty acid β-oxidation
1. PATH_ID: PATH-000014
2. NAME: Mitochondrial β-oxidation of fatty acids → acetyl-CoA
3. OVERVIEW: Spiral pathway shortening acyl-CoAs by 2 carbons per cycle
   via oxidation at C2, hydration, oxidation at C3, thiolysis. Even-chain
   FAs → acetyl-CoA (→ TCA/Ketogenesis); odd-chain → propionyl-CoA
   (→ succinyl-CoA via methylmalonyl-CoA mutase, B12-dependent); very-long
   chain FAs enter via peroxisomal β-oxidation first. Major energy source
   in fasting/ endurance.
4. KEY_ENZYMES: acyl-CoA dehydrogenases (very-long/long/medium/short —
   FAD-linked, electron-transferring flavoprotein ETF→ETF-QO→Q);
   enoyl-CoA hydratase; hydroxyacyl-CoA dehydrogenase (NAD+);
   thiolase (ACAA1/2); carnitine shuttle: CPT1, CACT, CPT2 (rate-limiting
   CPT1, inhibited by malonyl-CoA — reciprocal to synthesis).
5. NET_STOICHIOMETRY (per C16 palmitate):
   Palmitoyl-CoA + 7 FAD + 7 NAD+ + 7 CoA + 7 H2O →
   8 Acetyl-CoA + 7 FADH2 + 7 NADH + 7 H+ (ATP yield ~106 ATP/glucose-
   equivalent class; ~129 net per palmitate after activation cost —
   textbook values vary, flagged for QC against D082).
6. REGULATION: CPT1 inhibited by malonyl-CoA (fed state), activated by
   glucagon/fasting via PPARα transcription. HMG-CoA synthase-2
   partitions acetyl-CoA to ketogenesis (PATH-000016) in liver. Peroxisomal
   vs mitochondrial partition by chain length.
7. COMPARTMENTALIZATION: Mitochondrial matrix (short/medium chain);
   peroxisomes (very-long chain, first cycle, produces H2O2 handled by
   catalase ENZ-000017); carnitine shuttle crosses IMM; oxidation
   products (NADH/FADH2 via ETF-QO) feed ETC PATH-000007.
8. CROSS_REFERENCES: D031, D081, D082, D014 (ETF/ETF-QO bioinorganic
   flavoproteins); PATH-000005 (acetyl-CoA → TCA), PATH-000016
   (ketogenesis in liver), PATH-000013 (reciprocal CPT1/malonyl-CoA),
   PATH-000006 (plants convert acetyl-CoA to glucose instead).

### PATH-000015 — Cholesterol biosynthesis (mevalonate pathway tail)
1. PATH_ID: PATH-000015
2. NAME: Cholesterol synthesis — acetyl-CoA → lanosterol → cholesterol
3. OVERVIEW: ~30-step pathway: cytosolic mevalonate arm (HMG-CoA →
   mevalonate → IPP/DMAPP isoprenoids) then ER/microsomal squalene
   synthase + oxidosqualene cyclase + ~19 post-lanosterol steps.
   Rate-limiting at HMG-CoA reductase (HMGR). Provides membranes, steroid
   hormones, bile acids, vitamin D precursors.
4. KEY_ENZYMES: HMG-CoA synthase (cytosolic); HMG-CoA reductase (HMGR —
   rate-limiting, membrane-bound, NADPH-dependent, statin target);
   mevalonate kinase; mevalonate-5-P kinase; mevalonate-5PP decarboxylase
   (→ IPP); isopentenyl-PP isomerase; farnesyl-PP synthase; squalene
   synthase; squalene epoxidase (NADPH + O2); oxidosqualene cyclase
   (OSC — membrane enzyme); lanosterol 14-demethylase (CYP51, P450);
   sterol reductases/isomerases.
5. NET_STOICHIOMETRY (to lanosterol, classically):
   3 Acetyl-CoA → HMG-CoA → Mevalonate; then 3 acetyl-CoA-equivalents
   via IPP/DMAPP → squalene (C30) → lanosterol (C30) → cholesterol (C27,
   −3 CH3 as CO2/2 NADPH per demethylation steps, approximate — step-level
   stoichiometry in D082/ENZ records).
6. REGULATION: HMGR feedback-inhibited by cholesterol (sterol-regulated
   element binding proteins SREBP-1/2 control transcription of HMGR,
   HMGCS, LDL receptor). Statins competitively inhibit HMGR → LDL uptake
   upregulation (D033). Insulin induces, glucagon/fasting repress.
7. COMPARTMENTALIZATION: Early steps cytosol (mevalonate arm);
   squalene→lanosterol→cholesterol in ER (with peroxisomal steps in
   plants); intermediates cross via membranes; LDL-derived cholesterol
   enters via endocytosis (SREBP pathway).
8. CROSS_REFERENCES: D031, D081 (HMGR kinetics, P450 CYP51), D082,
   D033 (statins, ezetimibe, PCSK9), PATH-000025 (mevalonate/isoprenoid
   arm shared), PATH-000013 (acetyl-CoA/NADPH supply).

### PATH-000016 — Ketogenesis
1. PATH_ID: PATH-000016
2. NAME: Ketogenesis — acetyl-CoA → acetoacetate → β-hydroxybutyrate/acetone
3. OVERVIEW: Liver mitochondrial pathway producing ketone bodies
   (acetoacetate, β-hydroxybutyrate, acetone) from acetyl-CoA during
   fasting/starvation — water-soluble fuel for brain/heart/muscle when
   glucose scarce. Occurs in parallel with β-oxidation; requires
   HMG-CoA synthase-2 (mitochondrial isoform distinct from cytosolic
   cholesterol arm).
4. KEY_ENZYMES: HMG-CoA synthase-2 (HMGCS2 — rate-limiting, induced by
   fasting via PPARα/FGF21); HMG-CoA lyase; β-hydroxybutyrate
   dehydrogenase (BDH1 — reversible, interconverts acetoacetate/
   βHB using NAD+/NADH); spontaneous decarboxylation → acetone
   (minor, exhaled).
5. NET_STOICHIOMETRY (per acetoacetate):
   2 Acetyl-CoA + H2O → Acetoacetate2− + 2 CoA + 2 H+ (HMGCS2+lyase);
   Acetoacetate + NADH + H+ ⇌ β-Hydroxybutyrate + NAD+ (BDH1).
   βHB export via monocarboxylate transporters; re-activation to
   acetoacetyl-CoA in extrahepatic mitochondria via SCOT
   (succinyl-CoA:3-ketoacid CoA transferase) + thiolase → 2 acetyl-CoA.
6. REGULATION: HMGCS2 transcription strongly induced by fasting,
   glucagon, low insulin (via PPARα, FGF21, histone acetylation at
   promoter); repressed by insulin/carbohydrate feeding. BDH1 equilibrium
   tracks mitochondrial NAD+/NADH — βHB/acetoacetate ratio reports
   redox state (used diagnostically in D035).
7. COMPARTMENTALIZATION: Synthesis strictly mitochondrial matrix (liver);
   utilization in extrahepatic mitochondria (heart, skeletal muscle,
   brain during starvation); export via MCT transporters.
8. CROSS_REFERENCES: D031, D081, D082, D035 (βHB as clinical analyte);
   PATH-000014 (acetyl-CoA supply), PATH-000002 (gluconeogenesis — both
   fasting responses), PATH-000015 (shared HMG-CoA chemistry, distinct
   compartments/isoforms).

### PATH-000017 — Glycogen metabolism
1. PATH_ID: PATH-000017
2. NAME: Glycogen synthesis and degradation — liver and muscle
3. OVERVIEW: Glycogen is the storage polymer of glucose (α-1,4 with
   α-1,6 branches). Synthesis: UDP-glucose → glycogen via glycogenin
   priming + glycogen synthase + branching enzyme. Degradation:
   glycogen phosphorylase + debranching enzyme → G1P → G6P (liver →
   glucose via G6Pase; muscle → glycolysis). Regulation is hormonal
   (insulin vs glucagon/epinephrine) via cAMP/PKA and insulin/AKT
   pathways.
4. KEY_ENZYMES: UDP-glucose pyrophosphorylase (G1P + UTP → UDP-Glc +
   PPi); glycogenin (self-priming glucosyltransferase); glycogen synthase
   (rate-limiting synthesis, allosteric + phosphorylation cascade);
   branching enzyme (α-1,6); glycogen phosphorylase (rate-limiting
   degradation, allosteric AMP/ATP/G6P + PKA phosphorylation); debranching
   enzyme (glucosyltransferase + α-1,6-glucosidase); phosphoglucomutase.
5. NET_STOICHIOMETRY (per glucose residue mobilized):
   Glycogen(n) + Pi → Glycogen(n−1) + Glucose-1-phosphate
   (liver: G1P → G6P → Glucose + Pi via G6Pase, export);
   synthesis: UDP-Glucose + Glycogen(n) → Glycogen(n+1) + UDP.
6. REGULATION: Glycogen phosphorylase activated by AMP, epinephrine/
   glucagon (cAMP→PKA→phosphorylase kinase); inhibited by ATP, G6P,
   glucose, insulin. Glycogen synthase dephosphorylated/activated by
   insulin (AKT→GSK3 inhibition→PP1 activation). Liver glycogen maintains
   blood glucose; muscle glycogen fuels contraction.
7. COMPARTMENTALIZATION: Cytosolic granules (glycogenin-centered);
   liver granules near ER/smooth ER for G6Pase access; muscle granules
   distributed between myofibrils; lysosomal acid α-glucosidase
   degrades glycogen in Pompe disease context (D033/D085).
8. CROSS_REFERENCES: D031, D081, D082; PATH-000001 (glycolysis consumes
   G6P), PATH-000002 (G6Pase gluconeogenic endpoint), PATH-000003 (G6P
   branch to PPP), D033 (Pompe disease ERT).

### PATH-000018 — Oxygenic photosynthesis (light reactions + Calvin cycle)
1. PATH_ID: PATH-000018
2. NAME: Photosynthesis — photochemistry + CO2 fixation
3. OVERVIEW: Two coupled modules in chloroplasts (and cyanobacteria):
   (a) light reactions — PSII splits water, plastoquinone/cytochrome b6f/
   plastocyanin/PSI reduce NADP+ to NADPH while pumping H+ into lumen to
   drive ATP synthase; (b) Calvin cycle — RuBisCO fixes CO2 into
   triose-P, regenerated using ATP + NADPH. Net per 3 CO2 → 1 G3P.
4. KEY_ENZYMES: photosystem II (D1/D2, Mn4CaO5 OEC, pheophytin, QA/QB);
   plastoquinone/plastoquinol; cytochrome b6f; plastocyanin (Cu protein);
   photosystem I (P700); ferredoxin-NADP+ reductase (FNR, FAD); ATP
   synthase (CF1Fo, proton-driven); RuBisCO large/small subunits
   (ENZ-000014); phosphoribulokinase; G3P dehydrogenase (NADPH);
   aldolase/transketolase regeneration.
5. NET_STOICHIOMETRY (Calvin, per 3 CO2):
   3 CO2 + 9 ATP + 6 NADPH + 6 H+ → Glyceraldehyde-3-P + 9 ADP +
   8 Pi + 6 NADP+ + 3 H2O (classical Calvin balance;
   light reactions supply the 3 ATP/NADPH equivalents per CO2
   depending on H+/ATP ratio ~4–5 and Q-cycle).
   Whole-plant net (with photorespiration omitted):
   6 CO2 + 6 H2O → C6H12O6 + 6 O2 (see RXN-000081).
6. REGULATION: Light-state transitions (STN7/STN8, PQ pool redox);
   non-photochemical quenching (xanthophyll cycle, PsbS); Calvin cycle
   activated by light via thioredoxin reduction of FBPase/G3PDH/PRK;
   RuBisCO activase (RuBP carboxylation requires RuBP-bound enzyme —
   inhibited by CABP under stress); CO2 limitation via stomata.
7. COMPARTMENTALIZATION: Thylakoid membranes (light reactions, lumen vs
   stroma H+ gradient); stroma (Calvin cycle, Fd/FNR); cytosol for
   sucrose export (triose-P → sucrose-6-P via SPS in stroma then
   export); mitochondrial respiration consumes photoassimilate at night
   (CAM/idling described in D082).
8. CROSS_REFERENCES: D031, D081 (metalloproteins: Mn cluster, Fe-S,
   Cu plastocyanin — D014), D082, D074 (artificial photosynthesis),
   D038 (materials for solar fuels); PATH-000019 (photorespiration),
   PATH-000001 (glycolysis in reverse at night), RXN-000081, MECH-PSII-OEC
   and MECH-RuBisCO in MECH archive.

### PATH-000019 — Photorespiration (C2 oxidative photosynthetic carbon cycle)
1. PATH_ID: PATH-000019
2. NAME: Photorespiration — RuBisCO oxygenase branch → phosphoglycolate salvage
3. OVERVIEW: When RuBisCO oxygenates RuBP instead of carboxylating it,
   1-phosphoglycerate + 2-phosphoglycolate (2-PG) form. 2-PG is dephosphorylated
   and enters the peroxisomal/glyoxysomal C2 cycle, releasing CO2 and
   recovering 75% of carbon as 3-PG. Net loss of fixed carbon + energy;
   dominant in C3 plants under heat/drought (stomatal closure → low CO2).
4. KEY_ENZYMES: RuBisCO oxygenase activity (same ENZ-000014); glycolate
   oxidase (peroxisomal, produces H2O2 → catalase); glutamate:glyoxylate
   aminotransferase (GGAT, peroxisomal); serine:glyoxylate
   aminotransferase (SGAT, peroxisomal); hydroxypyruvate reductase;
   glycerate kinase; glutamate synthase (Fd-GOGAT, chloroplastic);
   PEP carboxylase (anaplerotic).
5. NET_STOICHIOMETRY (per 2 oxygenation events ≈ 1 CO2 released, carbon
   loss ~25–30% under hot conditions):
   RuBP + O2 → 3-PG + 2-PG; 2 × 2-PG → ... → serine/glycine → glyoxylate
   → glycine decarboxylase complex (mitochondrial) → CO2 + NH3 +
   methylene-THF; NH3 reassimilated via GS/GOGAT; overall consumes
   ATP/NADPH with no net carbohydrate gain.
6. REGULATION: Driven by RuBisCO specificity factor (Sc/o2 ~80–100 in
   C3); temperature-dependent O2/CO2 solubility ratio worsens at heat.
   Ameliorated in C4 plants (CO2 concentrating) and CAM (temporal
   separation); engineered photorespiration bypasses under research
   (D050/D099 frontier).
7. COMPARTMENTALIZATION: Three-organelle cycle — chloroplast (RuBP
   oxygenation, initial 2-PG), peroxisome (glycolate oxidation,
   transamination), mitochondria (glycine decarboxylase, releases CO2/NH3),
   back to chloroplast (serine→3-PG).
8. CROSS_REFERENCES: D031, D081, D082; PATH-000018 (Calvin branch point),
   PATH-000020 (nitrogen fixation analogy for CO2-concentrating
   strategies), D050 (emerging bypass engineering), D049 (agricultural
   efficiency).

### PATH-000020 — Biological nitrogen fixation
1. PATH_ID: PATH-000020
2. NAME: Nitrogenase-mediated N2 → NH3 fixation (diazotrophs)
3. OVERVIEW: ATP-dependent reduction of N≡N triple bond to 2 NH3 by
   nitrogenase (MoFe protein + Fe protein) in rhizobia, cyanobacteria,
   free-living diazotrophs. Requires anaerobic microenvironment (leghemoglobin
   in nodules; heterocysts in Nostoc). NH3 assimilated via GS/GOGAT or
   exported to host plant as ureides/amides.
4. KEY_ENZYMES: nitrogenase Fe protein (NifH — dinitrogenase reductase,
   [4Fe-4S], ATP-hydrolyzing); MoFe protein α-subunit (NifD — FeMo-cofactor
   Fe7MoS9C-homocitrate); β-subunit NifK; nitrogenase reductase/ferredoxin
   donors; uptake hydrogenase (H2 recycling); leghemoglobin (O2 buffering,
   heme protein); glutamine synthetase downstream.
5. NET_STOICHIOMETRY:
   N2 + 8 e− + 8 H+ + 16 ATP → 2 NH3 + H2 + 16 ADP + 16 Pi
   (obligatory H2 evolution — ~25% electron loss to H2; NH3 protonates
   to NH4+ at physiological pH).
6. REGULATION: Nif gene cluster transcription controlled by oxygen
   (O2 inactivates FeMo-cofactor), fixed nitrogen (NH4+ repression via
   NifA), and oxygen protection systems (leghemoglobin, heterocysts,
   respiratory protection). Hydrogen evolution tied to nitrogenase
   turnover (H2 is not waste — substrate for uptake hydrogenase).
7. COMPARTMENTALIZATION: Cytoplasmic in bacteria; in rhizobia within
   root-nodule symbiosomes (membrane-bound, low O2); cyanobacterial
   heterocysts; FeMo-cofactor biosynthesis requires radical SAM enzymes
   (NifB/NifEN) — anaerobic maturation.
8. CROSS_REFERENCES: D031, D081 (Fe-S cluster chemistry — D014
   bioinorganic), D082, D076 (soil nitrogen cycle), D038 (biofertilizer
   materials), PATH-000008 (urea disposal of fixed N in animals),
   PATH-000021 (assimilation), D069 (artificial nitrogen fixation analogy).

### PATH-000021 — Nitrogen assimilation (GS/GOGAT and alternatives)
1. PATH_ID: PATH-000021
2. NAME: Inorganic nitrogen assimilation — NH4+/NO3− → amino acids
3. OVERVIEW: Conversion of inorganic N (NH4+ directly; NO3− via
   reduction to NH4+) into organic N via glutamine synthetase (GS)
   and glutamate synthase (GOGAT — Fd- or NADH-dependent). Glutamate/
   glutamine then feed transamination to all amino acids. High-affinity
   scavenging system; rate-limiting GS.
4. KEY_ENZYMES: glutamine synthetase (GS — ATP-dependent, octameric,
   feedback-inhibited by Gln/Trp/His/Carbamoyl-P); glutamate synthase
   (GOGAT — ferredoxin-dependent in plants/chloroplasts, NADH-dependent
   in bacteria); nitrate reductase (Mo-cofactor, cytosolic, reduces
   NO3− → NO2−); nitrite reductase (6e− reduction NO2− → NH4+,
   ferredoxin or NADH-linked); nitrite oxidoreductase in nitrifiers.
5. NET_STOICHIOMETRY (GS/GOGAT cycle):
   NH4+ + Glutamate + ATP → Glutamine + ADP + Pi (GS);
   Glutamine + α-KG + NADPH + H+ → 2 Glutamate + NADP+ (GOGAT, Fd- or
   NADH isoform);
   Net: NH4+ + α-KG + ATP + NADPH + H+ → Glutamate + ADP + Pi + NADP+.
   NO3− route adds 8 e−/2 NAD(P)H per nitrate.
6. REGULATION: GS transcriptionally repressed by NH4+ and glutamine
   (Ntr system in bacteria; NIGT1 in plants); nitrate induces nitrate/
   nitrite reductase + transporters (NRT/NPF); feedback inhibition by
   amino acids. Light-dependent Fd-GOGAT couples assimilation to
   photosynthesis.
7. COMPARTMENTALIZATION: Bacteria: cytosol (GS/GOGAT cytoplasmic);
   plants: GS isoforms in chloroplasts + cytosol, GOGAT in chloroplast;
   nitrate reductase cytosol; nitrite reductase plastid; transporters
   (AMT ammonium transporter, NRT nitrate transporter) at membranes.
8. CROSS_REFERENCES: D031, D081, D082, D076 (soil N cycle — nitrification/
   denitrification context); PATH-000008 (urea — opposite direction),
   PATH-000020 (NH3 supply), PATH-000018 (Fd-GOGAT light coupling),
   PATH-000023 (glutamate feeds one-carbon metabolism).

### PATH-000022 — Sulfur assimilation
1. PATH_ID: PATH-000022
2. NAME: Inorganic sulfate → cysteine/methionine assimilation
3. OVERVIEW: Reduction of sulfate (SO4^2−, +6) to sulfide (−2) then
   incorporation into O-acetylserine → cysteine and O-acetylhomoserine →
   methionine (with one-carbon unit from PATH-000023). Requires 8 e−
   per sulfate (2 ATP activation + APS/PAPS chemistry). In animals,
   methionine/cysteine are essential (no sulfate assimilation); plants/
   microbes assimilate sulfate directly.
4. KEY_ENZYMES: ATP sulfurylase (SO4^2− + ATP → APS + PPi); APS kinase
   (APS → PAPS); APS reductase (PAPS → sulfite, 6e− via thioredoxin/
   FAD/FMN — rate-limiting); sulfite reductase (SiR — ferredoxin/
   siroheme enzyme, sulfite → sulfide); cysteine synthase (O-acetylserine
   + sulfide → cysteine); serine acetyltransferase; methionine synthase
   (5-methyl-THF-dependent); methionine adenosyltransferase → SAM.
5. NET_STOICHIOMETRY (to cysteine, approximate):
   SO4^2− + ATP + 8 e− + 8 H+ + O-acetylserine → Cysteine + Pi +
   2 ADP-equivalents (activation costs 2 ATP equivalents; sulfide
   released as H2S/H− by SiR; exact e−/H+ bookkeeping in D082).
6. REGULATION: APS reductase inhibited by cysteine/glutathione
   (feedback); sulfur deficiency induces sulfate transporters (SULTR)
   + assimilation enzymes; thioredoxin system couples to photosynthetic
   electron flow; methionine synthase requires B12 cofactor
   (cobalamin-dependent methyltransferase).
7. COMPARTMENTALIZATION: Plants: sulfate uptake at roots (SULTR),
   reduction in plastids (SiR ferredoxin-linked), cysteine synthesis
   cytosol, exported via phloem (glutathione transport); mitochondria
   for methionine salvage/transsulfuration. Microbes: cytosol (APS
   pathway) or periplasmic (some bacteria use sulfite reductase directly).
8. CROSS_REFERENCES: D031, D081 (ferrodoxin/siroheme chemistry — D014),
   D082, D076 (soil sulfur cycle), PATH-000023 (one-carbon for
   methionine), PATH-000021 (N assimilation parallels), D033
   (methionine/cysteine nutritional chemistry).

### PATH-000023 — One-carbon (folate/B12) metabolism
1. PATH_ID: PATH-000023
2. NAME: One-carbon metabolism — folate cycle, methionine/SAM, nucleotide synthesis
3. OVERVIEW: Interconversion of one-carbon units at oxidation states
   (formate, formaldehyde, methylene, methyl) carried by tetrahydrofolate
   (THF) and cobalamin (B12). Donors/acceptors: serine/glycine (SHMT),
   histidine, tryptophan, choline (betaine), methionine cycle (homocysteine
   remethylation → methionine → SAM → SAH → homocysteine). Feeds purine/
   pyrimidine synthesis, methionine, thymidylate, methylation reactions.
4. KEY_ENZYMES: serine hydroxymethyltransferase (SHMT1/2 — pyridoxal
   phosphate, reversible Ser↔Gly); methylenetetrahydrofolate reductase
   (MTHFR — generates 5-methyl-THF, FAD-dependent, C677T polymorphism);
   methionine synthase (B12-dependent, homocysteine + 5-methyl-THF →
   methionine); betaine-homocysteine methyltransferase (BHMT);
   methionine adenosyltransferase (MAT → SAM); glycine cleavage system
   (GCS — mitochondrial, releases CO2/NH3/methylene-THF); thymidylate
   synthase; methylenetetrahydrofolate dehydrogenase/methenyl-THF
   cyclohydrolase (bifunctional MTHFD).
5. NET_STOICHIOMETRY (key transfers):
   Serine + THF ⇌ Glycine + 5,10-Methylene-THF + H2O (SHMT);
   5,10-Methylene-THF + NADPH → 5-Methyl-THF (MTHFR);
   Homocysteine + 5-Methyl-THF → Methionine + THF (methionine synthase,
   B12); Methionine + ATP → SAM + PPi + Pi (MAT);
   SAM → SAH after methyl donation → homocysteine (SAH hydrolase).
6. REGULATION: MTHFR inhibited by SAM (feedback) and S-adenosylhomocysteine;
   methionine synthase requires B12 (deficiency → megaloblastic anemia,
   homocysteinemia); folate deficiency → neural tube defects (public
   health folic acid fortification, D077 food chemistry); homocysteine
   is an independent cardiovascular risk marker (D085/D035).
7. COMPARTMENTALIZATION: Cytosolic + mitochondrial isoforms (SHMT1/2,
   MTHFD1/2, GCS strictly mitochondrial — supplies mitochondrial one-
   carbon pools); methionine cycle cytosolic; folate transporters
   (RFC/SLC19A1, PCFT) at membranes.
8. CROSS_REFERENCES: D031, D081 (PLP-dependent enzymes, B12 corrinoid
   chemistry — D014), D082, D077 (folate in nutrition), PATH-000009/
   000012 (one-carbon into nucleotides), PATH-000022 (methionine),
   PATH-000003 (glycine/serine junction).

### PATH-000024 — Fermentation: lactic and alcoholic
1. PATH_ID: PATH-000024
2. NAME: Anaerobic fermentation — lactate and ethanol branches
3. OVERVIEW: Regeneration of NAD+ from NADH when O2 absent (or
   NAD+ regeneration outpaces ETC), allowing glycolysis to continue.
   Lactic fermentation: pyruvate → lactate (LDH). Alcoholic
   fermentation: pyruvate → acetaldehyde (pyruvate decarboxylase, TPP)
   → ethanol (alcohol dehydrogenase). Occurs in muscle (lactate),
   yeast/lactic acid bacteria, some cancer cells (Warburg — even with
   O2, partial).
4. KEY_ENZYMES: ENZ-000005 lactate dehydrogenase (LDH — NADH-dependent,
   H- transfer); pyruvate decarboxylase (PDC — thiamine pyrophosphate +
   Mg2+, yeast/bacteria); alcohol dehydrogenase (ADH — zinc-dependent,
   NADH); lactate exporters (MCT1/4 monocarboxylate transporters —
   Cori cycle transport).
5. NET_STOICHIOMETRY:
   Lactic: Glucose + 2 ADP + 2 Pi → 2 Lactate− + 2 ATP + 2 H2O
   (pyruvate + NADH + H+ → lactate + NAD+; balanced: glucose C6H12O6 +
   2 ADP3− + 2 HPO4^2− → 2 C3H5O3− + 2 ATP4− + 2 H2O + 2 H+, textbook
   variant).
   Alcoholic: Glucose → 2 Ethanol + 2 CO2 + 2 ATP (net same ATP as
   lactic, loses 2 C as CO2).
6. REGULATION: LDH substrate-level control by NAD+/NADH ratio;
   pyruvate decarboxylase inhibited by sulfite; ADH equilibrium favors
   ethanol at high NADH (yeast fermentation) or acetaldehyde oxidation
   at high NAD+ (alcohol metabolism in liver — toxico-metabolic link
   D085). Cori cycle shuttles lactate liver↔muscle.
7. COMPARTMENTALIZATION: Cytosolic enzymes; lactate exported via MCT;
   ethanol diffuses; acetaldehyde toxicity in liver mitochondria
   (ALDH2 polymorphism — D085/D035); acetaldehyde dehydrogenase
   mitochondrial.
8. CROSS_REFERENCES: D031, D081 (kinetics, zinc/TPP enzymes), D082
   (ATP yield comparison), D085 (alcohol metabolism/toxicity),
   PATH-000001 (glycolysis upstream), PATH-000002 (lactate →
   gluconeogenesis, Cori cycle), PATH-000007 (ETC bypass), D033
   (ethanol as solvent/drug vehicle).

### PATH-000025 — Mevalonate/isoprenoid pathway (IPP/DMAPP → terpenoids)
1. PATH_ID: PATH-000025
2. NAME: Isoprenoid biosynthesis — mevalonate pathway to IPP/DMAPP and terpenoids
3. OVERVIEW: Cytosolic (mevalonate) route producing isopentenyl pyrophosphate
   (IPP) and dimethylallyl pyrophosphate (DMAPP), the C5 building blocks
   condensed to C10 (monoterpene), C15 (sesquiterpene), C20 (diterpene),
   C30 (squalene), C40 (carotenoid via GGPP), and longer prenyl chains
   for protein prenylation. Non-mevalonate (MEP/DOXP) pathway operates in
   plastids/bacteria — two distinct routes to IPP/DMAPP.
4. KEY_ENZYMES: HMG-CoA synthase; HMG-CoA reductase (shared with
   cholesterol arm); mevalonate kinase; phosphomevalonate kinase;
   diphosphomevalonate decarboxylase; IPP isomerase (Δ3→Δ2 isomerization);
   farnesyl-PP synthase (FPPS — C5+C5→C10+C5→C15); geranylgeranyl-PP
   synthase (GGPPS); squalene synthase; phytoene synthase (plants);
   prenyltransferases (protein prenylation: farnesyltransferase,
   geranylgeranyltransferase — drug targets for statins/FTI research).
5. NET_STOICHIOMETRY (C5 unit synthesis):
   3 Acetyl-CoA → Mevalonate-5PP → IPP + CO2 + 2 Pi (via HMGR arm,
   2 NADPH, ATP costs); IPP ⇌ DMAPP (isomerase). Condensation:
   IPP + DMAPP → GPP (C10); +IPP → FPP (C15); +IPP → GGPP (C20);
   FPP+FPP → Squalene (C30, via presqualene PP). Each condensation
   releases PPi.
6. REGULATION: HMGR rate-limiting and shared control with cholesterol;
   FPPS/GGPPS feedback by downstream products; MEP pathway regulated by
   DXS (1-deoxy-D-xylulose-5-P synthase, rate-limiting in plastids);
   cross-talk between MVA and MEP pools demonstrated for carotenoid/
   tocopherol synthesis.
7. COMPARTMENTALIZATION: Mevalonate arm cytosolic (animals, fungi,
   archaea, some bacteria); MEP pathway plastidial in plants/algae +
   bacterial cytosol; protein prenylation on ER membrane (farnesyl/
   geranylgeranyltransferases embedded); carotenoids accumulate in
   plastid chromoplasts; prenylated proteins anchor to membranes
   ( Ras family — D032 drug target context).
8. CROSS_REFERENCES: D031, D081, D082, D033 (statins, bisphosphonates
   target FPPS, anti-prenylation agents), D038 (functional materials —
   carotenoids, rubber isoprene), D077 (vitamin A/terpenoid nutrition),
   PATH-000015 (cholesterol tail), PATH-000014 (acetyl-CoA supply),
   PATH-000016 (HMG-CoA chemistry distinct compartments).

### PATH-000026 — Shikimate pathway
1. PATH_ID: PATH-000026
2. NAME: Shikimate pathway — phosphoenolpyruvate + erythrose-4-P → aromatic amino acids
3. OVERVIEW: Seven-step pathway (plants, bacteria, fungi; absent in
   animals — aromatic amino acids essential) converting PEP + erythrose-4-P
   to chorismate, the precursor of phenylalanine, tyrosine, tryptophan,
   and downstream secondary metabolites (phenylpropanoids, alkaloids,
   vitamins E/K, siderophores, antibiotics). Rate-limiting at
   5-enolpyruvylshikimate-3-phosphate synthase (EPSP synthase) and
   DAHP synthase.
4. KEY_ENZYMES: DAHP synthase (3 isoforms in plants — feedback
   regulation by aromatic amino acids); dehydroquinate synthase;
   shikimate dehydrogenase (NADPH); shikimate kinase (ATP);
   EPSP synthase (glyphosate target — competitive inhibitor);
   chorismate mutase/prephenate dehydrogenase (Phe/Tyr branches);
   anthranilate synthase (Trp branch); Trp synthetase A/B.
5. NET_STOICHOIOMETRY:
   PEP + Erythrose-4-P + NADPH + ATP → Chorismate + Pi + NADP+ + ADP
   (per aromatics: +Gln → Phe/Tyr/Trp; Trp costs additional Gln + PRPP
   via anthranilate → CDRP → InGP → Trp; full stoichiometry in D082).
6. REGULATION: DAHP synthase inhibited by phenylalanine/tyrosine/
   tryptophan (isoform-specific in plants); chorismate mutase feedback;
   EPSP synthase inhibited by glyphosate (herbicide — D078 pesticide
   chemistry); anthranilate synthase inhibited by tryptophan.
7. COMPARTMENTALIZATION: Plastidic/cytosolic dual targeting of pathway
   enzymes in plants (chorismate exported to cytosol for phenylpropanoid
   metabolism); bacterial cytosol; mitochondrial isoforms in some fungi;
   chorismate feeds cytosolic aromatic amino acid biosynthesis and
   phenylalanine ammonia-lyase (PAL) → cinnamate → lignin/UV protectants.
8. CROSS_REFERENCES: D031, D081 (PLP, NADPH enzymes; EPSP synthase
   glyphosate mechanism), D082, D078 (glyphosate — herbicide mode of
   action), D077 (aromatic amino acid nutrition), D050 (bio-based
   chemicals from shikimate), PATH-000001/000002 (PEP/G3P junction),
   PATH-000023 (Trp catabolism feeds one-carbon).
