---
title: "Mechanism Archive — Advanced Organic, Organometallic, Polymer & Photochemical Mechanisms (Part C)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/05_MECHANISM_ARCHIVE/mechanisms_advanced.md
document_type: document
last_reviewed: 2026-11-24
---
# Mechanism Archive — Advanced Organic, Organometallic, Polymer & Photochemical Mechanisms (Part C)
- Archive ID: MECH-ADV
- Authoring agent: M2 (round 2)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: MECH-000061 – MECH-000119 (continues MECH numbering)
- Companion files: `mechanisms_organic.md` (MECH-000001–030), `mechanisms_inorganic_biochem.md` (MECH-000031–060)
- Links to reaction records: `04_REACTION_ARCHIVE/` (RXN- ids), treatises D013/D027/D063/D064/D065.

## MECHANISM RECORD FORMAT
Each record: ID · NAME · CLASSIFICATION · OVERVIEW · ELEMENTARY_STEPS
(intermediates + transition states) · KEY_FEATURES · EVIDENCE_STATUS
(established / strongly supported / computational / proposed / speculative) ·
RELATED_RXN · RELATED_MECH · REFERENCES

<!-- APPEND -->

### MECH-000061 — Negishi cross-coupling mechanism
1. MECH_ID: MECH-000061
2. NAME: Negishi coupling (Pd-catalyzed organozinc cross-coupling)
3. CLASSIFICATION: organometallic catalysis; C–C bond formation
4. OVERVIEW: Pd(0) oxidative addition to R–X → transmetalation from organozinc → reductive elimination; broad functional-group tolerance.
5. ELEMENTARY_STEPS:
   Step 1 (oxidative addition): Pd(0)Ln + R–X → Pd(II)(R)(X)Ln.
   Step 2 (transmetalation): RZnX + Pd–X → Pd–R(ZnX) + XZnX; Zn–Pd exchange via four-center TS.
   Step 3 (reductive elimination): Pd(II)(R)(R′) → R–R′ + Pd(0).
   Variants: Pd/Ni catalysts; sp2/sp3 partners; asymmetric variants with chiral phosphines for allylic/benzylic halides.
6. KEY_FEATURES: organozinc reagents less air/moisture-sensitive than Grignard; good for aryl/vinyl halides with enolizable partners; organonickel variants for alkyl halides.
7. EVIDENCE_STATUS: established; catalytic cycle confirmed by kinetic and spectroscopic studies; exact transmetalation pathway partly debated (polar vs SET mechanisms).
8. RELATED_RXN: see RXN- cross-coupling family (04_REACTION_ARCHIVE)
9. RELATED_MECH: MECH-000055 (OA/RE framework), MECH-000056 (Suzuki parallel), MECH-000062 (Stille), MECH-000065 (Kumada)
10. REFERENCES: Negishi 2010 Nobel lecture; J. Organomet. Chem. reviews.

### MECH-000062 — Stille cross-coupling mechanism
1. MECH_ID: MECH-000062
2. NAME: Stille coupling (Pd-catalyzed organostannane cross-coupling)
3. CLASSIFICATION: organometallic catalysis; C–C bond formation
4. OVERVIEW: Same Pd(0)/Pd(II) cycle as Suzuki; transmetalation from R–SnR′3 (typically Bu3Sn).
5. ELEMENTARY_STEPS:
   Step 1 (oxidative addition): Pd(0) + R–X → Pd(II)(R)(X).
   Step 2 (transmetalation): RSnBu3 + Pd–X → Pd–R + XSnBu3; often accelerated by additives (CuI, LiCl, AsPh3) — mechanism of additive effect debated.
   Step 3 (reductive elimination): Pd(II)(R)(R′) → R–R′ + Pd(0).
6. KEY_FEATURES: exceptionally tolerant of free OH/NH and unprotected functional groups (stannanes inert); slow transmetalation rate-limiting; tin toxicity is practical drawback; Stille–Denmark modification uses fluorinated stannanes for faster rates.
7. EVIDENCE_STATUS: established; additive role partly proposed.
8. RELATED_RXN: cross-coupling family
9. RELATED_MECH: MECH-000055, MECH-000056, MECH-000061
10. REFERENCES: Stille reviews; Stille–Denmark JACS 2000.

### MECH-000063 — Sonogashira coupling mechanism
1. MECH_ID: MECH-000063
2. NAME: Sonogashira coupling (Pd/Cu-catalyzed alkynylation)
3. CLASSIFICATION: organometallic catalysis; C(sp)–C bond formation
4. OVERVIEW: Dual catalysis — Cu(I) co-catalyst generates copper acetylide from terminal alkyne; Pd(0) oxidative addition/transmetalation/reductive elimination as in other couplings.
5. ELEMENTARY_STEPS:
   Step 1 (Cu cycle): RC≡CH + CuI/base → RC≡C–Cu (copper acetylide).
   Step 2 (Pd oxidative addition): Pd(0) + Ar–X → Pd(II)(Ar)(X).
   Step 3 (transmetalation): Cu-acetylide transfers C≡CR to Pd.
   Step 4 (reductive elimination): Pd(II)(Ar)(C≡CR) → Ar–C≡CR + Pd(0).
   Cu-free variants (Pd-only with phosphine bases) exist.
6. KEY_FEATURES: forms C(sp)–C(sp2) bonds; mild conditions; base (amine or alkoxide) required; Glaser-type homocoupling of alkyne is side reaction.
7. EVIDENCE_STATUS: established; Cu-free mechanism details debated.
8. RELATED_RXN: cross-coupling family; alkynylation reactions
9. RELATED_MECH: MECH-000055, MECH-000061, MECH-000064
10. REFERENCES: Sonogashira 1975; Negishi Nobel context reviews.

### MECH-000064 — Buchwald–Hartwig amination mechanism
1. MECH_ID: MECH-000064
2. NAME: Buchwald–Hartwig C–N coupling (Pd-catalyzed amination)
3. CLASSIFICATION: organometallic catalysis; C–N bond formation
4. OVERVIEW: Pd(0) oxidative addition to aryl halide → amine coordination → deprotonation → C–N reductive elimination; bulky electron-rich phosphine or NHC ligands essential.
5. ELEMENTARY_STEPS:
   Step 1 (oxidative addition): Pd(0)L + Ar–X → Pd(II)(Ar)(X)L.
   Step 2 (amine coordination): Ar–NH2/NHR2 binds Pd; pKa-lowering by ligand/base.
   Step 3 (deprotonation): base removes N–H → Pd–amido species.
   Step 4 (reductive elimination): Pd(II)(Ar)(NR2) → Ar–NR2 + Pd(0).
   Precatalyst activation (Buchwald precatalysts: LPd(allyl)Cl / G3/G4 palladacycles) generates active L–Pd(0).
6. KEY_FEATURES: works with primary/secondary amines, amides, sulfonamides; ligands (XPhos, RuPhos, BrettPhos, NHCs) suppress β-hydride elimination — key selectivity problem for alkyl amines; asymmetric version with chiral ligands.
7. EVIDENCE_STATUS: established; detailed ligand-role mechanistic model strongly supported (Hartwig studies).
8. RELATED_RXN: cross-coupling family; amination reactions
9. RELATED_MECH: MECH-000055, MECH-000043 (β-hydride elimination competition), MECH-000115 (β-H elimination record)
10. REFERENCES: Hartwig/Buchwald reviews; Acc. Chem. Res. ligand studies.

### MECH-000065 — Kumada coupling mechanism
1. MECH_ID: MECH-000065
2. NAME: Kumada coupling (Ni/Pd-catalyzed Grignard cross-coupling)
3. CLASSIFICATION: organometallic catalysis; C–C bond formation
4. OVERVIEW: Grignard reagent transmetalates to Ni(II) or Pd(II) after oxidative addition; Ni catalysts dominate for alkyl/alkenyl halides.
5. ELEMENTARY_STEPS:
   Step 1 (oxidative addition): Ni(0)/Pd(0) + R–X → M(II)(R)(X).
   Step 2 (transmetalation): RMgX transfers R to metal; MgX–halide exchange.
   Step 3 (reductive elimination): M(II)(R)(R′) → R–R′ + M(0).
   For Ni: Kumada–Tamao–Corriu uses organosilanes/zinc analogs (broader scope).
6. KEY_FEATURES: Grignard reactivity limits functional-group tolerance (no protic groups, some carbonyls); Ni catalyst enables C(sp3)–C(sp3) couplings; phosphine-free variants exist.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: cross-coupling family
9. RELATED_MECH: MECH-000017 (Grignard formation), MECH-000018 (Grignard addition), MECH-000055
10. REFERENCES: Kumada/Tamao/Corriu reviews.

### MECH-000066 — Ring-closing metathesis (Chauvin mechanism, RCM variant)
1. MECH_ID: MECH-000066
2. NAME: Ring-closing metathesis mechanism (entropy-driven RCM)
3. CLASSIFICATION: organometallic catalysis; pericyclic-like [2+2]
4. OVERVIEW: Same Chauvin metallacyclobutane pathway as acyclic metathesis; intramolecular alkene pairing releases ethene (gas escape) and entropically favors cyclic product.
5. ELEMENTARY_STEPS:
   Step 1 (carbene initiation): Ru=CHR alkylidene forms (Grubbs/Hoveyda–Grubbs precatalyst).
   Step 2 (first [2+2]): terminal alkene coordinates → metallacyclobutane → ring-opened Ru carbene tethered to substrate.
   Step 3 (second [2+2] intramolecular): pendant alkene attacks → second metallacyclobutane.
   Step 4 (cycloreversion): releases cyclic alkene + Ru=CH2 (methylidene), which re-enters cycle; ethene continuously expelled drives equilibrium.
6. KEY_FEATURES: dilution and ethene removal drive completion; forms rings typically 5–30 members (large rings need high dilution/Z-selective catalysts); stereochemistry set by catalyst (E/Z-selective Ru/W catalysts); macrocyclization standard for natural-product synthesis.
7. EVIDENCE_STATUS: established (Chauvin mechanism Nobel 2005); detailed metallacyclobutane stereochemistry partly computational/proposed.
8. RELATED_RXN: metathesis family; see RXN- olefin metathesis records
9. RELATED_MECH: MECH-000059 (general metathesis cycle), MECH-000020 (pericyclic parallels)
10. REFERENCES: Grubbs Nobel lecture; RCM reviews (Connon & Blechert).

### MECH-000067 — Epoxidation by peracids (mCPBA/Prilezhaev mechanism)
1. MECH_ID: MECH-000067
2. NAME: Concerted peracid epoxidation (mCPBA)
3. CLASSIFICATION: oxidation; concerted oxygen transfer; stereospecific
4. OVERVIEW: Single-step "butterfly" transition state — peracid transfers terminal O to alkene while O–O bond breaks; syn stereospecificity preserved.
5. ELEMENTARY_STEPS:
   Step 1 (only step): alkene + RCO3H →[TS: five-membered ring with partial C–O bonds and O–O cleavage, H-bonded acid] epoxide + RCO2H.
   No intermediate; concerted oxygen atom transfer (OAT).
6. KEY_FEATURES: syn addition — alkene geometry retained in epoxide (cis → cis epoxide); electrophilic peracid oxygen attacked by π bond; electron-poor alkenes react slower; mCPBA gives m-chlorobenzoic acid byproduct; directed epoxidations (OH/NH directing) alter regioselectivity.
7. EVIDENCE_STATUS: established (Prilezhaev 1909; concerted mechanism confirmed by stereochemistry and isotope/kinetic studies).
8. RELATED_RXN: epoxidation reactions; mCPBA oxidations
9. RELATED_MECH: MECH-000068 (Sharpless directed variant), MECH-000052 (photorespiration oxygenation parallel)
10. REFERENCES: Prilezhaev; Swern oxidation reviews; standard texts.

