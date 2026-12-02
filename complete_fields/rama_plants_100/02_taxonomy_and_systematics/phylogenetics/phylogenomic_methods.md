---
title: Phylogenomic Methods — From Genes to Genomes
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: phylogenetics
topic: phylogenomic_methods
document_type: method
biological_scale: genomic
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/phylogenetics/phylogenomic_methods.md
---

**Phylogenomics** is the use of large-scale genomic data — hundreds to thousands of genes or entire genomes — to infer evolutionary relationships. Phylogenomic methods have revolutionized plant systematics by resolving relationships that single-gene or few-gene analyses could not, revealing deep divergences, rapid radiations, and previously hidden relationships. This document describes the data types, analytical methods, and challenges of phylogenomics; see `phylogenetic_trees.md`, `species_tree_vs_gene_tree.md`, `character_evolution_and_homology.md`, and `divergence_time_estimation.md`.

## Phylogenomic Data Types

- **Whole-genome sequences**: complete nuclear, chloroplast, and mitochondrial genomes — the most comprehensive but still limited by cost and computational demands.
- **Target-capture data**: hundreds to thousands of conserved nuclear loci captured by hybridization probes — the workhorse of modern plant phylogenomics (e.g. Angiosperms353, PHYLOGENETIC target capture kits).
- **Transcriptomes (RNA-seq)**: expressed gene sequences — widely used for resolving plant phylogeny, especially for non-model organisms.
- **Ultraconserved elements (UCEs)**: highly conserved genomic regions flanked by variable regions — useful for deep phylogenetic questions.
- **Restriction-site associated DNA (RAD-seq)**: thousands of SNPs across the genome — useful for population-level and recent divergences.
- **Chloroplast genomes**: complete plastid genomes — widely used because they are single-copy, non-recombining, and easy to sequence.
- **Mitogenomes**: mitochondrial genomes — used in combination with plastid and nuclear data.

## Analytical Approaches

### Concatenation

The simplest approach concatenates multiple gene alignments into a single supermatrix and analyzes them as one dataset. Concatenation is computationally efficient and widely used, but it assumes all genes share the same tree — a problem when genes have different histories (see `species_tree_vs_gene_tree.md`).

### Coalescent-Based Species Tree Methods

These methods model the process by which gene trees differ from species trees due to incomplete lineage sorting:

- **ASTRAL**: estimates the species tree that best fits a set of gene trees — widely used for large datasets.
- ***BEAST** and **StarBEAST**: Bayesian methods that estimate species trees and divergence times simultaneously.
- **MP-EST** and **STELLS**: maximum likelihood species tree methods.

### Phylogenomic Network Methods

When reticulation (hybridization, horizontal transfer) is common, networks may be more appropriate than trees:

- **Phylogenetic networks**: represent both branching and reticulate relationships.
- **D-statistics and ABBA-BABA tests**: detect introgression and hybridization.
- **PhyloNet**: methods for inferring phylogenetic networks.

## Challenges in Phylogenomics

- **Incomplete lineage sorting (ILS)**: when lineages diverge rapidly, ancestral polymorphism can be sorted differently in descendant lineages, producing gene trees that differ from the species tree.
- **Hybridization and introgression**: gene flow between lineages can produce conflicting gene trees.
- **Paralogy**: gene duplications can produce paralogs mistaken for orthologs.
- **Rate variation**: different genes evolve at different rates; models must account for this.
- **Missing data**: incomplete taxon sampling or gene coverage can bias results.
- **Computational demands**: phylogenomic datasets are large; analysis requires significant computational resources.

## Applications in Plant Systematics

Phylogenomics has resolved major questions in plant evolution:

- **Angiosperm phylogeny**: the APG classification is based on phylogenomic analyses of hundreds of genes — resolving the backbone of flowering plant relationships.
- **Fern phylogeny**: the PPG classification uses phylogenomic data to resolve the relationships among fern lineages.
- **Green algae**: phylogenomics has clarified the relationships among green algae and land plants — confirming that land plants are nested within streptophyte algae, with charophytes as the closest algal relatives.
- **Cryptic species**: phylogenomic data reveal species boundaries invisible to morphology.
- **Polyploidy and hybridization**: phylogenomics detects ancient and recent hybridization events.

## Future Directions

- **Pangenome phylogenetics**: using entire pangenomes rather than single reference genomes.
- **Single-cell phylogenomics**: resolving relationships within tissues or populations.
- **Machine learning**: automated alignment, orthology detection, and tree inference.
- **Integration with morphology**: combining genomic and morphological data for integrative taxonomy.

## Phylogenomic Workflow

A typical phylogenomic workflow:

1. **Taxon sampling**: choose species to represent the diversity of interest.
2. **Data generation**: sequence target loci, transcriptomes, or genomes.
3. **Orthology detection**: identify orthologous genes across species.
4. **Alignment**: align sequences for each gene.
5. **Gene tree estimation**: infer a tree for each gene.
6. **Species tree estimation**: use coalescent methods (e.g. ASTRAL) or concatenation to infer the species tree.
7. **Dating**: estimate divergence times using molecular clocks and fossil calibrations.
8. **Interpretation**: interpret the phylogeny in light of morphology, ecology, and biogeography.

## Phylogenomic Data Quality

Phylogenomic data quality depends on:

- **Taxon sampling**: dense sampling improves phylogenetic resolution.
- **Gene coverage**: more genes improve accuracy but increase computational demands.
- **Data quality**: sequencing errors, contamination, and paralogs can bias results.
- **Orthology**: correct identification of orthologs is essential; paralogs must be excluded.

Quality control is essential for phylogenomic analysis; automated pipelines and expert review help ensure data quality.

## Phylogenomics and Plant Systematics

Phylogenomics has revolutionized plant systematics:

- **Angiosperm phylogeny**: the APG classification is based on phylogenomic analyses.
- **Fern phylogeny**: the PPG classification uses phylogenomic data.
- **Green algae**: phylogenomics has clarified the relationships among green algae and land plants.
- **Cryptic species**: phylogenomic data reveal species boundaries invisible to morphology.
- **Polyploidy and hybridization**: phylogenomics detects ancient and recent hybridization events.

Phylogenomics is the current standard for plant phylogenetics; it provides unprecedented resolution of evolutionary relationships.

## Phylogenomics and Future Directions

Phylogenomics is rapidly evolving:

- **Pangenome phylogenetics**: using entire pangenomes.
- **Single-cell phylogenomics**: resolving relationships within tissues.
- **Machine learning**: automated alignment and tree inference.
- **Integration with morphology**: combining genomic and morphological data.

Phylogenomics will continue to revolutionize plant systematics; it is the current frontier of phylogenetic research.

## References

- Angiosperms353 Consortium. "353 nuclear loci for phylogenomic analysis of angiosperms." *Applications in Plant Sciences* 7(11): e01289, 2019.
- One Thousand Plant Transcriptomes Initiative. "One thousand plant transcriptomes and the phylogenomics of green plants." *Nature* 574: 679–685, 2019.
- Wickett, N. J., et al. "Phylotranscriptomic analysis of the origin and early diversification of land plants." *PNAS* 111(45): E4859–E4868, 2014.
- Judd, W. S., et al. *Plant Systematics: A Phylogenetic Approach*. 4th ed. Sinauer Associates, 2015.
- Degnan, J. H., and Rosenberg, N. A. "Gene tree discordance, phylogenetic inference and the multispecies coalescent." *Trends in Ecology & Evolution* 21(10): 621–631, 2006.
