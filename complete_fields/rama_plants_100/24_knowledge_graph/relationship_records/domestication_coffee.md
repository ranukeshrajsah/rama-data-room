---
title: Relationship Records — Coffee Domestication in Ethiopia and Yemen
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_coffee
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_coffee.md
---

# Coffee Domestication in Ethiopia and Yemen

This cluster records the relationships of coffee (*Coffea* spp., family Rubiaceae) domestication — a crop with **two independent domestication centers**: *Coffea arabica* in the highlands of Ethiopia (possibly with Yemen/South Arabian involvement) and *Coffea canephora* (robusta) in Central/West Africa. Coffee is the world's most traded agricultural commodity by value.

## Taxonomic placement

### R-coffee-01
- **Subject:** taxon:Coffea arabica
- **Relationship:** BELONGS_TO
- **Object:** taxon:Rubiaceae
- **Qualifiers:** rank=species; note=dominant_cultivated_species_~60-70%_of_world_production_(approx)
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Rubiaceae in Gentianales)
- **Confidence:** high

### R-coffee-02
- **Subject:** taxon:Coffea canephora (robusta)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Rubiaceae
- **Qualifiers:** rank=species; note=~30-40%_of_world_production_(approx); higher_caffeine_lower_acidity
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; coffee literature
- **Confidence:** high

### R-coffee-03
- **Subject:** taxon:Rubiaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Gentianales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Domestication events

### R-coffee-04
- **Subject:** crop:Coffea arabica
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Coffea arabica populations of Ethiopian highlands
- **Qualifiers:** domestication_center=Ethiopian_highlands_(possibly_with_Yemen_cultivation); timing=approx_1,000-1,500_years_ago; mechanism=selection_for_seed_size,_yield,_cup_quality
- **Evidence:** comparative + historical
- **Source:** coffee domestication literature (Anthony et al. 2002)
- **Confidence:** high
- **Notes:** C. arabica is an allotetraploid (2n=44) derived from hybridization between C. canephora and C. eugenioides ancestors.

### R-coffee-05
- **Subject:** taxon:Coffea arabica
- **Relationship:** HAS_TRAIT
- **Object:** trait:allotetraploid_genome
- **Qualifiers:** ploidy=4x=44_chromosomes; mechanism=natural_allopolyploidization_between_two_diploid_Coffea_ancestors
- **Evidence:** comparative genomic
- **Source:** coffee genomics literature (Denoeud et al. 2014)
- **Confidence:** high

### R-coffee-06
- **Subject:** crop:Coffea canephora
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Coffea canephora populations of Central/West Africa
- **Qualifiers:** domestication_center=Democratic_Republic_of_Congo/Angola/Central_Africa; timing=approx_19th-20th_century_formal_breeding; mechanism=selection_for_yield_and_disease_resistance
- **Evidence:** comparative + historical
- **Source:** coffee literature
- **Confidence:** high
- **Notes:** Robusta was brought into formal cultivation much later than arabica, primarily in Africa then Asia.

### R-coffee-07
- **Subject:** taxon:Coffea canephora
- **Relationship:** HAS_TRAIT
- **Object:** trait:higher_caffeine_and_lower_acidity_than_arabica
- **Qualifiers:** caffeine_content=approx_2.2-2.7%_vs_arabica_1.2-1.5%_(approx); consequence=hardier,_more_disease_resistant,_used_in_blends_and_instant_coffee
- **Evidence:** comparative biochemical
- **Source:** coffee chemistry literature
- **Confidence:** high

## Pollination and reproductive biology

### R-coffee-08
- **Subject:** taxon:Coffea arabica
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bees (primarily) and wind
- **Qualifiers:** note=arabica_is_mostly_self-compatible_and_self-pollinating; bees_enhance_fruit_set; robusta_more_cross-pollinated
- **Evidence:** observational + direct-experimental
- **Source:** coffee pollination literature
- **Confidence:** high

### R-coffee-09
- **Subject:** taxon:Coffea spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:fragrance_and_showy_white_flowers
- **Qualifiers:** note=flowers_fragrant_jasmine-like; pollination_biology_studied_for_improving_yield
- **Evidence:** observational
- **Source:** coffee botany literature
- **Confidence:** high

## Uses and global spread

### R-coffee-10
- **Subject:** taxon:Coffea arabica
- **Relationship:** USED_FOR
- **Object:** use:beverage (coffee)
- **Qualifiers:** evidence_level=established_agronomic; products=roasted_coffee_beans,_instant_coffee,_espresso; world's_most_valuable_agricultural_commodity_by_value_(approx)
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

### R-coffee-11
- **Subject:** taxon:Coffea canephora
- **Relationship:** USED_FOR
- **Object:** use:beverage (coffee blends, instant, espresso)
- **Qualifiers:** evidence_level=established_agronomic; note=cheaper_and_more_robust_than_arabica; major_in_Vietnam,_Brazil,_Indonesia
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-coffee-12
- **Subject:** crop:Coffea arabica
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:tropical_highland_belts (Latin America, Africa, Asia)
- **Qualifiers:** major_producers_Brazil,_Vietnam,_Colombia,_Indonesia,_Ethiopia,_Honduras; note=requires_specific_altitude_and_climate
- **Evidence:** observational
- **Source:** coffee statistics
- **Confidence:** high

## Chemistry and physiology

### R-coffee-13
- **Subject:** taxon:Coffea spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:caffeine_biosynthesis_via_N-methyltransferases
- **Qualifiers:** mechanism=caffeine_synthesized_from_xanthosine_via_3_N-methyltransferases; caffeine_is_defensive_alkaloid
- **Evidence:** direct-experimental
- **Source:** coffee biochemistry literature
- **Confidence:** high

### R-coffee-14
- **Subject:** taxon:Coffea arabica
- **Relationship:** HAS_TRAIT
- **Object:** trait:shade_tolerance_and_underside_growth
- **Qualifiers:** note=traditionally_grown_under_shade_trees; modern_full-sun_cultivation_common_but_more_stressful
- **Evidence:** observational
- **Source:** coffee agroforestry literature
- **Confidence:** high

## Threats and conservation

### R-coffee-15
- **Subject:** taxon:Coffea arabica
- **Relationship:** THREATENED_BY
- **Object:** process:coffee_leaf_rust_and_climate_change
- **Qualifiers:** pathogen=Hemileia vastatrix (rust fungus); climate=warming_shifts_aptitude; note=major_threats_to_global_supply
- **Evidence:** observational
- **Source:** coffee pathology literature
- **Confidence:** high

### R-coffee-16
- **Subject:** taxon:Coffea (wild species)
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:sub-Saharan_Africa_and_Madagascar (primary diversity center)
- **Qualifiers:** note=~120+_wild_Coffea_species_mostly_African/Malagasy; wild_germplasm_critical_for_breeding
- **Evidence:** taxonomic-interpretation
- **Source:** coffee taxonomy literature
- **Confidence:** high

## Linked corpus documents

- `14_agricultural_botany/` — beverage crops
- `04_plant_evolution/` — polyploidy, domestication
- `17_plant_defense/` — caffeine defenses, rust resistance
- `25_datasets_and_catalogues/crop_species_catalogue.md`
