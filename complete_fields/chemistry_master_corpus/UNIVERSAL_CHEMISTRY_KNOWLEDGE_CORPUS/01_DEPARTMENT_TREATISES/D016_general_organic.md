---
title: "D016 — General Organic Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D016_general_organic.md
document_type: document
last_reviewed: 2026-11-24
---
# D016 — General Organic Chemistry
- Domain ID: D016
- Department: IV — Organic Chemistry
- Version: 0.4
- Created: 2026-11-24
- Authoring agent: specialist D
- Updated: 2026-11-24 (v0.4 expansion pass: added §11a worked examples — multifunctional electrophile/nucleophile inventory, kinetic-vs-thermodynamic enolate quantitative comparison, full SN1 solvolysis-with-rearrangement mechanism write-up, two-step yield/mass-balance bookkeeping, Curtin–Hammett-style E2 product-distribution problem)
- Status: draft
- Cross-references: D017, D018, D019, D020, D026, D027, D061–D065

## 1. Definition and Scope

General Organic Chemistry is the discipline that treats carbon compounds —
principally those containing C–C and C–H bonds — as the subject of a coherent
systematic science. Organic chemistry shares with inorganic chemistry the same
laws of bonding, thermodynamics, and kinetics, but develops its own
vocabulary, because carbon's tetravalence, catenation (self-chaining), and
readily formed π bonds generate an extraordinary space of stable,
three-dimensionally diverse structures. This treatise covers the unifying
framework: bonding and hybridization, functional-group chemistry,
nomenclature, isomerism, reaction classes, the interplay of structure and
physical properties, and the working tools of the organic chemist.
Mechanistic depth is deferred to D017 (physical organic) and D018–D020;
heterocycle-specific chemistry to D061; organometallic reactivity to D013/D067;
radical intermediates to D063.

## 2. History

The domain has an unusual history because organic chemistry was originally
defined by opposition to "inorganic" matter: until the early 19th century,
compounds obtained from living sources were believed to require a "vital
force" (Berstelius, ~1815; the vitalism doctrine). Friedrich Wöhler's 1828
synthesis of urea, NH₂–CO–NH₂, from ammonium cyanate, (NH₄)OCN, showed that a
biological product could be made from inorganic reagents, though acceptance
was gradual. Auguste Laurent and others formalized the idea. The structural
revolution came with Friedrich August Kekulé's tetravalent carbon and benzene
ring hypothesis (1865), coupled with the concurrent work of Archibald Scott
Couper, and the tetrahedral carbon model attributed to van't Hoff and Le Bel
(1874), which explained optical activity. Emil Fischer's stereochemical work
on sugars, and later organic mechanism studies (Hughes–Ingold, ~1920s;
K. L. Brown; F. G. Ingold), established modern physical organic chemistry.
Total synthesis milestones (R. B. Woodward, Nobel 1965; E. J. Corey,
retrosynthetic analysis, Nobel 1990; K. C. Nicolaou's syntheses of taxol and
others) define the synthetic side (D019). For a scholarly history see
D091.

## 3. Atomic and Molecular Foundations of Organic Structure

### 3.1 Hybridization and geometry

Carbon's valence-shell electrons reorganize into hybrid orbitals whose
symmetry dictates molecular geometry:

- **sp³** (tetravalent saturated carbon): four equivalent orbitals,
  tetrahedral geometry, bond angle ≈109.5°. Examples: methane, alkanes,
  alcohols, ethers, amines. The angle is idealized; real angles vary slightly
  (e.g., H–C–H in CH₄ is 109.47°; strained rings compress or expand).
- **sp²** (trigonal planar): three hybrids at 120° plus one unhybridized p
  orbital forming a π bond. Examples: alkenes, carbonyl compounds (C=O uses
  one σ + one π), carboxylic acids, amides, aromatic rings.
- **sp** (linear): two hybrids at 180° plus two orthogonal p orbitals giving
  two π bonds. Examples: alkynes (C≡C), nitriles (C≡N), carbon dioxide
  (O=C=O), ketenes.
- Other elements commonly encountered: **sp³ N** in amines/ammonium (pyramidal,
  ~107°; inversion is rapid at room temperature in most amines — the barrier
  in NH₃ is ~24 kJ mol⁻¹ (≈5.7 kcal mol⁻¹) (unverified for exact value, see
  references); inverts in picoseconds), **sp² N** in amides and pyridine-type
  systems, **sp³ O** in alcohols/ethers, **sp² O/S** in carbonyls and sulfoxides.

### 3.2 Bonding patterns and functional groups

The carbon skeleton bears "functional groups" — localized bonding patterns
that determine reactivity:

| Class | Representative group | Hybridization of key atom(s) | Typical reactions |
|-------|----------------------|------------------------------|-------------------|
| Alkane | C–H, C–C σ only | sp³ | Radical halogenation (selective at 3°/2°/1° H), combustion, pyrolysis |
| Alkene | C=C | sp² | Addition (electrophilic, radical, pericyclic), oxidation, polymerization |
| Alkyne | C≡C | sp | Addition, deprotonation (terminal, pKa ≈ 25), hydration |
| Aromatic | conjugated ring | sp² | Electrophilic/nucleophilic substitution, metalation |
| Alcohol | C–OH | sp³ | Acid/base, substitution, oxidation, esterification |
| Ether | C–O–C | sp³ | Acidic cleavage (HI/HBr), epoxide ring-opening |
| Aldehyde/ketone | C=O | sp² | Nucleophilic addition, enolate chemistry, reductions |
| Carboxylic acid/derivative | COOH, COOR, COCl, CONR₂ | sp² | Nucleophilic acyl substitution |
| Amine | C–NH₂ | sp³ | Basicity, alkylation, acylation, diazotization |
| Amide | CONR₂ | sp² | Resonance-stabilized; slow hydrolysis |
| Nitrile | C≡N | sp | Hydrolysis to amide/acid, reduction to amine |
| Nitro | –NO₂ | sp² | Reduction to amines, acidic α-H |
| Sulfonic acid/ester | –SO₃H, –SO₂OR | sp³ S | Strong acids, leaving groups (tosylates) |
| Halide | C–X | sp³ | SN1/SN2/E1/E2 depending on substrate |

A functional group is not merely a label: its reactivity derives from the
combination of bond polarity (electronegativity differences), π-bond
polarizability, and steric environment. Sulfur and phosphorus compounds
(sulfoxides, sulfones, phosphines, phosphates) form a large semi-organic
class treated with main-group chemistry (D066).

### 3.3 Bond energies, dipoles, and structure

Representative bond dissociation energies (kJ mol⁻¹, gas phase, approximate,
unverified ordering from standard tables): C–H ~413 (sp³), ~460 (sp²), ~523
(sp); C–C ~348; C=C ~614; C≡C ~839; C–O ~358; C=O ~745; O–H ~463; N–H ~391;
C–F ~485; C–Cl ~339. These values explain selectivity trends: weaker bonds
react preferentially; C–H bonds are strong, so C–H functionalization is
difficult and typically requires radical, metal-catalyzed (C–H activation),
or enzymatic pathways. Bond dipoles add vectorially; molecular dipole
moments are measurable by microwave spectroscopy and Stark-effect methods.

## 4. Isomerism and Structural Classification

### 4.1 Constitutional (structural) isomerism

Compounds with the same molecular formula but different connectivity:
alkane chain branching (butane vs isobutane), position isomerism
(1-butanol vs 2-butanol vs 2-methyl-1-propanol), functional-group isomerism
(ethanol vs dimethyl ether; acetaldehyde vs vinyl alcohol), ring-chain
isomerism (cyclopropane vs propene), and tautomerism — rapid equilibrium
between isomers (keto–enol, imine–enamine, lactam–lactim). Tautomers are not
counted as distinct compounds for nomenclature but dominate reactivity:
keto–enol equilibrium lies heavily toward keto for simple ketones, but is
significant for β-dicarbonyls and phenols.

### 4.2 Stereoisomerism

Stereoisomers share connectivity but differ in spatial arrangement. Full
treatment belongs to D018; general organic chemistry requires: enantiomers
(non-superimposable mirror images, require chirality), diastereomers
(including cis/trans or E/Z alkene isomers and multiple stereocenters), and
conformational isomers (rotamers). Configurational stability varies:
carbon stereocenters are stable; amine inversion is fast; some sulfoxides,
atropisomeric biaryls, and allenes are configurationally stable and
resolvable. For a system with n independent stereocenters the maximum number
of stereoisomers is 2ⁿ (reduced when meso forms or symmetry exists).

### 4.3 IUPAC nomenclature (summary)

Systematic naming identifies the parent chain or ring (longest chain containing
the principal characteristic group), numbers to give the principal group the
lowest locant, then substituents alphabetically, with prefixes di-, tri-, etc.
Prefixes: methyl, ethyl, propyl (branched: isopropyl, sec-butyl, tert-butyl —
common names retained by IUPAC for simple cases). Stereodescriptors: R/S for
stereocenters, E/Z for double bonds, cis/trans retained for certain rings;
racemic mixtures indicated (±) or rac-. Common names persist for many
compounds (acetic acid = ethanoic acid; both IUPAC-acceptable).

