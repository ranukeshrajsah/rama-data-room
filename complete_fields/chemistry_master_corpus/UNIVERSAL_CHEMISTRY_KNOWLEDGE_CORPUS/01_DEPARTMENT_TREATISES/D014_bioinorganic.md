---
title: "D014 — Bioinorganic Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D014_bioinorganic.md
document_type: document
last_reviewed: 2026-11-24
---
# D014 — Bioinorganic Chemistry
- Domain ID: D014
- Department: III — Inorganic, Coordination and Organometallic Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 expansion: iron homeostasis regulation
  (ferroportin/hepcidin), Hill+Bohr combined saturation calculation,
  Marcus-theory cytochrome-c estimate, B12 radical mechanism, cisplatin
  aquation/DNA binding, metalloenzyme redox-potential ladder; v0.3
  expansion: non-heme O2 carriers, P450 and hydrogenase mechanisms,
  metal-sensing regulators, biomineralization, multicopper oxidases,
  quantitative worked examples)
- Authoring agent: Specialist C
- Status: draft
- Cross-references: D001, D002, D009, D011, D012, D013, D031, D032, D033, D035, D067, D069, D081, D082, D083, D085, D088, D089, D090

## 1. Definition and scope

Bioinorganic chemistry studies the roles of metal ions in biological systems: their transport, storage, catalysis, electron transfer, signaling, structural function, toxicity, and homeostasis. It connects coordination chemistry (D012), organometallic chemistry (D013), biochemistry (D031), chemical biology (D032), medicinal chemistry (D033), toxicology (D085), and analytical chemistry (D021–D025).

The field asks how proteins tune metal coordination geometry, oxidation state, ligand identity, and second-sphere interactions to achieve selective catalysis under aqueous, near-neutral conditions. Metal ions are both essential nutrients and potential toxins; biological selectivity depends on ligand preorganization, kinetic barriers, compartmentalization, and repair systems.

## 2. Historical development

Recognition that hemoglobin contains iron and that chlorophyll contains magnesium preceded modern structural biology. Spectroscopic studies of heme proteins, followed by X-ray crystallography and later cryo-electron microscopy, revealed active-site structures. The discovery of nitrogenase, hydrogenase, and oxygen-evolving photosystems established biological nitrogen fixation, hydrogen metabolism, and water oxidation.

Modern bioinorganic chemistry uses metalloprotein crystallography, spectroscopy, electrochemistry, kinetic isotope effects, site-directed mutagenesis, bioinformatics, and computational modeling to relate structure to function.

## 3. Essential metal ions and homeostasis

Essential metals include sodium, potassium, magnesium, calcium, manganese, iron, cobalt, nickel, copper, zinc, molybdenum, and tungsten in some organisms. Trace requirements vary widely. Alkali and alkaline-earth ions often serve osmotic, structural, and signaling roles; transition metals provide redox catalysis and Lewis-acid catalysis.

Homeostasis involves uptake transporters, chaperones, storage proteins, efflux systems, and chelators. Iron is stored in ferritin and mobilized through ferroportin/hepcidin regulation; copper is transported by dedicated chaperones; zinc is buffered by metallothionein and zinc-finger proteins. Dysregulation contributes to neurodegenerative disease, anemia, Wilson disease, Menkes disease, and metal toxicity.

## 4. Coordination environments in proteins

Protein ligands include imidazole nitrogen from histidine, carboxylate oxygen from aspartate and glutamate, phenolate oxygen from tyrosine, thiolate sulfur from cysteine, thioether sulfur from methionine, backbone amide nitrogen/oxygen, water/hydroxide, and specialized porphyrin or cluster ligands. Protein folding preorganizes donor atoms but rarely enforces ideal geometry.

Common motifs include tetrahedral Zn(II), square-planar Cu sites, distorted octahedral Fe sites, trigonal-bipyramidal Ni sites in hydrogenases, and cubane Fe–S clusters. Distortion can create “entatic” strain that tunes reactivity; the term is qualitative and should not be treated as a precise universal energy parameter.

## 5. Hemoglobin and oxygen transport

Hemoglobin contains four heme prosthetic groups, each binding one O2 molecule. The heme iron cycles between Fe(II) and Fe(III); only Fe(II) binds O2 reversibly. Oxyhemoglobin formation is cooperative:

    Hb + O2 ⇌ HbO2.

The Hill equation approximates fractional saturation:

    Y = pO2^n / (P50^n + pO2^n),

where Y is fractional saturation, pO2 is oxygen partial pressure, P50 is the pressure at half saturation, and n is an empirical cooperativity coefficient. Values vary with species, pH, temperature, and allosteric effectors; specific numerical values are condition-dependent.

The Bohr effect links oxygen affinity to pH and CO2 through proton-coupled conformational changes. 2,3-Bisphosphoglycerate also modulates affinity in human hemoglobin. Myoglobin binds oxygen noncooperatively and serves as an intracellular oxygen store/diffusion facilitator.

Carbon monoxide binds heme strongly and can impair oxygen transport. Oxygen binding is reversible; carbon monoxide toxicity is a biochemical hazard, not a general laboratory procedure.

## 6. Oxygen activation and reactive oxygen species

Many metalloenzymes activate O2 for substrate oxidation. Monooxygenases incorporate one O atom into substrate and reduce the other to water:

    RH + O2 + 2e− + 2H+ → ROH + H2O.

This simplified equation balances atoms and charge if RH and ROH are treated as neutral organic species. In enzymes, electrons come from NAD(P)H or other donors through electron-transfer chains.

Oxygen activation can produce reactive oxygen species (ROS), including superoxide, hydrogen peroxide, hydroxyl radical, and singlet oxygen. These species damage biomolecules but also serve signaling and immune functions.

### 6.1 Superoxide dismutase

Superoxide dismutases catalyze:

    2O2− + 2H+ → H2O2 + O2.

Copper/zinc and manganese isoforms are common. The reaction balances atoms and charge: left charge 0, right charge 0; oxygen atoms balance as 4 on each side and hydrogen atoms as 2 on each side.

### 6.2 Catalase

Catalase decomposes hydrogen peroxide:

    2H2O2 → 2H2O + O2.

This equation balances atoms and charge. Catalase contains heme iron in many organisms and is a major antioxidant defense.

## 7. Cytochrome oxidase and aerobic respiration

Cytochrome c oxidase reduces O2 to water while oxidizing cytochrome c. A simplified representation is:

    4Cyt c(Fe2+) + O2 + 4H+ + 4e− → 4Cyt c(Fe3+) + 2H2O.

Here Cyt c(Fe2+) and Cyt c(Fe3+) denote protein-bound iron oxidation states, not complete molecular net charges. The equation balances atoms and charge when the protein scaffold contributes equal charge on both sides; electrons are shown explicitly to make the redox stoichiometry clear. Proton pumping across the membrane is an additional function and is not represented by this chemical equation.

## 8. Iron–sulfur proteins and electron transfer

Iron–sulfur clusters include [2Fe–2S], [3Fe–4S], and [4Fe–4S] motifs. They participate in electron transfer, substrate binding, radical chemistry, and enzymatic catalysis. Cluster geometry and protein environment tune reduction potentials over a wide range.

A generic cluster redox reaction can be written:

    [Fe–S]ox + e− ⇌ [Fe–S]red,

with E° depending on cluster type, oxidation states, and protein environment. Specific potentials must be measured or calculated under defined conditions.

Nitrogenase contains an Fe–Mo cofactor that binds and reduces N2. The simplified stoichiometry for biological nitrogen fixation is:

    N2 + 8H+ + 8e− → 2NH3 + H2.

This balances atoms and charge. In vivo, electrons are supplied by ferredoxin and ATP hydrolysis is required; the equation omits those biological cofactors for clarity.

## 9. Photosynthetic metal centers

Photosystem II oxidizes water at a Mn4CaO5 cluster, producing O2, protons, and electrons:

    2H2O → O2 + 4H+ + 4e−.

This balances atoms and charge. The mechanism proceeds through successive oxidation states of the oxygen-evolving complex; details remain active research and depend on proton/electron transfer and protein dynamics.

Photosystem I and cytochrome b6f complexes use iron–sulfur, heme, and copper-containing centers for electron transfer. Chlorophyll and pheophytin are magnesium and demetallated tetrapyrrole pigments, respectively.

## 10. Zinc enzymes

Zinc(II) is redox-inert under biological conditions and serves as a Lewis acid and structural ion. Carbonic anhydrase catalyzes:

    CO2 + H2O → HCO3− + H+.

