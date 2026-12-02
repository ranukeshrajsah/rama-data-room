---
title: "D031 — Biochemistry and Molecular Biochemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D031_biochemistry.md
document_type: document
last_reviewed: 2026-11-25
---
# D031 — Biochemistry and Molecular Biochemistry
- Domain ID: D031
- Department: VII — Biological, Medical and Pharmaceutical Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (specialist agent G — v0.4 expansion: Hill kinetics,
  isotope-tracer flux, thermodynamic-coupling and redox worked examples,
  hemoglobin cooperativity case study)
- Authoring agent: G (specialist agent for D031–D035)
- Status: draft
- Cross-references: D032, D033, D034, D035, D081, D082, D083, D084, D085

## 1. Definition and scope

Biochemistry (also called molecular biochemistry) is the chemistry of living
systems: the structures, reactions, thermodynamics, and information flow of the
molecules that constitute cells and organisms. Its scope spans the four classes
of biological macromolecules — proteins, nucleic acids, carbohydrates, and
lipids — plus the small-molecule metabolites, cofactors, and inorganic ions
that participate in their chemistry. A central problem of the discipline is
explaining how inanimate molecular chemistry gives rise to metabolism,
self-replication, and regulation.

Molecular biochemistry specifically concerns the sequence, structure, and
function of biopolymers: how genetic information encoded in DNA is transcribed
to RNA and translated to protein, and how protein structures catalyze and
control cellular chemistry. Biochemistry differs from organic chemistry in its
emphasis on aqueous, near-neutral-pH, ambient-temperature conditions; on
macromolecular structure and noncovalent interactions; and on the central
role of enzymes as catalysts. It overlaps heavily with chemical biology (D032),
medicinal chemistry (D033), analytical chemistry (D035), and enzymology
(D081).

## 2. Historical development

The discipline emerged in the late 19th and early 20th centuries from the
intersection of organic chemistry and physiology.

- **Fermentation chemistry**: Buchner (1897) showed cell-free yeast extracts
  catalyze alcoholic fermentation, establishing that biochemical reactions are
  chemical and do not require living cells — the foundation of enzymology.
- **Enzyme concept**: Eduard Buchner and later Leonor Michaelis and Maud
  Menten (1913) developed the first quantitative kinetic model of enzymatic
  catalysis, the Michaelis–Menten equation (§9).
- **Protein structure**: Emil Fischer established amino acid stereochemistry
  and peptide-bond linkage (1902); Sanger determined the amino-acid sequence of
  insulin (1950s, Nobel Prize 1958); Anfinsen's ribonuclease refolding
  experiments (1961) demonstrated that primary structure determines
  three-dimensional folding.
- **Macromolecular concept**: The acceptance that proteins and nucleic acids
  are macromolecules (over Svedberg's ultracentrifuge and later light-scattering
  work; established by the 1930s–40s) enabled biochemistry as a field.
- **Central dogma**: Crick (1958) articulated DNA → RNA → protein information
  flow; Watson, Crick, Franklin, and Wilkins resolved the DNA double helix
  (1953). Nirenberg and Matthaei cracked the genetic code (1961); the human
  genome was sequenced by 2003.
- **Structural revolution**: Perutz and Kendrew solved hemoglobin and
  myoglobin structures (Nobel 1962); protein crystallography and later NMR
  spectroscopy (Nobel 2002, Wüthrich) made structure–function analysis routine.

## 3. Mathematical foundations

Biochemistry is quantitative. Its governing mathematics includes:

- **Thermodynamics of life**: ΔG = ΔH − TΔS and ΔG°′ = −RT ln K_eq govern
  whether reactions proceed spontaneously. Living systems maintain
  non-equilibrium steady states by continuous energy input (usually ATP
  hydrolysis or ion gradients).
- **Acid–base chemistry**: The Henderson–Hasselbalch equation (§9) predicts
  protonation states, buffer capacity, and the isoelectric point of
  polyelectrolytes such as proteins.
- **Enzyme kinetics**: Michaelis–Menten, Lineweaver–Burk, and related
  treatments (§9) extract Km and kcat from rate data.
- **Binding equilibria**: The law of mass action applied to ligand binding
  (KD = k_off/k_on), Hill equations for cooperative binding, and Scatchard/
  Langmuir analyses.
- **Flux and control analysis**: Metabolic flux through pathways is analyzed
  by steady-state mass balances (metabolic flux analysis, MFA) and metabolic
  control analysis (Kacser and Heinrich).

## 4. Physical chemistry of biological systems

Biomolecules operate under constrained physical conditions:

- **Water as solvent**: Most biochemistry occurs in dilute aqueous solution.
  Hydrophobic effects — the dominant driving force in protein folding, lipid
  bilayer formation, and membrane protein insertion — are entropically driven:
  ordering water around nonpolar surfaces is unfavorable, so nonpolar groups
  aggregate, releasing ordered water.
- **Noncovalent interactions**: Hydrogen bonds (~10–40 kJ mol⁻¹ each in
  context), ionic interactions, van der Waals dispersion, π-stacking, and
  hydrophobic association combine to give macromolecular structures their
  stability and specificity.
- **Electrostatics**: Proteins are polyelectrolytes; charged residues, pH,
  ionic strength, and dielectric effects modulate activity. Membrane potentials
  (typically −40 to −90 mV across cell membranes, unverified range for
  generality) drive transport and signaling.
- **Diffusion and transport**: Small molecules move by diffusion or facilitated
  transport; membrane permeability depends on size, charge, and lipophilicity.

## 5. Atomic and molecular composition

Life is built almost exclusively from six elements: CHNOPS — carbon, hydrogen,
nitrogen, oxygen, phosphorus, sulfur — plus roughly 15–20 trace elements
(including Na, K, Mg, Ca, Fe, Zn, Cu, Mn, Mo, I, Se, Co). Carbon's tetravalency
and ability to form stable C–C, C–O, C–N, and C–S bonds provide the structural
backbone of all biomolecules.

Biological polymers are heteropolymers built from a small alphabet of
monomers:

- **Amino acids**: 20 canonical proteinogenic amino acids; all are L-configured
  (except glycine, achiral). Each has an α-amino group, α-carboxyl group, and a
  characteristic side chain. Side chains are classified nonpolar (aliphatic and
  aromatic), polar uncharged, acidic, or basic.
- **Nucleotides**: purine (adenine, guanine) and pyrimidine (cytosine, thymine,
  uracil) bases linked to ribose or deoxyribose and phosphate; the repeating
  unit of DNA/RNA.
- **Monosaccharides**: polyhydroxy aldehydes (aldoses) or ketones (ketoses);
  the canonical set includes glucose, galactose, mannose, fructose, and
  pentoses.
- **Fatty acids and isoprenoids**: hydrocarbon chains with terminal carboxyl
  groups; cholesterol and steroid hormones derive from isoprenoid (mevalonate)
  pathways.

## 6. Structure and classification of the major classes

### 6.1 Amino acids and peptides

Free amino acids in aqueous solution at physiological pH exist predominantly
as zwitterions: the α-amino group is protonated (–NH₃⁺) and the α-carboxyl
group deprotonated (–COO⁻), giving net zero charge. Each amino acid has two
relevant pKa values — carboxyl (pKa ≈ 2) and ammonium (pKa ≈ 9–10) — plus a
side-chain pKa for ionizable residues (Asp/Glu acidic; His, Lys, Arg, Cys
titratable). The isoelectric point pI is the pH at which net charge is zero;
for nonpolar amino acids pI ≈ 6.

The 20 canonical amino acids (3-letter / 1-letter codes):

| Nonpolar aliphatic | Polar uncharged | Acidic | Basic | Aromatic/other |
|---|---|---|---|---|
| Gly (G) | Ser (S) | Asp (D) | Lys (K) | Phe (F) |
| Ala (A) | Thr (T) | Glu (E) | Arg (R) | Tyr (Y) |
| Val (V) | Asn (N) | Cys (C) (sulfur) | His (H) | Trp (W) |
| Leu (L) | Gln (Q) | | | Pro (P) (imino) |
| Ile (I) | | | | Met (M) (thioether) |

Beyond the canonical 20, cells use selenocysteine (21st amino acid, encoded by
UGA recoding) and pyrrolysine (22nd, in some archaea and bacteria); both
(verified) but rare. Post-translational modifications — phosphorylation,
acetylation, glycosylation, ubiquitination, methylation — expand functional
diversity enormously without changing the genetic code.

Peptides are amino acids joined by peptide bonds, –CO–NH–, formed by
condensation (loss of H₂O). The peptide bond is planar and has partial double-
bond character (resonance between C=O and C–N), restricting rotation; the ω
dihedral is essentially fixed at 180°. Proline is unique: its side chain bonds
to the backbone nitrogen, making it a secondary amine that restricts backbone
conformation and commonly nucleates turns.

### 6.2 Proteins

Protein structure is described hierarchically:

- **Primary structure**: the linear sequence of amino acids, read N→C.
  Determined genetically; sufficient in principle to specify folding.
