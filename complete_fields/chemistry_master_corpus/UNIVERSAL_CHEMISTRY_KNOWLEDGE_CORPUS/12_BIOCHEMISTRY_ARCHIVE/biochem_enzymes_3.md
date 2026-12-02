---
title: "Biochemistry Archive — Key Enzymes (Set 3)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/12_BIOCHEMISTRY_ARCHIVE/biochem_enzymes_3.md
document_type: document
last_reviewed: 2026-11-24
---
# Biochemistry Archive — Key Enzymes (Set 3)
- Archive ID: BIOCHEM-ENZYMES-3
- Authoring agent: BIO3
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: ENZ-000051 – ENZ-000075
- Companion files: `biochem_enzymes.md` (ENZ-000001–000025, F3),
  `biochem_enzymes_2.md` (ENZ-000026–000050, F5),
  `biochem_pathways.md`/`biochem_pathways_2.md` (PATH- records)
- Cross-references: D031 (biochemistry), D081 (enzymology — EC
  classification, catalytic mechanism classes), D082 (metabolic
  context), D032/D033/D035 (pharmacology/disease/drug screening),
  D014 (cofactor chemistry).
- Identifier note: `ENZ-` is a corpus extension registered in
  `../00_MASTER_CONTROL/CONVENTIONS.md`.







## ENZ RECORD SCHEMA
Each record uses: 1 ENZ_ID · 2 NAME · 3 EC_CLASS · 4 REACTION ·
5 MECHANISM_CLASS · 6 COFACTORS · 7 KINETICS_NOTES · 8 CROSS_REFERENCES.

Kinetic parameters (Km, kcat) are approximate literature ranges
(unverified) — consult BRENDA/SABIO-RK or D081 for current values.
This set deliberately covers major pharmacological/physiological
enzymes NOT in ENZ-000001–000050: kallikrein/ACE/NEP peptidases,
COMT/AChE/BChE, eicosanoid enzymes, drug-metabolizing enzymes
(CYP/UGT/GST/NQO1), redox enzymes (GPx/TrxR/PDI), proteases
(caspase-3/MMP-9/DPP-4), digestive enzymes, coagulation proteases,
and xanthine oxidase.

<!-- APPEND -->

### ENZ-000051 — Kallikrein-3 / prostate-specific antigen (PSA)
1. ENZ_ID: ENZ-000051
2. NAME: Kallikrein-3 (KLK3 — prostate-specific antigen, PSA;
   trypsin-family serine protease)
3. EC_CLASS: EC 3.4.21.77 (chymotrypsin-type — KLK3)
4. REACTION: limited proteolysis of semenogelin I/II and other
   seminal-lyse proteins; in serum, cleaves IGFBP/inhibitors —
   specificity not fully characterized (unverified)
5. MECHANISM_CLASS: trypsin-like serine protease — catalytic triad
   His57–Asp102–Ser195; KLK family members have a conserved S1-pocket
   specificity determined by residues at positions 189/216/228; KLK3
   prefers cleavage after hydrophobic/aromatic residues; zymogen
   activation via N-terminal propeptide removal.
6. COFACTORS: none (serine protease); zinc coordination stabilizes
   structure (not catalytic); inhibited by α1-antitrypsin, α2-
   macroglobulin, SERPIN family.
7. KINETICS_NOTES: Km(native substrates) not well-defined — PSA has
   very low catalytic activity vs other kallikreins; serum PSA
   reference <4 ng/mL (age-adjusted); PSA as prostate-cancer
   biomarker (D035) — overexpressed in prostate epithelium; complexed
   vs free PSA ratio improves specificity; KLK3 also cleaves fibronectin,
   insulin-like growth factor binding proteins.
8. CROSS_REFERENCES: D081 (serine protease mechanism); D031; D032
   (prostate cancer marker); D035 (clinical biomarker assay — free vs
   total PSA); PATH-000050 context (protein turnover); ENZ-000071
   (trypsin — same catalytic family); D083 (KLK gene family expanded
   in primates — evolution).

### ENZ-000052 — Angiotensin-converting enzyme (ACE)
1. ENZ_ID: ENZ-000052
2. NAME: Angiotensin-converting enzyme (ACE; ACE2 paralog; EC 3.4.15.1)
   — somatic ACE has two catalytic domains (N + C); testicular
   isoform single domain
3. EC_CLASS: EC 3.4.15.1 (peptidyl-dipeptidase A)
4. REACTION: angiotensin I (Dec–Phe) → angiotensin II (octapeptide)
   + His–Leu dipeptide released; also inactivates bradykinin;
   ACE2 converts Ang I → Ang-(1-9) and Ang II → Ang-(1-7)
5. MECHANISM_CLASS: zinc metallopeptidase — HEXXH Zn-binding motif;
   water-activated nucleophilic attack on scissile peptide bond;
   N-domain and C-domain have distinct substrate specificities and
   inhibitor affinities; transmembrane ectodomain shed as soluble ACE.
6. COFACTORS: Zn2+ (essential catalytic metal); Cl− (activates ACE —
   chloride-dependent peptidase); no organic cofactor.
7. KINETICS_NOTES: Km(angiotensin I) ≈ 10–50 µM; kcat ≈ 100–1000 s−1
   (high turnover — fast regulator); ACE inhibitors (lisinopril,
   enalapril, captopril — D033/D035) competitive Zn-chelating/
   peptide analogs → hypertension/heart-failure therapy; ACE
   polymorphism (insertion/deletion) modulates serum ACE levels;
   bradykinin inactivation links ACE to cough side-effect.
8. CROSS_REFERENCES: D081 (metallopeptidase); D031; D014 (Zn
   bioinorganic); D032/D033/D035 (ACE inhibitor pharmacology,
   hypertension); PATH-000050 (peptide turnover); ENZ-000053
   (neprilysin — vasodilator counterpart); ENZ-000073 (coagulation
   protease contrast — different substrate pool).

### ENZ-000053 — Neprilysin (NEP / neutral endopeptidase / MME)
1. ENZ_ID: ENZ-000053
2. NAME: Neprilysin (NEP — membrane metalloendopeptidase MME;
   EC 3.4.24.11)
3. EC_CLASS: EC 3.4.24.11 (neprilysin)
4. REACTION: broad-spectrum endopeptidase — cleaves enkephalins,
   substance P, atrial natriuretic peptide (ANP), endothelin,
   β-amyloid, glucagon-like peptide-1 (GLP-1) at internal peptide bonds;
   generates substance-P fragments and opioid peptides
