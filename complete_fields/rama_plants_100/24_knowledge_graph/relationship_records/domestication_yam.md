---
title: Relationship Records — Yam Domestication in Africa
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_yam
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_yam.md
---

# Yam Domestication in Africa

This cluster records the relationships of yam domestication — primarily *Dioscorea rotundata* Poir. (white yam) and *D. cayenensis* Lam. (yellow yam), with contributions from *D. alata* L. (water yam) and others — in West Africa. Yams are among the most important tropical tuber crops and retain a major cultural and ritual role, especially in Nigeria, where the country is the world's largest producer.

## Taxonomic placement and progenitors

### R-yam-01
- **Subject:** taxon:Dioscorea
- **Relationship:** BELONGS_TO
- **Object:** taxon:Dioscoreaceae
- **Qualifiers:** rank=genus; approx_species=600-650 (estimates vary); pantropical vine genus
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Dioscoreaceae in Dioscoreales)
- **Confidence:** high

### R-yam-02
- **Subject:** taxon:Dioscoreaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Dioscoreales
- **Qualifiers:** note=monocot order of yams and relatives
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-yam-03
- **Subject:** taxon:Dioscorea_rotundata
- **Relationship:** HAS_TRAIT
- **Object:** trait:polyploid_complex
- **Qualifiers:** note=edible yams form a polyploid complex with diploid/tetraploid/pentaploid members; D. rotundata often tetraploid (4x); species boundaries in complex debated
- **Evidence:** comparative
- **Source:** yam taxonomy literature (Terauchi; Scarcelli et al. 2019)
- **Confidence:** medium
- **Notes:** Polyploid complexes make species delimitation genuinely difficult; recent phylogenomic work re-drawn boundaries.

### R-yam-04
- **Subject:** crop:Dioscorea_rotundata / D. cayenensis complex
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Dioscorea species of West African savanna/forest margin
- **Qualifiers:** domestication_center=West_Africa_(Nigeria-Cameroon region debated); timing=approx_5,000-8,000_years_ago (estimates vary)
- **Evidence:** comparative + archaeological
- **Source:** yam domestication literature (Scarcelli et al.;Cours et al.)
- **Confidence:** medium

## Domestication syndrome and biology

### R-yam-05
- **Subject:** taxon:Dioscorea_rotundata
- **Relationship:** HAS_TRAIT
- **Object:** trait:tuberous_corm_storage_organ
- **Qualifiers:** note=corms (technically tubers in Dioscorea) store starch; vines are herbaceous twining monocots; harvested by digging corms
- **Evidence:** comparative
- **Source:** Dioscorea morphology literature
- **Confidence:** high

### R-yam-06
- **Subject:** taxon:Dioscorea_rotundata
- **Relationship:** HAS_TRAIT
- **Object:** trait:dioecy_and_clonal_propagation
- **Qualifiers:** note=plants are dioecious; propagation=vegetative via corm setts and vine cuttings; sexual reproduction rarely observed in cultivation
- **Evidence:** observational
- **Source:** yam agronomy literature
- **Confidence:** high

### R-yam-07
- **Subject:** taxon:Dioscorea_rotundata (and wild relatives)
- **Relationship:** HAS_TRAIT
- **Object:** trait:alkaloid_and_phenolic_defenses
- **Qualifiers:** compounds=dioscorine and related alkaloids, saponins; wild forms toxic; "bitter" vs "sweet" yam distinction is ethnobotanically important
- **Evidence:** comparative biochemical
- **Source:** yam chemistry literature
- **Confidence:** medium

## Uses and distribution

### R-yam-08
- **Subject:** taxon:Dioscorea_rotundata / D. cayenensis complex
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; products=pounded/pounded yam (fufu-type dishes), boiled, fried; cultural_centrality_in_Nigeria_and_Ghana
- **Evidence:** observational
- **Source:** FAO statistics; ethnobotany literature
- **Confidence:** high

### R-yam-09
- **Subject:** crop:Dioscorea_rotundata complex
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:West_Africa_to_global_tropics
- **Qualifiers:** note=major_production_in_Nigeria,_Ghana,_Côte_d'Ivoire; introduced_to_Caribbean,_Asia,_Pacific_via_colonial_routes
- **Evidence:** historical + observational
- **Source:** crop history literature
- **Confidence:** high

### R-yam-10
- **Subject:** taxon:Dioscorea_alata (water yam)
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=most_widespread_cultivated_yam_globally; less_culturally_restricted_than_West_African_yams
- **Evidence:** observational
- **Source:** yam agronomy literature
- **Confidence:** high

### R-yam-11
- **Subject:** taxon:Dioscorea_rotundata complex
- **Relationship:** THREATENED_BY
- **Object:** process:yam_diseases_and_pests
- **Qualifiers:** pathogens=viruses_(Yam_mosaic_virus,_Yam_blight),_nematodes_(Scutellonema),_storage_rots; impact=major_yield_constraints
- **Evidence:** observational
- **Source:** yam pathology literature
- **Confidence:** high

### R-yam-12
- **Subject:** taxon:Dioscorea_rotundata
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:AM_fungi (arbuscular mycorrhizal fungi)
- **Qualifiers:** association=expected_for_monocot_crops; note=yams_are_heavy_P_ and_K_feeders; mycorrhizal_role_not_well_studied
- **Evidence:** observational
- **Source:** mycorrhiza literature
- **Confidence:** low
- **Notes:** Direct evidence for yam–AM interactions is thinner than for many crops; treat as expectation rather than established finding.

## Linked corpus documents

- `domestication_cassava.md` — tropical tuber crop comparison
- `04_plant_evolution/` — polyploidy, clonal crops
- `25_datasets_and_catalogues/crop_species_catalogue.md`
- `13_plant_pathology/` — crop disease
