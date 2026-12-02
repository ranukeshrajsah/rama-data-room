---
title: "D019 — Synthetic Organic Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D019_synthetic_organic.md
document_type: document
last_reviewed: 2026-11-24
---
# D019 — Synthetic Organic Chemistry
- Domain ID: D019
- Department: IV — Organic Chemistry
- Version: 0.4
- Created: 2026-11-24
- Authoring agent: specialist D
- Updated: 2026-11-24 (v0.4 expansion pass: added §12a–12b worked examples — linear-vs-convergent yield accounting, atom economy/E-factor calculations, redox-economy audit, telescoping/process-intensification case study, scale-up mass-balance and impurity-budget problem, disconnection-strategy audit, FGI economy, organocatalysis-vs-metal decision framework)
- Status: draft
- Cross-references: D016, D017, D018, D020, D027, D030, D046, D047, D064, D096, D097, D099

## 1. Definition and Scope

Synthetic organic chemistry is the discipline of constructing organic
molecules — from simple feedstocks to complex natural products, drugs,
polymers, and materials — through planned sequences of reactions. It
combines the reactivity knowledge of D016, the mechanistic insight of
D017, and the stereochemical control of D018 into a design science. Core
tasks: retrosynthetic analysis (disconnection-based planning), selection
and optimization of reactions and conditions, protecting-group strategy,
asymmetric synthesis, and modern enabling methods (catalysis, C–H
activation, photochemistry, electrochemistry, flow). This treatise covers
the methodology of synthesis design, catalogs the major named reactions
with mechanisms and stereochemical outcomes, and discusses strategic
principles, total synthesis logic, and frontier enabling technologies.

## 2. History

Early synthesis was empirical: urea (Wöhler, 1828), the first total
synthesis of an "organic" molecule arguably alizarin (Perkin, 1868). The
first landmark total synthesis was William Perkin's mauveine (1856) and
later Robinson's tropinone synthesis (1917) — a stunningly short
biomimetic route that demonstrated retrosynthetic thinking. Robert
Robinson won the Nobel in 1947 for this work. Isolation of natural
products drove synthetic ambition: cholesterol (Woodward, 1951),
strychnine, reserpine. Elias Corey introduced formal retrosynthetic
analysis (Nobel 1990), codifying disconnection logic as a teachable
method. Parallel enabling advances: Grignard reagents (1900),
Wittig olefination (1953), hydroboration (Brown, Nobel 1979), palladium
cross-coupling (Heck, Suzuki, Negishi, Stille, Sonogashira — Nobel 2010),
olefin metathesis (Grubbs, Schrock — Nobel 2005), asymmetric catalysis
(Nobel 2001), photoredox and electrochemical methods (21st century),
and machine-learning-assisted retrosynthesis (2010s–present). Industrial
synthesis (aspirin, penicillin, ibuprofen routes) shaped process
chemistry (D036).

## 3. Synthesis Design Logic

### 3.1 Retrosynthetic analysis

Corey's method: transform the target molecule by logical disconnections —
mentally breaking bonds that could have formed in forward reactions — into
simpler precursors, iterating until commercially available starting
materials (the "synthons"). Each disconnection corresponds to a known
forward reaction or reaction class. Key concepts:

- **Synthons**: the idealized fragments produced by disconnection;
  reagents are chosen as "synthetic equivalents" delivering those synthons.
- **Transform**: the formal operation of a disconnection; e.g., a
  disconnection of an ester to acid + alcohol corresponds to the forward
  Fischer esterification or acyl substitution transform.
- **Strategic bonds**: disconnections chosen to simplify structure,
  exploit symmetry, set stereocenters, or produce readily available
  precursors; C–C bond formations (cross-coupling, aldol, Wittig,
  Grignard additions) are usually strategic.
- **Convergent vs linear synthesis**: convergent routes join advanced
  fragments late (higher overall yield, less material); linear routes
  build sequentially (simpler but lower mass efficiency). Industrial
  synthesis favors convergence and telescoping.
- **Retrosynthetic arrows**: written with the ⇒ symbol; each step is a
  transform choice among alternatives.

### 3.2 Forward-reaction evaluation

For each proposed step the chemist asks: Is the reaction reliable at this
substitution pattern? Is the functional group compatible with other
functionality present (chemoselectivity)? Does it set the required
stereochemistry (see D018)? What protecting groups are needed
(chemoselective vs orthogonal protection)? Is the yield and purification
acceptable? Modern databases (Reaxys, SciFinder) and ML tools (see
§9) assist transform selection.

### 3.3 Protecting groups

Groups that mask reactive functionality to prevent undesired reactions,
removed at the end:

- **Alcohols**: silyl ethers (TBS, TIPS, TBDPS — selective by size/stability),
  benzyl ethers (hydrogenolysis), THP/THF acetals, esters (as acetate —
  silyl vs ester orthogonality), MOM.
- **Amines**: Boc (acid-labile), Cbz (hydrogenolysis), Fmoc (base-labile,
  β-elimination), Ts (acid/base stable, removed by reduction).
- **Carbonyls**: acetals/ketals (ethylenedioxy — acid-labile), enol ethers,
  dithianes (acyl anion equivalents, umpolung).
- **Carboxylic acids**: esters (methyl/ethyl/t-butyl — tBu cleaved by
  acid), silyl esters.
- **Thiol**: disulfides, thioacetals.

An orthogonal protection scheme ensures each group can be removed without
cleaving others. Greener alternatives reduce or eliminate protection
through chemoselective catalysts (e.g., directed C–H activation).

### 3.4 Functional-group interconversion (FGI) and umpolung

FGI transforms one group into another to enable the next step. **Umpolung**
(reversal of polarity) uses reagents like dithiane anions (acyl anion
equivalents), cyanide (cyanohydrin chemistry), or nitroalkanes to invert
normal reactivity patterns — essential for unconventional disconnections.

## 4. Major Reaction Classes in Synthesis

### 4.1 Carbon–carbon bond formations

- **Organometallic additions**: Grignard (RMgX) and organolithium (RLi)
  additions to aldehydes/ketones → secondary/tertiary alcohols;
  organocuprates (Gilman reagents, R₂CuLi) for conjugate (1,4) additions
  to enones and SN2' allylic substitutions.
- **Wittig olefination**: phosphonium ylide + carbonyl → alkene;
  (E/Z) selectivity depends on ylide stability (stabilized ylides → E;
  unstabilized → Z under salt-free conditions); variants: Horner–Wadsworth–
  Emmons (phosphonates, E-selective), Julia olefination, Tebbe/Petasis for
  methylenation.
- **Alkylation of enolates**: LDA-form kinetic enolate → alkyl halide;
  malonate/acetoacetate synthesis for substituted acetic acids/acetoacetic
  acids (double alkylation then hydrolysis/decarboxylation).
- **Aldol condensation**: enolate + carbonyl → β-hydroxy carbonyl;
  crossed aldols require one non-enolizable partner or preformed enolate;
  Knoevenagel (active methylene + aldehyde) gives α,β-unsaturated products.
- **Claisen condensation** and **Dieckmann** (intramolecular) for esters.
- **Michael addition**: enolate/nucleophile 1,4-addition to α,β-unsaturated
  carbonyls; Robinson annulation (Michael + intramolecular aldol) builds
  six-membered rings — classic steroid synthesis logic.
- **Cross-coupling** (Pd-catalyzed): Suzuki–Miyaura (organoboronic acids +
  aryl/vinyl halides — mild, functional-group tolerant); Negishi (organozinc);
  Stille (organotin); Sonogashira (terminal alkyne + aryl halide → enyne);
  Heck (alkene + aryl/vinyl halide → substituted alkene); Hiyama (silicon);
  Kumada (Grignard/Ni or Pd). These are the backbone of modern aromatic and
  heteroaromatic synthesis; mechanism involves oxidative addition,
  transmetalation, migratory insertion, reductive elimination (D013/D067).
- **Olefin metathesis**: Ru/Grubbs catalysts exchange alkylidene fragments
  of alkenes; ring-closing metathesis (RCM) forms rings (macrocycles, natural
  products); cross-metathesis links partners; enyne metathesis makes
  dienes. Nobel 2005 (Grubbs, Schrock, Chauvin).
- **C–H activation**: direct functionalization of unactivated C–H bonds
  via Pd, Ru, Rh, Ir catalysis — bypasses prefunctionalization; key
  strategy for late-stage diversification (D020 examples).

### 4.2 Carbonyl chemistry

- **Nucleophilic additions**: hydride (NaBH₄, LiAlH₄ — chemoselective:
  LAH reduces most carbonyls, esters, acids, nitriles; NaBH₄ only
  aldehydes/ketones typically), Grignard/organolithium, cyanide
  (cyanohydrin), alkoxides (acetals/ketals — protecting group and
  umpolung via dithiane), enolates (aldol/alkylation).
- **Oxidation**: PCC/Swern/DMP oxidize primary alcohols to aldehydes
  (stop before acid); Jones reagent/KMnO₄/CrO₃ to carboxylic acids;
  secondary alcohols → ketones.
- **Reduction**: catalytic hydrogenation, Wolff–Kishner (H₂NNH₂/KOH —
  reduces C=O to CH₂), Clemmensen (Zn-Hg/HCl — acidic conditions).