### MECH-000068 — Sharpless asymmetric epoxidation mechanism
1. MECH_ID: MECH-000068
2. NAME: Sharpless epoxidation (Ti-tartrate allylic alcohol directed epoxidation)
3. CLASSIFICATION: asymmetric catalysis; directed epoxidation
4. OVERVIEW: Ti(OiPr)4 + diethyl tartrate forms chiral Ti complex; allylic alcohol coordinates via OH (and carbonyl of TBHP) delivering oxygen enantioselectively; kinetic resolution for racemic allylic alcohols.
5. ELEMENTARY_STEPS:
   Step 1 (catalyst assembly): Ti(IV) + tartrate → dimeric/monomeric chiral Ti–tartrate species; exchange with TBHP gives Ti–OOtBu.
   Step 2 (substrate coordination): allylic alcohol OH binds Ti; C=C positioned in chiral pocket (allylic alcohol directs face selectivity — "inside alkoxy" model).
   Step 3 (oxygen transfer): intramolecular OAT from Ti–OOtBu to coordinated alkene → epoxide.
   Step 4 (product release): epoxide/allylic alcohol dissociates; slow-reacting enantiomer accumulates (kinetic resolution possible).
6. KEY_FEATURES: >90% ee typical for primary allylic alcohols; allylic alcohol directing group essential; one enantiomer reacts ~krel faster (up to >100); Nobel 2001 (Sharpless); model substrate for asymmetric synthesis.
7. EVIDENCE_STATUS: established; detailed TS geometry computationally supported; exact active species aggregation state debated.
8. RELATED_RXN: asymmetric epoxidation reactions
9. RELATED_MECH: MECH-000067 (racemic peracid analog), MECH-000048 (enzyme stereoselective oxidation parallel)
10. REFERENCES: Sharpless 1980 JACS; Nobel lecture; Sharpless epoxidation reviews.

### MECH-000069 — Hydroamination mechanism (metal-catalyzed N–H addition to alkene)
1. MECH_ID: MECH-000069
2. NAME: Hydroamination of alkenes/alkynes (M–N–C insertion)
3. CLASSIFICATION: organometallic catalysis; C–N bond formation
4. OVERVIEW: Two mechanistic families — (a) metal-amido M–NR2 adds across C=C via migratory insertion of alkene into M–N, or (b) metal hydride pathway (M–H adds then N–H re-adds). Regioselectivity Markovnikov or anti depending on catalyst.
5. ELEMENTARY_STEPS:
   Pathway A (amido insertion): LnM–NR2 + CH2=CHR → LnM–CH2–CH(R)–NR2 (2,1-insertion) → σ-bond metathesis/protonolysis with N–H → product amine + regenerate M–NR2.
   Pathway B (hydride): LnM–H + alkene → alkyl → amine coordination/deprotonation → C–N reductive-type step.
   Alkyne hydroamination → enamines → ketones/imines after tautomerization.
6. KEY_FEATURES: early metals (Ti, Zr) and late metals (Pd, Ru, Ir) both active; intramolecular hydroamination highly favorable (ring formation); Markovnikov selectivity typical; asymmetric hydroamination with chiral ligands.
7. EVIDENCE_STATUS: established; which pathway dominates is catalyst/substrate-dependent (both observed — strongly supported).
8. RELATED_RXN: hydroamination reactions; see RXN- alkene functionalization family
9. RELATED_MECH: MECH-000062 (transmetalation parallels), MECH-000117 (σ-bond metathesis), MECH-000102 (migratory insertion)
10. REFERENCES: Togni/Beller hydroamination reviews; Hartwig hydroamination accounts.

### MECH-000070 — Pauson–Khand reaction mechanism
1. MECH_ID: MECH-000070
2. NAME: Pauson–Khand reaction (Co2(CO)8-mediated [2+2+1] cycloaddition)
3. CLASSIFICATION: organometallic catalysis; pericyclic-like cycloaddition
4. OVERVIEW: Alkyne + alkene + CO → cyclopentenone; proceeds via cobalt–alkyne complex, alkene coordination, [2+2] to cobaltacyclobutene/oxetane intermediates, CO insertion, reductive elimination.
5. ELEMENTARY_STEPS:
   Step 1: Co2(CO)8 + alkyne → dicobalt hexacarbonyl–alkyne complex (μ-η2 alkyne bridge).
   Step 2: one Co center coordinates alkene (or CO loss creates site).
   Step 3 ([2+2] cycloaddition): alkene + coordinated alkyne on Co → cobaltacyclobutene (or cobaltacyclobutane then CO insertion depending on ordering — debated).
   Step 4 (CO insertion): CO inserts into Co–C bond → cobaltacyclic intermediate.
   Step 5 (reductive elimination/fragmentation): C–C bond formation + cyclopentenone release; Co2(CO)8 regenerated.
   NMR/IR studies support cobaltacycle intermediates; exact sequence of alkene vs CO incorporation debated.
6. KEY_FEATURES: three-component atom economy; strained alkenes (norbornene, cyclopropene) react faster; stoichiometric Co historically, catalytic variants with phosphine additives; asymmetric PK with chiral phosphines.
7. EVIDENCE_STATUS: cobaltacycle intermediates strongly supported (spectroscopy); detailed ordering partly proposed.
8. RELATED_RXN: cycloaddition reactions; PK reaction records
9. RELATED_MECH: MECH-000059 (metallacycle parallels), MECH-000066 ([2+2] manifold), MECH-000020 (pericyclic framework)
10. REFERENCES: Pauson/Khand original work; Schore reviews (1993); PK reviews.

### MECH-000071 — [2+2] cycloaddition mechanism (thermal ketene cycloaddition)
1. MECH_ID: MECH-000071
2. NAME: Thermal [2+2] cycloaddition (ketene + alkene; suprafacial–antarafacial)
3. CLASSIFICATION: pericyclic; cycloaddition; photochemical/thermal exceptions
4. OVERVIEW: Most thermal [2+2] cycloadditions are symmetry-forbidden as concerted suprafacial–suprafacial processes; ketenes are the exception — the ketene orthogonal π system permits a concerted suprafacial (alkene)–antarafacial (ketene) TS.
5. ELEMENTARY_STEPS:
   Step 1 (only step, ketene case): alkene + R2C=C=O →[TS: orthogonal approach, antarafacial ketene overlap] cyclobutanone.
   Regiochemistry: electron-withdrawing substituents on alkene direct orientation; stepwise diradical/zwitterionic pathway proposed for electron-rich/deficient pairs (evidence mixed).
   Photochemical [2+2] (Paternò–Büchi family, MECH-000112) is symmetry-allowed suprafacial–suprafacial.
6. KEY_FEATURES: ketene [2+2] is genuinely concerted and highly stereospecific (alkene geometry retained); non-ketene thermal [2+2] often stepwise via zwitterion/diradical — mechanism depends on substitution; intramolecular versions facile.
7. EVIDENCE_STATUS: ketene cycloaddition established concerted; stepwise character for other substrates strongly supported but case-dependent (proposed for some zwitterionic cases).
8. RELATED_RXN: cycloaddition reaction records
9. RELATED_MECH: MECH-000020 (Diels–Alder allowed [4+2]), MECH-000112 (Paternò–Büchi photochemical), MECH-000059 (metallacyclobutane [2+2])
10. REFERENCES: Woodward–Hoffmann rules; ketene cycloaddition reviews (Tidwell).

### MECH-000072 — Ene reaction mechanism
1. MECH_ID: MECH-000072
2. NAME: Ene reaction (concerted pericyclic H-transfer addition)
3. CLASSIFICATION: pericyclic; addition; hydrogen transfer
4. OVERVIEW: Alkene with allylic H (ene) + enophile (C=C, C=O, C≡N) → six-electron cyclic TS transfers allylic H to enophile while new C–C bond forms; suprafacial on both components.
5. ELEMENTARY_STEPS:
   Step 1 (only step): six-membered chair-like TS — allylic H transfers, new σ bond forms at enophile terminus, double bond shifts into the ene skeleton.
   Lewis acid catalysis lowers barrier by coordinating enophile (carbonyl ene, imino ene, carbonyl-ene variants).
   Intramolecular ene reactions are highly facile and regioselective.
6. KEY_FEATURES: concerted pericyclic (allowed, suprafacial); no intermediates; Lewis acid catalysis common (AlCl3, BF3, SnCl4); type I (normal ene), type II (hetero-ene), retro-ene variants.
7. EVIDENCE_STATUS: established; concertedness supported by secondary KIEs and stereochemistry.
8. RELATED_RXN: pericyclic reaction records; ene reaction family
9. RELATED_MECH: MECH-000020 (Diels–Alder same electron count), MECH-000073 (singlet oxygen ene variant)
10. REFERENCES: Hoffmann ene reaction reviews; standard pericyclic texts.

### MECH-000073 — Singlet oxygen ene reaction mechanism
1. MECH_ID: MECH-000073
2. NAME: ¹O2 ene reaction (photooxygenation of alkenes)
3. CLASSIFICATION: pericyclic; photooxidation; ene reaction variant
4. OVERVIEW: Singlet oxygen (¹O2, electrophilic) acts as enophile in ene reaction with alkenes bearing allylic H → allylic hydroperoxide; concerted pericyclic TS like thermal ene reaction.
5. ELEMENTARY_STEPS:
   Step 1 (only step): alkene + ¹O2 →[chair-like six-membered TS, O–O bond partially broken] allylic hydroperoxide + ground-state O2.
   Regioselectivity: most substituted/accessible allylic H abstracted ("ene rule"); cis effect favors H on same side as substituent.
   Photosensitizer (Rose Bengal, methylene blue) + visible light generates ¹O2 from triplet O2.
6. KEY_FEATURES: concerted ene mechanism supported by stereospecificity and isotope effects; no dioxetane intermediate for ene-capable alkenes (dioxetane [2+2] pathway competes for hindered/no-allylic-H substrates); substrate scope limited to alkenes with allylic H.
7. EVIDENCE_STATUS: established; competition between ene and dioxetane pathways well documented.
8. RELATED_RXN: photooxygenation reactions
9. RELATED_MECH: MECH-000072 (thermal ene), MECH-000071 ([2+2] competition), MECH-000054 (photochemistry parallels)
10. REFERENCES: Foote singlet oxygen chemistry; standard photochemistry texts.

### MECH-000074 — 1,3-Dipolar cycloaddition mechanism (nitrile oxide / azide)
1. MECH_ID: MECH-000074
2. NAME: 1,3-Dipolar cycloaddition ( Huisgen cycloaddition family)
3. CLASSIFICATION: pericyclic; cycloaddition; concerted
4. OVERVIEW: 1,3-dipole (nitrile oxide R–C≡N⁺–O⁻, azide R–N3, ozone, carbonyl ylide) + dipolarophile (alkene/alkyne) → five-membered heterocycle via concerted six-electron TS; suprafacial on both.
5. ELEMENTARY_STEPS:
   Step 1 (only step): concerted [3+2] — new σ bonds form at termini of dipole and dipolarophile; aromatic-like TS.
   Nitrile oxide + alkene → isoxazoline; azide + alkyne → 1,2,3-triazole (CuAAC variant is stepwise metal-catalyzed — see D032).
   Regioselectivity governed by FMO coefficients (nitrile oxide: O-bond to more substituted C typically).
6. KEY_FEATURES: concerted but asynchronous TS; azide–alkyne thermal reaction gives 1,4/1,5-regioisomer mixtures (CuAAC solves regiochemistry); nitrile oxides prone to dimerization to furoxans (competing pathway).
7. EVIDENCE_STATUS: established for thermal concerted mechanism; CuAAC mechanism separately established (stepwise Cu(I) cycle — D032 treatise).
8. RELATED_RXN: cycloaddition records; triazole/isoxazoline synthesis
9. RELATED_MECH: MECH-000030 (ozonolysis dipole), MECH-000020 (Diels–Alder)
10. REFERENCES: Huisgen cycloaddition reviews; click chemistry literature.

### MECH-000075 — Claisen rearrangement mechanism
1. MECH_ID: MECH-000075
2. NAME: Claisen rearrangement ([3,3]-sigmatropic; allyl vinyl ether / allyl aryl ether)
3. CLASSIFICATION: pericyclic; sigmatropic rearrangement; concerted
4. OVERVIEW: Allyl vinyl ether → γ,δ-unsaturated carbonyl via chair-like six-membered cyclic TS; aromatic allyl aryl ether variant gives o-allyl phenol (then tautomerizes to C-allyl phenol).
5. ELEMENTARY_STEPS:
   Step 1 (only step): concerted [3,3] — σ bond migrates, two π bonds shift; chair TS favored over boat; Ireland–Claisen (silyl ketene acetal) and Eschenmoser variants are chair-selective.
   Aromatic version: allyl phenyl ether → cyclohexadienone intermediate → keto-enol tautomerization → ortho-allyl phenol.
   Johnson–Claisen (orthoester) and Carroll variants expand scope.