- **Secondary structure**: local backbone conformations stabilized by
  backbone N–H···O=C hydrogen bonds. The α-helix (3.6 residues/turn, right-
  handed) and β-sheet/β-strand (extended, inter-strand H-bonds) are the two
  canonical forms; β-turns and loops connect them. Ramachandran plots map
  allowed (φ, ψ) angles; glycine and proline occupy characteristic regions.
- **Tertiary structure**: the full three-dimensional fold of a single
  polypeptide, stabilized by hydrophobic collapse, hydrogen bonds, salt
  bridges, disulfide bonds (Cys–S–S–Cys), and metal coordination.
- **Quaternary structure**: association of multiple folded subunits
  (homooligomers or heterooligomers), e.g., hemoglobin α₂β₂, insulin stored
  as hexamers with Zn²⁺.

**Folding and stability**: Anfinsen's thermodynamic hypothesis states that the
native state is the free-energy minimum for a given sequence under
physiological conditions. Folding is cooperative and often proceeds through a
folding nucleus; chaperones (e.g., GroEL/GroES, Hsp70) assist in vivo but do
not carry sequence information. Denaturation (by heat, pH extremes,
dissociating agents) disrupts tertiary and secondary structure while often
leaving primary structure intact; renaturation can restore activity, as
Anfinsen demonstrated with ribonuclease.

**Protein classification by function**: enzymes (catalysts), structural
proteins (collagen, keratin), transport proteins (hemoglobin, ion channels),
signaling proteins (hormones, receptors, kinases), antibodies, motor proteins
(myosin, kinesin), storage proteins, and regulatory proteins. Protein families
are classified in databases such as Pfam and SCOP/CATH.

### 6.3 Enzymes

Enzymes are biological catalysts — almost always proteins, though a few RNA
catalysts (ribozymes) exist. They accelerate reactions by lowering activation
free energy through transition-state stabilization, typically achieving rate
accelerations of 10⁶–10¹² over uncatalyzed reactions (unverified general range;
varies widely). Enzyme catalysis combines proximity and orientation effects,
electrostatic preorganization of the active site, substrate strain/distortion,
and, in many cases, covalent catalysis via catalytic residues.

**Cofactors and coenzymes**: Many enzymes require non-protein helpers.
Coenzymes are organic (NAD⁺/NADH, FAD/FADH₂, coenzyme A, pyridoxal phosphate,
tetrahydrofolate, S-adenosylmethionine, ATP); metal ions (Zn²⁺ in carbonic
anhydrase, Fe in cytochromes, Mg²⁺ in kinases, Cu in oxidases) are cofactors.
The protein part is the apoenzyme; apoenzyme + cofactor = holoenzyme.

**Mechanistic classes** (EC classification): oxidoreductases (EC 1),
transferases (2), hydrolases (3), lyases (4), isomerases (5), ligases (6).
Textbook mechanisms include the serine protease catalytic triad
(His–Asp–Ser), the lysozyme substrate-distortion mechanism, and metal-dependent
hydrolysis in zinc proteases.

### 6.4 Carbohydrates

Monosaccharides are classified by carbon count (trioses through heptoses) and
by carbonyl position. Aldoses have an aldehyde; ketoses a ketone. In aqueous
solution, sugars cyclize to hemiacetals/hemiketals, creating a new stereocenter
(the anomeric carbon, C1 for aldoses). The α/β anomers differ in the
orientation of the anomeric –OH relative to the CH₂OH reference; mutarotation
equilibrates them through the open-chain form.

Key disaccharides and polysaccharides:

- **Sucrose** (Glc α1→2 Fru), **lactose** (Gal β1→4 Glc), **maltose**
  (Glc α1→4 Glc).
- **Cellulose**: β-1,4-linked glucose; linear, hydrogen-bonded sheets; the
  structural polysaccharide of plant cell walls and most abundant organic
  polymer on Earth.
- **Starch**: α-1,4-linked amylose (helical) plus amylopectin (α-1,4 with
  α-1,6 branch points); energy storage in plants.
- **Glycogen**: highly branched α-1,4/α-1,6 glucose polymer; animal energy
  storage, especially in liver and muscle.
- **Chitin**: β-1,4-linked N-acetylglucosamine; fungal cell walls and
  arthropod exoskeletons.

Carbohydrates also occur as glycoconjugates: N-linked and O-linked
N-glycosylation of proteins, glycosaminoglycan chains in proteoglycans
(e.g., heparin, hyaluronic acid), and glycolipids in membranes.

### 6.5 Lipids

Lipids are defined operationally as biomolecules insoluble in water but
soluble in organic solvents. Classes:

- **Fatty acids**: straight-chain carboxylic acids, typically C4–C24, often
  even-numbered; saturated (e.g., palmitic, stearic) or unsaturated with cis
  double bonds (e.g., oleic, linoleic, arachidonic). Essential fatty acids
  (linoleic, α-linolenic) cannot be synthesized de novo.
- **Triacylglycerols**: glycerol + three fatty acids; the principal energy
  storage form (~37 kJ g⁻¹ vs ~17 kJ g⁻¹ for carbohydrate; verify value —
  commonly cited ~9 vs ~4 kcal g⁻¹).
- **Phospholipids**: glycerophospholipids (phosphatidylcholine, -ethanolamine,
  -serine, -inositol) with two fatty acyl chains and a polar head group;
  amphipathic, forming bilayers. Sphingolipids (sphingomyelin, cerebrosides,
  gangliosides) use sphingosine instead of glycerol.
- **Sterols**: cholesterol and its esters; a membrane rigidifier and precursor
  to steroid hormones, bile acids, and vitamin D.
- **Eicosanoids**: signaling molecules (prostaglandins, thromboxanes,
  leukotrienes) derived from arachidonic acid by cyclooxygenase and
  lipoxygenase pathways; targets of NSAIDs.

The lipid bilayer is the fundamental architecture of cell membranes: a
~4–5 nm thick hydrophobic core of fatty acid tails with polar head groups
facing water; proteins embed in or associate with it. Membrane fluidity
depends on fatty-acid saturation and cholesterol content.

### 6.6 Nucleic acids

Nucleotides consist of a nitrogenous base + pentose sugar + phosphate.
Deoxyribonucleotides (in DNA) vs ribonucleotides (in RNA) differ at C2
(–H vs –OH). Canonical bases pair by hydrogen bonding: A=T (two H-bonds),
G≡C (three H-bonds); in RNA, U replaces T.

- **DNA**: typically double-stranded, antiparallel, right-handed B-form;
  sugar-phosphate backbone outside, base pairs stacked inside; ~10.5 bp per
  helical turn. Chargaff's rules (A=T, G=C) follow from complementary pairing.
- **RNA**: usually single-stranded but folds into secondary/tertiary
  structures (tRNA cloverleaf→L-shape; ribosomal RNA; mRNA; miRNA; lncRNA;
  ribozymes and riboswitches).
- **Information flow**: replication (DNA→DNA), transcription (DNA→RNA),
  translation (RNA→protein). The genetic code is degenerate (61 sense codons
  for 20 amino acids; 3 stop codons), nearly universal, and read in
  non-overlapping triplets.

## 7. Laws and principles

- **Central dogma**: DNA → RNA → protein; information does not flow backward
  from protein to nucleic acid (with the exception of reverse transcriptase in
  retroviruses).
- **Thermodynamic linkage**: coupled reactions (e.g., ATP hydrolysis driving
  unfavorable reactions) obey Hess's law; the overall ΔG must be negative.
- **Mass balance**: every metabolic pathway conserves atoms and charge;
  cofactors are regenerated catalytically (NAD⁺, CoA, etc. are not consumed).
- **Homeostasis**: cells regulate metabolite concentrations within narrow
  ranges; feedback inhibition (e.g., isoleucine inhibiting threonine
deaminase, Monod–Changeux/Jacob–Monod allostery) is a core regulatory motif.
- **Redox balance**: oxidation and reduction half-reactions must balance;
  NAD⁺/NADH and FAD/FADH₂ are the primary electron carriers.

## 8. Thermodynamics and energetics

The free-energy currency of the cell is ATP:

ATP + H₂O → ADP + Pᵢ + H⁺, ΔG°′ ≈ −30.5 kJ mol⁻¹ (at 25 °C, pH 7, ~1 mM
Mg²⁺; standard transformed value; verify exact value for conditions).

