---
title: Relationship Records — Mangrove Genera and Zonation
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: mangrove_species_zonation
document_type: dataset
evidence_type: observational
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/mangrove_species_zonation.md
---

# Mangrove Genera and Zonation

This cluster records relationships of mangrove genera beyond the general aerial root mechanism in `mangrove_aerial_roots.md`: species-level diversity across major mangrove genera — **Rhizophora** (red mangroves), **Avicennia** (black mangroves), **Sonneratia**, **Bruguiera**, **Ceriops**, **Kandelia**, **Lumnitzera**, **Aegiceras**, and **Pelliciera**. It covers their distribution, zonation patterns, and ecological roles.

## Taxonomic placement

### R-mang-01
- **Subject:** taxon:Rhizophora
- **Relationship:** BELONGS_TO
- **Object:** taxon:Rhizophoraceae
- **Qualifiers:** rank=genus; note=~8_species_estimates_vary; iconic_red_mangroves; tropical_tide-dominated_coasts
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Rhizophoraceae taxonomy
- **Confidence:** high

### R-mang-02
- **Subject:** taxon:Avicennia
- **Relationship:** BELONGS_TO
- **Object:** taxon:Acanthaceae (or Avicenniaceae depending on classification)
- **Qualifiers:** rank=genus; note=~8_species_estimates_vary; black_mangroves; salt_excluders; widespread
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Avicennia taxonomy
- **Confidence:** high

### R-mang-03
- **Subject:** taxon:Sonneratia
- **Relationship:** BELONGS_TO
- **Object:** taxon:Lythraceae
- **Qualifiers:** rank=genus; note=~6_species_estimates_vary; Sonneratia_mangroves; Indo-Pacific
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Sonneratia taxonomy
- **Confidence:** high

### R-mang-04
- **Subject:** taxon:Bruguiera and Ceriops
- **Relationship:** BELONGS_TO
- **Object:** taxon:Rhizophoraceae
- **Qualifiers:** note=major_Indo-Pacific_mangrove_genera; often_dominate_inner_zones
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-mang-05
- **Subject:** taxon:Kandelia and Lumnitzera
- **Relationship:** BELONGS_TO
- **Object:** taxon:Rhizophoraceae and Combretaceae_respectively
- **Qualifiers:** note=Kandelia_in_Rhizophoraceae; Lumnitzera_in_Combretaceae; both_are_significant_Indo-Pacific_mangroves
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

## Salt tolerance mechanisms

### R-mang-06
- **Subject:** taxon:Rhizophora spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_exclusion_at_roots_and_salt_secretion_in_leaves
- **Qualifiers:** mechanism=root_systems_exclude_most_salt; leaves_have_salt-excreting_glands; salt_accumulates_in_old_leaves_and_is_shed
- **Evidence:** direct-experimental
- **Source:** mangrove physiology literature
- **Confidence:** high

### R-mang-07
- **Subject:** taxon:Avicennia spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_exclusion_and_pneumatophore_roots
- **Qualifiers:** mechanism=roots_exclude_salt_at_uptake; pneumatophores_(breathing_roots)_emerge_from_mud; salt_is_excreted_via_leaf_glands
- **Evidence:** direct-experimental
- **Source:** mangrove physiology literature
- **Confidence:** high

### R-mang-08
- **Subject:** taxon:Sonneratia spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:knee_roots_and_salt_tolerance
- **Qualifiers:** mechanism=knee_roots_(horizontal_arched_roots)_aid_gas_exchange; salt_exclusion_at_roots; some_species_have_flower_buds_that_abscise_if_not_pollinated
- **Evidence:** direct-experimental
- **Source:** mangrove physiology literature
- **Confidence:** high

### R-mang-09
- **Subject:** taxon:Bruguiera and Ceriops
- **Relationship:** HAS_TRAIT
- **Object:** trait:knee_roots_and_propagule_dispersal
- **Qualifiers:** mechanism=knee_roots_for_gas_exchange; viviparous_propagules_that_float_and_establish_in_mud; salt_tolerance_varies
- **Evidence:** direct-experimental
- **Source:** mangrove physiology literature
- **Confidence:** high

## Zonation patterns

### R-mang-10
- **Subject:** taxon:Rhizophora spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:tide-dominated_seaward_mangrove_zone
- **Qualifiers:** position=seaward_edge_closest_to_open_water; mechanism=tolerates_longest_inundation; viviparous_propagules_establish_in_mud
- **Evidence:** observational
- **Source:** mangrove zonation literature
- **Confidence:** high

### R-mang-11
- **Subject:** taxon:Avicennia spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:landward_or_intermediate_mangrove_zone
- **Qualifiers:** position=landward_of_Rhizophora_or_in_intermediate_zones; mechanism=tolerates_less_inundation; pneumatophores_indicate_muddy_soils
- **Evidence:** observational
- **Source:** mangrove zonation literature
- **Confidence:** high

