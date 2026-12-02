---
title: Relationship Records — Pineapple Domestication in South America
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_pineapple
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_pineapple.md
---

# Pineapple Domestication in South America

This cluster records the relationships of pineapple (*Ananas comosus* (L.) Merr., Bromeliaceae) — a parthenocarpic bromeliad domesticated in South America and spread worldwide by Indigenous peoples and European explorers — its vegetative propagation, its unique CAM photosynthesis, the enzyme bromelain, and its status as a major tropical fruit crop.

## Taxonomic placement and unique biology

### R-pineapple-01
- **Subject:** taxon:Ananas_comosus
- **Relationship:** BELONGS_TO
- **Object:** taxon:Bromeliaceae
- **Qualifiers:** rank=species; note=only_cultivated_bromeliad_for_fruit; CAM_photosynthesis
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Bromeliaceae in Poales)
- **Confidence:** high

### R-pineapple-02
- **Subject:** taxon:Bromeliaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Poales
- **Qualifiers:** note=grasses_and_relatives; includes_pineapple,_tank_bromeliads,_sugarcane
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-pineapple-03
- **Subject:** taxon:Ananas_comosus
- **Relationship:** HAS_TRAIT
- **Object:** trait:CAM_photosynthesis
- **Qualifiers:** note=Crassulacean_Acid_Metabolism; see `cam_photosynthesis_succulents.md`; water-saving_adaptation
- **Evidence:** comparative
- **Source:** CAM photosynthesis literature
- **Confidence:** high

### R-pineapple-04
- **Subject:** taxon:Ananas_comosus
- **Relationship:** HAS_TRAIT
- **Object:** trait:parthenocarpy_and_vegetative_propagation
- **Qualifiers:** note=parthenocarpic_fruit_(no_seed_set_without_pollination); propagation=suckers,_crowns,_slips; consequence=clonal_landraces
- **Evidence:** observational
- **Source:** pineapple agronomy literature
- **Confidence:** high

### R-pineapple-05
- **Subject:** taxon:Ananas_comosus
- **Relationship:** HAS_TRAIT
- **Object:** trait:bromelain_proteolytic_enzyme
- **Qualifiers:** compounds=bromelain_(protease); note=present_in_fruit_and_stem; used_as_meat_tenderizer_and_dietary_supplement; evidence_level_for_supplement_claims=limited
- **Evidence:** comparative biochemical
- **Source:** pineapple biochemistry literature
- **Confidence:** high
- **Notes:** Bromelain is a real proteolytic enzyme; health claims for supplements are less well established than the enzyme's existence.

## Domestication and dispersal

### R-pineapple-06
- **Subject:** crop:Ananas_comosus
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Ananas species of South America (likely A. bracteatus and relatives)
- **Qualifiers:** domestication_center=South_America_(Paraguay/SE_Brazil_region_debated); timing=approx_3,000-6,000_years_ago
- **Evidence:** comparative + archaeological
- **Source:** pineapple domestication literature
- **Confidence:** medium
- **Notes:** Origin center debated between Paraguay/SE Brazil and Amazonia; multiple wild relatives involved.

### R-pineapple-07
- **Subject:** crop:Ananas_comosus
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_tropics
- **Qualifiers:** note=spread_by_Indigenous_peoples_within_South_America,_then_by_Polynesians_and_Europeans; now_major_in_Costa_Rica,_Philippines,_Brazil,_Thailand
- **Evidence:** historical
- **Source:** crop history literature
- **Confidence:** high

## Uses and threats

### R-pineapple-08
- **Subject:** taxon:Ananas_comosus
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=major_tropical_fruit_crop; fresh,_canned,_juice,_dried
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-pineapple-09
- **Subject:** taxon:Ananas_comosus
- **Relationship:** THREATENED_BY
- **Object:** process:pineapple_diseases
- **Qualifiers:** pathogens=fungi_(heart_rot,_base_rot),_nematodes_(Rotylenchulus_reniformis),_mealybugs; note=monoculture_plantations_vulnerable
- **Evidence:** observational
- **Source:** pineapple pathology literature
- **Confidence:** high

### R-pineapple-10
- **Subject:** taxon:Ananas_comosus
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:hummingbirds_and_other_pollinators
- **Qualifiers:** note=cultivated_pineapples_are_parthenocarpic_and_do_not_require_pollination; wild_relatives_pollinated_by_birds_and_bats
- **Evidence:** observational
- **Source:** pineapple biology literature
- **Confidence:** medium

## Linked corpus documents

- `cam_photosynthesis_succulents.md` — CAM photosynthesis
- `bromeliad_tank_nutrient.md` — bromeliad biology
- `epiphyte_airplants_tillandsia.md` — bromeliad relatives
- `25_datasets_and_catalogues/crop_species_catalogue.md`
