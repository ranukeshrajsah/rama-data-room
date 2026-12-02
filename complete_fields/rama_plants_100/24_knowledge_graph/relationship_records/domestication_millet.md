---
title: Relationship Records — Millet Domestication (Multiple Species)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_millet
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_millet.md
---

# Millet Domestication — Multiple Species, Multiple Origins

This cluster records the relationships of the "millet" complex — several unrelated C4 grasses domesticated independently across Africa and Asia: **pearl millet** (*Pennisetum glaucum*), **finger millet** (*Eleusine coracana*), **foxtail millet** (*Setaria italica*), and **broomcorn millet** (*Panicum miliaceum*). Millets are among the earliest domesticated cereals and remain staples in semi-arid regions and health-food markets.

## Taxonomic placement

### R-millet-01
- **Subject:** taxon:Pennisetum_glaucum (pearl millet)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Poaceae
- **Qualifiers:** note=major_millet_of_Africa_and_India; drought-tolerant_C4
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-millet-02
- **Subject:** taxon:Eleusine_coracana (finger millet)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Poaceae
- **Qualifiers:** note=highland_African_millet; "ragi" in_South_Asia
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-millet-03
- **Subject:** taxon:Setaria_italica (foxtail millet)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Poaceae
- **Qualifiers:** note=one_of_oldest_East_Asian_cereals; domesticated_~8,000-10,000_BP
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; East_Asian_agricultural_origins literature
- **Confidence:** high

### R-millet-04
- **Subject:** taxon:Panicum_miliaceum (broomcorn millet)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Poaceae
- **Qualifiers:** note=Eurasian_millet; spread_westward_from_China
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-millet-05
- **Subject:** taxon:millet_complex
- **Relationship:** HAS_TRAIT
- **Object:** trait:C4_photosynthesis_and_drought_tolerance
- **Qualifiers:** note=all_major_millets_are_C4; see `c4_photosynthesis_grasses.md`; consequence=key_crops_in_semi-arid_regions
- **Evidence:** comparative
- **Source:** C4 literature; millet agronomy
- **Confidence:** high

## Domestication events

### R-millet-06
- **Subject:** crop:Setaria_italica
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Setaria viridis
- **Qualifiers:** domestication_center=East_Asia_(Yellow_River_valley); timing=approx_8,000-10,000_years_ago; note=among_oldest_cereals_domesticated_anywhere
- **Evidence:** comparative + archaeological
- **Source:** East Asian millet domestication literature
- **Confidence:** high

### R-millet-07
- **Subject:** crop:Pennisetum_glaucum
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Pennisetum species of West Africa/Sahel
- **Qualifiers:** domestication_center=West_Africa_(then_independently_in_India); timing=approx_4,000-5,000_years_ago
- **Evidence:** comparative + archaeological
- **Source:** pearl millet domestication literature
- **Confidence:** medium

### R-millet-08
- **Subject:** crop:Eleusine_coracana
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Eleusine species of East Africa highlands
- **Qualifiers:** domestication_center=East_African_highlands_(Uganda-Ethiopia); timing=approx_3,000-5,000_years_ago
- **Evidence:** comparative + archaeological
- **Source:** finger millet domestication literature
- **Confidence:** medium

## Uses and distribution

### R-millet-09
- **Subject:** taxon:millet_complex
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=staple_in_Sahel,_India,_East_Asia_highlands; also_used_for_traditional_beers_and_porridges
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-millet-10
- **Subject:** taxon:millet_complex
- **Relationship:** HAS_TRAIT
- **Object:** trait:nutritional_profile
- **Qualifiers:** note=high_in_dietary_fiber,_minerals,_and_some_varieties_in_protein; finger_millet_high_in_calcium; gluten-free; health-food_resurgence_in_West
- **Evidence:** observational
- **Source:** nutritional literature
- **Confidence:** high

### R-millet-11
- **Subject:** taxon:millet_complex
- **Relationship:** THREATENED_BY
- **Object:** process:millet_diseases_and_climate_stress
- **Qualifiers:** pathogens=downy_mildew,_(Sclerospora),_blast_(Magnaporthe_in_ragi),_smut; note=climate_change_threatens_rainfed_millet_systems
- **Evidence:** observational
- **Source:** millet pathology literature
- **Confidence:** high

## Linked corpus documents

- `c4_photosynthesis_grasses.md` — C4 physiology
- `domestication_sorghum.md` — related C4 cereal
- `25_datasets_and_catalogues/crop_species_catalogue.md`
- `04_plant_evolution/` — multiple independent domestications
