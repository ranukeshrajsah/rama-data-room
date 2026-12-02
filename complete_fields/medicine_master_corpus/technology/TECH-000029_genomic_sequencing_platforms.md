---
title: "TECH-000029 — Genomic Sequencing Platforms"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000029_genomic_sequencing_platforms.md
document_type: reference
last_reviewed: 2026-11-30
illumina_dominant_platform: "library preparation fragments DNA and ligates adapters; flow-cell hybridization captures fragments; bridge amplification creates clonal clusters; reversible-terminator sequencing-by-synthesis adds one labeled nucleotide at a time with fluorescence detection — generating paired-end reads of 75–300 bp. HiSeq/XSeq instruments produce terabases per run; NovaSeq scales to population-level sequencing. Patterned flow cells and exclusion amplification improve cluster density and yield."
ion_torrent_thermo_fisher: "semiconductor sequencing — detects pH changes from proton release during nucleotide incorporation; faster run times but lower throughput and homopolymer errors (runs of identical bases confound pH detection)."
complete_genomics_mgi_china: "patterned nanoarrays with combinatorial probe-anchor synthesis — high-throughput alternative to Illumina, dominant in Chinese genomics."
key_limitations_of_short_reads: "150–300 bp reads cannot span repetitive regions, structural variants, or haplotype phasing across long distances; amplification introduces GC-bias and coverage non-uniformity; indirect methylation detection requires separate assays."
---
# TECH-000029 — Genomic Sequencing Platforms

- **Archive:** technology
- **Category:** molecular diagnostics — sequencing technology
- **Status:** complete
- **Approx. words:** 850
- **Cross-references:** TECH-000005 (genomics revolution), TECH-000006 (CRISPR), GENE/PROT records

## Overview

DNA sequencing reads the order of nucleotide bases (A, T, G, C) in genetic material — the foundational technology of modern genetics. The field has evolved through three generations: Sanger sequencing (first generation, still the gold standard for confirmation), next-generation sequencing (NGS, second generation — massively parallel short-read sequencing that enabled the $1,000 genome), and third-generation sequencing (single-molecule, long-read — PacBio and Oxford Nanopore — resolving structural variants and complex regions). This record covers the platforms, chemistry, applications, and limitations of contemporary sequencing technology.

## Second-generation sequencing (NGS / short-read)

NGS platforms sequence millions of DNA fragments simultaneously through iterative cycles of amplification, sequencing-by-synthesis, and detection:

**Illumina (dominant platform):** library preparation fragments DNA and ligates adapters; flow-cell hybridization captures fragments; bridge amplification creates clonal clusters; reversible-terminator sequencing-by-synthesis adds one labeled nucleotide at a time with fluorescence detection — generating paired-end reads of 75–300 bp. HiSeq/XSeq instruments produce terabases per run; NovaSeq scales to population-level sequencing. Patterned flow cells and exclusion amplification improve cluster density and yield.

**Ion Torrent (Thermo Fisher):** semiconductor sequencing — detects pH changes from proton release during nucleotide incorporation; faster run times but lower throughput and homopolymer errors (runs of identical bases confound pH detection).

**Complete Genomics/MGI (China):** patterned nanoarrays with combinatorial probe-anchor synthesis — high-throughput alternative to Illumina, dominant in Chinese genomics.

**Key limitations of short reads:** 150–300 bp reads cannot span repetitive regions, structural variants, or haplotype phasing across long distances; amplification introduces GC-bias and coverage non-uniformity; indirect methylation detection requires separate assays.

## Third-generation sequencing (long-read)

**PacBio HiFi:** single-molecule real-time (SMRT) sequencing — polymerase incorporates fluorescently labeled nucleotides in real time within zero-mode waveguides; circular consensus sequencing (CCS) reads each molecule multiple times, achieving >99.9% accuracy (HiFi reads, 10–25 kb). Resolves structural variants, repetitive regions, and full-length transcripts.

