---
title: "Biochemistry Archive — Metabolic Pathways (Set 2)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/12_BIOCHEMISTRY_ARCHIVE/biochem_pathways_2.md
document_type: document
last_reviewed: 2026-11-24
---
# Biochemistry Archive — Metabolic Pathways (Set 2)
- Archive ID: BIOCHEM-PATHWAYS-2
- Authoring agent: F5
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: PATH-000027 – PATH-000052
- Companion files: `biochem_pathways.md` (PATH-000001–000026, F3),
  `biochem_enzymes.md` (ENZ-000001–000025, F3), `biochem_enzymes_2.md`
  (ENZ-000026–000050, F5)
- Cross-references: D031 (biochemistry), D081 (enzymology), D082 (metabolic
  chemistry), D083 (structural biology) where applicable.
- Identifier note: `PATH-` is a corpus extension registered in
  `../00_MASTER_CONTROL/CONVENTIONS.md`.

## PATH RECORD SCHEMA (same as set 1)
Each record uses: 1 PATH_ID · 2 NAME · 3 OVERVIEW · 4 KEY_ENZYMES (ENZ- links) ·
5 NET_STOICHOIOMETRY · 6 REGULATION · 7 COMPARTMENTALIZATION ·
8 CROSS_REFERENCES (D031/D032/D081/D082 + RXN-/MECH- where applicable).

## Conventions on stoichiometry
ATP written as ATP4−/ADP3−; NAD+/NADH, NADP+/NADPH, CoA/acetyl-CoA symbolic.
Net equations balanced for atoms AND charge where a closed stoichiometry
exists; approximate ΔG°′ flagged (unverified) where from memory.

<!-- APPEND -->

### PATH-000027 — Purine nucleoside salvage and deoxynucleotide formation
1. PATH_ID: PATH-000027
2. NAME: Purine salvage detail — nucleosides, deoxynucleotides, dCK route
3. OVERVIEW: Detail layer beneath PATH-000010. Extracellular nucleosides
   enter via concentrative nucleoside transporters (ENT/CNT families);
   cytosolic phosphorylation uses adenosine kinase (AK), deoxycytidine
   kinase (dCK), thymidine kinase 1 (TK1), or 5′-nucleotidase reversal.
   Deoxynucleotides arise mainly via ribonucleotide reductase (RNR —
   PATH-000012 context) on NDPs, plus salvage of deoxynucleosides.
   Mitochondrial nucleotide pools are maintained by separate salvage
   enzymes (TK2, deoxyguanosine kinase dGK).
4. KEY_ENZYMES: adenosine kinase; deoxycytidine kinase; thymidine kinase
   1/2 (TK1 cytosolic S-phase, TK2 mitochondrial); deoxyguanosine kinase
   (dGK, salvage of dG/dA); purine nucleoside phosphorylase (reversible —
   ENZ-000039); 5′-nucleotidases (NT5C family, dephosphorylation);
   ribonucleotide reductase (RNR — separate pathway module).
5. NET_STOICHOIOMETRY:
   Deoxyadenosine + ATP → dAMP + ADP (dGK, salvage);
   Deoxycytidine + ATP → dCMP + ADP (dCK);
   Thymidine + ATP → dTMP + ADP (TK1/TK2);
   Adenosine + ATP → AMP + ADP (AK);
   Nucleoside + Pi ⇌ base + ribose-1-P (PNP reversible — direction set by
   substrate availability).
6. REGULATION: Salvage kinases induced in S-phase/proliferation (TK1
   peaks in S-phase, used as proliferation marker); dCK/dGK substrate-
   inhibited by dNTPs (feedback); ENT transporters target of nucleoside
   analog antivirals and transporter polymorphisms affecting drug
   response (D033/D084). Mitochondrial salvage essential for mtDNA
   replication — TK2 deficiency causes mitochondrial DNA depletion
   syndrome.
7. COMPARTMENTALIZATION: Cytosol (TK1, dCK, AK, 5′-nucleotidases);
   mitochondria (TK2, dGK — matrix/membrane-associated); plasma membrane
   nucleoside transporters (ENT1–4 equilibrative, CNT1–3 concentrative);
   lysosomes (nucleoside transport for salvage).
8. CROSS_REFERENCES: D031, D081, D082, D033 (nucleoside analog drugs —
   AZT, gemcitabine, 5-FU salvage activation); PATH-000010 (purine salvage
   overview), PATH-000012 (RNR de novo deoxy route), PATH-000051
   (interconversion).

### PATH-000028 — Pyrimidine nucleoside salvage
1. PATH_ID: PATH-000028
2. NAME: Pyrimidine salvage — uridine/cytidine/thymidine kinases and UMP synthase
3. OVERVIEW: Salvage of pyrimidine nucleosides to nucleotides. Two kinase
   branches: uridine/cytidine → UMP/CMP via uridine-cytidine kinase
   (UCK — salvage of both via UMP→CMP aminase direction) and deoxy forms
   via dCK/TK1. UMP also formed de novo by UMP synthase (bifunctional:
   CPS II + orotate phosphoribosyltransferase/OMP decarboxylase) from
   glutamine + PRPP — the mammalian fusion of the two bacterial steps.
   Salvage predominates for dietary/turnover-derived pyrimidines.
4. KEY_ENZYMES: UCK (EC 2.7.1.48 — uridine + ATP → UMP); cytidine
   deaminase (CDA — cytidine → uridine, rate-limiting salvage step);
   deoxycytidine kinase; thymidine kinase 1/2; UMP synthase (CAD —
   CPS II + ATCase + DHO + OPRT + ODC domains); CTP synthetase
   (CTP from UTP, glutamine amidotransferase); UMP kinase.
5. NET_STOICHIOMETRY:
   Uridine + ATP → UMP + ADP (UCK);
   Cytidine + H2O → Uridine + NH3 (CDA);
   Deoxycytidine + ATP → dCMP + ADP (dCK); dCMP → dUMP → dTMP
   (TS + RNR as needed);
   Glutamine + PRPP + CO2 + ATP → UMP + ... (UMP synthase de novo —
   shared stoichiometry with PATH-000012).
6. REGULATION: UCK broadly expressed, low Km for uridine; CDA in liver/
   gut (plasma cytidine → uridine first). Thymidine salvage is the major
   source of dTMP in non-dividing cells (TK1 low in quiescent cells);
   cancer cells shift to de novo RNR + thymidylate synthase (5-FU
   exploits this — PATH-000012). 5-FdUMP inhibits TS and is trapped via
   salvage phosphorylation (D033).
7. COMPARTMENTALIZATION: UCK/dCK/TK1 cytosolic; TK2 mitochondrial;
   UMP synthase (CAD) cytosolic multifunctional; transport via ENT
   family; salvage nucleotides feed nuclear and mitochondrial pools.
8. CROSS_REFERENCES: D031, D081, D082, D033 (gemcitabine — dCK-activated
   prodrug; 5-FU/FTD salvage trapping); PATH-000012 (de novo pyrimidine),
   PATH-000027 (purine salvage parallel), PATH-000023 (dTMP folate
   dependence), PATH-000050 (degradation counterpart).

### PATH-000029 — NAD+ biosynthesis and salvage
1. PATH_ID: PATH-000029
2. NAME: NAD+ metabolism — de novo (kynurenine/aspartate routes) and salvage
3. OVERVIEW: NAD+ (nicotinamide adenine dinucleotide) is regenerated by
   three routes: (a) salvage of nicotinamide/NR/nicotinic acid via
   NAMPT or NRK1/2 → NMN → NAD+ (dominant in mammals); (b) de novo from
   tryptophan via kynurenine pathway (hepatic, ~60 tryptophan/NAD+);
   (c) aspartate route (bacteria, NAD synthase). Nicotinamide riboside
   and NMN are marketed NAD+ boosters (evidence status mixed — flagged).
   NAD+ is consumed by sirtuins, PARPs, CD38 — not only redox.
4. KEY_ENZYMES: NAMPT (nicotinamide phosphoribosyltransferase — rate-
   limiting salvage, produces NMN from nicotinamide + PRPP); NMN
   adenylyltransferase (NMNAT1–3 isoforms); NAD+ synthase (de novo);
   tryptophan 2,3-dioxygenase (kynurenine entry); kynurenine
   3-monooxygenase; quinolinate phosphoribosyltransferase; NAD kinase
   (NAD+ → NADP+); nicotinamide mononucleotide adenylyltransferase;
   NADH dehydrogenases regenerate NAD+ continuously (ETC — PATH-000007).
5. NET_STOICHIOMETRY:
   Nicotinamide + PRPP + ATP → NMN + PPi (NAMPT);
   NMN + ATP → NAD+ + PPi (NMNAT);
   Kynurenine route: Trp + O2 → ... → quinolinate → NAD+ (full balance
   in D082); NAD+ + ATP → NADP+ + ADP (NADK); NAD+ consumed by sirtuins:
   NAD+ + acetyl-lysine → O-acetyl-ADP-ribose + deacetylated protein
   + nicotinamide (NAD+ → NAM + acetyl-ADPR).
6. REGULATION: NAMPT induced by calorie restriction/exercise (sirtuin
   axis hypothesis — partly supported); NAMPT inhibited by its products
   NAM/NAD+; de novo route feedback-controlled; NAD+ decline with age
   (unverified magnitude); NAMPT is a target of FK866 (antitumor
   agent — D033/D084). NAM excretion in urine reflects NAD+ turnover.
7. COMPARTMENTALIZATION: Salvage enzymes cytosolic (NAMPT, NMNAT1/3) and
   mitochondrial (NMNAT2); NMN/NAD+ transport across mitochondrial
   membrane via specific carriers; de novo in liver cytosol/mitochondria.
8. CROSS_REFERENCES: D031, D081, D082, D033 (NMN/NR supplements,
   FK866); PATH-000030 (NADPH parallel pool), PATH-000007 (NADH→NAD+
   regeneration), PATH-000033 (sirtuin-linked methylation), D084
   (NAMPT as cancer target), D035 (NAD+ metabolites as biomarkers).

### PATH-000030 — NADPH metabolism — production and consumption balance
1. PATH_ID: PATH-000030
2. NAME: NADPH economy — reductive biosynthesis vs oxidative defense
3. OVERVIEW: NADPH is the cell's principal reductant, produced by PPP
   oxidative arm (G6PDH + 6PGDH), IDH1/2 (malic enzyme also), MTHFD2
   (mitochondrial one-carbon), and FA desaturation side products.
   Consumed by FA/cholesterol synthesis, antioxidant systems
   (glutathione reductase, thioredoxin reductase), NOX ROS generation,
   CYP450 electron donation, and steroidogenesis. NADPH/NADP+ ratio is
   a metabolic state variable distinct from NADH/NAD+.
4. KEY_ENZYMES: ENZ-000031 G6PDH (major cytosolic source); ENZ-000032
   6PGDH; IDH1/2 (NADP+-dependent, reductive carboxylation also);
   malic enzyme 1 (ME1 cytosolic); mitochondrial transhydrogenase
   (NADH + NADP+ ⇌ NAD+ + NADPH — energy-coupled, proton-motive driven);
   consumers: glutathione reductase, thioredoxin reductase, NOX1–5,
   CYP450 reductase, FAS/ACC arm, HMGR.
