---
title: Relationship Records — Magnoliid Beetle Pollination
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: magnolia_beetle_pollination
document_type: dataset
evidence_type: observational
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/magnolia_beetle_pollination.md
---

# Magnoliid Beetle Pollination (Cantharophily)

This cluster records the relationships of **beetle pollination** — **cantharophily** — in magnoliids and basal angiosperms, particularly *Magnolia* and relatives. Beetles are among the most ancient pollinators, and magnolia flowers retain many "primitive" features (large, fleshy, thermogenic flowers; numerous spirally arranged stamens; beetle-adapted pollination) reflecting this deep evolutionary history.

## The primitive pollination system

### R-magnolia-01
- **Subject:** taxon:Magnolia
- **Relationship:** POLLINATED_BY
- **Object:** fauna:beetles (various families)
- **Qualifiers:** note=beetles_are_primary_pollinators; flowers_produce_heat_and_scent_to_attract_beetles; pollen_released_over_days
- **Evidence:** observational
- **Source:** magnolia pollination literature (Cobbledick; Zhu et al.)
- **Confidence:** high

### R-magnolia-02
- **Subject:** taxon:Magnolia
- **Relationship:** HAS_TRAIT
- **Object:** trait:primitive_flower_morphology
- **Qualifiers:** note=spirally_arranged_perianth,_numerous_stamens,_fleshy_torus,_no_nectar_reward_in_some_species; beetles_feed_on_pollen_or_food_bodies
- **Evidence:** comparative
- **Source:** magnolia flower morphology literature
- **Confidence:** high

### R-magnolia-03
- **Subject:** taxon:Magnolia
- **Relationship:** HAS_TRAIT
- **Object:** trait:thermogenesis_and_scent_emission
- **Qualifiers:** note=flowers_heat_up_to_attract_beetles; similar_to_arum_thermogenesis_but_in_magnoliid; see `arum_fly_pollination.md`
- **Evidence:** direct-experimental
- **Source:** thermogenesis literature (Rogers; van Winden)
- **Confidence:** high

## Evolutionary significance

### R-magnolia-04
- **Subject:** process:cantharophily (beetle pollination)
- **Relationship:** PART_OF_PROCESS
- **Object:** process:pollination
- **Qualifiers:** note=beetle_pollination_is_ancestral_in_angiosperms; magnoliids_retain_primitive_system; see `coevolution_pollinator_syndrome.md`
- **Evidence:** comparative
- **Source:** angiosperm evolution literature (Endress)
- **Confidence:** high

### R-magnolia-05
- **Subject:** taxon:Magnoliaceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:beetle_pollination_in_basal_angiosperms
- **Qualifiers:** note=beetle_pollination_documented_in_other_magnoliids_(Liriodendron,_Cananga?)_and_basal_angiosperms_(some_Nymphaeales); convergent_system
- **Evidence:** comparative
- **Source:** basal angiosperm pollination literature
- **Confidence:** medium
- **Notes:** Beetle pollination in Nymphaeales is debated; some species use beetles, others flies or beetles+other vectors.

### R-magnolia-06
- **Subject:** taxon:Magnolia
- **Relationship:** HAS_TRAIT
- **Object:** trait:floral_thermoregulation
- **Qualifiers:** note=flowers_can_be_significantly_warmer_than_ambient_temperature; thermogenesis_serves_beetle_attraction_and_scent_volatilization
- **Evidence:** direct-experimental
- **Source:** magnolia thermogenesis literature
- **Confidence:** high

## Uses and threats

### R-magnolia-07
- **Subject:** taxon:Magnolia
- **Relationship:** USED_FOR
- **Object:** use:ornamental
- **Qualifiers:** evidence_level=established_agronomic; note=widely_cultivated_for_beautiful_large_flowers; many_cultivars
- **Evidence:** observational
- **Source:** horticulture literature
- **Confidence:** high

### R-magnolia-08
- **Subject:** taxon:Magnolia
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_pollinator_decline
- **Qualifiers:** threats=deforestation,_climate_change,_beetle_decline; note=beetle_poller_dependencies_may_make_magnoliids_vulnerable
- **Evidence:** observational
- **Source:** magnolia conservation literature
- **Confidence:** medium

## Linked corpus documents

- `arum_fly_pollination.md` — thermogenesis in aroids
- `coevolution_pollinator_syndrome.md` — pollination syndromes
- `angiosperm_origin.md` — early angiosperm evolution
- `11_plant_adaptations/` — floral adaptations
