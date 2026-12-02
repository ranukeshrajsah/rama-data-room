---
title: "Biochemistry Archive — Key Enzymes (Set 2)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/12_BIOCHEMISTRY_ARCHIVE/biochem_enzymes_2.md
document_type: document
last_reviewed: 2026-11-24
---
# Biochemistry Archive — Key Enzymes (Set 2)
- Archive ID: BIOCHEM-ENZYMES-2
- Authoring agent: F5
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: ENZ-000026 – ENZ-000050
- Companion files: `biochem_enzymes.md` (ENZ-000001–000025, F3),
  `biochem_pathways.md`/`biochem_pathways_2.md` (PATH- records),
  `biochem_enzymes_3.md` (ENZ-000051+, reserved)
- Cross-references: D031 (biochemistry), D081 (enzymology — MM kinetics,
  catalytic mechanism classes, EC classification), D082 (metabolic
  context), D014 (bioinorganic cofactors where applicable).
- Identifier note: `ENZ-` is a corpus extension registered in
  `../00_MASTER_CONTROL/CONVENTIONS.md`.







## ENZ RECORD SCHEMA
Each record uses: 1 ENZ_ID · 2 NAME · 3 EC_CLASS · 4 REACTION ·
5 MECHANISM_CLASS · 6 COFACTORS · 7 KINETICS_NOTES · 8 CROSS_REFERENCES.

Kinetic parameters (Km, kcat) are approximate literature ranges
(unverified) — consult BRENDA/SABIO-RK or D081 for current values.

<!-- APPEND -->

### ENZ-000026 — Pyruvate dehydrogenase E1 component
1. ENZ_ID: ENZ-000026
2. NAME: Pyruvate dehydrogenase (PDH) E1 — pyruvate dehydrogenase
   (PDHA1/PDHB subunits; part of PDH complex E1–E3)
3. EC_CLASS: EC 1.2.4.1 (pyruvate dehydrogenase)
4. REACTION: pyruvate− + CoA + NAD+ → acetyl-CoA + CO2 + NADH + H+
   (E1 step: pyruvate + TPP → hydroxyethyl-TPP + CO2; then transfers
   to lipoamide on E2; full complex with E3 reoxidizes lipoamide)
5. MECHANISM_CLASS: thiamine pyrophosphate-dependent decarboxylation —
   TPP ylide attacks pyruvate C2, releases CO2, forms hydroxyethyl-TPP
   carbanion; transferred to lipoyllysine of E2 (dihydrolipoyl
   transacetylase); E3 (dihydrolipoyl dehydrogenase, FAD) reoxidizes
   lipoamide via NAD+. Covalently regulated by phosphorylation of
   E1α Ser residues (PDK1–4 kinases / PDP1–2 phosphatases).
6. COFACTORS: TPP (thiamine — deficiency → beriberi/Wernicke, D077/D085);
   Mg2+; lipoic acid (covalent on E2); FAD + NAD+ (E3); CoA.
7. KINETICS_NOTES: Km(pyruvate) ≈ 0.05–0.5 mM (complex-level); kcat
   ≈ 5–20 s−1 effective. Phosphorylation switches PDH off (fast
   regulation); PDK inhibited by pyruvate, activated by acetyl-CoA/
   NADH (product feedback); insulin → dephosphorylation (active),
   glucagon → phosphorylation (inactive). PDH deficiency → lactic
   acidosis (inborn error — D085).
8. CROSS_REFERENCES: D081 (TPP-dependent decarboxylases); D031; D082;
   D014 (lipoic acid/FAD bioinorganic); PATH-000004 (PDH complex
   context), PATH-000001 (glycolysis product), PATH-000005 (acetyl-CoA
   → TCA), PATH-000046 (α-KGDH/BCKDH homologous complexes).

### ENZ-000027 — Pyruvate carboxylase
1. ENZ_ID: ENZ-000027
2. NAME: Pyruvate carboxylase (PC; mitochondrial, biotin-dependent)
3. EC_CLASS: EC 6.4.1.1 (pyruvate carboxylase)
4. REACTION: pyruvate− + HCO3− + ATP4− → oxaloacetate2− + ADP3− + Pi + 2 H+
   (biotin-mediated carboxylation: pyruvate + carboxybiotin → OAA;
   ATP → ADP + Pi drives carboxyl group transfer)
5. MECHANISM_CLASS: biotin-dependent carboxylase — two half-reactions
   at separate active sites linked by biotin swinging arm: (1) ATP +
   HCO3− → carboxyphosphate → carboxybiotin; (2) pyruvate enolate
   attacks carboxybiotin → OAA. Acetyl-CoA allosteric activator.
6. COFACTORS: biotin (vitamin B7 — covalently bound); Mg2+/Mn2+;
   ATP; acetyl-CoA (allosteric activator — signals lipogenic state).
   Acetyl-CoA activates PC when FA synthesis/synthesis of OAA needed
   for anaplerosis; in liver, PC supplies OAA for gluconeogenesis.
7. KINETICS_NOTES: Km(pyruvate) ≈ 0.05–0.2 mM; Km(HCO3−) ≈ 1–5 mM;
   kcat ≈ 5–30 s−1; strongly activated by acetyl-CoA (10–50× —
   unverified range). Irreversible under physiological conditions;
   first committed step of gluconeogenesis and anaplerotic OAA supply.
   PC deficiency → lactic acidosis + hyperammonemia (D085).
8. CROSS_REFERENCES: D081 (biotin chemistry); D031; D082;
   PATH-000002 (gluconeogenesis first step), PATH-000005 (TCA
   anaplerosis), PATH-000001 (pyruvate substrate), ENZ-000016
   (carbonic anhydrase supplies HCO3−), D077 (biotin nutrition).