5. NET_STOICHOIOMETRY:
   G6P + 2 NADP+ + H2O → Ru5P + CO2 + 2 NADPH + 2 H+ (PPP oxidative);
   Isocitrate + NADP+ → α-KG + CO2 + NADPH (IDH1/2);
   Malate + NADP+ → Pyruvate + CO2 + NADPH (ME1);
   NADH + NADP+ + H+(IMS→matrix) → NAD+ + NADPH (transhydrogenase —
   proton-coupled, ΔG depends on Δp).
6. REGULATION: G6PDH is the committed NADPH generator — inhibited by
   NADPH, fatty acyl-CoA; oxidative stress activates via NRF2 and by
   NADP+ availability; PPP flux coordinated with glycolysis via
   transaldolase/transketolase return flux (PATH-000031). Transhydrogenase
   activity depends on mitochondrial membrane potential — effectively
   converts NADH energy into NADPH under energy-rich states.
7. COMPARTMENTALIZATION: Cytosol (PPP, ME1, IDH1, GSH/Trx systems);
   mitochondria (IDH2, ME2/3, transhydrogenase, steroidogenic NADPH);
   peroxisomes (β-oxidation NADPH for 2,4-dienoyl-CoA reductase);
   ER (CYP450 reductase NADPH consumption).
8. CROSS_REFERENCES: D031, D081, D082; PATH-000003 (PPP context),
   PATH-000013 (FA synthesis demand), PATH-000015 (cholesterol),
   PATH-000029 (NAD+ parallel), PATH-000035 (glutathione reduction),
   D014 (transhydrogenase proton coupling), D085 (NOX ROS/oxidative stress).

### PATH-000031 — Non-oxidative PPP in detail — transketolase/transaldolase routing
1. PATH_ID: PATH-000031
2. NAME: Non-oxidative pentose phosphate pathway — carbon rearrangements
3. OVERVIEW: Detail layer beneath PATH-000003. Transketolase (TPP-dependent
   2-carbon transfer) and transaldolase (3-carbon transfer, class I aldolase
   mechanism) reversibly interconvert pentose phosphates, hexose phosphates,
   and triose phosphates. Three operating modes: (a) ribose-5-P production
   for nucleotides (PATH-000009/000012); (b) NADPH + glycolytic return
   (all hexose → CO2 + NADPH when PPP runs cyclically); (c) combined
   ribose + NADPH production (mixed mode).
4. KEY_ENZYMES: ribose-5-phosphate isomerase (Ru5P → R5P);
   ribulose-5-P 3-epimerase; transketolase ENZ-000033 (TPP + Mg2+);
   transaldolase ENZ-000034 (Lys229 Schiff base, class I aldolase);
   upstream G6PDH/6PGDH feed Ru5P (PATH-000030).
5. NET_STOICHOIOMETRY (key rearrangements):
   R5P + X5P ⇌ G3P + S7P (transketolase);
   S7P + G3P ⇌ F6P + E4P (transaldolase);
   E4P + X5P ⇌ F6P + G3P (transketolase).
   Net cyclic mode: 6 G6P + 12 NADP+ + 7 H2O → 5 G6P + 6 CO2 +
   12 NADPH + 12 H+ (6 CO2 released, 12 NADPH — matches oxidative arm
   balanced through non-oxidative recycling).
   Ribose mode: G6P + 2 NADP+ + H2O → R5P + CO2 + 2 NADPH + 2 H+
   (partial oxidation; residual carbons return via F6P/G3P to glycolysis).
6. REGULATION: Flux direction set by mass action — R5P/PRPP demand pulls
   ribose forward; NADPH demand pulls carbon through oxidative arm;
   NADPH inhibits G6PDH (feedback). Transketolase requires TPP
   (thiamine — deficiency → Wernicke-Korsakoff link, D077 nutrition);
   transaldolase mutations cause rare pentosuria.
7. COMPARTMENTALIZATION: Cytosolic enzymes; TPP cofactor regenerated by
   thiamine pyrophosphokinase; products feed nucleotide synthesis
   (cytosol) and glycolysis; no membrane transporters needed.
8. CROSS_REFERENCES: D031, D081 (TPP-dependent enzymes, aldolase
   mechanisms — D027 mechanism archive aldol class), D082; PATH-000003
   (parent PPP), PATH-000030 (NADPH), PATH-000009/000012 (R5P → PRPP),
   PATH-000001 (glycolytic junction), D077 (thiamine nutrition).

### PATH-000032 — Folate cycle detail — THF one-carbon interconversions
1. PATH_ID: PATH-000032
2. NAME: Folate cycle — tetrahydrofolate one-carbon carrier chemistry
3. OVERVIEW: Detail layer beneath PATH-000023. THF (from dietary folate
   reduced by DHFR → DHF → THF) carries one-carbon units at oxidation
   states: 5,10-methylene-THF (from serine/glycine via SHMT or GCS),
   5,10-methenyl-THF, 10-formyl-THF, 5-methyl-THF (terminal methyl donor).
   Enzymes: SHMT (Ser↔Gly), MTHFD1/2 (methylene→methenyl→formyl),
   MTHFR (methylene→methyl, irreversible), thymidylate synthase
   (methylene-THF → DHF), methionine synthase (methyl-THF → THF).
   DHF must be re-reduced by DHFR — basis of antifolate chemotherapy.
4. KEY_ENZYMES: serine hydroxymethyltransferase SHMT1/2 (PLP);
   methylenetetrahydrofolate dehydrogenase/methenyl-THF cyclohydrolase
   (MTHFD1 cytosolic trifunctional; MTHFD2 mitochondrial, NADP+-linked,
   cancer-associated); methylenetetrahydrofolate reductase MTHFR
   (FAD, NADPH-dependent, C677T); thymidylate synthase TS;
   dihydrofolate reductase DHFR; methionine synthase (B12);
   10-formyl-THF deformylase (mitochondrial protein deformylase
   connection — D069 bioinspired link).
5. NET_STOICHOIOMETRY:
   Serine + THF ⇌ Glycine + 5,10-Methylene-THF + H2O (SHMT, PLP);
   5,10-Methylene-THF + NADP+ ⇌ 5,10-Methenyl-THF + NADPH (MTHFD);
   5,10-Methenyl-THF + H2O ⇌ 10-Formyl-THF + H+ (cyclohydrolase);
   5,10-Methylene-THF + NADPH → 5-Methyl-THF (MTHFR, irreversible);
   dUMP + 5,10-Methylene-THF → dTMP + DHF (TS);
   DHF + NADPH → THF + NADP+ (DHFR — the recycle step).
6. REGULATION: MTHFR inhibited by SAM and SAH (feedback on methylation
   status); TS inhibited by 5-FdUMP, pemetrexed, methotrexate (D033);
   DHFR inhibited by methotrexate/trimethoprim (D033); folate uptake
   via RFC/PCFT transporters; serum folate is a nutritional biomarker
   (D035). MTHFR C677T → thermolabile enzyme → hyperhomocysteinemia
   risk (D035/D085).
7. COMPARTMENTALIZATION: Cytosolic MTHFD1/SHMT1; mitochondrial
   SHMT2/MTHFD2 (supplies mitochondrial one-carbon pools for
   formyl-Met-tRNA and nucleotide synthesis); THF polyglutamylation
   (FPGS/γ-GCS) retains folate in cells; transporters at plasma
   membrane and mitochondria.
8. CROSS_REFERENCES: D031, D081 (PLP enzymes, folate chemistry — D014
   cofactor), D082, D033 (antifolates — methotrexate, 5-FU, pemetrexed,
   trimethoprim), D077 (folate nutrition, fortification), PATH-000023
   (parent), PATH-000009/000012 (one-carbon into nucleotides),
   PATH-000033 (SAM coupling).

### PATH-000033 — Methionine cycle and SAM-dependent methylation
1. PATH_ID: PATH-000033
2. NAME: Methionine/SAM cycle — methyl donor economy
3. OVERVIEW: Methionine → S-adenosylmethionine (SAM, the universal methyl
   donor) → S-adenosylhomocysteine (SAH) after each methyl transfer →
   homocysteine → remethylated (methionine synthase via 5-methyl-THF,
   or BHMT via betaine) → methionine. ~200 SAM-dependent methyltransferases
   methylate DNA, histones, proteins, lipids, neurotransmitters. SAH is
   a product inhibitor of methyltransferases — SAH hydrolase is essential.
   Distinct from transsulfuration (PATH-000034) — homocysteine partitions
   between remethylation and transulfuration.
4. KEY_ENZYMES: methionine adenosyltransferase MAT1/2/3 (SAM synthesis,
   rate-limiting, ATP → PPi + Pi); SAM-dependent methyltransferases
   (DNA methyltransferases DNMT1/3, histone methyltransferases,
   catechol-O-methyltransferase COMT, phosphatidylethanolamine
   N-methyltransferase PNMT, glycine N-methyltransferase GNMT — major
   hepatic SAM consumer); SAH hydrolase AHCY; methionine synthase
   (MTR, B12); betaine-homocysteine methyltransferase BHMT;
   methionine salvage pathway (MTA → methylthioadenosine → methionine
   regeneration).
5. NET_STOICHOIOMETRY:
   Methionine + ATP → SAM + PPi + Pi (MAT — consumes ATP energy);
   SAM + R-H → SAH + R-CH3 (methyltransferase, generic);
   SAH + H2O → Homocysteine + Adenosine (AHCY);
   Homocysteine + 5-Methyl-THF → Methionine + THF (MTR, B12);
   Homocysteine + Betaine → Methionine + Dimethylglycine (BHMT).
6. REGULATION: MAT activity controlled by SAM/SAH ratio and methionine
   availability; GNMT consumes excess SAM → regulates hepatic SAM pool;
   DNA methyltransferases maintain epigenetic marks (D032 link);
   elevated homocysteine → cardiovascular risk marker (D035/D085);
   methionine restriction extends lifespan in model organisms
   (unverified in humans — flagged).
7. COMPARTMENTALIZATION: SAM synthesis cytosolic (MAT1/2) and
   mitochondrial (MATα1 — mitochondrial SAM pool for mtDNA methylation);
   methyltransferases nuclear/cytosolic/mitochondrial; betaine from
   choline oxidation (dietary choline — D077); SAH hydrolase cytosolic.
8. CROSS_REFERENCES: D031, D081, D082, D032 (epigenetic methylation),
   PATH-000032 (folate donors), PATH-000034 (transsulfuration branch),
   PATH-000044/000045 (COMT in catecholamine/serotonin degradation),
   PATH-000049 (SAM decarboxylase → polyamines), D077 (methionine/
   choline nutrition), D035 (homocysteine biomarker).