6. KEY_FEATURES: suprafacial allowed pericyclic; chair preference gives predictable stereochemistry (E/Z enolate geometry maps to syn/anti products); high temperatures typical (heat-driven); no intermediates except aromatic dienone.
7. EVIDENCE_STATUS: established; chair TS confirmed by stereochemical and KIE studies.
8. RELATED_RXN: rearrangement reaction records; see RXN- sigmatropic family
9. RELATED_MECH: MECH-000076 (Cope), MECH-000020 (same orbital topology as Diels–Alder)
10. REFERENCES: standard pericyclic texts; Ireland–Claisen reviews.

### MECH-000076 — Cope and oxy-Cope rearrangement mechanisms
1. MECH_ID: MECH-000076
2. NAME: Cope rearrangement / oxy-Cope rearrangement
3. CLASSIFICATION: pericyclic; [3,3]-sigmatropic; concerted
4. OVERVIEW: 1,5-diene → isomeric 1,5-diene via chair-like cyclic TS; degenerate for symmetric substrates. Oxy-Cope: 3-hydroxy-1,5-diene → enol → ketone; anionic oxy-Cope is ~10^10–10^17 faster.
5. ELEMENTARY_STEPS:
   Step 1 (only step): concerted [3,3] through chair TS (boat disfavored ~5–7 kcal/mol); substituents prefer equatorial positions.
   Oxy-Cope: OH at C3 gives enol product → tautomerizes to carbonyl; anionic oxy-Cope (deprotonated alkoxide) gives enolate directly → drives reaction to completion.
   divinylcyclopropane and vinylcyclopropane rearrangements (MECH-000109/110) are Cope variants with ring strain driving force.
6. KEY_FEATURES: degenerate Cope establishes rapid degenerate rearrangement (NMR timescale at moderate T); oxy-Cope product stabilization makes it effectively irreversible; anionic version used in synthesis (e.g., Evans auxiliary chemistry).
7. EVIDENCE_STATUS: established; chair preference quantified by stereochemical studies.
8. RELATED_RXN: rearrangement records; oxy-Cope synthetic applications
9. RELATED_MECH: MECH-000075 (Claisen), MECH-000109, MECH-000110
10. REFERENCES: standard pericyclic texts; oxy-Cope reviews (Evans, Paquette).

### MECH-000077 — Beckmann rearrangement mechanism
1. MECH_ID: MECH-000077
2. NAME: Beckmann rearrangement (oxime → amide)
3. CLASSIFICATION: rearrangement; 1,2-shift; acid-catalyzed
4. OVERVIEW: Oxime converts to amide under acid; the group anti to the oxime OH migrates to nitrogen as water leaves, forming nitrilium ion → water capture → amide.
5. ELEMENTARY_STEPS:
   Step 1 (activation): OH of oxime protonated/converted to leaving group (OH2+, OMs, or Beckmann reagent like PCl5/sulfonyl chloride — converts OH to good LG).
   Step 2 (1,2-shift + departure, concerted or stepwise): anti group migrates C→N as N–O bond breaks → nitrilium ion [R–C≡N–R′]+ (or iminium depending on depiction; nitrilium established).
   Step 3 (water capture): H2O attacks nitrilium carbon → imidic acid → tautomerizes to amide.
   Migration aptitude: anti geometry required; groups anti to OH migrate; stereospecific — oxime geometry determines product.
6. KEY_FEATURES: regioselectivity set by oxime E/Z geometry (which group is anti); ring expansion of cyclic ketoximes → lactams (nylon-6 industrial process); Wagner–Meerwein-type 1,2-shift.
7. EVIDENCE_STATUS: established; nitrilium intermediate strongly supported (isotopic labeling, trapping).
8. RELATED_RXN: rearrangement records; caprolactam synthesis
9. RELATED_MECH: MECH-000078 (semipinacol), MECH-000079 (Favorskii), MECH-000021 (amide formation downstream)
10. REFERENCES: Beckmann original 1886; standard rearrangement texts.

### MECH-000078 — Semipinacol rearrangement mechanism
1. MECH_ID: MECH-000078
2. NAME: Semipinacol rearrangement (1,2-shift with departure, no full pinacol intermediate)
3. CLASSIFICATION: rearrangement; 1,2-shift; carbocation/anchimeric assistance
4. OVERVIEW: β-amino/β-hydroxy (or β-halide) substrate ionizes at leaving-group carbon; neighboring group migrates with anchimeric assistance → carbonyl/alkene product.
5. ELEMENTARY_STEPS:
   Step 1: LG departs from C1 (often with neighboring-group participation forming bridged intermediate or concerted migration).
   Step 2: 1,2-alkyl/aryl shift from C2 to C1 (concerted with LG departure or via bridged cation) → oxocarbenium/carbonyl at C2.
   Step 3: deprotonation/trapping → product.
   Tiffeneau–Demjanov (diazomethane ring expansion of amino alcohols via diazonium) and pinacol–pinacolone rearrangement are archetypes.
6. KEY_FEATURES: concerted or stepwise (bridged cation); migration aptitude aryl > H > alkyl; stereoelectronic requirement — migrating bond antiperiplanar to leaving group; used for ring expansion and C–C bond construction.
7. EVIDENCE_STATUS: established; bridged vs open cation case-dependent (proposed for some systems).
8. RELATED_RXN: rearrangement records
9. RELATED_MECH: MECH-000077 (Beckmann), MECH-000080 (pinacol), MECH-000021 (carbonyl product)
10. REFERENCES: standard rearrangement texts; Tiffeneau–Demjanov reviews.

### MECH-000079 — Favorskii rearrangement mechanism
1. MECH_ID: MECH-000079
2. NAME: Favorskii rearrangement (α-halo carbonyl → acid/ester with ring contraction)
3. CLASSIFICATION: rearrangement; cyclopropanone intermediate; base-promoted
4. OVERVIEW: α-Halo ketones with base → cyclopropanone intermediate (via carbanion displacement) → ring opens by 1,2-shift → carboxylic acid derivative.
5. ELEMENTARY_STEPS:
   Step 1 (deprotonation): base removes α-H of α-halo ketone → enolate/carbanion.
   Step 2 (intramolecular SN2): carbanion displaces halide on adjacent α-carbon → cyclopropanone intermediate.
   Step 3 (ring opening): hydroxide/alkoxide attacks cyclopropanone carbonyl → tetrahedral intermediate → C–C bond cleavage with 1,2-shift of substituent → carboxylate after proton transfer.
   Quasi-Favorskii variant (no α-H): different mechanism — semipinacol-like; distinguish carefully.
6. KEY_FEATURES: ring contraction of cyclic α-halo ketones (→ cycloalkanecarboxylic acids, one fewer ring carbon); requires α-H for carbanion pathway (quasi-Favorskii variant differs); stereospecific ring opening.
7. EVIDENCE_STATUS: established; cyclopropanone intermediate strongly supported (isolation in some cases, labeling).
8. RELATED_RXN: rearrangement records; Favorskii reactions
9. RELATED_MECH: MECH-000077 (Beckmann), MECH-000078 (semipinacol — mechanistically distinct but analogous shift), MECH-000005 (E1cb-like deprotonation)
10. REFERENCES: standard texts; Favorskii reviews.

### MECH-000080 — Pinacol rearrangement mechanism
1. MECH_ID: MECH-000080
2. NAME: Pinacol–pinacolone rearrangement
3. CLASSIFICATION: rearrangement; 1,2-shift; acid-catalyzed
4. OVERVIEW: Vicinal diol protonates, water leaves → carbocation → neighboring alkyl/aryl group migrates with anchimeric assistance → protonated carbonyl → ketone.
5. ELEMENTARY_STEPS:
   Step 1: one OH protonated → water leaves → tertiary carbocation (more substituted OH leaves preferentially).
   Step 2: 1,2-shift of group from adjacent carbon to cation center, assisted by lone pair on remaining OH → oxocarbenium.
   Step 3: deprotonation → carbonyl (pinacolone).
   Stereoelectronic: migrating C–C bond antiperiplanar to departing water required.
6. KEY_FEATURES: semipinacol generalization (MECH-000078); migration aptitude aryl > 3° alkyl > 2° > 1° > methyl > H; drives equilibrium by carbonyl formation; Wagner–Meerwein rearrangement family member.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: rearrangement records
9. RELATED_MECH: MECH-000078, MECH-000077, MECH-000079
10. REFERENCES: standard texts.

### MECH-000081 — Hofmann / Curtius / Lossen rearrangement mechanisms (nitrogen extrusion family)
1. MECH_ID: MECH-000081
2. NAME: Hofmann, Curtius and Lossen rearrangements (acyl → amine via N-extrusion)
3. CLASSIFICATION: rearrangement; 1,2-shift; nitrogen extrusion
4. OVERVIEW: Three parallel rearrangements converting carboxylic acid derivatives to amines with loss of one carbon: amide + Br2/OH− (Hofmann); acyl azide thermolysis (Curtius); hydroxamic acid activation (Lossen). All proceed through isocyanate.
5. ELEMENTARY_STEPS:
   Hofmann: RCONH2 + Br2 + 4OH− → RNH2 + CO32− + 2Br− + 2H2O — via N-bromoamide → isocyanate (R–N=C=O) → hydrolysis.
   Curtius: RCON3 → heat → N2 loss → acyl nitrene → [1,2-shift R→N] → isocyanate → hydrolysis.
   Lossen: RCONHOH activated (Ac2O/base) → isocyanate via similar 1,2-shift.
   Common core: migration of R from C to N with departure of leaving group on N (Br−/N2/OAc) → isocyanate RNCO.
6. KEY_FEATURES: all give amine with one fewer carbon (RCONH2 → RNH2); Curtius releases N2 (safe thermolysis); stereospecific 1,2-shift retention of migrating group configuration; Lossen often used for amino acid synthesis.
7. EVIDENCE_STATUS: established; acyl nitrene isocyanate pathway confirmed by trapping and labeling.
8. RELATED_RXN: rearrangement/degradation records
9. RELATED_MECH: MECH-000082 (Schmidt — parallel C-insertion variant), MECH-000080 (1,2-shift family)
10. REFERENCES: standard texts; Curtius mechanism reviews.

### MECH-000082 — Schmidt rearrangement mechanism
1. MECH_ID: MECH-000082
2. NAME: Schmidt rearrangement (carboxylic acid + HN3 → amine; ketone → amide)
3. CLASSIFICATION: rearrangement; N2 extrusion; 1,2-shift
4. OVERVIEW: Hydrazoic acid + carboxylic acid under strong acid → protonated acyl azide → N2 loss → acyl nitrene/ion pair → 1,2-shift → isocyanate → amine. Ketones + HN3 → amides via nitrilium ion.
5. ELEMENTARY_STEPS:
   Carboxylic acid path: RCO2H + HN3 → RCON3 + H2O (mixed anhydride-like activation) → N2 extrusion → acyl cation/nitrene → R migrates C→N → R–N=C=O → hydrolysis → RNH2 + CO2.
   Ketone path: R2C=O + HN3 → protonated ketone attacked by N3− → tetrahedral intermediate → N2 loss → nitrilium ion [R–C≡N–R′]+ → water → amide RCONHR′.
6. KEY_FEATURES: carboxylic acid version gives amine homologous-degraded (one fewer C, like Curtius); ketone version inserts N adjacent to more substituted carbon (migratory aptitude); strongly exothermic N2 evolution.
7. EVIDENCE_STATUS: established; intermediates strongly supported.
8. RELATED_RXN: rearrangement records; amide synthesis
9. RELATED_MECH: MECH-000081 (Hofmann/Curtius/Lossen family), MECH-000077 (Beckmann nitrilium parallel)
10. REFERENCES: standard texts.

### MECH-000083 — Wolff rearrangement mechanism
1. MECH_ID: MECH-000083
2. NAME: Wolff rearrangement (α-diazoketone → ketene)
3. CLASSIFICATION: rearrangement; carbene; 1,2-shift; photochemical/thermal
4. OVERVIEW: α-Diazoketone loses N2 → diazo carbene (or directly acylcarbene/ketocarbene) → 1,2-shift of R group from carbonyl C to carbene C → ketene R–CH=C=O.
5. ELEMENTARY_STEPS:
   Step 1: RCOCHN2 →hν or Δ or Ag+/base→ RCO–CH: (carbene) + N2 (concerted or stepwise; singlet carbene favored under photolysis, triplet possible — debated).
   Step 2: 1,2-shift of R (or H) from carbonyl carbon to carbene carbon with π electrons → ketene.
   Step 3 (trapping): H2O → carboxylic acid (Arndt–Eistert homologation); alcohol → ester; amine → amide.
