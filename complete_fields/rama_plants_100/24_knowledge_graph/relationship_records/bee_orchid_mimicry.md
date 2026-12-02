---
title: Relationship Records — Bee Orchid (Ophrys) Sexual Deception
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: bee_orchid_mimicry
document_type: dataset
evidence_type: observational
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/bee_orchid_mimicry.md
---

# Bee Orchid (Ophrys) Sexual Deception Pollination

This cluster records the relationships of **bee orchids** (*Ophrys* spp., Orchidaceae) — a genus of Mediterranean orchids that use **sexual deception** to attract male bees. The flowers mimic female bee pheromones, shape, and sometimes tactile cues, inducing pseudocopulation in which the male bee attempts to mate with the flower and transfers pollen in the process.

## The deception mechanism

### R-ophrys-01
- **Subject:** taxon:Ophrys (bee orchids)
- **Relationship:** HAS_TRAIT
- **Object:** trait:sexual_deception_pollination
- **Qualifiers:** mechanism=flowers_mimic_female_bee_in_shape,_color,_and_pheromone; males_attempt_mating→pseudocopulation→pollen_transfer
- **Evidence:** observational + experimental
- **Source:** sexual deception literature (Schiestl; Ayasse et al.)
- **Confidence:** high

### R-ophrys-02
- **Subject:** taxon:Ophrys_speculum (mirror orchid)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:Eucera_longicornis (long-horned bee) and related species
- **Qualifiers:** note=highly_species-specific; each_Ophrys_species_often_matches_a_single_bee_species; see `euglossine_bee_orchid_pollination.md` for different_orchid_bee_mutualism
- **Evidence:** observational
- **Source:** Ophrys pollination studies
- **Confidence:** high

### R-ophrys-03
- **Subject:** taxon:Ophrys
- **Relationship:** HAS_TRAIT
- **Object:** trait:floral_pheromone_mimicry
- **Qualifiers:** compounds=alkyl_hydrocarbons_and_other_compounds_mimicking_female_bee_sex_pheromones; note=chemical_mimicry_as_important_as_visual_mimicry
- **Evidence:** direct-experimental
- **Source:** Schiestl et al. pheromone studies
- **Confidence:** high

## Evolutionary significance

### R-ophrys-04
- **Subject:** taxon:Ophrys
- **Relationship:** HAS_TRAIT
- **Object:** trait:species-specific_pollinator_attraction
- **Qualifiers:** note=one_to_one_or_few_to_one_matching_between_orchid_species_and_bee_species; drives_speciation_and_reproductive_isolation
- **Evidence:** comparative
- **Source:** Ophrys evolutionary literature
- **Confidence:** high

### R-ophrys-05
- **Subject:** process:sexual_deception_pollination
- **Relationship:** HAS_TRAIT
- **Object:** trait:evolutionary_innovation
- **Qualifiers:** note=sexual_deception_evolved_multiple_times_in_orchids; Ophrys_is_most_studied_example; see `euglossine_bee_orchid_pollination.md` for_other_deceptive_orchid_pollen_vectors
- **Evidence:** comparative
- **Source:** deceptive pollination literature
- **Confidence:** high

## Distribution and ecology

### R-ophrys-06
- **Subject:** taxon:Ophrys
- **Relationship:** GROWS_IN
- **Object:** habitat:Mediterranean_dry_grasslands_and_open_woodlands
- **Qualifiers:** note=calcareous_soils_common; meadows,_garrigue,_open_forest_edges; approx_30-40_species (estimates vary)
- **Evidence:** observational
- **Source:** Ophrys ecology literature
- **Confidence:** high

### R-ophrys-07
- **Subject:** taxon:Ophrys
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_land_use_change
- **Qualifiers:** threats=habitat_fragmentation,_intensive_agriculture,_abandonment_of_traditional_pastoralism; note=dependent_on_pollinator_bee_populations
- **Evidence:** observational
- **Source:** orchid conservation literature
- **Confidence:** high

### R-ophrys-08
- **Subject:** taxon:Ophrys
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:orchid_mycorrhizal fungi
- **Qualifiers:** note=all_orchids_depend_on_mycorrhizal_fungi_for_germination_and_early_growth; see `orchid_mycorrhiza.md`
- **Evidence:** observational
- **Source:** orchid biology literature
- **Confidence:** high

## Linked corpus documents

- `euglossine_bee_orchid_pollination.md` — euglossine bee orchid pollination
- `coevolution_pollinator_syndrome.md` — pollination syndromes
- `orchid_mycorrhiza.md` — orchid–fungal symbiosis
- `17_plant_defense/` — secondary metabolites
