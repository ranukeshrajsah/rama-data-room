---
title: "D011 — General Inorganic Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D011_general_inorganic.md
document_type: document
last_reviewed: 2026-11-24
---
# D011 — General Inorganic Chemistry
- Domain ID: D011
- Department: III — Inorganic, Coordination and Organometallic Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 expansion: cyanidation leaching case study,
  Born–Landé MgO/NaCl lattice-energy comparison, water softening, iron
  corrosion mixed-potential case, zinc–water speciation worked example;
  v0.3 expansion: oxyacid family trends, pseudohalides, ammonia-complex
  solubility calculation, polyprotic acid speciation, non-aqueous and
  molten-salt chemistry, Ellingham-type free-energy diagrams, additional
  worked examples)
- Authoring agent: Specialist C
- Status: draft
- Cross-references: D001, D002, D003, D004, D005, D009, D010, D012, D013, D014, D015, D021, D022, D026, D029, D038, D066, D067

## 1. Definition and scope

General inorganic chemistry is the study of elements and compounds other than those whose properties are dominantly carbon-centered molecular organic chemistry, together with the principles that connect periodic classification, oxidation state, electron transfer, hydrolysis, ion–ion and ion–solvent interactions, and extended solids. Its scope includes alkali, alkaline-earth, transition, post-transition, metalloid, lanthanide, actinide, and principal-group compounds; coordination and organometallic chemistry are treated separately in D012 and D013, but no rigid boundary exists: inorganic compounds may be coordinated, covalent, ionic, or polymeric, and transition-metal compounds often exhibit properties relevant to all three domains.

A useful organizing question is how charge, size, polarizability, and orbital energetics distribute among oxidation states and structural motifs. The same metal may form cations, covalent oxides, molecular complexes, clusters, or extended solids; a simple formula such as NaCl may describe a lattice of ions while FeCl3 may include covalent and ionic character depending on structure and phase. General inorganic chemistry therefore emphasizes structure-dependent behavior rather than assigning compounds to fixed types.

## 2. Historical development

Early chemistry distinguished metals from nonmetals through reactions with acids, flames, and ores. The periodic table provided a predictive framework after the work of Mendeleev and others, while coordination chemistry emerged from studies of colored metal salts. Systematic inorganic chemistry developed through oxidation–reduction titrations, acid–base measurements, and the isolation of salts and oxides.

Important conceptual advances include Arrhenius’s electrolyte view of acids and bases, Brønsted–Lowry proton transfer, Lewis electron-pair acceptance, Pearson’s hard–soft matching, the effective atomic number and covalent bond classification ideas, and the use of ligand-field theory for transition-metal spectra. The discipline expanded through X-ray crystallography, X-ray diffraction, vibrational spectroscopy, and magnetic susceptibility, which transformed descriptive classifications into structure–property relations.

## 3. Fundamental electronic and structural framework

### 3.1 Periodic trends and electron configuration

Atomic size, ionization energy, electron affinity, electronegativity, and polarizability vary across the periodic table. Moving across a period, effective nuclear charge generally increases, contracting atomic and ionic radii and changing the energy gap between valence orbitals. Down a group, principal quantum number increases, producing larger atoms but also modified shielding and relativistic effects. These trends help explain why s- and p-block compounds often obey electron-pair models, while d- and f-block chemistry depends on valence-shell configuration, ligand field splitting, spin state, and exchange interactions.

For a representative transition-metal ion, the electron configuration determines whether high- and low-spin states are accessible. In octahedral coordination, ligand-field splitting separates t2g and eg orbitals. Whether electrons pair in lower-energy orbitals or occupy higher-energy orbitals depends on Δo relative to the pairing energy. This is treated quantitatively in D012.

### 3.2 Oxidation state and formal charge

Oxidation state is a bookkeeping device rather than a literal charge unless ionic character is extreme. Rules assign electrons in bonds to the more electronegative atom. For example, in permanganate MnO4−, oxygen is treated as −2 and the ion charge gives Mn +7. In coordination compounds, assignment depends on ligand charge and may be ambiguous for redox-active ligands; internally consistent electron counting is often clearer than force-fitting integer oxidation states.

Accessible oxidation states reflect both thermodynamics and kinetics. Manganese ranges from +2 through +7; chromium from −2 in some organometallic contexts to +6; iron from −II in specialized carbonyls to +VI. High oxidation states often require electronegative ligands or oxygen-rich environments, while low oxidation states are favored by π-acceptors and reducing conditions.

### 3.3 Ionic versus covalent bonding

Inorganic bonding spans a continuum. Fajans’s qualitative rules associate high cation charge, small cation radius, and large anion polarizability with covalent character. Coulomb attraction stabilizes ionic solids, whereas directional covalent bonding produces discrete molecules or networks. Many compounds are intermediate: metal oxides may have ionic, covalent, or mixed character; halides may be molecular, layered, or ionic depending on oxidation state and counterion.

The lattice energy of an ionic solid can be approximated by Born–Landé or Born–Haber cycles. For a 1:1 salt,

    U_L ≈ N_A M z+ z− e² / (4π ε0 r0) (1 − 1/n)

where N_A is Avogadro’s number, M is the Madelung constant, z+ and z− are ionic charges, e is the elementary charge, ε0 is the vacuum permittivity, r0 is the nearest-neighbor distance, and n is the Born exponent. This expression is qualitative unless lattice geometry, repulsion, polarization, and phase are specified.

### 3.4 Acids, bases, and proton transfer

The Arrhenius view identifies H+ and OH− as acid and base products in water. Brønsted–Lowry theory defines an acid as a proton donor and a base as a proton acceptor. In water,

    HA + H2O ⇌ H3O+ + A−

with equilibrium constant Ka = a(H3O+) a(A−) / a(HA). Hydrolysis can be represented by the conjugate base reaction

    A− + H2O ⇌ HA + OH−

or by Kb = Kw / Ka for a conjugate pair in dilute aqueous solution.

Lewis acid–base chemistry extends the concept to electron-pair donation. Metal ions, boron compounds, and some oxides act as Lewis acids; amines, water, halides, and many ligands act as bases. Hard–soft interactions help rationalize preferences: hard centers favor hard ligands such as F−, O-donors, and small anions; soft centers favor polarizable donors such as S and P species.

### 3.5 Redox chemistry

Reduction and oxidation are coupled. For a half-reaction written in acid,

    Ox + ne− → Red

its standard potential relates to Gibbs energy by ΔG° = −nFE°. At nonstandard conditions, the Nernst equation is

    E = E° − (RT/nF) ln Q

or, at 298.15 K,

    E = E° − (0.05916/n) log10 Q.

A balanced aqueous redox equation combines half-reactions after electrons cancel. For example, permanganate in acidic solution is reduced to Mn²⁺ while iodide is oxidized to iodine:

    MnO4− + 8H+ + 5e− → Mn²⁺ + 4H2O

    2I− → I2 + 2e−

The iodide half-reaction can be written as

    10I− → 5I2 + 10e−.

Multiplying the permanganate half-reaction by two and adding the iodide half-reaction gives

    2MnO4− + 16H+ + 10I− → 2Mn²⁺ + 8H2O + 5I2.

This balances atoms and charge: charge on the left is −2 +16 −10 = +4, and on the right 2(+2)=+4.

## 4. Classification of inorganic compounds

### 4.1 Hydrides, oxides, hydroxides, and oxyanions

Ionic hydrides contain H− and are strong bases and reducing agents; covalent hydrides include molecular species such as BH3 units and network hydrides. Oxides may be acidic (CO2, SO3), basic (CaO, MgO), amphoteric (Al2O3, ZnO), or redox-active (MnO2, KMnO4). Hydrolysis often produces hydroxide or oxyacid depending on the metal oxidation state.

Representative balanced reactions include:

    CaO(s) + H2O(l) → Ca(OH)2(s)

    CO2(g) + H2O(l) ⇌ H2CO3(aq)

    Al2O3(s) + 2OH−(aq) + 3H2O(l) → 2[Al(OH)4]−(aq)

    Al2O3(s) + 6H+ → 2Al³⁺(aq) + 3H2O(l)

