---
title: Relationship Records — Buzz Pollination
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: buzz_pollination
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/buzz_pollination.md
---

# Buzz Pollination (Sonication)

This cluster records the relationships of **buzz pollination** — also called **sonication** — a specialized pollination mechanism in which bees (especially bumblebees, *Bombus*) grasp a flower and vibrate their flight muscles to release pollen from poricidal (pore-bearing) anthers. It is the primary pollination mode for Solanaceae (tomatoes, eggplants, peppers, potatoes) and many other plants.

## The mechanism

### R-buzz-01
- **Subject:** process:buzz_pollination (sonication)
- **Relationship:** PART_OF_PROCESS
- **Object:** process:pollination
- **Qualifiers:** mechanism=bee_grasps_flower_and_vibrates_flight_muscles_to_release_pollen_from_poricidal_anthers; pollinators=Bombus_and_other_bees
- **Evidence:** direct-experimental
- **Source:** buzz pollination literature (De Luca & Vallejo-Marín)
- **Confidence:** high

### R-buzz-02
- **Subject:** trait:buzz_pollinated_flowers
- **Relationship:** HAS_TRAIT
- **Object:** trait:poricidal_anthers
- **Qualifiers:** note=anthers_have_small_pores_or_slits_that_release_pollen_only_when_vibrated; pollen_not_available_to_non-buzzing_visitors
- **Evidence:** comparative
- **Source:** floral morphology literature
- **Confidence:** high

### R-buzz-03
- **Subject:** fauna:Bombus (bumblebees)
- **Relationship:** HAS_TRAIT
- **Object:** trait:sonication_ability
- **Qualifiers:** note=buzz_pollination_is_mainly_a_bumblebee_(Bombus)_trait; other_bees_less_effective; note=sonication_requires_strong_flight_muscles
- **Evidence:** comparative
- **Source:** bee pollination literature
- **Confidence:** high

## Key plant groups

### R-buzz-04
- **Subject:** taxon:Solanum (tomato, eggplant, potato, peppers)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:Bombus and other bees
- **Qualifiers:** note=major_crop_genus_requiring_buzz_pollination_for_fruit_set; tomatoes_and_eggplants_depend_on_bees_for_good_yield
- **Evidence:** observational + agricultural
- **Source:** Solanaceae pollination literature; crop literature
- **Confidence:** high

### R-buzz-05
- **Subject:** taxon:Actinidia (kiwifruit)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bees (including non-buzzing bees)
- **Qualifiers:** note=kiwifruit_flowers_do_not_require_buzzing_but_benefit_from_bee_visits; dioecious_species_need_cross-pollination
- **Evidence:** observational
- **Source:** kiwifruit pollination literature
- **Confidence:** medium
- **Notes:** Kiwifruit is often cited with buzz-pollinated crops but its flowers are not strictly poricidal; bee visitation improves fruit set.

### R-buzz-06
- **Subject:** taxon:many_other_plant_families
- **Relationship:** HAS_TRAIT
- **Object:** trait:buzz_pollination_syndrome
- **Qualifiers:** families=Solanaceae,_Melastomataceae,_Ericaceae_(some),_Lycopodiaceae?; note=buzz_pollination_evolved_independently_in_multiple_lineages
- **Evidence:** comparative
- **Source:** buzz pollination literature
- **Confidence:** high

## Ecological and agricultural significance

### R-buzz-07
- **Subject:** process:buzz_pollination
- **Relationship:** HAS_TRAIT
- **Object:** trait:agricultural_importance
- **Qualifiers:** note=tomatoes_and_eggplants_are_major_crops_dependent_on_bumblebee_pollination; managed_bumblebee_hives_used_in_greenhouses
- **Evidence:** observational
- **Source:** agricultural pollination literature
- **Confidence:** high

### R-buzz-08
- **Subject:** process:buzz_pollination
- **Relationship:** THREATENED_BY
- **Object:** process:bombus_decline
- **Qualifiers:** threats=pesticides,_pathogens_(e.g._Nosema),_habitat_loss; note=declines_in_Bombus_populations_threaten_crops_and_wild_plants
- **Evidence:** observational
- **Source:** pollinator decline literature
- **Confidence:** high

## Linked corpus documents

- `coevolution_pollinator_syndrome.md` — pollination syndromes
- `hawkmoth_pollination.md` — another specialized syndrome
- `14_agricultural_botany/` — crop pollination
- `10_plant_ecology/` — pollination ecology
