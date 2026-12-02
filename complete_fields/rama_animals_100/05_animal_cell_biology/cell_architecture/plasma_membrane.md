---
title: The Plasma Membrane of Animal Cells
corpus_id: animals
domain: 05_animal_cell_biology
subdomain: cell_architecture
topic: plasma_membrane_structure_and_function
anatomical_system: cellular
document_type: foundations
biological_scale: cellular
geographic_scope: global — conserved membrane architecture across Animalia
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/05_animal_cell_biology/cell_architecture/plasma_membrane.md
---

The **plasma membrane** is the cell's outer boundary: a lipid bilayer studded with proteins that separates intracellular chemistry from the extracellular environment while mediating virtually every exchange between them. In animal cells — which lack a cell wall — the plasma membrane is also the principal load-bearing surface: it resists osmotic stress, anchors the cytoskeleton, forms the apical surface of epithelia, and builds the excitable surfaces of neurons and muscle. This document covers its molecular architecture and the functions that follow from it.

## Molecular architecture

### The lipid bilayer

The bilayer is built from **phospholipids**, molecules with hydrophilic heads and two hydrophobic fatty-acid tails, plus **cholesterol** and, in animal cells, small amounts of glycolipids (e.g., gangliosides) and sphingolipids. In aqueous solution these molecules self-assemble into a bilayer with heads facing water and tails facing each other — a spontaneous arrangement driven by the hydrophobic effect. Membrane thickness is typically 4–5 nanometres, and the bilayer is asymmetric: the cytosolic leaflet is enriched in phosphatidylethanolamine, phosphatidylserine, and phosphatidylinositols, while the exoplasmic leaflet carries phosphatidylcholine and sphingomyelin, and glycolipids are almost exclusively external. This asymmetry is maintained by flippases and floppases (ATP-dependent lipid translocases) and is functionally important: phosphatidylserine exposure on the outer leaflet is a universal "eat-me" signal for apoptosis.

Fatty-acid composition is not fixed. Animals remodel membrane lipids in response to temperature, diet, and developmental state — a process loosely called **homeoviscous adaptation**. Cold-adapted or hibernating animals often increase unsaturated fatty acids to keep membranes fluid; this is a genuine, experimentally supported phenomenon, though its quantitative contribution to thermal tolerance is debated (see `thermoregulation_and_energy_budget.md` in `07_animal_physiology`).

Cholesterol is abundant in animal plasma membranes (up to ~30–50 mol% of lipids in some cells) and serves several roles: it buffers membrane fluidity across temperatures, organizes microdomains, and is the precursor for steroid hormones and bile acids — linking membrane composition directly to whole-animal endocrinology.

### Membrane proteins

Roughly half the membrane's mass is protein. Proteins fall into several classes:

- **Integral (transmembrane) proteins** span the bilayer, often as α-helices of 20+ hydrophobic residues, and carry out transport, signaling, and adhesion. Some form β-barrel pores (more typical of mitochondria and bacteria; rare but present in animal cell outer membranes of some organelles).
- **Lipid-anchored proteins** attach via a glycosylphosphatidylinositol (GPI) anchor or a prenyl/fatty-acid modification; GPI-anchored proteins can be released by phospholipases to generate soluble signaling molecules.
- **Peripheral proteins** associate with the membrane surface via electrostatic or specific binding (e.g., the cytoskeletal linker ezrin/radixin/moesin family, or signaling proteins recruited to phosphoinositides).

Protein mobility is not uniform. The classic **fluid mosaic model** (Singer & Nicolson, 1972) proposed a two-dimensional lipid fluid in which proteins diffuse laterally — and this remains the baseline model — but it is now clear that membranes are compartmentalized into transient nanodomains (often loosely called "lipid rafts" or membrane microdomains) enriched in cholesterol, sphingolipids, and specific proteins. The existence, size, lifetime, and function of these rafts is genuinely contested: they are hard to image directly, and much early "raft" biochemistry may reflect detergent artifacts. The field has moved toward more precise language (e.g., "liquid-ordered domains", "tethered membrane assemblies") and current evidence supports heterogeneous, dynamic organization rather than stable rafts.

### The glycocalyx

The exoplasmic leaflet carries a dense carbohydrate coat — the **glycocalyx** — formed by N- and O-linked glycans on glycoproteins and glycolipids. The glycocalyx mediates cell–cell recognition, shields the membrane from mechanical and enzymatic damage, participates in immune recognition, and in epithelia contributes to the selective permeability of boundary layers (e.g., the intestinal brush border, the blood–brain barrier). Its thickness varies from tens of nanometres to well over 100 nm in cells with heavy glycosylation.

## Core functions

### Selective permeability and transport

The bilayer itself is nearly impermeable to ions and most polar molecules, which is precisely the point: gradients can be maintained. But cells must move water, ions, nutrients, and waste. Animal cells use three strategies:

1. **Passive diffusion** through the bilayer (small hydrophobic molecules, oxygen, carbon dioxide) and through **aquaporins** for water.
2. **Facilitated diffusion** through channels and transporters down electrochemical gradients — e.g., GLUT transporters for glucose, ion channels for K⁺, Na⁺, Ca²⁺.
3. **Active transport** against gradients, powered mainly by the Na⁺/K⁺-ATPase, which maintains the Na⁺ and K⁺ gradients that in turn drive secondary active transport (e.g., SGLT sodium–glucose cotransport in intestine and kidney) and, in excitable cells, the Na⁺/Ca²⁺ exchanger. The Na⁺/K⁺ pump consumes a large fraction of resting ATP in many tissues and is a primary target of the neurotoxin ouabain — a classic experimental tool that established its role.

