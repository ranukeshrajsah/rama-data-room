---
title: Molecular Evolution and Phylogenetics in Animals
corpus_id: animals
domain: 08_animal_genetics_and_genomics
subdomain: population_evolutionary_genetics
topic: molecular-evolution-phylogenetics
accepted_names: Metazoa
taxonomic_rank: clade
document_type: foundations
biological_scale: population
geographic_scope: global — all animal lineages
confidence: high
last_reviewed: 2026-11-30
evidence_type: review
sources: see References section
corpus_path: complete_fields/rama_animals_100/08_animal_genetics_and_genomics/population_evolutionary_genetics/molecular_evolution_and_phylogenetics.md
---

# Molecular Evolution and Phylogenetics in Animals

Molecular evolution is the study of how DNA, RNA, and protein sequences change over time and how those changes reflect evolutionary history. Phylogenetics is the inference of evolutionary relationships from those sequences (or other data). Together they provide the framework for understanding animal diversity: every comparative claim in zoology — whether a trait is ancestral or derived, whether two species are closely related, when a lineage diverged — rests on phylogenetic inference. Molecular data have revolutionised animal systematics, resolving relationships that morphology alone could not, and revealing widespread convergent evolution, cryptic diversity, and unexpected relationships.

## Sources of molecular variation

Molecular variation in animals comes from the same mutational processes described in `molecular_genetics_and_mutation.md`: point mutations, indels, copy-number variants, and chromosomal rearrangements. For phylogenetics, the most useful markers are protein-coding genes (for their conserved function and predictable substitution patterns), ribosomal RNA genes (for their slow evolution and deep phylogenetic signal), and, increasingly, whole-genome data including noncoding regions, introns, and regulatory sequences. Different markers evolve at different rates: mitochondrial DNA evolves faster than nuclear DNA in most animals (though rates vary), and noncoding regions evolve faster than coding regions. The choice of marker depends on the phylogenetic depth being studied.

## Models of molecular evolution

Sequence evolution is modelled probabilistically. The simplest model is the Jukes–Cantor model (equal substitution rates among all four nucleotides); more realistic models allow for transition/transversion bias (e.g., HKY85), among-site rate variation (gamma distribution), and codon-position effects for protein-coding genes. For proteins, models account for the genetic code and amino-acid properties (e.g., JTT, WAG, LG, and site-heterogeneous models like CAT). Model choice matters: using an overly simple model can produce misleading trees, while overly complex models can overfit.

The molecular clock hypothesis — that substitutions accumulate at a roughly constant rate over time — underlies many divergence-time estimates. Strict clocks are unrealistic for most datasets; relaxed-clock models allow rates to vary among lineages and are now standard. Molecular clock estimates depend on calibration points (fossils, biogeographic events) and are sensitive to their choice and accuracy; divergence dates should be reported with confidence intervals and sensitivity analyses.

## Phylogenetic inference methods

Three main approaches dominate animal phylogenetics. **Distance methods** (e.g., neighbour-joining) compute pairwise distances and build trees by clustering; they are fast but less accurate than model-based methods. **Maximum parsimony** seeks the tree requiring the fewest evolutionary changes; it is intuitive but sensitive to long-branch attraction and homoplasy. **Maximum likelihood and Bayesian methods** explicitly model sequence evolution and are now standard; they can handle large datasets, complex models, and provide statistical support (bootstrap or posterior probabilities) for branches.

Phylogenomic approaches use thousands to millions of loci (from whole-genome data) to resolve difficult relationships. They have resolved long-standing questions in animal phylogeny — the placement of ctenophores vs sponges as the earliest-diverging animal lineage, the relationships among major arthropod groups, and the timing of vertebrate diversification — but also revealed that some relationships remain contentious despite massive data, usually because of rapid radiations (short internal branches) or conflicting signals among genes.

## Molecular phylogenetics of major animal groups