This balances atoms and charge. The zinc ion activates water/hydroxide and stabilizes transition states; detailed mechanism involves zinc-bound hydroxide attacking CO2 and proton transfer through a network of residues.

Other zinc enzymes include carboxypeptidases, matrix metalloproteinases, alkaline phosphatases, and alcohol dehydrogenases. Zinc fingers use cysteine/histidine coordination for DNA binding rather than catalysis.

## 11. Copper proteins

Copper cycles among Cu(I), Cu(II), and Cu(III) in selected enzymes. Type I copper centers mediate electron transfer; multicopper oxidases reduce O2 to water; cytochrome c oxidase contains copper centers coupled to heme. Copper proteins require careful ligand environments to avoid uncontrolled ROS generation.

The Cu/Zn superoxide dismutase reaction is the same net superoxide disproportionation shown above. Copper transport disorders illustrate the importance of dedicated homeostatic pathways.

## 12. Nickel enzymes

Nickel is essential in some organisms for urease, hydrogenase, carbon monoxide dehydrogenase, and methyl-coenzyme M reductase. [NiFe] hydrogenases oxidize H2:

    H2 → 2H+ + 2e−.

This balances atoms and charge. The enzyme couples H2 oxidation to electron acceptors such as NAD+ or ferredoxin through protein electron-transfer chains.

Urease catalyzes urea hydrolysis:

    CO(NH2)2 + H2O → 2NH3 + CO2.

This balances atoms and charge. Nickel is coordinated by cysteine and histidine ligands at the active site; mechanism details depend on pH and substrate binding.

## 13. Cobalt and vitamin B12

Vitamin B12 contains cobalt coordinated by a corrin ring and an axial ligand. Methylcobalamin and adenosylcobalamin participate in methyl transfer and radical rearrangements. Co(I) is a strong reductant; Co(II) and Co(III) states participate in catalysis.

Methyl transfer can occur by nucleophilic attack or radical mechanisms depending on the enzyme and substrate; a fully balanced generic equation is not useful because B12 speciation and substrate charge are enzyme-specific.

## 14. Molybdenum and tungsten enzymes

Molybdenum enzymes include nitrogenase, nitrate reductase, sulfite oxidase, xanthine oxidase, and aldehyde oxidase. Molybdenum cycles among Mo(IV), Mo(V), and Mo(VI), often through oxo/hydroxo coordination and molybdopterin cofactors.

A simplified nitrate reduction half-reaction is

    NO3− + 6H+ + 5e− → 1/2N2 + 3H2O.

This balances atoms and charge: left charge −1+6−5=0, right 0. Biological nitrate reductases may produce nitrite rather than N2; the equation represents a deeper reduction endpoint only when conditions and enzymes support it.

Wolfram-containing enzymes occur in some archaea and bacteria; tungsten cycles among oxidation states analogous to molybdenum in some active sites. Claims about specific tungsten enzymes should be verified in current literature.

## 15. Calcium and magnesium in biology

Calcium is a second messenger and structural ion. It binds proteins such as calmodulin, troponin C, and many enzymes. Calcium signaling involves pumps, channels, buffers, and sensors; steady-state concentrations are tightly regulated because calcium overload is cytotoxic.

Magnesium is essential for ATP complexes, chlorophyll, ribosomes, and many kinases. Mg2+ coordinates phosphate groups and stabilizes nucleic acid structures. Unlike transition metals, Mg2+ and Ca2+ are generally redox-inert under biological conditions.

### 15.1 Dedicated transport and chaperone systems

Metal specificity is achieved not only by binding affinity but also by dedicated transporters. Transferrin binds Fe(III) in blood and delivers iron through transferrin receptors; ferroportin exports iron from cells and is regulated by hepcidin. Copper is transported by chaperones and P-type ATPases, with defects producing Menkes and Wilson diseases. Zinc is buffered by metallothionein and transferred by specialized transporters.

These systems illustrate a key bioinorganic principle: the “free” aqueous metal ion is usually a poor descriptor. Most metals are protein-bound, compartmentalized, or kinetically trapped. Bioavailability, toxicity, and catalytic activity depend on speciation rather than total elemental concentration.

### 15.2 Metallomics and analytical speciation

Metallomics aims to identify all metal-containing species in a biological sample, their oxidation states, coordination environments, and concentrations. Techniques include ICP-MS for total metal quantification, size-exclusion and ion-exchange chromatography coupled to ICP-MS for speciation, X-ray fluorescence imaging for spatial distribution, and mass spectrometry for metallopeptide identification. Spectroscopic methods such as XAS and EPR can probe oxidation state and local coordination in complex mixtures.

A central challenge is preserving native speciation during sample preparation. pH, ionic strength, oxygen exposure, temperature, and protein denaturation can alter metal binding. Results therefore require careful controls and orthogonal methods.

### 15.3 Bioinspired and artificial metalloenzymes

Bioinorganic chemistry inspires artificial catalysts for water oxidation, nitrogen fixation, CO2 reduction, and C–H activation. Strategies include embedding metal complexes in protein scaffolds, using porphyrin and salen models, engineering second-sphere hydrogen-bond networks, and combining photoredox chemistry with metal centers. Success requires matching the enzyme’s preorganization, proton/electron transfer, and substrate channeling—not merely reproducing the metal ion.

Artificial metalloenzymes demonstrate that protein environments can tune metal reactivity in ways difficult to achieve with small molecules alone. However, many synthetic systems are less active, less selective, or less stable than natural enzymes; performance claims require direct comparison under identical conditions.

### 15.4 Metal ion dynamics in disease

Metal dyshomeostasis contributes to Alzheimer disease, Parkinson disease, amyotrophic lateral sclerosis, and other disorders. Iron accumulation can promote oxidative damage; copper and zinc participate in protein aggregation and synaptic dysfunction; manganese exposure affects basal ganglia function. The causal roles are complex and often debated; correlation does not establish mechanism.

Therapeutic strategies include chelation, metal chaperone modulation, antioxidant treatment, and enzyme replacement. Any clinical application requires medical evidence and regulatory approval; this treatise does not recommend treatments.

### 15.5 Redox cofactor coupling

Metalloenzymes rarely act as isolated metal sites; they are embedded in electron-transfer chains. Ferredoxins, flavins, quinones, NAD(P)H, and cytochromes couple substrate oxidation to proton pumping, ATP synthesis, or biosynthesis. For nicotinamide cofactors,

    NADP+ + 2e− + H+ → NADPH,

and similarly

    NAD+ + 2e− + H+ → NADH,

balance atoms and charge when the oxidized cofactor carries a +1 charge and the reduced form is neutral. These are bookkeeping equations; enzyme-bound forms may have different protonation states.

### 15.6 Metal-based imaging and therapeutics

Metal complexes are used in diagnostic imaging, especially gadolinium-based MRI contrast agents, and in therapeutics such as platinum anticancer drugs and metallodrug candidates. Their activity depends on uptake, speciation, ligand exchange, redox chemistry, and off-target toxicity. Clinical claims require regulatory evidence; this treatise provides only chemical context.

## 16. Metal toxicity and essentiality

Metal toxicity depends on dose, speciation, route of exposure, and organism. Lead interferes with heme biosynthesis and neurological function; mercury binds thiols and disrupts proteins; cadmium accumulates in kidney and liver; arsenic disrupts thiol chemistry; chromium(VI) is a strong oxidant; excess copper and iron generate ROS.

Essentiality and toxicity are concentration- and form-dependent. Chelation therapy can be beneficial for specific metal poisonings but requires medical supervision; this treatise does not provide treatment protocols.

## 17. Bioinorganic spectroscopy and methods

Key techniques include electronic absorption and resonance Raman for heme and charge-transfer bands; EPR for paramagnetic metals and radicals; Mössbauer spectroscopy for iron; X-ray absorption spectroscopy for oxidation state and coordination; NMR for diamagnetic metalloproteins; and crystallography/cryo-EM for structures. Electrochemistry measures reduction potentials; kinetic isotope effects probe proton/electron transfer.

## 18. Structure–function principles

Bioinorganic catalysis combines several principles:

- preorganized ligand spheres tune metal reactivity;
- restricted substrate access controls selectivity;
- proton-coupled electron transfer links redox and acid–base chemistry;
- second-sphere residues stabilize intermediates and transition states;
- conformational dynamics gate catalysis;
- compartmentalization separates incompatible reactions;
- repair and turnover systems limit damage.

These principles are not independent laws; they emerge from thermodynamics, kinetics, and protein structure.

