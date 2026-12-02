---
title: Transcriptomics in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: omics
topic: transcriptomics
document_type: method
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/omics/transcriptomics.md
---

Plant transcriptomics is the large-scale study of the transcriptome — all RNA molecules transcribed from the genome at a given time, tissue, and condition — using RNA sequencing (RNA-seq) and related technologies. It reveals which genes are active, how expression changes in response to development, environment, and treatment, and identifies regulatory networks (Buchanan et al.; see `noncoding_rnas_in_plants.md`, `gene_regulation_and_transcription_factors.md`).

## RNA-seq technology

- **Library preparation**: RNA is extracted, DNase-treated, and reverse-transcribed to cDNA; adapters are ligated for sequencing. Poly(A) selection enriches mRNAs; ribosomal RNA depletion captures all RNAs including ncRNAs.
- **Sequencing**: Illumina short reads (75–150 bp) are standard; long-read sequencing (PacBio, Nanopore) resolves full-length transcripts and alternative splicing.
- **Quantification**: reads are mapped to a reference genome or assembled de novo; expression is quantified as counts, TPM (transcripts per million), or FPKM.

## Applications

### Differential expression

- Comparing gene expression between conditions (treated vs. control, mutant vs. wild type, tissues) identifies responsive genes — the most common transcriptomics application.
- Statistical methods: DESeq2, edgeR, limma — model count data with negative binomial distributions.
- **Co-expression networks**: genes with correlated expression patterns form modules — often represent pathways (e.g., WGCNA).

### Alternative splicing

- RNA-seq detects splice variants; plants have extensive alternative splicing (~30–60% of multi-exon genes in *Arabidopsis*).
- Tools: rMATS, MAJIQ, SUPPA2 quantify splice events.
- Functional significance: alternative isoforms can have different activities or stability.

### Noncoding RNA discovery

- RNA-seq captures lncRNAs, miRNAs, siRNAs, and other ncRNAs — expanding beyond protein-coding genes (see `noncoding_rnas_in_plants.md`).
- Small RNA-seq profiles miRNA/siRNA populations under different conditions.

### Single-cell and spatial transcriptomics

- **scRNA-seq**: profiles gene expression in individual cells — reveals cell-type-specific expression and developmental trajectories (see `single_cell_and_spatial_omics.md`).
- **Spatial transcriptomics**: maps expression to tissue locations — e.g., root cell types, leaf developmental gradients.

## Plant-specific challenges

- **Genome complexity**: polyploidy (e.g., wheat hexaploid) complicates read mapping — homeologous genes are similar; mapping to subgenome-specific references or using haplotype-aware methods helps.
- **Repetitive sequences**: plant genomes are highly repetitive — reads from TEs and repeats may map ambiguously.
- **Tissue heterogeneity**: organs contain many cell types — bulk RNA-seq averages them; single-cell approaches resolve this.
- **Diurnal rhythms**: gene expression oscillates with circadian clock — sampling time matters enormously; experiments must control for time of day.
- **Environmental sensitivity**: even "control" conditions vary; precise environmental control is essential.

## Data analysis pipeline

1. **Quality control**: FastQC, adapter trimming (Trimmomatic).
2. **Mapping**: STAR, HISAT2 to reference genome; or de novo assembly (Trinity) for non-model species.
3. **Quantification**: featureCounts, Salmon, Kallisto — gene- and transcript-level counts.
4. **Normalization**: TMM, DESeq2 size factors, TPM.
5. **Differential expression**: DESeq2, edgeR, limma — identify significant changes.
6. **Functional enrichment**: GO terms, KEGG pathways, MapMan — interpret biological meaning.
7. **Network analysis**: co-expression, regulatory networks.

## Model systems and resources

- ***Arabidopsis thaliana***: most studied; TAIR, Araport, eFP Browser provide expression atlases.
- **Rice (*Oryza sativa*)**: RiceXPro, CREP databases.
- **Tomato**: TomExpress database.
- **Maize**: MaizeGDB expression atlas.

## Applications

- **Functional genomics**: identifying genes involved in traits; validating gene function.
- **Stress responses**: profiling transcriptome under drought, salt, heat, pathogen — identifies stress-responsive genes and regulatory networks.
- **Development**: mapping gene expression across developmental stages and tissues.
- **Breeding**: identifying expression QTLs (eQTLs) and candidate genes for traits.
- **Synthetic biology**: characterizing parts and circuits — promoter activity, terminator efficiency.

## Experimental design for RNA-seq

Transcriptomic conclusions are only as strong as the experimental design:

- **Replication**: at minimum three biological replicates per condition; without replication, differential expression tests are meaningless because biological variance cannot be estimated.
- **Randomization**: sample processing order should be randomized to avoid confounding batch effects (library prep date, sequencing lane) with biological conditions.
- **Batch control**: record all technical variables; include them as covariates in statistical models (e.g., DESeq2 design formula `~ batch + condition`).
- **Time-of-day control**: plant gene expression oscillates with the circadian clock — hundreds of genes cycle with ~24 h period. Samples taken at different times of day will differ regardless of treatment. Standardize sampling time (e.g., all at Zeitgeber time 4) or explicitly model circadian effects.
- **Tissue specificity**: whole-plant, leaf, root, and floral transcriptomes differ enormously — pooling tissues dilutes cell-type-specific signals; define tissue precisely.
- **Spike-in controls**: synthetic RNA standards (e.g., ERCC, SIRV) added at known concentrations enable absolute quantification and detection of global expression shifts that relative normalization would mask.

## From counts to biology

Raw count tables require several interpretive steps:

- **Filtering**: remove genes with near-zero counts across all samples — they add noise without statistical power.
- **Normalization choice**: DESeq2 median-of-ratios assumes most genes are not differentially expressed — reasonable for treatment comparisons, problematic when global shifts are expected (e.g., stress shutdown of transcription). RUVSeq or TMM can model unwanted variation.
- **Effect sizes vs. significance**: statistical significance depends on sample size and variance; report log2 fold changes with confidence intervals, not just adjusted p-values. A gene with p = 10⁻⁶ but 1.05× change may be biologically irrelevant.
- **Multiple testing**: thousands of genes tested — FDR correction is mandatory; interpret the number of significant genes in context (a stress treatment may yield thousands of DEGs).

## Validation and follow-up

RNA-seq results are hypotheses, not conclusions:

- **qPCR validation**: confirm top DEGs by quantitative PCR on independent RNA samples.
- **Spatial validation**: in situ hybridization or reporter lines confirm where expression changes occur.
- **Functional validation**: mutant analysis, overexpression, or CRISPR editing tests whether expression changes cause phenotypic effects (see `gene_editing_crispr_in_plants.md`).
- **Public data reuse**: reanalyze published datasets — GEO/SRA archives contain vast plant transcriptomic resources; meta-analysis across studies increases power.

## References

- Conesa, A. et al. (2016). "A survey of best practices for RNA-seq data analysis." *Genome Biology* 17: 13.
- Love, M.I., Huber, W., Anders, S. (2014). "Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2." *Genome Biology* 15: 550.
- Rhoads, R.E. & Fedoroff, N.V. (1992). *Plant Molecular Biology: A Practical Approach*. IRL Press.
- Arabidopsis Genome Initiative (2000). *Nature* 408: 796–815 — genome reference for mapping.
- Wang, Z., Gerstein, M., Snyder, M. (2009). "RNA-Seq: a revolutionary tool for transcriptomics." *Nature Reviews Genetics* 10: 57–63.
