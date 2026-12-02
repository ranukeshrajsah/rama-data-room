---
domain_id: MMC-23-110
title: "Microbial Sequence and Genome Analysis"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-12-15
author_agent: agent-mmc-p22-26
keywords: [sequence alignment, genome assembly, annotation, comparative genomics, phylogenetics, functional annotation, metagenomic classification, strain identification, variant calling, quality control]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/23_MICROBIAL_BIOINFORMATICS/CH110_sequence_and_genome_analysis.md
document_type: chapter
last_reviewed: 2026-12-15
---

# Microbial Sequence and Genome Analysis

## Abstract

Sequence and genome analysis is the computational core of modern microbial genomics. This chapter covers the principal computational tasks: sequence alignment (pairwise and multiple), genome assembly from short and long reads, gene prediction and functional annotation, comparative genomics and pangenome analysis, phylogenetic inference, metagenomic classification and binning, strain-level identification and variant calling, and quality assessment of sequencing data. For each task, the chapter describes the underlying algorithms, widely used tools, input/output formats, typical workflows, limitations, and common pitfalls. Special attention is given to the unique challenges of microbial genomes—AT-rich or GC-rich biases, horizontal gene transfer confounding phylogenetics, repeat regions and mobile elements complicating assembly, and the rapid growth of reference databases. The chapter also addresses the integration of these analyses into clinical diagnostics, outbreak investigation, environmental monitoring, and evolutionary research.

## Keywords

sequence alignment, genome assembly, de novo assembly, annotation, comparative genomics, pangenome, phylogenetics, functional annotation, metagenomic classification, binning, strain identification, variant calling, quality control, BLAST, OrthoMCL

## 1. Sequence Alignment

### 1.1 Pairwise Alignment

Pairwise alignment compares two sequences to identify regions of similarity; the **Needleman–Wunsch** algorithm performs global alignment (end-to-end) and **Smith–Waterman** performs local alignment (best local region), both using dynamic programming with scoring matrices (e.g., BLOSUM for proteins, simple match/mismatch for DNA) [ESTABLISHED]. For speed on large databases, **BLAST** (Basic Local Alignment Search Tool) uses a seed-and-extend heuristic—finding short exact matches (k-mers) and extending them—enabling searches against millions of sequences in seconds [ESTABLISHED]. BLAST variants: BLASTn (nucleotide), BLASTp (protein), BLASTx (translated nucleotide), tBLASTn (protein vs. translated nucleotide) [ESTABLISHED].

**Applications**: identifying homologs, confirming species identity, finding domains and motifs, primer design validation [ESTABLISHED].

**Limitations**: BLAST scores depend on database size and composition; distant homologs may be missed; low-complexity regions cause false positives [ESTABLISHED].

### 1.2 Multiple Sequence Alignment

**ClustalW/Clustal Omega**, **MAFFT**, **MUSCLE**, and **T-Coffee** progressively align sequences using guide trees; **SATé-II** and **Pasta** improve accuracy for divergent sequences [ESTABLISHED]. **Hidden Markov Models (HMMs)** align sequences to profiles, improving sensitivity for divergent families [ESTABLISHED].

**Applications**: phylogenetic inference, conserved motif identification, primer/probe design across strains, protein family analysis [ESTABLISHED].

**Limitations**: alignment accuracy degrades with sequence divergence; gaps and ambiguities affect downstream analyses; computational cost scales with sequence number and length [ESTABLISHED].

## 2. Genome Assembly

### 2.1 Assembly Algorithms

Genome assembly reconstructs complete sequences from overlapping reads:

- **Overlap-layout-consensus (OLC)**: find overlaps between reads, build layout, derive consensus; suited for long reads (PacBio, Nanopore) [ESTABLISHED].
- **De Bruijn graph**: break reads into k-mers, build graph of k-mer overlaps, find paths representing contigs; dominant for short-read Illumina data [ESTABLISHED].

**Common assemblers**:

- **SPAdes**: de Bruijn graph assembler optimized for bacterial genomes; handles uneven coverage and repeats; produces contigs and scaffolds [ESTABLISHED].
- **MEGAHIT**: fast metagenomic assembler for complex communities; memory-efficient [ESTABLISHED].
- **metaSPAdes**: SPAdes variant for metagenomes; bins contigs by coverage and composition [ESTABLISHED].
- **Canu, Flye, Hifiasm**: long-read assemblers for complete genomes and complex repeats [ESTABLISHED].
- **Unicycler**: hybrid assembler combining short and long reads for complete circular genomes [ESTABLISHED].

### 2.2 Assembly Quality

**Contigs**: contiguous sequences without gaps; **scaffolds**: contigs ordered and oriented with gaps (N's) [ESTABLISHED]. **N50**: length of the shortest contig such that 50% of the assembly is in contigs of this length or longer; higher N50 indicates better continuity [ESTABLISHED]. **L50**: number of contigs needed to reach 50% of assembly length [ESTABLISHED].

**Completeness and contamination**: estimated by **CheckM** or **BUSCO** using lineage-specific single-copy marker genes; completeness >90% and contamination <5% are typical targets for high-quality drafts; **MAGs** (metagenome-assembled genomes) often have lower completeness [ESTABLISHED].

**Assembly challenges**: repetitive regions (IS elements, rRNA operons, prophages) cause misassemblies; coverage bias (GC content, amplification bias) creates gaps; strain heterogeneity in metagenomes complicates assembly [ESTABLISHED]. **Misassembly detection**: read mapping back to assembly, k-mer analysis, and comparison to reference genomes [ESTABLISHED].

## 3. Gene Prediction and Functional Annotation

### 3.1 Gene Finding

**Gene prediction** identifies open reading frames (ORFs), start/stop codons, ribosome binding sites, and regulatory elements [ESTABLISHED]. Tools: **Prodigal** (prokaryotic), **GeneMark**, **GLIMMER**, **Bakta**, **PGAP** (NCBI) [ESTABLISHED]. For eukaryotic microbes (yeasts, microalgae), **AUGUSTUS**, **SNAP**, and **Maker** incorporate RNA-seq evidence [ESTABLISHED].

**Non-coding RNA**: tRNA by **tRNAscan-SE**, rRNA by **RNAmmer** or **barrnap**, sRNA and regulatory RNAs by specialized predictors [ESTABLISHED].

### 3.2 Functional Annotation

Annotation assigns function to predicted genes:

- **Homology-based**: BLAST against curated databases (UniProt, NCBI nr, RefSeq); transfer annotations from close relatives [ESTABLISHED].
- **Domain and family analysis**: **Pfam**, **TIGRFAM**, **SUPERFAMILY**, **CDD** (Conserved Domain Database) identify protein domains and families [ESTABLISHED].
- **Signal peptide and transmembrane prediction**: **SignalP**, **TMHMM** for secretion and membrane topology [ESTABLISHED].
- **Pathway annotation**: **KEGG**, **MetaCyc**, **BioCyc** map genes to metabolic pathways [ESTABLISHED].
- **Subsystem annotation**: **RAST** (Rapid Annotation using Subsystem Technology) assigns genes to functional subsystems [ESTABLISHED].
- **COG/eggNOG**: orthologous groups across archaea, bacteria, and eukaryotes [ESTABLISHED].

**Annotation quality** depends on database completeness; novel genes have no homologs; automated annotations require manual curation for important genes [ESTABLISHED]. **Pseudogene detection**: frameshifts, premature stops, and disrupted ORFs distinguish pseudogenes from functional genes [ESTABLISHED].

## 4. Comparative Genomics

### 4.1 Orthologs, Paralogs, and Gene Families

**Orthologs**: genes diverged by speciation; **paralogs**: genes diverged by duplication within a genome [ESTABLISHED]. Tools: **OrthoMCL**, **OrthoFinder**, **Roary** (pangenome), **MCScanX** [ESTABLISHED].

**Pangenome analysis**: the complete gene set of a species or population includes **core genes** (present in all strains), **soft-core** (most strains), **shell** (some strains), and **cloud/dispensable** (rare strains) genes [ESTABLISHED]. Pangenome size reveals species openness: closed pangenomes (e.g., *Mycobacterium tuberculosis* with limited gene flow) vs. open pangenomes (e.g., *E. coli* with extensive accessory gene content) [ESTABLISHED].

### 4.2 Synteny and Rearrangements

**Synteny**: conserved gene order across genomes; indicates recent divergence or functional constraint [ESTABLISHED]. Tools: **MUMmer**, **progressiveMauve**, **LASTZ** detect syntenic blocks and rearrangements [ESTABLISHED]. Rearrangements (inversions, translocations, duplications) shape genome evolution but complicate alignment [ESTABLISHED].

### 4.3 Phylogenomics

**Core genome phylogeny**: align concatenated single-copy orthologs; more robust than 16S rRNA for deep relationships [ESTABLISHED]. **Gene content phylogeny**: presence/absence of gene families; useful when sequence alignment is difficult [ESTABLISHED]. **Phylogenomic databases**: **GTDB-Tk** places genomes in the Genome Taxonomy Database framework; **CheckM** assesses quality [ESTABLISHED].

## 5. Phylogenetic Inference

### 5.1 Methods

- **Distance methods**: neighbor-joining (NJ), UPGMA; fast but assume simple models; sensitive to long-branch attraction [ESTABLISHED].
- **Maximum parsimony**: minimizes evolutionary changes; computationally intensive for large datasets [ESTABLISHED].
- **Maximum likelihood (ML)**: finds tree maximizing probability of observed data given model; **RAxML**, **IQ-TREE**, **FastTree** are standard; models include Jukes–Cantor, K80, HKY, GTR for DNA; LG, WAG, JTT for proteins [ESTABLISHED].
- **Bayesian methods**: **MrBayes**, **BEAST** sample trees from posterior distribution; provide branch support and divergence time estimates; computationally intensive [ESTABLISHED].

### 5.2 Model Selection

**ModelTest-NG**, **jModelTest**, and **PartitionFinder** select substitution models and partitioning schemes; using the wrong model biases tree topology and branch lengths [ESTABLISHED].

### 5.3 Phylogenetic Challenges in Microbiology

**Horizontal gene transfer (HGT)**: genes move between lineages, creating conflicting phylogenetic signals; single-gene trees may not reflect organismal history [ESTABLISHED]. Solutions: use many genes (phylogenomics), identify and exclude mobile elements, use methods robust to HGT [ESTABLISHED].

**Incomplete lineage sorting**: ancestral polymorphism can produce gene trees discordant with species trees; coalescent methods account for this [ESTABLISHED].

**Long-branch attraction**: rapidly evolving lineages may group together artifactually; mitigate with better models or removing fast-evolving sites [ESTABLISHED].

## 6. Metagenomic Classification and Binning

### 6.1 Read Classification

**Marker gene classification**: 16S rRNA amplicon sequencing classifies reads to taxa using reference databases (SILVA, Greengenes, RDP) [ESTABLISHED]. **Kaiju** uses protein markers for faster, more sensitive classification [ESTABLISHED]. **Kraken2/Bracken**: k-mer based classification; very fast but memory-intensive; databases must be comprehensive [ESTABLISHED]. **MetaPhlAn**: marker gene approach for species-level profiling [ESTABLISHED].

### 6.2 Metagenome Assembly and Binning

**Assembly**: MEGAHIT, metaSPAdes assemble reads into contigs [ESTABLISHED]. **Binning** groups contigs into MAGs by:

- **Composition**: tetranucleotide frequency, GC content [ESTABLISHED].
- **Coverage**: contigs from the same organism have similar abundance across samples [ESTABLISHED].
- **Tools**: **MetaBAT2**, **MaxBin2**, **CONCOCT**, **VAMB** [ESTABLISHED].

**MAG quality**: CheckM completeness/contamination; high-quality MAGs (>90% complete, <5% contamination) approach isolate genome quality [ESTABLISHED]. **Dereplication**: tools like **dRep** cluster redundant MAGs across samples [ESTABLISHED].

**Challenges**: strain heterogeneity creates fragmented bins; closely related species may bin together; novel lineages lack reference genomes [ESTABLISHED].

## 7. Strain Identification and Variant Calling

### 7.1 Strain Typing

**MLST (Multi-Locus Sequence Typing)**: sequences 7 housekeeping genes; allelic profiles define sequence types (STs); standard for epidemiology of *S. aureus*, *E. coli*, *S. pneumoniae*, *N. meningitidis* [ESTABLISHED].

**cgMLST (core genome MLST)**: thousands of core genes provide higher resolution for outbreak investigation [ESTABLISHED].

**WGS-based typing**: whole-genome sequencing enables SNP-level resolution; tools: **Snippy**, **Parsnp**, **kSNP** [ESTABLISHED].

### 7.2 Variant Calling

**SNP/indel detection**: align reads to reference; **GATK**, **FreeBayes**, **bcftools** call variants; quality filters remove artifacts [ESTABLISHED]. **Structural variants**: insertions, deletions, inversions, translocations detected by **LUMPY**, **Manta**, **Sniffles** (long reads) [ESTABLISHED].

**Antimicrobial resistance prediction**: tools like **AMRFinderPlus**, **ResFinder**, **CARD** detect resistance genes and mutations; **point mutation detection** for specific resistance mechanisms (e.g., *rpoB* for rifampicin, *gyrA* for fluoroquinolones) [ESTABLISHED].

## 8. Quality Control and Best Practices

**Raw data QC**: **FastQC**, **MultiQC** assess read quality, adapter contamination, duplication rates [ESTABLISHED]. **Trimming**: **Trimmomatic**, **fastp** remove low-quality bases and adapters [ESTABLISHED].

**Contamination detection**: **Kraken2**, **BlobTools** identify non-target sequences (host, vector, reagent contaminants); critical for low-biomass samples [ESTABLISHED].

**Reproducibility**: version control for software, containerization (Docker/Singularity) for pipelines, workflow managers (Snakemake, Nextflow, Galaxy) for reproducible analyses [ESTABLISHED]. **Data deposition**: raw reads to SRA/ENA, assemblies to GenBank/ENA, annotations to appropriate databases [ESTABLISHED].

## 9. Workflow Integration and Practical Considerations

### 9.1 From Raw Data to Biological Insight

A typical microbial genomics workflow proceeds through sequential stages: raw sequencing data → quality control → trimming → assembly or read classification → annotation → comparative analysis → interpretation [ESTABLISHED]. Each stage has specific tools and pitfalls; errors propagate downstream, so quality control at each step is critical [ESTABLISHED].

**De novo assembly workflow**: reads → QC (FastQC) → trimming (fastp/Trimmomatic) → assembly (SPAdes for short reads, Flye for long reads) → quality assessment (CheckM, BUSCO, QUAST) → annotation (Prokka, Bakta, PGAP) → comparative analysis (Roary, IQ-TREE) [ESTABLISHED].

**Reference-based workflow**: reads → QC → alignment to reference (BWA, Bowtie2) → variant calling (GATK, FreeBayes) → annotation → phylogenetics [ESTABLISHED].

**Metagenomic workflow**: reads → QC → host removal → assembly (MEGAHIT, metaSPAdes) → binning (MetaBAT2, MaxBin2) → MAG QC (CheckM) → annotation → taxonomic/functional analysis [ESTABLISHED].

### 9.2 Computational Resources

Microbial genomics requires substantial computational resources: bacterial genome assembly needs ~10–100 GB RAM; metagenomic assembly of complex communities may need >500 GB; phylogenomic analyses of thousands of genomes require high-performance computing clusters [ESTABLISHED]. Cloud computing (AWS, Google Cloud) and workflow managers (Nextflow, Snakemake, Galaxy) enable scalable, reproducible analyses [ESTABLISHED].

**Data storage**: raw sequencing data generates terabytes; compressed FASTQ files, BAM alignments, and VCF variants require careful management; public repositories (SRA, ENA) provide free storage for published data [ESTABLISHED].

### 9.3 Common Pitfalls

**Reference bias**: analyses depend on reference databases; novel organisms or sequences may be missed or misclassified [ESTABLISHED]. **Assembly errors**: misassemblies in repetitive regions; chimeric contigs in metagenomes; validate with read mapping and k-mer analysis [ESTABLISHED]. **Annotation errors**: automated annotation may misassign functions; manual curation needed for important genes [ESTABLISHED]. **Phylogenetic artifacts**: long-branch attraction, incomplete lineage sorting, HGT can distort trees; use appropriate models and methods [ESTABLISHED].

## 10. Specialized Analyses and Applications

### 10.1 Antimicrobial Resistance Genomics

WGS-based resistance prediction detects resistance genes and mutations; tools include **AMRFinderPlus**, **ResFinder**, **CARD**, **PointFinder** [ESTABLISHED]. **Applications**: predict phenotype from genotype; detect novel resistance mechanisms; track resistance spread (Chapter 114); guide therapy [ESTABLISHED]. **Limitations**: genotype-phenotype discordance; heteroresistance (subpopulations with different resistance); novel mechanisms not in databases [ESTABLISHED].

### 10.2 Virulence Genomics

Detection of virulence factors: **VFDB** (Virulence Factor Database), **VFDB** annotations; tools like **VibrioBase**, **PathogenFinder** [ESTABLISHED]. **Applications**: identify pathogenic potential; distinguish pathogenic from commensal strains; epidemiological tracking [ESTABLISHED]. **Challenges**: virulence is context-dependent; gene presence ≠ expression; horizontal gene transfer complicates phylogeny [ESTABLISHED].

### 10.3 Plasmid and Mobile Element Analysis

**Plasmid detection**: **PlasmidFinder**, **MOB-suite** identify plasmid contigs, replicons, and mobility genes [ESTABLISHED]. **Conjugative element detection**: ICEberg, CONJscan [ESTABLISHED]. **Applications**: track resistance plasmids, understand HGT dynamics [ESTABLISHED].

### 10.4 CRISPR and Genome Editing Analysis

**CRISPR detection**: CRISPRCasFinder, PILER-CRISPR identify CRISPR arrays and cas genes [ESTABLISHED]. **Spacer analysis**: spacer sequences reveal phage exposure history; epidemiological tracking [ESTABLISHED]. **Applications**: understand bacterial immune systems, phage-host dynamics [ESTABLISHED].

## 11. Databases and Resources

### 11.1 Sequence Databases

**GenBank/ENA/DDBJ**: primary sequence repositories; INSDC collaboration ensures synchronization [ESTABLISHED]. **RefSeq**: curated reference sequences with annotation [ESTABLISHED]. **UniProt**: protein sequences and functional annotation [ESTABLISHED]. **PDB**: protein structures [ESTABLISHED].

### 11.2 Taxonomic and Functional Databases

**GTDB** (Genome Taxonomy Database): standardized bacterial/archaeal taxonomy [ESTABLISHED]. **ICTV**: virus classification [ESTABLISHED]. **LPSN**: prokaryotic nomenclature [ESTABLISHED]. **KEGG/MetaCyc**: metabolic pathways [ESTABLISHED]. **CARD**: antibiotic resistance genes [ESTABLISHED]. **VFDB**: virulence factors [ESTABLISHED].

### 11.3 Specialized Resources

**BacDive**: bacterial strain information; **IMG/M**: integrated microbial genomes; **PATRIC/BV-BRC**: bacterial bioinformatics resource center; **MicroScope**: microbial genome annotation platform [ESTABLISHED].

## 12. Emerging Methods and Future Directions

### 12.1 Long-Read and Hybrid Assembly

Long-read sequencing (PacBio HiFi, Oxford Nanopore) produces reads >10 kb that resolve repetitive regions, plasmids, and complete genomes in single contigs [ESTABLISHED]. Hybrid assembly combining short and long reads (e.g., Unicycler) produces complete circular genomes for bacteria [ESTABLISHED]. Costs are declining; long-read metagenomics increasingly used for complex communities [EMERGING].

### 12.2 Pangenome and Population Genomics

Pangenome analysis (Roary, Panaroo) catalogs core and accessory genes across strains; reveals species openness and gene flow [ESTABLISHED]. Population genomics (PopGenome, PopPUNK) analyzes within-species diversity, recombination, and selection [ESTABLISHED]. Applications: vaccine strain selection, outbreak tracking, understanding species boundaries [ESTABLISHED].

### 12.3 AI-Assisted Genomics

Machine learning applied to: gene function prediction (DeepGO, InterProScan), variant effect prediction, phylogenetic inference, and genome annotation [EMERGING]. Foundation models trained on genomic data (e.g., Evo, Nucleotide Transformer) show promise for predicting regulatory elements and variant effects [EMERGING]. Challenges: interpretability, training data requirements, validation [EMERGING].

## 13. Worked Example: From Raw Reads to an Annotated Genome

### 13.1 Scenario

A pure bacterial isolate is sequenced on an Illumina platform to ~100× coverage, and the goal is species identification, quality assessment, and functional annotation [ESTABLISHED]. This example walks the standard pipeline while highlighting decision points where errors propagate into biological conclusions [ESTABLISHED].

### 13.2 Quality Control and Preprocessing

Raw reads are first evaluated with **FastQC** for per-base quality scores, adapter content, GC bias, and duplication levels [ESTABLISHED]. Trimmomatic or fastp removes adapter sequences and low-quality bases (typically trimming to Phred Q ≥ 20–30); read pairs where both mates survive are retained for paired-end assembly [ESTABLISHED]. Coverage uniformity matters: extreme GC-bias or coverage collapse can indicate library or organism-specific problems (e.g., hard-to-sequence regions, contaminating host DNA) that persist through downstream steps [ESTABLISHED]. For isolates with potential host contamination (e.g., clinical samples), **Kraken2** classification of reads against a reference database screens for unexpected taxa before assembly [ESTABLISHED].

### 13.3 Assembly Strategy Selection

For bacterial genomes, **de Bruijn graph assemblers** such as SPAdes are the default; SPAdes offers multiple k-mer sizes and careful error correction suited to isolate genomes [ESTABLISHED]. For isolates with large repeats or plasmids, hybrid assembly combining short Illumina reads with long reads (PacBio HiFi or Oxford Nanopore) produces complete circular chromosomes—essential when plasmid content or repeat regions carry biological meaning such as resistance genes or pathogenicity islands (Chapter 115) [ESTABLISHED]. Metagenomic samples cannot use isolate assemblers directly; they require specialized tools covered in Section 6 [ESTABLISHED].

### 13.4 Assembly Quality Assessment

Three complementary metrics judge assembly quality [ESTABLISHED]:

- **Contiguity**: N50 (the length at which half the assembly is contained in contigs of that length or longer) and number of contigs; a good isolate assembly typically has N50 > 100 kb with few contigs, though repeat-rich genomes may legitimately fragment [ESTABLISHED].
- **Completeness and contamination**: **CheckM** estimates completeness and contamination by comparing single-copy marker genes to expected lineage-specific sets; >95% completeness and <5% contamination are common publication thresholds for MAGs, and similar logic applies to isolates [ESTABLISHED].
- **Read mapping**: Mapping reads back to the assembly (e.g., with Bowtie2 or BWA) and checking mapping rate and coverage depth reveals misassemblies and regions missed by the assembler [ESTABLISHED].

A discrepancy between CheckM estimates and read-mapping coverage often signals contamination or strain heterogeneity rather than assembly failure—worth investigating before interpretation [ESTABLISHED].

### 13.5 Annotation and Taxonomic Placement

Functional annotation proceeds through gene prediction (Prokka, Bakta, or NCBI PGAP for public deposition) followed by homology-based assignment against databases such as UniProt, Pfam, and COG [ESTABLISHED]. Taxonomic identity is established by average nucleotide identity (ANI; Section 7): an ANI ≥ 95–96% to a type strain supports species-level assignment under current genomic taxonomy standards [ESTABLISHED]. Phylogenetic placement uses core-genome SNPs or concatenated single-copy orthologs (Section 5), ideally with type-strain genomes included as anchors [ESTABLISHED].

### 13.6 Common Pitfalls

- **Chimeric contigs**: misassemblies joining distant genomic regions can fabricate fusion genes; read-depth anomalies and long-read validation catch most cases [ESTABLISHED].
- **Annotation overreach**: transferring function from distant homologs propagates error; evidence codes and identity thresholds should be reported [ESTABLISHED].
- **Ignoring plasmids and mobile elements**: small circular contigs may be plasmids; tools such as PlasmidFinder and cBar distinguish them from chromosomal fragments, which matters for resistance and virulence interpretation [ESTABLISHED].
- **Assembly as ground truth**: the assembly is a model of the genome; graph-based inspection (e.g., Bandage visualization of assembly graphs) exposes ambiguities that linear FASTA files hide [EMERGING].

### 13.7 From Genome to Biological Question

The final step connects sequence to phenotype: comparative genomics against related strains (Section 4) identifies unique genes or deletions; pangenome analysis places the isolate within species diversity; and targeted analyses (resistance gene detection, biosynthetic cluster mining) answer applied questions [ESTABLISHED]. Throughout, version control of software and parameters—and deposition of raw reads plus assembly in public archives—ensure reproducibility (Chapter 112) [ESTABLISHED].

## 14. Pangenome and Phylogenomic Analysis: Practical Workflow

### 14.1 When Pangenome Analysis Is the Right Tool

Single-genome analysis answers "what genes does this organism have"; pangenome analysis answers "how does gene content vary across a population" (Section 4) [ESTABLISHED]. Pangenome analysis is essential for: tracking virulence and resistance gene acquisition across strains (Chapter 115), identifying lineage-specific adaptations, defining species boundaries under genomic taxonomy, and discovering novel biosynthetic gene clusters distributed across strains rather than within any single genome [ESTABLISHED].

### 14.2 Constructing a Pangenome

The workflow proceeds through several stages [ESTABLISHED]:

1. **Genome collection**: Assemble genomes for a defined set of strains—typically type strains plus representative isolates; sampling strategy determines whether the pangenome is "open" (new genes keep appearing with more genomes) or "closed" (gene pool saturates) [ESTABLISHED].
2. **Annotation consistency**: Gene calling must be standardized across genomes; inconsistent annotation produces artificial pangenome inflation [ESTABLISHED]. Tools like Roary, Panaroo, and PPanGGOLiN cluster orthologous genes into core (present in all), soft-core (most), shell (some), and cloud (rare) fractions [ESTABLISHED].
3. **Phylogenomic backbone**: A species tree is built from concatenated single-copy core genes or core-genome SNPs; this backbone organizes pangenome visualization and tests whether gene-content clustering matches phylogenetic clustering [ESTABLISHED].

### 14.3 Interpreting Pangenome Structure

The **pangenome size curve**—total genes versus number of genomes—reveals evolutionary strategy [ESTABLISHED]. Open pangenomes (e.g., *E. coli*, *Streptococcus pneumoniae*) continuously acquire new genes, typically via horizontal gene transfer, and correlate with ecological flexibility and pathogenic potential [ESTABLISHED]. Closed pangenomes (e.g., many host-restricted symbionts) have stable gene content reflecting specialized niches [ESTABLISHED]. Within the pangenome, **accessory genes** often encode functions under positive selection—antibiotic resistance, virulence factors, niche-specific metabolism—while **core genes** encode essential housekeeping functions under purifying selection [ESTABLISHED]. The ratio of core to accessory genes is itself a taxonomic and ecological indicator [ESTABLISHED].

### 14.4 Worked Example: Pangenome of a Clinical Pathogen

Consider a pangenome analysis of 50 *Klebsiella pneumoniae* isolates from a hospital surveillance collection (Section 4; Chapter 115) [ESTABLISHED]. After assembly and annotation, clustering yields ~4,500 core genes, ~3,000 accessory genes, and ~1,000 cloud genes [ESTABLISHED]. Phylogenomic analysis identifies three major clades corresponding to sequence types ST258 (carbapenem-resistant), ST11, and susceptible lineages [ESTABLISHED]. Accessory gene analysis reveals that carbapenemase genes (*bla*KPC, *bla*NDM) are confined to specific clades and are carried on plasmids, while porin mutations appear convergently across clades—demonstrating that resistance arises through both clonal spread and independent evolution (Chapter 115) [ESTABLISHED]. The pangenome thus distinguishes **clonal dissemination** (same resistance element spreading within a lineage) from **convergent evolution** (independent acquisition of similar phenotypes), which have different epidemiological implications (Chapter 114) [ESTABLISHED].

### 14.5 Phylogenomic Pitfalls

- **Recombination**: Horizontal gene transfer violates the assumption of vertical inheritance; phylogenies built on recombinant genes mislead. Tools such as Gubbins or ClonalFrame identify and mask recombinant regions before tree building [ESTABLISHED].
- **Incomplete lineage sorting and hybridization**: In closely related species, gene trees may not match species trees; concatenated analyses can produce misleading resolution [ESTABLISHED].
- **Annotation artifacts**: Fragmented assemblies or inconsistent gene calling inflate accessory gene counts; assembly quality (Section 2) directly affects pangenome reliability [ESTABLISHED].
- **Sampling bias**: Pangenomes reflect sampled diversity; conclusions about "open" versus "closed" depend on sampling depth and breadth [ESTABLISHED].

### 14.6 Linking Pangenome to Function

The biological payoff comes from associating gene content with phenotype: genome-wide association studies (GWAS) on bacterial collections link accessory genes to traits like antibiotic resistance, host range, or environmental tolerance (Section 4) [ESTABLISHED]. However, bacterial GWAS faces challenges—population structure confounds associations, and linkage disequilibrium decays rapidly; careful phylogenetic correction (e.g., using phylogeny as a covariate) is essential [ESTABLISHED]. Pangenome analysis is most powerful when combined with phenotypic metadata and ecological context (Chapter 112) [ESTABLISHED].

## 15. Conclusion / Synthesis

Sequence and genome analysis transforms raw sequencing data into biological knowledge. Alignment identifies similarity; assembly reconstructs genomes; annotation assigns function; comparative genomics reveals evolution; phylogenetics infers relationships; metagenomic tools characterize communities; and variant calling detects differences. Each step has specific tools, limitations, and pitfalls. The rapid growth of reference databases and algorithmic improvements continues to expand what is possible, but careful quality control and awareness of microbial genome complexity remain essential. These methods underpin clinical diagnostics, outbreak investigation, environmental monitoring, and evolutionary research.

## Cross-References

- Chapter 108 (Molecular and Biochemical Methods; MMC-22-108) — experimental generation of sequencing data
- Chapter 109 (Experimental Design and Statistics; MMC-22-109) — statistical methods for genomic data
- Chapter 111 (Metagenomics; MMC-23-111) — community-level sequence analysis
- Chapter 112 (Omics and Computational Microbiology; MMC-23-112) — multi-omics integration
- Chapter 114 (Molecular Epidemiology; MMC-24-114) — genomic epidemiology applications
- Chapter 57 (Microbial Genomics I; MMC-11-057) — genomic concepts and databases
- Chapter 58 (Microbial Omics; MMC-11-058) — multi-omics data types

## References / Further Reading

- Altschul, S.F. et al. "Gapped BLAST and PSI-BLAST: a new generation of protein database search programs." *Nucleic Acids Res.* 25: 3389–3402, 1997.
- Bankevich, A. et al. "SPAdes: a new genome assembly algorithm and its applications to single-cell sequencing." *J. Comput. Biol.* 19: 455–477, 2012.
- Parks, D.H. et al. "A standardized bacterial taxonomy based on genome phylogeny substantially revises the tree of life." *Nat. Biotechnol.* 36: 996–1004, 2018.
- Chaumeil, P.-A., Mussig, A.J., Hugenholtz, P., Parks, D.H. "GTDB-Tk: a toolkit to classify genomes with the Genome Taxonomy Database." *Bioinformatics* 36: 1925–1927, 2019.
- Wood, D.E., Lu, J., Langmead, B. "Improved metagenomic analysis with Kraken 2." *Genome Biol.* 20: 257, 2019.
- Ondov, B.D. et al. "Mugwump: a fast, high-throughput approach for clustering and visualizing huge datasets." *bioRxiv* 2020.
- Stamatakis, A. "RAxML version 8: a tool for phylogenetic analysis and post-analysis of large phylogenies." *Bioinformatics* 30: 1312–1313, 2014.
- Nguyen, L.-T. et al. "IQ-TREE: a fast and effective stochastic algorithm for estimating maximum-likelihood phylogenies." *Mol. Biol. Evol.* 32: 268–274, 2015.
- Aziz, R.K. et al. "The RAST Server: rapid annotations using subsystems technology." *BMC Genomics* 9: 75, 2008.
- Parks, D.H. et al. "CheckM: assessing the quality of microbial genomes recovered from isolates, single cells, and metagenomes." *Genome Res.* 25: 1043–1055, 2015.
