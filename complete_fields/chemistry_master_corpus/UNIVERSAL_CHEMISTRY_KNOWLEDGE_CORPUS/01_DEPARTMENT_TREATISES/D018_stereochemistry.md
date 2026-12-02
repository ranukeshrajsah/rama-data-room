---
title: "D018 — Stereochemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D018_stereochemistry.md
document_type: document
last_reviewed: 2026-11-24
---
# D018 — Stereochemistry
- Domain ID: D018
- Department: IV — Organic Chemistry
- Version: 0.4
- Created: 2026-11-24
- Authoring agent: specialist D
- Updated: 2026-11-24 (v0.4 expansion pass: added §9a worked problems — stereoisomer counting with meso/pseudoasymmetric centers, Fischer-projection manipulation, point-group chirality assignments (decalin, allenes, biaryls, cycloalkenes), A-value population calculations with diequatorial rules, dr→ΔΔG‡→ee chain, anomeric-effect quantitation, chiral-HPLC ee integration, ring-fusion stereochemistry, 4-tert-butylcyclohexanone reduction dr, double stereodifferentiation)
- Status: draft
- Cross-references: D016, D017, D019, D020, D026, D027, D030, D046, D064, D083

## 1. Definition and Scope

Stereochemistry is the study of the three-dimensional arrangement of atoms
in molecules and of how that arrangement determines physical and chemical
properties. It treats isomers that share connectivity but differ in space:
enantiomers, diastereomers, conformers, atropisomers, and the geometric
isomers of double bonds and rings. Stereochemistry supplies the language of
configuration (R/S, E/Z, M/P helicity), the tools of analysis (optical
rotation, chiral chromatography, NOE-NMR, X-ray crystallography), and the
strategies for controlling which stereoisomer a reaction produces
(stereoselectivity, stereospecificity, asymmetric catalysis). It is
the single most consequential subdiscipline in pharmaceutical, natural
product, and materials chemistry because biological systems are overwhelmingly
chiral and respond differently to different enantiomers.

## 2. History

The recognition that molecules can be chiral and optically active predates
the structural theory: Louis Pasteur's 1848 separation of tartaric acid
crystals into mirror-image forms by hand-picking them under a microscope,
and his fermentation studies, founded stereochemistry experimentally.
Jacobus van't Hoff and Joseph Le Bel independently proposed the tetrahedral
carbon atom in 1874 to explain the optical activity of lactic acid and
similar compounds — the first stereochemical theory. Emil Fischer developed
the projection conventions for sugars (Fischer projections, 1891) and the
"lock and key" stereochemical thinking that anticipated enzyme specificity.
Vladimir Prelog's CIP sequence rules (Cahn–Ingold–Prelog; formalized with
Cahn and Ingold, 1966) gave a universal assignment system for R/S. Stereospecific
reactions were rationalized through the work of Winstein, Brown (hydroboration,
Nobel 1979), and others; asymmetric synthesis emerged with Knowles
(hydrogenation, Nobel 2001), Noyori (Ru/BINAP, Nobel 2001), and Sharpless
(epoxidation/dihydroxylation, Nobel 2001). Woodward–Hoffmann rules
(1965) provided stereochemical predictions for pericyclic reactions.
Modern stereochemistry includes dynamic kinetic resolution, atropisomer
control, and computational stereochemical prediction.

## 3. Fundamental Concepts

### 3.1 Chirality and symmetry

A molecule is **chiral** if it cannot be superimposed on its mirror image.
The operational test is the absence of any improper symmetry element: a
plane of symmetry (σ), center of inversion (i), or alternating axis of
improper rotation (Sn). Most chiral organic molecules contain one or more
**stereogenic centers** — atoms (typically tetrahedral carbon, also P, S,
Si, Ge, As, N in restricted cases) bearing four different substituents, or
alkene carbons with two different substituents each, or axes/planes of
chirality (§3.5). Meso compounds contain stereocenters yet are achiral
because an internal mirror plane makes them identical to their mirror image
(e.g., meso-tartaric acid, (2R,3S); it is superimposable on its mirror
image). Racemic mixtures (±, 1:1 enantiomer mixtures) are optically inactive
but are mixtures, not compounds.

### 3.2 Enantiomers and diastereomers

- **Enantiomers**: non-superimposable mirror images; identical physical
  properties in achiral environments (mp, bp, density, NMR in achiral
  solvents, retention times on achiral columns); opposite sign of optical
  rotation and of chiral-environment interactions (chiral chromatography,
  chiral NMR solvents, enzymes).
- **Diastereomers**: stereoisomers not mirror images; different physical
  properties (different mp/bp, different NMR spectra, different retention
  on achiral columns); include E/Z alkene isomers, cis/trans ring fusions,
  and all stereoisomers of molecules with ≥2 stereocenters except the
  enantiomeric pair.
- For n independent stereocenters: up to 2ⁿ stereoisomers forming 2ⁿ⁻¹
  enantiomeric pairs; meso forms reduce this count.

### 3.3 Descriptors

#### R/S (Cahn–Ingold–Prelog sequence rules)

