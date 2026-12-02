---
title: Ranks and Their Limitations
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: classification
topic: ranks_and_their_limitations
document_type: taxonomy
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/classification/ranks_and_their_limitations.md
---

A **rank** is a labeled level in the taxonomic hierarchy — species, genus, family, order, class, phylum, kingdom, domain — used to organize biological diversity into nested groups. Ranks give botanists a shared vocabulary for discussing groups at comparable levels of generality, but they are among the most criticized constructs in systematics because they impose discrete labels on continuous evolutionary branching. This document defines the rank system, explains which ranks are objective and which are arbitrary, and reviews the major debates about rank-based classification.

## What a Rank Is

Formally, a **rank** is a level in a hierarchy to which a taxon is assigned. Taxa are named groups; ranks are the positions they occupy. The International Code of Nomenclature for algae, fungi, and plants (ICNafp) regulates the **names** of taxa but deliberately does **not** regulate ranks: it does not define what makes a group a family versus an order, nor does it require that groups of a given rank be comparable in size, age, or morphological divergence. This is a crucial point — the Code governs nomenclature, not classification. Classification (the arrangement of taxa into groups and ranks) is left to scientific judgment.

## The Rank Series

The standard descending series, with approximate scope in plants:

| Rank | Typical suffix/format | Plant examples |
|---|---|---|
| Domain | — | Eukarya |
| Kingdom | — | Viridiplantae |
| Phylum | -phyta | Streptophyta, Chlorophyta, Magnoliophyta |
| Class | -opsida, -phyceae | Liliopsida, Phaeophyceae |
| Order | -ales | Poales, Lamiales, Fagales |
| Family | -aceae | Poaceae, Fabaceae, Asteraceae |
| Genus | capitalized, italicized | *Quercus*, *Oryza* |
| Species | binomial | *Quercus robur* L. |
| Subspecies | subsp. | *Arabidopsis thaliana* subsp. *halleri* |
| Variety | var. | *A. thaliana* var. *francisca* |
| Form | f. | e.g., *Salix* spp. f. *argentea* |

Between major ranks, **intermediate ranks** — superorder, suborder, superfamily, tribe, subtribe, section, series, subgenus — are used as needed, creating a flexible but sometimes crowded hierarchy. The total number of ranks in a given classification varies by group and author.

## Which Ranks Are Objective?

- **Species** is the only rank with a quasi-biological definition: a species is a hypothesis of a diagnosable, reproductively or genetically cohesive lineage (see `species_concept` discussions in `../species_profiles/` and `../../04_plant_evolution/speciation_and_diversification/`). Even here, species concepts (biological, phylogenetic, morphological, ecological) disagree, so species rank is "objective" only relative to a chosen species concept.
- **Genus** has a practical but not strict definition: a genus is a monophyletic group of species that is morphologically and ecologically coherent enough to be recognizable as a unit. Genera are smaller and more numerous than families, but there is no fixed size threshold.
- **Ranks above genus** (family, order, class, phylum, kingdom, domain) have no objective criteria whatsoever. Their boundaries are determined by convention, historical usage, and the desire for a manageable number of groups at each level.

## The Rank Problem in Modern Systematics

Phylogenetic classification faces a structural problem: a **clade** (monophyletic group) can contain any number of nested subclades, and clades do not come in natural size categories. A phylogeny might show that angiosperms contain ~64 orders (APG IV) that are all roughly comparable in age and species richness, but the number of orders within each family varies enormously. If ranks are assigned by convention, one must decide where to "cut" the continuous branching tree — and different reasonable choices produce different classifications.

This has led to several positions:

1. **Rank-based phylogenetic classification (current mainstream).** Retain ranks for communication, assign them by convention to clades, and accept that ranks are not comparable units. This is the approach of APG, PPG, and most modern floras.
2. **Rank-free / phylocode-style classification.** Some systematists (e.g., supporters of the PhyloCode) argue ranks should be abandoned entirely in favor of naming clades directly. This has not been widely adopted in botany because ranks remain useful for databases, keys, and communication.
3. **Hybrid approaches.** Some groups use ranks only where they are stable and rely on clade names elsewhere.

## Practical Consequences of Rank Ambiguity