## 5. Physical Properties and Structure–Property Relationships

- **Boiling/melting points**: dominated by intermolecular forces. London
  dispersion increases with molar mass and surface area; branching lowers
  boiling points slightly (isobutane bp −11.7 °C vs n-butane −0.5 °C
  (unverified exact)). Hydrogen bonding raises boiling points dramatically
  for alcohols, carboxylic acids (which form dimers), amines. Symmetry raises
  melting points (para-disubstituted benzenes pack well).
- **Solubility**: "like dissolves like" — hydrocarbon portions are
  lipophilic; polar groups confer water solubility up to a limit governed by
  the hydrophobic effect (nonpolar surface area vs polar groups; log P is the
  standard partition-coefficient measure).
- **Acidity/basicity**: O–H > N–H > C–H in acidity; carboxylic acids (pKa
  ≈ 4–5) << phenols (≈10) << alcohols (≈16–18) << alkanes (≈50). Basicity
  order in water: aliphatic amines (conjugate acid pKa ≈ 10–11) > ammonia >
  aniline (≈4.6) > amides (≈ −0.5 to 1). pKa tables are central tools; see
  D017.

### 5.1 Worked structure–property examples

**Boiling-point reasoning.** Predict the order of boiling points for the
C₄H₁₀O isomers: 1-butanol, 2-butanol, tert-butanol, diethyl ether,
isobutanol (2-methyl-1-propanol). Intermolecular-force analysis: the
alcohols hydrogen-bond and boil far above ether (bp ≈ 35 °C) and the
C₄H₁₀ hydrocarbons (bp −0.5 to −12 °C). Among the alcohols, branching
reduces surface contact and weakens dispersion/H-bonding efficiency:
n-butyl-type chains give the highest bp; tert-butanol is the most compact
and lowest-boiling of the butanols (literature bp values: 1-butanol
118 °C, 2-butanol 100 °C, isobutanol 108 °C, tert-butanol 82 °C,
diethyl ether ~35 °C — approximate standard-atmosphere values, verify).
The same reasoning ranks alkanes: n-pentane (36 °C) > isopentane
(28 °C) > neopentane (10 °C). The physical origin is the balance between
dispersion (favors straight chains, larger surface) and H-bonding
(count and geometry of donor/acceptor groups).

**Acidity ladder application.** Rank by aqueous pKa: acetic acid,
phenol, ethanol, acetylene (HC≡CH), water, ammonia (as acid NH₃→NH₂⁻),
acetoacetate, acetone α-H. Order (most acidic first): carboxylic acid
(~4.8) < phenol (~10) ≈ thiol ~10–11 < ammonium ion (~9.3; NH₄⁺ acid)
< water (15.7) < ethanol (~16–18) < ammonia (~38 as acid) < acetylene
(~25 — insert between ethanol and ammonia) < acetone α-H (~19–20) <
acetoacetate (~11). Practical consequence: NaH deprotonates all C–H
acids down to alkanes' level? No — NaH (H₂ pKa ~35) deprotonates acids
with pKa below ~30–35 quantitatively; it does NOT deprotonate methane
or simple unactivated alkanes (pKa >50). LDA (conjugate acid
diisopropylamine pKa ~36 in DMSO; in water the relevant comparison is
the amine pKaH ~11 for the conjugate acid — the operative species in
THF is the amide-like LDA anion) forms kinetic enolates of ketones
(pKa ~19–20) quantitatively because the equilibrium lies far toward
enolate.

**log P intuition.** Octanol–water partition coefficient log P adds ~0.5
per methylene in a homologous series (approximate; actual increments
0.4–0.6) and subtracts for polar groups; caffeine log P ≈ −0.07 (roughly
neutral despite three N-methyls and two carbonyls — verify) vs
n-octanol ≈ 3.0. This is why drug design trades lipophilicity for
solubility — see D033/D034 for ADMET consequences.

### 5.2 Nomenclature worked examples

**Example 1**: name CH₃–CH₂–CH(CH₃)–CH₂–CH₂–OH.
Longest chain containing OH has 5 carbons → pentan-1-ol parent (number
from the OH end so the principal group gets locant 1). Reading from the
OH carbon: C1 = CH₂OH, C2 = CH₂, C3 = CH(CH₃), C4 = CH₂, C5 = CH₃ → the
methyl substituent is at C3: **3-methylpentan-1-ol**. (Numbering from
the other end would give pentan-5-ol, which is disallowed — the
principal group must receive the lowest locant.) The C3 carbon bears
CH₃, H, –CH₂CH₂OH, and –CH₂CH₃ — four different groups — so it is a
stereocenter and the compound exists as a pair of enantiomers (racemate
if unspecified).

**Example 2**: name (CH₃)₂CH–CH₂–COOH → 3-methylbutanoic acid
(isovaleric acid). Acid is senior to alkene/alkyne/alcohol; suffix
–oic acid, chain numbered from carboxyl carbon (C1).

**Example 3**: name an aromatic: 1-bromo-3-nitrobenzene vs
1-bromo-2-nitrobenzene — locants 1,3 vs 1,2; alphabetize bromo before
nitro. For disubstituted benzenes with different substituents, numbering
gives the substituent cited first alphabetically the lower locant.

**Example 4 (ring + functional group)**: menthol = 5-methyl-2-(propan-2-yl)cyclohexan-1-ol
(systematic) with three stereocenters (1R,2S,5R for (−)-menthol) —
illustrates how common names persist even when systematic names exist.
- **Spectroscopy**: ¹H/¹³C NMR, IR, UV–Vis, MS are the routine organic
  characterization suite (D086–D088). Rules of thumb: ¹H NMR chemical shifts
  move downfield with electronegative neighbors and anisotropic effects
  (carbonyls, aromatic rings); coupling constants ³J(H–C–C–H) encode dihedral
  angle via the Karplus relationship, enabling stereochemical assignment.

## 6. Reaction Classes

Organic reactions are classified by the change in connectivity and by
mechanistic type (polar/ionic, radical, pericyclic, organometallic —
D026/D027/D029/D063). The major classes:

1. **Substitution**: SN1/SN2 at sp³ carbon; SNAr at activated aryl halides;
   nucleophilic acyl substitution at carbonyl derivatives; radical
   substitution at C–H.
2. **Addition**: to C=C/C≡C (electrophilic, radical, hydroboration,
   catalytic hydrogenation, pericyclic); to C=O (nucleophilic additions —
   Grignard, hydride, cyanohydrin, acetal formation).
3. **Elimination**: E1, E2, Ei (syn), Hofmann vs Zaitsev orientation;
   competition with substitution controlled by base strength, temperature,
   solvent, substrate structure.
4. **Oxidation–reduction**: alcohol → aldehyde → acid; alkene cleavage
   (ozonolysis, KMnO₄, OsO₄ dihydroxylation); carbonyl reduction; oxidative
   cleavage of glycols.
5. **Condensation**: aldol, Claisen, Knoevenagel, imine/enamine formation,
   Wittig-type olefination (P-ylide, not strictly condensation but grouped
   here as C=C-forming).
6. **Rearrangements**: Wagner–Meerwein (1,2-shifts in carbocations),
   pinacol, benzilic acid, Beckmann, Hofmann, Curtius, Favorskii,
   Cope/Claisen sigmatropic, dienone–phenol.
7. **Pericyclic**: cycloadditions, electrocyclic reactions, sigmatropic
   shifts, ene reactions; selection rules by electron count and conditions —
   detailed in D018/D019 and D030.

A practical organizing principle: most organic reactions are **polar
(ionic) reactions of heteroatom-stabilized intermediates**. The carbonyl
carbon is electrophilic; carbanions and enolates are nucleophilic; the
interplay of inductive/field effects and resonance defines reactivity
patterns treated quantitatively in D017.

### 6.1 Curved-arrow mechanism sketches for the core reaction types

Curved-arrow notation records electron-pair movement: a full arrow
(⟶) tracks an electron pair; mechanistic analysis proceeds by asking
"where does the nucleophile's lone pair go, and where does the leaving
group's electron pair come from?"

- **SN2**: the nucleophile lone pair attacks the electrophilic carbon
  from the side opposite the C–LG bond while the C–LG σ electrons move
  onto the leaving group. Two arrows total; the transition state has
  five groups around carbon (trigonal bipyramid). Rate = k[RX][Nu⁻].
  Stereochemistry: Walden inversion — verified experimentally by
  Walden's 1896 conversion of (−)-malic acid derivatives through
  (±)-chlorosuccinic acid back to (+)-malic acid, the first demonstration
  that substitution could invert configuration.
- **SN1**: two steps. Step 1: C–LG σ electrons depart with the leaving
  group → carbocation (+ charge localized, though resonance-stabilized
  for benzyl/allylic). Step 2: nucleophile lone pair attacks the empty
  p orbital from either face → racemization with slight inversion bias
  (the leaving group partially shields the front face as an ion pair).
  Rate = k[RX] only.
