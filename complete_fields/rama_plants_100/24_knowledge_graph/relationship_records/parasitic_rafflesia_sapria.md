---
title: "Relationship Records — Parasitic Plants: Rafflesia and Sapria"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_rafflesia_sapria.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_rafflesia_sapria
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Parasitic Plants: Rafflesia and Sapria

This cluster records the relationships of **Rafflesia** (*Rafflesia* spp., family Rafflesiaceae) and **Sapria** (*Sapria* spp., Rafflesiaceae) — holoparasitic plants famous for producing the world's largest individual flowers (up to ~1 meter across and ~10 kg). They are endophytic parasites that live entirely inside their host vines (family Vitaceae), with only flowers emerging above ground. They are among the most extreme plant parasites — no leaves, no roots, no chlorophyll, no photosynthesis.

## Taxonomic placement

### R-raff-01
- **Subject:** taxon:Rafflesia
- **Relationship:** BELONGS_TO
- **Object:** taxon:Rafflesiaceae
- **Qualifiers:** rank=genus; note=~20-30_species_estimates_vary; holoparasites; Southeast_Asian_tropics
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Rafflesiaceae taxonomy
- **Confidence:** high

### R-raff-02
- **Subject:** taxon:Sapria
- **Relationship:** BELONGS_TO
- **Object:** taxon:Rafflesiaceae
- **Qualifiers:** rank=genus; note=~2-3_species; holoparasites; Southeast_Asia
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Rafflesiaceae taxonomy
- **Confidence:** high

### R-raff-03
- **Subject:** taxon:Rafflesiaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Malpighiales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Extreme parasitism

### R-raff-04
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:endophytic_holoparasitism_inside_host_vines
- **Qualifiers:** mechanism=seedlings_penetrate_host_vine_(Vitaceae); parasite_develops_as_thread-like_filaments_inside_host_tissue; haustoria_connect_to_host_vascular_tissue; only_flower_emerges_above_ground
- **Evidence:** direct-experimental (anatomical_studies)
- **Source:** Rafflesia biology literature
- **Confidence:** high

### R-raff-05
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** HAS_TRAIT
- **Object:** trait:no_leaves_roots_chlorophyll_or_photosynthesis
- **Qualifiers:** note=entire_plant_body_is_endophytic_filaments_inside_host; only_reproductive_structures_(flowers_and_fruits)_are_visible; completely_dependent_on_host_for_all_resources
- **Evidence:** observational
- **Source:** Rafflesia morphology literature
- **Confidence:** high

### R-raff-06
- **Subject:** taxon:Rafflesia arnoldii
- **Relationship:** HAS_TRAIT
- **Object:** trait:world's_largest_individual_flowers
- **Qualifiers:** size=flowers_up_to_~1m_diameter_and_~10kg_weight; note=produce_massive_odorous_flowers_that_attract_carrion_flies
- **Evidence:** observational
- **Source:** Rafflesia biology literature
- **Confidence:** high

### R-raff-07
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** HAS_TRAIT
- **Object:** trait:odor_attracting_carrion_flies
- **Qualifiers:** mechanism=flowers_emit_fetid_odor_of_decaying_meat; attract_blowflies_and_other_carrion_insects; deception_for_pollination
- **Evidence:** direct-experimental
- **Source:** Rafflesia pollination literature
- **Confidence:** high

## Pollination and reproduction

### R-raff-08
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** POLLINATED_BY
- **Object:** fauna:carrion_flies_(blowflies)
- **Qualifiers:** mechanism=fetid_odor_attracts_flies; flies_transfer_pollen_between_male_and_female_flowers; pollination_is_unusual_and_inefficient
- **Evidence:** observational
- **Source:** Rafflesia pollination literature
- **Confidence:** high

### R-raff-09
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** HAS_TRAIT
- **Object:** trait:separate_male_and_female_plants_(dioecious)
- **Qualifiers:** note=individual_plants_are_either_male_or_female; male_and_female_flowers_on_different_individuals; requires_cross-pollination_between_plants
- **Evidence:** observational
- **Source:** Rafflesia reproductive biology literature
- **Confidence:** high

### R-raff-10
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** PRODUCES
- **Object:** product:berry_with_tiny_seeds
- **Qualifiers:** mechanism=after_pollination,_ovary_develops_into_berry_with_tiny_seeds; seeds_dispersed_by_squirrels_and_other_mammals_that_eat_berries
- **Evidence:** observational
- **Source:** Rafflesia dispersal literature
- **Confidence:** high