The aluminum examples illustrate amphoterism in simplified aqueous notation; speciation depends strongly on concentration, pH, temperature, and counterions.

### 4.2 Halides and pseudohalides

Metal halides range from molecular covalent compounds to ionic crystals. Fajans rules explain why small, highly charged cations and large polarizable anions favor covalent character. In aqueous solution, many halides hydrolyze only modestly, while oxo- and polyoxo salts often exhibit protonation equilibria.

The hydrolysis of trivalent metal ions can be written generically:

    M3+ + H2O ⇌ M(OH)^{2+} + H+

    M(OH)^{2+} + H2O ⇌ M(OH)2^{+} + H+

Here M(OH)^{2+} denotes a singly hydrolyzed species and M(OH)2^{+} a doubly hydrolyzed species; notation and equilibrium depend on charge density and pH.

### 4.3 Oxyanions and oxoacids

Oxyanions include carbonate, nitrate, sulfate, phosphate, silicate, chlorate, permanganate, and chromate families. Their acidity and redox behavior depend on central-atom oxidation state, bond order, and resonance stabilization. Periodic acid, sulfuric acid, nitric acid, and phosphoric acid exemplify progressively different proton structures and strengths.

Formation reactions often involve nonmetal oxides or acid anhydrides:

    SO3(g) + H2O(l) → H2SO4(aq)

    N2O5(s) + H2O(l) → 2HNO3(aq)

    P4O10(s) + 6H2O(l) → 4H3PO4(aq)

These equations balance atoms and charge. Actual industrial routes may be multistep and condition-dependent.

### 4.4 Coordination polymers and extended solids

General inorganic chemistry includes compounds whose structures are described by D012 or D015 but whose properties are governed by stoichiometry, defect chemistry, and phase stability. Metal–organic frameworks, perovskites, spinels, and zeolites connect local coordination environments to macroscopic transport, adsorption, and magnetic behavior.

## 5. Laws, principles, and predictive models

### 5.1 Periodic law and valence-bond/classical models

The periodic law states that elemental properties recur with increasing atomic number in a manner explained by electron configuration. Valence-bond descriptions remain useful for simple molecular species but often fail for transition-metal complexes and solids where ligand-field and band models are required.

### 5.2 Lattice energy and Born–Haber cycles

A Born–Haber cycle decomposes formation of an ionic solid into atomization, ionization, electron affinity, and lattice formation steps. For NaCl(s), the conceptual cycle is

    Na(s) + 1/2 Cl2(g) → NaCl(s),

which can be represented as sublimation of Na, ionization of Na, dissociation of Cl2, electron attachment to Cl, and formation of the lattice. Hess’s law requires the enthalpy sum to equal the standard enthalpy of formation.

### 5.3 Hard–soft acid–base principle

Pearson’s HSAB classification predicts favorable interactions: hard acids prefer hard bases; soft acids prefer soft bases; borderline species can interact with both. It is qualitative and does not replace thermodynamic calculation. It explains why fluoride stabilizes high-valent metals and why heavier chalcogenides stabilize soft low-valent centers.

### 5.4 Effective atomic number and 18-electron rule

For transition-metal compounds, the effective atomic number (EAN) seeks a noble-gas count. The rule is approximate because 16- and 14-electron species, π-bonding, and steric effects can be stable. It is most useful for metal carbonyls and organometallic compounds; D013 treats it in detail.

### 5.5 Stability and inert-pair effect

The inert-pair effect describes increased stability of lower oxidation states for heavier p-block elements. Pb(II) and Tl(I) compounds are more stable than simple extrapolation from lighter congeners would suggest. The effect is usually explained by relativistic contraction of s orbitals and poorer hybridization, though quantitative contributions vary.

## 6. Thermodynamics

Standard formation, reaction, and hydration free energies determine which species dominate under specified conditions. For an aqueous equilibrium,

    ΔG° = −RT ln K.

For complexation,

    M + L ⇌ ML,

    β1 = [ML]/([M][L]),

total formation constants combine stepwise constants. For metal–ligand systems, free-ion activity is often much smaller than analytical concentration because of hydrolysis, complexation, and precipitation.

Precipitation is governed by the solubility product. For AgCl,

    AgCl(s) ⇌ Ag+ + Cl−,

    Ksp = a(Ag+) a(Cl−).

Adding common-ion Cl− lowers Ag+ activity; adding ligand that complexes Ag+ lowers free Ag+ and can dissolve the salt. Multiple equilibria must be solved simultaneously; conditional constants are useful when ligand protonation is included.

Acid–base, redox, and precipitation equilibria interrelate. Pourbaix diagrams map stable solid or dissolved species over potential and pH, but they assume ideal activities and equilibrium; real corrosion and metallurgy are often kinetically controlled.

## 7. Reactions and mechanisms

### 7.1 Complexation and ligand exchange

Metal ions in water are usually aquo complexes. Ligand substitution proceeds through associative, dissociative, or interchange mechanisms depending on coordination number and metal. Labile ions such as alkali and alkaline-earth ions exchange rapidly; many transition-metal ions are kinetically inert because of crystal-field stabilization or large ligand-field activation energies.

A simplified ligand exchange for an octahedral complex is

    [MA6] + L ⇌ [MA5L] + A.

Rates often depend on solvent, ionic strength, and the leaving group. Mechanistic assignment uses activation volumes, isotope effects, and kinetic analysis rather than the balanced equation alone.

### 7.2 Hydrolysis and condensation

Hydrolytic polymerization is central to sol–gel chemistry. For a generic aquated metal ion of charge n+, deprotonation can be written

    [M(H2O)]^{n+} ⇌ [M(OH)]^{(n−1)+} + H+,

which balances atoms and charge. Condensation of two hydroxo species then gives

    M–OH + HO–M → M–O–M + H2O.

Repeated condensation produces oxo-bridged oligomers or gels. For silica,

    Si(OH)4 → SiO2 + 2H2O

represents net dehydration, although the actual mechanism is multistep and depends on pH and catalyst.

### 7.3 Redox reactions in solids and solutions

Solid-state redox can occur by defect migration, surface reaction, or electron hopping. In solution, outer-sphere electron transfer often follows Marcus theory, while inner-sphere transfer requires a bridging ligand. A classic inner-sphere sequence involves bridge formation, electron transfer, and bridge cleavage; the details depend on the metal pair and ligand.

### 7.4 Nonmetal oxides and oxyanions

Nonmetal oxides react with water or bases to form oxyanions. Disproportionation can occur, as in chlorine chemistry:

    Cl2(g) + 2OH−(aq) → Cl−(aq) + ClO−(aq) + H2O(l)

    3ClO−(aq) → 2Cl−(aq) + ClO3−(aq)

at different temperatures. These reactions are equilibrium and rate dependent; industrial chlorine chemistry is condition-sensitive.

## 8. Structure–property relationships

Crystal structure determines density, hardness, optical behavior, conductivity, and reactivity. Ionic radii and coordination numbers control packing; polarizability affects optical properties; unpaired electrons and exchange interactions control magnetism; band gaps in extended solids determine electronic behavior.

Examples of structure-dependent phenomena include:

- allotropic forms of phosphorus, sulfur, and carbon oxides;
- layered transition-metal dichalcogenides and their intercalation chemistry;
- spinel and perovskite structures with tunable electronic properties;
- hydrated salts whose water molecules alter lattice stability and conductivity;
- molecular oxides whose geometry controls acidity and volatility.

Polymorphism is common. TiO2 occurs in rutile and anatase forms with different band gaps and photocatalytic behavior; SiO2 forms quartz, cristobalite, and related polymorphs. Phase identity must be established by diffraction or spectroscopy rather than assumed from composition.

## 9. Experimental and analytical methods

Qualitative inorganic analysis uses flame tests, precipitation, complexometric indicators, and characteristic reactions. Modern analysis combines atomic absorption/emission spectroscopy, inductively coupled plasma methods, ion chromatography, potentiometry, UV–vis, IR/Raman, NMR, EPR, X-ray diffraction, electron microscopy, and X-ray absorption spectroscopy. Detailed instrument records belong to D086–D090.

Important measurements include:

- pH and electrode potentials for acid–base and redox speciation;
- conductivity and molar conductivity for electrolyte dissociation;
- magnetic susceptibility for unpaired electrons;
- UV–vis and ligand-field spectra for transition-metal environments;
- powder or single-crystal diffraction for structure;
- thermogravimetry and calorimetry for hydration, decomposition, and phase transitions.

## 10. Quantitative chemistry

Useful quantities include pH, pKa, pKb, Ksp, formation constants, standard potentials, oxidation states, coordination numbers, lattice energies, magnetic moments, and thermodynamic formation functions. Equations must specify temperature, pressure, ionic strength, and activity conventions.

For an acid–base equilibrium, the exact treatment requires charge and mass balance. For polyprotic acids, multiple Ka values apply. For metal speciation, side reactions with hydroxide, chloride, ammonia, carbonate, or organic ligands can dominate and must be included in conditional constants.

A conditional formation constant can be written

    β′ = β / α_L

where α_L accounts for ligand protonation or competing complexation; the precise form depends on the reaction and defined reference state.

## 11. Advanced models

Beyond classical models, inorganic chemistry uses ligand-field theory, molecular orbital theory, band theory, crystal-field stabilization energy, ligand-field activation energy, relativistic quantum chemistry, density-functional theory, and machine-learning surrogate models. These methods predict spectra, magnetism, reaction pathways, and materials properties but require validation against experiment.

DFT can calculate geometries, vibrational frequencies, redox potentials, and reaction energies, but systematic errors in exchange–correlation, dispersion, solvation, and entropy require benchmarking. High-throughput calculations can screen materials, but thermodynamic stability does not guarantee synthesizability or kinetic accessibility.

## 12. Applications

General inorganic chemistry underpins catalysts, fertilizers, batteries, pigments, ceramics, glasses, semiconductors, superconductors, superconducting ceramics, magnetic materials, environmental remediation, hydrometallurgy, and nuclear fuel chemistry. Coordination and bioinorganic applications are detailed in D012–D014; solid-state applications in D015.

Representative industrial processes include ammonia synthesis, sulfuric acid manufacture, aluminum electrolysis, chlor-alkali electrolysis, and metal extraction. These processes are not reproduced here as operational procedures because safety and licensing requirements are domain-specific.

## 13. Safety and hazard notes

Many inorganic compounds are corrosive, toxic, oxidizing, reactive with water or air, or capable of generating toxic gases. Concentrated acids and bases require appropriate engineering controls and personal protective equipment; mercury, lead, cadmium, arsenic, chromium(VI), and certain cyanide or sulfide systems require strict containment. Perchlorates, chlorates, nitrates, permanganates, and other oxidizers can react violently with reducing agents or organic materials.

This treatise provides chemical principles only. Laboratory execution must follow institutional safety plans, current safety data sheets, waste regulations, and qualified supervision. No synthesis procedure is intentionally detailed.

## 14. Frontier research

Current research includes single-atom catalysts, high-entropy oxides, quantum materials, metal–organic frameworks, non-stoichiometric oxides, superionic conductors, metal–air batteries, photocatalytic water splitting, artificial nitrogen fixation, and computational discovery of inorganic compounds. Open problems include predicting metastable polymorphs, controlling defects at atomic scale, understanding operando structure, and designing catalysts under realistic conditions.

## 15. Cross-disciplinary links

General inorganic chemistry connects to physical chemistry through thermodynamics, kinetics, and quantum mechanics; analytical chemistry through speciation and instrumentation; materials science through structure–property relations; geochemistry through mineral stability; environmental chemistry through metal cycling; and biochemical chemistry through metalloproteins and metal ion homeostasis.

## 16. Worked examples

### 16.1 Ligand-field stabilization energy for Fe(II) and Fe(III)

The crystal-field stabilization energy (CFSE) compares the energy of a d^n configuration in a ligand field with the spherical-field barycenter, ignoring pairing and Jahn–Teller distortions. For an octahedral field, each t2g electron contributes −0.4Δo and each eg electron contributes +0.6Δo.

Consider Fe(II), d6, in an octahedral field:

- High-spin d6: t2g^4 eg^2. LFSE = 4(−0.4Δo) + 2(+0.6Δo) = −1.6Δo + 1.2Δo = −0.4Δo. There are four unpaired electrons; spin-only moment μso = √(4·6)μB = √24 μB ≈ 4.90 μB.
- Low-spin d6: t2g^6 eg^0. LFSE = 6(−0.4Δo) = −2.4Δo. No unpaired electrons; diamagnetic.

The LFSE difference favors low spin by 2.0Δo, but the low-spin configuration requires two additional electron pairs. The crossover occurs when 2.0Δo approximately equals the extra pairing energy (one extra pair relative to the high-spin arrangement in the simplest counting scheme; in practice the comparison involves the total pairing energy difference, typically ~1.5–2.0P depending on the metal). Strong-field ligands such as CN− produce low-spin Fe(II) (e.g., [Fe(CN)6]4−, diamagnetic), whereas H2O produces high-spin Fe(II) ([Fe(H2O)6]2+, paramagnetic). This is why the color and magnetism of iron(II) salts change with ligand.

For Fe(III), d5, the same analysis applies: high-spin d5 occupies t2g^3 eg^2, giving LFSE = 3(−0.4Δo) + 2(+0.6Δo) = 0.0Δo — zero net stabilization. Low-spin d5 occupies t2g^5 eg^0, giving LFSE = 5(−0.4Δo) = −2.0Δo. High-spin Fe(III) with H2O is essentially LFSE-free and strongly paramagnetic (five unpaired electrons, μso = √35 μB ≈ 5.92 μB); [Fe(CN)6]3− is low-spin with one unpaired electron (μso = √3 μB ≈ 1.73 μB). The d5 case is instructive because high-spin Fe(III) has zero LFSE, which contributes to its lability despite being a 3d ion.

### 16.2 A Pourbaix-style speciation calculation for iron in water

The Fe–H2O system illustrates how potential and pH partition an element among dissolved and solid species. Consider the two relevant half-reactions (standard potentials at 298.15 K, approximate textbook values):

    Fe2+ + 2e− → Fe(s),            E° ≈ −0.44 V
    Fe3+ + e− → Fe2+,              E° ≈ +0.77 V

and the hydrolysis/precipitation equilibria:

    Fe(OH)2(s) ⇌ Fe2+ + 2OH−,     Ksp ≈ 4.9×10−17 (approximate, 25 °C)
    Fe(OH)3(s) ⇌ Fe3+ + 3OH−,     Ksp ≈ 2.8×10−39 (approximate, 25 °C)

At pH = 0, [H+] = 1 M and [OH−] = Kw/[H+] = 10−14 M. The Fe2+/Fe boundary is found from the Nernst equation:

    E = E° + (0.05916/2) log10[Fe2+].

If the dissolved iron activity is fixed at 10−6 M (a common convention for Pourbaix diagrams), E = −0.44 + (0.05916/2) log10(10−6) = −0.44 − 0.177 ≈ −0.62 V. Below this potential, metallic Fe is stable; above it, Fe2+ (or higher oxides) dominates.

At pH = 7, [OH−] = 10−7 M. Fe(OH)2 precipitates when [Fe2+][OH−]^2 = Ksp, i.e. [Fe2+] = 4.9×10−17/(10−7)^2 ≈ 4.9×10−3 M. For typical dissolved iron activities far below this, Fe2+ would remain dissolved at neutral pH only if complexed or reducing conditions prevent oxidation; in oxygenated water Fe(II) oxidizes and Fe(OH)3(s) precipitates, which is the chemical basis of water-treatment iron removal. The Fe3+/Fe2+ couple shifts with pH through the hydrolysis equilibria: Fe3+ hydrolyzes extensively near neutral pH, so the effective potential of the Fe(III)/Fe(II) couple falls roughly 0.059 V per pH unit in regions where Fe3+ is hydrolyzed. This example shows why a Pourbaix diagram must be computed from the full set of equilibria rather than read from two standard potentials; the numerical values quoted here are standard textbook approximations and should be verified against a current database (e.g., NBS/Pourbaix tables) before quantitative use.

### 16.3 Born–Haber cycle for NaCl: worked enthalpy balance

