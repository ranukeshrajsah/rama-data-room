---
title: "Mechanism Archive — Organic Reaction Mechanisms (Part A)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/05_MECHANISM_ARCHIVE/mechanisms_organic.md
document_type: document
last_reviewed: 2026-11-24
---
# Mechanism Archive — Organic Reaction Mechanisms (Part A)
- Archive ID: MECH-ORG
- Authoring agent: W
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: MECH-000001 – MECH-000030
- Companion file: `mechanisms_inorganic_biochem.md` (MECH-000031+)
- Links to reaction records: `04_REACTION_ARCHIVE/` (RXN- ids).

![Arrhenius rate constant vs temperature](assets/arrhenius.png) <!-- asset:chemistry_master_corpus-arrhenius.png -->
















## MECHANISM RECORD FORMAT
Each record: ID · NAME · CLASSIFICATION · OVERVIEW · ELEMENTARY_STEPS
(intermediates + transition states) · KEY_FEATURES · EVIDENCE_STATUS
(established / strongly supported / proposed / speculative) ·
RELATED_RXN · RELATED_MECH · REFERENCES

<!-- APPEND -->

### MECH-000001 — SN2 (concerted bimolecular nucleophilic substitution)
1. MECH_ID: MECH-000001
2. NAME: SN2 mechanism
3. CLASSIFICATION: substitution; aliphatic; bimolecular
4. OVERVIEW: Single concerted step — nucleophile attacks carbon from backside while leaving group departs; five-coordinate trigonal-bipyramidal TS.
5. ELEMENTARY_STEPS:
   Step 1 (rate- and product-determining): Nu− + R–LG →[TS: Nu···C···LG linear arrangement] Nu–R + LG−. No intermediate.
   TS geometry: backside attack antiperiplanar to C–LG bond; inversion of configuration (Walden inversion).
6. KEY_FEATURES: second-order kinetics (rate = k[RX][Nu]); primary KIE when Nu–H/D; reactivity order CH3 > 1° > 2° >> 3° (steric); polar aprotic solvents accelerate; strong nucleophiles required.
7. EVIDENCE_STATUS: established — stereochemistry, kinetics, isotope effects all confirmed.
8. RELATED_RXN: RXN-000037, RXN-000044
9. RELATED_MECH: MECH-000002 (SN1 contrast), MECH-000031 (SN2@Si inorganic analog)
10. REFERENCES: Ingold mechanistic studies 1920s–30s; March's Advanced Organic Chemistry.

![Acid–base titration curve (weak acid + strong base)](assets/titration.png) <!-- asset:chemistry_master_corpus-titration.png -->

### MECH-000002 — SN1 (stepwise unimolecular substitution)
1. MECH_ID: MECH-000002
2. NAME: SN1 mechanism
3. CLASSIFICATION: substitution; carbocation; unimolecular
4. OVERVIEW: Two steps — ionization to carbocation (rate-determining), then fast nucleophile capture.
5. ELEMENTARY_STEPS:
   Step 1 (slow): R–LG → R+ + LG− (heterolysis; carbocation intermediate).
   Step 2 (fast): R+ + Nu → R–Nu (or solvent → solvolysis product).
   Refined picture: ion pairs (contact → solvent-separated → free ions, Winstein) — nucleophile may attack ion pair giving partial inversion or retention.
6. KEY_FEATURES: first-order kinetics (rate = k[RX]); zero order in Nu; polar protic solvents favor; carbocation stability order 3° > 2° > 1°; racemization typical, partial inversion via ion pairs; rearrangements possible.
7. EVIDENCE_STATUS: established; ion-pair refinements strongly supported (Winstein, 1950s).
8. RELATED_RXN: RXN-000038
9. RELATED_MECH: MECH-000003 (E1), carbocation rearrangement (proposed for unsymmetrical cases)
10. REFERENCES: Winstein ion-pair studies; Ingold; March's AOC.

### MECH-000003 — E1 (unimolecular elimination)
1. MECH_ID: MECH-000003
2. NAME: E1 mechanism
3. CLASSIFICATION: elimination; carbocation; unimolecular
4. OVERVIEW: Stepwise — substrate ionizes to carbocation, then base removes β-H.
5. ELEMENTARY_STEPS:
   Step 1 (slow): same ionization as SN1 → carbocation.
   Step 2 (fast): base abstracts β-proton → alkene + H+.
   E1 and SN1 compete from same carbocation; product ratio depends on nucleophile/basicity and temperature.
