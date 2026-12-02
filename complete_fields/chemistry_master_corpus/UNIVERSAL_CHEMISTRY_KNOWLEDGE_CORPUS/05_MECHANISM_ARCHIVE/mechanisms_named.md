---
title: "Mechanism Archive — Named Reaction Mechanisms (Round 3, Named-Ref Formalization)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/05_MECHANISM_ARCHIVE/mechanisms_named.md
document_type: document
last_reviewed: 2026-11-25
---
# Mechanism Archive — Named Reaction Mechanisms (Round 3, Named-Ref Formalization)
- Archive ID: MECH-NAMED
- Authoring agent: M3 (round 3)
- Version: 0.1
- Created: 2026-11-25
- Status: draft
- ID range: MECH-000120 – MECH-000165 (continues MECH numbering)
- Companion files: `mechanisms_organic.md` (MECH-000001–030), `mechanisms_inorganic_biochem.md` (MECH-000031–060), `mechanisms_advanced.md` (MECH-000061–119)
- Purpose: formalize the named-only mechanism references (MECH-Name style) used in `04_REACTION_ARCHIVE/reactions_advanced.md` and other RXN files, plus named-mechanism detail/variant records for frameworks already covered numerically. Records deduplicated against MECH-000001–119; no numeric-record topics are repeated (variant records explicitly extend the base record).
- Links to reaction records: `04_REACTION_ARCHIVE/` (RXN- ids), treatises D013/D019/D027/D064/D065.

## MECHANISM RECORD FORMAT
Each record: ID · NAME · CLASSIFICATION · OVERVIEW · ELEMENTARY_STEPS
(intermediates + transition states) · KEY_FEATURES · EVIDENCE_STATUS
(established / strongly supported / computational / proposed / speculative) ·
RELATED_RXN · RELATED_MECH · REFERENCES

<!-- APPEND -->

### MECH-000120 — Michael addition (conjugate addition) mechanism
1. MECH_ID: MECH-000120
2. NAME: Michael addition (1,4-conjugate addition of enolates / organocuprates / enamine to α,β-unsaturated carbonyls)
3. CLASSIFICATION: carbonyl chemistry; conjugate addition; C–C bond formation
4. OVERVIEW: Nucleophile attacks β-carbon of enone → enolate intermediate → protonation gives 1,5-dicarbonyl; three main catalytic modes — stoichiometric enolate, catalytic organocuprate (Gilman/Normant), and organocatalytic enamine/iminium.
5. ELEMENTARY_STEPS:
   Enolate route: enolate formation (base) → conjugate attack at β-C (six-membered cyclic TS preferred) → O-bound enolate → protonation on workup.
   Organocuprate route: R2CuLi/R2CuCNLi2 (transmetalated from RLi/RMgX + CuI) → π-complexation to enone → conjugate delivery via four-center TS → Cu(III) alkyl intermediate → reductive elimination/transfer.
   Organocatalytic enamine route: secondary amine + aldehyde/ketone → enamine → attacks β-C → iminium ion → hydrolysis releases product and regenerates catalyst; iminium activation of the Michael acceptor is the complementary mode.
   Variants: 1,6-/1,8-addition to extended enones/vinylogous systems; aza-Michael (N/S nucleophiles); Robinson annulation uses double Michael+aldol sequence (MECH-000135).
6. KEY_FEATURES: 1,4- vs 1,2-addition competition diagnostic (hard nucleophiles → 1,2; soft/cuprate → 1,4); organocuprates chemoselective for conjugate addition over 1,2; enamine catalysis gives asymmetric induction; intramolecular versions build rings stereospecifically.
7. EVIDENCE_STATUS: established; organocuprate four-center mechanism supported by kinetic and labeling studies; enamine mechanism confirmed by NMR observation of enamines/iminium ions.
8. RELATED_RXN: RXN- Michael addition record (04_REACTION_ARCHIVE/reactions_advanced.md); Robinson annulation RXN
9. RELATED_MECH: MECH-000018 (Grignard 1,2-addition contrast), MECH-000114 (carbometalation — organometallic analog), MECH-000135 (Robinson annulation), MECH-000013 (aldol — enolate chemistry parallel)
10. REFERENCES: Michael 1887; House organocuprate chemistry; List/Hayashi organocatalytic Michael reviews.

### MECH-000121 — Mannich reaction mechanism
1. MECH_ID: MECH-000121
2. NAME: Mannich reaction (iminium-ion electrophile + enol/enamine nucleophile → β-aminocarbonyl)
3. CLASSIFICATION: carbonyl chemistry; multicomponent; C–C bond formation
4. OVERVIEW: Aldehyde + amine → iminium ion (electrophile); active methylene/enol attacks iminium carbon → Mannich base (β-amino carbonyl), often isolated as salt or converted to enamines/enamides.
5. ELEMENTARY_STEPS:
   Step 1 (iminium formation): RCHO + R2NH ⇌ carbinolamine → dehydration → iminium ion RCH=NR2+ (acid-catalyzed, water removal drives).
   Step 2 (C–C formation): enol/enamine of ketone/ester attacks iminium carbon → β-aminocarbonyl (Mannich base) after deprotonation.
   Variants: direct Mannich (preformed iminium); three-component (aldehyde+amine+substrate in situ); asymmetric organocatalytic (proline/iminium-enamine dual catalysis); intramolecular → piperidines/indolizidines.
6. KEY_FEATURES: iminium is the true electrophile (more electrophilic than parent aldehyde); enamine variant avoids isolated iminium; pH window critical (too low → iminium overprotonated/unreactive amine; too high → iminium hydrolyzes); Mannich bases useful for β-amino acids, alkaloid synthesis.
7. EVIDENCE_STATUS: established; iminium intermediate long-known; asymmetric variants mechanism established.
8. RELATED_RXN: RXN- Mannich record (reactions_advanced.md)
9. RELATED_MECH: MECH-000120 (Michael — same enolate/enamine nucleophiles), MECH-000013 (aldol — mechanistic parallel), MECH-000129 (Ugi — imine-based MCR family)
10. REFERENCES: standard named-reaction texts; List asymmetric Mannich reviews.

### MECH-000122 — Henry reaction (nitroaldol) mechanism
1. MECH_ID: MECH-000122
2. NAME: Henry reaction / nitroaldol reaction (nitroalkane + carbonyl → β-nitroalkoxide → β-nitroalcohol)
3. CLASSIFICATION: carbonyl chemistry; aldol-type C–C bond formation; nitroalkane nucleophilicity
4. OVERVIEW: Deprotonated nitroalkane (nitronate, pKa ~10 in DMSO) attacks carbonyl → nitroaldol (β-nitro alcohol); can dehydrate to conjugated nitroalkene.
5. ELEMENTARY_STEPS:
   Step 1 (nitronate formation): base (OH−, alkoxide, amine, or organocatalyst) removes α-H of nitroalkane → nitronate anion (resonance-stabilized, N/O delocalization).
   Step 2 (aldol addition): nitronate attacks carbonyl carbon → β-nitroalkoxide → protonation → β-nitroalcohol.
   Step 3 (optional dehydration): acid/base → nitroalkene (conjugated); nitro group strongly activates for this.
   Organocatalytic variants: bifunctional catalysts (thiourea H-bond donor + tertiary amine base) activate both nitroalkane and carbonyl via H-bonding network.
6. KEY_FEATURES: nitro group is both activating (acidifies α-H) and anion-stabilizing; product β-nitro alcohols are versatile (→ nitroalkenes, amino alcohols, β-blockers class); asymmetric versions via chiral phase-transfer or bifunctional organocatalysts.
7. EVIDENCE_STATUS: established; bifunctional organocatalysis mechanism strongly supported.
8. RELATED_RXN: RXN- Henry reaction record (reactions_advanced.md)
9. RELATED_MECH: MECH-000013 (aldol mechanism — direct analog), MECH-000121 (Mannich — MCR/carbocationic electrophile contrast)
10. REFERENCES: Henry 1895; nitroaldol organocatalysis reviews (List, Trost).

### MECH-000123 — Knoevenagel condensation mechanism
1. MECH_ID: MECH-000123
2. NAME: Knoevenagel condensation (amine-catalyzed condensation of active methylene + carbonyl → alkylidene; malonic acid variant decarboxylates)
3. CLASSIFICATION: carbonyl chemistry; condensation; C=C formation
4. OVERVIEW: Weak base (amine, piperidine) generates enamine of active methylene compound → attacks aldehyde/ketone → β-amino intermediate → eliminates amine → alkylidene product; malonic acid variant gives α,β-unsaturated acid via decarboxylation.
5. ELEMENTARY_STEPS:
   Step 1 (enamine formation): R2NH + CH2(CO2R)2 → enamine + iminium of catalyst (catalyst not consumed).
   Step 2 (aldol-like addition): enamine carbon attacks carbonyl → carbinolamine adduct.
   Step 3 (elimination): β-elimination of amine + dehydration → alkylidene C=C (E-selective).
   Malonic-acid variant: Knoevenagel product is malonic acid derivative → decarboxylation → cinnamic-type acid.
   Alternative pathway (debated): direct enolate aldol mechanism under some conditions; see EVIDENCE_STATUS.
6. KEY_FEATURES: active methylene doubly activated (ester/acid/nitrile); mild conditions vs Claisen; decarboxylative variant is standard route to cinnamic acids; Doebner modification uses malonic acid+pyridine for direct cinnamic acid synthesis.
7. EVIDENCE_STATUS: established overall; exact mechanism (enamine vs direct enolate) debated for some catalyst/substrate combinations — flagged (debated).
8. RELATED_RXN: RXN- Knoevenagel record (reactions_advanced.md)
9. RELATED_MECH: MECH-000014 (aldol condensation — mechanistic parent), MECH-000121 (Mannich — shared iminium/enamine catalysis), MECH-000124 (Perkin — related condensation)
10. REFERENCES: Knoevenagel 1898; Doebner modification reviews.

### MECH-000124 — Perkin reaction mechanism
1. MECH_ID: MECH-000124
2. NAME: Perkin reaction (acid anhydride + aromatic aldehyde → α,β-unsaturated acid)
3. CLASSIFICATION: carbonyl chemistry; condensation; C–C bond formation
4. OVERVIEW: Carboxylate of acid anhydride (e.g., Ac2O/NaOAc) forms enolate → attacks aromatic aldehyde → β-hydroxy anhydride → intramolecular dehydration/elimination → cinnamic acid derivative after hydrolysis.
5. ELEMENTARY_STEPS:
   Step 1 (enolate formation): acetate/carboxylate base deprotonates anhydride α-C → enolate.
   Step 2 (aldol addition): enolate attacks ArCHO → β-hydroxy anhydride alkoxide → protonation.
   Step 3 (condensation): intramolecular acyl/O-attack then elimination (perkin rearrangement-type C–O cleavage) → α,β-unsaturated anhydride/acid.
   Step 4 (hydrolysis): aqueous workup → cinnamic acid.
   Electron-poor aromatic aldehydes react best; aliphatic aldehydes give poor yields (side aldol/self-condensation).
6. KEY_FEATURES: historical route to cinnamic acids; requires activated aldehyde; modern variants use milder catalysts; related to Knoevenagel in outcome but different enolate/electrophile pairing.
7. EVIDENCE_STATUS: established (classic reaction); detailed intermediate sequence supported by labeling; some steps mechanism-debated in older literature — flagged (debated) where noted.
8. RELATED_RXN: RXN- Perkin record (reactions_advanced.md)
9. RELATED_MECH: MECH-000123 (Knoevenagel — condensation analog), MECH-000014 (aldol condensation)
10. REFERENCES: Perkin 1868; cinnamic acid synthesis reviews.

