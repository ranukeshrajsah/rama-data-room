---
title: "Mechanism Archive — Inorganic, Surface, Catalytic & Biochemical Mechanisms (Part B)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/05_MECHANISM_ARCHIVE/mechanisms_inorganic_biochem.md
document_type: document
last_reviewed: 2026-11-24
---
# Mechanism Archive — Inorganic, Surface, Catalytic & Biochemical Mechanisms (Part B)
- Archive ID: MECH-INORG-BIO
- Authoring agent: W
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: MECH-000031 – MECH-000060 (continues MECH numbering)
- Companion file: `mechanisms_organic.md` (MECH-000001–030)
- Links to reaction records: `04_REACTION_ARCHIVE/` (RXN- ids).

## MECHANISM RECORD FORMAT
ID · NAME · CLASSIFICATION · OVERVIEW · ELEMENTARY_STEPS
(intermediates + transition states) · KEY_FEATURES · EVIDENCE_STATUS
(established / strongly supported / computational / proposed / speculative) ·
RELATED_RXN · RELATED_MECH · REFERENCES

<!-- APPEND -->

### MECH-000031 — SN2@Si (nucleophilic substitution at silicon)
1. MECH_ID: MECH-000031
2. NAME: Nucleophilic substitution at silicon (SN2@Si)
3. CLASSIFICATION: substitution; main-group; hypervalent intermediate
4. OVERVIEW: Unlike carbon SN2, silicon tolerates pentacoordinate intermediates — mechanism can be concerted or stepwise via hypervalent Si species.
5. ELEMENTARY_STEPS:
   Path A (concerted): Nu− backside attack → trigonal-bipyramidal TS → inversion, single step.
   Path B (stepwise): Nu− adds → pentacoordinate silicate anion intermediate → LG departs.
   Solvent/base catalysis common (OH−, F− accelerate via H-bonding/polarization).
6. KEY_FEATURES: inversion of configuration typical; pentacoordinate intermediates isolable in some cases; siloxane (Si–O–Si) bond hydrolysis extremely facile; silicate polymerization chemistry.
7. EVIDENCE_STATUS: established for model systems; detailed TS structure computationally supported (partly proposed for complex silicates).
8. RELATED_RXN: RXN-000033/034 (AgCl complexation parallel); silicate chemistry in D015/D066
9. RELATED_MECH: MECH-000001 (SN2 carbon analog)
10. REFERENCES: Corriu silicate chemistry; main-group mechanism reviews.

### MECH-000032 — Ligand substitution in octahedral complexes (dissociative)
1. MECH_ID: MECH-000032
2. NAME: Octahedral ligand substitution mechanism
3. CLASSIFICATION: coordination chemistry; substitution
4. OVERVIEW: Two limiting mechanisms — dissociative (D: M–L bond breaks first → 5-coordinate intermediate → Nu captures) vs associative (A: Nu adds → 7-coordinate intermediate → LG leaves); reality often interchange (I).
5. ELEMENTARY_STEPS:
   D path: [ML6] → [ML5] + L (rate-determining) → [ML5Nu] product.
   A path: [ML6] + Nu → [ML6Nu] (7-coordinate) → [ML5Nu] + L.
   I path: concerted interchange without true intermediate.
   Evidence: rate laws distinguish — D: rate = k[complex] (zero order in Nu); A: rate = k[complex][Nu].
6. KEY_FEATURES: d-electron count and ligand field effects; trans effect influences which ligand leaves in square planar (see MECH-000033); solvent participation common (solvolysis).
7. EVIDENCE_STATUS: established framework; specific mechanism assignment case-by-case (some debated — proposed).
8. RELATED_RXN: complex formation RXN-000033/034
9. RELATED_MECH: MECH-000033 (square planar/trans effect)
10. REFERENCES: Basolo & Pearson "Mechanisms of Inorganic Reactions".

### MECH-000033 — Trans effect mechanism (square planar Pt)
1. MECH_ID: MECH-000033
2. NAME: Trans effect in square planar substitution
3. CLASSIFICATION: coordination chemistry; stereochemistry; ligand effects
4. OVERVIEW: Certain ligands labilize the ligand trans to themselves → directs substitution pattern.
5. ELEMENTARY_STEPS:
   Step 1: nucleophile attacks Pt(II) square planar complex → trigonal-bipyramidal 5-coordinate transition state/intermediate (associative character).
   Step 2: leaving group departs from position determined by trans effect.
   Trans effect series: CN− ~ CO ~ C2H4 > PR3 ~ H− > CH3− ~ I− ~ Br− ~ Cl− > py ~ NH3 ~ H2O ~ OH−.
   Two contributions: ground-state weakening (σ-donor trans influence) vs TS stabilization (π-acceptor trans effect — dominant for strong π-acceptors like CO/C2H4).
6. KEY_FEATURES: explains cis/trans isomer distributions in Pt(II) chemistry; crucial for anticancer drug design (cisplatin synthesis — trans effect directs chloride placement).
7. EVIDENCE_STATUS: established phenomenon; mechanistic decomposition (σ vs π contributions) strongly supported, details partly debated.
8. RELATED_RXN: square-planar Pt synthesis; cisplatin preparation
9. RELATED_MECH: MECH-000032 (parent substitution framework)
10. REFERENCES: Basolo & Pearson; cisplatin synthesis literature (Dhara 1979).

### MECH-000034 — Haber–Bosch catalytic mechanism (Fe surface)
1. MECH_ID: MECH-000034
2. NAME: Ammonia synthesis mechanism on iron
3. CLASSIFICATION: heterogeneous catalysis; industrial; surface science
4. OVERVIEW: N2 adsorbs and dissociates on Fe(111) terraces (rate-determining); H2 dissociates readily; sequential hydrogenation N→NH→NH2→NH3; NH3 desorbs.
5. ELEMENTARY_STEPS:
   Step 1 (RDS): N2(g) → N2* (adsorbed molecular) → 2 N* (dissociation — activated on Fe step edges/defects).
   Step 2: H2 dissociative adsorption → 2H*.
   Step 3: N* + H* → NH* → NH2* → NH3* sequential hydrogenation.
   Step 4: NH3 desorption (product inhibition — NH3 blocks sites).
