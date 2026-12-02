---
title: "D013 — Organometallic Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D013_organometallic.md
document_type: document
last_reviewed: 2026-11-24
---
# D013 — Organometallic Chemistry
- Domain ID: D013
- Department: III — Inorganic, Coordination and Organometallic Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 expansion: Fischer vs Schrock carbene
  continuum, TON/TOF catalyst-lifetime calculation, associative vs
  dissociative substitution rate laws, Grignard mechanism, living
  polymerization DPn calculation; v0.3 expansion: Monsanto acetic-acid
  cycle, Heck and Sonogashira mechanisms, carbene transfer, nitrosyl/N2
  complexes, unusual electron-count cases, additional frontier topics)
- Authoring agent: Specialist C
- Status: draft
- Cross-references: D001, D003, D009, D011, D012, D014, D016, D018, D019, D026, D027, D029, D033, D046, D053, D064, D065, D067, D070, D098, D099

## 1. Definition and scope

Organometallic chemistry studies compounds containing direct bonds between a metal and a carbon atom, together with closely related compounds in which carbon-based ligands interact strongly without a conventional M–C sigma bond. The field includes metal carbonyls, metal alkyls and aryls, hydrides, olefin and alkyne complexes, carbene and alkylidene complexes, metallocenes, metal clusters, and bioorganometallic species.

The central organizing problem is to connect metal electron count, oxidation state, coordination number, ligand bonding mode, and geometry to reactivity. Organometallic chemistry is therefore inseparable from coordination chemistry (D012), organic chemistry (D016–D020), catalysis (D029), homogeneous catalysis and asymmetric catalysis (D064), polymer chemistry (D065), and computational chemistry (D046).

## 2. Historical development

The discovery of metal carbonyls in the nineteenth century and Zeise’s salt established that metals could form stable compounds with organic molecules. Grignard reagents extended metal–carbon chemistry into synthesis. The twentieth century developed ligand field and electron-counting descriptions, discovered ferrocene, defined oxidative addition and reductive elimination, and established homogeneous catalysis through metal carbonyl and alkene complexes.

Nobel-recognized advances included Ziegler–Natta polymerization, Wilkinson hydrogenation catalysts, and palladium-catalyzed cross-couplings. Modern organometallic chemistry includes single-site catalysts, carbene complexes, low-valent main-group compounds, bioorganometallic enzymes, and computationally designed catalysts.

## 3. Definitions and classifications

### 3.1 Organometallic compounds

An organometallic compound contains at least one metal–carbon bond. Compounds such as metal cyanides, carbides, carbonates, and alkoxides may be included depending on convention; IUPAC usage distinguishes organometallic compounds from coordination compounds, but boundaries are context-dependent. Alkyl, aryl, vinyl, alkynyl, acyl, carbene, and olefin ligands are common carbon donors.

### 3.2 Ligand hapticity and bonding modes

Hapticity describes how many atoms of a ligand are bound. η1 ligands bind through one atom; η2 olefins bind through two carbon atoms; η5 cyclopentadienyl and η6 arenes bind through delocalized π systems. A ligand can be L-type (neutral two-electron donor), X-type (anionic one-electron donor in ionic counting), or LX-type and related classifications. These labels are bookkeeping conventions and do not imply a unique physical description.

### 3.3 Oxidation state and d-electron count

Oxidation state assigns ligand electrons to the more electronegative atom. In ionic electron counting, a metal’s d-electron count is the group number minus oxidation state. For example, Fe(0) in Fe(CO)5 is group 8, d8; Fe(II) in ferrocene is d6. Ligand electron donations then give total valence electron count.

### 3.4 Coordination number and geometry

Organometallic complexes may be 14-, 16-, or 18-electron species, but no single electron count is universally stable. 18-electron complexes are common for saturated octahedral carbonyls and many low-valent complexes; 16-electron square-planar d8 complexes can be reactive intermediates or stable catalysts; 14-electron species are often highly reactive.

## 4. Electron counting

### 4.1 Neutral/covalent method

In the neutral method, count the metal’s group number, add electrons donated by neutral ligands, and treat radicals or anionic ligands according to their neutral-atom equivalents. For example:

- Cr(CO)6: Cr group 6 + 6 CO × 2e = 18e.
- Fe(CO)5: Fe group 8 + 5 CO × 2e = 18e.
- Ni(CO)4: Ni group 10 + 4 CO × 2e = 18e.
- Ferrocene Fe(C5H5)2: Fe group 8 + 2 Cp radicals × 5e = 18e.

### 4.2 Ionic method

In the ionic method, determine oxidation state and d-electron count, then add ligand donations. For [Fe(CN)6]4−, six CN− ligands give total ligand charge −6, so Fe is +2 (d6); six cyanides donate 12e; total = 6 + 12 = 18e — a saturated, substitution-inert complex.

For [Mn(CO)5(CH3)], neutral method: Mn group 7 + 5 CO × 2e + CH3 radical 1e = 18e. Ionic method: CH3− makes Mn +1 (d6) + 5 CO × 2e + CH3− 2e = 6 + 10 + 2 = 18e. Both agree.

### 4.3 Effective atomic number

The effective atomic number (EAN) rule seeks noble-gas configuration. It is equivalent to the 18-electron rule for transition metals when all valence shell orbitals are considered. Exceptions arise from π-backbonding, metal–metal bonding, coordinative unsaturation, and unusual oxidation states.

## 5. Ligand classes

### 5.1 σ-donor ligands

Alkyl, aryl, hydride, halide, amine, phosphine, and N-heterocyclic carbene ligands donate electron density through σ orbitals. Strong σ donors and good π acceptors stabilize low oxidation states; π donors stabilize high oxidation states.

### 5.2 π-acceptor ligands

CO, CN−, NO+, alkenes, alkynes, and related ligands accept electron density into π* orbitals. Backbonding strengthens M–L bonding, weakens internal ligand bonds, and tunes the metal’s electron density. Carbon monoxide is the archetypal π-acceptor.

### 5.3 Carbene and alkylidene ligands

N-heterocyclic carbenes (NHCs) are stable singlet carbenes used as strong σ donors with modest π effects. Alkylidenes (Fischer or Schrock type) contain metal-carbon double-bond character and participate in olefin metathesis, cyclopropanation, and C–H activation.

### 5.4 Olefin and alkyne complexes

Alkene binding depends on donation from the C=C π bond and back-donation into π*. Electron-poor alkene complexes are weaker; electron-rich metal centers bind more strongly. Alkyne complexes can be η2 or η1 depending on electronics and structure.

### 5.5 Hydride and alkyl ligands

Metal hydrides participate in hydrogenation, hydroformylation, and protonolysis. Alkyl ligands undergo β-hydride elimination, migratory insertion, reductive elimination, and C–H activation. Their stability is often kinetic; many metal alkyls decompose thermally but can be isolated under appropriate conditions.

## 6. Structure and bonding of representative classes

### 6.1 Metal carbonyls

Metal carbonyls are neutral or anionic complexes of CO. Mononuclear examples include Ni(CO)4, Fe(CO)5, and Cr(CO)6. Polynuclear carbonyls contain metal–metal bonds and bridging CO ligands, e.g., Co2(CO)8 and Fe3(CO)12. Carbonyl stretching frequencies in IR spectroscopy report electron density and bonding mode.

### 6.2 Metallocenes

Metallocenes contain two cyclopentadienyl ligands bound to a metal. Ferrocene, Fe(C5H5)2, is an 18-electron sandwich compound with aromatic Cp rings. Other metallocenes include nickelocene, cobaltocene, and chromocene; their electronic structures and redox chemistry differ substantially. Substituted metallocenes are precursors to olefin polymerization catalysts.

### 6.3 Metal alkyls and aryls

Metal alkyls contain M–C σ bonds. Simple alkyls may be unstable toward β-hydride elimination or reductive elimination. Stabilization strategies include bulky ligands, absence of β-hydrogens, and electron-poor or electron-rich metal centers.

### 6.4 Carbene complexes

Fischer carbenes are typically electrophilic and found on low-valent metals with π-acceptor co-ligands. Schrock alkylidenes are nucleophilic and found on high-valent early-transition metals. The distinction is a continuum and depends on ligand environment.

## 7. Fundamental reaction mechanisms

### 7.1 Oxidative addition

