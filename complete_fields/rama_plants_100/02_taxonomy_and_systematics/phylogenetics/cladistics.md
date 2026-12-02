---
title: Cladistics and Phylogenetic Systematics
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: phylogenetics
topic: cladistics
document_type: method
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/phylogenetics/cladistics.md
---

**Cladistics** is the school of phylogenetic systematics founded by Willi Hennig (1950, 1966) that classifies organisms strictly by shared ancestry — grouping taxa into **clades** (monophyletic groups) defined by shared derived characters (**synapomorphies**). Cladistics replaced earlier systems based on overall similarity or evolutionary grades, and it is the foundation of modern plant classification: the APG and PPG classifications are cladistic, organizing all land plants and green algae into monophyletic groups supported by phylogenetic analysis. This document describes the principles, methods, and criticisms of cladistics; see `phylogenetic_trees.md`, `character_evolution_and_homology.md`, `monophyly_paraphyly_polyphyly.md`, and `species_tree_vs_gene_tree.md`.

## Hennig's Principles

Willi Hennig's *Grundzüge einer Theorie der Phylogenetischen Systematik* (1950; English translation *Phylogenetic Systematics*, 1966) established the principles:

- **Monophyly**: a natural group must include a common ancestor and all its descendants. Groups that exclude descendants (paraphyletic) or include unrelated taxa (polyphyletic) are artificial.
- **Synapomorphy**: shared derived characters define clades; shared ancestral characters (**symplesiomorphies**) do not define natural groups.
- **Character polarization**: characters must be polarized — determining which state is ancestral and which derived — using outgroups, fossil evidence, or evolutionary models.
- **Cladogram**: the branching diagram showing hypothesized relationships, with branch lengths initially arbitrary (later used for divergence times).

## Cladistic Method

Cladistic analysis proceeds through several steps:

1. **Taxon selection**: choose the taxa to be analyzed and appropriate outgroups to root the tree.
2. **Character coding**: select morphological, anatomical, or molecular characters; code each taxon for each character state.
3. **Polarization**: determine ancestral vs. derived states — traditionally by outgroup comparison, now by maximum likelihood or Bayesian models.
4. **Parsimony analysis**: find the tree(s) requiring the fewest character changes (most parsimonious); multiple equally parsimonious trees may exist.
5. **Character weighting**: some characters may be weighted more heavily (e.g. molecular characters, or characters less prone to homoplasy).
6. **Tree evaluation**: assess support with bootstrap, jackknife, Bremer support, or Bayesian posterior probabilities.

Modern cladistics uses **molecular phylogenetics** — DNA sequence data analyzed by maximum likelihood, maximum parsimony, or Bayesian methods — which has largely replaced morphology-only analyses for most plant groups.

## Cladograms and Trees

A **cladogram** shows branching relationships without branch lengths (or with arbitrary lengths); a **phylogenetic tree** may include branch lengths representing genetic distance or divergence time. Cladograms are read as hypotheses of relationship: taxa sharing a more recent common ancestor are more closely related. The position of a node represents a hypothesized ancestral lineage; the branches represent descendant lineages.

## Cladistics vs. Traditional Classification

Cladistics fundamentally changed plant classification:

- **From grades to clades**: traditional classifications grouped organisms by evolutionary grades (e.g. "ferns," "gymnosperms") that are paraphyletic; cladistics requires monophyletic groups.
- **From similarity to ancestry**: traditional keys used overall similarity; cladistics uses shared derived characters.
- **From ranks to clades**: the Linnaean hierarchy (family, order, class) was retained but reinterpreted as clades; ranks became less important than monophyly.

The APG classification of angiosperms, the PPG classification of ferns, and the modern classification of green algae are all cladistic — they organize taxa into monophyletic groups supported by phylogenetic analysis.

## Criticisms and Limitations

Cladistics has faced several criticisms:

- **Character dependence**: characters are not always independent; correlated characters can overweight certain traits.
- **Homoplasy**: convergent evolution produces similar characters in unrelated taxa — homoplasy can mislead parsimony analysis.
- **Character choice**: the selection of characters and their coding is subjective; different character sets may produce different trees.
- **Molecular vs. morphological conflict**: molecular and morphological data sometimes conflict; reconciling them is an ongoing challenge.
- **Species vs. gene trees**: gene trees may not reflect species relationships due to incomplete lineage sorting, hybridization, or horizontal gene transfer — see `species_tree_vs_gene_tree.md`.

## Cladistics in Practice: The APG Example

The Angiosperm Phylogeny Group (APG) classification is the clearest example of cladistics in action. APG I (1998) used molecular phylogenies to reorganize angiosperms into monophyletic groups, abandoning the traditional division into "monocots" and "dicots" (the latter now known to be paraphyletic). APG II (2003), APG III (2009), and APG IV (2016) refined the classification as more data became available. The APG classification demonstrates cladistic principles: it groups taxa by shared ancestry, recognizes only monophyletic groups, and uses informal clade names (e.g. "rosids," "asterids") where formal ranks are inadequate.

## Cladistics vs. Phenetics

Cladistics is often contrasted with **phenetics** — the school of taxonomy based on overall similarity rather than shared ancestry. Phenetics uses numerical methods to cluster taxa by overall similarity, regardless of evolutionary relationships. Cladistics, by contrast, requires that groups be monophyletic and based on shared derived characters. The cladistic approach has largely replaced phenetics in modern systematics because it provides a phylogenetically meaningful classification.

## Cladistics and Classification

Cladistics provides the framework for modern plant classification:

- **Monophyletic groups**: only clades are recognized as natural groups.
- **Shared derived characters**: synapomorphies define clades.
- **Phylogenetic trees**: cladograms and phylogenetic trees show hypothesized relationships.
- **Classification**: the Linnaean hierarchy is retained but reinterpreted as clades.

Cladistics has revolutionized plant systematics; it is the foundation of modern classification.

## Cladistics and Modern Phylogenetics

Modern phylogenetics builds on cladistics:

- **Molecular data**: DNA sequences provide thousands of characters.
- **Statistical methods**: maximum likelihood and Bayesian methods estimate trees probabilistically.
- **Genomic data**: phylogenomics uses hundreds or thousands of genes.
- **Species tree methods**: coalescent methods reconcile gene tree discordance.

Cladistics provided the conceptual framework; modern methods provide the data and statistical tools.

## Cladistics and Modern Systematics

Cladistics remains the foundation of modern plant systematics:

- **Monophyletic groups**: only clades are recognized as natural groups.
- **Shared derived characters**: synapomorphies define clades.
- **Phylogenetic trees**: cladograms and phylogenetic trees show hypothesized relationships.
- **Classification**: the Linnaean hierarchy is retained but reinterpreted as clades.

Cladistics has revolutionized plant systematics; it is the foundation of modern classification and will continue to guide plant taxonomy as molecular data improve.

## References

- Hennig, W. *Phylogenetic Systematics*. University of Illinois Press, 1966.
- Hennig, W. *Grundzüge einer Theorie der Phylogenetischen Systematik*. Deutscher.centralverlag, Berlin, 1950.
- Wiley, E. O., and Lieberman, B. S. *Phylogenetics: Theory and Practice of Phylogenetic Systematics*. 2nd ed. Wiley-Liss, 2011.
- Judd, W. S., et al. *Plant Systematics: A Phylogenetic Approach*. 4th ed. Sinauer Associates, 2015.
- Simpson, M. G. *Plant Systematics*. 3rd ed. Elsevier, 2019.