6. KEY_FEATURES: first-order kinetics; carbocation intermediate allows rearrangement; Zaitsev alkene major; favored by weak nucleophiles/polar protic solvents/heat.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000040
9. RELATED_MECH: MECH-000002, MECH-000004
10. REFERENCES: Ingold E1/SN1 competition studies.

### MECH-000004 — E2 (concerted bimolecular elimination)
1. MECH_ID: MECH-000004
2. NAME: E2 mechanism
3. CLASSIFICATION: elimination; bimolecular; concerted
4. OVERVIEW: Single step — base removes β-H as C–X bond breaks; anti-periplanar geometry required (E) or syn (small rings/special cases).
5. ELEMENTARY_STEPS:
   Step 1 (only step): Base− approaches β-H while C–LG bond breaks in same TS → alkene + LG− + BH. Anti-periplanar arrangement minimizes electron repulsion (Hughes–Ingold).
6. KEY_FEATURES: second-order kinetics (rate = k[RX][B]); large primary KIE (kH/kD 3–8); bulky bases (t-BuOK) give Hofmann product; cyclohexyl systems require trans-diaxial H/X; no rearrangement (no intermediate).
7. EVIDENCE_STATUS: established; anti-periplanar requirement confirmed by stereochemical studies.
8. RELATED_RXN: RXN-000039
9. RELATED_MECH: MECH-000001 (SN2 competition), MECH-000005 (E1cb)
10. REFERENCES: Hughes–Ingold E2 studies; Carey & Sundberg.

### MECH-000005 — E1cb (elimination via carbanion)
1. MECH_ID: MECH-000005
2. NAME: E1cb mechanism
3. CLASSIFICATION: elimination; carbanion intermediate
4. OVERVIEW: Base removes acidic β-H first (slow), then leaving group departs (fast) — relevant for β-halo carbonyls, nitro compounds.
5. ELEMENTARY_STEPS:
   Step 1 (slow): B− removes proton α to EWG → resonance-stabilized carbanion.
   Step 2 (fast): LG departs → alkene.
   Variant E1cB-irreversible when carbanion formation rate-limiting and deprotonation irreversible.
6. KEY_FEATURES: observed with electron-withdrawing groups stabilizing carbanion; anti elimination typical; base strength requirement lower than E2.
7. EVIDENCE_STATUS: established for activated substrates; generality debated (E1cb often indistinguishable from E2 on activated systems — proposed spectrum).
8. RELATED_RXN: aldol condensation dehydration (RXN-000060)
9. RELATED_MECH: MECH-000004
10. REFERENCES: Bunnett E1cB studies; March's AOC.

### MECH-000006 — Radical halogenation chain mechanism
1. MECH_ID: MECH-000006
2. NAME: Free-radical halogenation of alkanes
3. CLASSIFICATION: substitution; radical chain
4. OVERVIEW: Three-stage chain — initiation, propagation (two steps repeating), termination.
5. ELEMENTARY_STEPS:
   Initiation: X2 →hν/Δ→ 2 X·
   Propagation: X· + RH → HX + R· ; R· + X2 → RX + X· (chain continues)
   Termination: 2 X·, 2 R·, or R· + X· → non-radical products.
6. KEY_FEATURES: selectivity by C–H bond strength (Br2 >> Cl2 selective); chain length ~10^3–10^6; H abstraction rate-determining for selectivity; solvent cage effects.
7. EVIDENCE_STATUS: established; chain kinetics well characterized.
8. RELATED_RXN: RXN-000071, RXN-000072
9. RELATED_MECH: MECH-000007 (radical addition)
10. REFERENCES: Kharasch chain chemistry; Ingold radical studies.

### MECH-000007 — Radical addition (anti-Markovnikov HX)
1. MECH_ID: MECH-000007
2. NAME: Peroxide-effect radical addition of HBr
3. CLASSIFICATION: addition; radical chain
4. OVERVIEW: Peroxide initiates Br· radicals; Br· adds to less-substituted alkene carbon → more stable carbon radical → abstracts H from HBr.
5. ELEMENTARY_STEPS:
   Initiation: ROOR → 2 RO· ; RO· + HBr → ROH + Br·
   Propagation: Br· + CH2=CHR → BrCH2–C·HR (more stable radical) ; ·CHR–CH2Br + HBr → product + Br·
   Termination: radical-radical.
