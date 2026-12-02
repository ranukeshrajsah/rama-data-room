---
title: "Relationship Records — Carnivorous Plants: Pinguicula, Aldrovanda, Utricularia"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/carnivorous_pinguicula_aldrovanda_utricularia.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: carnivorous_pinguicula_aldrovanda_utricularia
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Carnivorous Plants: Pinguicula, Aldrovanda, and Utricularia

This cluster records the relationships of three carnivorous plants in the family Lentibulariaceae: **butterworts** (*Pinguicula* spp.), **waterwheel** (*Aldrovanda vesiculosa*), and **bladderworts** (*Utricularia* spp.). These represent the family's three carnivorous strategies — sticky-leaf traps, underwater snap traps, and underwater suction traps — and include the only aquatic snap-trap carnivore and one of the most diverse carnivorous plant genera.

## Taxonomic placement

### R-carn4-01
- **Subject:** taxon:Pinguicula (butterworts)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Lentibulariaceae
- **Qualifiers:** rank=genus; note=~80_species_estimates_vary; cosmopolitan_distribution
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Lentibulariaceae taxonomy
- **Confidence:** high

### R-carn4-02
- **Subject:** taxon:Aldrovanda vesiculosa
- **Relationship:** BELONGS_TO
- **Object:** taxon:Lentibulariaceae
- **Qualifiers:** rank=species; note=monotypic_genus; only_aquatic_snap-trap_carnivore; widespread_but_rare
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Aldrovanda biology
- **Confidence:** high

### R-carn4-03
- **Subject:** taxon:Utricularia (bladderworts)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Lentibulariaceae
- **Qualifiers:** rank=genus; note=~220_species_estimates_vary; largest_carnivorous_plant_genus; aquatic_and_terrestrial_species
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Utricularia taxonomy
- **Confidence:** high

### R-carn4-04
- **Subject:** taxon:Lentibulariaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Lamiales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Pinguicula — butterwort sticky traps

### R-carn4-05
- **Subject:** taxon:Pinguicula spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:sticky-leaf_glue_trap_with_enzyme_secretion
- **Qualifiers:** structure=leaves_have_sticky_glandular_trichomes_and_sessile_glands_that_secrete_digestive_enzymes; trap_is_passive; leaves_can_roll_slightly
- **Evidence:** direct-experimental
- **Source:** Pinguicula morphology literature
- **Confidence:** high

### R-carn4-06
- **Subject:** taxon:Pinguicula spp.
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:passive_glue_trapping_and_digestion
- **Qualifiers:** mechanism=insects_stick_to_glands; sessile_glands_secrete_proteases_and_other_enzymes_to_digest_prey; nutrients_absorbed_through_leaf_surface
- **Evidence:** direct-experimental
- **Source:** Pinguicula physiology literature
- **Confidence:** high

### R-carn4-07
- **Subject:** taxon:Pinguicula spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:cosmopolitan_(tropical_to_arctic)_wetlands_and_moist_rocks
- **Qualifiers:** range=cosmopolitan_from_tropics_to_arctic; habitat=wetlands,_marshes,_rock_crevices,_epiphytic_sites; one_of_most_widely_distributed_carnivorous_genera
- **Evidence:** observational
- **Source:** Pinguicula ecology literature
- **Confidence:** high

### R-carn4-08
- **Subject:** taxon:Pinguicula spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:heterophylly_and_seasonal_leaf_change
- **Qualifiers:** note=some_species_produce_different_leaf_types_in_different_seasons; carnivorous_leaves_in_growing_season; non-carnivorous_or_reduced_leaves_in_unfavorable_seasons
- **Evidence:** observational
- **Source:** Pinguicula biology literature
- **Confidence:** high

### R-carn4-09
- **Subject:** taxon:Pinguicula spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:insects_(bees,_flies,_butterflies)
- **Qualifiers:** mechanism=showy_flowers_on_scapes; insect_pollination; some_species_self-compatible
- **Evidence:** observational
- **Source:** Pinguicula pollination literature
- **Confidence:** high

## Aldrovanda vesiculosa — aquatic snap trap

### R-carn4-10
- **Subject:** taxon:Aldrovanda vesiculosa
- **Relationship:** HAS_TRAIT
- **Object:** trait:underwater_snap-trap_leaves
- **Qualifiers:** structure=free-floating_aquatic_plant_with_whorled_snap-trap_leaves; traps_resemble_miniature_Venus_flytraps; only_aquatic_snap-trap_carnivore
- **Evidence:** direct-experimental
- **Source:** Aldrovanda morphology literature
- **Confidence:** high

### R-carn4-11
- **Subject:** taxon:Aldrovanda vesiculosa
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:rapid_snap-trapping_of_aquatic_invertebrates
- **Qualifiers:** mechanism=trigger_hairs_on_trap_lobes; when_touched,_trap_closes_in_milliseconds_to_seconds; prey_(small_aquatic_crustaceans,_insect_larvae)_are_digested
- **Evidence:** direct-experimental
- **Source:** Aldrovanda physiology literature
- **Confidence:** high