6. KEY_FEATURES: N≡N triple bond activation is bottleneck; Fe(111) most active facet; K2O promoter donates electron density weakening N≡N; NH3 desorption limits high-pressure rate; microkinetic models exist.
7. EVIDENCE_STATUS: strongly supported — surface science (STM, TPD, DFT) + microkinetics; elementary details partly proposed.
8. RELATED_RXN: RXN-000003
9. RELATED_MECH: MECH-000035 (Ostwald analog), nitrogenase MECH-000050 (biological contrast)
10. REFERENCES: Ertl surface science; Honkala microkinetic model (Science 2005).

### MECH-000035 — Contact process mechanism (V2O5 Mars–van Krevelen)
1. MECH_ID: MECH-000035
2. NAME: SO2 oxidation on V2O5 catalyst
3. CLASSIFICATION: heterogeneous catalysis; industrial; Mars–van Krevelen
4. OVERVIEW: Redox mechanism — SO2 oxidized by lattice oxygen (V5+→V4+), then catalyst reoxidized by gas-phase O2.
5. ELEMENTARY_STEPS:
   Reduction half: SO2 + O(lattice) → SO3 + vacancy (V5+ reduced to V4+).
   Reoxidation half: O2(g) + 2 vacancies → 2 O(lattice) (V4+ → V5+).
   Alkali promoter (K+) increases surface acidity/lattice oxygen mobility.
6. KEY_FEATURES: Mars–van Krevelen mechanism confirmed (isotope labeling O2 vs lattice O); SO3 desorption can limit at low T; catalyst deactivates by sulfation/fouling.
7. EVIDENCE_STATUS: established (isotope exchange experiments classical proof).
8. RELATED_RXN: RXN-000007
9. RELATED_MECH: MECH-000034 (surface catalysis framework), MECH-000036 (Ostwald)
10. REFERENCES: Mars & van Krevelen 1952; Ullmann's Contact process.

### MECH-000036 — Ostwald process mechanism (Pt/Rh gauze)
1. MECH_ID: MECH-000036
2. NAME: NH3 oxidation on Pt–Rh gauze
3. CLASSIFICATION: heterogeneous catalysis; industrial; Eley–Rideal
4. OVERVIEW: NH3 adsorbs and dehydrogenates stepwise on Pt; O2 dissociates; NO forms via NHx + O surface reactions; desorption at high T.
5. ELEMENTARY_STEPS:
   Step 1: NH3 adsorbs → sequential H abstraction → NH2*, NH*, N* surface species.
   Step 2: O2 dissociative adsorption → 2 O*.
   Step 3: NHx* + O* → NO* + H2O (NO formation; N–O coupling steps).
   Step 4: NO desorbs; H2O desorbs.
   Side path: NH3 + O2 → N2 + H2O (unwanted decomposition on sites).
6. KEY_FEATURES: extremely short contact time (~10−4 s) required for NO selectivity; Rh promoter reduces Pt loss/ improves activity; high T needed for NO desorption vs further oxidation to N2O/NO2.
7. EVIDENCE_STATUS: strongly supported — microkinetic models + surface spectroscopy; elementary sequence partly proposed.
8. RELATED_RXN: RXN-000004
9. RELATED_MECH: MECH-000034/35
10. REFERENCES: Ostwald process reviews; surface science studies.

### MECH-000037 — Chlor-alkali membrane cell mechanism
1. MECH_ID: MECH-000037
2. NAME: Ion-exchange membrane electrolysis of brine
3. CLASSIFICATION: electrochemistry; industrial; membrane transport
4. OVERVIEW: Anode: 2Cl− → Cl2 + 2e− (DSA catalysis); cathode: 2H2O + 2e− → H2 + 2OH−; membrane transports Na+ + water to catholyte.
5. ELEMENTARY_STEPS:
   Anode: Cl− adsorption on RuO2/IrO2 → Cl· → Cl2 evolution (chlorine evolution reaction, CER).
   Cathode: water reduction HER on Ni → H2 + OH−.
   Membrane: Nafion sulfonic acid groups → Na+ migrates, OH− blocked → product separation.
6. KEY_FEATURES: membrane prevents Cl2/OH− mixing (safety + purity); current efficiency >96%; voltage dominated by overpotentials + membrane resistance; anolyte depleted → O2 byproduct.
7. EVIDENCE_STATUS: established industrial chemistry; electrode mechanisms supported by electrochemistry.
8. RELATED_RXN: RXN-000009
9. RELATED_MECH: MECH-000038 (HER/OER general), MECH-000043 (fuel cell electrodes)
10. REFERENCES: Ullmann's chlor-alkali; membrane materials reviews.

### MECH-000038 — Hydrogen evolution reaction (HER) mechanisms
1. MECH_ID: MECH-000038
2. NAME: HER mechanism (Volmer–Heyrovsky–Tafel)
3. CLASSIFICATION: electrochemistry; surface; energy
4. OVERVIEW: Three elementary steps — Volmer (discharge: H+ + e− → H*), Heyrovsky (electrochemical desorption: H* + H+ + e− → H2), Tafel (chemical desorption: 2H* → H2).
5. ELEMENTARY_STEPS:
   Volmer: H+ + e− + * → H* (rate depends on H adsorption energy).
   Heyrovsky: H* + H+ + e− → H2 + * (electrochemical).
   Tafel: 2 H* → H2 + 2* (chemical recombination).
   Mechanism dominance depends on metal: Pt → Tafel-Volmer fast; Ni/Fe → Volmer-Heyrovsky; overpotential correlates with H binding energy (Sabatier).