Oxidative addition (OA) increases metal oxidation state by two units and coordination number by two, often adding two X-type ligands or one LX-type ligand. It is common for electron-rich, low-valent metals.

For Vaska’s complex, a square-planar Ir(I) complex:

    IrCl(CO)(PPh3)2 + H2 → IrCl(H)2(CO)(PPh3)2.

Atoms balance: Ir, Cl, C, O, P, H and charge neutrality are preserved. Ir oxidation state changes from +1 to +3; coordination number increases from four to six; electron count changes from 16 to 18.

Oxidative addition of an alkyl halide gives an oxidatively added alkyl/halide product:

    IrCl(CO)(PPh3)2 + CH3I → IrCl(CH3)(I)(CO)(PPh3)2.

This equation balances atoms and charge. The products are illustrative; actual products and geometries depend on conditions.

OA of a C–H bond can be written generically:

    M + R–H → M(H)(R).

Such reactions are central to C–H activation but require specific metal, ligand, and substrate properties.

### 7.2 Reductive elimination

Reductive elimination (RE) is the microscopic reverse of OA: two ligands combine and leave, decreasing oxidation state by two and coordination number by two. It often requires cis-disposed groups on the metal.

The reverse of H2 addition is

    IrCl(H)2(CO)(PPh3)2 → IrCl(CO)(PPh3)2 + H2,

and the reverse of methyl iodide addition is

    IrCl(CH3)(I)(CO)(PPh3)2 → IrCl(CO)(PPh3)2 + CH3I.

These equations are balanced for atoms and charge.

### 7.3 Migratory insertion

Migratory insertion moves a ligand from metal to a coordinated unsaturated ligand, or inserts an unsaturated ligand into an M–X bond. A carbonyl insertion example is:

    Mn(CO)5(CH3) + CO → Mn(CO)5(C(O)CH3).

Atoms and charge balance. This is often followed by reductive elimination or nucleophilic attack to form products.

For an alkene insertion into an M–R bond:

    M–R + CH2=CHR′ → M–CH2–CH(R)(R′),

representing insertion of the alkene into the metal–carbon bond. The notation is generic and hides stereochemistry, regioselectivity, and ligand effects.

### 7.4 β-Hydride elimination

β-Hydride elimination transfers a hydrogen atom from a β-carbon to the metal while forming an alkene:

    M–CH2–CH3 → M–H + CH2=CH2.

This generic equation balances atoms and charge if M is treated as a metal fragment with unchanged charge. It is a key decomposition pathway for metal alkyls and a microscopic reverse of alkene hydrometallation.

### 7.5 α-Elimination and carbene formation

α-Elimination removes two groups from the same carbon or produces a carbene by eliminating a small molecule. For example, metal alkylidene formation can occur through α-hydrogen abstraction; details depend on metal and ligands.

### 7.6 Homolytic and heterolytic cleavage

Metal–metal bonds and M–X bonds can cleave homolytically or heterolytically. Homolysis gives radicals; heterolysis gives ions or polar fragments. These pathways control polymerization, radical reactions, and photochemical organometallic chemistry.

### 7.7 Ligand substitution and dissociation

Organometallic reactions often require ligand dissociation to create a vacant site. Dissociative mechanisms dominate many 18-electron carbonyls; associative mechanisms are possible for coordinatively unsaturated complexes. Solvent, pressure, temperature, and ligand concentration determine rates.

### 7.8 Protonolysis and hydrogenolysis

Protonolysis cleaves an M–C or M–X bond with acid. For a methyl-metal fragment treated as a neutral bookkeeping unit,

    M–CH3 + HCl → M–Cl + CH4,

which balances atoms and charge when M represents a fixed metal-ligand fragment. In a real complex, counterions, solvent, and the exact charge of M must be included.

Hydrogenolysis cleaves bonds with H2:

    M–CH3 + H2 → M–H + CH4.

Again, this is a schematic stoichiometric equation; oxidation-state and electron-count bookkeeping must be applied to the full complex.

These reactions are important in hydrogenation and catalyst activation but are condition-dependent.

## 8. Stereochemistry and mechanism constraints

Oxidative addition to alkenes is often stereospecific: cis addition of H2 or related fragments to a coordinated alkene can produce cis products. Reductive elimination generally requires the two departing groups to be cis on the metal. Migratory insertion preserves stereochemical information in many cases, but isomerization can scramble it.

The geometry of intermediates is crucial. Square-planar d8 complexes undergo associative substitution through five-coordinate intermediates; octahedral complexes may dissociate or exchange ligands through lower-coordinate intermediates. Computational studies are often needed to distinguish concerted, stepwise, and solvent-assisted pathways.

## 9. Thermodynamics and kinetics

Bond dissociation energies, redox potentials, ligand binding constants, and activation parameters determine whether an organometallic reaction is thermodynamically favorable and kinetically accessible. Electron-rich metals favor oxidative addition; electron-poor metals favor reductive elimination. Strong π-acceptor ligands stabilize low oxidation states; strong σ donors can stabilize high oxidation states.

The 18-electron rule is a guideline, not a law. Stable 16-electron complexes include many square-planar d8 species and coordinatively unsaturated catalysts. Stable 14-electron species exist when steric and electronic factors compensate.

## 10. Experimental and computational methods

Organometallic characterization uses NMR (including variable-temperature and heteronuclear NMR), IR spectroscopy for CO stretches, X-ray crystallography for solid-state structures, mass spectrometry for molecular ions, EPR for paramagnetic species, cyclic voltammetry for redox potentials, and kinetic isotope effects for mechanism. Air-sensitive compounds require glovebox or Schlenk techniques; detailed safe handling belongs to safety archives.

Computational chemistry uses DFT, ab initio methods, molecular dynamics, and machine-learning potentials to predict geometries, energies, transition states, and spectra. Results should be validated against experimental structures and kinetics.

## 11. Applications

Organometallic chemistry underpins homogeneous catalysis, olefin polymerization, hydroformylation, hydrogenation, carbonylation, cross-coupling, olefin metathesis, C–H activation, fine-chemical synthesis, and bioorganometallic research. Catalysts such as Wilkinson’s catalyst, Grubbs catalysts, and palladium cross-coupling catalysts are landmark examples; their mechanisms remain active research areas.

In materials chemistry, organometallic precursors are used for chemical vapor deposition, atomic layer deposition, and nanoparticle synthesis. In bioinorganic chemistry, vitamin B12 contains a cobalt–carbon bond and participates in radical rearrangements.

## 12. Safety and hazard notes

Organometallic compounds can be pyrophoric, air-sensitive, moisture-sensitive, toxic, or carcinogenic. Metal carbonyls may release CO; metal alkyls can decompose violently; some catalysts contain toxic metals or ligands. All handling requires appropriate engineering controls, inert atmospheres where needed, and compliance with current safety data sheets and institutional protocols. This treatise does not provide operational synthesis procedures.

## 13. Frontier research

Frontier topics include Earth-abundant metal catalysts, photoredox and electrochemical organometallic reactions, carbene and nitrene transfer, C–H functionalization, enantioselective catalysis, single-site polymerization catalysts, organometallic polymers, bioorganometallic enzymes, and computational catalyst discovery. Open challenges include catalyst lifetime, selectivity under practical conditions, mechanism elucidation under operando conditions, and replacing precious metals.

## 14. Cross-disciplinary links

Organometallic chemistry links to inorganic chemistry through ligand-field and coordination concepts; organic chemistry through C–C and C–H bond formation; physical chemistry through kinetics and thermodynamics; catalysis through mechanism and surface/molecular interfaces; materials chemistry through precursors and thin films; and computational chemistry through electronic structure and reaction modeling.

## 15. Additional mechanistic and structural detail

### 15.1 σ-Bond metathesis

For d0 early-transition-metal and f-block complexes, classical oxidative addition is often inaccessible because the metal cannot readily change oxidation state. σ-Bond metathesis provides an alternative four-center pathway in which bonds exchange without a change in formal oxidation state. It is common for alkyl, hydride, and alkene ligands on d0 metals and for some lanthanide complexes.

The reaction is highly sensitive to ligand sterics and metal electrophilicity. Mechanistic assignment requires kinetic isotope effects, labeling studies, and computational transition-state searches; a balanced stoichiometric equation alone cannot distinguish concerted, stepwise, or solvent-assisted pathways.

### 15.2 Metal clusters and metal–metal bonds

