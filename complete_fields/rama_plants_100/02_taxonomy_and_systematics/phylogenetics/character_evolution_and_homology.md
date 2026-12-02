---
title: Character Evolution and the Concept of Homology
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: phylogenetics
topic: character_evolution_and_homology
document_type: foundations
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/phylogenetics/character_evolution_and_homology.md
---

**Character evolution** is the study of how traits change over evolutionary time and how those changes inform phylogenetic relationships. **Homology** — similarity due to shared ancestry — is the fundamental concept underlying phylogenetic inference: shared derived characters (synapomorphies) indicate common ancestry, while similar characters arising independently (homoplasy) can mislead. This document explains homology, character coding, evolutionary models, and the challenges of inferring character evolution; see `cladistics.md`, `phylogenetic_trees.md`, `monophyly_paraphyly_polyphyly.md`, and `species_tree_vs_gene_tree.md`.

## Homology: The Foundation of Phylogenetics

**Homology** is similarity between structures or sequences that reflects shared ancestry rather than independent origin. Homologous characters are the evidence for phylogenetic relationships: a shared derived character (synapomorphy) indicates that two taxa inherited the trait from a common ancestor. Homology is established by:

- **Position**: structures in the same anatomical position are more likely homologous.
- **Development**: structures arising from the same developmental pathway are homologous.
- **Continuity**: structures connected by transitional forms are homologous.
- **Phylogenetic context**: characters that cluster on a phylogeny are more likely homologous.

Examples of homology in plants: the stamen and carpel are homologous as modified leaves (both derived from leaf-like structures); the fern leaf and seed plant leaf are homologous as vascular plant leaves; the chloroplast genes rbcL and matK are homologous across green plants.

## Types of Homology

- **Orthology**: genes or structures that diverged by speciation — the standard form of homology for phylogenetic analysis.
- **Paralogy**: genes or structures that diverged by gene duplication — paralogs can mislead phylogenetic analysis if treated as orthologs.
- **Xenology**: genes acquired by horizontal transfer — rare in plants but documented.
- **Serial homology**: repeated structures within an organism (e.g. leaflets, sepals) that are homologous to each other.

## Character Coding

Phylogenetic analysis requires characters to be coded as discrete states:

- **Binary characters**: presence/absence (0/1) — e.g. petals present or absent.
- **Multistate characters**: ordered or unordered states — e.g. leaf margin: entire (0), serrate (1), lobed (2).
- **Continuous characters**: measurements discretized into states — e.g. leaf length categories.
- **Molecular characters**: nucleotide or amino acid states at each position — thousands of characters per sequence.

Character coding choices affect tree topology; ordered characters assume a directional sequence of change, unordered characters allow any transition.

## Homoplasy and Convergent Evolution

**Homoplasy** is similarity not due to shared ancestry — the enemy of phylogenetic inference:

- **Convergent evolution**: unrelated taxa evolve similar traits in similar environments — e.g. succulence in cacti and euphorbias, wind-dispersed seeds in many groups.
- **Parallel evolution**: related taxa evolve similar traits independently — e.g. loss of petals in multiple lineages.
- **Reversal**: a trait evolves back to an ancestral state — e.g. re-evolution of woodiness in herbaceous lineages.
- **Homoplasy in molecular data**: nucleotide sites can evolve convergently, especially under selection or saturation.

Homoplasy is detected by mapping characters onto trees and identifying characters requiring multiple evolutionary changes; parsimony analysis penalizes homoplasy by minimizing total changes.

## Models of Character Evolution

Different models describe how characters change over time:

- **Parsimony**: assumes the fewest changes; no explicit model of rates or probabilities.
- **Maximum likelihood**: uses explicit models of nucleotide or morphological evolution — e.g. the GTR model for DNA, Mk model for morphology.
- **Bayesian models**: estimate parameters (rates, probabilities) as part of the analysis — the current standard.

Models account for rate variation among sites (gamma distribution), among lineages (autocorrelated or uncorrelated rates), and among character types.

## Ancestral State Reconstruction

**Ancestral state reconstruction** infers the character states of ancestral nodes on a phylogeny:

- **Maximum parsimony**: the ancestral state requiring the fewest changes.
- **Maximum likelihood**: the state maximizing the likelihood of the observed data.
- **Bayesian**: the posterior probability distribution of states at each node.

Ancestral reconstruction reveals how traits evolved — e.g. the origin of flowers, the loss of vessels in some lineages, the evolution of CAM photosynthesis.

## Challenges in Character Evolution

- **Character independence**: characters are often correlated (e.g. flower size and pollinator type); treating them as independent can overweight certain traits.
- **Developmental constraints**: some characters cannot evolve independently due to developmental linkage.
- **Inadequate sampling**: missing taxa or characters can bias ancestral reconstructions.
- **Deep time**: ancient divergences may be saturated with homoplasy, obscuring early relationships.

## Serial Homology and Deep Homology

**Serial homology** refers to repeated structures within an organism that are homologous to each other — e.g. leaflets on a compound leaf, sepals and petals in a flower, or the repeated segments of a grass spikelet. Serial homology is important because it explains how complex structures evolve through duplication and modification of simpler ones.

**Deep homology** refers to homology that extends across broad taxonomic groups — e.g. the genetic toolkit for flower development (ABC model genes) is shared between angiosperms and gymnosperms, suggesting a deep evolutionary origin of floral development. Deep homology reveals that apparently different structures may share a common genetic basis.

## Character Independence and Correlation

Characters are often correlated — e.g. flower size and pollinator type, leaf size and light environment. Treating correlated characters as independent can overweight certain traits and bias phylogenetic analysis. Methods for dealing with character correlation include:

- **Character weighting**: downweighting characters that are correlated or prone to homoplasy.
- **Partitioned analysis**: analyzing different character sets separately.
- **Model-based methods**: using models that account for rate variation and correlation.

## Character Evolution and Adaptation

Character evolution reveals adaptation:

- **Ancestral state reconstruction**: infers the character states of ancestors.
- **Rate of evolution**: some characters evolve rapidly, others slowly.
- **Convergence**: unrelated taxa evolve similar traits in similar environments.
- **Trade-offs**: fundamental trade-offs between traits (e.g. growth vs. defense).

Character evolution is the mechanism by which adaptation occurs; it is the basis of evolutionary biology.

## Homology and Phylogenetic Inference

Homology is the foundation of phylogenetic inference:

- **Shared derived characters**: synapomorphies indicate common ancestry.
- **Shared ancestral characters**: symplesiomorphies do not define natural groups.
- **Homoplasy**: convergent evolution can mislead phylogenetic analysis.
- **Character coding**: characters must be coded accurately for phylogenetic analysis.

Homology is the conceptual foundation of cladistics and modern phylogenetics.

## References

- Wiley, E. O., and Lieberman, B. S. *Phylogenetics: Theory and Practice of Phylogenetic Systematics*. 2nd ed. Wiley-Liss, 2011.
- Felsenstein, J. *Inferring Phylogenies*. Sinauer Associates, 2004.
- Judd, W. S., et al. *Plant Systematics: A Phylogenetic Approach*. 4th ed. Sinauer Associates, 2015.
- Simpson, M. G. *Plant Systematics*. 3rd ed. Elsevier, 2019.
- Ridley, M. *Evolution*. 4th ed. Wiley-Blackwell, 2015.