Other high-energy carriers include GTP, CTP, UTP, acetyl-CoA thioester bonds,
phosphoenolpyruvate, and creatine phosphate. Proton gradients across
membranes (proton-motive force, Δp ≈ Δψ − (2.303RT/F)ΔpH) drive ATP synthesis
through ATP synthase (chemiosmosis, Mitchell's theory, Nobel 1978).

Metabolic pathways are exergonic overall but contain endergonic steps driven
by coupling. The hydrolysis of ATP is used to phosphorylate substrates,
transport molecules against gradients, and drive polymerization.

## 9. Reactions, mechanisms, and quantitative kinetics

### 9.1 Core metabolic reactions (overview)

- **Glycolysis**: glucose → 2 pyruvate, net 2 ATP + 2 NADH per glucose;
  ten enzymatic steps; occurs in cytosol.
- **Pyruvate dehydrogenase**: pyruvate + CoA + NAD⁺ → acetyl-CoA + CO₂ +
  NADH; links glycolysis to the TCA cycle; E1–E3 complex with five cofactors.
- **Tricarboxylic acid (TCA/Krebs) cycle**: acetyl-CoA + 3 NAD⁺ + FAD +
  GDP + 2 H₂O → 2 CO₂ + 3 NADH + FADH₂ + GTP + CoA; eight steps in the
  mitochondrial matrix.
- **Oxidative phosphorylation**: NADH/FADH₂ → electron transport chain
  (complexes I–IV) → proton gradient → ATP via ATP synthase; ~P/O ratios
  ~2.5 (NADH) and ~1.5 (FADH₂) (unverified exact values vary by source).
- **Gluconeogenesis**: synthesis of glucose from non-carbohydrate precursors;
  essentially the reverse of glycolysis bypassing three irreversible steps.
- **Fatty-acid β-oxidation**: repeated cycles cleave two carbons (as acetyl-
  CoA) from fatty acyl-CoA; yields NADH and FADH₂ per cycle.
- **Pentose phosphate pathway**: generates NADPH (reductive biosynthesis,
  antioxidant defense) and ribose-5-phosphate (nucleotide synthesis).
- **Urea cycle**: disposes of nitrogen as urea in the liver; links amino-acid
  catabolism to the TCA cycle via fumarate and aspartate.
- **Photosynthesis** (light reactions + Calvin cycle) and **nitrogen fixation**
  (nitrogenase; Fe–Mo cofactor) extend biochemistry to energy capture and
  element cycling.

### 9.2 Enzyme kinetics — Michaelis–Menten

The simplest model: E + S ⇌ ES → E + P. With rapid equilibrium or
steady-state assumptions (Briggs–Haldane), the initial rate v is:

v = V_max · [S] / (K_m + [S])

where V_max = k_cat · [E]_total and K_m = (k₋₁ + k_cat)/k₁. When [S] = K_m,
v = V_max/2. Lineweaver–Burk linearization (1/v vs 1/[S]) gives slope
K_m/V_max and intercept 1/V_max, though it weights errors poorly; Eadie–
Hofstee and nonlinear regression are preferred.

**Inhibition**:
- Competitive: inhibitor competes for active site; V_max unchanged, apparent
  K_m increases. Overcome by excess substrate.
- Noncompetitive (pure): binds E and ES equally; V_max decreases, K_m unchanged.
- Uncompetitive: binds ES only; both V_max and K_m decrease.
- Mixed inhibition: combination; apparent K_m shifts either direction.
- Allosteric/irreversible: covalent modification or allosteric site binding;
  suicide inhibitors and mechanism-based inactivators.

**Catalytic efficiency**: k_cat/K_m is the second-order rate constant for the
reaction at low substrate; diffusion limits it to ~10⁸–10⁹ M⁻¹ s⁻¹; many
enzymes approach this "catalytic perfection" (e.g., triose phosphate
isomerase, carbonic anhydrase).

### 9.3 Worked pathway walkthrough — glycolysis in detail

Glycolysis converts one glucose into two pyruvate in ten enzymatic steps,
netting 2 ATP and 2 NADH. The pathway splits into an **energy-investment
phase** (steps 1–5, consuming 2 ATP) and an **energy-payoff phase** (steps
6–10, producing 4 ATP + 2 NADH), hence the net 2 ATP.

| Step | Enzyme | Reaction (simplified) | Cofactor/energy |
|---|---|---|---|
| 1 | Hexokinase | Glucose + ATP → glucose-6-phosphate + ADP | traps glucose; ΔG ≈ −16.7 kJ/mol |
| 2 | Phosphoglucose isomerase | G6P ⇌ fructose-6-phosphate | aldose→ketose |
| 3 | Phosphofructokinase-1 (PFK-1) | F6P + ATP → fructose-1,6-bisphosphate + ADP | **key regulated step**; allosterically inhibited by ATP, citrate; activated by AMP, F2,6BP |
| 4 | Aldolase | F1,6BP ⇌ DHAP + G3P | reversible aldol cleavage |
| 5 | Triose phosphate isomerase | DHAP ⇌ G3P | TIM barrel; kcat/Km ≈ 10⁸ M⁻¹s⁻¹ |
| 6 | Glyceraldehyde-3-phosphate dehydrogenase | G3P + Pi + NAD⁺ → 1,3-bisphosphoglycerate + NADH + H⁺ | **oxidation**; thioester intermediate on active-site Cys |
| 7 | Phosphoglycerate kinase | 1,3-BPG + ADP → 3-PG + ATP | first substrate-level phosphorylation |
| 8 | Phosphoglycerate mutase | 3-PG ⇌ 2-PG | bisphosphoglycerate intermediate |
| 9 | Enolase | 2-PG ⇌ PEP + H₂O | Mg²⁺-dependent |
| 10 | Pyruvate kinase | PEP + ADP → pyruvate + ATP | second substrate-level phosphorylation; regulated by ATP/alanine (inhibit), F1,6BP (activate) |

**Stoichiometric balance** (per glucose, biochemical standard state):

Glucose + 2 NAD⁺ + 2 ADP + 2 Pi → 2 pyruvate + 2 NADH + 2 H⁺ + 2 ATP + 2 H₂O

Carbon: 6 = 6 ✓. Energy bookkeeping: 2 ATP consumed (steps 1, 3) and 4 ATP
generated (steps 7, 10 ×2 for the two triose molecules) = net +2 ATP;
2 NAD⁺ reduced. Steps 1, 3, and 10 are physiologically irreversible
(large negative ΔG′), which is why gluconeogenesis must bypass them with
fructose-1,6-bisphosphatase, PEP carboxykinase, and glucose-6-phosphatase.

### 9.4 Worked pathway walkthrough — the TCA (Krebs) cycle

One turn of the cycle oxidizes one acetyl-CoA to two CO₂ while harvesting
reducing equivalents. The eight steps:

1. **Citrate synthase**: acetyl-CoA + oxaloacetate + H₂O → citrate +
   CoA-SH + H⁺. Ordered Bi-Bi mechanism; citrate synthase uses a His–Asp
   dyad to polarize the oxaloacetate carbonyl; very exergonic, pulls the
   cycle forward.
2. **Aconitase**: citrate ⇌ cis-aconitate ⇌ isocitrate. [4Fe-4S] cluster
   enables the dehydration–hydration rearrangement; citrate is first
   dehydrated to cis-aconitate then rehydrated to isocitrate.
3. **Isocitrate dehydrogenase**: isocitrate + NAD⁺ → α-ketoglutarate +
   CO₂ + NADH + H⁺. First CO₂ released; a major regulatory point
   (activated by ADP, inhibited by ATP/NADH).
4. **α-Ketoglutarate dehydrogenase**: α-ketoglutarate + CoA-SH + NAD⁺ →
   succinyl-CoA + CO₂ + NADH + H⁺. Multi-enzyme complex (E1–E3, TPP,
   lipoamide, FAD, NAD⁺) mechanistically parallel to pyruvate dehydrogenase;
   second CO₂ released.
5. **Succinyl-CoA synthetase**: succinyl-CoA + GDP + Pi → succinate +
   CoA-SH + GTP. Substrate-level phosphorylation via a succinyl-phosphate
   intermediate.
6. **Succinate dehydrogenase**: succinate + FAD (enzyme-bound) → fumarate +
   FADH₂. The only membrane-bound TCA enzyme; feeds electrons directly to
   ubiquinone (Complex II).
7. **Fumarase**: fumarate + H₂O → malate.
8. **Malate dehydrogenase**: malate + NAD⁺ → oxaloacetate + NADH + H⁺.
   Regenerates oxaloacetate to close the cycle.

**Per-turn stoichiometry** (simplified, biochemical standard state):

acetyl-CoA + 3 NAD⁺ + FAD + GDP + Pi + 2 H₂O →
2 CO₂ + CoA-SH + 3 NADH + 3 H⁺ + FADH₂ + GTP + H⁺

Carbon balance: acetyl-CoA contributes 2 C (the other 22 atoms of
CoA-SH are catalytic carrier, regenerated); 2 CO₂ = 2 C released ✓.
Per turn the cycle yields **3 NADH, 1 FADH₂, and 1 GTP**; oxidizing
these through the ETC gives ~10 ATP per acetyl-CoA. One glucose yields 2
acetyl-CoA (via 2 pyruvate), so the TCA contributes ~20 ATP-equivalents
per glucose, complementing glycolytic 2 ATP + 2 NADH.

Regulation: citrate inhibits PFK-1 and activates acetyl-CoA carboxylase;
α-ketoglutarate and succinate inhibit α-ketoglutarate dehydrogenase;
Ca²⁺ activates isocitrate dehydrogenase and α-ketoglutarate dehydrogenase
(coupling TCA flux to muscle contraction signaling).

### 9.5 Oxidative phosphorylation and ATP yield

The electron transport chain couples NADH/FADH₂ oxidation to proton
extrusion and ATP synthesis:

- **Complex I (NADH:ubiquinone oxidoreductase)**: NADH donates 2 e⁻ to
  FMN → Fe–S clusters → ubiquinone (Q → QH₂), pumping **4 H⁺** per NADH.
- **Complex II (succinate dehydrogenase)**: FADH₂ → Q; **no proton pumping**
  (it is a TCA enzyme feeding the chain).
- **Complex III (cytochrome bc₁)**: QH₂ → cytochrome c via the Q-cycle;
  pumps **4 H⁺**.
- **Complex IV (cytochrome c oxidase)**: cytochrome c → O₂ → H₂O; pumps
  **2 H⁺** (plus 2 "chemical" protons consumed forming water).
- **ATP synthase (Complex V)**: protons flow back through F₀F₁; ~4 H⁺
  per ATP synthesized including phosphate/H⁺ symport cost.

**P/O ratios** (modern consensus): NADH → ~2.5 ATP (10 H⁺/4),
FADH₂ → ~1.5 ATP (6 H⁺/4; QH₂ enters at Complex III so bypasses Complex I).
Values are slightly lower than the older textbook 3/2 convention because
of proton leak and the true H⁺/ATP stoichiometry of ~4 (verify for
specific source/conditions).

**Whole-cell energy budget per glucose (aerobic, modern P/O values)**:

| Source | Per glucose | ATP-equivalent |
|---|---|---|
| Glycolysis (substrate-level) | 2 ATP | 2 |
| Glycolysis NADH | 2 NADH × 2.5 | 5 (or ~3 if NADH must be shuttled into mitochondria via glycerol-3-phosphate) |
| Pyruvate dehydrogenase | 2 NADH × 2.5 | 5 |
| TCA | 6 NADH × 2.5 + 2 FADH₂ × 1.5 + 2 GTP | 15 + 3 + 2 = 20 |
| **Total** | | **~30–32 ATP** (commonly cited ~30–32; shuttle-dependent) |

By contrast, complete oxidation C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O releases
ΔG°′ ≈ −2870 kJ/mol; the cell captures only ~30–40% of this as ATP
phosphate-bond energy (~930–1000 kJ), the rest is lost as heat — an
illustration of thermodynamic efficiency limits in biology.

### 9.6 Worked example — β-oxidation of palmitate (C16)

Palmitoyl-CoA undergoes repeated cycles of: oxidation (FAD → FADH₂),
hydration, oxidation (NAD⁺ → NADH), and thiolysis by CoA-SH cleaving off
acetyl-CoA and shortening the chain by 2 carbons. A C16 fatty acid needs
**7 cycles**, yielding **8 acetyl-CoA, 7 NADH, and 7 FADH₂**.

ATP yield (modern P/O):
- 8 acetyl-CoA × 10 ATP = 80
- 7 NADH × 2.5 = 17.5
- 7 FADH₂ × 1.5 = 10.5
- minus 2 ATP equivalents for initial activation (fatty acid → acyl-CoA)
- **≈ 106 ATP per palmitate** (commonly cited ~106; older texts say ~129
  using P/O = 3/2).

Overall combustion check: palmitic acid C₁₆H₃₂O₂ + 23 O₂ → 16 CO₂ + 16 H₂O
balances (C:16=16; H:32=32; O:2+46=48=32+16). The β-oxidation + TCA + ETC
machinery extracts that free energy as ~106 ATP.

### 9.7 Enzyme mechanism detail — four canonical examples

**Serine protease catalytic triad (chymotrypsin, trypsin, elastase).**
The active site contains Ser195, His57, Asp102. Mechanism: (1) substrate
binds in the specificity pocket (chymotrypsin prefers bulky hydrophobic P1;
trypsin prefers Arg/Lys; elastase prefers small Ala). (2) His57 deprotonates
Ser195 (Asp102 orients His via a low-barrier H-bond), generating a
nucleophilic seroxide that attacks the peptide carbonyl, forming a
**tetrahedral intermediate** stabilized by the oxyanion hole (backbone NHs
of Gly193/Ser195). (3) Collapse expels the C-terminal fragment, leaving an
acyl-enzyme intermediate. (4) Water — activated by the same His/Asp dyad —
deacylates the enzyme, releasing the N-terminal peptide. Rate
accelerations ~10¹⁰ over uncatalyzed hydrolysis; the mechanism is
completely elucidated by X-ray crystallography and is the textbook example
of general-base/general-acid catalysis plus oxyanion-hole stabilization.

**Carbonic anhydrase (CA II).** A Zn²⁺-dependent lyase interconverting
CO₂ + H₂O ⇌ HCO₃⁻ + H⁺. Zn²⁺ is coordinated by three His residues and one
water/hydroxide. Mechanism: the Zn-bound water (pKa depressed to ~7 by
the metal) loses a proton to a His residue (proton shuttle, aided by a
second His-Thr pair), generating a Zn-bound hydroxide that nucleophilically
attacks CO₂ to form HCO₃⁻. kcat ≈ 10⁶ s⁻¹ — among the fastest known
enzymes — because every step (substrate delivery via a hydrophobic pocket,
nucleophile generation, product release) is optimized; the enzyme is
effectively diffusion-limited. Physiological roles: CO₂ transport,
pH regulation, gluconeogenesis, renal acid secretion. Clinical relevance:
acetazolamide inhibits CA for glaucoma, altitude sickness, and epilepsy.

**Lysozyme.** A glycoside hydrolase cleaving β(1→4) glycosidic bonds in
peptidoglycan (bacterial cell walls). Catalytic residues Glu35 (general
acid, protonates the leaving-group glycosidic oxygen) and Asp52
(electrostatic catalyst stabilizing the oxocarbenium-ion-like transition
state — its carboxylate is buried in a hydrophobic environment so it stays
deprotonated). The substrate is distorted into a half-chair at the scissile
bond (subsite D), which strains the glycosidic linkage and contributes
~catalytic strain energy. A nonspecific binding cleft means the enzyme
cleaves at multiple positions until the glycan is too short to bind
productively — why lysozyme is bacteriolytic but not self-destructive.

**Triose phosphate isomerase (TIM).** Catalyzes DHAP ⇌ G3P via an
enediol(ate) intermediate. TIM is a barrel-fold enzyme where loop 6 closes
over the substrate; a conserved Glu residue acts as a base, His95 protonates.
TIM achieves kcat/Km ≈ 5×10⁷–10⁸ M⁻¹s⁻¹ — essentially every DHAP molecule
that diffuses in is converted — making it a canonical "perfect enzyme";
computational studies suggest the reaction may proceed with partial quantum
tunneling of the proton transfer (frontier topic, §16).

### 9.8 Worked quantitative examples

**Michaelis–Menten calculation.** An enzyme has V_max = 120 µmol min⁻¹ mg⁻¹
and K_m = 8.0 mM for its substrate. At [S] = 8 mM, v = V_max·[S]/(K_m+[S])
= 120 × 8/(8+8) = 60 µmol min⁻¹ mg⁻¹ = V_max/2 (by definition at
[S] = K_m). At [S] = 24 mM: v = 120 × 24/(8+24) = 90 µmol min⁻¹ mg⁻¹, i.e.,
75% of V_max.

**Competitive inhibition (Cheng–Prusoff).** An inhibitor gives IC₅₀ = 50 nM
at [S] = K_m. For competitive inhibition, K_i = IC₅₀/(1 + [S]/K_m) =
50/(1+1) = 25 nM — the true affinity is twice as tight as the IC₅₀
suggests; this correction is mandatory when comparing inhibitors assayed at
different substrate concentrations.

**Thermodynamic linkage.** ATP hydrolysis (ΔG°′ ≈ −30.5 kJ/mol) drives the
endergonic phosphorylation of glucose (hexokinase step, ΔG°′ ≈ +13.8
kJ/mol for the isolated reaction); coupled ΔG ≈ −16.7 kJ/mol, so the
phosphorylation proceeds essentially irreversibly in vivo. This is the
cellular analogue of Hess's law: enzyme-catalyzed steps are not at
equilibrium; pathway flux is maintained by continuous free-energy input.

**Isoelectric point example.** Alanine has pKa(COOH) = 2.34 and
pKa(NH₃⁺) = 9.69. For a simple amino acid the pI is the mean of the two
ionization constants: pI = (2.34 + 9.69)/2 = 6.02. For acidic glutamic
acid (pKa side chain = 4.25), the neutral species is the −1 anion between
the two lowest pKa values, so pI = (2.19 + 4.25)/2 = 3.22 — explaining why
acidic residues are deprotonated (negatively charged) at pH 7.4. For basic
lysine (pKa side chain = 10.53), pI = (9.04 + 10.53)/2 = 9.74, so Lys side
chains are protonated (positively charged) at physiological pH.

### 9.9 Pathway regulation in detail

Metabolic pathways are regulated at three levels: (1) **allosteric
enzyme control** (minutes–seconds), (2) **covalent modification**
(phosphorylation/deacetylation cascades, hours–minutes), and (3)
**gene expression** (hours–days, e.g., insulin inducing glucokinase and
lipogenic enzymes; fasting inducing PEPCK and CPT1).

**Glycolysis control.** Three irreversible steps are controlled:

- **Hexokinase**: inhibited by its product glucose-6-phosphate (product
  inhibition) and by the regulatory protein GKRP (glucokinase
  regulatory protein), which sequesters glucokinase in the nucleus.
  Brain hexokinase IV (glucokinase) has a high K_m (~5–10 mM,
  unverified exact value) so it only works at high glucose — the
  "glucose sensor" of pancreatic β-cells.
- **PFK-1**: the committed step and the principal control point.
  Inhibited by ATP (allosterically, signaling energy surplus), citrate
  (signals biosynthetic precursor abundance), and H⁺ (protects against
  acidosis). Activated by AMP and ADP (energy deficit), and strongly by
  fructose-2,6-bisphosphate (F2,6BP). PFK-1 has separate allosteric and
  catalytic sites; ATP binding to the allosteric site lowers affinity
  for fructose-6-phosphate — a classic Monod–Wyman–Changeux (concerted)
  or sequential model depending on the isozyme studied.
- **Pyruvate kinase**: inhibited by ATP and alanine (alanine is the
  transamination product of pyruvate — feedback from amino-acid
  metabolism); activated by fructose-1,6-bisphosphate
  (**feed-forward activation**: the product of the PFK-1 step activates
  the last glycolytic step, preventing intermediate buildup when flux
  is high).

**Gluconeogenesis reciprocal control.** The three bypass enzymes
(fructose-1,6-bisphosphatase, PEP carboxykinase, glucose-6-phosphatase)
are regulated inversely to their glycolytic counterparts. F1,6BPase is
activated by citrate and inhibited by AMP, F2,6BP, and fructose-2,6-
bisphosphate; F2,6BP is the molecular switch — when insulin is high,
the bifunctional enzyme PFK-2/FBPase-2 (phosphofructokinase-2 /
fructose-2,6-bisphosphatase-2) is dephosphorylated and acts as PFK-2,
making F2,6BP which activates PFK-1 and inhibits F1,6BPase. Under
fasting/glucagon, the same enzyme is phosphorylated by PKA and flips to
FBPase-2 activity, destroying F2,6BP — a **futile cycle** whose net
effect is pathway direction selection. This single metabolite thus
coordinates glycolysis vs gluconeogenesis with one signaling cascade.

**The Pasteur effect.** In aerobic conditions, glycolytic flux falls
compared with anaerobic conditions even though glycolysis does not
require oxygen. The mechanism: oxygen allows the respiratory chain to
reoxidize NADH, so the cell no longer needs glycolysis for
reoxidation; more importantly, high ATP/AMP and NADH/NAD⁺ ratios
allosterically inhibit PFK-1 and pyruvate kinase. This is metabolic
"demand matching": flux through glycolysis is set by ATP demand and
NAD⁺ availability, not by substrate availability alone.

**Energy charge (Atkinson).** Cells sense adenylate energy status by
adenylate kinase equilibrium: 2 ADP ⇌ ATP + AMP. Energy charge
EC = ([ATP] + 0.5[ADP])/([ATP] + [ADP] + [AMP]) ranges 0–1; high EC
inhibits catabolic pathways (PFK-1) and activates biosynthetic ones.
AMP-activated protein kinase (AMPK) is the master energy sensor: when
AMP rises (energy deficit), AMPK phosphorylates and inactivates
acetyl-CoA carboxylase (halting fatty-acid synthesis) and activates
PFK-2's FBPase-2 activity — integrating starvation signaling (leptin,
insulin, exercise) with flux.

