---
title: Relationship Records — Epiphytic Cacti
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: epiphytic_cacti
document_type: dataset
evidence_type: observational
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/epiphytic_cacti.md
---

# Epiphytic Cacti

This cluster records relationships of **epiphytic cacti** — cactus species that grow on trees and rocks rather than in soil. Key genera include **Rhipsalis** (~35-60 species, the most diverse epiphytic cactus genus), **Hatiora** (includes former *Rhipsalis* species), **Schlumbergera** (Christmas/Thanksgiving cacti), **Disocactus** (orchid cacti), **Hylocereus** (dragon fruit cacti), **Selenicereus** (night-blooming cereus), and **Epiphyllum** (orchid cacti). These are Neotropical epiphytes adapted to forest canopy life.

## Taxonomic placement

### R-epicac-01
- **Subject:** taxon:Rhipsalis
- **Relationship:** BELONGS_TO
- **Object:** taxon:Cactaceae
- **Qualifiers:** rank=genus; note=~35-60_species_estimates_vary; largest_epiphytic_cactus_genus; pantropical_distribution
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Cactaceae taxonomy
- **Confidence:** high

### R-epicac-02
- **Subject:** taxon:Schlumbergera (Christmas/Thanksgiving cacti)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Cactaceae
- **Qualifiers:** rank=genus; note=~6-9_species_estimates_vary; Brazilian_endemic_epiphytes; major_ornamental_crops
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-epicac-03
- **Subject:** taxon:Hylocereus (dragon fruit cacti)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Cactaceae
- **Qualifiers:** rank=genus; note=~20_species_estimates_vary; epiphytic_and_lithophytic_cacti; fruit_crops
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-epicac-04
- **Subject:** taxon:Disocactus and Epiphyllum (orchid cacti)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Cactaceae
- **Qualifiers:** note=epiphytic_cacti_with_large_showy_flowers; Disocactus_includes_former_Rhipsalis_species; Epiphyllum_are_Central_American_epiphytes
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; cactus taxonomy
- **Confidence:** high

### R-epicac-05
- **Subject:** taxon:Cactaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Caryophyllales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Epiphytic adaptations

### R-epicac-06
- **Subject:** taxon:epiphytic_cacti (Rhipsalis,_Schlumbergera,_Disocactus,_Epiphyllum,_Hylocereus,_Selenicereus)
- **Relationship:** HAS_TRAIT
- **Object:** trait:epiphytic_lifestyle_with_reduced_or_absent_roots_in_soil
- **Qualifiers:** mechanism=roots_attach_to_bark_or_rock; no_soil_contact_needed; aerial_roots_absorb_water_from_humidity_and_rain
- **Evidence:** observational
- **Source:** epiphytic cactus literature
- **Confidence:** high

### R-epicac-07
- **Subject:** taxon:epiphytic_cacti
- **Relationship:** HAS_TRAIT
- **Object:** trait:CAM_photosynthesis_and_water_storage
- **Qualifiers:** mechanism=CAM_photosynthesis_reduces_water_loss; stems_store_water_for_drought_tolerance; adaptation_to_epiphytic_lifestyle_in_forests
- **Evidence:** direct-experimental
- **Source:** cactus physiology literature
- **Confidence:** high

### R-epicac-08
- **Subject:** taxon:epiphytic_cacti
- **Relationship:** HAS_TRAIT
- **Object:** trait:flattened_or_cylindrical_stem_segments
- **Qualifiers:** structure=stems_are_modified_for_epiphytic_life; some_have_flattened_phylloclades_(leaf-like_stems); others_have_cylindrical_or_angular_segments
- **Evidence:** observational
- **Source:** cactus morphology literature
- **Confidence:** high

### R-epicac-09
- **Subject:** taxon:Schlumbergera and Disocactus
- **Relationship:** HAS_TRAIT
- **Object:** trait:zoned_growth_and_drooping_habit
- **Qualifiers:** mechanism=stems_grow_in_distinct_segments; pendulous_or_clambering_habit; adaptation_to_forest_canopy_life
- **Evidence:** observational
- **Source:** epiphytic cactus morphology literature
- **Confidence:** high

## Pollination and reproduction

### R-epicac-10
- **Subject:** taxon:Schlumbergera spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hummingbirds_and_bees
- **Qualifiers:** mechanism=showy_bracteate_flowers; hummingbird_pollination_in_some_species; bee_pollination_in_others; flowers_open_at_different_times
- **Evidence:** observational
- **Source:** Schlumbergera pollination literature
- **Confidence:** high

### R-epicac-11
- **Subject:** taxon:Selenicereus and Epiphyllum (night-blooming cereus)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bats_and_moths
- **Qualifiers:** mechanism=large_white_flowers_open_at_night; bat_or_moth_pollination; spectacular_but_brief_flowering
- **Evidence:** observational
- **Source:** night-blooming cactus pollination literature
- **Confidence:** high

