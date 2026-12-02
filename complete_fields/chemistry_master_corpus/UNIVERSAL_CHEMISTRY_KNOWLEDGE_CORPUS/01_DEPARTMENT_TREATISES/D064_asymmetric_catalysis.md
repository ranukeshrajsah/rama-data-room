---
title: "D064 — Asymmetric Catalysis"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D064_asymmetric_catalysis.md
document_type: document
last_reviewed: 2026-11-24
---
# D064 — Asymmetric Catalysis
- Domain ID: D064
- Department: XIII — Advanced Organic and Synthetic Science
- Version: 0.2
- Created: 2026-11-24
- Authoring agent: M
- Status: draft
- Cross-references: D016, D017, D018, D013, D026, D029, D062, D063, D065, D031, D032, D033, D034

## 1. Definition and scope

Asymmetric catalysis is the acceleration of a chemical reaction by a
catalyst in substoichiometric amount that produces a chiral product with
an enantiomeric excess (ee) or diastereomeric excess (de) significantly
above the statistical 50:50 (or racemic) baseline. The catalyst must not
be consumed in the overall stoichiometry; chirality can reside in the
catalyst itself or be induced by a chiral auxiliary, reagent, or
environment.

Scope covers: transition-metal catalysis with chiral ligands, organocatalysis
(chiral amines, acids, thioureas, phosphines, NHCs), biocatalysis (enzymes,
see D031/D032), asymmetric hydrogenation, olefination, allylic substitution,
C–C/C–heteroatom bond formation, desymmetrization, dynamic kinetic
resolution, and metrics (ee, dr, turnover number, turnover frequency).

This domain complements D018 (stereochemistry fundamentals), D013
(organometallic chemistry), D029 (catalysis general), and D019 (synthetic
methodology); it focuses on enantioselectivity mechanisms and the
chiral-ligand/chiral-catalyst toolkit.

## 2. Historical development

- **Prehistory:** Louis Pasteur's resolution of tartaric acid (1848) and
enzymatic resolution established that chirality matters biologically;
  the thalidomide disaster (1960s) made enantioselective synthesis a
  regulatory imperative.
- **Chiral auxiliaries era (1970s–80s):** Evans oxazolidinones, Oppolzer's
  sultams, chiral auxiliaries on substrates (stoichiometric chiral
  controllers) — highly effective but atom-economically poor.
- **Chiral pool synthesis:** using enantiopure natural products (amino
  acids, terpenes, sugars) as building blocks — still important.
- **Asymmetric catalysis breakthrough (1980s):** Noyori's BINAP–Ru hydrogenation
  (1987, Nobel Prize 2001), Knowles' DIPAMP–Rh hydrogenation of dehydroamino
  acids (1980s, Nobel 2001), Sharpless asymmetric epoxidation (1980s, Nobel
  2001) — the three pillars recognized by the 2001 Nobel Prize in Chemistry.
- **Organocatalysis renaissance (2000s):** List's proline-catalyzed
  aldol/Mannich reactions (2000), MacMillan's imidazolidinone-catalyzed
  Diels–Alder/Michael (2000) — organocatalysis as a distinct field;
  Nobel 2021 to List and MacMillan.
- **Modern frontier:** photoredox asymmetric catalysis, metallaphotoredox,
  electrochemical asymmetric synthesis, flow asymmetric catalysis, machine-
  learning ligand design, enzyme engineering and chemoenzymatic cascades.

## 3. Mathematical and physical foundations

### 3.1 Metrics
- **Enantiomeric excess:** ee = ([R]−[S])/([R]+[S]) × 100% (or fraction);
  product ratio PR = (1+ee)/(1−ee). At 99% ee, PR = 199:1; at 99.9% ee,
  PR = 1999:1 — each additional "9" requires exponentially better
  selectivity.
- **Diastereomeric excess:** dr for diastereomers; dr = major:minor ratio.
- **Turnover number (TON):** moles product per mole catalyst over reaction
  lifetime; **TOF:** moles product per mole catalyst per unit time.
- **Enantioselectivity factor (E):** for kinetic resolutions,
  E = ln[(1−c)(1−ee_s)]/ln[(1−c)(1+ee_s)] (Kagan equation) — relates
  conversion c, substrate ee_s, and selectivity; E > ~20 useful.

### 3.2 Stereochemical models
- **Transition-state models:** the two competing diastereomeric TSs
  differ in energy ΔΔG‡; ee relates to ΔΔG‡ by the Eyring-like relation
  ee = tanh(ΔΔG‡/2RT) at a given temperature (approximate; exact form:
  ee = (e^(ΔΔG‡/RT)−1)/(e^(ΔΔG‡/RT)+1)). At 25 °C, 99% ee requires
  ΔΔG‡ ≈ 3.1 kcal/mol; 99.9% ≈ 4.5 kcal/mol (from ΔΔG‡ = RT ln[(1+ee)/(1−ee)],
  RT ≈ 0.592 kcal/mol).
- **CIP rules** assign R/S; pseudoasymmetric centers (r/s) in meso-like
  desymmetrization; axial (Ra/Sa), planar, and helical chirality beyond
  central chirality.
- **Dynamic kinetic resolution (DKR):** racemizing substrate +
  enantioselective catalyst → single enantiomer product from racemate;
  requires fast epimerization relative to reaction rate.