- **E2**: base abstracts the β-H (arrow H→base) as the C–LG σ electrons
  form the C=C π bond (arrow C–LG → LG) — one concerted step, anti
  periplanar geometry required in acyclic systems and enforced in rings.
  Rate = k[RX][Base].
- **E1**: same carbocation as SN1; a β-C–H σ pair forms the π bond and
  the proton is removed by base/solvent.
- **Carbonyl nucleophilic addition (e.g., Grignard + aldehyde)**: the
  nucleophilic carbon of RMgX attacks the carbonyl C (its C–Mg bond
  electrons become a carbanion-like center); the C=O π electrons move
  onto oxygen → alkoxide; workup protonates to alcohol. Four-center
  cyclic transition states are proposed for some reductions (MPV
  mechanism) but Grignard additions proceed through polar/SET manifolds
  debated in the literature — mechanism details in D017.
- **Aldol addition**: base removes an α-H (enolate formation, resonance
  between C and O) → enolate C attacks another carbonyl C →
  β-hydroxy carbonyl after protonation. Under acid catalysis the
  enol attacks an activated (protonated) carbonyl instead.
- **Esterification (Fischer)**: acid protonates carbonyl O → alcohol O
  attacks carbonyl C → tetrahedral intermediate → proton transfers →
  water leaves (C–OH σ electrons go to O⁺, then water deprotonates).
  Equilibrium controlled; excess water/alcohol shifts position.
- **Amide hydrolysis**: addition of water/OH⁻ to the amide C=O →
  tetrahedral intermediate → collapse expels amine (NR₂⁻ is a poor
  leaving group, so acid catalysis is usually required to protonate the
  amine first). This explains the kinetic stability of amides despite
  the thermodynamic favorability of hydrolysis.

## 6a. Aromatic and Heteroaromatic Chemistry

Benzene and its derivatives constitute the most important class of
unsaturated hydrocarbon chemistry. Benzene (C₆H₆) has six π electrons
delocalized over a planar ring — a Hückel 4n+2 aromatic system
(n = 1). Aromaticity confers unusual stability (resonance energy
≈150 kJ mol⁻¹ (unverified for exact figure; commonly cited ~36 kcal/mol)),
equal C–C bond lengths (between single and double), and characteristic
reactions that preserve the ring:

- **Electrophilic aromatic substitution (EAS)**: E⁺ attacks the ring;
  the arenium ion (σ-complex/Wheland intermediate) is a resonance-stabilized
  cyclohexadienyl cation; deprotonation restores aromaticity. Substituents
  direct: electron-donating groups (+M: OH, OR, NR₂, alkyl) are ortho/para
  directors and activate; electron-withdrawing groups (−M: NO₂, CN, COOR,
  SO₃H) are meta directors and deactivate; halogens are deactivating but
  ortho/para directing (−I dominates rate, +M directs position). Key EAS
  reactions: nitration (HNO₃/H₂SO₄ → NO₂⁺), sulfonation (fuming H₂SO₄ or
  SO₃ → –SO₃H; reversible), halogenation (X₂/FeX₃ → X⁺ equivalent),
  Friedel–Crafts alkylation (RX/AlCl₃ — rearrangements common) and
  acylation (RCOCl/AlCl₃ — acylium ion, no rearrangement), Vilsmeier
  formylation, Gattermann–Koch formylation.
- **Nucleophilic aromatic substitution (SNAr)**: requires electron-
  withdrawing groups ortho/para to the leaving group; proceeds via
  Meisenheimer (σ-adduct) anionic intermediate; leaving groups F > Cl > Br
  > I (opposite of SN2, because addition is rate-limiting).
- **Transition-metal-catalyzed C–C coupling on arenes** (Suzuki, Negishi,
  Stille, Heck, Sonogashira — see D019) dominate modern aryl synthesis.

Heteroaromatics — pyridine, pyrrole, furan, thiophene, imidazole, indole,
quinoline, purine — contain ring heteroatoms that change electron density
and directing effects. Pyridine is electron-poor (nucleophilic substitution
at C2/C4, metalation at C3); pyrrole/furan/thiophene are electron-rich
(electrophilic substitution at C2). Indole undergoes electrophilic
substitution at C3 (e.g., Pictet–Spengler precursor chemistry); purines
and pyrimidines form the nucleobase backbone of nucleic acids (D020).

Curved-arrow bookkeeping for EAS: (1) arrow from π bond to electrophile,
forming σ bond and breaking aromaticity into arenium ion; (2) arrow from
C–H bond to restore π bond while E⁺ leaves; (3) base removes the proton.
This three-arrow description is the canonical illustration of the
mechanism-notation convention used throughout the corpus.

## 6b. Worked Problems in Reaction Classification and Prediction

The following problems are worked at the level of a first-year organic
course; they are designed to exercise the classification and prediction
skills that precede the deeper mechanistic treatment in D017–D019.

### 6b.1 SN1 vs SN2 vs E1 vs E2 — a decision procedure

For an alkyl halide reacting with a nucleophile/base, four factors decide
the pathway: (i) substrate structure (primary/secondary/tertiary,
benzylic/allylic), (ii) nucleophile strength and basicity, (iii) solvent
(polity, protic/aprotic), (iv) temperature. Worked examples:

- **(CH₃)₃C–Br + NaOEt in ethanol**: tertiary substrate → carbocation;
  EtO⁻ is a moderate base in a protic solvent → SN1 and E1 compete;
  SN1 product (tert-butyl ethyl ether) is major at low temperature,
  2-methylpropene (E1, Zaitsev) grows with temperature because
  elimination has the larger activation entropy.
- **CH₃CH₂CH₂–Br + NaOEt in ethanol**: primary substrate, moderate
  nucleophile → SN2 product (ethyl propyl ether) dominates; E2 is minor
  because EtO⁻ is not strongly basic. Switching to t-BuOK in t-BuOH (bulky,
  strong base, polar aprotic character) converts the same substrate to
  propene via E2 — a classic illustration that "the same substrate can be
  pushed down different pathways by reagent and solvent choice."
- **(CH₃)₂CH–Br + NaCN in DMSO**: secondary substrate but CN⁻ is a strong,
  relatively non-basic nucleophile in a polar aprotic solvent → SN2
  (isobutyronitrile) major; E2 requires a stronger base.
- **C₆H₅CH₂–Cl + H₂O/acetone**: benzylic substrate → ionization is
  facile (benzyl cation resonance-stabilized) → SN1; rate is ~10⁵ times
  faster than the corresponding saturated primary chloride
  (approximate; verify specific values) because the transition state for
  ionization is delocalized.

The general decision tree: strong bulky base → E2; strong small
nucleophile in polar aprotic solvent → SN2 (primary) or SN2/E2 mixture
(secondary); weak nucleophile in polar protic solvent → SN1/E1 for
secondary–tertiary, SN2 for primary (SN1 is impossible at primary centers
absent rearrangement because primary carbocations are prohibitively
unstable). Note that primary carbocations can form under forcing
conditions or in the gas phase but are rarely productive in solution.

### 6b.2 Electrophilic aromatic substitution — predicting positions and rates

**Problem**: predict the major product and relative rate of nitration of
(a) m-nitrotoluene, (b) p-methylanisole (4-methylanisole), (c)
1,3-dimethoxybenzene.

**Solution**: First rank the ring's overall activation: strongly
activating +M groups (–OCH₃, –OH, –NR₂) > activating alkyl (–CH₃) >
halogen (deactivating but o/p-directing) > meta directors (–NO₂, –CN,
–COOR). Then identify the director combination.

- (a) m-Nitrotoluene: both substituents are meta directors (NO₂ and CH₃
  are both meta directors, and they direct to *different* positions).
  NO₂ dominates the rate (strong deactivation), directing to positions
  2, 4, 6; CH₃ directs to positions 4, 6. Positions 4 and 6 are doubly
  activated (both directors agree) → nitration occurs mainly at C4/C6.
  Because the ring is deactivated overall, conditions must be harsher
  (mixed acid, higher temperature) than for benzene.
- (b) p-Methylanisole: –OCH₃ is a strong activator and o/p director;
  –CH₃ is also o/p. Positions ortho to OCH₃ (which are meta to CH₃) are
  the most activated sites → major product is 2-nitro-4-methylanisole
  (or the equivalent numbering). The ring is far more reactive than
  benzene — nitration may require diluted acid and low temperature to
  avoid polynitration.
- (c) 1,3-Dimethoxybenzene: both OMe groups direct to C2 (between them,
  ortho to both) and C4/C6. C2 is doubly ortho-activated but is sterically
  hindered between two OMe groups; in practice C4/C6 substitution
  dominates unless conditions are mild — a steric vs electronic
  competition case worth remembering.

**Rate check**: relative rates of nitration in mixed acid at ~25 °C
(approximate literature values, order-of-magnitude only — verify):
benzene 1, toluene ~20–25, anisole ~10⁵–10⁶, phenol very fast (often
oxidizes), nitrobenzene ~10⁻⁵. These span ten orders of magnitude — the
largest single-variable rate control in elementary organic chemistry.

