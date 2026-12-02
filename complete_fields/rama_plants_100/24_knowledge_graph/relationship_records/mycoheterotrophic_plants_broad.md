---
title: Relationship Records — Mycoheterotrophic Plants Beyond Orchids
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: mycoheterotrophic_plants_broad
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/mycoheterotrophic_plants_broad.md
---

# Mycoheterotrophic Plants Beyond Orchids

This cluster records the relationships of **achlorophyllous mycoheterotrophic plants** — plants that obtain all carbon from fungi rather than photosynthesis — beyond the orchid-focused `orchid_mycorrhiza.md` and Ericaceae-focused `mycorrhizal_types_ericoid_arbutoid_monotropoid.md`. Includes *Corallorhiza* (coralroot orchids), *Epipogium* (ghost orchid), *Pterospora* (pinedrops), *Monotropsis* (sweet pine), *Sarcodes* (snow plant), and others.

## The mycoheterotrophic strategy

### R-mycoh-01
- **Subject:** trait:mycoheterotrophy
- **Relationship:** HAS_TRAIT
- **Object:** trait:achlorophyllous_fungal_parasitism
- **Qualifiers:** note=mycoheterotrophs_lack_chlorophyll_and_obtain_carbon_from_fungi; see `orchid_mycorrhiza.md`,_`mycorrhizal_types_ericoid_arbutoid_monotropoid.md`
- **Evidence:** comparative
- **Source:** mycoheterotrophy literature
- **Confidence:** high

### R-mycoh-02
- **Subject:** trait:mycoheterotrophy
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:mycorrhizal_and_saprotrophic_fungi
- **Qualifiers:** note=mycoheterotrophs_parasitize_mycorrhizal_fungi_that_are_themselves_in_symbiosis_with_trees_("third-party"parasites); see `mycorrhiza_nutrient_uptake.md`
- **Evidence:** comparative
- **Source:** mycoheterotrophy literature
- **Confidence:** high

### R-mycoh-03
- **Subject:** trait:mycoheterotrophy
- **Relationship:** HAS_TRAIT
- **Object:** trait:convergent_evolution
- **Qualifiers:** note=mycoheterotrophy_evolved_independently_in_multiple_lineages_(Orchidaceae,_Ericaceae,_Gentianaceae,_Burmanniaceae,_Petrosaviaceae); see `mycorrhizal_types_ericoid_arbutoid_monotropoid.md`
- **Evidence:** comparative + phylogenomic
- **Source:** mycoheterotrophy evolution literature
- **Confidence:** high

## Key mycoheterotrophs

### R-mycoh-04
- **Subject:** taxon:Corallorhiza (coralroot orchids)
- **Relationship:** HAS_TRAIT
- **Object:** trait:achlorophyllous_orchid_mycoheterotrophy
- **Qualifiers:** note=coralroot_orchids_are_achlorophyllous_or_partially_chlorophyllous; parasitize_mycorrhizal_fungi; see `orchid_mycorrhiza.md`
- **Evidence:** observational
- **Source:** orchid biology literature
- **Confidence:** high

### R-mycoh-05
- **Subject:** taxon:Epipogium aphyllum (ghost orchid)
- **Relationship:** HAS_TRAIT
- **Object:** trait:achlorophyllous_mycoheterotrophy
- **Qualifiers:** note=European_ghost_orchid_is_achlorophyllous_and_highly_mycorrhizal; rarely_seen; see `orchid_mycorrhiza.md`
- **Evidence:** observational
- **Source:** orchid biology literature
- **Confidence:** high

### R-mycoh-06
- **Subject:** taxon:Pterospora andromedea (pinedrops)
- **Relationship:** HAS_TRAIT
- **Object:** trait:mycoheterotrophy_in_Ericaceae
- **Qualifiers:** note=pinedrops_are_achlorophyllous_Ericaceae_that_parasitize_ericoid_my corrhizae; see `mycorrhizal_types_ericoid_arbutoid_monotropoid.md`
- **Evidence:** observational
- **Source:** Ericaceae biology literature
- **Confidence:** high

### R-mycoh-07
- **Subject:** taxon:Sarcodes sanguinea (snow plant)
- **Relationship:** HAS_TRAIT
- **Object:** trait:mycoheterotrophy_in_Monotropaceae
- **Qualifiers:** note=snow_plant_is_achlorophyllous_Monotropaceae; parasitizes_ectomycorrhizal_fungi; see `mycorrhizal_types_ericoid_arbutoid_monotropoid.md`
- **Evidence:** observational
- **Source:** Monotropaceae biology literature
- **Confidence:** high

## Ecology and threats

### R-mycoh-08
- **Subject:** trait:mycoheterotrophy
- **Relationship:** GROWS_IN
- **Object:** habitat:forest_floor_and_undergrowth
- **Qualifiers:** note=mycoheterotrophs_are_often_rare_and_secretive; depend_on_healthy_forest_and_mycorrhizal_networks
- **Evidence:** observational
- **Source:** mycoheterotroph ecology literature
- **Confidence:** high

### R-mycoh-09
- **Subject:** trait:mycoheterotrophy
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_forest_disturbance
- **Qualifiers:** note=mycoheterotrophs_are_vulnerable_to_habitat_loss_because_they_depend_on_both_fungal_hosts_and_plant_hosts; see `mycorrhizal_common_networks.md`
- **Evidence:** observational
- **Source:** mycoheterotroph conservation literature
- **Confidence:** high

## Linked corpus documents

- `orchid_mycorrhiza.md` — orchid mycorrhiza
- `mycorrhizal_types_ericoid_arbutoid_monotropoid.md` — specialized mycorrhizal types
- `mycorrhiza_nutrient_uptake.md` — mycorrhizal symbiosis
- `04_plant_evolution/` — convergent evolution
