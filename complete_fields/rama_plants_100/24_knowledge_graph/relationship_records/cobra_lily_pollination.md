---
title: Relationship Records — Cobra Lily (*Arisaema*) Pollination by Flies
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: cobra_lily_pollination
biological_scale: organismal
document_type: dataset
evidence_type: observational
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/cobra_lily_pollination.md
---

# Cobra Lily Pollination: Deceptive Fly Pollination in Araceae

This cluster records the pollination biology of the cobra lily (*Arisaema* spp., Araceae, order Alismatales, APG IV) — a genus of ~150–200 species (estimates vary) famous for deceptive pollination of fungus gnats and other small flies, plus striking sex-switching (environmentally labile sex expression). Araceae also includes *Arum*, *Philodendron*, *Monstera*, and the iconic *Amorphophallus titanum* (corpse flower).

## Taxonomy and floral structure

### R-cobra-01
- **Subject:** taxon:Arisaema
- **Relationship:** BELONGS_TO
- **Object:** taxon:Araceae
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-cobra-02
- **Subject:** taxon:Araceae
- **Relationship:** BELONGS_TO
- **Object:** order:Alismatales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-cobra-03
- **Subject:** taxon:Arisaema
- **Relationship:** HAS_TRAIT
- **Object:** trait:spathes_and_spadix_inflorescence
- **Qualifiers:** structure=modified_spathe_enclosing_spadix; trap_like_morphology_in_some_species
- **Evidence:** observational
- **Source:** Araceae morphology literature; corpus `06_plant_anatomy_and_morphology`
- **Confidence:** high

## Pollination biology

### R-cobra-04
- **Subject:** taxon:Arisaema
- **Relationship:** POLLINATED_BY
- **Object:** fauna:small_flies (fungus gnats, midges — Sciaridae, Mycetophilidae)
- **Qualifiers:** syndrome=deceptive_pollination; reward=none_or_minimal; attractant=fungal_mimicry_scent_and_moisture
- **Evidence:** observational + experimental
- **Source:** Arisaema pollination literature
- **Confidence:** high

### R-cobra-05
- **Subject:** structure:spathe_and_spadix
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:temporary_fly_retention
- **Qualifiers:** mechanism=flies_enter_below_spathe_lip, trapped_temporarily, released_after_pollen_transfer
- **Evidence:** direct-experimental
- **Source:** pollination behavior literature
- **Confidence:** high

### R-cobra-06
- **Subject:** taxon:Arisaema
- **Relationship:** HAS_TRAIT
- **Object:** trait:environmentally_labile_sex
- **Qualifiers:** pattern=individuals_can_switch_sex_across_years; factors=resource_status_and_environment
- **Evidence:** direct-experimental (long-term demographic studies, e.g., Bierzychudek)
- **Source:** Arisaema sex-switching literature
- **Confidence:** high
- **Notes:** One of the clearest examples of sequential hermaphroditism/environmentally labile sex in plants.

### R-cobra-07
- **Subject:** taxon:Arisaema
- **Relationship:** HAS_TRAIT
- **Object:** trait:thermogenesis
- **Qualifiers:** note=some_Araceae_(incl._Amorphophallus)_show_floral_thermogenesis; Arisaema_thermogenesis_weaker_or_absent
- **Evidence:** direct-experimental
- **Source:** thermogenesis literature; corpus `07_plant_physiology`
- **Confidence:** medium

## Reproduction and ecology

### R-cobra-08
- **Subject:** taxon:Arisaema
- **Relationship:** DISPERSED_BY
- **Object:** fauna:birds_and_mammals (frugivores)
- **Qualifiers:** fruit=bunch_of_red_berries; seed=starch-rich_elaiosome-like_appendages_in_some_species
- **Evidence:** observational
- **Source:** Arisaema ecology literature
- **Confidence:** medium

### R-cobra-09
- **Subject:** taxon:Arisaema
- **Relationship:** GROWS_IN
- **Object:** habitat:temperate_and_tropical_deciduous_forests_monsoon_regions
- **Qualifiers:** range=East_Asia_and_North_America_mainly; moist_rich_woodlands
- **Evidence:** observational
- **Source:** POWO distribution
- **Confidence:** high

### R-cobra-10
- **Subject:** taxon:Arisaema
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:ericoid_or_AM_mycorrhizal_fungi
- **Qualifiers:** note=mycorrhizal_association_varies_by_species_and_habitat; many_grow_in_rich_deciduous_litter
- **Evidence:** observational
- **Source:** mycorrhiza literature
- **Confidence:** medium

### R-cobra-11
- **Subject:** taxon:Arisaema
- **Relationship:** USED_FOR
- **Object:** use:traditional_food (corms/starch in East Asia)
- **Qualifiers:** evidence_level=traditional_use; caution=oxalate_and_other_irritants; proper_processing_required
- **Evidence:** ethnobotanical
- **Source:** `16_ethnobotany/` food plants
- **Confidence:** medium
- **Notes:** Traditional food use documented in China/Korea; contains calcium oxalate raphides requiring processing — do not present as simply "edible".

## Related Araceae highlights

### R-cobra-12
- **Subject:** taxon:Amorphophallus titanum
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:floral_thermogenesis
- **Qualifiers:** function=volatile_amino_acid_ammonia-like_odor_attracts_carrion_flies; temperature_rise_up_to_~30°C+_above_ambient_reported
- **Evidence:** direct-experimental
- **Source:** thermogenesis literature; corpus `07_plant_physiology` thermogenic flowers
- **Confidence:** high
- **Notes:** Corpse flower thermogenesis is well documented; exact temperature elevations vary by study.

### R-cobra-13
- **Subject:** taxon:Araceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:calcium_oxalate_crystals
- **Qualifiers:** structure=raphide_idioblasts; function=defense_against_herbivory
- **Evidence:** direct-experimental
- **Source:** crystal literature; corpus `12_plant_biochemistry`
- **Confidence:** high

## Linked corpus documents

- `03_plant_diversity/` — Araceae and monocot diversity
- `09_plant_development_and_reproduction/` — inflorescence development, sex expression
- `10_plant_ecology/` — deceptive pollination
- `16_ethnobotany/` — traditional food uses