### R-mang-12
- **Subject:** taxon:Sonneratia, Bruguiera, Ceriops, Kandelia
- **Relationship:** GROWS_IN
- **Object:** habitat:Indo-Pacific_mangrove_zones
- **Qualifiers:** note=these_genera_dominate_Indo-Pacific_mangroves; zonation_depends_on_tide_level_salinity_and_sedimentation
- **Evidence:** observational
- **Source:** mangrove zonation literature
- **Confidence:** high

### R-mang-13
- **Subject:** taxon:Lumnitzera and Aegiceras
- **Relationship:** GROWS_IN
- **Object:** habitat:landward_high_mangrove_or_back_mangrove_zones
- **Qualifiers:** position=landward_edge_or_associated_habitats; some_species_tolerate_less_saline_conditions
- **Evidence:** observational
- **Source:** mangrove zonation literature
- **Confidence:** medium

## Reproduction and dispersal

### R-mang-14
- **Subject:** taxon:Rhizophora, Bruguiera, Ceriops
- **Relationship:** HAS_TRAIT
- **Object:** trait:vivipary_(propagule_development_on_parent_plant)
- **Qualifiers:** mechanism=embryo_develops_into_propagule_while_still_attached_to_parent; propagule_falls_and_floats_until_establishing_in_mud; ensures_establishment_in_tidal_environment
- **Evidence:** direct-experimental
- **Source:** mangrove reproductive biology literature
- **Confidence:** high

### R-mang-15
- **Subject:** taxon:Avicennia and Sonneratia
- **Relationship:** HAS_TRAIT
- **Object:** trait:cryptovivipary_or_semi-vivipary
- **Qualifiers:** mechanism=propagules_develop_differently_than_Rhizophora; some_have_cryptovivipary_(embryo_protected_in_seed); others_have_semi-viviparous_development
- **Evidence:** direct-experimental
- **Source:** mangrove reproductive biology literature
- **Confidence:** high

### R-mang-16
- **Subject:** taxon:mangroves_(all_genera)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:wind_and_insects_(bees,_flies)
- **Qualifiers:** mechanism=wind_pollination_common; some_species_have_insect_pollination; flowers_adapted_to_local_vectors
- **Evidence:** observational
- **Source:** mangrove pollination literature
- **Confidence:** high

## Ecological roles

### R-mang-17
- **Subject:** taxon:mangroves_(all_genera)
- **Relationship:** PROVIDES_ECOSYSTEM_SERVICE
- **Object:** process:coastal_protection_and_nursery_habitat
- **Qualifiers:** mechanism=root_systems_stabilize_shorelines_and_reduce_wave_energy; provide_nursery_habitat_for_fish_and_crustaceans; protect_coastal_communities_from_storms
- **Evidence:** observational
- **Source:** mangrove ecosystem services literature
- **Confidence:** high

### R-mang-18
- **Subject:** taxon:mangroves_(all_genera)
- **Relationship:** PROVIDES_ECOSYSTEM_SERVICE
- **Object:** process:carbon_sequestration_and_biodiversity_support
- **Qualifiers:** mechanism=mangrove_forests_store_large_amounts_of_carbon_in_soil; support_high_biodiversity_of_specialized_species
- **Evidence:** observational
- **Source:** mangrove ecology literature
- **Confidence:** high

### R-mang-19
- **Subject:** taxon:mangroves_(all_genera)
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:my corrhizal_fungi_and_nitrogen-fixing_bacteria
- **Qualifiers:** note=mangroves_have_my corrhizal_associations_and_some_have_nitrogen-fixing_bacteria_in_root_nodules; symbioses_important_in_nutrient_poor_sediments
- **Evidence:** observational
- **Source:** mangrove symbiosis literature
- **Confidence:** medium

## Threats and conservation

### R-mang-20
- **Subject:** taxon:mangroves_(all_genera)
- **Relationship:** THREATENED_BY
- **Object:** process:deforestation,_aquaculture,_and_climate_change
- **Qualifiers:** drivers=shrimp_farming,_coastal_development,_sea_level_rise,_logging; mangroves_among_most_threatened_ecosystems_globally
- **Evidence:** observational
- **Source:** mangrove conservation literature
- **Confidence:** high

### R-mang-21
- **Subject:** taxon:Rhizophora and other_mangroves
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:tropical_and_subtropical_coastlines_globally
- **Qualifiers:** range=tropics_and_subtropics; major_regions=Indo-Pacific,_Atlantic_Caribbean,_East_Africa; some_species_have_limited_ranges
- **Evidence:** observational
- **Source:** mangrove distribution literature
- **Confidence:** high

## Linked corpus documents

- `mangrove_aerial_roots.md` — aerial root adaptations
- `seagrass_meadow.md` — related coastal ecosystems
- `halophyte_saline_specialists.md` — salt tolerance
- `10_plant_ecology/` — coastal ecosystems
- `17_conservation/` — mangrove conservation
- `ecosystem_engineers_dune_saltmarsh.md` — coastal ecosystem engineers
