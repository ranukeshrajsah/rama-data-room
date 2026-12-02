---
title: "Mechanism Archive — Named Reaction Mechanisms, Round 4 (Remaining Named Refs)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/05_MECHANISM_ARCHIVE/mechanisms_named_2.md
document_type: document
last_reviewed: 2026-11-25
---
# Mechanism Archive — Named Reaction Mechanisms, Round 4 (Remaining Named Refs)
- Archive ID: MECH-NAMED-2
- Authoring agent: M4 (round 4)
- Version: 0.1
- Created: 2026-11-25
- Status: draft
- ID range: MECH-000166 – MECH-000182 (continues MECH numbering)
- Companion files: `mechanisms_organic.md` (MECH-000001–030), `mechanisms_inorganic_biochem.md` (MECH-000031–060), `mechanisms_advanced.md` (MECH-000061–119), `mechanisms_named.md` (MECH-000120–165)
- Purpose: formalize the remaining named-only mechanism references flagged by agent M3 — phosphorus/sulfur olefination family (HWE, Peterson, Takai–Utimoto, Julia–Kocienski), Sandmeyer, Baeyer–Villiger, Cannizzaro, haloform, alcohol oxidation, hydride reduction, catalytic/asymmetric hydrogenation, Sharpless AD, free-radical/cationic/step-growth polymerization, and borane reagent chemistry. All records deduplicated against MECH-000001–165; variant records explicitly extend base records.
- Links to reaction records: `04_REACTION_ARCHIVE/` (RXN- ids), treatises D013/D019/D027/D037/D062/D064.







## MECHANISM RECORD FORMAT
Each record: ID · NAME · CLASSIFICATION · OVERVIEW · ELEMENTARY_STEPS
(intermediates + transition states) · KEY_FEATURES · EVIDENCE_STATUS
(established / strongly supported / computational / proposed / speculative) ·
RELATED_RXN · RELATED_MECH · REFERENCES

<!-- APPEND -->

### MECH-000166 — Horner–Wadsworth–Emmons (HWE) olefination mechanism
1. MECH_ID: MECH-000166
2. NAME: Horner–Wadsworth–Emmons reaction (phosphonate-stabilized carbanion + carbonyl → E-alkene; phosphate byproduct)
3. CLASSIFICATION: olefination; carbonyl chemistry; C=C bond formation; phosphorus chemistry
4. OVERVIEW: Deprotonation of a dialkyl phosphonate (e.g., diethyl (ethoxycarbonyl)methylphosphonate) by NaH/alkoxide gives a P-stabilized carbanion → aldol-type addition to aldehyde → oxaphosphetane-like collapse → E-alkene + dialkyl phosphate anion. The phosphonate carbanion is less nucleophilic/more stabilized than Wittig ylides → E-selective.
5. ELEMENTARY_STEPS:
   Step 1 (carbanion formation): (EtO)2P(O)–CH2–CO2Et + NaH → (EtO)2P(O)–CH(−)–CO2Et (sodiated phosphonate; P=O-stabilized, pKa ~20–25 DMSO class).
   Step 2 (aldol addition): carbanion attacks RCHO carbonyl → β-hydroxy phosphonate alkoxide (open-chain intermediate — unlike Wittig betaine, HWE proceeds through an isolable alkoxide in many cases).
   Step 3 (dehydration/elimination): intramolecular O-attack on P or E1cb-type elimination → alkene + (EtO)2PO2− salt.
   Step 4 (workup): acidic quench → E-α,β-unsaturated ester (typically >95:5 E:Z).
   Modified-HWE (Still–Gennari, MECH-family variant): bis(trifluoroethyl) phosphonates give Z-selective alkenes via a different elimination geometry — see RXN-000222.
6. KEY_FEATURES: essentially E-selective without salt effects (unlike Wittig Z-selective unstabilized ylides); phosphate byproduct is water-soluble/easily separated (better than Ph3P=O); phosphonate carbanions tolerate more functional groups; no betaine/oxaphosphetane required — mechanism is aldol-like.
7. EVIDENCE_STATUS: established; aldol-type mechanism confirmed by isolation of β-hydroxy phosphonate intermediates and KIE studies; exact elimination step (intramolecular P-attack vs E1cb) condition-dependent — flagged (debated).
8. RELATED_RXN: RXN-000223 (HWE), RXN-000065 (Wittig — mechanistic parent), RXN-000222 (Still–Gennari Z-selective variant)
9. RELATED_MECH: MECH-000019 (Wittig — oxaphosphetane contrast), MECH-000013 (aldol addition — mechanistic analog), MECH-000123 (Knoevenagel — related E-selective alkene formation), MECH-000167 (Peterson — competing olefination)
10. REFERENCES: Horner 1958; Wadsworth–Emmons 1961; Still–Gennari Z-selective modification; standard named-reaction texts.

### MECH-000167 — Peterson olefination mechanism
1. MECH_ID: MECH-000167
2. NAME: Peterson olefination (α-silyl carbanion + carbonyl → β-hydroxysilane → acid- or base-induced elimination → alkene)
3. CLASSIFICATION: olefination; carbonyl chemistry; C=C bond formation; silicon chemistry
4. OVERVIEW: α-Silyl-substituted organolithium (or α-silyl Grignard) adds to aldehyde/ketone → β-hydroxysilane → elimination of silanol/silicate gives alkene. Acidic workup favors anti elimination (E-alkene); basic workup gives syn elimination (Z-alkene) — complementary to Wittig/HWE selectivity.
5. ELEMENTARY_STEPS:
   Step 1 (carbanion formation): R3Si–CH2–Li (or –MgX) generated from silylmethyl halide + Li/Mg (or deprotonation of silane).
   Step 2 (carbonyl addition): α-silyl carbanion attacks R′CHO/R′2CO → β-hydroxysilane (lithium alkoxide intermediate; six-membered chelated TS for stereocontrol).
   Step 3a (acidic elimination): H+/F− promotes anti-periplanar elimination of silanol → E-alkene (trans).
   Step 3b (basic elimination): alkoxide/base promotes syn elimination of silanolate → Z-alkene (cis) via β-siloxy carbanion or Peterson syn pathway.
   Two-step variant: preformed β-hydroxysilane isolated then treated with acid or base — stereochemistry fully switchable.