6. KEY_FEATURES: only HBr shows peroxide effect (H–Cl too strong, H–I chain too slow); anti-Markovnikov; chain inhibited by O2; electrophilic radical adds to electron-rich alkene.
7. EVIDENCE_STATUS: established (Kharasch–Mayo 1933).
8. RELATED_RXN: RXN-000049 vs RXN-000048
9. RELATED_MECH: MECH-000006
10. REFERENCES: Kharasch & Mayo 1933 JACS 55, 2468.

### MECH-000008 — Electrophilic aromatic substitution (general σ-complex)
1. MECH_ID: MECH-000008
2. NAME: EAS mechanism (arenium ion / σ-complex pathway)
3. CLASSIFICATION: substitution; aromatic; electrophilic
4. OVERVIEW: Two steps — electrophile adds to ring forming resonance-stabilized σ-complex (arenium/Wheland intermediate), then deprotonation restores aromaticity.
5. ELEMENTARY_STEPS:
   Step 1 (rate-limiting): E+ adds to aromatic π system → σ-complex (cyclohexadienyl cation, positive charge delocalized over ortho/para positions).
   Step 2 (fast): base removes ring proton → aromatic product + H+.
   For reversible reactions (sulfonation), step 2 can reverse — desulfonation.
6. KEY_FEATURES: σ-complex is high-energy intermediate (loss of aromaticity); substituent effects predictable (EDG o/p director, EWG m director); kinetic vs thermodynamic control in reversible cases.
7. EVIDENCE_STATUS: established; σ-complex intermediates detected/characterized.
8. RELATED_RXN: RXN-000066–070
9. RELATED_MECH: MECH-000009 (nitration), MECH-000010 (Friedel–Crafts), MECH-000011 (halogenation)
10. REFERENCES: Ingold EAS theory; Wheland intermediate proposal.

### MECH-000009 — Nitration mechanism (nitronium ion pathway)
1. MECH_ID: MECH-000009
2. NAME: Aromatic nitration mechanism
3. CLASSIFICATION: substitution; EAS; nitro introduction
4. OVERVIEW: Mixed acid generates NO2+ (nitronium ion) electrophile; standard σ-complex mechanism follows.
5. ELEMENTARY_STEPS:
   Step 0 (pre-equilibrium): HNO3 + H2SO4 ⇌ NO2+ + HSO4− + H2O (nitronium formation).
   Step 1: NO2+ + ArH → σ-complex.
   Step 2: σ-complex → ArNO2 + H+.
6. KEY_FEATURES: NO2+ confirmed as electrophile (Raman/IR, salts isolated); irreversible (no denitration under conditions); dinitration needs harsher conditions (NO2 deactivates).
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000068
9. RELATED_MECH: MECH-000008
10. REFERENCES: Ingold nitration studies; Olah nitronium characterization.

### MECH-000010 — Friedel–Crafts alkylation mechanism
1. MECH_ID: MECH-000010
2. NAME: Friedel–Crafts alkylation mechanism
3. CLASSIFICATION: substitution; EAS; C–C bond formation
4. OVERVIEW: Lewis acid polarizes alkyl halide → carbocation-like electrophile (or carbocation); standard σ-complex mechanism.
5. ELEMENTARY_STEPS:
   Step 0: R–X + AlCl3 → Rδ+···X–AlCl3δ− (polarized complex or free carbocation for stable cases).
   Step 1: electrophile + ArH → σ-complex.
   Step 2: σ-complex → ArR + H+ (deprotonation).
   Carbocation rearrangement possible between steps 0–1 (hydride/methyl shifts).
6. KEY_FEATURES: polyalkylation (product more reactive than benzene); rearrangement for 1°→2°/3°; fails on deactivated rings; Lewis acid–HCl complex deactivates catalyst.
7. EVIDENCE_STATUS: established; rearrangements and polyalkylation confirmed experimentally.
8. RELATED_RXN: RXN-000066
9. RELATED_MECH: MECH-000008, MECH-000012 (acylation contrast — no rearrangement)
10. REFERENCES: Friedel–Crafts original; modern zeolite mechanism studies.

### MECH-000011 — Friedel–Crafts acylation mechanism
1. MECH_ID: MECH-000011
2. NAME: Friedel–Crafts acylation mechanism
3. CLASSIFICATION: substitution; EAS; C–C bond formation
4. OVERVIEW: Acyl chloride + Lewis acid → acylium ion (resonance-stabilized R–C≡O+ ↔ R–C+=O) or polarized complex; σ-complex mechanism.
5. ELEMENTARY_STEPS:
   Step 0: RCOCl + AlCl3 → RCO+ (acylium) + AlCl4− (or tight complex).
   Step 1: acylium + ArH → σ-complex (acylium is less reactive than carbocation → monoacylation favored).
   Step 2: σ-complex → ArCOR + H+.