### MECH-000125 — Stobbe condensation mechanism
1. MECH_ID: MECH-000125
2. NAME: Stobbe condensation (succinic ester enolate + aldehyde/ketone → alkylidene succinate)
3. CLASSIFICATION: carbonyl chemistry; condensation; C=C formation
4. OVERVIEW: Diethyl succinate doubly deprotonated by alkoxide → dianion attacks carbonyl → β-hydroxy diester → dehydration → alkylidene succinate monoester (one ester hydrolyzes/ethanol eliminates).
5. ELEMENTARY_STEPS:
   Step 1 (double deprotonation): EtO− removes both α-H of succinate → dianion (stabilized by two ester carbonyls).
   Step 2 (aldol addition): terminal enolate carbon attacks R2C=O → β-hydroxy diester alkoxide → protonation.
   Step 3 (dehydration): acid/base → alkylidene succinate (exocyclic C=C to succinate carbon).
   Step 4 (monoester formation): one ester group hydrolyzed and decarboxylated/eliminated → monoester product (mechanistic detail debated: hydrolysis-decarboxylation vs direct elimination).
6. KEY_FEATURES: doubly activated methylene gives strong nucleophile; product is versatile (→ γ-butyrolactone, cyclopentane rings via intramolecular alkylation); works with ketones unlike many condensations.
7. EVIDENCE_STATUS: established reaction; exact monoester-forming step debated — flagged (debated).
8. RELATED_RXN: RXN- Stobbe record (reactions_advanced.md)
9. RELATED_MECH: MECH-000123 (Knoevenagel — same condensation logic), MECH-000124 (Perkin)
10. REFERENCES: Stobbe 1893; succinate condensation reviews.

### MECH-000126 — Darzens glycidic ester condensation mechanism
1. MECH_ID: MECH-000126
2. NAME: Darzens condensation (α-halo ester enolate + aldehyde/ketone → β-halo alkoxide → intramolecular SN2 → glycidic ester/epoxide)
3. CLASSIFICATION: carbonyl chemistry; epoxide formation; C–C + C–O bond formation
4. OVERVIEW: Enolate of α-halo ester adds to carbonyl → alkoxide displaces halide intramolecularly (SN2) → epoxide (glycidic ester); strongly basic conditions give trans epoxide stereoselectivity.
5. ELEMENTARY_STEPS:
   Step 1 (enolate formation): alkoxide base (NaOEt, NaNH2, LDA) deprotonates α-halo ester.
   Step 2 (aldol addition): enolate attacks R2C=O → β-halo alkoxide.
   Step 3 (intramolecular SN2): alkoxide displaces α-halide → three-membered epoxide ring (glycidic ester).
   Stereochemistry: anti relationship between former carbonyl substituents favored (chair-like TS); Darzens with ketones gives trisubstituted epoxides.
   Variant: Darzens–Claisen with α,β-unsaturated carbonyls gives vinylglycidic esters.
6. KEY_FEATURES: one-pot epoxide synthesis from aldehyde+haloester; glycidic esters hydrolyze/decarboxylate to epoxides or aldehydes; halide = leaving group enabling ring closure — no separate cyclization needed.
7. EVIDENCE_STATUS: established; anti stereoselectivity explained by Zimmerman–Traxler-type TS.
8. RELATED_RXN: RXN- Darzens record (reactions_advanced.md)
9. RELATED_MECH: MECH-000013 (aldol addition — first two steps), MECH-000127 (Reformatsky — same epoxide-forming pattern with organozinc), MECH-000001 (SN2 — ring-closure step)
10. REFERENCES: Darzens 1904; glycidic ester reviews.

### MECH-000127 — Reformatsky reaction mechanism
1. MECH_ID: MECH-000127
2. NAME: Reformatsky reaction (Zn insertion into α-halo ester → organozinc reagent → carbonyl addition → β-hydroxy ester)
3. CLASSIFICATION: organometallic; carbonyl addition; C–C bond formation
4. OVERVIEW: Zn dust inserts into C–X of α-halo ester → organozinc species ( Reformatsky reagent, often aggregated/enolate-like) → nucleophilic addition to aldehyde/ketone → alkoxide → protonation on workup → β-hydroxy ester.
5. ELEMENTARY_STEPS:
   Step 1 (Zn insertion): Zn + XCH2CO2R → Zn–CH2CO2R (organozinc; mechanism debated — direct insertion vs radical anion; see EVIDENCE_STATUS).
   Step 2 (carbonyl addition): organozinc adds to R′CHO/R′2CO → zinc alkoxide → chelated six-membered TS (Zimmerman–Traxler analog).
   Step 3 (workup): protonation → β-hydroxy ester.
   Variants: Reformatsky with α-halo nitriles, amides; Barbier-type (in situ Zn + alkyl halide + carbonyl); intramolecular → cyclic β-hydroxy esters.
6. KEY_FEATURES: milder than Grignard — tolerates ester groups in both partners; organozinc less reactive → chemoselective for aldehydes; historically important pre-Grignard C–C method.
7. EVIDENCE_STATUS: established reaction; Zn-insertion mechanism (concerted vs SET/radical) debated — flagged (debated).
8. RELATED_RXN: RXN- Reformatsky record (reactions_advanced.md)
9. RELATED_MECH: MECH-000018 (Grignard addition — more reactive analog), MECH-000126 (Darzens — same β-hydroxy-ester products via different route), MECH-000116 (oxidative addition framework for Zn insertion debate)
10. REFERENCES: Reformatsky 1887; organozinc chemistry reviews.

### MECH-000128 — Passerini reaction mechanism
1. MECH_ID: MECH-000128
2. NAME: Passerini reaction (isocyanide + aldehyde/ketone + carboxylic acid → α-acyloxy amide; MCR)
3. CLASSIFICATION: multicomponent reaction; isocyanide chemistry; α-acyloxy amide formation
4. OVERVIEW: Three-component coupling: carboxylic acid adds to isocyanide carbon → nitrilium-like intermediate → carbonyl O attacks → nitrilium rearranges → α-acyloxy amide after tautomerization; no catalyst required (often Lewis/Bronsted acid accelerated).
5. ELEMENTARY_STEPS:
   Step 1 (acid addition): RCOOH adds across C≡N of isocyanide → imidate/nitrilium intermediate.
   Step 2 (carbonyl activation): aldehyde/ketone O attacks nitrilium C → nitrilium ion with aldehyde-derived O.
   Step 3 (Mumm rearrangement): acyl transfer from O to N (intramolecular) → imidate → tautomerizes to α-acyloxy amide.
   Stereochemistry: α-acyloxy amides often formed with high diastereoselectivity (erythro) via cyclic TS.
6. KEY_FEATURES: isocyanide is the key umpolung reagent (C nucleophile despite electrophilic appearance); atom-economical MCR; product scaffold drug-like (peptidomimetics); Passerini–Ugi are the two classic isocyanide MCRs.
7. EVIDENCE_STATUS: established; Mumm rearrangement step supported by labeling; exact timing of carbonyl activation debated — flagged (debated) in some variants.
8. RELATED_RXN: RXN- Passerini record (reactions_advanced.md)
9. RELATED_MECH: MECH-000129 (Ugi — paired MCR), MECH-000121 (Mannich — iminium/iminium-analog electrophile parallels)
10. REFERENCES: Passerini 1921; isocyanide MCR reviews (Banfi/Riva).

### MECH-000129 — Ugi reaction mechanism
1. MECH_ID: MECH-000129
2. NAME: Ugi reaction (4-component: amine + aldehyde/ketone + isocyanide + carboxylic acid → α-acylamino amide; MCR)
3. CLASSIFICATION: multicomponent reaction; isocyanide chemistry; bis-amide formation
4. OVERVIEW: Amine+aldehyde → imine; isocyanide adds to imine carbon → α-adduct nitrilium; carboxylic acid traps → Mumm-type rearrangement → α-acylamino amide; formally Passerini with imine replacing carbonyl.
5. ELEMENTARY_STEPS:
   Step 1 (imine formation): RNH2 + R′CHO → imine + H2O (dehydration).
   Step 2 (isocyanide addition): R″NC adds to imine carbon → nitrilium/α-adduct (imidate-type).
   Step 3 (acid trapping): RCOOH adds to nitrilium → imidate.
   Step 4 (Mumm rearrangement): intramolecular acyl transfer O→N → α-acylamino amide.
   Variants: Ugi–Smiles (phenol instead of acid), Ugi–azide, Ugi–tetrazole, intramolecular Ugi; post-Ugi modifications (Boc-deprotection → amino amide libraries).
6. KEY_FEATURES: four-component atom economy → highly diverse α-acylamino amides in one step; imine as electrophile; used extensively in diversity-oriented synthesis and peptide-mimetic libraries.
7. EVIDENCE_STATUS: established; mechanism parallels Passerini (shared nitrilium/Mumm steps).
8. RELATED_RXN: RXN- Ugi record (reactions_advanced.md)
9. RELATED_MECH: MECH-000128 (Passerini — mechanistic parent), MECH-000121 (Mannich — imine chemistry)
10. REFERENCES: Ugi 1959; MCR reviews (Orru/Weinges).

### MECH-000130 — Biginelli reaction mechanism
1. MECH_ID: MECH-000130
2. NAME: Biginelli reaction (3-component: urea + aldehyde + β-ketoester → dihydropyrimidinone, DHPM)
3. CLASSIFICATION: multicomponent reaction; heterocycle synthesis; condensation
4. OVERVIEW: Urea + aldehyde → N-acyliminium/iminium → β-ketoester enol attacks → cyclocondensation/dehydration → 3,4-dihydropyrimidin-2(1H)-one (DHPM); mechanism long debated (see EVIDENCE_STATUS).
5. ELEMENTARY_STEPS:
   Proposed pathway A (iminium route): aldehyde + urea → acyl iminium ion → β-ketoester enol C attacks iminium → open-chain adduct → intramolecular N-acylation → cyclodehydration → DHPM.
   Proposed pathway B (knovenagel-like): aldehyde + β-ketoester → alkylidene intermediate → urea adds → cyclization → DHPM.
   Both converge on DHPM; labeling studies support acyl-iminium pathway for most conditions; β-ketoester enol is nucleophile.
6. KEY_FEATURES: one-pot synthesis of DHPMs (privileged medicinal scaffold — monastrol class); mechanism genuinely debated → flagged (debated); Lewis/Bronsted acid catalysis accelerates iminium formation.
7. EVIDENCE_STATUS: product formation established; mechanism debated (iminium vs Knoevenagel pathway) — flagged (debated); recent NMR/labeling favors acyl-iminium route.
8. RELATED_RXN: RXN- Biginelli record (reactions_advanced.md)
9. RELATED_MECH: MECH-000123 (Knoevenagel — pathway-B analog), MECH-000121 (Mannich — iminium electrophile), MECH-000129 (Ugi — MCR family)
10. REFERENCES: Biginelli 1893; DHPM synthesis reviews; mechanism studies (Kappe).