### PATH-000034 — Transsulfuration — homocysteine to cysteine
1. PATH_ID: PATH-000034
2. NAME: Transsulfuration — cystathionine β-synthase → cystathionine γ-lyase
3. OVERVIEW: Alternative fate of homocysteine (PATH-000033): two-step
   conversion to cysteine via cystathionine. Cystathionine β-synthase
   (CBS — PLP, heme-regulated) condenses homocysteine + serine →
   cystathionine; cystathionine γ-lyase (CTH — PLP) cleaves to cysteine +
   α-ketobutyrate → propionyl-CoA → succinyl-CoA (anaplerosis). Provides
   cysteine for glutathione (PATH-000035) and protein synthesis.
   Bypasses methionine remethylation — important when methionine
   adequate, folate/B12 deficient, or CBS activated.
4. KEY_ENZYMES: cystathionine β-synthase CBS (PLP-dependent, heme
   cofactor, allosterically activated by SAM, inhibited by SAH);
   cystathionine γ-lyase CTH (PLP, also produces H2S from cysteine/
   cystathionine — signaling molecule); serine as substrate (links to
   PATH-000031/SHMT); methionine synthase competing for homocysteine.
5. NET_STOICHOIOMETRY:
   Homocysteine + Serine → Cystathionine + H2O (CBS);
   Cystathionine + H2O → Cysteine + α-Ketobutyrate (CTH);
   α-Ketobutyrate + CoA + NAD+ → Propionyl-CoA + CO2 + NADH (BCKDH-
   related oxidative decarboxylation);
   Propionyl-CoA → Succinyl-CoA (methylmalonyl-CoA pathway — B12-dependent,
   PATH-000014 odd-chain FA link).
6. REGULATION: CBS is the branch-point controller — activated by SAM
   (high methionine → transsulfuration), inhibited by SAH; CTH produces
   H2S (gasotransmitter — D014/D085 signaling context); cysteine feeds
   GSH synthesis (feedback via GCL); CBS mutations → homocystinuria
   (classical inborn error — D085/D033).
7. COMPARTMENTALIZATION: Cytosolic enzymes (CBS, CTH); heme cofactor
   in CBS links to iron status; products feed GSH synthesis cytosol;
   propionyl-CoA enters mitochondria.
8. CROSS_REFERENCES: D031, D081 (PLP enzymes), D014 (heme cofactor,
   H2S bioinorganic), D082, PATH-000033 (homocysteine source),
   PATH-000035 (cysteine → glutathione), PATH-000032 (folate competition
   for homocysteine), PATH-000014 (propionyl-CoA → succinyl-CoA),
   D077 (methionine/cysteine nutrition), D085 (homocystinuria).

### PATH-000035 — Glutathione synthesis and redox cycle
1. PATH_ID: PATH-000035
2. NAME: Glutathione (GSH) — synthesis, redox recycling, conjugation
3. OVERVIEW: Tripeptide γ-Glu-Cys-Gly, the major cellular antioxidant and
   detoxification cofactor (~1–10 mM cytosolic). Synthesized in two ATP-
   dependent steps from glutamate + cysteine + glycine (cysteine from
   transsulfuration PATH-000034 or diet). Oxidized to GSSG by ROS/enzymes;
   reduced back by glutathione reductase using NADPH (PATH-000030).
   Also substrate for glutathione peroxidases, glutathione S-transferases
   (conjugation of xenobiotics — D085), and protein glutathionylation.
4. KEY_ENZYMES: glutamate-cysteine ligase GCL (rate-limiting, feedback-
   inhibited by GSH); glutathione synthetase GS; glutathione reductase
   GR (NADPH-dependent, FAD); glutathione peroxidases GPX1–8 (selenocysteine
   enzymes — reduce H2O2/organic peroxides); glutathione S-transferases
   GST (Phase II conjugation); γ-glutamyl transpeptidase GGT (extracellular
   salvage of GSH amino acids).
5. NET_STOICHOIOMETRY:
   Glutamate + Cysteine + ATP → γ-Glu-Cys (γ-glutamylcysteine) + ADP + Pi
   (GCL — unusual γ-linkage);
   γ-Glu-Cys + Glycine + ATP → GSH + ADP + Pi (GS);
   2 GSH → GSSG + 2 H+ + 2 e− (oxidation by ROS/GPX);
   GSSG + NADPH + H+ → 2 GSH + NADP+ (GR).
6. REGULATION: GCL rate-limiting and feedback-inhibited by GSH;
   cysteine availability is the physiological limiter (dietary cysteine
   essential in humans — transsulfuration covers need); GSH/GSSG ratio
   ~100:1 maintained by GR+NADPH; GSH exported by MRP transporters;
   deficiency → hemolytic anemia, neurodegeneration (D085).
7. COMPARTMENTALIZATION: Cytosolic synthesis; mitochondrial GSH pool
   (imported via dicarboxylate carrier — separate from cytosolic);
   ER lumen GSH via transporters; extracellular GSH hydrolyzed by GGT
   on cell surfaces for amino acid salvage.
8. CROSS_REFERENCES: D031, D081, D082, D014 (selenium biochemistry —
   GPX selenocysteine), D085 (oxidative stress, acetaminophen toxicity —
   GSH depletion → NAPQI), PATH-000034 (cysteine source), PATH-000030
   (NADPH for GR), PATH-000003 (PPP NADPH), D033 (GSH prodrugs —
   N-acetylcysteine, inhaled GSH).

### PATH-000036 — Creatine and phosphocreatine metabolism
1. PATH_ID: PATH-000036
2. NAME: Creatine biosynthesis and phosphocreatine energy shuttle
3. OVERVIEW: Creatine is synthesized from arginine + glycine (AGAT) →
   guanidinoacetate, then SAM-dependent methylation (GAMT) → creatine.
   Phosphorylated to phosphocreatine (PCr) by creatine kinase — the
   rapid ATP buffer in muscle/brain (~5× ATP equivalents transiently).
   PCr + ADP ⇌ Cr + ATP via CK (mitochondrial CK-MB/CKMT1 + cytosolic
   CK-M/CK-BB isoforms). Dietary creatine (meat/fish) reduces synthesis
   need; creatine supplements standard in sports (D077).
4. KEY_ENZYMES: L-arginine:glycine amidinotransferase AGAT (rate-
   limiting synthesis, feedback-inhibited by creatine/orotidine);
   guanidinoacetate N-methyltransferase GAMT (SAM-dependent);
   creatine kinase CK (EC 2.7.3.2 — reversible, MM kinetics);
   creatine transporter SLC6A8 (PlT — creatine uptake, X-linked
   deficiency → intellectual disability, creatine is brain-impermeant);
   creatine degradation → creatinine (spontaneous, diagnostic waste
   product — D035).
5. NET_STOICHOIOMETRY:
   Arginine + Glycine → Guanidinoacetate + Ornithine (AGAT);
   Guanidinoacetate + SAM → Creatine + SAH (GAMT);
   Creatine + ATP ⇌ Phosphocreatine + ADP (CK — near-equilibrium,
   ΔG°′ ≈ +12 kJ/mol favors PCr at physiological ratios);
   Creatine + H2O → Creatinine + NH3 (spontaneous cyclization —
   creatinine excretion rate ∝ muscle mass, clinical GFR marker).
6. REGULATION: AGAT inhibited by creatine product (feedback);
   GAMT requires SAM (links to PATH-000033 methylation economy);
   CK-MM isoform in intermembrane space channels ATP out of
   mitochondria (metabolon with ANT — energy shuttle);
   creatine supplementation raises PCr ~20% (performance effect —
   evidence well-established, dose-response in D077/D083 context).
7. COMPARTMENTALIZATION: Synthesis in kidney (AGAT) + liver/pancreas
   (GAMT) → creatine secreted to blood; uptake into muscle/brain via
   SLC6A8; CK-MM in mitochondrial IMS, CK-M/CK-BB cytosolic;
   phosphocreatine shuttle delivers energy to cytosolic ATPases.
8. CROSS_REFERENCES: D031, D081 (kinase mechanisms), D082, D035
   (creatinine clinical biomarker, CK-MB cardiac marker),
   PATH-000033 (SAM for GAMT), PATH-000048 (arginine substrate
   competition), D077 (creatine nutrition), D083 (CK structure —
   first enzyme crystal structure Milner-White/Elion history, D091).

### PATH-000037 — Carnitine shuttle detail
1. PATH_ID: PATH-000037
2. NAME: Carnitine shuttle — CPT1/CACT/CPT2 acyl-CoA import to mitochondria
3. OVERVIEW: Detail layer beneath PATH-000014. Long-chain acyl-CoAs
   cannot cross the inner mitochondrial membrane; they are transesterified
   to acylcarnitines by carnitine palmitoyltransferase 1 (CPT1, outer
   membrane, rate-limiting) → translocated by carnitine-acylcarnitine
   translocase (CACT) → regenerated to acyl-CoA by CPT2 (matrix side).
   Malonyl-CoA (FA synthesis intermediate, PATH-000013) inhibits CPT1 —
   the molecular switch between synthesis and oxidation. Carnitine
   biosynthesized from lysine (TML → γ-BB → carnitine) in liver/kidney;
   acquired from diet (meat).
4. KEY_ENZYMES: CPT1 (three isoforms CPT1A liver, CPT1B muscle, CPT1C
   brain — malonyl-CoA-sensitive); carnitine-acylcarnitine translocase
   CACT (SLC25A20 — antiporter); CPT2 (matrix, malonyl-CoA-insensitive);
   carnitine palmitoyltransferase system; γ-butyrobetaine hydroxylase
   BBOX (final carnitine biosynthesis step, Fe2+/α-KG dioxygenase —
   D014 link); carnitine transporter OCTN2/SLC22A5 (renal reabsorption).
5. NET_STOICHIOMETRY:
   Acyl-CoA + Carnitine ⇌ Acylcarnitine + CoA (CPT1, outer membrane);
   Acylcarnitine(in) + Carnitine(out) ⇌ Acylcarnitine(out) +
   Carnitine(in) (CACT antiport);
   Acylcarnitine + CoA → Acyl-CoA + Carnitine (CPT2, matrix).
   Net: acyl-CoA cytosol → acyl-CoA matrix with CoA/carnitine
   exchange; each cycle costs nothing energetically (transesterification,
   not transport).
6. REGULATION: CPT1 inhibited by malonyl-CoA (fed state, FA synthesis
   active) — reciprocal switch with ACC; activated by fasting/glucagon
   via reduced malonyl-CoA + PPARα induction of CPT1; CPT1A deficiency
   → hypoketotic hypoglycemia (cannot oxidize LCFAs during fasting);
   CPT2 deficiency → myoglobinuria/rhabdomyolysis on fasting/exercise;
   primary carnitine deficiency (OCTN2) → cardiomyopathy — all D085.
7. COMPARTMENTALIZATION: CPT1 outer mitochondrial membrane (cytosolic
   face); CACT inner membrane antiporter; CPT2 matrix; acylcarnitines
   measurable in blood as diagnostic markers (e.g., VLCAD deficiency
   profile — D035); peroxisomes handle VLCFA separately (PATH-000014).
