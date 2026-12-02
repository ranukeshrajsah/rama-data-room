---
title: Relationship Records — Vernalization and Epigenetic Memory in Plants
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: vernalization_epigenetics
biological_scale: molecular
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/vernalization_epigenetics.md
---

# Vernalization: Cold-Induced Epigenetic Memory of Winter

This cluster records the relationships of vernalization — the process by which prolonged cold exposure epigenetically "remembers" winter and promotes flowering in spring. Vernalization is a key seasonal adaptation in temperate plants, best understood in *Arabidopsis thaliana* through the *FLC* (FLOWERING LOCUS C) locus, but also critical in crops like wheat and brassicas.

## Environmental trigger

### R-vernal-01
- **Subject:** process:vernalization
- **Relationship:** REGULATES
- **Object:** process:flowering_time
- **Qualifiers:** direction=accelerates; requirement=prolonged_cold_period (weeks to months, species dependent)
- **Evidence:** direct-experimental
- **Source:** vernalization literature; corpus `07_plant_physiology/photoperiod` and `09_plant_development_and_reproduction`
- **Confidence:** high

### R-vernal-02
- **Subject:** process:vernalization
- **Relationship:** HAS_TRAIT
- **Object:** trait:epigenetic_memory
- **Qualifiers:** mechanism=cold-induced_chromatin_changes_persist_after_warm_return; mitotically_stable
- **Evidence:** direct-experimental (molecular + genetic)
- **Source:** vernalization epigenetics literature
- **Confidence:** high

## Molecular mechanism in Arabidopsis

### R-vernal-03
- **Subject:** gene:FLC (FLOWERING LOCUS C)
- **Relationship:** REGULATES
- **Object:** gene:FT (FLOWERING LOCUS T)
- **Qualifiers:** direction=represses; active_state=before_vernalization; silenced_after_cold
- **Evidence:** direct-experimental
- **Source:** FLC literature; `arabidopsis_flowering_time.md`
- **Confidence:** high

### R-vernal-04
- **Subject:** process:vernalization
- **Relationship:** REGULATES
- **Object:** gene:FLC_expression
- **Qualifiers:** mechanism=cold_induces_VIN3_and_related_proteins; Polycomb-mediated_H3K27me3_accumulates_at_FLC_locus
- **Evidence:** direct-experimental (ChIP, molecular)
- **Source:** vernalization epigenetics literature (Song et al., Berry et al.)
- **Confidence:** high

### R-vernal-05
- **Subject:** protein:VIN3 (VERNALIZATION INSENSITIVE 3)
- **Relationship:** PART_OF_PROCESS
- **Object:** process:vernalization
- **Qualifiers:** role=cold-induced_PHD-finger_protein_initiating_FLC_silencing
- **Evidence:** direct-experimental
- **Source:** VIN3 literature
- **Confidence:** high

### R-vernal-06
- **Subject:** process:Polycomb-mediated_gene_silencing
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:FLC_locus_silencing
- **Qualifiers:** marks=H3K27me3_deposition; maintenance=through_cell_divisions; result=stable_gene_silencing
- **Evidence:** direct-experimental
- **Source:** Polycomb literature
- **Confidence:** high

### R-vernal-07
- **Subject:** gene:FLC (silenced state)
- **Relationship:** REGULATES
- **Object:** gene:FT
- **Qualifiers:** direction=de-represses_after_vernalization; allows_long-day_flowering_pathway_to_activate
- **Evidence:** direct-experimental
- **Source:** vernalization flowering literature
- **Confidence:** high

## Crop relevance

### R-vernal-08
- **Subject:** taxon:wheat (Triticum aestivum)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:vernalization
- **Qualifiers:** mechanism=VRN1_(promotes_flowering_after_vernalization), VRN2_(repressor), VRN3/FT; quantitative_trait
- **Evidence:** direct-experimental
- **Source:** wheat vernalization literature (Distelfeld et al.)
- **Confidence:** high
- **Notes:** Wheat vernalization involves VRN1/VRN2/VRN3 loci distinct from Arabidopsis FLC pathway but functionally analogous.

### R-vernal-09
- **Subject:** taxon:Brassica_crops (e.g., *Brassica napus*, *B. rapa*, *B. oleracea*)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:vernalization
- **Qualifiers:** mechanism=FLC_homologs_and_related_pathways; winter_varieties_require_vernalization
- **Evidence:** direct-experimental
- **Source:** Brassica vernalization literature
- **Confidence:** high

### R-vernal-10
- **Subject:** trait:vernalization_requirement
- **Relationship:** REGULATES
- **Object:** trait:cultivar_adaptation
- **Qualifiers:** context=breeding_for_different_latitudes; winter_wheat_vs_spring_wheat_distinction
- **Evidence:** direct-experimental + observational
- **Source:** crop breeding literature
- **Confidence:** high

## Evolutionary and ecological context

### R-vernal-11
- **Subject:** process:vernalization
- **Relationship:** REGULATES
- **Object:** trait:seasonal_timing_of_reproduction
- **Qualifiers:** function=prevents_premature_flowering_in_autumn; ensures_spring_flowering_after_winter
- **Evidence:** comparative
- **Source:** vernalization ecology literature
- **Confidence:** high

### R-vernal-12
- **Subject:** trait:vernalization
- **Relationship:** INTERACTS_WITH
- **Object:** taxon:temperate_zone_plants
- **Qualifiers:** prevalence=common_in_temperate_species; rare_or_absent_in_tropics
- **Evidence:** comparative
- **Source:** vernalization distribution literature
- **Confidence:** high

### R-vernal-13
- **Subject:** process:vernalization
- **Relationship:** PART_OF_PROCESS
- **Object:** process:phenological_matching
- **Qualifiers:** mechanism=aligns_flowering_with_pollinator_availability_and_favorable_conditions
- **Evidence:** observational + experimental
- **Source:** phenology literature
- **Confidence:** high

## Climate change implications

### R-vernal-14
- **Subject:** process:vernalization
- **Relationship:** REGULATES
- **Object:** trait:crop_yield_stability
- **Qualifiers:** concern=warming_may_reduce_vernalization_satisfaction; premature_or_insufficient_cold_can_disrupt_flowering
- **Evidence:** observational + modeling
- **Source:** climate change and agriculture literature
- **Confidence:** medium
- **Notes:** Vernalization requirement interacts with photoperiod; mismatches can reduce yield — an active research area.

### R-vernal-15
- **Subject:** taxon:wheat_and_other_vernalization_crops
- **Relationship:** THREATENED_BY
- **Object:** process:climate_change
- **Qualifiers:** mechanism=shifting_winter_temperatures_may_alter_vernalization_effectiveness
- **Evidence:** model-based-inference
- **Source:** climate-crop modeling literature
- **Confidence:** medium

## Linked corpus documents

- `09_plant_development_and_reproduction/flowering` — flowering pathways
- `07_plant_physiology/photoperiod` — light signaling
- `08_plant_genetics_and_genomics/epigenetics` — chromatin mechanisms
- `14_agricultural_botany/` — wheat and winter crops
- `arabidopsis_flowering_time.md`, `photoperiod_flowering_gene.md` (this folder)