Molecular data have transformed our understanding of animal phylogeny. The deepest splits in animal evolution — between sponges and other animals, and between ctenophores and other animals — remain debated, with different datasets and methods supporting different topologies. Within Bilateria, the relationships among protostomes (ecdysozoans, lophotrochozoans, spiralians) and deuterostomes have been largely resolved, though some nodes remain uncertain. Within vertebrates, molecular data have clarified the relationships among jawless vertebrates, cartilaginous fishes, ray-finned fishes, lobe-finned fishes, amphibians, reptiles, birds, and mammals, though rapid radiations (e.g., teleost fishes, placental mammals) still pose challenges.

## Molecular clocks and divergence times

Divergence-time estimation combines sequence data with fossil or biogeographic calibrations under relaxed-clock models. These estimates have revolutionised our understanding of animal evolution: the timing of the Cambrian explosion, the diversification of mammals after the K-Pg extinction, the radiation of birds, and the timing of major invertebrate lineages. However, molecular clock estimates are sensitive to calibration choice, rate variation, and model misspecification; different studies can produce substantially different dates for the same nodes. Dates should be treated as estimates with uncertainty, not precise points.

## Phylogenetics in conservation and management

Phylogenetic information is used in conservation to identify evolutionarily distinct lineages (EDGE species), prioritise taxa for protection, and design breeding programmes that preserve genetic diversity. Phylogenetic diversity (PD) measures the amount of evolutionary history represented by a set of species; conserving PD is an explicit goal of some conservation strategies. Phylogenies also inform disease ecology (host–parasite coevolution), invasion biology, and the identification of cryptic species.

## Evidence and uncertainty

Phylogenetic inference is model-dependent and data-dependent. Different genes, genomic regions, and analytical methods can produce different trees; bootstrap support and posterior probabilities measure statistical support for branches but do not guarantee correctness. Long-branch attraction, incomplete lineage sorting, hybridisation, and horizontal gene transfer can all mislead phylogenetic inference. Rapid radiations produce short internal branches that are hard to resolve. Divergence-time estimates depend on calibration quality and model assumptions. All phylogenetic conclusions should be interpreted with awareness of these limitations.

## Related documents

- `population_genetics_and_hardy_weinberg.md`
- `genetic_drift_inbreeding_bottlenecks_hybridization.md`
- `speciation_and_gene_flow.md`
- `../04_animal_evolution/` (cross-domain; evolutionary context)

## References

- Hillis, D. M., Moritz, C., & Mable, B. K. (Eds.). (1996). *Molecular Systematics* (2nd ed.). Sinauer.
- Nei, M., & Kumar, S. (2000). *Molecular Evolution and Phylogenetics*. Oxford University Press.
- Yang, Z., & Rannala, B. (2012). Molecular phylogenetics: principles and practice. *Nature Reviews Genetics*, 13, 303–314.
- Kapli, P., Yang, Z., & Telford, M. J. (2020). Phylogenetic tree building in the genomic age. *Nature Reviews Genetics*, 21, 428–444.
- dos Reis, M., Donoghue, P. C. J., & Yang, Z. (2016). Bayesian molecular clock dating of species divergences in the genomics era. *Nature Reviews Genetics*, 17, 71–80.
- Philippe, H., Brinkmann, H., Lavrov, D. V., et al. (2011). Resolving difficult phylogenetic questions by phylogenomic approaches. *Molecular Phylogenetics and Evolution*, 58, 1–11.
- Dunn, C. W., Hejnol, A., Matus, D. Q., et al. (2008). Broad phylogenomic sampling improves resolution of the animal tree of life. *Nature*, 452, 745–749.
- Simion, P., Schierwater, B., & Miques, E. (2017). Phylogenomic analyses support traditional relationships within Ctenophora. *PLOS ONE*, 12(12), e0188289.
- Jetz, W., Thomas, G. H., Joy, J. B., et al. (2012). The global diversity of birds in space and time. *Nature*, 491, 444–448.
- Purvis, A., Fritz, S. A., Rodriguez, J., et al. (2009). The phylogenetic structure of recently extinct mammals. *Philosophical Transactions of the Royal Society B*, 364, 2991–3001.