## 19. Frontier research

Current research includes artificial metalloenzymes, bioinspired oxygen-evolving catalysts, nitrogen-fixing synthetic systems, metalloenzyme engineering, metal-based imaging probes, metallodrugs, metal homeostasis in neurodegeneration, and computational metalloprotein dynamics. Open problems include achieving selective C–H activation, nitrogen fixation under mild conditions, and understanding metal ion dynamics in living cells.

## 20. Safety and hazard notes

Metalloprotein research involves toxic metals, reactive oxygen species, biohazards, and radiation sources for some spectroscopies. Metal salts, cyanide, mercury compounds, and concentrated acids require strict controls. This treatise gives chemical principles only and does not describe hazardous procedures.

## 21. Cross-disciplinary links

Bioinorganic chemistry links to coordination chemistry for ligand fields and substitution; organometallic chemistry for metal–carbon intermediates; biochemistry for enzyme mechanisms; toxicology for metal poisoning; analytical chemistry for metallomics; materials chemistry for artificial catalysts; and pharmacology for metallodrugs.

## 22. Worked examples

### 22.1 Hill equation: a quantitative oxygen-binding example

For adult human hemoglobin, P50 ≈ 26–27 mmHg at pH 7.4, 37 °C (condition-dependent; values vary with species and assay). With Hill coefficient n ≈ 2.8 (empirical), the saturation at pO2 = 40 mmHg is:

    Y = 40^2.8 / (26.5^2.8 + 40^2.8).

Using logs: log10(40/26.5) = log10(1.509) ≈ 0.179; so 40^2.8/26.5^2.8 = 10^(2.8×0.179) = 10^0.500 ≈ 3.16. Then Y = 3.16/(1 + 3.16) ≈ 0.76. So at a typical mixed-venous pO2 of ~40 mmHg, hemoglobin is ~76% saturated — consistent with the physiological oxygen delivery window. At pO2 = 100 mmHg (arterial), the ratio is 10^(2.8×log10(3.77)) = 10^(2.8×0.576) = 10^1.61 ≈ 41, giving Y ≈ 0.98. The steepness of the curve (high n) is what makes the Bohr shift physiologically useful: small pH changes move P50 by several mmHg and substantially alter oxygen delivery in active tissue. The Hill equation is empirical; the Adair equation (four stepwise equilibrium constants K1–K4) describes the four heme sites more rigorously, and MWC/KNF allosteric models provide the structural interpretation.

### 22.2 Cu/Zn superoxide dismutase: mechanism steps

The catalytic cycle for Cu/Zn SOD proceeds through inner-sphere electron transfer at copper:

1. O2− binds Cu(II) and reduces it: Cu(II)–enzyme + O2− → Cu(I)–enzyme + O2. Balanced: the superoxide is oxidized to O2 (loses one electron).
2. A second superoxide binds and is reduced by Cu(I): Cu(I)–enzyme + O2− + 2H+ → Cu(II)–enzyme + H2O2. Net: 2O2− + 2H+ → H2O2 + O2.

The enzyme does not consume protons net; the 2H+ are taken up and released through the catalytic cycle in the physiological form. The zinc ion plays a structural/electrostatic role, orienting the arginine residue that guides superoxide into the copper site — a textbook example of second-sphere catalysis (D012). Rate constants are near diffusion-limited (~2×10^9 M−1 s−1 for the bovine enzyme; approximate literature value).

### 22.3 Carbonic anhydrase: zinc-centered mechanism

The zinc-bound hydroxide mechanism:

1. Zn2+–OH2 ⇌ Zn2+–OH− + H+ (pKa of coordinated water ≈ 7, lowered from ~14 in bulk water by the Lewis acid metal).
2. Zn2+–OH− attacks CO2: Zn–OH− + CO2 → Zn–O–C(O)−H (a zinc-bound bicarbonate).
3. HCO3− dissociates and is replaced by water; a proton shuttle (histidine residue) transfers H+ to bulk water.

Net: CO2 + H2O → HCO3− + H+. The reaction is among the fastest known enzymatic rates (~10^6 s−1 for the best isoforms), limited partly by proton transfer rather than the chemical step — an example where product release, not bond breaking, controls rate. This connects to general acid–base catalysis (D005) and metalloenzyme kinetics (D081).

### 22.4 Nitrogenase FeMo-cofactor: electron and ATP accounting

The FeMo-cofactor (Fe7MoS9C homocitrate) binds N2 at the Mo end. The overall stoichiometry per N2:

    N2 + 8H+ + 8e− + 16ATP → 2NH3 + H2 + 16ADP + 16Pi.

The obligatory H2 evolution (one H2 per N2) is mechanistically linked to reductive elimination steps at the cofactor. Electrons arrive via ferredoxin (E° ≈ −400 mV, sufficiently reducing); ATP hydrolysis by the Fe-protein drives electron transfer through conformational gating. Two-electron transfer per ATP means nitrogen fixation is energetically very expensive — one reason biological nitrogen fixation is confined to specialized bacteria. The detailed mechanism (Janus intermediate, E4 state) remains an active research area; see D069 for the bioinspired side.

### 22.5 Speciation of iron in a biological milieu

"Free" Fe2+ in cells is essentially absent: transferrin binds Fe(III) with K ~10^22–10^23 (approximate), ferritin stores up to ~4500 Fe atoms as a ferrihydrite-like mineral core, and labile iron pools are buffered by citrate and ATP. A Pourbaix-style picture inside a cell differs from bulk water: pH ~7.2, Eh buffered by glutathione (~−240 mV in cytosol), and complexation dominates over precipitation. Fe(III) outside transferrin would hydrolyze and precipitate as Fe(OH)3; the protein keeps it soluble and redox-available. This is why iron chelators (deferoxamine, deferiprone) are therapeutically meaningful — they reshape the speciation diagram by adding a competing ligand (D033, D085).

## 23. Extended derivations

### 23.1 Adair equation vs Hill equation

For four independent-but-interacting sites, the Adair equation gives saturation as a sum over stepwise constants K1–K4:

    Y = (K1 p + 2K1K2 p² + 3K1K2K3 p³ + 4K1K2K3K4 p⁴) / (4(1 + K1 p + K1K2 p² + K1K2K3 p³ + K1K2K3K4 p⁴))

where p = pO2. The Hill equation is a two-parameter sigmoid approximation. Fitting Adair constants to oxygen-binding data reveals whether cooperativity is consistent with sequential binding models; negative cooperativity appears when later K values are smaller. The structural basis (T→R quaternary transition in hemoglobin) is described by MWC allostery; neither equation encodes mechanism.

### 23.2 Proton-coupled electron transfer thermodynamics

PCET couples an electron transfer to proton movement. For a simple PCET reaction:

    AH+ + B → A + BH+

with electron donor A and acceptor B, the equilibrium constant factors into ET and PT components. The driving force depends on the pKa of AH+ and the reduction potentials of A/A− and B/B− through a thermodynamic square scheme: ΔG°(PCET) = ΔG°(ET) + ΔG°(PT) + coupling term. The square scheme is essential because sequential ET-then-PT or PT-then-ET pathways have different barriers; concerted PCET avoids high-energy intermediates. This formalism (D028, D054) is central to photosynthetic water oxidation, where the Mn4CaO5 cluster accumulates four oxidizing equivalents with coupled proton release (Kok cycle S0→S4).

### 23.3 Eh–pH speciation inside cells vs Pourbaix diagrams

Standard Pourbaix diagrams assume unit activities of dissolved species. In cells, the relevant "activity" is the free-ion concentration set by chelation: e.g., free Cu2+ is kept ~10−18 M or lower by metallothionein and chaperones, so copper speciation diagrams must be computed with conditional constants. The consequence: potentials measured in vitro for isolated complexes often do not predict in vivo behavior. Metallomics (section 15.2) exists precisely because total elemental concentration is a poor descriptor — speciation, oxidation state, and protein environment jointly determine function and toxicity.

### 23.4 Hill coefficient as a diagnostic

nH = d(log(Y/(1−Y)))/d(log pO2) at Y = 0.5. For myoglobin nH ≈ 1 (noncooperative, single site); for hemoglobin nH ≈ 2.8–3 (strong cooperativity); for some enzymes with multiple substrates nH can be <1 (negative cooperativity). nH is a local slope, not a molecular constant — it varies along the curve for non-Hill behavior and should not be interpreted as a literal count of interacting sites except in limiting cases.

## 24. Additional subtopics

### 24.1 Selenium enzymes and selenocysteine

