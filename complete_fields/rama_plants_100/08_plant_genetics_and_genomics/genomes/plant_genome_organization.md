---
title: Organization of Plant Genomes
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: genomes
topic: plant_genome_organization
biological_scale: molecular
document_type: foundations
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/genomes/plant_genome_organization.md
---

Plant genomes are organized in three major compartments: a linear sequence of genes distributed along chromosomes in the nucleus, extrachromosomal circular genomes in plastids and mitochondria, and, in many species, entire extra sets of chromosomes (polyploidy). The nuclear genome is packaged in chromatin — DNA wound around histone octamers and further folded — and is partitioned into domains with distinct repeat content, gene density, and epigenetic marks. Understanding genome organization is essential for interpreting inheritance, evolution, and the outputs of sequencing technologies.

## Key concepts and definitions

- **Genome**: the complete set of hereditary material in a cell, including nuclear, plastid, and mitochondrial DNA (Griffiths, *Introduction to Genetic Analysis*).
- **Chromosome**: a discrete, discrete package of DNA and associated proteins; in plants chromosome numbers vary enormously, from a single pair in some species to hundreds in others.
- **Gene**: a locus that codes for a functional product — usually a protein, but also functional RNAs such as rRNAs, tRNAs, and regulatory noncoding RNAs.
- **Noncoding region**: sequence that does not directly encode protein, including introns, regulatory elements, and repetitive DNA.
- **Transposable element (TE)**: a mobile DNA sequence that can move within or between genomes; they constitute a large fraction of many plant genomes (see `transposable_elements_in_plants.md`).
- **Centromere**: the chromosome region where spindle fibers attach during cell division; in plants typically composed of tandem satellite repeats and specialized CENH3-containing nucleosomes.
- **Telomere**: the protective chromosome end, typically arrays of the 5′-TTAGGG-3′ motif maintained by telomerase.

## Nuclear genome size and chromosome number

The **C-value** — the haploid DNA content of a species' nucleus — varies over more than two orders of magnitude among land plants, from roughly 0.02 picograms in the tiny-genome species *Genlisea* (a carnivorous plant in the Lentibulariaceae) to well over 100 picograms in some monocots such as certain lilies and *Fritillaria*. This variation is almost entirely due to differences in the amount of repetitive DNA and to polyploidy rather than to differences in gene number; gene number is comparatively constrained, typically 25,000–40,000 protein-coding genes in diploid angiosperms.

Genome size paradox: *Onion* (*Allium cepa*) at ~16 pg per haploid genome is roughly 80 times larger than *Arabidopsis thaliana* at ~0.16 pg, yet both encode similar numbers of genes. The difference lies almost entirely in noncoding, repetitive sequence — a phenomenon discussed further in `nuclear_genome_size_and_structure.md`.

Chromosome number (the **haploid number n**) varies widely: *Arabidopsis thaliana* has n = 5; rice (*Oryza sativa*) n = 12; maize (*Zea mays*) n = 10; humans n = 23 for comparison. Polyploid species can have hundreds of chromosomes — bread wheat (*Triticum aestivum*) has 2n = 6x = 42 chromosomes (three subgenomes A, B, D), and some *Pteridophyte* (fern) gametophyte... rather, fern sporophytes routinely exceed 2n = 1000.

## Gene density and intergenic space

In compact genomes such as *Arabidopsis thaliana* and rice, genes are densely packed — average gene density roughly one gene per 4–5 kb — with relatively short intergenic regions. In larger genomes, gene-rich **euchromatic** islands (gene-dense, TE-poor regions, usually located near chromosome ends in many species) alternate with **heterochromatic** blocks rich in transposable elements and satellite repeats, typically pericentromeric. This two-compartment organization means that physical chromosome position strongly influences gene expression and recombination rate: genes near chromosome ends tend to be in recombinationally active regions, while genes in pericentromeric heterochromatin are largely silenced.

## Centromeres, telomeres, and chromosome ends

Plant centromeres are typically defined by **satellite DNA** arrays — megabases of near-identical tandem repeats — bound by a specialized histone H3 variant called **CENH3** (also CENP-A). Centromere size varies enormously, from a few hundred kilobases in *Arabidopsis* to megabases in maize and wheat. Despite this size variation, centromere function depends on a surprisingly small "functional core" of CENH3-marked nucleosomes.

Telomeres consist of arrays of the conserved motif 5′-TTAGGG-3′ repeated hundreds to thousands of times. They are maintained by **telomerase**, a ribonucleoprotein that adds telomeric repeats to chromosome ends using an internal RNA template. Telomere shortening occurs at each DNA replication because of the end-replication problem (see `dna_replication_in_plants.md`); in plants, telomere length is controlled by a balance between telomerase activity and nucleolytic processing. Some plant species exhibit alternative lengthening of telomeres (ALT) via homologous recombination.

## Organelle genomes within the nuclear-cytoplasmic system

Each plant cell also contains genomes in **plastids** (chloroplasts and related organelles) and **mitochondria**. The chloroplast genome is a circular molecule of roughly 120–160 kb encoding ~110–130 genes, while mitochondrial genomes are much larger — in some angiosperms exceeding 10 Mb — and structurally complex, often consisting of multiple chromosomes with extensive recombination. Organelle genes encode core components of photosynthesis, respiration, and translation machinery, but most organelle proteins are encoded in the nucleus and imported. This division of labor means that the nuclear genome controls most organelle function. Cytoplasmic inheritance of organelle genomes produces non-Mendelian patterns (see `cytoplasmic_inheritance.md`).

