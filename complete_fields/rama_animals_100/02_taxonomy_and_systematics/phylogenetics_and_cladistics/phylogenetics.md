---
title: "Phylogenetics: Reconstructing Evolutionary History"
corpus_id: animals
domain: 02_taxonomy_and_systematics
subdomain: phylogenetics_and_cladistics
topic: phylogenetics
biological_scale: multi
evidence_type: consensus
document_type: methodology
geographic_scope: global
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/02_taxonomy_and_systematics/phylogenetics_and_cladistics/phylogenetics.md
---

Phylogenetics is the branch of systematics concerned with reconstructing evolutionary relationships among species. A phylogeny — commonly represented as a branching tree — hypothesizes which lineages share common ancestors and in what order they diverged. Phylogenies are the foundation of modern classification: they determine which groups are recognized as clades, which names are valid, and which traits are homologous. This document explains the principles, methods, and applications of phylogenetic inference.

## Why phylogenies matter

Phylogenies are not merely diagrams; they are hypotheses about evolutionary history that have practical consequences:

- **Classification:** clades — groups consisting of an ancestor and all its descendants — are the basis of modern taxonomy. Only groups that can be placed on a phylogeny are valid taxa.
- **Homology assessment:** phylogenies allow researchers to distinguish homologous traits (shared ancestry) from analogous traits (convergent evolution).
- **Character evolution:** phylogenies allow reconstruction of how traits evolved — when they arose, how often they were lost, and whether they are correlated with other traits.
- **Biogeography:** phylogenies, combined with distributional data, reveal the history of dispersal and vicariance.
- **Conservation:** phylogenetic diversity — the amount of evolutionary history represented by a set of species — is used to prioritize conservation efforts.

## Phylogenetic trees: reading and interpreting

A phylogenetic tree consists of **nodes** (branching points representing common ancestors), **branches** (lines representing lineages), and **tips** (terminal nodes representing extant or extinct taxa). Key concepts include:

- **Monophyly:** a clade that includes an ancestor and all its descendants. Monophyletic groups are the only valid taxa under phylogenetic classification.
- **Paraphyly:** a group that includes an ancestor but not all its descendants (e.g., "Reptilia" without birds).
- **Polyphyly:** a group that does not include the common ancestor of its members (e.g., "warm-blooded animals" including birds and mammals but not their common ancestor).
- **Sister groups:** two clades that share a common ancestor and are each other's closest relatives.
- **Outgroup:** a taxon used to root the tree — it is known to be outside the group of interest and helps polarize character states.

Trees can be **rooted** (showing the direction of evolution from ancestor to descendants) or **unrooted** (showing only relationships among taxa, not their evolutionary direction). Rooting requires an outgroup or an assumption about the direction of character evolution.

## Sources of phylogenetic data

Phylogenies are reconstructed from two broad categories of data:

### Morphological data

Morphological characters — observable structures and their variations — were the traditional basis of phylogenetics. They include:

- **External morphology:** body size, shape, color, and other external features.
- **Internal anatomy:** skeletal, muscular, nervous, and organ systems.
- **Development:** embryonic and larval structures.
- **Behavior:** mating displays, vocalizations, and other behaviors.
- **Fossil data:** extinct taxa provide crucial information about ancestral states.

Morphological data are limited by subjectivity (what counts as a character?), homoplasy (convergent evolution), and the inability to observe many characters in extinct taxa.

### Molecular data

Molecular data — DNA, RNA, and protein sequences — have revolutionized phylogenetics. They include:

- **Nuclear genes:** protein-coding genes, ribosomal RNA genes, and other nuclear loci.
- **Mitochondrial DNA:** maternally inherited, useful for recent divergences.
- **Chloroplast DNA:** in plants, useful for photosynthetic organisms.
- **Whole genomes:** increasingly used for phylogenomics.
- **Gene expression data:** used in evo-devo and comparative genomics.