Transition-metal clusters contain two or more metal atoms linked directly or through bridging ligands. Metal–metal bonding can be described by electron counting, molecular orbital theory, and the polyhedral skeletal electron pair approach. Clusters such as Rh6(CO)16 and Os3(CO)12 illustrate metal carbonyl cluster chemistry, but exact electron counts and bonding descriptions depend on structure and oxidation-state assignment.

Cluster reactions include CO substitution, oxidative addition at a single metal or across a metal–metal bond, reductive elimination, hydride migration, and cluster fragmentation/recombination. These processes are relevant to catalysis and organometallic synthesis but require case-specific structural data.

### 15.3 Main-group organometallic chemistry

Organolithium, Grignard, organoboron, organotin, and organosilicon compounds are central to organic synthesis. Although not transition-metal organometallics in the narrowest sense, they share M–C bonding concepts, aggregation equilibria, and ligand effects. Grignard reagents often exist as aggregates in ethereal solvents; aggregation state affects reactivity and must be specified when discussing mechanisms.

### 15.4 Polymerization and chain-growth mechanisms

Ziegler–Natta and metallocene catalysts polymerize alkenes through repeated migratory insertion of coordinated alkene into a metal–alkyl bond. A simplified propagation step is

    M–P + CH2=CHR → M–CH2–CH(R)–P,

where M–P represents a metal–polymeryl bond and the product is a new metal–alkyl bond after insertion. This notation is schematic; regioselectivity, chain termination, and catalyst-site structure determine polymer microstructure.

Copolymerization, chain walking, β-hydride elimination, and chain transfer determine molecular weight and branching. Detailed mechanisms vary among catalyst families and require experimental and computational evidence.

### 15.5 Quantitative kinetics

Organometallic rates are often analyzed with transition-state theory:

    k = (k_B T/h) exp(−ΔG‡/RT),

where kBT/h is the thermal frequency factor, ΔG‡ is activation free energy, R is the gas constant, and T is temperature. Eyring analysis gives ΔH‡ and ΔS‡ from temperature-dependent rates; negative ΔS‡ often indicates associative pathways, while positive ΔS‡ can indicate dissociative or solvent-release pathways, but interpretations are not definitive without other evidence.

## 16. Ligand design and catalyst optimization

Catalyst design tunes steric bulk, electronic effects, bite angle, hemilability, and secondary interactions. Bulky ligands can suppress β-hydride elimination or favor monomeric species; π-acceptor ligands stabilize low oxidation states; σ-donor ligands can accelerate reductive elimination or stabilize high oxidation states. Chelating ligands improve stability but may block substrate access.

Quantitative ligand parameters include Tolman electronic parameters, cone angles, buried volumes, and computed descriptors. These parameters correlate with reactivity but do not replace mechanistic studies. High-throughput experimentation and machine learning are increasingly used to explore ligand spaces, but predicted performance must be validated experimentally.

## 17. Worked examples

### 17.1 Electron counting: a systematic worked set

**Ferrocene, Fe(C5H5)2.** Neutral method: Fe group 8; each η5-Cp is a 5-electron donor (C5H5 radical); total = 8 + 2×5 = 18e. Ionic method: Cp− is a 6-electron donor (LX2-type in ionic counting); Fe is +2, d6; total = 6 + 2×6 = 18e. Both agree — this consistency check is mandatory before using electron count to argue stability.

**Vaska’s complex, IrCl(CO)(PPh3)2.** Neutral method: Ir group 9 + Cl radical 1 + CO 2 + 2 PPh3 × 2 = 9 + 1 + 2 + 4 = 16e. Ionic method: Cl− gives Ir +1, d8; 8 + 2 (Cl−) + 2 (CO) + 4 (PPh3) = 16e. The 16-electron count explains its square-planar geometry and reactivity toward oxidative addition.

**[Fe(CN)6]4−** (coordination compound, D012, included here for comparison): ionic method — Fe +2, d6; 6 CN− × 2e = 12e; total 18e. It is saturated and substitution-inert.

**Mn(CO)5CH3.** Neutral: Mn 7 + 5 CO × 2 + CH3· 1 = 18e. Ionic: CH3− gives Mn +1, d6; 6 + 10 + 2 = 18e. Consistent.

**Wilkinson’s catalyst RhCl(PPh3)3:** Rh group 9 + Cl 1 + 3 PPh3 × 2 = 16e; square-planar Rh(I), d8 — the canonical 16-electron catalyst.

### 17.2 Wilkinson-catalyzed hydrogenation: full catalytic cycle

The accepted mechanism for [RhCl(PPh3)3] + H2 + alkene proceeds through five organometallic steps:

1. **Dissociation:** RhCl(PPh3)3 ⇌ RhCl(PPh3)2 + PPh3. The 14-electron fragment is the active species; the equilibrium lies far toward the 16-electron resting state, so excess PPh3 inhibits the reaction — a classic saturation/inhibition signature.
2. **Oxidative addition of H2:** Rh(I)Cl(PPh3)2 + H2 → Rh(III)(H)2Cl(PPh3)2, an 18-electron octahedral dihydride. Oxidation state +1 → +3; coordination number 4 → 6.
3. **Alkene coordination:** the 16-electron fragment after PPh3 loss or direct coordination gives Rh(III)(H)2Cl(alkene)(PPh3)n — an 18-electron alkene hydride.
4. **Migratory insertion (hydride transfer):** one Rh–H inserts into the coordinated C=C, giving a Rh–alkyl: Rh–CH2–CH(R)–. Stereochemistry: syn addition of H and Rh across the double bond.
5. **Reductive elimination:** the second hydride and the alkyl couple and leave as alkane, regenerating Rh(I): Rh–CH2CH(R)–H → RhCl(PPh3)n + CH3CH2R-type product.

Net: alkene + H2 → alkane. Every step is microscopic-reverse consistent: oxidative addition is reversed by reductive elimination of H2 or alkane. The rate law is typically rate = k[alkene][H2][Rh]/([PPh3] + const) — consistent with the dissociative mechanism; deviations signal alternative pathways. This cycle is the template for understanding hydroformylation and hydrogenation mechanisms generally (D029).

### 17.3 Simplified hydroformylation cycle (Rh)

Hydroformylation converts alkene + CO + H2 → aldehyde. A simplified Rh(I) cycle:

1. H2 oxidative addition to a Rh(I) hydride precursor → Rh(III) dihydride.
2. Alkene coordination and migratory insertion into Rh–H → Rh–alkyl.
3. CO coordination (associative or after dissociation) → Rh–acyl after migratory insertion of CO into Rh–alkyl.
4. H2 oxidative addition to the acyl complex → dihydride-acyl.
5. Reductive elimination of aldehyde, regenerating Rh(I) hydride.

Net: RCH=CH2 + CO + H2 → RCH2CH2CHO (linear) or branched aldehyde. Regioselectivity (linear vs branched) is controlled by ligand sterics and electronics — bulky phosphites favor linear products. Industrial processes (oxo chemistry) are covered in D036.

### 17.4 Ziegler–Natta / metallocene propagation step in detail

For a group-4 metallocene catalyst (e.g., zirconocene dichloride activated by methylaluminoxane), the active species is a cationic Zr(IV) alkyl. Propagation:

    Cp2Zr+–CH3 + CH2=CH2 → Cp2Zr+–CH2CH2CH3 (migratory insertion).

Each turnover inserts one alkene into the Zr–C bond and regenerates a Zr–alkyl. Chain transfer occurs by β-hydride elimination (giving vinyl-terminated chains and a Zr–H that reinitiates) or by chain transfer to aluminum. Stereoselectivity (isotactic vs syndiotactic polypropylene) is controlled by the symmetry of the metallocene framework — a triumph of ligand design (D065). The elementary insertion step is microscopic-reverse related to β-hydride elimination and chain walking; detailed mechanism remains an active computational and experimental topic.

### 17.5 Oxidative addition stereochemistry: a worked example

For Vaska’s complex + H2, the product IrCl(H)2(CO)(PPh3)2 places the two hydrides cis. The microscopic reverse (reductive elimination of H2) requires the two hydrides to be cis; a trans-dihydride would have to isomerize first. This is why reductive elimination rates correlate with the ease of achieving cis geometry. For OA of CH3I, the product retains the geometry of approach; retention/inversion at carbon in OA of alkyl halides to late metals is diagnostic of SN2-like vs radical pathways — mechanism assignment requires labeling and kinetic data, not just balanced equations.