**Cori cycle and substrate cycling.** Lactate produced by anaerobic
glycolysis in muscle is transported to liver, reconverted to glucose
(energy cost: 6 ATP equivalents per glucose), and returned to muscle —
a classic inter-organ futile cycle that costs ~4 extra ATP per glucose
cycle but prevents lactate acidosis and recycles carbon. Substrate
cycling (simultaneous forward and reverse flux through e.g. PFK-1/
F1,6BPase) dissipates energy as heat and provides ultrasensitive
control: small changes in effector concentration produce large changes
in net flux when both directions are active.

**Worked regulation example.** Suppose hepatocyte [ATP] rises from
3 mM to 5 mM after a meal while [AMP] stays ~0.05 mM. PFK-1's apparent
K_m for fructose-6-phosphate roughly doubles (allosteric ATP binding),
cutting glycolytic flux several-fold; simultaneously F2,6BP rises
(≈5–10× increase within minutes, unverified for specific values) via
insulin-stimulated dephosphorylation of PFK-2. Net effect: glycolysis
suppressed, gluconeogenesis suppressed too (F2,6BP inhibits F1,6BPase
weakly, and insulin blocks PEPCK transcription over hours). The cell
thus shifts to glycogen synthesis and fatty-acid synthesis — the fed
state. The point: regulation is layered so that fast allosteric effects
(seconds) precede transcriptional effects (hours), allowing graded,
reversible responses before committing to enzyme synthesis.

