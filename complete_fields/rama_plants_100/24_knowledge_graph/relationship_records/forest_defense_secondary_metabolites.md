---
title: Relationship Records — Plant Chemical Defense via Secondary Metabolites
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: forest_defense_secondary_metabolites
biological_scale: molecular
document_type: dataset
evidence_type: mixed
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/forest_defense_secondary_metabolites.md
---

# Plant Chemical Defense: Secondary Metabolites Against Herbivores and Pathogens

This cluster records the relationships of plant secondary metabolites — the diverse chemicals plants produce for defense, signaling, and ecological interactions. Secondary metabolites (terpenoids, phenolics, alkaloids, glucosinolates, cyanogenic glycosides, etc.) mediate plant–herbivore, plant–pathogen, and plant–pollinator interactions across forests and other ecosystems.

## Metabolite classes and functions

### R-defense-01
- **Subject:** trait:secondary_metabolites
- **Relationship:** INTERACTS_WITH
- **Object:** classes:terpenoids,_phenolics,_alkaloids,_glucosinolates,_cyanogenic_glycosides,_tannins
- **Qualifiers:** definition=non-essential_metabolites_produced_for_ecological_functions_not_primary_metabolism
- **Evidence:** direct-experimental + comparative
- **Source:** plant biochemical ecology literature; corpus `12_plant_biochemistry`
- **Confidence:** high

### R-defense-02
- **Subject:** process:secondary_metabolite_biosynthesis
- **Relationship:** PERFORMS_PROCESS
- **Object:** taxon:most_land_plants
- **Qualifiers:** diversity=estimated_>200,000_compounds_described; functions=defense,_signaling,_UV_protection,_attraction
- **Evidence:** comparative
- **Source:** phytochemistry literature
- **Confidence:** high

## Defense against herbivores

### R-defense-03
- **Subject:** structure:leaf_and_other_tissues
- **Relationship:** PRODUCES
- **Object:** product:toxic_or_deterrent_secondary_metabolites
- **Qualifiers:** examples=cyanogenic_glycosides_(cassava,_Prunus),_glucosinolates_(Brassicaceae),_alkaloids_(many_families),_tannins
- **Evidence:** direct-experimental
- **Source:** chemical ecology literature
- **Confidence:** high

### R-defense-04
- **Subject:** trait:secondary_metabolites
- **Relationship:** REGULATES
- **Object:** process:herbivore_deterrence
- **Qualifiers:** mechanisms=toxicity,_digestibility_reduction,_feeding_deterrence,_induced_defenses
- **Evidence:** direct-experimental
- **Source:** plant-herbivore interaction literature
- **Confidence:** high

### R-defense-05
- **Subject:** process:induced_defense
- **Relationship:** PERFORMS_PROCESS
- **Object:** taxon:attacked_plants
- **Qualifiers:** triggers=herbivore_damage,_pathogen_attack,_elicitors; signals=jasmomates,_salicylates,_systemin
- **Evidence:** direct-experimental
- **Source:** induced defense literature
- **Confidence:** high

### R-defense-06
- **Subject:** hormone:jasmomate
- **Relationship:** REGULATES
- **Object:** process:anti-herbivore_defense
- **Qualifiers:** role=wound-signaling_hormone_inducing_defense_genes; also_affects_growth
- **Evidence:** direct-experimental
- **Source:** jasmonate literature
- **Confidence:** high

### R-defense-07
- **Subject:** hormone:salicylate
- **Relationship:** REGULATES
- **Object:** process:anti-pathogen_defense
- **Qualifiers:** role=systemic_acquired_resistance_(SAR)_signal
- **Evidence:** direct-experimental
- **Source:** salicylate literature
- **Confidence:** high

## Specific compound classes

### R-defense-08
- **Subject:** structure:Brassicaceae_leaves
- **Relationship:** PRODUCES
- **Object:** product:glucosinolates
- **Qualifiers:** function=mustard_oil_bomb_defense; hydrolyzed_by_myrosinase_to_isothiocyanates
- **Evidence:** direct-experimental
- **Source:** glucosinolate literature
- **Confidence:** high

### R-defense-09
- **Subject:** structure:many_plant_species
- **Relationship:** PRODUCES
- **Object:** product:cyanogenic_glycosides
- **Qualifiers:** examples=prunasin_in_cherry_plums,_linamarin_in_cassava_and_flax; releases_HCN_when_hydrolyzed
- **Evidence:** direct-experimental
- **Source:** cyanogenesis literature
- **Confidence:** high