### R-epicac-12
- **Subject:** taxon:Hylocereus spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bats_and_moths_(night-blooming)
- **Qualifiers:** mechanism=large_night-blooming_flowers; bat_pollination_is_primary; flowers_open_for_one_night_only
- **Evidence:** direct-experimental
- **Source:** dragon fruit pollination literature
- **Confidence:** high

### R-epicac-13
- **Subject:** taxon:epiphytic_cacti
- **Relationship:** HAS_TRAIT
- **Object:** trait:self-compatibility_and_vegetative_propagation
- **Qualifiers:** note=many_species_are_self-compatible; vegetative_propagation_via_stem_cuttings_is_common; seeds_have_short_viability
- **Evidence:** observational
- **Source:** epiphytic cactus biology literature
- **Confidence:** high

## Distribution and ecology

### R-epicac-14
- **Subject:** taxon:Rhipsalis
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:pantropical_(Americas_Africa_Asia)
- **Qualifiers:** range=widest_distribution_of_any_cactus_genus; species_in_Americas,_Africa,_Madagascar,_Southeast_Asia,_Australia; most_diverse_in_tropics
- **Evidence:** observational
- **Source:** Rhipsalis distribution literature
- **Confidence:** high

### R-epicac-15
- **Subject:** taxon:Schlumbergera
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:southeastern_Brazil_(endemic)
- **Qualifiers:** range=endemic_to_mountains_of_southeastern_Brazil; now_cultivated_globally_as_ornamental
- **Evidence:** observational
- **Source:** Schlumbergera distribution literature
- **Confidence:** high

### R-epicac-16
- **Subject:** taxon:epiphytic_cacti
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_and_subtropical_forests
- **Qualifiers:** range=tropical_and_subtropical_forests; epiphytic_on_trees_or_lithophytic_on_rocks; light_availability_in_canopy_drives_distribution
- **Evidence:** observational
- **Source:** epiphytic cactus ecology literature
- **Confidence:** high

## Uses and horticulture

### R-epicac-17
- **Subject:** taxon:Schlumbergera spp.
- **Relationship:** USED_FOR
- **Object:** use:ornamental_(Christmas/Thanksgiving_cacti)
- **Qualifiers:** evidence_level=established_agronomic; note=major_flowering_houseplant_crop; millions_sold_annually; cultivars_with_various_colors
- **Evidence:** observational
- **Source:** horticultural literature
- **Confidence:** high

### R-epicac-18
- **Subject:** taxon:Hylocereus spp.
- **Relationship:** USED_FOR
- **Object:** use:food_(dragon_fruit)
- **Qualifiers:** evidence_level=established_agronomic; products=dragon_fruit_(pitaya); major_crops_in_Vietnam,_Thailand,_Mexico,_Israel,_Ecuador; rapidly_expanding_fruit_crop
- **Evidence:** observational
- **Source:** dragon fruit literature; `crop_species_catalogue.md`
- **Confidence:** high

### R-epicac-19
- **Subject:** taxon:Disocactus and Epiphyllum
- **Relationship:** USED_FOR
- **Object:** use:ornamental_(orchid_cacti)
- **Qualifiers:** evidence_level=established_agronomic; note=popular_ornamental_cacti_with_large_showy_flowers; hybrid_cultivars_common
- **Evidence:** observational
- **Source:** horticultural literature
- **Confidence:** high

## Threats and conservation

### R-epicac-20
- **Subject:** taxon:Schlumbergera
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_overcollection
- **Qualifiers:** drivers=deforestation,_illegal_collection,_climate_change; conservation_status=protected_in_Brazil; wild_populations_declining
- **Evidence:** observational
- **Source:** Schlumbergera conservation literature
- **Confidence:** high

### R-epicac-21
- **Subject:** taxon:Rhipsalis and other_epiphytic_cacti
- **Relationship:** THREATENED_BY
- **Object:** process:deforestation_and_habitat_loss
- **Qualifiers:** drivers=tropical_deforestation,_climate_change,_overcollection; epiphytic_cacti_dependent_on_forest_habitat
- **Evidence:** observational
- **Source:** cactus conservation literature
- **Confidence:** high

## Linked corpus documents

- `epiphyte_airplants_tillandsia.md` — other epiphytes
- `bat_pollination_agave_columnar_cacti.md` — bat-pollinated cacti
- `carnivorous_brocchinia_catopsis.md` — bromeliad carnivory
- `11_plant_adaptations/` — epiphytic adaptations
- `17_conservation/` — cactus conservation
- `14_agricultural_botany/` — dragon fruit crops