6. KEY_FEATURES: no carbocation rearrangement (acylium resonance-stabilized); product ketone deactivates ring → monoacylation natural; meta director product.
7. EVIDENCE_STATUS: established; acylium ion intermediates characterized.
8. RELATED_RXN: RXN-000067
9. RELATED_MECH: MECH-000008, MECH-000010
10. REFERENCES: acylium ion spectroscopy; standard texts.

### MECH-000012 — Friedel–Crafts halogenation mechanism (aryl halogenation)
1. MECH_ID: MECH-000012
2. NAME: Aromatic halogenation mechanism
3. CLASSIFICATION: substitution; EAS; halogen introduction
4. OVERVIEW: Lewis acid polarizes X2 → X+ equivalent (or X2–LA complex); σ-complex mechanism; base removes H+.
5. ELEMENTARY_STEPS:
   Step 0: X2 + FeX3 → Xδ+···XFeX3δ− polarized complex.
   Step 1: polarized X2 + ArH → σ-complex + FeX4−? (formally X+ transfer).
   Step 2: σ-complex → ArX + H+ (deprotonation; FeX4− + H+ → FeX3 + HX regenerates catalyst).
6. KEY_FEATURES: FeX3 regenerated (true catalyst); anhydrous conditions essential; phenols/anisoles halogenate without catalyst (activated rings).
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000070
9. RELATED_MECH: MECH-000008
10. REFERENCES: standard EAS literature.

### MECH-000013 — Aldol addition mechanism
1. MECH_ID: MECH-000013
2. NAME: Aldol addition mechanism
3. CLASSIFICATION: condensation; enolate chemistry; C–C bond formation
4. OVERVIEW: Base generates enolate → enolate attacks second carbonyl → alkoxide → protonation.
5. ELEMENTARY_STEPS:
   Step 1 (pre-equilibrium): α-H abstraction → enolate (small concentration).
   Step 2 (C–C forming): enolate C attacks carbonyl C of second aldehyde → alkoxide.
   Step 3: alkoxide protonated → β-hydroxy carbonyl (aldol).
6. KEY_FEATURES: crossed aldol needs non-enolizable partner; self-condensation statistical; equilibrium unless dehydration follows; enamine catalysis (proline) alternative pathway.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000059
9. RELATED_MECH: MECH-000014 (condensation), MECH-000015 (Claisen)
10. REFERENCES: standard carbonyl chemistry.

### MECH-000014 — Aldol condensation (dehydration) mechanism
1. MECH_ID: MECH-000014
2. NAME: Aldol condensation dehydration step
3. CLASSIFICATION: condensation; E1cb elimination
4. OVERVIEW: β-hydroxy carbonyl loses water → α,β-unsaturated carbonyl (enone/enal).
5. ELEMENTARY_STEPS:
   Step 1: base removes α-H (between carbonyls) → stabilized enolate.
   Step 2: OH leaves from β-carbon → C=C forms conjugated with C=O.
   E1cb character — carbanion stabilized by carbonyl; sometimes concerted E2-like.
6. KEY_FEATURES: conjugation drives irreversibility; E geometry major acyclic; intramolecular → cyclic enones (Robinson annulation component).
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000060
9. RELATED_MECH: MECH-000005 (E1cb), MECH-000013
10. REFERENCES: standard texts; Robinson annulation reviews.

### MECH-000015 — Claisen condensation mechanism
1. MECH_ID: MECH-000015
2. NAME: Claisen condensation mechanism
3. CLASSIFICATION: condensation; ester enolate; C–C bond formation
4. OVERVIEW: Ester enolate attacks second ester carbonyl → tetrahedral intermediate → alkoxide leaves → β-ketoester enolate.
5. ELEMENTARY_STEPS:
   Step 1: base removes α-H of ester → ester enolate (requires strong base like NaOEt).
   Step 2: enolate attacks ester C=O → tetrahedral intermediate.
   Step 3: EtO− leaves → β-ketoester (as enolate).
   Step 4 (workup): protonation → β-ketoester.
   Key: product β-ketoester enolate is more stable → equilibrium pulled by stoichiometric base.
