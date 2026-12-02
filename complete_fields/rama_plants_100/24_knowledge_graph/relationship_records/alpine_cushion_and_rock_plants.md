---
title: Relationship Records — Alpine Cushion Plants and Rock Plants
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: alpine_cushion_and_rock_plants
document_type: dataset
evidence_type: observational
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/alpine_cushion_and_rock_plants.md
---

# Alpine Cushion Plants and Rock Plants

This cluster records relationships of specific alpine plant groups beyond the general alpine slow growth record in `alpine_slow_growth.md`: **cushion plants** (*Silene acaulis*, *Diapensia*, *Androsace*, *Saxifraga* spp.), **rock plants** (*Saxifraga* on cliffs), **mat-forming species** (*Loiseleuria*, *Dryas* in alpine zones), and **snowbed specialists** (*Ranunculus glacialis* in alpine settings). These represent extreme adaptations to alpine environments.

## Cushion plants

### R-alpinecush-01
- **Subject:** taxon:cushion_plants (Silene acaulis, Diapensia lapponica, Androsace spp., Saxifraga spp.)
- **Relationship:** HAS_TRAIT
- **Object:** trait:cushion_growth_form
- **Qualifiers:** structure=tight_dome-shaped_mats_of_leaves_and_stems; mechanism=creates_boundary_layer_and_microclimate; thermal_buffer_against_extreme_temperature_fluctuations; wind_protection
- **Evidence:** direct-experimental (microclimate measurements)
- **Source:** alpine cushion plant literature
- **Confidence:** high

### R-alpinecush-02
- **Subject:** taxon:cushion_plants
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:microclimate_moderation
- **Qualifiers:** mechanism=dense_mat_traps_heat_and_reduces_wind_exposure; internal_temperature_can_be_significantly_warmer_than_ambient; creates_favorable_microhabitat_for_growth_and_reproduction
- **Evidence:** direct-experimental
- **Source:** alpine microclimate literature
- **Confidence:** high

### R-alpinecush-03
- **Subject:** taxon:Silene acaulis
- **Relationship:** HAS_TRAIT
- **Object:** trait:extreme_longevity_and_slow_growth
- **Qualifiers:** note=cushions_can_be_centuries_old; growth_is_extremely_slow; individual_cushions_persist_across_decades_to_centuries; resource_storage_in_woody_base
- **Evidence:** observational (long-term studies)
- **Source:** Silene acaulis demography literature
- **Confidence:** high

### R-alpinecush-04
- **Subject:** taxon:Diapensia lapponica
- **Relationship:** HAS_TRAIT
- **Object:** trait:dwarf_evergreen_shrub_form
- **Qualifiers:** structure=low_prostrate_evergreen_shrub; small_leaves_reduce_water_loss; common_in_Arctic_and_alpine_heathlands
- **Evidence:** observational
- **Source:** Diapensia biology literature
- **Confidence:** high

### R-alpinecush-05
- **Subject:** taxon:Androsace spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:cushion_form_and_rock_crevice_habitat
- **Qualifiers:** mechanism=cushions_grow_in_rock_crevices_and_stony_soils; root_systems_penetrate_cracks; cushion_form_protects_against_wind_and_desiccation
- **Evidence:** observational
- **Source:** Androsace ecology literature
- **Confidence:** high

## Rock plants and cliff specialists

### R-alpinecush-06
- **Subject:** taxon:Saxifraga spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:alpine_rock_crevices_and_cliffs
- **Qualifiers:** range=cosmopolitan_alpine_distribution; habitat=rock_crevices,_cliff_ledges,_and_stony_soils; many_species_are_endemic_to_specific_mountain_ranges
- **Evidence:** observational
- **Source:** Saxifraga ecology literature
- **Confidence:** high

### R-alpinecush-07
- **Subject:** taxon:Saxifraga spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:rosette_or_cushion_growth_and_drought_tolerance
- **Qualifiers:** mechanism=compact_forms_reduce_water_loss; some_species_have_waxy_or_hairy_leaves; root_systems_penetrate_rock_cracks_for_water_and_nutrients
- **Evidence:** observational
- **Source:** Saxifraga morphology literature
- **Confidence:** high

### R-alpinecush-08
- **Subject:** taxon:alpine_rock_plants
- **Relationship:** HAS_TRAIT
- **Object:** trait:chasmophyte_adaptations
- **Qualifiers:** mechanism=root_systems_penetrate_rock_cracks; leaves_and_stems_tolerate_wind_exposure_and_temperature_fluctuations; nutrient_capture_from_rock_weathering_and_dust_deposition
- **Evidence:** observational
- **Source:** chasmophyte ecology literature
- **Confidence:** high

## Mat-forming and dwarf shrub species

### R-alpinecush-09
- **Subject:** taxon:Loiseleuria procumbens
- **Relationship:** HAS_TRAIT
- **Object:** trait:prostrate_mat-forming_evergreen_shrub
- **Qualifiers:** structure=low_mat_forming_shrub_with_small_leaves; common_in_alpine_heathlands_and_Arctic_tundra; evergreen_adaptation_to_short_season
- **Evidence:** observational
- **Source:** Loiseleuria biology literature
- **Confidence:** high