6. KEY_FEATURES: volcano relationship vs H adsorption free energy; Pt optimal near ΔGH ≈ 0; alkaline HER slower (water dissociation adds step — Volmer becomes H2O + e− → H* + OH−).
7. EVIDENCE_STATUS: established framework; elementary step energetics from DFT + experiment (details partly proposed for specific catalysts).
8. RELATED_RXN: RXN-000002 (electrolysis), RXN-000094 (fuel cell anode reverse)
9. RELATED_MECH: MECH-000039 (OER contrast)
10. REFERENCES: Nørskov HER theory; Trasatti HER reviews.

### MECH-000039 — Oxygen evolution reaction (OER) mechanisms
1. MECH_ID: MECH-000039
2. NAME: OER mechanism (adsorbate evolution vs lattice oxygen)
3. CLASSIFICATION: electrochemistry; surface; energy
4. OVERVIEW: Four-electron oxidation of water/hydroxide to O2 — two proposed pathways: adsorbate evolution mechanism (AEM) and lattice oxygen mechanism (LOM).
5. ELEMENTARY_STEPS (AEM):
   Step 1: H2O + * → OH* + H+ + e−
   Step 2: OH* → O* + H+ + e−
   Step 3: H2O + O* → OOH* + H+ + e−
   Step 4: OOH* → O2 + H+ + e− + *
   LOM variant: lattice O participates → O2 evolved with lattice vacancy → reoxidation by water.
6. KEY_FEATURES: sluggish kinetics (Tafel ~60–120 mV/dec); IrO2/RuO2 best catalysts; LOM evidence on perovskites (operando spectroscopy); mechanism assignment case-dependent (partly proposed).
7. EVIDENCE_STATUS: AEM established for oxide catalysts; LOM confirmed for specific perovskites; general mechanism debated.
8. RELATED_RXN: RXN-000002 (electrolysis), RXN-000094 (fuel cell cathode ORR reverse)
9. RELATED_MECH: MECH-000038 (HER pair)
10. REFERENCES: Nørskov OER studies; Grimaud LOM reviews.

### MECH-000040 — Fenton reaction mechanism
1. MECH_ID: MECH-000040
2. NAME: Fenton chemistry mechanism
3. CLASSIFICATION: redox; radical; environmental
4. OVERVIEW: Fe2+ reduces H2O2 → •OH + OH− + Fe3+; •OH oxidizes organics; Fe3+ can be re-reduced completing pseudo-catalytic cycle.
5. ELEMENTARY_STEPS:
   Step 1 (key): Fe2+ + H2O2 → Fe3+ + OH− + •OH (inner-sphere electron transfer; rate k ~40–80 M−1s−1 class, unverified).
   Step 2: •OH + RH → R· + H2O (diffusion-controlled ~10^9–10^10 M−1s−1).
   Step 3: R· + O2 → ROO· → chain oxidation products.
   Recycling: Fe3+ + H2O2 → Fe2+ + HO2· + H+ (slower, regenerates Fe2+).
   Scavenging: •OH + HCO3−/CO3^2− → carbonate radicals (reduces efficiency).
6. KEY_FEATURES: •OH nonselective; pH optimum ~2.8–4 (Fe precipitation above ~4); iron sludge downstream; complex radical network — full mechanism only partially established (proposed details).
7. EVIDENCE_STATUS: core step established; full radical network modeled but details proposed.
8. RELATED_RXN: RXN-000036
9. RELATED_MECH: MECH-000041 (Haber–Weiss extension), MECH-000038/39 (redox catalysis context)
10. REFERENCES: Fenton 1894; Pignatello/Bolton reviews; USEPA AOP guidance.

### MECH-000041 — Haber–Weiss / Fenton-like chain mechanism
1. MECH_ID: MECH-000041
2. NAME: Haber–Weiss mechanism (superoxide-driven •OH formation)
3. CLASSIFICATION: redox; radical; biological
4. OVERVIEW: O2•− reduces Fe3+ → Fe2+ + O2; Fe2+ + H2O2 → Fenton chemistry — biological superoxide/H2O2 produces •OH in vivo.
5. ELEMENTARY_STEPS:
   Step 1: O2•− + Fe3+ → Fe2+ + O2
   Step 2: Fe2+ + H2O2 → Fe3+ + •OH + OH− (Fenton)
   Step 3: •OH damages biomolecules (DNA, proteins, lipids).
   Biological defense: superoxide dismutase (SOD) removes O2•−; catalase removes H2O2; iron sequestration (ferritin/transferrin) limits free Fe.
6. KEY_FEATURES: links ROS biochemistry to Fenton chemistry; oxidative stress mechanism in disease; iron-chelation therapeutic strategy.
7. EVIDENCE_STATUS: established in principle; in vivo contribution debated (partly proposed — iron availability limits).
8. RELATED_RXN: RXN-000036, RXN-000027
9. RELATED_MECH: MECH-000040
10. REFERENCES: Haber & Weiss 1934; oxidative stress reviews.

### MECH-000042 — Lead-acid electrode mechanism (double sulfate)
1. MECH_ID: MECH-000042
2. NAME: Lead-acid cell electrode mechanism
3. CLASSIFICATION: electrochemistry; energy storage; dissolution/deposition
4. OVERVIEW: Both electrodes convert between Pb/PbO2 (charged) and PbSO4 (discharged) — "double sulfate" mechanism; PbSO4 nucleation/growth on both plates.
5. ELEMENTARY_STEPS (discharge):
   Negative: Pb + SO4^2− → PbSO4 + 2e− (Pb oxidation, sulfate incorporation).
   Positive: PbO2 + SO4^2− + 4H+ + 2e− → PbSO4 + 2H2O.
   Charge: PbSO4 + 2e− → Pb + SO4^2− (reduction); PbSO4 + 2H2O → PbO2 + SO4^2− + 4H+ + 2e− (oxidation).