6. KEY_FEATURES: ketene intermediate confirmed (IR ~2100 cm−1); stereospecificity of 1,2-shift debated for triplet vs singlet carbene; Wolff–Arndt–Eistert sequence is classic chain extension by one carbon.
7. EVIDENCE_STATUS: established; singlet vs triplet carbene character partly debated.
8. RELATED_RXN: rearrangement records; Arndt–Eistert homologation
9. RELATED_MECH: MECH-000084 (Arndt–Eistert), MECH-000093 (Barton — radical alternative), MECH-000080 (1,2-shift parallels)
10. REFERENCES: standard texts; Wolff rearrangement reviews.

### MECH-000084 — Arndt–Eistert homologation mechanism
1. MECH_ID: MECH-000084
2. NAME: Arndt–Eistert homologation (acid → acid + CH2 via diazoketone/Wolff)
3. CLASSIFICATION: synthesis; chain extension; rearrangement sequence
4. OVERVIEW: Carboxylic acid → acid chloride → diazomethane → α-diazoketone → Wolff rearrangement → ketene → trapped by water/alcohol/amine → homologated acid/ester/amide (R–CO–CH2–X).
5. ELEMENTARY_STEPS:
   Step 1: RCO2H → RCOCl (SOCl2) → RCOCHN2 (CH2N2).
   Step 2: Wolff rearrangement (MECH-000083) → ketene R–CH=C=O.
   Step 3: nucleophilic trapping — H2O → RCH2CO2H; R′OH → RCH2CO2R′; R′NH2 → RCH2CONHR′.
6. KEY_FEATURES: inserts CH2 between carbonyl and original R; stereocenter at α-carbon retained/inverted per migrating group; one-carbon homologation standard in synthesis; Curtius/Weinreb alternatives.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: homologation records
9. RELATED_MECH: MECH-000083 (Wolff core), MECH-000081 (Curtius homologation alternative)
10. REFERENCES: standard texts.

### MECH-000085 — Barton decarboxylation mechanism
1. MECH_ID: MECH-000085
2. NAME: Barton decarboxylation (thiohydroxamate ester radical decarboxylation)
3. CLASSIFICATION: radical; decarboxylation; chain process
4. OVERVIEW: Carboxylic acid converted to N-hydroxy-2-thiopyridone thioester; radical generated at sulfur adds to C–S bond → decarboxylation → carbon radical → H-atom abstraction from Bu3SnH → alkane; radical clock and halogen variants possible.
5. ELEMENTARY_STEPS:
   Step 1: RCO2H → mixed anhydride with 2-(N-hydroxythiopyridinethione) → thiohydroxamate ester RCO–S–N(O–C5H4N).
   Step 2: radical initiation (AIBN/hν) → thiyl radical adds to pyridine S or N–O; homolysis of N–O gives acyloxy radical RCOO·.
   Step 3 (rate-determining decarboxylation): RCOO· → R· + CO2 (very fast, k ~10^9 s−1).
   Step 4 (termination/propagation): R· + Bu3SnH → RH + Bu3Sn· (chain); or R· + CCl4 → R–Cl (halogen atom transfer).
6. KEY_FEATURES: mild, neutral conditions; radical intermediates enable remote functionalization and radical-clock probes; stereochemistry at radical center often scrambled unless constrained; tin hydride alternatives (TTMSS, SmI2).
7. EVIDENCE_STATUS: established; radical chain character strongly supported.
8. RELATED_RXN: decarboxylation records; radical functionalization
9. RELATED_MECH: MECH-000006 (radical chain framework), MECH-000093 (Hunsdiecker ionic-ish radical alternative), MECH-000086 (Criegee — different oxidation)
10. REFERENCES: Barton 1960s; Barton decarboxylation reviews.

### MECH-000086 — Hunsdiecker / Borodine–Hunsdiecker decarboxylative halogenation
1. MECH_ID: MECH-000086
2. NAME: Hunsdiecker–Borodine reaction (silver carboxylate + Br2 → R–Br)
3. CLASSIFICATION: radical; decarboxylation; halogenation
4. OVERVIEW: RCO2Ag + Br2 → R–Br + AgBr + CO2; proceeds via acyl hypobromite → homolysis → acyl radical → decarboxylation → alkyl radical → Br-atom abstraction.
5. ELEMENTARY_STEPS:
   Step 1: RCO2Ag + Br2 → RCO2Br (acyl hypobromite) + AgBr.
   Step 2: homolysis of O–Br bond → RCO2· + Br· (or concerted fragmentation).
   Step 3: acyl radical decarboxylates → R· + CO2.
   Step 4: R· + Br2 → RBr + Br· (chain propagation).
6. KEY_FEATURES: converts RCO2H → R–X with one-carbon loss; radical mechanism gives rearranged vs unrearranged products diagnostic of radical intermediates; Kochi variant uses Pb(OAc)4/halide sources; modern alternatives (Barton, Ag-mediated) developed for functional-group tolerance.
7. EVIDENCE_STATUS: established; radical intermediates confirmed by rearrangement products and isotope effects.
8. RELATED_RXN: decarboxylation records
9. RELATED_MECH: MECH-000085 (Barton — cleaner radical decarboxylation), MECH-000006 (radical chain)
10. REFERENCES: Hunsdiecker 1941; Kochi modifications; standard texts.

### MECH-000087 — Criegee oxidation mechanism
1. MECH_ID: MECH-000087
2. NAME: Criegee oxidation (Pb(OAc)4 oxidation of 1,2-diols → carbonyls)
3. CLASSIFICATION: oxidation; organolead; cyclic lead intermediate
4. OVERVIEW: Vicinal diol reacts with Pb(OAc)4 → cyclic plumbodioxolane → fragmentation to two carbonyls + Pb(OAc)2.
5. ELEMENTARY_STEPS:
   Step 1: diol displaces two acetates on Pb(IV) → cyclic Pb(IV) intermediate (1,3,2-dioxaplumbolane).
   Step 2: concerted fragmentation — C–C bond cleaves as both C–O π bonds form → 2 carbonyls + Pb(II).
6. KEY_FEATURES: oxidizes 1,2-diols to carbonyl pairs; syn-diols react faster than anti (cyclic intermediate requirement); regioselectivity in unsymmetrical diols studied; largely superseded by NaIO4 (periodate cleavage — different mechanism, no organometallic intermediate).
7. EVIDENCE_STATUS: established; cyclic intermediate strongly supported.
8. RELATED_RXN: oxidation records; diol cleavage
9. RELATED_MECH: MECH-000086 (lead chemistry parallels), MECH-000030 (ozonolysis — alternative diol cleavage context)
10. REFERENCES: Criegee original; standard oxidation texts.

### MECH-000088 — Oppenauer–Meerwein–Ponndorf–Verley (MPV) reduction / Oppenauer oxidation
1. MECH_ID: MECH-000088
2. NAME: MPV reduction / Oppenauer oxidation (aluminum alkoxide hydride transfer)
3. CLASSIFICATION: reduction/oxidation; hydride transfer; reversible
4. OVERVIEW: Al(OiPr)3 catalyzes reversible hydride transfer between alcohol and carbonyl through six-membered cyclic TS; direction controlled by Le Chatelier (excess reductant vs removal of carbonyl product/azeotropic distillation).
5. ELEMENTARY_STEPS:
   Step 1 (complexation): carbonyl substrate + Al(OiPr)3 → Lewis acid–base complex.
   Step 2 (hydride transfer): cyclic six-membered TS transfers hydride from alkoxide carbon to carbonyl carbon, proton transfers back — concerted.
   Step 3 (product release): alcohol product; Al–OR exchanges with new alkoxide.
   Reverse direction (Oppenauer) oxidizes secondary alcohols to ketones using acetone/benzaldehyde as hydride acceptor.
6. KEY_FEATURES: highly selective for C=O (not C=C); chiral MPV reductions with chiral alkoxides give modest ee; catalytic asymmetric versions with lanthanide/BINOL developed; thermodynamic equilibrium — drive with excess iPrOH or distillation.
7. EVIDENCE_STATUS: established; concerted hydride transfer TS confirmed by KIE studies.
8. RELATED_RXN: reduction/oxidation records
9. RELATED_MECH: MECH-000049 (NADH enzymatic hydride transfer parallel), MECH-000089 (transfer hydrogenation)
10. REFERENCES: MPV reviews; asymmetric MPV (Evans/Noyori chiral Lewis acids).

### MECH-000089 — Transfer hydrogenation mechanism
1. MECH_ID: MECH-000089
2. NAME: Transfer hydrogenation (Noyori-type; Hantzsch ester / formate donors)
3. CLASSIFICATION: reduction; catalysis; hydride/proton transfer
4. OVERVIEW: Catalytic transfer of H2 equivalents from sacrificial donor (HCO2H/Et3N, iPrOH, Hantzsch ester) to substrate; Noyori Ru/BINAP and chiral phosphoric acid (CPA) variants achieve asymmetric reduction.
5. ELEMENTARY_STEPS:
   Metal pathway (Ru): RuCl2(PPh3)3-type or Noyori catalyst forms Ru–hydride from donor; substrate coordinates; outer-sphere or inner-sphere hydride+proton transfer via six-membered pericyclic-like TS (Noyori bifunctional mechanism — NH of ligand deprotonates substrate while Ru–H delivers hydride).
   Organocatalytic pathway (CPA): chiral phosphoric acid activates imine/enone; Hantzsch ester delivers hydride via ion-pair TS.
6. KEY_FEATURES: avoids H2 pressure; highly enantioselective with chiral ligands; mechanism (inner- vs outer-sphere) debated for some Ru systems — both proposed; formate route releases CO2.
7. EVIDENCE_STATUS: established for overall cycle; inner vs outer sphere mechanism debated (computational evidence supports outer-sphere for Noyori systems).
8. RELATED_RXN: hydrogenation records
9. RELATED_MECH: MECH-000088 (MPV stoichiometric analog), MECH-000058 (hydroformylation — organometallic reduction context)
10. REFERENCES: Noyori asymmetric hydrogenation Nobel 2001; transfer hydrogenation reviews.

### MECH-000090 — Hydrocyanation mechanism
1. MECH_ID: MECH-000090
2. NAME: Hydrocyanation of alkenes (Ni-catalyzed HCN addition)
3. CLASSIFICATION: organometallic catalysis; C–CN bond formation
4. OVERVIEW: Ni(0) catalyst + HCN + alkene → alkyl nitrile; proceeds via Ni–CN oxidative addition of HCN, alkene coordination/insertion into Ni–CN or Ni–H, β-H elimination or protonolysis to release nitrile.
5. ELEMENTARY_STEPS:
   Step 1: HCN oxidatively adds to Ni(0)L2 → Ni(II)(H)(CN) (or HCN binds then deprotonates).
   Step 2: alkene coordinates → migratory insertion into Ni–H or Ni–CN giving Ni-alkyl.
   Step 3: second insertion or β-H elimination/protonolysis → nitrile product; catalyst regenerated.
   DuPont adiponitrile process: butadiene + HCN → adiponitrile via Ni catalyst + phosphite ligands — industrial landmark.
6. KEY_FEATURES: regioselectivity ligand-controlled; phosphite ligands tune linear vs branched nitrile; industrially vital (nylon-6,6 precursor); asymmetric hydrocyanation with chiral phosphites (DuPhos-type).
7. EVIDENCE_STATUS: established; detailed insertion regiochemistry strongly supported.
8. RELATED_RXN: cyanation records; adiponitrile process
9. RELATED_MECH: MECH-000102 (migratory insertion), MECH-000117 (σ-bond metathesis alternative for early metals)
10. REFERENCES: DuPont process literature; hydrocyanation reviews (Tolman).