## 18. Extended derivations

### 18.1 Origin of the 18-electron rule

A transition metal has nine valence orbitals (five (n−1)d, one ns, three np), accommodating 18 electrons. The 18-electron rule states that thermodynamically stable, substitution-inert complexes tend to fill all nine. It follows naturally for ligands that are pure σ donors/acceptors in octahedral or tetrahedral geometries but breaks down when: (a) strong π-backbonding stabilizes electron counts other than 18 (e.g., metal–metal multiple bonds in clusters); (b) coordinative unsaturation is required for reactivity (16e catalysts); (c) sterics prevent ligand addition; (d) the metal is early or main-group where the rule does not apply; (e) the complex is paramagnetic with unusual spin states. The rule is best used as a bookkeeping consistency check rather than a predictor of stability.

### 18.2 Tolman parameters and ligand quantification

Ligand effects are quantified empirically: Tolman electronic parameter ν (CO stretching frequency of Ni(CO)3L, cm−1) measures ligand donor/acceptor ability — lower ν means stronger donor; Tolman cone angle θ measures steric bulk; buried volume %Vbur (from DFT) gives a modern buried-volume measure. These correlate with rates and selectivities across catalyst series but are ligand-set- and complex-specific; they do not transfer directly between metals of different classes. A worked comparison: PMe3 (ν ≈ 2064 cm−1) is a stronger donor than PPh3 (ν ≈ 2068.9 cm−1, approximate literature values — verify) and less bulky by cone angle; P(t-Bu)3 is far bulkier (cone angle ~182° vs ~145° for PPh3) but electronically similar. These descriptors feed quantitative structure–activity relationships (D047, D064).

### 18.3 Eyring analysis: worked example

For a first-order dissociative substitution with k = 1.0×10−4 s−1 at 298 K, kBT/h ≈ 6.21×10^12 s−1, so ΔG‡ = RT ln(kBT/(hk)) = (8.314×298)·ln(6.21×10^12/1.0×10−4) J mol−1 = 2479·ln(6.21×10^16) ≈ 2479×38.67 ≈ 95.8 kJ mol−1. Measuring k at several temperatures and plotting ln(k/T) vs 1/T gives slope −ΔH‡/R and intercept ln(kB/h) + ΔS‡/R. A positive ΔS‡ supports dissociative activation; a negative ΔS‡ supports associative. These are mechanistic evidence, not proof — solvent reorganization and ion pairing contribute.

### 18.4 Bond dissociation energy bookkeeping

Average M–C bond dissociation energies follow qualitative trends: M–H > M–CH3 > M–aryl in many systems (unverified generalization; actual values depend on metal and coligands). Thermodynamic feasibility of reductive elimination can be estimated from BDE differences: RE of R–R′ from M(R)(R′) is favorable when BDE(R–R′) exceeds the sum of M–R and M–R′ bond energies adjusted for the M–M or M–L bonds formed in the product. Because BDEs are defined for homolytic cleavage in the gas phase, solution-phase values differ by solvation and ion-pairing effects; use them for trends, not quantitative prediction.

## 19. Additional subtopics

### 19.1 C–H activation mechanisms

C–H activation proceeds by several distinct pathways: (a) oxidative addition to give M(H)(R), common for electron-rich late metals; (b) σ-bond metathesis for d0/f-block metals (section 15.1); (c) concerted metalation–deprotonation (CMD), where a base assists C–H cleavage without formal OA; (d) 1,2-addition across M=X bonds (alkylidenes, nitrido). Mechanism assignment requires kinetic isotope effects (kH/kD), labeling, and DFT transition states; many textbook “C–H activation" reactions are actually CMD rather than OA. This connects to D027 (mechanisms) and D064 (asymmetric C–H functionalization).

### 19.2 Carbene and alkylidene classification continuum

Fischer carbenes (low-valent metals, π-acceptor coligands, electrophilic carbene carbon) and Schrock alkylidenes (high-valent early metals, nucleophilic carbene carbon) are endpoints of a continuum. Diagnostic features: Fischer carbenes have π-acceptor ligands (CO, phosphines) and the carbene carbon bears π-donor heteroatom substituents (OR, NR2); Schrock alkylidenes have π-donor coligands (Cp, alkoxides) and alkyl/aryl substituents on carbon. NHCs are singlet carbenes that are strong σ donors with little π backbonding — a third, distinct class. Olefin metathesis catalysts (Schrock Mo/W alkylidenes, Grubbs Ru carbenes) exploit the alkylidene manifold; details in D065 and D098.

### 19.3 Fluxionality and dynamic NMR

Organometallic complexes are often fluxional: Berry pseudorotation in 5-coordinate species, turnstile rotation in clusters, CO site exchange in carbonyls, and allyl hapticity changes (η1 ↔ η3) occur on NMR timescales. Variable-temperature NMR coalescence gives activation parameters for these processes; the same methods diagnose associative vs dissociative substitution when ligand exchange is fast. This is a quantitative bridge between structure and mechanism (D087).

### 19.4 Bioorganometallic chemistry

Vitamin B12 (cobalamin) contains a Co–C bond; adenosylcobalamin generates a 5′-deoxyadenosyl radical for rearrangement reactions, and methylcobalamin transfers methyl groups via Co(I)/Co(III) redox. The mechanisms — radical (adenosyl) vs polar (methyl) — are enzyme-specific. Other bioorganometallic species include the Ni–C bond proposed in methyl-coenzyme M reductase (D014). These systems demonstrate that metal–carbon bonds function in living organisms under aqueous conditions — remarkable given the general air/moisture sensitivity of organometallics.

### 19.5 Asymmetric catalysis interfaces

Chiral phosphines, NHCs, and metallocenes induce enantioselectivity through chiral pockets that discriminate enantiomeric transition states. The magnitude of the enantioselectivity relates to enantiomeric excess by |ΔΔG‡| = RT ln[(1+ee)/(1−ee)] — at 298 K, ee = 90% corresponds to |ΔΔG‡| ≈ 7.3 kJ mol−1 and ee = 99% to ≈ 11.4 kJ mol−1, remarkably small energy differences that chiral ligands must amplify through preorganization. This connects organometallic mechanism to asymmetric catalysis (D064) and medicinal chemistry (D033).

### 19.6 Pd-catalyzed cross-coupling: simplified catalytic cycle

The general mechanism for Pd(0)/Pd(II) cross-coupling (Suzuki, Heck, Stille, Negishi families) shares a common skeleton:

1. **Oxidative addition:** Pd(0)L_n + Ar–X → Pd(II)(Ar)(X)L_n. For aryl bromides/iodides this is facile; aryl chlorides require electron-rich phosphines.
2. **Transmetalation (Suzuki/Negishi/Stille):** the organometallic reagent transfers its organic group to Pd, replacing X. For Suzuki: Pd–Br + R–B(OH)2 + base → Pd–R + Br− + borate byproduct.
3. **Reductive elimination:** Pd(Ar)(R)L_n → Pd(0)L_n + Ar–R. This is often turnover-limiting; bulky, electron-rich ligands accelerate it.

For Heck coupling, steps differ: oxidative addition is followed by alkene coordination, migratory insertion, β-hydride elimination, and product release. The unified Pd(0)/Pd(II) manifold explains why ligand choice (electron-rich, bulky biaryl phosphines for difficult couplings) controls activity — ligand design is mechanism design. Detailed substrate scope and conditions are in D019 (synthetic organic chemistry).

### 19.7 Olefin metathesis cycle (simplified)

For a metal alkylidene catalyst M=CHR:

1. Alkene coordination to the metal center.
2. [2+2] Cycloaddition forming a metallacyclobutane intermediate.
3. Cycloreversion releasing a new alkylidene and a new alkene.

Net: two alkenes exchange alkylidene fragments. Ring-closing metathesis (RCM) forms cyclic alkenes from dienes; cross-metathesis joins two alkenes; ethenolysis cleaves with ethylene. Grubbs Ru catalysts tolerate functional groups; Schrock Mo/W catalysts are more active but more sensitive. Stereoselectivity (E/Z) is controlled by catalyst symmetry and substituents — a landmark application of organometallic mechanism to synthesis (D019, D065).

### 19.8 Acetic acid synthesis: Monsanto/Cativa carbonylation cycle

The industrial carbonylation of methanol to acetic acid is the canonical example of a single-site catalytic cycle with oxidative addition, migratory insertion, and reductive elimination all required in one turnover:

1. **Activation:** Rh(I) precursor (e.g., [RhI2(CO)2]−) undergoes oxidative addition of CH3I: Rh(I) + CH3I → [CH3–Rh(III)(I)(CO)2]−.
2. **Migratory insertion:** coordinated CO inserts into the Rh–CH3 bond → acetyl complex [CH3C(O)–Rh(III)(I)(CO)]−.
3. **CO coordination/association** fills the coordination sphere (18-electron count).
4. **Reductive elimination** of acetyl iodide CH3COI regenerates Rh(I).
5. **Hydrolysis:** CH3COI + H2O → CH3COOH + HI; HI + MeOH → CH3I + H2O closes the halide loop.

Net: CH3OH + CO → CH3COOH. The Cativa process replaces Rh with Ir for higher activity and different selectivity; the organometallic logic is identical. Two features make this instructive: (a) the rate-determining step is oxidative addition of MeI, which is why iodide promoters accelerate the reaction; (b) the catalyst must shuttle between Rh(I) and Rh(III) — a two-electron redox cycle that is accessible for late metals but not for early metals (which use σ-bond metathesis instead, section 15.1). This cycle is also the mechanistic template for hydroformylation (17.3) and many C–H carbonylation reactions.

### 19.9 Heck and Sonogashira coupling mechanisms

The Pd-catalyzed cross-coupling family (19.6) shares the oxidative-addition/transmetalation/reductive-elimination skeleton, but each variant modifies one step:

- **Heck reaction:** Pd(0) + Ar–X → Pd(II)(Ar)(X); alkene coordinates; migratory insertion of Ar into C=C gives a Pd–alkyl; β-hydride elimination releases Ar–CH=CH–R and regenerates Pd(0) after HX scavenging by base. No transmetalation step — the "coupling partner" is the alkene itself. Regioselectivity (which carbon gets Ar) and stereochemistry (usually E-alkene) are controlled by sterics and the migratory-insertion geometry.
- **Sonogashira coupling:** terminal alkyne + aryl halide → internal alkyne. Mechanistically like Suzuki but the transmetalation uses a copper acetylide (CuI cocatalyst deprotonates the alkyne with base); Pd does oxidative addition, transmetalates with Cu–C≡C–R, and reductively eliminates. The Cu/Pd dual-catalysis design exists because Pd alone transmetalates alkyne partners poorly.
- **Stille coupling:** organotin reagent transfers its group directly; used when boronic acids would be unstable.
- **Negishi coupling:** organozinc reagents; highly selective but moisture-sensitive.

The unified lesson: changing the transmetalation reagent (B, Sn, Zn, Cu-acetylide) tunes functional-group tolerance, while the Pd(0)/Pd(II) redox manifold is unchanged. This is why ligand design (bulky electron-rich biarylphosphines) — not mechanism change — solved difficult couplings of aryl chlorides.

### 19.10 Carbene transfer and cyclopropanation

Metal carbene complexes (19.2 continuum) transfer their carbene fragment to unsaturated substrates. For cyclopropanation of an alkene by a metal alkylidene M=CHR:

1. Alkene coordinates to the metal center.
2. The alkene and alkylidene couple — concertedly through a three-center transition state, or stepwise through a metallacyclopropane/zwitterionic intermediate depending on carbene electrophilicity.
3. Ring closure gives cyclopropane and regenerates the metal fragment (for catalytic systems, the carbene is regenerated from a diazo precursor).

Fischer-type electrophilic carbenes (e.g., from ethyl diazoacetate with Cu or Rh catalysts) give cyclopropanes with retention of alkene stereochemistry — diagnostic of concerted carbene transfer. Schrock-type nucleophilic alkylidenes can give stepwise, radical-like, or ylide pathways with different stereochemical outcomes. Intramolecular versions (C–H insertion by carbenes/nitrenes) are used in synthesis; the competition between cyclopropanation, C–H insertion, and dimerization depends on substrate concentration and catalyst electronics. Mechanistic assignment requires product stereochemistry + labeling + DFT transition states — balanced equations cannot distinguish the pathways.

### 19.11 Nitrosyl and dinitrogen complexes

Two small-molecule ligands deserve separate treatment because their bonding modes invert oxidation-state bookkeeping:

- **Nitrosyl NO:** linear M–NO (M–N–O ~180°) corresponds to NO+ (nitrosonium) donation — the metal is formally oxidized by one relative to the nitrosyl-free complex. Bent M–NO (~120°) corresponds to NO− (nitrosyl anion) donation. The linear/bent geometry is diagnostic and is measured routinely by IR (νNO position: linear ~1900–2000 cm−1, bent ~1500–1700 cm−1) and crystallography. Enemark–Feltham notation {MNO}n counts metal d electrons plus NO π* electrons, sidestepping the linear/bent oxidation-state ambiguity.
- **Dinitrogen N2 complexes:** end-on η1-N2 (side-on η2 is rare) binds like CO but weaker; backbonding into N2 π* weakens the N≡N bond (IR νNN drops from 2330 cm−1 free toward ~1900–2100 cm−1 bound). Dinitrogen complexes are models for nitrogenase and are intermediates in attempted biological nitrogen fixation; none is yet an efficient practical catalyst, which is why Haber–Bosch remains dominant (D014, D036).

### 19.12 Migratory insertion regiochemistry and chain walking

Migratory insertion into M–R bonds has regiochemical rules worth stating: for unsymmetrical alkenes, the metal typically ends up on the less hindered carbon after insertion (Markovnikov-type placement for cationic complexes, anti-Markovnikov for some early-metal systems). After insertion, the resulting metal–alkyl can undergo **chain walking** — successive β-hydride eliminations/reinsertions that move the metal along the carbon chain until it reaches a stable position (often a primary carbon or a position stabilized by chelation). Chain walking explains product distributions in hydroformylation and isomerization that simple insertion models miss; it is directly observed by deuterium labeling and NMR. These details matter because regioselectivity — not just activity — determines whether a catalyst makes the desired linear vs branched product (17.3).

### 19.13 Worked examples: unusual electron counts

**Mn2(CO)10.** Neutral method: each Mn contributes 7 + 5 CO × 2 = 17e; the Mn–Mn bond contributes 1e to each metal → 18e per Mn. The Mn–Mn bond is required by the count — a classic demonstration that metal–metal bonding is real, measurable (X-ray ~2.92 Å), and necessary for the 18-electron rule to hold in clusters.

**Vaska's complex oxidative addition product IrCl(H)2(CO)(PPh3)2.** Ionic method: Ir +3 (d6) + 2 H− (4e) + Cl− (2e) + CO (2e) + 2 PPh3 (4e) = 6+4+2+2+4 = 18e — saturated octahedral, consistent with its stability. Before OA, Ir(I) d8 + Cl− + CO + 2 PPh3 = 8+2+2+4 = 16e — coordinatively unsaturated, which is exactly why it undergoes OA: the vacant site and electron-rich d8 center are the reactive features. The 16e → 18e change on OA is the general pattern for square-planar d8 metals.

**14-electron species:** [Rh(PPh3)3]+ and coordinatively unsaturated metallocene cations are stable because steric bulk prevents ligand addition; they are often the active species in catalysis. The electron count is a consistency check, not a stability law — the same section 18.1 caveats apply.

### 19.14 Frontier topics: photoredox and electrocatalytic organometallics

Modern organometallic chemistry increasingly operates at the interface with photochemistry and electrochemistry. **Photoredox catalysis** uses metal polypyridyl complexes (Ru(bipy)3^2+, Ir(ppy)3) whose MLCT excited states are strong reductants/oxidants; one photon drives one electron transfer, enabling radical reactions under mild conditions. **Electrocatalysis** uses molecular metal complexes for CO2 reduction (Ni or Co porphyrins, Ru polypyridyls), H2 evolution (Ni(P2N2) complexes inspired by hydrogenase), and N2 reduction attempts — all with the same oxidative-addition/migratory-insertion/reductive-elimination vocabulary but with electrons supplied by electrodes rather than stoichiometric reagents. **Mechanistic frontiers** include operando spectroscopy of catalytic intermediates, single-atom catalysts that blur the homogeneous/heterogeneous boundary (D029), and machine-learning-guided ligand discovery. The unifying theme is that organometallic mechanisms are now understood well enough to design catalysts rather than merely discover them — but turnover numbers, lifetimes, and selectivity under practical conditions remain the unsolved problems.

