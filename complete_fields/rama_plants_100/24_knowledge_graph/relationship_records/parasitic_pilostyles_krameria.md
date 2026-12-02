---
title: Relationship Records — Pilostyles and Krameria (Root Parasites)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_pilostyles_krameria
document_type: dataset
evidence_type: comparative
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_pilostyles_krameria.md
---

# Pilostyles and Krameria — Root Parasites with Unusual Biology

This cluster records the relationships of **Pilostyles** (family Apodanthaceae — one of the most reduced angiosperms) and **Krameria** (family Krameriaceae — hemiparasitic shrubs with unique root structure). Both are root parasites with extreme morphological reduction, and both represent convergent evolution of parasitism in different lineages.

## Pilostyles — the most reduced angiosperm

### R-pilostyles-01
- **Subject:** taxon:Pilostyles
- **Relationship:** BELONGS_TO
- **Object:** taxon:Apodanthaceae
- **Qualifiers:** rank=genus; note=endoparasite_of_legume_roots; no_leaves,_stems,_or_roots_visible_above_ground; flowers_emerge_from_host_bark
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016; parasitic plant literature
- **Confidence:** high

### R-pilostyles-02
- **Subject:** taxon:Pilostyles
- **Relationship:** PARASITIZES
- **Object:** taxon:legume_roots (Fabaceae hosts)
- **Qualifiers:** note=endoparasitic_on_roots; haustoria_penetrate_host_xylem; no_photosynthetic_tissue
- **Evidence:** observational
- **Source:** Apodanthaceae biology literature
- **Confidence:** high

### R-pilostyles-03
- **Subject:** taxon:Pilostyles
- **Relationship:** HAS_TRAIT
- **Object:** trait:extreme_reduction
- **Qualifiers:** note=vegetative_body_is_filamentous_inside_host; only_flowers_and_fruits_visible; among_most_reduced_angiosperms_known
- **Evidence:** comparative
- **Source:** parasitic plant evolution literature
- **Confidence:** high

## Krameria — hemiparasitic desert shrubs

### R-krameria-01
- **Subject:** taxon:Krameria
- **Relationship:** BELONGS_TO
- **Object:** taxon:Krameriaceae
- **Qualifiers:** rank=family_monogeneric; approx_species=17; shrubs_of_americas
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-krameria-02
- **Subject:** taxon:Krameria
- **Relationship:** HAS_TRAIT
- **Object:** trait:hemiparasitic_root_system
- **Qualifiers:** note=shrub_with_hausteria_on_roots_of_host_plants; photosynthesizes_but_obtains_water_and_some_nutrients_from_hosts; see `mistletoe_parasitism.md` for_general_hemiparasitism
- **Evidence:** observational
- **Source:** Krameriaceae biology literature
- **Confidence:** high

### R-krameria-03
- **Subject:** taxon:Krameria_parvifolia and relatives
- **Relationship:** PARASITIZES
- **Object:** taxon:desert_shrubs (Prosopis, Acacia, etc.)
- **Qualifiers:** note=parasitizes_roots_of_desert_legumes_and_other_plants; common_in_Southwestern_US_and_Mexico
- **Evidence:** observational
- **Source:** desert ecology literature
- **Confidence:** medium

### R-krameria-04
- **Subject:** taxon:Krameria
- **Relationship:** USED_FOR
- **Object:** use:traditional_medicine (rhatany)
- **Qualifiers:** evidence_level=traditional_use; note=root_bark_used_traditionally_for_tannins_and_medicine; evidence_for_clinical_efficacy_limited
- **Evidence:** traditional-knowledge
- **Source:** ethnobotany literature
- **Confidence:** medium

## Convergent parasitism

### R-paraconv-01
- **Subject:** taxon:Pilostyles and Krameria
- **Relationship:** HAS_TRAIT
- **Object:** trait:independent_parasitism_origins
- **Qualifiers:** note=parasitism_evolved_independently_in_Apodanthaceae_and_Krameriaceae; both_are_root_parasites_but_with_different_morphological_strategies
- **Evidence:** comparative + phylogenomic
- **Source:** parasitic plant phylogeny literature
- **Confidence:** high

### R-paraconv-02
- **Subject:** trait:root_parasitism
- **Relationship:** HAS_TRAIT
- **Object:** trait:haustorial_attachment
- **Qualifiers:** note=both_use_haustoria_to_penetrate_host_roots; haustorium_structure_is_convergent_across_root_parasitic_lineages; see `parasitic_haustorium_evolution.md`
- **Evidence:** comparative
- **Source:** parasitic plant morphology literature
- **Confidence:** high

## Linked corpus documents

- `parasitic_rafflesia_sapria.md` — other extreme parasites
- `parasitic_haustorium_evolution.md` — haustorium evolution
- `parasitic_orebanche_striga.md` — root parasites
- `04_plant_evolution/` — parasitism evolution
