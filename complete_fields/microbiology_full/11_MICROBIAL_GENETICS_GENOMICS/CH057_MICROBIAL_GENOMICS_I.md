---
domain_id: MMC-11-057
title: Microbial Genomics I — Sequencing Technologies, Assembly, Annotation, Pangenomes, and Comparative Genomics
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p9-11
keywords: [genome sequencing, Sanger, Illumina, PacBio, Oxford Nanopore, metagenomics, assembly, annotation, gene calling, pangenome, core genome, accessory genome, comparative genomics, phylogenomics, ANI, digital DNA-DNA hybridization]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/11_MICROBIAL_GENETICS_GENOMICS/CH057_MICROBIAL_GENOMICS_I.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Microbial Genomics I — Sequencing Technologies, Assembly, Annotation, Pangenomes, and Comparative Genomics

## Abstract

Microbial genomics has been transformed by sequencing technology: from Sanger sequencing of single genes to complete genome assemblies in hours using short-read and long-read platforms, and to culture-independent metagenomics that sequences entire communities without cultivation. This chapter covers the major sequencing platforms (Sanger, Illumina short-read, PacBio and Oxford Nanopore long-read, emerging technologies), genome assembly algorithms and their challenges with repetitive elements and plasmids, genome annotation (gene calling, functional assignment, databases), pangenome analysis (core versus accessory genomes), comparative genomics (phylogenomics, average nucleotide identity, gene content), and the phylogenomic methods that now define microbial taxonomy. Genomics has revealed the fluidity of microbial genomes, the dominance of horizontal gene transfer, and the vast uncultured diversity of the microbial world. [ESTABLISHED]

## Keywords

Genome sequencing; Sanger; Illumina; PacBio; Oxford Nanopore; metagenomics; assembly; annotation; gene calling; pangenome; core genome; accessory genome; comparative genomics; phylogenomics; ANI; dDDH; genome reduction.

## 1. Introduction: The Genomic Revolution

The first bacterial genome (*Haemophilus influenzae*, 1.8 Mb) was sequenced in 1995; today >300,000 bacterial genomes and >50,000 archaeal genomes are in public databases (NCBI, ENA, DDBJ), and metagenomic datasets contain millions of genomes [ESTABLISHED]. Genomics has fundamentally changed microbiology: taxonomy is now genome-based; function is inferred from gene content; and the vast majority of microbial diversity — previously invisible because unculturable — is now accessible through sequence [ESTABLISHED].

The key insight of microbial genomics is that genomes are not static blueprints but dynamic entities shaped by mutation, recombination, and horizontal gene transfer; the pangenome concept captures this fluidity [ESTABLISHED]. Comparative genomics reveals that closely related strains can differ by 10–30% of their genes, and that horizontal gene transfer is so pervasive that single-gene phylogenies often conflict with species trees [ESTABLISHED].

## 2. Sequencing Technologies

### 2.1 Sanger sequencing

The original method (Frederick Sanger, 1977) uses chain-terminating dideoxynucleotides and capillary electrophoresis; produces ~500–1,000 bp reads with high accuracy (>99.9%) [ESTABLISHED]. Sanger sequencing is still used for finishing genomes, validating variants, and sequencing plasmids and amplicons; it is too slow and expensive for large-scale genomics [ESTABLISHED].

### 2.2 Illumina short-read sequencing

The dominant platform uses **sequencing by synthesis (SBS)**: DNA is fragmented (~200–600 bp), ligated to adapters, amplified on a flow cell (bridge amplification or patterned flow cells), and sequenced by cyclic reversible termination — each cycle adds one fluorescently labeled nucleotide and images the cluster [ESTABLISHED]. Produces 150–300 bp paired-end reads at very high throughput and low cost (~$0.01–0.10 per Mb); accuracy ~99.9% [ESTABLISHED].

**Limitations:** short reads cannot span repetitive regions (rRNA operons, transposons, prophages, plasmids) or structural variants; assembly produces fragmented contigs [ESTABLISHED]. Illumina dominates bacterial genomics because most bacterial genomes are small and simple; long-read sequencing is increasingly used for complete genomes [ESTABLISHED].