For NaCl(s), the standard enthalpy of formation is ΔHf° ≈ −411 kJ mol−1 (NIST/CRC value; verify against current tables). The Born–Haber cycle decomposes it:

    Na(s) → Na(g)                    ΔH_sub ≈ +108 kJ mol−1
    Na(g) → Na+(g) + e−             IE1 ≈ +496 kJ mol−1
    1/2 Cl2(g) → Cl(g)               ΔH_diss ≈ +121 kJ mol−1 (half of Cl–Cl bond)
    Cl(g) + e− → Cl−(g)             EA ≈ −349 kJ mol−1
    Na+(g) + Cl−(g) → NaCl(s)       −U_L (lattice formation)

Hess’s law gives:

    ΔHf° = ΔH_sub + IE1 + ΔH_diss + EA − U_L
    −411 = 108 + 496 + 121 − 349 − U_L
    U_L ≈ 787 kJ mol−1.

The experimental lattice enthalpy of NaCl is about 786 kJ mol−1, in good agreement. The calculation is sensitive to the electron affinity sign convention (electron attachment to Cl is exothermic, so EA enters as a negative contribution) and to which atomization convention is used for Cl2. This cycle is the quantitative core of the qualitative Born–Landé discussion in section 3.3 and connects to the formation-energy thermodynamics of section 6.

### 16.4 Conditional formation constant for Ag+ with ammonia

Silver(I) forms stepwise ammine complexes:

    Ag+ + NH3 ⇌ [Ag(NH3)]+,     log β1 ≈ 3.3 (approximate)
    [Ag(NH3)]+ + NH3 ⇌ [Ag(NH3)2]+,  log K2 ≈ 3.9 (approximate)

In ammoniacal solution, NH3 is partly protonated: NH4+ ⇌ NH3 + H+, pKa(NH4+) ≈ 9.25. The fraction of free NH3 is α(NH3) = 1/(1 + [H+]/Ka). At pH 9 with total ammonia C_NH3 = 0.1 M and [H+] = 10−9 M:

    α(NH3) = 1/(1 + 10−9/10−9.25) ≈ 1/(1 + 10^0.25) ≈ 0.36.

Thus free [NH3] ≈ 0.036 M. With β2 = β1·K2 ≈ 10^7.2, the ratio [Ag(NH3)2]+/[Ag+] = β2[NH3]^2 ≈ 10^7.2 × (0.036)^2 ≈ 10^7.2 × 1.3×10−3 ≈ 2×10^4. Essentially all silver is complexed as the diamine; this is the chemical basis of the Tollens’ reagent and of silver thiosulfate photography chemistry, where ligand competition dissolves otherwise insoluble Ag salts. Conditional constants of this kind are the working tool of analytical speciation (see D021) and must always state pH, ligand concentration, and ionic strength.

## 17. Extended derivations and quantitative relations

### 17.1 Derivation of the Nernst equation from ΔG

For a half-reaction Ox + ne− ⇌ Red, the reaction quotient is Q = a(Red)/a(Ox) (electrons excluded). The electrochemical potential relation ΔG = ΔG° + RT ln Q combined with ΔG = −nFE and ΔG° = −nFE° gives

    −nFE = −nFE° + RT ln Q
    E = E° − (RT/nF) ln Q.

At 298.15 K, RT/F = 0.025693 V, so the base-10 form is E = E° − (0.05916/n) log10 Q. The same expression applies to full-cell potentials by subtracting cathodic and anodic contributions; for a cell reaction, E°cell = E°cathode − E°anode and ΔG° = −nFE°cell.

### 17.2 Kw and the pH of salt solutions

For water autoionization H2O ⇌ H+ + OH−, Kw = a(H+)a(OH−) ≈ 10−14 at 25 °C. The autoionization enthalpy is endothermic (~+55.8 kJ mol−1), so pKw decreases with temperature; pH = 7 is neutral only at 25 °C. For a salt of weak acid HA and strong base, A− hydrolyzes: A− + H2O ⇌ HA + OH−, Kb = Kw/Ka. The hydroxide concentration satisfies [OH−] ≈ √(Kb·C) for dilute solutions, and pH > 7. For the salt of a weak base and strong acid, the analogous expression gives pH < 7. Polyprotic systems require solving all Ka values simultaneously with charge balance.

### 17.3 Debye–Hückel activity corrections

The thermodynamic constants above use activities, not concentrations. The Debye–Hückel limiting law for an ion of charge z in solution of ionic strength I gives

    log10 γ_i = −A z_i² √I / (1 + Ba√I)

with A ≈ 0.509 mol−1/2 kg1/2 for water at 25 °C and B, a a ion-size parameter. At I < ~0.01 M the denominator is often approximated as 1. Ionic strength is I = 1/2 Σ c_i z_i². As I rises above ~0.1 M, extended or Pitzer models are required (see D056). Conditional constants measured at fixed ionic strength are therefore only valid at that ionic strength.

### 17.4 Disproportionation criterion

A species is unstable toward disproportionation when the reduction potential for Ox/Red exceeds that for Red/Lower by enough to make the comproportionation/disproportionation free energy negative. For the couple sequence M^{n+1}/M^n and M^n/M^{n−1}, disproportionation of M^n is favorable when E°(M^{n+1}/M^n) > E°(M^n/M^{n−1}) in the appropriate direction (i.e., the higher couple is the stronger oxidant). This explains why Cu+ disproportionates in aqueous solution (2Cu+ → Cu + Cu2+) while Hg2^2+ is stable as a dimer. The criterion assumes standard-state activities; complexation or precipitation can stabilize otherwise unstable oxidation states, which is why Cu(I) is stable in ammonia or chloride media.

## 18. Additional subtopics

### 18.1 Hydrides, Zintl phases, and interstitial compounds

Beyond the ionic/covalent hydride division in section 4.1, hydrogen chemistry includes interstitial hydrides of metals (Pd, Ti) in which H occupies lattice sites and metallic hydrides that show nonstoichiometry and phase transitions. Zintl phases are polar intermetallic compounds in which a more electropositive element donates electrons to a polyanionic network of the more electronegative element (e.g., NaTl containing Tl4^4− tetrahedra or network anions). They provide electron-precise descriptions of bonding in alloys and connect to the Wade–Mingos cluster rules treated in D053.

### 18.2 Polyoxoanions and isopoly compounds

Polyoxoanions such as [P4O16]4−-type species, silicates, and heteropoly blue complexes illustrate condensation chemistry beyond simple oxyacids. Isopoly acids form by corner/edge sharing of MO4 tetrahedra; heteropoly acids incorporate a heteroatom in a central tetrahedron surrounded by MO6 octahedra. Their acid strength, redox behavior, and ion-exchange properties make them useful in catalysis and analytical chemistry, but exact speciation depends on pH, concentration, and counterions.

### 18.3 Peroxo, superoxo, and ozonide species

Oxygen can bind metals in several oxidation-level descriptions: peroxide O2^2−, superoxide O2−, and ozonide O3−. Alkali metal ozonides form with heavier alkali metals; superoxides form for K, Rb, Cs. Transition-metal peroxo complexes are key intermediates in oxygen activation (D014) and in industrial oxidation catalysis. The distinction is formal electron bookkeeping; spectroscopy and bond lengths provide the physical characterization.

### 18.4 High-pressure and low-dimensional chemistry

Pressure stabilizes denser coordination environments and can produce unusual oxidation states, metallization of molecular solids, and new hydrogen-rich superconducting candidates (a frontier topic, claims to be verified). Low-dimensional inorganic compounds—chains, layers, and clusters—exhibit properties distinct from 3D solids and connect to D015.

### 18.5 Mineral stability and the Eh–pH (Pourbaix) framework

The same potential–pH construction used for iron in section 16.2 underlies geochemical stability diagrams for minerals, where stability fields of oxides, sulfides, carbonates, and silicates are mapped against dissolved activity. Natural waters rarely reach equilibrium, so kinetic passivation (e.g., oxide films on iron) often dominates; kinetic stability is treated in D026 and corrosion in D075.

### 18.6 Worked example: aluminum speciation and amphoteric hydroxide

