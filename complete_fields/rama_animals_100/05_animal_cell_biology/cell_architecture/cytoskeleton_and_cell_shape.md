---
title: The Cytoskeleton and Cell Shape in Animals
corpus_id: animals
domain: 05_animal_cell_biology
subdomain: cell_architecture
topic: cytoskeleton_and_cell_shape
anatomical_system: cellular
document_type: foundations
biological_scale: cellular
geographic_scope: global — conserved cytoskeletal systems across animals
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/05_animal_cell_biology/cell_architecture/cytoskeleton_and_cell_shape.md
---

The **cytoskeleton** is the cell's internal scaffold: a dynamic network of protein filaments and associated motors that gives animal cells their shape, enables movement, organizes organelles, and transmits mechanical force. Because animal cells lack a rigid cell wall, the cytoskeleton bears most of the responsibility for mechanical integrity — it is the reason a cell can be a flattened epithelial sheet, a crawling fibroblast, a contractile muscle fiber, or a neuron with an axon a meter long. This document covers the three filament systems, their associated proteins, and how they integrate into whole-cell mechanics.

## The three filament systems

### Microtubules

Microtubules are hollow tubes ~25 nm in diameter built from α- and β-tubulin heterodimers, typically 13 protofilaments arranged in a cylindrical lattice. They are polar: assembly occurs preferentially at the **plus end**, which in most cells radiates from a **microtubule-organizing center (MTOC)** — usually the centrosome in animal cells — while minus ends are anchored or capped. Tubulin polymerization requires GTP; the GTP cap at the growing end stabilizes the filament, and its loss triggers rapid depolymerization (**dynamic instability**), a property that allows microtubules to rapidly reorganize during mitosis and cell migration.

Microtubules serve as tracks for **kinesin** and **dynein** motor proteins that move cargo — vesicles, organelles, mRNA, proteins — toward plus or minus ends respectively. This bidirectional transport is essential: in neurons, fast axonal transport moves material at ~1–5 μm/s over enormous distances, with defects causing neurodegenerative disease. Microtubules also form the mitotic spindle that segregates chromosomes (see `mitosis_and_cell_cycle` coverage in related domains), position the nucleus and organelles, and template cilia and flagella.

A specialized subset — the **axoneme** of cilia and flagella — has a characteristic 9+2 arrangement of microtubule doublets with dynein arms producing sliding that bends the appendage. Cilia are ubiquitous in animals: motile cilia drive fluid flow in epithelia (e.g., trachea, fallopian tubes, mollusk gills), while primary (non-motile) cilia function as sensory antennae, transducing mechanical, chemical, and developmental signals. Defects in ciliary genes cause **ciliopathies**, a clinically important disease class.

### Actin filaments (microfilaments)

Actin filaments are ~7 nm double-helical polymers of globular actin (G-actin) monomers, nucleated and organized by the **Arp2/3 complex**, formins, and other nucleators. They are polar (barbed/plus end and pointed/minus end) and treadmill dynamically, with ATP hydrolysis controlling assembly and disassembly at ends.

Actin underlies the **cortex** — a submembranous network 100–300 nm thick that determines cell surface mechanics. The cortex is cross-linked by proteins like filamin and α-actinin and contracted by **myosin II** motors, generating cortical tension that maintains cell shape and drives cytokinesis. Actin also forms:

- **Lamellipodia and filopodia** — protrusions at the leading edge of migrating cells, driven by Arp2/3-mediated branching and formin-mediated bundling respectively.
- **Stress fibers** — contractile bundles linking focal adhesions to the nucleus, transmitting tension from the extracellular matrix into the cell.
- **Microvilli** — parallel actin bundles supporting absorptive surfaces (intestinal brush border, sensory hair cells' stereocilia are actin-based).
- **Muscle sarcomeres** — the highly ordered actin–myosin arrays of striated muscle (see `muscle_types_and_musculoskeletal_architecture.md`).

Actin dynamics are regulated by a vast toolkit: profilin, thymosin, gelsolin, cofilin, capping proteins, and dozens of actin-binding proteins — one of the largest protein families in the cell. Rho-family GTPases (Rho, Rac, Cdc42) act as master switches integrating signals to remodel actin.

### Intermediate filaments

Intermediate filaments are ~10 nm rope-like polymers of fibrous proteins — in animals, chiefly **keratins** (epithelial cells), **vimentin** (mesenchymal cells), **desmin** (muscle), **neurofilaments** (neurons), and **lamins** (nuclear lamina). They lack polarity and do not use motor proteins; instead they form tensile networks that resist mechanical stress. Intermediate filaments are the least dynamic system but provide crucial mechanical resilience: keratin networks protect epithelia from shear, neurofilaments set axon caliber and conduction velocity, and the nuclear lamina maintains nuclear shape and organizes chromatin.

Mutations in intermediate filament genes cause mechanical fragility diseases (epidermolysis bullosa from keratin defects, cardiomyopathies from desmin defects, laminopathies from lamin defects) — direct evidence that these filaments are load-bearing.

## Cytoskeletal cross-talk and integration

The three systems are not independent. Microtubules organize the positions of actin nucleators; actin filaments anchor and transport microtubule-organizing centers; intermediate filaments link to both actin and microtubules through cross-linkers (e.g., plectin, MACF1). Motor proteins (myosin on actin, kinesin/dynein on microtubules) convert chemical energy (ATP or GTP hydrolysis) into directed movement and force.

This integration produces **whole-cell mechanics**: cells can crawl (actin-driven protrusion, myosin-driven retraction), divide (spindle forces plus contractile ring), change shape in response to signals, and resist deformation. The cytoskeleton also organizes membrane domains — it tethers signaling proteins, positions receptors, and creates diffusion barriers (e.g., the axon initial segment's diffusion barrier that maintains neuronal polarity).

## Mechanics at the cellular level

Cell mechanics is a quantitative field. Key parameters:

- **Cortical tension** — generated by myosin II activity in the actin cortex; determines rounding of suspended cells, resistance to micropipette aspiration, and division furrow ingression.
- **Cell stiffness/elasticity** — measured by atomic force microscopy, traction force microscopy, or optical tweezers; varies by orders of magnitude between cell types (e.g., neurons are soft, osteoblasts are stiff).
- **Traction forces** — cells exert forces on their substrate through focal adhesions (integrin-mediated attachments to extracellular matrix); these forces are measurable and essential for migration and mechanotransduction.
- **Membrane–cytoskeleton coupling** — membrane tension and cortical tension are coupled; disrupting either affects the other.

Mechanotransduction — the conversion of mechanical forces into biochemical signals — runs through focal adhesions (integrins → FAK/Src → downstream pathways), stretch-activated channels (Piezo), and cytoskeletal-linked transcription factors (YAP/TAZ, MRTF-A). This is how cells sense their physical environment — stiffness, confinement, shear — and adjust fate decisions, proliferation, and differentiation (see `biomechanics_of_movement.md` and `cell_signaling_and_second_messengers.md`).

## Developmental and physiological roles

During development, the cytoskeleton executes morphogenetic movements: gastrulation (cell ingression, convergent extension driven by planar cell polarity and actomyosin), neurulation (neural tube closure requires actin-mediated apical constriction), and organogenesis. In mature animals, the cytoskeleton underlies muscle contraction (sarcomeric actin/myosin), cell division, immune cell migration, wound healing, and intracellular transport. Its failure produces disease at every level — from mitotic errors in cancer to muscular dystrophies to neurodevelopmental disorders.

## Evolutionary notes

Actin and tubulin are among the most ancient and conserved proteins, present in essentially all eukaryotes. Intermediate filaments diversified more recently. The cytoskeleton's core components predate animals, but animals have elaborated it enormously — particularly actin-based structures for migration, muscle contraction, and epithelial organization — reflecting the demands of multicellular motility and mechanical integration.

## Uncertainties and active research

- How cells integrate mechanical signals from multiple sources (substrate stiffness, confinement, fluid shear, cell–cell adhesion) into coherent responses is incompletely understood.
- The in vivo organization and dynamics of actin and microtubule networks remain hard to image at physiological conditions; much is inferred from cultured cells.
- The role of intermediate filaments in signaling (beyond mechanics) is an emerging area.
- How cytoskeletal defects contribute to specific diseases is an active clinical research area.
- The quantitative relationship between molecular-scale motor activity and whole-cell mechanics is still being modeled.

## References

- Alberts, B. et al. (2022). *Molecular Biology of the Cell*, 7th ed. W. W. Norton.
- Dogterom, M. & Yurke, B. (1997). Measurement of the force-velocity relation for growing microtubules. *Science* 278: 856–860.
- Fletcher, D. A. & Mullins, R. D. (2010). Cell mechanics and the cytoskeleton. *Nature* 463: 485–492.
- Pollard, T. D. (2017). Actin and actin-binding proteins. In *Molecular Biology of the Cell* (Alberts et al., eds.).
- Ermentrout, G. B. & Hartline, D. K. (2010). *Neural Methods: Computation and Neurophysiology*. CRC Press. (Context for neuronal cytoskeletal roles.)