- **Olefinations**: Wittig family (§4.1); Julia–Kocienski; Peterson;
  Corey–Fuchs (aldehyde → alkyne homologation via dibromoalkene).
- **α-functionalization**: enolate alkylation, halogenation, oxidation
  to 1,2-dicarbonyls.
- **Beckmann rearrangement**: oxime → amide (caprolactam production —
  nylon precursor, industrial significance D036).

### 4.3 Nitrogen chemistry

- **Amination**: reductive amination (carbonyl + amine + NaBH(OAc)₃ or
  NaBH₃CN → amine — robust C–N bond formation); Gabriel synthesis
  (phthalimide alkylation → primary amine); Buchwald–Hartwig
  Pd-catalyzed C–N coupling (aryl halides + amines/amides); Ullmann-type
  copper couplings; Mitsunobu for alcohol → amine with inversion.
- **Diazotization**: ArNH₂ + NaNO₂/HCl → aryl diazonium salt → substitution
  (Cl, Br, CN, OH via CuCN/H₂O), Sandmeyer reactions, Gomberg–Bachmann
  radical arylation, azo coupling (dyes), Balz–Schiemann fluorination.
- **Nitro chemistry**: reduction to amines (H₂/Pd, Sn/HCl); Henry reaction
  (nitroaldol).
- **Azides**: Staudinger reduction (PPh₃ → amine), CuAAC click chemistry
  (Cu(I)-catalyzed azide–alkyne cycloaddition → 1,4-disubstituted
  1,2,3-triazoles — bioorthogonal, D032).

### 4.4 Pericyclic and rearrangement reactions as synthetic tools

- **Diels–Alder**: concerted [4+2] cycloaddition; forms cyclohexene rings
  with up to 4 stereocenters set predictably; endo/exo selectivity;
  intramolecular versions build complex ring systems; hetero-Diels–Alder
  with carbonyls/imines; asymmetric versions with chiral Lewis acids
  (oxazaborolidines, BINOL-Ti).
- **1,3-Dipolar cycloadditions**: azide–alkyne (click), nitrile oxide,
  ozone (1,3-dipole + alkene → isoxazoline), azomethine ylides (pyrrolidines).
- **Cope/Claisen rearrangements**: [3,3]-sigmatropic; Claisen of allyl
  vinyl ethers → γ,δ-unsaturated carbonyls (Ireland–Claisen of silyl
  ketene acetals gives carboxylic acids stereoselectively); aromatic
  Claisen → o-allyl phenols; Johnson–Claisen, Eschenmoser–Claisen variants.
- **Pinacol rearrangement**: vicinal diol + acid → carbonyl with 1,2-shift;
  semipinacol variants.
- **Baeyer–Villiger oxidation**: ketone → ester via peracid; migratory
  aptitude (H > 3° > 2° ≈ phenyl > 1° > methyl).
- **Beckmann, Hofmann, Curtius, Schmidt**: nitrogen-insertion rearrangements
  converting acids/amides to amines with homologation — key for amino acid
  and amine synthesis.

### 4.5 Radical and photoredox methods

- **Radical additions**: Bu₃SnH/AIBN reductions (dehalogenation,
  radical cyclizations — used in complex total syntheses), atom-transfer
  radical addition (ATRA), radical-polar crossover.
- **Photoredox catalysis**: Ru(bpy)₃²⁺/Ir(ppy)₃ excited states do single-
  electron transfer to generate radicals under mild conditions — enables
  C–C couplings, dehalogenations, redox-neutral processes; merges with
  nickel/palladium cross-coupling (dual catalysis). Nobel-adjacent field
  with major industrial interest (D030/D099).
- **Electrochemical synthesis**: anodic/cathodic generation of radicals
  and ions; avoids stoichiometric oxidants/reductants; growing use in
  flow (D097).

## 5. Total Synthesis Methodology

A total synthesis converts a simple precursor to a target in a designed
sequence. Milestone syntheses illustrate strategy:

- **Woodward's strychnine** (1954), **cholesterol** (1951): demonstrated
  that complex natural products were within reach; established cascade and
  annulation logic.
- **Corey's reserpine** (1955), **prostaglandins** (1969+): convergent
  synthesis of highly functionalized targets.
- **Holton's and Nicolaou's taxol** (1994): multiple independent syntheses
  (~30–45 steps, low overall yields typical of such campaigns) showcased
  macrocyclization strategies (ring-closing alkyne metathesis, Julia–Kocienski
  olefination, Yamaguchi macrolactonization).
- **Modern total synthesis** aims for step economy, atom economy, and
  scalability; many targets are approached via C–H activation and
  photoredox cascades.

Key metrics: **step count**, **overall yield** (product of step yields —
e.g., 30 steps at 90% each gives ~4% overall, motivating convergence and
yield improvement), **redox economy** (minimize oxidation-state swings),
**pot/economy**, and **atom economy** (trost's principle: maximize
incorporation of starting materials into product; e.g., addition
reactions have 100% atom economy, substitution with stoichiometric salt
byproducts lower it). Process chemistry (D036) translates lab routes to
manufacturing: telescoping, continuous flow, recycle streams, PAT.

### 5.1 Worked yield and convergence calculations

**Overall yield multiplies.** A 20-step linear synthesis with average
step yield 85% gives 0.85²⁰ ≈ 3.9% overall — for a 1 g target you need
~26 g of starting-material throughput. If three of those steps only
deliver 70% (17 steps at 85%, 3 at 70%): 0.85¹⁷ × 0.7³ ≈ 2.2% overall.
Raising just those three steps to 90% gives 0.85¹⁷ × 0.9³ ≈ 4.6% —
more than doubling the overall yield by fixing three steps. This is
why process chemists obsess over the lowest-yielding steps, not the
average.

**Convergent vs linear — a quantitative comparison.** Target made from
two C₁₀ fragments each built in 8 steps at 85%, then joined in one
80% step: each fragment gives 0.85⁸ ≈ 27% overall; the final step
gives 0.27 × 0.80 ≈ 22% overall yield of target from each fragment —
but only half the material is "wasted" at the junction (both fragments
needed). Linear 16-step route at 85% gives 0.85¹⁶ ≈ 7.4%. Convergence
wins decisively for complex targets — the reason taxol syntheses use
fragment coupling (Holton's approach converges a northern/southern
coupling) rather than linear chains.

**Step economy.** Baran's "step-economy" concept counts the number of
steps from simple starting materials; ideal syntheses approach the
biosynthetic step count. A reaction that forms two bonds in one
operation (e.g., tandem cyclization, domino reactions, cascade
sequences) counts once — modern total synthesis prizes these:
epoxide-opening cascades, Prins cyclizations, and organocascade
reactions collapse what would be 3–5 discrete steps into one pot.
The 2010s saw syntheses of complex alkaloids in <10 steps using
cascades — versus 30+ steps in 1970s approaches for simpler targets.

## 6. Industrial and Process Synthesis

- **Bulk chemicals**: ethylene→polyethylene (D065), methanol carbonylation
  to acetic acid (Monsanto/Cativa processes — homogeneous catalysis),
  hydroformylation (oxo process → aldehydes → alcohols), ammoxidation
  (acrylonitrile), chlor-alkali chain to PVC.
- **Pharmaceuticals**: multi-ton routes for blockbusters; late-stage
  functionalization; continuous manufacturing; regulatory constraints on
  impurities (D034).
- **Fine chemicals**: batch synthesis with high selectivity demands.
- **Green metrics**: E-factor (kg waste per kg product — Sheldon),
  process mass intensity, solvent selection guides (GSK, Pfizer
  solvent-sustainability guides), biocatalysis (D081/D082), and flow
  chemistry (D097).

## 7. Named Reactions — Reference Catalog

This catalog lists the most-used named reactions with type and key
stereochemical notes. For full mechanisms see D016–D018 and reaction
archive files (04_REACTION_ARCHIVE). This is not exhaustive; entries
follow standard textbook treatments.

**Carbonyl/olefination:**
- Aldol addition/condensation — enolate C–C bond; Zimmerman–Traxler
  chair TS controls syn/anti.
- Claisen condensation / Dieckmann — ester enolate acylation; intramolecular
  → cyclic β-keto esters.
- Knoevenagel — active methylene + aldehyde/ketone → α,β-unsaturated;
  mild base, often piperidine.
- Wittig / Horner–Wadsworth–Emmons / Julia — C=O → C=C.
- Corey–Fuchs — aldehyde → terminal alkyne via dibromoalkene.
- Eschenmoser salt / Mannich — iminium electrophile + enol → β-amino
  carbonyl.
- Mukaiyama aldol — silyl enol ether + aldehyde, Lewis acid.

**Pericyclic/rearrangement:**
- Diels–Alder — [4+2]; stereospecific; endo rule (kinetic).
- 1,3-Dipolar cycloaddition — triazoles (click), isoxazolines.
- Cope / Claisen / Ireland–Claisen / Johnson–Claisen — [3,3]; chair TS
  stereocontrol.
- Ene reaction — alkene + enophile with allylic H transfer.
- Pinacol–pinacolone — acid-catalyzed rearrangement.
- Baeyer–Villiger — peracid oxidation of ketones to esters.
- Beckmann — oxime → amide.
- Hofmann / Curtius / Schmidt / Lossen — acyl→amine rearrangements
  (N₂ extrusion where applicable).