### MECH-000091 — Wacker oxidation mechanism
1. MECH_ID: MECH-000091
2. NAME: Wacker oxidation (PdCl2/CuCl2 oxidation of terminal alkene → methyl ketone)
3. CLASSIFICATION: organometallic catalysis; oxidation; Markovnikov hydration equivalent
4. OVERVIEW: Terminal alkene + H2O, Pd(II)/Cu(II) redox → methyl ketone (anti-Markovnikov carbonyl placement); key industrial process for acetaldehyde/acetone.
5. ELEMENTARY_STEPS:
   Step 1: PdCl2 coordinates alkene → nucleophilic water attack on coordinated alkene gives β-hydroxyalkyl–Pd or Pd–enol; hydroxypalladation is rate- and product-determining step.
   Step 2: β-hydride elimination → enol–Pd → tautomerizes/releases methyl ketone + Pd(0) + H+.
   Step 3 (catalyst reoxidation): Pd(0) + 2CuCl2 → PdCl2 + 2CuCl; CuCl reoxidized by O2.
6. KEY_FEATURES: converts RCH=CH2 → RCOCH3 (Markovnikov oxygen placement but ketone product); internal alkenes react slower; anti-Markovnikov Wacker variants developed with special ligands; mechanism of hydroxypalladation vs alternative pathways debated historically — now strongly supported.
7. EVIDENCE_STATUS: established; hydroxypalladation intermediate confirmed by labeling and kinetics.
8. RELATED_RXN: oxidation records; ketone synthesis
9. RELATED_MECH: MECH-000026 (acid hydration — product-different parallel), MECH-000115 (β-H elimination core step)
10. REFERENCES: Smidt/Wacker original (1959); Tsuji oxidation reviews.

### MECH-000092 — Divinylcyclopropane rearrangement mechanism
1. MECH_ID: MECH-000092
2. NAME: Divinylcyclopropane rearrangement (Cope-type ring expansion)
3. CLASSIFICATION: pericyclic; rearrangement; strain-driven
4. OVERVIEW: cis-1,2-Divinylcyclopropane → cycloheptadiene via Cope [3,3] rearrangement; cyclopropane ring strain provides driving force (~27 kcal/mol).
5. ELEMENTARY_STEPS:
   Step 1 (only step): concerted [3,3]-sigmatropic — two vinyl groups on cyclopropane rearrange; broken cyclopropane C–C bond opens as new σ bond forms → cycloheptadiene.
   Stereospecific: cis-1,2-divinyl is reactive; trans cannot align for chair TS (requires boat/high energy).
   Vinylcyclopropane-cyclopentene rearrangement (MECH-000093) is the one-vinyl analog — formally homo-1,5-diene Cope.
6. KEY_FEATURES: thermal rearrangement facile (often spontaneous above rt for cis isomer); stereospecific; used in synthesis of medium rings; trans isomer rearranges only under forcing conditions.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: rearrangement records
9. RELATED_MECH: MECH-000076 (Cope parent), MECH-000093 (vinylcyclopropane)
10. REFERENCES: standard pericyclic texts; vinylcyclopropane reviews.

### MECH-000093 — Vinylcyclopropane rearrangement mechanism
1. MECH_ID: MECH-000093
2. NAME: Vinylcyclopropane rearrangement (homo-Cope → cyclopentene)
3. CLASSIFICATION: pericyclic; rearrangement; strain-driven
4. OVERVIEW: Vinylcyclopropane → cyclopentene via concerted [1,3]-sigmatropic-like process (formally a homo-1,5-diene Cope); ring strain released drives reaction.
5. ELEMENTARY_STEPS:
   Step 1 (only step): concerted rearrangement through bis-homoaromatic or diradical TS — debate exists whether mechanism is concerted pericyclic vs stepwise diradical (divinylcyclopropane case is firmly Cope-type; vinylcyclopropane less certain — proposed/debated).
   Stereospecificity observed (cis/trans isomers give stereospecific cyclopentenes) supports concerted character.
6. KEY_FEATURES: thermal rearrangement facile; used to make cyclopentenes; metal-catalyzed versions (Pd, Rh) proceed via π-allyl intermediates — different mechanism; cis/trans stereospecificity evidence.
7. EVIDENCE_STATUS: thermal concerted mechanism strongly supported but concerted vs diradical debated; metal-catalyzed variant established as π-allyl pathway.
8. RELATED_RXN: rearrangement records
9. RELATED_MECH: MECH-000076 (Cope), MECH-000092 (divinylcyclopropane), MECH-000055 (metal-catalyzed variant)
10. REFERENCES: Binger reviews; standard texts.

### MECH-000094 — Dyotropic rearrangement mechanism
1. MECH_ID: MECH-000094
2. NAME: Dyotropic rearrangement (concerted two-group migration)
3. CLASSIFICATION: pericyclic; rearrangement; concerted
4. OVERVIEW: Two groups migrate simultaneously to adjacent positions in a cyclic TS; includes [1,2]-dyotropic (e.g., sulfoxide → sulfenate? actually 1,2-dyotropic: e.g., R2S=O thermolysis) and [3,3]-dyotropic variants; cheletropic extrusion is limiting case.
5. ELEMENTARY_STEPS:
   Step 1 (only step): concerted cyclic TS where both migrating σ bonds reorganize; linear or nonlinear TS geometry debated for specific cases.
   Examples: [1,2]-dyotropic rearrangement of sulfoxides to sulfenates (thermal); [3,3]-dyotropic of divinyl heteroatom compounds; retro-dyotropic cheletropic SO2/CO extrusion (MECH-000096).
6. KEY_FEATURES: fully concerted; stereospecific; mechanistic classification (pericyclic vs diradical) debated for some sulfoxide cases — thermolysis studies support concerted.
7. EVIDENCE_STATUS: concerted mechanism established for classic cases; boundary with cheletropic/diradical mechanisms proposed for others.
8. RELATED_RXN: rearrangement records
9. RELATED_MECH: MECH-000096 (cheletropic extrusion — related extrusion), MECH-000075 (pericyclic family)
10. REFERENCES: standard pericyclic texts; dyotropic reviews (Meyers).

### MECH-000095 — Cheletropic extrusion mechanism (SO2 / CO)
1. MECH_ID: MECH-000095
2. NAME: Cheletropic reaction / extrusion (SO2, CO extrusion; sulfur dioxide cheletropic addition reverse)
3. CLASSIFICATION: pericyclic; extrusion; concerted
4. OVERVIEW: Cyclic sulfones (sulfolenes) extrude SO2 to give dienes; reverse — SO2 adds cheletropically across diene termini; CO extrusion from α-lactones/ketenes is analogous but less common.
5. ELEMENTARY_STEPS:
   Step 1 (extrusion direction): cyclic sulfone → alkene + SO2 via concerted six-electron TS (SO2 departs as single fragment occupying two termini); reversible — SO2 adds cheletropically to dienes (Diels–Alder-like SO2 trapping).
   CO extrusion: α-lactones/ketenes can extrude CO; ketene cycloadditions reverse extrude CO under photolysis.
   Retro-Diels–Alder SO2 extrusion common in synthesis of strained dienes.
6. KEY_FEATURES: SO2 acts as cheletropic dienophile/electrophile (forms sulfolenes used as masked dienes — Ramberg–Bäcklund-type and Diels–Alder adduct chemistry); concerted pericyclic; equilibrium favors extrusion (SO2 gas escape).
7. EVIDENCE_STATUS: established for sulfolene chemistry; concerted TS strongly supported.
8. RELATED_RXN: extrusion/deprotection records
9. RELATED_MECH: MECH-000094 (dyotropic), MECH-000020 (Diels–Alder SO2 trapping parallel)
10. REFERENCES: standard texts; sulfolene reviews.

### MECH-000096 — Group transfer polymerization mechanism
1. MECH_ID: MECH-000096
2. NAME: Group transfer polymerization (GTP; silyl ketene acetal chain transfer)
3. CLASSIFICATION: polymerization; living; group transfer
4. OVERVIEW: Nucleophilic catalyst (e.g., fluoride, TBAF) transfers silyl group between growing chain and monomer via hypervalent silicon intermediate; methacrylate polymerization gives living narrow-dispersity polymer.
5. ELEMENTARY_STEPS:
   Step 1 (initiation): catalyst (F−/CN−) attacks silyl ketene acetal monomer → carbanion propagating species.
   Step 2 (propagation): carbanion adds to monomer double bond → new carbanion; silyl group transfers between chain ends — "group transfer" keeps single active center count constant.
   Step 3 (termination): protonation or deliberate chain-transfer agent gives controlled Mn; living characteristics (no termination, narrow Đ).
6. KEY_FEATURES: living/controlled radical-free polymerization for (meth)acrylates; monomer = silyl ketene acetal; molecular weight controlled by [M]/[I]; key to commercial PMMA production (DuPont GTP process).
7. EVIDENCE_STATUS: established; hypervalent Si intermediate supported.
8. RELATED_RXN: polymerization records
9. RELATED_MECH: MECH-000097 (ATRP — radical analog), MECH-000098 (RAFT), MECH-000099 (living anionic)
10. REFERENCES: GTP reviews (Webster); DuPont process literature.

### MECH-000097 — Atom transfer radical polymerization (ATRP) mechanism
1. MECH_ID: MECH-000097
2. NAME: Atom transfer radical polymerization (Cu-catalyzed ATRP)
3. CLASSIFICATION: polymerization; radical; controlled/living
4. OVERVIEW: Persistent radical effect — Cu(I)/Cu(II) redox shuttle reversibly caps/uncaps growing radical chain ends; dormant alkyl halide ⇌ active radical equilibrium suppresses termination.
5. ELEMENTARY_STEPS:
   Step 1 (activation): Cu(I)L + R–X (dormant chain end) → Cu(II)–X + R· (propagating radical).
   Step 2 (propagation): R· + monomer → new radical (repeated).
   Step 3 (deactivation): R· + Cu(II)–X → R–X + Cu(I) (radical recapped — persistent radical accumulates, drives equilibrium toward dormant).
   Initiation: alkyl halide initiator sets chain count; termination rare but irreversible (radical-radical).
6. KEY_FEATURES: living/controlled — narrow Đ (~1.05–1.3), predictable Mn = ([M]/[I])·conv·MW; halogen exchange (Cl/Br) tunes activity; ppm-level Cu possible with reducing agents (ARGET/ICAR/SARA ATRP variants); post-functionalization of chain ends.
7. EVIDENCE_STATUS: established; persistent radical effect quantitative (Matyjaszewski).
8. RELATED_RXN: polymerization records
9. RELATED_MECH: MECH-000096 (GTP), MECH-000098 (RAFT — non-metal alternative), MECH-000006 (radical chain foundations), MECH-000043 (Cu redox parallels)
10. REFERENCES: Matyjaszewski ATRP reviews; Nobel-adjacent polymer literature.

### MECH-000098 — RAFT polymerization mechanism
1. MECH_ID: MECH-000098
2. NAME: Reversible addition–fragmentation chain transfer (RAFT)
3. CLASSIFICATION: polymerization; radical; controlled/living
4. OVERVIEW: Thiocarbonylthio (dithioester/trithiocarbonate) RAFT agent mediates rapid degenerative chain transfer — all chains share radical character equally; no metal catalyst needed.
5. ELEMENTARY_STEPS:
   Step 1 (initiation): conventional radical initiator generates R· → adds monomer → propagating radical.
   Step 2 (pre-equilibrium): radical adds to RAFT agent C=S → intermediate radical → fragments to release R-group radical (which starts a new chain).
   Step 3 (main equilibrium — repeated): growing radical Pn· adds to RAFT agent (P–S–C(=S)–S–Pm) → intermediate radical → fragments releasing Pm· or Pn· — chains interchange dormant/active states rapidly.
   Step 4 (termination): rare radical-radical termination as in conventional FRP but suppressed by rapid exchange.
6. KEY_FEATURES: works with nearly all vinyl monomers (acrylates, methacrylates, styrenics, acrylamides); excellent block copolymer synthesis via macro-RAFT agent chain extension; dispersity ~1.1–1.3; no metal contamination; trithiocarbonates most versatile.
7. EVIDENCE_STATUS: established; intermediate radical fragmentation rates measured by EPR/kinetics.
8. RELATED_RXN: polymerization records
9. RELATED_MECH: MECH-000097 (ATRP — analogous control different mechanism), MECH-000096 (GTP)
10. REFERENCES: Moad/Rizzardo/Thang RAFT reviews; CSIRO patent literature.