Selenium replaces sulfur in selenocysteine (Sec), the 21st proteinogenic amino acid, inserted via a dedicated tRNA. Selenoenzymes include glutathione peroxidases (reduce H2O2 and lipid hydroperoxides using glutathione), thioredoxin reductases, and iodothyronine deiodinases (activate thyroid hormone). The Se–H bond is weaker and more nucleophilic than S–H, giving faster catalysis but also greater oxidative sensitivity — selenium chemistry thus couples antioxidant defense to a redox-active trace element. Dietary selenium essentiality and toxicity are dose-dependent; speciation (selenite, selenate, selenomethionine) determines bioavailability.

### 24.2 Vanadium and molybdenum cofactor enzymes

Vanadium is used by some algae (vanabins, vanadium-dependent haloperoxidases that oxidize bromide to hypobromous acid for defense) and by a few nitrogen-fixing bacteria (vanadium nitrogenase, an alternative to FeMo nitrogenase with somewhat different properties). Molybdenum cofactor (Moco) enzymes — sulfite oxidase, xanthine oxidase, aldehyde oxidase, nitrate reductase — share a molybdopterin dithiolene coordination sphere; Moco deficiency is a human metabolic disease. These examples show that "trace metal" status is phylogenetically patchy: an element essential in one lineage may be absent in another.

### 24.3 Arsenic biochemistry and speciation

Arsenic enters cells as arsenate (AsO4^3−, phosphate mimic) or arsenite (AsO2−/As(OH)3, sulfhydryl-reactive). Arsenate is reduced to arsenite, which binds vicinal thiols in proteins and glutathione; methylation ( Challenger pathway) produces monomethylarsonic and dimethylarsinic acids. The toxicity order depends on oxidation state and speciation — a direct application of the speciation principle of D011. Aquatic arsenic chemistry and remediation are covered in D044/D079.

### 24.4 Metallodrugs: cisplatin and beyond

Cisplatin, cis-[PtCl2(NH3)2], enters cells and undergoes aquation (Cl− replaced by H2O) to give the electrophilic species that crosslinks DNA guanine N7 atoms, triggering apoptosis. Transplatin is much less active — the cis geometry is required for the 1,2-intrastrand crosslink. Mechanism details and resistance (glutathione conjugation, nucleotide excision repair) are in D033/D085. Other metallodrugs include auranofin (Au(I) thiolate for rheumatoid arthritis), ruthenium complexes in clinical trials, and gallium nitrate for hypercalcemia — all examples where speciation and ligand exchange kinetics determine activity.

### 24.5 Oxygen toxicity and the ROS cascade

Incomplete reduction of O2 produces ROS: O2 + e− → O2− (superoxide); O2− + e− + 2H+ → H2O2; H2O2 + e− + H+ → OH− + •OH (hydroxyl radical); •OH + e− + H+ → H2O. The one-electron reduction potentials make each successive reduction more favorable for the oxidant produced, so ROS propagate damage: superoxide dismutase and catalase (section 6) intercept O2− and H2O2 before they reach •OH. Glutathione peroxidase reduces H2O2 and lipid peroxides using glutathione:

    2GSH + H2O2 → GSSG + 2H2O.

This balances atoms and charge (GSH neutral thiol convention; enzymatic forms vary). The ROS cascade is central to oxidative stress, aging hypotheses, and immune signaling (D085).

### 24.6 Chlorophyll and the light reactions

Chlorophyll a/b are Mg-porphyrins; pheophytin is the demetallated form. Light absorption promotes porphyrin π→π* states that transfer energy to reaction centers. Photosystem II uses the Mn4CaO5 cluster (Kok S-states) to oxidize water; cytochrome b6f and plastocyanin (a blue copper protein) mediate electron transfer to PSI, which reduces ferredoxin and ultimately NADP+:

    NADP+ + 2e− + H+ → NADPH (repeated above).

The net photochemistry oxidizes two waters to O2 while reducing two NADP+ to NADPH, with proton translocation driving ATP synthesis; because protonation states of NADP+/NADPH and phosphate species vary with pH, a single balanced overall equation is not meaningful — the elementary half-reactions above carry the quantitative content.

### 24.7 Manganese enzymes and arginase

Manganese is the second most abundant transition metal in biology after iron. Mn(II) activates arginase (urea cycle), phosphoenolpyruvate carboxylase, and superoxide dismutase (mitochondrial Mn-SOD). Mn can also be toxic: chronic manganese exposure produces manganism, a Parkinson-like syndrome from basal ganglia accumulation — an example where an essential trace element becomes a neurotoxin at high dose. Arginase catalyzes the final step of the urea cycle:

    L-arginine + H2O → L-ornithine + urea.

This balances atoms (C6H14N4O + H2O → C5H12N2O2 + CH4N2O: C 6=6, H 16=16, N 4=4, O 2=2) and charge. The binuclear Mn(II) active site activates water for nucleophilic attack on the guanidinium carbon; mechanism details are in D081.

### 24.8 Calcium signaling thermodynamics

Cytosolic Ca2+ is kept ~10−7 M while extracellular fluid is ~10−3 M — a 10,000-fold gradient maintained by Ca2+-ATPases and the Na+/Ca2+ exchanger at cost of ATP. The electrochemical gradient means Ca2+ influx through channels is effectively irreversible and used as a fast signal: calmodulin binds Ca2+ with Kd ~10−6 M, troponin C with Kd ~10−5–10−6 M (values vary by isoform and method). Buffering by parvalbumin and other proteins shapes the Ca2+ transient waveform. This is a quantitative example of how cells exploit concentration gradients and binding equilibria for signaling — the inorganic ion as information carrier.

### 24.9 The Kok cycle: stepwise water oxidation

The oxygen-evolving complex cycles through five S-states (S0→S4) as it accumulates four oxidizing equivalents before O–O bond formation and O2 release. Each photon absorbed by P680+ drives one oxidation step coupled to proton release through the Cl−/water channels of the protein. The S-state transitions are tracked by time-resolved spectroscopy (EPR, FTIR, X-ray emission); the exact oxidation states of the four Mn and one Ca remain debated — proposals include Mn4CaO5 with localized Mn(III)/Mn(IV) distributions vs more delocalized descriptions. The mechanism is the most intensively studied bioinorganic problem because it represents the blueprint for artificial water oxidation; current synthetic catalysts (Ru, Ir complexes, Co/Ni oxides) remain far less efficient or selective than the enzyme. Detailed photocatalysis context is in D030; catalyst design in D074.

### 24.10 Heme electron-transfer chains and cytochromes

Cytochromes are heme proteins specialized for electron transfer rather than substrate chemistry. They span a wide range of reduction potentials (roughly −400 to +400 mV vs NHE depending on protein environment — values vary and must be measured per protein) set by axial ligation (His/Met in cytochrome c, His/His in cytochrome b, His/Lys in some) and protein dielectric. The energy landscape of the mitochondrial electron-transport chain — NADH → complex I → Q → complex III → cyt c → complex IV → O2 — is a sequence of tuned redox potentials that makes electron flow effectively unidirectional while conserving energy as the proton gradient. This is inorganic thermodynamics at its most refined: each metal site is a reversible, tunable one-electron wire embedded in a protein scaffold (D082, D028).

### 24.11 Non-heme oxygen carriers: hemerythrin and hemocyanin

Not all O2 transport uses heme. **Hemerythrin**, found in marine invertebrates (sipunculids, priapulids), is a non-heme diiron protein: two Fe(II) centers bridged by carboxylates and an oxygen bridges both irons upon binding. O2 binding is cooperative between the two irons and produces a distinctive violet→colorless color change (deoxyhemerythrin is colorless, oxy is violet). The mechanism involves both irons oxidizing to Fe(III) with superoxo/peroxo character — formally 2Fe(II) + O2 → 2Fe(III)–O2^2−-like resonance. **Hemocyanin**, the O2 carrier in arthropods and mollusks, uses two Cu(I) centers that bind O2 and oxidize to a dicopper(II) peroxo species — the vivid blue color of oxygenated hemolymph comes from the Cu2O2^2+ core. Both systems show the same design principle as hemoglobin — reversible O2 binding without oxidation — achieved with completely different metal centers and coordination geometries. Comparing the three carriers illustrates that O2 transport is a solved chemical problem with multiple independent evolutionary solutions; the choice of metal (Fe vs Cu) trades off abundance, redox tuning, and spectroscopic convenience rather than fundamental capability.

### 24.12 Cytochrome P450: the heme monooxygenase paradigm