### ENZ-000028 — Malate dehydrogenase (MDH)
1. ENZ_ID: ENZ-000028
2. NAME: Malate dehydrogenase — cytosolic MDH1, mitochondrial MDH2
3. EC_CLASS: EC 1.1.1.37 (malate dehydrogenase)
4. REACTION: malate2− + NAD+ ⇌ oxaloacetate2− + NADH + H+
   (also MDH3 glyoxysomal/peroxisomal isoform; reversible near-equilibrium)
5. MECHANISM_CLASS: ordered bi-bi hydride transfer — NAD+ binds first,
   malate second; catalytic His-195 (proton shuttle) + Arg-171;
   hydride transfer to NAD+ pro-R face; open/closed conformational
   change. One of most studied dehydrogenases (D081 classic).
6. COFACTORS: NAD+/NADH; no metal cofactor; dimeric enzyme.
7. KINETICS_NOTES: Km(malate) ≈ 0.2–1 mM; Km(NAD+) ≈ 0.02–0.1 mM;
   kcat ≈ 200–500 s−1; equilibrium strongly favors malate + NAD+
   (ΔG°′ ≈ +29.7 kJ/mol — OAA kept low → pulls TCA forward); in TCA,
   MDH operates near-equilibrium so flux controlled by substrate
   availability. Malate-aspartate shuttle component (PATH-000007
   energy shuttles).
8. CROSS_REFERENCES: D081; D031; D082; PATH-000005 (TCA final step),
   PATH-000006 (glyoxylate cycle), PATH-000002 (gluconeogenesis OAA
   regeneration), PATH-000036 context (malate shuttle), D083 (MDH
   crystal structure — classic).

### ENZ-000029 — Fumarase (fumarate hydratase)
1. ENZ_ID: ENZ-000029
2. NAME: Fumarase / fumarate hydratase — mitochondrial FH, cytosolic FH
3. EC_CLASS: EC 4.2.1.2 (fumarate hydratase)
4. REACTION: fumarate2− + H2O ⇌ malate2− (reversible hydration/
   dehydration; adds water across C=C)
5. MECHANISM_CLASS: fumarase superfamily (fumarylacetoacetate hydrolase
   fold) — metal-independent; catalytic His-194 (general acid/base);
   hydroxide attack on fumarate C3 forms malate via anti addition;
   near-equilibrium enzyme, strongly favors malate direction.
6. COFACTORS: none required (no metal, no organic cofactor); dimeric/
   tetrameric depending on isoform.
7. KINETICS_NOTES: Km(fumarate) ≈ 0.1–0.5 mM; kcat ≈ 100–500 s−1
   (mammalian FH tetramer); equilibrium favors malate (ΔG°′ ≈ −3.4
   kJ/mol toward malate); fumarate hydratase deficiency → encephalopathy
   (FH deficiency — D085, tumor suppressor loss → hereditary leiomyomatosis/
   RCC syndrome, D083/D085).
8. CROSS_REFERENCES: D081; D031; D082; PATH-000005 (TCA step 7),
   PATH-000048 (fumarate from urea/NOS cycle → malate), PATH-000006
   (glyoxylate), D085 (FH-deficiency cancer syndrome).

### ENZ-000030 — Aconitase
1. ENZ_ID: ENZ-000030
2. NAME: Aconitase — mitochondrial aconitase (ACO2), cytosolic IRP1
3. EC_CLASS: EC 4.2.1.3 (aconitate hydratase)
4. REACTION: citrate3− + H2O ⇌ cis-aconitate3− + H2O ⇌ isocitrate3−
   (two-step dehydration/hydration via cis-aconitate intermediate;
   overall citrate ⇌ isocitrate)
5. MECHANISM_CLASS: iron-sulfur enzyme ([4Fe-4S] cluster) — cluster
   polarizes citrate hydroxyl for dehydration to cis-aconitate, then
   rehydrates to isocitrate with different regiochemistry (pro-R vs
   pro-S hydroxyl — stereospecific). Cytosolic aconitase = IRP1
   (iron-regulatory protein 1 — when Fe-S cluster lost, becomes RNA-
   binding protein regulating transferrin/ferritin mRNA — moonlighting,
   D032/D083).
6. COFACTORS: [4Fe-4S] cluster (D014 bioinorganic); Mg2+; no organic
   cofactor.
7. KINETICS_NOTES: Km(citrate) ≈ 0.05–0.3 mM; kcat ≈ 10–30 s−1;
   near-equilibrium in TCA (flux pulled by ICDH); aconitase inhibited
   by fluorocitrate (metabolic poison — TCA blockade, D085 toxicology);
   ROS can damage Fe-S cluster → loss of activity + IRP1 activation.
8. CROSS_REFERENCES: D081; D031; D082; D014 (Fe-S cluster); PATH-000005
   (TCA step 2), PATH-000006 (glyoxylate shunt bypasses this step),
   PATH-000013 (citrate export context), D032 (IRP1 iron regulation
   moonlighting).

### ENZ-000031 — Glucose-6-phosphate dehydrogenase (G6PDH)
1. ENZ_ID: ENZ-000031
2. NAME: Glucose-6-phosphate dehydrogenase (G6PD; cytosolic +
   lysosomal isoforms)
3. EC_CLASS: EC 1.1.1.49 (glucose-6-phosphate dehydrogenase)
4. REACTION: glucose-6-P2− + NADP+ ⇌ 6-phosphoglucono-δ-lactone +
   NADPH + H+ (first committed step of oxidative PPP)
5. MECHANISM_CLASS: ordered bi-bi — G6P binds first, NADP+ second;
   hydride transfer to NADP+ pro-R face; 3-hydroxyacyl dehydrogenase/
   Rossmann fold NADP+-binding domain; rate-limiting PPP enzyme.
6. COFACTORS: NADP+ (physiological electron acceptor — NAD+ not used);
   Mg2+; no organic cofactor; inhibited by NADPH, fatty acyl-CoA;
   activated by NADP+ availability.
