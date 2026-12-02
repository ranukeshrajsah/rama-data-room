---
title: Relationship Records — Plant–Herbivore Coevolution
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: plant_herbivore_coevolution
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/plant_herbivore_coevolution.md
---

# Plant–Herbivore Coevolution — Arms Races and Defenses

This cluster records the relationships of **plant–herbivore coevolution** — the reciprocal evolutionary responses between plants and their herbivores — including chemical defenses (toxins, deterrents), physical defenses (thorns, trichomes), induced defenses, and specialist–generalist interactions. Complements `forest_defense_secondary_metabolites.md` (forest chemical ecology) and `17_plant_defense/`.

## The coevolutionary framework

### R-herb-01
- **Subject:** process:plant_herbivore_coevolution
- **Relationship:** PART_OF_PROCESS
- **Object:** process:coevolution
- **Qualifiers:** mechanism=plants_evolve_defenses,_herbivores_evolve_counter-defenses; reciprocal_selection_drives_diversification; see `coevolution_pollinator_syndrome.md` for_mutualistic_parallel
- **Evidence:** comparative
- **Source:** coevolution literature (Ehrlich & Raven 1964; Thompson)
- **Confidence:** high

### R-herb-02
- **Subject:** trait:plant_defenses
- **Relationship:** HAS_TRAIT
- **Object:** trait:chemical_defenses
- **Qualifiers:** compounds=alkaloids,_cyanogenic_glucosides,_terpenoids,_phenolics,_tannins; see `forest_defense_secondary_metabolites.md`; examples=cassava_cyanide,_milkweed_cardenolides
- **Evidence:** comparative
- **Source:** plant defense literature
- **Confidence:** high

### R-herb-03
- **Subject:** trait:plant_defenses
- **Relationship:** HAS_TRAIT
- **Object:** trait:physical_defenses
- **Qualifiers:** structures=thorns,_spines,_trichomes,_silica_bodies,_latex; see `carnivorous_plants_overview.md` for_trap-related_structures
- **Evidence:** comparative
- **Source:** plant defense literature
- **Confidence:** high

## Specialist–generalist dynamics

### R-herb-04
- **Subject:** trait:plant_defenses
- **Relationship:** HAS_TRAIT
- **Object:** trait:specialist_herbivore_adaptation
- **Qualifiers:** note=specialist_herbivores_evolve_toxins_sequestration_and_detoxification_to_feed_on_defended_plants; milkweed-cardinal_butterfly_is_classic_example
- **Evidence:** comparative
- **Source:** herbivore adaptation literature
- **Confidence:** high

### R-herb-05
- **Subject:** taxon:Asclepias (milkweeds)
- **Relationship:** HAS_TRAIT
- **Object:** trait:cardenolide_defense
- **Qualifiers:** note=milkweeds_produce_cardenolides_(cardiac_glycosides); monarch_butterflies_sequester_them_for_own_defense; classic_arms_race_example
- **Evidence:** comparative
- **Source:** milkweed-monarch literature
- **Confidence:** high

### R-herb-06
- **Subject:** taxon:Manihot_esculenta (cassava)
- **Relationship:** HAS_TRAIT
- **Object:** trait:cyanogenic_glucoside_defense
- **Qualifiers:** note=cassava_produces_cyanogenic_glucosides; see `domestication_cassava.md`,_`17_plant_defense/`
- **Evidence:** comparative
- **Source:** cassava chemistry literature
- **Confidence:** high

## Induced defenses

### R-herb-07
- **Subject:** trait:plant_defenses
- **Relationship:** HAS_TRAIT
- **Object:** trait:induced_defense_response
- **Qualifiers:** note=herbivory_can_induce_production_of_defensive_compounds_and_structures; jasmonate_signaling_mediates_many_induced_defenses
- **Evidence:** direct-experimental
- **Source:** induced defense literature
- **Confidence:** high

### R-herb-08
- **Subject:** trait:plant_defenses
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:predatory_and_parasitic_insects
- **Qualifiers:** note=plants_emit_volatile_compounds_that_attract_predators_of_herbivores_("bodyguards"); indirect_defense
- **Evidence:** direct-experimental
- **Source:** plant-insect interaction literature
- **Confidence:** high

## Community-level effects

### R-herb-09
- **Subject:** trait:plant_defenses
- **Relationship:** HAS_TRAIT
- **Object:** trait:herbivore_pressure_shapes_plant_communities
- **Qualifiers:** note=herbivory_can_drive_plant_species_composition_and_diversity; see `10_plant_ecology/`
- **Evidence:** comparative
- **Source:** plant-herbivore community ecology literature
- **Confidence:** high

## Linked corpus documents

- `forest_defense_secondary_metabolites.md` — secondary metabolites
- `domestication_cassava.md` — cyanogenic defense
- `coevolution_pollinator_syndrome.md` — coevolution
- `carnivorous_plants_overview.md` — carnivory as extreme defense
- `17_plant_defense/` — plant defense mechanisms