**Oxford Nanopore (ONT):** nanopore sequencing — DNA strands pass through protein pores; ionic current changes identify bases in real time. Ultra-long reads (>100 kb, record >4 Mb), portable devices (MinION — USB-powered field sequencer), native methylation detection, and real-time analysis. Accuracy has improved dramatically (R10.4.1 chemistry >99% single-read); duplex sequencing further improves accuracy. Applications: outbreak surveillance (Ebola, SARS-CoV-2 field sequencing), structural variant detection, full-length RNA sequencing, epigenetics.

## Clinical applications

**Diagnostic sequencing:** targeted panels (cancer hotspot panels — FoundationOne, Oncomine), whole-exome sequencing (WES), whole-genome sequencing (WGS), and RNA-seq for fusion detection and expression profiling. Clinical exome/genome sequencing diagnoses rare diseases (30–40% diagnostic yield in suspected Mendelian disorders).

**Oncology:** tumor-normal sequencing identifies actionable mutations (EGFR, KRAS, BRAF, BRCA); minimal residual disease (MRD) monitoring via circulating tumor DNA (ctDNA) liquid biopsy panels.

**Infectious disease:** metagenomic sequencing identifies pathogens without prior knowledge (culture-negative infections, outbreak investigation, antimicrobial resistance profiling).

**Reproductive:** non-invasive prenatal testing (NIPT) sequences cell-free fetal DNA from maternal blood — screens for trisomies 13/18/21 and sex chromosome anomalies with >99% sensitivity for Down syndrome.

**Pharmacogenomics:** sequencing drug-metabolizing genes (CYP2D6, CYP2C19, TPMT, HLA-B) to guide dosing — DPWG and CPIC guidelines provide allele-drug recommendations.

## Data analysis and interpretation

Raw sequencing data undergo base calling (signal → sequence), alignment/mapping to reference genome (GRCh38), variant calling (SNVs, indels, CNVs, SVs), annotation (population frequency, predicted function, disease association), and clinical interpretation (ACMG/AMP guidelines for variant classification: pathogenic, likely pathogenic, VUS, likely benign, benign). A typical clinical exome generates ~30,000 variants requiring expert curation — bioinformatics pipelines and clinical decision support are as critical as the hardware.

## Limitations and challenges

**Coverage and sensitivity:** low-coverage sequencing misses variants; tumor heterogeneity and low tumor fraction limit ctDNA detection. GC-bias, repetitive regions, and segmental duplications remain challenging even for long reads.

**Interpretation burden:** most variants are VUS — clinical utility depends on gene-disease validity and phenotype correlation. Incidental findings (ACMG SF v3.2 — 81 genes) raise ethical questions about disclosure.

**Cost and access:** while sequencing cost has dropped below $1,000 for research WGS, clinical testing remains expensive and reimbursement-limited; data storage (terabytes per genome) and analysis infrastructure are substantial.

**Regulatory:** laboratory-developed tests (LDTs) vs. FDA-cleared kits; the FDA's 2024 LDT rule phases out enforcement discretion, bringing most LDTs under device regulation over several years.

## Sample preparation and library construction

Sequencing begins with nucleic acid extraction from blood, tissue, or cell-free DNA — automated extraction systems standardize this step. Library preparation fragments DNA (mechanical sonication or enzymatic), repairs ends, ligates adapters (containing sample barcodes and indices), and optionally amplifies by PCR. Targeted enrichment (hybridization capture or amplicon-based) focuses sequencing on clinically relevant regions — reducing cost and data burden for panel testing. Single-molecule long-read platforms skip amplification entirely, preserving native modifications (methylation) and eliminating PCR bias. Quality control at each step — fragment size distribution, library concentration, sequencing quality scores (Q30 >80% for Illumina) — determines downstream data reliability.

## Sources

Illumina sequencing technology documentation; PacBio HiFi and Oxford Nanopore technical papers; ACMG/AMP variant interpretation guidelines (Richards et al., Genet Med 2015); CPIC pharmacogenomics guidelines; FDA LDT final rule (2024); NHGRI genome sequencing cost data.