- Wagner–Meerwein — carbocation 1,2-shifts.
- Favorskii — α-halo ketone → ester/acid with ring contraction.
- Roskamp, McMurry — carbonyl couplings to alkenes (TiCl₃/LiAlH₄;
  Zn/TiCl₄ low-valent titanium).

**Substitution/amination/coupling:**
- SN1/SN2/E1/E2 — mechanistic labels, see D017.
- Williamson ether synthesis — alkoxide + RX.
- Gabriel — phthalimide alkylation → 1° amine.
- Buchwald–Hartwig — Pd C–N coupling.
- Ullmann — Cu C–N/C–O coupling.
- Suzuki / Negishi / Stille / Sonogashira / Heck / Hiyama / Kumada —
  Pd cross-couplings.
- Olefin metathesis (RCM, cross, enyne) — Ru/Mo catalysts.
- Mitsunobu — PPh₃/DIAD activates alcohol; nucleophile displaces with
  inversion.
- Appel — PPh₃/CCl₄ converts alcohol to chloride.
- Swern/DMP/PCC — alcohol oxidations.
- Wolff–Kishner / Clemmensen — C=O → CH₂ reductions.
- Meerwein–Ponndorf–Verley / Oppenauer — transfer hydrogenation.
- Birch reduction — dissolving-metal aromatic reduction to 1,4-cyclohexadienes.
- Rosenmund — acyl chloride → aldehyde (Pd/BaSO₄ poisoned catalyst).
- Stephen — nitrile → aldehyde via iminium.
- Corey–Winter / Barton–McCombie — deoxygenation (thiocarbonyl + radical).
- Julia–Kocienski — phenyl sulfone → alkene.
- Tebbe / Petasis — methylenation of carbonyls.
- Yamaguchi / Shiina macrolactonization — ester formation for macrolides.
- Stork enamine, Evans auxiliary alkylation, Myers alkylation —
  stereoselective enolate chemistry.
- Sharpless asymmetric epoxidation/dihydroxlation/aminohydroxylation —
  Ti/TBHP or OsO₄ with chiral ligands.
- Noyori asymmetric hydrogenation — Ru/BINAP or Rh/DIPAMP.
- Knowles L-DOPA process — industrial asymmetric hydrogenation.
- Grubbs/Schrock metathesis catalysts.
- CuAAC click — Cu(I) azide–alkyne cycloaddition.
- Petasis borono–Mannich — multicomponent.
- Passerini / Ugi — multicomponent isocyanide reactions.
- Hantzsch dihydropyridine, Biginelli — classical heterocycle syntheses
  (D061).
- Robinson annulation — Michael + aldol → cyclohexenone.
- Friedel–Crafts — alkylation/acylation of arenes (AlCl₃).
- Vilsmeier–Haack — formylation of electron-rich arenes.
- Gattermann–Koch — formylation with CO/HCl.
- Sandmeyer — diazonium → aryl halide/cyanide.
- Gomberg–Bachmann — radical arylation.
- Kolbe electrolysis — carboxylate dimerization.
- Hunsdiecker — silver carboxylate + Br₂ → alkyl bromide (radical).
- Barton decarboxylation — thiohydroxamate ester radical decarboxylation.
- Nef reaction — nitroalkane → carbonyl.
- Strecker — aldehyde + NH₃ + HCN → α-amino nitrile → amino acid.
- Mannich reaction — iminium + enol.
- Pictet–Spengler — β-arylethylamine + aldehyde → tetrahydroisoquinoline.
- Bischler–Napieralski — isoquinoline synthesis.
- Fischer indole — arylhydrazone → indole.
- Skraup — quinoline synthesis.

## 7a. Mechanism Sketches for the Workhorse Reactions

For each entry: the key bond-forming/breaking events and the
stereochemical consequence. Full arrow-pushing conventions are in D016;
energy profiles and LFER diagnostics in D017.

- **Aldol addition (base-catalyzed)**: LDA/alkoxide removes an α-H →
  resonance-stabilized enolate (C- vs O-attack possible; C-attack is
  productive) → enolate carbon attacks a second carbonyl → alkoxide →
  protonation gives β-hydroxy carbonyl. Zimmerman–Traxler chair TS
  predicts syn/anti: (Z)-enolates → syn aldols, (E)-enolates → anti
  aldols (the "Zimmerman–Traxler mnemonic"). Under thermodynamic
  (acid-catalyzed, reversible) conditions the anti product usually
  dominates because it is more stable; kinetic conditions (LDA,
  −78 °C) preserve the TS-derived ratio.
- **Wittig olefination**: ylide carbon attacks carbonyl C → betaine
  (four-center) → oxaphosphetane (four-membered ring) → collapse
  expels Ph₃P=O and forms C=C. Two diastereomeric betaine/oxaphosphetane
  pathways compete; **non-stabilized ylides give Z-alkenes** (cis
  oxaphosphetane favored under salt-free conditions), **stabilized
  ylides (EWG on ylide C, e.g., –CO₂R, –CN) give E-alkenes**. The
  byproduct Ph₃P=O is a strong P=O bond (~540 kJ/mol, driving force).
  HWE variant uses phosphonate-stabilized carbanions → reliably E.
  Schlosser modification (salt-free → then salt) improves Z-selectivity.
- **Grignard addition**: RMgX (carbanion character on C, MgX⁺ counterion)
  attacks carbonyl → magnesium alkoxide → workup → alcohol. For hindered
  ketones the reaction can proceed via single-electron transfer (SET)
  generating radical intermediates — mechanism depends on substrate;
  for aldehydes/most ketones polar addition dominates. Chemoselectivity
  trap: Grignards react with CO₂ (→ carboxylic acids after workup),
  epoxides (ring opening), and protic impurities — rigorous drying is
  essential.
- **Diels–Alder**: concerted [4+2]; HOMO(diene)–LUMO(dienophile) FMO
  gap controls rate — electron-donating groups on diene and
  electron-withdrawing on dienophile accelerate. Suprafacial on both →
  stereospecific (alkene geometry retained: E-dienophile substituents
  → trans-4,5 on cyclohexene). Regiochemistry predicted by FMO
  coefficients; endo rule = secondary orbital interactions → kinetic
  endo product. Intramolecular DA can be highly selective.
- **Ireland–Claisen**: allyl ester → silyl ketene acetal (LDA, TMSCl)
  → [3,3] chair TS → γ,δ-unsaturated carboxylic acid after workup.
  E/Z geometry of the ketene acetal maps onto syn/anti product —
  among the most predictable C–C bond-forming reactions.
- **Suzuki–Miyaura**: Ar–Br + Ar'–B(OH)₂, Pd(0)/phosphine, base.
  Cycle: oxidative addition of ArBr to Pd(0) → transmetalation of
  boronate (base activates boron) → reductive elimination of biaryl.
  Mild conditions, water-tolerant, broad functional-group tolerance —
  the most-used aryl coupling. Side reaction: protodeboronation of
  boronic acids (minimized by slow addition/base choice).
- **Olefin metathesis (Chauvin mechanism)**: Ru alkylidene (=CHR)
  [2+2]-cycloadds with substrate alkene → metallacyclobutane →
  cycloreversion swaps alkylidene fragments → productive metathesis.
  Grubbs 2nd-gen catalyst (NHC-ligated Ru benzylidene) tolerates
  functional groups; RCM forms rings with loss of ethylene gas
  (drives equilibrium); enyne metathesis gives 1,3-dienes.
- **Buchwald–Hartwig amination**: Ar–X + amine, Pd catalyst + bulky
  electron-rich phosphine (e.g., XPhos, BrettPhos) or NHC ligand, strong
  base (NaOtBu). Oxidative addition → amine coordination/deprotonation
  → reductive elimination of C–N. Enabled amination of unactivated
  aryl chlorides and secondary amines — impossible via SNAr.
- **Mitsunobu**: PPh₃ + DIAD activates the alcohol as an
  oxyphosphonium intermediate; nucleophile (carboxylate, phenol,
  phthalimide) attacks with **inversion** — net SN2 on the alcohol
  carbon. Requires acidic nucleophile (pKa <~15); secondary alcohols
  work; primary sometimes give elimination side products.
- **Reductive amination**: carbonyl + amine → iminium/iminium ion
  (with acid catalysis or NaBH(OAc)₃ conditions) → hydride reduction
  → amine. One-pot C–N bond formation robust to water; avoids
  over-alkylation if imine formation is driven (remove water) —
  excess amine or sacrificial scavenger (NaBH(OAc)₃ reduces iminium
  faster than carbonyl).
- **Corey–Fuchs**: aldehyde → dibromoalkene (CBr₄/PPh₃) → alkyne via
  strong base (BuLi or LDA) — homologation R–CHO → R–C≡CH. Two-carbon
  extension used in synthesis of terminal alkynes for Sonogashira.
- **Julia–Kocienski**: aldehyde + phenyl sulfone anion → β-hydroxy
  sulfone → acetylation → reductive elimination (SmI₂) → E-alkene.
  Complementary to Wittig for cases where ylide fails; reliably
  E-selective.