6. KEY_FEATURES: both electrodes sulfated symmetrically; acid concentration tracks SOC (hydrometer); PbSO4 passivation limits rate; oxygen recombination cycle on overcharge.
7. EVIDENCE_STATUS: established; electrode morphology studies detailed.
8. RELATED_RXN: RXN-000030, RXN-000031
9. RELATED_MECH: MECH-000038 (HER gassing on overcharge)
10. REFERENCES: battery textbooks; Pletcher & Walsh "Industrial Electrochemistry".

### MECH-000043 — ORR/HOR fuel-cell electrode mechanisms
1. MECH_ID: MECH-000043
2. NAME: Oxygen reduction reaction mechanism (4e− pathway)
3. CLASSIFICATION: electrochemistry; surface; energy
4. OVERVIEW: O2 + 4H+ + 4e− → 2H2O on Pt — sequential proton/electron transfers via OOH*, O*, OH* intermediates; competing 2e− → H2O2 pathway.
5. ELEMENTARY_STEPS:
   Step 1: O2 adsorption → OOH* (protonation).
   Step 2: OOH* + H+ + e− → O* + H2O.
   Step 3: O* + H+ + e− → OH*.
   Step 4: OH* + H+ + e− → H2O + *.
   Alternative: OOH* desorbs as H2O2 (2e− pathway — Pt minimizes this).
   HOR (reverse): H2 → 2H+ + 2e− fast on Pt (Tafel-Volmer).
6. KEY_FEATURES: ORR sluggish — rate-determining OH*/OOH* formation; Pt(111) facets most active; alloying (Pt3Ni, PtCo) enhances specific activity; non-Pt catalysts (Fe-N-C) emerging.
7. EVIDENCE_STATUS: strongly supported — DFT + spectroscopy; elementary energetics partly proposed for alloys.
8. RELATED_RXN: RXN-000094, RXN-000002
9. RELATED_MECH: MECH-000039 (OER reverse direction), MECH-000038 (HER pair)
10. REFERENCES: Nørskov fuel-cell electrocatalysis; Stamenkovic ORR reviews.

### MECH-000044 — Carbonic anhydrase mechanism
1. MECH_ID: MECH-000044
2. NAME: Carbonic anhydrase catalytic mechanism
3. CLASSIFICATION: enzyme; metalloenzyme; acid–base
4. OVERVIEW: Zn2+-bound hydroxide attacks CO2 → zinc-bound bicarbonate → proton transfer via His residue shuttle → products released.
5. ELEMENTARY_STEPS:
   Step 1: Zn2+–OH− (activated water) nucleophilically attacks CO2 carbon → Zn-bound HCO3−.
   Step 2: proton transfer from buffer residue (His64 in CA II) to bicarbonate O → HCO3− release.
   Step 3: water rebinds Zn, regenerates Zn–OH (rate-limiting proton transfer for CA II — established).
   Alternative mechanism proposed for some CAs (direct proton transfer vs buffer-mediated — partly debated).
6. KEY_FEATURES: among fastest enzymes (kcat ~10^6 s−1 class); Zn2+ Lewis acid lowers pKa of bound water ~7 units; sulfonamide inhibitors (acetazolamide) bind Zn.
7. EVIDENCE_STATUS: established; proton-shuttle details refined by crystallography/mutagenesis (some variants proposed).
8. RELATED_RXN: RXN-000089
9. RELATED_MECH: MECH-000045 (metalloenzyme parallels), MECH-000050 (nitrogenase FeMo-cofactor)
10. REFERENCES: Liljas CA structure; supuran CA inhibitor reviews.

### MECH-000045 — Serine protease mechanism (chymotrypsin paradigm)
1. MECH_ID: MECH-000045
2. NAME: Serine protease catalytic mechanism
3. CLASSIFICATION: enzyme; covalent catalysis; proteolysis
4. OVERVIEW: Catalytic triad (Ser–His–Asp) activates Ser → Ser attacks peptide C=O → tetrahedral intermediate (oxyanion hole stabilizes) → acyl-enzyme intermediate → water deacylates → product.
5. ELEMENTARY_STEPS:
   Step 1 (acylation): His Asp-charge-relay activates Ser-OH → Ser-O− attacks peptide carbonyl → tetrahedral intermediate stabilized by oxyanion hole (Gly193/Ser195 backbone NHs).
   Step 2: collapse → amine product leaves → acyl-enzyme (ester) intermediate.
   Step 3 (deacylation): water (activated by same triad) attacks acyl-enzyme → tetrahedral → carboxylic acid product + free enzyme.
6. KEY_FEATURES: two-step covalent catalysis; oxyanion hole electrostatic stabilization; substrate specificity via S1 pocket (trypsin Asp189 for Lys/Arg; chymotrypsin hydrophobic pocket for aromatics); zymogen regulation.
7. EVIDENCE_STATUS: established — among most thoroughly studied enzyme mechanisms (X-ray + kinetics + site-directed mutagenesis).
8. RELATED_RXN: RXN-000092
9. RELATED_MECH: MECH-000024 (chemical acyl substitution parallel), MECH-000046 (cysteine protease variant)
10. REFERENCES: Blow chymotrypsin mechanism; Fersht enzyme catalysis; standard enzymology.

### MECH-000046 — Cysteine protease mechanism (papain paradigm)
1. MECH_ID: MECH-000046
2. NAME: Cysteine protease catalytic mechanism
3. CLASSIFICATION: enzyme; covalent catalysis; thiol chemistry
4. OVERVIEW: Cys–His–Asn/Asp catalytic triad; thiolate anion attacks substrate → thioester intermediate → water deacylates.
5. ELEMENTARY_STEPS:
   Step 1: His deprotonates Cys-SH → thiolate (stabilized by Asn/Asp).
   Step 2: thiolate attacks peptide C=O → tetrahedral intermediate → collapse → thioester acyl-enzyme + amine product.
   Step 3: water hydrolyzes thioester → acid product + regenerated enzyme.
