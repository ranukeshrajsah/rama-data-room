---
title: "Molecular Systematics and Phylogenomics: Inferring Relationships from DNA"
corpus_id: animals
domain: 02_taxonomy_and_systematics
subdomain: phylogenetics_and_cladistics
topic: molecular-systematics
biological_scale: molecular
evidence_type: review
document_type: methodology
geographic_scope: global
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/02_taxonomy_and_systematics/phylogenetics_and_cladistics/molecular_systematics.md
---

Molecular systematics uses DNA, RNA, and protein sequences to infer evolutionary relationships. It has transformed animal taxonomy over the past four decades, resolving relationships that morphology alone could not, and revealing cryptic diversity invisible to traditional methods. Phylogenomics — the use of genome-scale data — has pushed this further, enabling the resolution of deep divergences and the reconstruction of the animal tree of life with unprecedented detail. This document explains how molecular data are used in systematics, what it has revealed about animal relationships, and the challenges it faces.

## The molecular revolution in systematics

Before the 1960s, systematics relied almost entirely on morphology — the shapes, structures, and behaviors of organisms. Molecular data changed this fundamentally:

- **Allozymes (1960s–1970s):** protein variants detected by electrophoresis provided the first molecular data for systematic studies.
- **DNA sequencing (1970s–present):** direct comparison of nucleotide sequences provided objective, quantitative characters.
- **PCR (1980s):** the polymerase chain reaction enabled amplification of specific DNA regions from small samples, including museum specimens and fossils.
- **Next-generation sequencing (2000s–present):** high-throughput sequencing made genome-scale data affordable and accessible.
- **Phylogenomics (2010s–present):** the analysis of thousands of genes simultaneously has resolved relationships that were previously uncertain.

## Types of molecular data

### Mitochondrial DNA (mtDNA)

Mitochondrial DNA is maternally inherited (in most animals), evolves rapidly, and is present in high copy number — making it easy to amplify from small or degraded samples. It is widely used for:

- **Species identification and DNA barcoding:** the mitochondrial COI gene is the standard barcode for animals.
- **Population genetics:** studying gene flow, demographic history, and population structure.
- **Recent divergences:** resolving relationships among closely related species.
- **Ancient DNA:** recovering DNA from fossils and museum specimens.

Limitations: mtDNA is a single locus, can be subject to introgression (gene flow between species), and may not reflect the species tree if there is incomplete lineage sorting.

### Nuclear genes

Nuclear genes — protein-coding and non-coding — provide a broader sample of the genome. They evolve more slowly than mtDNA and are less prone to introgression, making them better for deep phylogenetic relationships. Commonly used nuclear markers include:

- **Ribosomal RNA genes (18S, 28S):** highly conserved, useful for deep divergences.
- **Protein-coding genes:** evolve at intermediate rates, useful for a wide range of divergences.
- **Ultraconserved elements (UCEs):** highly conserved genomic regions flanked by variable regions, useful for phylogenomics.
- **Anchored hybrid enrichment (AHE) markers:** targeted genomic regions used for phylogenomics.

### Whole genomes and transcriptomes

Whole-genome sequencing provides the most comprehensive data but is expensive and computationally intensive. Transcriptomes — the set of all RNA transcripts — provide a cheaper alternative by sequencing expressed genes. Both are used in phylogenomics to resolve deep relationships and study gene evolution.

## Methods of molecular phylogenetic inference

The same methods used for morphological data — parsimony, distance methods, maximum likelihood, and Bayesian inference — are used for molecular data, but with models that account for the specific properties of sequence data:

- **Nucleotide substitution models:** models of how DNA sequences evolve over time (e.g., Jukes-Cantor, Kimura 2-parameter, GTR+Γ+I).
- **Amino acid substitution models:** models of protein evolution (e.g., WAG, LG, JTT).
- **Partitioning:** allowing different parts of the data (genes, codon positions) to evolve under different models.
- **Concatenation vs coalescent methods:** concatenation combines all genes into a single dataset; coalescent methods analyze each gene separately and combine the results, accounting for incomplete lineage sorting.

## What molecular data have revealed

### The animal tree of life

Molecular phylogenetics has resolved many relationships that were previously uncertain:

- **Animals are monophyletic** within Opisthokonta, with fungi and choanoflagellates as relatives.
- **The position of ctenophores** — whether they are the sister group to all other animals or nested within cnidarians — remains debated.
- **Protostomes and deuterostomes** are monophyletic clades.
- **Within protostomes:** Ecdysozoa (animals that molt) and Lophotrochozoa (animals with lophophores or troches) are major clades.
- **Within deuterostomes:** echinoderms and hemichordates are closely related; chordates are a subclade.
- **Vertebrates** are a subclade of chordates, which are a subclade of deuterostomes.

### Cryptic diversity

Molecular data have revealed enormous cryptic diversity — species that are morphologically similar but genetically distinct. This is especially common in:

- **Microorganisms and meiofauna:** nematodes, rotifers, and other small invertebrates.
- **Marine invertebrates:** corals, sponges, and other sessile organisms.
- **Insects:** many species complexes contain cryptic species.
- **Vertebrates:** some amphibians, reptiles, and fish have cryptic species.

Cryptic diversity has major implications for conservation, as many cryptic species may be endangered before they are discovered.

### Horizontal gene transfer and endosymbiosis

Molecular data have revealed that evolution is not always a tree. Horizontal gene transfer — the transfer of genes between unrelated organisms — is common in bacteria and has occurred in animals (e.g., genes for bioluminescence in some animals). Endosymbiosis — the incorporation of one organism into another — has produced major innovations (e.g., mitochondria in animals, chloroplasts in plants).

## Challenges in molecular systematics

- **Model misspecification:** incorrect models can lead to incorrect trees.
- **Saturation:** at deep divergences, multiple substitutions at the same site can erase phylogenetic signal.
- **Incomplete lineage sorting:** rapid diversification can lead to gene trees that differ from the species tree.
- **Hybridization and introgression:** gene flow between species can produce conflicting phylogenetic signals.
- **Missing data:** incomplete taxon sampling can lead to incorrect trees.
- **Computational limitations:** analyzing large datasets requires significant computational resources.

## The future of molecular systematics

Molecular systematics is evolving rapidly:

- **Phylogenomics:** analyzing entire genomes or transcriptomes to resolve deep relationships.
- **Ancient DNA:** recovering DNA from fossils to study extinct taxa.
- **Environmental DNA:** detecting species from DNA in the environment.
- **Machine learning:** using AI to analyze sequence data and predict phylogenies.
- **Integration with morphology and development:** combining molecular data with morphological and developmental evidence.

Molecular systematics has transformed our understanding of animal diversity and will continue to do so as new data and methods become available.

## References

- Hillis, D. M., Moritz, C. & Mable, B. K. (eds.) (1996). *Molecular Systematics*, 2nd ed. Sinauer Associates.
- Nei, M. & Kumar, S. (2000). *Molecular Evolution and Phylogenetics*. Oxford University Press.
- Yang, Z. & Rannala, B. (2012). Molecular phylogenetics: principles and practice. *Nature Reviews Genetics*, 13(5), 303–314.
- Delsuc, F., Brinkmann, H. & Philippe, H. (2005). Phylogenomics and the reconstruction of the tree of life. *Nature Reviews Genetics*, 6(5), 361–375.
- Xi, Z., Liu, L., Davis, C. C. (2016). The impact of missing data on species tree estimation under the coalescent model. *Molecular Phylogenetics and Evolution*, 94, 444–451.
- Kubatko, L. S. & Degnan, J. H. (2007). Inconsistency of phylogenetic estimates from concatenated data under coalescence. *Systematic Biology*, 56(1), 17–24.
- He, K. & Zhang, J. (2010). Why genomic selection? *Molecular Biology and Evolution*, 27(9), 2233–2236.
- Luo, A., et al. (2018). Ancient hybridization facilitates rapid insect adaptation to an introduced host plant. *Nature Communications*, 9, 548.
- Avise, J. C. (2004). *Molecular Markers, Natural History, and Evolution*, 2nd ed. Sinauer Associates.
- Cronn, R., et al. (2012). Targeted enrichment strategies for next-generation plant biology. *American Journal of Botany*, 99(2), 291–305.