### 6b.3 Keto–enol equilibrium — a quantitative example

Acetone keto–enol equilibrium lies far to the keto side:
CH₃–CO–CH₃ ⇌ CH₂=C(OH)–CH₃, K ≈ [enol]/[keto] ≈ 10⁻⁸–10⁻⁹ in water
(approximate; gas-phase enol content is ~10⁻⁶–10⁻⁷, and polar protic
solvents suppress enol further — verify exact figures for conditions).
For acetylacetone (2,4-pentanedione), intramolecular H-bonding of the
enol form plus conjugation stabilizes the enol: K_enol ≈ 0.2–0.3 in
water and >0.8 in nonpolar solvents — the enol tautomer is the *major*
species in neat acetylacetone. This is why β-dicarbonyl compounds alkylate
at carbon: the enolate formed by deprotonation is resonance-stabilized
between two oxygens (pKa ~9–11, vs acetone ~19–20 — a ten-order-of-magnitude
acidity enhancement from a second carbonyl).

The lesson generalizes: **tautomeric position matters less than which
tautomer reacts**. Phenol exists overwhelmingly as the aromatic keto
form (cyclohexadienone tautomer is disfavored by ~80 kJ/mol of lost
aromaticity), yet it reacts through its enol-like aromatic form with
electrophiles — the stable tautomer is also the nucleophilic one.

### 6b.4 Oxidation-state bookkeeping and redox balancing

Assign oxidation state to each carbon: bonds to more electronegative
atoms (O, N, halogens) count +1 each; bonds to less electronegative
atoms (C, H) count −1.

- Ethanol CH₃CH₂OH: C1 (CH₂OH) = −1 (two C–H: −2; C–C: 0; C–O: +1;
  O–H bond belongs to O) → actually compute carefully: for the carbon
  bonded to O, the C–O bond contributes +1; two C–H contribute −2; the
  C–C bond contributes 0 → OS = −1. The methyl carbon: three C–H
  (−3), one C–C (0) → −3. Average = −2, consistent with ethanol being
  less oxidized than acetaldehyde.
- Acetaldehyde CH₃CHO: methyl C = −3; carbonyl C: C–H (−1), C–C (0),
  C=O counts twice (+2) → +1. Average −1.
- Acetic acid CH₃COOH: methyl C = −3; carboxyl C: C–C 0, C=O +2, C–O +1 → +3.
  Average 0. (Check: fully oxidized carbon is +4 = CO₂; acetic acid
  average 0 sits between acetaldehyde −1 and CO₂ +4.)

**Balancing a redox equation** (chapter exercise level): oxidation of
ethanol to acetic acid by dichromate in acid:
3 CH₃CH₂OH + 2 Cr₂O₇²⁻ + 16 H⁺ → 3 CH₃COOH + 4 Cr³⁺ + 11 H₂O.
Balance check: C 6=6; H: left 3×6+16 = 34, right 3×4+11×2 = 34; O:
left 3×1+2×7 = 17, right 3×2+11 = 17; Cr 4=4. Charge: left
2×(−2)+16 = +12, right 4×(+3) = +12. ✓ This
three-carbon/ two-dichromate stoichiometry is the standard analytical
result — the same bookkeeping underlies breathalyzer and blood-alcohol
oxidation assays.

### 6b.5 Counting stereoisomers and assigning descriptors — combined problem

**Problem**: how many stereoisomers exist for 2,3,4-trihydroxyglutaric acid
(HOOC–CHOH–CHOH–CHOH–COOH), and which are meso?

**Solution**: three stereocenters → maximum 2³ = 8. By the symmetry of
the molecule (identical ends), pairs of configurations are equivalent by
C₂ rotation/reversal: label configurations by the pattern of R/S. The
palindromic sequences (R,S,R) and (S,R,S) are identical to their
reversed-and-inverted partners; because the two ends are identical,
(R,S,R) ≡ its mirror under relabeling... The rigorous count: 8 raw
configurations collapse to 4 distinct stereoisomers: one pair of
enantiomers (all-same RRR/SSS), one pair (RSS/SRR), and two meso forms
(RSR ≡ SRS? — must be checked). Standard textbook result for
2,3,4-trihydroxyglutaric acid: 4 stereoisomers — two enantiomeric pairs
plus... (verify against Eliel & Wilen tabulations before quoting in
assessment contexts; the counting exercise itself is the point). The
methodology — enumerate, test each candidate for an internal mirror
plane or inversion center, and quotient by molecular symmetry — is what
must be mastered; exact counts for symmetric molecules are error-prone
and should always be verified.

## 6c. Additional Mechanism Case Studies

The core reaction classes of §6 and §6.1 are sketched there. This section
adds mechanism walkthroughs for the classes most often under-taught in
first-year courses: pericyclic reactions, neighboring-group participation,
protecting-group chemistry, and organometallic addition chemistry. Each
example gives the arrow-pushing logic, the key intermediate, and the
predictive consequence.

### 6c.1 The Diels–Alder reaction (cycloaddition case study)

The Diels–Alder reaction is the canonical [4+2] cycloaddition: a conjugated
diene (4 π electrons) and a dienophile (typically an alkene bearing
electron-withdrawing groups, 2 π electrons) combine in a single concerted
step to a cyclohexene. Worked example: cyclopentadiene + maleic anhydride
→ cis-5-norbornene-2,3-dicarboxylic anhydride (the classic endo adduct).

Arrow bookkeeping: (1) diene C1–C4 π bonds reorganize: the terminal π
bonds form two new σ bonds to the dienophile carbons while the dienophile
π bond becomes a C=C inside the ring; (2) the result is a new six-membered
ring fused/bridged to whatever skeletons the partners carried. Because
the step is concerted, stereochemistry is preserved: substituents that
are cis on the dienophile remain cis in the product (suprafacial
addition on both components), and (E,E)-1,4-disubstituted dienes give
specific relative configurations. Regiochemistry for unsymmetrical
partners is predicted by FMO coefficients (HOMO of diene vs LUMO of
dienophile for normal-electron-demand DA; reversed for electron-rich
dienophiles with electron-poor dienes — inverse-electron-demand DA).

Quantitative context: typical DA reactions are exothermic by
~80–150 kJ mol⁻¹ (two C–C σ bonds formed at the cost of two π bonds;
verify per substrate pair) and often proceed without catalyst at room
temperature or below; Lewis acids (AlCl₃, BF₃·OEt₂) accelerate by
lowering the LUMO of the dienophile. The endo rule — secondary orbital
overlap favors the endo transition state where electron-withdrawing
substituents lie under the diene π system — is kinetic, not thermodynamic;
endoadducts often isomerize to exo on heating.

### 6c.2 Neighboring-group participation and anchimeric assistance

A neighboring group can accelerate substitution by forming a cyclic
intermediate before the external nucleophile arrives. Worked example:
hydrolysis of 2-bromoethyl derivatives bearing a neighboring carboxylate
or amine. The classic demonstration is the solvolysis rate ordering
β-amino/β-hydroxy halides vs simple alkyl halides: β-haloethylamine
derivatives solvolyze orders of magnitude faster than ethyl halides
because the neighboring N (or O) lone pair displaces Br⁻ intramolecularly
to give a three-membered aziridinium (or oxonium) ion, which is then
opened by solvent. The product retains configuration at the attacked
carbon when ring opening is backside — double inversion nets retention.
This is the microscopic basis of "neighboring-group effects" long used
to explain anomalous retention in carbohydrate and steroid chemistry.

Curved arrows: (1) neighbor lone pair → C–Br σ* (intramolecular SN2,
inversion at that carbon); (2) external nucleophile attacks the cyclic
cation from the face opposite the bridging group → second inversion or
attack at the less-hindered carbon. The diagnostic consequence: if a
substitution gives net retention or rearranged regiochemistry relative
to a simple SN2 prediction, suspect participation — and the same logic
explains neighboring acetate participation in glycosylation chemistry
(D020/D032).

### 6c.3 Acetal/ketal protection and carbonyl masking

Carbonyls are masked as acetals (from aldehydes) or ketals (from ketones)
with two equivalents of an alcohol under acid catalysis:

R₂C=O + 2 R′OH ⇌ R₂C(OR′)₂ + H₂O.

The mechanism runs through a hemiacetal: protonated carbonyl → alcohol
O attacks → proton transfers → loss of water gives an oxocarbenium ion
→ second alcohol attacks → deprotonation. The driving force for full
ketal formation is removal of water (Dean–Stark trap or orthoester
exchange); the reverse (hydrolysis) is acid-catalyzed and facile in
water. Practical use: aldehydes/ketones are incompatible with strong
bases, hydrides, and many organometallics, so they are protected as
dimethyl acetals (MeOH, acid) or cyclic acetals (ethylene glycol →
1,3-dioxolanes, which are more robust). Selectivity point: ketals are
stable to base, nucleophiles, and reductants but cleave in aqueous acid
or Lewis acids — the standard orthogonal pair to silyl ethers (D019 §3.3).