5. MECHANISM_CLASS: zinc metallopeptidase (M13 family) — HEXXH motif;
   glutamate-activated water nucleophile; preference for hydrophobic
   residues N-terminal to cleavage site; type II membrane protein,
   shed as soluble NEP.
6. COFACTORS: Zn2+; no organic cofactor; inhibited by thiorphan and
   phosphoramidon (research inhibitors, D033).
7. KINETICS_NOTES: Km(enkephalin) ≈ 1–10 µM; kcat ≈ 50–500 s−1;
   broad substrate range — main clearance pathway for ANP/BNP
   (natriuretic peptides), GLP-1, and enkephalins; NEP inhibitors
   (sacubitril — combined with valsartan as Entresto, D033/D035)
   → reduced blood pressure + preserved peptide hormones; NEP
   also degrades amyloid-β — Alzheimer's relevance (unverified
   clinical significance, flagged).
8. CROSS_REFERENCES: D081; D031; D014; D032/D033/D035 (sacubitril/
   valsartan, NEP inhibitor pharmacology); PATH-000050; ENZ-000052
   (ACE — paired peptidases of RAAS); D083 (NEP in neurodegeneration).

### ENZ-000054 — Catechol-O-methyltransferase (COMT)
1. ENZ_ID: ENZ-000054
2. NAME: Catechol-O-methyltransferase (COMT — membrane-bound MB-COMT
   and soluble S-COMT)
3. EC_CLASS: EC 2.1.1.6 (catechol O-methyltransferase)
4. REACTION: catechol + SAM → methoxy-catechol + SAH
   (e.g., dopamine → 3-methoxytyramine; epinephrine → metanephrine;
   norepinephrine → normetanephrine)
5. MECHANISM_CLASS: SAM-dependent O-methyltransferase — Mg2+-dependent
   SN2-type methyl transfer; catechol OH deprotonated by active-site
   Lys/His → methoxide-like attack on SAM methyl carbon; product
   3,4-dihydroxy pattern required (catechol binding pocket).
6. COFACTORS: SAM (universal methyl donor — PATH-000033); Mg2+;
   catechol substrate; no metal beyond Mg2+.
7. KINETICS_NOTES: Km(dopamine) ≈ 10–100 µM (low-affinity enzyme —
   extraneuronal clearance); Km(epinephrine) ≈ 10–100 µM; kcat ≈
   10–100 s−1; COMT Val158Met polymorphism → enzyme activity variance
   → cognition/stress response (D083/D032); COMT inhibitors
   (entacapone, tolcapone — D033/D035) → L-DOPA potentiation in
   Parkinson's disease; MAO vs COMT division of catecholamine
   metabolism (PATH-000044).
8. CROSS_REFERENCES: D081; D031; PATH-000044 (catecholamine
   metabolism), PATH-000033 (SAM methyl donor), PATH-000034
   (homocysteine from SAH), PATH-000052 (methylation cofactor demand);
   D032/D033/D035 (entacapone, tolcapone, COMT pharmacogenomics);
   D083 (Val158Met polymorphism).

### ENZ-000055 — Acetylcholinesterase (AChE)
1. ENZ_ID: ENZ-000055
2. NAME: Acetylcholinesterase (AChE — acetylcholine hydrolase;
   catalytic subunits AChE-T/R/E variants)
3. EC_CLASS: EC 3.1.1.7 (acetylcholinesterase)
4. REACTION: acetylcholine + H2O → choline + acetate
   (hydrolyzes neurotransmitter at cholinergic synapses and neuromuscular
   junctions — terminates signal)
5. MECHANISM_CLASS: serine esterase — catalytic triad Ser200–His440–
   Glu327; acetyl-enzyme intermediate → rapid deacylation by water;
   peripheral anionic site binds quaternary ligands (allosteric
   inhibition); gorge ~20 Å deep — diffusion-limited catalysis
   (kcat/Km approaches 10^8 M−1s−1 — one of fastest enzymes).
6. COFACTORS: none (catalytic Ser/His/Glu); peripheral-site binding
   of ACh analogs; Ca2+ not required.
