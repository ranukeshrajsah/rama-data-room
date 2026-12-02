---
title: Relationship Records — Hummingbird Pollination (Ornithophily)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: hummingbird_pollination
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/hummingbird_ornithophily.md
---

# Hummingbird Pollination (Ornithophily)

This cluster records the relationships of hummingbird pollination — **ornithophily** — a pollination syndrome involving red, tubular, nectar-rich flowers adapted for hovering hummingbirds. It is most diverse in the Neotropics (where hummingbirds radiated) but also occurs in North America, and includes iconic plants like *Fuchsia*, *Heliconia*, *Lobelia cardinalis*, *Aquilegia*, *Salvia*, and many others.

## The syndrome

### R-hummer-01
- **Subject:** trait:ornithophilous_flowers
- **Relationship:** HAS_TRAIT
- **Object:** trait:floral_morphology
- **Qualifiers:** note=red_or_orange_color,_tubular_shape,_copious_dilute_nectar,_no_strong_fragrance_(birds_have_poor_smell),_sturdy_structure
- **Evidence:** comparative
- **Source:** pollination syndrome literature; `coevolution_pollinator_syndrome.md`
- **Confidence:** high

### R-hummer-02
- **Subject:** fauna:hummingbirds
- **Relationship:** HAS_TRAIT
- **Object:** trait:hovering_flight_and_long_bill
- **Qualifiers:** note=unique_hovering_flight; long_thin_bills_adapted_to_tubular_flowers; high_metabolism
- **Evidence:** comparative
- **Source:** ornithology literature
- **Confidence:** high

### R-hummer-03
- **Subject:** process:hummingbird_pollination (ornithophily)
- **Relationship:** PART_OF_PROCESS
- **Object:** process:pollination
- **Qualifiers:** note=especially_diverse_in_Neotropics; hummingbirds_are_major_pollinators_in_tropical_montane_and_cloud_forests
- **Evidence:** comparative
- **Source:** pollination ecology literature
- **Confidence:** high

## Key plant groups

### R-hummer-04
- **Subject:** taxon:Fuchsia (fuchsias)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hummingbirds
- **Qualifiers:** note=iconic_ornithophilous_genus; red_tubular_flowers; Neotropical_diversity_center
- **Evidence:** observational
- **Source:** Fuchsia pollination literature
- **Confidence:** high

### R-hummer-05
- **Subject:** taxon:Heliconia (lobster claws)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hummingbirds
- **Qualifiers:** note=bracts_imitate_flowers_but_real_flowers_are_tubular; hummingbird_poller; Neotropical
- **Evidence:** observational
- **Source:** Heliconia pollination literature
- **Confidence:** high

### R-hummer-06
- **Subject:** taxon:Lobelia_cardinalis (cardinal flower)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hummingbirds
- **Qualifiers:** note=bright_red_tubular_flowers; classic_example_in_eastern_North_America
- **Evidence:** observational
- **Source:** Campanulaceae pollination literature
- **Confidence:** high

### R-hummer-07
- **Subject:** taxon:Salvia and Penstemon (Lamiaceae/Plantaginaceae)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hummingbirds
- **Qualifiers:** note=many_North_American_species_ornithophilous; red_tubular_flowers; hummingbird_radiation_in_western_North_America
- **Evidence:** observational
- **Source:** western North American pollination literature
- **Confidence:** high

## Coevolution and ecology

### R-hummer-08
- **Subject:** process:hummingbird_pollination
- **Relationship:** HAS_TRAIT
- **Object:** trait:coevolutionary_diversification
- **Qualifiers:** note=hummingbird_radiation_in_Neotropics_drove_ornithophilous_flower_diversification; many_plant_lineages_shifted_from_bee_to_hummingbird_pollination
- **Evidence:** comparative
- **Source:** hummingbird-plant coevolution literature
- **Confidence:** high

### R-hummer-09
- **Subject:** trait:ornithophilous_flowers
- **Relationship:** HAS_TRAIT
- **Object:** trait:nectar_production_and_dilute_concentration
- **Qualifiers:** note=hummingbird_flowers_produce_more_dilute_nectar_than_bee_flowers; hummingbirds_visit_frequently_and_need_large_volumes
- **Evidence:** comparative
- **Source:** nectar ecology literature
- **Confidence:** high

## Threats

### R-hummer-10
- **Subject:** process:hummingbird_pollination
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_climate_change
- **Qualifiers:** threats=habitat_fragmentation,_mountaintop_island_effects,_climate_change_shifting_ranges; note=hummingbird_declines_threaten_pollination
- **Evidence:** observational
- **Source:** hummingbird conservation literature
- **Confidence:** high

## Linked corpus documents

- `coevolution_pollinator_syndrome.md` — pollination syndromes
- `hawkmoth_pollination.md` — another specialized pollination
- `durian_bat_pollination.md` — chiropterophily
- `18_plant_geography/` — hummingbird biogeography
