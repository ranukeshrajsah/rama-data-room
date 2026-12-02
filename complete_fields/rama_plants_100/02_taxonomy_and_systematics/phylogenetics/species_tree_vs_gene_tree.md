---
title: Gene Trees vs. Species Trees — Discordance and Reconciliation
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: phylogenetics
topic: species_tree_vs_gene_tree
document_type: method
biological_scale: genomic
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/phylogenetics/species_tree_vs_gene_tree.md
---

**Gene trees** show the evolutionary history of individual genes or loci; **species trees** show the evolutionary history of species (or other taxa). These trees can differ because genes within a species have their own histories — affected by incomplete lineage sorting, hybridization, gene duplication, and horizontal transfer. Understanding and reconciling gene tree discordance is essential for accurate phylogenetic inference, especially in phylogenomics where hundreds or thousands of genes are analyzed. This document explains the causes of discordance and the methods used to infer species trees; see `phylogenetic_trees.md`, `cladistics.md`, `phylogenomic_methods.md`, and `character_evolution_and_homology.md`.

## Why Gene Trees Differ from Species Trees

### Incomplete Lineage Sorting (ILS)

When two or more lineages diverge in rapid succession, ancestral polymorphisms may not have time to sort — different genes may retain different ancestral alleles, producing gene trees that differ from the species tree. ILS is especially common in rapid radiations (e.g. angiosperm diversification in the Early Cretaceous) and in groups with large effective population sizes.

### Hybridization and Introgression

Gene flow between diverging lineages can transfer genes from one species to another — a gene in species A may actually be more closely related to the homologous gene in species B than to other genes in species A. Hybridization is common in plants and can produce complex gene tree patterns.

### Gene Duplication and Loss

Duplicated genes (paralogs) evolve independently; if paralogs are mistaken for orthologs, gene trees will reflect duplication history rather than speciation history. Gene loss can also produce apparent discordance.

### Horizontal Gene Transfer (HGT)

Although rare in plants compared to prokaryotes, horizontal transfer of genes (e.g. from organelles or via parasitic plants) can produce gene trees that do not reflect organismal history.

### Rate Variation and Model Misspecification

Different genes evolve at different rates; if models fail to account for rate variation, gene trees may be biased.

## The Multispecies Coalescent

The **multispecies coalescent** (MSC) is the theoretical framework for understanding gene tree discordance under ILS. It models how ancestral lineages coalesce backward in time within populations, producing gene trees that differ from the species tree. The MSC is the basis of most modern species tree methods:

- **ASTRAL**: estimates the species tree that best fits a set of unrooted gene trees under the MSC — fast and scalable.
- ***BEAST** and **StarBEAST**: Bayesian methods that estimate species trees, divergence times, and population parameters simultaneously.
- **MP-EST** and **STELLS**: maximum likelihood species tree methods using triplets or quartets.
- **NJst**: a distance-based method using the average distance between species across genes.

## Methods for Detecting Discordance

- **Gene tree concordance factors**: the proportion of gene trees supporting each branch of the species tree.
- **Internode certainty**: measures the consistency of gene trees for each internal branch.
- **Phylogenetic networks**: visualize reticulate relationships when discordance is due to hybridization.
- **D-statistics (ABBA-BABA tests)**: detect introgression by comparing allele frequency patterns.
- **PhyloNet**: methods for inferring phylogenetic networks from gene trees.

## Practical Implications for Plant Systematics

Gene tree discordance has major implications:

- **Species delimitation**: discordant gene trees may indicate ongoing speciation, hybridization, or cryptic species — see `identification_uncertainty.md`.
- **Phylogenetic inference**: concatenation can produce misleading trees when discordance is high; species tree methods are preferred.
- **Polyploidy and hybridization**: allopolyploids contain genes from multiple parents; phylogenomic analysis must account for this.
- **Deep divergences**: ancient radiations (e.g. angiosperms, ferns) show high discordance due to ILS.

## Examples in Plants

- **Angiosperms**: the rapid diversification of major lineages produced extensive ILS; phylogenomic studies using hundreds of genes and species tree methods have resolved the backbone.
- **Ferns**: the PPG classification uses phylogenomic data; discordance among gene trees reflects rapid radiation and hybridization.
- **Orchids**: extensive hybridization and polyploidy produce complex gene tree patterns.
- **Grasses**: rapid diversification and hybridization produce discordant gene trees.

## Detecting and Quantifying Discordance

Several methods quantify gene tree discordance:

- **Concordance factors**: the proportion of gene trees supporting each branch — low concordance indicates discordance.
- **Internode certainty**: measures the consistency of gene trees for each internal branch.
- **Phylogenetic networks**: visualize reticulate relationships when discordance is due to hybridization.
- **D-statistics**: detect introgression by comparing allele frequency patterns.
- **Gene tree-species tree reconciliation**: identify which gene trees conflict with the species tree and why.

## Species Tree Methods in Detail

Species tree methods use different approaches:

- **ASTRAL**: uses unrooted gene trees and quartet frequencies — fast and scalable.
- ***BEAST/StarBEAST**: Bayesian methods that estimate species trees and divergence times simultaneously.
- **MP-EST**: maximum likelihood method using triplets.
- **STELLS**: maximum likelihood method using quartets.
- **NJst**: distance-based method using average distances between species.

The choice depends on dataset size, available computing power, and whether divergence times are needed.

## Gene Tree Discordance and Speciation

Gene tree discordance is particularly common during speciation:

- **Incomplete lineage sorting**: ancestral polymorphisms may not sort before speciation is complete.
- **Hybridization**: gene flow between diverging lineages produces conflicting gene trees.
- **Polyploidy**: allopolyploids contain genes from multiple parents.
- **Rapid radiation**: rapid diversification produces short internal branches and unresolved relationships.

Gene tree discordance is a fundamental challenge for phylogenetic inference; species tree methods are essential for accurate reconstruction.

## Gene Tree Discordance and Hybridization

Hybridization produces complex gene tree patterns:

- **Introgression**: gene flow between diverging lineages.
- **Allopolyploidy**: polyploid species contain genes from multiple parents.
- **Hybrid speciation**: new species arise from hybridization.
- **Reticulate evolution**: networks rather than trees better represent relationships.

Hybridization is common in plants; phylogenetic networks may be more appropriate than trees for some groups.

## Species Tree Estimation in Practice

Species tree methods are used in practice:

- **ASTRAL**: fast and scalable — used for large phylogenomic datasets.
- ***BEAST**: Bayesian methods that estimate species trees and divergence times.
- **MP-EST**: maximum likelihood method using triplets.
- **STELLS**: maximum likelihood method using quartets.

The choice depends on dataset size, computing power, and whether divergence times are needed.

## References

- Degnan, J. H., and Rosenberg, N. A. "Gene tree discordance, phylogenetic inference and the multispecies coalescent." *Trends in Ecology & Evolution* 21(10): 621–631, 2006.
- Mirarab, S., and Warnow, T. "ASTRAL: genome-scale coalescent-based species tree estimation." *Bioinformatics* 31(17): i44–i52, 2015.
- Edwards, S. V. "Is a new and general theory of molecular systematics emerging?" *Evolution* 63(1): 1–19, 2009.
- One Thousand Plant Transcriptomes Initiative. "One thousand plant transcriptomes and the phylogenomics of green plants." *Nature* 574: 679–685, 2019.
- Judd, W. S., et al. *Plant Systematics: A Phylogenetic Approach*. 4th ed. Sinauer Associates, 2015.