Cytochrome P450 enzymes are the most abundant heme monooxygenases, catalyzing regio- and stereoselective C–H hydroxylation of drugs, steroids, and xenobiotics. The catalytic cycle:

1. Substrate binds near the heme iron (Fe(III), low-spin, water displaced).
2. First electron transfer (from NADPH via P450 reductase, a flavoprotein) reduces Fe(III) → Fe(II).
3. O2 binds → Fe(II)–O2.
4. Second electron + proton → Fe(III)–OOH (hydroperoxo).
5. Protonation and heterolytic O–O cleavage releases H2O and generates **Compound I**: formally Fe(IV)=O with a porphyrin π-cation radical — the active oxidant.
6. Compound I abstracts H• from substrate C–H (or transfers O directly), then OH rebound gives ROH; water rebinds and the cycle resets.

Net: RH + O2 + 2H+ + 2e− → ROH + H2O. The enzyme's selectivity comes from the protein pocket controlling which C–H bond is presented to Compound I — P450 can hydroxylate specific positions of complex drug molecules with high regioselectivity, which is why P450 inhibition/induction is central to drug–drug interactions (D033, D035). The Fe(IV)=O intermediate is spectroscopically characterized (Mössbauer, EPR, resonance Raman); its exact electronic structure (porphyrin radical vs Fe(V) vs oxo character) remains debated — a genuine frontier question in bioinorganic spectroscopy.

### 24.13 [NiFe] hydrogenase mechanism

The [NiFe] hydrogenases (found in bacteria and archaea) oxidize H2 at a heterodinuclear Ni–Fe active site. The mechanism involves:

1. H2 binding at the Ni–Fe site, polarized by the bridging ligands (typically cysteine thiolates, CN−, CO — the only biological use of CO and CN− as ligands).
2. Heterolytic cleavage: one H becomes a bridging hydride (H−) between Ni and Fe; the other becomes a proton transferred through a nearby base (a glutamate or cysteine residue acting as a proton relay).
3. Electron transfer through the [4Fe–4S] cluster to the acceptor (ferredoxin, NAD+).

The direction can reverse — the same enzyme can produce H2 when the electron/proton gradient favors it — which is why hydrogenases are studied for biofuel cells and H2 production (D014→D040). The active site's unusual ligands (CN−, CO) are installed post-translationally by dedicated maturation proteins (HypA–F); maturation defects produce inactive enzyme, illustrating that cofactor assembly is itself a controlled biological process. Oxygen sensitivity is a major limitation — the CN−/CO ligands make the site extremely O2-labile, and O2 inactivates the enzyme by oxidizing the Ni–Fe center; this is why oxygenic photosynthesis and hydrogenases rarely coexist in the same organism.

### 24.14 Metal-sensing transcriptional regulators

Cells sense metal ions directly through metalloregulatory proteins that bind DNA and control gene expression. **Fur** (ferric uptake regulator) binds Fe2+ and represses iron-uptake genes when iron is abundant; **CueR** and **RcnR** sense copper and nickel respectively; **MerR** senses Hg2+ and activates mercury-resistance genes. These regulators typically use metal binding to induce conformational changes that alter DNA affinity — the metal ion is the allosteric effector. The selectivity problem is severe: Fur must distinguish Fe2+ from other divalent metals despite similar ionic radii, achieved through specific coordination geometry and second-sphere interactions. This is bioinorganic chemistry at the gene-regulation level — metal speciation directly controls the proteome. Dysregulation of these systems contributes to metal-overload diseases (Wilson disease involves copper-transporter defects; hemochromatosis involves hepcidin/ferroportin dysregulation).

### 24.15 Biomineralization: controlled inorganic solids in biology

Organisms precipitate inorganic solids with precise control over size, shape, and location:

- **Ferritin:** stores iron as a ferrihydrite-like mineral core (FeOOH·nH2O, ~4500 Fe atoms per 24-subunit protein shell) — a biological iron reservoir that prevents free-Fe toxicity.
- **Magnetotactic bacteria:** produce magnetite (Fe3O4) or greigite (Fe3S4) nanocrystals in membrane-bound magnetosomes, aligning cells with Earth's magnetic field — biomineralization with crystallographic control rivaling synthetic methods.
- **Bone:** hydroxyapatite Ca10(PO4)6(OH)2 mineralized within collagen matrix — calcium phosphate chemistry under biological control.
- **Diatom frustules:** biogenic silica (SiO2·nH2O) with species-specific nanoporous architectures.
- **Calcareous shells:** CaCO3 polymorph control (calcite vs aragonite) by proteins — the same polymorph problem as geological CaCO3 but under enzymatic control.

The unifying principle: biological mineralization couples supersaturation control (via ion transport and chelation) with organic matrix templating — the protein controls nucleation, growth, and polymorph selection that inorganic chemistry alone cannot. This connects bioinorganic chemistry to materials science (D038) and geochemistry (D042).

### 24.16 Multicopper oxidases and electron-transfer copper sites

Multicopper oxidases (laccase, ceruloplasmin, ascorbate oxidase) contain three or four copper centers and reduce O2 to water while oxidizing substrates:

    4Substrate(ox) + O2 + 4H+ → 4Substrate(red) + 2H2O.

The mechanism involves electron transfer from substrate through a Type 1 blue copper (long-range ET), to a Type 2 copper, and finally to the binuclear Type 3 copper pair where O2 binds and is reduced. The Type 1 site is a trigonal-planar Cu center with a strong Cys–S→Cu charge transfer giving the intense blue color and high reduction potential (~+400 to +700 mV depending on protein). These enzymes are studied for biofuel cells, lignin degradation, and as models for O2 reduction catalysts (D013, D040). Ceruloplasmin also serves as the major copper transporter in blood — linking catalytic and homeostatic functions in one protein.

### 24.17 Worked example: carbonic acid speciation in blood

The carbonic acid system buffers blood at pH ~7.4:

    CO2 + H2O ⇌ H2CO3 ⇌ H+ + HCO3− ⇌ 2H+ + CO3²−

with apparent pKa1 ≈ 6.1 (for CO2(aq)+H2CO3 combined) and pKa2 ≈ 10.3. At pH 7.4, [H+] = 10−7.4 ≈ 4.0×10−8. The fraction of bicarbonate is

    α_HCO3− = Ka1[H+]/D,  D = [H+]² + Ka1[H+] + Ka1Ka2.

Ka1 = 10−6.1 ≈ 7.9×10−7, Ka2 = 10−10.3 ≈ 5.0×10−11. Numerator: 7.9×10−7 × 4.0×10−8 = 3.2×10−14. Denominator: (4.0×10−8)² + 3.2×10−14 + 7.9×10−7×5.0×10−11 ≈ 1.6×10−15 + 3.2×10−14 + 4.0×10−17 ≈ 3.36×10−14. So α_HCO3− ≈ 3.2/3.36 ≈ 0.95 — 95% of dissolved inorganic carbon is bicarbonate at physiological pH. This is why the Henderson–Hasselbalch equation for the CO2/HCO3− pair is the standard blood-gas calculation:

    pH = pKa1 + log([HCO3−]/[CO2]) → [HCO3−]/[CO2] = 10^(7.4−6.1) ≈ 20.

A normal arterial [HCO3−] ≈ 24 mM corresponds to dissolved CO2 ≈ 1.2 mM — matching alveolar pCO2 ≈ 40 mmHg via Henry's law. The buffer capacity is maximized near pH = pKa1 = 6.1, so blood operates on the upper shoulder of the buffer curve — less efficient than ideal but physiologically adequate because the CO2/HCO3− ratio (not absolute concentration) is what matters. Respiratory acidosis/alkalosis shift the ratio via ventilation; metabolic disturbances shift it via bicarbonate production/consumption — both diagnosed by this same equilibrium calculation.

### 24.18 Worked example: copper speciation and free-ion activity

Total copper in serum is ~10−5 M but essentially all is protein-bound (ceruloplasmin, albumin, transcuprein) or chaperone-bound; free Cu2+ is estimated at ~10−18 M or lower — a 13-orders-of-magnitude reduction by complexation. The principle is the same as the Fe(III) case in 22.5 but more extreme: Cu(II) forms extremely stable complexes with thiols (glutathione, metallothionein) and histidine, so the conditional formation constants are enormous. This is why "copper concentration" without speciation is meaningless in biology — total copper tells you nothing about bioavailability, toxicity, or catalytic potential. The same formalism (conditional constants, side-reaction coefficients) from D012/D021 applies, but the biological ligand environment is so complex that metallomics (15.2) uses empirical speciation rather than first-principles calculation.