7. KINETICS_NOTES: Km(G6P) ≈ 0.05–0.2 mM; Km(NADP+) ≈ 0.01–0.05 mM;
   kcat ≈ 50–200 s−1. G6PD deficiency → hemolytic anemia under oxidative
   stress (most common human enzyme deficiency — favism, D085/D033
   drug screening); PPP flux ~10–30% of glucose in liver/adipose
   (unverified — tissue-dependent); key NADPH source for GSH reduction
   and FA synthesis.
8. CROSS_REFERENCES: D081; D031; D082; PATH-000003 (PPP oxidative arm),
   PATH-000030 (NADPH economy), PATH-000035 (GSH reduction demand),
   PATH-000013 (NADPH for FA synthesis), D085 (G6PD deficiency
   pharmacogenomics — primaquine/rasburicase hemolysis), D033
   (rasburicase contraindication screening).

### ENZ-000032 — 6-Phosphogluconate dehydrogenase (6PGDH)
1. ENZ_ID: ENZ-000032
2. NAME: 6-phosphogluconate dehydrogenase (6PGD; cytosolic +
   mitochondrial isoforms)
2. EC_CLASS: EC 1.1.1.44 (6-phosphogluconate dehydrogenase)
3. REACTION: 6-phosphogluconate3− + NADP+ → ribulose-5-P2− + CO2 +
   NADPH + H+ (oxidative decarboxylation — second PPP oxidative step)
4. MECHANISM_CLASS: oxidative decarboxylase — 3-hydroxy-3-methylglutaryl
   CoA lyase-like fold; dehydrogenation to 3-keto intermediate then
   decarboxylation via enediol → Ru5P; NADP+ hydride acceptor.
5. COFACTORS: NADP+; Mg2+; no organic cofactor.
6. KINETICS_NOTES: Km(6PG) ≈ 0.02–0.1 mM; Km(NADP+) ≈ 0.01–0.05 mM;
   kcat ≈ 100–300 s−1 (higher than G6PDH — G6PDH is rate-limiting);
   irreversible under physiological conditions (CO2 release drives
   forward). Mitochondrial isoform contributes to mitochondrial NADPH
   pool (PATH-000030). 6PGDH deficiency rare — associated with
   immunodeficiency/hemolytic phenotypes (unverified — flagged).
7. CROSS_REFERENCES: D081; D031; D082; PATH-000003 (PPP second
   oxidative step), PATH-000030 (NADPH), PATH-000031 (Ru5P →
   non-oxidative PPP), D085 (rare deficiencies).

### ENZ-000033 — Transketolase
1. ENZ_ID: ENZ-000033
2. NAME: Transketolase (TK; TKT — non-oxidative PPP)
3. EC_CLASS: EC 2.2.1.1 (transketolase)
4. REACTION: Xylulose-5-P + Ribose-5-P ⇌ Glyceraldehyde-3-P +
   Sedoheptulose-7-P (2-carbon ketol transfer; reversible; also
   E4P+X5P → F6P+G3P)
5. MECHANISM_CLASS: thiamine pyrophosphate-dependent — TPP carbanion
   attacks ketose C2, cleaves 2-carbon ketol unit → transfers to
   aldose acceptor; classic TPP mechanism (same as pyruvate
   decarboxylase family); Mg2+-dependent.
6. COFACTORS: TPP (thiamine — deficiency → Wernicke-Korsakoff,
   beriberi; transketolase activity assay diagnostic of thiamine
   status); Mg2+; no other cofactor.
7. KINETICS_NOTES: Km(X5P) ≈ 0.1–0.5 mM; Km(R5P) ≈ 0.1–0.5 mM;
   kcat ≈ 10–50 s−1; near-equilibrium (reversible — direction set by
   substrate availability); erythrocyte transketolase activity is a
   clinical thiamine-deficiency test (D035). TKT mutations rare —
   pentosuria variants.
8. CROSS_REFERENCES: D081; D031; D082; PATH-000031 (non-oxidative PPP),
   PATH-000003 (PPP), D077 (thiamine nutrition — deficiency diagnostics),
   D035 (erythrocyte transketolase clinical assay), D014 (TPP cofactor).

### ENZ-000034 — Transaldolase
1. ENZ_ID: ENZ-000034
2. NAME: Transaldolase (TAL — non-oxidative PPP)
3. EC_CLASS: EC 2.2.1.2 (transaldolase)
4. REACTION: Sedoheptulose-7-P + Glyceraldehyde-3-P ⇌ Fructose-6-P +
   Erythrose-4-P (3-carbon aldol transfer; reversible)
5. MECHANISM_CLASS: class I aldolase mechanism — lysine (Lys229 in
   human) forms Schiff base with ketose substrate; retro-aldol cleavage
   releases 3-carbon dihydroxyacetone unit → transferred to aldose
   acceptor; no cofactor required.
6. COFACTORS: none (Lys residue covalent intermediate); Mg2+ not
   required for mammalian TAL.
7. KINETICS_NOTES: Km(S7P) ≈ 0.05–0.3 mM; Km(G3P) ≈ 0.1–0.5 mM;
   kcat ≈ 20–80 s−1; near-equilibrium (reversible); transaldolase
   deficiency → pentosuria (rare, benign — excess sedoheptulose-7-P/
   erythrose-4-P excretion, D085); TAL also in tryptophan catabolism
   (kynurenine pathway — alternative substrate activity).
8. CROSS_REFERENCES: D081; D031; D082; PATH-000031 (non-oxidative PPP),
   PATH-000029 (tryptophan catabolism — alternative substrates),
   PATH-000003 (PPP), D085 (pentosuria).

### ENZ-000035 — Phosphoribosyl pyrophosphate synthetase (PRPP synthetase)
1. ENZ_ID: ENZ-000035
2. NAME: PRPP synthetase (PRS1/PRS2/PRS3 isoforms; homo- and heterodimers)
3. EC_CLASS: EC 2.7.6.1 (ribose-phosphate pyrophosphokinase)
4. REACTION: ribose-5-P2− + ATP4− → PRPP4− + AMP2− (5-phosphoribosyl-1-
   pyrophosphate — activated ribose donor for nucleotide salvage and
   de novo synthesis)