## Genome duplication and polyploidy

**Polyploidy** — possession of more than two complete sets of chromosomes — is rampant in plants. Estimates suggest that most angiosperm lineages have experienced at least one whole-genome duplication (WGD), and many are currently polyploid. Bread wheat is hexaploid (6x = 42), cotton is allotetraploid (4x = 52), and many crop species are polyploids. Polyploidy can arise by fusion of unreduced gametes or by somatic doubling; it instantaneously creates redundant gene copies that can diverge in function (**subfunctionalization**) or one copy can be lost (**fractionation**). WGD is widely considered a major driver of plant diversification, providing raw material for evolutionary innovation. See `polyploidy_and_genome_duplication.md` for details.

## Gene families and paralogs

Genes are organized into **families** and **superfamilies** by sequence similarity. Members of a gene family (called **paralogs** when related by duplication) often share similar functions — e.g., the MADS-box transcription factor family controlling floral development, or the large cytochrome P450 family involved in secondary metabolism and herbicide detoxification. Gene families arise by tandem duplication, segmental duplication, whole-genome duplication, and retrotransposition. The size of gene families varies enormously; some families (e.g., disease resistance genes of the NBS-LRR type) contain hundreds of members, providing a reservoir of variation for pathogen response.

## Repetitive DNA and heterochromatin

Repetitive sequences — including transposable elements, satellite DNA, and simple sequence repeats — constitute the majority of most plant genomes, sometimes more than 80%. These repeats are concentrated in pericentromeric **heterochromatin**, where they are transcriptionally silenced by DNA methylation and histone modifications (see `dna_methylation_in_plants.md`, `histone_modifications.md`). Heterochromatin is transcriptionally inert but plays structural roles in chromosome segregation and may act as a "sink" that protects genes from TE insertion. The balance between gene-rich euchromatin and repeat-rich heterochromatin is a fundamental feature of plant genome organization.

## Sequencing and assembly context

Modern plant genomics relies on long-read sequencing technologies (PacBio HiFi, Oxford Nanopore) combined with Hi-C chromatin conformation capture to produce chromosome-scale assemblies. The *Arabidopsis thaliana* reference genome (TAIR10) was the first plant genome sequenced (The Arabidopsis Genome Initiative, 2000) and remains a foundational resource; subsequent improvements produced gapless assemblies (Col-CEN v2). Crop genomes — rice (IRGSP, 2005), maize (B73 RefGen_v4), wheat (IWGSC RefSeq v2.1), soybean, tomato, potato — are now routinely available at chromosome-scale resolution.

## How genome organization affects breeding and biotechnology

Genome organization has practical consequences: recombination is suppressed in pericentromeric regions, making genes there hard to separate by conventional breeding; gene density varies across chromosomes, affecting the probability that a mutation or transgene lands in a gene-rich versus gene-poor region; and polyploidy complicates genetics but provides buffering against deleterious mutations. Understanding these features is essential for interpreting QTL mapping, genome-wide association studies, and the design of gene editing experiments (see `molecular_breeding.md`, `marker_assisted_selection.md`, `gene_editing_crispr_in_plants.md`).

## Open questions and active research

- What determines the enormous variation in C-value across plant species?
- How are centromere identity and CENH3 deposition maintained across generations?
- What is the functional significance of heterochromatin beyond silencing?
- How do polyploid genomes stabilize and fractionate over evolutionary time?
- Can we engineer minimal plant genomes for synthetic biology applications?

## Genome compartmentalization

Plant genomes are organized into distinct compartments:

- **Euchromatin**: gene-rich, open chromatin — actively transcribed; located in chromosome arms.
- **Heterochromatin**: repeat-rich, condensed — pericentromeric and centromeric regions; silenced TEs.
- **Nucleolus organizer regions (NORs)**: rDNA arrays — highly repetitive, heterochromatic.
- **Telomeres**: chromosome ends — TTAGGG repeats maintained by telomerase.
- **Centromeres**: spindle attachment — satellite repeats and CENH3-containing nucleosomes.

## References

- The Arabidopsis Genome Initiative. Analysis of the genome sequence of *Arabidopsis thaliana*. *Nature* 408:796–815, 2000.
- International Rice Genome Sequencing Project. The map-based sequence of the rice genome. *Nature* 436:793–800, 2005.
- International Wheat Genome Sequencing Consortium (IWGSC). Shifting the limits in wheat research and breeding using a fully annotated reference genome. *Science* 361:eaar7191, 2018.
- Gregory, T.R. The C-value enigma in plants and animals: a review of parallels and an appeal for partnership. *Annals of Botany* 95:133–146, 2005.
- Bennetzen, J.L. & Wang, H. The contributions of transposable elements to the structure, function, and evolution of plant genomes. *Annual Review of Plant Biology* 65:505–530, 2014.
- Griffiths, A.J.F., Wessler, S.R., Carroll, S.B., Doebley, J. *Introduction to Genetic Analysis*, 11th ed., W.H. Freeman, 2015.
- Taiz, L. & Zeiger, E. *Plant Physiology and Development*, 5th ed., Sinauer Associates, 2010.