### 19.15 Ligand classes in detail: NHCs, Cp hapticity, and boranes

**N-heterocyclic carbenes (NHCs)** are singlet carbenes stabilized by two adjacent nitrogens in a five-membered ring (imidazol-2-ylidene, imidazolin-2-ylidene, triazolylidenes). The nitrogens' lone pairs donate into the empty carbene p orbital, giving a singlet ground state with strong σ donation and weak π acceptance — electronically they sit between phosphines and CO: better σ donors than PR3, much less π-accepting. Steric bulk is tuned by N-substituents (mesityl, adamantyl); buried-volume %Vbur correlates with catalyst performance. NHCs form stable complexes with metals across the periodic table and tolerate more functional groups than phosphines, which is why they displaced phosphines in many cross-coupling and metathesis catalysts. Their synthesis requires careful handling (free carbenes are air/moisture sensitive) but the coordinated ligand is robust.

**Cyclopentadienyl hapticity** is variable: η5-Cp is the normal aromatic 6-electron donor; η1-Cp binds through one carbon as an X-type 2-electron σ donor and shows fluxional η1↔η3↔η5 exchange on NMR timescales; η3-Cp (allylic) donates 4 electrons. Hapticity changes are mechanistically important — they open coordination sites without ligand loss and are observed directly by variable-temperature NMR coalescence.

**Borane ligands** (BH3, catecholborane, pinacolborane) are σ donors with unusual electronics: the B–H bonds can undergo σ-bond metathesis with M–H or M–C bonds without changing oxidation state — important for d0 early metals. Hydroboration of alkenes with metal catalysts (hydroboration catalysts, D019) exploits M–B bond polarity.

**Additional π systems:** allyl (η3, LX-type), cyclobutadiene (η4), benzene (η6 arene), cycloheptatrienyl (η7 tropylium), and polyaromatic ligands connect organometallic to organometallic aromatic chemistry (D016, D053).

### 19.16 Worked example: electron counting for carbonyl clusters

**Co2(CO)8:** neutral method — each Co has 3 terminal CO (2e each) + 2 bridging CO (1e each to each metal) + Co–Co bond (1e): 9 + 6 + 2 + 1 = 18e per Co. The structure has two bridging COs and six terminal (three per Co) — the 18-electron count is satisfied only when bridging donation and the metal–metal bond are both counted.

**Fe3(CO)12:** total cluster valence electrons = 3×8 (Fe group 8) + 12×2 (CO) = 48e. For a triangular M3 cluster with three Fe–Fe bonds, the per-metal 18-electron requirement is reduced by 2e per metal–metal bond: 3×18 − 3×2 = 48 — matching the count. This example shows why cluster electron counting is convention-dependent — the physically meaningful statements are the observed Fe–Fe bond lengths and the electron-count bookkeeping that predicts whether a cluster will add or lose CO.

**Cobaltocene Co(C5H5)2:** Co group 9 + 2×5e = 19e — a 19-electron radical, paramagnetic, easily oxidized to the 18e cobaltocenium cation. This is why cobaltocene is used as a one-electron reductant: it is thermodynamically driven to lose an electron to reach the stable 18e configuration. The contrast with ferrocene (18e, stable, difficult to oxidize) illustrates the electron-count principle at work: odd counts in sandwich complexes are typically reactive radicals.

### 19.17 Kinetic isotope effect as a mechanistic probe: a worked calculation

For C–H activation, comparing rates for C–H vs C–D substrates gives the kinetic isotope effect KIE = kH/kD. Transition-state theory relates it to the activation free-energy difference:

    KIE = kH/kD = exp[(ΔG‡_D − ΔG‡_H)/RT] = exp(ΔΔG‡/RT).

At 298 K, RT ≈ 2.48 kJ mol−1. A primary KIE of 3 (typical for C–H cleavage in the rate-determining step) corresponds to ΔΔG‡ = RT ln 3 ≈ 2.72 kJ mol−1 — a remarkably small energy difference that produces a 3-fold rate change because it sits in the exponential. KIEs near 1 indicate C–H cleavage is not rate-limiting (e.g., catalyst activation or product release is); large KIEs (5–10+) suggest linear or nearly linear C–H···M transition states with substantial H transfer. Secondary KIEs (at positions remote from the bond broken) report hybridization changes. Combined with Hammett substituent effects and DFT imaginary-frequency analysis, KIE measurements are the standard evidence for distinguishing oxidative addition from CMD in C–H activation — the mechanistic ambiguity flagged in section 19.1 is resolved by data, not by the balanced equation.

### 19.18 Trans influence vs trans effect: a necessary distinction

Two related but distinct phenomena are often conflated. The **trans influence** is a ground-state thermodynamic effect: a ligand L trans to another ligand weakens the M–L′ bond, lengthening it and lowering its stretching frequency — measurable by crystallography and IR. The series roughly follows σ-donor strength: H−, CH3−, PR3 > CO, CN− > halides, NH3. The **trans effect** (D012, 6.1) is a kinetic effect: a ligand directs substitution at the position trans to itself, with a series (CN−, CO, C2H4 > PR3, H− > I−, Br− > Cl−, NH3) that does NOT match the trans-influence series — π-acceptors like CO and C2H4 are strong trans directors despite weak trans influence. The kinetic explanation invokes stabilization of the five-coordinate transition state by π-acceptor ligands that can accept electron density during bond cleavage. Confusing the two leads to wrong predictions: CO is a weak trans influencer but a strong trans director; H− is strong at both. For square-planar Pt(II) synthesis planning (e.g., cisplatin analogs), the trans effect — not the trans influence — determines which ligand is replaced.

### 19.19 Pincer ligands and metal–ligand cooperativity

Pincer ligands are meridional tridentate scaffolds (typically PNP, NNN, or PCP donor sets) that bind metals in a rigid, planar fashion, creating a well-defined coordination pocket. The three donor atoms enforce cis geometry at the remaining sites and prevent ligand rotation — useful for stereoselective catalysis where the chiral pocket must remain fixed. PCP pincers (e.g., derived from 2,6-bis(di-tert-butylphosphinomethyl)benzene) are among the most robust ligands known, tolerating high temperatures and strongly basic conditions. PNP variants are used in borrowing-hydrogen catalysis and acceptorless dehydrogenation. The general lesson: ligand rigidity is a design parameter — flexible ligands allow unproductive conformations and decomposition pathways; rigid pincers enforce the geometry needed for selectivity but can also block substrate access, the same steric/electronic trade-off quantified by buried volume in 18.2.

### 19.20 Case study: Fischer versus Schrock carbenes — the bond continuum

Metal–carbon double bonds span a continuum, and the two classic endpoints illustrate how electron counting and ligand electronics determine reactivity. **Fischer carbenes** occur on low-valent, π-acceptor-rich metals — the prototype is (CO)5Cr=C(OMe)Ph, a chromium(0) complex. The metal back-donates into the empty p orbital of the carbene carbon while the carbene carbon bears π-donor substituents (OR, NR2) that stabilize the electrophilic carbon; the result is a polarized M=C bond with nucleophilic metal character and an electrophilic carbene carbon. Fischer carbenes undergo nucleophilic addition at carbon and serve as CO surrogates in organic synthesis (D019).

**Schrock alkylidenes** occur on high-valent, electron-deficient d0 metals — the prototype is Ta(=CHtBu)(CH2tBu)3, a tantalum(V) complex. With no π-back-donation available, the M=C bond is polarized in the opposite direction: the nucleophilic carbene carbon can be deprotonated, and the alkylidene undergoes [2+2] cycloaddition with olefins — the microscopic step of olefin metathesis (19.7). N-heterocyclic carbenes (NHCs, 19.15) sit at a third point: strong σ-donors with modest π-acceptor ability, acting as L-type ligands that stabilize low-valent metals — the workhorses of cross-coupling catalysis.

The classification is diagnostic rather than absolute: 13C NMR chemical shifts differ systematically (Schrock alkylidene carbons resonate at lower field than typical alkyls but the Fischer carbene carbon is the most deshifited, roughly 300–350 ppm versus ~250–290 ppm for Schrock alkylidenes — approximate ranges; verify per complex), and reactivity tests (nucleophilic addition vs olefin metathesis) assign the class experimentally. The deeper lesson is that "carbene complex" is not a fixed type but a bonding descriptor: as metal electron richness and carbene substituents vary, the same M=C unit slides continuously between the Fischer and Schrock limits, and the position on that continuum predicts which reactions the complex will do.

