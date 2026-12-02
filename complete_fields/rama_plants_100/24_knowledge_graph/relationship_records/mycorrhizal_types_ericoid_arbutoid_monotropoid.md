---
title: "Relationship Records — Mycorrhizal Types: Ericoid, Arbutoid, Monotropoid"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/mycorrhizal_types_ericoid_arbutoid_monotropoid.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: mycorrhizal_types_ericoid_arbutoid_monotropoid
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Mycorrhizal Types: Ericoid, Arbutoid, and Monotropoid

This cluster records the relationships of three specialized mycorrhizal types beyond the arbuscular (AM) and ectomycorrhizal (ECM) types covered in `mycorrhiza_nutrient_uptake.md` and `orchid_mycorrhiza.md`: **ericoid mycorrhiza** (Ericaceae), **arbutoid mycorrhiza** (Arbutus/Arctostaphylos and relatives), and **monotropoid mycorrhiza** (Monotropaceae — non-photosynthetic mycoheterotrophs). These represent convergent adaptations to nutrient-poor acidic soils.

## Ericoid mycorrhiza

### R-ericoid-01
- **Subject:** taxon:Ericaceae (heath family)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:ericoid_my corrhiza
- **Qualifiers:** structure=fine_hyphal_coils_within_epidermal_cells_of_roots; fungi=Ascomycota_(Hymenoscyphus,_Rhizoscyphus,_Ophiosphaerella,_etc.)
- **Evidence:** direct-experimental
- **Source:** ericoid mycorrhiza literature
- **Confidence:** high

### R-ericoid-02
- **Subject:** taxon:Ericaceae
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:ericoid_my corrhizal_fungi (Ascomycota)
- **Qualifiers:** association=obligate_or_facultative; benefit=enhanced_nitrogen_and_phosphorus_uptake_from_organic_matter; host_range=broad_within_Ericaceae
- **Evidence:** direct-experimental
- **Source:** ericoid mycorrhiza literature
- **Confidence:** high

### R-ericoid-03
- **Subject:** taxon:Ericaceae
- **Relationship:** GROWS_IN
- **Object:** habitat:acidic_nutrient-poor_soils_(heathlands,_bogs,_tundra,_montane_forests)
- **Qualifiers:** soils=acidic,_low_nutrient,_high_organic_matter; note=ericoid_mycorrhiza_adaptation_to_humus-rich_soils_where_other_mycorrhizae_fail
- **Evidence:** observational
- **Source:** heathland ecology literature
- **Confidence:** high

### R-ericoid-04
- **Subject:** taxon:Ericaceae (Vaccinium, Rhododendron, Calluna, Erica, etc.)
- **Relationship:** HAS_TRAIT
- **Object:** trait:ericoid_mycorrhizal_dependency
- **Qualifiers:** note=most_Ericaceae_species_form_ericoid_mycorrhizae; some_are_facultative; critical_for_nutrient_uptake_in_peat_and_acidic_soils
- **Evidence:** direct-experimental
- **Source:** Ericaceae biology literature
- **Confidence:** high

## Arbutoid mycorrhiza

### R-arbutoid-05
- **Subject:** taxon:Arbutus and Arctostaphylos (Ericaceae subfamily Arbutoideae)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:arbutoid_my corrhiza
- **Qualifiers:** structure=hyphal_coils_and_pendant_like_structures_in_root_cortex; fungi=Basidiomycota_(same_groups_as_ECM)
- **Evidence:** direct-experimental
- **Source:** arbutoid mycorrhiza literature
- **Confidence:** high

### R-arbutoid-06
- **Subject:** taxon:Arbutus unedo and Arctostaphylos spp.
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:arbutoid_my corrhizal_fungi (Basidiomycota)
- **Qualifiers:** association=intermediate_between_ericoid_and_ECM; fungi_share_with_ECM_networks; host_range=limited_to_Arbutoideae
- **Evidence:** direct-experimental
- **Source:** arbutoid mycorrhiza literature
- **Confidence:** high

### R-arbutoid-07
- **Subject:** taxon:Arbutus unedo (strawberry tree)
- **Relationship:** GROWS_IN
- **Object:** habitat:Mediterranean_maquis_and_chaparral
- **Qualifiers:** note=arbutoid_mycorrhiza_found_in_Mediterranean_and_western_North_American_shrublands; acidic_soils
- **Evidence:** observational
- **Source:** Mediterranean ecology literature
- **Confidence:** high

## Monotropoid mycorrhiza