### R-alpinecush-10
- **Subject:** taxon:Dryas spp._in_alpine_zones
- **Relationship:** HAS_TRAIT
- **Object:** trait:cushion_or_mats_with_nitrogen_fixing_symbiosis
- **Qualifiers:** mechanism=dense_mats_trap_heat; nitrogen-fixing_root_nodules_(actinorhizal_symbiosis_with_Frankia); important_pioneer_and_community_builder
- **Evidence:** direct-experimental
- **Source:** Dryas biology literature
- **Confidence:** high

### R-alpinecush-11
- **Subject:** taxon:Phyllodoce and Cassiope
- **Relationship:** HAS_TRAIT
- **Object:** trait:dwarf_shrub_form_and_bell-shaped_flowers
- **Qualifiers:** structure=low_shrubs_with_small_bell-shaped_flowers; pollinated_by_flies_and_bees; common_in_alpine_heathlands
- **Evidence:** observational
- **Source:** alpine dwarf shrub literature
- **Confidence:** high

## Snowbed and late-snow specialists

### R-alpinecush-12
- **Subject:** taxon:snowbed_specialists (Ranunculus glacialis, Saxifraga oppositifolia, etc.)
- **Relationship:** GROWS_IN
- **Object:** habitat:alpine_snowbeds_and_late-lying_snow_patches
- **Qualifiers:** mechanism=species_grow_in_areas_where_snow_lingers_longest; delayed_growing_season_but_protected_from_frost; short_but_reliable_growing_window
- **Evidence:** observational
- **Source:** alpine snowbed ecology literature
- **Confidence:** high

### R-alpinecush-13
- **Subject:** taxon:Ranunculus glacialis
- **Relationship:** HAS_TRAIT
- **Object:** trait:adaptation_to_late-snow_melt_and_short_season
- **Qualifiers:** mechanism=flowers_appear_soon_after_snowmelt; rapid_development_in_compressed_season; tolerance_of_low_temperatures_and_high_UV
- **Evidence:** direct-experimental
- **Source:** Ranunculus glacialis physiology literature
- **Confidence:** high

## Nutrient acquisition in alpine environments

### R-alpinecush-14
- **Subject:** taxon:alpine_cushion_and_rock_plants
- **Relationship:** HAS_TRAIT
- **Object:** trait:nutrient_acquisition_from_mineral_weathering_and_mycorrhizae
- **Qualifiers:** mechanism=root_systems_extract_nutrients_from_rock_cracks; ericoid_my corrhizae_in_Ericaceae_species; carnivory_is_rare_in_alpine_cushion_plants
- **Evidence:** direct-experimental
- **Source:** alpine nutrient acquisition literature
- **Confidence:** high

### R-alpinecush-15
- **Subject:** taxon:Dryas and other_actinorhizal_alpine_plants
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:biological_nitrogen_fixation
- **Qualifiers:** symbiont=Frankia_actinobacteria; mechanism=root_nodules_fix_atmospheric_nitrogen; critical_in_nutrient-poor_alpine_soils; see `legume_rhizobium.md`
- **Evidence:** direct-experimental
- **Source:** actinorhizal symbiosis literature
- **Confidence:** high

## Pollination and reproduction

### R-alpinecush-16
- **Subject:** taxon:cushion_plants_and_rock_plants
- **Relationship:** POLLINATED_BY
- **Object:** fauna:flies_bees_and_butterflies
- **Qualifiers:** constraint=short_flowering_window; often_generalist_due_to_unpredictable_pollinator_availability; some_species_have_showy_flowers_to_attract_scarce_pollinators
- **Evidence:** observational
- **Source:** alpine pollination literature
- **Confidence:** high

### R-alpinecush-17
- **Subject:** taxon:cushion_plants
- **Relationship:** HAS_TRAIT
- **Object:** trait:long-lived_perennial_and_vegetative_propagation
- **Qualifiers:** mechanism=cushions_expand_slowly_by_vegetative_growth; clonal_propagation_via_layering_or_fragmentation; individual_cushions_persist_for_centuries
- **Evidence:** observational
- **Source:** cushion plant demography literature
- **Confidence:** high

## Climate change vulnerability

### R-alpinecush-18
- **Subject:** taxon:alpine_cushion_and_rock_plants
- **Relationship:** THREATENED_BY
- **Object:** process:climate_warming_and_treeline_advancement
- **Qualifiers:** drivers=warming_shifts_habitat_upward; treeline_expansion_competes_out_alpine_species; snowmelt_timing_changes_affect_phenology; cushion_plants_are_climate-sensitive
- **Evidence:** observational (long-term studies)
- **Source:** alpine climate change literature; `alpine_slow_growth.md` R-alpine-13
- **Confidence:** high

### R-alpinecush-19
- **Subject:** taxon:cushion_plants
- **Relationship:** THREATENED_BY
- **Object:** process:trampling_and_recreation_pressure
- **Qualifiers:** drivers=tourism_and_recreation_can_damage_slow-growing_cushions; recovery_is_extremely_slow; some_species_are_fragile
- **Evidence:** observational
- **Source:** alpine conservation literature
- **Confidence:** high

## Linked corpus documents

- `alpine_slow_growth.md` — general alpine adaptations
- `arctic_tundra_plants.md` — Arctic plants
- `mycorrhizal_types_ericoid_arbutoid_monotropoid.md` — ericoid mycorrhiza
- `legume_rhizobium.md` — actinorhizal symbiosis
- `10_plant_ecology/` — alpine ecosystems
- `11_plant_adaptations/` — stress tolerance
- `17_conservation/` — alpine conservation
