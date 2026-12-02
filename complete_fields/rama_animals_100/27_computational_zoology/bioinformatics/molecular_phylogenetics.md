---
title: Molecular Phylogenetics and Systematics
corpus_id: animals
domain: 27_computational_zoology
subdomain: bioinformatics
subtopic: molecular_phylogenetics
document_type: methodology
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/bioinformatics/molecular_phylogenetics.md
---

# Molecular Phylogenetics and Systematics

Molecular phylogenetics uses DNA, RNA, and protein sequence data to infer evolutionary relationships among species. It has revolutionized systematics, resolving relationships that morphology alone could not, and providing a framework for studying evolution, biogeography, and diversification.

## Why molecular data?

- **More data**: Genomes contain millions of characters vs. hundreds of morphological traits
- **Less subjective**: Molecular characters are objective and quantifiable
- **Reveals hidden diversity**: Cryptic species and convergent evolution are common
- **Enables dating**: Molecular clocks estimate divergence times

## Marker selection

### Mitochondrial DNA

- **COI (cytochrome c oxidase subunit I)**: standard DNA barcode; ~650 bp; good for species-level identification
- **16S rRNA**: conserved; good for deep phylogeny
- **Cyt b (cytochrome b)**: moderately conserved; good for genus-level relationships
- **D-loop**: highly variable; good for population genetics

### Nuclear DNA

- **18S rRNA**: highly conserved; good for deep phylogeny (e.g., animal phyla)
- **28S rRNA**: moderately conserved; good for class-level relationships
- **Hox genes**: developmental genes; conserved but informative
- **Single-copy nuclear genes**: increasingly used for phylogenomics

### Protein-coding genes

- **COI**: standard barcode; protein-coding; variable enough for species identification
- **RAG1**: recombination activating gene; conserved; good for vertebrate phylogeny
- **BRCA1**: DNA repair gene; conserved; used in vertebrate phylogenetics

### Ultraconserved elements (UCEs)

- Highly conserved regions flanked by variable regions
- Enable phylogenomics across large taxonomic scales
- Used for resolving deep relationships

## Phylogenetic inference methods

### Distance methods

- **Neighbor-joining**: fast; produces unrooted trees; good for preliminary analysis
- **UPGMA**: assumes molecular clock; less commonly used

### Character-based methods

- **Maximum parsimony**: minimizes number of evolutionary changes; simple but can be misleading with homoplasy
- **Maximum likelihood**: finds tree that maximizes probability of observing data; statistically rigorous
- **Bayesian inference**: finds tree that maximizes posterior probability; incorporates prior information; increasingly popular

### Phylogenomic methods

- **Concatenation**: combines multiple genes into one supermatrix
- **Coalescent methods**: models gene tree discordance due to incomplete lineage sorting
- **Species tree methods**: estimate species tree from multiple gene trees

## Molecular clocks

### Concept

- DNA sequences accumulate mutations at roughly constant rates over time
- Divergence time = genetic distance / mutation rate
- Requires calibration points (fossils, biogeographic events)

### Types

- **Strict clock**: assumes constant rate across lineages
- **Relaxed clock**: allows rate variation among lineages
- **Local clocks**: different rates for different clades

### Calibration

- Fossil calibrations: minimum or maximum divergence times
- Biogeographic calibrations: known dispersal or vicariance events
- Secondary calibrations: using previously estimated divergence times

## Systematics and taxonomy

### Phylogenetic classification

- Modern taxonomy aims to reflect evolutionary relationships
- Monophyletic groups (clades) are preferred over paraphyletic or polyphyletic groups
- Linnaean ranks are increasingly criticized; some advocate for rank-free classification

### Species concepts

- **Biological species concept**: interbreeding populations
- **Phylogenetic species concept**: diagnosable lineages
- **Genetic species concept**: genetic distinctness
- **Ecological species concept**: ecological niche differentiation
- Modern practice often combines multiple concepts

### Integrative taxonomy

- Combines molecular, morphological, ecological, and behavioural data
- Resolves cryptic species and species complexes
- Increasingly important for accurate biodiversity assessment

## Applications

### Conservation

- Identifying cryptic species for protection
- Prioritizing evolutionary distinctiveness
- Understanding population structure and gene flow

### Medicine and biotechnology

- Identifying disease vectors and reservoir hosts
- Tracking disease outbreaks
- Finding homologous genes for drug development

### Agriculture and forestry

- Identifying pests and beneficial species
- Tracking invasive species
- Understanding crop wild relatives

### Forensics

- Species identification from DNA
- Wildlife crime investigation
- Food authentication

## Limitations

- **Data quality**: sequencing errors, contamination, incomplete sampling
- **Model assumptions**: phylogenetic models may be oversimplified
- **Time and resources**: phylogenomic studies are expensive and time-consuming
- **Interpretation**: phylogenetic trees are hypotheses, not facts

## References

- Hillis, D. M., Moritz, C., & Mable, B. K. (Eds.). (1996). *Molecular Systematics* (2nd ed.). Sinauer.
- Felsenstein, J. (2004). *Inferring Phylogenies*. Sinauer.
- Avise, J. C. (2004). *Molecular Markers, Natural History, and Evolution* (2nd ed.). Sinauer.
- Philippe, H., et al. (2011). Resolving difficult phylogenetic questions by phylogenomic approaches. *Current Opinion in Genetics & Development*, 21(6), 567–575.
- NCBI Taxonomy. <https://www.ncbi.nlm.nih.gov/taxonomy>.
