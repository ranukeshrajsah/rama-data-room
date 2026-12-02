---
title: Phylogenomics and Molecular Phylogenetics Methods
corpus_id: animals
domain: 27_computational_zoology
subdomain: bioinformatics
topic: phylogenomics
document_type: methodology
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/bioinformatics/phylogenomics_pipeline.md
---

# Phylogenomics and Molecular Phylogenetics Methods

Phylogenomics — the use of genome-scale data to reconstruct evolutionary relationships — has revolutionized our understanding of animal evolution, resolving deep divergences that single-gene studies could not. This document describes the methods, from marker selection through tree inference and interpretation.

## Data types for phylogenomics

### Orthologous genes

Orthologs are genes related by speciation (as opposed to paralogs, related by duplication). Identifying orthologs across species is the first step. Tools include OrthoFinder, HaMStR, and BUSCO, which identify single-copy orthologs conserved across taxa.

### Universal single-copy orthologs (USCOs)

USCOs are genes present as single copies in all species of a clade. BUSCO provides lineage-specific sets (e.g., vertebrata_odb10, mammalia_odb10). USCOs are ideal for phylogenomics because they are present across all taxa and evolve at rates suitable for deep phylogenetics.

### Ultraconserved elements (UCEs)

UCEs are genomic regions conserved across distantly related species (e.g., >200 bp with 100% identity across vertebrates). They evolve slowly in their cores but have variable flanking regions, providing both deep and shallow phylogenetic signal. UCEs are widely used in vertebrate and insect phylogenomics.

### Anchored hybrid enrichment (AHE)

AHE targets conserved genomic regions flanked by variable regions, capturing both deep and shallow signal. It is used when UCEs are unavailable or insufficient.

### Whole-genome data

Whole-genome alignments provide the most data but require substantial computational resources. Methods include alignment-free approaches (k-mer based) and supermatrix or supertree approaches.

## Sequence alignment

Multiple sequence alignment (MSA) aligns homologous positions across species. For protein-coding genes, amino-acid alignment is preferred over nucleotide alignment because it reduces saturation (multiple substitutions at the same site). Tools include MAFFT, MUSCLE, and PRANK (phylogeny-aware alignment). Alignment quality is critical; misaligned regions can produce spurious phylogenetic signal.

For UCEs and other non-coding regions, nucleotide alignment is used, with flanking regions often more informative than cores.

## Substitution models

Substitution models describe the process of nucleotide or amino-acid change over time. Key parameters include:

- **Substitution rates**: probability of change between states (nucleotides or amino acids).
- **Rate heterogeneity**: variation in evolutionary rate across sites (modelled with gamma distribution, +Γ).
- **Invariant sites**: proportion of sites that never change (+I).
- **Partitioning**: different genes or regions may evolve at different rates; partitioned models assign separate parameters to each partition.

Model selection uses information criteria (AIC, BIC) or likelihood ratio tests. Common models include GTR+Γ+I for nucleotides and LG+Γ+I or similar for amino acids.

## Tree inference

### Maximum likelihood (ML)

ML finds the tree that maximizes the probability of the observed data given the model. Tools include RAxML-NG, IQ-TREE, and GARLI. ML is fast and statistically consistent; branch support is assessed with bootstrap replicates or SH-like approximate likelihood ratio test.

### Bayesian inference

Bayesian methods sample from the posterior distribution of trees and model parameters using Markov chain Monte Carlo (MCMC). Tools include MrBayes and BEAST. Bayesian methods provide posterior probabilities for clades and can incorporate prior information (e.g., fossil calibrations for divergence dating). They are computationally intensive but provide richer uncertainty estimates.

### Parsimony

Parsimony finds the tree requiring the fewest evolutionary changes. It is fast but statistically inconsistent under certain conditions and sensitive to long-branch attraction. Rarely used for phylogenomics.

### Distance methods

Distance methods (neighbor-joining, UPGMA) build trees from pairwise distances. They are fast but less accurate than ML or Bayesian methods. UPGMA assumes a molecular clock and is generally not used for phylogenetics.

## Species tree vs. gene tree

Individual genes may have different evolutionary histories due to incomplete lineage sorting, hybridization, or horizontal gene transfer. Species tree methods account for this by modelling multiple gene trees simultaneously:

- **Coalescent-based methods**: *BEAST, *BEAST2, STACEY, and ASTRAL model the coalescent process to infer species trees from gene trees.
- **Supermatrix approach**: concatenates all genes into one alignment and infers a single tree; assumes all genes share the same history.
- **Supernetworks**: represent conflicting signals from different genes.

The choice between concatenation and coalescent methods depends on the amount of discordance and the evolutionary timescale.

## Divergence dating

Molecular clocks estimate divergence times by calibrating substitution rates with fossil evidence. Methods include:

- **Relaxed molecular clocks**: allow rates to vary across lineages (uncorrelated or autocorrelated).
- **Fossil calibration**: specifying minimum and maximum ages for nodes based on fossil evidence.
- **Total-evidence dating**: combining molecular and morphological data in a single analysis.

Divergence dates are estimates with uncertainty; they depend on fossil calibration quality and model assumptions.

## Assessing phylogenetic signal

Phylogenetic signal measures how much trait variation is explained by phylogeny. Methods include Blomberg's K, Pagel's λ, and phylogenetic signal tests in comparative analyses. Low signal suggests convergent evolution or rapid trait evolution.

## Challenges and pitfalls

- **Incomplete lineage sorting**: ancestral polymorphism can cause gene trees to differ from species trees, especially for rapid radiations.
- **Hybridization and introgression**: gene flow between species can produce conflicting phylogenetic signal.
- **Horizontal gene transfer**: rare in animals but documented in some lineages (e.g., bdelloid rotifers, some nematodes).
- **Long-branch attraction**: rapidly evolving lineages may be incorrectly grouped due to convergent substitutions.
- **Model misspecification**: wrong substitution model or partitioning scheme can produce incorrect trees.
- **Missing data**: incomplete taxon sampling or gene coverage reduces accuracy.

## References

- Hillis, D. M., Moritz, C., & Mable, B. K. (Eds.). (1996). *Molecular Systematics* (2nd ed.). Sinauer.
- Edwards, S. V., Liu, L., & Pearl, D. K. (2007). High-resolution species trees without concatenation. *Proceedings of the National Academy of Sciences*, 104(14), 5936–5941.
- Mirarab, S., & Warnow, T. (2015). ASTRAL-II: coalescent-based species tree estimation with many hundreds of taxa and thousands of loci. *Bioinformatics*, 31(12), i44–i52.
- Ronquist, F., et al. (2012). MrBayes 3.2: efficient Bayesian phylogenetic inference and model choice across a large model space. *Systematic Biology*, 61(3), 539–542.
- Minh, B. Q., et al. (2020). IQ-TREE 2: new models and efficient methods for phylogenetic inference in the genomic era. *Molecular Biology and Evolution*, 37(5), 1530–1534.
