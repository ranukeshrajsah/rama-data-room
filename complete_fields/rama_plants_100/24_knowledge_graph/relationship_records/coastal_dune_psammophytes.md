---
title: Relationship Records — Coastal Dune Psammophytes
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: coastal_dune_psammophytes
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/coastal_dune_psammophytes.md
---

# Coastal Dune Psammophytes — Sand-Loving Plants

This cluster records the relationships of **psammophytes** — plants adapted to sandy, nutrient-poor, drought-prone substrates — focusing on coastal dune species such as *Ammophila arenaria* (marram grass), *Leymus mollis* (beach rye), *Elymus giganteus*, *Cakile maritima* (sea rocket), *Honckenya peploides* (sea purslane), and *Salix* and *Betula* dune thickets. These plants engineer dune ecosystems and face severe coastal development pressures.

## The psammophyte syndrome

### R-dune-01
- **Subject:** trait:psammophytes
- **Relationship:** HAS_TRAIT
- **Object:** trait:sand_adaptation_syndrome
- **Qualifiers:** adaptations=deep_rooting,_rhizomatous_spread,_leaf_pubescence,_salt_tolerance,_drought_tolerance; see `halophyte_saline_specialists.md` for_salt_tolerance
- **Evidence:** comparative
- **Source:** dune plant ecology literature
- **Confidence:** high

### R-dune-02
- **Subject:** trait:psammophytes
- **Relationship:** GROWS_IN
- **Object:** habitat:coastal_dunes_and_sandy_soils
- **Qualifiers:** note=sandy_soils_with_low_nutrients,_high_drainage,_salt_spray,_wind_exposure; dune_zonation_from_beach_to_inland
- **Evidence:** observational
- **Source:** coastal ecology literature
- **Confidence:** high

## Key dune grasses and engineers

### R-dune-03
- **Subject:** taxon:Ammophila_arenaria (marram grass)
- **Relationship:** DOMINATES
- **Object:** habitat:foredunes_and_dune_slacks_Northwest_Europe
- **Qualifiers:** note=primary_dune-building_grass; extensive_rhizome_system_traps_sand; see `saltmarsh_spartina.md` for_comparison_with_salt_marsh_grasses
- **Evidence:** observational
- **Source:** dune ecology literature
- **Confidence:** high

### R-dune-04
- **Subject:** taxon:Leymus_mollis (beach rye)
- **Relationship:** DOMINATES
- **Object:** habitat:foredunes_western_North_America
- **Qualifiers:** note=dominant_dune_grass_on_western_North_American_coasts; rhizomatous; salt-tolerant
- **Evidence:** observational
- **Source:** dune ecology literature
- **Confidence:** high

### R-dune-05
- **Subject:** taxon:Elymus_giganteus and other_dune_grasses
- **Relationship:** DOMINATES
- **Object:** habitat:foredunes
- **Qualifiers:** note=many_grass_species_engineer_dunes_worldwide; see `c4_photosynthesis_grasses.md` for_C4_vs_C3_dune_grasses
- **Evidence:** observational
- **Source:** dune grass literature
- **Confidence:** high

## Dune herbs and specialists

### R-dune-06
- **Subject:** taxon:Cakile_maritima (sea rocket)
- **Relationship:** GROWS_IN
- **Object:** habitat:upper_beach_and_early_dune
- **Qualifiers:** note=annual_pioneer_on_upper_beach; salt-tolerant; dispersed_by_wind_and_water
- **Evidence:** observational
- **Source:** coastal botany literature
- **Confidence:** high

### R-dune-07
- **Subject:** taxon:Honckenya_peploides (sea purslane)
- **Relationship:** GROWS_IN
- **Object:** habitat:upper_beach_and_fore_dune
- **Qualifiers:** note=succulent_halophyte; salt-tolerant; common_on_North_Atlantic_coasts
- **Evidence:** observational
- **Source:** coastal botany literature
- **Confidence:** high

### R-dune-08
- **Subject:** trait:psammophytes
- **Relationship:** HAS_TRAIT
- **Object:** trait:dune_engineering_role
- **Qualifiers:** note=root_systems_trap_wind-blown_sand,_building_and_stabilizing_dunes; loss_of_dune_grasses_leads_to_dune_erosion
- **Evidence:** comparative
- **Source:** dune geomorphology literature
- **Confidence:** high

## Threats

### R-dune-09
- **Subject:** trait:psammophytes
- **Relationship:** THREATENED_BY
- **Object:** process:coastal_development_and_invasive_species
- **Qualifiers:** threats=urbanization,_invasive_plants_(e.g._Ehrharta_on_some_coasts),_trampling,_climate_change_sea_level_rise
- **Evidence:** observational
- **Source:** coastal conservation literature
- **Confidence:** high

### R-dune-10
- **Subject:** taxon:Ammophila_arenaria
- **Relationship:** INVASIVE_IN
- **Object:** place:some_non-native_coasts
- **Qualifiers:** note=introduced_to_some_regions_where_it_becomes_invasive_(e.g._parts_of_North_America); native_to_Europe
- **Evidence:** observational
- **Source:** invasive species literature
- **Confidence:** medium
- **Notes:** Ammophila is native to Europe but invasive on some North American coasts.

## Linked corpus documents

- `halophyte_saline_specialists.md` — halophytes
- `saltmarsh_spartina.md` — salt marsh grasses
- `excoecaria_osbornia_saline_trees.md` — coastal saline trees
- `17_conservation/` — coastal conservation
- `10_plant_ecology/` — coastal ecosystems