### 9.10 Additional enzyme mechanisms — five more canonical systems

**Alcohol dehydrogenase (ADH).** A zinc-dependent oxidoreductase
converting ethanol ⇌ acetaldehyde + NADH + H⁺. The catalytic Zn²⁺ is
coordinated by Cys46, Cys174, His67, and a water molecule that becomes
the zinc-bound alkoxide after hydride transfer to NAD⁺. Mechanism:
ordered Bi-Bi — NAD⁺ binds first, then ethanol; hydride transfers from
the ethanol C1 to NAD⁺'s nicotinamide C4 (direct hydride transfer, not
radical), producing acetaldehyde bound as the zinc alkoxide, which is
released by water. The reverse reaction (acetaldehyde reduction)
produces ethanol and consumes NADH — central to alcoholic fermentation
and to the metabolism of methanol (toxic: formaldehyde/formic acid
accumulate) and ethylene glycol (to glycolate/oxalate, causing
metabolic acidosis and renal failure — the basis of toxic-alcohol
antidotes ethanol/fomepizole that compete for ADH).

**Glutathione reductase and disulfide chemistry.** Glutathione
(GSH, γ-Glu-Cys-Gly) is the cell's principal reductant. Glutathione
reductase uses FAD and NADPH to reduce oxidized glutathione (GSSG) back
to 2 GSH via a dithiol-disulfide exchange: the enzyme's active-site
Cys residues attack the GSSG disulfide, forming a mixed disulfide,
which is then reduced by NADPH through FAD. The NADPH/NADP⁺ couple
(~−0.32 V) keeps glutathione overwhelmingly reduced (~100:1 GSH:GSSG,
unverified typical ratio) — maintaining the reducing cytosol and
protecting against oxidative stress. Glutathione peroxidase then uses
GSH to reduce H₂O₂ and organic peroxides. This is the biochemical
analogue of a redox buffer: the *ratio* of reduced to oxidized
couples, not absolute concentration, is the buffered variable —
analogous to Henderson–Hasselbalch for pH.

**Enolase mechanism (detail).** The glycolytic enolase reaction
(2-phosphoglycerate → phosphoenolpyruvate + H₂O) requires Mg²⁺ and a
conserved Lys. Mechanism: Mg²⁺ coordinates the substrate's carboxylate
and phosphate oxygens, polarizing the C2–OH; a Lys residue abstracts
the proton; a Glu assists water departure; the resulting enolate is
stabilized by Mg²⁺ and protonated on oxygen to give the enol phosphate.
The enzyme also catalyzes the reverse hydration of PEP. Fluoride
inhibits enolase by forming Mg²⁺–F⁻ complexes — the molecular basis of
fluoride's antienolytic toxicity at high doses. Enolase is one of the
"moonlighting" glycolytic enzymes also found extracellularly as
plasminogen-binding proteins (neutrophil elastase inhibitor).

**Hexokinase induced fit.** Hexokinase undergoes a large
conformational change on glucose binding — the enzyme is essentially
inactive until glucose closes the active-site lid; this "induced fit"
mechanism was established by Koshland and demonstrated crystallographi-
cally. The conformational change positions the catalytic Asp (which
acts as a general base, deprotonating the glucose 6-OH) and aligns the
γ-phosphate of ATP for in-line attack. Product inhibition by G6P
occurs because G6P binds the same closed conformation with high
affinity. Hexokinase II (the cancer-associated isozyme) is
transcriptionally upregulated by HIF-1α and insulin/AKT signaling —
a key example of Warburg-effect metabolic reprogramming where cancer
cells increase glycolytic flux regardless of oxygen.

**Aconitase [4Fe-4S] chemistry.** Aconitase catalyzes citrate ⇌
aconitate ⇌ isocitrate via dehydration–hydration. The [4Fe-4S] cluster
is unusual: one Fe is labile and displaced by citrate binding,
generating a vacant coordination site — a "unique iron" mechanism.
The iron center polarizes the citrate hydroxyl for dehydration to
cis-aconitate; water then adds back in the opposite regiochemistry to
give isocitrate (not citrate). Loss of the cluster (by oxygen, NO, or
oxidative stress) inactivates the enzyme — relevant to ischemia-
reperfusion injury where aconitase is a sensitive ROS target.