Aluminum illustrates coupled acid–base and precipitation equilibria. The relevant equilibria (approximate constants at 25 °C):

    Al3+ + H2O ⇌ AlOH2+ + H+,   Ka1 ~ 10−5
    Al(OH)3(s) ⇌ Al3+ + 3OH−,   Ksp ~ 10−33 (fresh precipitate; aged gibbsite differs)
    Al(OH)3(s) + OH− ⇌ [Al(OH)4]−,  K ~ 10^0.3 region (amphoteric dissolution)

At pH < ~4, dissolved Al3+ and its hydrolysis products dominate; at pH ~5–8, solid Al(OH)3 (or aged gibbsite, Al(OH)3 polymorph) precipitates; at pH > ~9–10, aluminate [Al(OH)4]− dissolves the solid. This produces the characteristic U-shaped solubility curve of amphoteric hydroxides. The narrow pH window of minimum solubility is why pH control is central to water treatment (alum coagulation, D080) and why Al3+ is toxic to fish below ~pH 5.5–6 where it becomes bioavailable — speciation, not total aluminum, determines toxicity. The exact Ksp and hydrolysis constants vary with aging, ionic strength, and temperature; values quoted are order-of-magnitude textbook figures.

### 18.7 Carbides, nitrides, and cluster compounds

Beyond oxides and halides, general inorganic chemistry includes:

- **Ionic carbides** (CaC2, Al4C3): contain C2^2− acetylide or C4− methanide ions; CaC2 + 2H2O → C2H2 + Ca(OH)2 is a classic preparation of acetylene (balances: Ca 1=1, C 2=2, H 4=4, O 2=2).
- **Interstitial carbides/nitrides** (TiC, WC, TiN): carbon/nitrogen occupy interstitial sites in metal lattices, producing very hard, refractory materials used in cutting tools and coatings (D038).
- **Covalent carbides** (SiC, B4C): network solids with diamond/zinc-blende-like bonding; SiC is a wide-band-gap semiconductor used in power electronics.
- **Metal carbonyl clusters and Zintl anions**: covered partially in D013/D053; here noted as the bridge between molecular and extended solid-state chemistry.
- **Nitrides** (BN, Si3N4, AlN): covalent/ionic network solids; Si3N4 and AlN are structural ceramics and wide-band-gap semiconductors.

These classes show that "inorganic compound" spans the full bonding continuum from ionic salts to covalent networks to metallic alloys, and that properties (hardness, conductivity, melting point) correlate with bonding type rather than with any single formula.

### 18.8 Oxyacid families and oxidation-state trends

Oxyacid strength and redox behavior follow systematic periodic trends. For a central atom, higher oxidation state generally means stronger acid character and stronger oxidizing power, because the central atom carries higher positive charge and the O–H bond is more polarized. The halogen oxoacid series is the clearest example:

    HOCl (Cl +1)  <  HOClO (Cl +3)  <  HOClO2 (Cl +5)  <  HOClO3 (Cl +7)

All four are known; acidity increases along the series and pKa(HClO4) ≈ −10 (very strong acid) while HOCl is a weak acid (pKa ≈ 7.5). Stability of the conjugate oxoanions also increases with oxidation state because resonance delocalizes charge over more oxygen atoms. The balanced formation equations for the higher oxoacids are:

    Cl2(g) + 2H2O(l) → HOCl(aq) + Cl−(aq) + H3O+(aq)   (disproportionation, cold dilute base; simplified)
    3Cl2(g) + 6OH− → 5Cl− + ClO3− + 3H2O             (hot concentrated base)
    ClO3− + ... → ClO4− requires strong oxidation (e.g., electrolysis or powerful oxidants)

The third equation is written qualitatively because perchlorate formation conditions are industrially specific; the point is oxidation-state bookkeeping, not a procedure. The sulfur oxoacid series parallels this:

    H2SO3 (S +4, sulfurous acid)  vs  H2SO4 (S +6, sulfuric acid)