7. KINETICS_NOTES: Km(acetylcholine) ≈ 0.05–0.2 mM; kcat ≈
   10^4–10^5 s−1 (extremely fast — diffusion-limited); AChE
   inhibitors: organophosphates (irreversible covalent — nerve agents,
   pesticides; pralidoxime reactivation — D015/D033), carbamates
   (reversible — neostigmine, physostigmine, pyridostigmine),
   donepezil/rivastigmine (Alzheimer's — D033/D035); AChE also in
   RBC membrane (biomarker of organophosphate exposure — D035).
8. CROSS_REFERENCES: D081 (serine esterase); D031; D032/D033/D035
   (cholinesterase inhibitor pharmacology, organophosphate toxicology);
   PATH-000050; ENZ-000056 (BChE — plasma paralog); D083 (AChE in
   AD pathology — cholinergic hypothesis); D015 safety (OP poisoning).

### ENZ-000056 — Butyrylcholinesterase (BChE / pseudocholinesterase)
1. ENZ_ID: ENZ-000056
2. NAME: Butyrylcholinesterase (BChE — plasma cholinesterase;
   BCHE gene)
3. EC_CLASS: EC 3.1.1.8 (cholinesterase)
4. REACTION: butyrylcholine + H2O → choline + butyrate; also
   hydrolyzes acetylcholine (slower than AChE), cocaine, heroin
   (→6-monoacetylmorphine), organophosphate prodrugs, aspirin esters
5. MECHANISM_CLASS: serine esterase — same catalytic triad chemistry
   as AChE (Ser–His–Glu); tetrameric plasma enzyme; broad substrate
   specificity — scavenges xenobiotic esters (detoxification role).
6. COFACTORS: none; inhibited by organophosphates, carbamates,
   echothiophate.
7. KINETICS_NOTES: Km(butyrylcholine) ≈ 1–5 mM; Km(acetylcholine) ≈
   1–10 mM (higher Km than AChE); kcat ≈ 10^3–10^4 s−1; BChE
   deficiency variants (K-variant etc.) → prolonged succinylcholine
   paralysis (apnea risk — D035 pharmacogenomics); BChE scavenges
   cocaine/heroin → pharmacokinetic relevance (D033); BChE also in
   liver, intestine, CNS (glial).
8. CROSS_REFERENCES: D081; D031; D032/D033/D035 (succinylcholine
   apnea, cocaine metabolism, BChE pharmacogenomics); PATH-000050;
   ENZ-000055 (AChE paralog); D083 (BCHE variants); D015 (OP
   scavenging).

### ENZ-000057 — Phospholipase A2 (PLA2 family)
1. ENZ_ID: ENZ-000057
2. NAME: Phospholipase A2 — cytosolic cPLA2α (PNPLA group) and
   secreted sPLA2 group IIA/X (PLA2G2A/PLA2G10)
3. EC_CLASS: EC 3.1.1.4 (phospholipase A2)
4. REACTION: phospholipid + H2O → lysophospholipid + free fatty acid
   (predominantly arachidonic acid at sn-2 → eicosanoid precursor;
   also releases linoleate/oleate in signaling)
5. MECHANISM_CLASS: cPLA2α: Ca2+-dependent membrane translocation,
   catalytic dyad Ser–Asp, α/β-hydrolase fold; sPLA2: disulfide-rich
   secreted enzyme, His–Asp catalytic dyad, Ca2+-dependent substrate
   binding via anionic surface; both produce free FA + lysoPL.
6. COFACTORS: Ca2+ (essential — triggers cPLA2α translocation to
   ER/nuclear membrane); Mg2+; no organic cofactor for PLA2 itself.
7. KINETICS_NOTES: Km(PtdCho) ≈ 10–100 µM (micellar substrate);
   cPLA2α selectively hydrolyzes AA-containing PL → substrate for
   COX/LOX (PATH-000042/000043); cPLA2α inhibitors (AVX-002 class,
   ecopipam) — inflammation/pain research (D033); sPLA2 group IIA
   is acute-phase reactant, host-defense enzyme; PLA2G6 loss →
   neurodegeneration (PARkinsonism — D083).
8. CROSS_REFERENCES: D081; D031; PATH-000042 (AA release →
   prostaglandins), PATH-000043 (→ leukotrienes), PATH-000041
   (glycerophospholipid substrate pool), PATH-000040 (sphingolipid
   context); D032/D033 (cPLA2α inhibitor trials); D083 (PLA2G6
   neurodegeneration).

### ENZ-000058 — Cyclooxygenase-2 (COX-2 / PTGS2)
1. ENZ_ID: ENZ-000058
2. NAME: Cyclooxygenase-2 (COX-2 — prostaglandin-endoperoxide
   synthase 2; PTGS2 gene)
3. EC_CLASS: EC 1.14.99.1 (prostaglandin-endoperoxide synthase)
4. REACTION: arachidonic acid + 2 O2 + 2 e− + 2 H+ → PGG2 → PGH2
   (two sequential reactions: cyclooxygenation → PGG2, then
   peroxidase reduction → PGH2; rate-limiting eicosanoid step)
5. MECHANISM_CLASS: bifunctional enzyme — cyclooxygenase active site
   (Ser530 acetylation by aspirin, Tyr385 radical initiation) +
   peroxidase heme site; membrane-bound ER/nuclear envelope;
   COX-2 inducible (inflammation/cancer), COX-1 constitutive
   (housekeeping); substrate AA from PLA2 release.
6. COFACTORS: heme (Fe-protoporphyrin IX — peroxidase activity);
   N-acetylhemin/hematin as peroxide source; no organic cofactor.
7. KINETICS_NOTES: Km(AA) ≈ 1–10 µM; kcat ≈ 1–10 s−1 (slow);
   COX-2 selective inhibitors (celecoxib, rofecoxib class — D033/
   D035) → NSAID therapy with reduced GI toxicity; COX-2 overexpression
   → tumor angiogenesis (D032); PGG2 → downstream synthases (PGE2,
   PGI2, TXA2 — PATH-000042); aspirin irreversible inhibition (COX-1
   Ser530 acetylation — antiplatelet).
8. CROSS_REFERENCES: D081; D031; PATH-000042 (eicosanoid synthesis),
   PATH-000043 (leukotriene parallel), PATH-000057 context (AA
   release); D014 (heme bioinorganic); D033/D035 (NSAID/COXIB
   pharmacology, rofecoxib withdrawal); D032 (COX-2 in cancer);
   ENZ-000057 (upstream PLA2), ENZ-000059 (LOX parallel pathway).

### ENZ-000059 — 5-Lipoxygenase (ALOX5)
1. ENZ_ID: ENZ-000059
2. NAME: 5-lipoxygenase (5-LOX — ALOX5 gene; with FLAP and LTA4H
   forms leukotriene synthesis machinery)
3. EC_CLASS: EC 1.13.11.- (arachidonate 5-lipoxygenase — dioxygenase)
4. REACTION: arachidonic acid + O2 → 5-HPETE → LTA4 → LTB4 / LTC4 /
   LTD4 / LTE4 (leukotriene cascade; 5-HPETE also → 5-HETE)
5. MECHANISM_CLASS: non-heme iron dioxygenase — Fe2+ active site,
   radical mechanism (H-abstraction + O2 addition at C5); requires
   5-lipoxygenase-activating protein (FLAP) for AA presentation in
   intact cells; produces unstable LTA4 → enzymatically converted by
   LTA4 hydrolase (LTB4) or LTC4 synthase (cysteinyl leukotrienes).
6. COFACTORS: Fe2+ (non-heme); FLAP (protein partner, not cofactor);
   Ca2+ and ATP required for activation in cells; no organic cofactor.
7. KINETICS_NOTES: Km(AA) ≈ 1–10 µM; kcat ≈ 1–10 s−1; 5-LOX →
   leukotrienes (bronchoconstriction, inflammation — asthma pathophys —
   D032); inhibitors: zileuton (direct 5-LOX inhibitor), montelukast/
   zafirlukast (CysLT1 receptor antagonists — D033/D035); FLAP
   inhibitors (BAY-X1005 class) research (D084); LTA4H produces LTB4 —
   potent neutrophil chemoattractant.
8. CROSS_REFERENCES: D081; D031; PATH-000043 (leukotriene synthesis —
   full pathway detail), PATH-000042 (COX branch contrast), PATH-000057
   (AA substrate); D014 (non-heme Fe enzyme); D032/D033/D035
   (leukotriene antagonists/inhibitors — asthma/COPD therapy);
   D085 (5-LOX deficiency rare — no clinical syndrome established).

### ENZ-000060 — Cytochrome P450 3A4 (CYP3A4)
1. ENZ_ID: ENZ-000060
2. NAME: CYP3A4 (and CYP3A5 — major drug-metabolizing P450; ~50% of
   marketed drugs are substrates)
3. EC_CLASS: EC 1.14.14.- (mixed-function oxidase — cytochrome P450)
4. REACTION: RH + O2 + NADPH + H+ → ROH + H2O + NADP+
   (hydroxylation at aliphatic/aromatic C; also N-dealkylation,
   O-dealkylation, epoxidation, sulfoxidation, Baeyer–Villiger
   oxidation — broad substrate oxidation)
5. MECHANISM_CLASS: heme-thiolate monooxygenase — O2 activation via
   sequential electron transfers from NADPH through P450 reductase
   (POR) → Fe(III)-OOH (Compound 0) → Fe(IV)=O porphyrin radical
   cation (Compound I) → H-abstraction + OH rebound (canonical P450
   mechanism, D081); membrane-bound ER; broad hydrophobic pocket
   accommodates large lipophilic drugs.
6. COFACTORS: heme (Fe3+ protoporphyrin IX — thiolate axial ligand,
   Cys-ligated); NADPH + FAD/FMN via NADPH-P450 reductase; no other
   cofactor.
7. KINETICS_NOTES: Km varies widely (10 nM–1 mM substrate-dependent);
   kcat ≈ 1–100 s−1 (variable); CYP3A4/5 metabolize ~50% of drugs —
   induction (rifampin, carbamazepine, St. John's wort — D033/D084)
   → reduced efficacy; inhibition (ketoconazole, ritonavir, grapefruit
   juice furanocoumarins — D033) → drug–drug interactions; CYP3A4*
   polymorphisms; CYP3A5*3 nonfunctional common in Europeans.
8. CROSS_REFERENCES: D081 (P450 catalytic mechanism — Compound I);
   D031; D014 (heme bioinorganic, Fe); D032/D033/D035 (drug
   metabolism, DDI, grapefruit interaction, first-pass);
   PATH-000052 context (NADPH demand); ENZ-000019 (CYP superfamily —
   general record); ENZ-000060/061/062 (specific isoforms this file).

### ENZ-000061 — Cytochrome P450 2D6 (CYP2D6)
1. ENZ_ID: ENZ-000061
2. NAME: CYP2D6 (drug-metabolizing P450 — debrisoquine hydroxylase;
   ~5–10% of marketed drugs; highly polymorphic)
3. EC_CLASS: EC 1.14.14.- (mixed-function oxidase — cytochrome P450)
4. REACTION: RH + O2 + NADPH + H+ → ROH + H2O + NADP+
   (hydroxylation, O-dealkylation, N-dealkylation of basic N-containing
   drugs — codeine→morphine, tamoxifen→endoxifen, metoprolol,
   dextromethorphan)
5. MECHANISM_CLASS: heme-thiolate monooxygenase — same P450 catalytic
   cycle as CYP3A4 (Compound I oxidation); active site contains Asp301
   (anionic residue) favoring basic amine substrates; C-terminal
   anchoring, ER membrane-bound.
6. COFACTORS: heme (Fe3+); NADPH-P450 reductase; Mg2+.
7. KINETICS_NOTES: Km(codeine) ≈ 5–50 µM; kcat ≈ 1–20 s−1;
   extreme polymorphism — gene duplication/deletion → poor
   metabolizer (PM), intermediate (IM), extensive (EM), ultrarapid
   (UM — gene amplification) phenotypes; PMs (~7% Caucasians, ~1–2%
   East Asians) → codeine no analgesia (no morphine formed),
   metoprolol toxicity, tamoxifen failure (D033/D084 pharmacogenomics);
   FDA drug label warnings for CYP2D6 substrates.
8. CROSS_REFERENCES: D081; D031; D014; D032/D033/D035 (pharmacogenomic
   dosing — codeine/tamoxifen/tetrabenazine); ENZ-000019 (CYP
   superfamily), ENZ-000060 (CYP3A4 contrast); D083 (CYP2D6
   pharmacogenetics — landmark PGx gene).

### ENZ-000062 — UDP-glucuronosyltransferase 1A1 (UGT1A1)
1. ENZ_ID: ENZ-000062
2. NAME: UGT1A1 (UDP-glucuronosyltransferase 1A1 — bilirubin and
   drug glucuronidation; UGT superfamily 1A/2B families)
3. EC_CLASS: EC 2.4.1.17 (UDP-glucuronosyltransferase)
4. REACTION: UDP-glucuronic acid + acceptor (drug/ bilirubin/ hormone/
   xenobiotic) → β-D-glucuronide conjugate + UDP
   (phase II metabolism — increases water solubility, facilitates
   excretion; bilirubin → bilirubin monoglucuronide → diglucuronide)
5. MECHANISM_CLASS: retaining glycosyltransferase — SN2-like attack
   of acceptor nucleophile (O/N/S) on UDP-glucuronic acid C1 →
   inversion to β-configured glucuronide; ER membrane-bound;
   substrate promiscuity determined by aglycone-binding pocket.
6. COFACTORS: UDP-glucuronic acid (from UDP-Glc oxidation —
   UDP-glucose dehydrogenase, PATH-000041 context); Mg2+; no organic
   cofactor; bilirubin-UDPGA requires albumin in vitro.
7. KINETICS_NOTES: Km(bilirubin) ≈ 5–50 µM; Km(UDPGA) ≈ 0.1–1 mM;
   kcat ≈ 1–20 s−1 (slow); UGT1A1*28 promoter TA-repeat polymorphism
   → reduced expression → Gilbert syndrome (benign unconjugated
   hyperbilirubinemia) and irinotecan toxicity (SN-38 glucuronidation
   failure — D033/D084 pharmacogenomics); UGT1A1 also glucuronidates
   SN-38, ethinylestradiol, mycophenolic acid.
8. CROSS_REFERENCES: D081; D031; D032/D033/D035 (UGT1A1*28 Gilbert
   syndrome, irinotecan toxicity, pharmacogenomics); PATH-000041
   (UDP-Glc → UDPGA cofactor), PATH-000050 (conjugation → excretion);
   ENZ-000019 context (phase I vs phase II), ENZ-000062/063 (phase II
   enzyme contrast — UGT vs GST).

### ENZ-000063 — Glutathione S-transferase (GST)
1. ENZ_ID: ENZ-000063
2. NAME: Glutathione S-transferase (GST — cytosolic GST-alpha/mu/pi/
   theta classes; mitochondrial GSTK1; microsomal MGST1)
3. EC_CLASS: EC 2.5.1.18 (glutathione S-transferase)
4. REACTION: GSH + electrophilic substrate (epoxide, α,β-unsaturated
   carbonyl, quinone, halide) → S-conjugate (detoxification);
   also glutathione peroxidase-like activity on organic hydroperoxides
5. MECHANISM_CLASS: two-site enzyme — GSH binds at G-site (activates
   thiolate via Tyr8/Ser residue — lowered pKa ~6.5), hydrophobic
   H-site binds lipophilic electrophile; SN2 conjugation or addition;
   dimeric enzymes; catalytic Cys not required — thiol of GSH activated.
6. COFACTORS: GSH (tripeptide cofactor — PATH-000035); no metal;
   cytosolic isoforms dimeric; inhibited by ethacrynic acid, GST
   inhibitors research (D033).
7. KINETICS_NOTES: Km(GSH) ≈ 0.05–0.5 mM; Km(electrophile) ≈ 0.01–1 mM
   (varies by substrate); kcat ≈ 1–1000 s−1 (varies by isoform);
   GST conjugation → mercapturic acid excretion (detoxification);
   GSTP1 methylation → cancer prognosis marker (D032); GST also
   scavenges ROS via Se-independent peroxidase activity;
   polymorphisms (GSTM1 null) → xenobiotic susceptibility.
8. CROSS_REFERENCES: D081; D031; PATH-000035 (GSH synthesis/redox),
   PATH-000050 (detoxification → excretion); D032/D033/D035
   (GST inhibitors research — TLK117 class; GSTP1 cancer marker);
   D085 (GST deficiency — rare); ENZ-000064 (NQO1 parallel
   detoxification), ENZ-000065 (GPx — GSH-dependent reduction).

### ENZ-000064 — NAD(P)H:quinone oxidoreductase 1 (NQO1)
1. ENZ_ID: ENZ-000064
2. NAME: NAD(P)H:quinone oxidoreductase 1 (NQO1 — DT-diaphorase;
   NQO2 paralog)
3. EC_CLASS: EC 1.6.5.2 (NADH dehydrogenase [ubiquinone] — cytosolic)
4. REACTION: quinone + NAD(P)H + H+ → hydroquinone + NAD(P)+
   (two-electron reduction of quinones — bypasses semiquinone
   radical intermediate of one-electron reductases; detoxifies
   reactive quinones from PAH metabolism, doxorubicin, menadione)
5. MECHANISM_CLASS: flavoprotein — FAD cofactor; hydride transfer
   from NAD(P)H to quinone C=C → hydroquinone; dimeric enzyme;
   anti-oxidative/anti-carcinogenic role; NQO2 prefers NADPH and
   vitamin K1.
6. COFACTORS: FAD; NADH or NADPH (NQO1 prefers NADH); no metal.
7. KINETICS_NOTES: Km(quinone) ≈ 1–50 µM; Km(NADH) ≈ 5–50 µM;
   kcat ≈ 100–500 s−1; NQO1*2 polymorphism (P187S) → reduced
   stability/activity → increased benzene/doxorubicin toxicity
   susceptibility (D033/D084 pharmacogenomics); NQO1 also activates
   quinone drugs (mitomycin C bioactivation — paradoxical
   bioactivation role); Dicumarol inhibits (research tool, D033).
8. CROSS_REFERENCES: D081; D031; PATH-000030 (NADPH economy),
   PATH-000035 (redox defense), D032/D033/D035 (NQO1 polymorphism,
   mitomycin C activation, dicumarol); D085 (NQO1 deficiency rare);
   ENZ-000063 (GST parallel detoxification); ENZ-000065 (GPx —
   redox enzyme context).

### ENZ-000065 — Glutathione peroxidase (GPX1/GPX4)
1. ENZ_ID: ENZ-000065
2. NAME: Glutathione peroxidase (GPX1 cytosolic/mitochondrial,
   GPX2 intestinal, GPX3 plasma, GPX4 phospholipid hydroperoxide —
   essential for ferroptosis regulation)
3. EC_CLASS: EC 1.11.1.9 (glutathione peroxidase)
4. REACTION: 2 GSH + ROOH → GSSG + ROH + H2O
   (reduction of H2O2, organic hydroperoxides, phospholipid
   hydroperoxides — GPX4 specifically reduces membrane phospholipid
   hydroperoxides → ferroptosis blockade)
5. MECHANISM_CLASS: selenocysteine enzyme — Sec residue (U) at active
   site (21st amino acid); selenol (SeH) attacks peroxide O–O bond
   → selenic acid (SeOH) intermediate → reduced by GSH back to selenol;
   GPX4 unique — can use thioredoxin instead of GSH.
6. COFACTORS: selenocysteine (Sec — selenium, essential micronutrient);
   GSH (or thioredoxin for GPX4); no metal.
7. KINETICS_NOTES: Km(H2O2) ≈ 1–50 µM; Km(GSH) ≈ 0.5–5 mM;
   kcat ≈ 10–100 s−1 per monomer; GPX1 protects against oxidative
   stress (SNPs common); GPX4 essential — knockout lethal
   (ferroptosis); GPX4 → ferroptosis regulation in cancer
   (D032/D083); GPx activity selenium-dependent (D077 nutrition);
   GPX1 overexpression debated in cancer (context-dependent).
8. CROSS_REFERENCES: D081; D031; PATH-000035 (GSH redox cycle —
   GPX is the consumption arm), PATH-000052 (redox balance); D014
   (Se bioinorganic); D032/D033 (GPX4 ferroptosis target —
   RSL3/erastin); D077 (selenium nutrition); ENZ-000017 (catalase —
   parallel H2O2 enzyme), ENZ-000018 (SOD — upstream superoxide);
   ENZ-000066 (TrxR — selenoprotein parallel).

### ENZ-000066 — Thioredoxin reductase (TXNRD1/2)
1. ENZ_ID: ENZ-000066
2. NAME: Thioredoxin reductase (TrxR1 cytosolic/nuclear, TrxR2
   mitochondrial, TrxR3 testis-specific)
3. EC_CLASS: EC 1.6.4.5 (thioredoxin reductase [NADPH])
4. REACTION: oxidized thioredoxin (Trx-S2) + NADPH + H+ →
   reduced thioredoxin (Trx-(SH)2) + NADP+
   (regenerates Trx for protein disulfide reduction and peroxiredoxin
   reactivation)
5. MECHANISM_CLASS: selenoprotein flavoprotein — FAD + NADPH +
   C-terminal selenocysteine (Sec498 in human TrxR1) → selenol →
   Cys–Sec redox relay → reduces Trx disulfide; TrxR2 mitochondrial
   (TXNRD2) — essential for mitochondrial redox; TrxR1 also reduces
   other substrates (NRF2, ASK1).
6. COFACTORS: FAD; NADPH; selenocysteine (essential — Sec at C-terminal
   redox center); no metal.
7. KINETICS_NOTES: Km(NADPH) ≈ 5–20 µM; Km(Trx) ≈ 1–10 µM;
   kcat ≈ 10–100 s−1; auranofin inhibits TrxR (gold drug — D033/D085,
   rheumatoid arthritis + cancer trials); TrxR essential — knockout
   embryonic lethal; Trx/TrxR system is major cytoplasmic disulfide
   reductase parallel to GSH system.
8. CROSS_REFERENCES: D081; D031; PATH-000035 (redox homeostasis),
   D014 (FAD/Se bioinorganic); D032/D033/D085 (auranofin target,
   cancer therapy); D077 (selenium); ENZ-000065 (GPx — parallel
   selenoprotein redox system), ENZ-000067 (PDI — Trx-dependent
   substrate), ENZ-000068 (caspase context — redox apoptosis link).

### ENZ-000067 — Protein disulfide isomerase (PDI)
1. ENZ_ID: ENZ-000067
2. NAME: Protein disulfide isomerase (PDI — PDIA1; ER-resident
   thiol-disulfide oxidoreductase/isomerase)
3. EC_CLASS: EC 5.3.4.1 (protein-disulfide isomerase)
4. REACTION: oxidized protein (incorrect disulfide bonds) → correctly
   folded protein with native disulfides + GSSG or reduced by GSH
   (isomerase activity — rearranges non-native S–S pairs)
5. MECHANISM_CLASS: thioredoxin-fold enzyme — CGHC active-site motif;
   substrate disulfide exchanges with PDI disulfide → mixed disulfide
   → isomerized product; also oxidase activity (donates disulfides
   to nascent proteins — works with ERO1 in oxidative folding);
   ER chaperone (D031/D082 folding pathway).
6. COFACTORS: none (protein disulfides); CGHC redox motif; ER lumen
   redox poise maintained by ERO1/PDI system; GSH/GSSG buffer.
7. KINETICS_NOTES: Km(protein substrate) — broad; kcat ≈ 1–100 s−1
   (varies); PDI essential for secreted/membrane protein folding;
   PDI also receptor for viruses (HCV E1/E2 entry — D083) and
   contributes to ER-stress responses; PDI inhibitors research
   (PACMA31 class — D033).
8. CROSS_REFERENCES: D081 (disulfide isomerase mechanism); D031;
   D082 (ER folding/protein quality control); D014 (S–S chemistry);
   D032/D033/D083 (PDI inhibitors, HCV entry, ER stress); PATH-000035
   (redox buffer context), ENZ-000066 (TrxR — parallel reductase),
   ENZ-000068 (apoptosis — ER stress link).

### ENZ-000068 — Caspase-3 (CASP3)
1. ENZ_ID: ENZ-000068
2. NAME: Caspase-3 (CASP3 — executioner caspase; initiator caspases
   8/9 activate → caspase-3 cleaves ~hundreds of substrates → apoptosis)
3. EC_CLASS: EC 3.4.22.- (cysteine protease — caspase)
4. REACTION: cleaves peptide bonds C-terminal to Aspartate residues
   (DEVD↓-X specificity — canonical executioner substrate motif);
   cleaves PARP, ICAD/DFF40, cytokeratins, procaspases → apoptosis
   execution
5. MECHANISM_CLASS: cysteine protease — active site Cys163 nucleophile;
   tetramer of two heterodimers (p17/p12); zymogen procaspase-3
   activated by cleavage at Asp175/DEVD site by caspase-8/9;
   substrate specificity DEVD↓ — cleavage after Asp; irreversible
   covalent catalysis.
6. COFACTORS: none (protein only); activated by initiator caspases
   and Apaf-1/cytochrome-c apoptosome; inhibited by XIAP, c-FLIP,
   IAP family (D032 apoptosis regulation), viral caspase inhibitors.
7. KINETICS_NOTES: Km(DEVD-AMC) ≈ 1–20 µM; kcat ≈ 1–10 s−1
   (moderate — substrate turnover limited); caspase-3 activation is
   point of no return in apoptosis; executioner role — DNA laddering
   (ICAD cleavage), PARP cleavage (biomarker — D035 ELISA);
   caspase-3 also non-apoptotic roles (proliferation, differentiation
   — context-dependent, D083); caspase inhibitors (zVAD-fmk) research
   tool, clinical trials for inflammation/sepsis (D033/D084).
8. CROSS_REFERENCES: D081 (cysteine protease mechanism); D031; D032
   (apoptosis execution — canonical); D033/D035 (caspase inhibitor
   trials, PARP cleavage biomarker); D014 (cytochrome c link —
   apoptosome); PATH-000050 (protein cleavage → turnover); D085
   (caspase-3 in neurodegeneration — excitotoxicity).

### ENZ-000069 — Matrix metalloproteinase-9 (MMP-9 / gelatinase B)
1. ENZ_ID: ENZ-000069
2. NAME: Matrix metalloproteinase-9 (MMP-9 — gelatinase B; MMP2
   paralog — extracellular matrix degradation, angiogenesis,
   metastasis)
3. EC_CLASS: EC 3.4.24.55 (matrix metallopeptidase-9)
4. REACTION: cleaves extracellular matrix proteins — gelatin,
   collagen IV/V, elastin, fibronectin, laminin, plasminogen;
   activates pro-MMPs and cytokines (TGF-β, IL-1β)
5. MECHANISM_CLASS: Zn2+-dependent metalloprotease — HEXXH Zn-binding
   motif + catalytic Glu; pro-domain contains cysteine switch
   (PRCXXPD motif) keeping enzyme latent; activated by proteolytic
   cleavage or ROS; secreted as pro-MMP-9 → activated at cell surface
   by MT1-MMP/TIMP balance; S100A4 stabilizes.
6. COFACTORS: Zn2+ (catalytic); Ca2+; pro-domain cysteine switch;
   TIMP1/2 inhibitors (endogenous); no organic cofactor.
7. KINETICS_NOTES: Km(gelatin) ≈ 1–50 µg/mL; kcat ≈ 1–50 s−1;
   MMP-9 overexpression → cancer invasion/metastasis (D032),
   aneurysm rupture (aortic — D083), acute lung injury;
   MMP inhibitors (marimastat, batimastat class — D033/D084) failed
   clinical trials due to musculoskeletal toxicity — specificity
   challenge; MMP-9 also in wound healing/inflammation
   (neutrophil gelatinase-associated lipocalin complex).
8. CROSS_REFERENCES: D081 (metalloprotease mechanism); D031;
   D032 (MMP-9 in metastasis/angiogenesis), D083 (MMP-9 polymorphism,
   aneurysm); D033/D035 (MMP inhibitor pharmacology failures);
   PATH-000050 (ECM remodeling → protein turnover); ENZ-000052
   (ACE contrast — peptidase vs metalloprotease), ENZ-000053
   (NEP — zinc peptidase family contrast).

### ENZ-000070 — Dipeptidyl peptidase-4 (DPP-4 / CD26)
1. ENZ_ID: ENZ-000070
2. NAME: Dipeptidyl peptidase-4 (DPP-4 — CD26; membrane-bound
   serine protease — incretin degradation)
3. EC_CLASS: EC 3.4.14.5 (dipeptidyl-peptidase IV)
4. REACTION: cleaves N-terminal dipeptides (X-Pro↓ or X-Ala↓) from
   polypeptides — GLP-1(7-36) → GLP-1(9-36) inactive;
   GIP, substance P, chemokines also substrates
5. MECHANISM_CLASS: serine protease — catalytic triad Ser630–Asp708–
   His740; β-propeller + α/β-hydrolase domains; exopeptidase —
   releases dipeptides; membrane-bound (also soluble shed form);
   substrate specificity for Pro/Ala at P2 position.
6. COFACTORS: none (serine protease); no metal; inhibited by
   gliptins (sitagliptin, linagliptin, saxagliptin — D033/D035).
7. KINETICS_NOTES: Km(GLP-1) ≈ 1–10 µM; Km(GIP) ≈ 1–10 µM;
   kcat ≈ 100–500 s−1; DPP-4 rapidly inactivates GLP-1 (half-life
   ~1–2 min) → gliptin inhibitors → incretin potentiation →
   type 2 diabetes therapy (D033/D035); DPP-4 also T-cell activation
   marker (CD26 — immune regulation, D083); soluble DPP-4 shed
   into plasma; gliptin selectivity vs DPP-8/9/10/11 (related
   family members).
8. CROSS_REFERENCES: D081; D031; D032/D033/D035 (gliptins —
   incretin therapy, DPP-4 pharmacogenomics); PATH-000050 (peptide
   turnover); ENZ-000051/052/053 (peptidase family contrast —
   serine vs metalloprotease); D083 (CD26 T-cell biology).

### ENZ-000071 — Trypsin (pancreatic serine protease)
1. ENZ_ID: ENZ-000071
2. NAME: Trypsin (PRSS1 — pancreatic serine protease; chymotrypsin
   and elastase paralogs)
3. EC_CLASS: EC 3.4.21.4 (trypsin)
4. REACTION: cleaves peptide bonds C-terminal to Lys/Arg residues
   (P1 specificity — S1 pocket Asp189 recognizes positive charge);
   activates other pancreatic zymogens (pro-chymotrypsin, pro-
   elastase, pro-carboxypeptidase) + digestive protein hydrolysis
5. MECHANISM_CLASS: chymotrypsin-fold serine protease — catalytic
   triad His57–Asp102–Ser195; S1 specificity pocket Asp189 →
   Lys/Arg P1; substrate binds extended conformation; tetrahedral
   intermediate → acyl-enzyme → deacylation; zymogen trypsinogen →
   trypsin by enteropeptidase/enteropeptidase activation.
6. COFACTORS: none; Ca2+ stabilizes; inhibited by aprotinin, soybean
   trypsin inhibitor, benzamidine, leupeptin (research, D033);
   activated by enteropeptidase (enteropeptidase — duodenal brush
   border enzyme).
7. KINETICS_NOTES: Km(specific peptide) ≈ 0.01–1 mM; kcat ≈
   10–100 s−1 (on good substrates — high kcat/Km ~10^5–10^7 M−1s−1);
   trypsin first enzyme mechanism solved by x-ray (D083/D091 —
   chymotrypsin/trypsin classic); chronic pancreatitis — trypsinogen
   mutations → autodigestion (PRSS1 hereditary pancreatitis — D085);
   trypsin + chymotrypsin + elastase → protein digestion (D031/D035).
8. CROSS_REFERENCES: D081 (serine protease mechanism — classic
   textbook enzyme); D031; D032/D033 (trypsin inhibitors research);
   D085 (hereditary pancreatitis PRSS1); PATH-000050 (proteolysis
   context); ENZ-000051 (KLK3 — same family), ENZ-000072 (lipase —
   parallel digestive enzyme), ENZ-000073 (thrombin — different
   specificity, same fold).

### ENZ-000072 — Pancreatic lipase (PNLIP)
1. ENZ_ID: ENZ-000072
2. NAME: Pancreatic lipase (PNLIP — triacylglycerol lipase; colipase
   cofactor; PNLIPRP1/2 paralogs)
3. EC_CLASS: EC 3.1.1.3 (triacylglycerol lipase)
4. REACTION: triacylglycerol + H2O → diacylglycerol + fatty acid
   (sequential hydrolysis — also DAG + FA, then MAG + FA;
   pancreatic lipase produces 2-monoacylglycerol preferentially)
5. MECHANISM_CLASS: serine hydrolase — catalytic triad Ser152–His263–
   Asp176; lid domain covers active site; interfacial activation at
   lipid droplet surface; colipase required for activity on bile-
   salt micelles (anchors enzyme to interface); α/β-hydrolase fold.
6. COFACTORS: colipase (small protein cofactor — essential for
   lipase activity in bile-salt environment); Ca2+; bile salts
   (interface modulator — inhibit without colipase); no organic
   cofactor.
7. KINETICS_NOTES: Km(TG at interface) — heterogeneous kinetics;
   kcat ≈ 100–1000 s−1 per monomer (fast); lipase deficiency →
   steatorrhea/exocrine pancreatic insufficiency (D085); orlistat
   inhibitor → weight-loss drug (D033/D035); PNLIPRP1/2 are related
   proteins (pancreatic lipase-related protein 1/2 — distinct
   activities); gastric/lingual lipases minor role.
8. CROSS_REFERENCES: D081; D031; D032/D033/D035 (orlistat,
   exocrine pancreatic insufficiency, cystic fibrosis pancreatic
   insufficiency); D085 (PNLIP mutations → congenital lipase
   deficiency); PATH-000014 (FA product → β-oxidation), PATH-000041
   (lipid metabolism context); ENZ-000071 (trypsin — parallel
   digestive enzyme), ENZ-000044 (arginase contrast — different
   substrate class).

### ENZ-000073 — Thrombin (factor IIa)
1. ENZ_ID: ENZ-000073
2. NAME: Thrombin (factor IIa — prothrombinase product; central
   coagulation protease)
3. EC_CLASS: EC 3.4.21.5 (thrombin)
4. REACTION: cleaves fibrinogen → fibrin monomers (Aα/Bβ chains →
   fibrinopeptides A/B); activates factors V, VIII, XI, XIII,
   protein C; PAR-1/PAR-4 receptor agonist (platelet activation);
   also cleaves fibrin → feedback
5. MECHANISM_CLASS: trypsin-family serine protease — catalytic triad
   His57–Asp102–Ser195 (chymotrypsin fold); S1 pocket prefers Arg —
   cleaves after Arg residues; heavy/light chain disulfide-linked;
   exosite I binds fibrinogen/fibrin (substrate channeling); zymogen
   prothrombin → thrombin by factor Xa + Va + phospholipid + Ca2+.
6. COFACTORS: Ca2+; phospholipid surface (prothrombinase complex
   cofactors Va + Xa); vitamin K-dependent γ-carboxylation (Gla
   residues — D014/D082); inhibited by hirudin (leech — D033/D084),
   argatroban, dabigatran (direct oral anticoagulant — D035).
7. KINETICS_NOTES: Km(fibrinogen) ≈ 1–10 µM; kcat ≈ 10–100 s−1;
   thrombin generation burst in coagulation cascade (intrinsic/
   extrinsic pathways converge → prothrombinase → thrombin);
   anticoagulants: dabigatran (direct thrombin inhibitor — D033/
   D035), warfarin indirect (vitamin K cycle — PATH-000048 context
   or D082); thrombin also activates protein C (anticoagulant
   feedback); PAR-1 receptor → platelet activation (D083).
8. CROSS_REFERENCES: D081; D031; D032 (thrombin in cancer
   metastasis/coagulation), D083 (PAR-1 signaling, hirudin);
   D033/D035 (dabigatran, argatroban, bivalirudin pharmacology);
   PATH-000048 context (coagulation adjacent to NO — not same
   pathway but regulatory parallels); ENZ-000074 (factor Xa —
   upstream activator), ENZ-000071 (trypsin — same fold different
   specificity), ENZ-000068 (caspase contrast — Asp vs Arg cleavage).

### ENZ-000074 — Coagulation factor Xa
1. ENZ_ID: ENZ-000074
2. NAME: Factor Xa (FXa — prothrombinase component; intrinsic/
   extrinsic pathway convergence point)
3. EC_CLASS: EC 3.4.21.22 (coagulation factor Xa)
4. REACTION: cleaves prothrombin → thrombin (Arg271–Ile272 bond);
   also activates factor V → Va (feedback); cleaves PAR-2, tissue
   factor pathway inhibitor (TFPI); substrate for rivaroxaban/
   apixaban inhibition
5. MECHANISM_CLASS: trypsin-family serine protease — catalytic triad;
   activated from zymogen factor X by factor IXa-VIIIa (intrinsic
   tenase) or factor VIIa-tissue factor (extrinsic); vitamin K-dependent
   Gla domain anchors to phospholipid surface; exosite binding
   prothrombin.
6. COFACTORS: Ca2+; vitamin K-dependent γ-carboxylated Gla domain
   (D014/D082 — warfarin inhibits synthesis); phospholipid membrane
   surface; cofactor Va (accelerates ~1000×); inhibited by antithrombin
   III (with heparin potentiation), fondaparinux (indirect),
   rivaroxaban/apixaban/edoxaban (direct Xa inhibitors — D033/D035).
7. KINETICS_NOTES: Km(prothrombin) ≈ 10–100 nM (high affinity —
   membrane-anchored); kcat ≈ 1–10 s−1; factor Xa + Va + Ca2+ +
   phospholipid = prothrombinase complex → rapid thrombin burst;
   FXa inhibitors (rivaroxaban — D033/D035) → anticoagulation;
   FXa also in tissue factor pathway (extrinsic tenase).
8. CROSS_REFERENCES: D081; D031; D032/D033/D035 (direct oral
   anticoagulants — rivaroxaban/apixaban/edoxaban DOAC pharmacology); D014 (vitamin K/Gla);
   PATH-000048 context (coagulation vs NO regulation — distinct
   pathways but both Ca2+-dependent); ENZ-000073 (thrombin —
   product), ENZ-000074/075 context (coagulation proteases);
   D083 (FXa in inflammation — PAR-2).

### ENZ-000075 — Xanthine oxidoreductase (xanthine oxidase/dehydrogenase)
1. ENZ_ID: ENZ-000075
2. NAME: Xanthine oxidoreductase (XOR — xanthine dehydrogenase XDH
   form and xanthine oxidase XO form; XDH ↔ XO reversible conversion)
3. EC_CLASS: EC 1.17.3.2 (xanthine oxidase); EC 1.17.1.4 (xanthine
   dehydrogenase)
4. REACTION: hypoxanthine + H2O + O2/NAD+ → xanthine + H2O2/
   NADH (then xanthine → uric acid + H2O2/NADH — two-step
   oxidation; final urate production)
5. MECHANISM_CLASS: molybdo-flavoprotein — Mo-pterin cofactor
   (molybdopterin) + FAD + Fe-S cluster; sequential electron
   transfers: substrate → Mo → Fe-S → FAD → O2 (XO form) or NAD+
   (XDH form); reversible XDH→XO conversion by oxidation or
   proteolysis; produces H2O2 (XO) or NADH (XDH) depending on form.
6. COFACTORS: molybdenum (Mo-pterin — molybdopterin, D014); FAD;
   Fe-S clusters; O2 (XO) or NAD+ (XDH); no organic cofactor.
7. KINETICS_NOTES: Km(hypoxanthine) ≈ 10–100 µM; Km(xanthine) ≈
   10–100 µM; Km(O2) ≈ 10–50 µM; kcat ≈ 10–50 s−1; XO produces
   superoxide + H2O2 (ROS source — endothelial dysfunction,
   ischemia-reperfusion — D083); urate → gout (PATH-000011);
   allopurinol/febuxostat inhibit XOR → hyperuricemia/gout therapy
   (D033/D035); XOR deficiency rare — xanthinuria.
8. CROSS_REFERENCES: D081; D031; D014 (Mo bioinorganic —
   molybdopterin); PATH-000011 (purine catabolism — urate
   production); D032 (XOR in cancer/ROS), D033/D035 (allopurinol,
   febuxostat, topiroxostat); D085 (xanthinuria — hereditary);
   ENZ-000065 (GPx — antioxidant defense vs XOR ROS), ENZ-000017
   (catalase — H2O2 detoxification).