6. KEY_FEATURES: sulfur more nucleophilic than oxygen → faster acylation; pH optimum ~6–7; inhibited by E-64 (epoxide natural product), iodoacetamide; papain, cathepsins, caspases (caspases use Cys but different fold — related not identical).
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000092 (proteolysis general)
9. RELATED_MECH: MECH-000045 (serine parallel — S vs O nucleophile)
10. REFERENCES: standard enzymology; caspase mechanism reviews.

### MECH-000047 — Glycosidase mechanism (retaining α-amylase)
1. MECH_ID: MECH-000047
2. NAME: Retaining glycosidase mechanism
3. CLASSIFICATION: enzyme; glycoside hydrolysis; covalent catalysis
4. OVERVIEW: Two-step Koshland mechanism — Asp nucleophile forms covalent glycosyl-enzyme intermediate (retention of anomeric configuration); water attacks → product.
5. ELEMENTARY_STEPS:
   Step 1 (glycosylation): acid/base residues activate glycosidic O leaving group; catalytic Asp attacks anomeric C → oxocarbenium-like TS → covalent glycosyl-enzyme intermediate.
   Step 2 (deglycosylation): water (activated by Glu/Asp) attacks anomeric C of glycosyl-enzyme → product released with retention.
   Net: retention of anomeric stereochemistry (two inversions).
6. KEY_FEATURES: covalent intermediate proven (trapped glycosyl-enzymes, MS evidence); substrate distortion (half-chair) in TS; acid/base dyad mechanism; inverting glycosidases use single-step direct displacement (anti).
7. EVIDENCE_STATUS: established — among best-characterized enzyme mechanisms.
8. RELATED_RXN: RXN-000091
9. RELATED_MECH: MECH-000045 (covalent catalysis parallel), MECH-000024 (chemical glycoside hydrolysis)
10. REFERENCES: Koshland retaining/inverting classification; Davies glycosidase structural biology.

### MECH-000048 — GAPDH mechanism (thioester hydride transfer)
1. MECH_ID: MECH-000048
2. NAME: Glyceraldehyde-3-phosphate dehydrogenase mechanism
3. CLASSIFICATION: enzyme; dehydrogenase; covalent catalysis
4. OVERVIEW: Cys residue forms thiohemiacetal with aldehyde → hydride transfer to NAD+ → thioester → Pi attack → acyl phosphate product.
5. ELEMENTARY_STEPS:
   Step 1: G3P aldehyde + Cys-SH → thiohemiacetal (covalent).
   Step 2: hydride transfer from substrate to NAD+ → thioester intermediate + NADH.
   Step 3: inorganic phosphate attacks thioester → 1,3-bisphosphoglycerate + free enzyme.
6. KEY_FEATURES: ping-pong bi-bi kinetics (NAD+ then Pi); thioester intermediate key (high-energy acyl group); His residue acid/base catalysis; also moonlights in DNA repair (nuclear isozyme).
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000084
9. RELATED_MECH: MECH-000049 (general dehydrogenase), MECH-000045 (covalent catalysis)
10. REFERENCES: standard enzymology; NAD+ chemistry reviews.

### MECH-000049 — Dehydrogenase mechanism (NAD+-linked hydride transfer)
1. MECH_ID: MECH-000049
2. NAME: NAD+-dependent dehydrogenase mechanism
3. CLASSIFICATION: enzyme; redox; hydride transfer
4. OVERVIEW: Substrate oxidized while NAD+ reduced — hydride transferred stereospecifically to A-side (pro-R) of nicotinamide ring.
5. ELEMENTARY_STEPS:
   Step 1: substrate binds; active-site residues orient for hydride transfer.
   Step 2: hydride (H−) transfers from substrate C–H to NAD+ C4 position → NADH + oxidized substrate.
   Reverse direction: NADH donates hydride to carbonyl → alcohol (LDH, ADH).
6. KEY_FEATURES: stereospecific A-side transfer universal for dehydrogenases; ping-pong or sequential kinetics; metal ions sometimes involved (Zn in ADH); equilibrium near-unity for many (mass action direction).
7. EVIDENCE_STATUS: established.
8. RELATED_RXN: RXN-000085, RXN-000086
9. RELATED_MECH: MECH-000048 (GAPDH specific), MECH-000050 (nitrogenase electron delivery parallel)
10. REFERENCES: standard enzymology; NAD+ stereochemistry classics.

### MECH-000050 — Nitrogenase mechanism (FeMo-cofactor)
1. MECH_ID: MECH-000050
2. NAME: Nitrogenase catalytic mechanism
3. CLASSIFICATION: enzyme; nitrogen fixation; metalloenzyme; multi-electron
4. OVERVIEW: Fe protein (NifH) delivers electrons one at a time to FeMo-cofactor (NifDK) via ATP hydrolysis; N2 binds at FeMo-cofactor → sequential hydrogenation (E1–E8 states) → 2NH3 + H2.
5. ELEMENTARY_STEPS:
   Step 1 (electron delivery): NifH binds FeMo-cofactor → 2 ATP hydrolyzed → electron transfer → conformational change → dissociation (rate-limiting-ish).
   Step 2 (substrate activation): N2 binds FeMo-cofactor (replacing H2/bridging hydrides); reductive elimination of H2 proposed for N2 binding (partly proposed).
   Step 3 (hydrogenation): sequential electron/proton transfers → diazene → hydrazine-level intermediates → 2 NH3.
   Step 4: obligatory H2 release (~1 H2 per N2 — electron loss).
   Thorneley–Lowe kinetic scheme: E0→E8 states; N2 binds at E4 level (proposed assignment).
6. KEY_FEATURES: 8 electrons required (6 to N2, 2 lost as H2); 16 ATP/N2; extreme O2 sensitivity (FeS clusters); FeMo-cofactor is [7Fe–9S–C–Mo] cluster with carbide (established structure).
7. EVIDENCE_STATUS: overall cycle established; detailed intermediates at FeMo-cofactor largely proposed (spectroscopic evidence partial — unverified specifics).
8. RELATED_RXN: RXN-000090
9. RELATED_MECH: MECH-000034 (Haber industrial contrast), MECH-000044 (metalloenzyme)
10. REFERENCES: Hoffman/Seefeldt reviews; Thorneley–Lowe 1984; FeMo-cofactor crystal structures (Rees, Corbett).