with SO2 as the anhydride of H2SO3 and SO3 (or oleum) for H2SO4. The nitrogen oxoacids (HNO2, HNO3) show the same pattern: HNO3 is the stronger acid and a much stronger oxidant because N is +5 vs +3. Phosphorus offers H3PO3 (P +3, diprotic despite three H's — one H is directly bonded to P and is not acidic) and H3PO4 (P +5, triprotic), a classic illustration that formula does not determine acidity; structure does.

Two periodic trends deserve emphasis. First, across a period, oxoacid strength for the same oxidation state increases with electronegativity of the central atom (HClO4 > H2SO4 > H3PO4 in acid strength per proton, roughly). Second, down a group, oxoacid strength decreases for the same oxidation state (HClO4 > HBrO4 > HIO4), reflecting poorer orbital overlap and less effective charge withdrawal — this is the same trend that makes periodate salts thermodynamically accessible oxidants while perchlorate is kinetically inert despite similar acid strength.

### 18.9 Pseudohalides, interhalogens, and polyhalides

Several polyatomic ions mimic halide chemistry closely enough to earn the "pseudohalide" label:

- Cyanide CN− and cyanate OCN− / thiocyanate SCN− — linear triatomics or diatomics with −1 charge; they form insoluble salts (AgCN, CuSCN), complexes (ferrocyanide [Fe(CN)6]4−), and undergo redox chemistry.
- Azide N3− — linear, −1 charge, powerful reducing agent and nucleophile; heavy-metal azides are shock-sensitive (a safety class covered in D015/15_SAFETY).
- Fulminate CNO− — linkage isomer of cyanate; explosive mercury fulminate is a detonator, not a general chemical.

Pseudohalide behavior explains why "halide-like" equilibria (precipitation, complexation, solvent extraction) can be transplanted: the solubility product formalism applies to AgCN just as it does to AgCl, and ligand-exchange arguments carry over to thiocyanate linkage isomerism in coordination chemistry (D012).

Interhalogens are compounds of two or more halogens, ranging from ClF and BrF3 to ICl3 and polyhalides such as I3− and I5−. I3− forms by association:

    I2(s) + I−(aq) ⇌ I3−(aq),   K ≈ 700–800 L mol−1 at 25 °C (approximate; verify in thermodynamic tables)

which is why iodine "dissolves" in iodide solutions — a chemical fact used in starch-iodine tests and analytical iodometry (D021). Interhalogen Lewis acidity increases with the oxidation state of the central halogen (ClF3, BrF5 are strong Lewis acids accepting F−); polyhalogens illustrate that "oxidation state" and "compound type" are descriptions of electron bookkeeping, not sharp categories. Xenon compounds (XeF2, XeF4, XeO3) extend this logic to noble gases and are covered as a frontier/edge case in D050.

### 18.10 Worked example: silver chloride solubility in ammonia

The dissolution of AgCl(s) in ammonia combines Ksp and complex formation. The competing equilibria:

    AgCl(s) ⇌ Ag+ + Cl−,          Ksp ≈ 1.8×10−10 (25 °C, approximate)
    Ag+ + 2NH3 ⇌ [Ag(NH3)2]+,     β2 ≈ 10^7.2 (approximate, from section 16.4)

In 1.0 M NH3 (essentially fully unprotonated since pKa(NH4+) ≈ 9.25), the total dissolved silver is

    s = [Ag+] + [[Ag(NH3)2]+] = [Ag+](1 + β2[NH3]²) ≈ [Ag+]·β2·1.0².

Mass and charge balance give [Cl−] = s (all dissolved silver came from AgCl) and [Ag+] = s/(1 + β2[NH3]²). Therefore

    Ksp = [Ag+][Cl−] = s²/(1 + β2[NH3]²)
    s = √(Ksp·(1 + β2[NH3]²)) = √(1.8×10−10 × 10^7.2) ≈ √(1.8×10−10 × 1.6×10^7) ≈ √(2.9×10−3) ≈ 0.054 M.

So ~0.054 mol of AgCl dissolves per liter of 1 M NH3 — a small but measurable solubility that qualitative analysis exploits. Two checks: (i) free [Ag+] = s/(β2[NH3]²) ≈ 0.054/1.6×10^7 ≈ 3×10−9 M, which would give an ion product far below Ksp if considered alone — the complex is what dissolves the salt; (ii) if the ammonia were instead 0.01 M, β2[NH3]² ≈ 10^7.2×10−4 = 1.6×10^3, giving s ≈ √(1.8×10−10×1.6×10^3) ≈ 5×10−4 M — solubility scales roughly with [NH3], a prediction testable by conductance or Ag+ ion-selective electrode. This is the quantitative core of qualitative-analysis separations (D021) and explains why thiosulfate (β even larger) is used photographically to fix silver halides.

### 18.11 Worked example: Cu(I) disproportionation in water

The aqueous stability of Cu(I) follows from comparing two standard potentials: Cu2+ + e− → Cu+ (E° ≈ +0.15 V) and Cu+ + e− → Cu(s) (E° ≈ +0.52 V, approximate). For the disproportionation 2Cu+ → Cu2+ + Cu, the cell potential is E°cell = E°(reduction, Cu+/Cu) − E°(reduction, Cu2+/Cu+) = 0.52 − 0.15 = +0.37 V, giving ΔG° = −nFE° = −1 × 96485 × 0.37 ≈ −36 kJ mol−1 — strongly spontaneous under standard conditions, so aqueous Cu+ disproportionates. However, complexation changes everything: Cu+ forms very stable complexes with Cl− ([CuCl2]−, β2 ~10^5–10^6), CN−, and NH3. The conditional potential for the Cu(II)/Cu(I) couple in 1 M Cl− drops below that of Cu(I)/Cu(0) because Cu(I) is stabilized more than Cu(II) — the Nernst equation shifts each couple by (0.05916/n) log of the complexation factor. This is why CuCl(s) is stable as a solid (low solubility removes free Cu+) and why Cu(I) persists in chloride media — speciation, not intrinsic redox preference, controls oxidation-state stability. The same analysis applies to Hg2^2+ (stable as a dimer because the Hg–Hg bond adds covalent stabilization beyond the simple disproportionation criterion) and to Au(I) (disproportionates in water but is stable as [AuCl4]− or [Au(CN)2]−).

### 18.12 Worked example: phosphoric acid speciation vs pH

Phosphoric acid H3PO4 is triprotic with pKa1 ≈ 2.15, pKa2 ≈ 7.20, pKa3 ≈ 12.35 (25 °C, standard values). For a total phosphate C_T = 0.10 M, the fraction of each species is

    α0 = [H3PO4]/C_T = [H+]³/D
    α1 = [H2PO4−]/C_T = Ka1[H+]²/D
    α2 = [HPO4²−]/C_T = Ka1Ka2[H+]/D
    α3 = [PO4³−]/C_T = Ka1Ka2Ka3/D
    D = [H+]³ + Ka1[H+]² + Ka1Ka2[H+] + Ka1Ka2Ka3.

At pH 7.0 ([H+] = 10−7): Ka1[H+]² = 10−2.15×10−14 = 10−16.15; Ka1Ka2[H+] = 10−9.35×10−7 = 10−16.35; Ka1Ka2Ka3 = 10−21.7; [H+]³ = 10−21. Dominated by the α1 and α2 terms, α1 ≈ 10−16.15/(10−16.15 + 10−16.35) ≈ 0.61 and α2 ≈ 0.39. At the exact isoelectric point pH = (pKa2+pKa3)/2 ≈ 9.8, HPO4²− dominates; between pKa1 and pKa2 the monoanion H2PO4− dominates. This α-fraction method generalizes to any polyprotic system and is the working tool of buffer design (D005): the maximum buffer capacity against strong acid or base occurs at pH = pKa of the relevant pair. Biologically, the pKa2 ≈ 7.2 of phosphate is why inorganic phosphate buffers poorly at blood pH 7.4 — it sits near the α1/α2 boundary but the physiological buffer is the carbonic acid/bicarbonate pair (see D014, 24.x).

### 18.13 Non-aqueous and molten-salt acid–base chemistry

Brønsted acidity is solvent-relative: the strongest acid in a given solvent is the solvated proton, and the strongest base is the solvent's conjugate base. In liquid ammonia, NH3 + NH3 ⇌ NH4+ + NH2− defines the solvent system; acids stronger than NH4+ are leveled to NH4+, bases stronger than NH2− are leveled to NH2−. Ammonia dissolves many metals (as [M(NH3)n]x+) that are insoluble in water, and liquid NH3 is used for alkali-metal chemistry — ammonia solutions of sodium contain solvated electrons (blue) that decompose to NaNH2 + H2, a balanced reaction:

    2Na(NH3)x + 2NH3 → 2NaNH2 + H2 + 2xNH3  (solvated electrons reduce protons)

Molten salts extend this further: cryolite-based melts conduct ions and dissolve alumina for aluminum electrolysis; fluoride melts stabilize high oxidation states inaccessible in water. These systems show that "acid–base," "solubility," and "redox" are medium-dependent statements — the same ions behave differently in water, ammonia, and fluoride melts. Solvent-system theory (Lux–Flood acid–base in oxide melts) is treated in specialized texts and in D050 for exotic media.

### 18.14 Ellingham-type free-energy diagrams for oxide stability

For a metal oxidizing to MO_x, the reaction M + (x/2)O2 → MO_x has ΔG°(T) ≈ ΔH° − TΔS°. Because O2 is consumed, ΔS° is negative (gas consumed), so −TΔS° is positive and ΔG becomes less negative with increasing T. Plotting ΔG°(T) for many oxides on one diagram shows which metal reduces which oxide: the lower line is the more stable oxide. For example, aluminum's line lies far below iron's, so Al can reduce Fe2O3:

    2Al(s) + Fe2O3(s) → Al2O3(s) + 2Fe(l)

which balances atoms and charge (neutral species). This thermite reaction is exothermic and is the basis of thermite welding and some pyrotechnic applications — noted here as chemistry, not as a procedure. Ellingham analysis is qualitative without tabulated data but correctly predicts trends: oxides of metals below hydrogen on the series are reduced by H2 at moderate T; metals near the top (Ca, Mg, Al) need electrolysis or stronger reductants. A worked estimate for MgO: ΔHf° ≈ −602 kJ mol−1, ΔS° for Mg + 1/2O2 → MgO ≈ −98 J mol−1 K−1 (gas consumed); at T = 298 K, ΔG° ≈ −602 − 298(−0.098) ≈ −573 kJ mol−1; at 2000 K, ΔG° ≈ −602 + 196 ≈ −406 kJ mol−1 — MgO remains very stable even at high T, which is why Mg is used as a reducing agent only where its oxide's stability is overcome by kinetic or alloying considerations. Compare Fe2O3 → 2Fe + 3/2O2: ΔG becomes positive above ~1700 K at 1 atm O2 (the Ellingham crossover near iron's melting point), which is why iron smelting needs a CO/CO2 atmosphere — the gas-phase oxygen potential, not just temperature, controls which oxide is stable. Mineral stability diagrams in geochemistry (D042) are the same construction with aqueous species included.

### 18.15 Case study: cyanidation of gold — leaching as coupled redox–complexation thermodynamics

Gold is noble precisely because its metal–ligand chemistry without complexation is unfavorable: Au+/Au has E° ≈ +1.69 V, so O2 cannot oxidize bulk gold in neutral water. Cyanidation works because [Au(CN)2]− is one of the most stable complexes known — the overall formation constant β2 ≈ 10^38 (order of magnitude; verify against current thermodynamic tables). The Elsner equation summarizes the net process:

    4Au(s) + 8CN−(aq) + O2(g) + 2H2O(l) → 4[Au(CN)2]−(aq) + 4OH−(aq)

which balances for atoms and charge: Au 4 = 4; CN 8 = 8; charge −8 on both sides (4×(−1) + 4×(−1) = −8); O: 2 + 2 = 4 on each side; H: 4 = 4. The mechanism runs as two half-reactions: O2 + 2H2O + 4e− → 4OH− at the cathode and Au + 2CN− → [Au(CN)2]− + e− at the anode. Because complexation pulls free [Au+] down by ~38 orders of magnitude, the effective Au(I)/Au(0) potential shifts to roughly −0.5 to −0.7 V vs SHE (conditional, pH and CN− dependent) — now below the O2/OH− couple, so dissolved oxygen becomes a strong enough oxidant. This is the same conditional-potential logic as the Cu(I)/Cu(II) chloride example in 18.11, pushed to an extreme.