- **Inconsistent circumscription.** The same rank label (e.g., "family") may denote groups differing by orders of magnitude in species number or divergence time. *Asteraceae* has ~32,000 species; *Rafflesiaceae* has ~20.
- **Taxonomic instability.** As phylogenies improve, groups move between ranks or are split/merged, causing name changes that ripple through literature and databases.
- **Communication across scales.** A researcher studying "families" in two different groups may unknowingly compare entities of very different evolutionary depth.

## Recommendation for This Corpus

Because ranks are conventional, corpus documents should always specify the classification system and authority used (e.g., APG IV for angiosperm orders, PPG I for ferns, Chase & Reveal for gymnosperms) and the date of adoption, so that claims about group membership are interpretable. Where a group is paraphyletic, the document should say so explicitly rather than implying monophyly.

## Historical Inflation and Deflation of Ranks

Ranks have inflated and deflated repeatedly as taxonomy developed. In the nineteenth and early twentieth centuries, ranks multiplied: subclasses, superorders, tribes, sections, and series proliferated as taxonomists sought to express every nuance of similarity. The APG era reversed this trend — ranks above family were largely abandoned in favor of clade names because molecular phylogenies showed that traditional high ranks had little phylogenetic meaning. Families, however, were retained and revised extensively: hundreds of traditional families were split or merged as phylogenies resolved relationships (e.g. the dissolution of traditional Liliaceae into numerous smaller families).

## Ranks and Monophyly: The Interaction

Rank decisions interact with monophyly requirements. When a family is found to be paraphyletic, systematists must either split it into monophyletic families or expand it to include the descendants that render it monophyletic. The choice depends on stability and utility: splitting a large, well-known family (e.g. traditional Liliaceae) causes disruption, while lumping small families into larger ones may obscure important distinctions. APG IV made these trade-offs explicitly, merging some families and splitting others based on phylogenetic evidence and nomenclatural stability.

## Ranks and Informal Clades

Modern plant classification increasingly uses **informal clade names** instead of formal ranks for higher-level groups. Names like "rosids," "asterids," "monocots," "eudicots," and "core eudicots" are widely used but are not formally ranked in the ICN. This reflects the tension between the Linnaean hierarchy (which requires discrete ranks) and phylogenetic reality (which is a continuous branching diagram). Clade names provide phylogenetic information without committing to arbitrary rank boundaries; formal ranks are retained where they serve practical purposes (families, orders, genera, species).

The corpus adopts this hybrid approach: formal ranks are used where established (families, orders, genera, species), and informal clade names are used for higher-level relationships where formal ranks are inadequate or contested.

## Rank Inflation and Deflation: Historical Patterns

Ranks have inflated and deflated repeatedly:

- **Nineteenth century**: ranks multiplied as taxonomy expanded — subclasses, superorders, tribes, sections, and series proliferated.
- **APG era**: ranks above family were largely abandoned in favor of clade names.
- **Modern**: families, orders, genera, and species ranks are retained; higher ranks are informal.

This pattern reflects the tension between the Linnaean hierarchy and phylogenetic reality; ranks are retained where they serve practical purposes but abandoned where they lack phylogenetic meaning.

## Ranks and Nomenclature

Ranks determine name forms:

- **Family names**: end in *-aceae* (or conserved alternatives).
- **Order names**: end in *-ales*.
- **Class names**: various suffixes (*-opsida*, *-phyceae*, *-mycetes*).
- **Genus and species**: binomials governed by the ICN.

Rank changes affect names; when a taxon is moved between ranks, its name may change accordingly.

## References

- Simpson, M.G. *Plant Systematics*, 3rd ed., Academic Press, 2019.
- Judd, W.S. et al. *Plant Systematics: A Phylogenetic Approach*, 4th ed., Sinauer, 2016.
- APG IV. 2016. An update of the Angiosperm Phylogeny Group classification for the orders and families of flowering plants. *Botanical Journal of the Linnean Society* 181: 1–20.
- Chase, M.W. & Reveal, J.L. 2009. A phylogenetic classification of the land plants to accompany APG III. *Botanical Journal of the Linnean Society* 161: 122–127.
- de Queiroz, K. 2007. Species concepts and species delimitation. *Systematic Biology* 56: 879–886.