- **Williamson ether**: RO⁻ + R'–X → R–O–R' (SN2). Works for 1° and
  2° halides; fails for 3° (E2 dominates); phenoxide + 1° RX gives
  aryl ethers (phenol alkylation).

## 7b. Worked Retrosynthetic Examples

### Example 1: ethyl (E)-cinnamate from benzaldehyde

Target: Ph–CH=CH–CO₂Et. Disconnection options:
(1) C=C bond → Wittig/HWE transform: Ph–CHO + EtO₂C–CH=P(O)(OEt)₂
(carboethoxymethylene triphenylphosphorane or HWE phosphonate).
(2) The ester → could also come from cinnamic acid + EtOH (Fischer
esterification) or cinnamoyl chloride + EtOH.
Forward route: benzaldehyde + triethyl phosphonoacetate, NaH, then
HWE olefination → ethyl cinnamate, E-selective. Benzaldehyde is
commercial; the phosphonate is commercial; base NaH or KHMDS. One
step, high yield — ideal textbook disconnection.

### Example 2: 3-phenylpropanal (hydrocinnamaldehyde)

Target Ph–CH₂–CH₂–CHO. Disconnections:
- Aldehyde could come from primary alcohol oxidation (PhCH₂CH₂CH₂OH →
  aldehyde via PCC) or from an ester reduction... simplest: the
  three-carbon chain suggests a Grignard homologation logic.
- Disconnect C2–C3 bond (the CH₂ next to CHO): synthon
  PhCH₂CH₂⁻ (benzyl-stabilized carbanion equivalent) + CHO⁺.
  Bn-stabilized carbanions are not directly available → umpolung or
  alternative: disconnect at C1–C2 → PhCH₂⁻ + ⁺CH₂CHO (enolate
  equivalent) → phenylacetaldehyde enolate alkylation? Phenylacetaldehyde
  self-condenses; better route: phenylacetic acid → Arndt–Eistert
  homologation to phenylpropionic acid → reduce to alcohol → oxidize;
  or phenylacetonitrile + CH₂O? 
- Practical route: benzaldehyde → (Grignard PhMgBr) → 1-phenylethanol →
  ... no. Cleanest industrial logic: cinnamaldehyde (PhCH=CHCHO,
  available) → selective hydrogenation of C=C (H₂/Pd or
  diimide) → hydrocinnamaldehyde. One step from a commercial
  precursor — often the "synthesis" is recognizing the obvious
  precursor rather than building from benzene.
- From benzene logic: Friedel–Crafts benzylation of benzene with
  allyl chloride (AlCl₃) → allylbenzene → isomerize/hydroformylation
  (oxo process: Rh-catalyzed addition of CO/H₂ to terminal alkene →
  linear aldehyde) → 3-phenylpropanal directly. This is an
  industrially realistic two-step route showcasing modern
  hydroformylation selectivity (linear:branched ≈ 10–30:1 for terminal
  alkenes, unverified exact).

### Example 3: a ring-forming disconnection (cyclohexene carboxaldehyde)

Target: 3-cyclohexene-1-carboxaldehyde. Diels–Alder disconnection:
the cyclohexene ring ↔ diene + dienophile. The carboxaldehyde suggests
dienophile = acrolein (CH₂=CH–CHO). Diene = 1,3-butadiene (or a
substituted variant). DA of butadiene + acrolein gives 3-cyclohexene-
carboxaldehyde (after considering regiochemistry — acrolein is
unsymmetrical; butadiene + acrolein gives mixture of 3- and 4-substituted
products? For monosubstituted dienophiles with symmetric diene, only
one regioisomer: the substituent ends up at C1 (adjacent to ring
junction)... verify: butadiene + acrolein → 3-cyclohexene-1-carbaldehyde
is the common product). Alternative disconnection: intramolecular
aldol or ring-closing metathesis. The DA route is convergent and
atom-economical.

### Example 4: protecting-group strategy problem

Target: 4-hydroxy-4-phenylbutanoic acid HO–CH(Ph)–CH₂–CH₂–COOH
(simplified). If starting from 4-oxobutanoic acid precursor... a
classic problem: Grignard addition of PhMgBr to a keto-aldehyde or
gamma-ketoester where both C=O groups react. Solution: protect the
acid as t-butyl ester (acid-labile, survives Grignard? tBu ester is
stable to nucleophiles but cleaved by acid — however Grignard needs
dry conditions, tBu ester OK) or as methyl ester, do Grignard on the
ketone, then deprotect. Orthogonal choice: methyl ester survives
basic Grignard workup? Grignard + ester → tertiary alcohol (double
addition) — so the ester MUST be protected or the ketone chemoselectively
reduced (NaBH₄ reduces ketone faster than ester? NaBH₄ doesn't reduce
esters at all — use NaBH₄ to reduce only ketone if ester present —
chemoselective without protection!). The teaching point: exhaust
chemoselective options before reaching for protecting groups.

## 7c. Green Metrics — Worked Calculations

**Atom economy examples** (AE = mass of desired product / mass of all
stoichiometric reactants × 100%):

- **Catalytic hydrogenation**: cyclohexene + H₂ → cyclohexane.
  Reactants C₆H₁₀ (82.14) + H₂ (2.02) = 84.16; product C₆H₁₂ = 84.16.
  AE = 100% — addition reactions are the atom-economy ideal.
- **Wittig methylenation** of cyclohexanone: C₆H₁₀O (98.14) +
  Ph₃P=CH₂ (yields Ph₃P=O 278.25 + CH₂ transferred → product
  methylenecyclohexane C₇H₁₂, 96.17). AE = 96.17/(98.14+276.32)
  ≈ 96.17/374.5 ≈ 26%. Wittig is atom-poor — the phosphorus waste
  dominates. Tebbe/Petasis
  methylenation (dimethyltitanocene-derived carbenoids) helps with
  hindered carbonyls but the titanium reagents are also heavy, so AE
  stays modest (unverified exact; tens of percent). Practical green
  improvements: catalytic methylenation, or accept the waste with
  phosphine oxide recycle.
- **Fischer esterification**: AcOH + EtOH → EtOAc + H₂O.
  (60.05+46.07)/(60.05+46.07) = product 88.11/106.12 → AE ≈ 83%.
  Water is the only waste — decent, improved by removing water
  (Dean–Stark) to drive equilibrium.
- **Aldol condensation** (self-condensation of acetaldehyde to
  crotonaldehyde): 2 C₂H₄O (88.10) → C₄H₆O (70.09) + H₂O (18.02).
  AE = 70.09/88.10 = 79.6%.
- **Williamson ether** (ethanol + MeI → ethyl methyl ether):
  C₂H₆O (46.07) + CH₃I (141.94) → C₃H₈O (60.10) + HI (127.91).
  AE = 60.10/188.01 = 32%. Heavy-atom waste; alternatives:
  Mitsunobu (worse AE but avoids halide) or catalytic etherification.
- **Ibuprofen green route** (BHC process — commonly cited as the
  landmark green-pharma example): isobutylbenzene → Friedel–Crafts
  acylation with acetic anhydride/AlCl₃ → 4-isobutylacetophenone →
  hydrogenation (H₂/Pd) → benzylic alcohol → Pd-catalyzed
  carbonylation with CO → ibuprofen. Three steps, ~99% atom economy,
  vs the classic Boots six-step route (~40% AE, stoichiometric
  reagents, heavy metal waste). Widely cited in green-chemistry
  literature (Sheldon; Anastas & Warner) — verify the exact
  carbonylation step details before citing formally.

**E-factor sanity check**: for the ibuprofen route, E-factor ≈ 5–10
kg waste/kg product (mostly aqueous workup) vs >100 for early
pharma processes — orders of magnitude matter more than the exact
number.

## 7d. Additional Named Reactions and Modern Methods

The §7 catalog covers the classical workhorses. The following reactions
are equally standard in contemporary synthesis; mechanism notes are
brief because the full treatments belong to the mechanism archive (05)
and D016–D018.

**Carbonyl and C–C bond formation:**
- **Evans aldol**: chiral oxazolidinone auxiliary on the propionyl group;
  (Z)-enolate geometry enforced by chelation to the auxiliary carbonyl
  → syn aldol with high dr; auxiliary removed by hydrolysis → syn
  β-hydroxy acid. The benchmark for substrate-control aldol
  stereochemistry.
- **Mukaiyama–Michael**: silyl enol ether + α,β-unsaturated carbonyl
  under Lewis acid → 1,5-dicarbonyl; mild conditions for acid-sensitive
  substrates.
- **Stork enamine alkylation**: enamine of cyclohexanone + RX → α-alkyl
  ketone after hydrolysis; umpolung equivalent (enamine carbon is
  nucleophilic where enolate would be).
- **Michael addition**: enolate/enamine/amine adds 1,4 to enone →
  1,5-dicarbonyl; organocuprates and proline-derived organocatalysts
  give asymmetric versions.
- **Knoevenagel/Doebner variant**: malonic acid + aldehyde → arylidene
  malonic acid → decarboxylation → cinnamic acid — the standard route
  to α,β-unsaturated acids.
