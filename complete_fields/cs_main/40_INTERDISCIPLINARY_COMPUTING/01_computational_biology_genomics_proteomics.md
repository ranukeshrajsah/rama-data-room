---
id: idc-001
title: "Computational Biology, Genomics, and Proteomics"
domain: "Interdisciplinary Computing"
subdomain: "Life Sciences"
abstract: "Computational methods for biology: genome sequencing and assembly, variant calling, transcriptomics, proteomics, structural bioinformatics, and the algorithms that enable modern biological research."
keywords: ["computational biology", "genomics", "proteomics", "genome assembly", "variant calling", "transcriptomics", "structural bioinformatics", "BLAST"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Mount, 'Bioinformatics: Sequence and Genome Analysis' (2004)."
  - "Compeau & Pevzner, 'Bioinformatics Algorithms' (2015)."
  - "Altschul et al., 'BLAST' (1990)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["idc-002", "idc-003", "idc-009"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/40_INTERDISCIPLINARY_COMPUTING/01_computational_biology_genomics_proteomics.md
document_type: document
last_reviewed: 2026-11-25
---

# Computational Biology, Genomics, and Proteomics

## 1. Genome Sequencing and Assembly

### 1.1 Sequencing Technologies

- **Sanger**: First-generation, ~1000 bp reads.
- **Illumina**: Second-generation, short reads (~150 bp).
- **PacBio**: Third-generation, long reads (~10–50 kb).
- **Oxford Nanopore**: Long reads (~100 kb), real-time.

### 1.2 Genome Assembly

- **Overlap-layout-consensus**: Traditional assembly.
- **De Bruijn graphs**: Modern assembly for short reads.
- **Hybrid**: Combine short and long reads.

Challenges: Repetitive regions, heterozygosity, sequencing errors.

## 2. Variant Calling

### 2.1 SNP Detection

- **Alignment**: Map reads to reference.
- **Variant calling**: Identify differences.
- **Tools**: GATK, FreeBayes, DeepVariant.

### 2.2 Structural Variants

- **Insertions/deletions**: Indels.
- **Copy number**: CNVs.
- **Rearrangements**: Translocations.

## 3. Transcriptomics

### 3.1 RNA-Seq

- **Alignment**: Map reads to genome/transcriptome.
- **Quantification**: Count reads per gene.
- **Differential expression**: Compare conditions.

### 3.2 Alternative Splicing

- **Isoform detection**: Identify splice variants.
- **Quantification**: Isoform abundance.

## 4. Proteomics

### 4.1 Mass Spectrometry

- **Peptide identification**: Match spectra to peptides.
- **Protein quantification**: Abundance estimation.
- **Post-translational modifications**: PTMs.

### 4.2 Tools

- **Mascot, SEQUEST**: Database search.
- **MaxQuant**: Quantification.
- **Skyline**: Targeted analysis.

## 5. Structural Bioinformatics

### 5.1 Protein Structure Prediction

- **Homology modeling**: Template-based.
- **Ab initio**: De novo prediction.
- **AlphaFold**: Deep learning revolution.

### 5.2 Protein-Ligand Docking

- **Virtual screening**: Dock molecules to targets.
- **Scoring functions**: Binding affinity prediction.

## 6. Sequence Analysis

### 6.1 Alignment

- **BLAST**: Fast local alignment.
- **HMMER**: Profile hidden Markov models.
- **Bowtie2, BWA**: Read alignment.

### 6.2 Phylogenetics

- **Multiple sequence alignment**: Clustal, MAFFT.
- **Tree construction**: Neighbor-joining, maximum likelihood.
- **Molecular clocks**: Divergence time estimation.

## 7. Databases

- **GenBank**: Nucleotide sequences.
- **UniProt**: Protein sequences.
- **PDB**: Protein structures.
- **Ensembl**: Genome annotation.
- **TCGA**: Cancer genomics.

## 8. Machine Learning Applications

- **Variant calling**: DeepVariant.
- **Protein folding**: AlphaFold.
- **Drug discovery**: ML-based screening.
- **Single-cell**: Cell type classification.

## 9. Challenges

- **Big data**: Massive sequencing datasets.
- **Repetitive regions**: Assembly challenges.
- **Heterogeneity**: Tumor heterogeneity, cell populations.
- **Integration**: Multi-omics data integration.

## 10. Summary

Computational biology enables genome sequencing, assembly, variant calling, transcriptomics, proteomics, and structural bioinformatics. Machine learning has revolutionized protein structure prediction (AlphaFold) and variant calling. Databases like GenBank, UniProt, and PDB provide essential resources. Challenges include big data, repetitive regions, heterogeneity, and data integration. Computational biology continues to drive discoveries in medicine, agriculture, and basic science.

## 11. Sequencing Chemistry and Read Structure

### 11.1 Illumina SBS Cycle

Illumina sequencing-by-synthesis proceeds in repeated cycles. Each cycle consists of (i) addition of a single fluorescently labeled dNTP, (ii) imaging of incorporated bases, (iii) cleavage of the fluorescent label and 3'-blocking group. Because each base has a distinct fluorophore, one image per cycle identifies the base at every cluster simultaneously. Error rates for a single base call are typically on the order of 0.1–1%; errors accumulate along the read because phasing/pre-phasing (molecules out of sync) grows with cycle number. This is why typical read lengths are ~150–300 bp: beyond that, signal quality degrades.

Quality scores follow the Phred convention: a quality value $Q$ corresponds to an error probability $P_{err} = 10^{-Q/10}$. A read with average $Q=30$ implies roughly one error in 1,000 bases.

### 11.2 PacBio and Nanopore Error Profiles

Third-generation platforms trade throughput for read length. PacBio HiFi reads achieve ~99.9% accuracy by circular consensus sequencing (CCS): the same molecule is sequenced multiple times in a circular template, and consensus calling suppresses random errors. Oxford Nanopore reads are longer but noisier (~90–99% raw accuracy), though recent chemistry and basecallers have narrowed the gap. In assembly pipelines, these platforms are usually used together or complemented with Illumina polishing because their error models differ — a worked rule of thumb is to polish a long-read assembly with short reads whenever homopolymer accuracy is critical.

## 12. Assembly Algorithms in Detail

### 12.1 De Bruijn Graph Construction

For a read set and chosen $k$-mer size $k$, the de Bruijn graph has a node for every distinct $k$-mer and a directed edge $u \to v$ whenever the suffix of length $k-1$ of $u$ equals the prefix of length $k-1$ of $v$ (i.e., the $k$-mers overlap by $k-1$ bases). A genome walk that reproduces every observed $k$-mer corresponds to an Eulerian path/circuit. Assembly reduces to finding such a path and then simplifying the graph: unitigs (maximal non-branching paths) are condensed into contigs, and coverage information helps distinguish true sequence from sequencing artifacts.

**Worked example.** Consider reads `ACGTACGT` and `CGTACGTA` with $k=4$. The distinct 4-mers are ACGT, CGTA, GTAC, TACG, ACGT (dup), CGTA (dup), GTAC (dup), ACGT... The edges connect ACGT→CGTA→GTAC→TACG→ACGT, forming a single cyclic unitig — the underlying circular sequence. With real genomes, repeats create high-degree nodes ("bubbles" for SNPs, tangled loops for repeats), which is why assemblers use coverage, paired-end links, and long reads to resolve them.

### 12.2 Overlap-Layout-Consensus

The classical OLC approach (used by assemblers like Celera) computes all pairwise overlaps above a threshold (typically using minimizers or $k$-mer anchors for speed), builds a string graph, and derives contigs from paths. Its cost is $O(n^2)$ in naive form but the overlap graph is sparse in practice. OLC remains competitive for small genomes and for hybrid pipelines where long reads make overlap computation tractable.

### 12.3 Repeats and Why They Break Assembly

A repeat longer than the read length produces a graph region with insufficient information to determine copy number or placement. If a repeat occurs $m$ times and reads are shorter than the repeat, the de Bruijn graph contains a structure whose Eulerian paths are ambiguous. Resolution strategies: (i) paired-end reads whose insert size spans the repeat; (ii) long reads; (iii) Hi-C or optical mapping data that provide long-range links; (iv) reference-guided scaffolding when a close reference exists.

## 13. Read Alignment and Indexing

### 13.1 BWT and FM-Index

Modern aligners (BWA, Bowtie2) index the reference with the Burrows–Wheeler Transform (BWT). The BWT is a reversible permutation of the text produced by sorting all cyclic rotations; it clusters similar contexts together and compresses well. Combined with the suffix array and rank/select data structures (the FM-index), exact substring search takes $O(m)$ time after $O(n)$ preprocessing for pattern length $m$, versus scanning the whole genome. This is what makes mapping billions of short reads against a 3 Gb reference practical.

### 13.2 Alignment Scoring and Seeding

Seed-and-extend aligners first find exact or near-exact seed matches (e.g., maximal exact matches via the FM-index), then extend each seed with a Smith–Waterman-style dynamic program using a scoring matrix (e.g., match $+2$, mismatch $-1$, gap open $-11$, gap extend $-1$ for BWA-MEM defaults). The result is a base-level alignment used downstream by variant callers.

## 14. Variant Calling: A Probabilistic View

### 14.1 The Bayesian Framework

A variant caller evaluates, at each genomic position, competing hypotheses: homozygous reference, heterozygous alternate, homozygous alternate. Given aligned reads with base qualities, the likelihood of the observed read pileup under each genotype is computed assuming an error model (typically a mixture of substitution, indel, and mapping-error components). A prior on allele frequency (often derived from population databases such as gnomAD) is multiplied in, and posterior probabilities are compared. GATK's HaplotypeCaller additionally performs local realignment and active-region assembly, jointly genotyping all variants in a region.

### 14.2 Sensitivity vs. Precision Trade-off

Variant calling is a classification problem with asymmetric costs: missing a true pathogenic variant is worse than reporting a false one, but false positives waste clinical follow-up. The standard trade-off is controlled by Phred-scaled quality thresholds ($QUAL$) and genotype quality ($GQ$). DeepVariant reframes the task as image classification: aligned reads are rendered into a "pileup image" and a CNN classifies genotype states — an example of representation learning replacing hand-engineered features.

### 14.3 Structural Variants

SVs (insertions >50 bp, deletions, inversions, translocations, CNVs) cannot be found by simple pileup because they span many bases. Evidence types: split reads (a read spanning the breakpoint aligns in two pieces), discordant pairs (insert size or orientation inconsistent with the reference), depth-of-coverage changes (CNVs), and assembly-based approaches (SvABA, Sniffles for long reads). Calling SVs remains harder than SNVs because breakpoints often fall in repetitive sequence.

## 15. Transcriptomics Mathematics

### 15.1 Count-Based Differential Expression

For gene $g$ in sample $s$, let $K_{gs}$ be the read count. A standard model is $K_{gs} \sim \text{NegativeBinomial}(\mu_{gs}, \alpha_g)$ where $\mu_{gs} = s_s \cdot q_{gs}$, $s_s$ is a size factor (library size normalization, e.g., DESeq2's median-of-ratios or TMM in edgeR), and $q_{gs}$ encodes condition effects via a GLM such as $\log q_{gs} = \beta_0 + \beta_1 x_s$. The negative binomial absorbs overdispersion relative to Poisson, which is essential because biological replicates vary more than Poisson sampling alone predicts. Significance is assessed by likelihood-ratio tests with multiple-testing correction (Benjamini–Hochberg FDR).

### 15.2 Alignment-Free Quantification

Pseudoalignment tools (kallisto, salmon) skip base-level alignment: reads are hashed to $k$-mers and matched against a transcriptome $k$-mer index, then transcript abundances are estimated by EM to resolve multi-mapping reads. This is orders of magnitude faster and, for well-annotated genomes, statistically nearly equivalent to alignment-based pipelines.

## 16. Mass Spectrometry Proteomics

### 16.1 Tandem MS and Database Search

In bottom-up proteomics, proteins are digested (typically trypsin) into peptides, ionized, and fragmented in a tandem mass spectrometer. The instrument records MS1 (precursor $m/z$ and intensity) and MS2/MSn spectra (fragment ions). Database search engines (Mascot, SEQUEST, Andromeda in MaxQuant) enumerate theoretical peptides from a protein database, predict fragment spectra, and score observed versus theoretical spectra — SEQUEST's cross-correlation score and Mascot's ions score are classic examples. False discovery is controlled by target-decoy searching: a shuffled/decoy database estimates the FDR of accepted peptide-spectrum matches.

### 16.2 Quantification

Label-free quantification compares extracted ion chromatograms (XIC) across runs; isobaric tags (TMT, iTRAQ) multiplex samples in one run using reporter ions; SILAC uses metabolic isotope labeling. MaxQuant's LFQ algorithm performs delayed normalization and match-between-runs to recover missing values — a practical solution to the "missing not at random" problem in proteomics.

## 17. Alignment and Similarity: Formal Foundation

### 17.1 Dynamic Programming for Global Alignment

For sequences $x$ (length $n$) and $y$ (length $m$), the Needleman–Wunsch recurrence is

$$D(i,j) = \max\begin{cases} D(i-1,j-1) + s(x_i, y_j) \\ D(i-1,j) - \delta_{gap} \\ D(i,j-1) - \delta_{gap} \end{cases}$$

with $D(0,j) = -j\delta_{gap}$, $D(i,0) = -i\delta_{gap}$, and answer $D(n,m)$. Smith–Waterman drops the boundary penalty so that local alignments can start anywhere ($D(i,j)=0$ when all options are negative). Both run in $O(nm)$ time and space (space reducible to $O(\min(n,m))$ by storing only two rows during fill and recomputing for traceback).

### 17.2 BLAST Heuristic

BLAST does not compute optimal alignments; it is a seeded heuristic: find high-scoring segment pairs (HSPs) via a seed word index, extend ungapped hits in both directions, then chain HSPs. The statistical theory behind BLAST's E-values comes from Karlin–Altschul theory: for ungapped local alignments with scoring parameters $(K, \lambda)$, the expected number of HSPs scoring at least $S$ in a database of total length $N$ is approximately $E = K m n e^{-\lambda S}$. This is why BLAST output is interpreted via E-value (expected false hits) rather than raw score.

## 18. Phylogenetic Inference

### 18.1 Distance Methods

Neighbor-joining (Saitou–Nei) builds a tree by iteratively joining the pair of taxa minimizing a corrected distance $Q(i,j) = (n-2)d_{ij} - \sum_k d_{ik} - \sum_k d_{jk}$. It is consistent under mild conditions and runs in $O(n^3)$ or better. It assumes a molecular-clock-like additivity and works well when substitution rates are roughly homogeneous.

### 18.2 Maximum Likelihood and Parsimony

Maximum likelihood phylogenetics maximizes $P(\text{alignment} \mid \text{tree}, \text{model})$ over tree topology and branch lengths. The model is typically a substitution matrix (e.g., HKY85: transition/transversion bias plus base frequencies; GTR: fully general 4-state model). Parsimony instead minimizes the total number of substitutions; it is fast but statistically inconsistent when rates are high (Felsenstein's zone). Modern practice: build with a fast method, refine with ML (RAxML, IQ-TREE), assess node support with bootstrap or ultrafast bootstrap replicates.

### 18.3 Molecular Clocks

If substitutions accumulate at a roughly constant rate $r$ per site per year, divergence time $t \approx d/(2r)$ for two taxa separated by distance $d$ on a tree. Calibrations come from fossils or known events (e.g., viral sampling dates enable tip-dating in BEAST). Clock models range from strict to relaxed (uncorrelated lognormal) to accommodate rate variation among lineages.

## 19. A Worked Pipeline: From Reads to Variant

1. **Quality control**: FastQC/MultiQC flag adapter contamination, low-quality tails, duplication levels.
2. **Trimming**: Trimmomatic/fastp remove adapters and bases below $Q=20$.
3. **Alignment**: BWA-MEM maps reads to GRCh38; duplicates marked with Picard.
4. **Recalibration**: GATK BaseRecalibrator corrects systematic quality-score bias using known sites (dbSNP, Mills indels).
5. **Variant calling**: HaplotypeCaller emits gVCFs; GenotypeGVCFs jointly genotypes across samples.
6. **Filtering**: VQSR or hard filters (QD, FS, MQ, ReadPosRankSum) remove artifacts.
7. **Annotation**: VEP/ANNOVAR attach gene, consequence (missense, nonsense), and population-frequency context.
8. **Interpretation**: ACMG/AMP guidelines classify variants by evidence strength into pathogenic / likely pathogenic / VUS / likely benign / benign.

## 21. Single-Cell and Spatial Omics

### 21.1 Single-Cell RNA-Seq

Droplet-based platforms (10x Chromium and similar) capture tens of thousands of cells per run, each cell's mRNA is barcoded with a cell-specific and a unique molecular identifier (UMI). UMI deduplication corrects amplification bias: PCR duplicates of the same original molecule share a UMI and are collapsed. The resulting count matrix (cells × genes) is analyzed by normalization, highly variable gene selection, PCA on scaled data, graph-based clustering (e.g., Leiden/Louvain on a kNN graph), and marker-gene scoring to annotate cell types. Doublets — two cells captured together — are a major artifact source and are detected by tools that look for mixed gene-expression signatures.

### 21.2 Spatial Transcriptomics

Spatial platforms (Visium, Xenium, MERFISH) preserve positional information: each measurement spot or in situ probe is mapped to coordinates on the tissue section. Integration with histology images enables co-localization of expression programs with tissue morphology — important in tumor microenvironment studies where cell-type composition varies across a few millimeters.

## 22. Structural Bioinformatics Deep Dive

### 22.1 Homology Modeling Pipeline

Template identification via sequence similarity (BLAST/HHsearch against PDB), template selection and alignment, model building with satisfaction of spatial restraints (MODELLER), loop refinement, and quality assessment with stereochemical checks (Ramachandran plot outliers, MolProbity clash scores). Accuracy degrades when sequence identity to the template falls below ~30%; below that, fold recognition becomes the bottleneck.

### 22.2 AlphaFold's Approach

AlphaFold2 and its successors reformulated folding as a structured prediction problem: an Evoformer-style trunk exchanges information between MSA representations and pairwise distance representations, then a structure module produces atomic coordinates with equivariant updates. The key practical point for practitioners is that confidence metrics (pLDDT per residue, pTM for global fold) are well-calibrated — low-confidence regions typically correspond to genuinely disordered or multi-conformer regions rather than model error. For most single-chain, single-domain proteins the predicted backbone is accurate to within ~1–2 Å RMSD on confident residues.

## 23. Data Management and FAIR Principles

Genomic data pose infrastructure problems distinct from typical CS data: a single human genome at 30× coverage produces ~100 GB of FASTQ data; cohort studies (gnomAD-scale, hundreds of thousands of exomes) produce petabytes. The community standard is the FASTQ → BAM/CRAM → VCF pipeline, where CRAM compresses aligned reads relative to a reference, and VCF stores only variant sites. The FAIR principles (Findable, Accessible, Interoperable, Reusable) govern deposition: raw reads go to archives like SRA/ENA, variants to dbGaP/ClinVar with appropriate access controls for human-subject data. Controlled vocabularies — sequence ontologies (SO), the GA4GH VRS allele model — provide the interoperability layer that lets tools exchange variant representations without ambiguity. A common pitfall for newcomers is mixing reference genome builds (GRCh37/hg19 vs GRCh38); liftover tools convert coordinates but annotation databases are build-specific, so pipelines must record the reference FASTA checksum. Practitioners should treat the reference genome as versioned software: analyses must record the FASTA identifier and checksum, because silent reference drift is a recurring source of irreproducible results. Reproducibility in this field additionally demands containerized environments (Docker/Singularity), workflow managers (Nextflow, Snakemake) for provenance, and adherence to reporting guidelines such as the GA4GH workflow standards.

## 24. Exercises

1. Build the de Bruijn graph for reads `TTGACCA`, `GACCATG`, `ACCATGA` with $k=4$ and find the Eulerian path. What does the path tell you about the underlying sequence?
2. Compute the Needleman–Wunsch alignment score for `GATTACA` vs `GCATGCU` with match $+3$, mismatch $-1$, gap $-2$ (linear). Traceback and write the aligned strings.
3. Explain why an E-value of $10^{-6}$ from BLAST is strong evidence of homology but an E-value of 0.5 is not, in terms of Karlin–Altschul theory.
4. In the count model $K \sim \text{NB}(\mu, \alpha)$, why is the negative binomial preferred over Poisson for RNA-seq? What does a small $\alpha$ vs large $\alpha$ imply?
5. Describe two distinct mechanisms by which a 10 kb deletion could evade detection in short-read data, and how long reads or optical mapping would recover it.
6. Suppose two proteins share 35% sequence identity over their aligned region. What class of structure prediction is most appropriate, and what accuracy would you expect for the backbone versus side chains? Justify with the homology-modeling discussion above.
7. A variant caller reports a SNP with $QUAL = 50$ and $GQ = 30$. Interpret these values in terms of error probability, and explain why a clinical report might require $GQ \geq 20$ at minimum.

## 25. Further Reading

- Mount, *Bioinformatics: Sequence and Genome Analysis* (2004) — the standard graduate text.
- Compeau & Pevzner, *Bioinformatics Algorithms* (2015) — rigorous, exercise-rich.
- Deonier et al., *Computational Genome Analysis* — modern perspective.
- The GATK Best Practices documentation and the SAMtools/BWA maintainer docs for implementation details.