Molecular data are objective (characters are discrete nucleotide or amino acid states), abundant (thousands of characters per genome), and applicable to all taxa. However, they are subject to homoplasy (e.g., saturation at deep divergences), model assumptions, and the challenge of selecting appropriate genes and models.

## Methods of phylogenetic inference

### Parsimony

Maximum parsimony selects the tree that requires the fewest evolutionary changes to explain the observed data. It is intuitive and computationally simple but can be inconsistent under certain conditions (e.g., long-branch attraction).

### Distance methods

Distance methods — such as neighbor-joining and UPGMA — compute pairwise distances between taxa (based on sequence differences or morphological distances) and construct trees that minimize total branch length. They are fast but less accurate than character-based methods.

### Maximum likelihood

Maximum likelihood selects the tree and model parameters that maximize the probability of observing the data given the tree. It is statistically rigorous and widely used but computationally intensive.

### Bayesian inference

Bayesian inference uses Bayes' theorem to estimate the posterior probability of trees given the data and a prior model. It provides measures of uncertainty (posterior probabilities) and is increasingly popular due to advances in computation.

### Phylogenomics

Phylogenomics — the use of genome-scale data for phylogenetic inference — has transformed the field. By analyzing thousands of genes simultaneously, researchers can resolve relationships that were previously uncertain. However, phylogenomics also reveals widespread gene tree discordance — different genes may have different evolutionary histories due to incomplete lineage sorting, hybridization, or horizontal gene transfer.

## Assessing confidence

Phylogenetic trees are hypotheses, not facts. Confidence is assessed through:

- **Bootstrap support:** resampling the data with replacement and reconstructing trees; the proportion of replicates supporting a clade is the bootstrap value.
- **Bayesian posterior probabilities:** the probability of a clade given the data and model.
- **Bremer support (decay index):** the number of extra steps required to collapse a clade.
- **Jackknife support:** similar to bootstrap but removes one character at a time.

High support does not guarantee correctness; it only indicates that the data strongly support a particular tree under the assumed model.

## Applications of phylogenetics

### Classification

Phylogenies determine which groups are recognized as clades and thus as valid taxa. This has led to major changes in animal classification, including:

- The recognition of Ecdysozoa and Lophotrochozoa as major protostome clades.
- The abandonment of "Reptilia" as a paraphyletic group (now includes birds).
- The recognition of Chordata as a deuterostome clade.

### Character evolution

Phylogenies allow reconstruction of how traits evolved. Questions include:

- When did a trait originate?
- How many times has it evolved independently?
- Is it correlated with other traits?
- Has it been lost?

### Biogeography

Phylogenies, combined with distributional data, reveal the history of dispersal and vicariance. They can test hypotheses about continental drift, island colonization, and the timing of diversification.

### Conservation

Phylogenetic diversity — the amount of evolutionary history represented by a set of species — is used to prioritize conservation. Species that are the sole representatives of ancient lineages (e.g., the coelacanth) are considered more valuable than species that are closely related to many others.

## Uncertainty and challenges

Phylogenetics faces several challenges:

- **Incomplete taxon sampling:** missing taxa can lead to incorrect trees.
- **Homoplasy:** convergent evolution and reversals can mislead phylogenetic inference.
- **Model misspecification:** incorrect models can lead to incorrect trees.
- **Gene tree discordance:** different genes may have different histories.
- **Rapid diversification:** hard polytomies (unresolved branching) can occur when lineages diversify rapidly.
- **Extinct taxa:** fossils are essential for rooting trees and understanding ancestral states but are often difficult to place.

Despite these challenges, phylogenetics has transformed our understanding of animal diversity and evolution. It is the foundation of modern systematics and the framework within which all other zoological research operates.

## Phylogenetic methods in more detail

### Parsimony analysis

Maximum parsimony selects the tree requiring the fewest evolutionary changes. It works well when rates of evolution are low and homoplasy is limited, but it can be inconsistent when rates are high or when there is substantial homoplasy. Parsimony is still widely used for morphological data and for quick analyses.