8. CROSS_REFERENCES: D031, D081, D082, D014 (BBOX Fe/α-KG chemistry),
   D085 (CPT/carnitine deficiency disorders), D035 (acylcarnitine
   profiling newborn screening), PATH-000013 (malonyl-CoA reciprocal),
   PATH-000014 (β-oxidation entry), PATH-000016 (ketogenesis from
   acetyl-CoA in liver), D033 (etomoxir CPT1 inhibitor — research drug).

### PATH-000038 — Fatty acid elongation and polyunsaturated FA synthesis
1. PATH_ID: PATH-000038
2. NAME: Fatty acid elongation — microsomal ELOVL + desaturase cascade to PUFAs
3. OVERVIEW: De novo FAS makes C16 palmitate (PATH-000013); longer
   chains come from elongation systems adding 2 carbons per cycle:
   (a) microsomal elongases (ELOVL1–7 — condensing enzymes using
   malonyl-CoA + NADPH, ER membrane); (b) mitochondrial elongation
   (ELO2-like, uses acetyl-CoA); (c) very-long-chain FA elongation in
   peroxisomes/ER for VLCFA (C22–C24, myelin/ceramide). Interleaved
   desaturations produce PUFAs: essential FAs linoleate (18:2n-6) and
   α-linolenate (18:3n-3) → arachidonate (20:4n-6), EPA/DHA (n-3).
   FADS1/2/3 encode the rate-limiting Δ6/Δ5/Δ4 desaturases.
4. KEY_ENZYMES: ELOVL family (ELOVL6 → C18; ELOVL5 → C20–C22;
   ELOVL2 → DHA precursor C24; ELOVL1/3/4/7 substrate-specific);
   fatty acid desaturases FADS1 (Δ5), FADS2 (Δ6), FADS3 (Δ4 —
   bifunctional front-end); elongation cycle enzymes (3-ketoacyl-CoA
   reductase, hydroxyacyl-CoA dehydratase, enoyl-CoA reductase —
   microsomal, NADPH-linked); SCD1/2 (Δ9 desaturase — PATH-000039).
5. NET_STOICHOIOMETRY (per elongation cycle, microsomal):
   Acyl-CoA(Cn) + Malonyl-CoA + 2 NADPH + 2 H+ → Acyl-CoA(Cn+2) +
   CO2 + 2 NADP+ + ... (condensation → 3-ketoacyl → enoyl → acyl;
   net NADPH-linked reduction like FAS but membrane-bound and
   iterative on existing chains; full cycle balance in D082).
   Desaturation: Acyl-CoA + O2 + NAD(P)H + H+ → Monoenoic + 2 H2O +
   NAD(P)+ (front-end desaturase mechanism — diiron center).
6. REGULATION: ELOVL expression tissue-specific (ELOVL2 in brain/testis
   for DHA; ELOVL6 in liver for C18); FADS2 rate-limiting and
   feedback-regulated by dietary PUFA (high LA/ALA suppress
   desaturase/elongase — nutritional regulation, D077); SREBP-1c and
   PPARα control lipogenic elongases; FADS polymorphisms affect PUFA
   levels — nutrigenomics link (D085/D035).
7. COMPARTMENTALIZATION: Elongases/desaturases on ER membrane (cytosolic
   active sites); peroxisomes for very-long-chain oxidation before
   re-elongation (VLCAD cycle); mitochondria for some elongation;
   products esterified into phospholipids by lysophospholipid
   acyltransferases (PATH-000041).
8. CROSS_REFERENCES: D031, D081 (membrane-bound desaturase mechanism),
   D082, D014 (diiron desaturase cofactor), D077 (essential FA nutrition,
   omega-3/6 balance), D085 (FADS polymorphisms, metabolic disease),
   PATH-000013 (de novo C16), PATH-000014 (β-oxidation reciprocal),
   PATH-000039 (desaturation detail), PATH-000042 (arachidonate →
   eicosanoids).

### PATH-000039 — Fatty acid desaturation detail — SCD and FADS systems
1. PATH_ID: PATH-000039
2. NAME: Fatty acid desaturation — Δ9 (SCD), Δ6/Δ5/Δ4 (FADS) mechanisms
3. OVERVIEW: Detail layer for PATH-000038 desaturation chemistry.
   Stearoyl-CoA desaturase SCD1/2 introduces the first double bond (Δ9)
   in saturated FA-CoAs → oleate/palmitoleate (membrane fluidity,
   lipid droplet monounsaturated FA). Front-end FADS2/1/3 introduce
   methylene-interrupted double bonds at Δ6/Δ5/Δ4 converting essential
   FAs to long-chain PUFAs (DGLA, ARA, EPA, DHA precursors). All are
   O2-dependent, NAD(P)H-linked membrane enzymes with diiron active
   centers (carboxylate-histidine iron ligation).
4. KEY_ENZYMES: SCD1/SCD5 (ER membrane, Δ9; SCD1 ubiquitous lipogenic,
   SCD5 brain/pregnancy); FADS2 (Δ6-desaturase — rate-limiting PUFA
   enzyme); FADS1 (Δ5-desaturase); FADS3 (Δ4-desaturase); electron
   donors NADH/NADPH via cytochrome b5 reductase → cytochrome b5;
   regulatory: SREBP-1c induces SCD1, LXR/PPAR control FADS.
5. NET_STOICHOIOMETRY:
   Stearoyl-CoA + O2 + NADH + H+ + 2 H+ → Oleoyl-CoA + 2 H2O + NAD+
   (via b5 system — 2e− oxidation + O2 insertion; balanced per
   desaturase mechanism: substrate-H2 + O2 → product + 2 H2O);
   Linoleoyl-CoA + O2 + NADH + H+ → γ-Linolenoyl-CoA + 2 H2O + NAD+
   (FADS2 Δ6 — same pattern for FADS1/3).
6. REGULATION: SCD1 inhibited by polyunsaturated FA feedback and AMPK;
   induced by insulin/SREBP-1c (lipogenesis) — SCD1 is a therapeutic
   target for metabolic disease (SCD inhibitors in trials — D033);
   FADS2 induced by PUFA deficiency, suppressed by dietary PUFA
   (end-product feedback); desaturase indices (product/substrate ratios)
   used as metabolic biomarkers (D035).
7. COMPARTMENTALIZATION: ER membrane (cytosolic active sites,
   lumenal/ER lumen orientation varies by isoform); cytochrome b5 and
   its reductase supply electrons; products go to glycerolipid
   synthesis (PATH-000041) or β-oxidation; SCD5 in brain maintains
   membrane PUFA composition.
8. CROSS_REFERENCES: D031, D081 (diiron monooxygenase-like mechanism —
   compare D014 P450), D082, D014 (Fe bioinorganic), PATH-000038
   (elongation partner), PATH-000042 (ARA → eicosanoids), D033 (SCD1
   inhibitors, FADS-linked disease), D035 (desaturase indices),
   D077 (PUFA nutrition).

### PATH-000040 — Sphingolipid metabolism
1. PATH_ID: PATH-000040
2. NAME: Sphingolipid synthesis and degradation — ceramide, sphingomyelin, glycosphingolipids
3. OVERVIEW: Sphingolipids built on a sphingoid base (sphingosine/dihydro-
   sphingosine/sphinganine) from serine + palmitoyl-CoA (serine palmitoyl-
   transferase — PLP, rate-limiting, produces 3-ketosphinganine). N-acylation
   → ceramide → sphingomyelin (SM synthase, uses phosphatidylcholine),
   glycosphingolipids (glucosyl/galactosyl ceramide → complex gangliosides),
   or ceramide-1-phosphate/S1P signaling. Degradation via lysosomal
   hydrolases (acid sphingomyelinase, glucocerebrosidase — Gaucher
   disease link, D085) and salvage/sphingosine-1-P lyase.
4. KEY_ENZYMES: serine palmitoyltransferase SPT (PLP, rate-limiting);
   3-ketosphinganine reductase; ceramide synthases CerS1–6 (fatty-acyl-
   CoA-dependent N-acylation, isoform determines acyl chain length —
   CerS2 very-long-chain); sphingomyelin synthase SMS (SM from ceramide
   + PC); UDP-glucose ceramide glucosyltransferase UGCG; galactosylceramide
   synthase; sphingosine kinase SK1/2 (S1P production — signaling
   lipid); sphingosine-1-phosphate lyase SPL (irreversible degradation
   → hexadecenal + phosphoethanolamine).
5. NET_STOICHOIOMETRY:
   Serine + Palmitoyl-CoA + NADPH → Sphinganine + CO2 + NADP+ + CoA
   (SPT + KR, net — palmitate C16 contributes carbons 1–16 of sphingoid
   base; serine provides C1–3);
   Ceramide + Phosphatidylcholine → Sphingomyelin + Diacylglycerol
   (SMS — headgroup transfer);
   Sphingosine + ATP → Sphingosine-1-P + ADP (SK1/2);
   S1P → Hexadecenal + Phosphoethanolamine (SPL — irreversible).
6. REGULATION: SPT feedback-inhibited by sphingomyelin; CerS isoform
   expression determines ceramide acyl chain profile (CerS2 → C22–C24
   VLCFA ceramides for myelin); SK1/2 produce S1P (extracellular
   signaling — fingolimod targets S1P receptors, D033); sphingolipid
   synthesis upregulated by stress/ceramide signaling (apoptosis —
   D085); lysosomal degradation defects → lysosomal storage diseases
   (Niemann-Pick, Gaucher, Fabry — D085/D033 enzyme replacement).
7. COMPARTMENTALIZATION: Synthesis on ER cytosolic face + Golgi;
   ceramide trafficked ER→Golgi via vesicles/cert; SM and glycosphingo-
   lipids in plasma membrane outer leaflet; lysosomes for degradation
   (acid hydrolases, saposin activators); S1P exported via SPNS2/
   MFSD2B transporters.
8. CROSS_REFERENCES: D031, D081, D082, D033 (fingolimod S1PR agonist,
   eliglustat GCS inhibitor, enzyme replacement therapies), D085
   (lysosomal storage diseases), PATH-000041 (glycerophospholipid
   parallel), PATH-000038 (VLCFA from elongation feeds CerS2),
   PATH-000048 context (serine availability), D014 (PLP enzymes).

### PATH-000041 — Glycerophospholipid metabolism — Kennedy pathway and remodeling
1. PATH_ID: PATH-000041
2. NAME: Glycerophospholipid synthesis — PC/PE/PS/PI via CDP-DAG and Kennedy routes
3. OVERVIEW: Major membrane lipids synthesized from glycerol-3-P + two
   fatty acyl-CoAs → phosphatidic acid (PA). PA → CDP-DAG (CTP-dependent)
   → PI, PS (via PS synthase headgroup exchange), or PA → DAG →
   PC/PE via Kennedy pathway (CDP-choline/CDP-ethanolamine). Cardiolipin
   (dimeric, mitochondrial) from PG + CDP-DAG. Remodeling by phospho-
   lipases + lysophospholipid acyltransferases (Lands cycle) sets
   sn-2 unsaturation → membrane fluidity.
