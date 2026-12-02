---
title: Relationship Records — Sunflower (*Helianthus annuus*) Domestication and Use
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: sunflower_asteraceae
biological_scale: organismal
document_type: dataset
evidence_type: mixed
confidence: medium
last_reviewed: 2026-11-30
sources: POWO; APG IV 2016; USDA FAS crop data; narrative corpus 14_agricultural_botany, 21_species_profiles
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/sunflower_asteraceae.md
---

# Sunflower: Domestication, Taxonomy, and Economic Use

This cluster records the graph assertions surrounding *Helianthus annuus* L. — its placement in Asteraceae, domestication from wild North American populations, the C4-like achene and oil traits, and its global crop status. All taxonomic placements follow POWO (accessed 2026-11) and APG IV.

## Taxonomic placement

### R-sunflower-01
- **Subject:** taxon:Helianthus_annuus
- **Relationship:** BELONGS_TO
- **Object:** taxon:Helianthus (genus)
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-sunflower-02
- **Subject:** taxon:Helianthus_annuus
- **Relationship:** BELONGS_TO
- **Object:** taxon:Asteraceae (family)
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Asteraceae in order Asterales)
- **Confidence:** high

### R-sunflower-03
- **Subject:** taxon:Asteraceae
- **Relationship:** BELONGS_TO
- **Object:** order:Asterales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high
- **Notes:** Asteraceae is among the two or three largest angiosperm families; species estimates range roughly 32,000–36,000 — treat counts as approximate.

## Domestication

### R-sunflower-04
- **Subject:** crop:Helianthus_annuus_oilseed
- **Relationship:** DOMESTICATED_FROM
- **Object:** taxon:Helianthus_annuus (wild populations)
- **Qualifiers:** origin_place=central_North_America; multiple_independent_centers=debated
- **Evidence:** comparative (archaeological + genetic)
- **Source:** narrative corpus 04_plant_evolution; sunflower domestication literature (Harter et al. 2004, *Genetic Resources and Crop Evolution*)
- **Confidence:** medium
- **Notes:** Archaeological evidence suggests possible multiple domestication events across western North America; single-origin vs. multiple-origin remains debated in the literature.

### R-sunflower-05
- **Subject:** crop:Helianthus_annuus_oilseed
- **Relationship:** CULTIVATED_AS
- **Object:** use:oilseed_crop
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** USDA FAS; FAO crop statistics
- **Confidence:** high

## Morphology and physiology

### R-sunflower-06
- **Subject:** taxon:Helianthus_annuus
- **Relationship:** HAS_TRAIT
- **Object:** trait:photosynthesis_type
- **Qualifiers:** value=C3
- **Evidence:** direct-experimental
- **Source:** standard plant physiology texts (see `07_plant_physiology/photosynthesis_overview.md`)
- **Confidence:** high

### R-sunflower-07
- **Subject:** taxon:Helianthus_annuus
- **Relationship:** HAS_TRAIT
- **Object:** trait:growth_form
- **Qualifiers:** value=annual_herb; height=1–3 m (approx.)
- **Evidence:** observational
- **Source:** POWO morphology; crop descriptions
- **Confidence:** high

### R-sunflower-08
- **Subject:** structure:achene (sunflower seed)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:oil_biosynthesis
- **Qualifiers:** oil_content=35–50% of achene mass (varies by cultivar); high_oleic_cultivars=up_to_~80%
- **Evidence:** direct-experimental
- **Source:** crop physiology literature; trait_glossary_dataset.md
- **Confidence:** high

### R-sunflower-09
- **Subject:** taxon:Helianthus_annuus
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_cultivation
- **Qualifiers:** status=introduced_cultivated; native_range=North_America
- **Evidence:** observational
- **Source:** POWO distribution; USDA FAS
- **Confidence:** high

## Economic uses

### R-sunflower-10
- **Subject:** taxon:Helianthus_annuus
- **Relationship:** PRODUCES
- **Object:** product:sunflower_oil
- **Evidence:** observational
- **Source:** USDA FAS oilseed statistics
- **Confidence:** high

### R-sunflower-11
- **Subject:** product:sunflower_oil
- **Relationship:** USED_FOR
- **Object:** use:food (cooking oil, margarine)
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** FAO/industry data
- **Confidence:** high

### R-sunflower-12
- **Subject:** product:sunflower_oil
- **Relationship:** USED_FOR
- **Object:** use:industrial (biodiesel feedstock, oleochemicals)
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** bioenergy literature
- **Confidence:** high
- **Notes:** Sunflower oil is a minor but growing biodiesel feedstock; volumes vary by region and policy.

### R-sunflower-13
- **Subject:** taxon:Helianthus_annuus
- **Relationship:** USED_FOR
- **Object:** use:ornamental (garden, cut flower)
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** horticulture literature
- **Confidence:** high

### R-sunflower-14
- **Subject:** structure:achene (sunflower seed)
- **Relationship:** USED_FOR
- **Object:** use:food (confection, snack, birdseed)
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** crop statistics
- **Confidence:** high

## Phytoremediation and other recorded uses

### R-sunflower-15
- **Subject:** taxon:Helianthus_annuus
- **Relationship:** USED_FOR
- **Object:** use:phytoremediation_candidate
- **Qualifiers:** evidence_level=preclinical; mechanism=metal_accumulation_in_tissues
- **Evidence:** direct-experimental (greenhouse/field trials)
- **Source:** environmental botany literature; see `16_ethnobotany` and remediation reviews
- **Confidence:** medium
- **Notes:** Metal uptake is well documented experimentally; field-scale efficacy is variable and context-dependent — do NOT assert as proven remediation technology.

## Linked corpus documents

- `21_species_profiles/` (sunflower species profile, where present)
- `14_agricultural_botany/` — oilseed crops
- `16_ethnobotany/` — traditional uses (e.g., dye from petals, traditional medicine — evidence level traditional only)
- `25_datasets_and_catalogues/crop_species_catalogue.md` — crop entry