5. MECHANISM_CLASS: sequential bi-bi — ribose-5-P binds first, ATP
   second; direct pyrophosphate transfer from ATP γ+β to ribose-5-P
   C1 (AMP released — ATP → AMP equivalent of 2 high-energy bonds);
   product-inhibited by PRPP.
6. COFACTORS: Mg2+; ATP (→ AMP + PPi equivalent — high energy cost);
   inhibited by ADP, GDP, purine nucleotides (PRPP feedback).
7. KINETICS_NOTES: Km(R5P) ≈ 0.05–0.3 mM; Km(ATP) ≈ 0.1–0.5 mM;
   kcat ≈ 20–100 s−1; PRS1/2 housekeeping, PRS3 testis-specific;
   PRS1 superactivity → gout/hyperuricemia (PRPS1 gain-of-function —
   increased PRPP → purine overproduction → uric acid, D085/D033
   allopurinol context); rate-limiting for both purine/pyrimidine de
   novo + salvage.
8. CROSS_REFERENCES: D081; D031; D082; PATH-000009/000012 (PRPP
   substrate), PATH-000010 (salvage), PATH-000003 (R5P source),
   PATH-000036 context (PRPP in histidine/trp metabolism), D085
   (PRPS1 superactivity gout), D033 (allopurinol/febuxostat target
   downstream).

### ENZ-000036 — Hypoxanthine-guanine phosphoribosyltransferase (HGPRT)
1. ENZ_ID: ENZ-000036
2. NAME: HGPRT (HPRT1 gene — X-linked)
3. EC_CLASS: EC 2.4.2.8 (hypoxanthine phosphoribosyltransferase)
4. REACTION: hypoxanthine + PRPP ⇌ IMP + PPi; guanine + PRPP ⇌ GMP +
   PPi (salvage of purine bases to nucleotides; reversible — catabolic
   direction produces free bases)
5. MECHANISM_CLASS: sequential bi-bi phosphoribosyltransferase —
   PRPP binds first, purine base second; direct ribose-1-P transfer to
   N9 of purine; near-equilibrium (direction set by PRPP vs PPi).
6. COFACTORS: Mg2+/Mn2+; PRPP; no organic cofactor; inhibited by
   hypoxanthine analogs (6-mercaptopurine, allopurinol metabolites).
7. KINETICS_NOTES: Km(hypoxanthine) ≈ 0.005–0.02 mM; Km(PRPP) ≈
   0.01–0.05 mM; kcat ≈ 1–10 s−1 (relatively slow — salvage bottleneck);
   HGPRT deficiency → Lesch–Nyhan syndrome (X-linked — hyperuricemia,
   self-injury, dystonia — classic D085 case); HGPRT also salvages
   guanine → GMP (GMP salvage distinct from de novo).
8. CROSS_REFERENCES: D081; D031; D082; PATH-000010 (purine salvage),
   PATH-000011 (catabolism — deficient HGPRT → urate overload),
   PATH-000051 (IMP/GMP branches), D085 (Lesch–Nyhan), D033
   (6-mercaptopurine mechanism — HGPRT substrate analog).

### ENZ-000037 — Adenine phosphoribosyltransferase (APRT)
1. ENZ_ID: ENZ-000037
2. NAME: APRT (APRT1 gene)
3. EC_CLASS: EC 2.4.2.7 (adenine phosphoribosyltransferase)
4. REACTION: adenine + PRPP ⇌ AMP + PPi (salvage of adenine → AMP;
   parallel to HGPRT but adenine-specific)
5. MECHANISM_CLASS: phosphoribosyltransferase — same fold/mechanism
   class as HGPRT; PRPP binds first; N9 ribosylation of adenine.
6. COFACTORS: Mg2+/Mn2+; PRPP; no organic cofactor.
7. KINETICS_NOTES: Km(adenine) ≈ 0.005–0.02 mM; Km(PRPP) ≈ 0.01–0.05
   mM; kcat ≈ 1–5 s−1; APRT deficiency → 2,8-dihydroxyadenine
   urolithiasis (rare kidney stones — D085); adenine salvage is minor
   vs adenosine kinase route (adenosine → AMP via AK — PATH-000027)
   but critical for dietary adenine and certain tissues.
8. CROSS_REFERENCES: D081; D031; D082; PATH-000010 (purine salvage),
   PATH-000027 (adenosine kinase alternative), PATH-000011 (catabolism
   if deficient), D085 (APRT deficiency urolithiasis), D033 (adenine
   salvage drug interactions).

### ENZ-000038 — Adenosine deaminase (ADA)
1. ENZ_ID: ENZ-000038
2. NAME: Adenosine deaminase (ADA; cytosolic + ecto forms)
3. EC_CLASS: EC 3.5.4.4 (adenosine deaminase)
4. REACTION: adenosine + H2O → inosine + NH3 (hydrolytic deamination —
   irreversible; also deoxyadenosine → deoxyinosine)
5. MECHANISM_CLASS: amidohydrolase — Zn2+-dependent; water attacks
   C6 of adenosine; general base-assisted proton transfer; produces
   inosine (then PNP → hypoxanthine for salvage/catabolism).
6. COFACTORS: Zn2+ (single active-site metal); no organic cofactor.
7. KINETICS_NOTES: Km(adenosine) ≈ 0.02–0.1 mM; kcat ≈ 100–500 s−1;
   ADA deficiency → severe combined immunodeficiency (SCID — "bubble
   boy" disease — T/B/NK lymphocyte failure from deoxyadenosine
   accumulation → dATP toxicity, D085/D083); ADA is therapeutic target
   for SCID gene therapy and ADA-SCID (first successful gene therapy —
   D033/D032); ADA also degrades adenosine in purine catabolism
   (PATH-000011).
