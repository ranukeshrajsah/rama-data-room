---
title: Relationship Records — Senita Cactus–Yucca Moth Pollination
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: senita_cactus_moth
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/senita_cactus_moth.md
---

# Senita Cactus–Yucca Moth Obligate Pollination

This cluster records the relationships of the senita cactus (*Lophocereus schottii*, family Cactaceae) and its obligate pollinator, the senita moth (*Tegeticula schotti*, family Prodoxidae). This is a second yucca-moth-type mutualism — a remarkable case of convergent evolution of a similar pollination system in the Sonoran Desert, distinct from the classic *Yucca–Tegeticula* mutualism but using the same moth genus.

## Taxonomic placement

### R-senita-01
- **Subject:** taxon:Lophocereus_schottii (senita cactus)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Cactaceae
- **Qualifiers:** rank=species; note=endemic_to_Sonoran_Desert; columnar_cactus
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Cactaceae in Caryophyllales)
- **Confidence:** high

### R-senita-02
- **Subject:** taxon:Cactaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Caryophyllales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-senita-03
- **Subject:** fauna:Tegeticula_schotti (senita yucca moth)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Prodoxidae (yucca moth family)
- **Qualifiers:** note=member_of_Tegeticula_genus_also_used_by_Yucca; obligate_poller
- **Evidence:** taxonomic-interpretation
- **Source:** yucca moth literature (Pellmyr et al.)
- **Confidence:** high

## Pollination mutualism mechanics

### R-senita-04
- **Subject:** taxon:Lophocereus_schottii
- **Relationship:** POLLINATED_BY
- **Object:** fauna:Tegeticula_schotti (and possibly other Tegeticula species)
- **Qualifiers:** mechanism=active_pollination_by_female_moth; specificity=highly_specialized; note=flower_opens_at_night,_moth_collects_pollen_and_deposits_on_stigma
- **Evidence:** direct-experimental (field observations)
- **Source:** senita cactus pollination literature (Nielsen & Wilson; Holland & Fleming)
- **Confidence:** high

### R-senita-05
- **Subject:** fauna:Tegeticula_schotti
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:active_pollination (collects and deposits pollen)
- **Qualifiers:** mechanism=female_moth_collects_pollen_in_specialized_organs,_deposits_on_stigma_before_ovipositing; analogous_to_yucca_moth_system
- **Evidence:** direct-experimental
- **Source:** senita moth biology literature
- **Confidence:** high

### R-senita-06
- **Subject:** fauna:Tegeticula_schotti
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:oviposition_in_developing_fruit
- **Qualifiers:** mechanism=female_lays_eggs_in_flower_or_early_fruit; larvae_develop_inside_fruit_feeding_on_seeds_and_pulp; partial_seed_predation
- **Evidence:** direct-experimental
- **Source:** senita moth biology literature
- **Confidence:** high
- **Notes:** Unlike yucca moths that use Yucca flowers, senita moths use cactus flowers — convergent mutualism.

### R-senita-07
- **Subject:** taxon:Lophocereus_schottii
- **Relationship:** HAS_TRAIT
- **Object:** trait:night-blooming_large_white_flowers
- **Qualifiers:** structure=large_white_creamy_flowers_opening_at_night; scent=strong_fragrant_at_night; adaptation_for_moth_pollination
- **Evidence:** observational
- **Source:** senita cactus morphology literature
- **Confidence:** high

### R-senita-08
- **Subject:** taxon:Lophocereus_schottii
- **Relationship:** HAS_TRAIT
- **Object:** trait:columnar_growth_form_and_spines
- **Qualifiers:** note=columnar_cactus_up_to_~5-10m_tall; spines_are_modified_leaves; water_storage_in_stem
- **Evidence:** observational
- **Source:** cactus morphology literature
- **Confidence:** high

## Mutualism ecology and evolution

### R-senita-09
- **Subject:** taxon:Lophocereus_schottii
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:Tegeticula_schotti
- **Qualifiers:** network_structure=highly_specialized_one_to_one_or_few_to_few; exceptions=occasional_pollination_by_other_insects
- **Evidence:** observational (field studies)
- **Source:** senita mutualism literature
- **Confidence:** high
- **Notes:** The senita system is a remarkable case of convergent evolution — a yucca-moth-type mutualism in a cactus rather than an agave/yucca.

### R-senita-10
- **Subject:** taxon:Lophocereus_schottii
- **Relationship:** GROWS_IN
- **Object:** habitat:Sonoran_Desert
- **Qualifiers:** range=southern_Arizona_and_northern_Mexico; association=often_with_creosote_bush_and_palo_verde
- **Evidence:** observational
- **Source:** Sonoran Desert flora literature
- **Confidence:** high

### R-senita-11
- **Subject:** taxon:Lophocereus_schottii
- **Relationship:** HAS_TRAIT
- **Object:** trait:drought_tolerance_and_CAM_photosynthesis
- **Qualifiers:** note=stem_acts_as_water_storage; CAM_reduces_water_loss; adaptation_to_desert
- **Evidence:** direct-experimental
- **Source:** cactus physiology literature; `11_plant_adaptations`
- **Confidence:** high

### R-senita-12
- **Subject:** taxon:Lophocereus_schottii
- **Relationship:** USED_FOR
- **Object:** use:ornamental_and_eco_tourism
- **Qualifiers:** evidence_level=traditional_use; note=living_fence,_ornamental,_ecotourism_at_Saguaro_National_Park
- **Evidence:** observational
- **Source:** Sonoran Desert literature
- **Confidence:** medium

## Threats and conservation

### R-senita-13
- **Subject:** taxon:Lophocereus_schottii
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_climate_change
- **Qualifiers:** drivers=urban_development,_agriculture,_climate_warming; note=range_limited_to_Sonoran_Desert
- **Evidence:** observational
- **Source:** conservation literature
- **Confidence:** medium

### R-senita-14
- **Subject:** fauna:Tegeticula_schotti
- **Relationship:** INTERACTS_WITH
- **Object:** taxon:Lophocereus_schottii
- **Qualifiers:** dependency=obligate; consequence=if_cactus_declines_moth_declines_too
- **Evidence:** observational
- **Source:** senita mutualism literature
- **Confidence:** high

## Comparison with yucca mutualism

### R-senita-15
- **Subject:** taxon:Lophocereus_schottii
- **Relationship:** SISTER_TO
- **Object:** taxon:Yucca (classic yucca moth mutualism)
- **Qualifiers:** note=NOT_phylogenetically_related; convergent_mutualism; both_use_Tegeticula_moths_but_different_species
- **Evidence:** comparative
- **Source:** senita vs yucca literature
- **Confidence:** high
- **Notes:** Senita cactus and yucca are unrelated plants that evolved similar moth-pollination mutualisms — classic convergent evolution.

## Linked corpus documents

- `yucca_moth_pollination.md` — classic yucca-moth mutualism
- `coevolution_pollinator_syndrome.md` — coevolution patterns
- `11_plant_adaptations/` — desert adaptations
- `18_plant_geography/` — Sonoran Desert distribution
