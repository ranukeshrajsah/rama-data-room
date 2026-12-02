---
title: Relationship Records — Photoperiod Flowering Gene Network
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: photoperiod_flowering_gene
biological_scale: molecular
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/photoperiod_flowering_gene.md
---

# Photoperiodic Flowering: The CONSTANS–FT Gene Axis

This cluster records the relationships of the photoperiodic flowering pathway — the conserved molecular mechanism by which plants measure day length and time reproduction. The pathway centers on *CONSTANS* (CO) and *FLOWERING LOCUS T* (FT), conserved across angiosperms from Arabidopsis to rice and maize, making it one of the best-understood plant regulatory networks.

## Day-length sensing

### R-photo-01
- **Subject:** process:photoperiodism
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:day_length_measurement
- **Qualifiers:** mechanism=phytochrome_and_cryptochrome_receptors_measure_dawn_dusk; circadian_clock_provides_reference
- **Evidence:** direct-experimental
- **Source:** photoperiod literature; corpus `07_plant_physiology/photoperiod`
- **Confidence:** high

### R-photo-02
- **Subject:** structure:phytochrome
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:red_far_red_light_sensing
- **Qualifiers:** role=major_photoreceptor_for_photoperiod; exists_as_PhyA_and_PhyB
- **Evidence:** direct-experimental
- **Source:** phytochrome literature
- **Confidence:** high

### R-photo-03
- **Subject:** structure:cryptochrome
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:blue_light_sensing
- **Qualifiers:** role=photoreceptor_for_photoperiod_and_circadian_entrainment
- **Evidence:** direct-experimental
- **Source:** cryptochrome literature
- **Confidence:** high

## Circadian clock integration

### R-photo-04
- **Subject:** process:circadian_clock
- **Relationship:** REGULATES
- **Object:** gene:CO_expression
- **Qualifiers:** mechanism=clock_controls_CO_transcription; CO_protein_stability_varies_with_light
- **Evidence:** direct-experimental
- **Source:** circadian-flowering literature
- **Confidence:** high

### R-photo-05
- **Subject:** gene:GIGANTEA (GI)
- **Relationship:** REGULATES
- **Object:** gene:CO
- **Qualifiers:** direction=activates; role=clock_output_stabilizing_CO
- **Evidence:** direct-experimental
- **Source:** GI literature
- **Confidence:** high

## CO-FT axis

### R-photo-06
- **Subject:** gene:CO (CONSTANS)
- **Relationship:** ENCODES
- **Object:** protein:CO_protein
- **Qualifiers:** function=transcription_factor_activating_FT_expression
- **Evidence:** direct-experimental
- **Source:** CO literature
- **Confidence:** high

### R-photo-07
- **Subject:** gene:CO
- **Relationship:** REGULATES
- **Object:** gene:FT (FLOWERING LOCUS T)
- **Qualifiers:** direction=activates_under_long_days; represses_or_neutral_under_short_days
- **Evidence:** direct-experimental
- **Source:** FT regulation literature; `arabidopsis_flowering_time.md`
- **Confidence:** high

### R-photo-08
- **Subject:** gene:FT
- **Relationship:** ENCODES
- **Object:** protein:FT_protein (florigen)
- **Qualifiers:** function=mobile_flowering_signal_protein
- **Evidence:** direct-experimental
- **Source:** FT literature
- **Confidence:** high

### R-photo-09
- **Subject:** protein:FT_protein
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:long_distance_flowering_signal
- **Qualifiers:** mechanism=phloem_translocation_from_leaves_to_shoot_apical_meristem
- **Evidence:** direct-experimental (grafting + labeling)
- **Source:** florigen transport literature
- **Confidence:** high

### R-photo-10
- **Subject:** protein:FT_protein
- **Relationship:** REGULATES
- **Object:** gene:FD (FLOWERING LOCUS D)
- **Qualifiers:** direction=activates_at_shoot_apex; complex_forms_flower-inducing_transcriptional_module
- **Evidence:** direct-experimental
- **Source:** FD literature
- **Confidence:** high

## Species variation

### R-photo-11
- **Subject:** taxon:rice (Oryza sativa)
- **Relationship:** HAS_TRAIT
- **Object:** trait:short_day_photoperiod
- **Qualifiers:** mechanism=Hd1(CO_homolog)_Hd3a(FT_homolog); opposite_day_length_response_from_Arabidopsis
- **Evidence:** direct-experimental
- **Source:** rice flowering literature
- **Confidence:** high
- **Notes:** Rice is a short-day plant — CO/FT pathway functions differently; Hd1 promotes flowering under short days.

### R-photo-12
- **Subject:** taxon:maize (Zea mays)
- **Relationship:** HAS_TRAIT
- **Object:** trait:day_length_insensitivity_or_weak_response
- **Qualifiers:** mechanism=ZCN8(FT_homolog); domestication_selected_for_day_length_insensitivity
- **Evidence:** direct-experimental
- **Source:** maize flowering literature
- **Confidence:** high

### R-photo-13
- **Subject:** taxon:soybean (Glycine max)
- **Relationship:** HAS_TRAIT
- **Object:** trait:short_day_photoperiod_sensitivity
- **Qualifiers:** mechanism=E1,E2,E3,E4_loci; latitude_adaptation_via_photoperiod_genes
- **Evidence:** direct-experimental
- **Source:** soybean flowering literature
- **Confidence:** high

## Evolutionary conservation

### R-photo-14
- **Subject:** gene:FT_homologs
- **Relationship:** DESCENDED_FROM
- **Object:** gene:FT_in_Arabidopsis
- **Qualifiers:** conservation=FT-like_genes_found_across_angiosperms; function_as_flowering_integrators
- **Evidence:** comparative (phylogenetics)
- **Source:** FT evolution literature
- **Confidence:** high

### R-photo-15
- **Subject:** process:photoperiodic_flowering
- **Relationship:** INTERACTS_WITH
- **Object:** process:vernalization_and_autonomous_pathways
- **Qualifiers:** integration=multiple_pathways_converge_on_FT_and_flowering_time
- **Evidence:** direct-experimental
- **Source:** flowering integration literature
- **Confidence:** high

## Applied relevance

### R-photo-16
- **Subject:** trait:photoperiod_genes
- **Relationship:** USED_FOR
- **Object:** use:crop_breeding_for_latitude_adaptation
- **Qualifiers:** examples=soybean_maturity_groups,_wheat_vernalization,_rice_varieties
- **Evidence:** direct-experimental + observational
- **Source:** crop breeding literature
- **Confidence:** high

## Linked corpus documents

- `09_plant_development_and_reproduction/flowering` — flowering pathways
- `07_plant_physiology/photoperiod` — light signaling and circadian clock
- `08_plant_genetics_and_genomics/` — gene regulatory networks
- `arabidopsis_flowering_time.md`, `vernalization_epigenetics.md` (this folder)
