---
title: Relationship Records — Halophyte Saline Specialists
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: halophyte_saline_specialists
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/halophyte_saline_specialists.md
---

# Halophyte Saline Specialists

This cluster records relationships of salt-tolerant plants (halophytes) beyond the general salt exclusion mechanism in `halophyte_salt_exclusion.md`: specific genera with distinct saline adaptations — **glassworts/samphires** (*Salicornia*), **oraches** (*Atriplex*), **seablite** (*Suaeda*), **tamarisk** (*Tamarix*), **saltbushes**, and related species. These plants dominate salt marshes, coastal wetlands, and saline inland habitats.

## Taxonomic placement

### R-halo-01
- **Subject:** taxon:Salicornia (glassworts, samphires)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Amaranthaceae (Chenopodiaceae s.l.)
- **Qualifiers:** rank=genus; note=~30-40_species_estimates_vary; succulent_annuals_and_perennials; global_distribution_in_saline_habitats
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Amaranthaceae taxonomy
- **Confidence:** high

### R-halo-02
- **Subject:** taxon:Atriplex (oraches)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Amaranthaceae (Chenopodiaceae s.l.)
- **Qualifiers:** rank=genus; note=~200-400_species_estimates_vary; halophytic_and_non-halophytic_species; global_distribution
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Amaranthaceae taxonomy
- **Confidence:** high

### R-halo-03
- **Subject:** taxon:Suaeda
- **Relationship:** BELONGS_TO
- **Object:** taxon:Amaranthaceae (Chenopodiaceae s.l.)
- **Qualifiers:** rank=genus; note=~100_species_estimates_vary; succulent_halophytes; saline_habitats
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Suaeda taxonomy
- **Confidence:** high

### R-halo-04
- **Subject:** taxon:Tamarix (tamarisk)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Tamaricaceae
- **Qualifiers:** rank=genus; note=~50-80_species_estimates_vary; salt_tolerant_trees_and_shrubs; invasive_in_some_regions
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Tamaricaceae taxonomy
- **Confidence:** high

## Salt tolerance mechanisms

### R-halo-05
- **Subject:** taxon:Salicornia, Suaeda, Atriplex (succulent halophytes)
- **Relationship:** HAS_TRAIT
- **Object:** trait:succulence_and_salt_accumulation
- **Qualifiers:** mechanism=fleshy_leaves_and_stems_store_water_and_accumulate_salt_in_vacuoles; salt_is_excreted_or_stored_in_old_tissues; enables_tolerance_of_high_salinity
- **Evidence:** direct-experimental
- **Source:** halophyte physiology literature
- **Confidence:** high

### R-halo-06
- **Subject:** taxon:Atriplex (some species)
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_bladders_(vesicular_trichomes)
- **Qualifiers:** structure=leaf_surface_has_salt-excreting_bladder_cells; mechanism=bladders_accumulate_and_excrete_salt_as_crystals; visible_as_silvery_or_mealy_leaf_surface
- **Evidence:** direct-experimental
- **Source:** Atriplex morphology literature
- **Confidence:** high

### R-halo-07
- **Subject:** taxon:Tamarix
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_excretion_via_glands
- **Qualifiers:** mechanism=leaves_have_salt-excreting_glands_that_remove_salt_to_leaf_surface; salt_crystals_visible_on_leaves; enables_tolerance_of_saline_soils
- **Evidence:** direct-experimental
- **Source:** Tamarix physiology literature
- **Confidence:** high

### R-halo-08
- **Subject:** taxon:Salicornia, Suaeda, Atriplex
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:osmotic_adjustment_and_compatible_solute_accumulation
- **Qualifiers:** mechanism=plants_accumulate_compatible_solutes_(proline,_glycine_betaine,_sugars)_to_maintain_osmotic_balance_without_toxicity; enables_photosynthesis_under_salinity
- **Evidence:** direct-experimental
- **Source:** halophyte physiology literature
- **Confidence:** high

## Habitat and distribution

### R-halo-09
- **Subject:** taxon:Salicornia and Suaeda
- **Relationship:** GROWS_IN
- **Object:** habitat:salt_marshes_and_coastal_wetlands
- **Qualifiers:** habitat=intertidal_and_supratidal_salt_marshes; soils=saline_mud_and_sand; often_form_monocultures_or_dominant_stands
- **Evidence:** observational
- **Source:** salt marsh ecology literature
- **Confidence:** high