### 9.11 Worked example — metabolic flux and free-energy balance

**Steady-state flux through a linear pathway.** For a pathway segment
A ⇌ B → C with irreversible second step, steady-state mass balance
gives v = k₂[B] and d[B]/dt = v₁ − v₂ = 0, so [B]_ss = v₁/k₂. If the
first step produces B at v₁ = 10 µmol/min/g and k₂ = 2 min⁻¹,
[B]_ss = 5 µM. Doubling upstream flux doubles [B] until downstream
kinetics saturate (Michaelis–Menten) — illustrating why pathway
intermediates can accumulate to toxic levels when a downstream enzyme
is inhibited (e.g., methotrexate blocking dihydrofolate reductase
accumulates dihydrofolate and depletes thymidylate).

**Free-energy budget of glycolysis under cellular conditions.** The
standard transformed ΔG°′ values hide the actual driving forces;
using cellular concentrations, phosphofructokinase operates far from
equilibrium (ΔG ≈ −20 to −30 kJ/mol, unverified for specific values)
because [F6P] and [ATP] are low relative to equilibrium. The three
irreversible steps (hexokinase, PFK-1, pyruvate kinase) each carry
large negative ΔG — this is what makes glycolysis effectively
irreversible as a pathway even though several individual steps are
reversible. Gluconeogenesis bypasses exactly these three steps; any
attempt to run glycolysis backward hits an insurmountable ΔG barrier
at these steps — the thermodynamic reason the pathway is unidirectional
in vivo.

**Cofactor balance check.** In red blood cells, which lack
mitochondria, NADH produced by glyceraldehyde-3-phosphate dehydrogenase
must be reoxidized. The cell uses the **glycerol-3-phosphate shuttle**:
cytosolic NADH reduces dihydroxyacetone phosphate to glycerol-3-
phosphate (via cytosolic GPDH), which is reoxidized by membrane-bound
mitochondrial GPDH feeding FAD → Q (Complex II), yielding ~1.5 ATP per
NADH instead of ~2.5. The net ATP yield from glycolysis in RBCs is
therefore ~2 ATP (substrate-level) with the NADH handled by the
shuttle — illustrating that "the same" pathway yields different ATP
counts in different cell types, a key point when comparing tissue
economics (brain, muscle, liver, RBC).

### 9.12 Urea cycle — nitrogen disposal stoichiometry and energetics

The urea cycle (ornithine cycle) converts toxic ammonia into urea for
excretion. Per cycle, two nitrogen atoms are fixed into one urea
molecule: one as ammonia (NH₃, via carbamoyl phosphate) and one as the
α-amino group of aspartate. The eight reactions occur partly in the
mitochondrial matrix (carbamoyl phosphate synthetase I, ornithine
transcarbamoylase) and partly in the cytosol (the remaining six,
including argininosuccinate synthetase, argininosuccinate lyase, and
arginase).

**Energetics**: the cycle consumes **4 high-energy phosphoanhydride
bonds per urea** — 2 ATP at carbamoyl phosphate synthetase I, and 1 ATP
cleaved to AMP (equivalent to 2 bonds) at argininosuccinate synthetase;
argininosuccinate lyase releases the second nitrogen as fumarate. The
often-cited shorthand "2 ATP equivalents" refers to counting the
ATP→AMP step as 2 equivalents (verify for specific source/conditions).
Fumarate then feeds back to the TCA cycle or is reconverted to
oxaloacetate for gluconeogenesis.

Key points:

- **Compartmentation**: CPS-I and OTC are mitochondrial; the rest are
  cytosolic — ornithine and citrulline must cross membranes via
  specific transporters (ORN transporter, citrin). Citrin deficiency
  causes citrullinemia type II.
- **Carbon skeleton**: the urea carbonyl carbon comes from bicarbonate,
  not from the amino acids — the amino groups are stripped from amino
  acids by transamination (aminotransferases funneling into
  glutamate/α-ketoglutarate) or oxidative deamination (glutamate
  dehydrogenase).
- **Energy cost justification**: urea is only mildly toxic compared
  with ammonia (NH₃ crosses membranes freely, causes neurotoxicity and
  hyperammonemia coma); spending ~4 high-energy bonds per nitrogen
  disposed is cheap insurance against CNS damage. Urea cycle defects
  (ornithine transcarbamoylase deficiency — X-linked; argininosuccinate
  lyase deficiency = citrullinemia; arginase deficiency) cause
  hyperammonemia that is fatal without dietary protein restriction and
  nitrogen-scavenging drugs (sodium phenylbutyrate, glycerol
  phenylbutyrate) — which conjugate ammonia into phenylacetylglutamine
  for excretion.
- **Inter-organ nitrogen flow**: skeletal muscle releases alanine and
  glutamine (the "nitrogen shuttle") to liver; the glucose–alanine
  cycle parallels the Cori cycle — muscle glycolysis produces pyruvate,
  which is transaminated to alanine carrying the amino group to liver,
  where it is deaminated and the carbon skeleton returns as glucose.

### 9.13 Worked example — Hill kinetics and cooperativity

The Michaelis–Menten equation assumes independent ligand binding and
therefore fails for oligomeric proteins. The Hill equation generalizes it:

v = V_max · [S]ⁿ / (K₀.₅ⁿ + [S]ⁿ)

where n is the Hill coefficient, a lower bound on the number of interacting
subunits (n = 1 ⇒ no cooperativity; n > 1 ⇒ positive cooperativity;
n < 1 ⇒ negative cooperativity/heterogeneity). K₀.₅ is the substrate
concentration giving half-maximal velocity.

**Worked calculation.** Hemoglobin binds O₂ cooperatively with
V_max = 1 (fractional saturation normalized) and n ≈ 2.7–2.9 in adult HbA
(~2.8 typical physiological value; Fick/Perutz structural basis: T→R
transition couples the four heme sites). Take K₀.₅ = 26.6 mmHg (P₅₀ of
HbA, i.e., pO₂ at 50 % saturation). At pO₂ = 40 mmHg:

θ = 40²·⁸ / (26.6²·⁸ + 40²·⁸)
  = (40/26.6)²·⁸ / (1 + (40/26.6)²·⁸)
  = 1.504⁷·⁸ / (1 + 1.504⁷·⁸) = 20.0 / 21.0 ≈ 0.95

So Hb is ~95 % saturated at arterial pO₂ 40 mmHg in this normalized model —
illustrating the steep sigmoidal curve that makes O₂ loading efficient but
unloading in tissue sensitive to small pO₂ drops (the physiological reason
for the Bohr effect). Contrast a hyperbolic binder (n = 1) with the same
P₅₀: θ = 40/(26.6+40) = 0.60 — cooperative Hb would be far less loaded, and
symmetrically far less able to release O₂ in the tissues. This is why the
P₅₀ shift from ~26.6 to ~31–34 mmHg in fetal HbF (γ-chains) and the right
shift by 2,3-BPG and CO₂/H⁺ (Bohr effect) are clinically measurable:
hemoglobinopathies are diagnosed partly by P₅₀ titration.

The Hill plot linearizes the equation: log(θ/(1−θ)) = n·log[S] − n·log K₀.₅,
so the slope of logit(θ) vs log[S] gives n and the x-intercept gives
log K₀.₅. Non-integer slopes (e.g., n ≈ 1.3) usually indicate a mixture of
species, partial cooperativity, or negative cooperativity rather than a
single clean mechanism.

### 9.14 Worked example — isotope tracer dilution and specific activity

Radioisotope and stable-isotope tracers measure pathway flux directly.
Key quantities: **specific activity** (SA) = radioactivity per unit mass
or mole of the compound (e.g., dpm·µmol⁻¹ for ¹⁴C or atom-% excess for
¹³C), **dilution** of tracer by unlabeled pool, and **fractional
incorporation**.

**Worked calculation.** A researcher administers 100 µCi of [U-¹⁴C]glucose
(specific activity 300 mCi·mmol⁻¹, i.e., 3.33 µCi·µmol⁻¹). Glucose
distributes into a body pool of ~250 g glucose ≈ 1.39 mol (MW 180.16).
After 30 min mixing, plasma glucose specific activity is measured at
0.8 µCi·µmol⁻¹. The isotope dilution factor is:

fraction retained = SA_plasma / SA_injected = 0.8 / 3.33 ≈ 0.24

If glucose turnover were the only sink and the tracer mixed uniformly,
the retained fraction approximates 1/(1 + k_turnover·t_mix) — but in
practice incorporation into glycogen, glycolysis, and CO₂ complicates the
simple dilution. The standard interpretation: fraction of injected label
found in a product (e.g., glycogen after 2 h) divided by injected dose and
corrected for the pool size gives the **fractional synthetic rate** —
(g product formed per unit time)/(pool size). For glycogen: if 0.6 % of
dose appears in liver glycogen and the liver glycogen pool is ~100 g, the
fractional synthesis rate ≈ (0.006 × 100 µCi-equivalents)/(pool dilution
factor × 2 h) — the point being that tracer math always reduces to
*label in product / (label dose × time × pool correction)*, with every
term carrying units of µCi, mol, and hours so the result is dimensionless
per unit time.