- **Roush/Brown allylboration**: allyl-BR₂ adds to aldehydes with high
  diastereoselectivity ( Zimmerman–Traxler-type chair TS with boron
  Lewis acid); chiral versions (Ipc₂BH) give enantioselective homoallyl
  alcohols — among the most reliable acyclic stereocontrol methods.
- **Petasis borono-Mannich**: amine + aldehyde + vinyl/aryl boronic acid
  → allylic/benzylic amines; no preformed imine needed; tolerates
  unprotected alcohols — used in medicinal chemistry (e.g., some
  antiviral and CNS candidates — verify specific examples).
- **Ugi and Passerini multicomponent reactions**: isocyanide-based
  four-/three-component condensations giving α-acylamino amides and
  α-acyloxy amides in one pot; enormous diversity per step; now used
  in diversity-oriented synthesis and DNA-encoded library chemistry
  (D047/D099).

**Pericyclic and rearrangement:**
- **Nazarov cyclization**: pentadienyl cation → cyclopentenone via
  4π electrocyclic closure; predictable relative stereochemistry from
  chair-like TSs; Lewis-acid or Pd-catalyzed variants tolerate
  unactivated dienones.
- **Paternò–Büchi**: carbonyl + alkene → oxetane (photochemical);
  stereospecific on the alkene partner; used to make β-lactam and
  polyol precursors.
- **Oxy-Cope / Claisen rearrangements**: [3,3] with anionic or
  enol-ether acceleration — often used to build medium rings that
  direct aldol/cyclization steps (anionic oxy-Cope is essentially
  irreversible).
- **Eschenmoser–Tanabe fragmentation**: α,β-epoxy ketone tosylhydrazone
  → alkyne + carbonyl via N₂ extrusion; used in synthesis of medium
  rings and polycyclic frameworks.

**Coupling and modern methods:**
- **Chan–Lam coupling**: aryl boronic acid + amine/thiol/alcohol,
  Cu(OAc)₂, air oxidation — complements Buchwald–Hartwig for amides,
  anilines, diaryl ethers.
- **Liebeskind–Srogl coupling**: thioester + boronic acid, Pd/Cu,
  thiophene as thiol scavenger → ketone; decarboxylative variant uses
  carboxylic acids directly.
- **Cadiot–Chodkiewicz**: terminal alkyne + haloalkyne, Cu(I) →
  unsymmetrical diyne; complements Sonogashira for diyne natural
  products (enediynes — D020).
- **Ruthenium-catalyzed transfer hydrogenation**: Noyori-type catalysts
  reduce ketones/imines with isopropanol or formate as H donor —
  industrial asymmetric hydrogenation without H₂ (D064/D036).
- **Photoinduced/electrochemical C–C bond formations**: photoredox
  cross-electrophile coupling and electrochemical Kolbe/decarboxylative
  couplings avoid stoichiometric metals; increasingly used in flow
  (D097) and process chemistry.

## 7e. C–H Activation and Late-Stage Functionalization

Direct C–H functionalization bypasses pre-functionalization steps
(halogenation → coupling) and is the dominant modern strategy for
late-stage editing of complex molecules. Key classes:

- **Directed C–H activation**: a directing group (DG) — amide, pyridine,
  oxazoline, sulfone — coordinates Pd/Rh/Ir and brings the metal to a
  specific C–H bond; cyclopalladation then functionalization (aryl,
  alkenyl, alkynyl, halogen, OR). DG is typically removed afterward —
  a two-step strategy that trades a functionalization step for a DG
  install/remove pair, usually still net-step-economical on complex
  scaffolds.
- **Undirected C(sp³)–H activation**: Rh/Ru-catalyzed borylation,
  Ir-catalyzed borylation (Hartwig–Ir borylation is highly
  regioselective for the least hindered C–H), and Fe-catalyzed
  borylation — the Ir-borylation → Suzuki sequence is now a standard
  tactic for complex fragment coupling.
- **Enzymatic C–H functionalization**: P450 monooxygenases and
  halogenases install OH/Cl at unactivated positions with high
  regio-/stereoselectivity — biocatalytic late-stage functionalization
  of drug candidates (D032/D069/D081).
- **Radical C–H functionalization**: HAT (hydrogen atom transfer) from
  excited-state or metal-oxo species generates carbon radicals that add
  to acceptors — complements polar two-electron pathways for positions
  where polar mechanisms fail.

Worked strategic point: converting a drug candidate's aryl C–H to
Ar–Bpin (Ir-catalyzed borylation, ~0.5–2 mol% [Ir], bis(pinacolato)
diboron, alkane solvent) then Suzuki-coupling with a heteroaryl boronic
acid installs a heterocycle in two steps where the classical route
(nitration → reduction → diazotization → Sandmeyer → boronate →
coupling) takes five. The step-economy gain justifies developing
C–H functionalization methods even when yields are moderate (70–90%).

## 7f. Additional Worked Retrosynthetic Examples

### Example 5: 1-phenylethanol via asymmetric reduction

Target: (R)-1-phenylethanol. Disconnection: the C–O bond of a secondary
alcohol → carbonyl precursor (acetophenone) + hydride source. Options:
(a) NaBH₄ gives racemate — then resolve (wasteful); (b) CBS reduction
(oxazaborolidine catalyst + BH₃) gives (R)-alcohol with high ee —
standard asymmetric reduction; (c) enzymatic reduction (alcohol
dehydrogenase, D081) gives enantiopure product on scale; (d) chiral
auxiliary alkylation route via propionyl → homologation is longer.
Choose CBS for lab scale (1–10 g) or ADH for process scale — the
retrosynthetic question is not "what makes the bond" but "what makes
the stereocenter cheaply and enantioselectively."

### Example 6: 2-phenylacetonitrile → phenylacetic acid route

Target: phenylacetic acid PhCH₂COOH. Disconnection: C–C bond α to acid
→ benzyl nucleophile + cyanide (umpolung logic). Forward: benzyl
bromide + NaCN → PhCH₂CN (SN2, clean) → hydrolysis (H₃O⁺ or enzymatic
nitrilase — green) → PhCH₂COOH. Alternative: Ar–CH₂MgBr + CO₂ gives
the acid directly but requires handling organometallic + CO₂
pressurization; the nitrile route is more robust on scale. A third
option — oxidation of PhCH₃ is unselective; Swern oxidation of
PhCH₂CH₂OH is a detour. This example teaches that the "obvious"
organometallic route isn't always the best process route.

### Example 7: a fused bicyclic target — bicyclo[4.3.0]nonane

Target: hydrindane skeleton (bicyclo[4.3.0]nonane) as in many
steroids/alkaloids. Retrosynthetic options: (a) intramolecular
aldol/Dieckmann to form the second ring onto a cyclopentanone —
convergent and reliable; (b) intramolecular Heck or metathesis (RCM)
onto a cyclopentene — modern catalytic route; (c) [3+2] cycloaddition
(nitrile oxide + alkene → isoxazoline, then reductive N–O cleavage)
— convergent but adds steps. Choose the route by substitution pattern
and functional-group tolerance: RCM is elegant for unsubstituted
skeletons; the aldol route wins when the product needs oxygen
functionality at specific positions.

## 7g. Heterocycle and Peptide Synthesis Toolkits

**Heterocycle construction.** The named reactions of §7 double as
heterocycle syntheses: Fischer indole (aryl hydrazone → indole),
Pictet–Spengler (→ tetrahydroisoquinoline), Bischler–Napieralski
(→ dihydroisoquinoline), Skraup (→ quinoline), Paal–Knorr (1,4-dicarbonyl
+ NH₃ → pyrrole; + primary amine → imidazole), Hantzsch pyridine and
dihydropyridine synthesis, van Leusen imidazole (TosMIC),
Buchwald–Hartwig/Suzuki coupling onto preformed heteroaryl halides
(usually the more reliable route for substituted heterocycles), and
modern C–H functionalization of heteroarenes (Ir-catalyzed borylation
of pyridines, C–H arylation with directing groups). Rule of thumb:
for simple heterocycles use the named cyclization; for complex
substitution patterns use cross-coupling or C–H activation onto a
commercially available heterocycle core.

**Peptide synthesis.** Solid-phase peptide synthesis (SPPS, Merrifield,
1963) builds peptides from C-terminus to N-terminus on a resin;
Fmoc chemistry (base-labile protecting group, piperidine removal)
dominates over Boc (acid-labile) because Fmoc allows milder final
cleavage and real-time monitoring. Key steps per residue: deprotect
Nα-Fmoc → couple activated carboxyl (HBTU/HATU active ester) to resin-
anchored amine → optional side-chain deprotect/reprotect. Stereochemical
risk is racemization at the activated residue — suppressed by additives
(Oxyma, HOAt) and low temperature. For long peptides (>~50 aa),
fragment ligation (native chemical ligation: thioester + N-terminal
Cys) converges correctly folded proteins; for cyclic peptides,
head-to-tail cyclization on resin or solution is standard; for
non-proteinogenic residues, late-stage diversification via C–H
activation is emerging (D032/D064).