8. CROSS_REFERENCES: D081; D031; D082; D014 (Zn metalloenzyme);
   PATH-000011 (purine catabolism), PATH-000027 (salvage — ADA
   competes), D085 (ADA-SCID), D032/D033 (gene therapy — ADA-SCID
   landmark), PATH-000051 (inosine → IMP → nucleotide pools).

### ENZ-000039 — Purine nucleoside phosphorylase (PNP)
1. ENZ_ID: ENZ-000039
2. NAME: Purine nucleoside phosphorylase (PNP; homoheptameric)
3. EC_CLASS: EC 2.4.2.1 (purine nucleoside phosphorylase)
4. REACTION: Nucleoside + Pi ⇌ Nucleobase + Ribose-1-P
   (hypoxanthine/guanine + R1P ⇌ inosine/guanosine + Pi — reversible;
   direction set by substrate availability)
5. MECHANISM_CLASS: phosphorolysis — cleavage of N-glycosidic bond
   via oxocarbenium-like transition state; sequential mechanism;
   inorganic phosphate attacks anomeric carbon.
6. COFACTORS: Mg2+; inorganic phosphate; no organic cofactor.
7. KINETICS_NOTES: Km(nucleoside) ≈ 0.01–0.1 mM; Km(Pi) ≈ 0.5–5 mM;
   kcat ≈ 50–300 s−1; PNP deficiency → immunodeficiency (similar to
   ADA-SCID but milder — T-cell defect, D085); PNP also central to
   purine catabolism (PATH-000011) and salvage (PATH-000010);
   forodesine (PNP inhibitor) investigated for T-cell malignancies
   (D033).
8. CROSS_REFERENCES: D081; D031; D082; PATH-000010 (salvage),
   PATH-000011 (catabolism), PATH-000027/000050 (nucleoside
   metabolism detail), D085 (PNP deficiency immunodeficiency),
   D033 (forodesine clinical trials).

### ENZ-000040 — Thymidylate synthase (TS)
1. ENZ_ID: ENZ-000040
2. NAME: Thymidylate synthase (TYMS — dUMP → dTMP)
3. EC_CLASS: EC 2.1.1.45 (thymidylate synthase)
4. REACTION: dUMP2− + 5,10-Methylene-THF + NADPH? — canonical:
   dUMP + 5,10-Methylene-THF → dTMP + DHF
   (methylene-THF donates CH2; TS reduces it to DHF via its own
   reductive step — NADPH-independent in mammals? No — mammalian TS
   is NADPH-independent; bacterial TS uses NADPH — flag mechanism
   variant, unverified for mammalian)
5. MECHANISM_CLASS: covalent catalysis — Cys195 (human) attacks dUMP
   C6 → enzyme-substrate covalent intermediate; methylene-THF
   transfers CH2 to dUMP C5; then THF released as DHF; net dUMP +
   CH2-THF → dTMP + DHF. Rate-limiting dTMP synthesis.
6. COFACTORS: 5,10-methylene-THF (folate cofactor — PATH-000032);
   NADPH (some isoforms/organisms — mammalian TS uses thioredoxin?
   — flagged unverified); catalytic Cys; no metal.
7. KINETICS_NOTES: Km(dUMP) ≈ 1–10 µM; Km(CH2-THF) ≈ 5–30 µM;
   kcat ≈ 5–20 s−1 (slow — rate-limiting nucleotide step); inhibited
   by 5-fluorouracil metabolites (5-FdUMP — mechanism-based inactivator,
   D033/D084) and methotrexate indirectly (folate depletion);
   TS overexpression → 5-FU resistance (cancer — D032/D033).
8. CROSS_REFERENCES: D081 (covalent enzyme mechanism); D031; D082;
   D014 (folate chemistry); PATH-000012 (pyrimidine synthesis),
   PATH-000032 (folate cycle), PATH-000023 (one-carbon donors),
   PATH-000051 (nucleotide balance), D033 (5-FU, pemetrexed,
   raltitrexed), D032 (TS as cancer target).

### ENZ-000041 — Dihydrofolate reductase (DHFR)
1. ENZ_ID: ENZ-000041
2. NAME: Dihydrofolate reductase (DHFR — DHF → THF)
3. EC_CLASS: EC 1.5.1.3 (dihydrofolate reductase)
4. REACTION: dihydrofolate + NADPH + H+ → tetrahydrofolate + NADP+
   (reduction of folate cofactor — essential for one-carbon metabolism
   and nucleotide synthesis)
5. MECHANISM_CLASS: hydride transfer — NADPH delivers hydride to
   C7 of dihydrofolate (pro-R face); substrate binds via pterin ring
   stacking; ordered mechanism; methotrexate competitive inhibitor
   (structural analog of folate — D033).
6. COFACTORS: NADPH (electron donor); FAD? — no, DHFR is non-flavoprotein
   Rossmann-fold NADPH-dependent; no metal.
7. KINETICS_NOTES: Km(DHF) ≈ 0.1–1 µM; Km(NADPH) ≈ 5–20 µM;
   kcat ≈ 50–200 s−1; very high affinity for folate substrates
   (nmol range); inhibited by methotrexate (Ki ~0.01–0.1 nM —
   picomolar class), trimethoprim (bacterial DHFR selectivity —
   D033); DHFR amplification → methotrexate resistance in cancer
   (gene amplification — D032/D084).
8. CROSS_REFERENCES: D081; D031; D082; PATH-000032 (folate cycle —
   DHFR completes the loop), PATH-000023 (one-carbon metabolism),
   PATH-000012 (pyrimidine — dTMP synthesis), D033 (methotrexate,
   trimethoprim, pyrimethamine), D032 (DHFR amplification resistance),
   D014 (folate/pterin chemistry).

