---
title: Relationship Records — Banana and Plantain Domestication
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_banana_plantain
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_banana_plantain.md
---

# Banana and Plantain Domestication in Southeast Asia

This cluster records the relationships of banana and plantain domestication — the hybrid origins of *Musa acuminata* × *M. balbisiana* (commonly cited as *Musa* × *paradisiaca* L.) in Southeast Asia/New Guinea, the clonal triploid propagation that made edible bananas possible, and the spread of bananas through Austronesian expansion to Africa, the Indian Ocean, and the Americas.

## Taxonomic placement

### R-banana-01
- **Subject:** taxon:Musa
- **Relationship:** BELONGS_TO
- **Object:** taxon:Musaceae
- **Qualifiers:** rank=genus; approx_species=60-70 (estimates vary); includes wild diploid species and cultivated hybrids
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-banana-02
- **Subject:** taxon:Musaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Zingiberales
- **Qualifiers:** note=ginger order; includes bananas, heliconias, gingers, costus
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-banana-03
- **Subject:** taxon:Musa_acuminata
- **Relationship:** HAS_SYNONYM
- **Object:** genome group A contributor; wild diploid progenitor
- **Qualifiers:** note=one of two wild progenitors of most cultivated bananas; A genome
- **Evidence:** comparative
- **Source:** banana phylogenomics literature (Perrier et al. 2011; Denoeud et al. 2012)
- **Confidence:** high

### R-banana-04
- **Subject:** taxon:Musa_balbisiana
- **Relationship:** HAS_TRAIT
- **Object:** trait:genome_group_B
- **Qualifiers:** note=second major progenitor; contributes B genome to most edible hybrids; more cold- and disease-tolerant than A
- **Evidence:** comparative
- **Source:** banana phylogenomics literature
- **Confidence:** high

## Domestication syndrome

### R-banana-05
- **Subject:** crop:Musa × paradisiaca (banana/plantain)
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Musa acuminata × M. balbisiana hybridization
- **Qualifiers:** domestication_center=Southeast_Asia_(New_Guinea_to_Indochina); timing=approx_7,000-10,000_years_ago; propagated_by_vegetative_suckers
- **Evidence:** comparative + archaeological
- **Source:** banana domestication literature (Perrier et al. 2011; Leven et al.)
- **Confidence:** high

### R-banana-06
- **Subject:** taxon:Musa × paradisiaca
- **Relationship:** HAS_TRAIT
- **Object:** trait:triploid_clonal_propagation
- **Qualifiers:** mechanism=triploid (AAA, ABB, AAB, etc.) clones are male- and female-sterile → parthenocarpy; propagation=suckers_and_rhizomes; consequence=each_landrace_is_a_clonal_lineage
- **Evidence:** comparative
- **Source:** banana agronomy literature
- **Confidence:** high

### R-banana-07
- **Subject:** taxon:Musa × paradisiaca
- **Relationship:** HAS_TRAIT
- **Object:** trait:parthenocarpy_and_seedlessness
- **Qualifiers:** note=edible bananas produce no seeds; wild diploid bananas have hard seeds and require pollination; humans selected for seedless fruit
- **Evidence:** comparative
- **Source:** banana domestication literature
- **Confidence:** high

### R-banana-08
- **Subject:** taxon:Musa × paradisiaca
- **Relationship:** HAS_TRAIT
- **Object:** trait:starchy_vs_sweet_pulp_divergence
- **Qualifiers:** starchy_cooking_types=plantains (ABB mostly); sweet_dessert_types=bananas (AAA mostly); same species complex, different culinary selection
- **Evidence:** comparative + ethnobotanical
- **Source:** banana classification literature (INIBAP)
- **Confidence:** high

## Dispersal and uses

### R-banana-09
- **Subject:** crop:Musa × paradisiaca
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_tropics
- **Qualifiers:** note=carried_by_Austronesian_expansion_(SE_Asia→Pacific_islands→Madagascar→Africa→Americas); introduced_to_Americas_via_colonial_routes
- **Evidence:** historical
- **Source:** Austronesian dispersal literature; crop history
- **Confidence:** high

### R-banana-10
- **Subject:** taxon:Musa × paradisiaca
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=staple_for_hundreds_of_millions; global_production_on_order_of_~150_million_tonnes_fruit_yr⁻¹ (approx, FAO)
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-banana-11
- **Subject:** taxon:Musa textilis (abacá)
- **Relationship:** USED_FOR
- **Object:** use:fiber
- **Qualifiers:** evidence_level=established_agronomic; note=strong Manila hemp fiber; wild/escaped relative used for fiber, not fruit
- **Evidence:** observational
- **Source:** fiber crop literature
- **Confidence:** high

### R-banana-12
- **Subject:** taxon:Musa × paradisiaca (wild diploid forms)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:nectar_bats
- **Qualifiers:** note=cultivated triploids are largely parthenocarpic; wild diploids visited by bats; see `bat_pollination_agave_columnar_cacti.md` for chiropterophily traits
- **Evidence:** observational
- **Source:** banana pollination literature
- **Confidence:** medium

### R-banana-13
- **Subject:** taxon:Musa × paradisiaca
- **Relationship:** THREATENED_BY
- **Object:** process:banana_diseases
- **Qualifiers:** pathogens=Fusarium_wilt_TR4_(Fusarium_odoratissimum),_black_sigatoka,_(Mycosphaerella_fijiensis),_banana_bunchy_top_virus_(BBTV); impact=monoculture_vulnerability_due_to_clonal_propagation
- **Evidence:** observational
- **Source:** banana pathology literature
- **Confidence:** high

## Linked corpus documents

- `domestication_cassava.md` — another clonal root/staple crop
- `coevolution_pollinator_syndrome.md` — chiropterophily traits
- `25_datasets_and_catalogues/crop_species_catalogue.md`
- `04_plant_evolution/` — clonal crops, hybrid speciation