6. KEY_FEATURES: workup controls alkene geometry (acid → E, base → Z) — unique among olefinations; silicon byproduct is siloxane/silanol (easy removal); α-silyl organometallics less stable than Wittig ylides but more selective for aldehydes; less common than HWE/Wittig industrially.
7. EVIDENCE_STATUS: established; anti vs syn elimination pathways confirmed by stereochemical studies of β-hydroxysilanes; exact base-elimination mechanism (E2cb vs fragmentation) debated for some substrates — flagged (debated).
8. RELATED_RXN: RXN-000220 (Peterson olefination)
9. RELATED_MECH: MECH-000019 (Wittig — competing olefination), MECH-000166 (HWE — same carbonyl-addition logic), MECH-000001/MECH-000004 (SN2/E2 elimination analogs for the elimination step), MECH-000017/MECH-000018 (organometallic reagent formation/addition)
10. REFERENCES: Peterson 1968; β-hydroxysilane elimination reviews; silicon chemistry texts.

### MECH-000168 — Takai–Utimoto olefination mechanism
1. MECH_ID: MECH-000168
2. NAME: Takai–Utimoto olefination (CrCl2/CHI3 or CrCl2/CHI3/LiI → alkenylchromium → carbonyl → Z-alkene)
3. CLASSIFICATION: olefination; organochromium chemistry; C=C bond formation; stereoselective
4. OVERVIEW: CrCl2 + CHI3 (or CHI3-derived species) generates a (Z)- or (E)-configured alkenylchromium reagent → adds to aldehyde → β-hydroxyalkylchromium → elimination → Z-selective allylic alcohol products. Modified version uses iodoform + CrCl2 for (Z)-selective olefination of aldehydes.
5. ELEMENTARY_STEPS:
   Step 1 (alkenylchromium formation): CrCl2 + CHI3 (in THF, often with LiI additive) → (Z)-1-iodoalkenylchromium or alkenyl dichromium species (mechanism proposed via Cr(III)/Cr(II) redox and carbenoid chemistry — partially debated).
   Step 2 (carbonyl addition): alkenylchromium adds to RCHO → β-hydroxyalkylchromium alkoxide.
   Step 3 (elimination/protonation): workup → allylic alcohol with Z geometry retained.
   Mechanism debate: (Z)-selective formation attributed to chelated six-membered TS or radical anion pathway — see EVIDENCE_STATUS.
6. KEY_FEATURES: Z-selective olefination complementary to HWE E-selectivity; works on aldehydes (not ketones typically); chromium byproducts less toxic than Sn (Stork–Danheiser uses Sn); reagent preparation sensitive to moisture/oxygen.
7. EVIDENCE_STATUS: reaction established; alkenylchromium intermediate supported by NMR/labeling; precise formation mechanism (carbenoid vs radical vs organometallic) debated — flagged (debated).
8. RELATED_RXN: RXN-000221 (Takai–Utimoto olefination)
9. RELATED_MECH: MECH-000018 (Grignard addition — organometallic carbonyl addition analog), MECH-000116 (oxidative addition/redox framework for Cr), MECH-000166 (HWE — Z vs E selectivity contrast), MECH-000167 (Peterson — alternative Z-selective route)
10. REFERENCES: Takai 1986/1990; Utimoto chromium chemistry; Takai olefination reviews.

### MECH-000169 — Julia–Kocienski olefination mechanism
1. MECH_ID: MECH-000169
2. NAME: Julia–Kocienski olefination (heteroaryl sulfone carbanion + aldehyde → β-hydroxy sulfone → reductive elimination → alkene)
3. CLASSIFICATION: olefination; sulfur chemistry; C=C bond formation; reductive elimination
4. OVERVIEW: 1,1-Bis(heteroaryl) sulfone (e.g., benzothiazol-2-yl or pyridyl sulfones) carbanion adds to aldehyde → β-hydroxy sulfone → reductive elimination (SmI2 or Na/Hg) removes SO2 + heteroaryl group → alkene with defined E/Z geometry from sulfone stereochemistry.
5. ELEMENTARY_STEPS:
   Step 1 (carbanion formation): (BT or pyridyl)2SO2–CHR deprotonated by BuLi/LHMDS → stabilized sulfone carbanion.
   Step 2 (aldol addition): carbanion attacks R′CHO → β-hydroxy sulfone (lithium alkoxide; chelated TS sets relative stereochemistry).
   Step 3 (reductive elimination): SmI2 (Julia–Kocienski) or Na/Hg (Julia–Lythgoe) reduces sulfone → radical/radical anion → SO2 extrusion → alkene.
   Stereochemistry: E/Z geometry of alkene determined by anti/syn elimination geometry of β-hydroxy sulfone precursor — sulfone is configurationally stable until elimination.
6. KEY_FEATURES: two-step (Julia–Lythgoe) or modified one-pot (Julia–Kocienski) variant; benzothiazolyl sulfones (Kocienski) eliminate more reliably than phenylsulfones; high E-selectivity typical; sulfone precursor can be made enantiopure → stereospecific olefination; less atom-economical than Wittig but highly reliable for complex substrates.
7. EVIDENCE_STATUS: established; reductive-elimination mechanism confirmed by SmI2 radical studies; exact radical anion vs concerted fragmentation debated — flagged (debated).
8. RELATED_RXN: RXN-000219 (Julia–Kocienski), RXN-000218 (Ramberg–Backlund — mechanistic cousin per MECH-000146)
9. RELATED_MECH: MECH-000146 (Ramberg–Backlund — episulfone/SO2 extrusion analog), MECH-000019 (Wittig — competing olefination), MECH-000166 (HWE — E-selective alternative), MECH-000013 (aldol — first two steps identical logic)
10. REFERENCES: Julia 1973/1980; Kocienski modifications; sulfone-to-alkene reviews.