### 19.21 Case study: catalyst turnover — TON, TOF, and lifetime-limited yield

Two quantitative figures define catalyst performance: turnover number (TON = moles product per mole catalyst) and turnover frequency (TOF = TON per unit time, or kcat for Michaelis-type kinetics). For a first-order decomposition model, a catalyst with productive rate constant kcat and decomposition rate kd achieves a maximum TON ≈ kcat/kd — catalyst lifetime, not intrinsic activity, often limits industrial yield.

Worked example: a hydrogenation catalyst with kcat = 20 s−1 and a decomposition half-life of 2 h (kd = ln2/7200 s ≈ 9.6×10−5 s−1) gives TON_max ≈ 20/9.6×10−5 ≈ 2.1×10^5. For a substrate charge of 100 mol with 0.1 mol% catalyst loading (0.1 mol catalyst), the maximum product is ~2×10^4 mol — far above the charge, so decomposition is not limiting in this scenario; but for a slower catalyst (kcat = 0.1 s−1, same kd) TON_max ≈ 1000, and at 0.1 mol% loading only ~1 mol of product forms per 0.1 mol catalyst — the process would need catalyst recycling or higher loading. Industrial targets are typically TON > 10^5–10^7 for precious-metal catalysts and much higher for cheap metals, because catalyst cost per mole of product must fall below the product margin (D036). These estimates assume first-order decay; real deactivation is often product inhibition, impurity poisoning, or sintering — but the kcat/kd ratio remains the right order-of-magnitude framework for comparing catalyst designs. The Eyring analysis of 18.3 provides the temperature lever: raising T accelerates kcat and kd both, but the ratio changes only through different activation energies — which is why robust catalysts are designed for high Ea of decomposition, not just high kcat.

### 19.22 Worked example: associative versus dissociative substitution rate laws

For octahedral and square-planar complexes the rate law of ligand substitution distinguishes mechanism (D012, section 6 applies the same logic to Werner complexes). Two limiting cases for M–L substitution:

    Dissociative (D):   rate = k1[M–L_n]                    (16-electron intermediate for square planar; 5-coordinate for octahedral)
    Associative (A):    rate = k2[M–L_n][L′]               (20-electron or 7-coordinate intermediate)
    Interchange (I):    rate = k3[M–L_n][L′] with concerted bond making/breaking

The classic test is the dependence on incoming ligand concentration: if doubling [L′] leaves the rate unchanged, the mechanism is dissociative; if the rate doubles, it is associative or interchange. For Vaska-type and Wilkinson-type complexes, phosphine substitution in square-planar Pt(II) and Rh(I) is associative — rate ∝ [PPh3] — consistent with the 16-electron square-planar geometry that can accept a fifth ligand. For 18-electron octahedral carbonyls such as Mo(CO)6, substitution by PPh3 is dissociative: rate is independent of [PPh3] and shows a positive activation volume (ΔV‡ > 0, volume expands as the M–CO bond breaks before the new ligand arrives). The activation volume, measured by high-pressure kinetics, is the decisive physical observable: negative ΔV‡ indicates associative (volume contracts as the transition state forms), positive indicates dissociative. This is the same activation-parameter toolkit used throughout physical chemistry (D026), applied to organometallic mechanism assignment.

### 19.23 Case study: oxidative addition thermodynamics from bond dissociation energies

Whether oxidative addition is thermodynamically allowed can be estimated from bond dissociation energies (BDEs), the bookkeeping of 18.4 applied to a full reaction. For addition of H–H to Vaska's complex, IrCl(CO)(PPh3)2 (formally Ir(I), 16e) → IrCl(H)2(CO)(PPh3)2 (Ir(III), 18e):

    ΔH ≈ D(H–H) + D(Ir–L bonds rearranged) − 2D(Ir–H) − (other bond changes).

With D(H–H) ≈ 436 kJ mol−1 and typical Ir–H BDEs ≈ 300–350 kJ mol−1 each, the two new Ir–H bonds (~650 kJ mol−1) more than repay breaking H–H, so oxidative addition is exothermic by order −50 to −200 kJ mol−1 (exact value depends on the full bond bookkeeping including Ir–P/Ir–Cl changes — treat as approximate). The same accounting explains the chemoselectivity trends: strong σ-bonds (H–H, Si–H) add readily; strong C–H bonds (~410 kJ mol−1) add only to electron-rich, low-valent metals where the resulting M–C and M–H BDEs are high; C–F bonds (~485 kJ mol−1) are notoriously resistant. This BDE framework also rationalizes why oxidative addition is favored for electron-rich metals (better back-donation into σ* of the substrate) and why 16-electron d8 square-planar complexes (Pt(II), Rh(I), Ir(I)) are the workhorses — they have both the electron richness for OA and the vacant site for the 18-electron product. The thermodynamic criterion complements the kinetic one: a reaction can be downhill yet slow if the three-center transition state is high in energy — the distinction made quantitative by Eyring analysis in 18.3.

### 19.24 Case study: Grignard reagents — aggregation, the Schlenk equilibrium, and carbonyl addition

Grignard reagents RMgX are the archetypal main-group organometallics and illustrate how speciation controls reactivity. In solution they exist in equilibrium:

    2RMgX ⇌ R2Mg + MgX2   (the Schlenk equilibrium)

and, crucially, ether solvents coordinate to magnesium: the monomeric RMgX·(solvent)n form is far more reactive than the aggregated species. This is why Grignard preparations are run in ether or THF — coordinating solvents break up the aggregates and activate the carbon–magnesium bond. The Schlenk equilibrium means the "Grignard reagent" is actually a mixture of RMgX, R2Mg, and MgX2 whose proportions depend on solvent, concentration, and halide — a speciation problem exactly analogous to metal complexes in aqueous solution (D011, section 10).

The carbonyl addition proceeds through a six-center cyclic transition state in which the magnesium coordinates the carbonyl oxygen while the R group transfers to carbon:

    RMgX + R′2C=O → R′2C(OMgX)–R → (after workup) R′2C(OH)–R

which is a polar nucleophilic addition rather than electron transfer — the C–Mg bond is polarized Cδ−–Mgδ+, making the organic group effectively carbanionic. By contrast, organolithium reagents are more ionic (Li+ is a harder, less polarizing cation), more reactive, and less selective; organocuprates (Gilman reagents, R2CuLi) are softer and do conjugate addition to enones where Grignards attack the carbonyl directly — the same hard–soft logic as D011 section 5.3, now selecting between main-group organometallic reagents. Safety note: Grignard reagents react violently with water and oxygen; all handling is under inert atmosphere per standard laboratory safety protocols.

### 19.25 Worked example: living polymerization — degree of polymerization and dispersity

For a living polymerization (no chain transfer or termination), every initiator molecule generates one chain, so the number-average degree of polymerization is simply the monomer-to-initiator ratio:

    DPn = [M]0/[I]0.

Worked example: polymerization of 1-hexene (C6H12, M = 84.16 g mol−1) with a nickel or metallocene catalyst at [M]0 = 0.50 M and [I]0 (active metal) = 1.0×10−3 M gives DPn = 500. If all chains remain living, Mn ≈ DPn × M(monomer) + M(end groups) ≈ 500 × 84 ≈ 42,000 g mol−1. The hallmark of living behavior is narrow dispersity: Đ = Mw/Mn ≈ 1.05–1.2 for well-controlled living systems, versus Đ ≈ 2–5 for conventional radical chain polymerization where chains start and stop at random times. This connects directly to the propagation-step mechanism of 15.4: a living system requires that the active metal–carbon bond survives thousands of insertion cycles without β-H elimination, chain transfer, or bimolecular termination — which is why ligand design (steric bulk, no β-hydrogens on the growing chain end, or chain-end protection strategies) is the central problem of controlled polymerization catalysis (D065). The same DPn = [M]/[I] relation underlies block copolymer synthesis, where sequential monomer addition to a living chain end produces multiblock materials with predictable block lengths.

### 19.26 Case study: hydroformylation — regioselectivity as ligand sterics

Hydroformylation adds H–C(=O)–H across an olefin:

    RCH=CH2 + CO + H2 → RCH2CH2CHO (linear, n-aldehyde) + RCH(CH3)CHO (branched, iso-aldehyde)