### MECH-000099 — Living anionic polymerization mechanism
1. MECH_ID: MECH-000099
2. NAME: Living anionic polymerization (organolithium-initiated)
3. CLASSIFICATION: polymerization; ionic; living
4. OVERVIEW: Strong base (n-BuLi) initiates vinyl monomer polymerization; carbanion chain ends remain active indefinitely (no spontaneous termination) → chains grow uniformly → narrow dispersity and block copolymers by sequential monomer addition.
5. ELEMENTARY_STEPS:
   Step 1 (initiation): R–Li + CH2=CHR′ → R–CH2–CH(R′)–Li (carbanion); initiation rate vs propagation rate matters (must be faster initiation for uniform chains — Szwarc criterion).
   Step 2 (propagation): carbanion attacks monomer double bond → new carbanion (repeat; monomer reactivity order styrene > butadiene > isoprene > methacrylate).
   Step 3 (no termination): carbanion stable absent impurities; strict exclusion of H2O/O2/CO2 required.
   Step 4 (functional termination/chain extension): controlled quench (H+, CO2, epoxide) or second monomer addition → block copolymer.
6. KEY_FEATURES: truly living — Đ ~1.01–1.05; MW precisely controlled by [M]/[I]; enables well-defined block copolymers, telechelic polymers; commercial relevance (SBS block copolymers via anionic routes); highly sensitive to impurities.
7. EVIDENCE_STATUS: established (Szwarc 1956 "living" demonstration).
8. RELATED_RXN: polymerization records; SBS production
9. RELATED_MECH: MECH-000096/097/098 (controlled polymerization family), MECH-000018 (organometallic addition parallels)
10. REFERENCES: Szwarc living polymerization; anionic polymerization reviews.

### MECH-000100 — Metallocene insertion polymerization mechanism
1. MECH_ID: MECH-000100
2. NAME: Metallocene-catalyzed olefin polymerization (cossee–arlsman insertion, homogeneous)
3. CLASSIFICATION: organometallic catalysis; polymerization; single-site
4. OVERVIEW: Homogeneous Cp2MCl2 (M = Zr, Ti) activated by MAO inserts alkene into M–C via cossee–arlsman mechanism; ligand symmetry controls tacticity; single-site gives uniform polymers vs heterogeneous Ziegler–Natta (MECH-000060).
5. ELEMENTARY_STEPS:
   Step 1 (activation): Cp2ZrCl2 + MAO (or methylaluminoxane) → cationic Zr–alkyl active species [Cp2Zr–R]+.
   Step 2 (coordination): alkene coordinates to vacant site cis to Zr–C bond.
   Step 3 (1,2-insertion/migratory insertion): alkene inserts into Zr–C with regiospecificity (1,2 for propene → isotactic via chain-end or site control); growing chain migrates to vacant site (cossee–arlsman).
   Step 4 (propagation): repeated insertion; stereocontrol from ligand symmetry (C2-symmetric → isotactic; Cs → syndiotactic).
   Step 5 (chain transfer): β-H transfer to monomer/metal or chain transfer to aluminum → dead chain + new active species.
6. KEY_FEATURES: homogeneous single-site → uniform polymer, narrow Đ, tunable tacticity by ligand design; MAO activator; living behavior possible with certain systems (no β-H elimination for ethylene); distinct from heterogeneous Ziegler–Natta (MECH-000060).
7. EVIDENCE_STATUS: established; insertion regiochemistry and stereocontrol strongly supported by polymer microstructure analysis.
8. RELATED_RXN: polymerization records
9. RELATED_MECH: MECH-000060 (heterogeneous ZN — contrast), MECH-000102 (migratory insertion core step), MECH-000115 (β-H elimination competition)
10. REFERENCES: Brintzinger metallocene reviews; Kaminsky discovery (1980s).

### MECH-000101 — Hydrosilylation mechanism
1. MECH_ID: MECH-000101
2. NAME: Hydrosilylation of alkenes (Speier/Hiyama mechanisms; Pt/Speier, Rh, Fe catalysts)
3. CLASSIFICATION: organometallic catalysis; addition of Si–H across C=C
4. OVERVIEW: Alkene + R3Si–H → alkylsilane via oxidative addition of Si–H to metal, alkene coordination, migratory insertion into M–H or M–Si, reductive elimination.
5. ELEMENTARY_STEPS:
   Speier (Pt) mechanism: H2PtCl6 → Pt(0); Si–H oxidative addition → Pt(II)(H)(SiR3); alkene coordinates; migratory insertion into Pt–H (anti-Markovnikov) or Pt–Si (Markovnikov); reductive elimination → silane.
   Chalk–Harrod mechanism (Rh): insertion into M–Si then C–H reductive elimination — alternative ordering debated for some catalysts.
   Asymmetric hydrosilylation with chiral phosphine–Rh gives enantioenriched silanes.
6. KEY_FEATURES: anti-Markovnikov typical for Pt-catalyzed; functional-group tolerance good; industrial silicone chemistry (crosslinking, sealants); dehydrogenative silylation side reactions possible.
7. EVIDENCE_STATUS: established; Chalk–Harrod vs modified pathway debated for Rh systems (computational studies favor modified Chalk–Harrod).
8. RELATED_RXN: hydrosilylation records; silicone chemistry
9. RELATED_MECH: MECH-000055 (OA/RE framework), MECH-000102 (migratory insertion), MECH-000029 (hydroboration — isoelectronic analog)
10. REFERENCES: Speier 1947; Chalk–Harrod mechanism; hydrosilylation reviews.

### MECH-000102 — Migratory insertion mechanism (alkene/CO into M–C/M–H)
1. MECH_ID: MECH-000102
2. NAME: Migratory insertion (olefin/CO insertion into metal–carbon/metal–hydride bonds)
3. CLASSIFICATION: organometallic elementary step; chain growth core
4. OVERVIEW: Coordinated alkene or CO inserts into adjacent M–R bond via four-center TS; chain-growth step in hydroformylation, polymerization, carbonylation, hydrocyanation.
5. ELEMENTARY_STEPS:
   Step 1 (pre-equilibrium): substrate (alkene/CO) coordinates cis to M–R.
   Step 2 (insertion TS): four-center cyclic TS — M–C(alkyl) bond forms at far alkene carbon, original M–C bond breaks; migratory aptitude and regioselectivity set by sterics/electronics.
   For alkene: 1,2-insertion (metal to less substituted C) vs 2,1-insertion (metal to more substituted C) — see MECH-000103.
   For CO: migratory insertion gives acyl M–C(=O)R — key in hydroformylation and carbonylation.
6. KEY_FEATURES: microscopic reversibility (β-H elimination is microscopic reverse for alkene insertion); rate affected by alkene electronics (electron-poor alkenes faster for some metals); stereochemistry of insertion controls polymer tacticity; computational studies map insertion barriers.
7. EVIDENCE_STATUS: established; insertion geometry (cis requirement) confirmed by labeling and spectroscopy.
8. RELATED_RXN: polymerization/hydroformylation records
9. RELATED_MECH: MECH-000058 (hydroformylation), MECH-000100 (metallocene insertion), MECH-000103 (regiochemistry), MECH-000115 (β-H elimination reverse)
10. REFERENCES: organometallic textbooks (Spessard/Miessler); insertion reviews.

### MECH-000103 — 1,2- vs 2,1-insertion regioselectivity mechanism
1. MECH_ID: MECH-000103
2. NAME: Regioselectivity of migratory insertion (1,2 vs 2,1; Markovnikov vs anti-Markovnikov organometal)
3. CLASSIFICATION: organometallic; regioselectivity; mechanism
4. OVERVIEW: In alkene insertion into M–R, the metal can end up on either carbon; 1,2-insertion puts metal on less substituted carbon (anti-Markovnikov organometal), 2,1 puts it on more substituted (Markovnikov).
5. ELEMENTARY_STEPS:
   Same four-center insertion TS as MECH-000102; regiochemistry determined by:
   - Sterics: bulky ligands favor 1,2 (metal to less hindered C).
   - Electronics: polar M–R bonds (late metals) can favor 2,1 via developing charge buildup.
   - Catalyst identity: early metals (Ti, Zr) almost exclusively 1,2; some Pd/Ni systems give 2,1 for styrenes.
   Chain walking (MECH-000104) can scramble regiochemistry post-insertion via β-H elimination/reinsertion.
6. KEY_FEATURES: controls head-to-tail vs head-to-head polymer microstructure; controls Markovnikov vs anti-Markovnikov hydrofunctionalization products; ligand bite angle and metal electronegativity tune selectivity; asymmetric insertion with chiral ligands gives enantioenriched products.
7. EVIDENCE_STATUS: established; quantitative regioselectivity ratios measured across catalyst series.
8. RELATED_RXN: polymerization/regioselective functionalization records
9. RELATED_MECH: MECH-000102 (insertion step), MECH-000104 (chain walking), MECH-000060/100 (polymer tacticity consequences)
10. REFERENCES: organometallic textbooks; regioselectivity reviews.

### MECH-000104 — Chain walking mechanism (β-H elimination/reinsertion isomerization)
1. MECH_ID: MECH-000104
2. NAME: Chain walking (repeated β-H elimination–reinsertion moving metal along alkyl chain)
3. CLASSIFICATION: organometallic; isomerization; microscopic reversibility
4. OVERVIEW: Metal alkyl undergoes reversible β-H elimination then reinsertion at adjacent position — metal "walks" along carbon chain, isomerizing alkyl ligand until thermodynamic sink (most substituted/internal position) reached.
5. ELEMENTARY_STEPS:
   Step 1 (β-H elimination): M–CH2–CH2–R → M–H + CH2=CH–R (requires syn-coplanar β-H and vacant site).
   Step 2 (reinsertion): alkene re-coordinates → inserts opposite regiochemistry → M moves one carbon.
   Repeat → metal migrates along chain; each step reversible → equilibrium distribution favors most stable alkyl (internal > terminal; branched > linear).
6. KEY_FEATURES: explains Markovnikov selectivity in hydroformylation (linear:branched ratio); chain walking competes with propagation in polymerization (affects molecular weight); isotope scrambling diagnostic; controlled by ligand sterics (bulky ligands slow walking → higher linear selectivity, e.g., bulky phosphites in hydroformylation).
7. EVIDENCE_STATUS: established; direct observation via deuterium labeling and NMR.
8. RELATED_RXN: hydroformylation records
9. RELATED_MECH: MECH-000115 (β-H elimination step), MECH-000102/103 (insertion reverse), MECH-000058
10. REFERENCES: organometallic textbooks; chain walking reviews (Blaise).

### MECH-000105 — Chain transfer mechanism in coordination polymerization
1. MECH_ID: MECH-000105
2. NAME: Chain transfer in coordination polymerization (β-H transfer, transfer to monomer/metal/alkyl)
3. CLASSIFICATION: polymerization; chain termination; mechanism
4. OVERVIEW: Growing polymer chain leaves active site via β-hydrogen transfer to monomer, metal, or cocatalyst — produces dead polymer and new active metal–H/alkyl that reinitiates; controls molecular weight without killing catalyst.
5. ELEMENTARY_STEPS:
   Step 1 (β-H transfer to monomer): growing chain M–P transfers β-H to coordinated monomer → dead polymer P=CH2 (vinyl end group) + M–alkyl(new chain).
   Step 2 (transfer to cocatalyst): M–P + Al–R → M–R + Al–P (chain exchange; common in Ziegler–Natta with AlEt3).
   Step 3 (β-H elimination proper): M–P → M–H + P=CH2 — distinct from transfer (no new chain started; MECH-000115).
6. KEY_FEATURES: β-H transfer to monomer common for propene (gives vinyl-terminated chains); chain transfer to Al-alkyl cocatalyst (in Ziegler–Natta) exchanges chains; β-H elimination proper (MECH-000115) is related but distinct (gives metal hydride + vinyl-terminated dead chain); rate ratios Rp/Rtr determine Mn; living polymerization achieved when chain transfer suppressed.
7. EVIDENCE_STATUS: established; end-group analysis (NMR/IR vinyl groups) confirms.
8. RELATED_RXN: polymerization records
9. RELATED_MECH: MECH-000060/100 (ZN/metallocene context), MECH-000115 (β-H elimination), MECH-000099 (living anionic — contrast, no transfer)
10. REFERENCES: polymer chemistry texts; polymerization mechanism reviews.