### MECH-000170 — Sandmeyer reaction mechanism
1. MECH_ID: MECH-000170
2. NAME: Sandmeyer reaction (aryl diazonium salt + Cu(I) halide → aryl halide; Gattermann variant uses Cu powder/HX)
3. CLASSIFICATION: aryl functionalization; radical substitution; diazonium chemistry; copper catalysis
4. OVERVIEW: Diazonium salt ArN2+ + CuCl/CuBr/CuCN → aryl halide/nitrile via aryl radical intermediate; Cu(I) donates electron to diazonium → N2 extrusion → aryl radical → halogen abstraction from Cu(II)-X2. Radical chain or non-chain mechanism debated.
5. ELEMENTARY_STEPS:
   Step 1 (diazonium formation, prerequisite): ArNH2 + NaNO2/HX → ArN2+ X− (cold, 0–5 °C).
   Step 2 (Cu(I) reduction): ArN2+ + CuX → ArN2· + CuX2 (electron transfer; or concerted inner-sphere).
   Step 3 (N2 extrusion): ArN2· → Ar· + N2 (fast, ~10^10 s−1 class).
   Step 4 (halogen transfer): Ar· + X− (or CuX2) → ArX + CuX (radical recombination or atom transfer).
   Mechanism debate: radical-chain (arX abstracts X from CuX2, regenerating Ar·) vs non-chain (Ar· + CuX2 → ArX + CuX single electron transfer) — both supported in different conditions; see EVIDENCE_STATUS.
6. KEY_FEATURES: replaces NH2 with Cl/Br/CN (not F/I — use Balz–Schiemann/Hunsdiecker); diazonium is the leaving group (N2) making it superbly activated; Cu(I) is catalyst/reductant (often stoichiometric Cu powder in Gattermann variant); aryl radical intermediate allows ipso substitution without rearrangement.
7. EVIDENCE_STATUS: reaction established since 1884; radical intermediate confirmed by trapping and isotope studies; chain-vs-non-chain mechanism debated — flagged (debated); computational studies support non-chain inner-sphere for many conditions.
8. RELATED_RXN: RXN-000079 (Sandmeyer → chlorobenzene); Balz–Schiemann (fluorination variant); Gattermann reaction (Cu/HX variant); Meerwein arylation (aryl radical addition to alkene)
9. RELATED_MECH: MECH-000006 (radical halogenation — chain mechanism parallel), MECH-000085 (Barton decarboxylation — radical generation analog), MECH-000086 (Hunsdiecker — radical halogenation of carboxylates), MECH-000008/000009 (EAS σ-complex — diazonium chemistry precursor)
10. REFERENCES: Sandmeyer 1884; Gattermann 1890; Meerwein reviews; Pschorr synthesis applications.

### MECH-000171 — Baeyer–Villiger oxidation mechanism
1. MECH_ID: MECH-000171
2. NAME: Baeyer–Villiger oxidation (ketone + peracid → ester via Criegee intermediate; migratory aptitude H > 3° > 2° > 1° > phenyl > methyl)
3. CLASSIFICATION: oxidation; peracid chemistry; C–C bond migration; ester/lactone synthesis
4. OVERVIEW: Peracid (mCPBA, peracetic acid) adds to ketone carbonyl → Criegee tetrahedral intermediate → concerted migration of adjacent group to peracid oxygen with O–O cleavage → ester (or lactone for cyclic ketones). Regioselectivity determined by migratory aptitude.
5. ELEMENTARY_STEPS:
   Step 1 (nucleophilic addition): peracid R′CO3H adds to ketone C=O → Criegee intermediate (tetrahedral, –O–C(=O)R′ and –O–OH substituents).
   Step 2 (concerted migration/elimination): one α-substituent migrates from carbonyl C to terminal peracid O with simultaneous O–O bond cleavage and proton transfer → ester R–C(=O)–O–CHR′ (or lactone for cyclic ketone → ring expansion by one O).
   Stereochemistry: migration occurs with retention of configuration at migrating carbon (concerted, no carbocation); migratory aptitude: H > 3° alkyl > 2° > 1° > phenyl/vinyl > methyl (electronic + steric factors).
   For unsymmetrical ketones: more substituted/more electron-rich group migrates preferentially.
6. KEY_FEATURES: inserts O adjacent to carbonyl — lactones from cyclic ketones used for ring expansion (cyclobutanone → γ-butyrolactone); retention of stereochemistry diagnostic of concerted mechanism; peracid is stoichiometric oxidant (not catalytic unless with H2O2 regeneration); competing epoxidation of alkenes possible.
7. EVIDENCE_STATUS: established; Criegee intermediate isolated in some cases; concerted migration confirmed by retention of configuration and KIE; migratory aptitude trends well-documented — some substrate-dependent exceptions flagged (debated).
8. RELATED_RXN: RXN-000074 (BV of cyclohexanone → ε-caprolactone); RXN-000187/000188/000189 (peracid oxidations — epoxidation vs BV competition)
9. RELATED_MECH: MECH-000087 (Criegee oxidation — name origin but different reaction: alkene ozonolysis rearrangement; do not confuse), MECH-000067 (peracid epoxidation — competing peracid chemistry), MECH-000020 (Diels–Alder — concerted migration analog), MECH-000080 (pinacol rearrangement — 1,2-shift analog)
10. REFERENCES: Baeyer–Villiger 1899; Criegee intermediate work; migratory aptitude reviews; ring-expansion applications.

### MECH-000172 — Cannizzaro reaction mechanism
1. MECH_ID: MECH-000172
2. NAME: Cannizzaro reaction (aldehyde without α-hydrogens + concentrated base → alcohol + carboxylate; disproportionation; crossed variant)
3. CLASSIFICATION: carbonyl chemistry; disproportionation; redox; nucleophilic acyl substitution
4. OVERVIEW: Non-enolizable aldehydes (formaldehyde, benzaldehyde, etc.) undergo bimolecular hydride transfer in strong base → one molecule reduced to alcohol, one oxidized to carboxylate. Mechanism: OH− adds to carbonyl → tetrahedral alkoxide → hydride transfer to second aldehyde via six-membered cyclic TS.
5. ELEMENTARY_STEPS:
   Step 1 (nucleophilic addition): OH− adds to RCHO → tetrahedral alkoxide RCH(OH)O− (geminal diolate).
   Step 2 (hydride transfer): alkoxide attacks second aldehyde R′CHO carbonyl via six-membered cyclic TS → transfers hydride (H− equivalent) → R′CH2O− alkoxide + RCO2− carboxylate.
   Step 3 (proton transfers): alkoxide protonated by water/alcohol → R′CH2OH; carboxylate stays as salt (or acidified on workup → RCO2H).
   Variants: crossed Cannizzaro (HCHO + ArCHO — formaldehyde preferentially oxidized due to higher electrophilicity); intramolecular (glyoxal → glycolate); Meerwein–Ponndorf–Verley analog (MECH-000088) is related hydride transfer but uses metal alkoxides.