Catalyzed industrially by rhodium or cobalt carbonyl phosphine complexes (the "oxo process"), the reaction is the archetypal example of how ligand sterics control regioselectivity. The catalytic cycle proceeds through alkene coordination, migratory insertion of the alkyl into coordinated CO (forming an acyl), then H2 oxidative addition and reductive elimination of aldehyde. The regioselectivity is decided at the migratory-insertion step: the metal center can place either carbon of the coordinated alkene adjacent to the acyl-forming position. Bulky, wide-bite-angle phosphines favor the linear product because the branched transition state requires the metal to approach the internal carbon — sterically encumbered when the phosphine cone angle is large.

The quantitative picture: unmodified cobalt carbonyl gives modest n:iso ratios (~4–6:1, approximate, process-dependent), while modern rhodium catalysts with bulky bisphosphites or phosphine–phosphite ligands achieve n:iso > 20:1 with turnover frequencies of 10^2–10^4 h−1 at 20–100 °C and pressures of 10–50 bar CO/H2 (industrial ranges; verify per process). The ligand-design variables are bite angle (the P–Rh–P angle enforced by the chelate, D012, 20.9) and electronic tuning — electron-poor ligands accelerate CO insertion while electron-rich ligands favor alkene coordination. The process economics make this a model case study: the product is a bulk chemical (linear aldehydes → alcohols, acids, detergents), so the catalyst must combine high TON (>10^5), high n-selectivity (>95%), and low metal loading — three figures of merit that are all ligand-design problems. Mechanistically, hydroformylation is also a clean illustration of the elementary steps of sections 7.1–7.3 operating in sequence within one catalytic cycle: coordination → insertion → oxidative addition → reductive elimination → product release → regeneration.

### 19.27 Worked example: Tolman cone angle and the steric ceiling on coordination number

Steric bulk is quantifiable through Tolman's cone angle θ, the apex angle of a cylinder that just encloses the van der Waals surface of a ligand bound to a metal at 2.28 Å (the original reference distance). Representative values (approximate):

    PMe3:        θ ≈ 118°
    PEt3:        θ ≈ 132°
    PPh3:        θ ≈ 145°
    P(i-Pr)3:    θ ≈ 160°
    P(t-Bu)3:    θ ≈ 182°

The total steric demand on a metal center is roughly Σθ_i, and the ceiling for stable coordination is ~360°–420° depending on geometry (four ligands at 90° ≈ 360°, three at 120° ≈ 360° — approximate packing rule). This explains several observations quantitatively:

- [Ni(CO)4] is stable with four small CO ligands, but replacing CO with PPh3 gives [Ni(CO)3(PPh3)] and ultimately [Ni(PPh3)3] — three 145° ligands fill the coordination sphere; a fourth cannot fit.
- Vaska-type complexes tolerate at most two bulky phosphines; P(t-Bu)3 complexes are often 14-electron or 12-electron species stable only because the metal cannot accommodate more ligands — steric saturation substitutes for the 18-electron rule.
- Bulky NHC ligands (cone angles ~190–220° for saturated NHCs like SIMes, approximate) enforce linear or T-shaped coordination geometries, which is why they are used to generate highly unsaturated, reactive metal centers for C–H activation.

The cone-angle framework is the zeroth-order version of modern buried-volume (%Vbur) analysis, which computes the exact fraction of a sphere around the metal occupied by ligand atoms from crystallographic or DFT geometries — the same steric accounting made quantitative. The lesson for catalyst design is that steric and electronic parameters are independent tuning knobs: a ligand can be electronically tuned (Tolman electronic parameter, 18.2) while holding cone angle fixed, or vice versa, allowing systematic optimization of the steric/electronic space that defines the accessible coordination chemistry of a metal center.

## 20. Key equations

- Electron count: TVE = metal valence electrons + ligand donations
- Ionic d count: d^n = group number − oxidation state
- Oxidative addition: M^n + A–B → M^{n+2}(A)(B)
- Reductive elimination: M^{n+2}(A)(B) → M^n + A–B
- β-Hydride elimination: M–CH2CH3 → M–H + CH2=CH2
- Migratory insertion: M–R + CO → M–C(O)R or M–R + alkene → M–alkyl
- Protonolysis example: M–CH3 + HCl → M–Cl + CH4
- Metal alkyl hydrogenolysis example: M–CH3 + H2 → M–H + CH4
- Electron-count consistency check (neutral vs ionic) in 17.1
- Catalytic cycle bookkeeping: oxidation state + coordination number + electron count at each step (17.2–17.4)
- Eyring analysis worked example in 18.3; ligand parameter descriptors in 18.2
- Enantioselectivity relation |ΔΔG‡| = RT ln[(1+ee)/(1−ee)] in 19.5; Pd cross-coupling and metathesis cycles in 19.6–19.7
- Monsanto/Cativa carbonylation net: CH3OH + CO → CH3COOH (19.8)
- Heck net: Ar–X + alkene → Ar–alkene + HX (scavenged by base) (19.9)
- NO linear/bent = NO+/NO− donation; Enemark–Feltham {MNO}n counting (19.11)
- Chain walking: β-H elimination/reinsertion moves metal along chain (19.12)
- Electron-count checks: Mn2(CO)10 Mn–Mn bond, Vaska product 18e, 14e exceptions (19.13)
- Fischer vs Schrock carbene reactivity: nucleophilic addition vs [2+2]/metathesis (19.20)
- Catalyst lifetime limit: TON_max ≈ kcat/kd for first-order decomposition (19.21)
- Substitution mechanism test: rate ∝ [L′] → associative; rate independent → dissociative; ΔV‡ sign confirms (19.22)
- Oxidative addition thermochemistry: ΔH ≈ D(substrate) − ΣD(M–new bonds) (19.23)
- Grignard speciation: Schlenk equilibrium 2RMgX ⇌ R2Mg + MgX2; ether activation (19.24)
- Living polymerization: DPn = [M]0/[I]0; Đ ≈ 1.05–1.2 vs 2–5 for chain growth (19.25)

## 21. Glossary

- **18-electron rule:** guideline that stable transition-metal complexes often have 18 valence electrons.
- **β-Hydride elimination:** transfer of β-hydrogen to metal with alkene formation.
- **Hapticity:** number of ligand atoms bound to metal, denoted ηn.
- **Migratory insertion:** migration of a ligand into a coordinated unsaturated ligand.
- **Oxidative addition:** addition of a substrate with increase in oxidation state and coordination number.
- **Reductive elimination:** reverse process with decrease in oxidation state and coordination number.
- **π-acceptor:** ligand that accepts electron density into π* orbitals.
- **σ-donor:** ligand that donates electron density through σ orbitals.
- **Carbene:** neutral divalent carbon ligand; alkylidene is a related metal-carbon double-bond species.
- **Metallocene:** sandwich complex with two cyclopentadienyl ligands.
- **Fischer carbene:** electrophilic carbene carbon on a low-valent π-acceptor-rich metal.
- **Schrock alkylidene:** nucleophilic alkylidene carbon on a high-valent d0 metal.
- **Turnover number (TON):** moles of product per mole of catalyst.
- **Turnover frequency (TOF):** TON per unit time; kcat for enzyme-like kinetics.
- **Schlenk equilibrium:** RMgX ⇌ R2Mg + MgX2 speciation equilibrium in Grignard reagents.
- **Living polymerization:** chain-growth polymerization without termination; DPn = [M]/[I].

## 22. Bibliography and authoritative sources

Recommended sources include:

- Crabtree, R. H. *The Organometallic Chemistry of the Transition Metals*, Wiley.
- Hartwig, J. F. *Organotransition Metal Chemistry*, University Science Books.
- Spessard, G. O.; Miessler, G. L. *Organometallic Chemistry*, Prentice Hall.
- Collman, J. P.; Hegedus, L. S.; Norton, J. R.; Finke, R. G. *Principles and Applications of Organotransition Metal Chemistry*, University Science Books.
- Anslyn, E. V.; Dougherty, D. A. *Modern Physical Organic Chemistry* for mechanistic context.
- IUPAC *Compendium of Chemical Terminology* for nomenclature.
- Peer-reviewed reviews and primary literature for current mechanisms and catalysts.

Unverified claims or numeric data should be marked `(unverified)` until confirmed against authoritative sources.