The instructive point is kinetics versus thermodynamics: the free-energy driving force is enormous, yet gold dissolution takes days to weeks in heap-leach heaps because the rate-limiting step is a surface reaction on passivated gold particles — cyanide must displace adsorbed species and the electron transfer is slow on the metal surface. Cyanide leaching is therefore run with activated carbon, oxygen sparging, and lime for pH control under industrial licensing; the chemistry described here is for understanding, not procedure. The same complexation-driven potential shift explains why gold dissolves in aqua regia (Cl−/NO3− oxidation) and why thiosulfate leaching is being developed as a less toxic alternative (D041).

### 18.16 Worked example: lattice-energy comparison, MgO versus NaCl

The Born–Landé expression from section 3.3,

    U_L ≈ N_A M z+ z− e²/(4π ε0 r0) (1 − 1/n),

shows that lattice energy scales as z+z−/r0 for fixed structure. NaCl and MgO share the rock-salt structure (M = 1.7476), but MgO has z = ±2 and a shorter bond length: r0(NaCl) ≈ 2.82 Å with n ≈ 9; r0(MgO) ≈ 2.10 Å with n ≈ 9. The ratio is

    U(MgO)/U(NaCl) ≈ (2×2)/(1×1) × (2.82/2.10) × (1 − 1/9)/(1 − 1/9) ≈ 4 × 1.34 ≈ 5.37.

With U(NaCl) ≈ 786 kJ mol−1 from section 16.3, the Born–Landé estimate gives U(MgO) ≈ 4200 kJ mol−1; the experimental lattice enthalpy of MgO is ≈ 3795 kJ mol−1, and the ~10% overestimate is typical because the point-charge model ignores polarization of O2− by Mg2+. Even so, the scaling explains the staggering difference in melting points: NaCl melts at 801 °C while MgO melts at ≈ 2852 °C — the z² dependence of Coulomb attraction makes small doubly charged ions orders of magnitude more strongly bound. The same scaling predicts that any oxide of a 2+/2− pair will have a much higher lattice energy than a 1+/1− halide of similar size, which is why MgO is a refractory ceramic (D038) and why MgCl2 is far more soluble/hygroscopic than expected from formula alone. Polarization corrections matter more for large, polarizable anions — the reason AgI is covalent-ish while MgO is essentially ionic despite both being 1:1 or 2:2 salts.

### 18.17 Case study: water softening — lime–soda precipitation and ion exchange

"Hardness" in water treatment is operationally the concentration of Ca2+ and Mg2+, which precipitate soap and scale boilers. The classical lime–soda process removes temporary hardness (bicarbonates) and, with excess lime, permanent hardness (sulfates, chlorides):

    Ca(HCO3)2(aq) + Ca(OH)2(aq) → 2CaCO3(s) + 2H2O(l)

which balances: Ca 2 = 2; C 2 = 2; H: 2 + 2 = 4 on each side; O: 6 + 2 = 6 + 2. The driving force is the low solubility of CaCO3 (Ksp ≈ 3.4×10−9 at 25 °C, approximate). For permanent hardness the sequence is CaSO4 + Na2CO3 → CaCO3(s) + Na2SO4, again balanced for atoms and charge. Excess lime raises pH, precipitating Mg(OH)2 (Ksp ≈ 5.6×10−12) as well, though Mg removal needs higher pH than Ca removal because Mg(OH)2 is more soluble — a speciation difference that sets process conditions.

Modern plants use ion exchange: a resin loaded with Na+ exchanges for Ca2+/Mg2+ according to

    2Na–R(s) + Ca2+(aq) ⇌ CaR2(s) + 2Na+(aq).

The selectivity sequence for typical sulfonate resins runs Ba2+ > Sr2+ > Ca2+ > Mg2+ > K+ > Na+, reflecting charge density — the resin prefers the more highly charged, better-desolvated cation. Regeneration with concentrated NaCl drives the equilibrium back by mass action, producing a concentrated brine waste stream; this is why ion exchange trades chemical sludge for regenerant waste (D080 covers the environmental balance). The underlying chemistry is identical to the precipitation and complexation equilibria of sections 6 and 10 — hardness removal is applied inorganic speciation.

### 18.18 Case study: corrosion of iron — a mixed-potential problem

Rusting of iron in aerated neutral water is not a simple redox reaction; it is a coupled electrode process on a single metal surface. The anodic half-reaction is iron dissolution:

    Fe(s) → Fe2+(aq) + 2e−,

and the cathodic half-reaction is oxygen reduction (the dominant cathode in neutral aerated water; hydrogen evolution is negligible at pH 7):

    O2(g) + 2H2O(l) + 4e− → 4OH−(aq).

Combining 2× the anode with the cathode gives the overall reaction:

    2Fe(s) + O2(g) + 2H2O(l) → 2Fe(OH)2(s),

which balances for atoms and charge. Fe(OH)2 is then oxidized and dehydrated to hydrated iron(III) oxide, the familiar rust (formally ≈ Fe2O3·xH2O; the exact hydration and phase — lepidocrocite, goethite, magnetite — depends on conditions). The thermodynamics are strongly favorable: E°(Fe2+/Fe) ≈ −0.44 V and E(O2/OH−) ≈ +0.82 V at pH 7 for 1 atm O2 (from E = 1.23 − 0.059·pH), giving a cell potential of order 1.2 V before concentration corrections. Yet corrosion rates are controlled by kinetics: the cathodic current is limited by O2 diffusion through the boundary layer, and once a continuous oxide film forms the metal may passivate. The measured corrosion potential of steel in aerated neutral water sits typically near −0.6 to −0.3 V vs SHE (order-of-magnitude range; depends on aeration, chloride, and film state) — a mixed potential where anodic and cathodic currents balance, exactly the construction of section 16.2 inverted. This is why deoxygenation, pH adjustment, sacrificial anodes (zinc), and coatings all work: each attacks a different term in the coupled kinetics. Corrosion engineering details belong to D075, but the electrochemical speciation framework is general inorganic chemistry.

### 18.19 Worked example: zinc speciation and the amphoteric hydroxide window

Zinc is amphoteric like aluminum, and its speciation window matters because Zn2+ is both an essential nutrient (D014) and a toxin above threshold. The relevant equilibria (approximate constants at 25 °C; verify before quantitative use):

    Zn2+ + 2OH− ⇌ Zn(OH)2(s),        Ksp ≈ 3×10−17
    Zn(OH)2(s) + 2OH− ⇌ [Zn(OH)4]2−(aq),   K ≈ 10^−2 region (amphoteric dissolution)

At pH 7, [OH−] = 10−7 M, so precipitation begins when [Zn2+] = Ksp/[OH−]² = 3×10−17/10−14 ≈ 3×10−3 M. Below that dissolved zinc concentration the metal stays in solution; above it Zn(OH)2 precipitates — which is why zinc is removed from acid mine drainage by neutralization to pH 8–9 (D041, D080). At pH > ~11–12 the solid redissolves as tetrahydroxozincate [Zn(OH)4]2−, producing the same U-shaped solubility curve as Al(OH)3 in 18.6 but shifted to higher pH because Zn(OH)2 is more soluble and its amphoteric window sits higher.

A second worked check: at pH 6, [OH−] = 10−8 M gives the precipitation threshold [Zn2+] = 3×10−17/10−16 = 0.3 M — zinc remains fully dissolved at mildly acidic pH unless complexed or precipitated by sulfide (ZnS, Ksp ~10−24, extremely insoluble). Sulfide precipitation is the basis of classical qualitative analysis: group II cations (including Zn2+) precipitate as sulfides in acidified solution while group IV/V sulfides (MnS, ZnS in some schemes differ — schemes vary) remain dissolved; exact groupings are scheme-dependent and should be verified against the chosen analytical protocol (D021). The general lesson repeats throughout this treatise: total concentration is meaningless for predicting a metal's behavior — only the speciation under defined pH, ligand, and ionic-strength conditions determines solubility, toxicity, and mobility.

### 18.20 Case study: the qualitative analysis of cations — a separation scheme as applied equilibria

