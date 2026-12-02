---
title: Relationship Records — Bromeliad Tank Plants and Phytotelmata
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: bromeliad_tank_nutrient
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/bromeliad_tank_nutrient.md
---

# Bromeliad Tank Plants and Phytotelmata

This cluster records the relationships of tank-forming bromeliads (Bromeliaceae, order Poales, APG IV) — species whose overlapping leaf bases form water-holding "tanks" (phytotelmata) that host complex microecosystems and supplement plant nutrition. Tank bromeliads include many *Aechmea*, *Neoregelia*, *Billbergia*, *Tillandsia*, and relatives, concentrated in the Neotropics.

## Morphology and development

### R-brom-01
- **Subject:** taxon:Bromeliaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Poales
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-brom-02
- **Subject:** taxon:tank_bromeliads (e.g., *Aechmea*, *Neoregelia*, *Billbergia*, *Vriesea*)
- **Relationship:** HAS_TRAIT
- **Object:** trait:phytotelm (tank) formation
- **Qualifiers:** structure=overlapping_leaf_bases_form_water_holding_cup; contents=rainwater+detritus+microbes
- **Evidence:** observational
- **Source:** bromeliad morphology literature; corpus `11_plant_adaptations/epiphytes`
- **Confidence:** high

### R-brom-03
- **Subject:** structure:tank_bromeliad_phytotelm
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:rainwater_capture_and_detention
- **Qualifiers:** function=drought_buffer_and_microhabitat; tank_capacity_varies_by_species
- **Evidence:** observational
- **Source:** bromeliad ecology literature
- **Confidence:** high

## Nutrient acquisition

### R-brom-04
- **Subject:** taxon:tank_bromeliads
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:nutrient_uptake_from_tank_detritus
- **Qualifiers:** mechanism=roots_absorb_dissolved_nutrients_from_decomposing_organic_matter_in_tank; foliar_uptake_also_documented
- **Evidence:** direct-experimental (isotope labeling, nutrient analyses)
- **Source:** bromeliad nutrition literature (e.g., Carrias et al.)
- **Confidence:** high

### R-brom-05
- **Subject:** taxon:tank_bromeliads
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:tank_microbiome (bacteria, fungi, protozoa)
- **Qualifiers:** interaction_type=commensal_or_mutualistic_processing_of_detritus
- **Evidence:** observational + molecular
- **Source:** phytotelm microbiome literature
- **Confidence:** high

### R-brom-06
- **Subject:** taxon:tank_bromeliads
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:tank_infauna (mosquito larvae, midge larvae, copepods, small_insects)
- **Qualifiers:** interaction_type=commensal_or_predatory; some_are_predators_of_plant_pollinators_or_herbivores
- **Evidence:** observational
- **Source:** phytotelm ecology literature
- **Confidence:** high

### R-brom-07
- **Subject:** process:detrital_processing
- **Relationship:** REGULATES
- **Object:** trait:plant_nutrient_status
- **Qualifiers:** direction=positive; mechanism=microbial_decomposition_mineralization_released_to_roots
- **Evidence:** direct-experimental
- **Source:** bromeliad nutrient literature
- **Confidence:** high

## Epiphytism and distribution

### R-brom-08
- **Subject:** taxon:tank_bromeliads
- **Relationship:** GROWS_IN
- **Object:** habitat:neotropical_forests (epiphytic and terrestrial)
- **Qualifiers:** centers=Andean_cloud_forests_and_lowland_tropics; some_terrestrial_on_soils
- **Evidence:** observational
- **Source:** POWO distribution; corpus `18_plant_geography`
- **Confidence:** high

### R-brom-09
- **Subject:** taxon:Bromeliaceae
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:AM_or_ericoid-like_mycorrhizal_associates (variable)
- **Qualifiers:** note=mycorrhizal_status_varies; epiphytes_may_use_different_fungal_partners
- **Evidence:** observational
- **Source:** mycorrhiza literature
- **Confidence:** medium

## Ecological role

### R-brom-10
- **Subject:** taxon:tank_bromeliads
- **Relationship:** PROVIDES_HABITAT_FOR
- **Object:** fauna:phytotelm_communities (insects, amphibian_larvae, small_crustaceans)
- **Qualifiers:** function=microhabitat_and_breeding_site; some_species_use_tanks_as_oviposition_sites
- **Evidence:** observational
- **Source:** phytotelm ecology literature
- **Confidence:** high
- **Notes:** Tank bromeliads are "ecosystem engineers" of the canopy — each tank hosts a distinct aquatic microcosm.

### R-brom-11
- **Subject:** taxon:tank_bromeliads
- **Relationship:** HAS_TRAIT
- **Object:** trait:CAM_photosynthesis (many epiphytic species)
- **Qualifiers:** prevalence=common_in_epiphytic_bromeliads; function=water_conservation_in_exposed_canopy
- **Evidence:** direct-experimental
- **Source:** CAM literature; corpus `07_plant_physiology/CAM`
- **Confidence:** high

### R-brom-12
- **Subject:** taxon:Bromeliaceae
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hummingbirds_and_insects
- **Qualifiers:** syndromes=ornithophilous_in_some_genera_bird_pollinated_bromeliads; entomophilous_others
- **Evidence:** observational
- **Source:** bromeliad pollination literature
- **Confidence:** medium

## Applied uses

### R-brom-13
- **Subject:** taxon:Bromeliaceae
- **Relationship:** USED_FOR
- **Object:** use:ornamental (tropical horticulture, indoor plants like *Tillandsia*, *Guzmania*)
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** horticulture literature
- **Confidence:** high

### R-brom-14
- **Subject:** taxon:Bromeliaceae
- **Relationship:** USED_FOR
- **Object:** use:fiber (pina fiber from *Ananas comosus* leaves; piña cloth tradition)
- **Qualifiers:** evidence_level=established_agronomic; also_food_from_pineapple_fruit
- **Evidence:** observational
- **Source:** fiber and food literature
- **Confidence:** high

## Linked corpus documents

- `11_plant_adaptations/` — epiphytes, CAM photosynthesis
- `10_plant_ecology/` — canopy ecology, microecosystems
- `12_plant_biochemistry/` — bromelain enzyme, secondary metabolites
- `18_plant_geography/` — Neotropical flora
- `07_plant_physiology/CAM` — CAM pathway