Modern metabolic flux analysis (MFA) generalizes this: ¹³C-labeled
substrates produce mass-isotopomer distributions (MIDs) in downstream
metabolites that are fit by least-squares to a stoichiometric model of the
network, yielding absolute fluxes in mol·h⁻¹·g⁻¹ tissue. The confidence
intervals on each flux come from the residual sum of squares of the fit —
statistical, not chemical, uncertainty.

### 9.15 Worked example — thermodynamic coupling of unfavorable reactions

Metabolism runs near-equilibrium or far-from-equilibrium reactions. The
gibbs free energy determines direction:

ΔG = ΔG°′ + RT ln Q

At 310 K (37 °C), RT = 8.314 J·mol⁻¹·K⁻¹ × 310 K = 2.577 kJ·mol⁻¹;
2.303RT = 5.94 kJ·mol⁻¹, so each tenfold change in Q changes ΔG by
−5.94 kJ·mol⁻¹ (the basis of pH/pK-style "per decade" reasoning for
biochemical equilibria).

**Worked calculation.** ATP hydrolysis: ATP + H₂O → ADP + Pᵢ has
ΔG°′ ≈ −30.5 kJ·mol⁻¹ under standard transformed conditions (pH 7, 1 mM
each, 5 mM Mg²⁺-complexed MgATP²⁻ dominant). In a resting cell the actual
ΔG of hydrolysis is ≈ −50 to −60 kJ·mol⁻¹ because [ATP] ≈ 3–5 mM,
[ADP] ≈ 0.2–0.5 mM, [Pᵢ] ≈ 1–10 mM — the mass-action ratio Q = [ADP][Pᵢ]/[ATP]
≈ (0.0005 × 0.005)/0.004 ≈ 6 × 10⁻⁴ gives RT ln Q = 2.577 × ln(6×10⁻⁴)
≈ −18.9 kJ·mol⁻¹, so ΔG ≈ −30.5 − 18.9 ≈ −49 kJ·mol⁻¹. The cell keeps
hydrolysis far from equilibrium, which is what makes ATP a useful energy
currency.

Conversely, glutamine synthetase (Gln + NH₄⁺ + ATP → Glu + ADP + Pᵢ +
H⁺) is pushed forward by ATP hydrolysis: the glutamine-forming half-reaction
has ΔG°′ ≈ +15 kJ·mol⁻¹ (unfavorable at standard conditions), but coupling
to ATP hydrolysis (−30.5) makes the overall ΔG°′ ≈ −15 kJ·mol⁻¹ —
K = exp(15000/(8.314×310)) = exp(5.82) ≈ 337. Under cellular conditions the
reaction is essentially irreversible, which is why ammonia assimilation
routes through ATP-dependent amidation rather than direct amination.

### 9.16 Worked example — hemoglobin cooperativity and the Bohr effect

**Case study.** Adult HbA: tetramer (α₂β₂), four heme sites, n_Hill ≈ 2.8,
P₅₀ ≈ 26.6 mmHg at pH 7.4, 37 °C. Fetal HbF (α₂γ₂) has P₅₀ ≈ 19–21 mmHg
(lower — γ-chain substitutions reduce 2,3-BPG binding, shifting the
oxygenation curve left so fetal Hb out-competes maternal HbA for O₂ in
the placenta). Sickle-cell HbS (β Glu6→Val) polymerizes when deoxygenated;
the polymerization is pH- and CO₂-sensitive, which is why hypoxia,
acidosis, and fever precipitate vaso-occlusive crises — the sickled
cells' reduced deformability and adhesion follow directly from
quaternary-structure destabilization.

The Bohr effect quantifies CO₂/H⁺ coupling: Δlog P₅₀/ΔpH ≈ −0.4 to −0.5
(B−H coefficient) — a fall of 0.1 pH unit raises P₅₀ by ~10 %, promoting
O₂ unloading exactly where metabolism acidifies tissue. Mechanistically,
H⁺ and CO₂ (as carbamate at the N-termini of α and β chains) stabilize the
T (tense) quaternary state; 2,3-BPG binds in the central cavity of deoxy-Hb
and likewise stabilizes T. These are allosteric effectors acting on a
tetrameric protein with Hill cooperativity — a worked example of how
quaternary structure, ligand binding, and small-molecule effectors jointly
set a physiological operating point.

### 9.17 Worked example — redox energetics and the proton motive force

NAD⁺/NADH (E°′ ≈ −320 mV) and FAD/FADH₂ in succinate dehydrogenase
(E°′ ≈ 0 mV at the FAD site) sit at different potentials, and electron
transfer free energy is ΔG = −nFΔE. For NADH → O₂ via the respiratory
chain (n = 2 electrons, ΔE ≈ 1.14 V − (−0.32 V) ≈ +1.14 V between NAD⁺/NADH
and O₂/H₂O):

ΔG = −nFΔE = −2 × 96485 × 1.14 ≈ −220 kJ·mol⁻¹

per NADH oxidized to water. Only ~3 ATP (~90–100 kJ at cellular
phosphorylation potential ~ΔG_p ≈ +50 kJ·mol⁻¹ per ATP under cellular
conditions) are captured — the rest is dissipated as heat. This is why
P/O ratios are ~2.5 (NADH) and ~1.5 (succinate/FADH₂) rather than the
integer textbook values of 3 and 2: the H⁺/ATP ratio of ATP synthase is ~4
(3 for the c-ring plus 1 for phosphate/adenine nucleotide transport) and
proton leak across the inner mitochondrial membrane lowers effective P/O
further. The **proton motive force** Δp = Δψ − (2.303RT/F)·ΔpH combines
electrical and chemical gradients (~150–200 mV across the inner membrane);
the electrochemical proton gradient is what ATP synthase uses, and
uncouplers (DNP, FCCP) collapse Δp without stopping electron flow —
directly converting redox energy to heat, which is the mechanistic basis
of both thermogenesis and the toxicity of uncoupling agents.

### 9.18 Worked example — allosteric regulation: MWC concerted model

The Monod–Wyman–Changeux (MWC) model treats an oligomeric enzyme as an
ensemble of T (tense, low-affinity) and R (relaxed, high-affinity)
conformational states in equilibrium, with ligand binding shifting the
equilibrium toward R. For a tetramer with intrinsic T⇌R equilibrium
L = [T₀]/[R₀] (e.g., L ≈ 1000 for many allosteric enzymes, meaning R is
rare without ligand), the fraction of R-state at ligand saturation is
controlled by the allosteric constant c = K_R/K_T (ratio of dissociation
constants; c < 1 means R binds ligand more tightly).

The saturation function for a tetramer is:

θ = [L]·(1+α)³·c-terms / denominator  — the full form:
v/V_max = α(1+α)³ + L·c·α·(1+c·α)³ all over (1+α)⁴ + L·(1+c·α)⁴

with α = [S]/K_R. **Worked example.** Aspartate transcarbamoylase (ATCase,
regulated by CTP inhibition and ATP activation) is the classical MWC
enzyme: c ≈ 0.1–0.2, L ≈ 10²–10³. Without effectors the velocity curve is
sigmoidal with n_Hill ≈ 1.6; adding CTP (the end-product inhibitor)
increases the apparent K₀.₅ ~3-fold and decreases V_max, while ATP
relieves inhibition — a quantitative demonstration that allosteric
effectors act by shifting L rather than by changing catalytic chemistry.
This is the mechanistic distinction between **allostery** (binding at a
site distinct from the active site, altering T⇌R equilibrium) and
**competitive inhibition** (binding at the active site): both can produce
sigmoidal or shifted curves, but only allosteric regulators show
cooperativity and effector-specific saturation effects.

### 9.19 Worked example — coupled-enzyme assay and specific activity

Enzyme activity is most often measured by a **coupled assay** in
which the reaction of interest regenerates NADH (or consumes NAD⁺),
tracked spectrophotometrically at 340 nm (ε_NADH = 6220 M⁻¹cm⁻¹).
For lactate dehydrogenase: lactate + NAD⁺ → pyruvate + NADH + H⁺,
monitored as NADH formation.

