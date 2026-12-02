---
title: Relationship Records — Euglossine Bee Pollination of Orchids
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: euglossine_bee_orchid_pollination
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/euglossine_bee_orchid_pollination.md
---

# Euglossine Bee Pollination of Neotropical Orchids

This cluster records the relationships of **euglossine bees** (tribe Euglossini, family Apidae) and their role as primary pollinators of thousands of Neotropical orchids. Male bees collect floral fragrances (volatile compounds) from orchid flowers for use in mate attraction — a unique pollination mutualism where the male bee is the sole pollinator and the flower provides fragrance rather than nectar.

## Taxonomic placement

### R-eugl-01
- **Subject:** taxon:Orchidaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Asparagales
- **Qualifiers:** note=largest_plant_family_(~25,000-28,000_species_estimates_vary); dominant_in_tropics
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-eugl-02
- **Subject:** fauna:euglossine_bees (tribe Euglossini)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Apidae
- **Qualifiers:** note=~200_species_of_fragrance-collecting_bees_endemic_to_Neotropics
- **Evidence:** taxonomic-interpretation
- **Source:** bee taxonomy literature
- **Confidence:** high

## Pollination mechanics

### R-eugl-03
- **Subject:** taxon:Orchidaceae (many Neotropical species)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:euglossine_bees (male bees)
- **Qualifiers:** mechanism=male_bees_visit_flowers_to_collect_fragrances; pollinaria_attach_to_bee_body; bees_transfer_pollinaria_to_other_flowers; no_nectar_reward
- **Evidence:** direct-experimental (field observations + chemical analysis)
- **Source:** orchid-euglossine bee literature (Dressler; Roubik)
- **Confidence:** high

### R-eugl-04
- **Subject:** fauna:euglossine_bees (male bees)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:fragrance_collection_for_mate_attraction
- **Qualifiers:** mechanism=males_collect_specific_floral_volatiles_and_store_them_in_leg_pouches; use_fragrances_in_lek_display_sites_for_female_attraction; each_species_prefers_specific_compounds
- **Evidence:** direct-experimental
- **Source:** euglossine bee biology literature (Eltz et al.)
- **Confidence:** high
- **Notes:** The fragrance-collection behavior is unique to euglossine bees and drives orchid pollination.

### R-eugl-05
- **Subject:** taxon:Orchidaceae (fragrance-rewarding species)
- **Relationship:** PRODUCES
- **Object:** product:floral_fragrances (volatile compounds)
- **Qualifiers:** chemistry=species-specific_blend_of_terpenes,_aromatics,_esters; some_compounds_only_produced_by_orchids; used_by_male_bees_for_mating_displays
- **Evidence:** direct-experimental (GC-MS chemical analysis)
- **Source:** orchid chemical ecology literature
- **Confidence:** high

### R-eugl-06
- **Subject:** taxon:Orchidaceae (fragrance-rewarding species)
- **Relationship:** HAS_TRAIT
- **Object:** trait:deceptive_pollination (no nectar reward)
- **Qualifiers:** note=flowers_provide_fragrance_but_no_nectar; males_are_duplicitous_pollinators; females_do_not_visit_flowers
- **Evidence:** observational
- **Source:** orchid pollination literature
- **Confidence:** high

### R-eugl-07
- **Subject:** taxon:Orchidaceae (fragrance-rewarding species)
- **Relationship:** HAS_TRAIT
- **Object:** trait:complex_flower_morphology_adapted_to_bee
- **Qualifiers:** structure=elaborate_lip,_column,_pollinaria; mechanism=forces_bee_into_specific_position_for_pollinaria_transfer; some_species_have_one-to-one_bee specificity
- **Evidence:** direct-experimental
- **Source:** orchid morphology literature
- **Confidence:** high

## Specificity and coevolution

### R-eugl-08
- **Subject:** taxon:Orchidaceae (many species)
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:euglossine_bees
- **Qualifiers:** network_structure=highly_modular_and_specialized; many_orchid_species_pollinated_by_single_bee_species_or_few; fragrance_composition_drives_specificity
- **Evidence:** observational (network analyses)
- **Source:** orchid-pollinator network literature
- **Confidence:** high

### R-eugl-09
- **Subject:** fauna:euglossine_bees
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:lek_breeding_system
- **Qualifiers:** mechanism=males_gather_at_display_sites_(leks),_display_collected_fragrances_to_attract_females; fragrance_collection_directly_tied_to_mating_success
- **Evidence:** direct-experimental
- **Source:** euglossine bee behavioral ecology literature
- **Confidence:** high

### R-eugl-10
- **Subject:** taxon:Orchidaceae (fragrance-rewarding species)
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_and_subtropical_forests_of_Neotropics
- **Qualifiers:** range=Central_and_South_America,_Caribbean; note=some_species_extend_to_southeast_Asia_and_Africa
- **Evidence:** observational
- **Source:** orchid distribution literature
- **Confidence:** high

### R-eugl-11
- **Subject:** taxon:Orchidaceae (epiphytic species)
- **Relationship:** HAS_TRAIT
- **Object:** trait:epiphytic_and_terrestrial_growth_forms
- **Qualifiers:** note=many_fragrance-rewarding_orchids_are_epiphytic; pseudobulbs_and_air_roots_adapted_to_canopy_life
- **Evidence:** observational
- **Source:** orchid biology literature
- **Confidence:** high

## Broader orchid pollination

### R-eugl-12
- **Subject:** taxon:Orchidaceae (family-wide)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:diverse_vectors_including_bees,_flies,_moths,_birds,_bats
- **Qualifiers:** note=euglossine_bees_dominate_Neotropical_orchid_pollination_but_other_pollinators_exist; some_orchids_are_self-pollinating_or_apomictic
- **Evidence:** observational
- **Source:** orchid pollination literature
- **Confidence:** high

### R-eugl-13
- **Subject:** taxon:Orchidaceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:mycorrhizal_dependency_for_germination
- **Qualifiers:** note=orchid_seeds_are_dust-like_and_require_mycorrhizal_fungi_for_germination; see `orchid_mycorrhiza.md`
- **Evidence:** direct-experimental
- **Source:** `orchid_mycorrhiza.md` R-orchid-04
- **Confidence:** high

## Conservation and threats

### R-eugl-14
- **Subject:** taxon:Orchidaceae (many species)
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss,_overcollection,_and_pollinator_decline
- **Qualifiers:** drivers=deforestation,_illegal_collection_for_horticulture,_euglossine_bee_decline_from_pesticides_and_habitat_loss
- **Evidence:** observational
- **Source:** orchid conservation literature; CITES listings
- **Confidence:** high

### R-eugl-15
- **Subject:** fauna:euglossine_bees
- **Relationship:** THREATENED_BY
- **Object:** process:pesticide_use_and_deforestation
- **Qualifiers:** note=bees_are_sensitive_to_agrochemicals_and_habitat_fragmentation; declines_would_impact_orchid_reproduction
- **Evidence:** observational
- **Source:** bee conservation literature
- **Confidence:** medium

## Linked corpus documents

- `orchid_mycorrhiza.md` — orchid-fungal symbiosis
- `coevolution_pollinator_syndrome.md` — deceptive pollination
- `11_plant_adaptations/` — epiphytic adaptations
- `17_conservation/` — orchid conservation
- `18_plant_geography/` — Neotropical distribution