### 2.3 PacBio long-read sequencing

Pacific Biosciences uses **single-molecule real-time (SMRT) sequencing** with zero-mode waveguides; produces reads of 10–25 kb (HiFi reads ~10–20 kb with >99.9% accuracy) [ESTABLISHED]. Long reads span repeats and enable complete circular genome assembly including plasmids and prophages [ESTABLISHED]. Cost is higher than Illumina but declining; HiFi reads are now standard for high-quality bacterial genomes [ESTABLISHED].

### 2.4 Oxford Nanopore sequencing

Nanopore sequencing passes single DNA molecules through protein nanopores, measuring ionic current changes; produces ultra-long reads (up to 4 Mb reported) with moderate accuracy (~92–97% for R10.4 chemistry, improving) [ESTABLISHED]. Enables real-time sequencing, direct RNA sequencing, and portable devices (MinION) used in field microbiology and outbreak surveillance [ESTABLISHED]. Accuracy is lower than PacBio HiFi but improving rapidly [ESTABLISHED].

### 2.5 Emerging technologies

- **Complete Genomics/MGI:** patterned flow cells similar to Illumina [ESTABLISHED].
- **Element Biosciences:** avidity chemistry [ESTABLISHED].
- **Single-molecule FRET, nanopore-based protein sequencing:** emerging methods for direct protein and metabolite detection [EMERGING].
- **Spatial omics:** combining sequencing with spatial transcriptomics and imaging for tissue-scale microbiome mapping [EMERGING].

## 3. Genome Assembly

Assembly reconstructs the genome from reads [ESTABLISHED]:

### 3.1 De novo assembly

**Overlap-layout-consensus (OLC):** used for long reads; finds overlaps between reads, builds a graph, and resolves repeats [ESTABLISHED]. **De Bruijn graph:** used for short reads; breaks reads into k-mers and assembles a graph of k-mer overlaps; efficient for high-coverage short-read data but struggles with repeats [ESTABLISHED].

**Hybrid assembly:** combines short-read accuracy with long-read contiguity; e.g., SPAdes + PacBio or Unicycler for complete bacterial genomes [ESTABLISHED]. **Reference-guided assembly:** maps reads to a reference genome; fast but biased toward the reference [ESTABLISHED].

**Challenges:** repetitive elements (rRNA operons, IS elements, prophages), plasmid-chromosome boundaries, GC-rich or AT-rich regions, and strain heterogeneity (metagenomic assemblies) produce fragmented or chimeric assemblies [ESTABLISHED]. Assembly quality is assessed by N50 (the length at which 50% of the assembly is in contigs of that length or longer), BUSCO completeness, and read-mapping metrics [ESTABLISHED].

### 3.2 Metagenome assembly

Metagenomic assembly is more complex: multiple genomes are present simultaneously, coverage varies by organism abundance, and strain heterogeneity creates microdiversity [ESTABLISHED]. Assemblers (MEGAHIT, metaSPAdes, IDBA-UD) produce contigs that are binned into draft genomes (MAGs) using coverage, tetranucleotide frequency, and taxonomic markers [ESTABLISHED]. Bin quality is assessed by completeness and contamination estimates (CheckM, CheckM2) [ESTABLISHED].

## 4. Genome Annotation

Annotation assigns function to genome sequences [ESTABLISHED]:

### 4.1 Gene calling

Gene prediction algorithms (Prodigal, GeneMark, Glimmer) identify open reading frames (ORFs) using statistical models of codon usage, ribosome binding sites, and start/stop codons [ESTABLISHED]. Prokaryotic gene calling is relatively straightforward (few introns, dense genes); eukaryotic gene calling is more complex (introns, alternative splicing) [ESTABLISHED].

### 4.2 Functional annotation

