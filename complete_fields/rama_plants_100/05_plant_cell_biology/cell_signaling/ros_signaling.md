---
title: ROS Signaling in Plants
corpus_id: plants
domain: 05_plant_cell_biology
subdomain: cell_signaling
topic: ros_signaling
document_type: mechanism
biological_scale: cellular
geographic_scope: global — all land plants
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/05_plant_cell_biology/cell_signaling/ros_signaling.md
---

**Reactive oxygen species (ROS)** — including superoxide (O₂⁻), hydrogen peroxide (H₂O₂), hydroxyl radical (•OH), and singlet oxygen (¹O₂) — are produced as byproducts of aerobic metabolism but also function as deliberate signaling molecules in plants. ROS signaling is a major component of plant responses to light, pathogen attack, wounding, drought, and other stresses, coordinating both defense and acclimation responses. Unlike animal cells, plant cells use ROS both as damaging agents (under stress) and as specific signals (under controlled conditions).

## Sources of ROS

### Photosynthetic ROS

- **Photosystem II** — produces singlet oxygen (¹O₂) and superoxide when excited chlorophyll transfers energy to O₂.
- **Photosystem I** — produces superoxide via electron transfer to O₂ (Mehler reaction).
- **Photorespiration** — produces H₂O₂ in peroxisomes.

### Respiratory ROS

- **Mitochondrial electron transport chain** — produces superoxide at complexes I and III.
- **Peroxisomal metabolism** — produces H₂O₂ during β-oxidation and photorespiration.

### Plasma membrane ROS production

- **Respiratory burst oxidases (RBOHs)** — NADPH oxidases that produce superoxide at the plasma membrane; the primary source of defense-related ROS.
- **Cell wall peroxidases** — generate H₂O₂ and other ROS during wall strengthening.

## ROS scavenging systems

Plants maintain ROS homeostasis through antioxidant systems:

- **Superoxide dismutase (SOD)** — converts O₂⁻ to H₂O₂.
- **Ascorbate peroxidase (APX)** — converts H₂O₂ to water using ascorbate.
- **Catalase** — converts H₂O₂ to water and oxygen.
- **Glutathione peroxidase** — uses glutathione to reduce H₂O₂.
- **Ascorbate-glutathione cycle** — regenerates antioxidants.

When ROS production exceeds scavenging capacity, oxidative stress occurs — damaging proteins, lipids, and DNA. When ROS levels are controlled, they function as signals.

## ROS signaling mechanisms

### ROS as signaling molecules

ROS act as signaling molecules through several mechanisms:

- **Direct oxidation** — ROS oxidize cysteine residues in proteins, altering their activity; e.g., oxidation of transcription factors and kinases.
- **Redox signaling** — ROS alter the cellular redox state, activating redox-sensitive proteins.
- **Second messengers** — ROS activate Ca²⁺ channels and other signaling components; see `cell_signaling/calcium_signaling.md`.
- **Kinase activation** — ROS activate MAP kinases (MPK3, MPK6) that phosphorylate transcription factors.

### ROS signatures

Like Ca²⁺ signals, ROS signals have spatiotemporal patterns:

- **ROS bursts** — rapid, localized ROS production at stimulus sites.
- **ROS waves** — propagating ROS waves that spread through tissues.
- **Systemic ROS** — long-distance ROS signals that coordinate whole-plant responses.

## ROS in plant defense

### Oxidative burst

Pathogen attack triggers an **oxidative burst** — rapid ROS production by RBOHs at the plasma membrane:

1. **PAMP recognition** — pattern recognition receptors (PRRs) detect pathogen-associated molecular patterns (PAMPs).
2. **RBOH activation** — PRRs activate RBOHs via calcium and phosphorylation.
3. **ROS production** — RBOHs produce superoxide, which is converted to H₂O₂ by SOD.
4. **ROS signaling** — ROS activate MAP kinases, Ca²⁺ channels, and defense genes.
5. **ROS toxicity** — high ROS levels directly damage pathogens.

### Hypersensitive response

The **hypersensitive response (HR)** is a localized programmed cell death triggered by pathogen recognition — infected cells die to wall off the pathogen. ROS are central to HR execution: ROS damage the infected cells and activate PCD pathways; see `cell_types/programmed_cell_death_in_plants.md`.

### Systemic acquired resistance

ROS signals contribute to **systemic acquired resistance (SAR)** — a long-distance defense response that primes distant tissues for pathogen attack. ROS waves propagate through the plant, activating defense genes in uninfected tissues.

## ROS in abiotic stress

ROS signaling is also important in responses to abiotic stress:

- **Drought** — drought induces ROS production that activates stress response genes.
- **Salinity** — salt stress generates ROS that trigger ion transport and osmotic adjustment.
- **Temperature** — heat and cold stress produce ROS that activate heat shock proteins and cold acclimation genes.
- **Light stress** — high light produces ROS that trigger photoprotection and photorespiration.

## ROS and development

ROS are also involved in normal development:

- **Cell wall loosening** — ROS (particularly hydroxyl radicals) can cleave wall polysaccharides, contributing to cell expansion; see `cell_walls/cell_wall_remodeling_and_expansion.md`.
- **Root hair development** — ROS regulate root hair initiation and elongation.
- **Seed germination** — ROS are required for breaking seed dormancy in some species.
- **Senescence** — ROS accumulation contributes to leaf senescence.

## ROS–Ca²⁺ crosstalk

ROS and Ca²⁺ signaling are tightly coupled:

- ROS activate Ca²⁺ channels → Ca²⁺ signals.
- Ca²⁺ signals activate RBOHs → ROS production.
- This positive feedback amplifies signals and creates propagating waves.

## References

- Buchanan, B. B., Gruissem, W., & Jones, R. L. (Eds.). (2015). *Biochemistry and Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Mittler, R., & Blumwald, E. (2015). Reactive oxygen species: The functional implications of reactive oxygen species in plant physiology and biochemistry. *Plant Physiology*, 168(2), 525–526.
- Waszczak, C., et al. (2018). Reactive oxygen species in plant biology. *Journal of Experimental Botany*, 69(13), 2997–3002.
- Baxter, A., et al. (2014). ROS signaling in plants: The good, the bad and the unknown. *Plant Physiology*, 164(2), 636–646.
- Wojtczak, R., et al. (2015). Reactive oxygen species in plant-pathogen interactions. *Phytochemistry*, 112, 68–78.