**Protecting-group orthogonality in practice.** The three standard
orthogonal sets: (i) silyl ethers (TBS/TIPS) — cleaved by F⁻ or mild
acid; (ii) benzyl-type (Bn, Cbz, PMB) — cleaved by hydrogenolysis;
(iii) acetal/ketal and ester — cleaved by aqueous acid or base
respectively. A molecule with three OH groups can be differentiated by
site-selective protection (primary OH silylates fastest; secondary
needs more forcing conditions; tertiary often unprotectable without
special methods — e.g., Troc for hindered alcohols). Planning the
deprotection order is part of route design, not an afterthought.

## 8. Stereocontrol in Synthesis

Absolute and relative stereochemistry are planned, not hoped for:

- **Substrate control**: existing stereocenters bias new ones (Cram/Felkin–Anh,
  chelation control).
- **Reagent control**: chiral auxiliaries (Evans), chiral ligands on metal
  catalysts, organocatalysts, enzymes.
- **Chiral pool**: enantiopure starting materials.
- **Resolution**: late-stage resolution is wasteful; early resolution or
  asymmetric routes preferred; dynamic kinetic resolution and
  stereoconvergent methods upgrade racemates.
- **Stereospecific reactions** (pericyclic, SN2, syn/anti additions)
  transfer known stereochemistry faithfully — preferred over
  stereoselective reactions when possible.
- **Stereochemical bookkeeping**: assign R/S and E/Z at every step in the
  plan; predict using models; verify by NMR (NOE, coupling constants),
  chiral HPLC, X-ray (D018).

## 8a. Worked Stereochemical Strategy Problems

**(a) Choosing substrate vs reagent control.** For synthesis of
syn-3-hydroxy-2-methylpentanoate fragments (polyketide-like): an
Evans aldol on a chiral auxiliary gives the syn isomer reliably
(reagent/auxiliary control, ~>95:5 dr); a substrate-controlled aldol on
a chiral α-substituted aldehyde gives variable dr depending on the
existing stereocenter (Felkin–Anh vs chelation model must be decided).
When both options exist, auxiliary/catalyst control is preferred for
predictability; substrate control wins when the stereocenter is
"free" (already in the target) and auxiliary removal would waste steps.

**(b) Diastereoselective aldol prediction (Zimmerman–Traxler).** LDA
forms the kinetic (Z)-enolate of a propionyl imide → chair TS with the
aldehyde R group pseudo-equatorial → syn aldol. If the aldehyde is
branched (i-Pr, t-Bu), the TS penalty grows and dr falls; switching to
a boron enolate (Bu₂BOTf/Et₃N) often improves dr because the chair TS
is tighter. Anti-selective aldols use (E)-enolates (Ireland–Claisen
type geometry) or non-Evans auxiliates (oxazolidinethione) that invert
the enolate geometry. The mnemonic "(Z)-enolate → syn, (E)-enolate →
anti" is reliable for chair TSs but fails for acyclic substrates that
prefer boat TSs or for nucleophiles that add via non-Zimmerman–Traxler
pathways — always verify the model against experiment for a new
substrate class.

**(c) Asymmetric induction quantitative check.** A chiral catalyst
gives 90% ee → dr equivalent ~19:1 → ΔΔG‡ ≈ RT ln(19) ≈ 7.3 kJ/mol
(1.75 kcal/mol) at 298 K. To reach 99% ee needs dr ~199:1 → ΔΔG‡ ≈
13 kJ/mol (3.1 kcal/mol). This is why catalyst development focuses on
small energetic advantages: a single additional H-bond or steric
interaction (~4–8 kJ/mol) can move selectivity from 90% to >99% ee —
the energetic budget of a transition state is remarkably small.

**(d) Chiral-pool vs asymmetric catalysis cost analysis.** Starting
from (S)-citronellal or (R)-glycidol (chiral pool) costs the price of
the enantiopure material but gives perfect ee; asymmetric catalysis
costs catalyst + ligand + optimization time but starts from cheap
racemic/achiral feedstocks. At >~10 kg scale asymmetric catalysis
usually wins on cost; below that, chiral pool or resolution can be
cheaper. For a target needing a single stereocenter, evaluate:
(a) is there a cheap enantiopure precursor? (b) can an enzyme resolve
cheaply (lipase KR of a racemic ester — often the cheapest ee upgrade
available)? (c) is asymmetric catalysis mature for this bond type?
The answer determines route, not elegance.

**(e) Epoxide-opening stereochemistry in synthesis.** Trans-diaxial
opening of cyclohexene oxide by nucleophiles gives trans-2-substituted
cyclohexanols predictably; regioselectivity (attack at C1 vs C2) is
controlled by electronics (more substituted carbon is more positive
but more hindered — for cyclohexene oxide attack is usually at C2/C6
equivalent positions symmetric). For chiral epoxides, Payne
rearrangement (base-catalyzed epoxide migration) can move the epoxide
to a less hindered position — a classic tactic for controlling which
OH ends up where in polyol synthesis (D020 carbohydrates).

**(f) Macrolactonization stereochemistry.** Ring-closing esterification
of a hydroxy acid to a macrolide is typically run at high dilution
(0.001–0.01 M) to favor intramolecular over intermolecular reaction;
stereocenters in the chain are usually set before cyclization and are
carried through unchanged if the cyclization conditions are mild
(Yamaguchi/Steglich esterification, Shiina macrolactonization with
MNBA). The ring size determines feasibility: 12–16-membered lactones
form readily; smaller rings need high dilution or template effects;
>18-membered rings are easy entropically but suffer transannular strain.
This is the standard approach in macrolide antibiotic synthesis
(D020) — convergent fragment coupling then late-stage cyclization.

**(g) Scale-up stereochemical audit.** When moving an asymmetric
reaction from mg to kg scale, three stereochemical parameters must be
re-verified: (i) ee may drift with temperature/concentration/
mixing — racemization-prone substrates (α-stereocenters, amines)
need re-checking; (ii) dr can change because TS populations shift
with solvent volume and temperature gradients; (iii) impurity
profiles change — a minor diastereomer that was separable by flash
chromatography may co-elute at scale and require a different
purification (crystallization of the desired diastereomer is often
the scalable answer). The retrosynthetic plan must include a
purification strategy for every stereoisomeric byproduct — design
for separability, not just selectivity.

**(h) Telescoping and intermediate stability.** When two steps are
run without isolating the intermediate (telescoping), the intermediate
must survive the second step's conditions — check stability against
every subsequent reagent, not just the immediate next step. Unstable
intermediates (e.g., α-halo carbonyls, certain enolates, epoxides under
acid) force either protection or a different disconnection. A useful
rule: count the number of "isolable, storable, characterizable"
intermediates in a route — each isolation costs yield, time, and
solvent; routes with fewer isolable intermediates are often more
efficient even if individual steps are lower-yielding.

## 10a. Common Failure Modes and Troubleshooting

The most frequent reasons a "good" literature reaction fails on a new
substrate, and the diagnostic response:

- **Protecting-group incompatibility**: the substrate bears a group
  that the reagent destroys (e.g., free OH quenches Grignard/RLi;
  acetal/ketal dies under Lewis acid; Boc survives base but not
  strong acid; silyl ethers die under fluoride or strong acid). Audit every functional group against every reagent before
  committing to a route.
- **Regioselectivity surprises**: unsymmetrical substrates give
  mixtures where the "obvious" product isn't major — e.g., unsymmetrical
  ketones alkylate on the less hindered α-carbon under kinetic
  conditions but the more substituted carbon under thermodynamic
  conditions; enones give 1,2- vs 1,4-addition depending on
  nucleophile hardness (D016 §6c.4).
- **Air/moisture sensitivity**: organometallics, low-valent metals,
  and some photoredox systems fail without rigorously dried solvents
  and inert atmosphere — the #1 cause of "reaction doesn't work"
  reports; check solvent water content (Karl Fischer) and glovebox/
  Schlenk technique before questioning the chemistry.
- **Temperature control in exothermic steps**: hydrogenation,
  ozonolysis, strong-base deprotonations, and some cross-couplings are
  violently exothermic — at scale, poor heat transfer causes runaway
  or decomposition; use calorimetry (RC1) or dilute/slow-addition
  protocols; this is also a safety requirement (D093).
- **Purification bottlenecks**: a reaction that gives 95% yield but
  inseparable impurities is worse than 80% yield with clean product —
  plan purification (crystallization > chromatography > distillation
  for scalability) at the route-design stage, not after the fact.
- **Reagent quality/stoichiometry**: old or impure reagents (wet
  NaH, oxidized phosphines, aged BuLi) cause subtle failures;
  titrate organometallics before use; store air-sensitive reagents
  properly.
- **Workup losses**: aqueous workups of water-sensitive products
  (silyl enol ethers, boronic esters, some enolates) cause silent
  decomposition — match the workup to the product's stability;
  sometimes a non-aqueous quench (NH₄Cl/MeOH) preserves yield.
- **Stoichiometry vs equivalents**: "1 equiv" assumes quantitative
  reagent; for expensive or unstable reagents use slight excess and
  confirm by assay — under-charging a coupling partner gives low
  conversion that looks like a failed reaction; over-charging an
  expensive reagent wastes material. Track equivalents on a molar
  basis, not mass.

## 9. Computational and Data-Driven Synthesis