### MECH-000131 — Hantzsch pyridine synthesis mechanism
1. MECH_ID: MECH-000131
2. NAME: Hantzsch pyridine synthesis (dihydropyridine route: aldehyde + 2×β-ketoester + NH3 → 1,4-DHP → oxidation → pyridine)
3. CLASSIFICATION: heterocycle synthesis; multicomponent; condensation
4. OVERVIEW: Two β-ketoester molecules + aldehyde + ammonia → 1,4-dihydropyridine (Hantzsch ester class) via double Knoevenagel + Michael; oxidation (HNO3, MnO2, air) → pyridine-3,5-dicarboxylate.
5. ELEMENTARY_STEPS:
   Step 1 (Knoevenagel ×2): aldehyde condenses with two β-ketoester equivalents → bis-alkylidene intermediate.
   Step 2 (Michael addition): ammonia adds to one alkylidene → enamine; second condensation closes ring.
   Step 3 (cyclization/dehydration): intramolecular cyclocondensation → 1,4-DHP ring.
   Step 4 (oxidation): DHP → aromatic pyridine (removes two H; oxidant-dependent mechanism — hydride transfer or stepwise dehydrogenation).
   Variant: Hantzsch thiazole/oxazole/imidazole syntheses are separate (different mechanism); this record covers the pyridine/DHP variant only.
6. KEY_FEATURES: classic route to 1,4-DHPs (nifedipine class — calcium channel blockers); DHP oxidation state is the key branch point; symmetrical products from unsymmetrical aldehydes possible via crossed variants.
7. EVIDENCE_STATUS: established; intermediate bis-alkylidene and DHP confirmed; exact oxidation mechanism depends on oxidant — flagged (oxidant-dependent).
8. RELATED_RXN: RXN- Hantzsch pyridine record (reactions_advanced.md)
9. RELATED_MECH: MECH-000123 (Knoevenagel — step-1 condensation), MECH-000120 (Michael — ring-closing addition), MECH-000130 (Biginelli — MCR heterocycle family)
10. REFERENCES: Hantzsch 1882; 1,4-DHP pharmacology reviews.

### MECH-000132 — Fischer indole synthesis mechanism
1. MECH_ID: MECH-000132
2. NAME: Fischer indole synthesis (arylhydrazone → [3,3]-sigmatropic → cyclization → indole + NH3)
3. CLASSIFICATION: heterocycle synthesis; pericyclic rearrangement; named reaction
4. OVERVIEW: Phenylhydrazone of aldehyde/ketone → protonation → [3,3]-sigmatropic rearrangement of enehydrazine → cyclization of the resulting imine/enamine → rearomatization → indole + ammonia.
5. ELEMENTARY_STEPS:
   Step 1 (hydrazone formation): ArNHNH2 + R2C=O → arylhydrazone.
   Step 2 (protonation/enehydrazine): acid catalysis → enehydrazine tautomer.
   Step 3 ([3,3]-sigmatropic): concerted [3,3] rearrangement → 2-imino-3H-indole-type / diimine intermediate (via cyclic TS, chair-like).
   Step 4 (cyclization): imine/enamine nitrogen attacks ortho position → ring closure → cyclohexadienyl cation.
   Step 5 (rearomatization/deamination): loss of NH3 + deprotonation → aromatic indole.
   Regioselectivity: unsymmetrical ketones give mixtures (which α-C migrates debated — see EVIDENCE_STATUS).
6. KEY_FEATURES: premier indole synthesis; aryl group required on one N; acid catalysis essential; [3,3] step is rate/product-determining; industrial route to indole itself (phenylhydrazine + pyruvic acid).
7. EVIDENCE_STATUS: established; [3,3]-sigmatropic step confirmed by labeling/KIE; regioselectivity for unsymmetrical ketones debated — flagged (debated).
8. RELATED_RXN: RXN- Fischer indole record (reactions_advanced.md)
9. RELATED_MECH: MECH-000075 (Claisen — same [3,3] topology), MECH-000076 (Cope — sigmatropic family)
10. REFERENCES: Fischer 1883; indole synthesis reviews.

### MECH-000133 — Pictet–Spengler reaction mechanism
1. MECH_ID: MECH-000133
2. NAME: Pictet–Spengler reaction (β-arylethylamine + aldehyde → iminium → intramolecular EAS → tetrahydroisoquinoline)
3. CLASSIFICATION: heterocycle synthesis; electrophilic aromatic substitution; named reaction
4. OVERVIEW: Phenethylamine + aldehyde → iminium ion → electron-rich arene attacks iminium intramolecularly (EAS) → cyclization → rearomatization → 1-substituted tetrahydroisoquinoline.
5. ELEMENTARY_STEPS:
   Step 1 (imine/iminium formation): ArCH2CH2NH2 + RCHO → carbinolamine → iminium ArCH2CH2CH=NR+.
   Step 2 (intramolecular EAS): arene ortho position attacks iminium carbon → σ-complex (arenium) → deprotonation → cyclic amine.
   Step 3 (rearomatization): loss of proton restores aromaticity → tetrahydroisoquinoline.
   Requires electron-rich arene (methoxy, methylenedioxy substitution typical); asymmetric versions via chiral phosphoric acids/iminium activation.
6. KEY_FEATURES: key route to isoquinoline alkaloids (morphine, papaverine, tetrahydropalmatine class); iminium is the electrophile (EAS-type, not Mannich-type despite similarity); Pictet–Spengler vs Bischler–Napieralski are complementary (amine vs amide substrate).
7. EVIDENCE_STATUS: established; iminium-EAS mechanism confirmed.
8. RELATED_RXN: RXN- Pictet–Spengler record (reactions_advanced.md)
9. RELATED_MECH: MECH-000008 (EAS — step-2 mechanism), MECH-000121 (Mannich — iminium chemistry), MECH-000134 (Bischler–Napieralski — amide variant)
10. REFERENCES: Pictet–Spengler 1911; alkaloid synthesis reviews.

### MECH-000134 — Bischler–Napieralski reaction mechanism
1. MECH_ID: MECH-000134
2. NAME: Bischler–Napieralski reaction (β-phenethylamide + dehydrating agent → iminium → intramolecular EAS → 3,4-dihydroisoquinoline)
3. CLASSIFICATION: heterocycle synthesis; electrophilic aromatic substitution; named reaction
4. OVERVIEW: N-acyl phenethylamine → activated amide (POCl3, P2O5, SOCl2, Tf2O) → iminium ion → arene attacks intramolecularly (EAS) → 3,4-dihydroisoquinoline.
5. ELEMENTARY_STEPS:
   Step 1 (amide activation): RCONHCH2CH2Ar + POCl3 → imidoyl chloride / Vilsmeier-type iminium (N-acyliminium).
   Step 2 (intramolecular EAS): arene ortho attacks iminium carbon → arenium σ-complex → deprotonation.
   Step 3 (rearomatization): → 3,4-dihydroisoquinoline (oxidation to fully aromatic isoquinoline is a separate step — Pictet–Gams or dehydrogenation).
   Electron-rich arenes required; modern variants use Tf2O/DMAP or hypervalent iodine.
6. KEY_FEATURES: standard route to dihydroisoquinolines (papaverine, emetine precursors); complementary to Pictet–Spengler (amide vs amine); activation step determines iminium formation; product oxidizable to isoquinoline.
7. EVIDENCE_STATUS: established; iminium-EAS mechanism well supported; Vilsmeier-type activation intermediates characterized in modern studies.
8. RELATED_RXN: RXN- Bischler–Napieralski record (reactions_advanced.md)
9. RELATED_MECH: MECH-000133 (Pictet–Spengler — amine analog), MECH-000008 (EAS), MECH-000009 (nitration — Vilsmeier-type activation parallels)
10. REFERENCES: Bischler–Napieralski 1893; isoquinoline synthesis reviews.

### MECH-000135 — Robinson annulation mechanism
1. MECH_ID: MECH-000135
2. NAME: Robinson annulation (Michael addition of enolate to MVK → intramolecular aldol → dehydration → cyclohexenone)
3. CLASSIFICATION: carbonyl chemistry; tandem Michael–aldol; ring construction
4. OVERVIEW: Ketone enolate adds 1,4 to methyl vinyl ketone → 1,5-dicarbonyl → intramolecular aldol cyclization → β-hydroxy ketone → dehydration → cyclohexenone; classic route to Wieland–Miescher-type decalin systems.
5. ELEMENTARY_STEPS:
   Step 1 (Michael addition): ketone enolate attacks MVK β-C → enolate → protonation → 1,5-diketone.
   Step 2 (intramolecular aldol): enolate of remaining ketone attacks other carbonyl intramolecularly → six-membered ring → β-hydroxy ketone.
   Step 3 (dehydration): aldol condensation → α,β-unsaturated cyclohexenone.
   Stereochemistry: chair-like TSs control relative stereochemistry; Wieland–Miescher ketone is the paradigmatic product.
6. KEY_FEATURES: tandem Michael+aldol in one pot; builds six-membered ring with enone; foundational steroid/terpenoid synthesis method; asymmetric variants via chiral auxiliaries/organocatalysts.
7. EVIDENCE_STATUS: established; stepwise mechanism confirmed (Michael then aldol).
8. RELATED_RXN: RXN- Robinson annulation record (reactions_advanced.md)
9. RELATED_MECH: MECH-000120 (Michael — step 1), MECH-000013/14 (aldol/aldol condensation — steps 2–3), MECH-000121 (Mannich — tandem related)
10. REFERENCES: Robinson 1935; annulation reviews; Wieland–Miescher synthesis.

### MECH-000136 — Feist–Benary reaction mechanism
1. MECH_ID: MECH-000136
2. NAME: Feist–Benary reaction (α-haloketone + carbonyl under base → epoxide → furan via base-catalyzed ring expansion/rearrangement)
3. CLASSIFICATION: heterocycle synthesis; epoxide rearrangement; furan formation
4. OVERVIEW: α-Haloketone + aldehyde/ketone → Darzens-type epoxide (glycidyl ketone) → base-induced ring expansion → furan-3-ol/furan via O-cyclization and rearrangement; two variants (Feist–Benary proper and Feist–Benary–Davis–ThIELKE).
5. ELEMENTARY_STEPS:
   Step 1 (Darzens-type epoxide): α-halo ketone enolate + carbonyl → β-halo alkoxide → SN2 → epoxide (glycidyl ketone).
   Step 2 (base-catalyzed ring expansion): hydroxide attacks epoxide → ring-opened alkoxide → intramolecular O-alkylation → furan-3-olate.
   Step 3 (protonation/tautomerization): → 2,5-disubstituted furan-3-ol (or furan after dehydration).
   Feist–Benary–Davis–ThIELKE variant: different carbonyl partner gives furan-3-carboxaldehyde-type products.
6. KEY_FEATURES: one-pot furan synthesis from simple carbonyls; shares Darzens epoxide-formation step; base-catalyzed ring expansion is the distinguishing step; used for furan-3-ol/furan pharmacophores.
7. EVIDENCE_STATUS: established reaction; ring-expansion step mechanism supported by labeling; exact timing of O-cyclization debated — flagged (debated).
8. RELATED_RXN: RXN- Feist–Benary record (reactions_advanced.md)
9. RELATED_MECH: MECH-000126 (Darzens — step-1 epoxide formation), MECH-000123 (Knoevenagel — carbonyl condensation analog), MECH-000020 (Diels–Alder — furan as diene contrast)
10. REFERENCES: Feist 1893; furan synthesis reviews.