### 24.19 Methane monooxygenase: non-heme C–H activation

Methane monooxygenases (sMMO with a diiron center, pMMO with a copper center) oxidize methane — the strongest C–H bond in organic chemistry (bond dissociation energy ~439 kJ mol−1) — to methanol:

    CH4 + O2 + 2H+ + 2e− → CH3OH + H2O.

The sMMO mechanism proceeds through high-valent iron-oxo intermediates (formally Fe(IV)=O or bis-Fe(IV)=O) that abstract H• from methane, followed by OH rebound — the same H-abstraction/OH-rebound strategy as P450 but with a non-heme diiron center. The enzyme is O2-dependent and requires reducing equivalents (NADH); it operates under ambient conditions where industrial methane-to-methanol processes require high T and P — a striking demonstration that biological C–H activation can rival industrial catalysis. Methanotrophs (bacteria that consume methane) are ecologically important in wetlands and are being engineered for methane mitigation and bioconversion (D081, D082).

### 24.20 Zinc alcohol dehydrogenase: hydride-transfer mechanism

Zinc-dependent alcohol dehydrogenases catalyze:

    RCH2OH + NAD+ ⇌ RCHO + NADH + H+.

The mechanism involves the catalytic zinc(II) polarizing the alcohol O–H bond, facilitating hydride transfer to NAD+ while the zinc-bound alkoxide stabilizes the transition state. Zinc is redox-inert — it does not change oxidation state — so catalysis is purely Lewis-acid polarization plus transition-state stabilization. This is the general strategy for all zinc enzymes (section 10): the metal activates water or substrate by withdrawing electron density, lowering the activation barrier without participating in redox. The equilibrium lies toward alcohol; the reverse reaction (aldehyde reduction) is used in fermentation and is industrially relevant (D082). Liver alcohol dehydrogenase is also the target of ethanol metabolism and methanol poisoning antidotes — zinc coordination chemistry with clinical consequences.

### 24.21 Mercury biochemistry and biomethylation

Mercury is not essential but is biochemically transformed. **MerR**-type regulators sense Hg2+ and activate resistance genes; **mercuric reductase** reduces Hg(II) to volatile Hg(0) using thiol chemistry:

    Hg2+ + 2e− → Hg(0)  (enzyme-bound; balanced for the metal half-reaction).

More insidiously, sulfate-reducing bacteria methylate Hg(II) to **methylmercury** (CH3Hg+), which biomagnifies through food chains and is a potent neurotoxin — the Minamata disease is the classic environmental case (D044, D085). The methylation proceeds via a corrinoid protein (methylcobalamin-like) transferring CH3− to Hg(II). This is bioinorganic chemistry with direct environmental and toxicological consequences: the same metal–carbon bond chemistry as vitamin B12, applied to a poison. Speciation (Hg2+ vs CH3Hg+ vs Hg(0)) determines toxicity, transport, and environmental fate — inorganic speciation in its most consequential form.

### 24.22 Worked example: O2 affinity from P50 values

The dissociation constant for Hb + O2 ⇌ HbO2 is approximately Kd = P50 (for a single-site approximation; for cooperative Hb the Adair constants give four stepwise Kd values). Human myoglobin P50 ≈ 2.8 mmHg and hemoglobin P50 ≈ 26.5 mmHg (condition-dependent values). The standard free-energy difference between the two dissociation reactions:

    ΔΔG° = ΔG°diss(Hb) − ΔG°diss(Mb) = RT ln(Kd_Hb/Kd_Mb) = RT ln(26.5/2.8).

At 310 K (37 °C), RT ≈ 2.58 kJ mol−1: ΔΔG° = 2.58 × ln(9.46) ≈ 2.58 × 2.25 ≈ 5.8 kJ mol−1. So hemoglobin's oxygen affinity is lower than myoglobin's by ~6 kJ/mol — a small free-energy difference (comparable to one hydrogen bond) that produces a ~10-fold P50 difference and the physiological oxygen-delivery gradient. This is the quantitative essence of allosteric regulation: protein conformational changes tune metal-site affinity by amounts comparable to weak noncovalent interactions, and evolution has tuned each heme protein's P50 to its physiological role — myoglobin stores O2 in muscle, hemoglobin delivers it, leghemoglobin buffers it in plant nodules. The Bohr effect shifts Hb P50 by several mmHg per pH unit through the same thermodynamic formalism applied to coupled proton binding.

### 24.23 Thyroperoxidase: heme-catalyzed iodine oxidation

Thyroid hormone synthesis requires oxidation of iodide and its incorporation into tyrosine residues on thyroglobulin. Thyroperoxidase (TPO), a heme-containing enzyme, catalyzes:

    2I− + H2O2 + 2H+ → I2 + 2H2O

followed by electrophilic iodination of tyrosyl residues (monoiodotyrosine, diiodotyrosine) and coupling to form T3/T4. TPO uses H2O2 as the oxidant and heme iron cycles through compound I-like high-valent states — the same O–O bond-cleavage chemistry as P450 but with halide rather than C–H as the substrate. Iodine deficiency remains a major public-health problem because thyroid hormone synthesis is iodine-limited; goiter and cretinism are the classic deficiency syndromes. The enzyme illustrates how heme chemistry is repurposed for halogen metabolism — oxidative chemistry that is toxic in most contexts (free iodine is corrosive) is harnessed and channeled by the protein environment.

### 24.24 Case study: iron homeostasis — ferritin, ferroportin, and hepcidin

Iron is essential yet toxic in free form, so mammals maintain it almost entirely protein-bound. The regulatory circuit has three key players. **Ferritin** stores iron as a ferrihydrite-like core (~4500 Fe atoms per 24-subunit cage, section 24.15); iron enters through ferroxidase activity that oxidizes Fe2+ to Fe3+ for core deposition. **Transferrin** transports Fe3+ in plasma with extremely tight binding (overall stability ~10^22 for the two-site protein; free Fe3+ in plasma is vanishingly small, ~10^20 M or lower — verify current values), and cells take it up by receptor-mediated endocytosis. **Ferroportin** is the only known cellular iron exporter; it sits in enterocyte, macrophage, and placental membranes and pumps Fe2+ out of cells.

The master regulator is the peptide hormone **hepcidin**, produced by the liver in response to iron status and inflammation. Hepcidin binds ferroportin and triggers its internalization and degradation, shutting down iron export — high hepcidin means low plasma iron. This is a post-translational regulatory mechanism: the metal transporter is destroyed, not merely inhibited, so recovery requires new protein synthesis — a slow, integrative response appropriate for a nutrient whose level must be held within a narrow window. Defects produce disease on both sides: hepcidin deficiency causes iron overload (hemochromatosis), while excess hepcidin causes anemia of inflammation or iron-refractory iron deficiency. The biochemistry is a beautiful example of inorganic speciation meeting systems biology: toxicity is not a property of "iron" but of free Fe2+ participating in Fenton chemistry —

    Fe2+ + H2O2 → Fe3+ + OH− + •OH

(balanced for atoms and charge: Fe 1, O 2, H 2; charge +2 = +3 − 1 + 0) — so every layer of homeostasis (transferrin binding, ferritin storage, ferroportin export, hepcidin control) exists to keep free iron near zero. Ceruloplasmin, a multicopper oxidase (24.16), oxidizes Fe2+ to the Fe3+ that transferrin prefers — copper chemistry enabling iron transport, a direct Cu–Fe metabolic coupling.

### 24.25 Worked example: combined Hill saturation and the Bohr shift

Sections 22.1 and 24.22 give the tools separately; combined they predict oxygen delivery quantitatively. For human hemoglobin use nH ≈ 2.8 and P50 ≈ 26.5 mmHg at pH 7.4, 37 °C; the Bohr effect shifts P50 by roughly +0.5 to +1 mmHg per 0.1 unit pH decrease in the physiological range (approximate; the coefficient is cooperative-state dependent).

At arterial pO2 = 95 mmHg, pH 7.4: (95/26.5)^2.8 = (3.58)^2.8 ≈ e^(2.8×1.276) ≈ e^3.57 ≈ 35.6, so Y = 35.6/36.6 ≈ 0.97 — hemoglobin leaves the lungs ~97% saturated.

At resting muscle pO2 ≈ 40 mmHg, pH 7.4: (40/26.5)^2.8 = (1.509)^2.8 ≈ e^(2.8×0.411) ≈ e^1.15 ≈ 3.16, so Y ≈ 3.16/4.16 ≈ 0.76 — about three-quarters saturated, releasing ~20% of bound oxygen.