4. KEY_ENZYMES: glycerol-3-phosphate acyltransferase GPAT (rate-
   limiting, ER + mitochondrial isoforms); 1-acylglycerol-3-P acyltransferase
   AGPAT/LPAAT; phosphatidic acid phosphatase PAP (lipin); CTP:
   phosphatidate cytidylyltransferase CDS; PI synthase; PS synthase
   (base exchange with PE/serine); choline/ethanolamine phosphotransferases
   (Kennedy); cardiolipin synthase CLS (PG + CDP-DAG → CL + CMP);
   phospholipase A2 (PLA2 — releases arachidonic acid for PATH-000042);
   lysophospholipid acyltransferases LPCAT/AGPAT (remodeling).
5. NET_STOICHOIOMETRY:
   Glycerol-3-P + 2 Acyl-CoA + CTP → CDP-DAG + 2 CoA + CMP + Pi
   (GPAT+AGPAT+CDS arm);
   CDP-DAG + Serine → PS + CMP (PSS — headgroup exchange);
   DAG + CDP-Choline → PC + CMP (Kennedy — CTP → CMP cost);
   CDP-DAG + Phosphatidylglycerol-P → Cardiolipin + CMP (CLS);
   Net per PC: G3P + 2 acyl-CoA + CTP + choline → PC + 2 CoA + CMP +
   (headgroup exchanges balanced — see D082 for full accounting).
6. REGULATION: GPAT1 (ER) vs GPAT2 (mitochondrial) isoforms partition
   glycerolipid synthesis; Kennedy enzymes induced by choline/
   ethanolamine availability; PLA2 activation → eicosanoid flux
   (PATH-000042); Lands cycle maintains sn-2 PUFA enrichment;
   phospholipid synthesis feeds membrane biogenesis in proliferation
   (D032 cancer link) and VLDL assembly (PATH-000043 context —
   lipoprotein metabolism is a sibling record).
7. COMPARTMENTALIZATION: Synthesis on ER membrane (cytosolic active
   sites) and mitochondrial inner membrane (cardiolipin); DAG/PA
   transport between ER/Golgi via vesicles + lipid transfer proteins;
   PC/PE asymmetric distribution across membrane leaflets (flippases);
   cardiolipin exclusively mitochondrial IMM.
8. CROSS_REFERENCES: D031, D081 (acyltransferase mechanisms), D082,
   D014 (cardiolipin Fe-binding context for ETC), PATH-000013 (acyl-CoA
   supply), PATH-000038/000039 (PUFA incorporation), PATH-000040
   (sphingolipid parallel), PATH-000042 (PLA2 → eicosanoids),
   PATH-000043 (LPC/lysophospholipid signaling), D033 (LPCAT3 inhibitor
   research, AADACL inhibitors).

### PATH-000042 — Eicosanoid/prostaglandin synthesis — COX and synthase branch
1. PATH_ID: PATH-000042
2. NAME: Eicosanoids — phospholipase A2 → COX → prostaglandins/thromboxanes/prostacyclin
3. OVERVIEW: Arachidonic acid (20:4n-6, from membrane phospholipids via
   PLA2 — PATH-000041) is oxidized by cyclooxygenases (PTGS1 constitutive,
   PTGS2 inducible) to PGG2 → PGH2, then by specific synthases to
   prostaglandins (PGE2, PGD2, PGF2α), thromboxane A2 (TXA2 — platelet),
   or prostacyclin PGI2 (endothelium). Potent local hormones —
   inflammation, fever, pain, platelet aggregation, vascular tone.
   Rate-limiting at PLA2 and COX-2.
4. KEY_ENZYMES: cytosolic PLA2 cPLA2α (rate-limiting release, Ca2+-
   dependent); cyclooxygenase PTGS1/2 (bis-dioxygenase + peroxidase,
   heme, aspirin-acetylated Ser530); prostaglandin E synthase mPGES-1
   (microsomal, glutathione-dependent); thromboxane synthase TXS
   (thromboxane A synthase — heme); prostacyclin synthase PGIS
   (cytochrome P450-like, endothelial); PGD synthase (hematopoietic/
   lipocalin types); 15-PGDH (degradation — catabolic control).
5. NET_STOICHOIOMETRY:
   Phospholipid + H2O → Arachidonate + Lysophospholipid (PLA2);
   Arachidonate + 2 O2 + 2 e−(via P450 reductase, NADPH) → PGG2 (COX);
   PGG2 + NAD(P)H → PGH2 + NAD(P)+ (peroxidase);
   PGH2 + H2O → PGE2 + H2O (mPGES-1 — glutathione-assisted);
   PGH2 → TXA2 + H2O (TXS); PGH2 → PGI2 + H2O (PGIS).
   Per PGH2 consumed: 2 O2 fixed, NADPH-derived electrons consumed.
6. REGULATION: COX-2 induced by inflammation (NF-κB/AP-1 — cytokines,
   LPS), repressed by glucocorticoids (via annexin-1/lipocortin);
   COX-1 constitutive (GI cytoprotection, platelet TXA2);
   aspirin irreversibly acetylates COX Ser530 (antiplatelet);
   NSAIDs competitively inhibit COX; COX-2 selective inhibitors
   (celecoxib — cardiovascular risk, D033/D085); 15-PGDH catabolizes
   PGE2/PGF2α (short half-life ~minutes — local action).
7. COMPARTMENTALIZATION: cPLA2 cytosolic → arachidonate release;
   COX-1/2 ER/nuclear envelope (coupled to PG synthases — metabolon);
   TXS platelet (TXA2 local platelet activation); PGIS endothelium
   (PGI2 — vasodilation/antiplatelet, counterbalances TXA2);
   products act locally (paracrine/autocrine) — short-range hormones.
8. CROSS_REFERENCES: D031, D081 (COX peroxidase/dioxygenase mechanism —
   D014 heme), D082, D033 (NSAIDs, COX-2 inhibitors, aspirin),
   D085 (inflammation/pharmacology, CV risk of coxibs), PATH-000041
   (PLA2 substrate), PATH-000038 (ARA synthesis), PATH-000043
   (leukotriene parallel pathway), D030 (COX peroxidase radical
   intermediates).

### PATH-000043 — Leukotriene synthesis — 5-lipoxygenase pathway
1. PATH_ID: PATH-000043
2. NAME: Leukotrienes — 5-LOX → LTA4 → LTC4/LTD4/LTE4, LTB4
3. OVERVIEW: Arachidonic acid (or EPA/DGLA analogs) oxidized by
   5-lipoxygenase (ALOX5 — Fe2+, requires FLAP for substrate presentation)
   → 5-HPETE → LTA4 (unstable epoxide) → two branches: LTA4 hydrolase →
   LTB4 (potent neutrophil chemoattractant); LTA4 synthase activity +
   LTC4 synthase (glutathione addition) → LTC4 → LTD4 → LTE4 (bronchial
   contraction — asthma pathophysiology). Leukotriene receptors CysLT1R/
   CysLT2R and BLT1/2 mediate effects.
4. KEY_ENZYMES: 5-lipoxygenase ALOX5 (non-heme Fe2+, FLAP-activated,
   ATP/5-HPETE feedback); FLAP (5-lipoxygenase-activating protein —
   membrane scaffold); LTA4 hydrolase (epoxide hydrolase → LTB4);
   LTC4 synthase (glutathione S-transferase-like, conjugates GSH to
   LTA4 → LTC4); γ-glutamyl transpeptidase/dipeptidase (LTC4 → LTD4 →
   LTE4); leukotriene receptors CysLT1R (montelukast target), BLT1.
5. NET_STOICHOIOMETRY:
   Arachidonate + O2 + NADPH + H+ → 5-HPETE + H2O + NADP+ (5-LOX —
   lipoxygenase mechanism, Fe2+-catalyzed H-abstraction + O2 insertion);
   5-HPETE → LTA4 (dehydration, same enzyme);
   LTA4 + H2O → LTB4 (LTA4 hydrolase);
   LTA4 + GSH → LTC4 (LTC4 synthase);
   LTC4 → LTD4 + Glu; LTD4 → LTE4 + Gly (extracellular peptidases).
6. REGULATION: ALOX5 activated by FLAP + Ca2+ + ATP; induced by
   inflammatory stimuli; leukotriene receptor antagonists (montelukast,
   zafirlukast) and 5-LOX inhibitor zileuton are asthma drugs (D033);
   aspirin-exacerbated respiratory disease involves shunting of AA
   from COX to 5-LOX (D085); LTC4 degradation by ω-oxidation/β-oxidation
   (CYP450/LOX — D082 pathway context).
7. COMPARTMENTALIZATION: ALOX5 cytosolic → translocates to nuclear
   envelope on activation (FLAP-associated); LTA4/LTC4 synthesis
   coupled; products exported for extracellular receptor signaling;
   catabolism by hepatic CYP/LOX ω-oxidation then β-oxidation.
8. CROSS_REFERENCES: D031, D081 (lipoxygenase Fe mechanism — D014),
   D082, D033 (montelukast, zileuton, aspirin-exacerbated asthma),
   D085 (asthma/allergy pharmacology), PATH-000042 (COX parallel —
   same arachidonate pool, pharmacological shunting), PATH-000038
   (PUFA substrate), PATH-000041 (PLA2 release), D014 (Fe/LOX).

### PATH-000044 — Catecholamine metabolism
1. PATH_ID: PATH-000044
2. NAME: Catecholamines — tyrosine → dopamine → norepinephrine → epinephrine
3. OVERVIEW: Tyrosine → L-DOPA (tyrosine hydroxylase — rate-limiting,
   tetrahydrobiopterin, Fe2+) → dopamine (AADC — PLP) → norepinephrine
   (dopamine β-hydroxylase DBH — Cu2+, ascorbate, inside chromaffin
   granules) → epinephrine (PNMT — SAM-dependent, adrenal medulla only).
   Degradation: MAO (mitochondrial outer membrane, FAD, oxidative
   deamination) and COMT (S-adenosylmethionine-dependent O-methylation,
   cytosolic/ER) → homovanillic acid (HVA), vanillylmandelic acid
   (VMA), metanephrines — clinical diagnostics.
4. KEY_ENZYMES: tyrosine hydroxylase TH (rate-limiting, BH4 + Fe2+,
   phosphorylated/activated by PKA); aromatic L-amino acid decarboxylase
   AADC (PLP — also serotonin/GABA precursor, PATH-000045); dopamine
   β-hydroxylase DBH (Cu-containing, ascorbate cofactor); phenylethanolamine
   N-methyltransferase PNMT (SAM — adrenal medulla/cortex); monoamine
   oxidase MAO-A/B (FAD, outer mitochondrial membrane — deaminates
   monoamines); catechol-O-methyltransferase COMT (Mg2+, SAM).