At a stereocenter, rank the four substituents by CIP priority: (1) higher
atomic number at the first point of difference; (2) if tied, move outward —
multiple bonds count as duplicated atoms (C=O treated as C bonded to two
O's); (3) isotopes ranked by mass number; (4) for pseudoasymmetric or
sequence-rule-5 cases (R > M > P for seqcis descriptors), special rules
apply. Orient the molecule so the lowest-priority group points away; trace
1→2→3: clockwise = R (rectus), counterclockwise = S (sinister). In Fischer
projections, vertical bonds project back, horizontal bonds project forward;
R/S can be read directly with care. Worked example: (S)-lactic acid —
priorities OH (1) > COOH (2) > CH₃ (3) > H (4); with H away, OH→COOH→CH₃
is counterclockwise = S. CIP rules were extended for double-bond
stereogenicity (seqCis/seqTrans) and for planar chirality.

#### E/Z for double bonds

Each alkene carbon bears two substituents; assign CIP priorities on each
carbon. If the two higher-priority substituents are on the **same side**
of the double bond → Z (zusammen); opposite sides → E (entgegen). For
tri- and tetrasubstituted alkenes E/Z is unambiguous; for 1,2-disubstituted
alkenes with identical substituents (e.g., CH₃CH=CHCH₃ gives E- and
Z-2-butene; but CH₂=CHR gives only one geometry). E/Z replaces cis/trans
where priorities matter: cis/trans is retained for simple cases and for
rings, but E/Z is the general system. Acyclic E alkenes are generally more
stable than Z (steric repulsion of high-priority groups), except where
conjugation or H-bonding favors Z.

#### Other stereodescriptors

- **α/β** (sugars, steroids), **threo/erythro** (legacy, avoid in new work).
- **M/P (minus/plus)** for helices and axial chirality.
- **Cahn–Ingold sequence rules** extended to allenes and biaryls.
- **Pseudoasymmetric** r/s centers in meso-like environments.

### 3.4 Conformational analysis

Conformers interconvert by rotation about σ bonds and are not separable
under normal conditions. Key conformations:

- **Ethane**: staggered (D3d, ~12 kJ/mol more stable than eclipsed by
  torsional/barrier ~12.5 kJ mol⁻¹ (unverified exact); commonly cited
  ~3.0 kcal/mol).
- **Butane**: anti conformer (methyls 180° apart) most stable; gauche
  (~3.8 kJ/mol higher, unverified); eclipsed conformations higher still;
  rotational barrier ~20 kJ/mol (unverified).
- **Cyclohexane**: chair conformers are the ground state; ring flip
  interconverts axial and equatorial positions through a half-chair
  transition state; barrier ~45 kJ/mol (unverified; commonly ~10–11 kcal/mol);
  at room temperature flip is fast on the NMR timescale. Substituents prefer
  equatorial positions; axial substituents suffer 1,3-diaxial interactions
  (A-values: methyl ~7.3 kJ/mol, ethyl similar, OH ~4.5, halogens less —
  approximate, verify).
- **Newman projections** are the standard tool for visualizing
  conformations along a bond.
- **Atropisomers**: hindered rotation about a single bond gives separable
  conformers; the barrier threshold for isolability at room temperature is
  roughly ΔG‡ ≳ 90–100 kJ/mol (≈22 kcal/mol) for a half-life of hours–days;
  biaryls, BINAP-type ligands, and some amides are classic cases.

### 3.4.1 Worked conformational problems

**(a) Butane rotational profile.** Looking down the C2–C3 bond of
n-butane, the conformers are: anti (methyls 180° apart, ΔE = 0),
gauche (60°, ~3.8 kJ/mol higher, unverified), eclipsed methyl–methyl
(0°, ~15–19 kJ/mol, unverified), and two equivalent methyl–H eclipsed
forms (~11–14 kJ/mol, unverified). The profile is a 3-fold cosine with
the anti minimum flanked by two gauche minima separated by eclipsed
transition states. At 298 K, kBT ≈ 2.5 kJ/mol — gauche conformers are
populated (~60:40 anti:gauche Boltzmann weighting at equilibrium,
approximate) and interconvert rapidly (barrier ~20 kJ/mol → rate
~10¹⁰ s⁻¹). Consequence: butane's observed properties are Boltzmann
averages, and reactions sampling conformers see both.

**(b) Cyclohexane chair flip and A-values.** Methylcyclohexane: the
chair flip interconverts axial-Me (ΔG ≈ 7.3 kJ/mol less stable) and
equatorial-Me chairs; at 298 K the equatorial form dominates by
exp(7300/2478) ≈ 19:1. The **A-value** (free-energy cost of axial vs
equatorial placement) is additive approximately: cis-1,3-dimethyl-
cyclohexane can place both methyls equatorial (diequatorial) and is
strongly favored; trans-1,2- or trans-1,3-dimethylcyclohexane must pay
one axial methyl (~7 kJ/mol) in either chair. For trisubstituted rings
this bookkeeping — count axial substituents weighted by A-values —
predicts the favored conformer without computation. A-values (kJ/mol,
approximate): Me ~7.3, Et ~7.5, i-Pr ~9.2, t-Bu ~20–25 (effectively
locked equatorial), OH ~4.5, OAc ~4.8, Br ~2.0, Cl ~2.4, F ~1.0 —
verify against Eliel & Wilen or a current table before quantitative
use.

**(c) ¹H NMR of cyclohexane-d₁₁ vs chair flip.** In chair cyclohexane,
axial and equatorial protons have different chemical shifts (~0.5 ppm
apart, axial upfield) and different coupling patterns (axial–axial
³J ≈ 10–13 Hz vs axial–equatorial ≈ 2–5 Hz — Karplus). At room
temperature the ring flip is fast (barrier ~45 kJ/mol → rate ~10⁵ s⁻¹)
and all 12 H's average to one signal; cooling to ~−100 °C freezes the
flip and the spectrum splits into axial/equatorial sets — a classic
demonstration that NMR timescale determines what "structure" means.

### 3.5 Axial, planar, and helical chirality

Stereogenic elements without a stereocenter:

- **Axial chirality**: allenes (abC=C=Ccd with different substituent pairs
  on each end), alkylidenecycloalkanes, and hindered biaryls (atropisomerism).
  Descriptors Ra/Sa or Ma/Pma.
- **Planar chirality**: metallocenes, trans-cyclooctenes, paracyclophanes,
  some aromatic systems with out-of-plane substituents.
- **Helicity**: P (plus, right-handed) / M (minus) for helical structures
  (DNA, some polymers, helicenes).

### 3.6 Diastereotopic and enantiotopic groups

In an achiral molecule, two groups may be homotopic (identical by symmetry),
enantiotopic (related by a mirror plane; chemically equivalent in achiral
environments but distinguishable by enzymes or chiral reagents — e.g., the
two H's of CH₂ in ethanol become diastereotopic once a stereocenter exists
elsewhere in the molecule), or diastereotopic (nonequivalent even in NMR:
the two protons of a CH₂ group adjacent to a stereocenter typically appear
as separate signals with geminal coupling). Diastereotopic protons are a
common source of complex ¹H NMR spectra and must be assigned with NOE or
2D methods (D087).

## 4. Stereoselective and Stereospecific Reactions

### 4.1 Definitions

- **Stereoselective**: a reaction that produces one stereoisomer (or
  enriched mixture) preferentially — e.g., catalytic hydrogenation of
  alkenes often gives cis addition (syn) products.
- **Stereospecific**: a reaction where stereochemistry of reactant
  determines stereochemistry of product — e.g., SN2 always inverts;
  syn-dihydroxylation of an E alkene gives a specific diastereomer.
- **Enantioselective**: preferential formation of one enantiomer
  (asymmetric synthesis; requires a chiral influence — reagent, catalyst,
  enzyme, or chiral auxiliary).
- **Diastereoselective**: preferential formation of one diastereomer.
- **Regioselective** (regiochemistry) is distinct but often coupled:
  which constitutional isomer forms.

### 4.2 Stereospecificity of pericyclic reactions

Pericyclic reactions are stereospecific because orbital topology dictates
suprafacial or antarafacial bond changes (see D017 §7.2). Examples:

- **Diels–Alder**: suprafacial on both components; substituent
  stereochemistry is preserved — (E,E)-1,4-disubstituted dienes give
  trans relationship in cyclohexene products; endo/exo selectivity follows
  secondary orbital interactions (endo usually kinetic product).
- **Electrocyclic reactions**: 4n electron systems rotate conrotatory;
  4n+2 disrotatory (thermal). The direction (clockwise vs counterclockwise)
  of con/disrotation determines absolute configuration — this is how
  electrocyclic reactions set stereocenters predictably.
- **Sigmatropic [1,5]-H shifts**: suprafacial; [3,3]-sigmatropic
  (Cope, Claisen) preserve stereochemical relationships through chair-like
  transition states.
- **[2+2] cycloadditions**: photochemical suprafacial–suprafacial or
  thermal antarafacial pathways; metal-catalyzed variants override
  orbital rules via stepwise mechanisms.

**Cope rearrangement stereochemistry.** The [3,3]-sigmatropic Cope
rearrangement of 1,5-dienes proceeds through a chair-like transition
state (analogous to cyclohexane), and the geometry of the chair
determines the relative stereochemistry of the product. For
3,4-disubstituted-1,5-hexadienes, chair TSs with substituents
equatorial are favored → predictable syn/anti relationships in the
1,5-hexadiene product. This is the basis of the **anionic oxy-Cope**
and of stereocontrolled Cope routes to complex frameworks; Ireland's
work showed that E/Z geometry of the double bonds maps directly onto
chair conformations — the rearrangement is stereospecific in the sense
that each geometric isomer gives a characteristic product through its
preferred chair TS. The **Claisen rearrangement** of allyl vinyl ethers
behaves identically (chair TS), which is why Ireland–Claisen reactions
of E-silyl ketene acetals give predictable syn/anti carboxylic-acid
products — among the most reliable stereocontrolled C–C bond-forming
reactions available.

### 4.3 Substrate-controlled stereoselectivity

- **Cram's rule / Felkin–Anh model**: nucleophilic addition to
  α-chiral carbonyls; the nucleophile attacks anti to the largest
  substituent (Felkin–Anh refined Cram's rule); chelation control can
  override with Lewis acids coordinating both carbonyl and heteroatom.
- **Zimmerman–Traxler model**: chair-like six-membered transition states
  in aldol additions predict syn/anti selectivity.
- **Steric approach control** vs **product-development control** in
  cyclic systems and hydride reductions (e.g., NaBH₄ attack axial/equatorial).
- **1,3-Asymmetric induction** and **double stereodifferentiation**
  (matched/mismatched pairs of chiral substrate and reagent).

### 4.4 Reagent- and catalyst-controlled stereoselectivity

- **Chiral auxiliaries** (Evans oxazolidinones, Oppolzer sultams):
  temporarily install a chiral group to bias formation of one diastereomer,
  then remove it — historically crucial before catalytic methods.
- **Asymmetric catalysis**: chiral metal complexes (BINAP-Ru, BINOL-Ti,
  salen-Mn/Cr, phosphine-metal hydrogenation catalysts), organocatalysts
  (proline, MacMillan imidazolidinones, List–Barbas aldol), and enzymes.
  Key metrics: enantiomeric excess ee = (R−S)/(R+S) × 100%; er (enantiomeric
  ratio) preferred in modern reporting.
- **Chiral pool synthesis**: start from enantiopure natural products
  (amino acids, sugars, terpenes — D020).
- **Resolution**: separating racemates via diastereomeric salt formation
  (classical resolution), chiral chromatography, enzymatic kinetic
  resolution, or preferential crystallization (conglomerate behavior vs
  racemic compound formation — phase-rule analysis).

### 4.4.1 Quantitative stereoselectivity — ee, er, and de

**ee and er conversions.** Enantiomeric excess:
ee = (n_major − n_minor)/(n_major + n_minor) × 100%.
A 90% ee mixture corresponds to a 95:5 ratio (er = 19:1): if major = x,
minor = 1−x with x/(1−x)... solve: ee = 0.90 = (x−(1−x))/1 → x = 0.95.
General: er = (1+ee)/(1−ee); for ee = 0.90 → er = 1.9/0.1 = 19. For
ee = 0.99 → er = 199:1. Modern literature reports er or dr directly;
ee persists in process chemistry. Maximum theoretical yield of a single
enantiomer from a racemate by resolution is 50% (kinetic resolution can
exceed this via dynamic kinetic resolution — DKR — or stereoconvergent
methods that epimerize the unwanted enantiomer, e.g., Noyori's
racemization of α-substituted β-ketoesters during hydrogenation).

**De (diastereomeric excess)** works identically for diastereomer
mixtures and is the honest metric when products are diastereomers.

**Chiral auxiliary mechanism (Evans oxazolidinone).** The auxiliary
(e.g., (S)-4-isopropyl- or 4-benzyl-oxazolidin-2-one acylated with a
propionyl group) creates a rigid imide enolate: chelation of the
imide carbonyls by boron or titanium locks a Z-enolate geometry, and
the auxiliary's isopropyl/benzyl group blocks one enolate face →
alkylation occurs on the opposite face with high diastereoselectivity
(often >95:5 dr). After alkylation the auxiliary is hydrolyzed off —
the auxiliary is a catalyst for stereochemical information, not
incorporated into the product. Cost: two extra steps and
stoichiometric auxiliary; catalytic asymmetric alkylation (e.g.,
Pd-catalyzed allylic alkylation with chiral phosphinooxazoline ligands)
now often replaces auxiliaries.

**Asymmetric hydrogenation selectivity model.** Knowles' DIPAMP-Rh
catalyst for L-DOPA synthesis and Noyori's BINAP-Ru catalysts achieve
>99% ee because the chiral ligand creates a well-defined chiral pocket;
the substrate binds in one of two diastereomeric catalyst–substrate
complexes whose energies differ by ΔΔG‡. Even a modest energy difference
is amplified: ΔΔG‡ = 12 kJ/mol at 298 K gives a 99:1 selectivity
(ee = (e^{ΔΔG‡/RT}−1)/(e^{ΔΔG‡/RT}+1)... precisely, ratio =
exp(ΔΔG‡/RT) = exp(12000/2478) ≈ 128 → ee ≈ 98.4%). This exponential
sensitivity is why catalysis can be both highly selective and
fragile — small changes in ligand or substrate flip selectivity
("matched/mismatched" effects, nonlinear effects in dimeric catalysts).

### 4.5 Stereospecificity in substitution and elimination

- SN2: complete inversion (Walden inversion) at the reacting center;
  neighboring stereocenters may influence rate (steric) but not geometry.
- SN1: racemization at the reacting center; adjacent stereocenters can
  direct via neighboring-group participation.
- E2: anti-periplanar requirement fixes alkene geometry — cyclic systems
  give predictable E/Z outcomes; acyclic systems show Zaitsev/Hofmann
  regioselectivity combined with stereoselectivity.
- Hydroboration–oxidation: syn addition of H and OH across alkene;
  anti-Markovnikov; proceeds with retention of alkene stereochemistry
  (cis alkene → syn relationship retained; trans → anti).
- Catalytic hydrogenation (H₂/Pd, Pt, Ni): syn addition of H₂; cis-alkenes
  → meso or racemic products predictably; trans-alkenes → racemic pairs.
- Epoxidation (mCPBA, VO(acac)₂/t-BuOOH): syn oxygen transfer; alkene
  geometry retained in epoxide stereochemistry (cis alkene → cis epoxide).
- Dihydroxylation (OsO₄, KMnO₄): syn addition of two OH groups.
- Halogenation (Br₂, Cl₂): anti addition via bromonium/chloronium ion →
  trans-diaxial products in cyclohexanes.

## 4a. Worked Stereochemical Analysis Problems

These problems train the two core skills: assigning descriptors correctly
and predicting product stereochemistry from mechanism.

### 4a.1 Assigning R/S — worked examples

**(a) (S)-lactic acid**: CH₃–CH(OH)–COOH. Priorities: OH (O, Z=8) >
COOH (C bonded to O,O,O counting double bond) > CH₃ (C bonded to
H,H,H) > H. With H pointing away, OH→COOH→CH₃ runs counterclockwise → S.
Note COOH outranks CH₃ despite both being carbon: the carboxyl carbon's
attached atoms (O,O,O) beat methyl's (H,H,H).

**(b) A non-stereocenter**: citric acid
HOOC–CH₂–C(OH)(COOH)–CH₂–COOH has NO stereocenter — the central carbon
bears two identical –CH₂COOH arms, which are homotopic by symmetry.
Contrast with a molecule like 2-hydroxyglutaric acid where the arms
differ. The test is always: four *different* groups at the candidate
atom (counting duplicate atoms for multiple bonds per CIP).

**(c) Ring stereocenter**: trans-1,2-dimethylcyclohexane. Each substituted
ring carbon bears CH₃, H, and two nonequivalent ring paths (one path
reaches the other substituted carbon first) → both are stereogenic.
For 1,2-disubstituted cyclohexanes with identical substituents the
standard result is: the cis isomer is achiral (meso-like, R,S with an
internal mirror plane in an appropriate conformation) and the trans
isomer is chiral, existing as an enantiomeric pair (R,R)/(S,S). Ring
conformational mobility and the CIP rule-5 treatment of enantiomorphic
ring paths make manual assignment error-prone — this is precisely why
rigorous enumeration (write both configurations, test for σ/i/Sn) or
computational assignment is preferred. Always verify ring cases with a
model or cheminformatics toolkit rather than intuition.

### 4a.2 Stereoisomer counting — worked examples

**(a) Aldohexoses.** Glucose and its stereoisomers: four stereocenters
(C2–C5) → 2⁴ = 16 stereoisomers = 8 pairs of enantiomers (D/L families).
The D-family has C5-OH on the right in Fischer projection; each of the
remaining three centers (C2, C3, C4) independently R/S → 8 D-aldohexoses
(glucose, mannose, galactose, allose, altrose, gulose, idose, talose).
This counting is the basis of carbohydrate nomenclature (D020 §3.6).

**(b) 2-bromo-3-chlorobutane** CH₃–CHBr–CHCl–CH₃: two stereocenters,
no symmetry (different substituents Br vs Cl) → 4 stereoisomers =
2 enantiomeric pairs = 2 pairs of diastereomers. (2R,3R) and (2S,3S)
are enantiomers; (2R,3S) and (2S,3R) are enantiomers; any cross-pair is
diastereomeric.

**(c) Meso detection**: tartaric acid HOOC–CHOH–CHOH–COOH has three
stereoisomers, not four: (R,R) and (S,S) enantiomeric pair + meso-(R,S).
The (R,S) form has an internal mirror plane through C2–C3 midpoint in
the eclipsed Fischer projection; it is achiral despite two stereocenters.
**Counting rule**: n centers → 2ⁿ configs, then quotient by any
internal symmetry: for symmetric molecules with n centers, if n is odd
there's typically a meso form reducing count (2ⁿ−... — for n=2 symmetric,
count = 3 = 2²−1; for n=3 symmetric, count = 4 = (2³+2)/2? — the general
formula for a molecule with identical ends and n stereocenters: number
of distinct stereoisomers = 2ⁿ⁻¹ + 2^⌊(n−1)/2⌋ when... — rather than
memorize, always enumerate and test each candidate for σ/i/Sn.
Verify against Eliel & Wilen tables.)

### 4a.3 Predicting products — stereospecificity worked problems

**(a) OsO₄ syn-dihydroxylation of (E)- and (Z)-2-butene.**
OsO₄ adds two OH groups to the same face (syn). For (E)-2-butene
(CH₃ groups trans): syn addition from either face gives the racemic pair
(2R,3R) + (2S,3S)-2,3-butanediol. For (Z)-2-butene (cis): syn addition
puts both OH on one face while the methyls stay cis → the product has a
mirror plane → meso-(2R,3S)-2,3-butanediol.
This pair of outcomes is the textbook proof that OsO₄ is syn-specific.
(Cold dilute KMnO₄ gives the same syn-diol result; hot concentrated
KMnO₄ cleaves the alkene instead — conditions matter.)

**(b) Br₂ addition to cyclohexene.** Bromonium ion forms on either
face; backside attack by Br⁻ opens it anti → trans-1,2-dibromocyclohexane.
In the chair, the product adopts trans-diaxial arrangement immediately
after opening (diequatorial would require ring flip); the trans-1,2
diaxial conformation is the kinetic product geometry, though the molecule
ring-flips to diequatorial at equilibrium. Net: anti addition, trans
product — a stereospecific outcome independent of which face Br₂ attacks
(both faces give the same trans product, racemic if substrate chiral).

**(c) Hydroboration–oxidation of 1-methylcyclohexene.** Syn addition of
H and B across the double bond; boron attaches to the less substituted
carbon (anti-Markovnikov) and oxidation replaces C–B with C–OH with
retention → net syn addition of H and OH. Boron approaches the less
hindered face of the trisubstituted alkene (opposite the methyl), so the
new OH and the existing methyl end up trans; the product is
predominantly **trans-2-methylcyclohexan-1-ol** — a single diastereomer
despite two new stereocenters, a clean example of reagent and substrate
control cooperating. For an acyclic chiral alkene the same syn-addition
rule applies but face selectivity must be analyzed on a 3D model —
always draw the alkene geometry explicitly before predicting.

**(d) SN2 on a chiral center.** (S)-2-bromobutane + OH⁻ → (R)-2-butanol,
complete inversion, no racemization (assuming no side reactions). If the
molecule has a second stereocenter elsewhere, SN2 still inverts only
the reacting center — the product is a single diastereomer, demonstrating
that SN2 is stereospecific at the reaction site but silent at remote
centers. Rate differences between diastereomeric substrates (e.g.,
neomenthyl vs menthyl halides — classic Hughes–Ingold result: the
menthyl chloride solvolyzes/eliminates much faster than neomenthyl
because of stereoelectronic alignment of the C–H bond with the C–Cl
σ*) show how remote stereochemistry controls rates even when it can't
control the local geometry.

### 4a.4 Diastereoselective reductions — worked examples

**(a) NaBH₄ reduction of 4-tert-butylcyclohexanone.** The t-Bu group
locks the ring in one chair (t-Bu equatorial). Hydride can attack the
carbonyl π bond along the axial or equatorial trajectory; attack along
the axial trajectory places the new C–H bond axial and delivers the OH
equatorial (equatorial alcohol), while equatorial attack gives the axial
alcohol. Counterintuitively, small nucleophiles like BH₄⁻ preferentially
attack the **axial face** — the Dunitz analysis attributes this to
torsional/eclipsing effects rather than simple sterics — so the major
product is the **equatorial alcohol** (trans-4-tert-butylcyclohexanol,
diequatorial). Literature ratios are roughly 85–95:15–5 axial:equatorial
attack for NaBH₄ (verify for specific conditions; bulkier nucleophiles
like LiAlH₄ or hindered boranes shift selectivity). Chelation control
(Zn(BH₄)₂ or TiCl₄ with an α-heteroatom substrate) can override by
coordinating the carbonyl oxygen and delivering hydride from the
chelated face — the standard tool when substrate control fails.

**(b) LiAlH₄ vs NaBH₄ chemoselectivity.** LAH reduces esters, acids,
nitriles, amides in addition to aldehydes/ketones; NaBH₄ typically only
aldehydes/ketones (and sometimes acid chlorides). For a molecule bearing
both ketone and ester, NaBH₄ reduces only the ketone — the standard
chemoselective choice. DIBAL-H at −78 °C stops at aldehyde for esters;
at higher temperature goes to alcohol.

**(c) Felkin–Anh model worked example.** Nucleophilic addition of
MeLi to (S)-2-phenylpropanal (PhCH(CH₃)CHO). The carbonyl has an
α-stereocenter bearing Ph (large), CH₃ (medium), H (small). Felkin–Anh:
the nucleophile attacks anti to the largest group (Ph), with the
carbonyl oriented so the medium group is perpendicular... The product
ratio favors one diastereomer of 3-phenyl-2-butanol; the model predicts
attack anti to Ph gives the major product (typically the anti-Felkin
product under non-chelation conditions; with Lewis acid chelation by an
α-heteroatom, the chelate model predicts the opposite). Actual dr for
simple cases ~3–5:1 — modest selectivity that improves with bulkier
nucleophiles. (The detailed Newman-projection analysis is in Clayden;
the key qualitative rule: nucleophile attacks perpendicular to the
carbonyl, anti to the largest α-substituent.)

### 4a.5 Additional stereochemical analysis problems

**(a) CIP duplicate-atom rule.** For (E)-1-bromo-1-chloroprop-1-ene type
alkenes and for tetrahedral centers with two ring paths, CIP Rule 1a
duplicates atoms attached by multiple bonds: in –CH=CH₂ the vinyl carbon
is treated as bonded to C, C, H (the double bond duplicates the carbon).
This is why –CH=CH₂ outranks –CH₂CH₃ at a stereocenter. A classic test
molecule: (R)-linalool or (S)-citronellal — assignment exercises that
fail without duplicate-atom bookkeeping.

**(b) Pseudoasymmetric centers (r/s).** When two substituents at a
stereocenter are enantiomorphic (e.g., (R)- and (S)-CH(OH)CH₃ groups),
the central atom is stereogenic but not a stereocenter in the usual
sense — CIP assigns lowercase r/s. Example: meso-tartaric acid
derivatives and citrate synthase products show this. Recognition matters
because r/s centers do not generate enantiomers and are invisible to
simple 2ⁿ counting — the molecule is achiral overall even though it
contains "stereogenic" atoms.

**(c) Prochirality: Re/Si and pro-R/pro-S.** A prochiral center has two
enantiotopic faces or groups. In pyruvate CH₃–CO–COOH, the two faces of
the carbonyl are enantiotopic; attack by a chiral enzyme distinguishes
them. CIP prochirality notation: replace one of two identical groups
mentally with a higher-priority dummy to get R → that group is pro-R.
For trigonal centers, the two faces are labeled Re (clockwise priority
order 1→2→3 when viewed from that face) and Si (counterclockwise).
Alcohol dehydrogenase delivers hydride specifically to the Re face of
acetaldehyde (producing (S)-ethanol? — verify assignment) — enzymatic
prochirality is absolute and is the basis of kinetic resolution and
asymmetric synthesis design.

**(d) E/Z with ring constraints.** For cyclic alkenes below cyclooctene
size, only cis (Z) isomers are isolable; cyclooctene is the smallest
isolable trans-cycloalkene. For exocyclic double bonds (methylene
cycloalkanes) E/Z is meaningless if the two ring paths are identical —
check symmetry before assigning. For allenes R¹R²C=C=CR³R⁴, axial
chirality exists only when BOTH ends bear two different substituents;
one end with two identical groups is achiral. Example: 1,3-dimethylallene
is chiral; 1,2-dimethylallene (CH₃ on C1 both? ) — apply the rule: each
allene terminus needs two different groups.

**(e) Diastereomer prediction through a Newman projection.** For
threo vs erythro 3-bromo-2-butanol (CH₃–CH(OH)–CHBr–CH₃): draw the
eclipsed Fischer projection — in Fischer, vertical bonds go back,
horizontal come forward. The (2R,3R) and (2S,3S) forms are enantiomers;
the meso (2R,3S)/(2S,3R)... wait — 3-bromo-2-butanol has different
substituents (OH vs Br) so no meso; all four are two enantiomeric
pairs. But for 3-bromo-2-butanol the erythro/threo descriptors map to
specific R/S pairs — the exercise of converting Fischer to Newman and
reading the anti/syn relationship of OH and Br is the foundational
skill for acyclic stereochemistry, and it transfers directly to
predicting products of aldol reactions (syn/anti aldol nomenclature —
D019/D020).

## 4b. Dynamic Stereochemistry and Resolution

- **Configurational stability scale**: C stereocenters — stable on
  geological timescales; sulfoxides — stable (barrier ~100–140 kJ/mol);
  amines — inverts in nanoseconds–microseconds (unresolvable unless
  constrained in a ring or quaternized); atropisomeric biaryls — stable
  when ortho substituents make the rotational barrier >~90–100 kJ/mol
  (half-life >~1000 s at rt); allenes — stable if substituted as above;
  helicenes — stable for sufficient ring count (hexahelicene racemizes
  slowly; higher homologs resolvable).
- **Kinetic resolution (KR)**: a racemic substrate is resolved because
  one enantiomer reacts faster with a chiral reagent/catalyst/enzyme.
  Maximum yield of enantiopure product is 50% (the unreacted enantiomer
  is recovered separately). The selectivity factor s = k_fast/k_slow
  controls ee: for s = 10, stopping at ~50% conversion of the fast
  enantiomer leaves the slow enantiomer at high ee and the product at
  moderate ee; for s > 20 near-quantitative ee is achievable. KR is the
  workhorse of enzyme resolution (lipases — D081) and of many
  asymmetric-catalysis processes.
- **Dynamic kinetic resolution (DKR)**: if the substrate racemizes
  under reaction conditions (e.g., α-substituted carbonyls enolize, or
  the KR product interconverts), the theoretical yield rises to ~100%
  because the slow enantiomer keeps replenishing the fast one. Ru-
  catalyzed racemization of secondary alcohols + lipase acylation is
  the industrial DKR paradigm (e.g., for (R)-1-phenylethanol derivatives
  — verify specific industrial example before quoting).
- **Deracemization / asymmetric amplification**: the Soai reaction —
  asymmetric autocatalysis of dialkylzinc addition to pyrimidine
  aldehydes — amplifies sub-1% ee catalyst to >99% ee product because
  the product itself is the catalyst and the minor enantiomer's pathway
  is autocatalytically suppressed. It remains a landmark demonstration
  that tiny chiral biases can be exponentially amplified — relevant to
  the origin-of-homochirality debate (D020/D100).
- **Enantioconvergent synthesis**: two different enantiomers of a
  racemate are funneled to the same enantiomer of product through two
  complementary stereospecific pathways (e.g., SN2 on one enantiomer
  proceeds with inversion, epoxide opening on the other with retention).
  Avoids wasting half the material — a modern strategy in process
  chemistry (D019/D036).

## 4c. Enzymatic and Biomimetic Stereocontrol

Enzymes achieve stereoselectivities (>99.9% ee, dr >1000:1) far beyond
small-molecule catalysts by combining multiple weak interactions in a
pre-organized pocket: the substrate binds in a specific orientation,
the transition state is stabilized by the same interactions, and the
product leaves. Key principles:

- **Three-point attachment**: for a prochiral substrate to be bound
  specifically, three contact points are needed — two identical groups
  must be distinguished by a third anchor. This is why enzymes can
  distinguish enantiotopic faces/groups that achiral reagents cannot.
- **Induced fit and conformational selection**: the enzyme may bind the
  reactive conformer preferentially (conformational selection) or
  distort the substrate toward the TS geometry (induced fit / strain
  catalysis — see lysozyme, D020 §7a.4). Either way, binding energy is
  spent to pay for TS stabilization.
- **Prochirality exploitation**: alcohol dehydrogenase reduces
  acetaldehyde to (S)-ethanol by delivering hydride to one enantiotopic
  face of the carbonyl — absolute face selectivity encoded in the
  active-site architecture, not in any chiral auxiliary.
- **Biomimetic translation**: synthetic chemists mimic enzyme pockets
  with hydrogen-bonding catalysts, phase-transfer catalysts with
  chiral crown ethers, and supramolecular hosts — the field of
  "biomimetic asymmetric catalysis" translates the same three-point
  logic into small molecules (D064/D098).

### 4c.1 Worked example — absolute configuration of a natural product fragment

Consider (2S,3R)-3-methyl-2-pentanol: CH₃–CH(OH)–CH(CH₃)–CH₂–CH₃.
Assigning descriptors: at C2, priorities OH > C3-side (C bonded to
C,C,H) > C1 methyl (H,H,H) > H. At C3, priorities: the C2-side carbon
(bonded to O,C,H — outranks because of O) > ethyl side (C bonded to
C,H,H) > methyl (H,H,H) > H. The two centers make the molecule chiral
(diastereomers possible: (2R,3R), (2S,3S) enantiomers; (2R,3S),
(2S,3R) enantiomers). NMR can distinguish diastereomers by NOE
through-space contacts (e.g., irradiation of the C3 methyl shows NOE
to C2-OH only if they're syn) — the standard relative-configuration
assignment; absolute configuration requires chiral HPLC comparison to
a standard or anomalous X-ray. This is the routine workflow for every
chiral natural product and drug candidate.

**(a) Quick check on Fischer projections.** For sugars and amino acids
in Fischer projection, horizontal bonds project toward the viewer —
a 90° rotation in the plane is allowed (it swaps two pairs), but a
90° rotation out of the plane inverts the configuration. The D/L
assignment for sugars: the highest-numbered stereocenter's OH on the
right = D; for amino acids the highest-priority group on the left = L
(L-amino acids dominate biology — homochirality, D020).

## 5. Stereochemistry of Rings and Macrocycles

- **Cis/trans isomerism** in small rings: trans-cyclopropane is extremely
  strained; trans-cyclooctene is the smallest isolable trans-cycloalkene
  (barrier to racemization ~ high enough for resolution); trans-cycloheptene
  dimerizes/interconverts rapidly.
- **Ring fusion**: decalin systems are cis or trans; trans-decalin is rigid,
  cis-decalin flexible; steroid nuclei are trans-anti-trans fused.
- **Bridgehead double bonds**: Bredt's rule — a double bond at a bridgehead
  of a small bicyclic system is unstable unless rings are large enough
  (trans-cyclooctene-sized); anti-Bredt olefins are reactive intermediates.
- **Macrocyclic stereochemistry**: E/Z geometry of C=C bonds controls ring
  conformation and biological activity (e.g., in macrolide antibiotics —
  D020).

## 5a. Axial, Planar, and Helical Chirality — Case Studies

- **Axial chirality in biaryls (atropisomerism)**: 2,2′-disubstituted
  biphenyls cannot rotate freely when ortho substituents are bulky;
  the two twisted conformations are non-superimposable mirror images.
  BINAP (2,2′-bis(diphenylphosphino)-1,1′-binaphthyl) is the paradigmatic
  atropisomeric ligand — its (R)- and (S)-enantiomers give opposite
  asymmetric induction in hydrogenation (Noyori chemistry, D064).
  Assigning axial Rₐ/Sₐ uses CIP rules extended to the axis: priorities
  run around the axis from near to far ends. Rotational barrier:
  >~100 kJ/mol gives isolable atropisomers; t½ at 25 °C exceeds hours
  when barrier >~100 kJ/mol (verify per substrate — barriers are
  measured by racemization kinetics, often by chiral HPLC ee decay).
- **Axial chirality in allenes**: covered in §3.5/§4a.5(d); note that
  allenyl alcohols and allenyl phosphonates are resolved industrially.
- **Planar chirality**: paracyclophanes and ansa compounds can be chiral
  because a substituted benzene ring is held perpendicular to a plane
  of symmetry — e.g., trans-cyclophane derivatives and (Rₚ/Sₚ) planar-
  chiral metallocenes used in olefin polymerization (D037/D065). The
  descriptor Rₚ/Sₚ applies when the stereogenic element is a plane.
- **Helical chirality (P/M)**: helicenes and overcrowded ortho-substituted
  aromatics adopt helical shapes; P (plus) = clockwise screw, M = minus.
  [6]Helicene racemizes with a barrier around ~100 kJ/mol (unverified
  exact; resolvable at low temperature); higher helicenes are stable.
  The P/M descriptor is defined by the direction of the helix along its
  axis — different from R/S but equally absolute.
- **Combined elements**: molecules can contain multiple stereogenic
  elements of different types (e.g., an alkaloid with two stereocenters,
  one axis, and one plane) — total stereoisomer count multiplies across
  element types, but meso-like internal compensation can still occur;
  always enumerate per element and then test the whole molecule for
  improper symmetry.

## 6. Analytical and Computational Stereochemistry

- **Optical rotation**: polarimetry gives specific rotation [α]D; racemic
  vs enantiopure; enantiomeric excess by comparison to pure enantiomer.
- **Chiral chromatography/HPLC/SFC**: baseline separation of enantiomers
  on chiral stationary phases (cyclodextrins, amylose derivatives, Pirkle
  columns); standard ee/er determination.
- **Chiral NMR**: chiral solvating agents, lanthanide shift reagents,
  or chiral derivatizing agents render enantiotopic/diastereotopic groups
  distinct.
- **NOE/NOESY**: through-space proximity (<5 Å) establishes relative
  configuration; essential for complex molecules (D087).
- **X-ray crystallography**: absolute configuration via anomalous
  scattering (Flack parameter); gold standard when crystals available
  (D089).
- **Circular dichroism/optical rotatory dispersion**: absolute
  configuration from chiroptical spectra (D088); exciton-coupled CD.
- **Computational prediction**: conformer searches, TS searches with
  stereochemical constraints, DFT prediction of selectivity; increasingly
  used alongside experiment (D046); ML models predict enantioselectivity
  from reaction descriptors (D047/D099).

### 6a. Worked stereochemical determination problems

**(a) ee from chiral HPLC.** A chiral stationary phase separates the
enantiomers with retention times t_R = 8.2 min and t_S = 11.7 min.
Peak areas 73:27 → ee = (73−27)/(73+27) = 46% ee; er = 73/27 ≈ 2.7:1.
If the major peak is the (R)-enantiomer, the sample is 73% R. Baseline
resolution (Rs ≥ 1.5) is required for reliable integration; Rs is
computed from peak widths and Δt_R. For preparative separation, the
throughput penalty of chiral SFC is why asymmetric synthesis is
preferred over resolution when both enantiomers aren't valuable.

**(b) A-values and conformational populations.** The A-value of a
substituent is the free-energy cost of placing it axial vs equatorial
in cyclohexane: A(methyl) ≈ 7.5 kJ/mol (1.8 kcal/mol), A(ethyl) ≈ 8.0,
A(isopropyl) ≈ 9.3, A(tert-butyl) ≈ 22+ (essentially locked). For
methylcyclohexane at 298 K: fraction axial = 1/(1+e^(7500/RT)) ≈ 1/21
≈ 4.5% — so ~95% equatorial. For a disubstituted ring, sum the A-values
of axial substituents per chair and compare the two chairs: the chair
with the smaller axial penalty dominates, with populations set by
Boltzmann factors — quantitative conformational analysis that predicts
which face of a carbonyl or alkene is shielded.

**(c) Karplus-based assignment.** For a vicinal H–C–C–H fragment, the
vicinal coupling ³J follows the Karplus curve: ³J ≈ 8–10 Hz at
antiperiplanar (180°), ~2–4 Hz at gauche (60°), ~0 at eclipsed (0°).
A measured ³J = 9.8 Hz diagnoses an anti relationship → trans-diaxial
in a cyclohexane chair; ³J = 2–3 Hz diagnoses gauche. This is the
routine NMR method for relative configuration in cyclic and acyclic
systems (D087), and it is why proton NMR is often sufficient to assign
relative (not absolute) stereochemistry without crystallography.

**(d) X-ray Flack parameter.** When a crystal of a chiral compound is
solved, the Flack parameter x (from anomalous scattering of heavier
atoms) reports absolute configuration: x ≈ 0 → the model is correct;
x ≈ 1 → the model is inverted; values near 0.5 indicate racemate or
wrong space group. Cu or Mo Kα radiation plus anomalous dispersion
(SHELXL refinement) makes this routine for molecules containing S, Cl,
Br, or heavier atoms; for light-atom-only molecules (C,H,N,O) Cu Kα is
preferred because anomalous signal is stronger at longer wavelength.

**(e) CD and optical rotation quick checks.** A single specific-rotation
measurement cannot assign absolute configuration, but sign consistency
between observed [α]D and literature for a known enantiomer confirms
identity. CD spectra are more diagnostic: the sign of Cotton effects
correlates with absolute configuration through sector/chromophore rules
(octant rule for cyclohexanones, helicity rules for dienes) — enough for
relative and often absolute assignment of natural products (D088).

## 6b. Additional quantitative stereochemical problems

**(a) Diastereomeric ratio from ΔΔG‡.** Two competing diastereomeric
transition states differ by ΔΔG‡ = 5.7 kJ/mol at 298 K (≈1.4 kcal/mol —
one pKa unit of free energy, since 2.303RT ≈ 5.71 kJ/mol). Product
ratio = exp(ΔΔG‡/RT) ≈ exp(2.30) ≈ 10:1 → ~91:9 dr → ~82% de.
General rule: each ~5.7 kJ/mol of TS free-energy difference costs/gains
a factor of 10 in selectivity at room temperature; each ~1.4 kcal/mol
costs a factor of ~10 (de = (ratio−1)/(ratio+1) ×100%). This is why
catalysts are tuned to ΔΔG‡ differences of 3–8 kJ/mol to reach
90–99% ee — small energy differences, large synthetic consequences.

**(b) Nonlinear effects in asymmetric catalysis.** When the catalyst is
aggregated or when product inhibition occurs, ee of product is not
linear in ee of catalyst: Kagan's ML2 model (dimeric catalyst resting
state) gives ee_product = ee_cat·(1 + K·ee_cat)/(1 + K) type relations
— the observed amplification or erosion of ee relative to catalyst ee
diagnoses the nuclearity of the active species. A product ee *higher*
than catalyst ee (asymmetric amplification) or *lower* signals catalyst
aggregation — measured by varying catalyst ee and plotting product ee
(the "Kagan plot"); this is now routine in asymmetric catalysis
mechanistic studies (D064/D046).

**(c) Steroid ring-fusion bookkeeping.** Steroids have four fused
cyclohexane/cyclopentane rings; the ring-junction hydrogens (at C8,
C9, C10, C13, C14) define the relative configuration: natural steroids
are 8β,9α,10β,13β,14α (trans-anti-trans-anti-trans fusions). Each junction
is independently cis or trans; trans-decalin-type junctions are rigid
while cis junctions allow ring flip. A problem: predict the number of
stereoisomers of a hypothetical steroid skeleton — with ~8–10 ring
stereocenters plus side-chain centers, 2ⁿ is huge, but the trans-fusion
constraints and biosynthetic pathway collapse the accessible set
(biosynthesis is stereospecific — see D020 §14a); configurational
analysis of steroids is therefore always done relative to the
established steroid numbering, not by generic 2ⁿ counting.

**(d) Menthyl vs neomenthyl — remote stereochemical control of rates.**
The classic Hughes–Ingold experiment: menthyl chloride (the chloride
axial-equatorial relationship puts a β-H antiperiplanar to C–Cl in one
chair) solvolyzes/eliminates ~orders of magnitude faster than
neomenthyl chloride because the required anti-periplanar geometry for
E2 is accessible only in the menthyl isomer's favored chair — remote
stereochemistry (the isopropyl and methyl substituents three carbons
away) locks the conformation that controls the local reaction geometry.
This is the origin of "conformational transmission" in synthesis: a
remote stereocenter can dictate local reactivity through the chair
conformation, not through any electronic effect — an important
caveat when using acyclic stereocenters to direct reactions (Felkin–Anh
vs chelation models, §4a.4c).

**(e) Diastereoselective epoxidation predict.** mCPBA epoxidizes alkenes
syn (oxygen adds to one face only). For (E)-2-butene the epoxide is
trans-2,3-dimethyloxirane (racemic pair); for (Z)-2-butene the epoxide
is cis (meso, since cis-2,3-dimethyloxirane has a mirror plane).
Regio-/diastereoselectivity with chiral allylic alcohols (Henbest
model: OH directs epoxidation to the H-bonded face via peracid
H-bonding) gives predictable dr improvements — the standard example
that directing effects can be engineered into the reagent rather than
inherited from the substrate.

## 7. Applications

- **Pharmaceuticals**: thalidomide disaster (one enantiomer teratogenic)
  is the canonical lesson; regulatory agencies require stereochemical
  characterization of chiral drugs (D033/D034).
- **Natural products**: nearly all are chiral; total synthesis must
  control absolute configuration (D019/D020).
- **Catalysis**: industrial asymmetric hydrogenation (Knowles, Noyori),
  enzymatic resolution at scale (D064).
- **Materials**: chiral polymers, liquid crystals, OLED emitters,
  chiral stationary phases (D038/D070).
- **Agriculture**: chiral pesticides often have one active enantiomer
  (D076/D078).

## 8. Frontier Research

Atropisomerism in drug design (axially chiral drugs like some kinase
inhibitors); stereodivergent catalysis; enzyme promiscuity and directed
evolution for stereoselective biocatalysis; non-equilibrium stereochemical
control; cryo-EM of enzyme stereochemistry; machine-learning-guided
asymmetric catalyst discovery; dynamic kinetic resolution and
stereoconvergent processes that convert racemic feeds to single enantiomers.

## 8a. Stereochemistry of Pericyclic and Photochemical Reactions

- **Electrocyclic stereospecificity**: thermal 4n systems open/close
  conrotatory, 4n+2 disrotatory (see D017 §7.5). The consequence for
  synthesis: substituent geometry in the starting ring maps uniquely
  onto product double-bond geometry — e.g., electrocyclic opening of
  substituted cyclobutenes gives predictable (E,Z)-hexadienes, and
  Nazarov cyclizations of pentadienyl cations give predictable
  cyclopentenone relative stereochemistry. These are the standard
  stereospecificity proofs used in total synthesis (D019).
- **Sigmatropic stereochemistry**: [3,3]-sigmatropic shifts (Cope,
  Claisen) proceed suprafacially on both allyl fragments → chair-like
  six-membered TSs dominate → predictable relative stereochemistry.
  The Ireland–Claisen and Ireland–Claisen rearrangement of allyl
  ester enolates gives predictable syn/anti products through chair TSs;
  the chair preference is strong enough (~5–10 kJ/mol, approximate) that
  acyclic substrates give high dr.
- **Photochemical stereochemistry**: Paternò–Büchi (carbonyl + alkene
  → oxetane) proceeds from the triplet or singlet excited state with
  predictable suprafacial geometry on the alkene partner but more
  flexible carbonyl orientation; [2+2] photocycloadditions of dienes
  give cubane-type or cyclobutane-fused products with retention of
  alkene geometry (each alkene's substituents stay cis on the new
  cyclobutane). Thymine dimerization in DNA is the biological case —
  adjacent thymines cycloadd to give cis-syn cyclobutane dimers,
  distorting the helix (D020/D030/D083).
- **Enantioselective photochemistry**: chiral sensitizers, chiral
  hydrogen-bonding catalysts, or chiral auxiliaries can bias the two
  enantiotopic faces of a prochiral alkene/ene — asymmetric [2+2] and
  ene reactions are established but generally lower ee than thermal
  asymmetric catalysis; this is an active frontier (D030/D064).
- **Di-π-methane and other photorearrangements**: vinylcyclopropane ↔
  cyclopentene rearrangements can be diastereoselective through chair-
  like TSs; the vinylcyclopropane–cyclopentene rearrangement is used in
  synthesis precisely because it converts alkene geometry into ring
  stereochemistry predictably.

## 9. Cross-Disciplinary Links

D016/D017 (structure, mechanisms, LFERs), D019 (synthetic strategies,
asymmetric synthesis), D020 (natural product stereochemistry), D026/D027
(kinetics, mechanisms), D030 (photochemical stereochemistry), D046/D047
(computation, ML), D051 (symmetry operations formalism), D064 (asymmetric
catalysis), D081/D083 (enzyme and structural biology stereochemistry).

## 9a. Additional Worked Problems — Counting, Symmetry, and Quantitative Stereoselectivity

### 9a.1 Stereoisomer counting with meso and pseudoasymmetric centers

Systematic counting procedure: (i) identify all stereogenic elements
(stereocenters, axes, planes); (ii) compute the maximum 2ⁿ; (iii)
check for internal symmetry that makes some configurations identical
or achiral (meso); (iv) check for pseudoasymmetric centers (r/s) that
do *not* double the count.

**Worked example 1 — 2,3-dibromobutane.** Two stereocenters, n = 2 →
max 4. Configurations: (2R,3R) and (2S,3S) are enantiomers; (2R,3S)
has a mirror plane through C2–C3 midpoint → identical to (2S,3R) and
achiral (meso). Count = 3 stereoisomers: one enantiomeric pair + one
meso. **Worked example 2 — 2-bromo-3-chlorobutane.** Two different
halogens break the symmetry: no meso form → 4 stereoisomers = two
enantiomeric pairs [(2R,3R)/(2S,3S)] and [(2R,3S)/(2S,3R)], all
chiral, each pair diastereomeric to the other pair. **Worked example
3 — a pseudoasymmetric center.** Canonical case: a tetrahedral atom
bearing two ligands that are enantiomorphic (mirror-image but
non-superimposable, e.g., (R)- and (S)-configured arms) plus two
different achiral ligands — designated r/s by the sequence rules.
Interchanging the two enantiomorphic arms converts r↔s but yields the
same compound (the molecule remains achiral overall); pseudoasymmetric
centers therefore add *zero* to the stereoisomer count. Pentitols
(xylitol, ribitol, arabitol) are the textbook family with C3
pseudoasymmetric centers (r/s) — relevant when distinguishing meso
from chiral sugar alcohols (D020 §3.6).

### 9a.2 Fischer projections — manipulation rules worked

Fischer rules: vertical bonds go back, horizontal come forward; a
90° rotation in the plane *inverts* configuration; 180° rotation
preserves it. Worked: D-(+)-glyceraldehyde drawn CHO top, CH₂OH
bottom, OH right, H left → priorities OH(1) > CHO(2) > CH₂OH(3) > H(4);
H is horizontal (toward viewer) → trace 1→2→3: right→top→bottom =
counterclockwise → invert → **R**. Rotating the Fischer 90° gives the
enantiomer (L-(−), S). Two 90° rotations (=180°) restore the original.
Ergosterol/sterol side chains and sugar chemistry are where Fischer
projections are still used; for acyclic molecules wedge-dash or
sawhorse projections are less error-prone — Fischer is retained for
carbohydrates precisely because the vertical-carbon-chain convention
maps directly onto Fischer of the parent aldose.

### 9a.3 Point-group symmetry determines chirality — worked assignments

A molecule is chiral iff it lacks any improper rotation axis (σ, i,
Sn). Quick decision table:

- **trans-1,2-dichlorocyclopropane** (identical Cl): the (1R,2R) and
  (1S,2S) forms have only a C2 axis → chiral enantiomer pair. The
  cis form (1R,2S) has a σ plane → meso, achiral. For cyclopropanes
  the cis/trans assignment to R/S depends on CIP priorities at each
  carbon (Cl > ring-C > ring-C' > H) — verify by drawing, do not
  memorize.
- **trans-cyclooctene**: chiral (no σ, no i); cis-cyclooctene achiral.
  Small trans-cycloalkenes (≤ C7) are too strained to isolate;
  trans-cyclooctene is the smallest isolable trans-cycloalkene —
  a classic example of chirality enforced by ring strain.
- **allene abC=C=Ccd with a≠b and c≠d**: chiral axis; if a=b or c=d,
  achiral. **BINAP-type biaryls**: atropisomerism requires a high
  rotational barrier (>~80 kJ/mol, t½ > hours at RT); electron-rich/
  ortho-substituted biaryls qualify, unhindered biphenyls racemize
  rapidly and are not resolvable (D018 §5a).
- **Tartaric acid**: (2R,3R) and (2S,3S) chiral; meso-(2R,3S) has a
  C2 axis *and* (in the extended zigzag conformer) effectively
  internal compensation — the C2 axis alone does not make it achiral
  (C2 is proper), but the molecule also possesses a mirror plane in
  suitable conformations and is achiral overall because it is
  superimposable on its mirror image via rotation about C2–C3.

### 9a.4 A-values and conformational populations — quantitative

A-values (kJ/mol, cyclohexane, ~298 K): F 0.25, Cl 2.0, Br 2.4, OH 3.8,
OMe 3.1, Ph 11.7, vinyl ~5.4, ethynyl ~1.1, Me 7.3, Et 7.5, iPr 9.2,
tBu ~22 (approximate literature values; verify). Population ratio:
axial:equatorial = exp(−ΔG/RT) = exp(−A/RT). For methylcyclohexane:
exp(−7300/(8.314×298)) = exp(−2.95) ≈ 0.052 → ~95% equatorial.
For tert-butyl: exp(−22000/2478) = exp(−8.88) ≈ 1.4×10⁻⁴ → ~99.99%
equatorial; the tert-butyl group effectively *locks* the ring —
"conformationally anchored" substituent used to probe stereochemistry
of remote centers (menthyl esters in chiral-pool chemistry rely on the
menthyl group freezing one chair).
For dissimilar substituents, sum A-values per chair and compare:
the lower-ΣA chair dominates, often quantitatively (ΔΔG = difference
in ΣA → ratio exp(ΔΔG/RT)). Diequatorial possibilities by position —
memorize via the rule "trans-1,2 / cis-1,3 / trans-1,4 are the
diequatorial-capable pairs," i.e., substituents on opposite faces
for 1,2 and 1,4, same face for 1,3. All other disubstitution patterns
(1,2-cis, 1,3-trans, 1,4-cis) are locked axial-equatorial in both
chairs.

### 9a.5 dr → ΔΔG‡ → ee chain — one calculation, three descriptors

A reaction gives dr = 92:8 (major:minor diastereomers) at 25 °C.
- ΔΔG‡ = RT ln(major/minor) = (8.314×298/1000)·ln(11.5)
  = 2.478 × 2.442 ≈ 6.05 kJ/mol.
- If each diastereomer were formed enantioenriched 95% ee and the two
  pathways were enantiomorphic, overall ee of the major product ≈
  its formation ee (diastereomers don't average); er = 95:5 = 19:1.
- Conversion chain: 90% ee → er = (90+100)/(100−90) = 95:5.
  ee = (er−1)/(er+1) × 100%. For er 19:1 → ee = 18/20 = 90% ✓.
- Curtin–Hammett caveat: if diastereomeric TSs interconvert products
  reversibly, dr is thermodynamic not kinetic — check by varying
  temperature: kinetic dr changes with T (ΔΔH‡ ≠ 0); thermodynamic dr
  also changes but toward the more stable diastereomer as T drops
  (Le Chatelier on ΔH°). Discriminator experiments: quench early vs
  late; add product-isomerization catalyst.

### 9a.6 Anomeric effect — quantitative case

β-D-glucopyranose has all five substituents equatorial and is the
major anomer in water (~64% β vs ~36% α at 25 °C; verify — values
depend on concentration and temperature). For D-glucose the
anomeric effect (electronic preference for axial electronegative
substituent at C1) *opposes* the steric preference; glucose is the
exception where sterics win because four other substituents already
favor β. For D-mannose (C2 epimer), the α-anomer with axial OMe/OR
at C1 is favored — axial anomer predominates despite A-value cost of
~5–8 kJ/mol for axial OR, meaning the anomeric stabilization is
comparable (~4–7 kJ/mol, estimate from populations). Quantitative
use: mutarotation optical rotation follows first-order approach to
equilibrium with k_mutarotation ~ 10⁻³–10⁻² s⁻¹ range depending on
acid/base catalysis — measurable by polarimetry; the equilibrium
constant K = [β]/[α] from rotation extrapolation gives ΔG° between
anomers (~0.7 kJ/mol favoring β for glucose). In non-aqueous solvents
or with aglycones (methyl glycosides), the anomeric effect strengthens
because the exo-anomeric effect (lone-pair donation C1→OR σ*) adds
~2–4 kJ/mol stabilization for the axial orientation — the origin of
"α-selective" glycosylation trends in synthesis (D019/D020).

### 9a.7 ee from chiral HPLC peak areas — worked quantitation

Chiral stationary-phase HPLC resolves enantiomers as two peaks. If
the major enantiomer elutes at t_R = 8.4 min and the minor at
11.2 min, integrate peak areas: A_major = 1,847,300 counts·s,
A_minor = 123,150 counts·s. Enantiomeric ratio er = 1847300/123150
≈ 15.0:1 → ee = (15−1)/(15+1) × 100% = 87.5% ee. Verify detector
linearity (UV at the analyte's λ_max, same ε for both enantiomers —
enantiomers have identical spectra in achiral media, so area ratio =
molar ratio exactly). Pitfalls: (i) peak overlap inflates the minor
enantiomer — check resolution Rs ≥ 1.5; Rs = 2(t₂−t₁)/(w₁+w₂) with
baseline widths; (ii) racemization during analysis (some compounds
racemize on the column, especially at elevated T or with acidic
mobile phases); (iii) enantiomeric impurity in the chiral selector
giving a non-zero baseline — always run an authentic racemate to
confirm equal-area baseline. For ¹H NMR with a chiral shift reagent
or chiral solvating agent, the same math applies to integrated
signals, but accuracy degrades below ~90% ee unless the shift
separation exceeds ~3× line width.

### 9a.8 Ring-fusion stereochemistry — cis vs trans decalin worked

Decalin (bicyclo[4.4.0]decane): cis-decalin has one ring fusion
hydrogen axial and one equatorial (a,e fusion), trans-decalin has
diequatorial fusion (e,e). Consequences: (i) trans-decalin is rigid
— the second ring locks the first chair; cis-decalin undergoes
ring flip interconverting axial/equatorial fusion positions. (ii)
Stability: trans-decalin is ~11 kJ/mol more stable than cis (the
cis fusion forces one axial–axial-like interaction at the bridge —
approximate literature value; verify). (iii) Natural steroids are
almost all *trans*-fused A/B and B/C rings for this reason, but the
C/D ring is often cis — biosynthesis controls fusion geometry via
the cyclization TS, not thermodynamics alone. (iv) Chirality check: trans-decalin carries bridgehead descriptors
(4aR,8aS) — the R,S pairing is meso-like and the molecule is
achiral (it also possesses internal symmetry in its rigid chair
conformers). cis-Decalin formally corresponds to (4aR,8aR) and
(4aS,8aS) — a pair of enantiomeric chairs, but they interconvert
rapidly through the ring flip, so cis-decalin is optically inactive
at ambient temperature. Both unsubstituted decalins are achiral;
substitution breaks the symmetry quickly (e.g., trans-2-methyldecalin
is chiral). Standard exam trap: count stereocenters, then check
symmetry *and* conformational mobility before claiming chirality.

### 9a.9 Predicting dr for a nucleophilic addition — worked

Substrate: 4-tert-butylcyclohexanone + NaBH₄. The t-Bu group locks
the ring chair (A ≈ 22 kJ/mol, §9a.4). Hydride attacks the carbonyl
preferentially from the face *anti* to the tert-butyl group: the
face syn to t-Bu suffers 1,3-diaxial-like steric strain in the TS.
Axial delivery of H⁻ places the new C–H bond axial and the resulting
alcohol equatorial; the blocked equatorial attack would give the
axial alcohol. Literature result for NaBH₄/4-tert-butylcyclohexanone:
~85% equatorial alcohol (dr ≈ 5.7:1 → ΔΔG‡ ≈ RT ln 5.7 ≈ 4.4 kJ/mol
at 298 K; verify per conditions). L-selectride (bulkier) raises the
equatorial-alcohol fraction; Luche conditions (CeCl₃/NaBH₄) reverse
the outcome, delivering axial alcohol through chelation control —
reagent control can override substrate control (D019 §8). Because
the t-Bu-locked chair essentially does not flip on the reaction
timescale, the dr is set by a single-chair TS comparison; for
4-methylcyclohexanone (A = 7.3 kJ/mol) the ring still flips rapidly
and dr falls to roughly 65:35 — the quantitative signature of
weaker substrate control.

### 9a.10 Double stereodifferentiation — matched vs mismatched pairs

When both substrate and reagent are chiral, two diastereomeric TSs
compete for each enantiomer of product. "Matched" pair (substrate
configuration and chiral auxiliary/reagent bias the same face) gives
high dr/ee; "mismatched" gives low. Quantitative example: reduction
of (S)-2-methylcyclohexanone with (R)-BINAP-Ru catalyst vs (S)-catalyst
— the two combinations give er differing by ~10²–10³ in ΔΔG‡ terms
(specific values system-dependent; verify). The mnemonic: convert
ee → ΔΔG‡ = RT ln[(1+ee)/(1−ee)]; at 95% ee, ΔΔG‡ ≈ 7.4 kJ/mol at
298 K (RT·ln19 = 2.478×2.944 ≈ 7.3). Double stereodifferentiation is
the basis of "chiral relay" strategies (Enders' SAMP hydrazone,
Evans oxazolidinones, Oppolzer sultams — D019 §8a): the auxiliary
converts a substrate-controlled problem into a reagent-controlled
one with predictable, often >99:1, selectivity. The cost side is
quantitative too: auxiliary recovery and the extra two steps
(attach/remove) each multiply the overall yield penalty — a 90% ee
reaction at 80% yield over 3 steps is often beaten by a 70% ee direct
route at 1 step once purification of diastereomers is priced in.

### 9a.11 Optical rotation and enantiomeric excess — a sanity check

Specific rotation [α] is additive over enantiomers:
observed rotation = ee × [α]pure (for the major enantiomer).
If a sample of (S)-ibuprofen shows [α]obs = +12.5° at c = 1.0 g/100mL
in chloroform (path 1 dm) and [α]pure(S) = +53.4° (sign depends on
enantiomer and solvent — verify literature value; (S)-ibuprofen is
the active eutomer), then ee = 12.5/53.4 ≈ 23% — a partially resolved
sample. Caveats: (i) [α] is wavelength-, temperature-, and
concentration-dependent — always quote conditions; (ii) nonlinearity
at high concentration (aggregation) can fake low ee — dilute and
re-measure; (iii) optical purity ≠ chemical purity — an optically
pure sample can contain achiral impurities; chiral HPLC (§9a.7) is
the orthogonal check. For racemic resolution by diastereomeric salt
formation: the ee of the resolved free base depends on the de of
the diastereomeric salt pair and on the completeness of the second
crystallization — classical resolution typically needs several
recrystallizations to reach >99% ee because each crop recovers only
the less-soluble diastereomer while the mother liquor retains the
other (D019 for industrial resolution economics).

## 10. Glossary (selected)

- **Chirality** — non-superimposability on mirror image; requires absence
  of improper symmetry.
- **Enantiomer/diastereomer/conformer** — stereoisomer classes.
- **Stereocenter/element** — atom/axis/plane generating chirality.
- **CIP rules** — R/S priority assignment.
- **E/Z** — alkene geometry descriptors.
- **ee/er** — enantiomeric excess/ratio.
- **Stereoselective/stereospecific** — preferential vs mechanism-determined
  stereochemistry.
- **Atropisomer** — conformationally stable axial stereoisomer.
- **Meso** — achiral molecule with stereocenters.
- **Racemate** — 1:1 enantiomer mixture.

## 11. Major Equations and Rules

- CIP sequence rules (priority 1–4; R clockwise / S counterclockwise).
- E/Z assignment from high-priority substituent positions.
- Maximum stereoisomers 2ⁿ (n stereocenters), corrected for meso.
- ee = (major − minor)/(major + minor) × 100%.
- Karplus relation for ³J(H–C–C–H) vs dihedral angle (NMR stereochemistry).
- Woodward–Hoffmann: 4n conrotatory / 4n+2 disrotatory (thermal).
- Curtin–Hammett governs conformer/product ratios under fast equilibration.

## 12. Bibliography (selected)

- Eliel & Wilen, *Stereochemistry of Organic Compounds* — the standard reference.
- Clayden, Greeves, Warren, *Organic Chemistry*, ch. on stereochemistry.
- Prelog & Helmchen, *Angew. Chem. Int. Ed.* 1982 — CIP rules extension.
- Fleming, *Pericyclic Reactions*; Carey & Sundberg Part A.
- Knowles/Noyori/Sharpless Nobel lectures (2001) for asymmetric catalysis.
- IUPAC Gold Book — stereochemical terminology.