Classical qualitative analysis is inorganic equilibria used as a decision tree. The scheme (there are several variants — the classical acid–H2S scheme described here follows the common textbook version; verify against the protocol used) separates cations by selective precipitation at controlled pH:

1. **Group I (Ag+, Pb2+, Hg2^2+):** precipitated as chlorides in ~0.3 M HCl because AgCl (Ksp ≈ 1.8×10−10), PbCl2, and Hg2Cl2 are the least soluble chlorides. The high [Cl−] also keeps other metal chlorides dissolved.
2. **Group II (Cu2+, Cd2+, Bi3+, Hg2+, As3+, Sb3+, Sn2+/4+):** precipitated as sulfides in ~0.3 M HCl. The acid suppresses S2− concentration (H2S ⇌ 2H+ + S2−, Ka1·Ka2 ≈ 10−20 to 10−26 depending on the pKa2 convention used — a known literature ambiguity for H2S; verify before quantitative use) so only the extremely insoluble sulfides (Ksp ~10−20–10−36) precipitate; with the classical Ka product ≈ 10−20, [S2−] ≈ 10−20×0.1/(0.3)² ≈ 10−20 M, enough to exceed the Ksp of CuS-type sulfides but not MnS or ZnS.
3. **Group III (Fe3+, Al3+, Cr3+):** precipitated as hydroxides at pH ~8–9 where Ksp of Fe(OH)3 (~10−38), Al(OH)3, Cr(OH)3 is exceeded while group IV sulfides remain dissolved.
4. **Group IV (Ni2+, Co2+, Mn2+, Zn2+):** precipitated as sulfides in ammoniacal solution, where higher [S2−] (no acid suppression) exceeds even the larger Ksp values (~10−20–10−25).
5. **Group V (Ca2+, Sr2+, Ba2+, Mg2+):** remain in solution; Ba2+/Sr2+/Ca2+ are then separated as carbonates or sulfates, Mg2+ as phosphate.

Each step is a conditional solubility calculation: the analyst chooses pH and ligand concentration precisely so that the target Ksp is crossed for some cations but not others. The scheme works because Ksp values span ~20 orders of magnitude across the periodic table — the same speciation framework as sections 6 and 10, deployed as a separation science (D021). Modern analysis has largely replaced the scheme with spectroscopy, but the underlying equilibria are identical.

### 18.21 Worked example: a concentration cell and the Nernst equation in practice

A concentration cell uses the same electrode on both sides with different ion activities. Consider a silver concentration cell: Ag|Ag+ (a1 = 0.10 M)||Ag+ (a2 = 0.0010 M)|Ag. The cell reaction is Ag+ (cathode, concentrated) + Ag (anode) → Ag+ (dilute) + Ag; the cell potential is

    E_cell = E° − (0.05916/1) log10(a_dilute/a_conc) = 0 − 0.05916 log10(0.001/0.10)
           = −0.05916 × log10(0.01) = −0.05916 × (−2) = +0.118 V.

The positive sign confirms the concentrated side is the cathode — the cell spontaneously transports Ag+ from high to low activity until the ratio equalizes, at which point E = 0. This is the same Nernst equation as section 17.1 applied to a full cell: E°cell = E°cathode − E°anode = 0 because the electrodes are identical, and the driving force is purely the activity ratio. Concentration cells underlie glass pH electrodes (H+ activity across a membrane), ion-selective electrodes for halides and heavy metals (D022), and membrane-potential biology (D014): the measured voltage directly reports log activity, making potentiometry the most precise activity measurement available to analytical chemistry.

## 19. Key equations

- Ka = a(H+) a(A−) / a(HA)
- pKa = −log10 Ka
- Kw = a(H+) a(OH−)
- pH = −log10 a(H+)
- ΔG° = −RT ln K = −nFE°
- E = E° − (RT/nF) ln Q
- Ksp = ∏ ai^{νi} for a dissolution equilibrium
- βn = ∏ K_i for stepwise complex formation
- ΔH = Σ ΔHf(products) − Σ ΔHf(reactants)
- ΔS and ΔG determine spontaneity under stated conditions
- Born–Landé lattice energy equation as given in section 3.3
- Octahedral CFSE: LFSE = −0.4Δo·n(t2g) + 0.6Δo·n(eg) (worked examples in 16.1)
- Pourbaix construction: couple boundary lines from Nernst equation plus Ksp hydrolysis equilibria (16.2)
- Conditional formation constant β′ = β·α_ligand with α from acid–base speciation (16.4)
- Debye–Hückel limiting law: log10 γ_i = −A z_i² √I/(1 + Ba√I) (17.3)
- Complex-enhanced solubility: s = √(Ksp(1 + β[NH3]²)) for AgCl/NH3 (18.10)
- Polyprotic speciation: α_i fractions from Ka products and [H+] (18.12)
- Ellingham estimate: ΔG°(T) ≈ ΔH° − TΔS°, with ΔS°<0 for oxide formation (18.14)
- I3− formation: I2 + I− ⇌ I3−, K ≈ 10^2.8–10^2.9 (18.9)
- Elsner cyanidation: 4Au + 8CN− + O2 + 2H2O → 4[Au(CN)2]− + 4OH− (18.15)
- Lattice-energy scaling U ∝ z+z−/r0 at fixed structure; U(MgO)/U(NaCl) ≈ 5.4 (18.16)
- Corrosion mixed potential: E_corr where anodic Fe dissolution and cathodic O2 reduction currents balance (18.18)
- Amphoteric solubility window: minimum at intermediate pH, redissolution as hydroxo complex at high pH (18.19)

## 20. Glossary

- **Amphoteric:** capable of reacting as both acid and base.
- **Coordination number:** number of donor atoms directly attached to a central atom.
- **Effective atomic number (EAN):** total electron count around a metal sought to resemble a noble gas.
- **Hydrolysis:** reaction with water producing H+ or OH− and altered species.
- **Lattice energy:** energy change associated with forming an ionic lattice from gaseous ions.
- **Ligand:** atom, ion, or molecule donating electron density to a central atom.
- **Oxoanion:** anion containing oxygen and another element.
- **Oxidation state:** formal electron bookkeeping assignment.
- **Polymorph:** different crystal structure of the same composition.
- **Solubility product (Ksp):** equilibrium constant for dissolution of a sparingly soluble salt.
- **Speciation:** distribution of an element among chemical forms under defined conditions.
- **Oxoacid:** acid containing oxygen, e.g., H2SO4, HNO3.
- **Pseudohalide:** polyatomic ion with halide-like charge and reactivity, e.g., CN−, SCN−, N3−.
- **Interhalogen:** compound of two or more halogen elements.
- **Conditional constant:** equilibrium constant valid only at specified pH, ligand concentration, and ionic strength.
- **Hardness:** operationally the Ca2+ and Mg2+ content of water.
- **Mixed potential:** electrode potential at which anodic and cathodic currents on a corroding metal balance.
- **Amphoteric hydroxide:** hydroxide soluble in both strong acid and strong base.
- **Hydrometallurgy:** extraction of metals from ores by aqueous chemical leaching.

## 21. Bibliography and authoritative sources

Use current editions and standards rather than fixed page numbers that may change. Recommended sources include:

- Cotton, F. A.; Wilkinson, G.; Murillo, C. A.; Bochmann, M. *Advanced Inorganic Chemistry*, Wiley.
- Housecroft, C. E.; Sharpe, A. G. *Inorganic Chemistry*, Pearson.
- Shriver, D. F.; Atkins, P.; Overton, T.; Rourke, J.; Weller, M.; Armstrong, F. *Inorganic Chemistry*, Oxford University Press.
- Miessler, G. L.; Fischer, P. J.; Tarr, D. A. *Inorganic Chemistry*, Pearson.
- Huheey, J. E.; Keiter, E. A.; Keiter, R. L. *Inorganic Chemistry: Principles of Structure and Reactivity*, Pearson.
- IUPAC *Compendium of Chemical Terminology* (“Gold Book”) for definitions.
- IUPAC technical reports for nomenclature, oxidation states, and solution chemistry.
- CRC Handbook of Chemistry and Physics for periodically updated constants and tables.

All numerical values in this draft are standard textbook relations unless explicitly tied to a cited source; where data could not be verified, the claim is marked `(unverified)` in later revisions.