6. KEY_FEATURES: needs stoichiometric base (unlike aldol which can be catalytic); Dieckmann variant intramolecular → cyclic β-ketoesters; crossed version needs non-enolizable partner.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000061
9. RELATED_MECH: MECH-000013 (aldol parallel), MECH-000016 (Dieckmann)
10. REFERENCES: standard texts; acetoacetic ester synthesis.

### MECH-000016 — Dieckmann cyclization mechanism
1. MECH_ID: MECH-000016
2. NAME: Dieckmann cyclization (intramolecular Claisen)
3. CLASSIFICATION: condensation; ring formation; ester enolate
4. OVERVIEW: Intramolecular Claisen — diester enolate attacks second ester within same molecule → cyclic β-ketoester.
5. ELEMENTARY_STEPS:
   Same as Claisen but intramolecular: enolate formation on one ester → attack on tethered second ester → ring closure (5/6-membered favored) → cyclic β-ketoester enolate → protonation.
6. KEY_FEATURES: 5- and 6-membered rings favored; long-chain diesters cyclize; Dieckmann–Claisen of adipate → 2-carbethoxycyclopentanone.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000061 variant
9. RELATED_MECH: MECH-000015
10. REFERENCES: standard texts.

### MECH-000017 — Grignard reagent formation mechanism
1. MECH_ID: MECH-000017
2. NAME: Grignard reagent formation (Mg insertion)
3. CLASSIFICATION: organometallic synthesis; radical surface chemistry
4. OVERVIEW: Mg metal inserts into C–X bond → RMgX; ether solvent essential.
5. ELEMENTARY_STEPS:
   Proposed radical surface mechanism (partially established):
   Step 1: Mg surface electron transfer → R· + X−/MgX· surface species.
   Step 2: R· + MgX(surface) → RMgX (or R· + Mg· → RMg· + X· → RMgX).
   Ether coordinates Mg, stabilizing reagent and activating surface.
   Induction period → autocatalytic once fresh Mg surface exposed.
6. KEY_FEATURES: ether essential (coordinates Mg, prevents surface passivation); moisture/O2 catastrophic; alkyl iodides > bromides > chlorides reactivity; Wurtz coupling side product.
7. EVIDENCE_STATUS: overall established; detailed radical surface mechanism proposed (spectroscopic/EPR evidence partial — unverified specifics).
8. RELATED_RXN: RXN-000062
9. RELATED_MECH: MECH-000018 (Grignard addition)
10. REFERENCES: Grignard Nobel lecture; surface chemistry studies (Rieke Mg mechanism — proposed).

### MECH-000018 — Grignard addition to carbonyl mechanism
1. MECH_ID: MECH-000018
2. NAME: Grignard addition to C=O (aldehyde/ketone/ester/CO2)
3. CLASSIFICATION: carbonyl addition; organometallic
4. OVERVIEW: Nucleophilic alkyl group transfers from Mg to carbonyl carbon → magnesium alkoxide → acidic workup → alcohol/acid.
5. ELEMENTARY_STEPS:
   Step 1: RMgX coordinates carbonyl O (Mg Lewis acid) → activated C=O.
   Step 2: R group transfers to carbonyl C → tetrahedral magnesium alkoxide.
   Step 3 (workup): H3O+ protonates alkoxide → alcohol.
   Variants: formaldehyde → 1° alcohol; other aldehydes → 2°; ketones → 3°; esters → 3° alcohol (double addition); CO2 → carboxylic acid; epoxides → alcohols (ring opening).
6. KEY_FEATURES: six-center cyclic TS debated (Cram chelation vs open TS — stereochemistry partly proposed); substrate acidity incompatible (OH/NH/SH quench); chemoselective C=O vs C=C.
7. EVIDENCE_STATUS: established overall; TS geometry details debated (proposed for acyclic cases).
8. RELATED_RXN: RXN-000063, RXN-000064
9. RELATED_MECH: MECH-000017
10. REFERENCES: Grignard Nobel lecture; Cram stereochemical studies.

### MECH-000019 — Wittig reaction mechanism
1. MECH_ID: MECH-000019
2. NAME: Wittig olefination mechanism
3. CLASSIFICATION: olefination; phosphorus ylide; pericyclic-like
4. OVERVIEW: Ylide C attacks carbonyl → betaine → oxaphosphetane → syn elimination → alkene + Ph3P=O.
5. ELEMENTARY_STEPS:
   Step 1: ylide carbon (nucleophilic) attacks carbonyl C → betaine (dipolar intermediate, open form).
   Step 2: betaine cyclizes → oxaphosphetane (4-membered ring TS-like intermediate).
   Step 3: syn elimination from oxaphosphetane → alkene + Ph3P=O.
