---
title: "TECH-000030 — Single-Cell and Spatial Omics"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000030_single_cell_and_spatial_omics.md
document_type: reference
last_reviewed: 2026-11-30
platform_chemistry: "cells are isolated (microfluidic droplets — 10x Genomics Chromium; microwells — Smart-seq2; combinatorial indexing — sci-RNA-seq3), lysed, and reverse-transcribed with cell-specific barcodes and unique molecular identifiers (UMIs). The resulting cDNA libraries are sequenced on standard NGS platforms (TECH-000029)."
analysis_pipeline: "quality control (removing empty droplets, doublets, low-quality cells) → normalization → dimensionality reduction (PCA, UMAP) → clustering → cell-type annotation (marker genes, reference atlases) → differential expression → trajectory inference (pseudotime, RNA velocity). Standard tools include Seurat, Scanpy, and Cell Ranger."
applications: "atlas building (Human Cell Atlas — cataloging all human cell types), tumor heterogeneity (identifying rare resistant clones, cancer stem cells), immune profiling (T cell exhaustion states, tumor-infiltrating lymphocyte characterization), developmental biology (lineage tracing), and drug response (single-cell pharmacogenomics)."
limitations: "dropout (zero counts for expressed genes due to low capture efficiency), amplification bias, limited sensitivity for low-abundance transcripts, batch effects, and loss of spatial context (cells are dissociated)."
---
# TECH-000030 — Single-Cell and Spatial Omics

- **Archive:** technology
- **Category:** molecular biology — omics technologies
- **Status:** complete
- **Approx. words:** 800
- **Cross-references:** TECH-000005 (genomics), TECH-000029 (sequencing platforms), CELL records

## Overview

Bulk sequencing averages signals across millions of cells, obscuring cellular heterogeneity — the defining feature of tissues, tumors, and developing organisms. Single-cell omics resolves individual cells; spatial omics maps molecular signals to their tissue coordinates. Together they have transformed biology from population averages to cell-type-resolved, spatially informed understanding — enabling discovery of rare cell states, tumor microenvironment architecture, developmental trajectories, and disease mechanisms invisible to bulk methods.

![Fourier series → square wave (Gibbs phenomenon)](assets/fourier.png) <!-- asset:medicine_master_corpus-fourier.png -->






## Single-cell transcriptomics (scRNA-seq)

The dominant single-cell technology profiles gene expression in thousands of individual cells per experiment:

**Platform chemistry:** cells are isolated (microfluidic droplets — 10x Genomics Chromium; microwells — Smart-seq2; combinatorial indexing — sci-RNA-seq3), lysed, and reverse-transcribed with cell-specific barcodes and unique molecular identifiers (UMIs). The resulting cDNA libraries are sequenced on standard NGS platforms (TECH-000029).

**Analysis pipeline:** quality control (removing empty droplets, doublets, low-quality cells) → normalization → dimensionality reduction (PCA, UMAP) → clustering → cell-type annotation (marker genes, reference atlases) → differential expression → trajectory inference (pseudotime, RNA velocity). Standard tools include Seurat, Scanpy, and Cell Ranger.

![Standard normal PDF vs empirical histogram](assets/normal.png) <!-- asset:medicine_master_corpus-normal.png -->

**Applications:** atlas building (Human Cell Atlas — cataloging all human cell types), tumor heterogeneity (identifying rare resistant clones, cancer stem cells), immune profiling (T cell exhaustion states, tumor-infiltrating lymphocyte characterization), developmental biology (lineage tracing), and drug response (single-cell pharmacogenomics).

**Limitations:** dropout (zero counts for expressed genes due to low capture efficiency), amplification bias, limited sensitivity for low-abundance transcripts, batch effects, and loss of spatial context (cells are dissociated).

## Other single-cell omics

**Single-cell ATAC-seq:** maps chromatin accessibility — identifies regulatory elements and cell states invisible to transcriptomics.

**Single-cell proteomics:** mass cytometry (CyTOF — metal-tagged antibodies, ~40 markers), single-cell western blotting, and CITE-seq (cellular indexing of transcriptomes and epitopes — combining transcriptome with surface protein detection).