### 6c.4 Organometallic additions and umpolung

Grignard (RMgX) and organolithium (RLi) reagents add to carbonyls by
polar mechanisms: the carbon of R–M is nucleophilic because carbon is
more electronegative than Mg/Li; the C–M σ electrons attack carbonyl
carbon, C=O π electrons go to O, giving an alkoxide that is protonated
on workup. Scope limits that every student must internalize: (i) the
reagent also adds to its own formation's precursor — water and alcohols
quench it (RMgX + H₂O → RH + Mg(OH)X); (ii) with esters and acid
chlorides, two additions occur → tertiary alcohols after workup
(mechanism: first addition gives a tetrahedral intermediate that
collapses to a ketone, which undergoes a second addition); (iii) with
amide derivatives, addition usually stops at the tetrahedral stage or
gives aldehydes after careful workup (Weinreb amides are the standard
"stop at aldehyde" reagent because the chelated intermediate resists
collapse). α,β-Unsaturated carbonyls present a chemoselectivity problem:
1,2-addition (to C=O) dominates with hard nucleophiles (RMgX, RLi,
NaBH₄) while 1,4-addition (conjugate, to C=C) dominates with soft
cuprates (R₂CuLi) — rationalized by HSAB and FMO coefficients.

Umpolung — polarity reversal — is the synthetic trick that lets an
acyl carbon become nucleophilic: cyanide-catalyzed benzoin condensation
proceeds because CN⁻ adds to benzaldehyde, generating a cyanohydrin
anion whose carbon is nucleophilic (the negative charge is delocalized
onto N). Two such units couple to benzoin after CN⁻ departure. The same
logic underlies thiazolium-catalyzed umpolung (N-heterocyclic carbene
catalysis, D029/D063) used in modern acyl-anion equivalents.

### 6c.5 Radical halogenation selectivity — quantitative sketch

Free-radical chlorination of methane is unselective (statistical ~1:3.9:5.2
for 1°:2°:3° C–H at low conversion); bromination is highly selective
(≈1:80:1600) because the H-abstraction step is endothermic and its
transition state is product-like (Hammond), so the weaker C–H bond
(3° < 2° < 1° in BDE) is cleaved preferentially. Fluorination is violently
unselective and often explosive (very exothermic chain); iodination is
unfavorable (endothermic propagation). This reactivity–selectivity
compensation is one of the cleanest illustrations of Hammond's
postulate at the introductory level and is developed quantitatively in
D017 §6.3.

### 6c.6 Rearrangements worth memorizing at this level

- **Wagner–Meerwein**: 1,2-alkyl/aryl shift to an adjacent carbocation;
  migratory aptitude H > phenyl > 3° alkyl > 2° alkyl > 1° alkyl > methyl.
  Driven by conversion of a less-stable cation into a more stable one
  (or relief of ring strain). Curved arrows: migrating C–C σ bond →
  empty p orbital of neighboring cation.
- **Pinacol rearrangement**: vicinal diol + acid → protonate one OH →
  water leaves → 1,2-shift → oxocarbenium → deprotonation gives a
  ketone/aldehyde. Migratory aptitude again selects which group moves;
  semipinacol variants use a β-leaving group instead of water.
- **Beckmann rearrangement**: oxime → amide under acid (PCl₅, H₂SO₄,
  or modern reagents); the group anti to the oxime OH migrates as water
  leaves. Industrial relevance: cyclohexanone oxime → caprolactam →
  nylon-6 (D036).
- **Hofmann/Curtius/Lossen/Schmidt**: the "nitrogen-loss" rearrangement
  family converting carbonyl derivatives to amines with one-carbon
  homologous loss patterns; Curtius (acyl azide → isocyanate → amine)
  and Schmidt (hydrazoic acid + acid → amine with loss of N₂) are the
  most used. Each proceeds through an isocyanate/nitrene-like
  intermediate; stereochemistry at the migrating carbon is retained.

## 6d. Quantitative Structure–Reactivity Problems

**Problem 1 — SN2 rate and nucleophile concentration.** A secondary
bromide undergoes SN2 with rate constant k₂ = 1.2 × 10⁻⁴ M⁻¹ s⁻¹ with
NaOEt in ethanol at 55 °C (illustrative value). With [RX] = 0.10 M and
[NaOEt] = 0.20 M, the initial rate is
rate = k[RX][Nu] = (1.2×10⁻⁴)(0.10)(0.20) = 2.4 × 10⁻⁶ M s⁻¹.
Doubling [NaOEt] doubles the rate — second-order behavior is directly
testable by initial-rates experiments (D026).

**Problem 2 — equilibrium position for ester hydrolysis.** For
CH₃COOCH₂CH₃ + H₂O ⇌ CH₃COOH + CH₃CH₂OH, K ≈ 0.1–0.3 under standard
conditions (ester hydrolysis is mildly unfavorable at standard state
because water is solvent — the effective equilibrium is shifted by
large water excess; verify per conditions). With 1.0 M ester initially
in water (~55.5 M), Q after partial hydrolysis... practical point:
saponification with NaOH is driven to completion because the carboxylate
product is resonance-stabilized and essentially non-acidic (pKa of
conjugate acid ~4–5 vs water 15.7), removing the reverse reaction —
Le Chatelier applied to an acid–base equilibrium. The balanced net
ionic equation is RCOOR′ + OH⁻ → RCOO⁻ + R′OH.

**Problem 3 — predicting regioselectivity of E2.** For 2-bromo-2-methylbutane
+ ethoxide, two β-H sets exist: three equivalent methyl H's (→ less
substituted 2-methyl-2-butene... actually elimination toward C1 gives
2-methylbut-1-ene? — careful bookkeeping: substrate (CH₃)₂C(Br)–CH₂–CH₃;
β-H on the two methyls give 2-methyl-2-butene? No: removal of a methyl
β-H forms CH₂=C(CH₃)–CH₂CH₃ = 2-ethyl? The product is
2-methylbut-1-ene? Correct product: (CH₃)₂C=CHCH₃ is 2-methyl-2-butene
from β-H on the ethyl side; elimination from a methyl gives
CH₂=C(CH₃)CH₂CH₃ = 2-ethylprop-1-ene ≡ 2-methyl-1-butene. Zaitsev
product is the more substituted 2-methyl-2-butene (trisubstituted C=C);
Hofmann product is 2-methyl-1-butene (disubstituted). With small strong
base (EtO⁻) Zaitsev dominates (~4:1, approximate); with bulky t-BuOK the
ratio inverts toward Hofmann (~1:3, approximate — verify per solvent).

**Problem 4 — acidity ordering with numbers.** Given pKa values (water,
~25 °C, approximate): HCl −7 (strong), acetic acid 4.76, phenol 10.0,
enol of acetylacetone ~9–10 (central), water 15.7, ethanol 15.9,
acetylene 25, ammonia 38, methane ~50. Which reagent deprotonates
phenol quantitatively but not water? NaOH: phenolate pKaH = 10.0,
generated base OH⁻ has conjugate acid water pKa 15.7 → K = 10^(15.7−10.0)
= 10^5.7 ≈ 5×10⁵, quantitative; but OH⁻ does not deprotonate ethanol
(K = 10^(15.7−15.9) ≈ 0.6 — unfavorable). NaH (H₂ pKa ~35) deprotonates
ethanol quantitatively (K ~ 10^19) but not acetylene quantitatively
(K ~ 10^10 — actually still quantitative! boundary case); LDA is needed
for clean kinetic enolate formation where thermodynamic enolate would
be over-deprotonated. This ladder is the working tool for choosing
bases — always compute K = 10^(pKa(conj acid of base) − pKa(substrate)).

**Problem 5 — Markovnikov addition bookkeeping.** Propene + HBr →
2-bromopropane via carbocation: proton adds to C1 (terminal) giving the
more stable secondary carbocation at C2, then Br⁻ attacks C2. The
alternative primary carbocation would give 1-bromopropane (~minor).
With peroxides, radical addition inverts orientation → 1-bromopropane
(Kharasch effect, anti-Markovnikov). This is the standard example of
how mechanism — not thermodynamics alone — selects product.

**Problem 6 — combining substitution and elimination statistics.** For a
primary halide + strong base in polar aprotic solvent, SN2 dominates
because E2 requires anti-periplanar β-H access and has a higher barrier
for primary substrates (more substituted alkene product is possible but
the C–H bond broken is stronger per BDE). For secondary halides with
strong base at high temperature, E2 can dominate because the alkene
product is thermodynamically stable and the reaction gains entropy
(two molecules → one + small molecule HX; ΔS > 0). Temperature dependence
of SN/E ratios follows ΔΔG‡ — quantitative treatment in D026/D017.

## 7. Thermodynamics of Organic Reactions