The plasma membrane's transport proteins are among the best-characterized protein families in biology (the solute-carrier superfamily, the ATPase superfamily, and numerous channel families). Their distribution differs strikingly across epithelia, generating the directional transport that underlies kidney function, intestinal absorption, and gill ionoregulation (see `excretion_and_osmoregulation.md` and `comparative_digestion_and_nutrition.md`).

### Signal reception and transduction

The plasma membrane is the interface between a cell and its environment — hormones, growth factors, neurotransmitters, extracellular matrix, pathogens — and its proteins convert these inputs into intracellular signals. Receptor classes include:

- **G-protein-coupled receptors (GPCRs)**, the largest receptor family; they activate heterotrimeric G proteins that modulate adenylyl cyclase, phospholipase C, or ion channels.
- **Receptor tyrosine kinases (RTKs)**, which autophosphorylate and recruit signaling adaptors.
- **Ligand-gated ion channels**, which produce fast electrical responses (see `nervous_system_organization.md`).
- **Integrins and cell-adhesion receptors**, which transduce mechanical and chemical cues from the extracellular matrix (see `extracellular_matrix_and_cell_adhesion.md`).
- **Cytokine receptors and immune receptors** (Toll-like receptors, antigen receptors) that link the membrane to innate and adaptive immunity.

A key architectural point: signaling is not diffuse. Receptors are often clustered in membrane microdomains, held in place by the cytoskeleton and scaffolds, and their outputs (e.g., phosphatidylinositol-4,5-bisphosphate hydrolysis by PLC, or PIP₃ generation by PI3-kinase) create local gradients that recruit effectors to specific membrane patches. The membrane is therefore a **computational surface**, not just a barrier (see `cell_signaling_and_second_messengers.md`).

### Mechanical functions

Without a cell wall, animal cells depend on the plasma membrane for mechanical integrity. The membrane resists tension through **membrane–cytoskeleton linkages**: ezrin/radixin/moesin proteins, annexins, and spectrin-based networks (e.g., the erythrocyte spectrin–actin skeleton) convert membrane stress into cytoskeletal responses. Cells can actively change shape by remodeling the cortex — the submembranous actin–myosin network — which drives migration, cytokinesis, and epithelial remodeling. Membrane tension itself is now recognized as a signal: stretch-activated channels (e.g., Piezo channels) transduce mechanical forces into calcium influx, linking physical forces to cell physiology (see `biomechanics_of_movement.md`).

### Endocytosis and exocytosis

The plasma membrane is in constant flux. **Endocytosis** brings extracellular material in — via clathrin-mediated vesicles, caveolae, macropinosomes, or phagocytosis — while **exocytosis** releases secreted products and membrane components. Constitutive secretion (e.g., mucin release by goblet cells) differs from regulated secretion (e.g., neurotransmitter release at synapses, insulin release from pancreatic β-cells), which requires Ca²⁺-triggered vesicle fusion. Membrane trafficking maintains surface area and composition despite this flux, and defects in trafficking underlie many diseases and developmental disorders.

## Evolutionary and comparative notes

All cells have membranes, but animal plasma membranes show distinctive features: a high cholesterol content, abundant glycosylation, and a dense protein complement adapted to multicellularity — adhesion molecules, receptors for extracellular signals, and transporters tuned to an extracellular milieu controlled by the animal's physiology. The membrane is also the site of **host–pathogen interaction**: viral entry, bacterial toxins (e.g., diphtheria toxin exploiting receptor-mediated endocytosis), and immune recognition all begin at this surface.

Comparative studies show quantitative variation: membrane lipid composition differs between tissues, species, and environments; some marine invertebrates have unusual phospholipid headgroups; and the density of membrane proteins varies by orders of magnitude between cell types. These differences are functionally meaningful but are less studied than the conserved core architecture.

## Uncertainties and active research

- The physical reality and functional importance of nanoscale membrane domains remain debated; many proposed "raft" functions are still not established in vivo.
- How cells sense and respond to membrane tension, curvature, and lipid composition is an active field (membrane mechanobiology).
- The full catalog of membrane protein functions, especially for the thousands of poorly characterized transmembrane proteins, is incomplete.
- The evolutionary origin of specific lipid species and their functions across animal lineages is incompletely resolved.

## References

- Singer, S. J. & Nicolson, G. L. (1972). The fluid mosaic model of the structure of cell membranes. *Science* 175: 720–731.
- Alberts, B. et al. (2022). *Molecular Biology of the Cell*, 7th ed. W. W. Norton.
- van Meer, G., Voelker, D. R. & Feigenson, G. W. (2008). Membrane lipids: where they are and how they behave. *Nature Reviews Molecular Cell Biology* 9: 112–124.
- Ingólfsson, H. I. et al. (2014). Lipids in the Biology of Excitable Membranes. *Cold Spring Harbor Perspectives in Biology* 6: a027607.
- Lombard, J., Pathak, N. & Lowe, M. (2022). Hydrogen peroxide stress in bacteria and antioxidant responses. *Nature Reviews Microbiology* 20: 499–512. (Context for oxidative membrane damage.)