6. KEY_FEATURES: irreversible driven by strong P=O bond; Z-selectivity with unstabilized ylides under kinetic conditions, E with stabilized; no rearrangement; betaine vs concerted pathways debated (mechanism spectrum — partly proposed).
7. EVIDENCE_STATUS: established overall; betaine intermediate directly observed in some cases; concerted vs stepwise debated (proposed spectrum).
8. RELATED_RXN: RXN-000065
9. RELATED_MECH: pericyclic selection rules in D027; FMO theory in D017/D046
10. REFERENCES: Wittig Nobel lecture; Vedejs mechanism studies.

### MECH-000020 — Diels–Alder mechanism
1. MECH_ID: MECH-000020
2. NAME: Diels–Alder [4+2] cycloaddition
3. CLASSIFICATION: pericyclic; cycloaddition; concerted
4. OVERVIEW: Concerted suprafacial-suprafacial — diene HOMO + dienophile LUMO (normal electron demand); two σ bonds form simultaneously, one π bond remains.
5. ELEMENTARY_STEPS:
   Step 1 (only step): cyclic six-center TS → cyclohexene product. No intermediates (concerted pericyclic).
   FMO analysis: electron-withdrawing groups on dienophile lower LUMO → faster; electron-donating on diene raise HOMO → faster.
   Stereochemistry: suprafacial on both → cis substituents stay cis; endo rule (secondary orbital overlap) → kinetic endo adduct.
6. KEY_FEATURES: stereospecific; regioselective predictable; reversible at high T (retro-DA); intramolecular variants powerful; hetero-DA analogs.
7. EVIDENCE_STATUS: established (Nobel 1950; FMO theory explains selectivity).
8. RELATED_RXN: RXN-000057, RXN-000058
9. RELATED_MECH: MECH-000022 (1,3-dipolar cycloaddition — same family as ozonolysis first step)
10. REFERENCES: Diels–Alder Nobel lecture; Fleming "Pericyclic Reactions"; Woodward applications.

### MECH-000021 — Fischer esterification mechanism (AAC2)
1. MECH_ID: MECH-000021
2. NAME: Fischer esterification mechanism (acid-catalyzed acyl–oxygen cleavage)
3. CLASSIFICATION: condensation; carboxylic acid; AAC2
4. OVERVIEW: Acid protonates carbonyl → alcohol attacks → tetrahedral intermediate → proton transfers → water leaves → deprotonation → ester.
5. ELEMENTARY_STEPS:
   Step 1: RCOOH + H+ → protonated carbonyl (resonance-stabilized oxocarbenium).
   Step 2: R′OH attacks → tetrahedral intermediate.
   Step 3: proton transfers → OH2+ leaving group.
   Step 4: water departs → protonated ester.
   Step 5: deprotonation → ester + H+ regenerated.
6. KEY_FEATURES: acyl–O cleavage confirmed by isotope labeling (acyl oxygen retained in ester); reversible; AAC2 (acid-catalyzed acyl-oxygen bimolecular) designation.
7. EVIDENCE_STATUS: established (isotope labeling classic proof).
8. RELATED_RXN: RXN-000041
9. RELATED_MECH: MECH-000022 (saponification BAC2), MECH-000023 (transesterification)
10. REFERENCES: standard texts; isotope studies (Roberts).

### MECH-000022 — Saponification mechanism (BAC2)
1. MECH_ID: MECH-000022
2. NAME: Alkaline ester hydrolysis mechanism
3. CLASSIFICATION: hydrolysis; carboxylic acid; BAC2
4. OVERVIEW: OH− attacks carbonyl → tetrahedral intermediate → alkoxide leaves → carboxylic acid → deprotonated to carboxylate (irreversible sink).
5. ELEMENTARY_STEPS:
   Step 1: OH− + RCOOR′ → tetrahedral intermediate.
   Step 2: R′O− leaves → carboxylic acid.
   Step 3: RCOOH + OH− → RCOO− + H2O (irreversible — carboxylate cannot be attacked by alkoxide).
6. KEY_FEATURES: acyl–O cleavage; second-order kinetics; irreversible because carboxylate is thermodynamic sink; BAC2 designation.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000042
9. RELATED_MECH: MECH-000021 (reverse acid version)
10. REFERENCES: standard texts; Ingold BAC nomenclature.