### MECH-000106 — Carbene complexes mechanism (Fischer vs Schrock classification)
1. MECH_ID: MECH-000106
2. NAME: Metal carbene complexes — Fischer and Schrock types (bonding/electronic structure)
3. CLASSIFICATION: organometallic; carbene; structure-reactivity
4. OVERVIEW: Two carbene types differ in metal oxidation state and carbene character: Fischer carbenes (low-valent, π-acceptor metals, electrophilic carbene carbon — e.g., (CO)5Cr=C(OMe)Ph) vs Schrock carbenes (high-valent d0 metals, nucleophilic carbene carbon — e.g., Ta=CHtBu, Grubbs Ru alkylidenes).
5. ELEMENTARY_STEPS:
   Fischer carbene formation: metal carbonyl + organolithium → acyl metal → O-alkylation → (CO)5M=C(OR)R′.
   Schrock carbene: high-valent metal halide + alkyl source → α-H abstraction (MECH-000107) → M=CHR.
   Reactivity: Fischer carbenes undergo nucleophilic addition at carbene C (cyclopropanation of electron-rich alkenes); Schrock carbenes undergo [2+2] with olefins (metathesis) and C–H insertion.
6. KEY_FEATURES: classification continuum not absolute (some complexes intermediate); Fischer carbene LUMO at carbene C (electrophilic); Schrock carbene HOMO at carbene C (nucleophilic); both relevant to polymerization catalysts (metallocene alkylidenes are Schrock-type).
7. EVIDENCE_STATUS: established; electronic structure confirmed by spectroscopy and computation.
8. RELATED_RXN: carbene transfer/cyclopropanation records
9. RELATED_MECH: MECH-000059 (Grubbs alkylidene = Schrock-type reactivity), MECH-000107 (α-H abstraction synthesis), MECH-000108 (NHC)
10. REFERENCES: Schrock/Fischer carbene reviews; organometallic textbooks.

### MECH-000107 — α-Hydride abstraction mechanism (carbene synthesis)
1. MECH_ID: MECH-000107
2. NAME: α-Hydride abstraction (α-H elimination; Schrock carbene synthesis)
3. CLASSIFICATION: organometallic; elementary step; carbene generation
4. OVERVIEW: Metal alkyl loses α-hydrogen to base/metal → metal carbene + H2 (or metal hydride); microscopic reverse of 1,2-insertion into M=C.
5. ELEMENTARY_STEPS:
   Step 1: M–CH2R with α-H; base (alkoxide, amide) or second metal center abstracts H → M=CHR + H–base (or M–H).
   Variants: photolytic α-H abstraction; bimolecular α-H abstraction between two metal centers (one abstracts, other accepts hydride).
   Reverse: 1,2-insertion of carbene into M–H regenerates alkyl — microscopic reversibility with migratory insertion.
6. KEY_FEATURES: key step in Schrock carbene synthesis (Ta, W alkylidenes); α-agostic interactions precede abstraction; competing β-H elimination (MECH-000115) usually faster for alkyls with β-H — α-H abstraction requires α-H-only alkyls (e.g., neopentyl, methyl) or photochemical forcing.
7. EVIDENCE_STATUS: established; isotope labeling confirms H transfer.
8. RELATED_RXN: carbene synthesis records
9. RELATED_MECH: MECH-000106 (carbene products), MECH-000102/103 (insertion reverse), MECH-000115 (β-H elimination competition)
10. REFERENCES: Schrock carbene synthesis papers; organometallic textbooks.

### MECH-000108 — N-Heterocyclic carbene (NHC) mechanism in catalysis
1. MECH_ID: MECH-000108
2. NAME: NHC ligand mechanism (σ-donor, π-acceptor; stable carbene organocatalysis)
3. CLASSIFICATION: organometallic/organocatalysis; carbene ligand; mechanism
4. OVERVIEW: NHCs (imidazol-2-ylidenes) are stable singlet carbenes acting as strong σ-donors/weak π-acceptors; in metal catalysis they form L–M bonds enabling cross-couplings; as organocatalysts they activate via umpolung (generate acyl anion equivalents from aldehydes — Breslow intermediate).
5. ELEMENTARY_STEPS:
   Metal-NHC bond: NHC lone pair donates to metal → strong σ bond; steric bulk tunes catalysis; NHCs resist β-H elimination and oxidation → robust ligands.
   Organocatalytic cycle (Breslow): NHC adds to aldehyde C=O → Breslow intermediate (enaminol) → umpolung nucleophile at former carbonyl C → reacts with electrophile (e.g., enal → ester via redox; or Michael acceptor → γ-lactam via benzoin-type).
   Redox esterification: aldehyde + alcohol → ester via NHC-catalyzed hydrogen transfer.
6. KEY_FEATURES: NHC ligands enabled Buchwald–Hartwig-type couplings of challenging substrates; NHC organocatalysis gives umpolung reactivity inaccessible to metal catalysts; stable free carbenes (vs transient Schrock/Fischer) due to π-donation from two nitrogens.
7. EVIDENCE_STATUS: established; Breslow intermediate confirmed by NMR/isotope studies; metal-NHC mechanism well established.
8. RELATED_RXN: cross-coupling records (NHC variants); NHC organocatalysis records
9. RELATED_MECH: MECH-000106 (carbene classification — NHC is third type: stable free carbene), MECH-000064 (Buchwald–Hartwig NHC ligands)
10. REFERENCES: NHC reviews (Nolan, Glorius); organocatalysis texts.

### MECH-000109 — Photoredox catalytic cycle mechanism
1. MECH_ID: MECH-000109
2. NAME: Photoredox catalysis (Ru(bpy)32+ / Ir(ppy)3 cycle; SET initiation)
3. CLASSIFICATION: photochemistry; catalysis; single-electron transfer
4. OVERVIEW: Photoexcited metal complex (MLCT state) is strong reductant/oxidant; oxidatively or reductively quenched by substrate/additive → radical ions that enter bond-forming cycles; catalyst regenerated photochemically.
5. ELEMENTARY_STEPS:
   Step 1 (excitation): Ru(bpy)32+ + hν → *Ru(bpy)32+ (³MLCT, excited-state lifetime ~600 ns; E°* ~ −0.81 V vs SCE reductive, +0.84 V oxidative).
   Step 2 (quenching): *Ru2+ reduces substrate (SET to substrate) or is reduced by sacrificial donor (TEA, DIPEA, Hantzsch ester) → Ru+ or Ru3+.
   Path A (oxidative quench): *Ru2+ + acceptor → Ru3+ + acceptor•− → acceptor radical reacts.
   Path B (reductive quench): *Ru2+ + donor → Ru+ + donor•+ → Ru+ reduces substrate → Ru2+ regenerated.
   Step 3 (radical propagation): substrate radicals add/couple/fragments; second SET may close catalytic cycle.
   Dual catalysis: combines with Ni/Pd cross-coupling, HAT, energy transfer.
6. KEY_FEATURES: mild conditions, visible light, orthogonal to thermal reactivity; enables anti-Markovnikov additions, C–H functionalization, decarboxylative couplings; excited-state redox potentials tunable by ligand/metal (Ir vs Ru); quantum yield typically <1 (photons not chain carriers).
7. EVIDENCE_STATUS: established; quenching pathways and potentials well measured.
8. RELATED_RXN: photoredox reaction records
9. RELATED_MECH: MECH-000110 (energy transfer — complementary), MECH-000111 (TTA-UC), MECH-000073 (singlet oxygen parallel)
10. REFERENCES: MacMillan/photoredox reviews; Nicewicz arene oxidation reviews.

### MECH-000110 — Energy transfer mechanism (FRET / triplet–triplet annihilation)
1. MECH_ID: MECH-000110
2. NAME: Photochemical energy transfer (FRET; TTA upconversion; sensitized reactions)
3. CLASSIFICATION: photochemistry; energy transfer; mechanism
4. OVERVIEW: Excited-state energy transferred between molecules without electron transfer — Förster (dipole–dipole, distance-dependent) or Dexter (electron exchange, contact-required) mechanisms; triplet–triplet annihilation (TTA) upconverts low-energy photons.
5. ELEMENTARY_STEPS:
   FRET: donor D* + acceptor A → D + A* — rate ∝ 1/R⁶ (Förster) or requires orbital overlap (Dexter); spectral overlap required; no chemical change in donor.
   TTA-UC: two triplet sensitizers T1 + T1 → one singlet excited state S1 (E = 2×T1 energy) + ground state → emits higher-energy photon; requires triplet energy pooling.
   Sensitized reactions: triplet sensitizer (benzophenone) transfers energy to substrate → triplet state → reaction inaccessible from singlet (e.g., [2+2] cycloadditions).
6. KEY_FEATURES: FRET is distance ruler in biology (fluorescence microscopy); TTA-UC converts NIR→visible for solar/photodynamic applications; Dexter vs Förster distinguishable by distance dependence and solvent polarity.
7. EVIDENCE_STATUS: established; FRET theory (Förster 1948) quantitatively validated; TTA-UC demonstrated experimentally.
8. RELATED_RXN: photochemistry records
9. RELATED_MECH: MECH-000109 (photoredox — SET contrast), MECH-000071 (sensitized [2+2])
10. REFERENCES: Förster theory; TTA-UC reviews (Simon/Yu); photochemistry texts.

### MECH-000111 — Norrish Type I and Type II mechanisms
1. MECH_ID: MECH-000111
2. NAME: Norrish Type I and Type II photochemical reactions of carbonyls
3. CLASSIFICATION: photochemistry; carbonyl; radical/abstraction
4. OVERVIEW: Carbonyl n→π* excitation → (I) α-cleavage (homolysis) of C–C bond adjacent to C=O giving acyl + alkyl radicals; (II) intramolecular/intermolecular γ-H abstraction giving 1,4-biradical → cleavage or cyclization.
5. ELEMENTARY_STEPS:
   Type I: R–CO–R′ + hν → n,π* → homolysis of α C–C → RCO· + R′· → decarbonylation or radical recombination; cage recombination common.
   Type II: γ-C–H bond aligned with n,π* orbital → intramolecular H abstraction → 1,4-biradical → (a) cleavage to enol + alkene, or (b) oxetane formation if γ-carbon unsaturated, or (c) H-transfer back → photoreduction/isomerization.
   Intermolecular Type II: abstraction from donor solvent → ketyl radical + donor radical.
6. KEY_FEATURES: Type I favored for dialkyl ketones with weak α-bonds; Type II requires γ-H and favorable geometry (six-membered TS); Norrish II drives photodegradation of polymers, atmospheric chemistry (acetone photolysis), vitamin A/retinal photoisomerization context.
7. EVIDENCE_STATUS: established; biradical intermediates supported by trapping and ultrafast spectroscopy.
8. RELATED_RXN: photochemistry records; carbonyl photolysis
9. RELATED_MECH: MECH-000112 (Paternò–Büchi — related biradical chemistry), MECH-000073 (¹O2 photochemistry)
10. REFERENCES: Norrish original; Turro "Modern Molecular Photochemistry"; Yang photocyclization (related).

### MECH-000112 — Paternò–Büchi reaction mechanism
1. MECH_ID: MECH-000112
2. NAME: Paternò–Büchi reaction (carbonyl + alkene photochemical [2+2] → oxetane)
3. CLASSIFICATION: photochemistry; [2+2] cycloaddition; biradical
4. OVERVIEW: Excited carbonyl (n,π*) adds to ground-state alkene in stepwise biradical mechanism → oxetane; stereospecificity varies with biradical lifetime.
5. ELEMENTARY_STEPS:
   Step 1: C=O + hν → n,π* excited state (diradical character at C and O).
   Step 2 (first bond formation): electrophilic carbonyl carbon attacks alkene → 1,4-biradical (carbonyl O radical + carbon radical on alkene).
   Step 3 (biradical lifetime): rotation possible before ring closure — stereospecificity depends on biradical lifetime (fast closure = stereospecific; slow = scrambling).
   Step 4 (ring closure): radical-radical coupling → oxetane.