### MECH-000051 — RuBisCO mechanism (carboxylation/oxygenation)
1. MECH_ID: MECH-000051
2. NAME: RuBisCO catalytic mechanism
3. CLASSIFICATION: enzyme; carbon fixation; lyase
4. OVERVIEW: RuBisCO activates RuBP by Mg2+-dependent enediol formation → CO2 adds → 3-phosphoglycerate (carboxylation) OR O2 adds → 2-phosphoglycolate + 3-PGA (oxygenation/photorespiration).
5. ELEMENTARY_STEPS (carboxylation):
   Step 1: RuBP binds; Lys201 carbamylated (Mg2+ coordinated) activates.
   Step 2: enediol intermediate forms (C2 of RuBP).
   Step 3: CO2 adds to enediol C2 → 3-keto-6-phosphogluconate? (linear 6-C intermediate).
   Step 4: hydration + cleavage → 2 × 3-phosphoglycerate.
   Oxygenation: O2 adds at same site → 2-phosphoglycolate + 3-PGA (photorespiratory pathway).
6. KEY_FEATURES: slowest known enzyme (~3–10 turnover/s); oxygenase side activity ~25–30% of events; carbamylation essential (RuBP activates but doesn't carbamylate); competitive inhibition by O2 vs CO2 (specificity factor ~80–100 for C3 plants).
7. EVIDENCE_STATUS: established; intermediate structures from crystallography (partly proposed for transition states).
8. RELATED_RXN: RXN-000081
9. RELATED_MECH: MECH-000052 (photorespiration salvage), MECH-000045 (covalent enzyme parallels)
10. REFERENCES: Andrews & Lorimer RuBisCO reviews; Calvin cycle literature.

### MECH-000052 — Photorespiration pathway (RuBisCO oxygenase salvage)
1. MECH_ID: MECH-000052
2. NAME: Photorespiration (C2 oxidative photosynthetic carbon cycle)
3. CLASSIFICATION: pathway; carbon metabolism; salvage
4. OVERVIEW: When RuBisCO oxygenates RuBP → 2-phosphoglycolate → dephosphorylated → glycolate → glyoxylate → glycine → serine → CO2 lost + NH3 → peroxisome/mitochondricle shuttle.
5. ELEMENTARY_STEPS (summary pathway):
   Step 1: RuBisCO oxygenation → 2-PG + 3-PGA.
   Step 2: phosphatase → glycolate.
   Step 3: glycolate oxidase (peroxisome) → glyoxylate + H2O2.
   Step 4: transamination → glycine.
   Step 5: glycine decarboxylase complex (mitochondria) → CO2 + NH3 + serine.
   Step 6: serine → hydroxypyruvate → glycerate → 3-PGA re-enters Calvin cycle.
   Net: ~75% of 2-PG carbon returns, ~25% lost as CO2 + NH3 reassimilation cost.
6. KEY_FEATURES: energy drain under hot/dry conditions; C4/CAM plants minimize via CO2 concentration; photorespiration protective role debated (ROS scavenging — proposed).
7. EVIDENCE_STATUS: established pathway; physiological significance nuances proposed.
8. RELATED_RXN: RXN-000081 (photosynthesis context)
9. RELATED_MECH: MECH-000051 (RuBisCO source), MECH-000053 (glycine decarboxylase)
10. REFERENCES: Ogren/Craft-Deal photosynthesis reviews; C4 evolution literature.

### MECH-000053 — PSII oxygen-evolving complex mechanism
1. MECH_ID: MECH-000053
2. NAME: Water oxidation at Photosystem II (OEC S-states)
3. CLASSIFICATION: enzyme; photochemistry; metalloenzyme cluster
4. OVERVIEW: Mn4CaO5 cluster cycles through S0→S4 states absorbing 4 photons/4 e− → oxidizes 2 H2O → O2 + 4H+ + 4e− to photosynthetic chain.
5. ELEMENTARY_STEPS:
   Step 1: photon hits P680 → P680* → electron transferred through pheophytin → QA → QB (plastoquinone) → electron leaves OEC.
   Step 2: OEC Mn4CaO5 donates electron to P680+ → Mn oxidation state advances S0→S1→S2→S3→S4.
   Step 3: S4 → O–O bond formation → O2 release + 4H+ → returns to S0.
   Proposed chemistry: water binds as terminal waters/hydroxides; O–O coupling between two Mn-bound oxos (Kok cycle; detailed intermediates partly proposed).
6. KEY_FEATURES: only known biological water oxidation; S-state transitions tracked by EPR/FTIR; O2 evolution quantum yield ~0.8–0.9 per flash (unverified); OEC most-studied bioinorganic cluster.
7. EVIDENCE_STATUS: S-state cycle established; detailed bond-forming chemistry at S3→S4 largely proposed (spectroscopic intermediates partially characterized).
8. RELATED_RXN: RXN-000081 (photosynthesis)
9. RELATED_MECH: MECH-000054 (photosynthetic electron transport), MECH-000039 (OER artificial analog)
10. REFERENCES: Kok S-state model; Dau/Barber PSII reviews; XFEL structure studies.

### MECH-000054 — Photosynthetic electron transport (Z-scheme overview)
1. MECH_ID: MECH-000054
2. NAME: Z-scheme electron transport overview
3. CLASSIFICATION: pathway; photochemistry; energy transduction
4. OVERVIEW: Linear flow PSII → plastoquinone → cyt b6f → plastocyanin → PSI → ferredoxin → NADP+; proton pumping at cyt b6f and water oxidation at PSII build gradient for ATP synthase.
5. ELEMENTARY_STEPS (summary):
   PSII: P680* donates e− → pheo → QA → QB → PQ pool; water oxidized at OEC.
   Cyt b6f: PQH2 oxidation → electron to plastocyanin; Q-cycle pumps additional H+ (proposed detailed mechanism — established overall).
   PSI: P700* donates e− → A0 → A1 → ferredoxin → NADP+ reductase → NADPH.
   Proton gradient → ATP synthase (MECH for ATP synthase in RXN-000088 context).
6. KEY_FEATURES: two photoacts per electron (PSII+PSI); ~1.5 ATP + 1 NADPH per 2 H2O classically (now ~1.28 ATP revised, unverified); cyclic electron flow around PSI alternative.
7. EVIDENCE_STATUS: pathway established; Q-cycle details strongly supported; cyclic flow conditions proposed.
8. RELATED_RXN: RXN-000081, RXN-000088 (ATP synthase)
9. RELATED_MECH: MECH-000053 (OEC), MECH-000039 (OER contrast)
10. REFERENCES: photosynthesis textbooks; Joliot/Bennett Z-scheme history.

### MECH-000055 — Oxidative addition / reductive elimination (organometallic elementary steps)
1. MECH_ID: MECH-000055
2. NAME: Oxidative addition and reductive elimination (general Pd(0)/Pd(II) cycle)
3. CLASSIFICATION: organometallic; catalytic cycle; elementary steps
4. OVERVIEW: The two key steps enabling Pd(0)-catalyzed cross-coupling — OA oxidizes Pd(0)→Pd(II) by cleaving a σ bond (R–X, Ar–H); RE is the microscopic reverse, reductively eliminating C–C/C–heteroatom bond.
5. ELEMENTARY_STEPS:
   Oxidative addition: LnPd(0) + R–X → LnPd(II)(R)(X); proceeds via concerted 3-center TS or SN2-like (for polar substrates) or radical pathway (for aryl chlorides on some catalysts — debated per substrate).
   Ligand exchange/transmetalation steps (cycle-specific).
   Reductive elimination: cis-LnPd(II)(R)(R′) → LnPd(0) + R–R′; requires cis geometry; rate accelerated by electron-rich phosphines, bulky ligands; stereoretentive/invertive depending on path.
6. KEY_FEATURES: OA/RE are microscopic reverses; RE requires cis coplanarity of coupling partners; ligand electronics/sterics control both steps; the fundamental pair underlying all Pd cross-coupling (Suzuki, Heck, Negishi, Stille, Sonogashira).
7. EVIDENCE_STATUS: established framework; OA mechanism (concerted vs SN2 vs radical) substrate- and catalyst-dependent — partly proposed per case.
8. RELATED_RXN: cross-coupling reactions generally; RXN-000079 (Sandmeyer radical analog)
9. RELATED_MECH: MECH-000056 (Suzuki), MECH-000057 (Heck), MECH-000032 (ligand substitution parallels)
10. REFERENCES: Crabtree "The Organometallic Chemistry of the Transition Metals"; Hartwig cross-coupling reviews.

### MECH-000056 — Suzuki–Miyaura cross-coupling cycle
1. MECH_ID: MECH-000056
2. NAME: Suzuki–Miyaura coupling mechanism (Pd-catalyzed C–C bond formation)
3. CLASSIFICATION: organometallic catalysis; cross-coupling; C–C bond formation
4. OVERVIEW: Pd(0) oxidatively adds aryl/vinyl halide → transmetalation with organoborane → reductive elimination → biaryl/alkene product; base activates boron.
5. ELEMENTARY_STEPS:
   Step 1 (OA): Ar–X + Pd(0)L2 → Ar–Pd(II)–X.
   Step 2 (base activation): base (K2CO3, K3PO4, NaOH class) + RB(OH)2 → boronate anion (more nucleophilic).
   Step 3 (transmetalation): Ar–Pd–X + RB(OH)2− → Ar–Pd–R + X− + boron byproducts; via 4-center cyclic TS (proposed concerted vs stepwise — partly debated).
   Step 4 (RE): cis-Ar–Pd–R → Ar–R + Pd(0) regenerated.
6. KEY_FEATURES: boronic acids/esters air/moisture tolerant compared to Grignard/Zn reagents; broad functional-group tolerance; base critical for transmetalation rate; bulky electron-rich phosphines (SPhos, XPhos) enable aryl chlorides.
7. EVIDENCE_STATUS: established catalytic cycle; transmetalation TS details proposed (computational + kinetic studies).
8. RELATED_RXN: biaryl synthesis generally; see RXN-000079 (Sandmeyer alternative aryl functionalization)
9. RELATED_MECH: MECH-000055 (OA/RE), MECH-000029 (hydroboration produces organoboranes)
10. REFERENCES: Miyaura & Suzuki reviews; Hartwig; Nobel-adjacent Pd catalysis literature.

### MECH-000057 — Heck reaction catalytic cycle
1. MECH_ID: MECH-000057
2. NAME: Heck reaction mechanism (Pd-catalyzed C–C coupling with alkene)
3. CLASSIFICATION: organometallic catalysis; cross-coupling; C–C bond formation
4. OVERVIEW: Pd(0) oxidatively adds aryl/vinyl halide → migratory insertion into alkene → β-hydride elimination → product + Pd–H → base regenerates Pd(0).
5. ELEMENTARY_STEPS:
   Step 1 (OA): Ar–X + Pd(0) → Ar–Pd(II)–X.
   Step 2 (alkene coordination + migratory insertion): alkene inserts into Ar–Pd bond → σ-alkyl-Pd intermediate (regioselectivity: aryl usually to less hindered carbon).
   Step 3 (β-hydride elimination): syn coplanar requirement → alkene product + Pd–H.
   Step 4 (base-assisted regeneration): Pd–H + base → Pd(0) + HX/base salt.
6. KEY_FEATURES: no transmetalation (unlike Suzuki) — Pd–H turnover via base; syn β-H elimination stereospecific; regioselectivity alkene-dependent; aryl chlorides need bulky electron-rich ligands; asymmetric variants exist (Noyori-type chiral phosphines).
7. EVIDENCE_STATUS: established cycle; insertion regiochemistry and β-H elimination stereoelectronics well supported (details partly proposed).
8. RELATED_RXN: arylation of alkenes; see RXN-000066 (Friedel–Crafts alternative)
9. RELATED_MECH: MECH-000055 (OA/RE), MECH-000029 (organometallic parallels)
10. REFERENCES: Heck Nobel 2010 (with Negishi, Suzuki); de Vries Heck reviews.

### MECH-000058 — Hydroformylation mechanism (Rh)
1. MECH_ID: MECH-000058
2. NAME: Hydroformylation mechanism (Rh-catalyzed oxo process)
3. CLASSIFICATION: organometallic catalysis; C–C bond formation; industrial
4. OVERVIEW: RhH(CO)L2 catalyst + alkene + CO + H2 → aldehyde; cycle: alkene coordination → migratory insertion → CO insertion → oxidative addition of H2 → reductive elimination of aldehyde.
5. ELEMENTARY_STEPS:
   Step 1: RhH(CO)L2 + alkene → η2-alkene complex.
   Step 2 (regioselective insertion): alkene migratory insertion into Rh–H → alkyl-Rh (linear vs branched ratio set by ligand/sterics).
   Step 3 (CO insertion): CO inserts into Rh–C → acyl-Rh.
   Step 4 (H2 oxidative addition): H2 adds → dihydride acyl complex.
   Step 5 (RE): reductive elimination → aldehyde + RhH(CO)L2 regenerated.
6. KEY_FEATURES: regioselectivity (n- vs iso-aldehyde) tunable by ligand ( bulky phosphites favor linear); Rh > Co activity (Co needs harsher conditions); water-soluble ligands (TPPTS) enable aqueous biphasic process (Ruhrchemie/Rhône-Poulenc).
7. EVIDENCE_STATUS: established cycle; detailed intermediates characterized spectroscopically (some TS energetics proposed).
8. RELATED_RXN: industrial oxo process; see RXN-000097 (FT hydrocarbons alternative)
9. RELATED_MECH: MECH-000055 (OA/RE framework), MECH-000057 (Heck insertion parallels)
10. REFERENCES: van Leeuwen/Bouwman hydroformylation reviews; van Leeuwen "Rhodium Catalyzed Hydroformylation".

### MECH-000059 — Olefin metathesis mechanism (Grubbs cycle)
1. MECH_ID: MECH-000059
2. NAME: Olefin metathesis mechanism (Ru–carbene cycle)
3. CLASSIFICATION: organometallic catalysis; pericyclic-like; C=C exchange
4. OVERVIEW: Metal carbene [2+2] cycloaddition with alkene → metallacyclobutane → cycloreversion → exchanged alkene + new carbene; Grubbs Ru catalysts dominant.
5. ELEMENTARY_STEPS:
   Step 1 (carbene formation): precatalyst activation → Ru=CHR alkylidene.
   Step 2 ([2+2] cycloaddition): alkene + Ru=CHR → metallacyclobutane (4-membered metallacycle).
   Step 3 (cycloreversion): metallacyclobutane → new alkene + new Ru carbene (different alkylidene).
   Net: RCH=CHR′ + R″CH=CHR‴ → RCH=CHR‴ + R″CH=CHR′.
   Variants: ROMP (ring-opening polymerization), CM (cross-metathesis), RCM (ring-closing), ethenolysis.
6. KEY_FEATURES: degenerate metathesis possible (ethene + ethene → ethene); E/Z selectivity tunable by ligand (Hoveyda–Grubbs chiral for asymmetric RCM — Nobel 2005 Chauvin/Grubbs/Schrock); functional-group tolerance good with Ru.
7. EVIDENCE_STATUS: established (Chauvin mechanism Nobel 2005); metallacyclobutane intermediates supported; some stereochemical details proposed.
8. RELATED_RXN: alkene synthesis; see RXN-000065 (Wittig alternative)
9. RELATED_MECH: MECH-000020 (Diels–Alder pericyclic parallels), MECH-000055 (organometallic steps)
10. REFERENCES: Grubbs Nobel lecture; Connon/Blechert metathesis reviews.

### MECH-000060 — Ziegler–Natta polymerization mechanism (cossee)
1. MECH_ID: MECH-000060
2. NAME: Ziegler–Natta coordination polymerization mechanism
3. CLASSIFICATION: organometallic catalysis; polymerization; chain growth
4. OVERVIEW: TiCl4/MgCl2 + AlEt3 → active Ti centers; alkene coordinates → 1,2-insertion into Ti–C bond → chain propagation at single site → β-H transfer or chain transfer terminates.
5. ELEMENTARY_STEPS:
   Step 1 (activation): AlEt3 alkylates TiCl4 → Ti–C bond; MgCl2 support activates sites.
   Step 2 (coordination): alkene (ethylene/propene) coordinates to vacant Ti site (cossee mechanism — monometallic, single-site insertion).
   Step 3 (insertion): 1,2-insertion into Ti–alkyl → chain extended by 2 carbons.
   Step 4 (propagation): repeat insertion — stereochemistry controlled by site geometry (isotactic polypropylene from chiral sites).
   Step 5 (termination): β-H transfer to monomer or metal → dead polymer + metal–H/alkyl.
6. KEY_FEATURES: single-site insertion gives high MW + stereoregularity; heterogeneous vs homogeneous (metallocene) variants; metallocenes (Cp2ZrCl2 + MAO) give single-site uniform polymers; living polymerization possible with some systems.
7. EVIDENCE_STATUS: cossee mechanism established; detailed stereochemical control proposed/computational for metallocenes.
8. RELATED_RXN: RXN-000053 (hydrogenation polymer industry context); polyethylene/polypropylene production
9. RELATED_MECH: MECH-000055 (organometallic framework), MECH-000017 (Grignard-related organometallics)
10. REFERENCES: Cossee mechanism 1964; Natta Nobel 1963 (Ziegler); metallocene reviews (Brintzinger).

<!-- APPEND -->