6. KEY_FEATURES: only aldehydes lacking α-H undergo clean Cannizzaro (enolizable aldehydes go aldol instead); rate-determining step is hydride transfer (second-order in aldehyde); formaldehyde reacts fastest (most electrophilic); industrial relevance for benzyl alcohol/benzoate production.
7. EVIDENCE_STATUS: established; cyclic TS hydride transfer confirmed by KIE (primary KIE ~5–7 for aldehydic H/D) and stereochemical studies; concerted vs stepwise (radical anion intermediate) debated for some substrates — flagged (debated).
8. RELATED_RXN: RXN-000073 (Cannizzaro of formaldehyde)
9. RELATED_MECH: MECH-000088 (MPV reduction — metal alkoxide hydride transfer analog), MECH-000089 (transfer hydrogenation — donor/acceptor hydride transfer), MECH-000013 (aldol — competing pathway for enolizable aldehydes), MECH-000024 (acyl substitution — carboxylate formation step)
10. REFERENCES: Cannizzaro 1853; crossed Cannizzaro reviews; benzaldehyde disproportionation industrial process.

### MECH-000173 — Haloform reaction mechanism
1. MECH_ID: MECH-000173
2. NAME: Haloform reaction (methyl ketone or acetaldehyde + X2/OH− → CHX3 + carboxylate; iodoform test diagnostic for CH3CO–)
3. CLASSIFICATION: oxidation; halogenation; C–C bond cleavage; carbonyl chemistry
4. OVERVIEW: Methyl ketones (or ethanol/acetaldehyde) undergo exhaustive α-halogenation then OH− attacks carbonyl → tetrahedral intermediate → C–C cleavage → CHX3 (chloroform/bromoform/iodoform) + carboxylate. Three successive halogenations required before cleavage.
5. ELEMENTARY_STEPS:
   Step 1 (α-halogenation): X2 + OH− → X− + HOX → enolate of methyl ketone attacks X2 → α-halo ketone; repeats 3× → CX3–CO–R trihalogenated ketone.
   Step 2 (OH− addition): hydroxide adds to carbonyl → tetrahedral alkoxide.
   Step 3 (C–C cleavage): alkoxide collapses → carboxylate RCO2− + CX3− carbanion → protonation → CHX3.
   Regioselectivity: only methyl ketones (CH3–CO–) or acetaldehyde/ethanol give positive iodoform test; methylene/methine α-positions halt at mono/di-halogenation (steric + acidity effects).
   Mechanism: each halogenation generates HX which is neutralized by base; overall consumes 3 X2 + 4 OH− per ketone.
6. KEY_FEATURES: iodoform test (yellow CHI3 precipitate) diagnostic for methyl ketones/ethanol/acetaldehyde; trihalomethyl group is superb leaving group due to halogen stabilization of carbanion; reaction stops at cleavage — cannot be used for partial halogenation.
7. EVIDENCE_STATUS: established; mechanism confirmed by isolation of trihaloketone intermediates and kinetic studies; halogenation step can proceed via enolate (base) or direct halonium (acid) — base conditions standard — mechanism details well-established.
8. RELATED_RXN: RXN-000078 (haloform reaction — iodoform test)
9. RELATED_MECH: MECH-000006 (radical halogenation — contrast: ionic enolate halogenation here), MECH-000014 (aldol condensation — enolate chemistry parallel), MECH-000024 (acyl substitution — carboxylate formation), MECH-000172 (Cannizzaro — carbonyl cleavage via tetrahedral intermediate analog)
10. REFERENCES: Liebig 1822 (chloroform); iodoform test reviews; haloform reaction mechanism studies.

### MECH-000174 — Alcohol oxidation family mechanism (chromium, Swern, Dess–Martin, TEMPO/TPAP)
1. MECH_ID: MECH-000174
2. NAME: Alcohol oxidation family (PCC/Jones Cr(VI); Swern DMSO/(COCl)2/Et3N; Dess–Martin periodinane; TEMPO/bleach or TPAP — primary → aldehyde or acid, secondary → ketone)
3. CLASSIFICATION: oxidation; alcohol chemistry; carbonyl synthesis; mechanism family
4. OVERVIEW: Multiple reagent systems oxidize alcohols via distinct mechanisms: Cr(VI) ester → α-hydride elimination; Swern activates DMSO as electrophile → alkoxysulfonium → deprotonation; Dess–Martin hypervalent iodine; TEMPO nitroxyl radical H-abstraction. All converge on C–H bond cleavage α to oxygen + O–H deprotonation.
5. ELEMENTARY_STEPS:
   Cr(VI) pathway (PCC/Jones): alcohol O attacks Cr(VI) → chromate ester R–O–CrO3H → α-C–H proton transfer to Cr–O (concerted or stepwise) → Cr(IV) + aldehyde/ketone.
   Swern pathway: (COCl)2 activates DMSO → chlorodimethylsulfonium → alcohol O attacks → alkoxysulfonium salt → Et3N deprotonates α-C → ylide-like collapse → aldehyde + dimethyl sulfide + Et3N·HCl.
   Dess–Martin pathway: periodinane (hypervalent I) alcohol adduct → reductive elimination of I–O → aldehyde + reduced periodinane (IBX byproduct).
   TEMPO pathway: TEMPO radical abstracts H from α-C of alkoxide → nitroxyl radical + carbonyl; co-oxidant (NaOCl, Oxone, electrochemical) reoxidizes reduced TEMPO.
   Primary alcohol over-oxidation: aldehyde → hydrate → further oxidation → carboxylic acid (Jones aqueous; PCC anhydrous stops at aldehyde).