5. NET_STOICHOIOMETRY:
   Tyrosine + O2 + BH4 + H+ → L-DOPA + 2 H2O + BH2 (TH);
   L-DOPA → Dopamine + CO2 (AADC, PLP);
   Dopamine + Ascorbate + Cu+ → Norepinephrine + ... (DBH — O2,
   ascorbate electron donor);
   Norepinephrine + SAM → Epinephrine + SAH (PNMT);
   Dopamine + O2 + H2O + FAD → DOPAC + NH3 + FADH2 (MAO-A);
   DOPAC + SAM → HVA + SAH (COMT); NE → normetanephrine → MHPG/VMA
   (COMT + MAO sequence).
6. REGULATION: TH rate-limiting and feedback-inhibited by dopamine/
   norepinephrine; PKA phosphorylation activates (fight-or-flight
   signaling); DBH requires acidic granule pH for copper; PNMT
   glucocorticoid-induced (adrenal medulla — cortisol induces);
   MAO-A vs MAO-B substrate specificity (serotonin vs phenylethylamine);
   MAO inhibitors (phenelzine, selegiline) are antidepressant/Parkinson
   drugs — dietary tyramine interactions (D033/D085).
7. COMPARTMENTALIZATION: Synthesis in adrenergic neurons (dopaminergic/
   noradrenergic) and adrenal medulla chromaffin cells; vesicular
   storage (VMAT — vesicular monoamine transporter, reserpine target);
   release Ca2+-dependent exocytosis; MAO on mitochondrial outer
   membrane degrades cytosolic monoamines; COMT cytosolic/ER;
   metabolites excreted in urine (VMA/HVA clinical assays — D035).
8. CROSS_REFERENCES: D031, D081 (PLP, Cu enzymes, monoamine oxidase
   mechanism), D014 (BH4/Cu/Fe cofactors), D082, D033 (MAOIs, COMT
   inhibitors entacapone — Parkinson's), D085 (pheochromocytoma —
   metanephrine testing), PATH-000033 (SAM for PNMT/COMT), PATH-000045
   (serotonin parallels), D032 (dopamine signaling — reward/cognition).

### PATH-000045 — Serotonin (5-hydroxytryptamine) metabolism
1. PATH_ID: PATH-000045
2. NAME: Serotonin synthesis and degradation — tryptophan → 5-HT → 5-HIAA
3. OVERVIEW: Tryptophan → 5-hydroxytryptophan (TPH1 peripheral, TPH2
   neuronal — rate-limiting, tetrahydrobiopterin + Fe2+) → serotonin
   (AADC — PLP) → stored in vesicles (VMAT2), released as neurotransmitter/
   hormone. Degraded by MAO-A → 5-hydroxyindoleacetaldehyde → aldehyde
   dehydrogenase → 5-HIAA (urinary biomarker — carcinoid syndrome
   diagnosis, D035/D085). Gut enterochromaffin cells produce ~90% of
   body 5-HT (peripheral vs CNS pools distinct).
4. KEY_ENZYMES: tryptophan hydroxylase TPH1/TPH2 (rate-limiting, BH4 +
   Fe2+, activated by PKA phosphorylation); aromatic amino acid
   decarboxylase AADC (shared with catecholamines); VMAT2 (vesicular
   storage, SSRI-relevant); serotonin transporter SERT (SLC6A4 — SSRI
   target); monoamine oxidase MAO-A; aldehyde dehydrogenase ALDH2
   (5-HIAL → 5-HIAA); serotonin receptors 5-HT1–7 (GPCRs + ligand-gated
   channel 5-HT3).
5. NET_STOICHOIOMETRY:
   Tryptophan + O2 + BH4 + H+ → 5-HTP + 2 H2O + BH2 (TPH);
   5-HTP → Serotonin + CO2 (AADC);
   Serotonin + O2 + H2O + FAD → 5-HIAL + NH3 + FADH2 (MAO-A);
   5-HIAL + NAD+ + H2O → 5-HIAA + NADH + H+ (ALDH — dominant route);
   Alternative: 5-HT → melatonin (AANAT + ASMT — pineal, light/dark).
6. REGULATION: TPH rate-limiting; TPH2 brain-specific; tryptophan
   availability competes with protein synthesis and kynurenine pathway
   (PATH-000029); SERT reuptake terminates signaling — SSRIs block;
   MAO-A degrades; pineal AANAT acetylates 5-HT → N-acetylserotonin →
   melatonin (circadian — D030 light signaling); gut 5-HT regulates
   motility (IBS link — D085).
7. COMPARTMENTALIZATION: TPH1 enterochromaffin cells (gut), TPH2 raphe
   nuclei (CNS); vesicular storage VMAT2; release Ca2+-dependent;
   MAO-A mitochondrial outer membrane; melatonin synthesis in pineal
   (cytoplasmic, dark-induced AANAT); 5-HIAA excreted urine.
8. CROSS_REFERENCES: D031, D081, D082, D032 (serotonin signaling —
   psychopharmacology), D033 (SSRIs, MAOIs, triptans), D085
   (carcinoid syndrome — 5-HIAA biomarker, serotonin syndrome),
   PATH-000044 (catecholamine parallel), PATH-000033 (COMT secondary
   methylation — minor), D014 (BH4/Fe), D030 (light/circadian).

### PATH-000046 — Glutamate/glutamine and GABA metabolism
1. PATH_ID: PATH-000046
2. NAME: Glutamate–glutamine–GABA axis — nitrogen shuttling and inhibitory neurotransmission
3. OVERVIEW: Glutamate is the central N-donor (transamination partner for
   most amino acids), TCA intermediate (α-KG), and excitatory
   neurotransmitter. Glutamine synthetase (GS) amidates glutamate →
   glutamine (nitrogen transport/storage — astrocytes, liver). GABA
   (γ-aminobutyrate) synthesized from glutamate by glutamate decarboxylase
   (GAD1/2 — PLP, requires acidic pH optimum ~pH 6.5); degraded by
   GABA transaminase (GABA-T) + succinate semialdehyde dehydrogenase
   (SSADH) → succinyl-CoA (TCA). Glutaminolysis (glutamine → glutamate
   → α-KG) fuels cancer cell TCA (Warburg-adjacent — D032).
4. KEY_ENZYMES: glutamine synthetase GS (ATP-dependent, rate-limiting
   ammonium assimilation — PATH-000021 link); glutaminase (GLS1/2 —
   phosphate-activated, releases NH4+); glutamate dehydrogenase GDH
   (reversible oxidative deamination — NAD+/NADP+ isoforms); GAD1/2
   (PLP, pH-sensitive); GABA transaminase GABA-T (PLP, requires α-KG
   acceptor → glutamate); succinate semialdehyde dehydrogenase SSADH
   (NAD+ → succinyl-CoA); glutamate transporters EAAT/EAAT2 (astrocytic
   uptake), GAT (GABA reuptake).
5. NET_STOICHOIOMETRY:
   Glutamate + NH4+ + ATP → Glutamine + ADP + Pi (GS);
   Glutamine + H2O → Glutamate + NH4+ (GLS — phosphate-activated);
   Glutamate + NAD(P)+ + H2O → α-KG + NAD(P)H + NH4+ + H+ (GDH —
   near-equilibrium, direction by cofactor ratio);
   Glutamate → GABA + CO2 (GAD — PLP, irreversible decarboxylation);
   GABA + α-KG → Succinate semialdehyde + Glutamate (GABA-T);
   Succinate semialdehyde + NAD+ + CoA → Succinyl-CoA + NADH (SSADH —
   actually SSA + NAD+ → succinate + NADH, then succinyl-CoA via TCA).
6. REGULATION: GS feedback-inhibited by glutamine/glutamate; GLS
   phosphate-activated (high phosphate → glutaminolysis — cancer
   dependence, D032 GLS inhibitors in trials); GDH allosterically
   activated by ADP/leucine, inhibited by GTP; GAD requires pyridoxal
   phosphate + low pH (vesicular acidification); GABA-T inhibited by
   vigabatrin (anti-seizure drug — D033); SSADH deficiency → GABA-
   succinic semialdehydeuria (inborn error — D085).
7. COMPARTMENTALIZATION: GS cytosolic (liver/periphery) + mitochondrial
   (brain astrocytes — different isoforms); glutaminase mitochondrial
   (matrix — phosphate/carcinogen activation); GAD cytosolic → GABA
   vesicular storage; GABA-T mitochondrial; glutamate released from
   vesicles via VGLUT; astrocyte glutamate uptake via EAAT2 → GS →
   glutamine → neuron (glutamate–glutamine cycle).
8. CROSS_REFERENCES: D031, D081 (PLP decarboxylases, GDH mechanism),
   D082, D032 (glutaminolysis in cancer — GLS1 dependency, D032/D084),
   D033 (vigabatrin GABA-T inhibitor, benzodiazepines enhance GABA-A),
   D085 (SSADH deficiency, hepatic encephalopathy — ammonia/GABA),
   PATH-000005 (α-KG/succinyl-CoA TCA junction), PATH-000021 (GS/GOGAT
   nitrogen assimilation parallel), PATH-000008 (urea — NH4+ disposal
   vs glutamine transport), D014 (GAD PLP chemistry).

### PATH-000047 — Nitrogen transport and ammonia handling detail
1. PATH_ID: PATH-000047
2. NAME: Ammonia/nitrogen transport — glutamine shuttle, alanine-glucose cycle, GDH equilibrium
3. OVERVIEW: Detail layer for nitrogen logistics around the urea cycle
   (PATH-000008) and amino acid metabolism. Toxic NH4+ is transported
   safely as glutamine (amide N) or alanine (transamination product).
   Alanine-glucose cycle (Cori-like): muscle alanine → liver → pyruvate
   → glucose → muscle. Glutamine carries both N atoms (amide + amino);
   glutamate dehydrogenase links amino acid catabolism to TCA (α-KG).
   Ammonia crosses membranes as NH3 (diffusion) or NH4+ (transporters).
4. KEY_ENZYMES: glutamine synthetase GS (PATH-000021/000046); glutaminase;
   alanine aminotransferase ALT (ALT1 cytosolic, ALT2 mitochondrial —
   clinical liver enzyme marker, D035); glutamate dehydrogenase GDH
   (ENZ-000047 — oxidative deamination); glutamate-pyruvate transaminase
   (same as ALT); aspartate aminotransferase AST (AST1/2 — transamination
   partner for urea cycle, clinical marker); ornithine transaminase;
   glutamine transporters (SLC1A5 ASCT2, SNAT family); alanine transporter
   (SLC38A2 SNAT2).
5. NET_STOICHOIOMETRY:
   Pyruvate + Glutamate ⇌ Alanine + α-KG (ALT — transamination);
   Oxaloacetate + Glutamate ⇌ Aspartate + α-KG (AST — feeds urea cycle);
   Glutamate + NAD(P)+ + H2O ⇌ α-KG + NAD(P)H + NH4+ + H+ (GDH);
   Glutamine + H2O → Glutamate + NH4+ (GLS); Glutamate + NH4+ + ATP →
   Glutamine (GS) — net glutamine synthesis cost ATP.
   Alanine-glucose cycle (per cycle): Muscle: glucose → 2 lactate →
   alanine (ALT); Liver: alanine → pyruvate → glucose (gluconeogenesis,
   ATP cost ~6 per glucose) → exported.
