---
title: "Relationship Records — Parasitic Plants: Orobanche and Striga"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_orebanche_striga.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_orebanche_striga
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Parasitic Plants: Orobanche and Striga

This cluster records the relationships of two major genera of holoparasitic root parasites in the family Orobanchaceae: **broomrapes** (*Orobanche* spp.) and **witchweeds** (*Striga* spp.). *Striga hermonthica* (Giant Striga) is one of the most economically devastating plant parasites in Africa, causing billions of dollars in crop losses annually. Both genera are obligate holoparasites that connect to host roots via haustoria and depend entirely on host resources.

## Taxonomic placement

### R-parasite-01
- **Subject:** taxon:Orobanche
- **Relationship:** BELONGS_TO
- **Object:** taxon:Orobanchaceae
- **Qualifiers:** rank=genus; note=~100-200_species_estimates_vary; holoparasites; temperate_and_Mediterranean_regions
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Orobanchaceae taxonomy (APG IV 2016)
- **Confidence:** high

### R-parasite-02
- **Subject:** taxon:Striga
- **Relationship:** BELONGS_TO
- **Object:** taxon:Orobanchaceae
- **Qualifiers:** rank=genus; note=~50_species_estimates_vary; holoparasites; sub-Saharan_Africa,_Asia,_Australia
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Orobanchaceae taxonomy
- **Confidence:** high

### R-parasite-03
- **Subject:** taxon:Orobanchaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Lamiales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Holoparasitism and haustoria

### R-parasite-04
- **Subject:** taxon:Orobanche and Striga
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:holoparasitism_via_root_haustoria
- **Qualifiers:** mechanism=seedlings_detect_host_roots_via_strigolactone_signals; haustoria_penetrate_host_roots_and_connect_to_xylem_and_phloem; parasite_obtains_water,_minerals,_and_carbohydrates_from_host; parasite_has_no_photosynthesis
- **Evidence:** direct-experimental
- **Source:** parasitic plant physiology literature
- **Confidence:** high

### R-parasite-05
- **Subject:** taxon:Striga hermonthica
- **Relationship:** HAS_TRAIT
- **Object:** trait:strigolactone_host_detection
- **Qualifiers:** mechanism=striga_seeds_detect_strigolactones_exuded_by_host_roots_(maize,_sorghum,_millet); strigolactones_act_as_germination_triggers; this_is_why_striga_parasitizes_grasses
- **Evidence:** direct-experimental
- **Source:** Striga host detection literature
- **Confidence:** high
- **Notes:** Strigolactones are both plant hormones and parasite germination signals — a remarkable dual role.

### R-parasite-06
- **Subject:** taxon:Orobanche and Striga
- **Relationship:** HAS_TRAIT
- **Object:** trait:reduced_non-photosynthetic_body
- **Qualifiers:** note=holoparasites_have_no_leaves_or_minimal_leaves,_no_chlorophyll,_no_photosynthesis; rely_entirely_on_host_for_carbon_and_energy
- **Evidence:** observational
- **Source:** parasitic plant morphology literature
- **Confidence:** high

## Host range and damage

### R-parasite-07
- **Subject:** taxon:Striga hermonthica
- **Relationship:** PARASITIZES
- **Object:** taxon:Zea mays, Sorghum bicolor, Pennisetum glaucum, and other cereal crops
- **Qualifiers:** host_range=broad_among_grasses_and_cereals; impact=major_yield_losses_in_sub-Saharan_Africa; estimated_losses_billions_of_dollars_annual_(approx)
- **Evidence:** observational + economic studies
- **Source:** Striga literature (Atera et al.; Eze; IPC)
- **Confidence:** high

### R-parasite-08
- **Subject:** taxon:Orobanche spp.
- **Relationship:** PARASITIZES
- **Object:** taxon:diverse_crops_and_wild_plants_(Solanaceae,_Fabaceae,_Asteraceae,etc.)
- **Qualifiers:** host_range=varies_by_species; some_species_highly_host-specific; others_parasitize_multiple_families
- **Evidence:** observational
- **Source:** Orobanche literature
- **Confidence:** high