Standard-state free energies (ΔG° = ΔH° − TΔS°) govern equilibrium. Key
drivers: formation of strong σ bonds (C=O, C–O) at the expense of weaker
ones (C–H, C=C); release of small stable molecules (H₂O, CO₂, N₂) as gas or
crystalline precipitate; aromatic stabilization (benzene resonance energy
≈150 kJ mol⁻¹ (unverified for exact figure; commonly cited ~36 kcal mol⁻¹)).
Condensations are entropy-driven when they release water; cyclizations are
entropy-favored for 5- and 6-membered rings. Oxidation states: assign
oxidation number to carbon by heteroatom bonds; CH₄ is −4, CH₃OH −2,
HCHO 0, CO₂ +4 — a useful bookkeeping tool (full thermochemistry in D004/D005).

### 7.1 Worked thermodynamic examples

**Aldol condensation vs addition.** For acetaldehyde self-condensation:
2 CH₃CHO → CH₃CH(OH)CH₂CHO (aldol) then → CH₃CH=CHCHO + H₂O
(crotonaldehyde). The dehydration step releases a small molecule (water),
gaining translational entropy (ΔS° > 0) and forming a conjugated
C=C–C=O system (~15 kJ/mol extra stabilization from conjugation —
approximate, unverified); dehydration is therefore driven even when the
hydroxy-aldehyde is enthalpically fine. By contrast, the initial aldol
addition creates a C–C σ bond at the cost of a C=O π bond — the net
equilibrium for simple aldehydes lies modestly to the right (K ~ 10⁻²–10¹
depending on concentration; verify for specific conditions), which is why
aldol reactions typically require excess carbonyl partner or removal of
product.

**Equilibrium position from ΔG°.** For a generic reaction with
ΔG° = −17.1 kJ/mol at 298 K, K = exp(−ΔG°/RT) = exp(17100/(8.314×298))
≈ exp(6.9) ≈ 10³. Equivalently, each 5.71 kJ/mol of ΔG° changes K by one
decade at 298 K — a quick mental rule for judging whether a reaction
"goes to completion." Conversely an endergonic step of +11.4 kJ/mol
corresponds to K ≈ 0.01 (1% conversion at standard state) unless product
is removed.

**Ring-size and entropy.** Intramolecular reactions gain entropy by
avoiding the translational loss of a bimolecular collision: effective
molarities for 5- and 6-membered ring closures are ~10⁸–10¹⁰ M — an
effective concentration that makes even mildly endergonic cyclizations
fast. This is the quantitative basis for "5- and 6-membered rings form
easily" in synthesis (D019).

## 7a. Conformational Energetics and Additional Quantitative Problems

**Cyclohexane axial/equatorial bookkeeping.** In chair cyclohexane each
carbon carries one axial and one equatorial substituent; ring flip
interconverts them. A substituent's axial position suffers 1,3-diaxial
strain: for methylcyclohexane the axial conformer lies ~7.5 kJ/mol
(≈1.8 kcal/mol) above equatorial, giving an equilibrium ratio
K = exp(7500/(8.314×298)) ≈ exp(3.03) ≈ 20:1 equatorial:axial at 298 K.
The strain budget is additive per substituent (ethyl ≈ methyl + ~1 kJ;
isopropyl ≈ methyl + ~2 kJ; tert-butyl essentially locks the ring
with the t-Bu equatorial — the basis of the "conformationally locked"
scaffolds used in synthesis). Trans-1,2-disubstituted cyclohexanes with
identical groups have one diequatorial and one diaxial chair (diequatorial
strongly favored); cis-1,2 must be a/e in either chair → smaller
penalty. For 1,4-disubstitution the pattern inverts: trans-1,4 can be
diequatorial, cis-1,4 is a/e. These rules let one predict the major
conformer — and hence the face selectivity of attack — for substituted
rings; detailed treatment is in D018 §3.4.

**Hofmann vs Zaitsev — a thermodynamic check.** Hofmann elimination with
t-BuOK gives the less substituted alkene as kinetic product, but if the
reaction is run under equilibrating conditions (e.g., strong acid,
high temperature, or a reversible E1 manifold), the more substituted
(Zaitsev) alkene dominates because alkene stability increases ~per alkyl
substitution on the double bond by roughly 10–15 kJ/mol for the first
few substitutions (hyperconjugation; approximate values — verify per
pair). The product-ratio criterion is therefore the classic test of
kinetic vs thermodynamic control: change conditions that allow
reversibility and watch the product ratio drift toward the thermodynamic
product.

**Hydration equilibrium bookkeeping.** For CH₃CHO + H₂O ⇌
CH₃CH(OH)₂, K_hyd ≈ 1.4 for acetaldehyde in water at 25 °C
(approximate — verify; formaldehyde is far more hydrated, K ≈ 10³,
because the gem-diol is stabilized; acetone K ≈ 10⁻³). The gem-diol is
not isolable but is the actual nucleophile in many carbonyl reactions
under aqueous conditions — a reminder that "the species in the bottle"
and "the reactive species" can differ, the same lesson as enolates.

**Acid-catalyzed hydration of an alkene.** Propene + H₂O/H⁺ →
propan-2-ol (Markovnikov). Mechanism: protonate the π bond to give the
more stable secondary carbocation, water attacks, deprotonate.
Regioselectivity is kinetic (cations form irreversibly once formed);
thermodynamic product analysis would be irrelevant because rearrangement
and capture are faster than deprotonation back to alkene. Compare with
oxymercuration–demercuration (Hg(OAc)₂/H₂O then NaBH₄), which gives the
same Markovnikov alcohol without rearrangement because the mercurinium
ion is bridged and attacked at the more substituted carbon before any
carbocation can rearrange — a case where mechanism design (bridged
intermediate) overrides the usual carbocation rearrangement liability.

**Problem — choosing a protecting group.** Substrate contains a primary
alcohol, a secondary alcohol, a ketone, and a carboxylic acid. Goal:
mask the ketone while leaving the alcohols and acid free for an
organometallic step. Ketone → ethylene ketal (HOCH₂CH₂OH, catalytic
p-TsOH, Dean–Stark removal of water) survives RMgX/RLi conditions and
the strongly basic/nucleophilic environments that would destroy free
alcohols only after deprotonation — actually free alcohols would quench
the organometallic; so the real recipe protects all three OH/COOH sites
(e.g., silyl ethers for alcohols, ester for acid) and the ketone as ketal,
then deprotects in order of acid-lability: ketal cleaves first (aq. acid),
silyl ethers next (F⁻ or mild acid), ester last (saponification or
grid reagent). This ordering problem — match each group's protection to
orthogonal cleavage conditions — is the everyday application of §6c.3
and D019 §3.3.

## 8. Kinetics (Overview)

Rate laws expose mechanism: SN2 is second order (rate = k[RX][Nu]); SN1 is
first order with carbocation intermediate (rate = k[RX]); E2 is second
order; E1 mirrors SN1; radical chain reactions show initiation/propagation/
termination kinetics with chain lengths that can exceed 10⁶. Arrhenius
analysis gives activation energies; Hammond postulate and Curtin–Hammett
principle govern product ratios (details in D017 and D026).

## 9. Structure–Property Relationships and Applications

Substituent effects transmit through σ bonds (inductive, ±I/±M field effects)
and π systems (resonance, ±M). Hammett σ constants (σ, σ⁺, σ⁻) and Taft
Es steric parameters quantify these; they are developed in D017 and applied
in synthesis design (D019). Applications span pharmaceuticals (drug design:
Lipinski's "rule of five" heuristics — MW < 500, log P < 5, H-bond donors
<5, acceptors <10 — as empirical guidelines, not laws), agrochemicals,
polymers (D037/D065), flavors/fragrances, materials (D038), and fuels
(D072). Safety and toxicology of organic compounds is treated in
15_SAFETY_AND_TOXICOLOGY and D085; this treatise avoids operational detail
for hazardous procedures.

## 10. Frontier Research

Current frontiers include C–H activation and late-stage functionalization,
photoredox and electrochemical organic synthesis, organocatalysis, machine
learning–assisted retrosynthesis, flow chemistry (D097), mechanochemistry
(D096), and the integration of organic chemistry with biology (bioorthogonal
chemistry, D020/D032) and with materials science.

## 11. Cross-Disciplinary Links

D017 (physical organic: acidity, substituent effects, mechanisms),
D018 (stereochemistry), D019 (synthesis design), D020 (natural products),
D026/D027 (kinetics/mechanisms), D061–D065 (heterocycles, main-group,
radicals, asymmetric catalysis, polymers), D031–D035 (biochemistry,
medicinal chemistry), D086–D088 (spectroscopy), D046–D047 (computational,
cheminformatics).

## 11a. Additional Worked Examples — Structure Elucidation and Reaction Prediction

This section consolidates the general-organic toolkit into end-to-end
worked problems: identifying the reactive sites of a multifunctional
molecule, choosing bases and conditions quantitatively, and doing
mechanistic bookkeeping with mass balance.

### 11a.1 Locating electrophiles and nucleophiles in multifunctional molecules

