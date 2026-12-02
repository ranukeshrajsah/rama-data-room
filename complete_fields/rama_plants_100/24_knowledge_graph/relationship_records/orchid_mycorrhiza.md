---
title: Relationship Records — Orchid Mycorrhiza and the Mycoheterotrophic Syndrome
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: orchid_mycorrhiza
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/orchid_mycorrhiza.md
---

# Orchid Mycorrhizal Symbiosis and Mixotrophy

This cluster records the relationships defining the orchid (Orchidaceae, order Asparagales, APG IV) symbiosis with fungi — both the mycorrhizal association that supports photosynthetic orchids and the extreme mycoheterotrophy of achlorophyllous species that obtain all carbon from fungi. Orchidaceae is among the largest angiosperm families (roughly 700+ genera and 25,000–30,000 species, estimates vary by authority) and displays the most structurally diverse mycorrhizal interactions of any plant family.

## Symbiont identity and function

### R-orchid-01
- **Subject:** taxon:Orchidaceae
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:orchid_mycorrhizal_fungi (mostly basidiomycetes: Ceratobasidium, Tulasnella, Sebacina, Russulaceae, Thelephoraceae)
- **Qualifiers:** specificity=low_to_moderate_for_green_species; pelotons=intracellular_coils
- **Evidence:** observational + molecular barcoding
- **Source:** orchid mycorrhiza literature; corpus `10_plant_ecology/microbiome`
- **Confidence:** high

### R-orchid-02
- **Subject:** structure:peloton
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:intracellular_carbon_and_nutrient_transfer
- **Qualifiers:** anatomy=fungal_coils_within_cortical_cells; digestion=by_host
- **Evidence:** direct-experimental (histology)
- **Source:** orchid anatomy literature
- **Confidence:** high

### R-orchid-03
- **Subject:** microbe:orchid_mycorrhizal_fungi
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:seed_germination_support
- **Qualifiers:** mechanism=orchids_are_mycotrophic_at_protocorm_stage; seeds_lack_endosperm
- **Evidence:** direct-experimental
- **Source:** orchid propagation literature
- **Confidence:** high
- **Notes:** Orchid seeds are dust-like and endosperm-free; in nature virtually all germination requires fungal carbon — a defining ecological trait.

### R-orchid-04
- **Subject:** taxon:Orchidaceae (seedlings/protocorms)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:initial_mycoheterotrophy
- **Qualifiers:** duration=until_photosynthetic_competence; carbon_source=fungus
- **Evidence:** direct-experimental + isotopic
- **Source:** seedling physiology literature
- **Confidence:** high

## Mycoheterotrophy spectrum

### R-orchid-05
- **Subject:** taxon:mycoheterotrophic_orchids (e.g., *Corallorhiza*, *Neottia*, *Epipogium*, many *Goodyera* allies)
- **Relationship:** HAS_TRAIT
- **Object:** trait:achlorophyllous_mycoheterotrophy
- **Qualifiers:** carbon_source=fungal; often_parasitic_on_ECM_networks; classification=full_or_partial_mixotrophy
- **Evidence:** direct-experimental (13C labeling, isotopes)
- **Source:** mycoheterotrophy literature (Selosse et al.)
- **Confidence:** high

### R-orchid-06
- **Subject:** taxon:partial_mycoheterotrophs (green orchids retaining some photosynthesis)
- **Relationship:** HAS_TRAIT
- **Object:** trait:mixotrophy
- **Qualifiers:** carbon_sources=photosynthesis_plus_fungus; context=low_light_forest_understory
- **Evidence:** direct-experimental (isotopic + gas exchange)
- **Source:** mixotrophy literature
- **Confidence:** high
- **Notes:** Mixotrophy is now recognized as widespread among forest orchids and possibly other plant groups — the green/brown dichotomy is a simplification.

### R-orchid-07
- **Subject:** microbe:ECM_fungi (e.g., Russulaceae, Thelephoraceae)
- **Relationship:** INTERACTS_WITH
- **Object:** taxon:mycoheterotrophic_orchids
- **Qualifiers:** interaction_type=carbon_parasitism (orchid taps ECM carbon network)
- **Evidence:** direct-experimental (carbon tracing)
- **Source:** mycoheterotrophy literature
- **Confidence:** high

### R-orchid-08
- **Subject:** taxon:Orchidaceae
- **Relationship:** GROWS_IN
- **Object:** habitat:epiphytic_canopy / terrestrial_forest_floor / lithophytic_rocks
- **Qualifiers:** growth_forms=epiphyte_dominant_in_tropics; terrestrial_in_temp_boreal
- **Evidence:** observational
- **Source:** POWO ecology; corpus `11_plant_adaptations/epiphytes`
- **Confidence:** high

## Reproduction and pollination (selected edges)

### R-orchid-09
- **Subject:** taxon:Orchidaceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:deceptive_pollination
- **Qualifiers:** types=food_deception, sexual_deception, brood_site; reward_absent_in_many_species
- **Evidence:** observational + experimental
- **Source:** pollination biology literature; corpus `09_plant_development_and_reproduction`
- **Confidence:** high

### R-orchid-10
- **Subject:** taxon:Orchidaceae
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hymenoptera (bees, wasps), lepidoptera (moths), diptera, birds (rare)
- **Qualifiers:** syndrome=often_highly_specialized_one_to_one_or_few_to_few
- **Evidence:** observational
- **Source:** orchid pollination literature
- **Confidence:** high
- **Notes:** Pollinator specificity varies enormously; many species are generalists, some are extremely specialized (e.g., *Angraecum sesquipedale*–hawkmoth coevolution example).

### R-orchid-11
- **Subject:** taxon:Orchidaceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:pseudobulb
- **Qualifiers:** function=water_and_carbohydrate_storage; typical_of_epiphytic_species
- **Evidence:** observational
- **Source:** orchid morphology literature
- **Confidence:** high

## Conservation-relevant edges

### R-orchid-12
- **Subject:** taxon:Orchidaceae
- **Relationship:** THREATENED_BY
- **Object:** use:illegal_wild_collection + habitat:habitat_loss
- **Qualifiers:** impact=population_declines; trade=large_international_orchid_trade
- **Evidence:** observational (CITES-listed family)
- **Source:** CITES appendices; conservation literature; `17_conservation`
- **Confidence:** high

### R-orchid-13
- **Subject:** taxon:Orchidaceae
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:orchid_mycorrhizal_fungi
- **Qualifiers:** conservation_dependency=ex_situ_propagation_requires_symbiont_or_artificial_media
- **Evidence:** observational
- **Source:** orchid conservation literature
- **Confidence:** high

## Linked corpus documents

- `10_plant_ecology/microbiome` — fungal symbioses
- `11_plant_adaptations/` — mycoheterotrophy, epiphytism
- `03_plant_diversity/` — Orchidaceae diversity profile
- `17_conservation/` — orchid trade and CITES
