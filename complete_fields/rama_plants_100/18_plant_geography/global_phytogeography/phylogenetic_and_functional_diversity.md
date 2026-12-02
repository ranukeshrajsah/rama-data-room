---
title: Phylogenetic and Functional Diversity in Biogeography
corpus_id: plants
domain: 18_plant_geography
subdomain: global_phytogeography
topic: phylogenetic_and_functional_diversity
document_type: comparative
biological_scale: community
evidence_type: review
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/18_plant_geography/global_phytogeography/phylogenetic_and_functional_diversity.md
---

**Phylogenetic diversity (PD)** and **functional diversity (FD)** extend the species-count approach of classical phytogeography by measuring the *evolutionary history* and *ecological function* represented in a flora, rather than just the number of species. They answer different questions: species richness counts taxa; PD counts the evolutionary branches connecting them; FD counts the range of ecological roles they perform. Integrating all three gives a fuller picture of what a flora contains and why it matters — see *quantitative_biogeography_metrics.md* for the metrics framework and *phytogeographic_element_analysis.md* for compositional analysis.

## Phylogenetic diversity

### Definition and measurement

**Phylogenetic diversity** is the total evolutionary history represented by a set of species — measured as the sum of branch lengths on a phylogenetic tree connecting all species present in a community or region. A community with many closely related species has low PD per species; a community with distantly related species has high PD.

- **PD (Faith 1992)**: the standard metric — sum of all branch lengths subtending the species set.
- **Mean pairwise distance (MPD)**: average phylogenetic distance between all pairs of species.
- **Mean nearest taxon distance (MNTD)**: average distance from each species to its nearest relative — measures local relatedness.
- **Net relatedness index (NRI)** and **nearest taxon index (NTI)**: standardized measures of phylogenetic clustering vs. overdispersion.

### Phylogenetic patterns in floras

- **Tropical forests** often have high PD but also high clustering — many closely related species co-occur (e.g. the Amazonian tree flora with hundreds of closely related species).
- **Islands** often have low PD but high endemism — few lineages, many species (e.g. Hawaiian silverswords; see *island_flora_biogeography.md*).
- **Temperate regions** often have lower PD than tropics but may preserve unique evolutionary history (e.g. the gymnosperms of the Northern Hemisphere).
- **Refugia** preserve high PD because they harbor relict lineages; see *refugia_and_glacial_history.md*.

### Why PD matters

- **Evolutionary history**: PD measures the "feature diversity" of a flora — the sum of evolutionary innovations present.
- **Conservation value**: protecting high-PD areas preserves more evolutionary history and future adaptive potential.
- **Ecosystem function**: PD correlates with functional diversity and ecosystem processes (though imperfectly).

## Functional diversity

### Definition and measurement

**Functional diversity** is the diversity of ecological traits and roles in a community — measured via functional traits such as leaf area, specific leaf area (SLA), wood density, seed mass, plant height, flowering phenology, and growth form.

- **Functional richness (FRic)**: the volume of trait space occupied.
- **Functional evenness (FEve)**: how evenly species are distributed in trait space.
- **Functional divergence (FDiv)**: how far species are from the centroid of trait space.
- **Functional dispersion (FDis)**: average distance of species from the community centroid in trait space.
- **Rao's quadratic entropy**: a common FD index incorporating abundances.

### Trait databases

Global trait databases include TRY (plant trait database), LEDA, and BIEN; regional databases include BATE (British) and others. Trait data are unevenly available across taxa and regions — a major limitation.

### Functional patterns in floras

- **Tropical forests** often have high FD — many functional types (trees, lianas, epiphytes, herbs) and a wide range of traits.
- **Temperate forests** often have lower FD but high redundancy — many species performing similar functions.
- **Arid regions** often have specialized FD — succulence, CAM photosynthesis, drought deciduousness (see *cam_photosynthesis.md*).
- **Islands** often have unique FD — novel trait combinations not found on continents (e.g. tree-sized herbs, loss of defenses; see *oceanic_vs_continental_flora_patterns.md*).

## Linking PD, FD, and species richness

### The PD–FD relationship

PD and FD are correlated but not identical: high PD can include functionally redundant species; high FD can occur with low PD if few lineages evolved many functions.

### Conservation applications

- **PD as a conservation metric**: protecting high-PD areas preserves more evolutionary history; see *biodiversity_hotspots_concept.md* and *wilderness_and_intact_vegetation.md*.
- **FD as an ecosystem metric**: protecting high-FD areas preserves more ecosystem functions (pollination, nutrient cycling, productivity).
- **Complementarity**: areas with high species richness but low PD/FD may be less valuable for long-term conservation than areas with lower richness but higher PD/FD.

## Data and methodological challenges

- **Phylogenetic uncertainty**: many plant groups lack resolved phylogenies; see *phylogenetics_of_plants* if covered elsewhere.
- **Trait data gaps**: trait data are unevenly available; imputation methods are needed.
- **Spatial scale**: PD and FD are scale-dependent; specify grain and extent.
- **Taxonomic uncertainty**: metrics depend on consistent taxonomy; see *flora_standards_and_nomenclature.md*.

## References

- Faith, D. P., "Conservation evaluation and phylogenetic diversity," *Biol. Conserv.* 61: 1–10, 1992.
- Kembel, S. W. et al., "Picante: R tools for integrating phylogenies and ecology," *Bioinformatics* 26: 1463–1464, 2010.
- Webb, C. O. et al., "Phylogenies and community ecology," *Annu. Rev. Ecol. Evol. Syst.* 33: 475–505, 2002.
- Cadotte, M. W. et al., "Phydiversity–nature's most neglected metric of biodiversity," *Global Ecology and Biogeography* 20: 142–152, 2011.
- Díaz, S. et al., "The global spectrum of plant form and function," *Nature* 529: 167–171, 2016.
- Kattge, J. et al., "TRY – a global database of plant traits," *Global Change Biology* 17: 2905–2935, 2011.
- Cornwell, W. K. & Ackerly, D. D., "Community assembly and shifts in plant trait distributions across an environmental gradient in California," *Ecol. Monogr.* 79: 109–126, 2009.
