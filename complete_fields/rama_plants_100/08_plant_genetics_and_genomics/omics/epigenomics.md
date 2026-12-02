---
title: Epigenomics in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: omics
topic: epigenomics
document_type: method
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/omics/epigenomics.md
---

Plant epigenomics is the genome-wide study of epigenetic marks — DNA methylation, histone modifications, chromatin accessibility, and small RNAs — and their relationship to gene expression, development, and evolution. Epigenomic technologies map these marks across entire genomes, revealing how chromatin states regulate gene activity and how epigenetic variation contributes to phenotypic diversity (Pikaard & Mittelsten Scheid 2014; see `dna_methylation_in_plants.md`, `histone_modifications.md`).

## Epigenomic marks and technologies

### DNA methylation

- **Bisulfite sequencing (BS-seq)**: gold standard — sodium bisulfite converts unmethylated C to U (read as T), methylated C remains C; single-base resolution across CG, CHG, CHH contexts.
- **Reduced representation bisulfite sequencing (RRBS)**: enriches CpG-rich regions — cost-effective for large populations.
- **Nanopore direct methylation calling**: long-read sequencing detects 5mC directly without bisulfite — preserves haplotype information.
- **MethylC-seq**: whole-genome bisulfite sequencing at base resolution.

### Histone modifications

- **ChIP-seq (chromatin immunoprecipitation sequencing)**: cross-link proteins to DNA, immunoprecipitate with mark-specific antibodies, sequence bound DNA — maps H3K4me3, H3K27me3, H3K9me2, acetylation, etc.
- **CUT&RUN/CUT&Tag**: antibody-guided cleavage — lower background, less input than ChIP-seq.
- **ChIPmentation**: ChIP combined with Tn5 transposase — streamlined workflow.

### Chromatin accessibility

- **ATAC-seq (Assay for Transposase-Accessible Chromatin)**: Tn5 transposase inserts adapters into open chromatin — maps nucleosome-free regions and regulatory elements.
- **DNase-seq**: DNase I hypersensitive sites — alternative accessibility assay.
- **MNase-seq**: micrococcal nuclease digestion maps nucleosome positioning.

### Small RNAs

- **Small RNA-seq**: profiles miRNAs, siRNAs, hc-siRNAs — correlates with RdDM and TE silencing.
- **sRNA-seq + methylome**: integrated analysis links small RNAs to methylation targets.

## Plant-specific epigenomic features

- **RdDM pathway**: 24-nt siRNAs guide DRM2-mediated methylation — unique to plants; epigenomics reveals RdDM targets (TEs, repeats, some genes).
- **TE silencing**: most TEs are methylated and heterochromatic; epigenomics maps TE methylation and expression — critical for genome stability.
- **Gene body methylation**: CG methylation in gene bodies correlates with active transcription — a plant-specific pattern (see `dna_methylation_in_plants.md`).
- **Imprinting**: allele-specific methylation and histone marks in endosperm — epigenomics maps imprinted loci.
- **Epialleles**: methylation variants stably inherited — epigenomics identifies epigenetic diversity within and between populations.

## Epigenomic variation

- **Natural epigenetic variation**: methylation differences among individuals, populations, and species — contributes to phenotypic diversity beyond DNA sequence.
- **Epigenetic recombination**: hybridization can reset or remodel epigenetic states — F1 hybrids show novel methylation patterns.
- **Environment-induced epigenetic variation**: stress, temperature, and light alter methylation — some changes persist (see `environmental_epigenetics.md`).
- **Epialleles in crops**: natural epigenetic variants contribute to trait variation — e.g., vernalization response, flowering time.

## Applications

- **Developmental epigenomics**: mapping epigenetic dynamics during embryogenesis, germination, flowering, senescence.
- **Stress epigenomics**: profiling methylation/histone changes under drought, salt, heat, pathogen — identifies stress-responsive regulatory elements.
- **Population epigenomics**: comparing methylomes across populations — identifies epigenetic divergence and adaptation.
- **Hybrid epigenomics**: studying epigenetic remodeling in hybrids — heterosis mechanisms.
- **Breeding**: identifying epigenetic markers for traits; epigenetic selection.

## Data analysis

- **Read mapping**: Bismark, BSMAP for bisulfite data; Bowtie2, bwa for ChIP-seq.
- **Peak calling**: MACS2 for ChIP-seq; DMR calling for methylation differences.
- **Integration**: multi-omic integration linking methylation, histone marks, accessibility, and expression (see `multi_omics_integration.md`).
- **Visualization**: IGV, WashU Epigenome Browser.

## From data to mechanism

Epigenomic maps are descriptive — turning them into mechanistic understanding requires integration and perturbation:

- **Correlating marks with expression**: methylation and histone marks at promoters correlate with gene expression, but correlation is not causation — a methylated gene may be silenced or the mark may be a consequence of silencing. Knockout experiments (e.g., demethylase mutants, methyltransferase mutants) establish causality.
- **Linking marks to sequence**: which sequences recruit which marks? Transcription factor binding sites, TE sequences, and small RNA complements identify the targeting mechanisms — e.g., RdDM targets are defined by siRNA complementarity.
- **Temporal dynamics**: epigenomic marks change during development and in response to stimuli — time-course experiments reveal the order of events (does methylation precede or follow histone changes?).
- **Cell-type resolution**: bulk epigenomics averages across cell types — single-cell ATAC-seq and single-nucleus methylome sequencing are beginning to resolve epigenomic heterogeneity.

## Key epigenomic discoveries in plants

- **RdDM targets**: whole-genome methylome analysis revealed that RdDM primarily silences transposable elements but also targets some genes — particularly those near TEs or producing aberrant transcripts.
- **Gene body methylation function**: CG methylation in gene bodies is associated with constitutive expression and may suppress spurious transcription initiation — its precise function remains debated.
- **H3K27me3 domains**: Polycomb-repressed genes form broad H3K27me3 domains in *Arabidopsis* — these domains are stable through mitosis and maintain cell identity.
- **Epialleles**: methylation variants at specific loci (e.g., *FWA*, *SUPERMAN*) produce heritable phenotypic variation — natural epialleles contribute to trait diversity.
- **Hybrid epigenomes**: F1 hybrids show widespread methylation remodeling — some of this contributes to heterosis; the epigenetic basis of hybrid vigor remains an active research area.

## Data repositories and standards

- **NCBI GEO/ENA**: public archives for ChIP-seq, bisulfite-seq, ATAC-seq data.
- **Epigenome browser**: JBrowser/IGV for visualization; WashU Epigenome Browser for multi-track comparison.
- **Metadata standards**: MIAME-like standards for epigenomics — experimental details essential for reanalysis.

## References

- Pikaard, C.S. & Mittelsten Scheid, O. (2014). "Epigenetic regulation in plants." *Cold Spring Harbor Perspectives in Biology* 6: a019315.
- Becker, C. et al. (2011). "Spontaneous epigenetic variation in the Arabidopsis thaliana methylome." *Nature* 480: 245–249.
- Zemach, A. et al. (2010). "Genome-wide evolutionary analysis of eukaryotic DNA methylation." *Science* 328: 916–919.
- Schmitz, R.J. et al. (2011). "Transgenerational epigenetic instability is a source of novel methylation variants." *Science* 334: 369–373.
- Liu, R. et al. (2019). "The methylome of rice in response to stress." *Plant Journal* — example of stress epigenomics.