### R-halo-10
- **Subject:** taxon:Atriplex
- **Relationship:** GROWS_IN
- **Object:** habitat:saline_deserts_and_inland_saline_soils
- **Qualifiers:** habitat=deserts,_semi-deserts,_and_saline_playas; some_species_tolerate_extreme_salinity; others_are_non-halophytic
- **Evidence:** observational
- **Source:** Atriplex ecology literature
- **Confidence:** high

### R-halo-11
- **Subject:** taxon:Tamarix
- **Relationship:** GROWS_IN
- **Object:** habitat:arid_and_semi-arid_regions_with_saline_soils
- **Qualifiers:** habitat=deserts,_river_valleys,_and_saline_wetlands; invasive_in_some_regions_(US_Southwest,_Australia)
- **Evidence:** observational
- **Source:** Tamarix ecology literature
- **Confidence:** high

## Uses and ecology

### R-halo-12
- **Subject:** taxon:Salicornia and Suaeda
- **Relationship:** USED_FOR
- **Object:** use:food_(samphire)_and_animal_feed
- **Qualifiers:** evidence_level=traditional_use; products=glasswort_samphire_(harvested_for_food_in_some_regions),_animal_fodder; also_used_for_phytoremediation
- **Evidence:** ethnobotanical + observational
- **Source:** halophyte uses literature
- **Confidence:** high

### R-halo-13
- **Subject:** taxon:Atriplex
- **Relationship:** USED_FOR
- **Object:** use:animal_feed_(saltbush)_and_food
- **Qualifiers:** evidence_level=established_agronomic; products=saltbush_fodder_(Australia),_some_species_edible; also_used_for_phytoremediation_and_land_rehabilitation
- **Evidence:** observational
- **Source:** Atriplex uses literature
- **Confidence:** high

### R-halo-14
- **Subject:** taxon:Tamarix
- **Relationship:** USED_FOR
- **Object:** use:ornamental_and_windbreak
- **Qualifiers:** evidence_level=traditional_use; note=ornamental_use_in_desert_landscapes; windbreak_function; invasive_in_some_regions
- **Evidence:** observational
- **Source:** Tamarix uses literature
- **Confidence:** medium

### R-halo-15
- **Subject:** taxon:halophytes_(Salicornia,_Atriplex,_Suaeda,_Tamarix)
- **Relationship:** PROVIDES_ECOSYSTEM_SERVICE
- **Object:** process:soil_stabilization_and_phytoremediation
- **Qualifiers:** mechanism=root_systems_stabilize_soils; some_species_absorb_heavy_metals_and_excess_salts; used_in_land_rehabilitation_and_coastal_protection
- **Evidence:** observational
- **Source:** halophyte ecosystem services literature
- **Confidence:** high

## Invasive species concerns

### R-halo-16
- **Subject:** taxon:Tamarix
- **Relationship:** INVASIVE_IN
- **Object:** place:US_Southwest_and_other_arid_regions
- **Qualifiers:** impact=water_consumption,_soil_salinity_changes,_native_plant_displacement; management=biological_control_with_Diorhabda_beetles
- **Evidence:** observational
- **Source:** Tamarix invasion literature
- **Confidence:** high
- **Notes:** Tamarisk invasion is a major ecological issue in the US Southwest — it consumes large amounts of water and alters riparian ecosystems.

### R-halo-17
- **Subject:** taxon:Atriplex (some species)
- **Relationship:** INVASIVE_IN
- **Object:** place:some_regions
- **Qualifiers:** note=some_Atriplex_species_have_invasive_potential_in_non-native_ranges; most_are_native_halophytes
- **Evidence:** observational
- **Source:** Atriplex invasion literature
- **Confidence:** low
- **Notes:** Most Atriplex species are native halophytes; invasiveness varies by species and region.

## Linked corpus documents

- `halophyte_salt_exclusion.md` — salt exclusion mechanism
- `mangrove_aerial_roots.md` — mangrove salt tolerance
- `saltmarsh_spartina.md` — salt marsh grasses
- `10_plant_ecology/` — saline ecosystems
- `11_plant_adaptations/` — halophyte adaptations
- `invasive_plants_examples.md` — invasive species