### R-parasite-09
- **Subject:** taxon:Striga hermonthica
- **Relationship:** USED_FOR
- **Object:** use:crop_pest_(negative impact)
- **Qualifiers:** impact=severe_yield_reduction,_complete_crop_loss_possible; note=one_of_most_damaging_parasitic_plants_in_the_world; affects_millions_of_smallholder_farmers
- **Evidence:** observational + economic
- **Source:** Striga impact literature
- **Confidence:** high

## Reproduction and dispersal

### R-parasite-10
- **Subject:** taxon:Orobanche and Striga
- **Relationship:** PRODUCES
- **Object:** product:tiny_dust-like_seeds
- **Qualifiers:** seed_size=extremely_small_(0.1-0.3mm); seeds_produced_in_enormous_numbers_(up_to_100,000_per_plant); dispersal_by_wind_and_soil
- **Evidence:** observational
- **Source:** parasitic plant reproductive biology literature
- **Confidence:** high

### R-parasite-11
- **Subject:** taxon:Striga hermonthica
- **Relationship:** HAS_TRAIT
- **Object:** trait:dormancy_and_germination_cues
- **Qualifiers:** mechanism=seeds_can_remain_viable_in_soil_for_years; germinate_only_in_response_to_host_strigolactones_(and_nitrogen_signals); long-lived_seed_bank_makes_control_difficult
- **Evidence:** direct-experimental
- **Source:** Striga seed biology literature
- **Confidence:** high

### R-parasite-12
- **Subject:** taxon:Orobanche and Striga
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bees_and_other_insects
- **Qualifiers:** mechanism=showy_flowers_on_spikes; insect_pollination; some_species_self-compatible
- **Evidence:** observational
- **Source:** Orobanchaceae pollination literature
- **Confidence:** medium

## Management and control

### R-parasite-13
- **Subject:** taxon:Striga hermonthica
- **Relationship:** THREATENS
- **Object:** taxon:cereal_crops_in_sub-Saharan_Africa
- **Qualifiers:** management_strategies=host_resistance_breeding,_suicidal_germination_(synthetic_strigolactone_analogs),_cultural_control,_biological_control,_herbicides; none_fully_effective_alone
- **Evidence:** direct-experimental + observational
- **Source:** Striga management literature
- **Confidence:** high
- **Notes:** "Suicidal germination" — applying synthetic strigolactones to stimulate seeds to germinate without a host — is a promising but costly control strategy.

### R-parasite-14
- **Subject:** taxon:Orobanche and Striga
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:my corrhizal_and_other_fungi
- **Qualifiers:** note=parasites_have_reduced_my corrhizal_associations; some_species_interact_with_soil_microbes_for_nutrient_scavenging
- **Evidence:** observational
- **Source:** parasitic plant ecology literature
- **Confidence:** low
- **Notes:** Mycorrhizal associations in holoparasites are poorly understood — research gap.

## Evolution and diversity

### R-parasite-15
- **Subject:** taxon:Orobanchaceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:multiple_origins_of_parasitism
- **Qualifiers:** note=Orobanchaceae_includes_hemiparasitic_and_holoparasitic_species; parasitism_evolved_multiple_times; family_has_graduated_parasitism
- **Evidence:** comparative phylogenetic
- **Source:** Orobanchaceae evolution literature
- **Confidence:** high

### R-parasite-16
- **Subject:** taxon:Striga
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:sub-Saharan_Africa_(center_of_diversity_and_impact)
- **Qualifiers:** note=Striga_hermonthica_is_African_native; spread_to_other_regions; major_crop_pest_in_tropical_Africa
- **Evidence:** observational
- **Source:** Striga biogeography literature
- **Confidence:** high

## Linked corpus documents

- `parasitic_dodder.md` — Cuscuta dodder
- `mistletoe_parasitism.md` — hemiparasitic mistletoes
- `parasitic_rafflesia_sapria.md` — Rafflesia and relatives
- `11_plant_adaptations/` — parasitism adaptations
- `14_agricultural_botany/` — crop pests
- `17_plant_defense/` — host defense against parasites