### Distance methods

Distance methods compute pairwise distances between taxa — either from sequence differences (e.g., p-distance, Kimura 2-parameter) or from morphological differences — and build trees that minimize total branch length. Neighbor-joining is the most widely used distance method; it is fast and produces reasonable trees for many datasets, though it does not use the full character information.

### Maximum likelihood

Maximum likelihood evaluates trees by computing the probability of the observed data given each tree and a model of evolution. The tree with the highest likelihood is preferred. ML is statistically rigorous and widely used, but it requires specifying a model of evolution and is computationally intensive for large datasets.

### Bayesian inference

Bayesian inference uses Bayes' theorem: posterior probability of a tree ∝ likelihood × prior probability. It samples trees using Markov chain Monte Carlo (MCMC) methods and provides posterior probabilities for clades. Bayesian methods are increasingly popular because they provide measures of uncertainty and can incorporate prior information.

### Coalescent methods

Coalescent methods model the process by which gene lineages coalesce backward in time to a common ancestor. They account for incomplete lineage sorting — the phenomenon where gene trees differ from the species tree because of rapid speciation. Coalescent methods are essential for phylogenomics, where different genes may have different histories.

## Phylogenetic networks

Not all evolutionary histories are trees. Hybridization, horizontal gene transfer, and incomplete lineage sorting can produce reticulate (network-like) relationships that cannot be represented by a bifurcating tree. Phylogenetic networks represent these complex relationships and are increasingly used in phylogenomics.

## Fossil calibration and divergence times

Phylogenetic trees show relationships but not necessarily times. To estimate divergence times, researchers use molecular clocks calibrated by fossil evidence. The process involves:

1. **Choosing calibration points:** fossils or geological events that provide minimum or maximum ages for divergences.
2. **Relaxed molecular clock models:** models that allow rates of molecular evolution to vary among lineages.
3. **Bayesian or likelihood estimation:** statistical methods to estimate divergence times and their uncertainty.

Divergence time estimates are crucial for understanding the timing of evolutionary events, such as the origin of animals, the Cambrian explosion, and major radiations.

## Phylogenetics and classification

Phylogenetics has transformed classification. Modern classification aims to recognize only monophyletic groups (clades) as taxa. This has led to:

- **Abandonment of paraphyletic groups:** groups that exclude some descendants (e.g., "Reptilia" without birds) are no longer recognized as formal taxa.
- **Recognition of new clades:** molecular data have revealed new clades such as Ecdysozoa and Lophotrochozoa.
- **Rank-free classification:** some authors advocate abandoning Linnaean ranks entirely and using only clade names.

## References

- Felsenstein, J. (2004). *Inferring Phylogenies*. Sinauer Associates.
- Hillis, D. M., Moritz, C. & Mable, B. K. (eds.) (1996). *Molecular Systematics*, 2nd ed. Sinauer Associates.
- Yang, Z. & Rannala, B. (2012). Molecular phylogenetics: principles and practice. *Nature Reviews Genetics*, 13(5), 303–314.
- Hedges, S. B. & Kumar, S. (2009). *The Timetree of Life*. Oxford University Press.
- Wiens, J. J. (2003). Missing data, incomplete taxa, and phylogenetic accuracy. *Systematic Biology*, 52(4), 528–538.
- Rokas, A. & Carroll, S. B. (2006). Bushes in the tree of life. *PLoS Biology*, 4(12), e352.
- Delsuc, F., Brinkmann, H. & Philippe, H. (2005). Phylogenomics and the reconstruction of the tree of life. *Nature Reviews Genetics*, 6(5), 361–375.
- Xia, X. (2013). *Molecular Evolution and Phylogenetics*. Oxford University Press.
- Nei, M. & Kumar, S. (2000). *Molecular Evolution and Phylogenetics*. Oxford University Press.