Now apply the Bohr shift during exercise: pH drops to ~7.2, P50 rises to ~30 mmHg. At the same pO2 = 40 mmHg: (40/30)^2.8 = (1.333)^2.8 ≈ e^(2.8×0.288) ≈ e^0.806 ≈ 2.24, so Y ≈ 2.24/3.24 ≈ 0.69 — saturation drops from 0.76 to 0.69, releasing roughly 50% more oxygen per pass through active tissue. The thermodynamics are modest — a ~5 mmHg P50 shift — but cooperativity amplifies it into a large change in delivered oxygen. This is the quantitative content of "the Bohr effect": protons bind preferentially to the T (tensed) state of hemoglobin, shifting the allosteric equilibrium by amounts comparable to weak hydrogen bonds, and the Hill equation converts that small free-energy change into a physiologically decisive saturation difference.

### 24.26 Worked example: Marcus estimate for cytochrome c electron transfer

Cytochrome c shuttles electrons between complex III and complex IV at rates of ~10^6–10^7 s−1 in vivo (literature range; verify per donor–acceptor pair). The Marcus expression from D012 (19.4) gives an upper bound:

    ΔG‡ = (λ/4)(1 + ΔG°/λ)²,   k_et = k0 exp(−ΔG‡/RT).

For cyt c Fe(III)/Fe(II), the reorganization energy λ ≈ 0.7–1.0 eV (heme solvent/protein reorganization; approximate literature range). At ΔG° ≈ 0 (self-exchange limit), ΔG‡ = λ/4 ≈ 0.2 eV ≈ 19 kJ mol−1. With a typical k0 ~ 10^11–10^12 M−1 s−1 (collision frequency for protein–protein encounter), k_et ≈ 10^11 × exp(−19000/(8.314×298)) ≈ 10^11 × exp(−7.7) ≈ 10^11 × 4.5×10−4 ≈ 4×10^7 M−1 s−1 — remarkably close to observed physiological rates, showing that Marcus theory with a protein-appropriate λ describes biological electron transfer well.

The comparison that makes the point: for self-exchange of [Fe(H2O)6]2+/3+, λ is much larger (~2 eV) because the small aquo ion must reorganize its solvent shell substantially; proteins lower λ by pre-organizing the heme environment and restricting solvent reorganization — the "entatic state" (section 18) as a Marcus-λ optimization. Conversely, when ΔG° becomes very negative (exergonic transfer), Marcus predicts the inverted region (rate decreases) — rarely observed for proteins because conformational gating and multiple pathways keep ΔG° moderate. This single equation thus unifies chemical intuition (matching potentials for fast transfer) with the structural biology of electron-transfer chains.

### 24.27 Case study: vitamin B12 — cobalt-carbon bond homolysis and radical enzymology

The two active forms of B12 exploit the weakness of the cobalt–carbon bond. **Methylcobalamin** (MeCbl) transfers a methyl cation equivalent to homocysteine in methionine synthase:

    MeCbl + homocysteine → cob(I)alamin + methionine,

where the Co(III)–CH3 bond delivers CH3+ to the thiolate — a polar, non-radical methyl transfer (the enzyme mechanism is more precisely a methylcobalamin-dependent transmethylation with the cobalt cycling Co(III) → Co(I)). **Adenosylcobalamin** (AdoCbl) is the radical machine: the Co–CH2 bond to the 5′-deoxyadenosyl group undergoes homolysis to give a Co(II) species and a 5′-deoxyadenosyl radical:

    AdoCbl ⇌ Co(II) + 5′-dA•   (Co–C bond cleavage, driven enzymatically)

The adenosyl radical abstracts a hydrogen atom from the substrate:

    5′-dA• + R–H → 5′-dA–H + R•,

and after the substrate radical undergoes rearrangement (e.g., in methylmalonyl-CoA mutase, migration of the CoA thioester group adjacent to a radical center converts L-methylmalonyl-CoA to succinyl-CoA — the carbon skeleton rearranges with the radical shuttling the hydrogen), the product radical recombines with Co(II) and the adenosyl group is regenerated:

    R′• + Co(II)–Ado → Co(III)–Ado + R′–H (formally product release + H transfer back).

The balanced bookkeeping: the Co–C bond is weak enough (~130–170 kJ mol−1, approximate) that enzymatic distortion drives homolysis, and the radical lifetime is controlled by the protein cage — free radicals would be indiscriminate, but the enzyme channels the 5′-dA• to a specific C–H bond. This is bioinorganic chemistry at its most elegant: a single metal–carbon bond polarity switch (covalent homolysis vs ionic heterolysis) selects between two completely different catalytic strategies — polar methyl transfer and radical rearrangement — for two different vitamins' worth of human metabolism. Deficiency of B12 produces megaloblastic anemia and neurological damage precisely because these radical rearrangements and methyl transfers are non-redundant (D033, D082).

### 24.28 Worked example: cisplatin aquation and the DNA crosslink mechanism

Cisplatin, cis-[PtCl2(NH3)2], is a square-planar Pt(II) (d8) complex whose anticancer activity is a masterclass in substitution kinetics meeting molecular biology. The first step is aquation — chloride substitution by water:

    cis-[PtCl2(NH3)2] + H2O → cis-[PtCl(NH3)2(H2O)]+ + Cl−

The aquation rate at 37 °C is slow (half-life of hours in low-chloride media; intracellular [Cl−] ~ 4–20 mM partially suppresses it — the rate depends sensitively on chloride concentration through mass action, which is why the drug is given intravenously into low-Cl− plasma). The aquated species is the active electrophile: the coordinated water is a good leaving group, and the Pt(II) center undergoes associative substitution (D012, 6.1) with the N7 atom of guanine:

    cis-[PtCl(NH3)2(H2O)]+ + dG-N7 → Pt–dG adduct + H2O,

followed by loss of the second chloride and binding of a second guanine on the adjacent strand or strand segment. The product is predominantly the 1,2-intrastrand d(GpG) crosslink — two adjacent guanines on the same DNA strand bridged by Pt. This adduct kinks the DNA by ~32–60° (literature range; crystallographic estimates vary by sequence context), distorting the helix enough to trigger replication-blocking and apoptosis. Transplatin forms a different adduct profile — predominantly 1,3-intrastrand or interstrand links — and is biologically inactive, a striking demonstration that the same atoms arranged differently produce a different biological outcome. The mechanistic lesson for coordination chemistry: square-planar d8 substitution is associative, so the rate-determining step is nucleophilic attack on Pt; the trans effect (D012) directs which ligand is replaced; and the second coordination sphere (the DNA groove) controls the final adduct geometry. Platinum drugs beyond cisplatin (carboplatin, oxaliplatin) tune exactly these variables — leaving-group rate and DNA adduct geometry — a quantitative structure–activity relationship rooted in substitution mechanism.

### 24.29 Worked example: the metalloenzyme redox-potential ladder

Electron transport chains work because each carrier's reduction potential is tuned to accept electrons from the previous carrier and donate to the next. Representative midpoint potentials at pH 7 (literature values; verify per organism/conditions):

    O2/H2O:              ~+0.8 V
    cytochrome c (Fe3+/Fe2+): ~+0.25 V
    cytochrome a/a3:     ~+0.4–0.6 V region (terminal oxidase couple)
    NAD+/NADH:           ~−0.32 V
    ferredoxin (Fe–S):   ~−0.4 V
    oxygen-evolving Mn cluster / P680+: ~+1.0–1.2 V (photo-oxidized states)

The free-energy drop for a one-electron transfer between carriers is ΔG = −FΔE. For NADH → cytochrome c (ΔE ≈ 0.25 − (−0.32) = 0.57 V): ΔG ≈ −96485 × 0.57 ≈ −55 kJ mol−1 — more than enough to drive conformational change and proton pumping (complex I pumps ~4 H+ per 2e−, ≈ +20–25 kJ mol−1 per proton against the gradient). For cytochrome c → O2 via complex IV (ΔE ≈ 0.5 V for the terminal couple): another ~−48 kJ mol−1.

The deeper point is tuning: the same Fe–S cluster type spans potentials from ~−0.5 to +0.4 V depending on ligand set and protein environment — the second coordination sphere shifts E°′ by hundreds of millivolts through hydrogen bonding, dielectric environment, and backbone dipoles. This is why "redox potential" is a property of the metalloprotein, not the metal ion: azurin, rubredoxin, and ferredoxin all contain iron–sulfur or copper sites yet span a 0.9 V range — the protein is the ligand that sets the potential. The same formalism applies to photosynthesis, where the Mn4CaO5 cluster must reach ~+1.0 V to oxidize water — a potential that would be inaccessible for any simple Mn couple, achieved only by the protein-stabilized high-valent states described in 24.9.

