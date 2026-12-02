---
title: Quantitative Biogeography Metrics
corpus_id: plants
domain: 18_plant_geography
subdomain: global_phytogeography
topic: quantitative_biogeography_metrics
document_type: methodology
biological_scale: community
evidence_type: review
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/18_plant_geography/global_phytogeography/quantitative_biogeography_metrics.md
---

**Quantitative biogeography metrics** are the numerical measures used to describe, compare, and model the geographic distribution of taxa and floras. They range from simple counts (species richness) to sophisticated spatial statistics (range-size distributions, endemism indices, beta diversity), and form the quantitative backbone of phytogeography — see *phytogeography_overview.md* for the conceptual framework and *phytogeographic_element_analysis.md* for the workflow of decomposing floras into elements.

## Basic metrics

### Species richness

The number of species in a region, community, or sample. Raw richness is sensitive to sampling effort, so comparisons require standardized protocols (see *checklist_and_annotated_flora_types.md*) or rarefaction.

### Alpha diversity

Species richness within a local community or sample — e.g. species per hectare in a forest plot.

### Beta diversity

The turnover in species composition between sites or regions. Common measures include:

- **Sørensen index**: 2a/(2a + b + c), where a = shared species, b and c = unique species.
- **Jaccard index**: a/(a + b + c).
- **Bray–Curtis dissimilarity**: for abundance data.
- **Whittaker's beta**: γ/α (regional richness divided by mean local richness) — a multiplicative measure of turnover.

Beta diversity is central to identifying biogeographic boundaries (where turnover is highest) and to quantifying how quickly floras change across space — see *floristic_exchange_and_corridors.md* for the processes generating turnover.

### Gamma diversity

Total regional species richness across all sites combined.

## Endemism metrics

### Endemism rate

The proportion of species restricted to a region — e.g. ~80% in New Zealand, ~75% in New Caledonia. See *plant_endemism_patterns.md*.

### Weighted endemism (WE)

An index weighting each species by the inverse of its range size (1/range area), so narrow endemics contribute more. Used to identify centers of endemism.

### Endemicity index

Measures how "endemic" a region is relative to its neighbors — used in hotspot analyses (see *biodiversity_hotspots_concept.md*).

## Range-size metrics

### Range size

The geographic area occupied by a species — measured from range maps, herbarium records, or SDM outputs (see *species_distribution_modeling.md*). Range-size frequency distributions are typically **log-normal or right-skewed**: most species have small ranges, few have large ones.

### Range-size rarity

The proportion of species below a range-size threshold (e.g. extent of occurrence <20,000 km²) — used in Red List assessments and conservation prioritization.

## Spatial pattern metrics

### Latitudinal gradient

Species richness peaks near the equator and declines toward the poles — one of the strongest patterns in ecology; see *latitudinal_and_elevational_diversity_gradients.md*. Measured via regression of richness against latitude.

### Elevational gradient

Richness peaks at mid-elevations on mountains — a hump-shaped relationship; see *elevation_zonation_of_vegetation.md*. Measured via polynomial regression of richness against elevation.

### Species-area relationship

The number of species (S) increases with area (A) as S = cA^z, with z typically 0.15–0.35 for contiguous habitats and higher for islands. Fundamental to island biogeography (MacArthur–Wilson); see *island_flora_biogeography.md*.

### Distance-decay

Similarity between communities declines with geographic distance — a fundamental biogeographic pattern.

## Compositional and phylogenetic metrics

### Phylogenetic diversity (PD)

The total evolutionary history represented in a community — measured as the sum of branch lengths on a phylogenetic tree connecting all species present. Higher PD = more evolutionary history preserved. See *phylogenetic_and_functional_diversity.md*.

### Functional diversity (FD)

The diversity of functional traits (e.g. leaf economics, growth form, phenology) in a community — measured via trait-based indices (e.g. functional richness, dispersion). See *phylogenetic_and_functional_diversity.md*.

### Mean pairwise distance (MPD) and mean nearest taxon distance (MNTD)

Phylogenetic metrics measuring average relatedness of species in a community; used to test for phylogenetic clustering (closely related species co-occurring) vs. overdispersion (distantly related species co-occurring).

## Sampling and data considerations

- **Sampling effort**: richness estimates require rarefaction or coverage-based extrapolation (e.g. Chao1, ACE estimators).
- **Spatial scale**: metrics are scale-dependent; specify grain (resolution) and extent.
- **Data sources**: herbarium records, GBIF, POWO, field surveys — each has biases (see *digitization_of_flora_data.md* and *species_distribution_modeling.md*).
- **Taxonomic uncertainty**: metrics depend on consistent taxonomy; see *flora_standards_and_nomenclature.md*.

## Applications

- Comparing floras quantitatively across regions (see *phytogeographic_element_analysis.md*).
- Identifying hotspots and centers of endemism (see *biodiversity_hotspots_concept.md*).
- Prioritizing conservation areas (see *wilderness_and_intact_vegetation.md*).
- Testing hypotheses about diversity gradients and their drivers (see *latitudinal_and_elevational_diversity_gradients.md*).

## References

- Whittaker, R. H., "Evolution and measurement of species diversity," *Taxon* 21: 213–251, 1972.
- Gotelli, N. J. & Colwell, R. K., "Quantifying biodiversity: procedures and pitfalls in the measurement and comparison of species richness," *Ecology Letters* 4: 379–391, 2001.
- Kreft, H. & Jetz, W., "Global patterns and determinants of vascular plant diversity," *PNAS* 104: 5925–5930, 2007.
- Faith, D. P., "Conservation evaluation and phylogenetic diversity," *Biol. Conserv.* 61: 1–10, 1992.
- MacArthur, R. H. & Wilson, E. O., *The Theory of Island Biogeography*, Princeton University Press, 1967.
- Magurran, A. E., *Measuring Biological Diversity*, Blackwell, 2004.
- Cardoso, P. et al., reviews of biodiversity metrics, *Biological Reviews* and *Methods in Ecology and Evolution*, 2010s.
