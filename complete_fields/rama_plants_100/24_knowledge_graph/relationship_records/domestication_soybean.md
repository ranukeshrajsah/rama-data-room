---
title: Relationship Records — Soybean Domestication in East Asia
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_soybean
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_soybean.md
---

# Soybean Domestication in East Asia

This cluster records the relationships of soybean (*Glycine max* (L.) Merr., family Fabaceae) domestication in China roughly 3,000–5,000 years ago from wild soybean (*Glycine soja* Siebold & Zucc.), including the domestication syndrome (pod dehiscence, seed size, growth habit), the crop's rise as a global protein and oil crop, and its nitrogen-fixing symbiosis.

## Taxonomic placement and wild progenitor

### R-soybean-01
- **Subject:** taxon:Glycine_max
- **Relationship:** BELONGS_TO
- **Object:** taxon:Fabaceae
- **Qualifiers:** rank=species; synonym=Soja_maxaria; note=major_oilseed_and_protein_crop
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Fabaceae in Fabales)
- **Confidence:** high

### R-soybean-02
- **Subject:** taxon:Fabaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Fabales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-soybean-03
- **Subject:** crop:Glycine_max
- **Relationship:** DOMESTICATED_FROM
- **Object:** taxon:Glycine_soja (wild soybean)
- **Qualifiers:** domestication_center=northeastern_China; timing=approx_3,000-5,000_years_ago; mechanism=selection_for_non-dehiscent_pods,_larger_seeds,_erect_growth
- **Evidence:** comparative + archaeological
- **Source:** soybean domestication literature (Carter et al. 2005; Zhou et al.)
- **Confidence:** high

### R-soybean-04
- **Subject:** taxon:Glycine_soja
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:east_Asia_(China,_Korea,_Japan,_Russian_Far_East)
- **Qualifiers:** status=wild_progenitor_still_extant; note=occurs_in_disturbed_and_semi-natural_habitats
- **Evidence:** observational
- **Source:** soybean literature; `18_plant_geography`
- **Confidence:** high

## Domestication syndrome traits

### R-soybean-05
- **Subject:** taxon:Glycine_max
- **Relationship:** HAS_TRAIT
- **Object:** trait:indehiscent_pods (non-shattering pod)
- **Qualifiers:** contrast=wild_G._soja_has_dehiscent_pods_that_shatter_at_maturity; mechanism=loss_of_dehiscence_zone_development
- **Evidence:** comparative
- **Source:** soybean domestication literature
- **Confidence:** high

### R-soybean-06
- **Subject:** taxon:Glycine_max
- **Relationship:** HAS_TRAIT
- **Object:** trait:larger_seed_size_and_altered_composition
- **Qualifiers:** wild=small_seeds,_higher_oil_lower_protein_ratio; cultivated=larger_seeds,_improved_oil_and_protein_content
- **Evidence:** comparative
- **Source:** soybean breeding literature
- **Confidence:** high

### R-soybean-07
- **Subject:** taxon:Glycine_max
- **Relationship:** HAS_TRAIT
- **Object:** trait:erect_determinate_growth_habit
- **Qualifiers:** contrast=wild_soybean_is_climbing_vine; cultivated=erect,_determinate,_mechanically_harvestable
- **Evidence:** comparative
- **Source:** soybean morphology literature
- **Confidence:** high

### R-soybean-08
- **Subject:** taxon:Glycine_max
- **Relationship:** HAS_TRAIT
- **Object:** trait:germination_and_seedling_vigor_selection
- **Qualifiers:** note=selected_for_uniform_germination_and_seedling_establishment_under_cultivation
- **Evidence:** comparative
- **Source:** soybean domestication literature
- **Confidence:** medium

## Nitrogen fixation and symbiosis

### R-soybean-09
- **Subject:** taxon:Glycine_max
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:biological_nitrogen_fixation
- **Qualifiers:** symbiont=Bradyrhizobium_japonicum_and_related_rhizobia; mechanism=nodule_formation_on_roots
- **Evidence:** direct-experimental + observational
- **Source:** `legume_rhizobium.md` R-legume-05; soybean symbiosis literature
- **Confidence:** high

### R-soybean-10
- **Subject:** taxon:Glycine_max
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:Bradyrhizobium_japonicum (and related bradyrhizobia)
- **Qualifiers:** specificity=relatively_broad_host_range_among_soybean_symbionts; note=specific_strains_matched_to_varieties
- **Evidence:** direct-experimental
- **Source:** rhizobial symbiosis literature
- **Confidence:** high

### R-soybean-11
- **Subject:** taxon:Glycine_max
- **Relationship:** HAS_TRAIT
- **Object:** trait:nodule_formation_on_roots
- **Qualifiers:** structure=root_nodules; outcome=biological_N_fixation_reducing_fertilizer_need
- **Evidence:** direct-experimental
- **Source:** legume-rhizobium literature
- **Confidence:** high

## Uses and global spread

### R-soybean-12
- **Subject:** taxon:Glycine_max
- **Relationship:** USED_FOR
- **Object:** use:food_and_feed
- **Qualifiers:** evidence_level=established_agronomic; products=tofu,_tempeh,_soy_milk,_soy_sauce,_animal_feed,_oil; largest_oilseed_crop_globally (approx)
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

### R-soybean-13
- **Subject:** taxon:Glycine_max
- **Relationship:** USED_FOR
- **Object:** use:industrial (oil, protein isolates, biodiesel)
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** FAO statistics; industrial botany
- **Confidence:** high

### R-soybean-14
- **Subject:** crop:Glycine_max
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_tropical_to_temperate_belts
- **Qualifiers:** note=expanded_massively_post-1950s; major_producers_US,_Brazil,_Argentina,_China
- **Evidence:** historical + observational
- **Source:** crop statistics
- **Confidence:** high

## Breeding and genetic resources

### R-soybean-15
- **Subject:** taxon:Glycine_max
- **Relationship:** HAS_TRAIT
- **Object:** trait:extensive_germplasm_diversity
- **Qualifiers:** note=cultivars_span_maturity_groups_and_adaptation_zones; wild_relatives_G._soja_and_perennial_Glycine_spp_provide_breeding_material
- **Evidence:** comparative
- **Source:** soybean germplasm literature
- **Confidence:** high

### R-soybean-16
- **Subject:** taxon:Glycine_max
- **Relationship:** THREATENED_BY
- **Object:** process:pest_and_pathogen_pressure
- **Qualifiers:** examples=soybean_cyst_nematode,_rust,_sudden_death_syndrome; management=resistant_varieties,_rotation
- **Evidence:** observational
- **Source:** soybean pathology literature
- **Confidence:** high

## Linked corpus documents

- `14_agricultural_botany/` — legume crops, oilseeds
- `legume_rhizobium.md` — nitrogen fixation symbiosis
- `04_plant_evolution/` — domestication syndrome
- `25_datasets_and_catalogues/crop_species_catalogue.md`