## Host specificity

### R-raff-11
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** PARASITIZES
- **Object:** taxon:Vitaceae_vines_(Tetrastigma, Cissus, Vitis relatives)
- **Qualifiers:** host_range=varies_by_species_but_largely_Vitaceae; Rafflesia_often_specific_to_Tetrastigma_species; Sapria_parasitizes_Cissus_and_Vitis
- **Evidence:** observational
- **Source:** Rafflesia host literature
- **Confidence:** high

### R-raff-12
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:mycorrhizal_and_other_fungi
- **Qualifiers:** note=some_evidence_suggests_rafflesia_may_have_fungal_associations_but_primary_nutrition_is_from_host_vine; mycorrhizal_status_debated
- **Evidence:** observational
- **Source:** Rafflesia physiology literature
- **Confidence:** low
- **Notes:** Whether Rafflesia has mycorrhizal associations is debated — most evidence suggests complete dependence on host vine.

## Distribution and ecology

### R-raff-13
- **Subject:** taxon:Rafflesia
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Southeast_Asian_tropics_(Malaysia,_Indonesia,_Philippines,_Thailand)
- **Qualifiers:** range=Southeast_Asia_rainforests; note=R._arnoldii_is_Sumatra_endemic; many_species_have_tiny_ranges
- **Evidence:** observational
- **Source:** Rafflesia distribution literature
- **Confidence:** high

### R-raff-14
- **Subject:** taxon:Sapria
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Southeast_Asia_and_southern_China
- **Qualifiers:** range=Southeast_Asia_and_adjacent_regions; note=S._himalaica_extends_into_Himalayas_and_southern_China
- **Evidence:** observational
- **Source:** Sapria distribution literature
- **Confidence:** high

### R-raff-15
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_and_subtropical_rainforests
- **Qualifiers:** note=found_in_primary_and_secondary_forests; depend_on_host_vine_presence; often_in_inaccessible_locations_making_study_difficult
- **Evidence:** observational
- **Source:** Rafflesia ecology literature
- **Confidence:** high

## Conservation

### R-raff-16
- **Subject:** taxon:Rafflesia arnoldii
- **Relationship:** CONSERVATION_STATUS
- **Object:** category:Vulnerable_or_Endangered_(IUCN)
- **Qualifiers:** note=listed_in_CITES_Appendix_I; threatened_by_deforestation_and_overcollection; many_other_Rafflesia_species_also_threatened
- **Evidence:** observational
- **Source:** IUCN Red List; CITES listings
- **Confidence:** high

### R-raff-17
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** THREATENED_BY
- **Object:** process:deforestation_and_overcollection
- **Qualifiers:** drivers=tropical_deforestation,_habitat_loss,_collection_for_ornamental_or_medicinal_use,_tourism_disturbance
- **Evidence:** observational
- **Source:** conservation literature
- **Confidence:** high

## Cultural and economic significance

### R-raff-18
- **Subject:** taxon:Rafflesia arnoldii
- **Relationship:** USED_FOR
- **Object:** use:ornamental_and_cultural_icon
- **Qualifiers:** note=world's_largest_flower_makes_it_a_tourist_attraction; protected_in_national_parks; cultural_significance_in_Malaysia_and_Indonesia
- **Evidence:** observational
- **Source:** ecotourism literature
- **Confidence:** high

### R-raff-19
- **Subject:** taxon:Rafflesia and Sapria
- **Relationship:** USED_FOR
- **Object:** use:traditional_medicine
- **Qualifiers:** evidence_level=traditional_use; note=traditional_medicinal_uses_in_Southeast_Asia; clinical_evidence_limited; do_not_conflate_evidence_levels
- **Evidence:** ethnobotanical
- **Source:** `16_ethnobotany/` medicinal plants
- **Confidence:** medium
- **Notes:** Traditional use documented; clinical efficacy not established.

## Linked corpus documents

- `parasitic_dodder.md` — Cuscuta
- `parasitic_orebanche_striga.md` — root parasites
- `mistletoe_parasitism.md` — stem parasites
- `17_conservation/` — endangered species
- `18_plant_geography/` — Southeast Asian distribution