### MECH-000023 — Transesterification mechanism
1. MECH_ID: MECH-000023
2. NAME: Transesterification mechanism
3. CLASSIFICATION: acyl substitution; equilibrium
4. OVERVIEW: Same AAC2/BAC2 framework as hydrolysis but alkoxide instead of OH− — equilibrium unless product alcohol removed.
5. ELEMENTARY_STEPS:
   Acid-catalyzed: identical to Fischer esterification with ROH as nucleophile.
   Base-catalyzed: alkoxide attacks ester → tetrahedral → alkoxide exchange → new ester + original alcohol.
6. KEY_FEATURES: equilibrium (K ~1–4); drive with excess alcohol or product removal; base catalyst incompatible with free fatty acids (saponification side).
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000043
9. RELATED_MECH: MECH-000021/22
10. REFERENCES: standard texts; biodiesel literature.

### MECH-000024 — Acyl substitution mechanism (amide/ester formation general)
1. MECH_ID: MECH-000024
2. NAME: Nucleophilic acyl substitution (addition–elimination)
3. CLASSIFICATION: substitution; carbonyl; general
4. OVERVIEW: Nucleophile adds to C=O → tetrahedral intermediate → leaving group departs → product.
5. ELEMENTARY_STEPS:
   Step 1: Nu attacks C=O → tetrahedral intermediate (anionic or neutral).
   Step 2: proton transfers as needed.
   Step 3: LG departs → carbonyl reforms → product.
   Reagent order: acid chlorides > anhydrides > esters > amides (leaving group ability).
6. KEY_FEATURES: no SN2 at acyl carbon (sterically accessible); tetrahedral intermediate key; pH-dependent for amide/ester hydrolysis; enzyme versions (serine proteases, lipases) use same chemistry with covalent catalysis.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000045, RXN-000046, RXN-000080
9. RELATED_MECH: MECH-000021/22/23 (specific cases), MECH-000029 (enzyme acyl transfer)
10. REFERENCES: standard texts; enzymology parallels.

### MECH-000025 — Nitrile hydrolysis mechanism
1. MECH_ID: MECH-000025
2. NAME: Nitrile hydrolysis mechanism
3. CLASSIFICATION: hydrolysis; C≡N activation
4. OVERVIEW: Nucleophile adds to nitrile C≡N → imidic acid → tautomerizes to amide → second hydrolysis → carboxylic acid.
5. ELEMENTARY_STEPS:
   Step 1: OH−/H2O adds to nitrile carbon → imidate anion.
   Step 2: protonation → imidic acid → tautomerizes to amide.
   Step 3 (forcing conditions): amide hydrolyzes via acyl substitution → carboxylic acid + NH3.
   Enzymatic: nitrilase/nitrile hydratase mechanisms (metal-dependent or Cys-dependent).
6. KEY_FEATURES: amide is isolable intermediate (partial hydrolysis → amide, RXN-000080); acid vs base pathways differ in protonation states; nitrile C is electrophilic despite triple bond.
7. EVIDENCE_STATUS: established; enzyme mechanisms characterized.
8. RELATED_RXN: RXN-000046, RXN-000080
9. RELATED_MECH: MECH-000024 (amide hydrolysis second step)
10. REFERENCES: standard texts; nitrilase mechanism studies.

### MECH-000026 — Acid-catalyzed alkene hydration mechanism
1. MECH_ID: MECH-000026
2. NAME: Acid-catalyzed hydration of alkenes
3. CLASSIFICATION: addition; electrophilic; Markovnikov
4. OVERVIEW: Protonation → carbocation → water capture → deprotonation.
5. ELEMENTARY_STEPS:
   Step 1: H+ adds to C=C → carbocation (Markovnikov — more stable cation).
   Step 2: H2O attacks carbocation → protonated alcohol.
   Step 3: deprotonation → alcohol + H+.
6. KEY_FEATURES: Markovnikov orientation; carbocation rearrangements possible; equilibrium (reverse = E1 dehydration); mercurinium ion alternative for oxymercuration (avoids rearrangement).
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000047, RXN-000048
9. RELATED_MECH: MECH-000027 (electrophilic HX addition general), MECH-000003 (E1 reverse)
10. REFERENCES: standard texts; Markovnikov historical.

### MECH-000027 — Electrophilic addition of HX to alkenes
1. MECH_ID: MECH-000027
2. NAME: Electrophilic addition of hydrogen halides
3. CLASSIFICATION: addition; electrophilic; Markovnikov
4. OVERVIEW: H+ adds first → carbocation → X− captures; Markovnikov orientation.
5. ELEMENTARY_STEPS:
   Step 1: H–X protonates alkene (or H+ from trace acid) → carbocation.
   Step 2: X− attacks carbocation → alkyl halide.
   Peroxide variant: radical mechanism → anti-Markovnikov (only HBr — MECH-000007).
