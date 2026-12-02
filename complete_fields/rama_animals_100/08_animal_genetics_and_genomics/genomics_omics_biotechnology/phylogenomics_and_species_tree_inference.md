---
title: Phylogenomics — Species Tree Inference and Phylogenetic Methods
corpus_id: animals
domain: 08_animal_genetics_and_genomics
subdomain: genomics_omics_biotechnology
topic: phylogenomics-species-tree-inference
accepted_names: Metazoa
taxonomic_rank: clade
anatomical_system: genome; phylogeny
document_type: methodology
biological_scale: molecular
geographic_scope: global — all animal taxa
confidence: high
evidence_type: review
last_reviewed: 2026-11-30
taxon_ids: NCBI
sources: see References section
corpus_path: complete_fields/rama_animals_100/08_animal_genetics_and_genomics/genomics_omics_biotechnology/phylogenomics_and_species_tree_inference.md
---

# Phylogenomics — Species Tree Inference and Phylogenetic Methods

Phylogenomics uses genome-scale data to infer phylogenetic relationships — the evolutionary history of species. Species tree inference — reconstructing the tree of life — is a central goal of phylogenomics. Phylogenetic methods range from distance-based to maximum likelihood and Bayesian approaches.

## Phylogenetic methods

- **Distance-based methods**: UPGMA, neighbor-joining — construct trees from pairwise distances.
- **Maximum parsimony**: Minimize number of evolutionary changes — e.g., Fitch's algorithm.
- **Maximum likelihood**: Find tree that maximizes likelihood of observed data — e.g., RAxML, IQ-TREE.
- **Bayesian methods**: Sample trees from posterior distribution — e.g., MrBayes, BEAST.

## Species tree inference

Species tree inference aims to reconstruct the true evolutionary relationships among species. Challenges include:

- **Incomplete lineage sorting**: Gene trees may not match species trees due to ancestral polymorphism.
- **Horizontal gene transfer**: Genes may be transferred between species — complicating phylogenetic inference.
- **Gene duplication and loss**: Gene families may have complex evolutionary histories.
- **Model misspecification**: Phylogenetic models may not capture the true evolutionary process.

## Phylogenomic datasets

Phylogenomic datasets include:
- **Single-copy orthologs**: Genes present in exactly one copy in each species — used for species tree inference.
- **Gene families**: Larger datasets including gene families — used for studying gene duplication and loss.
- **Whole genomes**: Complete genome sequences — used for comprehensive phylogenetic analysis.

## Applications of phylogenomics

Phylogenomics has many applications:

- **Systematics**: Inferring evolutionary relationships among species.
- **Conservation biology**: Identifying evolutionary significant units and prioritizing conservation.
- **Evolutionary biology**: Understanding how traits evolve and how genomes diversify.
- **Comparative genomics**: Using phylogenetic context to interpret genomic data.

## Evidence and uncertainty

Phylogenomics is well established but species tree inference remains challenging — different methods can produce different trees; model misspecification can lead to errors. Claims about specific phylogenetic relationships should be tied to the data and methods used.

## Related documents

- `molecular_evolution_and_phylogenetics.md`
- `comparative_and_paleo_genomics.md`
- `comparative_genomics_orthologs_paralogs.md`
- `animal_genome_overview.md`
- `conservation_genomics.md`

## References

- Edwards, S. V. (2009). Is a new and general theory of molecular systematics emerging? *Evolution*, 63, 1-22.
- Degnan, J. H., & Rosenberg, N. A. (2009). Gene tree discordance, phylogenetic inference and the multispecies coalescent. *Trends in Ecology & Evolution*, 24, 332-340.
- Philippe, H., Delsuc, F., & Ranwez, V. (2011). Robust phylogenetic analyses: a new framework. *Trends in Genetics*, 27, 143-150.
- Jeffroy, O., Brinkmann, H., Rabet, N., et al. (2006). Phylogenomics: the beginning of incongruence? *Trends in Genetics*, 22, 225-231.
- Xi, Z., Liu, X., & Davis, C. C. (2016). The impact of missing data on species tree estimation under the coalescent model. *Systematic Biology*, 65, 861-873.
- Mirarab, S., Reaz, R., Bayzid, M. S., et al. (2014). ASTRAL: genome-scale coalescent-based species tree estimation. *Bioinformatics*, 30, i541-i548.
- Hahn, M. W., & Nakhleh, L. (2016). Phylogenetic methods in the genomic era. *Nature Reviews Genetics*, 17, 361-372.
- Larget, B. R., & Kadane, J. B. (2003). Simulating DNA sequence data sets to compare phylogenetic methods. *Systematic Biology*, 52, 684-694.
