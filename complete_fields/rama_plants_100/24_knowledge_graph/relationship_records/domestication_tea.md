---
title: Relationship Records — Tea Domestication in China
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_tea
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_tea.md
---

# Tea Domestication in China

This cluster records the relationships of tea (*Camellia sinensis* (L.) Kuntze, family Theaceae) domestication in China roughly 3,000–5,000 years ago from wild *Camellia sinensis* var. *assamica* and related species, including selection for leaf chemistry (catechins, caffeine, theanine), processing methods defining tea types, and the crop's global spread.

## Taxonomic placement and wild relatives

### R-tea-01
- **Subject:** taxon:Camellia_sinensis
- **Relationship:** BELONGS_TO
- **Object:** taxon:Theaceae
- **Qualifiers:** rank=species; note=dominant_beverage_crop; varieties_assamica_and_sinensis_recognized
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Theaceae in Ericales)
- **Confidence:** high

### R-tea-02
- **Subject:** taxon:Theaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Ericales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-tea-03
- **Subject:** crop:Camellia_sinensis
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Camellia sinensis (var. assamica) and related Camellia species of China/India
- **Qualifiers:** domestication_center=China_(Yunnan/Sichuan_regions); timing=approx_3,000-5,000_years_ago; mechanism=selection_for_leaf_chemistry_and_growth_habit
- **Evidence:** comparative + archaeological
- **Source:** tea domestication literature (Yu et al. 2017; Meegahakumbura et al.)
- **Confidence:** high

### R-tea-04
- **Subject:** taxon:Camellia_sinensis
- **Relationship:** HAS_TRAIT
- **Object:** trait:two_major_botanical_varieties
- **Qualifiers:** var_assamica=large_leaves,_tropical,_higher_yield; var_sinensis=small_leaves,_temperate,_higher_quality; hybrids_common
- **Evidence:** comparative
- **Source:** tea botany literature
- **Confidence:** high

## Leaf chemistry and processing

### R-tea-05
- **Subject:** taxon:Camellia_sinensis
- **Relationship:** HAS_TRAIT
- **Object:** trait:unique_leaf_chemistry (catechins, caffeine, theanine)
- **Qualifiers:** note=young_leaves_rich_in_catechins_and_caffeine; shading_increases_theanine_reduces_catechins; chemistry_defines_tea_types
- **Evidence:** comparative biochemical
- **Source:** tea chemistry literature
- **Confidence:** high

### R-tea-06
- **Subject:** taxon:Camellia_sinensis
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:enzymatic_oxidation_during_processing (polyphenol oxidase)
- **Qualifiers:** mechanism=rolling_and_oxidation_determines_tea_type; green=unoxidized; oolong=partially_oxidized; black=fully_oxidized; white=minimal_processing
- **Evidence:** direct-experimental
- **Source:** tea processing literature
- **Confidence:** high

### R-tea-07
- **Subject:** taxon:Camellia_sinensis
- **Relationship:** USED_FOR
- **Object:** use:beverage (tea)
- **Qualifiers:** evidence_level=established_agronomic; products=green,_black,_oolong,_white,_matcha,_pu-erh; world's_most_consumed_beverage_after_water_(approx)
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

## Uses and global spread

### R-tea-08
- **Subject:** crop:Camellia_sinensis
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_tropical_subtropical_highland_belts
- **Qualifiers:** major_producers_China,_India,_Kenya,_Sri_Lanka,_Vietnam,_Japan; note=spread_via_Silk_Road_and_colonial_trade
- **Evidence:** historical + observational
- **Source:** tea statistics
- **Confidence:** high

### R-tea-09
- **Subject:** taxon:Camellia_sinensis
- **Relationship:** USED_FOR
- **Object:** use:traditional_medicine and functional_beverage
- **Qualifiers:** evidence_level=traditional_use_for_traditional_claims; note=some_health_claims_supported_by_preclinical_and_clinical_studies_but_not_all
- **Evidence:** ethnobotanical + clinical
- **Source:** tea health literature
- **Confidence:** medium
- **Notes:** Evidence levels must be distinguished — traditional use vs. clinical evidence are not interchangeable.

## Pollination and biology

### R-tea-10
- **Subject:** taxon:Camellia_sinensis
- **Relationship:** POLLINATED_BY
- **Object:** fauna:insects (bees, flies) primarily
- **Qualifiers:** note=self-compatible_but_cross-pollination_enhanced_by_insects; breeding_varieties_may_be_male-sterile_for_hybrid_seed
- **Evidence:** observational
- **Source:** tea pollination literature
- **Confidence:** high

### R-tea-11
- **Subject:** taxon:Camellia_sinensis
- **Relationship:** HAS_TRAIT
- **Object:** trait:evergreen_shrub_or_small_tree
- **Qualifiers:** habit=pruned_shrub_in_plantations; flowers_white_fragrant; leaves_glossy_dark_green
- **Evidence:** observational
- **Source:** tea morphology literature
- **Confidence:** high

## Threats and breeding

### R-tea-12
- **Subject:** taxon:Camellia_sinensis
- **Relationship:** THREATENED_BY
- **Object:** process:pest_disease_and_climate_pressure
- **Qualifiers:** examples=tea_mosquito_bug,_blister_blight,_anthracnose; climate=warming_affects_quality_and_distribution
- **Evidence:** observational
- **Source:** tea pathology literature
- **Confidence:** high

### R-tea-13
- **Subject:** taxon:Camellia (wild relatives)
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:southeast_Asia_and_china
- **Qualifiers:** note=wild_Camellia_diversity_centered_in_East_Asia; wild_relatives_provide_breeding_material_for_disease_resistance
- **Evidence:** taxonomic-interpretation
- **Source:** tea germplasm literature
- **Confidence:** high

### R-tea-14
- **Subject:** taxon:Camellia_sinensis
- **Relationship:** HAS_TRAIT
- **Object:** trait:shade_response_and_photosynthetic_plasticity
- **Qualifiers:** note=tea_shade_intensities_affect_leaf_chemistry_and_growth; matcha_production_uses_shading
- **Evidence:** direct-experimental
- **Source:** tea physiology literature
- **Confidence:** high

## Linked corpus documents

- `14_agricultural_botany/` — beverage crops, perennial crops
- `04_plant_evolution/` — crop domestication
- `17_plant_defense/` — tea pest resistance
- `25_datasets_and_catalogues/crop_species_catalogue.md`
