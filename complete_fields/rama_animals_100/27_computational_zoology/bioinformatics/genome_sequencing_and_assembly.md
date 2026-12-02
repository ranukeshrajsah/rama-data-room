---
title: Animal Genome Sequencing, Assembly, and Annotation
corpus_id: animals
domain: 27_computational_zoology
subdomain: bioinformatics
topic: genome-sequencing-assembly
document_type: methodology
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/bioinformatics/genome_sequencing_and_assembly.md
---

# Animal Genome Sequencing, Assembly, and Annotation

Whole-genome sequencing has transformed zoology, enabling studies of adaptation, domestication, population history, and evolution at unprecedented resolution. This document describes the pipeline from sequencing technology through assembly, annotation, and downstream analysis, with emphasis on the challenges specific to animal genomes.

## Sequencing technologies

### Short-read sequencing (Illumina)

Illumina platforms produce billions of paired-end reads of 150–300 base pairs. They offer high accuracy (~0.1% error rate) and low cost per base, making them the standard for population genomics and resequencing. However, short reads cannot span long repeats or structural variants, limiting assembly contiguity.

### Long-read sequencing (PacBio, Oxford Nanopore)

PacBio HiFi reads are ~10–20 kb with ~99.9% accuracy; Oxford Nanopore reads can exceed 100 kb but have higher error rates (~5–10% for older chemistry, improved in recent versions). Long reads resolve repeats, structural variants, and complex regions that short reads cannot, producing far more contiguous assemblies.

### Linked reads and synthetic long reads

10x Genomics linked reads and Illumina synthetic long reads (Moleculo) provide intermediate-length information (10–100 kb) by barcoding short reads from the same DNA molecule. They improve scaffolding without the cost of long-read sequencing.

## Genome assembly

### De novo assembly

De novo assembly reconstructs a genome from reads without a reference. Algorithms include:

- **Overlap-layout-consensus (OLC)**: builds an overlap graph of reads and finds a path through it. Effective for long reads; memory-intensive for short reads.
- **De Bruijn graphs**: breaks reads into k-mers and builds a graph of k-mer overlaps. Standard for short-read assembly; efficient but struggles with repeats.
- **Hybrid assembly**: combines short reads (accuracy) with long reads (contiguity) using tools like MaSuRCa, SPAdes, or Unicycler.

Key metrics: **contig N50** (length at which 50% of the assembly is in contigs of that length or longer), **scaffold N50**, and **BUSCO completeness** (percentage of conserved single-copy orthologs recovered).

### Reference-guided assembly

Mapping reads to a related reference genome is faster and more accurate when a close relative exists. Tools like BWA-MEM align reads; variant callers (GATK, bcftools) identify SNPs and indels. Reference-guided approaches miss structural variants and regions absent from the reference.

### Scaffolding and chromosome-scale assembly

Scaffolding links contigs into larger scaffolds using paired-end reads, mate pairs, or long-range information (optical maps, Hi-C chromatin conformation capture). Hi-C scaffolding has become standard for chromosome-scale assemblies, ordering and orienting scaffolds along chromosomes.

### Haplotype assembly

Diploid animals have two haplotypes; standard assembly collapses them into a consensus. Haplotype-resolved assembly (using long reads, Hi-C, or trio binning) separates maternal and paternal haplotypes, revealing heterozygosity and structural variation.

## Genome annotation

Annotation identifies genes, regulatory elements, and functional features:

### Repeat annotation

Transposable elements (TEs) comprise a large fraction of animal genomes (often >50%). RepeatMasker and similar tools identify and mask repeats using libraries like RepBase or species-specific de novo repeat libraries built with RepeatModeler.

### Gene prediction

- **Ab initio prediction**: algorithms like AUGUSTUS, GeneMark-ES, and SNAP predict genes from sequence features alone.
- **Evidence-based prediction**: transcriptome data (RNA-seq) and protein homology (from related species) guide gene models.
- **Consensus annotation**: tools like MAKER, BRAKER, and NCBI Eukaryotic Genome Annotation Pipeline combine ab initio and evidence-based predictions.

### Functional annotation

Gene function is assigned via homology searches (BLAST, Diamond) against protein databases (UniProt, RefSeq), domain analysis (InterProScan, Pfam), and Gene Ontology (GO) terms. Non-coding RNAs (miRNAs, lncRNAs) are identified with specialized tools.

## Quality assessment

- **Completeness**: BUSCO scores against conserved ortholog sets (e.g., mammalia_odb10, vertebrata_odb10).
- **Contiguity**: N50 statistics and number of scaffolds.
- **Accuracy**: read mapping rates, variant quality scores.
- **Gene content**: number of predicted genes compared to related species; BUSCO gene completeness.

## Challenges specific to animal genomes

- **Large genome size**: some animals (e.g., lungfish, certain salamanders) have genomes >100 Gb, making sequencing and assembly expensive and computationally intensive.
- **High repeat content**: TEs and segmental duplications complicate assembly and annotation.
- **Heterozygosity**: high heterozygosity (e.g., in outbred populations) fragments assemblies.
- **Polyploidy**: some animals (e.g., certain fish, amphibians) are polyploid, complicating assembly and analysis.
- **Sex chromosomes**: heterogametic sex chromosomes (XY, ZW) have different coverage and assembly challenges.
- **Non-model organisms**: most animal species lack reference genomes; de novo assembly is required.

## Data management and sharing

Genome assemblies and annotations should be deposited in public repositories (NCBI GenBank/Assembly, ENA, DDBJ) with metadata including sequencing platform, assembly method, and quality metrics. Raw reads should be deposited in SRA/ENA. Many genome projects are coordinated through the Vertebrate Genomes Project (VGP) and the Earth BioGenome Project (EBP).

## References

- International Human Genome Sequencing Consortium. (2001). Initial sequencing and analysis of the human genome. *Nature*, 409(6822), 860–921.
- Miga, K. H., et al. (2020). Telomere-to-telomere assembly of a complete human X chromosome. *Nature*, 585(7825), 79–84.
- Rhie, A., et al. (2021). Towards complete and error-free genome assemblies of all vertebrate species. *Nature*, 592(7856), 737–746.
- Simão, F. A., Waterhouse, R. M., Ioannidis, P., Kriventseva, E. V., & Zdobnov, E. M. (2015). BUSCO: assessing genome assembly and annotation completeness with single-copy orthologs. *Bioinformatics*, 31(6), 3210–3212.
- Vertebrate Genomes Project. <https://vertebrategenomesproject.org>.