**Worked calculation.** In a 1.00 mL cuvette (1 cm path), ΔA₃₄₀ =
0.0622 over 60 s → rate of NADH formation =
ΔA/(ε·l·t·V) = 0.0622/(6220 × 1 × 60 × 0.001) L =
0.0622/0.3732 ≈ 0.167 µmol·s⁻¹·L⁻¹? — more precisely:
concentration rate = 0.0622/(6220×1×60) M/s = 1.667×10⁻⁷ M/s =
0.167 µM/s = 10.0 µM/min. If the assay contains 0.5 µg of enzyme
in 1 mL (0.5 mg/L), specific activity = 10 µmol·min⁻¹·mL⁻¹ /
(0.5 mg·mL⁻¹... careful with units: activity per mg protein =
(10 µmol/min/L) × (1 L/1000 mL... let V = 1 mL) → 0.010
µmol/min per mL assay containing 0.0005 mg enzyme →
0.010/0.0005 = 20 µmol·min⁻¹·mg⁻¹ = **20 U/mg** (1 U = 1 µmol/min).
Purification tables track specific activity rising and total units
determining yield: if starting extract has 10,000 U at 0.05 U/mg
(200 mg protein) and the final prep has 8,000 U at 20 U/mg (0.4 mg),
yield = 80 % with a 400-fold purification — the two numbers every
protein purification reports.

**Coupled-assay caveat:** the coupling enzyme (e.g., pyruvate
kinase/lactate dehydrogenase in PK assays) must be in excess and not
rate-limiting; its own K_M for the intermediate sets the linear range
of the primary assay. This is why commercial kit insert data give
linear ranges — they are set by the coupling system, not the analyte
enzyme.

## 10. Structure–property relationships

- Protein function depends on fold: TIM barrels, Rossmann folds (NAD⁺-binding
  dehydrogenases), immunoglobulin folds, zinc fingers.
- Amino-acid composition determines pI and electrophoretic mobility; charge
  variants (e.g., HbS sickle-cell Glu→Val at β6) demonstrate single-residue
  consequences.
- Membrane protein topology is determined by hydrophobic segments; signal
  peptides direct secretion via the secretory pathway (SRP, ER, Golgi).
- Glycan structures are decoded by lectins; glycosylation affects folding,
  half-life, and immune recognition.
- Nucleic-acid sequence determines RNA secondary structure (Watson–Crick and
  wobble pairs), protein–DNA recognition (helix–turn–helix, zinc-finger,
  leucine-zipper motifs).

## 11. Experimental and analytical methods

- **Protein purification**: ammonium sulfate precipitation, ion exchange,
  size-exclusion, affinity chromatography (His-tag/Ni-NTA, GST, antibodies).
- **Electrophoresis**: SDS-PAGE separates by mass; 2D-PAGE by pI and mass;
  native PAGE preserves activity; capillary electrophoresis.
- **Mass spectrometry**: ESI and MALDI; peptide mass fingerprinting,
  tandem MS/MS sequencing, post-translational modification mapping, intact-
  mass analysis, top-down proteomics.
- **Spectroscopy**: UV-Vis (concentration via Beer–Lambert), fluorescence
  (tryptophan, extrinsic dyes), circular dichroism (secondary structure),
  NMR (structure and dynamics in solution), X-ray crystallography and
  cryo-EM (high-resolution structures).
- **Enzyme assays**: spectrophotometric coupled assays (e.g., lactate
  dehydrogenase coupled to NADH absorbance at 340 nm), radiometric assays,
  fluorometric assays, stopped-flow kinetics.
- **Sequencing**: Sanger sequencing; next-generation sequencing (NGS) for
  genomes, transcriptomes, and proteomes.
- **Chromatography**: HPLC for metabolites and lipids; GC for volatile
  metabolites; ion chromatography for ions.

## 12. Quantitative chemistry applications

- Clinical assays: enzyme activity (CK, ALT, AST), glucose oxidase methods,
  immunoassays (see D035).
- Food analysis: Kjeldahl/total nitrogen for protein content, reducing-sugar
  assays, lipid extraction (Folch/FOSFA).
- Forensics: ABO/Rh typing, DNA fingerprinting (STR analysis), enzyme
  polymorphisms (historical).
- Biotechnology: fermentation monitoring, enzyme production titers,
  downstream processing yields.

## 13. Advanced models and frontier research

- **Metabolomics**: untargeted LC-MS/NMR profiling; flux balance analysis
  (FBA) for genome-scale metabolic networks.
- **Single-cell and spatial omics**: transcriptomics, proteomics, and
  metabolomics at cellular resolution.
- **Cryo-EM revolution**: near-atomic structures of large complexes, membranes,
  and dynamic assemblies; Nobel 2017.
- **AI protein design**: AlphaFold (Nobel 2024, Hassabis/Jumper/Baker) for
  structure prediction; de novo designed enzymes and binders.
- **Ribozymes and RNA therapeutics**: mRNA vaccines, antisense oligonucleotides,
  RNAi, CRISPR–Cas (RNA-guided nucleases).
- **Synthetic biology**: minimal cells, engineered metabolism, noncanonical
  amino acids, xenobiology.

## 14. Applications

- Medicine: diagnostics (enzyme markers, genetic tests), drug targets
  (kinases, proteases, ion channels), enzyme replacement therapy, metabolic
  disease management.
- Industry: enzymes in detergents, food processing, biofuels, pharmaceuticals
  (e.g., semisynthetic penicillin production via acylase).
- Agriculture: nitrogen fixation, herbicide targets (EPSPS), Bt toxins.
- Forensics and archaeology: ancient DNA, isotopic analysis of diet.

## 15. Safety considerations

Biochemistry itself is benign, but key safety points:
- Biological samples are potential biohazards (Biosafety Levels 1–4); handle
  per institutional biosafety manuals.
- Many biochemical reagents are hazardous: acrylamide (neurotoxin), ethidium
  bromide (mutagen), formaldehyde (carcinogen), phenol/chloroform, strong
  acids/bases for sample lysis.
- Protein drugs and enzymes can be immunogenic; enzyme aerosols cause
  occupational allergy.
- No synthesis instructions for toxins/poisons are given here; consult
  authoritative safety references (e.g., Sigma-Aldrich SDS, CDC biosafety
  guidelines).

## 16. Frontier problems

- Protein folding dynamics in vivo: how chaperones, crowding, and co-translational
  folding shape outcomes.
- Intrinsically disordered proteins and phase-separated biomolecular
  condensates.
- Metabolic heterogeneity in tumors and the tumor microenvironment.
- Origin-of-life chemistry: how metabolism could have arisen prebiotically.
- Quantum effects in enzyme catalysis (tunneling in hydrogen transfer).

## 17. Cross-disciplinary connections

Biochemistry connects to organic chemistry (reaction mechanisms), physical
chemistry (thermodynamics, kinetics, spectroscopy), analytical chemistry
(chromatography, mass spectrometry), chemical biology (probe design),
medicinal chemistry (drug targets), and pharmacology (ADME, clinical
chemistry). See D032–D035 for the applied extensions.

## 18. Major equations and formulas

- Michaelis–Menten: v = V_max[S]/(K_m + [S])
- Lineweaver–Burk: 1/v = (K_m/V_max)(1/[S]) + 1/V_max
- Henderson–Hasselbalch: pH = pKa + log([A⁻]/[HA])
- Gibbs free energy: ΔG = ΔH − TΔS; ΔG = ΔG° + RT ln Q
- Nernst equation (redox): E = E° − (RT/nF) ln Q
- Beer–Lambert: A = εbc
- ATP hydrolysis: ATP + H₂O → ADP + Pᵢ + H⁺
- Proton-motive force: Δp = Δψ − (2.303RT/F)ΔpH
- Cheng–Prusoff (competitive): K_i = IC₅₀/(1 + [S]/K_m)
- Isopoint (simple amino acid): pI = (pKa_COOH + pKa_NH₃⁺)/2

## 19. Glossary

- **Apoenzyme / holoenzyme**: protein part / protein + cofactor complex.
- **Allostery**: regulation by effector binding at a site distinct from the
  active site.
- **Anomer**: cyclic sugar stereoisomer differing at the anomeric carbon.
- **Chargaff's rules**: A=T and G=C in double-stranded DNA.
- **Cofactor**: non-protein helper (coenzyme or metal ion) required by an
  enzyme.
- **Denaturation**: loss of native protein structure/function without
  breaking peptide bonds.
- **Isoelectric point (pI)**: pH at which a molecule carries no net charge.
- **Km**: substrate concentration at half V_max; measure of apparent
  affinity under assay conditions.
- **kcat**: turnover number; maximum catalytic events per enzyme per second.
- **Metabolome**: the complete set of small-molecule metabolites in a system.
- **Post-translational modification (PTM)**: covalent change to a protein
  after translation.
- **Proteome / transcriptome / genome**: full protein / RNA / DNA content.
- **Ribosome**: ribonucleoprotein machine of translation.
- **Zwitterion**: molecule with both positive and negative charges.

## 20. Bibliography and authoritative sources

- Berg, Tymoczko, Gatto, Stryer, *Biochemistry*, 9th ed., W.H. Freeman (2021).
- Voet & Voet, *Biochemistry*, 4th ed., Wiley (2011).
- Nelson & Cox, *Lehninger Principles of Biochemistry*, 8th ed., Macmillan
  (2021).
- Fersht, *Enzyme Structure and Mechanism*, 2nd ed., W.H. Freeman (1999).
- Mathews, van Holde, Ahern, *Biochemistry*, 4th ed., Pearson (2013).
- Lodish et al., *Molecular Cell Biology*, 8th ed., W.H. Freeman (2016).
- Watson et al., *Molecular Biology of the Gene*, 7th ed., Pearson (2014).
- IUPAC Gold Book, enzyme kinetics and biochemical thermodynamics entries.
- BRENDA enzyme database; UniProt; PDB; KEGG; Reactome.