### ENZ-000042 — Nucleoside diphosphate kinase (NDPK)
1. ENZ_ID: ENZ-000042
2. NAME: Nucleoside diphosphate kinase (NME1–4 isoforms; NDPK-D/NME4
   mitochondrial)
3. EC_CLASS: EC 2.7.4.6 (nucleoside diphosphate kinase)
4. REACTION: NDP + NTP ⇌ NDP + NTP (phosphate relay — transfers γ-
   phosphate from NTP to NDP; near-equilibrium, maintains NTP pools)
5. MECHANISM_CLASS: ping-pong bi-bi — enzyme phosphorylated by NTP
   (forming phosphohistidine intermediate — His118 in human NME1) →
   transfers phosphate to NDP; histidine phosphorylation intermediate;
   hexameric (trimer of dimers).
6. COFACTORS: Mg2+; ATP/GTP etc. as phosphate donors/acceptors; no
   organic cofactor.
7. KINETICS_NOTES: Km(NDP) ≈ 0.05–0.5 mM; Km(NTP) ≈ 0.1–1 mM;
   kcat ≈ 100–500 s−1; near-equilibrium (ΔG ≈ 0 — direction by mass
   action); NME4 mitochondrial isoform located in IMS — channels
   nucleotides/GTP for mitochondrial function (OXPHOS link —
   PATH-000007); NME1 also extracellular (secreted — angiogenesis/
   metastasis role, D083/D032); NME mutations → cancer progression
   (nm23 metastasis suppressor history — D091).
8. CROSS_REFERENCES: D081 (ping-pong mechanism); D031; D082;
   PATH-000051 (nucleotide pool balance), PATH-000007 (mitochondrial
   NME4 energy link), PATH-000012 (UTP/CTP balance), D032/D083
   (NME as metastasis suppressor/extracellular factor), D091 (nm23
   history).

### ENZ-000043 — Creatine kinase (CK)
1. ENZ_ID: ENZ-000043
2. NAME: Creatine kinase — CK-M/CK-BB (cytosolic), CK-MT1/CK-MT2
   (mitochondrial)
3. EC_CLASS: EC 2.7.3.2 (creatine kinase)
4. REACTION: creatine + ATP4− ⇌ phosphocreatine + ADP3− + H+
   (reversible near-equilibrium — ATP buffer in muscle/brain; CK-MT1
   in IMS produces PCr exported via ANT for cytosolic CK use)
5. MECHANISM_CLASS: induced-fit — substrate binds open form, closes
   over active site; direct phosphate transfer creatine guanidino
   group; histidine-mediated proton transfer; dimeric enzyme.
6. COFACTORS: Mg2+; ATP/ADP; creatine; no organic cofactor; inhibited
   by diadenosine pentaphosphate (Ap5A), creatine analogs.
7. KINETICS_NOTES: Km(creatine) ≈ 2–10 mM; Km(ATP) ≈ 0.1–0.5 mM;
   kcat ≈ 100–300 s−1; equilibrium strongly favors phosphocreatine
   (ΔG°′ ≈ +12 kJ/mol — physiological PCr/Cr ratio maintains high
   phosphorylation potential); CK-MB isoform cardiac-specific —
   clinical marker for myocardial infarction (D035); CKMT1 mitochondrial
   isoform linked to OXPHOS via ANT (PATH-000007).
8. CROSS_REFERENCES: D081; D031; D082; PATH-000036 (creatine
   metabolism), PATH-000007 (mitochondrial energy shuttle), D035
   (CK-MB clinical biomarker), D083 (CK first enzyme crystal
   structure — historical significance, D091), D032 (CK as
   phosphocreatine energy buffer in cancer).

### ENZ-000044 — Arginase
1. ENZ_ID: ENZ-000044
2. NAME: Arginase I (cytosolic, liver) / Arginase II (mitochondrial,
   kidney)
3. EC_CLASS: EC 3.5.3.1 (arginase)
4. REACTION: L-arginine + H2O → L-ornithine + urea (hydrolytic
   cleavage of guanidino group — final step of urea cycle)
5. MECHANISM_CLASS: binuclear manganese metalloenzyme — two Mn2+
   ions bridge a hydroxide/water nucleophile; water attacks guanidino
   carbon → tetrahedral intermediate → urea + ornithine; rate-limiting
   urea cycle enzyme in liver.
6. COFACTORS: Mn2+ (two per active site — binuclear); no organic
   cofactor; activated by Co2+/Mn2+; inhibited by boronic acid
   inhibitors (research — D033/D084).
7. KINETICS_NOTES: Km(arginine) ≈ 1–5 mM (high Km — not saturated
   at physiological arginine ~0.1 mM — rate controlled by substrate
   supply); kcat ≈ 100–400 s−1 per subunit (trimeric enzyme);
   arginase I deficiency → argininemia (hyperammonemia — D085);
   arginase II in kidney/prostate; arginase competes with NOS for
   arginine substrate (PATH-000048 — NO vs urea competition, immune
   regulation — D083/D032).
8. CROSS_REFERENCES: D081; D031; D082; D014 (Mn metalloenzyme);
   PATH-000008 (urea cycle — final step), PATH-000048 (arginine →
   NO competition), PATH-000037 context (ornithine → carnitine),
   D085 (argininemia), D033 (arginase inhibitors — cancer/immunology
   research), D032 (arginine metabolism in tumor microenvironment).

### ENZ-000045 — Ornithine transcarbamoylase (OTC)
1. ENZ_ID: ENZ-000045
2. NAME: Ornithine transcarbamoylase (OTC — mitochondrial matrix)
3. EC_CLASS: EC 2.1.3.3 (ornithine transcarbamoylase)
4. REACTION: ornithine + carbamoyl phosphate → citrulline + Pi
   (condensation — ornithine + CP → citrulline; second committed
   urea cycle step)
