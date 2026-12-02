---
title: Relationship Records — Fig–Fig Wasp Pollination Mutualism
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: fig_wasp_pollination
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/fig_wasp_pollination.md
---

# The Fig–Fig Wasp Obligate Mutualism

This cluster records the relationships of the fig–fig wasp (Moraceae, genus *Ficus*; Chalcidoidea wasps, family Agaonidae and relatives) obligate pollination mutualism — one of the most specialized plant–insect interactions known and a textbook example of coevolution. The interaction involves ~750+ *Ficus* species (estimates vary) and roughly a thousand described agaonid wasp species (estimates vary), with most species pairs being roughly one-to-one specialists.

## Taxonomic placement

### R-fig-01
- **Subject:** taxon:Ficus
- **Relationship:** BELONGS_TO
- **Object:** taxon:Moraceae
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Moraceae in Rosales)
- **Confidence:** high

### R-fig-02
- **Subject:** taxon:Moraceae
- **Relationship:** BELONGS_TO
- **Object:** order:Rosales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-fig-03
- **Subject:** taxon:Ficus
- **Relationship:** HAS_TRAIT
- **Object:** trait:specialized_inflorescence (syconium / "fig")
- **Qualifiers:** structure=enclosed_receptacle_with_internal_flowers; development=unique_among_angiosperms
- **Evidence:** observational
- **Source:** fig biology literature; corpus `06_plant_anatomy_and_morphology/reproductive_structures`
- **Confidence:** high

## Pollination mechanics

### R-fig-04
- **Subject:** taxon:Ficus
- **Relationship:** POLLINATED_BY
- **Object:** fauna:agaonid_wasps (family Agaonidae, Chalcidoidea)
- **Qualifiers:** specificity=highly_specialized_one_to_one_or_few_to_few; mechanism=wasp_enters_via_ostiole_carries_pollen
- **Evidence:** direct-experimental (field + lab)
- **Source:** fig wasp literature (Weiblen et al.; Kjellberg et al.)
- **Confidence:** high

### R-fig-05
- **Subject:** structure:syconium (fig)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:enclosed_pollination_system
- **Qualifiers:** components=ostiole_entry, internal_florets, wasp_larvae_develop_on_ovules
- **Evidence:** direct-experimental
- **Source:** fig development literature
- **Confidence:** high

### R-fig-06
- **Subject:** fauna:agaonid_wasps
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:active_pollination
- **Qualifiers:** behavior=collects_and_deposits_pollen_deliberately; unusual_among_insects
- **Evidence:** direct-experimental
- **Source:** fig wasp behavior literature
- **Confidence:** high
- **Notes:** Fig wasps actively collect pollen before entering receptive figs — "active pollination" analogous to farming.

### R-fig-07
- **Subject:** fauna:agaonid_wasps
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:oviposition_in_fig_ovules
- **Qualifiers:** outcome=wasp_larvae_develop_as_parasitoids_or_commensals_of_ovules; fig_seeds_produced_from_non-parasitized_ovules
- **Evidence:** direct-experimental
- **Source:** fig-ovule interaction literature
- **Confidence:** high

### R-fig-08
- **Subject:** taxon:Ficus
- **Relationship:** PRODUCES
- **Object:** product:fig_fruit (multiple drupelets on syconium wall)
- **Evidence:** observational
- **Source:** fig morphology literature
- **Confidence:** high

## Mutualism economics and specificity

### R-fig-09
- **Subject:** taxon:Ficus
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; products=fresh_dried_processed; major_crops=common_fig_F._carica_and_tropical_species
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

### R-fig-10
- **Subject:** taxon:Ficus
- **Relationship:** USED_FOR
- **Object:** use:ecological (keystone resource)
- **Qualifiers:** mechanism=asynchronous_fruiting_provides_year_round_food; importance=critical_for_tropical_forest_frugivores
- **Evidence:** observational (long-term phenology studies)
- **Source:** tropical ecology literature (e.g., terborgh/wing studies)
- **Confidence:** high
- **Notes:** Ficus is a classic "keystone resource" genus in tropical forests — figs fruit asynchronously and sustain frugivores in lean seasons.

### R-fig-11
- **Subject:** taxon:Ficus (species-level specificity)
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:agaonid_wasps
- **Qualifiers:** network_structure=highly_modular_one_wasp_per_fig_species_typical; exceptions=some_wasps_pollinate_multiple_figs
- **Evidence:** observational (network analyses)
- **Source:** mutualism network literature
- **Confidence:** high

### R-fig-12
- **Subject:** fauna:agaonid_wasps
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:short_lifecycle_adapted_to_fig_phenology
- **Qualifiers:** lifespan=hours_to_days; synchronization=wasp_emergence_matches_fig_receptivity
- **Evidence:** direct-experimental
- **Source:** fig wasp biology literature
- **Confidence:** high

## Dispersal and broader ecology

### R-fig-13
- **Subject:** taxon:Ficus
- **Relationship:** DISPERSED_BY
- **Object:** fauna:birds_mammals (frugivores)
- **Qualifiers:** note=many_figs_epiphyte_or_strangler_life_forms; seeds_pass_through_gut_viable
- **Evidence:** observational
- **Source:** frugivory literature
- **Confidence:** high

### R-fig-14
- **Subject:** taxon:Ficus
- **Relationship:** HAS_TRAIT
- **Object:** trait:growth_forms
- **Qualifiers:** types=tree_shrub_liana_epiphyte_strangler_fig; hemiepiphyte_life_cycle
- **Evidence:** observational
- **Source:** fig biology literature
- **Confidence:** high

### R-fig-15
- **Subject:** taxon:Ficus
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:AM_fungi
- **Qualifiers:** typical_of=tropical_forest_species; note=epiphytes_may_use_different_fungal_associates
- **Evidence:** observational
- **Source:** mycorrhiza literature
- **Confidence:** medium

## Conservation and applied notes

### R-fig-16
- **Subject:** taxon:Ficus carica (common fig)
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild_Ficus populations (Western Asia / Middle East)
- **Evidence:** historical + comparative
- **Source:** crop history literature; `crop_species_catalogue.md`
- **Confidence:** medium
- **Notes:** Fig domestication history is complex; wild progenitor ranges in Western Asia; timing debated (Neolithic onward).

### R-fig-17
- **Subject:** taxon:Ficus
- **Relationship:** USED_FOR
- **Object:** use:traditional_medicine (latex, leaves in various traditions)
- **Qualifiers:** evidence_level=traditional_use; note=latex_contains_proteolytic_enzymes_used_topically_in_some_traditions
- **Evidence:** ethnobotanical
- **Source:** `16_ethnobotany/` medicinal plants
- **Confidence:** medium
- **Notes:** Traditional use documented; clinical evidence not established — do not conflate evidence levels.

## Linked corpus documents

- `10_plant_ecology/` — mutualism, keystone species
- `04_plant_evolution/` — coevolution, specialization
- `06_plant_anatomy_and_morphology/` — inflorescence and syconium development
- `14_agricultural_botany/` — fig cultivation
- `17_conservation/` — keystone species protection