6. REGULATION: ALT/AST clinical serum markers of hepatocyte damage
   (D035); GDH activated by leucine (allosteric), inhibited by GTP;
   ammonium transport via Rh glycoproteins (RhBG/RhCG — ammonia
   channel/transporter, kidney acid excretion); glutamine transport
   upregulated in cancer (ASCT2/SLC1A5 — glutamine addiction, D032);
   AST also mitochondrial (AST2) — more liver-specific.
7. COMPARTMENTALIZATION: Cytosolic transaminases; mitochondrial GDH/
   AST2; glutamine synthesized in periphery → blood → liver/kidney
   hydrolysis (interorgan nitrogen shuttle); kidney uses glutamine →
   NH4+ for acid excretion (renal ammoniagenesis — D035/D080 link);
   blood NH3 kept ~30–60 µM — toxic above.
8. CROSS_REFERENCES: D031, D081 (transaminase PLP mechanism), D082,
   D035 (ALT/AST biomarkers, ammonia clinical chemistry), D032
   (glutamine addiction in cancer), PATH-000008 (urea cycle input),
   PATH-000046 (GS/GLS/GDH detail), PATH-000021 (GS/GOGAT),
   PATH-000002 (gluconeogenesis endpoint), PATH-000016 (ketone bodies
   as alternative N-free fuel).

### PATH-000048 — Nitric oxide synthesis and the citrulline–NO cycle
1. PATH_ID: PATH-000048
2. NAME: Nitric oxide (NO) synthesis — arginine → citrulline + NO, NOS isoforms
3. OVERVIEW: Nitric oxide synthase (NOS) oxidizes L-arginine →
   L-citrulline + NO + NADPH. Three isoforms: NOS1 (neuronal/nNOS),
   NOS2 (inducible/iNOS — immune, high-output), NOS3 (endothelial/eNOS
   — tonic vasodilation). NO is a gaseous signaling molecule (D-brief:
   D014/D030 cross-ref for radical chemistry). Citrulline is recycled
   to arginine via ASS + ASL (same enzymes as urea cycle — PATH-000008)
   in extrahepatic tissues (the "citrulline-NO cycle"). NO activates
   soluble guanylate cyclase (sGC) → cGMP.
4. KEY_ENZYMES: NOS1/2/3 (EC 1.14.13.39 — heme + calmodulin +
   tetrahydrobiopterin + FAD/FMN reductase domain); argininosuccinate
   synthetase ASS1/2 (citrulline + aspartate → argininosuccinate —
   also urea cycle enzyme); argininosuccinate lyase ASL (→ arginine +
   fumarate); dimethylarginine dimethylaminohydrolase DDAH (degrades
   endogenous NOS inhibitor ADMA); soluble guanylate cyclase sGC
   (heme-NO receptor → cGMP).
5. NET_STOICHOIOMETRY:
   Arginine + O2 + 1.5 NADPH + 2 H+ → Citrulline + NO + H2O +
   1.5 NADP+ (NOS — BH4 cofactor regenerated via coupled electron
   transfer; exact NADPH stoichiometry ~1.5 per NO — mechanism detail
   in D081/D082);
   Citrulline + Aspartate + ATP → Argininosuccinate + AMP + PPi (ASS);
   Argininosuccinate → Arginine + Fumarate (ASL) — net citrulline →
   arginine costs 1 ATP-equivalent + aspartate N.
6. REGULATION: eNOS activated by Ca2+-calmodulin + phosphorylation
   (Akt/eNOS — shear stress → vasodilation); iNOS transcriptionally
   induced by IFN-γ/LPS (immune defense — produces µM NO for
   antimicrobial/cytotoxicity); nNOS Ca2+-dependent neuronal signaling;
   ADMA endogenous inhibitor (DDAH regulates); NO scavenged by
   hemoglobin/myoglobin (O2 binding); nitroglycerin → NO donor drug
   (D033 angina therapy); PDE5 inhibitors potentiate cGMP (sildenafil —
   D033).
7. COMPARTMENTALIZATION: NOS1/3 cytosolic (nNOS postsynaptic densities,
   eNOS caveolae/plasma membrane); iNOS cytosolic induced in macrophages;
   BH4 from sepiapterin pathway; arginine from diet/protein turnover
   or citrulline recycling; NO diffuses freely across membranes
   (gasotransmitter); fumarate → malate → OAA enters TCA (PATH-000005).
8. CROSS_REFERENCES: D031, D081 (NOS heme/THB mechanism — D014),
   D082, D033 (nitroglycerin, PDE5 inhibitors, NOS inhibitors in
   research), D085 (NO in sepsis/inflammation, nitrite/nitrate
   therapeutics), PATH-000008 (urea cycle — ASS/ASL shared, arginine
   source), PATH-000047 (arginine/ammonia logistics), D030 (NO radical
   photochemistry/ESR detection).

### PATH-000049 — Polyamine metabolism — putrescine/spermidine/spermine
1. PATH_ID: PATH-000049
2. NAME: Polyamine biosynthesis and catabolism — ODC → SAM decarboxylase → spermidine/spermine
3. OVERVIEW: Polyamines (putrescine, spermidine, spermine) are ubiquitous
   cationic metabolites essential for cell growth/proliferation, DNA
   stabilization, translation, ion channel modulation. Synthesized from
   ornithine (ODC → putrescine) + decarboxylated SAM (dcSAM — aminopropyl
   donor) → spermidine → spermine. Catabolized by acetylpolyamine oxidase
   (APAO/SSAT pathway) → putrescine → GABA/TCA. Depletion → growth arrest;
   polyamine analogs (DFMO) are anticancer/antiparasitic drugs (D033).
4. KEY_ENZYMES: ornithine decarboxylase ODC (rate-limiting, PLP,
   antizyme feedback inhibitor); SAM decarboxylase AMD1 (pyruvoyl-enzymes
   — autocatalytic pyruvate cofactor, induced by polyamines); spermidine
   synthase SPRMS (aminopropyltransferase — dcSAM + putrescine →
   spermidine); spermine synthase SMS (dcSAM + spermidine → spermine);
   spermidine/spermine N1-acetyltransferase SSAT (catabolic,
   rate-limiting degradation); acetylpolyamine oxidase APAO (FAD —
   oxidizes N-acetylated polyamines → putrescine + 3-acetamidopropanal).
5. NET_STOICHOIOMETRY:
   Ornithine → Putrescine + CO2 (ODC — PLP decarboxylation);
   SAM → decarboxylated SAM + CO2 (AMD1 — loses methyl carbon);
   Putrescine + dcSAM → Spermidine + MTA (SPRMS);
   Spermidine + dcSAM → Spermine + MTA (SMS);
   N1-Acetylspermidine + O2 + FAD → Putrescine + 3-Acetamidopropanal +
   NH3 + FADH2 (APAO — oxidative deamination);
   Net polyamine synthesis costs: ODC (no ATP), AMD1 (SAM → dcSAM),
   aminopropyltransferases (dcSAM consumed → MTA recycled to methionine
   via PATH-000033 salvage).
6. REGULATION: ODC most strongly regulated enzyme known — antizyme
   feedback (polyamines induce antizyme synthesis → ODC degradation);
   AMD1 transcriptionally induced by polyamines (feedforward);
   SSAT induced by polyamines/N-acetyltransferase balance;
   DFMO irreversibly inhibits ODC (enzyme-activated suicide inhibitor —
   mechanism-based inactivation, D084); polyamine transport via
   ATP13A2/ATP13A3 (PM transporters); polyamine levels peak in S-phase
   (growth marker — D035).
7. COMPARTMENTALIZATION: Synthesis cytosolic; ODC rapidly degraded by
   antizyme-proteasome pathway (regulation via protein turnover);
   polyamines bind DNA/RNA (electrostatic), modulate NMDA receptors,
   Kir channels; catabolism peroxisomal (APAO — produces H2O2);
   polyamine export/import at plasma membrane (SSAT/ODC cytosolic).
8. CROSS_REFERENCES: D031, D081 (PLP decarboxylases, pyruvoyl-enzyme
   mechanism — D014), D082, D033 (DFMO — trypanosomiasis/cancer),
   D084 (mechanism-based inactivators), D085 (polyamine metabolism in
   disease, SSAT in liver fibrosis), PATH-000033 (SAM source — methyl
   vs aminopropyl competition), PATH-000048 (ornithine competition
   with urea cycle), PATH-000050 (MTA salvage), D032 (polyamine
   metabolism in cancer).

### PATH-000050 — Nucleotide degradation and turnover detail
1. PATH_ID: PATH-000050
2. NAME: Nucleotide degradation — 5′-nucleotidases, nucleosides, nucleobase catabolism
3. OVERVIEW: Nucleotides dephosphorylated by 5′-nucleotidases (cN-II/
   cN-III cytosolic, NT5C membrane-bound, MTAP/5′-NT soluble) → nucleosides
   → nucleobases via nucleoside phosphorylases (PNP, UP). Nucleobases
   catabolized: purines → hypoxanthine → xanthine → uric acid
   (PATH-000011); pyrimidines → β-alanine/β-aminoisobutyrate (uracil/
   thymine) or CO2 + NH3 (cytosine). Nucleosides also salvaged (PATH-
   000027/000028) — degradation vs salvage direction set by PNP equilibrium.
   Nucleotide salvage pathway enzymes interconnect (UMP → UDP → UTP).
4. KEY_ENZYMES: 5′-nucleotidase cN-II (cytosolic, bisphosphate-activated);
   membrane-bound 5′-NT (ecto-enzyme — adenosine production, immune
   suppression — CD39/CD73 axis, D083 immunology); MTAP (methylthio-
   adenosine phosphorylase — polyamine salvage, cancer-deleted gene);
   purine nucleoside phosphorylase PNP (reversible — ENZ-000039);
   uridine phosphorylase UP (pyrimidine); cytidine deaminase CDA;
   xanthine oxidase (PATH-000011); urate transporters URAT1/GLUT9
   (renal urate handling — gout, D035).
5. NET_STOICHOIOMETRY:
   NMP + H2O → Nucleoside + Pi (5′-nucleotidase);
   NDP/NTP → NMP (nucleoside diphosphatase + NDPK reverse);
   Nucleoside + Pi ⇌ Nucleobase + Ribose-1-P (PNP/UP — reversible);
   Uracil + PRPP → UMP + PPi (uracil phosphoribosyltransferase — salvage
   enzyme distinct from PNP direction); Thymine → β-aminoisobutyrate
   (thymine oxidase/dioxygenase — mitochondrial, yields propionyl-CoA
   class products); Cytosine → Uracil + NH3 (CDA spontaneous/hydrolysis).
