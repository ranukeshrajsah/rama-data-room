---
title: Relationship Records — Ant–Plant Mutualisms Beyond Acacia
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: ant_plant_mutualisms_other_genera
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/ant_plant_mutualisms_other_genera.md
---

# Ant–Plant Mutualisms Beyond Acacia

This cluster records ant–plant mutualisms in genera other than the classic *Vachellia/Acacia* system documented in `acacia_ant_mutualism.md`. It covers **myrmecophytes** (ant-plants) with domatia (specialized ant-housing structures), extrafloral nectaries, and food bodies across multiple families — *Cecropia*, *Macaranga*, *Cordia*, *Leonardoxa*, *Triplaris*, *Myrmecodia*, *Hydnophytum*, *Dischidia*, *Piper* (some species), *Markea*, and others.

## Domatia-bearing ant-plants

### R-antplant-01
- **Subject:** taxon:Cecropia ( Cecropia spp., Urticaceae)
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:Azteca ants
- **Qualifiers:** mechanism=ants_occupy_hollow_stems_(domatia); plants_provide_nutrition_via_glycogen-rich_Beltian_bodies_and_mucoid_materials; ants_defend_plant_against_herbivores
- **Evidence:** direct-experimental
- **Source:** Cecropia-Azteca literature (Koptur; Davidson)
- **Confidence:** high

### R-antplant-02
- **Subject:** taxon:Cecropia
- **Relationship:** HAS_TRAIT
- **Object:** trait:domatia (ant-housing structures)
- **Qualifiers:** structure=hollow_stem_internodes; note=young_plants_have_open_entrances_that_ant_colonies_colonize; obligate_association_in_many_species
- **Evidence:** observational
- **Source:** myrmecophyte literature
- **Confidence:** high

### R-antplant-03
- **Subject:** taxon:Macaranga ( Macaranga spp., Euphorbiaceae)
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:Crematogaster ants
- **Qualifiers:** mechanism=ants_occupy_hollow_stems_and_protect_from_herbivores; plants_provide_food_bodies_and_nectaries
- **Evidence:** direct-experimental
- **Source:** Macaranga-Crematogaster literature (Fiala; Itioka)
- **Confidence:** high

### R-antplant-04
- **Subject:** taxon:Leonardoxa africana ( Fabaceae)
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:Crematogaster ants
- **Qualifiers:** mechanism=ants_occupy_swollen_thorn_domatia; mutualism_in_African_savanna; similar_to_acacia_system
- **Evidence:** direct-experimental
- **Source:** Leonardoxa literature (Heil et al.)
- **Confidence:** high

### R-antplant-05
- **Subject:** taxon:Triplaris (Triplaris spp., Polygonaceae)
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:Allomerus ants
- **Qualifiers:** mechanism=ants_occupy_domatia_in_stems; defense_against_herbivores; Amazonian_myrmecophyte
- **Evidence:** direct-experimental
- **Source:** Triplaris literature (de Merona)
- **Confidence:** medium

### R-antplant-06
- **Subject:** taxon:Hydnophytum and Myrmecodia (Rubiaceae, epiphytic ant-plants)
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:Iridomyrmex and other ants
- **Qualifiers:** mechanism=ants_live_in_swollen_tuberous_domatia_on_plant_roots; plants_are_epiphytic_or_lithophytic; ants_defend_and_provide_nutrients
- **Evidence:** direct-experimental
- **Source:** ant-plant literature (Huxley; Hölldobler & Wilson)
- **Confidence:** high

### R-antplant-07
- **Subject:** taxon:Dischidia (Asclepiadaceae/Apocynaceae)
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:ants (various)
- **Qualifiers:** mechanism=some_species_have_domed_or_pouched_leaves_that_ants_colonize; ant-plants_in_southeast_Asia
- **Evidence:** observational
- **Source:** ant-plant literature
- **Confidence:** medium

## Extrafloral nectary mutualisms

### R-antplant-08
- **Subject:** taxon:many_plant_species (Passifloraceae, Fabaceae, etc.)
- **Relationship:** HAS_TRAIT
- **Object:** trait:extrafloral_nectaries (EFNs)
- **Qualifiers:** mechanism=nectar_glands_on_leaves_or_stems_attract_ants; ants_defend_against_herbivores_in_exchange_for_nectar; widespread_convergent_trait
- **Evidence:** direct-experimental + observational
- **Source:** EFN literature (Heil; Koptur)
- **Confidence:** high

