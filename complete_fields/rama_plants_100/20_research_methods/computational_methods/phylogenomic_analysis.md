---
title: Phylogenomic Analysis in Plants
corpus_id: plants
domain: 20_research_methods
subdomain: computational_methods
topic: phylogenomic_analysis
document_type: method
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/20_research_methods/computational_methods/phylogenomic_analysis.md
---

Phylogenomic analysis uses genome-scale data to reconstruct evolutionary relationships among plant species, resolving deep divergences, identifying whole-genome duplications, and tracing gene family evolution. It has transformed plant systematics, resolving relationships that morphology and single-gene phylogenetics could not, and providing the backbone for comparative genomics (see `plant_bioinformatics.md`, `plant_genomics.md`).

## Phylogenomics vs. traditional phylogenetics

- **Traditional**: few loci (rbcL, matK, ITS), morphological characters — limited resolution, susceptible to homoplasy.
- **Phylogenomics**: hundreds to thousands of genes or whole genomes — more data resolves difficult nodes, enables detection of conflicting signals (incomplete lineage sorting, hybridization).

## Data types for phylogenomics

- **Single-copy orthologs**: genes present once per genome — the standard for species tree inference; identified by orthology clustering (OrthoFinder, HaMStR).
- **Whole-genome alignments**: aligned genome sequences — capture structural variation and synteny.
- **Gene family data**: presence/absence of gene families — phylogenomics of gene content.
- **Transcriptome data**: RNA-seq from multiple species — used when genomes unavailable.

## Analytical pipeline

1. **Data collection**: genome/transcriptome sequences for target taxa.
2. **Ortholog identification**: cluster genes into ortholog groups — OrthoFinder, HaMStR, OrthoMCL.
3. **Sequence alignment**: MAFFT, MUSCLE — align each ortholog group.
4. **Concatenation or coalescent**: concatenate alignments for supermatrix analysis, or analyze gene trees separately for coalescent methods.
5. **Phylogenetic inference**: maximum likelihood (IQ-TREE, RAxML), Bayesian (MrBayes, BEAST) — estimate tree topology and branch support.
6. **Species tree estimation**: ASTRAL, STELLS — reconcile gene trees under multispecies coalescent model.
7. **Divergence dating**: BEAST, MCMCTree — calibrate molecular clock with fossils.
8. **Gene tree/species tree reconciliation**: account for incomplete lineage sorting, gene duplication/loss.

## Plant phylogenomics landmarks

- **Angiosperm phylogeny**: phylogenomic studies resolved major clades — eudicots, monocots, magnoliids, ANA-grade; the Angiosperm Phylogeny Group (APG IV) classification is now supported by genomic data.
- **Whole-genome duplications**: phylogenomics detected shared WGD events — the γ duplication in all core eudicots, lineage-specific duplications in cereals (ρ, σ), grasses (τ), and others.
- **Fern and lycophyte phylogenomics**: resolving relationships among non-seed plants — PPG I classification informed by genomic data.
- **Gymnosperm phylogenomics**: resolving conifer, cycads, Ginkgo, Gnetales relationships — historically difficult.

## Key challenges

- **Incomplete lineage sorting (ILS)**: rapid radiations produce gene trees that differ from species tree — coalescent methods (ASTRAL) address this.
- **Hybridization/introgression**: gene flow between species creates conflicting signals — network methods (SNaQ) detect reticulation.
- **Gene duplication/loss**: paralogs confound ortholog identification — careful orthology inference needed.
- **Rate heterogeneity**: different genes evolve at different rates — partitioning and model selection matter.
- **Missing data**: incomplete taxon sampling and missing genes — phylogenomic methods handle this better than traditional.

## Applications

- **Systematics**: resolving taxonomic relationships at all levels — species, genera, families, orders.
- **Evolutionary genomics**: detecting WGD events, gene family expansions, horizontal gene transfer.
- **Comparative genomics**: identifying conserved vs. rapidly evolving genes; synteny analysis.
- **Crop evolution**: tracing domestication, polyploidization, and adaptation.
- **Conservation**: phylogenetic diversity metrics guide conservation prioritization.

## Software and databases

- **Alignment**: MAFFT, PRANK, MUSCLE.
- **Tree inference**: IQ-TREE2, RAxML-NG, MrBayes, BEAST2.
- **Coalescent**: ASTRAL-III, STELLS, MP-EST.
- **Orthology**: OrthoFinder, HaMStR, SonicParanoid.
- **Dating**: BEAST2, MCMCTree, r8s.
- **Databases**: NCBI, Phytozome, Ensembl Plants, OneKP.

## Practical considerations for plant phylogenomics

### Choosing the right data

- **Transcriptomes vs. genomes**: transcriptome data (RNA-seq) is cheaper and avoids repeat assembly problems, but misses non-expressed genes and may contain paralog contamination; genome data is complete but costly for large genomes.
- **Taxon sampling**: dense sampling of key clades matters more than total number of species — breaking long branches reduces long-branch attraction artifacts.
- **Outgroup selection**: a closely related but clearly divergent outgroup is essential for rooting the tree; poor outgroups produce unreliable root placement.

### Dealing with plant-specific complications

- **Whole-genome duplications**: after WGD, every gene has two copies — orthology inference must distinguish orthologs (same locus, different species) from paralogs (duplicated within a genome). Tools like OrthoFinder handle this, but WGD-rich lineages (e.g., Brassicaceae, cereals) need careful validation.
- **Hybridization**: many plant groups hybridize extensively — network methods (PhyloNet's SNaQ) can infer reticulate evolution where tree methods fail.
- **Rapid radiations**: groups like *Silene*, *Taraxacum*, and many tropical genera diversified quickly — ILS dominates and gene trees will conflict; coalescent-aware methods are mandatory.
- **Apomixis and clonal lineages**: asexual lineages have no recombination — phylogenetic signal is limited to mutation accumulation, and species concepts are contentious.

### Interpreting results

- **Support values**: bootstrap (ML) and posterior probabilities (Bayesian) measure stability, not accuracy — high support can still reflect systematic bias (e.g., long-branch attraction).
- **Gene tree discordance**: conflicting gene trees are expected under ILS — discordance is data, not noise; quantify it with tools like PhyKIT.
- **Dating uncertainty**: molecular clock estimates depend heavily on fossil calibrations — report confidence intervals and test sensitivity to calibration choice.
- **Taxonomic implications**: phylogenomic results often conflict with existing classifications — formal taxonomic revision requires integrating phylogenetic, morphological, and cytological evidence.

### Reproducibility

- Deposit alignments, trees, and scripts in public repositories (TreeBASE, Dryad, GitHub).
- Report software versions, parameters, and random seeds — phylogenetic analyses involve stochastic search.
- Use containerized workflows (Nextflow, Snakemake) for pipeline reproducibility.

## References

- Angiosperm Phylogeny Group (2016). "An update of the Angiosperm Phylogeny Group classification for the orders and families of flowering plants." *Botanical Journal of the Linnean Society* 181: 1–20.
- Wickett, N.J. et al. (2014). "Phylotranscriptomic analysis of the origin and early diversification of land plants." *PNAS* 111: E4859–E4868.
- Smith, S.A. & Brown, J.W. (2018). "Constructing comprehensive phylogenies." *Nature Ecology & Evolution* 2: 330–339.
- Mirarab, S. & Warnow, T. (2015). "ASTRAL-II: coalescent-based species tree estimation." *Bioinformatics* 31: i44–i52.
- Cannon, S.B. et al. (2015). "Multiple polyploidy events in the evolution of the soybean genus and its close relatives." *Nature Plants* 1: 14074.