- **Computer-assisted retrosynthesis**: expert systems since the 1960s
  (LHASA, Corey's program); modern ML models (segmentation + template
  prediction, reaction-outcome prediction) trained on reaction databases
  (USPTO, Reaxys, Pistachio); tools: ASKCOS, IBM RXN, Molecular
  Transformer, Synthia/Chematica, AiZynthFinder, and others — all
  rapidly evolving; verify current capabilities.
- **Reaction condition prediction**: solvent/base/catalyst recommendation
  from literature analogies (D047).
- **High-throughput experimentation** and self-driving labs accelerate
  condition optimization (D099).
- **Flow chemistry**: enables hazardous/exothermic steps safely,
  telescoping, photochemistry, and continuous manufacturing (D097).

## 10. Safety and Green Synthesis

Synthesis planning includes hazard assessment: energetic materials,
toxic reagents (heavy metals, HF, phosgene equivalents, organotin),
pyrophorics, peroxide formers, and gas evolution. Green chemistry
principles (Anastas & Warner, 12 principles): atom economy, less hazardous
synthesis, safer solvents/auxiliaries, energy efficiency, catalysis over
stoichiometric reagents, degradation design, real-time pollution
prevention. This treatise gives no operational procedures for hazardous
reactions; consult authoritative safety sources (15_SAFETY_AND_TOXICOLOGY,
D093).

## 11. Frontier Research

- **C–H activation** and **late-stage functionalization** of complex
  molecules.
- **Photoredox/electrochemical dual catalysis** expanding redox
  possibilities.
- **Biocatalysis and chemoenzymatic synthesis** (D081–D082).
- **Mechanochemistry** enabling solvent-free reactions (D096).
- **AI-driven autonomous synthesis** from target to execution (D099).
- **Sustainable feedstocks**: bio-based and CO₂-derived building blocks;
  plastic recycling via chemical depolymerization (D049).
- **Total synthesis as mechanistic probe**: complex syntheses test and
  refine mechanism hypotheses.

## 12. Cross-Disciplinary Links

D016–D018 (reactions, physical organic, stereochemistry), D020 (natural
products — synthesis targets and inspiration), D026/D027 (kinetics,
mechanism networks), D029/D030 (catalysis, photochemistry), D036
(process/industrial chemistry), D046/D047 (computation, cheminformatics),
D049 (green chemistry), D064 (asymmetric catalysis), D096/D097/D099
(emerging enabling technologies), D031/D081–D084 (biocatalysis).

## 12a. Additional Worked Examples — Route Metrics, Convergence, and Process Design

### 12a.1 Linear vs convergent synthesis — a fully worked yield comparison

Compare two routes to the same target, both starting from the same
advanced intermediate X (assume X is prepared identically and its cost
is excluded):

- **Linear route**: X → A (80%) → B (75%) → C (70%) → target (85%).
  Overall yield = 0.80 × 0.75 × 0.70 × 0.85 = 0.357 → 35.7%.
  Material throughput: 1 mol target requires 1/0.357 ≈ 2.80 mol of X.
- **Convergent route**: X splits into two fragments.
  Branch 1: X → P (85%) → Q (80%) → fragment F1 (90%) → 0.612 mol
  per mol X consumed on that branch (0.85×0.80×0.90 = 0.612).
  Branch 2: X → R (90%) → fragment F2 (88%) → 0.792 mol per mol X.
  Coupling: F1 + F2 → target (82%), but the coupling consumes F1 and
  F2 in 1:1 ratio, so the branch with the *lower* yield limits:
  0.612 mol F1 per mol X vs 0.792 mol F2 → F1-limiting.
  Overall = 0.612 × 0.82 = 0.502 → 50.2% per mol of X, using excess
  F2 (prepared from additional X — true convergence accounting must
  count total X consumed: if F2 is made from 0.612/0.792 ≈ 0.77 mol X
  extra, total X = 1 + 0.77 = 1.77 mol for 0.502 mol target →
  effective yield per total X = 0.502/1.77 ≈ 28% — *worse* than linear
  unless branches share precursors or F2 is cheaper to make). The
  lesson: convergence pays when (i) branches share early steps,
  (ii) the coupling yield is high, and (iii) fragment costs differ —
  Corey’s synthesis of ginkgolide and most polyketide syntheses exploit
  shared-polypropionate fragments where one branch feeds many targets.
- **Rule of thumb**: linear synthesis loses yield multiplicatively
  (each 80% step on a 10-step route → 0.8¹⁰ ≈ 10.7% overall); convergent
  routes lose it additively along the longest branch plus once at the
  coupling — hence "longest linear sequence" (LLS) is the metric that
  matters for overall yield, not total step count.

### 12a.2 Atom economy and E-factor — worked calculations

Compare two routes to 2-butanol? Use the classic comparison —
synthesis of a terminal alkene:

- **Route A (Wittig)**: cyclohexanone + Ph₃P=CH₂ → methylenecyclohexane
  + Ph₃P=O. Reactant MWs: ketone 98.14 + ylide (Ph₃P=CH₂, MW ~ 278.3
  including PPh₃-derived; the ylide is generated in situ from
  methyltriphenylphosphonium bromide + base — count the full reagent
  burden: Ph₃P⁺CH₃ Br⁻ MW 318.2 + BuLi ~ 58 → ylide equivalents).
  Atom economy on the *idealized* Wittig equation
  (C=O + Ph₃P=CHR → C=CR₂ + Ph₃P=O): for methylenecyclohexane,
  product MW 96.17 / (ketone 98.14 + methylene ylide Ph₃P=CH₂
  ≈ 276.3) ≈ 96.17/374.4 ≈ 25.7% — poor atom economy, though the byproduct
  Ph₃P=O is recyclable to Ph₃P.
- **Route B (elimination)**: 1-bromobutane? For cyclohexanol →
  cyclohexene via POCl₃/pyridine or acid-catalyzed dehydration:
  C₆H₁₁OH → C₆H₁₀ + H₂O. Atom economy = 82.14/(82.14+18.02+reagent)
  ≈ ~82% for the substrate alone — much better. Trade-off: elimination
  gives endocyclic alkene with possible rearrangement; Wittig gives
  exocyclic methylene cleanly. This is the quantitative version of
  "choose the reagent for the product, not the metric" — green metrics
  rank routes but do not choose them (D049).
- **E-factor worked**: a process producing 1 kg product with 5 kg
  solvent + 2 kg reagents/water → E = (5000+2000)/1000 = 7 kg waste/kg
  product. Pharmaceutical industry benchmark: E-factors of 25–100+
  are typical for complex molecules; commodity chemicals aim < 1–5.
  Telescoping (not isolating intermediates) attacks the solvent term —
  each isolated intermediate typically adds 5–20 kg solvent per kg
  product (order-of-magnitude, verify per process).

### 12a.3 Redox-economy audit — counting oxidation-state changes

For a target alcohol from an alkene: hydroboration–oxidation adds
H and OH across C=C in one step. The transformation is formally
redox-neutral overall — one alkene carbon is oxidized (C–H → C–OH)
while the other is reduced (C–H count rises), so no net oxidation-
state swing occurs; it is achieved with BH₃ then H₂O₂/NaOH in two
operations but a single synthetic step. Compare: alkene → halohydrin
→ epoxide → diol (three steps, redox-neutral substitutions + ring
opening) — same product family at 3 steps; or alkene → alkane
(carbon gains H, OS drops by 1 unit per carbon) then re-oxidize to
alcohol — two discrete redox swings, each needing a reagent and a
workup, versus zero for direct hydration. Redox economy (Gaich/Baran concept):
minimize the sum of oxidation-state excursions along the route;
each swing typically costs a reagent, a workup, and yield loss.
Worked audit for a polyketide natural product: ideal biosynthetic
logic uses only C-acylation + ketoreduction + dehydration steps —
oxidation state changes are local and catalytic; a purely synthetic
mimic that instead oxidizes/reduces remote centers pays ~2 extra
steps per swing.

### 12a.4 Telescoping and process intensification — a case study

Telescoping = carrying an intermediate crude stream directly into the
next reaction without isolation. Worked example pattern: Grignard
formation → quench with electrophile in the same pot ("one-pot"
sequential addition). Quantitative benefits: (i) yield — avoids
isolation losses (~5–15% per isolated intermediate for sensitive
compounds); (ii) E-factor — eliminates one extraction/wash cycle,
roughly halving solvent use for that step; (iii) safety — avoids
handling pyrophoric/toxic intermediates (Grignard reagents,
diazomethane, organolithiums). Costs: (i) reagent compatibility —
the first reaction's byproducts must not poison the second (e.g.,
Mg salts, excess base); (ii) selectivity — intermediate impurities
carry through and can react; (iii) process control — temperature
profiles must satisfy both steps. Modern flow chemistry makes
telescoping routine for hazardous/exothermic steps (D096/D099);
batch telescoping remains standard in process R&D for cost. Decision
rule: telescope when intermediate is unstable, toxic, or high-
value-per-gram; isolate when it enables purification of a
diastereomeric mixture or when the next step requires different
solvent/catalyst that the stream can't tolerate.

### 12a.5 Scale-up mass-balance problem