### R-carn4-12
- **Subject:** taxon:Aldrovanda vesiculosa
- **Relationship:** GROWS_IN
- **Object:** habitat:freshwater_ponds_lakes_and_slow-moving_waters
- **Qualifiers:** range=cosmopolitan_but_now_rare; habitat=nutrient-poor_still_or_slow_freshwaters; sensitive_to_eutrophication_and_disturbance
- **Evidence:** observational
- **Source:** Aldrovanda ecology literature
- **Confidence:** high

### R-carn4-13
- **Subject:** taxon:Aldrovanda vesiculosa
- **Relationship:** POLLINATED_BY
- **Object:** process:self-pollination_and_insect_pollination
- **Qualifiers:** mechanism=flowers_are_small_and_emerge_above_water; self-compatible_but_insects_may_also_visit; aquatic_constraint_limits_pollen_vectors
- **Evidence:** observational
- **Source:** Aldrovanda reproductive biology literature
- **Confidence:** medium

## Utricularia — bladderwort suction traps

### R-carn4-14
- **Subject:** taxon:Utricularia spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:underwater_suction_bladders
- **Qualifiers:** structure=tiny_bladder-like_traps_on_subterranean_or_aquatic_leaves; traps_have_trigger_hairs_and_a_door; most_rapid_plant_movement_known
- **Evidence:** direct-experimental
- **Source:** Utricularia morphology literature
- **Confidence:** high
- **Notes:** Utricularia bladders are among the fastest-moving structures in the plant kingdom — they open in less than a millisecond.

### R-carn4-15
- **Subject:** taxon:Utricularia spp.
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:rapid_suction_trapping_of_microorganisms
- **Qualifiers:** mechanism=bladder_has_negative_pressure; when_trigger_hairs_are_touched,_door_opens_and_water_(with_prey)_is_sucked_in_at_high_speed; prey_include_protozoa,_rotifers,_nematodes,_small_crustaceans
- **Evidence:** direct-experimental (high-speed_photography,_pressure_measurements)
- **Source:** Utricularia physiology literature (Sydenham & Findlay)
- **Confidence:** high

### R-carn4-16
- **Subject:** taxon:Utricularia spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:cosmopolitan_wetlands_aquatic_and_terrestrial
- **Qualifiers:** range=cosmopolitan_from_tropics_to_arctic; habitat=aquatic_in_ponds,_wet_soils_on_land,_epiphytic_sites; largest_carnivorous_genus
- **Evidence:** observational
- **Source:** Utricularia ecology literature
- **Confidence:** high

### R-carn4-17
- **Subject:** taxon:Utricularia spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:tiny_seeds_and_wind_dispersal
- **Qualifiers:** note=seeds_are_extremely_small_(dust-like); wind-dispersed; some_species_have_myxospermous_seeds
- **Evidence:** observational
- **Source:** Utricularia reproductive biology literature
- **Confidence:** high

### R-carn4-18
- **Subject:** taxon:Utricularia spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:insects_(bees,_flies,_butterflies)
- **Qualifiers:** mechanism=showy_flowers_on_scapes_above_water_or_soil; insect_pollination; some_species_self-compatible
- **Evidence:** observational
- **Source:** Utricularia pollination literature
- **Confidence:** high

## Comparative carnivory in Lentibulariaceae

### R-carn4-19
- **Subject:** taxon:Lentibulariaceae (Pinguicula, Aldrovanda, Utricularia)
- **Relationship:** HAS_TRAIT
- **Object:** trait:three_distinct_carnivory_strategies
- **Qualifiers:** traps=sticky_leaves_(Pinguicula),_snap_traps_(Aldrovanda),_suction_bladders_(Utricularia); all_obtain_N_and_P_in_nutrient-poor_habitats; family_has_diverse_trap_types
- **Evidence:** comparative
- **Source:** carnivorous plant literature
- **Confidence:** high

### R-carn4-20
- **Subject:** taxon:Utricularia
- **Relationship:** HAS_TRAIT
- **Object:** trait:genome_reduction_and_compact_genome
- **Qualifiers:** note=Utricularia_has_unusually_small_genome_for_a_plant; carnivorous_lifestyle_may_drive_genome_streamlining; useful_model_for_genome_evolution
- **Evidence:** comparative genomic
- **Source:** Utricularia genomics literature
- **Confidence:** high

## Conservation

### R-carn4-21
- **Subject:** taxon:Aldrovanda vesiculosa
- **Relationship:** THREATENED_BY
- **Object:** process:eutrophication_and_habitat_loss
- **Qualifiers:** drivers=nutrient_pollution,_water_level_changes,_habitat_destruction,_invasive_species; conservation_status=protected_in_many_countries
- **Evidence:** observational
- **Source:** Aldrovanda conservation literature
- **Confidence:** high

### R-carn4-22
- **Subject:** taxon:Pinguicula and Utricularia spp.
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_collection
- **Qualifiers:** drivers=wetland_drainage,_habitat_degradation,_horticultural_collection,_climate_change
- **Evidence:** observational
- **Source:** conservation literature
- **Confidence:** high

## Linked corpus documents

- `sundew_nutrient_capture.md` — Drosera sundews
- `venus_flytrap_action_potential.md` — Dionaea snap traps
- `nepenthes_digestion.md` — Nepenthes pitchers
- `carnivorous_byblis_drosophyllum_genlisea.md` — other carnivorous plants
- `11_plant_adaptations/` — carnivory adaptations