A recurring exam-and-practice skill is scanning a structure for *all*
potential reaction centers, not just the obvious one. Consider the
fragment HO–CH₂–CH(NH₂)–C(=O)–CH₂–CO₂H (a lysine-like amino acid
analog). Reactive inventory:

- **Carboxylic acid** (–CO₂H): acid (pKa ~2–3 in water), electrophile at
  the carbonyl carbon toward nucleophiles *only after activation*
  (protonation, conversion to acid chloride/anhydride, or strongly
  acidic conditions); otherwise it is a poor electrophile because OH is
  a poor leaving group and the anion is resonance-stabilized.
- **Primary amine** (–NH₂): nucleophile and base (conjugate-acid pKa
  ~9–10). It will be protonated at low pH, in which case it is no longer
  a nucleophile — a central control variable in peptide chemistry.
- **Primary alcohol** (–CH₂OH): weak nucleophile; nucleophilic only when
  deprotonated (alkoxide) or under forcing conditions. Its OH can act as
  a neighboring-group participant or hydrogen-bond donor.
- **Amide-like secondary NH** — here the amine is primary, but in
  peptides the amide N is non-nucleophilic (lone pair delocalized into
  C=O, §6c) — a classic source of wrong mechanism predictions.

The prediction workflow: (i) assign oxidation states and functional
groups; (ii) for each heteroatom, ask whether it is a better nucleophile
or better base under the stated conditions (pH/solvent/base); (iii) for
each π bond, ask which face is more electron-rich (nucleophilic) vs
which is more electron-poor (electrophilic); (iv) identify leaving groups
and assess their quality (I⁻, Br⁻, TsO⁻ good; OH⁻, NH₂⁻, RO⁻ poor without
activation). Condition variables — temperature, solvent polarity,
nucleophile concentration, pH — then decide between competing
mechanisms (D017 for quantitative versions).

Worked mini-case: "What happens when this fragment is treated with one
equivalent of NaH in THF?" NaH (conjugate acid H₂, pKa ~35) deprotonates
quantitatively the strongest acid present — the carboxylic acid
(pKa ~2–3) first; with excess base the primary alcohol (pKa ~16) and
possibly the amine (pKa ~35–38 for its conjugate acid, so the free amine
is *not* deprotonated) follow. The carboxylate formed is a poor
electrophile and a poor nucleophile; the alkoxide is a strong nucleophile
and will attack intramolecularly or intermolecularly depending on
geometry — here a 5-exo-tet cyclization onto the carboxyl carbon is
unfavorable (carboxylate is unreactive), so intermolecular alkylation or
epoxide formation-type pathways dominate the analysis. The pedagogical
point: *deprotonation changes both nucleophilicity and leaving-group
quality*, and the anion that forms is the one that determines the
mechanism, not the neutral molecule.

### 11a.2 Kinetic vs thermodynamic enolate formation — a quantitative comparison

For 2-methylcyclohexanone treated with LDA (1 equiv, −78 °C, THF), the
kinetic enolate forms at C6 (less substituted side): the deprotonation
is irreversible, the base is bulky, and approach to the less hindered
α′-hydrogens is faster. With NaOMe/MeOH at reflux (thermodynamic
control), the more substituted enolate at C2 predominates because it is
more stable by conjugation/hyperconjugation (~8–12 kJ/mol more stable,
approximate; verify per solvent). A quantitative bookkeeping:

- ΔΔG°(enolate stability) ≈ +10 kJ/mol favoring C2-enolate
  → K_eq = [thermo]/[kinetic] ≈
  exp(ΔΔG_stab/RT) = exp(10000/(8.314×298)) ≈ exp(4.03) ≈ 56.
  So at equilibrium the C2-enolate:C6-enolate ratio is ~50:1;
  under kinetic conditions with LDA the ratio inverts to roughly
  9:1 kinetic — exact ratios vary with conditions (verify).
- Curtin–Hammett logic: if enolate equilibration is fast relative to
  trapping, product ratios follow TS energies, not enolate
  populations — the classic proof that "which enolate" questions must
  specify whether interconversion is fast or slow (D017 §6.4).
- Alkylation trap: kinetic enolate + MeI → 2,6,6-trimethyl product
  pattern; thermodynamic enolate + MeI → 2,2,6-trimethyl pattern. The
  C-alkylation vs O-alkylation split for enolates in protic vs aprotic
  solvents is a second quantitative axis: O-alkylation dominates in
  polar protic solvents (hard alkoxide character), C-alkylation in
  polar aprotic (soft carbanion character; HSAB, D014).

### 11a.3 Full mechanism write-up: solvolysis of a tertiary bromide with rearrangement

Substrate: 2-bromo-2-methylbutane, (CH₃)₂C(Br)–CH₂–CH₃ (tertiary).
Solvolysis in 80% ethanol/water at 60 °C proceeds SN1/E1:

1. **Ionization**: C–Br bond breaks heterolytically; Br⁻ leaves; a
   tertiary carbocation forms at C2 — rate-determining, unimolecular
   (rate = k[RX]; verified by identical rates with added nucleophile —
   a first-order plot and no common-ion retardation unless added Br⁻).
   The carbocation is planar at C2 with substituents CH₃, CH₃, CH₂CH₃.
2. **Competing capture**: EtOH (solvent, ~large excess) attacks either
   face → racemic (±)-2-ethoxy-2-methylbutane (tertiary ether); water
   attacks → 2-methyl-2-butanol; loss of a β-H → 2-methyl-2-butene
   (Zaitsev) and 2-methyl-1-butene (Hofmann, minor).
3. **Rearrangement check**: the initial cation (CH₃)₂C⁺–CH₂–CH₃ could in
   principle undergo a 1,2-hydride shift from the CH₂ to give the
   isomeric cation (CH₃)₂CH–C⁺H–CH₃ — a *secondary* cation, less stable
   than the tertiary starting cation by ~40–60 kJ/mol. There is no
   driving force at all, so rearrangement is negligible. This is the quantitative version of "will it
   rearrange?": compare carbocation stabilities (3° > 2° > 1°, roughly
   40–60 kJ/mol steps, approximate); rearrangement only proceeds downhill
   or via hydride/methyl shift to a *more* stable cation, or when
   geometry demands (ring expansion, §6c.6). **A methyl shift** in the
   analogous neopentyl system ((CH₃)₃C–CH₂–Br, primary!) is the forced
   case: SN2 is blocked (neopentyl halides are notoriously unreactive
   toward SN2, ~10³–10⁴× slower than n-butyl analogs, approximate), so
   ionization followed by 1,2-methyl shift gives the stable tertiary
   cation (CH₃)₂C⁺–CH₂CH₃ → products identical to solvolysis of
   2-bromo-2-methylbutane. This is the definitive proof that rearrangement
   can occur even in nominally SN2 substrates when sterics forbid
   backside attack.
4. **Rate law cross-check**: overall product distribution reflects
   nucleophile concentration only weakly (SN1); doubling [EtOH]
   barely changes rate but shifts product ratio toward ether vs alkene
   because capture competes with deprotonation — both are unimolecular
   post-RDS steps, so the ether:alkene ratio tracks [Nu]/(k_E1[base-free
   solvent]) and is essentially concentration-independent for a fixed
   solvent composition (verify by experiment).

### 11a.4 Mass balance across a two-step sequence

Sequence: cyclohexanol →(PCC)→ cyclohexanone →(Ph₃P=CH₂, Wittig)→
methylenecyclohexane.

- Step 1: secondary alcohol oxidation; yield 85%; PCC oxidizes
  1°/2° alcohols to aldehydes/ketones without over-oxidation (Cr(VI)
  reagent, D051-class inorganic oxidant; mechanism via chromate ester).
- Step 2: Wittig methylenation; yield 78%; phosphonium ylide converts
  C=O → C=CH₂, driving force ≈ formation of the very strong P=O bond
  (~575 kJ/mol BDE, approximate; the reaction is essentially
  irreversible).
- Overall yield = 0.85 × 0.78 = 0.663 → 66.3% (multiplicative rule,
  D019 §5.1). Mass balance: starting from 100 g cyclohexanol
  (MW 100.16, 0.998 mol) → ~66 g methylenecyclohexane
  (MW 96.17, ~0.69 mol theoretical at 66% → 0.66 mol actual).
  Atoms check: every carbon retained; the only atoms lost are O (as
  reduced chromium byproducts) and H bookkeeping — no skeletal atoms
  discarded, which is why Wittig-type olefinations score well on atom
  economy relative to elimination routes that lose water (D019 §14).
- If a protecting group step were inserted (e.g., protecting the OH
  before an organometallic addition), each extra step multiplies the
  yield penalty: three steps at 85% each → 0.85³ = 0.614 (61.4%),
  demonstrating quantitatively why step economy drives route choice.

### 11a.5 Predicting product distributions — a Curtin–Hammett-style numeric problem

