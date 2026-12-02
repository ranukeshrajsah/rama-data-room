---
title: Nuclear Genome Size and Structure in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: genomes
topic: nuclear_genome_size_and_structure
document_type: foundations
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/genomes/nuclear_genome_size_and_structure.md
---

The **nuclear genome** is the haploid set of chromosomes in a plant cell nucleus. Its size — the **C-value**, measured in picograms of DNA or in base pairs — varies more than 2,000-fold among land plants, making plants the record-holders for genome size variation among all organisms. This document explains what determines genome size, how genomes are structured internally, and why the variation exists.

## Definitions

- **C-value**: the amount of DNA in the haploid (unreplicated) genome of a species, expressed in picograms or base pairs (1 pg ≈ 0.978 × 10⁹ bp).
- **1C/2C**: flow-cytometry shorthand — 1C is the DNA content of an unreplicated haploid genome; 2C is the content of a diploid G1 nucleus.
- **Euchromatin**: lightly packed, transcriptionally active chromatin rich in genes.
- **Heterochromatin**: densely packed, largely transcriptionally silent chromatin rich in repetitive sequences.
- **Pseudogene**: a nonfunctional copy of a gene, typically carrying disabling mutations.
- **Gene space**: the portion of the genome containing protein-coding and functional RNA genes plus their regulatory regions.

## The range of genome sizes

The smallest known plant nuclear genomes belong to some carnivorous species of *Genlisea* (Lentibulariaceae), with C-values around 0.06 pg (~60 Mb). The largest belong to some monocots — e.g., *Paris japonica* (a monocot in Melanthiaceae) reportedly has a 1C value of ~148 pg (~140 Gb), roughly 50 times the human genome. Most angiosperms fall between 0.5 and 5 pg (roughly 500 Mb to 5 Gb).

This variation is striking because gene number does not scale with genome size: small-genome species often have as many genes as large-genome species. The extra DNA is overwhelmingly **noncoding repetitive sequence**, principally transposable elements and their remnants (see `transposable_elements_in_plants.md`).

## The C-value paradox and the role of repetitive DNA

For decades, the observation that genome size varies enormously without proportional variation in organismal complexity was called the **C-value paradox** or **C-value enigma**. The resolution came from understanding that most of the genome is noncoding and much of that is selfish repetitive DNA. The paradox is now reframed as the **C-value paradox in the genomic era**: why does the amount of "junk" DNA vary so much, and is any of it functional?

Two main forces shape genome size:

1. **DNA deletion bias**: small deletions occur more frequently than insertions, creating pressure toward genome shrinkage. Species with efficient deletion mechanisms (e.g., some algae) have small genomes.
2. **Transposable element (TE) amplification**: bursts of TE activity can add millions of base pairs rapidly. Whether this is countered depends on the efficacy of silencing and deletion mechanisms.

The equilibrium between these opposing forces differs among lineages, producing the observed range of genome sizes. Polyploidy can double genome size in a single generation, but over evolutionary time redundant copies are fractionated (lost), partially returning genome size toward its diploid baseline.

## Chromatin organization: euchromatin and heterochromatin

Plant nuclei are organized into two broad chromatin compartments:

- **Euchromatin**: gene-rich, lightly packed, transcriptionally active. Typically located toward chromosome arms. Enriched in H3K4me3, H3K36me3, and acetylated histones; depleted of DNA methylation in gene bodies.
- **Heterochromatin**: gene-poor, densely packed, transcriptionally silent. Typically pericentromeric and around nucleolus-organizing regions (NORs). Enriched in H3K9me2, H3K27me1, and heavy DNA methylation (CHG, CHH contexts); rich in satellite repeats and TEs.

This compartmentalization is not absolute: some genes are embedded in heterochromatic regions and silenced, while some repeats escape silencing. The boundary between euchromatin and heterochromatin is dynamic and influenced by developmental stage and environmental conditions.

## Chromosome architecture

Plant chromosomes share the canonical eukaryotic structure: a **centromere** (attachment site for spindle microtubules during mitosis and meiosis), two **arms** (short and long), and **telomeres** at each end. Key features:

- **Centromeres** in plants are typically composed of megabases of tandem satellite repeats bound by CENH3-containing nucleosomes. The functional centromere (the region where CENH3 is deposited) can be much smaller than the repeat array — a "functional core" model supported by ChIP-seq studies in *Arabidopsis* and rice.
- **Nucleolus-organizing regions (NORs)** contain arrays of ribosomal RNA genes (45S rDNA) and are sites of nucleolus formation; they are among the most repetitive regions of the genome.
- **Telomeres** consist of arrays of 5′-TTAGGG-3′ repeats maintained by telomerase.

Chromosome number (the haploid number n) varies enormously: from n = 2 in some species (e.g., some liverworts... actually some mosses) to n > 600 in some ferns. In angiosperms, n typically ranges from 5 (*Arabidopsis*) to ~30–50, with polyploids reaching higher.

## Gene density and the "two-compartment" model

Many plant genomes exhibit a **two-compartment architecture**: gene-rich, TE-poor euchromatic "islands" alternating with TE-rich heterochromatic blocks. In *Arabidopsis thaliana*, genes are distributed relatively uniformly because the genome is small and compact. In larger genomes such as maize and wheat, gene density varies by an order of magnitude along chromosomes: distal chromosome arms are gene-rich with high recombination rates, while pericentromeric regions are gene-poor with suppressed recombination. This has practical consequences for breeding, because genes in low-recombination regions are hard to introgress.

## Genome annotation and gene models

Annotating a plant genome involves identifying genes, regulatory elements, TEs, and noncoding RNAs. Standard gene prediction combines **ab initio** methods (hidden Markov models trained on known genes), **homology-based** methods (aligning transcripts and proteins from related species), and **transcriptome-based** evidence (RNA-seq assemblies). The quality of annotation depends heavily on the availability of expression data — a genome sequenced without transcriptomes will have a much poorer gene model set. Even in well-annotated genomes, a substantial fraction of predicted genes are likely incorrect or incomplete.

## Practical implications

Genome size has direct consequences for:

- **Sequencing cost and assembly difficulty**: large, repeat-rich genomes require more data and more sophisticated assembly algorithms.
- **Recombination landscape**: genes in pericentromeric regions recombine rarely, making them harder to breed.
- **Transgene insertion**: random insertion may land in heterochromatin and be silenced, or disrupt an essential gene.
- **Polyploid genetics**: polyploid genomes have multiple homoeologous copies of each gene, complicating genotype-to-phenotype mapping.

## Measuring genome size

The standard method is **flow cytometry** of propidium iodide- or DAPI-stained nuclei, calibrated against a standard of known C-value (e.g., *Raphanus sativus* or chicken erythrocytes). Feulgen densitometry is an older alternative. The **Plant DNA C-values Database** (Bennett & Leitch) catalogs genome sizes for thousands of species.

## C-value variation and its causes

The ~2,000-fold range in plant genome sizes is explained by:

- **Polyploidy**: whole-genome duplication doubles C-value — wheat hexaploid (~15 Gb) vs. diploid relatives; many crops are polyplloid.
- **Repetitive DNA**: transposable elements and satellites account for most size variation — maize ~85% repeats, wheat ~90%+, vs. *Arabidopsis* ~15%.
- **Intron size**: introns can be large in some species — contribute to genome size but less than repeats.
- **Gene number**: relatively constant (~25,000–40,000 protein-coding genes in diploids) — genome size variation is not gene number variation.
- **Endoreduplication**: not a genome size difference but affects cell DNA content — C-value measures haploid nuclear DNA, not somatic ploidy.

## References

- Bennett, M.D. & Leitch, I.J. Genome size diversity in angiosperms: the origins of the C-value paradox. In *Plant Genome Diversity*, Vol. 2, Springer, 2011.
- Gregory, T.R. The C-value enigma in plants and animals: a review of parallels and an appeal for partnership. *Annals of Botany* 95:133–146, 2005.
- Schnable, P.S., Ware, D., et al. The B73 maize genome: complexity, diversity, and dynamics. *Science* 326:1112–1115, 2009.
- International Wheat Genome Sequencing Consortium. Shifting the limits in wheat research and breeding using a fully annotated reference genome. *Science* 361:eaar7191, 2018.
- Paterson, A.H., et al. The Sorghum bicolor genome and the diversification of grasses. *Nature* 457:551–556, 2009.
- Griffiths, A.J.F., Wessler, S.R., Carroll, S.B., Doebley, J. *Introduction to Genetic Analysis*, 11th ed., W.H. Freeman, 2015.