### R-antplant-09
- **Subject:** taxon:Passiflora (passionflowers)
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:ants
- **Qualifiers:** mechanism=extrafloral_nectaries_attract_ants_that_defend_against_herbivorous_larvae; complex_defense_mutualism
- **Evidence:** direct-experimental
- **Source:** Passiflora ant mutualism literature
- **Confidence:** high

### R-antplant-10
- **Subject:** taxon:Inga (Fabaceae, neotropical trees)
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:ants
- **Qualifiers:** mechanism=extrafloral_nectaries_and_Beltian_bodies_attract_ants; ants_defend_trees_from_herbivores; common_in_Amazonian_forests
- **Evidence:** direct-experimental
- **Source:** Inga literature (Koptur)
- **Confidence:** high

## Food body and domatia economics

### R-antplant-11
- **Subject:** taxon:ant-plants (Cecropia, Acacia, Leonardoxa, etc.)
- **Relationship:** PRODUCES
- **Object:** product:food_bodies (Beltian bodies, Müllerian bodies, food bodies)
- **Qualifiers:** chemistry=protein- and lipid-rich_structures; provide_nutrition_to_ant_colonies; cost_to_plant_is_relatively_low
- **Evidence:** direct-experimental (chemical analysis)
- **Source:** myrmecophyte nutrition literature
- **Confidence:** high

### R-antplant-12
- **Subject:** fauna:plant-ants (Azteca, Crematogaster, etc.)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:active_defense_of_host_plant
- **Qualifiers:** mechanism=ants_attack_or_remove_herbivores_and_competing_vines; some_species_prune_competing_vegetation_around_host
- **Evidence:** direct-experimental
- **Source:** ant-plant defense literature
- **Confidence:** high

### R-antplant-13
- **Subject:** taxon:ant-plants (general)
- **Relationship:** HAS_TRAIT
- **Object:** trait:domatia_or_nectar_reward_specializations
- **Qualifiers:** note=domatia=swollen_thorns,_hollow_stems,_pouched_leaves; rewards=extrafloral_nectar,_food_bodies; multiple_convergent_evolutionary_origins
- **Evidence:** comparative
- **Source:** myrmecophyte evolution literature
- **Confidence:** high

## Obligate vs facultative associations

### R-antplant-14
- **Subject:** taxon:Cecropia and some Macaranga
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:specific_ant_species
- **Qualifiers:** specificity=often_obligate_one-to-one_or_few_to_few; consequence=ant_colony_lifespan_tied_to_plant; plant_reproduction_dependent_on_ant_protection
- **Evidence:** direct-experimental
- **Source:** obligate mutualism literature
- **Confidence:** high

### R-antplant-15
- **Subject:** taxon:many_extrafloral_nectar_plant_species
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:generalist_ant_communities
- **Qualifiers:** note=EFN_mutualisms_are_more_facultative_and_generalist_than_domatia-mutualisms; ants_visit_multiple_plant_species
- **Evidence:** observational (network analyses)
- **Source:** EFN mutualism literature
- **Confidence:** high

## Distribution and ecology

### R-antplant-16
- **Subject:** taxon:myrmecophytes (domatia-bearing plants)
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:tropical_and_subtropical_forests_globally
- **Qualifiers:** hotspots=Neotropics,_southeast_Asia,_Africa; note=most_diverse_in_tropical_lowland_forests
- **Evidence:** observational
- **Source:** myrmecophyte biogeography literature
- **Confidence:** high

### R-antplant-17
- **Subject:** taxon:ant-plants
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_forest_understory_and_canopy_gaps
- **Qualifiers:** note=pioneer_species_common; fast_growth_and_ant_protection_advantageous_in_disturbed_habitats
- **Evidence:** observational
- **Source:** tropical forest ecology literature
- **Confidence:** high

## Evolutionary convergence

### R-antplant-18
- **Subject:** trait:domatia_and_ant_mutualism
- **Relationship:** DESCENDED_FROM
- **Object:** multiple independent origins across angiosperms
- **Qualifiers:** note=domatia_evolved_independently_in_Fabaceae,_Rubiaceae,_Euphorbiaceae,_Urticaceae,_Polygonaceae,_Apocynaceae; classic_convergent_evolution
- **Evidence:** comparative phylogenetic
- **Source:** ant-plant evolution literature (Chomicki et al.)
- **Confidence:** high
- **Notes:** Ant-plant mutualisms are among the most striking examples of convergent evolution in plants.

## Linked corpus documents

- `acacia_ant_mutualism.md` — classic acacia-ant system
- `coevolution_pollinator_syndrome.md` — mutualism evolution
- `10_plant_ecology/` — tropical forest ecology
- `17_plant_defense/` — indirect defense via ants
- `11_plant_adaptations/` — domatia as adaptation