6. KEY_FEATURES: Markovnikov via carbocation stability; rearrangements possible; conjugated dienes → 1,2/1,4 mixtures; ionic vs radical pathway controlled by peroxide presence.
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000048, RXN-000049
9. RELATED_MECH: MECH-000026 (hydration parallel), MECH-000007 (radical variant)
10. REFERENCES: standard texts; Kharasch peroxide effect.

### MECH-000028 — Bromonium ion mechanism (Br2 addition)
1. MECH_ID: MECH-000028
2. NAME: Bromonium ion mechanism (halogen addition)
3. CLASSIFICATION: addition; electrophilic; anti stereospecific
4. OVERVIEW: Br2 forms bridged bromonium ion → nucleophile opens anti → vicinal dibromide.
5. ELEMENTARY_STEPS:
   Step 1: Br2 polarized by π electrons → bromonium ion bridged across C=C (three-membered ring).
   Step 2: Br− attacks bromonium from backside (anti) → trans-diaxial opening → vicinal dibromide.
   For halohydrins: H2O attacks instead of Br− → anti halohydrin.
6. KEY_FEATURES: anti addition stereospecific; no carbocation rearrangement (bromonium blocks); bridged ion vs open carbocation debated for unsymmetrical cases (partly proposed spectrum).
7. EVIDENCE_STATUS: established; bromonium intermediates directly observed in superacid/low-temp studies.
8. RELATED_RXN: RXN-000050, RXN-000051
9. RELATED_MECH: MECH-000027 (HX parallel — carbocation alternative)
10. REFERENCES: Roberts bromonium studies; standard texts.

### MECH-000029 — Hydroboration–oxidation mechanism
1. MECH_ID: MECH-000029
2. NAME: Hydroboration–oxidation mechanism
3. CLASSIFICATION: addition; organoborane; syn anti-Markovnikov
4. OVERVIEW: Concerted syn B–H addition via four-center TS → organoborane → H2O2/NaOH replaces B with OH retaining configuration.
5. ELEMENTARY_STEPS:
   Step 1 (hydroboration): BH3 adds across C=C in single concerted step — B to less substituted C (steric), H to more substituted; syn addition.
   Step 2 (oxidation): H2O2/NaOH → hydroperoxyborate → rearrangement with retention → borate ester → hydrolyzes to alcohol.
6. KEY_FEATURES: anti-Markovnikov; syn stereospecific; concerted (no carbocation → no rearrangement); boron electronegativity drives regioselectivity.
7. EVIDENCE_STATUS: established (Brown Nobel 1979).
8. RELATED_RXN: RXN-000052
9. RELATED_MECH: MECH-000027 (contrast — Markovnikov), MECH-000056 (Suzuki–Miyaura coupling consumes organoboranes)
10. REFERENCES: Brown Nobel lecture; organoborane reviews.

### MECH-000030 — Ozonolysis mechanism
1. MECH_ID: MECH-000030
2. NAME: Ozonolysis mechanism
3. CLASSIFICATION: oxidative cleavage; pericyclic cycloaddition
4. OVERVIEW: 1,3-dipolar cycloaddition → primary ozonide → rearranges to carbonyl oxide + carbonyl → secondary ozonide → reductive/oxidative workup.
5. ELEMENTARY_STEPS:
   Step 1: O3 + C=C → primary ozonide (molozonide, 1,2,3-trioxolane) — 1,3-dipolar cycloaddition.
   Step 2: primary ozonide → carbonyl oxide (Criegee intermediate, 1,3-dipole) + carbonyl compound.
   Step 3: carbonyl oxide + second carbonyl → secondary ozonide (1,2,4-trioxolane).
   Step 4 (workup): reductive (Zn/Me2S) → aldehydes; oxidative (H2O2) → carboxylic acids.
6. KEY_FEATURES: Criegee intermediate key; stereochemistry of alkene retained in carbonyl geometry; terminal =CH2 → formaldehyde; ozonides explosive if isolated.
7. EVIDENCE_STATUS: established (Criegee mechanism 1953).
8. RELATED_RXN: RXN-000056
9. RELATED_MECH: 1,3-dipolar cycloaddition family
10. REFERENCES: Criegee 1953 Angew. Chem.; standard texts.

<!-- APPEND -->