**Single-cell genomics:** single-cell DNA sequencing identifies copy-number alterations and mutations at cellular resolution — revealing tumor subclones.

**Multi-omics integration:** paired measurements (scRNA-seq + scATAC-seq, CITE-seq, TEA-seq) link regulatory state, transcriptome, and phenotype in the same cell.

## Spatial omics technologies

**Spatial transcriptomics:** measures gene expression while preserving tissue location. Platforms include Visium (10x Genomics — barcoded capture spots on slides), Slide-seq (bead arrays), and MERFISH/Xenium (in situ hybridization — imaging-based, single-cell resolution for targeted gene panels). Stereo-seq (BGI) achieves sub-cellular resolution.

**Spatial proteomics:** CODEX (co-detection by indexing — cyclic immunofluorescence, ~60 markers), MIBI (multiplexed ion beam imaging — mass spectrometry-based), and IMC (imaging mass cytometry — laser ablation + CyTOF detection).

**Applications:** tumor microenvironment architecture (immune cell localization relative to tumor), developmental patterning, neuroscience (brain region-specific expression), pathology (grading, biomarker spatial heterogeneity).

## Clinical and translational applications

**Cancer:** spatial transcriptomics reveals immune-excluded vs. inflamed tumor phenotypes predicting immunotherapy response; single-cell sequencing identifies minimal residual disease and resistance mechanisms; spatial proteomics characterizes tumor-stroma-immune interactions.

**Neuroscience:** single-nucleus RNA-seq (snRNA-seq — for frozen/fragile tissue) maps cell types across brain regions; spatial transcriptomics localizes disease-associated cell states in Alzheimer's, ALS, schizophrenia.

**Immunology:** single-cell profiling of vaccine responses, autoimmunity, and infection reveals cell-state dynamics.

**Regenerative medicine:** organoid characterization, stem cell differentiation trajectories.

## Challenges

**Technical:** dissociation artifacts (stress responses alter gene expression), doublet rates, batch effects across experiments, and limited throughput vs. bulk methods.

**Computational:** integration of datasets across platforms and studies (reference mapping, batch correction), rare cell detection, and causal inference from observational data.

**Clinical translation:** single-cell assays are research tools — clinical diagnostics remain bulk-based; cost, turnaround, and standardization limit clinical adoption.

## Future directions

Multi-omic single-cell platforms (simultaneous RNA+ATAC+protein), improved spatial resolution (sub-cellular, whole-transcriptome in situ), clinical single-cell diagnostics, and AI-driven cell-type annotation and spatial pattern recognition are active areas.

## Data integration and the Human Cell Atlas

The Human Cell Atlas (HCA) consortium is building a comprehensive reference map of all human cell types — integrating single-cell transcriptomes, epigenomes, and proteomes across tissues, developmental stages, and disease states. Reference atlases enable cell-type annotation of new datasets (mapping query cells to known references), identification of novel cell states, and cross-study comparison. Spatial atlases (e.g., brain, lung, tumor atlases) layer molecular data onto anatomical coordinates. Integration challenges include batch effects across technologies (10x vs. Smart-seq2 vs. spatial), species differences (mouse vs. human), and the computational cost of harmonizing millions of cells across hundreds of studies.

## Cost, accessibility, and data sharing

Single-cell experiments cost hundreds to thousands of dollars per sample — library preparation, sequencing, and analysis — limiting clinical adoption to research and specialized centers. Data generation is accelerating faster than analysis capacity; computational infrastructure (high-memory servers, GPU clusters) and bioinformatics expertise are bottlenecks. Data sharing through public repositories (NCBI GEO, ArrayExpress, CZ CELLxGENE, HuBMAP) enables reuse but requires standardized metadata (MIAME/MINSEQE standards) and harmonized cell-type ontologies (Cell Ontology, Uberon anatomical terms). Reproducibility remains a challenge — dissociation protocols, sequencing depth, and analysis pipelines vary widely, complicating cross-study comparison.

## Sources

10x Genomics single-cell and Visium documentation; Human Cell Atlas consortium papers; Stuart et al., Cell 2019 (integrative single-cell analysis); Asp et al., spatial omics reviews; CODEX/MIBI/IMC platform publications.
