---
title: Gene Expression and Transcriptomics in Animal Research
corpus_id: animals
domain: 27_computational_zoology
subdomain: bioinformatics
topic: transcriptomics-gene-expression
document_type: methodology
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/bioinformatics/gene_expression_and_transcriptomics.md
---

# Gene Expression and Transcriptomics in Animal Research

Transcriptomics — the study of all RNA transcripts in a cell, tissue, or organism — reveals which genes are active under specific conditions, enabling researchers to link genotype to phenotype, identify molecular mechanisms of adaptation, and discover biomarkers. RNA-seq has largely replaced microarrays as the standard method.

## RNA biology and experimental design

### mRNA vs. total RNA

Most transcriptomic studies focus on messenger RNA (mRNA), which encodes proteins. Total RNA includes rRNA (ribosomal RNA, ~80–90% of total RNA), tRNA, and non-coding RNAs. rRNA depletion or poly-A selection removes rRNA to enrich mRNA.

### Sample collection and preservation

RNA is highly unstable; it degrades rapidly after death or tissue collection. Samples must be:

- **Flash-frozen** in liquid nitrogen immediately after collection.
- **Preserved in RNAlater** or similar RNA stabilization solution for field samples.
- **Processed immediately** in the laboratory.

RNA integrity is assessed by RIN (RNA Integrity Number) or DV200 (% of fragments >200 bp); RIN >7 is generally required for RNA-seq.

### Replication

Biological replication (multiple individuals per group) is essential for differential expression analysis. Technical replication (multiple libraries from the same RNA) assesses technical variation but cannot substitute for biological replication. Typical designs include 3–6 biological replicates per condition.

## Library preparation and sequencing

### cDNA synthesis

mRNA is converted to complementary DNA (cDNA) using reverse transcriptase and oligo-dT primers (which bind to poly-A tails) or random primers (which capture non-polyadenylated RNA). Strand-specific libraries preserve information about which strand was transcribed.

### Library amplification and sequencing

cDNA is fragmented, ligated with adapters, and amplified by PCR. Libraries are sequenced on Illumina platforms (typically 50–150 bp paired-end reads). Sequencing depth depends on the organism and question: ~20–30 million reads per sample is typical for standard differential expression; more for rare transcripts or non-model organisms.

## Quantification and normalization

### Read mapping or pseudoalignment

Reads are aligned to a reference genome or transcriptome (STAR, HISAT2) or pseudoaligned directly to transcripts (kallisto, Salmon). Pseudoalignment is faster and requires less memory, suitable for standard differential expression.

### Gene-level quantification

Read counts per gene are summarized using tools like featureCounts or salmon. Counts are normalized to account for library size and composition biases:

- **TPM (transcripts per million)**: normalizes for library size and gene length.
- **FPKM/RPKM**: similar but less robust for cross-sample comparison.
- **DESeq2 size factors**: median-of-ratios method, robust to composition bias.
- **TMM (trimmed mean of M-values)**: used by edgeR.

### Differential expression analysis

Differential expression identifies genes whose expression differs between conditions. Methods include:

- **DESeq2**: negative binomial model, Wald test or LRT.
- **edgeR**: negative binomial model, quasi-likelihood F-test.
- **limma-voom**: linear model on log-transformed counts with precision weights.

Results are reported as log2 fold change and adjusted p-value (controlling for multiple testing via Benjamini-Hochberg FDR).

## Applications in zoology

### Comparative transcriptomics

Comparing gene expression across species, tissues, or conditions reveals evolutionary and functional differences:

- **Adaptation**: identifying genes under selection or differentially expressed in extreme environments (e.g., high altitude, deep sea, desert).
- **Domestication**: comparing wild and domestic animals to identify genes involved in domestication traits.
- **Development**: tracking gene expression across developmental stages or tissues.
- **Seasonal adaptation**: comparing gene expression across seasons to identify genes involved in hibernation, migration, or reproduction.

### Non-model organisms

For species without a reference genome, transcriptome assembly (de novo) reconstructs transcripts from reads. Tools include Trinity, SOAPdenovo-Trans, and rnaSPAdes. The resulting transcriptome can be annotated and used for differential expression.

### Single-cell and spatial transcriptomics

Single-cell RNA-seq (scRNA-seq) profiles gene expression in individual cells, revealing cell-type diversity and heterogeneity. Spatial transcriptomics adds spatial coordinates, mapping gene expression to tissue locations. These methods are increasingly applied to animal tissues (e.g., brain, immune system, developing embryos).

### Metatranscriptomics

Sequencing all RNA in a sample (e.g., gut microbiome) reveals which microbial genes are active, complementing metagenomics (DNA) which shows which microbes are present.

## Quality control and pitfalls

- **RNA degradation**: degraded RNA produces biased results; check RIN and DV200.
- **Batch effects**: systematic differences between sequencing runs or labs; include batch as a covariate or use batch-correction methods.
- **Composition bias**: highly expressed genes can mask changes in lowly expressed genes; normalization methods address this.
- **Multiple testing**: thousands of genes tested simultaneously; FDR correction is essential.
- **Reference bias**: mapping to a reference from a different population or species can miss variation.
- **Annotation quality**: poor gene annotation reduces interpretability; non-model organisms may have incomplete annotations.

## Data management

Raw sequencing data should be deposited in SRA/ENA. Processed data (count matrices, differential expression results) should be deposited in appropriate repositories. Analysis code should be shared for reproducibility.

## References

- Conesa, A., et al. (2016). A survey of best practices for RNA-seq data analysis. *Genome Biology*, 17(1), 13.
- Love, M. I., Huber, W., & Anders, S. (2014). Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. *Genome Biology*, 15(12), 550.
- Robinson, M. D., McCarthy, D. J., & Smyth, G. K. (2010). edgeR: a Bioconductor package for differential expression analysis of digital gene expression data. *Bioinformatics*, 26(1), 139–140.
- Ritchie, M. E., et al. (2015). limma powers differential expression analyses for RNA-sequencing and microarray studies. *Nucleic Acids Research*, 43(7), e47.
- Griffith, M., et al. (2015). Alternative alignment-free quantification method for RNA sequencing. *Bioinformatics*, 31(9), 1490–1496.