### R-monotropoid-08
- **Subject:** taxon:Monotropaceae (non-photosynthetic mycoheterotrophs)
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:monotropoid_my corrhizal_fungi (Basidiomycota)
- **Qualifiers:** mechanism=plants_are_mycotrophic_and_non-photosynthetic; fungi_form_ECM_with_nearby_trees; plants_parasite_the_shared_my corrhizal_network; "cheaters"in_ECM_mutualism
- **Evidence:** direct-experimental
- **Source:** mycoheterotroph literature (Bruns et al.; Tedersoo et al.)
- **Confidence:** high

### R-monotropoid-09
- **Subject:** taxon:Monotropa uniflora (Indian pipe)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:mycoheterotrophy (obtains_carbon_from_fungi)
- **Qualifiers:** mechanism=plants_lack_chlorophyll_and_depend_on_carbon_transferred_from_ECM_fungi_associated_with_nearby_trees; indirect_parasitism_on_trees
- **Evidence:** direct-experimental (isotope_analysis,_DNA_sequencing)
- **Source:** mycoheterotroph literature
- **Confidence:** high

### R-monotropoid-10
- **Subject:** taxon:Monotropa uniflora
- **Relationship:** HAS_TRAIT
- **Object:** trait:achlorophyllous_non-photosynthetic_body
- **Qualifiers:** note=pale_waxy_stems_and_scale_leaves; no_photosynthesis; depends_entirely_on_my corrhizal_carbon
- **Evidence:** observational
- **Source:** Monotropa biology literature
- **Confidence:** high

### R-monotropoid-11
- **Subject:** taxon:Monotropaceae (Monotropa, Pterospora, etc.)
- **Relationship:** GROWS_IN
- **Object:** habitat:forest_understory_in_association_with_ECM_trees
- **Qualifiers:** note=found_near_compatible_ECM_host_trees; distribution_follows_fungal_and_tree_availability
- **Evidence:** observational
- **Source:** mycoheterotroph ecology literature
- **Confidence:** high

## Comparative mycorrhizal function

### R-ericoid-12
- **Subject:** trait:ericoid_mycorrhiza
- **Relationship:** INTERACTS_WITH
- **Object:** process:nutrient_mobilization_from_organic_matter
- **Qualifiers:** mechanism=fungi_produce_enzymes_to_degrade_complex_organic_compounds_(proteins,_chitin,_lignin); plants_absorb_released_amino_acids_and_nutrients; critical_in_acidic_peat_soils
- **Evidence:** direct-experimental
- **Source:** ericoid mycorrhiza literature
- **Confidence:** high

### R-arbutoid-13
- **Subject:** trait:arbutoid_mycorrhiza
- **Relationship:** INTERACTS_WITH
- **Object:** process:intermediate_nutrient_exchange
- **Qualifiers:** note=combines_ericoid-like_enzyme_activity_with_ECM-like_structure; bridges_two_my corrhizal_strategies
- **Evidence:** direct-experimental
- **Source:** arbutoid mycorrhiza literature
- **Confidence:** high

### R-monotropoid-14
- **Subject:** taxon:mycoheterotrophic_plants (Monotropaceae, some orchids, some Ericaceae)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:indirect_parasitism_on_my corrhizal_networks
- **Qualifiers:** note=plants_obtain_carbon_from_fungi_that_are_in_turn_associated_with_trees; evolutionary_paradox_of_parasitic_mutualism
- **Evidence:** direct-experimental
- **Source:** mycoheterotroph literature
- **Confidence:** high

### R-ericoid-15
- **Subject:** taxon:Ericaceae
- **Relationship:** USED_FOR
- **Object:** use:ecosystem_engineering (peatland_and_heathland_dominance)
- **Qualifiers:** note=Ericaceae_dominate_acidic_nutrient-poor_peatlands_and_heathlands; mycorrhiza_critical_to_their_success; ecosystem_services_include_carbon_storage_in_peat
- **Evidence:** observational
- **Source:** peatland ecology literature
- **Confidence:** high

## Threats and conservation

### R-ericoid-16
- **Subject:** taxon:Ericaceae and ericoid mycorrhiza
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_degradation_and_soil_acidification_changes
- **Qualifiers:** drivers=peat_extraction,_drainage,_nitrogen_deposition,_climate_change; consequence=mycorrhizal_disruption_affects_heathland_persistence
- **Evidence:** observational
- **Source:** heathland conservation literature
- **Confidence:** high

## Linked corpus documents

- `mycorrhiza_nutrient_uptake.md` — AM and ECM mycorrhizae
- `orchid_mycorrhiza.md` — orchid mycorrhizal types
- `10_plant_ecology/` — peatlands, heathlands
- `11_plant_adaptations/` — nutrient-poor soil adaptations
- `17_conservation/` — peatland conservation
