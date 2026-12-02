---
title: Relationship Records — Taro and Cocoyam Domestication
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_taro
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_taro_cocoyam.md
---

# Taro and Cocoyam Domestication

This cluster records the relationships of taro (*Colocasia esculenta* (L.) Schott, Araceae) and its relatives (cocoyam/xanthosoma group — *Xanthosoma sagittifolium*, *Cyrtosperma*, *Alocasia*) domesticated in Asia and the Americas respectively. Taro is among the oldest cultivated crops and remains a staple wetland crop across the tropics, while cocoyams were independently domesticated in the neotropics.

## Taxonomic placement

### R-taro-01
- **Subject:** taxon:Colocasia_esculenta
- **Relationship:** BELONGS_TO
- **Object:** taxon:Araceae
- **Qualifiers:** rank=species; note=major_wetland_tuber_crop; diploid/cultivar_complex
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Araceae in Alismatales)
- **Confidence:** high

### R-taro-02
- **Subject:** taxon:Araceae
- **Relationship:** BELONGS_TO
- **Object:** order:Alismatales
- **Qualifiers:** note=includes aroids, seagrasses; mostly aquatic or wetland monocots
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-taro-03
- **Subject:** taxon:Xanthosoma_sagittifolium (cocoyam/tannia)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Araceae
- **Qualifiers:** note=New_World_aroid_domesticated_independently_from_Colocasia
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

## Domestication syndrome

### R-taro-04
- **Subject:** crop:Colocasia_esculenta
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Colocasia species of SE Asia (wild progenitor likely C. esculenta var. esculenta wild forms; exact progenitor debated)
- **Qualifiers:** domestication_center=SE_Asia_(India_to_Indonesia; possibly_Papua_New_Guinea); timing=approx_7,000-10,000_years_ago
- **Evidence:** comparative + archaeological
- **Source:** taro domestication literature (Matthews; Lebot)
- **Confidence:** medium
- **Notes:** Taro's wild progenitor is debated because wild and cultivated forms intergrade; multiple independent domestication hypotheses persist.

### R-taro-05
- **Subject:** crop:Xanthosoma_sagittifolium
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Xanthosoma species of Central/South America
- **Qualifiers:** domestication_center=Mesoamerica_to_Amazonia (debated); timing=approx_4,000-8,000_years_ago
- **Evidence:** comparative + archaeological
- **Source:** cocoyam domestication literature
- **Confidence:** medium

### R-taro-06
- **Subject:** taxon:Colocasia_esculenta
- **Relationship:** HAS_TRAIT
- **Object:** trait:corm_storage_organ_and_vegetative_propagation
- **Qualifiers:** mechanism=side-shoots/cormels; consequence=clonal_landraces
- **Evidence:** observational
- **Source:** taro agronomy literature
- **Confidence:** high

### R-taro-07
- **Subject:** taxon:Colocasia_esculenta
- **Relationship:** HAS_TRAIT
- **Object:** trait:calcium_oxalate_raphides
- **Qualifiers:** compounds=calcium_oxalate_needles_in_all_tissues; wild_forms_highly_irritant; cooking/detoxification_required; same defense shared across Araceae
- **Evidence:** comparative biochemical
- **Source:** aroid chemistry literature; `17_plant_defense`
- **Confidence:** high

## Ecology and uses

### R-taro-08
- **Subject:** taxon:Colocasia_esculenta
- **Relationship:** GROWS_IN
- **Object:** habitat:wetlands_and_floodplains
- **Qualifiers:** note=tolerates_flooded_or_waterlogged_soils; grown_in_paddy-like_terraces_(lo'i_in_Hawaii)
- **Evidence:** observational
- **Source:** taro agronomy literature
- **Confidence:** high

### R-taro-09
- **Subject:** taxon:Colocasia_esculenta
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=major_tropical_staple; leaves_and_corms_edible; fermented_products_(poi)
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-taro-10
- **Subject:** taxon:Xanthosoma_sagittifolium
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=drought-tolerant_alternative_to_Colocasia_in_drier_regions; major_in_West_Africa_("cocoyam")_and_Caribbean
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-taro-11
- **Subject:** taxon:Colocasia_esculenta
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:AM_fungi (arbuscular mycorrhizal fungi)
- **Qualifiers:** association=typical_for_monocots_in_wetland_soils; note=low_P_uptake_may_limit_mycorrhizal_benefit
- **Evidence:** observational
- **Source:** mycorrhiza literature
- **Confidence:** low
- **Notes:** Mycorrhizal status of wetland aroids is understudied; associations may be limited by anaerobic soil conditions.

## Linked corpus documents

- `domestication_cassava.md` — tropical tuber comparison
- `aquatic_submerged_plants.md` — wetland monocots
- `17_plant_defense/` — calcium oxalate crystals
- `25_datasets_and_catalogues/crop_species_catalogue.md`
