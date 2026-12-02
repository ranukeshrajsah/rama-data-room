---
title: Relationship Records — Halophytic Agriculture and Saline Agriculture
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: halophyte_irrigated_agriculture
document_type: dataset
evidence_type: comparative
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/halophyte_irrigated_agriculture.md
---

# Halophytic Agriculture and Saline Agriculture

This cluster records the relationships of **halophytic crops** — salt-tolerant plants cultivated deliberately on saline soils or with saline irrigation water — as a strategy for agriculture in water-scarce, salt-affected regions. This complements the ecological records (`halophyte_saline_specialists.md`, `halophyte_salt_exclusion.md`) by focusing on deliberate cultivation.

## Why grow halophytes?

### R-haloag-01
- **Subject:** trait:halophytic_crops
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_tolerance
- **Qualifiers:** note=halophytic_crops_can_grow_where_conventional_crops_fail_due_to_salinity; see `halophyte_saline_specialists.md`,_`halophyte_salt_exclusion.md`
- **Evidence:** comparative
- **Source:** halophyte agriculture literature
- **Confidence:** high

### R-haloag-02
- **Subject:** process:saline_agriculture
- **Relationship:** PART_OF_PROCESS
- **Object:** process:sustainable_agriculture
- **Qualifiers:** note=saline_agriculture_uses_marginal_lands_and_brackish_water; reduces_pressure_on_freshwater_resources; relevant_to_water-scarce_regions
- **Evidence:** comparative
- **Source:** saline agriculture literature (Glenn et al.; Rozema & Flowers)
- **Confidence:** high

### R-haloag-03
- **Subject:** process:soil_salinity
- **Relationship:** THREATENED_BY
- **Object:** process:irrigation_and_seawater_intrusion
- **Qualifiers:** note=irrigation_with_saline_water_and_seawater_intrusion_are_expanding_saline_agricultural_frontiers; halophytes_offer_alternative
- **Evidence:** observational
- **Source:** soil salinity literature
- **Confidence:** high

## Candidate halophytic crops

### R-haloag-04
- **Subject:** taxon:Salicornia (glasswort/samphire)
- **Relationship:** CULTIVATED_AS
- **Object:** crop:Salicornia_bigelovii and others
- **Qualifiers:** note=already_commercially_farmed_in_some_regions; seeds_high_in_oil; greens_edible; see `halophyte_saline_specialists.md`
- **Evidence:** observational
- **Source:** Salicornia cultivation literature
- **Confidence:** high

### R-haloag-05
- **Subject:** taxon:Kochia_scoparia (burning bush)
- **Relationship:** HAS_TRAIT
- **Object:** trait:halophytic_candidate_crop
- **Qualifiers:** note=high_salt_tolerance; investigated_as_forage_and_seed_crop_for_saline_agriculture
- **Evidence:** comparative
- **Source:** halophyte crop literature
- **Confidence:** medium

### R-haloag-06
- **Subject:** taxon:Atriplex_nummularia and relatives
- **Relationship:** HAS_TRAIT
- **Object:** trait:halophytic_forage
- **Qualifiers:** note=old-world_saltbushes_used_as_forage_on_saline_land; see `halophyte_saline_specialists.md`
- **Evidence:** observational
- **Source:** halophyte forage literature
- **Confidence:** high

### R-haloag-07
- **Subject:** taxon:several_other_halophytes
- **Relationship:** HAS_TRAIT
- **Object:** trait:research_stage_halophytic_crops
- **Qualifiers:** candidates=distichlis,_sporobolus,_black_rush,_several_tamarix_and_suaeda_species; note=most_remain_at_research_or_pilot_stage
- **Evidence:** comparative
- **Source:** halophyte agriculture literature
- **Confidence:** medium

## Challenges and limits

### R-haloag-08
- **Subject:** process:saline_agriculture
- **Relationship:** HAS_TRAIT
- **Object:** trait:economic_and_biological_challenges
- **Qualifiers:** challenges=lower_yields_than_conventional_crops,_limited_breeding,_market_development_needed,_long-term_soil_salinity_management
- **Evidence:** comparative
- **Source:** halophyte agriculture literature
- **Confidence:** high

### R-haloag-09
- **Subject:** process:saline_agriculture
- **Relationship:** HAS_TRAIT
- **Object:** trait:climate_change_relevance
- **Qualifiers:** note=sea_level_rise_and_water_scarcity_increase_demand_for_saline_agriculture; halophytes_offer_adaptation_strategy
- **Evidence:** comparative
- **Source:** climate change agriculture literature
- **Confidence:** high

## Linked corpus documents

- `halophyte_saline_specialists.md` — halophyte taxa
- `halophyte_salt_exclusion.md` — salt tolerance mechanisms
- `saltmarsh_spartina.md` — salt marsh grasses
- `14_agricultural_botany/` — crop production
- `17_conservation/` — land degradation
