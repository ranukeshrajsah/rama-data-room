---
title: Molecular and Genetic Methods in Zoological Research
corpus_id: animals
domain: 26_research_methods
subdomain: laboratory_methods
topic: molecular-genetics-methods
document_type: methodology
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/26_research_methods/laboratory_methods/molecular_genetics_laboratory_methods.md
---

# Molecular and Genetic Methods in Zoological Research

Molecular methods allow researchers to study animals at the level of DNA and RNA, answering questions that morphology alone cannot: phylogenetic relationships, population structure, gene expression, adaptation, disease, and species identity. The methods described here are the core toolkit of molecular zoology, from DNA extraction to next-generation sequencing.

## DNA extraction

DNA is extracted from tissues (blood, muscle, liver, skin, hair, faeces, museum specimens) using protocols that lyse cells, remove proteins and contaminants, and precipitate or purify DNA. Common methods include:

- **Phenol-chloroform extraction**: classic method yielding high-quality DNA; uses hazardous chemicals.
- **Column-based kits**: silica membrane purification; convenient and safe, standard for most applications.
- **Chelex extraction**: rapid, cheap method for small samples; yields lower quality DNA but sufficient for PCR.
- **Non-invasive sampling**: faeces, hair, buccal swabs, shed skin, and environmental DNA (eDNA) allow genetic study without capture.

Quality is assessed by spectrophotometry (260/280 ratio ~1.8 for pure DNA), gel electrophoresis, or fluorometry (Qubit). Degraded DNA from old museum specimens requires specialized protocols.

## PCR and Sanger sequencing

Polymerase chain reaction (PCR) amplifies specific DNA regions using primers that flank the target. It is the workhorse of molecular zoology for:

- **DNA barcoding**: amplifying the COI (cytochrome c oxidase subunit I) gene for species identification.
- **Phylogenetic markers**: mitochondrial genes (COI, cyt b, 16S rRNA) and nuclear genes (RAG1, β-fibrinogen) for reconstructing evolutionary relationships.
- **Microsatellite genotyping**: amplifying short tandem repeats for population genetics and parentage analysis.
- **Sex determination**: amplifying sex-linked genes (e.g., SRY, CHD1W/Z) when morphology is ambiguous.

Sanger sequencing reads ~500–1000 bp per reaction and remains standard for single-locus studies and verification of next-generation data.

## Next-generation sequencing (NGS)

NGS platforms (Illumina, PacBio, Oxford Nanopore) generate millions to billions of short or long reads. Applications include:

- **Whole-genome sequencing (WGS)**: sequencing the entire genome for population genomics, adaptation studies, and functional annotation.
- **RAD-seq / ddRAD-seq**: sequencing restriction-site-associated DNA markers for population structure and phylogeography without a reference genome.
- **Targeted sequencing**: amplicon sequencing, hybridization capture (exome or custom panels) for specific loci.
- **Metagenomics**: sequencing all DNA in a sample (e.g., gut microbiome, environmental DNA) to characterize microbial communities.
- **Long-read sequencing**: PacBio and Oxford Nanopore produce reads of 10 kb to >100 kb, essential for genome assembly, structural variation, and resolving repetitive regions.

## RNA and transcriptomics

RNA sequencing (RNA-seq) measures gene expression by sequencing mRNA. It reveals which genes are active in a tissue, under a condition, or at a time. Applications include:
- **Comparative transcriptomics**: identifying genes associated with traits (e.g., altitude adaptation, domestication).
- **Differential expression**: comparing expression between conditions (treatment vs. control, tissues, life stages).
- **Non-model organisms**: transcriptome assembly enables study of species without a reference genome.

RNA is more fragile than DNA; samples require RNAlater preservation or immediate freezing at -80°C or in liquid nitrogen.

## Population genetics

Population genetic methods analyze genetic variation within and among populations:

- **Microsatellites**: highly polymorphic short repeats; standard for parentage, population structure, and recent demographic history.
- **SNPs**: single nucleotide polymorphisms; genome-wide SNP data from RAD-seq or WGS enable fine-scale population structure, admixture, and selection scans.
- **Mitochondrial DNA**: haplotype networks and phylogeography; maternally inherited, useful for historical demography.
- **Effective population size (Ne)**: estimated from genetic diversity or linkage disequilibrium; measures the size of the breeding population, often much smaller than census size.

## Phylogenetics and systematics

Molecular phylogenetics reconstructs evolutionary relationships using DNA sequence data:

- **Multiple sequence alignment**: aligning homologous sequences across species.
- **Substitution models**: models of nucleotide or amino-acid change (e.g., GTR+Γ) selected by fit to the data.
- **Tree inference**: maximum likelihood, Bayesian inference (MrBayes, BEAST), or parsimony.
- **Divergence dating**: molecular clocks calibrated with fossils estimate when lineages split.
- **Phylogenomics**: using hundreds to thousands of loci to resolve deep relationships that single genes cannot.

## Genomics and annotation

Genome annotation identifies genes, regulatory elements, and functional elements:

- **De novo assembly**: assembling a genome from reads without a reference; challenging for large, repetitive genomes.
- **Reference-guided assembly**: mapping reads to a related reference genome; faster and more accurate when a close relative exists.
- **Gene prediction**: identifying protein-coding genes using ab initio predictors and transcriptome evidence.
- **Functional annotation**: assigning function to genes via homology, domain analysis, and expression data.

## Quality control and pitfalls

- **Contamination**: DNA from other species, humans, or reagents can contaminate samples; blank controls are essential.
- **Degradation**: old or poorly preserved samples yield fragmented DNA; PCR success declines with degradation.
- **Numts**: nuclear mitochondrial pseudogenes can amplify instead of true mitochondrial DNA, producing incorrect sequences.
- **Paralogy**: gene duplications create paralogous copies that can be confused with orthologs.
- **Reference bias**: mapping to a reference genome from a different population or species can miss variation.
- **Batch effects**: systematic differences between sequencing runs or labs can mimic biological signal.

## Data management

Sequence data should be deposited in public repositories (NCBI GenBank/SRA, ENA, DDBJ) with appropriate metadata. Voucher specimens or tissue samples should be deposited in collections to link genetic data to physical specimens.

## References

- Avise, J. C. (2004). *Molecular Markers, Natural History, and Evolution* (2nd ed.). Sinauer.
- Hillis, D. M., Moritz, C., & Mable, B. K. (Eds.). (1996). *Molecular Systematics* (2nd ed.). Sinauer.
- Kumar, S., Stecher, G., & Tamura, K. (2016). MEGA7: Molecular Evolutionary Genetics Analysis version 7.0. *Molecular Biology and Evolution*, 33(7), 1870–1874.
- Andrews, S., et al. (2012). FastQC: a quality control tool for high throughput sequence data. *Bioinformatics*, 28(21), 3084–3085.
- International Nucleotide Sequence Database Collaboration. <https://www.insdc.org>.