6. KEY_FEATURES: PCC stops at aldehyde (anhydrous); Jones/CrO3/H2SO4 goes to acid; Swern mild (no metal, works on sensitive substrates); Dess–Martin neutral, very mild; TEMPO catalytic, greenest option; all require α-C–H (tertiary alcohols not oxidized by these).
7. EVIDENCE_STATUS: established for all four families; Cr(VI) mechanism well-characterized (ester + hydride transfer); Swern mechanism confirmed by NMR intermediates; TEMPO H-abstraction mechanism strongly supported; minor mechanistic debates for DMP hypervalent iodine transition state — flagged (debated) where noted.
8. RELATED_RXN: RXN-000075 (PCC oxidation), RXN-000076 (primary → acid), RXN-000086 (alcohol dehydrogenase — enzymatic analog); Swern/DMP/TEMPO records in RXN files
9. RELATED_MECH: MECH-000049 (dehydrogenase — enzymatic hydride transfer analog), MECH-000088 (MPV — metal alkoxide hydride transfer), MECH-000173 (haloform — α-halogenation of carbonyls), MECH-000175 (hydride reduction — reverse direction)
10. REFERENCES: Swern 1978; Dess–Martin 1983/1991; TEMPO oxidation reviews (Anelli); PCC Corey–Suggs 1975.

### MECH-000175 — Hydride reduction family mechanism (NaBH4, LiAlH4, NaBH3CN, DIBAL, boranes)
1. MECH_ID: MECH-000175
2. NAME: Hydride reduction family (NaBH4 selective for aldehydes/ketones; LiAlH4 esters/amides/nitriles/carboxylic acids; NaBH3CN imines/enamines; DIBAL esters→aldehydes; borane–THF carboxylic acids/ketones)
3. CLASSIFICATION: reduction; hydride transfer; carbonyl chemistry; mechanism family
4. OVERVIEW: Complex metal hydrides deliver H− to carbonyl carbon → tetrahedral alkoxide → protonation on workup → alcohol. Selectivity controlled by hydride nucleophilicity/basicity and workup conditions; borane reduces via hydroboration-type mechanism for some substrates.
5. ELEMENTARY_STEPS:
   NaBH4 pathway: BH4− (or AlH4− analog) transfers hydride to C=O carbon → alkoxide coordinated to B/Al → second hydride transfer → diborane/alanate byproduct → workup protonates alkoxide.
   LiAlH4 pathway: AlH4− more reactive/basic → reduces esters (two hydride additions + elimination → aldehyde intermediate → third hydride → alcohol), amides → amines, nitriles → primary amines, carboxylic acids → alcohols.
   NaBH3CN pathway: weaker hydride donor, stable at pH ~3–4 → selective for iminium/enamine (reductive amination) without reducing aldehydes/ketones directly.
   DIBAL pathway: i-Bu2AlH at −78 °C → ester → aldehyde (partial reduction, controlled workup); at higher T/rt → alcohol.
   Borane pathway: BH3·THF adds to carboxylic acid O first (fast) → acyloxyborane → reduces to alcohol; chemoselective for COOH over ketones/esters.
6. KEY_FEATURES: NaBH4 mild, alcohol-soluble, stops at alcohol; LiAlH4 powerful but moisture-sensitive, reduces almost all carbonyls + nitriles + amides; NaBH3CN for reductive aminations (Borch); DIBAL for controlled ester→aldehyde; borane chemoselective COOH>ester>ketone; stereochemistry often substrate-controlled (Felkin-Anh/Cram chelate).
7. EVIDENCE_STATUS: established; hydride-transfer mechanism confirmed by KIE and product labeling; borane reduction mechanism (hydroboration vs direct hydride) debated for carboxylic acids — flagged (debated).
8. RELATED_RXN: RXN-000077 (NaBH4 aldehyde reduction); LiAlH4/DIBAL/borane records in RXN files; RXN-000053/000054 (catalytic hydrogenation — alternative reduction method)
9. RELATED_MECH: MECH-000088 (MPV — metal alkoxide hydride transfer analog), MECH-000089 (transfer hydrogenation — donor/acceptor hydride transfer), MECH-000174 (alcohol oxidation — reverse direction), MECH-000049 (NADH dehydrogenase — enzymatic hydride transfer)
10. REFERENCES: Brown hydroboration Nobel 1979; Brown NaBH4/LiAlH4 reviews; Borch reductive amination 1971; DIBAL mechanism studies.