### R-defense-10
- **Subject:** structure:woody_plants
- **Relationship:** PRODUCES
- **Object:** product:tannins_and_lignins
- **Qualifiers:** function=herbivore_deterrence,_digestibility_reduction,_wood_durability
- **Evidence:** direct-experimental
- **Source:** tannin literature
- **Confidence:** high

### R-defense-11
- **Subject:** taxon:conifers
- **Relationship:** PRODUCES
- **Object:** product:terpenoids_and_phenolics
- **Qualifiers:** defense=resin_turpentine_and_phenolic_compounds_deterring_bark_beetles_and_pathogens
- **Evidence:** direct-experimental
- **Source:** conifer defense literature
- **Confidence:** high

## Coevolutionary dynamics

### R-defense-12
- **Subject:** process:plant-herbivore_coevolution
- **Relationship:** REGULATES
- **Object:** trait:defense_escalation
- **Qualifiers:** mechanism=plants_evolve_new_defenses,_herbivores_evolve_counter-adaptations_(detoxification,_sequestration,_specialization)
- **Evidence:** comparative
- **Source:** coevolution literature; corpus `04_plant_evolution`
- **Confidence:** high

### R-defense-13
- **Subject:** trait:secondary_metabolites
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:specialist_herbivores
- **Qualifiers:** pattern=specialists_often_tolerate_or_sequester_specific_compounds; generalists_avoid_toxic_plants
- **Evidence:** observational + experimental
- **Source:** herbivore specialization literature
- **Confidence:** high

### R-defense-14
- **Subject:** taxon:milkweed_(Asclepias)
- **Relationship:** PRODUCES
- **Object:** product:cardenolides
- **Qualifiers:** effect=cardiac_glycosides_toxic_to_most_animals_but_monarch_butterflies_sequester_them_for_defense
- **Evidence:** direct-experimental
- **Source:** milkweed-monarch literature
- **Confidence:** high

## Ecological and applied significance

### R-defense-15
- **Subject:** trait:secondary_metabolites
- **Relationship:** USED_FOR
- **Object:** use:pharmaceuticals_and_plant_protection_products
- **Qualifiers:** examples=aspirin_(salicylic_acid),_morphine_(alkaloid),_pyrethrins_(terpenoids),_many_more
- **Evidence:** direct-experimental + clinical
- **Source:** pharmacognosy literature
- **Confidence:** high

### R-defense-16
- **Subject:** trait:secondary_metabolites
- **Relationship:** USED_FOR
- **Object:** use:crop_protection_(biopesticides_and_host-plant_resistance)
- **Qualifiers:** applications=breeding_for_resistance,_biological_control_agents,_natural_pesticides
- **Evidence:** direct-experimental + observational
- **Source:** agricultural literature; `14_agricultural_botany`
- **Confidence:** high

### R-defense-17
- **Subject:** taxon:forest_trees
- **Relationship:** PRODUCES
- **Object:** product:resins,_tannins,_and_other_wood_defense_compounds
- **Qualifiers:** context=decay_resistance,_herbivore_deterrence,_pathogen_defense_in_long-lived_species
- **Evidence:** direct-experimental
- **Source:** forest chemistry literature
- **Confidence:** high

## Climate and environmental modulation

### R-defense-18
- **Subject:** process:environmental_stress
- **Relationship:** REGULATES
- **Object:** trait:secondary_metabolite_production
- **Qualifiers:** factors=UV_radiation,_drought,_nutrient_availability,_temperature_affect_concentrations
- **Evidence:** direct-experimental
- **Source:** plant stress chemistry literature
- **Confidence:** high

### R-defense-19
- **Subject:** trait:secondary_metabolites
- **Relationship:** INTERACTS_WITH
- **Object:** process:plant-microbe_interactions
- **Qualifiers:** role=flavonoids_and_other_compounds_mediating_mycorrhizal_and_pathogen_interactions
- **Evidence:** direct-experimental
- **Source:** plant-microbe signaling literature
- **Confidence:** high

## Linked corpus documents

- `12_plant_biochemistry/` — secondary metabolism
- `10_plant_ecology/` — chemical ecology, plant-herbivore interactions
- `04_plant_evolution/` — coevolution
- `13_plant_pathology/` — plant defense against pathogens
- `14_agricultural_botany/` — crop protection, host resistance
- `16_ethnobotany/` — medicinal plants