Substrate with two competing E2 pathways — concrete case: 2-bromobutane
+ EtO⁻/EtOH at 80 °C. Two possible
alkenes: 1-butene (Hofmann-type, monosubstituted) and
2-butene (Zaitsev-type, disubstituted, E/Z pair). β-H sets: at C1 (primary,
3 H's) → 1-butene; at C3 (secondary, 2 H's) → 2-butene (E + Z).
Statistical factor favors C1 (3 H vs 2 H → 3:2); stability favors C3
product (disubstituted vs monosubstituted alkene, ~12 kJ/mol more
stable). Observed ratio for small bases is ~80:20 favoring 2-butene —
the product-stability effect outweighs the statistical factor by a wide
margin because E2 TS energy tracks alkene stability (Hammond,
D017). With bulky base (t-BuOK), the C3 β-H is sterically shielded and
the ratio approaches ~55:45; with t-BuOK on 2-bromo-2-methylbutane
(§6b.1) Hofmann product can dominate outright. The working equation:
product ratio ≈ exp(−ΔΔG‡/RT) where ΔΔG‡ combines statistical
accessibility, steric hindrance of base approach, and developing
alkene stability — all three terms must be estimated, not just one.

## 11b. Additional Worked Examples — Mechanism Write-Ups and Reactivity Prediction

### 11b.1 Claisen condensation — complete mechanism and the role of the alkoxide base

The self-condensation of ethyl acetate (2 CH₃CO₂Et → acetoacetic ester + EtOH)
is the archetypal carbonyl–carbonyl coupling. Full mechanism:

1. **Enolate formation**: ethoxide (generated catalytically from trace
   EtOH or added NaOEt) removes an α-H from ethyl acetate. pKa bookkeeping:
   α-H of ester ~ pKa 25 (DMSO scale; in ethanol the equilibrium is
   unfavorable, K ~ 10^−10) — only a small enolate concentration exists,
   which is why the reaction needs catalytic base and long times.
2. **Nucleophilic addition**: the enolate carbon attacks the carbonyl
   carbon of a second ester → tetrahedral alkoxide intermediate.
   Tetrahedral intermediates in ester chemistry are high-energy because
   OR is a poor leaving group *until* it is expelled as EtO⁻ — the
   collapse step is what makes esters less reactive than aldehydes/ketones
   toward nucleophiles.
3. **Collapse**: EtO⁻ leaves → β-keto ester (ethyl acetoacetate) +
   regenerated ethoxide. The C–C bond formed is the productive step;
   the net reaction is driven by the acidity of the product's central
   methylene (pKa ~11 — much more acidic than starting ester α-H ~25),
   which is deprotonated by ethoxide.
4. **Termination problem**: the product acetoacetate anion is a
   *better* base than ethoxide, so catalytic base fails — one full
   equivalent of base is consumed forming the stable dianion/enolate of
   the β-keto ester. Workup with dilute acid re-protonates it.
   This is the classic "why isn't it catalytic?" question — answer:
   product acidity, not mechanism failure (compare aldol, §7.1).
5. **Side reaction**: transesterification and Claisen *retro*-cleavage
   compete at high temperature; using a non-enolizable ester partner
   (e.g., ethyl benzoate with ethyl acetate enolate) avoids self-condensation
   of the partner — the crossed-Claisen problem solved by choosing one
   component without α-H.

### 11b.2 Aromatic substitution — a quantitative directing-effects problem

For nitration of p-chlorotoluene (p-Cl–C₆H₄–CH₃): two substituents compete
for direction. CH₃ is ortho/para-directing (activating, weakly); Cl is
ortho/para-directing but deactivating (−I inductively, lone-pair
resonance donation at ortho/para). Positions available: C2 (between Cl
and CH₃? numbering: CH₃ at C1, Cl at C4). Positions 2/6 are ortho to CH₃
and meta to Cl; positions 3/5 are meta to CH₃ and ortho to Cl; C4 is
occupied. Electronic prediction: C2/C6 favored by CH₃ activation and
meta-to-Cl (Cl deactivates ortho/para most); C3/C5 are ortho to Cl —
doubly deactivated (ortho to deactivator + meta to activator). So the
major product is 2-nitro-4-chlorotoluene (nitro ortho to methyl, meta to
chlorine). Steric factor: C2 is flanked by CH₃ — mild steric cost vs
C6 equivalent by symmetry (C2 and C6 equivalent). Quantitatively,
partial-rate factors for toluene nitration: f_o ≈ 38, f_m ≈ 1.3,
f_p ≈ 45 (approximate literature values for toluene; verify) — methyl
directs overwhelmingly ortho/para. For chlorobenzene: f_o ≈ 0.03,
f_m ≈ 0.001, f_p ≈ 0.13 (deactivated overall, para least hindered) —
chlorine's lone-pair donation makes ortho/para *least* deactivated, so
it is nominally o/p-directing despite being deactivating overall: a
subtle but standard exam distinction (inductive withdrawal dominates
reactivity; resonance donation controls orientation).

### 11b.3 Balancing an organic redox equation — oxidation-state bookkeeping

Balance the Jones oxidation of ethanol to acetic acid:
CH₃CH₂OH + Cr₂O₇²⁻ + H⁺ → CH₃COOH + Cr³⁺ + H₂O
(PCC stops at the aldehyde stage; Jones reagent carries through.)

**Oxidation states.** OS(C) = (bonds to more electronegative atoms)
− (bonds to less electronegative atoms): C=O counts +2, C–O +1,
C–C 0, C–H −1 each.

- Ethanol: CH₃ carbon = −3; CH₂OH carbon = +1 (C–O) − 2 (two C–H)
  + 0 (C–C) = −1. Fragment total = −4.
- Acetic acid: CH₃ = −3; COOH carbon = +2 (C=O) + 1 (C–O) + 0
  (C–C) = +3. Fragment total = 0.
- Net: **4 e⁻ lost per ethanol** — consistent with the stepwise
  picture alcohol → aldehyde (2 e⁻) → acid (another 2 e⁻).
- Dichromate: each Cr goes +6 → +3 (gains 3 e⁻); Cr₂O₇²⁻ accepts
  6 e⁻. Electron balance: 12 e⁻ per 2 dichromate = 3 ethanol × 4 e⁻.

**Half-reaction method.**
Oxidation: C₂H₆O + H₂O → C₂H₄O₂ + 4H⁺ + 4e⁻
(H: 8 = 4+4 ✓; O: 2 = 2 ✓; charge: 0 = +4−4 ✓).
Reduction: Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O.
LCM of electrons = 12: oxidation ×3, reduction ×2, then add and
cancel:

3 C₂H₆O + 3 H₂O + 2 Cr₂O₇²⁻ + 28 H⁺ → 3 C₂H₄O₂ + 12 H⁺ +
4 Cr³⁺ + 14 H₂O

Cancel 12 H⁺ and 3 H₂O:

**3 CH₃CH₂OH + 2 Cr₂O₇²⁻ + 16 H⁺ → 3 CH₃COOH + 4 Cr³⁺ + 11 H₂O**

Verify: C 6=6; H 18+16=34 = 12+22 ✓; O 3+14=17 = 6+11 ✓;
charge (−4)+16 = +12 = 4×(+3) ✓. This is the quantitative reason
Jones oxidations use excess dichromate — each Cr₂O₇²⁻ accepts only
6 e⁻ while each ethanol donates 4 e⁻, so the theoretical ratio is
3 alcohol : 2 dichromate; practical recipes use larger excess to
drive the reaction to completion.

## 12. Glossary (selected)

- **Functional group** — localized bonding pattern determining reactivity.
- **Hybridization** — sp³/sp²/sp mixing of s and p orbitals; sets geometry.
- **Isomer** — same formula, different structure (constitutional or
  stereoisomer).
- **Tautomer** — rapidly interconverting constitutional isomers.
- **SN1/SN2, E1/E2** — substitution/elimination mechanism labels.
- **Electrophile/nucleophile** — electron-pair acceptor/donor.
- **Hammett σ, Taft Es** — substituent-constant scales (D017).
- **pKa** — negative log of acid dissociation constant; acidity scale.
- **log P** — octanol–water partition coefficient; lipophilicity.
- **Resonance** — delocalization stabilizing π systems.

## 13. Major Equations

- ΔG° = ΔH° − TΔS° (applies to all reactions; D004).
- Arrhenius: k = A·exp(−Ea/RT) (D026).
- Hammett: log(k/k₀) = ρσ (D017).
- Karplus: ³J(HH) = A cos²θ + B cosθ + C (stereochemical NMR; D087).
- Oxidation-state bookkeeping: OS(C) from bond counting.

## 14. Bibliography (selected canonical sources)

- Clayden, Greeves, Warren, *Organic Chemistry*, 2nd ed., Oxford University
  Press (2012) — standard textbook.
- March's *Advanced Organic Chemistry* (Smith & March) — comprehensive
  reference.
- Anslyn & Dougherty, *Modern Physical Organic Chemistry*, Univ. California
  Press (2006) — D017 companion.
- Carey & Sundberg, *Advanced Organic Chemistry* Parts A & B — mechanisms.
- McMurry, *Organic Chemistry*; Bruice, *Organic Chemistry* — textbooks.
- IUPAC Gold Book (online) — nomenclature authority.