A three-step route to a drug candidate intermediate:
Step 1: 10 kg SM → 7.2 kg intermediate I1 (72%, isolated).
Step 2: I1 → 5.9 kg I2 (82%).
Step 3: I2 → 4.8 kg API-precursor (81%).
- Overall yield = 0.72 × 0.82 × 0.81 = 0.478 → 47.8%.
- To make 1 kg final product need 1/0.478 ≈ 2.09 kg SM.
- Reagent costs (hypothetical but realistic): if step 1 uses 1.5 eq
  of a $500/mol reagent and SM MW 200 g/mol → 10 kg SM = 50 mol →
  75 mol reagent = ~37.5 kg × $500/mol-scale pricing → dominant
  cost driver; step-2 cheap reagents negligible. Conclusion: at
  scale, the *most expensive reagent per mole* in the longest-
  throughput step sets COGS, not the yield — route redesign should
  target the expensive-step reagent first (e.g., catalytic
  hydrogenation vs stoichiometric hydride; biocatalysis where
  enzyme cost < chemical reagent cost).
- Impurity budget: if step 2 carries 3% of a regioisomeric impurity
  that survives to API at 0.5%, and spec is <0.15%, a purge step
  (crystallization rejecting the impurity with 95% efficiency) is
  required — purge factor 0.05× → final 0.025% ✓. Each purge
  typically costs 5–10% yield — priced into the route comparison.

## 12b. Additional Worked Examples — Disconnection Strategy and Reaction Selection

### 12b.1 Strategic disconnection audit — worked example

Target: 4-phenyl-2-butanone? Use ethyl 4-phenylbutanoate synthesis.
Retrosynthetic options:

- **Disconnection A (C–C bond α to carbonyl)**: ester enolate alkylation.
  Target: Ph–CH₂–CH₂–CH₂–CO₂Et. Disconnect the C3–C4 bond (the bond
  two atoms from the carbonyl): synthon = enolate of propionate? The
  enolate carbon must come from an ester: EtO₂C–CH₂–CH₂–CH₂–Ph ←
  EtO₂C–CH₂⁻ + PhCH₂CH₂Br? That alkylates with a primary bromide —
  straightforward SN2 on enolate, high yield (85–95%). Precursor cost:
  phenethyl bromide or tosylate — commodity. Two steps total
  (acetoacetate or direct ester enolate alkylation + workup).
  Issue: ester enolates are less nucleophilic than ketone enolates;
  LDA required (strong, non-nucleophilic base, low T) — standard,
  reliable.
- **Disconnection B (C–C bond at benzylic position)**: disconnect
  Ph–CH₂ bond → ArMgBr + BrCH₂CH₂CO₂Et (Michael-type or direct
  alkylation of Grignard). Grignard + primary alkyl bromide →
  sluggish (Wurtz-type coupling competes); better via cuprate
  (Gilman reagent) — 1,4-addition logic. Two steps but requires
  organometallic handling and the electrophile must be an alkyl
  halide that survives Grignard formation order — usually do
  halide first then add to ester? Grignard adds to ester → tertiary
  alcohol, wrong product. So B requires cuprate chemistry — more
  expensive, moisture-sensitive, but still viable.
- **Decision**: Disconnection A wins — fewer oxidation-state swings,
  cheaper reagents (LDA + alkyl bromide vs organocuprate), no
  cryogenic Grignard handling, and the enolate alkylation is a
  reliable, high-yielding C–C formation (D016 §6). This is the
  standard phenethylation of ester enolates used industrially for
  arylalkyl acid synthesis (verify specific substrate yields).

### 12b.2 Functional-group interconversion economy — worked audit

Sequence to convert a terminal alkyne HC≡C–R into a methyl ketone
R–CO–CH₃ (hydration):

- **Route 1 (Markovnikov hydration)**: Hg(OAc)₂/H₂O then NaBH₄ →
  methyl ketone directly (2 steps). Atom economy: net addition of
  H₂O across the triple bond — all substrate atoms retained; the
  cost is the mercury byproduct stream, not wasted carbon. Toxic Hg reagent — EHS cost high; atom economy decent but
  heavy-metal waste dominates E-factor (Hg must be captured — E-factor
  for Hg-containing streams is effectively infinite unless recycled).
- **Route 2 (hydroboration–oxidation then oxidation)**: BH₃ then
  H₂O₂/NaOH gives *aldehyde* R–CH₂–CHO (anti-Markovnikov) — wrong
  regiochemistry for methyl ketone; converting that aldehyde to the
  methyl ketone would require carbon-chain homologation — a wholly
  different disconnection. Reject on regiochemistry alone.
- **Route 3 (acid-catalyzed hydration)**: H₂SO₄/Hg²⁺ or strong acid —
  same Hg problem; or via enol of methyl ketone — the direct acid
  hydration of terminal alkynes is slow without Hg catalysis
  (unactivated alkynes resist Markovnikov hydration — the vinyl
  cation intermediate is high-energy). Modern alternative:
  Au-catalyzed hydration (less toxic than Hg but still precious
  metal) or Pt-catalyzed (industrial for acetylene → acetaldehyde,
  not terminal alkynes → methyl ketones). For terminal alkyne →
  methyl ketone at scale, the industrial answer is often *isomerization*
  of an internal alkyne or a completely different disconnection
  (e.g., Friedel–Crafts acylation if aromatic, or enolate acylation).
- **Route 4 (redox-economy alternative)**: partial hydrogenation to
  the alkene (Lindlar) does not reach the ketone without a subsequent
  oxidation that regenerates an alkene-level oxidation state — a
  detour with no advantage; vinyl halide routes lead to couplings,
  not hydration.
- **Conclusion**: for this FGI the honest answer is that hydration
  regiochemistry + toxicity constraints push synthesis toward
  *avoiding* the alkyne intermediate entirely — choose a route that
  installs the ketone directly (e.g., Friedel–Crafts acylation,
  enolate acylation with acid chloride, or organocuprate + acyl
  halide for aryl ketones). This illustrates the meta-principle:
  FGI audits should sometimes reject the target functional group's
  standard preparation and redesign the disconnection upstream.

### 12b.3 Organocatalysis vs metal catalysis — a decision framework

Worked comparison for an aldol reaction (acetone + benzaldehyde →
beta-hydroxy ketone):

- **Metal/organometallic route**: LDA enolate of acetone (cryogenic,
  anhydrous) + PhCHO → aldol, ~70–85% yield, dr moderate; workup
  quenches enolate; product isolated. Costs: cryogenics, dry solvent,
  stoichiometric strong base, air/moisture sensitivity.
- **Organocatalytic route**: proline (10 mol%) in DMSO/DMF, RT,
  open to air/moisture → aldol with high dr and ee for chiral
  aldehydes (List–Barbas proline aldol, ~90–99% ee for aromatic
  aldehydes under optimized conditions; verify per substrate).
  Costs: lower catalyst loading but slower reaction (hours–days),
  product may need chromatography to remove catalyst residue.
- **Decision metrics**: (i) ee/dr requirement — if >95% ee needed,
  organocatalysis wins on cost (no metal removal, no ligand cost);
  (ii) throughput — if >100 kg scale, metal-catalyzed or enzyme
  route may win on rate; (iii) EHS — organocatalysis avoids
  pyrophoric/strong bases entirely; (iv) robustness — proline aldol
  fails for enolizable aldehyde donors (self-condensation) — choose
  donor/acceptor pairs accordingly. The framework generalizes:
  enumerate (cost per mol product, ee achievable, EHS burden,
  robustness window) for each candidate and pick the Pareto front —
  rarely a single winner across all four axes.

## 13. Glossary (selected)

- **Retrosynthesis** — disconnection-based planning from target to
  precursors.
- **Synthon** — idealized fragment corresponding to a disconnection.
- **Transform** — formal reaction applied in forward direction.
- **Protecting group** — temporary masking of functionality.
- **FGI** — functional-group interconversion.
- **Umpolung** — polarity reversal.
- **Convergent/linear synthesis** — fragment-joining strategy.
- **Step economy / atom economy / E-factor** — efficiency metrics.
- **Cross-coupling** — Pd-catalyzed C–C/C–N bond formation.
- **Metathesis** — alkene alkylidene exchange.
- **Redox economy** — minimizing oxidation-state changes.

## 14. Major Equations and Metrics

- Overall yield = Π(yi) over steps (multiplicative — motivates convergence).
- Atom economy = (MW product)/(Σ MW reactants) × 100%.
- E-factor = (mass of waste)/(mass of product) — Sheldon.
- ee = (major − minor)/(major + minor) × 100% (D018).
- Curtin–Hammett, Hammond, Woodward–Hoffmann rules apply to selectivity
  (D017/D018).

## 15. Bibliography (selected)

- Corey, E. J. *The Logic of Chemical Synthesis* (1989) — retrosynthesis
  classic.
- Warren, Wyatt, Mattocks, *Organic Synthesis: The Disconnection Approach*.
- Carey & Sundberg, *Advanced Organic Chemistry* Part B.
- Clayden, Greeves, Warren, *Organic Chemistry*, synthesis chapters.
- Nicolaou & Sorensen, *Classics in Total Synthesis I & II* — landmark
  syntheses analyzed.
- Trost, B. M. — atom economy concept papers.
- Anastas & Warner, *Green Chemistry: Theory and Practice* (1998).
- Grubbs, *Olefin Metathesis* handbooks; reviews for cross-coupling.