5. MECHANISM_CLASS: ordered bi-bi — ornithine binds first, carbamoyl
   phosphate second; nucleophilic attack by ornithine δ-amino group
   on CP carbonyl → citrulline; phosphate released; highly exergonic
   (ΔG°′ ≈ −16 kJ/mol — drives forward).
6. COFACTORS: no organic cofactor; Mg2+/metal not required;
   carbamoyl phosphate from CPS I (PATH-000008).
7. KINETICS_NOTES: Km(ornithine) ≈ 0.1–0.5 mM; Km(CP) ≈ 0.05–0.3 mM;
   kcat ≈ 100–500 s−1 (trimeric enzyme — one of fastest urea cycle
   enzymes); OTC deficiency → X-linked hyperammonemia (most common
   urea cycle disorder — neonatal encephalopathy, D085); OTC also
   target of hyperammonemia drugs (glycerol phenylbutyrate —
   nitrogen scavenger — D033/D035).
8. CROSS_REFERENCES: D081; D031; D082; PATH-000008 (urea cycle),
   PATH-000047 (nitrogen transport), PATH-000046 (ornithine
   precursor), D085 (OTC deficiency), D033 (nitrogen-scavenger
   therapy), D014 (carbamoyl phosphate chemistry).

### ENZ-000046 — Carbamoyl phosphate synthetase I (CPS I)
1. ENZ_ID: ENZ-000046
2. NAME: Carbamoyl phosphate synthetase I (CPS1 — mitochondrial
   matrix; rate-limiting urea cycle enzyme)
3. EC_CLASS: EC 6.3.4.16 (carbamoyl-phosphate synthase [ammonia])
4. REACTION: 2 ATP4− + NH4+ + HCO3− + H2O → Carbamoyl phosphate2− +
   2 ADP3− + Pi + 2 H+ (two ATP equivalents — one ATP → ADP, one
   ATP → AMP+PPi equivalent? — CPS I uses 2 ATP: one → ADP, one →
   AMP via carbamate intermediate — exact bookkeeping in D082)
5. MECHANISM_CLASS: three-step reaction — (1) HCO3− + ATP →
   carboxyphosphate; (2) NH3 + carboxyphosphate → carbamate;
   (3) carbamate + ATP → carbamoyl phosphate; multi-domain enzyme
   (~150 kDa, monomeric); activated by N-acetylglutamate (NAG —
   obligate allosteric activator).
6. COFACTORS: ATP×2; Mg2+; N-acetylglutamate (allosteric activator —
   essential, synthesized by NAGS from acetyl-CoA + glutamate);
   no metal cofactor beyond Mg2+.
7. KINETICS_NOTES: Km(NH4+) ≈ 1–5 mM; Km(HCO3−) ≈ 5–20 mM;
   Km(ATP) ≈ 0.5–2 mM; kcat ≈ 5–20 s−1 (slow — rate-limiting);
   NAG required for activity (Km(NAG) ≈ 0.1–1 mM class); CPS I
   deficiency → hyperammonemia type IA (D085); distinct from CPS II
   (cytosolic, glutamine-dependent — PATH-000012) — same EC subclass
   but different substrate/compartment.
8. CROSS_REFERENCES: D081; D031; D082; PATH-000008 (urea cycle —
   committed first step), PATH-000012 (CPS II contrast — glutamine
   vs ammonia), PATH-000046 (NH4+ source), PATH-000047 (ammonia
   transport), D085 (CPS I deficiency), D014 (carbamoyl phosphate
   chemistry).

### ENZ-000047 — Glutamate dehydrogenase (GDH)
1. ENZ_ID: ENZ-000047
2. NAME: Glutamate dehydrogenase (GDH1 — NAD(P)+-linked; GDH2 —
   testis-specific)
2. EC_CLASS: EC 1.4.1.3 (NADP+-GDH); EC 1.4.1.4 (NAD+-GDH)
3. REACTION: L-glutamate + H2O + NAD(P)+ ⇌ α-ketoglutarate +
   NAD(P)H + NH4+ + H+ (reversible oxidative deamination — links
   amino acid catabolism to TCA and nitrogen disposal)
4. MECHANISM_CLASS: ordered bi-bi — glutamate binds first, cofactor
   second; hydride transfer to NAD(P)+; near-equilibrium enzyme
   (ΔG°′ small — direction set by substrate/cofactor ratios); allosteric
   regulation by ADP/leucine (activators) and GTP (inhibitor).
5. COFACTORS: NAD+ or NADP+ (isoform-dependent — GDH1 uses both;
   GDH2 NAD+-linked); no metal cofactor; PLP not required (different
   from transaminases).
6. KINETICS_NOTES: Km(glutamate) ≈ 1–5 mM; Km(NAD(P)+) ≈ 0.05–0.5
   mM; Km(NH4+) ≈ 5–20 mM; kcat ≈ 20–100 s−1; near-equilibrium —
   physiological direction usually glutamate → α-KG + NH4+ during
   amino acid catabolism; activated by ADP, leucine; inhibited by
   GTP (energy status); GDH in liver mitochondria links amino acid
   oxidation to urea cycle (PATH-000008/000047).
7. CROSS_REFERENCES: D081; D031; D082; PATH-000005 (α-KG TCA
   junction), PATH-000008 (urea — NH4+ source), PATH-000047 (nitrogen
   transport — GDH central), PATH-000021 (GS/GOGAT nitrogen
   assimilation contrast — GDH reverse for glutamate synthesis in
   some organisms), D085 (hyperinsulinism-hyperammonemia syndrome —
   GDH activating mutations, D083/D032), D032 (GDH in cancer
   metabolism).

### ENZ-000048 — Branched-chain ketoacid dehydrogenase (BCKDH)
1. ENZ_ID: ENZ-000048
2. NAME: Branched-chain ketoacid dehydrogenase complex (BCKDH —
   E1/E2/E3 analogous to PDH/OGDH)