Genes are assigned function by homology search against databases (BLAST, HMMER, DIAMOND) and by pathway mapping (KEGG, MetaCyc, COG, eggNOG) [ESTABLISHED]. Key databases:

- **UniProt:** protein sequences and function [ESTABLISHED].
- **KEGG:** metabolic pathways and ortholog groups [ESTABLISHED].
- **COG/eggNOG:** clusters of orthologous groups [ESTABLISHED].
- **Pfam:** protein domains and families [ESTABLISHED].
- **CARD, ResFinder, VFDB:** antibiotic resistance and virulence genes [ESTABLISHED].
- **antiSMASH:** secondary metabolite biosynthetic gene clusters [ESTABLISHED].

**Annotation quality:** automated annotation has high error rates for novel genes; manual curation is essential for important genomes; databases lag behind genome sequencing [ESTABLISHED]. Functional annotation is limited by the fraction of genes with known homologs — in many environmental microbes, 30–50% of genes are "hypothetical" [ESTABLISHED].

### 4.3 Specialized annotation

- **CRISPR arrays:** identified by CRISPRFinder, PILER-CRISPR [ESTABLISHED].
- **Prophages:** identified by PHASTER, VIBRANT [ESTABLISHED].
- **Genomic islands:** identified by IslandViewer, SIGI-HMM [ESTABLISHED].
- **Secreted proteins:** identified by SignalP, TMHMM for signal peptides and transmembrane domains [ESTABLISHED].

## 5. Comparative Genomics and Pangenomes

### 5.1 Pangenome analysis

The **pangenome** is the total gene set of a species or genus, partitioned into [ESTABLISHED]:

- **Core genome:** genes present in all (or nearly all) strains of a species — essential functions (replication, transcription, translation, central metabolism) [ESTABLISHED].
- **Accessory genome:** genes present in some but not all strains — often horizontally acquired (antibiotic resistance, virulence, niche adaptation) [ESTABLISHED].
- **Unique genes:** strain-specific genes [ESTABLISHED].

Pangenome analysis (Roary, Panaroo, PPanGGOLiN) reveals that many bacterial species have **open pangenomes** — the gene pool keeps growing as more strains are sequenced — while others have closed pangenomes (e.g., *Bacillus anthracis*, *Mycobacterium tuberculosis*) [ESTABLISHED]. Open pangenomes are associated with environmental versatility and HGT; closed pangenomes with host restriction [ESTABLISHED].

### 5.2 Species delineation

Modern bacterial taxonomy uses genomic metrics [ESTABLISHED]:

- **Average nucleotide identity (ANI):** pairwise genome-wide nucleotide identity; species typically share >95% ANI; genera ~70–95% [ESTABLISHED].
- **Digital DNA-DNA hybridization (dDDH):** in silico equivalent of the classical DDH method; species threshold ~70% [ESTABLISHED].
- **Phylogenomics:** concatenated alignments of hundreds of conserved proteins (e.g., 120 bacterial marker genes) produce robust species trees [ESTABLISHED].
- **GTDB:** the Genome Taxonomy Database uses these metrics to define a genome-based taxonomy that often conflicts with 16S rRNA-based taxonomy [ESTABLISHED].

### 5.3 Comparative genomics applications

- **Pathogen evolution:** tracking virulence gene acquisition, antibiotic resistance spread, and outbreak dynamics [ESTABLISHED].
- **Functional genomics:** identifying essential genes, metabolic pathways, and regulatory networks by comparative analysis [ESTABLISHED].
- **Evolutionary genomics:** reconstructing ancestral genomes, dating evolutionary events, detecting HGT [ESTABLISHED].
- **Biotechnology:** identifying biosynthetic gene clusters, enzyme families, and metabolic engineering targets [ESTABLISHED].

## 6. Metagenomics and Culture-Independent Discovery

Metagenomics sequences DNA directly from environmental samples, bypassing cultivation [ESTABLISHED]:

- **Shotgun metagenomics:** sequences all DNA in a sample; enables taxonomic and functional profiling; produces MAGs (metagenome-assembled genomes) for uncultured organisms [ESTABLISHED].
- **16S rRNA amplicon sequencing:** targets the 16S rRNA gene for taxonomic profiling; cheaper and simpler but less informative than shotgun [ESTABLISHED].
- **MAGs:** draft genomes reconstructed from metagenomic data; thousands have been recovered from diverse environments; many represent novel phyla and candidate divisions [ESTABLISHED].
- **Single-cell genomics:** amplifies genomes from individual cells (e.g., via MDA — multiple displacement amplification) to link genotype to phenotype in uncultured organisms [ESTABLISHED].

Metagenomics has revealed that >99% of environmental microbes are uncultured, that microbial diversity is orders of magnitude greater than previously known, and that entire metabolic pathways exist only in uncultured organisms [ESTABLISHED].

## 7. Phylogenomics and Tree of Life

Phylogenomics uses genome-scale data to reconstruct evolutionary relationships [ESTABLISHED]:

- **Marker gene trees:** 16S rRNA and other single genes provide quick but often unreliable phylogenies (HGT, rate variation) [ESTABLISHED].
- **Concatenated protein trees:** alignments of hundreds of conserved proteins (e.g., 120 bacterial, 53 archaeal markers) produce robust trees [ESTABLISHED].
- **Genome-wide phylogenies:** ANI, core genome SNPs, and gene content trees resolve closely related strains and species [ESTABLISHED].
- **The tree of life:** phylogenomics supports three domains (Bacteria, Archaea, Eukarya) and reveals that eukaryotes nest within archaea (Asgard archaea as closest prokaryotic relatives) [ESTABLISHED; see CH046].
- **Horizontal gene transfer detection:** phylogenetic incongruence, GC content anomalies, and codon usage bias identify horizontally acquired genes [ESTABLISHED].

## 8. Genomic Databases and Resources

Key databases for microbial genomics [ESTABLISHED]:

- **NCBI GenBank/RefSeq:** primary sequence repositories; RefSeq provides curated reference genomes [ESTABLISHED].
- **ENA/DDBJ:** European and Japanese mirrors [ESTABLISHED].
- **GTDB:** Genome Taxonomy Database — genome-based taxonomy [ESTABLISHED].
- **KEGG, MetaCyc, BioCyc:** metabolic pathways and functional annotation [ESTABLISHED].
- **CARD, ResFinder, VFDB:** resistance and virulence genes [ESTABLISHED].
- **MGnify, IMG/M:** metagenomic and isolate genomes [ESTABLISHED].
- **BacDive:** strain-level metadata [ESTABLISHED].
- **SILVA, Greengenes, RDP:** 16S rRNA databases [ESTABLISHED].
- **UNIPROT:** protein sequences and function [ESTABLISHED].

## 9. Limitations and Open Questions

Genomics has limitations [ESTABLISHED]:

- **Annotation uncertainty:** many genes remain hypothetical; functional annotation is incomplete [ESTABLISHED].
- **Assembly bias:** repetitive regions, plasmids, and strain heterogeneity produce incomplete assemblies [ESTABLISHED].
- **Cultivation bias:** metagenomics still misses rare or low-biomass organisms; single-cell genomics has amplification bias [ESTABLISHED].
- **Temporal resolution:** most metagenomic data are snapshots; longitudinal studies are rare [ESTABLISHED].
- **Causality:** correlation between genes and functions requires experimental validation [ESTABLISHED].

Open questions include: the true extent of microbial diversity, the functional role of the vast uncharacterized gene space, the mechanisms of genome evolution (what drives gene gain/loss), and how to integrate multi-omics data into predictive models [EMERGING].

## 9. Genome Quality Assessment and Standards

Genome quality varies enormously; assessing it is essential for reliable downstream analysis [ESTABLISHED]:

- **Completeness:** the fraction of expected genes present; estimated by single-copy marker genes (CheckM, CheckM2, BUSCO) [ESTABLISHED].
- **Contamination:** the fraction of sequences from foreign organisms; estimated by marker gene duplication or taxonomic inconsistency [ESTABLISHED].
- **Contiguity:** N50, number of contigs, presence of rRNA operons and tRNAs; complete genomes have one chromosome and plasmids [ESTABLISHED].
- **Accuracy:** base-calling errors, misassemblies, chimeric contigs; assessed by read mapping and k-mer analysis [ESTABLISHED].
- **Annotation quality:** fraction of genes with functional assignment, presence of hypothetical proteins [ESTABLISHED].

**Standards:** the Genomic Standards Consortium (GSC) defines metadata standards (MIGS/MIMS) for genome submissions; NCBI requires minimum metadata for genome deposition [ESTABLISHED]. High-quality genomes are deposited in RefSeq with curated annotation; draft genomes in GenBank [ESTABLISHED].

**Quality tiers:** complete genomes (finished, circular chromosomes) > high-quality drafts (few contigs, high completeness) > medium-quality drafts (many contigs) > low-quality (fragmented, contaminated) [ESTABLISHED]. Most public genomes are drafts; complete genomes are increasingly common with long-read sequencing [ESTABLISHED].

## 10. Genomic Epidemiology and Public Health

Whole-genome sequencing has transformed infectious disease surveillance [ESTABLISHED]:

- **Outbreak investigation:** WGS provides definitive strain identification and transmission tracking; used for *E. coli* O157:H7, *Salmonella*, *Listeria*, *Mycobacterium tuberculosis*, SARS-CoV-2 [ESTABLISHED].
- **Antimicrobial resistance surveillance:** WGS detects resistance genes and predicts phenotype; used in national surveillance programs (e.g., NARMS, ECDC) [ESTABLISHED].
- **Phylodynamics:** combines phylogenetics with epidemiological data to reconstruct transmission chains and estimate parameters (R₀, generation time) [ESTABLISHED].
- **Source tracking:** WGS links clinical isolates to environmental or food sources [ESTABLISHED].
- **Vaccine strain selection:** genomic surveillance tracks pathogen evolution and informs vaccine updates (e.g., influenza, pneumococcus) [ESTABLISHED].

WGS is faster and more precise than traditional typing (MLST, PFGE, serotyping) and is becoming routine in public health laboratories [ESTABLISHED].

## 11. Emerging Technologies and Future Directions

Microbial genomics is advancing rapidly [EMERGING]:

- **Tandem long reads:** combining short-read accuracy with long-read contiguity for complete genomes with epigenetic modifications [EMERGING].
- **Single-cell genomics:** amplifying genomes from individual cells to link genotype to phenotype in uncultured organisms; improving amplification bias and coverage [EMERGING].
- **Spatial genomics:** mapping genomic variation to spatial locations in biofilms, tissues, and environmental samples [EMERGING].
- **Real-time sequencing:** nanopore sequencing enables real-time pathogen identification and outbreak surveillance [ESTABLISHED].
- **Pangenome graphs:** representing population-level genetic variation as graphs rather than linear references; enabling accurate variant calling across diverse strains [EMERGING].
- **AI-driven annotation:** using machine learning and protein language models to predict gene function from sequence; improving annotation of hypothetical genes [EMERGING].
- **Synthetic genomics:** synthesizing and assembling entire genomes (e.g., JCVI-syn3.0, yeast synthetic chromosomes) for minimal cell design and biomanufacturing [EMERGING].

The future of microbial genomics is moving from descriptive (what genes are present) to predictive (what cells will do) and prescriptive (how to engineer them) — integrating genomics with omics, modeling, and synthetic biology [EMERGING].

## 12. Genomics in Biotechnology and Industry

Microbial genomics has transformed biotechnology and industrial microbiology [ESTABLISHED]:

- **Strain improvement:** comparative genomics identifies beneficial mutations and genes for strain engineering; used in antibiotic production, enzyme production, and biofuel synthesis [ESTABLISHED].
- **Biosynthetic gene cluster discovery:** genome mining (antiSMASH, PRISM) identifies gene clusters for antibiotics, antifungals, and other bioactive compounds [ESTABLISHED].
- **Metabolic pathway engineering:** genomics identifies rate-limiting steps and regulatory bottlenecks; guides metabolic engineering for overproduction [ESTABLISHED].
- **Enzyme discovery:** genomic databases contain millions of uncharacterized enzymes; metagenomics reveals novel biocatalysts for industrial applications [EMERGING].
- **Quality control:** WGS verifies strain identity, detects contamination, and monitors production strains for genetic stability [ESTABLISHED].
- **Probiotic and starter culture selection:** genomics identifies strains with desired traits (pathogen inhibition, flavor production, stress tolerance) [ESTABLISHED].

Genomics is the foundation of modern biotechnology — every engineered strain, every industrial fermentation, and every bioprocess optimization relies on genomic information [ESTABLISHED].

## 13. Genomic Analysis of Microbial Communities

Beyond single genomes, genomics has enabled the study of microbial communities at unprecedented resolution [ESTABLISHED]:

- **Metagenome-assembled genomes (MAGs):** thousands of draft genomes reconstructed from environmental samples; many represent novel phyla and candidate divisions [ESTABLISHED].
- **Single-cell genomics:** amplifying genomes from individual cells links genotype to phenotype in uncultured organisms [ESTABLISHED].
- **Viral and phage genomics:** viromics characterizes viral communities; phage genomics reveals host range and evolution [ESTABLISHED].
- **Strain-level resolution:** with sufficient coverage, metagenomics can resolve strains and track their dynamics over time [EMERGING].
- **Temporal and spatial metagenomics:** longitudinal and spatial sampling reveals community dynamics and biogeography [EMERGING].

Community genomics has revealed that microbial diversity is orders of magnitude greater than previously known, that most microbes are uncultured, and that communities are highly dynamic — transforming our understanding of the microbial world [ESTABLISHED].

## 14. Conclusion and Synthesis

Microbial genomics is the foundation of modern microbiology: sequencing technologies have made genome analysis routine; assembly and annotation provide functional insight; pangenome and comparative genomics reveal the fluidity of microbial genomes; and metagenomics opens the uncultured majority of microbial diversity [ESTABLISHED]. Genomics has transformed taxonomy (GTDB), revealed the pervasive role of HGT, and enabled the discovery of novel pathways, organisms, and biotechnological potential [ESTABLISHED]. It is the substrate for all downstream omics and systems biology (CH058–CH060) [ESTABLISHED].

## Cross-References

- Chapter 56 (Molecular Genetics II; MMC-11-056) — mutation, HGT, mobile elements
- Chapter 58 (Omics; MMC-11-058) — transcriptomics, proteomics, metabolomics
- Chapter 59–60 (Systems Biology; MMC-11-059–060) — modeling and prediction
- Division 23 (Bioinformatics) — sequence analysis methods
- Division 55 (Sequence Analysis) — alignment, assembly, annotation methods
- Division 56 (Omics) — multi-omics integration

## References / Further Reading

- Land M, et al. (2015) *Nucleic Acids Res* 43:D5993 — IMG database
- Parks DH, et al. (2018) *Nat Biotechnol* 36:996 — GTDB
- Chaumeil PA, et al. (2020) *Genome Biol* 21:196 — GTDB-Tk
- Nurk S, et al. (2022) *Nat Biotechnol* 40:1754 — complete microbial genomes
- Hyatt D, et al. (2010) *Nat Methods* 7:461 — Prodigal gene calling
- Buchfink B, et al. (2015) *Nat Methods* 12:59 — DIAMOND alignment
- Kanehisa M, et al. (2019) *Nucleic Acids Res* 47:D462 — KEGG
- Tremblay J, et al. (2021) *Genome Biol* 22:53 — metaSPAdes
- Parks DH, et al. (2017) *Genome Res* 27:724 — CheckM
- Wooley JC, et al. (2010) *Nat Rev Microbiol* 8:158 — MIMARKS standards
