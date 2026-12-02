---
title: Relationship Records — Durian Bat Pollination
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: durian_bat_pollination
document_type: dataset
evidence_type: observational
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/durian_bat_pollination.md
---

# Durian Bat Pollination

This cluster records the relationships of durian (*Durio* spp., Malvaceae) — the famously "king of fruits" of Southeast Asia — and its chiropterophilous (bat) pollination syndrome. Durian flowers are large, nocturnal, and strongly scented, attracting nectar bats in a specialized mutualism that is essential for fruit set in wild populations.

## Taxonomic placement and floral biology

### R-durian-01
- **Subject:** taxon:Durio
- **Relationship:** BELONGS_TO
- **Object:** taxon:Malvaceae
- **Qualifiers:** rank=genus; approx_species=30 (estimates vary); Southeast_Asian_trees
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Malvaceae includes former Sterculiaceae)
- **Confidence:** high

### R-durian-02
- **Subject:** taxon:Durio_zibethinus (cultivated durian)
- **Relationship:** HAS_TRAIT
- **Object:** trait:chiropterophilous_flower_syndrome
- **Qualifiers:** note=large_flowers,_night-blooming,_strong_musky_scent,_copious_nectar,_sturdy_structure; see `bat_pollination_agave_columnar_cacti.md` and `coevolution_pollinator_syndrome.md`
- **Evidence:** observational
- **Source:** durian pollination literature
- **Confidence:** high

### R-durian-03
- **Subject:** taxon:Durio_zibethinus
- **Relationship:** POLLINATED_BY
- **Object:** fauna:Eonycteris_speciosa (greater dawn bat) and other nectar bats
- **Qualifiers:** note=major_poller_in_Southeast_Asia; also_Dobsonia,_Macroglossus,_Cynopterus_in_other_regions
- **Evidence:** observational
- **Source:** durian pollination studies (Newstrom-Lloyd; Shibata et al.)
- **Confidence:** medium
- **Notes:** Durian pollination is not exclusively bat-mediated; some diurnal insects also visit, but bats are the dominant effective pollinators for many species.

## Pollination ecology

### R-durian-04
- **Subject:** taxon:Durio_zibethinus
- **Relationship:** HAS_TRAIT
- **Object:** trait:dichogamy_and_outcrossing
- **Qualifiers:** note=flowers_show_temporal_separation_of_male_and_female_function; promotes_outcrossing; relevant_to_bat_poller_fidelity
- **Evidence:** observational
- **Source:** durian reproductive biology literature
- **Confidence:** medium

### R-durian-05
- **Subject:** taxon:Durio_zibethinus
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:nectar_bats (general)
- **Qualifiers:** note=bats_visit_numerous_plant_species; durian_is_one_of_many_chirpotperophilous_trees_in_SE_Asian_forests
- **Evidence:** observational
- **Source:** chiropterophily literature
- **Confidence:** medium

## Uses and threats

### R-durian-06
- **Subject:** taxon:Durio_zibethinus
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=cultivated_durian_is_a_major_fruit_crop_in_Thailand,_Malaysia,_Indonesia,_Vietnam,_Philippines; hundreds_of_cultivars
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-durian-07
- **Subject:** taxon:Durio_zibethinus
- **Relationship:** THREATENED_BY
- **Object:** process:durian_diseases_and_pests
- **Qualifiers:** pathogens=Phytophthora_(stem_rot,_fruit_rot),_insects_(durian_borer); note=monoculture_cultivation_vulnerable
- **Evidence:** observational
- **Source:** durian pathology literature
- **Confidence:** high

### R-durian-08
- **Subject:** taxon:Durio_zibethinus
- **Relationship:** THREATENED_BY
- **Object:** process:bats_hunted_for_food_and_trade
- **Qualifiers:** note=some_nectar_bat_populations_hunted; loss_of_poller_populations_could_reduce_fruit_set_in_wild_durian
- **Evidence:** observational
- **Source:** bat conservation literature
- **Confidence:** medium
- **Notes:** Direct evidence linking bat hunting to durian yield declines is limited; flagged as plausible but not well quantified.

## Linked corpus documents

- `bat_pollination_agave_columnar_cacti.md` — chiropterophily syndrome
- `coevolution_pollinator_syndrome.md` — floral syndromes
- `domestication_cocoa.md` — Malvaceae crop comparison
- `25_datasets_and_catalogues/crop_species_catalogue.md`