### 3.3 Nonlinear effects (NLE)
When catalyst aggregation or speciation matters, ee of product vs ee of
ligand can be nonlinear (Kagan's ML model); positive/negative NLEs
diagnose dimeric/oligomeric catalyst speciation.

## 4. Atomic and molecular structure of chiral catalysts

### 4.1 Chiral ligand classes (privileged scaffolds)

- **BINAP, BINOL, BINAPine, H8-BINAP:** C2-symmetric biaryls with axial
  chirality; BINAP–Ru/Rh hydrogenation; BINOL in asymmetric
  Brønsted acids, Ti complexes, and organocatalysis.
- **DIOP, DIPAMP:** early P-chiral/diphosphine ligands (Knowles).
- **DuPhos, BPE, JosiPhos, WalPhos, XylPhos, SDP, TangPhos, DTBM-SEGPHOS:**
  electron-rich biaryl/phospholane ligands for asymmetric hydrogenation;
  high ee across broad substrate scope.
- **PHOX, PyBOX, BOX, Bisoxazoline ligands:** N,N-bidentate ligands
  (Cu, Zn, Pd) for allylic alkylation, cyclopropanation, aldol.
- **TADDOL, TADDOLate:** chiral diol-derived titanium/TADDOLates for
  additions.
- **Chiral NHCs:** N-heterocyclic carbene ligands (SIMes, IMes derivatives
  with chiral backbones); organocatalysts and metal ligands.
- **Chiral phosphoric acids (CPA):** BINOL-derived phosphoric acids —
  powerful Brønsted acid organocatalysts for transfer hydrogenation,
  Friedel–Crafts, Mannich, desymmetrization.
- **P,N ligands (PHOX-type), P,S, NHC–metal hybrids, bis-oxazoline,
  salen (Jacobsen epoxidation), porphyrin/chiral Lewis acids.**

### 4.2 Chiral organocatalysts

- **Proline and derivatives:** enamine catalysis for aldol, Mannich,
  Michael, α-amination, α-oxidation, α-alkylation of aldehydes/ketones;
  the Jørgensen–Hayashi–List paradigm (enamine intermediate attacks
  electrophile; then hydrolysis releases product and regenerates catalyst).
- **Imidazolidinones (MacMillan):** iminium catalysis for Diels–Alder,
  Friedel–Crafts alkylation, Michael, transfer hydrogenation.
- **Chiral thioureas/ureas/squaramides:** dual H-bond donors for anion
  binding (Michael additions, Strecker, Mannich, transfer hydrogenation
  of imines) — the "thiourea catalysis" family.
- **Chiral amines (primary/secondary), diamines, triamines, cinchona
  alkaloids (quinine, quinidine, cinchonine derivatives), phase-transfer
  catalysts (chiral ammonium salts), chiral phosphines (nucleophilic
  organocatalysis), chiral Brønsted acids (CPA, BINOL phosphoric acids,
  chiral carboxylic acids, chiral dicarboxylic acids like TADDOL).
- **Chiral Lewis acids:** Cu(II)–bisoxazoline, Zn, Ti, Al complexes;
  BINOL–Ti for carbonyl additions; salen–Mn for epoxidation;
  porphyrin–Ru for cyclopropanation.

### 4.3 Biocatalysts

- **Enzymes:** transaminases (ATA), ketoreductases (KRED), alcohol
  dehydrogenases, nitrilases, lipases (KR/est), monoamine oxidases,
  halohydrin dehalogenases, ene-reductases (ER), P450s, transaminase
  cascades — see D031/D032. Directed evolution produces enzymes for
  non-natural substrates; cofactor recycling (NAD(P)H regeneration)
  required.
- **Artificial metalloenzymes:** streptavidin/biotin, cyclodextrin,
  protein scaffolds with incorporated metal complexes — frontier area.

## 5. Classification

By catalytic element/manifold:

- **Transition-metal-catalyzed:** asymmetric hydrogenation (Noyori,
  Knowles), allylic substitution/alkylation, cross-coupling with
  chiral ligands, olefination (catalytic Wittig/HWE analogs), C–H
  functionalization, cycloadditions, desymmetrization.
- **Organocatalytic:** enamine/iminium catalysis, H-bond catalysis,
  Brønsted acid/base catalysis, nucleophilic catalysis (phosphines,
  NHCs, isothioureas), phase-transfer catalysis, counterion catalysis.
- **Biocatalytic:** enzyme classes above; chemoenzymatic cascades.
- **Hybrid:** metallaphotoredox, photoredox–organocatalysis, cooperative
  catalysis (metal + organocatalyst), enzyme–metal hybrid.

By transformation type:

- C–C bond formation (aldol, Mannich, Michael, allylation, allylic
  alkylation, cross-coupling, olefination, cycloaddition).
- C–heteroatom (amination, etherification, halogenation).
- Redox (hydrogenation, transfer hydrogenation, oxidation, epoxidation,
  dihydroxylation, sulfoxidation).
- Desymmetrization and kinetic resolution.
- C–H functionalization (enabling but harder enantioselective).

## 6. Laws and principles

- **Asymmetric induction:** chiral environment differentiates enantiotopic
  faces/groups of prochiral substrates; ΔΔG‡ between diastereomeric TSs
  controls ee.
- **Enantiotopic/diastereotopic groups:** prochiral carbonyls have
  enantiotopic faces; meso compounds have enantiotopic/diastereotopic
  groups — desymmetrization exploits this.
- **Match/mismatch:** chiral reagent + chiral substrate → double
  stereodifferentiation; matched pairs amplify, mismatched cancel.
- **Nonlinear effects:** aggregation, speciation, product inhibition.
- **Horeau effect:** product ee amplifies or attenuates relative to
  catalyst ee depending on mechanism — diagnostic.
- **Curtin–Hammett/rapid equilibrium:** when diastereomeric catalyst
  species interconvert faster than product formation, product ratio
  reflects relative TS energies, not catalyst population.
- **Kinetic vs thermodynamic control:** some resolutions are kinetic
  (selective reaction of one enantiomer), others thermodynamic
  (epimerization to more stable product).
- **Cofactor/chirality transfer:** enzymes transfer chirality via
  three-point attachment; metal catalysts via chiral ligand environment;
  organocatalysts via organized TSs (H-bond networks, hydrophobic pockets).
- **Chiral amplification:** asymmetric autocatalysis (Soai reaction —
  pyrimidyl alcohol-catalyzed dialkylzinc addition, famous example of
  chiral amplification from trace ee).

## 7. Thermodynamics

- ΔΔG‡ = −RT ln(k_major/k_minor) = RT ln[(1+ee)/(1−ee)] — directly
  measurable via ee at known T.
- At 25 °C (RT ≈ 0.592 kcal/mol): ΔΔG‡ ≈ 1.4 kcal/mol gives ~83% ee;
  ≈1.9 kcal/mol gives ~92% ee; ≈3.1 kcal/mol gives ~99%;
  ≈4.5 kcal/mol gives ~99.9% (computed from the formula above).
- Enantioselectivity is temperature-dependent (ΔΔH‡ and ΔΔS‡ separate
  enthalpic/entropic contributions); lowering T usually increases ee
  for enthalpy-dominated selectivity.
- Thermodynamic resolution (diastereomeric salt formation, covalent
  diastereomer separation) differs from kinetic asymmetric catalysis —
  thermodynamic methods need ≥ some minimum energy difference for
  practical separation.

## 8. Reactions and mechanisms

### 8.1 Asymmetric hydrogenation

- **Noyori BINAP–Ru hydrogenation:** Ru(BINAP) dihalide + H2 → Ru–H species;
  carbonyl substrate coordinates; migratory insertion/hydrogenolysis;
  chelation control (α,β-unsaturated carbonyls with OH/NH2 groups give
  highest ee via two-point binding — Noyori's "chirality amplification by
  secondary interactions").
- **Knowles DIPAMP–Rh hydrogenation:** Rh–DIPAMP + alkene → Rh–H–alkyl;
  migratory insertion gives amino acid derivatives; industrial synthesis
  of L-DOPA (Monsanto process, 1970s).
- **Transfer hydrogenation:** Noyori's Ru/TsDPEN catalysts with iPrOH or
  HCO2H/Et3N; metal-ligand bifunctional catalysis (outer-sphere
  mechanism, no H2 pressure needed); also organocatalytic CPA transfer
  hydrogenation of imines.
- **Asymmetric hydrogenation of C=C, C=O, C=N:** vast substrate scope;
  DuPhos/Josiphos ligands achieve >99% ee on dehydroamino acids,
  enamides, ketones.

### 8.2 Allylic substitution and allylation

- **Tsuji–Trost:** Pd(0) + chiral bisphosphine (BINAP, PHOX) + allyl
  acetate/carbonate + nucleophile → allylated product; π-allyl-Pd
  intermediate attacked by nucleophile on less hindered face; dynamic
  kinetic resolution of π-allyl intermediates common.
- **Asymmetric allylic alkylation (AAA):** enolate + allyl acetate with
  Pd-PHOX; Ir-catalyzed variants; nucleophiles range from malonates to
  glycine equivalents.
- **Allylboration/allylsilanes/allylstannanes:** chiral Lewis acids or
  chiral catalysts control facial selectivity.
- **Asymmetric crotylation:** chiral Lewis acids (Cu, Ti) or chiral
  auxiliaries.

### 8.3 Organocatalytic reactions

- **Enamine catalysis (List/Jørgensen):** proline condenses with aldehyde
  → enamine; α-carbon attacks electrophile; hydrolysis releases product.
  Scope: intermolecular/intramolecular aldol, Mannich, Michael, α-amination,
  α-oxidation (with nitroso), α-alkylation. Water/DMSO mixtures common.
- **Iminium catalysis (MacMillan):** chiral secondary amine + enal →
  iminium; β-carbon of enal or diene attacks; Diels–Alder, Friedel–Crafts,
  Michael, transfer hydrogenation.
- **H-bond catalysis:** thiourea/squaramide bind anionic/nucleophilic
  intermediates or activate electrophiles (nitroalkenes, imines);
  stereocontrol via organized TS.
- **Brønsted acid organocatalysis:** chiral phosphoric acids protonate
  imines/carbonyls; ion-pair or H-bond network controls selectivity;
  transfer hydrogenation with Hantzsch ester; reductive amination;
  desymmetrization of ketones/diols.
- **Nucleophilic organocatalysis:** chiral phosphines (Lu's [3+2], [4+2]
  cycloadditions; isothioureas for α-alkylation; NHCs for benzoin,
  Stetter, redox esterification, polymerization organocatalysis).
- **Phase-transfer catalysis:** chiral quaternary ammonium/sulfonium
  salts; asymmetric alkylation of glycine imines, epoxidation, Darzens.
- **Counterion catalysis/asymmetric ion pairing:** chiral phosphate/
  carboxylate anions pair with iminium/intermediate cations.

### 8.4 Oxidation, epoxidation, dihydroxylation

- **Sharpless asymmetric epoxidation (AE):** Ti(OiPr)4 + diethyl
  tartrate + TBHP oxidizes allylic alcohols → epoxy alcohols; mnemonic
  model predicts face; >90% ee typical; requires allylic OH for
  directing (chelation-controlled).
- **Jacobsen/Katsuki epoxidation:** salen–Mn(III) + NaOCl/PhIO epoxidizes
  unfunctionalized alkenes (Jacobsen); salen–Co for hydrolytic kinetic
  resolution; Jacobsen's HKR of epoxides is landmark.
- **Sharpless asymmetric dihydroxylation (AD):** OsO4 + chiral
  dihydroquinine/dihydroquinidine ligands (DHQ/DHQD) + K3Fe(CN)6
  oxidant → vicinal diols; ligand empirical rule predicts face;
  AD-mix-α/β commercial kits.
- **Asymmetric sulfoxidation:** Ti/tartrate or vanadium systems; resolution
  via chiral auxiliaries or enzymatic (cyclooxygenase/peroxidase).
- **Asymmetric aziridination, aminohydroxylation (Sharpless):**
  Os-catalyzed aminohydroxylation of alkenes with chiral ligands.

### 8.5 C–C and C–heteroatom bond formation

- **Asymmetric cross-coupling:** Pd with chiral phosphines for
  enantioselective Suzuki/Negishi on prochiral electrophiles; Ni
  cross-electrophile coupling; asymmetric C–H arylation.
- **Asymmetric conjugate addition:** Cu/chiral bisphosphine or
  organocuprate + chiral ligand; organozinc/Rh-catalyzed additions to
  enones; Cu/P,N ligands achieve high ee.
- **Asymmetric Mannich/aza-Michael:** proline/enamine, thiourea,
  CPA-catalyzed variants.
- **Asymmetric cycloadditions:** chiral Lewis acid–catalyzed Diels–Alder
  (Corey, Evans auxiliaries); organocatalytic iminium Diels–Alder
  (MacMillan); azlactone/oxazolidinone chiral auxiliaries historically
  important.
- **Asymmetric olefination:** catalytic Wittig/HWE analogs (Mitsunobu-like),
  catalytic metathesis with chiral Ru catalysts (Hoveyda–Grubbs
  chiral metathesis — highly active research area).
- **Asymmetric halogenation, nitration, aminohalogenation** via chiral
  Lewis acids/organocatalysts.
- **Desymmetrization:** meso-anhydrides (monoesterification/hydrolysis),
  meso-diols, symmetric ketones → single enantiomers; CPA desymmetrization
  of diols via monoacylation.

### 8.6 Kinetic resolution and DKR

- **Enzymatic KR:** lipases resolve secondary alcohols (acylation/
  hydrolysis); E-values up to >100; >50% yield of single enantiomer at
  ~50% conversion.
- **Chemical KR:** chiral catalysts resolve racemates (e.g., Jacobsen HKR);
  Sharpless AE resolves racemic allylic alcohols.
- **DKR:** racemic secondary alcohols + lipase + racemization catalyst
  → enantiopure esters >99% yield theoretically; requires compatible
  racemization (e.g., Shvo catalyst, base).

### 8.7 Photoredox and electrochemical asymmetric

- **Photoredox–chiral catalyst:** Ir/Ru photocatalyst generates radical;
  chiral Lewis acid/organocatalyst captures radical enantioselectively;
  metallaphotoredox Ni/Ir dual catalysis for cross-coupling.
- **Asymmetric electrochemistry:** chiral electrode modifiers, chiral
  mediators, chiral supporting electrolytes — emerging field.
- **Photochemical asymmetric:** chiral sensitizers for [2+2] cycloaddition,
  Norrish–Yang, energy transfer.

### 8.8 Biocatalysis

- **Transaminases:** ketone → chiral amine via PLP; >99% ee common;
  substrate scope expanded by directed evolution.
- **Ketoreductases/alcohol dehydrogenases:** ketone → chiral alcohol;
  NAD(P)H cofactor recycling required.
- **Lipases/esterases:** kinetic resolution of alcohols/esters/amines.
- **Nitrilases, halohydrin dehalogenases, ene-reductases, P450s
  (engineered), imine reductases (IRED).**
- **Chemoenzymatic cascades:** combining metal-catalyzed step + enzyme
  step in one pot (e.g., deracemization, dynamic kinetic resolution
  with enzyme).

### 8.9 Mechanistic case studies

**Tsuji–Trost allylic alkylation — mechanism.** Pd(0) (e.g.,
Pd2(dba)3 or Pd(OAc)2 reduced in situ) oxidatively adds into the
allyl–O bond of an allyl acetate/carbonate → η3-allyl-Pd(II)
intermediate (π-allyl). The chiral bisphosphine ligand (BINAP, PHOX)
creates a chiral pocket around Pd; an external nucleophile (malonate
enolate, amine, alkoxide) attacks the π-allyl terminus. Because the
π-allyl is fluxional (the two termini interconvert), attack can occur
at either end; the chiral environment differentiates them, and the
product's absolute configuration depends on which terminus is
attacked. Dynamic kinetic resolution: if the π-allyl interconverts
faster than nucleophilic attack, the product ratio reflects the TS
energy difference (Curtin–Hammett), not the population of allyl
isomers — this is why high ee is achievable even though the
intermediate is a rapidly equilibrating mixture. The leaving-group
counterion and solvent (THF vs toluene) tune ion-pair effects.

**Noyori Ru–TsDPEN transfer hydrogenation — mechanism.** The Ru
complex bears a chiral diamine ligand with N–H bonds; the catalytic
cycle is outer-sphere (no H2 pressure, no oxidative addition):
(i) Ru–H (formed from isopropanol or formate oxidation) coordinates
the ketone substrate via H-bonding between the ligand N–H and the
carbonyl O; (ii) a six-membered cyclic TS transfers hydride from Ru
and proton from N–H simultaneously to the carbonyl carbon/oxygen —
"metal–ligand bifunctional catalysis"; (iii) the alkoxide product
complex dissociates and is protonated. Enantioselectivity arises
because the substrate can approach the Ru–H with only one face
oriented correctly for the bifunctional TS — the chiral pocket of
the TsDPEN ligand blocks one enantioface. This mechanism (Noyori,
Ikariya, Hashiguchi; ~1995) generalized to transfer hydrogenation of
ketones, imines, and olefins and is distinguished from the inner-
sphere migratory-insertion mechanism of Ru(BINAP) hydrogenations
with H2.

**Proline enamine catalysis — mechanism.** Aldehyde + proline →
iminium/enamine equilibrium; the enamine's α-carbon is nucleophilic.
For an intermolecular aldol: the enamine attacks an aldehyde
acceptor through a Zimmerman–Traxler-type six-membered chair TS
in which the proline carboxylic acid H-bonds to the acceptor carbonyl
oxygen — this bifunctional organization is the source of high de/ee
in proline-catalyzed aldols (List, 2000). Hydrolysis of the resulting
iminium releases the β-hydroxy aldehyde and regenerates proline.
Water content is critical: too little water and the iminium doesn't
hydrolyze; too much and the enamine doesn't form — optimized
solvent systems (DMSO/H2O, DMF/H2O) matter.

**Sharpless AD mnemonic and model.** OsO4 + (DHQ)2-PHAL or
(DHQD)2-PHAL ligand (dihydroquinine/dihydroquinidine phthalazine
dimers) delivers both oxygens syn to one face of the alkene. The
empirical rule: orient the alkene with the larger substituent in the
lower-right quadrant; AD-mix-α (DHQ ligand) gives one enantiomer,
AD-mix-β the other. ee typically >95% → ΔΔG‡ > ~2.7 kcal/mol; the
bimetallic Os–ligand assembly creates a chiral cleft delivering OsO4
from one face only. Stoichiometric K3Fe(CN)6 reoxidizes Os(VI)→Os(VIII)
and NMO or amine oxides serve as co-oxidants in variants.

## 9. Structure–property relationships

- **Ligand bite angle, cone angle, electronic tuning** correlate with
  enantioselectivity and activity; backbone chirality location
  (axial vs central) affects substrate scope.
- **Secondary interactions:** hydrogen bonding, π-stacking, steric
  repulsion in TSs — often more important than primary chirality.
- **Chiral pocket preorganization:** enzymes and well-designed CPA
  catalysts use multiple weak interactions for high selectivity.
- **Steric bulk vs flexibility:** rigid ligands give predictable models;
  flexible ligands can adapt but harder to rationalize.
- **Solvent/H-bond effects:** noncovalent interactions critical;
  solvent can switch enantioselectivity (matched/mismatched solvent
  effects in CPA catalysis).
- **Temperature dependence:** ΔΔH‡/ΔΔS‡ analysis reveals enthalpic vs
  entropic selectivity origins.

## 10. Experimental methods

- **ee determination:** chiral HPLC/GC (Chiralpak/Chirasil columns),
  NMR with chiral shift reagents (Eu(hfc)3, PBLG), derivatization to
  diastereomers, enzymatic assays, optical rotation (less reliable).
- **Absolute configuration:** X-ray crystallography, anomalous dispersion,
  chemical correlation, chiroptical methods (ECD, VCD, ORD), Mosher's
  ester analysis for secondary alcohols.
- **Mechanistic studies:** NMR titration, kinetic isotope effects,
  nonlinear effects, Eyring plots (ΔΔH‡/ΔΔS‡), DFT computation of TSs,
  isotopic labeling.
- **High-throughput screening:** parallel ee assays, chiral GC/HPLC
  automation, computational ligand screening.
- **Process chemistry:** catalyst loading minimization, immobilized/
  recyclable catalysts, flow asymmetric catalysis.

## 11. Quantitative chemistry

- ee/PR/dr/E equations (section 3.1).
- Eyring–Polanyi relation between ΔΔG‡ and selectivity.
- TON/TOF for catalyst efficiency; E-factor and atom economy (green
  metrics — see D049).
- Michaelis–Menten kinetics for enzymes; ping-pong/ordered mechanisms.
- Hammett-type analysis of ligand electronic effects on ee.
- Nonlinear effect models (Kagan ML2, MLn).

### 11.1 Worked quantitative examples

**Example 1 — ee ↔ ΔΔG‡ conversion table.** Using
ΔΔG‡ = RT ln[(1+ee)/(1−ee)] at T = 298.15 K (RT = 0.592 kcal/mol;
R = 1.987 cal mol⁻¹ K⁻¹):

| ee (%) | PR = (1+ee)/(1−ee) | ln(PR) | ΔΔG‡ (kcal/mol) |
|--------|--------------------|--------|-----------------|
| 80     | 9                  | 2.197  | 1.30            |
| 90     | 19                 | 2.944  | 1.74            |
| 95     | 39                 | 3.664  | 2.17            |
| 98     | 99                 | 4.595  | 2.72            |
| 99     | 199                | 5.293  | 3.13            |
| 99.5   | 399                | 5.989  | 3.55            |
| 99.9   | 1999               | 7.600  | 4.50            |
| 99.99  | 19999              | 9.903  | 5.86            |

Each additional "9" in ee demands ~1.3–1.4 kcal/mol more selectivity —
the exponential penalty that makes >99.9% ee hard. These computed
values are exact from the formula (not empirical claims); they assume
a single rate-determining enantiodetermining step and no nonlinear
effects — flagged: real systems can deviate (NLE, speciation,
product inhibition).

**Example 2 — temperature dependence of ee.** Suppose a reaction gives
95% ee at 298 K → ΔΔG‡(298) = RT ln(39) = 0.592×3.664 = 2.17 kcal/mol.
Assume ΔΔS‡ ≈ 0 so ΔΔG‡ ≈ ΔΔH‡ ≈ 2.17 kcal/mol is ~T-independent;
lowering T to 273 K (0 °C): RT = 0.543 kcal/mol, and
ee = tanh(ΔΔG‡/2RT) = tanh(2.17/1.086) = tanh(2.00) ≈ 0.964 →
~96.4% ee. (Note: ΔΔG‡ itself is ~constant when ΔΔS‡ ≈ 0 — it is the
ratio ΔΔG‡/RT that grows as T falls, which is why cooling raises ee.)
So cooling a reaction ~25 °C can buy several points of ee for
enthalpy-dominated selectivity — a practical, cheap optimization
lever (verify the ΔΔS‡ contribution by measuring ee at two
temperatures and solving ΔΔH‡ and ΔΔS‡ from
ΔΔG‡(T) = ΔΔH‡ − TΔΔS‡ — Eyring analysis gives both parameters).

**Example 3 — Kagan E-value for kinetic resolution.** Lipase
resolution of racemic secondary alcohol: at 50% conversion the
remaining substrate has ee_s = 90% (i.e., unreacted enantiomer
enriched) and product has ee_p = 90%. Kagan's E:
E = ln[(1−c)(1−ee_s)] / ln[(1−c)(1+ee_s)] — using the unreacted
substrate branch at c = 0.5, ee_s = 0.90:
(1−c)(1−ee_s) = 0.5×0.1 = 0.05; ln = −3.00
(1−c)(1+ee_s) = 0.5×1.9 = 0.95; ln = −0.051
E = −3.00 / −0.051 ≈ 59. E > ~20 is the practical threshold for
useful resolution; E ≈ 59 is excellent. The theoretical maximum
yield of single enantiomer in KR is 50% (one enantiomer reacts);
DKR lifts this to ~100% by racemizing the unreacted enantiomer —
see section 8.6.

**Example 4 — ligand case study calculations.** Noyori's
Ru(BINAP)(diamine) transfer hydrogenation of acetophenone with
HCO2H/Et3N typically gives >98% ee → PR ≈ 99:1 → ΔΔG‡ ≈ 2.7
kcal/mol at 298 K. The mechanistic origin is the outer-sphere
bifunctional mechanism: Ru–H delivers hydride to the carbonyl while
the ligand N–H protonates the alkoxide — a six-membered cyclic TS
that positions the substrate via secondary H-bonding/π-stacking.
DuPhos–Rh hydrogenation of dehydroamino acids reaches >99% ee
(ΔΔG‡ > 3.1 kcal/mol) through the rigid C2-symmetric bisphospholane
creating a well-defined chiral pocket — conformational rigidity
translates directly into large ΔΔG‡. These are representative,
established literature results; exact ee values are substrate- and
condition-dependent and flagged where tabulated.

**Example 5 — Sharpless epoxidation mnemonic.** For allylic alcohol
oxidation with Ti(OiPr)4/DIPT/TBHP: draw the allylic alcohol with the
C=C horizontal and OH in the lower right; (+)-DIPT delivers O from the
upper face, (−)-DIPT from the lower face (the empirical mnemonic —
established). Typical ee >90% → ΔΔG‡ > ~1.9 kcal/mol. The
chelation-controlled model: the allylic OH coordinates Ti, fixing the
substrate orientation; the tartrate ester directs TBHP delivery.

### 11.2 Ligand case studies (structure–selectivity)

- **BINAP (2,2′-bis(diphenylphosphino)-1,1′-binaphthyl):** axial
  chirality from hindered rotation about the biaryl bond (atropisomerism,
  barrier high enough to isolate enantiomers). Ru(BINAP) dicarboxylates
  hydrogenate β-ketoesters and allylic alcohols via inner-sphere
  mechanism; Ru(BINAP)(diamine) does transfer hydrogenation via
  outer-sphere bifunctional TS. The binaphthyl backbone creates a
  C2-symmetric chiral pocket; ee is high across ketones, imines, and
  olefins — the archetypal privileged ligand (Noyori Nobel 2001).
- **DIPAMP:** 1,2-bis[(2-methoxyphenyl)(phenyl)phosphino]ethane;
  each phosphorus is stereogenic (P bears phenyl, o-anisyl, the
  ethylene bridge, and a lone pair — four different substituents),
  giving a C2-symmetric ligand with P-chirality — a distinct
  stereogenic element from C-chirality. Knowles' Rh-DIPAMP
  hydrogenates dehydroamino acid esters (enamides) to amino acid
  derivatives — the industrial L-DOPA process (Monsanto, 1970s).
  P-stereogenic ligands are less common than C-chiral ones but
  expand ligand design space; configurational stability of the P
  centers is sufficient on reaction timescales (verify barrier
  per ligand — trialkylphosphines invert rapidly).
- **PHOX (phosphinooxazoline):** P,N-bidentate ligand; unsymmetrical
  coordination sphere gives differentiated electronic/steric
  environments — used in Pd-catalyzed asymmetric allylic alkylation
  (Tsuji–Trost manifold) and Ir-catalyzed allylic substitution.
- **DuPhos/BPE:** electron-rich bisphospholanes; Rh-DuPhos hydrogenates
  enamides to amino acids with >99% ee over broad scope — among the
  most active hydrogenation catalysts known; the rigid bicyclic
  backbone minimizes conformational freedom (entropic advantage in
  ΔΔG‡).
- **Jacobsen salen (Mn, Co):** tetradentate N2O2 Schiff base; Mn-salen
  epoxidizes unfunctionalized alkenes with NaOCl; Co-salen does
  hydrolytic kinetic resolution of epoxides (HKR) — water opens one
  enantiomer selectively (E-values can be very high; the HKR is a
  landmark because it converts racemic epoxide to enantiopure diol +
  unreacted epoxide, and can be run to >99% ee of recovered epoxide).
- **Chiral phosphoric acids (CPA, e.g., (R)-3,3′-substituted
  BINOL phosphates):** strong Brønsted acids (pKa ~1–2 in DMSO class;
  verify) that protonate imines/carbonyls; the chiral phosphate anion
  pairs with the iminium via H-bonding/ion pairing, organizing the TS
  for transfer hydrogenation (with Hantzsch ester), Friedel–Crafts,
  reductive amination, desymmetrization. Metal-free, robust, and
  operationally simple — the organocatalytic answer to Lewis-acid
  catalysis.
- **Proline:** the simplest privileged organocatalyst; enamine
  mechanism for aldol/Mannich/Michael; the carboxylic acid group
  provides a second H-bonding contact organizing the TS (the
  "enamine + acid" bifunctionality is now understood as a general
  design principle for covalent organocatalysts).
- **Chiral NHCs and isothioureas:** nucleophilic organocatalysts;
  NHCs catalyze benzoin, Stetter, redox esterification, and polymer
  organocatalysis; isothioureas (e.g., benzotetramisole derivatives)
  catalyze enantioselective α-alkylation of esters via acyl ammonium
  enolates — an underappreciated class achieving high ee without
  metals.

### 11.3 Nonlinear effects and speciation — worked example

Kagan's ML model: if the active catalyst is a dimer ML2 formed from
two ligand molecules L (each of ee_L), and only the heterochiral or
homochiral dimer is active, product ee can be higher or lower than
ligand ee. For the ML2 model (two ligands per metal, homochiral and
heterochiral dimers with different selectivities):

ee_product = ee_L · (1 + ee_L·β)/(1 + β) class expressions — the
exact form depends on speciation constants; the qualitative result
is that positive NLE (product ee > ligand ee) indicates the
meso/heterochiral dimer is less active or less selective, while
negative NLE indicates the opposite. Diagnostic protocol: measure
product ee vs ligand ee (prepared by mixing enantiomers); linear
relationship → monomeric active species; curved → aggregation.
Classic example: some Ti-tartrate systems show strong positive NLE
consistent with dimeric Ti species (Kagan's work on the Sharpless
epoxidation catalyst speciation — established that the active
species is a dimeric Ti complex). This matters practically: scaling
up requires knowing whether the catalyst is monomeric or aggregated
— conditions that change speciation (concentration, solvent, water)
can flip ee nonlinearly, a classic cause of "it worked on small
scale but not on scale-up" failures.

**Eyring analysis example.** Measure ee at several temperatures,
convert each to ΔΔG‡(T) = RT ln[(1+ee)/(1−ee)], then fit
ΔΔG‡ = ΔΔH‡ − TΔΔS‡. Example (illustrative numbers): ee = 90% at
298 K → ΔΔG‡ = 0.592×ln(19) = 0.592×2.944 = 1.74 kcal/mol; ee =
95% at 278 K → ΔΔG‡ = 0.552×ln(39) = 0.552×3.664 = 2.02 kcal/mol.
Two equations: 1.74 = ΔΔH‡ − 298·ΔΔS‡ and 2.02 = ΔΔH‡ − 278·ΔΔS‡.
Subtracting: −0.28 = −20·ΔΔS‡ → ΔΔS‡ = +0.014 kcal/mol/K
(+14 cal/mol/K, positive entropy of activation difference);
ΔΔH‡ = 1.74 + 298×0.014 ≈ 5.9 kcal/mol. The positive ΔΔS‡ means
the selectivity is partially entropy-driven — cooling helps less
than a purely enthalpic system would suggest. This decomposition
(ΔΔH‡/ΔΔS‡ from multi-temperature ee data) is standard mechanistic
practice in asymmetric catalysis (Eyring–Polanyi analysis; see
D026).

**Match/mismatch example.** Substrate with existing stereocenter +
chiral catalyst: matched combination (substrate config aligns with
catalyst preference) gives higher ee/de than mismatched; the
diastereomeric TSs differ by both substrate and catalyst
contributions — double stereodifferentiation. Used in synthesis to
amplify selectivity (e.g., substrate-controlled + reagent-controlled
allylation giving >99:1 dr when matched vs ~1:1 when mismatched —
qualitative; verify per system).

## 12. Advanced models and frontier research

- **Chiral ligands by design:** computational ligand design, ML-predicted
  ee, DNA-encoded library screening of ligands.
- **Asymmetric C–H functionalization:** enantioselective C(sp3)–H
  activation is a major unsolved challenge.
- **Radical asymmetric catalysis:** chiral Lewis acid–controlled radical
  reactions, photoredox–organocatalyst combinations.
- **Electrochemical asymmetric synthesis:** chiral electrodes,
  redox mediators, paired electrolysis.
- **Flow asymmetric catalysis:** continuous processing, immobilized
  catalysts, telescoped reactions.
- **Enzyme engineering:** directed evolution for non-natural reactions,
  artificial metalloenzymes, de novo enzyme design.
- **Asymmetric polymerization:** stereoselective ring-opening and
  addition polymerization (isotactic/syndiotactic polymers — see D065).
- **Asymmetric photocatalysis:** energy transfer, triplet–triplet
  annihilation, chiral sensitizers.
- **Dynamic kinetic asymmetric transformations (DYKAT):** combining
  racemization + asymmetric transformation for >50% yield of single
  enantiomer from racemate.
- **Asymmetric counteranion-directed catalysis (ACDC):** chiral
  phosphate/carboxylate anions induce ee in iminium catalysis.
- **Supramolecular asymmetric catalysis:** chiral hosts/crowns/cyclodextrins
  as catalysts or cocatalysts.

## 13. Applications

- **Pharmaceuticals:** virtually all chiral drugs are produced
  asymmetrically or resolved; examples: L-DOPA (Knowles), (S)-metolachlor
  herbicide (Noyori hydrogenation), sitagliptin (enzymatic transamination
  route by Codexis — industrial biocatalysis landmark), pregabalin
  (Lipase KR), oseltamivir (multiple routes incl. asymmetric).
- **Agrochemicals:** chiral pesticides/herbicides/fungicides —
  enantiopure active ingredients reduce environmental load (see D078).
- **Fine chemicals:** flavors/fragrances (menthol via asymmetric
  hydrogenation), vitamins (tocopherol, vitamin C intermediate),
  amino acids.
- **Materials:** chiral polymers, liquid crystals, OLED chiral emitters,
  chiral stationary phases for chromatography.
- **Catalysis industry:** chiral ligands are a multi-billion-dollar
  market; immobilized catalyst development.
- **Chemical biology:** asymmetric synthesis of probes, natural products,
  and bioactive molecules.

## 14. Safety and hazards

- Many chiral catalysts use air-sensitive metals (Rh, Ru, Pd, Ir, Ni)
  and pyrophoric reagents (NaBH4, LiAlH4, organometallics) — standard
  air/moisture-free techniques required.
- Hydrogenation uses H2 gas — explosion risk; use proper ventilation.
- Some ligands/catalysts are toxic or sensitizers (isocyanates in ligand
  synthesis, heavy metals).
- Organocatalysts generally benign but some chiral amines are volatile/
  toxic.
- Enzymes: some proteases/allergens; handle per biosafety guidelines.
- Scale-up of asymmetric reactions requires demonstrating ee consistency,
  catalyst robustness, and removal of metal residues (ICH guidelines for
  pharma).
- This treatise provides no operational detail for hazardous chemistry.

## 15. Frontier and open problems

- Enantioselective C–H functionalization of unactivated C(sp3)–H.
- Earth-abundant metal asymmetric catalysis (Fe, Co, Ni, Cu) replacing
  precious metals.
- Asymmetric radical reactions and radical-polar crossover.
- Enantioselective electrochemistry and photoredox at scale.
- De novo enzyme design and artificial metalloenzymes.
- Chiral ligand discovery by AI/ML.
- Asymmetric catalysis in flow and continuous manufacturing.
- Dynamic kinetic resolution extensions to prochiral substrates.
- Atroposelective catalysis and helicity control.

## 16. Cross-disciplinary connections

D013 (organometallic — metal-ligand bonding), D016/D017 (organic/physical
organic — stereochemistry), D018 (stereochemistry fundamentals), D019
(synthetic methodology), D026/D027 (kinetics/mechanisms), D029 (catalysis
general), D030 (photochemistry — photoredox), D031/D032 (biocatalysis/
chemical biology), D033/D034 (medicinal/pharmaceutical applications),
D046 (computational mechanistic modeling), D047 (cheminformatics —
ligand databases), D049 (green chemistry metrics), D062 (P/S chiral
ligands and auxiliaries), D063 (radical asymmetric reactions), D065
(asymmetric polymerization), D070 (chiral materials), D099 (AI-guided
catalyst discovery).

## 17. Glossary

- **ee (enantiomeric excess):** (R−S)/(R+S) × 100%; measure of enantioselectivity.
- **dr (diastereomeric ratio):** ratio of diastereomeric products.
- **E-value:** selectivity factor for kinetic resolution (Kagan equation).
- **TON/TOF:** turnover number/frequency — catalyst efficiency metrics.
- **Chiral auxiliary:** stoichiometric chiral controller (e.g., Evans oxazolidinone).
- **Chiral ligand:** enantiopure molecule bound to metal catalyst (BINAP, PHOX, etc.).
- **Organocatalyst:** small organic molecule catalyst (proline, thiourea, CPA).
- **Enamine/iminium catalysis:** covalent organocatalysis via enamine or iminium intermediates.
- **DKR/DYKAT:** dynamic kinetic resolution / dynamic kinetic asymmetric transformation.
- **Horeau effect:** amplification/attenuation of ee vs catalyst ee.
- **NLE:** nonlinear effect from catalyst aggregation/speciation.
- **Privileged ligand:** broadly applicable chiral ligand scaffold.
- **KR:** kinetic resolution — selective reaction of one enantiomer.
- **Metallaphotoredox:** dual metal/photoredox catalysis.
- **CPA:** chiral phosphoric acid organocatalyst.
- **ACDC:** asymmetric counteranion-directed catalysis.
- **HAT:** hydrogen atom transfer (in organocatalytic reductions).

## 18. Major equations and quantitative relations

- ee = ([R]−[S])/([R]+[S]) × 100%; PR = (1+ee)/(1−ee).
- ΔΔG‡ = RT ln[(1+ee)/(1−ee)] at temperature T.
- Kagan E-value equation for kinetic resolution.
- Eyring equation for enantioselectivity temperature dependence.
- Michaelis–Menten kinetics for enzymes.
- Nonlinear effect models (Kagan MLn).
- Curtin–Hammett principle for rapidly equilibrating catalyst species.
- Green metrics: E-factor, atom economy, TON/TOF.

## 19. Bibliography and canonical sources

Canonical references (authors/titles; editions unverified):

- Noyori, *Asymmetric Catalysis in Organic Synthesis* (standard text).
- Carey & Sundberg, *Advanced Organic Chemistry* (stereochemistry chapters).
- Jacobsen, Pfaltz, Yamamoto (eds.), *Comprehensive Asymmetric Catalysis*
  (multi-volume reference).
- List & MacMillan reviews on organocatalysis (*JACS*, *Angew. Chem.*).
- Knowles, Noyori, Sharpless Nobel Lectures (2001) — primary sources.
- List & MacMillan Nobel Lectures (2021).
- Reviews in *Chemical Reviews*, *Accounts of Chemical Research*,
  *Nature Catalysis*, *Organic Letters*, *Journal of the American
  Chemical Society*.
- Sigman & Jacobsen reviews on noncovalent interactions in asymmetric
  catalysis.

*End of treatise D064 — draft v0.2. Numerical values marked (unverified)
require literature confirmation before citation.*