### 24.30 Case study: [NiFe] versus [FeFe] hydrogenases — O2 tolerance as cluster architecture

Hydrogenases catalyze H2 ⇌ 2H+ + 2e− (the reverse of what fuel-cell catalysts do heterogeneously, D073), and the two great structural classes differ precisely in their O2 sensitivity — a bioinorganic lesson in active-site shielding. **[FeFe] hydrogenases** house an H-cluster: a [4Fe–4S] cube linked through a cysteine thiolate to a [2Fe] subcluster with CO, CN−, and azadiphosphine ligands. They achieve the highest known catalytic rates (TOF up to ~10^4–10^5 s−1 under optimal conditions; literature values vary widely by assay) but are extremely O2-sensitive — O2 attacks the [2Fe] cluster and destroys it within seconds. **[NiFe] hydrogenases** use a NiFe(CO)(CN)2 center with cysteine ligation; they are slower (~10^2–10^3 s−1) but many are O2-tolerant or O2-resistant.

The mechanistic basis of tolerance is structural, not electronic: in O2-tolerant [NiFe] enzymes (e.g., from Ralstonia species), a proximal [4Fe–4S] cluster sits adjacent to the NiFe center and serves as a rapid electron donor that reduces the O2-derived inhibitory species back before it can attack the catalytic metals — a built-in antioxidant relay. The maturation machinery is equally instructive: [FeFe] hydrogenases require three dedicated maturation proteins (HydE, HydF, HydG) that assemble the bizarre CO/CN− ligand set on the iron atoms — the cell has evolved a biosynthetic pathway to install diatomic ligands that no simple inorganic synthesis would produce under mild conditions. This case study shows that catalytic performance in biology is determined by the whole protein–cluster assembly — second-sphere residues, electron-relay clusters, and maturation enzymes — not by the active site alone, and that O2 tolerance is an evolved architectural feature with a clear structural mechanism (electron donation kinetics outcompeting O2 damage).

### 24.31 Worked example: oxygen content and delivery of blood

A direct clinical application of heme stoichiometry: hemoglobin binds O2 at 1.34 mL per gram of Hb (the Hüfner constant — one O2 molecule per heme, four hemes per Hb tetramer, ~22.4 L/mol at STP → 4×22.4/64400 g·mol−1 ≈ 1.39 mL/g at STP; the standard clinical value ~1.34 mL/g accounts for non-ideal conditions — verify). Normal blood contains ~15 g Hb per dL, so oxygen-carrying capacity is

    15 g/dL × 1.34 mL/g ≈ 20 mL O2 per dL of blood.

Arterial saturation ~97% and venous ~75% mean each dL delivers ~5–6 mL O2 to tissues at rest — matching measured arteriovenous O2 differences. For comparison, dissolved O2 in plasma at pO2 = 100 mmHg is only ~0.3 mL/dL (Bunsen solubility ~0.003 mL O2 per dL plasma per mmHg; approximate) — hemoglobin increases oxygen content ~60-fold, which is why anemia (low Hb) is dangerous even when lung function and pO2 are normal: the defect is in the carrier concentration, not the driving pressure. The same arithmetic underlies carbon monoxide toxicity: CO binds heme ~200–250× more tightly than O2 (approximate affinity ratio), so at COHb saturation of ~50%, half the heme sites are blocked and the remaining Hb's P50 is shifted left (carboxyhemoglobin stabilizes the R state), impairing both capacity and delivery — the quantitative basis for the clinical rule that CO poisoning is measured by COHb percentage, not by symptoms alone. These are the same speciation and equilibrium concepts of sections 5 and 23.1 expressed in clinical units.

## 25. Key equations

- Hb + O2 ⇌ HbO2
- Hill equation: Y = pO2^n/(P50^n + pO2^n)
- 2O2− + 2H+ → H2O2 + O2
- 2H2O2 → 2H2O + O2
- 2H2O → O2 + 4H+ + 4e−
- 4Cyt c(Fe2+) + O2 + 4H+ + 4e− → 4Cyt c(Fe3+) + 2H2O
- CO2 + H2O → HCO3− + H+
- H2 → 2H+ + 2e−
- CO(NH2)2 + H2O → 2NH3 + CO2
- N2 + 8H+ + 8e− → 2NH3 + H2
- RH + O2 + 2e− + 2H+ → ROH + H2O
- NO3− + 6H+ + 5e− → 1/2N2 + 3H2O
- NADP+ + 2e− + H+ → NADPH
- NAD+ + 2e− + H+ → NADH
- Hill-equation worked calculation in 22.1; SOD/C.A./nitrogenase mechanism steps in 22.2–22.4
- PCET square-scheme thermodynamics in 23.2; ROS cascade in 24.5
- Carbonic acid α-fraction calculation: α_HCO3− ≈ 0.95 at pH 7.4 (24.17)
- P450 net: RH + O2 + 2H+ + 2e− → ROH + H2O; multicopper oxidase: 4e− + O2 + 4H+ → 2H2O; TPO: 2I− + H2O2 + 2H+ → I2 + 2H2O (24.12, 24.16, 24.23)
- Ferritin stores ~4500 Fe as ferrihydrite-like core; magnetosomes produce Fe3O4/Fe3S4 (24.15)
- Hepcidin–ferroportin axis controls iron export; Fenton reaction Fe2+ + H2O2 → Fe3+ + OH− + •OH (24.24)
- Hill+Bohr combined saturation: Y = pO2^n/(P50^n + pO2^n) with pH-shifted P50 (24.25)
- Marcus estimate for cyt c: ΔG‡ = λ/4 at ΔG° = 0; k_et ≈ k0 exp(−ΔG‡/RT) (24.26)
- B12 mechanisms: MeCbl polar methyl transfer vs AdoCbl Co–C homolysis → 5′-dA• H-abstraction (24.27)
- Cisplatin aquation → Pt–dG adducts → 1,2-intrastrand d(GpG) crosslink; transplatin inactive (24.28)
- Metalloenzyme potential ladder: ΔG = −FΔE per electron; protein tunes E°′ by ~0.9 V across Fe–S sites (24.29)

## 26. Glossary

- **Bioinorganic chemistry:** study of metal ions in biological systems.
- **Heme:** iron-containing tetrapyrrole prosthetic group.
- **Metalloprotein:** protein containing a metal ion or cluster.
- **Oxygen-evolving complex:** Mn4CaO5 cluster that oxidizes water in photosystem II.
- **Proton-coupled electron transfer:** reaction coupling electron and proton movement.
- **Reactive oxygen species:** oxygen-derived radicals and oxidants such as superoxide and peroxide.
- **Second coordination sphere:** protein residues near but not directly bound to metal.
- **Entatic state:** qualitative description of strain-tuned metal site.
- **Ferritin:** iron-storage protein.
- **Metallothionein:** cysteine-rich metal-binding protein involved in zinc/copper buffering.
- **Hepcidin:** peptide hormone that degrades ferroportin to control iron export.
- **Ferroportin:** the sole known cellular iron exporter.
- **Adenosylcobalamin:** B12 cofactor that homolyzes Co–C to generate a 5′-deoxyadenosyl radical.
- **Intrastrand crosslink:** covalent bridge between adjacent bases on one DNA strand (cisplatin-DNA adduct).

## 27. Bibliography and authoritative sources

Recommended sources include:

- Lippard, S. J.; Berg, J. M. *Principles of Bioinorganic Chemistry*, University Science Books.
- Bertini, I.; Gray, H. B.; Lippard, S. J.; Valentine, J. S. *Bioinorganic Chemistry*, University Science Books.
- Spiro, T. G.; Stiefel, E. I. (eds.) *Iron Porphyrins*, Part B; and related volumes for spectroscopic details.
- Holm, R. H.; Kennepohl, J. A.; Solomon, E. I. reviews on Fe–S clusters and bioinorganic spectroscopy.
- IUPAC *Compendium of Chemical Terminology* for terminology.
- Protein Data Bank and related structural databases for verified metalloprotein structures.
- Current peer-reviewed literature for enzyme mechanisms and thermodynamic parameters.

All enzyme mechanisms are complex and condition-dependent; simplified equations in this treatise are balanced but omit cofactors unless stated.