### MECH-000176 — Catalytic hydrogenation mechanism
1. MECH_ID: MECH-000176
2. NAME: Catalytic hydrogenation (H2 + alkene/alkyne/arene/C=O on heterogeneous metal surface — Pt, Pd, Ni, Ru; or homogeneous metal complexes — Wilkinson's catalyst, Crabtree)
3. CLASSIFICATION: reduction; heterogeneous catalysis; organometallic catalysis; surface chemistry
4. OVERVIEW: H2 dissociates on metal surface (heterogeneous) or oxidatively adds to metal complex (homogeneous) → two hydrogens transferred to adsorbed substrate → product desorbs. Syn addition on surface; chemoselectivity controlled by catalyst/poison/conditions.
5. ELEMENTARY_STEPS:
   Heterogeneous pathway: H2(g) → 2H* (dissociative adsorption on metal surface); alkene π-complexes/adsorbs → sequential H* transfer to both carbons (syn) → alkane desorbs.
   Homogeneous pathway (Wilkinson's RhCl(PPh3)3): RhCl(PPh3)3 + alkene → Rh(alkyl)(H)(PPh3)2 → reductive elimination → alkane + RhCl(PPh3)2 → H2 oxidative addition → dihydride → reductive elimination of alkane → regenerate.
   Crabtree catalyst (Ir): cationic Ir complex, faster for hindered alkenes; mechanism via Ir(III) dihydride.
   Syn stereochemistry: both H added from same face (surface adsorption); trans alkenes → racemic/meso products depending on symmetry.
   Selectivity: Lindlar catalyst (Pd/CaCO3/Pb) stops at cis-alkene for alkynes; poisoned Pd (S, quinoline) for partial reduction; Wilkinson selective for terminal/1,2-disubstituted alkenes over hindered.
6. KEY_FEATURES: heterogeneous = industrial workhorse (margarine, ammonia synthesis analog); homogeneous = precise selectivity for complex molecules; syn addition diagnostic; poisons (S, P) tune selectivity; pressure/temperature control rate and selectivity; C=O hydrogenation needs more active catalysts (Ru, Rh) than C=C.
7. EVIDENCE_STATUS: established; surface mechanism confirmed by isotope labeling and kinetics; homogeneous mechanism well-characterized by NMR/kinetics; detailed surface site dynamics computational — computational studies ongoing.
8. RELATED_RXN: RXN-000053 (ethene hydrogenation), RXN-000054 (Lindlar — alkyne partial), RXN-000248/249 (polymer hydrogenation context); Noyori asymmetric hydrogenation RXN
9. RELATED_MECH: MECH-000034 (Haber–Bosch — surface H2 activation analog), MECH-000116 (oxidative addition — homogeneous H2 activation), MECH-000115 (β-hydride elimination — microscopic reverse of insertion), MECH-000102 (migratory insertion — alkene insertion into M–H), MECH-000175 (hydride reduction — stoichiometric alternative)
10. REFERENCES: Sabatier hydrogenation; Wilkinson 1965; Crabtree 1979; Lindlar catalyst reviews; industrial hydrogenation texts.

### MECH-000177 — Asymmetric hydrogenation mechanism (Knowles–Noyori; Rh/DIPAMP, Ru/BINAP, Noyori transfer)
1. MECH_ID: MECH-000177
2. NAME: Asymmetric hydrogenation (chiral phosphine-metal complexes — Knowles Rh/DIPAMP for dehydroamino acids, Noyori Ru/BINAP for ketones; Nobel 2001 Knowles & Noyori)
3. CLASSIFICATION: asymmetric catalysis; hydrogenation; organometallic; stereoselective reduction
4. OVERVIEW: Chiral bisphosphine ligand creates chiral metal center → prochiral substrate coordinates preferentially in one face → migratory insertion + reductive elimination delivers H2 enantioselectively. Two mechanisms: Rh (inner-sphere, olefin) and Ru (outer-sphere bifunctional, Noyori ketone).
5. ELEMENTARY_STEPS:
   Rh/DIPAMP pathway (Knowles): Rh(I)–DIPAMP + H2 → Rh(III) dihydride → dehydroamino acid substrate coordinates via C=C and amide C=O → migratory insertion of alkene into Rh–H → second hydride transfer → reductive elimination → chiral amino acid derivative.
   Ru/BINAP pathway (Noyori): Ru(II)–BINAP + H2 → Ru hydride → ketone coordinates via C=O → outer-sphere mechanism: Ru–H delivers hydride while ligand NH protonates alkoxide via six-membered pericyclic-like TS → chiral alcohol + regenerate.
   Mechanism distinction: Rh = inner-sphere (substrate binds to metal); Ru = outer-sphere (bifunctional ligand, substrate not directly bound to Ru during H transfer) — Noyori's key insight.
   Stereocontrol: chiral ligand creates diastereomeric TSs → one enantiomer of product favored (ΔΔG‡ typically 10–25 kJ/mol for >95% ee).
6. KEY_FEATURES: >99% ee typical for dehydroamino acids (Knowles) and aryl ketones (Noyori); industrial scale for L-DOPA (Knowles, Monsanto) and (S)-BINOL-type alcohols; ligand design (DIPAMP, BINAP, DuPhos, Josiphos) tunes substrate scope; Noyori transfer hydrogenation (Hantzsch ester) is metal-free variant (MECH-000089).
7. EVIDENCE_STATUS: established; mechanism confirmed by NMR of catalyst-substrate adducts, KIE studies, and computational models; Rh inner-sphere vs Ru outer-sphere distinction well-supported; some substrate-dependent variations flagged (debated).
8. RELATED_RXN: Noyori asymmetric hydrogenation RXN; dehydroamino acid hydrogenation RXN; transfer hydrogenation RXN
9. RELATED_MECH: MECH-000176 (catalytic hydrogenation — achiral parent), MECH-000089 (transfer hydrogenation — Noyori's metal-free variant), MECH-000116 (oxidative addition — H2 activation step), MECH-000102 (migratory insertion — Rh pathway), MECH-000115 (β-hydride elimination — microscopic reverse)
10. REFERENCES: Knowles & Noyori Nobel lectures 2001; Knowles DIPAMP L-DOPA synthesis; Noyori BINAP reviews; asymmetric hydrogenation reviews.

### MECH-000178 — Sharpless asymmetric dihydroxylation (AD) mechanism
1. MECH_ID: MECH-000178
2. NAME: Sharpless asymmetric dihydroxylation (OsO4 + chiral cinchona alkaloid ligand (DHQ)2-PHAL or (DHQD)2-PHAL + NMO/K3Fe(CN)6 → chiral vicinal diol; AD-mix)
3. CLASSIFICATION: asymmetric catalysis; dihydroxylation; osmium chemistry; stereoselective oxidation
4. OVERVIEW: Chiral cinchona alkaloid ligands (dihydroquinine/dihydroquinidine PHAL dimers) complex OsO4 → chiral osmium(VIII) catalyst → syn dihydroxylation of alkene face-selectively → vicinal diol with high ee; NMO or K3Fe(CN)6 reoxidizes Os(VI) to Os(VIII) catalytically.
5. ELEMENTARY_STEPS:
   Step 1 (ligand binding): OsO4 coordinates chiral ligand (DHQ)2-PHAL or (DHQD)2-PHAL → chiral Os(VIII) complex.
   Step 2 (cycloaddition): alkene π-bond adds to Os=O via [3+2] cycloaddition → osmate ester (cyclic Os(VI) intermediate).
   Step 3 (hydrolysis): water/oxidant cleaves osmate ester → vicinal diol + Os(VI).
   Step 4 (reoxidation): NMO (AD-mix-α/β) or K3Fe(CN)6 reoxidizes Os(VI) → Os(VIII) → catalytic cycle.
   Stereocontrol: chiral ligand creates asymmetric pocket → one face of alkene preferentially dihydroxylated → enantiomerically enriched diol (>95% ee typical for many alkenes).
   Ligand mnemonic: (DHQD)2-PHAL = AD-mix-β gives one enantiomer; (DHQ)2-PHAL = AD-mix-α gives opposite (Sharpless mnemonic).
6. KEY_FEATURES: catalytic OsO4 (1–4 mol%) — expensive metal used catalytically; chiral ligand accelerates and directs; syn dihydroxylation always (both OH same face); broad substrate scope (terminal, internal, cyclic alkenes); complementary to Sharpless epoxidation (AE, MECH-000068) — different product (diol vs epoxide).
7. EVIDENCE_STATUS: established; mechanism confirmed by osmate ester isolation, KIE, and computational studies; ligand-alkene binding model debated (π-stacking vs H-bonding vs steric shielding) — flagged (debated).
8. RELATED_RXN: RXN-000189 (Sharpless AD); RXN-000188 (Sharpless AE — companion); syn-dihydroxylation RXN records
9. RELATED_MECH: MECH-000068 (Sharpless epoxidation — same ligand family, different oxidation), MECH-000020 (Diels–Alder — pericyclic cycloaddition analog for osmate formation), MECH-000030 (ozonolysis — oxidative cleavage contrast), MECH-000067 (peracid epoxidation — alternative oxidation of alkenes)
10. REFERENCES: Sharpless 1992 JACS; Sharpless AD-mix reviews; Nobel 2001 lecture; osmium tetroxide chemistry texts.

### MECH-000179 — Free-radical polymerization mechanism
1. MECH_ID: MECH-000179
2. NAME: Free-radical polymerization (initiation → propagation → termination; chain-growth via radical intermediates)
3. CLASSIFICATION: polymerization; radical chain; chain-growth; mechanism family
4. OVERVIEW: Radical initiator (peroxide, AIBN, light) generates radicals → adds to monomer double bond → propagating chain radical → termination by combination/disproportionation/chain transfer. Classical chain-growth mechanism for vinyl monomers.
5. ELEMENTARY_STEPS:
   Step 1 (initiation): initiator I–I → 2I· (thermal/photolytic); I· + CH2=CHR → I–CH2–CHR· (chain radical).
   Step 2 (propagation): chain radical adds to monomer → new radical at chain end; repeats thousands of times (kinetic chain length ν = Rp/Ri ~ 10^3–10^5).
   Step 3 (termination): two chain radicals combine (combination → single chain) or disproportionate (H transfer → two chains, one saturated one unsaturated); chain transfer to solvent/monomer/chain-transfer agent also possible.
   Kinetics: rate Rp = kp [M] (f kd [I]/kt)^(1/2) — half-order in initiator; steady-state radical concentration; autoacceleration (Trommsdorff/Norrish–Trommsdorff effect) at high conversion due to viscosity reducing termination rate.
   Head-to-head vs head-to-tail: monomer orientation gives head-to-tail preference (steric) but head-to-head defects occur.
6. KEY_FEATURES: broad monomer scope (styrenics, acrylates, vinyl chloride); broad dispersity (Đ ~1.5–2+) without control; industrial workhorse (PE, PVC, PS, PMMA); oxygen inhibition (radical scavenger); autoacceleration can cause runaway; no living character (irreversible termination).
7. EVIDENCE_STATUS: established; chain mechanism confirmed by kinetics, EPR radical detection, and product analysis; termination mode ratios substrate-dependent.
8. RELATED_RXN: RXN-000244 (FRP); RXN-000245 (anionic — living contrast); RXN-000246 (cationic — ionic contrast); RXN-000247 (coordination); RXN-000250/251/252 (ATRP/RAFT/NMP — controlled variants)
9. RELATED_MECH: MECH-000006 (radical halogenation — same chain mechanism for small molecules), MECH-000096 (GTP — controlled variant), MECH-000097/98/156 (ATRP/RAFT/NMP — controlled radical polymerizations building on this), MECH-000100 (metallocene — coordination contrast), MECH-000099 (anionic — ionic contrast)
10. REFERENCES: Flory polymerization kinetics; Mayo chain transfer; industrial polymer chemistry texts (Odian).

### MECH-000180 — Cationic polymerization mechanism
1. MECH_ID: MECH-000180
2. NAME: Cationic polymerization (proton/Lewis acid initiation → carbocation chain end → propagation; termination by β-H elimination, chain transfer, or nucleophile)
3. CLASSIFICATION: polymerization; cationic chain-growth; carbocation chemistry; mechanism family
4. OVERVIEW: Strong acid (H2SO4, BF3) or Lewis acid initiates vinyl monomer polymerization via carbocation; chain grows by repeated cationic addition; terminated by β-hydride elimination, chain transfer, or nucleophilic attack. Living cationic polymerization possible with controlled initiation/deactivation.
5. ELEMENTARY_STEPS:
   Step 1 (initiation): initiator HX/BF3 protonates or coordinates monomer → carbocation (tertiary preferred for isobutylene; secondary for styrene).
   Step 2 (propagation): carbocation adds to monomer double bond → new carbocation at chain end; repeats.
   Step 3 (termination): β-hydride elimination → unsaturated chain end; chain transfer to monomer/solvent; nucleophilic attack by counterion.
   Living variant: reversible deactivation by counterion (e.g., Cl−/BF4−) → dormant species ↔ active cation equilibrium → controlled MW, narrow dispersity.
   Monomer scope: isobutylene (→ polyisobutylene, butyl rubber), styrene, vinyl ethers, α-methylstyrene — electron-rich monomers only (cation-stabilizing).
   Temperature dependence: propagation rate often decreases with T for some monomers (entropy of activation) — unusual vs radical polymerization.
6. KEY_FEATURES: extremely fast propagation (cationic monomers very reactive); requires ultra-dry conditions (water terminates); living/controlled versions (cationic ATRP-like, "cationic living") give narrow dispersity; industrial relevance for butyl rubber, polyisobutylene, poly(vinyl ether)s.
7. EVIDENCE_STATUS: established; carbocation mechanism confirmed by NMR, kinetics, and product analysis; detailed initiation/termination balance debated for some systems — flagged (debated).
8. RELATED_RXN: RXN-000246 (cationic polymerization); RXN-000244/245/247/250/251/252 (other polymerization mechanisms for contrast)
9. RELATED_MECH: MECH-000002 (SN1 — carbocation chemistry parallel), MECH-000003 (E1 — β-hydride elimination termination analog), MECH-000027 (electrophilic HX addition — initiation step), MECH-000099 (anionic — ionic polymerization contrast), MECH-000179 (FRP — radical contrast)
10. REFERENCES: Kennedy cationic polymerization reviews; living cationic polymerization (Konomoto, Chung); industrial rubber chemistry texts.

### MECH-000181 — Step-growth condensation polymerization mechanism
1. MECH_ID: MECH-000181
2. NAME: Step-growth condensation polymerization (all monomers react simultaneously; functional groups pair off; molecular weight builds slowly; Carothers equation DP = 1/(1−p))
3. CLASSIFICATION: polymerization; step-growth; condensation; mechanism family
4. OVERVIEW: Bifunctional monomers (diacid + diol → polyester; diacid + diamine → polyamide; hydroxy acid → polyester) react pairwise at any time → oligomers → polymers; no chain-growth steps; rate depends on functional group concentration; requires high conversion (p > 0.99) for high MW.
5. ELEMENTARY_STEPS:
   Step 1 (functional group reaction): –COOH + –OH → ester + H2O (polyesterification); –COOH + –NH2 → amide + H2O (polyamidation); –OH + –NCO → urethane + CO2 (polyurethane).
   Step 2 (repeated condensation): any two molecules (monomer, oligomer, or polymer) can react — no distinction between chain ends; growth is statistical.
   Step 3 (byproduct removal): water/alcohol/byproduct must be removed (azeotropic distillation, vacuum) to drive equilibrium toward polymer — Le Chatelier.
   Carothers equation: number-average DP = 1/(1−p) where p = extent of functional group reaction; for DP = 100 need p = 0.99; stoichiometric imbalance limits DP.
   Kinetics: third-order (uncatalyzed) or second-order (acid-catalyzed) rate law; rate decreases as functional groups consumed; auto-catalysis by –COOH possible.
6. KEY_FEATURES: no initiator/chain end; all monomers react from start; high conversion required for high MW; stoichiometric balance critical; broad molecular weight distribution (Flory distribution, Đ ~2); commercial polyesters (PET), polyamides (nylon-6,6), polycarbonates, polyurethanes.
7. EVIDENCE_STATUS: established; step-growth mechanism confirmed by kinetics (functional group disappearance), MW vs conversion curves matching Carothers, and end-group analysis.
8. RELATED_RXN: RXN-000248 (nylon-6,6 condensation), RXN-000249 (PET condensation); RXN-000158 chain-growth condensation (contrast)
9. RELATED_MECH: MECH-000021 (Fischer esterification — elementary condensation step), MECH-000022 (saponification — reverse), MECH-000024 (acyl substitution — condensation chemistry), MECH-000015 (Claisen condensation — small-molecule analog), MECH-000179/180 (chain-growth polymerizations — fundamental contrast)
10. REFERENCES: Carothers 1931; Flory step-growth statistics; industrial polymer chemistry texts (Odian); PET/nylon production reviews.

### MECH-000182 — Borane reagent family mechanism (BH3·THF hydroboration, carbonyl reduction, oxidation workups)
1. MECH_ID: MECH-000182
2. NAME: Borane reagent family (BH3·THF/Sia2BH9/9-BBN hydroboration variants; BH3 carbonyl/COOH reduction; oxidative workup H2O2/NaOH → alcohol)
3. CLASSIFICATION: boron chemistry; hydroboration; reduction; oxidation; mechanism family
4. OVERVIEW: Boranes (BH3, substituted boranes, 9-BBN) add to C=C/C≡C syn → organoboranes → oxidative workup (H2O2/OH−) replaces B with OH with retention → anti-Markovnikov alcohol; or reduce carbonyls/carboxylic acids via hydroboration-type mechanism. Reagent choice controls regioselectivity and chemoselectivity.
5. ELEMENTARY_STEPS:
   Hydroboration step: BH3·THF + CH2=CHR → four-center concerted syn addition → trialkylborane (or mono/di depending on stoichiometry).
   Oxidative workup: R3B + H2O2 + NaOH → R–O–B(OH)2 → hydrolysis → ROH + boric acid; retention of configuration at carbon.
   Carbonyl reduction: BH3·THF + R2C=O → trialkylborane alkoxide → workup → alcohol; faster for COOH than ketone/ester (chelation/borinic anhydride intermediates).
   Regioselectivity: steric approach — B adds to less hindered carbon (anti-Markovnikov); 9-BBN even more selective than BH3; disiamylborane for internal alkenes.
   Chemoselectivity: BH3 reduces COOH > aldehyde > ketone > ester (ester very slow); NaBH4 reduces aldehyde/ketone but not ester/COOH — complementary selectivity.
6. KEY_FEATURES: syn addition + retention → predictable stereochemistry; anti-Markovnikov alcohol synthesis (vs acid-catalyzed hydration Markovnikov); 9-BBN/disiamylborane for hindered alkenes; borane reduces COOH selectively; Brown's Nobel 1979 for hydroboration; organoboranes also Suzuki coupling precursors (MECH-000056).
7. EVIDENCE_STATUS: established; concerted four-center TS confirmed by stereochemistry and KIE; carbonyl reduction mechanism (hydroboration vs direct hydride) debated — flagged (debated).
8. RELATED_RXN: RXN-000052 (hydroboration–oxidation of propene); borane reduction records in RXN files; Suzuki coupling RXN
9. RELATED_MECH: MECH-000029 (hydroboration–oxidation — parent mechanism), MECH-000175 (hydride reduction — alternative reduction method), MECH-000056 (Suzuki–Miyaura — organoborane coupling), MECH-000026 (acid-catalyzed hydration — Markovnikov contrast)
10. REFERENCES: Brown hydroboration Nobel lecture 1979; Brown organoborane chemistry reviews; 9-BBN/disiamylborane selectivity studies.

<!-- END MECH-NAMED-2 -->