### MECH-000137 — Staudinger ligation mechanism
1. MECH_ID: MECH-000137
2. NAME: Staudinger ligation (phosphine + azide → iminophosphorane → intramolecular acyl transfer → amide; traceless variant releases phosphine oxide)
3. CLASSIFICATION: bioorthogonal chemistry; P(III) chemistry; amide bond formation
4. OVERVIEW: Triarylphosphine reduces organic azide → iminophosphorane + phosphine oxide; if phosphine bears a masked acyl group (ester/amide), intramolecular acyl transfer gives amide product while phosphine oxide leaves — traceless, no copper needed.
5. ELEMENTARY_STEPS:
   Step 1 (Staudinger reduction): R3P + RN3 → iminophosphorane R3P=NR + R′3P=O (via four-center TS; phosphine oxidized, azide reduced).
   Step 2 (intramolecular acyl transfer): pendant ester/amide carbonyl attacked by iminophosphorane N → cyclic TS → acyl migration to N.
   Step 3 (hydrolysis/collapse): → amide product + phosphine oxide byproduct.
   Variant: traceless Staudinger ligation (no hydrolysis needed — phosphine oxide is sole byproduct); Staudinger–Becker reaction uses iminophosphorane as Wittig-type reagent.
6. KEY_FEATURES: bioorthogonal (azide+phosphine stable to biology); traceless — only phosphine oxide byproduct; used for protein labeling, prodrug activation, polymer conjugation; metal-free amide formation.
7. EVIDENCE_STATUS: established; mechanism confirmed by labeling and kinetics.
8. RELATED_RXN: RXN- Staudinger ligation record (reactions_advanced.md)
9. RELATED_MECH: MECH-000138 (CuAAC — paired click reaction), MECH-000019 (Wittig — iminophosphorane analogy)
10. REFERENCES: Staudinger 1919; Bertozzi bioorthogonal reviews; Saxon/Weiss Staudinger ligation.

### MECH-000138 — CuAAC / Huisgen cycloaddition mechanism
1. MECH_ID: MECH-000138
2. NAME: CuAAC (copper-catalyzed azide–alkyne cycloaddition; Huisgen 1,3-dipolar cycloaddition variant) → 1,4-disubstituted 1,2,3-triazole
3. CLASSIFICATION: click chemistry; 1,3-dipolar cycloaddition; Cu(I) catalysis
4. OVERVIEW: Cu(I) activates terminal alkyne → copper acetylide → stepwise cycloaddition with azide via copper-containing metallacycle → protonolysis → 1,4-disubstituted triazole; thermal Huisgen (no Cu) gives 1,4/1,5 mixture.
5. ELEMENTARY_STEPS:
   Step 1 (Cu acetylide formation): Cu(I) + terminal alkyne → σ-acetylide (with base).
   Step 2 (azide coordination/stepwise addition): acetylide attacks terminal N of azide → vinyl copper intermediate → second N attacks → 6-membered copper-containing intermediate.
   Step 3 (cyclization): intramolecular C–N bond formation → copper-triazolide.
   Step 4 (protonolysis/reductive elimination): workup → 1,4-disubstituted triazole + Cu(I) regeneration.
   Thermal Huisgen (uncatalyzed): concerted 1,3-dipolar cycloaddition → mixture of 1,4- and 1,5-regioisomers (no selectivity).
6. KEY_FEATURES: CuAAC is the paradigm click reaction — regiospecific (1,4 only), fast, high-yielding, bioorthogonal; Cu-free SPAAC uses strained cyclooctynes; mechanism distinguishes CuAAC (stepwise, Cu-vinyl) from thermal Huisgen (concerted dipolar).
7. EVIDENCE_STATUS: established; copper-acetylide and metallacycle intermediates supported by NMR/DFT; exact metallacycle structure debated — flagged (debated).
8. RELATED_RXN: RXN- CuAAC record (reactions_advanced.md)
9. RELATED_MECH: MECH-000137 (Staudinger ligation — paired click), MECH-000074 (1,3-dipolar cycloaddition — thermal analog), MECH-000063 (Sonogashira — Cu-acetylide formation shared)
10. REFERENCES: Sharpless 2001 click concept; Rostovtsev/Brooks CuAAC mechanism; DFT studies of metallacycle.

### MECH-000139 — Hetero-Diels–Alder mechanism
1. MECH_ID: MECH-000139
2. NAME: Hetero-Diels–Alder reaction (heterodiene/dienophile with O/N/S in ring → six-membered heterocycle)
3. CLASSIFICATION: pericyclic; cycloaddition; heterocycle synthesis
4. OVERVIEW: Heterodiene (e.g., carbonyl-ene, azadiene, thiazine) or heterodienophile (aldehyde, imine, nitroso) undergoes [4+2] cycloaddition → six-membered ring containing O/N/S; can be stepwise (ionic) rather than concerted.
5. ELEMENTARY_STEPS:
   Concerted pathway (normal electron demand): heterodiene π system + dienophile → six-membered cyclic TS → heterocycle; FMO analysis (heteroatom lowers LUMO/HOMO gap).
   Stepwise ionic pathway (polar heterodienes like carbonyl compounds): heterodienophile O/N lone pair attacks → zwitterion/betaine → ring closure → heterocycle; common for aldehyde/ketone as dienophile.
   Lewis-acid catalysis: activates carbonyl heterodienophile → lowers barrier, improves regio/stereoselectivity.
6. KEY_FEATURES: complements carbocyclic Diels–Alder for O/N heterocycles; stepwise ionic mechanism common for polar partners (debated per substrate — flagged); aza-Diels–Alder (imine dienophile) widely used for piperidines.
7. EVIDENCE_STATUS: established as class; concerted-vs-stepwise character substrate-dependent — flagged (debated); KIE and computation support both pathways in different cases.
8. RELATED_RXN: RXN- hetero-Diels–Alder record (reactions_advanced.md)
9. RELATED_MECH: MECH-000020 (Diels–Alder — carbocyclic parent), MECH-000074 (1,3-dipolar cycloaddition — related cycloaddition)
10. REFERENCES: hetero-Diels–Alder reviews (Boger, Weinreb); FMO analyses.

### MECH-000140 — Ene reaction variants mechanism
1. MECH_ID: MECH-000140
2. NAME: Ene reaction variants (thermal concerted, Lewis-acid-catalyzed stepwise, intramolecular, carbonyl-ene)
3. CLASSIFICATION: pericyclic; ene reaction; variant detail (extends MECH-000072)
4. OVERVIEW: Six-electron pericyclic H-transfer/cyclization; variants include Lewis-acid-catalyzed (stepwise ionic), intramolecular (tethered), carbonyl-ene (carbonyl as enophile), and singlet-oxygen ene (MECH-000073).
5. ELEMENTARY_STEPS:
   Concerted thermal (parent): cyclic six-electron TS — π bond + allylic H transfer + new σ bond; suprafacial allowed.
   Lewis-acid-catalyzed: LA coordinates enophile (carbonyl/imine) → lowers LUMO → stepwise ionic pathway (zwitterion/betaine) competes with or replaces concerted; observed for carbonyl enophiles.
   Intramolecular ene: tethered ene+enophile → fused/bridged rings; often higher yielding, predictable stereochemistry.
   Carbonyl-ene: C=O as enophile → homoallylic alcohol after H-transfer; Lewis acid or high T required; Prins-type overlap debated.
6. KEY_FEATURES: atom-economical C–C/C–O bond formation with H-transfer; stereospecific (suprafacial); Lewis-acid variants can override concerted mechanism → stepwise; industrial relevance (isoprene chemistry, terpene synthesis).
7. EVIDENCE_STATUS: concerted thermal established; LA-catalyzed stepwise strongly supported; concerted-vs-stepwise boundary debated — flagged (debated).
8. RELATED_RXN: RXN- ene reaction record (reactions_advanced.md)
9. RELATED_MECH: MECH-000072 (parent ene), MECH-000073 (¹O2 ene), MECH-000139 (hetero-DA — related pericyclic)
10. REFERENCES: ene reaction reviews; LA-catalyzed ene studies.

### MECH-000141 — Ireland–Claisen rearrangement mechanism
1. MECH_ID: MECH-000141
2. NAME: Ireland–Claisen rearrangement (allyl ester → silyl ketene acetal → [3,3] → γ,δ-unsaturated carboxylic acid)
3. CLASSIFICATION: pericyclic; [3,3]-sigmatropic; carbonyl synthesis
4. OVERVIEW: Allyl ester deprotonated α to ester → O-silylated ketene acetal (Ireland intermediate) → [3,3]-sigmatropic rearrangement → silyl ester of γ,δ-unsaturated acid → hydrolysis → carboxylic acid.
5. ELEMENTARY_STEPS:
   Step 1 (ketene acetal formation): LDA/NaHMDS deprotonates ester α-C → (E) or (Z) ester enolate → TMSCl/TBSCl traps O → silyl ketene acetal.
   Step 2 ([3,3]-sigmatropic): concerted chair-like six-membered TS → new C–C bond at γ-position → silyl ester.
   Step 3 (workup): hydrolysis/acid → γ,δ-unsaturated carboxylic acid.
   Stereochemistry: (E)-ketene acetal → anti product; (Z) → syn; chair TS controls; Ireland–Claisen is the ester-substrate variant of Claisen.
6. KEY_FEATURES: converts allyl esters to γ,δ-unsaturated acids (homologation + C–C); ketene acetal geometry determines stereochemistry predictably; more versatile than parent Claisen (ester enolate vs vinyl ether); Ireland–Claisen–Johnson variants combine with orthoester.
7. EVIDENCE_STATUS: established; chair TS and E/Z stereochemical mapping confirmed.
8. RELATED_RXN: RXN- Claisen family record (reactions_advanced.md)
9. RELATED_MECH: MECH-000075 (parent Claisen), MECH-000142 (Eschenmoser), MECH-000143 (Johnson), MECH-000144 (Carroll)
10. REFERENCES: Ireland 1976; Ireland–Claisen reviews (Ireland, Wipf).