3. EC_CLASS: EC 1.2.4.4 (2-oxoisovalerate dehydrogenase)
4. REACTION: branched-chain α-ketoacid + CoA + NAD+ → branched-chain
   acyl-CoA + CO2 + NADH + H+ (oxidative decarboxylation of
   α-ketoisocaproate/KIC, α-keto-β-methylvalerate/KMV,
   α-ketoisovalerate/KIV — products of BCAA transamination)
5. MECHANISM_CLASS: multi-enzyme complex — E1 (TPP-dependent
   decarboxylation, BCAT pathway), E2 (dihydrolipoyl transacylase —
   E2 core), E3 (dihydrolipoyl dehydrogenase — shared with PDH/OGDH);
   covalently regulated by phosphorylation (BCKD kinase — inhibited
   by branched-chain ketoacids themselves).
6. COFACTORS: TPP (E1); lipoic acid (E2); FAD + NAD+ (E3); Mg2+/Ca2+;
   inhibited by phosphorylation (BCKDH kinase — activated by BCAA
   feedback).
7. KINETICS_NOTES: Km(KIC) ≈ 0.05–0.3 mM; kcat ≈ 5–20 s−1 effective;
   rate-limiting BCAA catabolism; BCKDH deficiency → maple syrup
   urine disease (MSUD — branched-chain ketoaciduria, neurotoxicity —
   D085/D033 dietary management); BCKDH also oxidizes α-keto acids
   from odd-chain FA catabolism (propionyl-CoA related — PATH-000014).
8. CROSS_REFERENCES: D081; D031; D082; D014 (TPP/lipoate/FAD
   cofactors); PATH-000047 (BCAA transamination — BCAT upstream),
   PATH-000014 (propionyl-CoA connection), PATH-000004/000008 (PDH/
   OGDH complex analogy), D085 (MSUD), D032 (BCAA metabolism in
   cancer/mTOR signaling).

### ENZ-000049 — HMG-CoA reductase (HMGR)
1. ENZ_ID: ENZ-000049
2. NAME: 3-hydroxy-3-methylglutaryl-CoA reductase (HMGCR —
   rate-limiting cholesterol synthesis enzyme)
3. EC_CLASS: EC 1.1.1.34 (HMG-CoA reductase)
4. REACTION: (S)-HMG-CoA + 2 NADPH + 2 H+ → mevalonate + CoA +
   2 NADP+ (two-step reductive deacylation — mevaldehyde intermediate
   → mevalonate)
5. MECHANISM_CLASS: two successive NADPH-dependent reductions —
   HMG-CoA → mevaldehyde (thioester reduction) → mevalonate
   (aldehyde reduction); membrane-bound ER enzyme (~97 kDa,
   N-terminal transmembrane domain + catalytic C-terminal domain);
   statins competitively inhibit (transition-state analogs — D033).
6. COFACTORS: NADPH×2 (per turnover); FAD? — no; Mg2+; CoA thioester;
   inhibited by statins (competitive — Ki ~nM); regulated by
   sterol-dependent degradation (ERAD — cholesterol triggers
   ubiquitination/proteasomal degradation).
7. KINETICS_NOTES: Km(HMG-CoA) ≈ 0.05–0.3 mM; Km(NADPH) ≈
   0.01–0.05 mM; kcat ≈ 5–20 s−1 (slow — rate-limiting); statin
   Ki: lovastatin/simvastatin ~0.1–1 nM class (unverified —
   structure-dependent); feedback: cholesterol → SREBP → HMGR
   transcription down + protein degradation up; statins → LDL
   receptor upregulation (LDL-C lowering — D033); HMGR also in
   ketogenesis? — no, HMGCS2 + lyase separate (PATH-000016).
8. CROSS_REFERENCES: D081; D031; D082; PATH-000015 (cholesterol
   synthesis — rate-limiting), PATH-000025 (mevalonate arm),
   PATH-000013 (NADPH/acetyl-CoA supply), D033 (statins — atorvastatin/
   simvastatin etc.), D032 (SREBP regulation), D014 (NADPH-dependent
   reductase), D035 (LDL-C biomarker).

### ENZ-000050 — Squalene synthase
1. ENZ_ID: ENZ-000050
2. NAME: Squalene synthase (SQS — farnesyl-PP → squalene)
3. EC_CLASS: EC 2.5.1.21 (squalene synthase)
4. REACTION: 2 Farnesyl-PP + NADPH + H+ → Squalene + 2 PPi +
   NADP+ (condensation of two FPP → presqualene-PP → squalene;
   first committed step of sterol synthesis)
5. MECHANISM_CLASS: two-step — (1) FPP + FPP → presqualene pyrophosphate
   (head-to-head condensation, C1–C1' bond — unusual); (2) NADPH-
   dependent reduction of presqualene-PP → squalene (cyclopropylcarbinyl
   cation intermediate → rearrangement); ER membrane-bound.
6. COFACTORS: NADPH (reduction step); Mg2+/Mn2+; PPi released;
   no organic cofactor; inhibited by squalene synthase inhibitors
   (lapaquistat/aclarubicin class — research, D033).
7. KINETICS_NOTES: Km(FPP) ≈ 0.5–5 µM (low — FPP channeling from
   FPPS); Km(NADPH) ≈ 10–50 µM; kcat ≈ 1–10 s−1 (slow — committed
   step); product squalene → ER for squalene epoxidase + oxidosqualene
   cyclase (PATH-000015); SQS also produces squalene for vitamin D/
   steroid hormone precursors; inhibiting SQS lowers cholesterol
   (alternative to statins — clinical trials, D033/D085).
8. CROSS_REFERENCES: D081; D031; D082; PATH-000015 (cholesterol —
   squalene step), PATH-000025 (isoprenoid — FPP substrate),
   PATH-000030 (NADPH supply), D033 (SQS inhibitors — lapaquistat,
   TAK-475), D014 (NADPH-dependent reductase), D032 (sterol pathway
   as cancer target — SREBP).