6. KEY_FEATURES: converts C=O + C=C → oxetane (4-membered O heterocycle); regioselectivity: O-bond to more substituted alkene carbon typically; intramolecular versions highly efficient; used for synthesis of oxetanes (modern medicinal chemistry interest); sensitizer may be required for unreactive partners.
7. EVIDENCE_STATUS: established; biradical intermediate confirmed by stereochemical scrambling studies.
8. RELATED_RXN: photochemical cycloaddition records; oxetane synthesis
9. RELATED_MECH: MECH-000071 (thermal [2+2] — contrast), MECH-000111 (Norrish — related biradical), MECH-000073 (¹O2 [2+2] competition)
10. REFERENCES: Paternò–Büchi original; Turro; oxetane synthesis reviews.

### MECH-000113 — Di-π-methane rearrangement mechanism
1. MECH_ID: MECH-000113
2. NAME: Di-π-methane rearrangement (vinylcyclopropane-type photochemical [1,2]-shift)
3. CLASSIFICATION: photochemistry; rearrangement; diradical/zwitterion
4. OVERVIEW: 1,1-divinyl-substituted cyclopropane (or 3-methylene-1,4-pentadiene "barrelene-like") rearranges photochemically to vinylcyclopropane/cyclopropane products via diradical or concerted mechanism.
5. ELEMENTARY_STEPS:
   Step 1: hν excitation of one vinyl group (π→π*); for divinylcyclopropane, excitation leads to cyclopropylcarbinyl radical character.
   Step 2: vinyl-vinyl interaction — one vinyl migrates across cyclopropane: breaking/forming bonds give vinylcyclopropane product.
   Mechanistic debate: concerted antarafacial [1,2]-shift vs stepwise diradical/zwitterion — depends on substitution; computational studies support mixed character.
   Oxa-di-π-methane variant: β,γ-unsaturated carbonyl (e.g., β,γ-unsaturated ketone) → cyclopropane-carbaldehyde via analogous rearrangement — established mechanism.
6. KEY_FEATURES: suprafacial-suprafacial photochemical [1,2]-shift allowed; oxa-di-π-methane well-established in synthesis (irradiation of divinyl ketones → cyclopropanes); di-π-methane used for strained ring synthesis.
7. EVIDENCE_STATUS: oxa-di-π-methane established; classic di-π-methane mechanism debated (concerted vs stepwise — proposed).
8. RELATED_RXN: photochemical rearrangement records
9. RELATED_MECH: MECH-000092/093 (thermal vinylcyclopropane rearrangements — contrast), MECH-000111 (Norrish carbonyl photochemistry)
10. REFERENCES: Zimmerman di-π-methane studies; oxa-di-π-methane reviews.

### MECH-000114 — Carbometalation mechanism
1. MECH_ID: MECH-000114
2. NAME: Carbometalation (addition of M–C bond across unsaturated substrate)
3. CLASSIFICATION: organometallic; addition; elementary step
4. OVERVIEW: Organometallic reagent adds its carbon fragment across C=C or C≡C — either concerted (four-center) or stepwise via metal-activated intermediate; distinct from hydrometallation (which transfers M–H).
5. ELEMENTARY_STEPS:
   Concerted pathway: organocuprate/organoborane adds R group + metal across double bond in one step (e.g., carbocupration of alkynes → vinyl cuprates; Suzuki-type hydroboration alternatives).
   Catalytic pathway: metal activates alkene (coordination) → migratory insertion of M–R into coordinated C=C → new M–C bond and C–C bond formed; net R and M add across alkene.
   Zr-catalyzed carboalumination (Negishi): Et2AlCl + Cp2ZrCl2 → zirconocene alkyl adds across alkyne → vinylalane — key to iterative synthesis.
6. KEY_FEATURES: forms C–C bond while installing metal for further functionalization; regioselectivity often anti-Markovnikov (metal to less substituted); iterative carboalumination enables polypropionate synthesis; distinct from hydrocyanation (M–CN) and hydrometallation (M–H).
7. EVIDENCE_STATUS: established; zirconocene carboalumination mechanism well characterized.
8. RELATED_RXN: carbometalation records; iterative synthesis
9. RELATED_MECH: MECH-000102 (migratory insertion core), MECH-000101 (hydrosilylation analog), MECH-000029 (hydroboration — M–H variant)
10. REFERENCES: Negishi carboalumination; organometallic textbooks.

### MECH-000115 — β-Hydride elimination mechanism (organometallic)
1. MECH_ID: MECH-000115
2. NAME: β-Hydride elimination (chain termination in coordination chemistry/polymerization)
3. CLASSIFICATION: organometallic; elementary step; microscopic reverse of insertion
4. OVERVIEW: Metal alkyl with β-hydrogen undergoes syn-coplanar elimination → metal hydride + alkene; microscopic reverse of 1,2-insertion into M–H; ubiquitous in catalysis and polymerization.
5. ELEMENTARY_STEPS:
   Step 1 (geometry requirement): β-C–H bond must be syn-coplanar to M–C bond and metal needs vacant coordination site (agostic interaction precedes elimination).
   Step 2 (four-center TS): H transfers from β-C to metal while Cα=Cβ π bond forms → M–H + alkene.
   Reverse: alkene inserts into M–H (1,2-insertion) → metal alkyl.
6. KEY_FEATURES: requires vacant site (18-electron rule); syn stereospecificity; competition with reductive elimination and chain transfer determines catalyst lifetime; in polymerization β-H elimination terminates chains (vs β-H transfer to monomer — MECH-000105); in hydroformylation chain walking uses β-H elimination/reinsertion (MECH-000104).
7. EVIDENCE_STATUS: established; isotope effects and stereochemical studies confirm syn requirement.
8. RELATED_RXN: polymerization termination records; hydroformylation
9. RELATED_MECH: MECH-000102 (insertion reverse), MECH-000104 (chain walking), MECH-000105 (chain transfer distinction), MECH-000091 (Wacker uses β-H elimination productively)
10. REFERENCES: organometallic textbooks; β-H elimination reviews.

### MECH-000116 — Oxidative addition mechanism (detailed)
1. MECH_ID: MECH-000116
2. NAME: Oxidative addition (concerted three-center vs SN2 vs radical pathways)
3. CLASSIFICATION: organometallic; elementary step; mechanism variants
4. OVERVIEW: Metal inserts into σ bond (H–H, C–X, Si–H) increasing oxidation state by 2 and coordination number; three mechanistic pathways — concerted (3-center TS), SN2-like (nucleophilic attack), radical (atom abstraction).
5. ELEMENTARY_STEPS:
   Concerted pathway (H2, nonpolar C–H on Pt(0)/Ir(I)): three-center TS where σ bond donates into metal d-orbital while metal back-donates into σ* — symmetric, no intermediate; favored by electron-rich low-valent metals.
   SN2-like pathway (C–X with good LG): metal acts as nucleophile attacking carbon → pentacoordinate carbon TS → M–C bond forms, X leaves to metal.
   Radical pathway (C–X on first-row metals): single-electron transfer → radical pair → cage recombination or escape.
6. KEY_FEATURES: rate depends on metal electron richness, ligand effects, substrate bond polarity; oxidative addition is microscopic reverse of reductive elimination; stereochemistry retention/inversion diagnostic of pathway; essential in all cross-coupling cycles (MECH-000055, 061–065).
7. EVIDENCE_STATUS: established; pathway assignment case-dependent (all three observed).
8. RELATED_RXN: cross-coupling records; oxidative addition studies
9. RELATED_MECH: MECH-000055 (OA/RE framework), MECH-000061–065 (cross-couplings), MECH-000101 (Si–H addition)
10. REFERENCES: organometallic textbooks; Crabtree oxidative addition review.

### MECH-000117 — σ-Bond metathesis mechanism (early-metal)
1. MECH_ID: MECH-000117
2. NAME: σ-Bond metathesis (four-center exchange without oxidation state change)
3. CLASSIFICATION: organometallic; elementary step; early-metal alternative to OA
4. OVERVIEW: d0 metals (early transition metals, lanthanides) cannot do oxidative addition (no accessible higher oxidation state); instead σ bonds exchange via four-center TS preserving metal oxidation state.
5. ELEMENTARY_STEPS:
   Step 1 (only step): four-center cyclic TS — M–R + H–X → M–X + R–H (or M–R + R′–X → M–X + R–R′); no change in metal oxidation state or electron count.
   Driving force: formation of stronger M–X bond (M–O, M–N) or release of stable R–H/R–R′.
   Examples: lanthanide-catalyzed hydrogenation (M–H + H2 → M–H + H2 via σ-bond metathesis); early-metal C–H activation.
6. KEY_FEATURES: explains reactivity of d0 complexes that cannot oxidatively add; four-center TS geometry analogous to pericyclic [2+2]; no radical intermediates; important for early-metal polymerization catalysts and lanthanide catalysis.
7. EVIDENCE_STATUS: established; KIE and computational studies confirm four-center TS.
8. RELATED_RXN: early-metal catalysis records
9. RELATED_MECH: MECH-000116 (oxidative addition — oxidative-state-changing contrast), MECH-000069 (hydroamination uses σ-bond metathesis for N–H activation)
10. REFERENCES: organometallic textbooks; Watson σ-bond metathesis review.

### MECH-000118 — Coordination-insertion mechanism (general framework)
1. MECH_ID: MECH-000118
2. NAME: Coordination-insertion mechanism (alkene/alkyne insertion into M–H/M–C; hydrofunctionalization core)
3. CLASSIFICATION: organometallic; mechanism framework; hydrofunctionalization
4. OVERVIEW: General mechanism for metal-catalyzed addition of H–X or R–X across unsaturated bonds: substrate coordinates → migratory insertion into M–H or M–C → product-forming step (protonolysis/RE/σ-bond metathesis) regenerates catalyst.
5. ELEMENTARY_STEPS:
   Step 1 (coordination): alkene/alkyne binds vacant site cis to M–H or M–C.
   Step 2 (migratory insertion): substrate inserts into M–H or M–C bond → new M–C bond and C–H/C–C bond (see MECH-000102/103 for regioselectivity).
   Step 3 (product release): σ-bond metathesis with H–X donor, protonolysis, or reductive elimination releases functionalized product and regenerates M–X/M–H active species.
6. KEY_FEATURES: unifying framework for hydroformylation (CO insertion variant), hydrocyanation, hydrosilylation, hydroamination, polymerization; regioselectivity determined by insertion step; chain walking (MECH-000104) can scramble; applied to alkyne hydrofunctionalization (anti-Markovnikov via vinyl metal intermediates).
7. EVIDENCE_STATUS: established as framework; individual applications have varying mechanistic evidence.
8. RELATED_RXN: hydrofunctionalization records
9. RELATED_MECH: MECH-000102/103/104/115 (component steps), MECH-000069/090/101 (applications)
10. REFERENCES: organometallic textbooks; hydrofunctionalization reviews (Beller, Togni).

### MECH-000119 — Fischer carbene mechanism detail (electrophilic carbene transfer)
1. MECH_ID: MECH-000119
2. NAME: Fischer carbene mechanism (nucleophilic attack at carbene carbon; cyclopropanation)
3. CLASSIFICATION: organometallic; carbene; mechanism detail
4. OVERVIEW: Fischer carbene (CO)5Cr=C(OR)R′ has electrophilic carbene carbon; nucleophiles (alkenes, enamines) attack carbene C → zwitterionic intermediate → collapse to cyclopropane or other products.
5. ELEMENTARY_STEPS:
   Step 1 (nucleophilic attack): alkene π bond attacks electrophilic carbene carbon → zwitterion with Cr–C bond and alkene-derived cation.
   Step 2 (ring closure/proton transfer): intramolecular attack closes cyclopropane or rearranges → product.
   Alternative: carbonyl-ylide formation for cycloaddition with dipolarophiles.
   Catalyst regeneration: ligand exchange releases product, carbene precursor re-forms.
6. KEY_FEATURES: carbene carbon electrophilicity (LUMO) enables attack by electron-rich alkenes; methoxy substituent stabilizes carbene; cyclopropanation of enol ethers/enamines gives functionalized cyclopropanes; asymmetric versions with chiral chromium carbenes.
7. EVIDENCE_STATUS: established; zwitterionic intermediate supported by trapping and labeling.
8. RELATED_RXN: carbene transfer/cyclopropanation records
9. RELATED_MECH: MECH-000106 (Fischer vs Schrock classification), MECH-000108 (NHC — nucleophilic carbene contrast)
10. REFERENCES: Fischer carbene reviews; cyclopropanation reviews (Doyle Rh carbenes — different mechanism).