### MECH-000142 — Eschenmoser–Claisen rearrangement mechanism
1. MECH_ID: MECH-000142
2. NAME: Eschenmoser–Claisen rearrangement (allylic alcohol + N,N-dimethylacetamide acetal → amide via [3,3]; "amide Claisen")
3. CLASSIFICATION: pericyclic; [3,3]-sigmatropic; amide synthesis
4. OVERVIEW: Allylic alcohol reacts with N,N-dimethylacetamide dimethyl acetal (DMAD) → mixed acetal → [3,3]-sigmatropic rearrangement → γ,δ-unsaturated amide after workup; gives amides directly (unlike Ireland's acids).
5. ELEMENTARY_STEPS:
   Step 1 (acetal formation): allylic alcohol + DMAD → allyl-N,N-dimethylacetamide acetal (transmetalation of allyl group).
   Step 2 ([3,3]-sigmatropic): concerted six-membered TS (like Ireland but with N,O-acetal) → γ,δ-unsaturated amide.
   Step 3 (workup): hydrolysis → amide/acid depending on conditions.
   Stereochemistry: chair TS; E/Z of allylic alcohol maps to product syn/anti.
6. KEY_FEATURES: direct amide synthesis (vs Ireland's acid); "amide Claisen" gives γ,δ-unsaturated amides — peptide/homoallylic amide precursors; Johnson–Claisen variant uses orthoesters for esters.
7. EVIDENCE_STATUS: established; mechanism parallels Ireland–Claisen.
8. RELATED_RXN: RXN- Claisen family record (reactions_advanced.md)
9. RELATED_MECH: MECH-000075 (parent Claisen), MECH-000141 (Ireland), MECH-000143 (Johnson), MECH-000144 (Carroll)
10. REFERENCES: Eschenmoser 1964; amide Claisen reviews.

### MECH-000143 — Johnson–Claisen rearrangement mechanism
1. MECH_ID: MECH-000143
2. NAME: Johnson–Claisen rearrangement (allylic alcohol + orthoester + acid → ketene acetal → [3,3] → γ,δ-unsaturated ester)
3. CLASSIFICATION: pericyclic; [3,3]-sigmatropic; ester synthesis
4. OVERVIEW: Allylic alcohol + trialkyl orthoacetate/propionate + acid → ketene acetal (transacetalization) → [3,3]-sigmatropic → γ,δ-unsaturated ester; acid-catalyzed variant of Ireland–Claisen for esters.
5. ELEMENTARY_STEPS:
   Step 1 (ketene acetal formation): ROCH(OR)2 + allylic alcohol + acid → allyl ketene acetal + 2 ROH (acid catalysis, removal of alcohol drives).
   Step 2 ([3,3]-sigmatropic): concerted chair-like six-membered TS → γ,δ-unsaturated ester.
   Step 3 (no separate hydrolysis needed): product is ester directly (ketene acetal O-alkyl retained).
   Stereochemistry: chair TS; E/Z ketene acetal geometry maps to anti/syn product.
6. KEY_FEATURES: acid-catalyzed (no strong base needed — milder than Ireland); direct ester formation; orthoester choice sets ester alkoxy group; classic for γ,δ-unsaturated ester synthesis.
7. EVIDENCE_STATUS: established; mechanism parallels Ireland (same [3,3] topology).
8. RELATED_RXN: RXN- Claisen family record (reactions_advanced.md)
9. RELATED_MECH: MECH-000075 (parent Claisen), MECH-000141 (Ireland), MECH-000142 (Eschenmoser), MECH-000144 (Carroll)
10. REFERENCES: Johnson 1970; orthoester Claisen reviews.

### MECH-000144 — Carroll rearrangement mechanism
1. MECH_ID: MECH-000144
2. NAME: Carroll rearrangement (allyl β-ketoester → γ,δ-unsaturated β-ketoester/ketone via [3,3] of enol form)
3. CLASSIFICATION: pericyclic; [3,3]-sigmatropic; decarboxylative rearrangement
4. OVERVIEW: Allyl acetoacetate-type β-ketoester → enol form undergoes [3,3] → γ,δ-unsaturated β-ketoester → decarboxylation → γ,δ-unsaturated ketone; Carroll = Claisen with β-ketoester enol.
5. ELEMENTARY_STEPS:
   Step 1 (enol formation): β-ketoester tautomerizes to enol (allylic ester enol).
   Step 2 ([3,3]-sigmatropic): enol π system + allyl group rearranges → γ,δ-unsaturated β-ketoester.
   Step 3 (decarboxylation): β-ketoester decarboxylates → γ,δ-unsaturated ketone.
   Driven by decarboxylation; Carroll–Eschenmoser variant uses amide acetal for amide products.
6. KEY_FEATURES: one-pot γ,δ-unsaturated ketone from allyl alcohol + β-ketoester (via acylation then rearrangement); decarboxylation drives reaction; related to Ireland/Johnson but via enol tautomer.
7. EVIDENCE_STATUS: established; mechanism parallels Claisen family.
8. RELATED_RXN: RXN- Carroll rearrangement record (reactions_advanced.md)
9. RELATED_MECH: MECH-000075 (parent Claisen), MECH-000141/142/143 (Claisen variants), MECH-000083/84 (Wolff/Arndt–Eistert — decarboxylative homologation parallels)
10. REFERENCES: Carroll 1941; Carroll–Eschenmoser reviews.

### MECH-000145 — Nazarov cyclization mechanism
1. MECH_ID: MECH-000145
2. NAME: Nazarov cyclization (divinyl ketone → pentadienyl cation → 4π conrotatory electrocyclization → cyclopentenone)
3. CLASSIFICATION: pericyclic; electrocyclization; cationic cyclization
4. OVERVIEW: Divinyl ketone activated by Lewis acid → pentadienyl cation → 4π electrocyclization (conrotatory) → cyclobutenyl cation → deprotonation → cyclopentenone.
5. ELEMENTARY_STEPS:
   Step 1 (cation formation): Lewis acid coordinates carbonyl O → divinyl ketone → pentadienyl cation (4π system).
   Step 2 (electrocyclization): conrotatory 4π ring closure → cyclobutenyl cation → cyclopentenyl cation (ring expansion via C–C bond formation).
   Step 3 (deprotonation): loss of α-H → cyclopentenone.
   Stereochemistry: conrotatory (4π thermal); substituents control facial selectivity; asymmetric Nazarov via chiral Lewis acids.
6. KEY_FEATURES: cationic 4π electrocyclization — polarity-reversed Diels–Alder equivalent for cyclopentenones; Lewis acid essential; used in terpenoid/prostaglandin synthesis.
7. EVIDENCE_STATUS: established; conrotatory mode confirmed by stereochemistry; cation intermediate supported by computation.
8. RELATED_RXN: RXN- Nazarov record (reactions_advanced.md)
9. RELATED_MECH: MECH-000020 (Diels–Alder — related pericyclic topology), MECH-000133/134 (cationic cyclizations — different mechanism)
10. REFERENCES: Nazarov 1941; Nazarov reviews (Tius, West).

### MECH-000146 — Ramberg–Backlund reaction mechanism
1. MECH_ID: MECH-000146
2. NAME: Ramberg–Backlund reaction (α-halo sulfone → carbanion → episulfone → SO2 extrusion → alkene)
3. CLASSIFICATION: rearrangement; extrusion; alkene synthesis
4. OVERVIEW: α-Halo sulfone deprotonated → carbanion displaces halide intramolecularly (SN2) → three-membered episulfone (thiirane dioxide) → cheletropic SO2 extrusion → alkene.
5. ELEMENTARY_STEPS:
   Step 1 (deprotonation): base removes α-H of α-halo sulfone → carbanion.
   Step 2 (intramolecular SN2): carbanion displaces halide → episulfone (thiirane 1,1-dioxide).
   Step 3 (cheletropic extrusion): episulfone loses SO2 (concerted cheletropic — SO2 takes lone pair) → alkene.
   Variant: one-pot Ramberg–Backlund (sulfone formation + halogenation + rearrangement); Julia–Kocienski uses phenylsulfone variant for alkenes.
6. KEY_FEATURES: reliable alkene synthesis from sulfones; episulfone intermediate is the strained ring driving SO2 extrusion; stereospecific (retention of alkene geometry from sulfone); Julia–Kocienski modification uses benzothiazolyl sulfone for better elimination.
7. EVIDENCE_STATUS: established; episulfone intermediate confirmed; SO2 extrusion is cheletropic (pericyclic).
8. RELATED_RXN: RXN- Ramberg–Backlund record (reactions_advanced.md)
9. RELATED_MECH: MECH-000095 (cheletropic extrusion — SO2 extrusion parent), MECH-000001 (SN2 — ring closure), MECH-000084 (Arndt–Eistert — homologation/extrusion parallels)
10. REFERENCES: Ramberg–Backlund 1940; sulfone-to-alkene reviews (Julia, Kocienski).

### MECH-000147 — Barton decarboxylation variants mechanism
1. MECH_ID: MECH-000147
2. NAME: Barton decarboxylation variants (thiohydroxamate ester photolysis → acyloxy radical → decarboxylation → radical capture; variants: Barton–Zard pyrrole, Barton decarboxylation–halogenation, Barton–McCombie deoxygenation)
3. CLASSIFICATION: radical chemistry; photochemical; decarboxylation variants (extends MECH-000085)
4. OVERVIEW: Carboxylic acid → thiohydroxamate ester → hv → S–N bond cleavage → acyloxy radical → CO2 loss → carbon radical → H-abstraction (Barton decarboxylation) or halogen capture or C–C coupling; Barton–McCombie is the reverse (deoxygenation).
5. ELEMENTARY_STEPS:
   Step 1 (photolysis): RCO–S–N(O-tolyl)2 + hv → acyloxy radical RCOO• + thiyl radical.
   Step 2 (decarboxylation): RCOO• → R• + CO2 (fast for tertiary/benzylic).
   Step 3 (radical capture): H-atom transfer (Bu3SnH) → R–H (decarboxylation); or Br2/CCl4 → R–X (halogenation); or alkene addition → C–C bond.
   Barton–Zard variant: dithio ester + isocyanoacetate → pyrrole via radical cascade.
   Barton–McCombie: xanthate ester + Bu3SnH → radical → H-abstraction → deoxygenation (reverse polarity).
6. KEY_FEATURES: mild decarboxylation (vs Kolbe electrolysis); radical intermediates enable remote functionalization; thiohydroxamate is traceless activating group; Barton–Zard gives pyrroles regioselectively.
7. EVIDENCE_STATUS: established; radical intermediates confirmed by EPR/trapping; mechanism variants well characterized.
8. RELATED_RXN: RXN- decarboxylation records (reactions_advanced.md)
9. RELATED_MECH: MECH-000085 (parent Barton), MECH-000086 (Hunsdiecker — ionic/SET contrast), MECH-000006/07 (radical chain — related radical chemistry)
10. REFERENCES: Barton 1960; Barton–Zard pyrrole synthesis; McCombie deoxygenation reviews.

### MECH-000148 — Hunsdiecker reaction variants mechanism
1. MECH_ID: MECH-000148
2. NAME: Hunsdiecker reaction variants (Ag carboxylate + Br2 → alkyl bromide + CO2; Kochi modification uses Pb(OAc)4; Simonini uses I2; Criegee uses HgO)
3. CLASSIFICATION: decarboxylative halogenation; radical/ionic debate; variants (extends MECH-000086)
4. OVERVIEW: Silver (or Pb/Hg) carboxylate + halogen → acyl hypohalite → R–CO–O–X → decarboxylation → R• → R–X; variants differ in metal carboxylate and halogen source.
5. ELEMENTARY_STEPS:
   Step 1 (acyl hypohalite formation): RCOOAg + Br2 → RCOOBr + AgBr.
   Step 2 (decarboxylation): RCOOBr → R• + CO2 + Br• (or concerted R–Br + CO2 — mechanism debated).
   Step 3 (radical capture): R• + Br• → R–Br (or cage recombination).
   Kochi variant: Pb(OAc)4 + LiCl/LiBr → radical decarboxylation–halogenation (works for carboxylic acids directly).
   Simonini variant: I2 instead of Br2 → alkyl iodides.
   Mechanism debate: concerted vs radical pair vs SET — substrate-dependent (see EVIDENCE_STATUS).
6. KEY_FEATURES: classical decarboxylative halogenation; metal carboxylate activates C–COO bond; Kochi modification avoids silver; stereochemistry often scrambled (radical) but some retention observed → mechanism varies.
7. EVIDENCE_STATUS: reaction established; mechanism (concerted vs radical vs SET) debated — flagged (debated); evidence supports radical pair for Ag/Hg salts, SET for Pb variants.
8. RELATED_RXN: RXN- Hunsdiecker records (reactions_advanced.md)
9. RELATED_MECH: MECH-000086 (parent Hunsdiecker/Borodine), MECH-000147 (Barton — radical decarboxylation parallel), MECH-000116 (oxidative addition — SET parallels)
10. REFERENCES: Hunsdiecker 1942; Kochi 1965; Criegee 1953; decarboxylative halogenation reviews.

### MECH-000149 — Wacker oxidation mechanism detail
1. MECH_ID: MECH-000149
2. NAME: Wacker oxidation detail (PdCl2/CuCl2/O2: alkene → methyl ketone; chloride effect, β-H elimination, reoxidation cycle)
3. CLASSIFICATION: organometallic; industrial oxidation; mechanism detail (extends MECH-000091)
4. OVERVIEW: Terminal alkene → methyl ketone via Pd(II)-catalyzed oxypalladation → β-hydride elimination → Pd(0) → reoxidation by Cu(II)/O2; chloride concentration controls regioselectivity and rate.
5. ELEMENTARY_STEPS:
   Step 1 (alkene coordination): PdCl2 coordinates terminal alkene.
   Step 2 (oxypalladation): water/hydroxide attacks coordinated alkene (Markovnikov — Pd to less substituted C) → β-hydroxyalkyl-Pd.
   Step 3 (β-hydride elimination): Pd–C β-H transfer → enol → tautomerizes to methyl ketone; Pd(0) formed.
   Step 4 (reoxidation): Pd(0) + 2 Cu(II) → Pd(II) + 2 Cu(I); Cu(I) + O2 → Cu(II) + H2O (Cu cycle closes).
   Chloride effect: high Cl− favors oxypalladation over Wacker-type chlorohydrin; low Cl− gives different products; explains industrial conditions (high water, Cl− buffer).
6. KEY_FEATURES: anti-Markovnikov hydration alternative (Markovnikov ketone); industrial process for acetaldehyde (ethylene) and methyl ketones; chloride/pH control is the practical key; mechanism distinguishes from acid hydration (MECH-000026).
7. EVIDENCE_STATUS: established; oxypalladation and β-H elimination confirmed; exact oxypalladation regiochemistry (Markovnikov) debated in some substrates — flagged (debated).
8. RELATED_RXN: RXN- Wacker oxidation record (reactions_advanced.md)
9. RELATED_MECH: MECH-000091 (parent Wacker), MECH-000115 (β-H elimination — step 3), MECH-000116 (oxidative addition — Pd redox parallels), MECH-000026 (acid hydration — product contrast)
10. REFERENCES: Smidt 1962 (Wacker process); Tsuji Wacker reviews; industrial acetaldehyde process.

### MECH-000150 — Hydrocyanation mechanism detail
1. MECH_ID: MECH-000150
2. NAME: Hydrocyanation detail (Ni-catalyzed HCN addition to alkene/alkyne → nitrile; DuPont adiponitrile process; phosphite/phosphine ligands)
3. CLASSIFICATION: organometallic; industrial hydrocyanation; mechanism detail (extends MECH-000090)
4. OVERVIEW: Ni(0) catalyst + HCN + alkene → alkyl nickel → reductive elimination → nitrile; butadiene + 2 HCN → adiponitrile (DuPont process); ligand and isomerization control regioselectivity.
5. ELEMENTARY_STEPS:
   Step 1 (HCN oxidative addition): Ni(0)L2 + HCN → Ni(II)(H)(CN)L2.
   Step 2 (alkene coordination/insertion): alkene coordinates → migratory insertion into Ni–H → alkyl Ni.
   Step 3 (CN transfer/reductive elimination): CN migrates to alkyl → reductive elimination → nitrile + Ni(0).
   Isomerization: π-allyl Ni intermediates allow double-bond migration → linear vs branched nitrile control; ligand (phosphite vs phosphine) tunes regioselectivity.
   Adiponitrile process: butadiene hydrocyanation twice → NC-(CH2)4-CN; second HCN addition to intermediate alkene.
6. KEY_FEATURES: industrial route to adiponitrile (nylon-6,6 precursor); HCN activation via oxidative addition (not σ-bond metathesis for Ni(0)); ligand-controlled linear selectivity; mechanistic detail explains industrial ligand choice.
7. EVIDENCE_STATUS: established; oxidative addition/migratory insertion/reductive elimination confirmed; exact CN-transfer step debated — flagged (debated).
8. RELATED_RXN: RXN- hydrocyanation record (reactions_advanced.md)
9. RELATED_MECH: MECH-000090 (parent hydrocyanation), MECH-000102 (migratory insertion), MECH-000116 (oxidative addition), MECH-000104 (chain walking — isomerization parallels)
10. REFERENCES: Drinkard 1976 (DuPont process); hydrocyanation reviews (Tolman, Godard).

### MECH-000151 — Hydroformylation mechanism detail
1. MECH_ID: MECH-000151
2. NAME: Hydroformylation detail (Rh/Co carbonyl: alkene + CO + H2 → aldehyde; regioselectivity, hydroacylation, ligand effects)
3. CLASSIFICATION: organometallic; industrial oxo process; mechanism detail (extends MECH-000058)
4. OVERVIEW: RhH(CO)(PPh3)3 active species → alkene coordination → migratory insertion → CO coordination → CO insertion → H2 oxidative addition → reductive elimination → aldehyde; ligand and pressure control l:b ratio.
5. ELEMENTARY_STEPS:
   Step 1 (catalyst activation): RhH(CO)(PPh3)3 loses PPh3 → 16e active RhH(CO)L2.
   Step 2 (alkene coordination): alkene binds vacant site → Rh-alkyl after migratory insertion (1,2 vs 2,1 — see MECH-000103).
   Step 3 (CO coordination/insertion): CO binds → migratory insertion → acyl Rh.
   Step 4 (H2 oxidative addition): H2 adds → dihydride acyl.
   Step 5 (reductive elimination): aldehyde RCHO released + RhH regenerated.
   Regioselectivity: bulky phosphites/phosphines favor linear aldehyde (l:b ratio); Rh/Co choice (Rh more active, Co cheaper); hydroacylation variant gives ketones.
6. KEY_FEATURES: industrial oxo process (propene → butyraldehyde → 2-ethylhexanol); ligand design controls linear selectivity; rate-limiting step debated (H2 oxidative addition vs CO insertion — flagged); hydroformylation of internal alkenes gives branched products.
7. EVIDENCE_STATUS: established; catalytic cycle confirmed; rate-limiting step debated — flagged (debated); ligand effects well documented.
8. RELATED_RXN: RXN- hydroformylation record (reactions_advanced.md)
9. RELATED_MECH: MECH-000058 (parent hydroformylation), MECH-000102 (migratory insertion), MECH-000103 (regiochemistry), MECH-000116 (oxidative addition — H2 step)
10. REFERENCES: Heck/Roelen 1938; hydroformylation reviews (van Leeuwen, Clarke).

### MECH-000152 — Monsanto carbonylation mechanism detail
1. MECH_ID: MECH-000152
2. NAME: Monsanto acetic acid process mechanism (Rh-catalyzed methanol carbonylation; Cativa Ir variant)
3. CLASSIFICATION: organometallic; industrial carbonylation; mechanism detail
4. OVERVIEW: Methanol + CO → acetic acid via Rh-catalyzed carbonylation: CH3I oxidative addition → methyl migration to CO → acetyl → reductive elimination → acetyl iodide → hydrolysis → AcOH + HI regeneration; Cativa uses Ir with Ru promoter.
5. ELEMENTARY_STEPS:
   Step 1 (iodide promotion): HI converts MeOH → CH3I in situ.
   Step 2 (oxidative addition): Rh(I) + CH3I → Rh(III)(CH3)(I).
   Step 3 (CO coordination/methyl migration): CO coordinates → CH3 migrates to CO → acetyl Rh.
   Step 4 (reductive elimination): CH3COI released → Rh(I) regenerated.
   Step 5 (hydrolysis): CH3COI + H2O → CH3COOH + HI.
   Cativa variant: Ir catalyst + Ru promoter; Ir more stable, less water-sensitive; mechanism similar but Ir–CO bond stronger.
   Monsanto vs Cativa: Rh (Monsanto) vs Ir (Cativa) — Ir gives higher selectivity at lower water; both share OA/migratory insertion/RE cycle.
6. KEY_FEATURES: industrial acetic acid process (Monsanto 1970, Cativa 1996); iodide is essential promoter (not catalyst); methyl migration is rate-limiting for Rh; Cativa Ir variant dominant today.
7. EVIDENCE_STATUS: established; catalytic cycle confirmed by labeling and kinetics; rate-limiting step substrate/catalyst-dependent — flagged (debated).
8. RELATED_RXN: RXN- Monsanto acetic acid record (reactions_advanced.md)
9. RELATED_MECH: MECH-000055 (OA/RE framework), MECH-000102 (migratory insertion — methyl migration), MECH-000116 (oxidative addition detail)
10. REFERENCES: Forster/Cobley Monsanto; Jones Cativa; carbonylation reviews.

### MECH-000153 — Reppe chemistry / vinylation mechanism
1. MECH_ID: MECH-000153
2. NAME: Reppe chemistry / vinylation (acetylene chemistry: vinylation of alcohols/acids/amines, Reppe carbonylation, cyclooligomerization)
3. CLASSIFICATION: industrial chemistry; acetylene activation; named-process family
4. OVERVIEW: Walter Reppe's acetylene chemistry: (1) vinylation — nucleophilic addition to acetylene → vinyl ethers/esters/amines; (2) Reppe carbonylation — acetylene + CO + nucleophile → acrylic acid derivatives; (3) cyclooligomerization — acetylene → benzene/cyclooctatetraene via metal catalysis.
5. ELEMENTARY_STEPS:
   Vinylation (acid/base catalyzed): ROH/RCOOH/RNH2 adds across C≡CH → vinyl ether/ester/amine; base route via acetylide nucleophile; acid route via vinyl cation (see MECH-ReppeVinylation in RXN files).
   Reppe carbonylation: acetylene + CO + H2O (or alcohol) → acrylic acid/acrylate via metal-catalyzed insertion (Ni/Co carbonyl).
   Cyclooligomerization: acetylene + Ni(CN)2 or Co catalyst → benzene (cyclotrimerization) or cyclooctatetraene (tetramerization) via metallacycle intermediates.
   Hydroformylation-type additions of acetylene give aldehydes/ketones.
6. KEY_FEATURES: acetylene was the pre-ethylene feedstock; Reppe chemistry enabled vinyl monomers (PVC via vinyl chloride, PVA via vinyl acetate); modern relevance mostly historical but vinylation still used for specialty vinyl ethers.
7. EVIDENCE_STATUS: established (industrial processes); cyclooligomerization metallacycle mechanism supported; vinylation mechanism simple electrophilic/nucleophilic addition.
8. RELATED_RXN: RXN- Reppe vinylation record (reactions_advanced.md)
9. RELATED_MECH: MECH-000102 (migratory insertion — carbonylation parallels), MECH-000066 (metathesis — metallacycle analog), MECH-000059 (olefin metathesis — related metal-acetylene chemistry)
10. REFERENCES: Reppe 1956 (acetylene chemistry); vinylation reviews; cyclooligomerization studies (Wilke).

### MECH-000154 — Alkene isomerization mechanism
1. MECH_ID: MECH-000154
2. NAME: Alkene isomerization (double-bond migration: terminal → internal; cis/trans; acid, base, or metal-catalyzed)
3. CLASSIFICATION: pericyclic/ionic/organometallic; isomerization; mechanism family
4. OVERVIEW: Alkene double bond migrates along carbon chain via three mechanisms: (1) acid-catalyzed carbocation, (2) base-catalyzed allylic anion, (3) metal-catalyzed π-allyl/hydride (β-H elimination/reinsertion); product distribution thermodynamic.
5. ELEMENTARY_STEPS:
   Acid-catalyzed: H+ adds → carbocation → deprotonation at different C → isomerized alkene; Markovnikov cation rearranges.
   Base-catalyzed: strong base removes allylic H → allylic anion → reprotonation at different position → isomerized alkene.
   Metal-catalyzed (most common): metal hydride adds to alkene → alkyl metal → β-H elimination at different position → isomerized alkene + M–H; π-allyl intermediates for allylic isomerization; chain walking (MECH-000104) is the polymerization analog.
   Thermodynamic control: more substituted/internal alkenes favored; cis/trans equilibrium via rotation or reversible addition.
6. KEY_FEATURES: ubiquitous side reaction in metal-catalyzed reactions (hydroformylation, polymerization); industrial isomerization of 1-butene → 2-butene (for adiponitrile); stereoselective isomerization via chiral catalysts emerging.
7. EVIDENCE_STATUS: established; three mechanisms well documented; metal-catalyzed pathway most common under catalytic conditions.
8. RELATED_RXN: RXN- alkene isomerization record (reactions_advanced.md)
9. RELATED_MECH: MECH-000104 (chain walking — polymerization analog), MECH-000115 (β-H elimination — metal mechanism step), MECH-000102/103 (insertion reverse)
10. REFERENCES: isomerization reviews; industrial 1-butene isomerization.

### MECH-000155 — Ring-opening metathesis polymerization (ROMP) detail
1. MECH_ID: MECH-000155
2. NAME: ROMP detail (ring-opening metathesis polymerization; strained cyclic olefins → linear polymers via Chauvin mechanism)
3. CLASSIFICATION: organometallic; polymerization; mechanism detail (extends MECH-000066/059)
4. OVERVIEW: Strained cyclic olefin (norbornene, cyclooctene, dicyclopentadiene) undergoes ring-opening metathesis with metal alkylidene → linear polymer with unsaturation in backbone; living ROMP possible with well-defined catalysts.
5. ELEMENTARY_STEPS:
   Step 1 (catalyst activation): metal alkylidene M=CHR + monomer → metallacyclobutane → productive metathesis opens ring → new alkylidene at chain end.
   Step 2 (propagation): repeated metathesis — each monomer inserts via [2+2] cycloaddition/cycloreversion → polymer chain grows by one monomer per cycle.
   Step 3 (chain transfer/termination): chain transfer to solvent/alkene or addition of aldehyde (for functionalized chain ends) terminates; living ROMP retains active alkylidene.
   Regioselectivity: head-to-tail vs head-to-head depends on monomer/catalyst; tacticity controlled by catalyst symmetry.
6. KEY_FEATURES: ring strain drives polymerization (relieves ~5–7 kcal/mol for norbornene); living ROMP gives narrow PDI and end-group control; used for polynorbornene, polydicyclopentadiene (impact modifiers), biomedical polymers.
7. EVIDENCE_STATUS: established; Chauvin mechanism confirmed; living character depends on catalyst stability — flagged (catalyst-dependent).
8. RELATED_RXN: RXN- ROMP record (reactions_advanced.md)
9. RELATED_MECH: MECH-000059 (olefin metathesis — Chauvin parent), MECH-000066 (RCM — related metathesis), MECH-000096 (GTP — other living polymerization)
10. REFERENCES: Grubbs ROMP reviews; living ROMP studies.

### MECH-000156 — Nitroxide-mediated polymerization (NMP) mechanism
1. MECH_ID: MECH-000156
2. NAME: Nitroxide-mediated polymerization (NMP; TEMPO-mediated controlled radical polymerization)
3. CLASSIFICATION: polymer chemistry; controlled radical polymerization; mechanism detail
4. OVERVIEW: Stable nitroxide radical (TEMPO) reversibly caps growing polymer radical → dormant species ↔ active radical equilibrium; thermal self-initiation or initiator-started; controlled MW, narrow PDI.
5. ELEMENTARY_STEPS:
   Step 1 (initiation): thermal decomposition of alkoxyamine initiator (or AIBN/TEMPO adduct) → polymer radical + nitroxide.
   Step 2 (propagation): polymer radical adds monomer → chain grows.
   Step 3 (reversible deactivation): TEMPO radical combines with chain-end radical → alkoxyamine dormant species; equilibrium favors dormant → controlled radical concentration.
   Step 4 (reinitiation): dormant alkoxyamine thermally cleaves → new chain radical → propagation continues.
   Rate control: [TEMPO]/[initiator] ratio sets rate; temperature controls equilibrium; no catalyst needed (unlike ATRP).
6. KEY_FEATURES: metal-free controlled radical polymerization; TEMPO is persistent radical; works for styrenics, acrylates; simpler than ATRP (no metal); limited to monomers with sufficient propagation rate.
7. EVIDENCE_STATUS: established; equilibrium mechanism confirmed by EPR and kinetics; persistent radical effect explains narrow PDI.
8. RELATED_RXN: RXN- NMP record (reactions_advanced.md)
9. RELATED_MECH: MECH-000097 (ATRP — metal-mediated analog), MECH-000098 (RAFT — degenerative transfer analog), MECH-000099 (living anionic — contrast)
10. REFERENCES: Hawker/F ukuda NMP reviews; TEMPO chemistry.

### MECH-000157 — Atom transfer radical addition (ATRA/ATRC) mechanism
1. MECH_ID: MECH-000157
2. NAME: Atom transfer radical addition/addition–cyclization (ATRA/ATRC; Cu-catalyzed addition of CCl4/CBr4 to alkenes; Kharasch chemistry)
3. CLASSIFICATION: radical chemistry; atom transfer; addition/cyclization
4. OVERVIEW: Cu(I)/Cu(II) redox couple mediates atom transfer: alkyl halide + Cu(I) → radical + Cu(II); radical adds to alkene → new radical abstracts halogen from Cu(II) → product + Cu(I); ATRA = addition, ATRC = intramolecular cyclization.
5. ELEMENTARY_STEPS:
   Step 1 (atom transfer to metal): R–X + Cu(I)L → R• + X–Cu(II)L (halogen abstraction).
   Step 2 (radical addition): R• adds to alkene C=C → carbon-centered radical (Markovnikov — more substituted radical).
   Step 3 (atom transfer back): new radical abstracts X from X–Cu(II) → product + Cu(I) regenerated.
   ATRC variant: radical adds intramolecularly to tethered alkene → cyclic product; used for pyrrolidine/tetrahydrofuran synthesis.
   Cu-free variants: Fe, Ru catalysts; visible-light photoredox ATRA emerging.
6. KEY_FEATURES: atom-economical radical addition (no initiator consumed); Cu redox shuttle; ATRC builds rings stereoselectively; Kharasch 1940s origin; modern photoredox ATRA uses excited-state electron transfer instead of Cu.
7. EVIDENCE_STATUS: established; Cu(I)/Cu(II) shuttle confirmed; radical intermediates supported by EPR/inhibition studies.
8. RELATED_RXN: RXN- ATRA/ATRC records (reactions_advanced.md)
9. RELATED_MECH: MECH-000007 (radical addition — parent), MECH-000097 (ATRP — polymerization analog), MECH-000109 (photoredox — alternative activation)
10. REFERENCES: Kharasch 1947; ATRA/ATRC reviews (Seidel, Matano).

### MECH-000158 — Chain-growth condensation polymerization mechanism
1. MECH_ID: MECH-000158
2. NAME: Chain-growth condensation polymerization (step-growth monomers polymerized by chain mechanism; e.g., N-heterocyclic polymerization, some polyimides)
3. CLASSIFICATION: polymer chemistry; condensation polymerization; mechanism detail
4. OVERVIEW: Unlike step-growth polycondensation (all monomers react simultaneously), chain-growth condensation has an active chain end that reacts with monomer sequentially — combines condensation chemistry with chain kinetics; rare but important for sequence control.
5. ELEMENTARY_STEPS:
   Step 1 (initiation): initiator or activated monomer creates active chain end (e.g., N-heterocycle ring-opening, activated ester).
   Step 2 (propagation): active chain end attacks monomer → new active end → monomer adds one at a time; small molecule (H2O, ROH) eliminated per step.
   Step 3 (termination): chain end quenched or transfer; living variants possible if end-group stable.
   Example: N-heterocyclic polymerization (AB monomers → polyamides via ring-opening condensation); some polyimides via activated dianhydride+diamine chain mechanism.
6. KEY_FEATURES: combines step-growth monomer design with chain-growth kinetics; can give living/controlled polymerization from condensation monomers; sequence control possible for AB-type monomers; contrasts with step-growth (MECH-CondensationPolymerization in RXN files = traditional nylon/PET).
7. EVIDENCE_STATUS: established for specific systems (N-heterocyclic); general mechanism framework strongly supported; breadth of applicable monomers debated — flagged (emerging).
8. RELATED_RXN: RXN- condensation polymerization records (reactions_advanced.md)
9. RELATED_MECH: MECH-000099 (living anionic — living chain-growth contrast), MECH-000097 (ATRP — controlled radical contrast)
10. REFERENCES: chain-growth condensation reviews; N-heterocyclic polymerization (Waymouth, Tew).

### MECH-000159 — Thiol–ene / thiol–yne click mechanism
1. MECH_ID: MECH-000159
2. NAME: Thiol–ene / thiol–yne click chemistry (radical-mediated hydrothiolation of alkenes/alkynes → thioethers; photo/thermal/base-catalyzed)
3. CLASSIFICATION: click chemistry; radical addition; hydrofunctionalization
4. OVERVIEW: Thiyl radical RS• adds to alkene → carbon radical → H-abstraction from RSH → thioether + new thiyl radical (chain); thiol–yne gives vinyl sulfide then dithioether; metal-free click alternative to CuAAC.
5. ELEMENTARY_STEPS:
   Step 1 (thiyl radical generation): photoinitiator or thermal/base generates RS• from RSH.
   Step 2 (radical addition): RS• adds to C=C → carbon-centered radical (anti-Markovnikov — S to less substituted C).
   Step 3 (H-abstraction): carbon radical abstracts H from RSH → thioether product + RS• regenerated (chain propagation).
   Thiol–yne variant: first addition → vinyl sulfide radical → second H-abstraction → vinyl sulfide; or second thiol addition → 1,2-dithioether.
   Mechanism can be step-growth (radical) or chain (photoinitiated); base-catalyzed thiol-Michael is different (nucleophilic, not radical).
6. KEY_FEATURES: metal-free, bioorthogonal-compatible; fast, high-yielding; used for polymer network formation, surface modification, bioconjugation; thiol–yne gives regioselective vinyl sulfides/dithioethers.
7. EVIDENCE_STATUS: established; radical chain mechanism confirmed by kinetics/EPR; thiol–yne regioselectivity mechanism supported.
8. RELATED_RXN: RXN- thiol-ene/thiol-yne records (reactions_advanced.md)
9. RELATED_MECH: MECH-000007 (radical addition — parent), MECH-000006 (radical chain — related), MECH-000120 (Michael — thiol-Michael nucleophilic analog)
10. REFERENCES: Hoyle/ Bowman thiol-ene click reviews; thiol-yne studies.

### MECH-000160 — Photoredox catalysis variants mechanism
1. MECH_ID: MECH-000160
2. NAME: Photoredox catalysis variants (oxidative vs reductive quenching cycles; dual catalysis; energy-transfer photoredox)
3. CLASSIFICATION: photochemistry; SET catalysis; mechanism variants (extends MECH-000109)
4. OVERVIEW: Photoexcited catalyst undergoes oxidative quenching (e− donation to substrate) or reductive quenching (e− acceptance from substrate); variants include dual catalysis (photoredox + nickel/palladium), energy-transfer sensitization, and photoredox–HAT.
5. ELEMENTARY_STEPS:
   Oxidative quenching cycle: *PC + Sub → PC•+ + Sub•− (PC donates e−); PC•+ oxidizes sacrificial donor or substrate → PC regenerated.
   Reductive quenching cycle: *PC + Donor → PC•− + Donor•+ (PC accepts e−); PC•− reduces substrate → PC regenerated.
   Dual catalysis: photoredox generates radical/ion → captured by Ni/Pd for cross-coupling (e.g., dual Ni/photoredox C–N coupling).
   Energy-transfer variant: *PC transfers energy to substrate → triplet substrate → reaction (distinct from SET — see MECH-000110).
   HAT variant: excited PC abstracts H-atom → radical pair → bond formation.
6. KEY_FEATURES: mild redox conditions via visible light; radical intermediates enable unconventional bond formations; dual catalysis merges photoredox with cross-coupling; oxidative vs reductive quenching determines which substrate is activated.
7. EVIDENCE_STATUS: established; quenching pathways confirmed by Stern–Volmer and transient spectroscopy; dual catalysis mechanism strongly supported.
8. RELATED_RXN: RXN- photoredox records (reactions_advanced.md)
9. RELATED_MECH: MECH-000109 (parent photoredox), MECH-000110 (energy transfer — complementary), MECH-000073 (¹O2 — related photochemistry), MECH-000061–065 (cross-couplings — dual catalysis partners)
10. REFERENCES: MacMillan/Yoon photoredox reviews; dual catalysis studies.

### MECH-000161 — Energy transfer mechanism variants
1. MECH_ID: MECH-000161
2. NAME: Energy transfer variants (Dexter vs Förster; triplet–triplet annihilation upconversion detail; sensitized energy pooling)
3. CLASSIFICATION: photophysics; energy transfer; mechanism variants (extends MECH-000110)
4. OVERVIEW: Energy transfer from excited donor to acceptor via two mechanisms: Förster (dipole–dipole, long-range, singlet) vs Dexter (electron exchange, short-range, triplet); TTA-UC converts two triplets → one singlet + ground state.
5. ELEMENTARY_STEPS:
   Förster resonance energy transfer (FRET): dipole–dipole coupling → singlet excited donor transfers energy to singlet acceptor; rate ∝ 1/R6; requires spectral overlap; used in biosensors.
   Dexter energy transfer: electron exchange requires orbital overlap → short-range (~10 Å); enables triplet–triplet transfer (spin allowed); mechanism for triplet sensitization.
   TTA-UC: two triplet acceptors annihilate → one singlet excited + one ground state → upconverted emission at shorter wavelength; requires triplet sensitizer + annihilator.
   Sensitized energy pooling: multiple donors → single acceptor → enhanced acceptor emission.
6. KEY_FEATURES: FRET vs Dexter distinguished by distance dependence (R6 vs exponential); TTA-UC enables NIR-to-visible upconversion; sensitization mechanism for many photochemical reactions (Paternò–Büchi, di-π-methane).
7. EVIDENCE_STATUS: established; Förster/Dexter mechanisms textbook; TTA-UC kinetics confirmed.
8. RELATED_RXN: RXN- energy transfer records (reactions_advanced.md)
9. RELATED_MECH: MECH-000110 (parent energy transfer), MECH-000111 (Norrish — sensitized carbonyl), MECH-000112/113 (sensitized reactions)
10. REFERENCES: Förster 1948; Dexter 1953; TTA-UC reviews (Schmidt, Baluschev).

### MECH-000162 — Photosensitized reaction mechanism
1. MECH_ID: MECH-000162
2. NAME: Photosensitized reactions (triplet sensitization of alkenes/carbonyls; energy transfer vs electron transfer sensitization)
3. CLASSIFICATION: photochemistry; sensitization; mechanism family
4. OVERVIEW: Sensitizer absorbs light → transfers energy (triplet) or electron to substrate → reactive excited substrate undergoes reaction; sensitization enables reactions inaccessible by direct excitation (spin-forbidden, low-absorbing substrates).
5. ELEMENTARY_STEPS:
   Step 1 (sensitizer excitation): Sens + hν → 1Sens* → ISC → 3Sens*.
   Step 2 (energy/electron transfer): 3Sens* + Sub → Sens + 3Sub* (Dexter energy transfer) OR Sens•+ + Sub•− (photoinduced electron transfer, PET).
   Step 3 (substrate reaction): excited substrate undergoes pericyclic/radical reaction (cis-trans isomerization, [2+2], Norrish, Paternò–Büchi).
   Quenching: sensitizer regenerated or sacrificial donor/acceptor consumed.
   Examples: benzophenone-sensitized alkene isomerization; Ru(bpy)3-sensitized energy transfer; ¹O2 generation by sensitizer + O2.
6. KEY_FEATURES: sensitization overcomes spin-selection rules; triplet sensitizers (benzophenone, Ru complexes) enable triplet reactions; PET sensitization gives radical ions; ¹O2 sensitization (type II) vs radical sensitization (type I) distinguished.
7. EVIDENCE_STATUS: established; sensitization mechanism confirmed by quenching studies; type I vs II classification well established.
8. RELATED_RXN: RXN- sensitized reaction records (reactions_advanced.md)
9. RELATED_MECH: MECH-000110/161 (energy transfer — mechanism), MECH-000073 (¹O2 ene — type II product), MECH-000111/112/113 (sensitized photochemical reactions)
10. REFERENCES: sensitization reviews; photochemistry textbooks.

### MECH-000163 — Norrish reaction variants mechanism
1. MECH_ID: MECH-000163
2. NAME: Norrish reaction variants (Type I α-cleavage detail; Type II γ-H abstraction; Norrish III intramolecular H-abstraction)
3. CLASSIFICATION: photochemistry; carbonyl photochemistry; mechanism variants (extends MECH-000111)
4. OVERVIEW: Carbonyl photochemistry variants: Type I (α-cleavage → radical pair → decarbonylation or recombination), Type II (γ-H abstraction → 1,4-biradical → cleavage or oxetane/cyclobutanol), Norrish III (intramolecular variant for cyclic ketones).
5. ELEMENTARY_STEPS:
   Type I α-cleavage: n→π* excitation → C–C(=O) bond breaks → acyl-alkyl radical pair → decarbonylation (R• + CO) or cage recombination → products; Norrish Type I gives aldehydes/ketones + CO.
   Type II γ-H abstraction: excited carbonyl abstracts γ-H via six-membered TS → 1,4-biradical → cleavage (Norrish II products) or oxetane formation (Paternò–Büchi overlap) or H-back-transfer → cis-trans isomerization.
   Norrish III: intramolecular variant — cyclic ketone γ-H abstraction → biradical → ring contraction/expansion; used for ring synthesis.
   Quantum yield: Type I ~1 (primary process efficient); Type II depends on γ-H availability.
6. KEY_FEATURES: Norrish I/II are the two classic carbonyl photoreactions; Type II requires γ-H (1,4-biradical); Norrish III gives ring-contracted products; mechanism explains photodegradation of polymers (PE, PS).
7. EVIDENCE_STATUS: established; biradical intermediates confirmed by EPR/time-resolved spectroscopy; Type I vs II assignment well established.
8. RELATED_RXN: RXN- Norrish records (reactions_advanced.md)
9. RELATED_MECH: MECH-000111 (parent Norrish I/II), MECH-000112 (Paternò–Büchi — biradical analog), MECH-000113 (di-π-methane — related photochemistry)
10. REFERENCES: Norrish 1937; carbonyl photochemistry reviews (Turro, Klan).

### MECH-000164 — Paternò–Büchi reaction variants mechanism
1. MECH_ID: MECH-000164
2. NAME: Paternò–Büchi variants (intermolecular/intramolecular oxetane formation; singlet vs triplet excited carbonyl; regioselectivity)
3. CLASSIFICATION: photochemistry; [2+2] cycloaddition; oxetane synthesis; mechanism variants (extends MECH-000112)
4. OVERVIEW: Excited carbonyl (n→π*) + alkene → oxetane via biradical/zwitterion intermediate; variants include intramolecular (tethered → fused oxetanes), triplet vs singlet pathways, and Lewis-acid-catalyzed thermal PB.
5. ELEMENTARY_STEPS:
   Excitation: carbonyl + hν → n→π* triplet (or singlet) excited state.
   Step 1 (addition): excited carbonyl C attacks alkene → biradical (triplet) or zwitterion (singlet/PET).
   Step 2 (ring closure): biradical/zwitterion collapses → oxetane ring.
   Step 3 (regioselectivity): carbonyl O bonds to more substituted alkene C (steric/electronic); triplet biradical gives stepwise character → scrambled stereochemistry possible.
   Intramolecular variant: tethered alkene → fused bicyclic oxetane; used for complex ring systems.
   Lewis-acid thermal PB: LA activates carbonyl → stepwise ionic [2+2] without light.
6. KEY_FEATURES: only photochemical route to oxetanes; triplet biradical mechanism gives moderate stereoselectivity (not concerted); intramolecular versions build fused rings; PB competes with Norrish II and cis-trans isomerization.
7. EVIDENCE_STATUS: established; biradical intermediate confirmed; singlet-vs-triplet pathway substrate-dependent — flagged (debated).
8. RELATED_RXN: RXN- Paternò–Büchi records (reactions_advanced.md)
9. RELATED_MECH: MECH-000112 (parent PB), MECH-000111 (Norrish — competing pathways), MECH-000071 (thermal [2+2] — contrast), MECH-000139 (hetero-DA — related cycloaddition)
10. REFERENCES: Paternò–Büchi 1909; oxetane photochemistry reviews (Griesbeck).

### MECH-000165 — Di-π-methane rearrangement variants mechanism
1. MECH_ID: MECH-000165
2. NAME: Di-π-methane rearrangement variants (1,4-diene → vinylcyclopropane; triplet vs singlet; oxa-di-π-methane; divinylcyclopropane rearrangement relation)
3. CLASSIFICATION: photochemistry; rearrangement; mechanism variants (extends MECH-000113)
4. OVERVIEW: 1,4-diene (divinylcyclopropane-type or acyclic) → vinylcyclopropane via diradical/zwitterion intermediate; variants include triplet-sensitized vs direct excitation, oxa-di-π-methane (carbonyl analog), and di-aza variants.
5. ELEMENTARY_STEPS:
   Excitation: 1,4-diene + hν → excited state (singlet or triplet via sensitizer).
   Step 1 (bond reorganization): one vinyl group migrates → diradical/zwitterion intermediate (cyclopropylcarbinyl-type).
   Step 2 (ring closure): second bond forms → vinylcyclopropane product.
   Triplet pathway: sensitized triplet → diradical intermediate → stepwise; singlet pathway: concerted or zwitterionic.
   Oxa-di-π-methane: carbonyl-containing 1,4-diene → cyclopropane with carbonyl shift; used for cyclopropane synthesis.
   Regioselectivity: migration of less substituted vinyl group preferred; stereochemistry retained from starting diene geometry.
6. KEY_FEATURES: photochemical route to vinylcyclopropanes (strain energy product); triplet sensitization often required; oxa variant gives functionalized cyclopropanes; related to vinylcyclopropane rearrangement (thermal, MECH-000093) but photochemical origin.
7. EVIDENCE_STATUS: established; diradical/zwitterion intermediate supported; singlet-vs-triplet mechanism substrate-dependent — flagged (debated).
8. RELATED_RXN: RXN- di-π-methane records (reactions_advanced.md)
9. RELATED_MECH: MECH-000113 (parent di-π-methane), MECH-000092/093 (vinylcyclopropane rearrangements — thermal analogs), MECH-000111 (Norrish — related photochemistry)
10. REFERENCES: Zimmerman di-π-methane 1960s; vinylcyclopropane photochemistry reviews.

<!-- END MECH-NAMED -->