6. REGULATION: 5′-nucleotidases activated by ADP/ATP (metabolic state);
   membrane 5′-NT generates adenosine → immunosuppression (tumor
   immune evasion — D083); MTAP deletion in cancers → dependence on
   PRMT5 (synthetic lethality — D032/D084); PNP deficiency → immunodeficiency
   (SCID — D085); xanthine oxidase → uric acid → gout (allopurinol
   target — PATH-000011, D033); pyrimidine catabolism produces β-alanine/
   β-AIB (excreted — D035 biomarkers).
7. COMPARTMENTALIZATION: Cytosolic nucleotidases; membrane-bound 5′-NT
   ectoenzymes (GPI-anchored CD73; transmembrane NT5C); PNP/UP cytosolic;
   xanthine oxidase ER-associated producing H2O2 (PATH-000011);
   mitochondrial thymine dioxygenase; urate renal transporters URAT1
   (reabsorption) / ABCG2 (secretion) — gout pharmacology targets.
8. CROSS_REFERENCES: D031, D081, D082, D033 (allopurinol, URAT1
   inhibitors — lesinurad/benzbromarone), D084 (MTAP/PRMT5 synthetic
   lethality), D085 (PNP/ADA immunodeficiencies, gout), D083
   (CD73 immunometabolism), PATH-000011 (purine catabolism endpoint),
   PATH-000010/000027/000028 (salvage parallel), PATH-000050 sibling
   records; PATH-000051 (interconversion).

### PATH-000051 — Purine/pyrimidine interconversion — branch-point control of nucleotide pools
1. PATH_ID: PATH-000051
2. NAME: Nucleotide interconversion — AMP deaminase, IMP/GMP branches, CTP/UTP balancing
3. OVERVIEW: Detail layer coordinating purine and pyrimidine nucleotide
   pools. Purine branch: IMP → AMP (adenylosuccinate synthetase + lyase)
   or GMP (IMPDH + GMP synthetase) — committed branches; AMP deaminase
   (AMPD) converts AMP → IMP (catabolic or salvage shortcut, NH3
   released); IMP dehydrogenase IMPDH produces XMP → GMP (rate-limiting
   for GTP). Pyrimidine: CTP synthetase converts UTP → CTP (glutamine
   amidotransferase, ATP-driven); nucleoside diphosphate kinase (NDPK)
   equilibrates NDPs → NTPs. Balance of ATP/GTP/UTP/CTP set by
   interconversion flux and salvage.
4. KEY_ENZYMES: adenylosuccinate synthetase (AMP branch — committed,
   inhibited by AMP); GMP synthetase (GMP branch — glutamine
   amidotransferase); IMP dehydrogenase IMPDH (rate-limiting GMP
   supply, inhibited by GMP/mycophenolic acid — immunosuppressant,
   D033); AMP deaminase AMPD (AMP → IMP + NH3 — muscle energy buffer,
   ammonia source); CTP synthetase CTPS (UTP → CTP, rate-limiting
   pyrimidine step); nucleoside diphosphate kinase NDPK (NDP + NTP
   ⇌ NDP + NTP — near-equilibrium, EC 2.7.4.6); UMP kinase/CTP kinase
   (nucleotide monophosphate kinases).
5. NET_STOICHOIOMETRY:
   IMP + Aspartate + GTP → Adenylosuccinate + GDP + Pi (adenylosuccinate
   synthetase);
   Adenylosuccinate → AMP + Fumarate (adenylosuccinate lyase);
   IMP + NAD+ + H2O → XMP + NADH + H+ (IMPDH);
   XMP + Glutamine + ATP → GMP + Glutamate + AMP + PPi (GMP synthetase);
   AMP + H2O → IMP + NH3 (AMPD);
   UTP + Glutamine + ATP + H2O → CTP + Glutamate + ADP + Pi (CTPS);
   NDP + NTP ⇌ NDP + NTP (NDPK — phosphate relay, near-equilibrium).
6. REGULATION: IMPDH inhibited by GMP (feedback) and mycophenolate
   mofetil/mycophenolic acid (immunosuppressant — depletes GTP in T
   cells, D033); AMPD induced in muscle (purine nucleotide cycle —
   ammonia/fumarate production, energy cost); CTPS inhibited by CTP/
   dCTP (feedback); NDPK maintains NTP pool balance (substrate-level
   control); branch-point enzymes determine ATP/GTP ratio — critical
   for translation (tRNA charging — D032).
7. COMPARTMENTALIZATION: Cytosolic nucleotide metabolism; mitochondrial
   NDPK isoform (NME4) channels GTP/ATP across IMM for nucleoside diphosphate
   kinase-like channel; NDPK also extracellular (nucleoside diphosphate
   kinase as cytokine — plasma NME1, angiogenesis role); AMPD muscle-
   specific isoforms (AMPD1 deficiency → exercise myopathy — D085).
8. CROSS_REFERENCES: D031, D081, D082, D033 (mycophenolate — IMPDH
   inhibitor; ribavirin — IMPDH/viral polymerase), D085 (AMPD1
   deficiency), D032 (nucleotide pool balance → translation/proliferation),
   PATH-000009/000010/000011 (purine synthesis/salvage/catabolism),
   PATH-000012 (pyrimidine parallel), PATH-000027/000028 (salvage
   kinases), PATH-000050 (degradation), D083 (NDPK as secreted factor).

### PATH-000052 — Cellular energy charge and cofactor redox equilibria
1. PATH_ID: PATH-000052
2. NAME: Cellular energy charge, adenylate/creatine kinase equilibria,
   and NAD+/NADH, NADP+/NADPH, acetyl-CoA/CoA, SAM/SAH ratios
3. OVERVIEW: Cells buffer energy through adenylate kinase equilibrium
   (2 ADP ⇌ ATP + AMP; AK1 cytosolic, AK2 mitochondrial) and creatine
   kinase (PCr + ADP ⇌ Cr + ATP — PATH-000036). Atkinson energy charge
   EC = ([ATP] + 0.5[ADP])/([ATP]+[ADP]+[AMP]) ranges 0 (all AMP) to 1
   (all ATP); healthy cells ~0.85–0.95, stress → ~0.7. AMP is the
   signal metabolite activating AMPK (energy sensor). Redox ratios
   define metabolic state: mitochondrial NAD+/NADH ~700 (highly
   oxidizing), cytosolic NAD+/NADH ~30–60, cytosolic NADP+/NADPH
   ~100:1 reduced (far more reducing than NAD couple), acetyl-CoA/CoA
   ratio signals fed vs fasting (high acetyl-CoA → activates
   pyruvate carboxylase, inhibits PDH), SAM/SAH ratio = methylation
   index (PATH-000033 context). These ratios are linked through
   transformed thermodynamics — Nernst equation relates each redox
   couple to its ΔG′.
4. KEY_ENZYMES: adenylate kinase AK1/AK2/AK3 (EC 2.7.4.3 —
   phosphotransferase); creatine kinase CK (MM cytosolic muscle,
   MB hybrid heart, Mi-CK mitochondrial); nucleoside diphosphate
   kinase NDPK (EC 2.7.4.6 — NTP pool relay, PATH-000051); AMP-
   activated protein kinase AMPK (sensor — activated by AMP/ADP
   binding + LKB1/CaMKK2 phosphorylation); nicotinamide nucleotide
   transhydrogenase NNT (links NADH ↔ NADPH using proton motive
   force); malate-aspartate and glycerol-3-P shuttles (transfer
   reducing equivalents to mitochondria); lactate dehydrogenase LDH
   (maintains cytosolic NAD+/NADH during glycolysis); glutamate
   dehydrogenase ENZ-000028 (nitrogen/TCA link); thioredoxin
   reductase and glutathione reductase (NADPH consumers);
   sirtuins (NAD+-dependent deacetylases — link energy state to
   epigenetics).
5. NET_STOICHIOMETRY (equilibria and ratios):
   Adenylate kinase: 2 ADP3− ⇌ ATP4− + AMP2− (K_eq ≈ 1–4 at pH 7;
   [ATP][AMP]/[ADP]2 maintained constant).
   Creatine kinase: PCr2− + ADP3− ⇌ Cr− + ATP4− (K_eq ≈ 100–200 —
   strongly favors ATP + Cr at physiological pH).
   Energy charge: EC = ([ATP] + 0.5[ADP])/([ATP]+[ADP]+[AMP]) —
   dimensionless, 0–1.
   Nernst for biochemical couples:
   E = E°′ + (RT/nF)·ln([ox]/[red]) — applied to NAD+/NADH
   (E°′ ≈ −0.32 V), NADP+/NADPH (E°′ ≈ −0.32 V, more reducing pool),
   FAD/FADH2, cytochrome couples.
   NAD+ kinase: NAD+ + ATP → NADP+ + ADP (committed NADP+ synthesis).
   Transhydrogenase: NADH + NADP+ + H+(in) → NAD+ + NADPH + H+(out)
   (energy-linked direction depends on proton motive force).
6. REGULATION: Adenylate kinase equilibrates adenylates rapidly
   (kcat ~10^4 s−1) making ATP/ADP ratio robust; creatine kinase
   buffers ATP during bursts (PCr/Cr ~2:1 at rest in muscle);
   AMPK responds to rising AMP/ADP → phosphorylates acetyl-CoA
   carboxylase (↓FA synthesis), HMG-CoA reductase (↓cholesterol),
   mTORC1 (↓growth) — energy-conservation response; NAD+/NADH
   maintained by LDH (anaerobic) and ETC (aerobic) — NADH
   reoxidation essential; NADPH/NADP+ maintained by PPP +
   transhydrogenase (PATH-000030); SAM/SAH falls in folate/B12
   deficiency → hypomethylation; acetyl-CoA/CoA links glucose vs
   fat metabolism; all ratios measurable by 31P-NMR (PCr, ATP, Pi,
   pH) and mass spectrometry (adenylates, NAD+/NADH, NADP+/NADPH,
   acyl-CoAs, SAM/SAH).
7. COMPARTMENTALIZATION: Cytosolic adenylate kinase (AK1),
   mitochondrial AK2, matrix AK3 (GTP/ATP); creatine kinase
   cytosolic (MM muscle, MB heart) + mitochondrial (Mi-CK —
   couples oxidative phosphorylation to PCr shuttle);
   nucleotide pools compartment-specific (cytosolic vs
   mitochondrial NAD+/NADP+); transhydrogenase on mitochondrial
   inner membrane (proton-linked); redox shuttles (malate-
   aspartate, glycerol-3-P, carnitine PATH-000037) transfer
   reducing equivalents across membranes.
8. CROSS_REFERENCES: D031, D081, D082; PATH-000001 (glycolysis —
   ATP/NADH source), PATH-000005 (TCA — NADH/FADH2), PATH-000007
   (ETC — proton motive force → ATP), PATH-000029 (NAD+ salvage —
   NAD+ pool maintenance), PATH-000030 (NADPH balance), PATH-000033
   (SAM/SAH methylation index), PATH-000036 (creatine kinase),
   PATH-000037 (carnitine shuttle), PATH-000051 (NDPK); ENZ-000028,
   ENZ-000048, ENZ-000049; D082 (transformed Gibbs energy,
   Nernst, ΔG′).
