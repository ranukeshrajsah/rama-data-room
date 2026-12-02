---
title: Genome Architecture — Chromatin Domains, TADs, and Nuclear Organization
corpus_id: animals
domain: 08_animal_genetics_and_genomics
subdomain: genome_structure
topic: genome-architecture-tads-nuclear-organization
accepted_names: Metazoa
taxonomic_rank: clade
anatomical_system: genome; nucleus
document_type: mechanism
biological_scale: molecular
geographic_scope: global — eukaryotic animal genomes
confidence: high
evidence_type: review
last_reviewed: 2026-11-30
taxon_ids: NCBI
sources: see References section
corpus_path: complete_fields/rama_animals_100/08_animal_genetics_and_genomics/genome_structure/genome_architecture_tads_nuclear_organization.md
---

# Genome Architecture — Chromatin Domains, TADs, and Nuclear Organization

The genome is not a linear string of genes floating in the nucleus; it is organized into a three-dimensional architecture of chromatin domains, loops, and compartments that profoundly influence gene regulation, DNA replication, and genome evolution. Understanding genome architecture is essential for interpreting how genomes function beyond the level of individual genes.

## From linear sequence to 3D structure

The linear sequence of nucleotides is only one level of genomic information. The same sequence can produce different phenotypes depending on how it is folded in three-dimensional space. Genome architecture encompasses:

- **Nucleosomes**: The basic unit of chromatin packaging (~147 bp around histone octamers).
- **Chromatin fibers**: Nucleosomes coiled into 30-nm fibers and higher-order structures.
- **Topologically associating domains (TADs)**: Regions of the genome where sequences interact more frequently with each other than with sequences outside the domain.
- **Chromatin compartments**: Large-scale A (active) and B (inactive) compartments organizing the genome into functional territories.
- **Loop extrusion**: The process by which loop extrusion factors (e.g., cohesin) pull DNA through a ring to form loops.

## Topologically associating domains (TADs)

TADs are self-interacting chromatin regions bounded by boundary elements — often CTCF (CCCTC-binding factor) binding sites oriented in convergent pairs. TADs constrain enhancer–promoter interactions: enhancers typically act within their own TAD and rarely across TAD boundaries. Disruption of TAD boundaries can cause ectopic enhancer–promoter contacts and disease.

TADs are largely conserved across species and cell types, suggesting they are fundamental units of genome organization. However, TADs can change during development and differentiation, allowing different genes to be expressed in different cell types.

## Chromatin compartments

At a larger scale, the genome is partitioned into A (active) and B (inactive) compartments. A compartments contain actively transcribed genes and open chromatin; B compartments contain silent genes and heterochromatin. Compartments can switch during differentiation — genes moving from B to A compartments become activated.

## Loop extrusion and cohesin

The loop extrusion model proposes that cohesin complexes extrude DNA loops until they encounter boundary elements (CTCF sites) or other obstacles. Loop extrusion brings enhancers and promoters into proximity, facilitating transcription. Mutations in cohesin subunits or CTCF cause developmental disorders (e.g., Cornelia de Lange syndrome).

## Nuclear organization and lamina

The nuclear lamina — a meshwork of lamin proteins lining the inner nuclear membrane — anchors heterochromatin at the nuclear periphery. Lamina-associated domains (LADs) are typically transcriptionally silent. Nuclear position can influence gene expression — genes near the nuclear periphery are often silenced; genes near the center are often active.

## Genome architecture and evolution

Genome architecture evolves over time: TAD boundaries can be gained, lost, or repositioned; compartment organization can change; chromosome rearrangements can alter 3D structure. Genome architecture may constrain or facilitate evolution — rearrangements that disrupt TADs may be deleterious; those that create new regulatory interactions may be adaptive.

Comparative genomics studies show that genome architecture is conserved across many species but diverges over evolutionary time. The 3D organization of the genome is increasingly recognized as a key layer of genomic information beyond sequence.

## Methods for studying genome architecture

- **Hi-C**: A technique that maps genome-wide chromatin interactions by cross-linking, digesting, ligating, and sequencing DNA fragments.
- **Micro-C**: Higher-resolution version of Hi-C using micrococcal nuclease.
- **ChIA-PET**: Maps specific protein-mediated chromatin interactions.
- **FISH**: Fluorescence in situ hybridization to visualize specific loci in the nucleus.

## Evidence and uncertainty

Genome architecture is well characterised in model organisms but less so in non-model animals. The causal relationship between 3D structure and gene expression is complex — does structure cause expression, or does expression cause structure? The mechanisms of loop extrusion and boundary formation are being actively investigated. Claims about specific architectural features should be tied to the species and methods used.

## Related documents

- `chromatin_nucleosome_dynamics.md`
- `chromosome_structure_and_karyotypes.md`
- `gene_expression_and_transcriptional_regulation.md`
- `epigenetics_and_environmental_responses.md`
- `genome_assembly_annotation_and_quality.md`
- `single_cell_genomics.md`

## References

- Lieberman-Aiden, E., van Berkum, N. L., Williams, L., et al. (2009). Comprehensive mapping of long-range interactions reveals folding principles of the human genome. *Science*, 326, 289–293.
- Rao, S. S. P., Huntley, M. H., Durand, N. C., et al. (2014). A 3D map of the human genome at kilobase resolution reveals principles of chromatin looping. *Cell*, 159, 1665–1680.
- Nora, E. P., Lajoie, B. R., Schulz, E. G., et al. (2012). Spatial partitioning of the regulatory landscape of the X-inactivation centre. *Nature*, 485, 381–385.
- Fudenberg, G., Abdennur, N., Imakaev, M., et al. (2016). Formation of chromosomal domains by loop extrusion. *Cell Reports*, 15, 2038–2049.
- Dekker, J., & Mirny, L. A. (2016). The 3D genome as moderator of chromosomal communications. *Cell*, 164, 1110–1121.
- Bonev, B., & Cavalli, G. (2016). Organization and function of the 3D genome. *Cell*, 166, 1292–1308.
- Dixon, J. R., Selvaraj, S., Yue, F., et al. (2012). Topological domains in mammalian genomes identified by analysis of chromatin interactions. *Nature*, 485, 376–380.
- Chen, X., & Zhang, Y. (2019). The three-dimensional genome: from structure to function. *Annual Review of Genetics*, 53, 125–151.
