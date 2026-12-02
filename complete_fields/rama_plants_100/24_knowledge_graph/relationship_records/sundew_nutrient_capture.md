---
title: Relationship Records — Sundew (*Drosera*) Nutrient Capture
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: sundew_nutrient_capture
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/sundew_nutrient_capture.md
---

# Sundews and the Glue-Leaf Trap Strategy

This cluster records the relationships underlying the carnivorous syndrome of sundews (Droseraceae, genus *Drosera*, order Caryophyllales, APG IV) — mucilage traps, mobile tentacles, prey digestion, and nutrient uptake. *Drosera* is among the largest carnivorous plant genera (estimates ~150–200+ species, varying by taxonomic treatment) and the most cosmopolitan, occurring on every continent except Antarctica.

## Trap anatomy and development

### R-drosera-01
- **Subject:** taxon:Drosera
- **Relationship:** HAS_TRAIT
- **Object:** trait:carnivorous_glue_trap
- **Qualifiers:** trap_type=stalked_glandular_trichomes_with_mucilage; subtype=rose_petal_or_prostrate_forms
- **Evidence:** observational
- **Source:** carnivorous plant literature; corpus `11_plant_adaptations/carnivory`
- **Confidence:** high

### R-drosera-02
- **Subject:** structure:glandular_trichome (tentacle)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:mucilage_secretion_and_capture
- **Qualifiers:** mechanism=stalked_gland_secretes_mucilage_droplets; attractant=visual_and_chemical_cues
- **Evidence:** direct-experimental (microscopy + chemical analysis)
- **Source:** Drosera trap literature
- **Confidence:** high

### R-drosera-03
- **Subject:** structure:tentacle
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:thigmonastic_or_slow_curving_response
- **Qualifiers:** response_type=slow_turgor_change_or_mucilage_coiling (species dependent); distinct_from_Venus_flytrap_electrical_response
- **Evidence:** direct-experimental
- **Source:** Drosera movement literature
- **Confidence:** high
- **Notes:** Sundew tentacle bending is generally slower and less "snap-like" than *Dionaea*'s action-potential trap; some species show minimal movement and rely on mucilage adhesion.

### R-drosera-04
- **Subject:** taxon:Drosera
- **Relationship:** HAS_TRAIT
- **Object:** trait:nutrient_acquisition_strategy
- **Qualifiers:** mode=facultative_carnivory; benefit_context=N_and_P_limited_habitats
- **Evidence:** direct-experimental (isotope labeling, growth trials)
- **Source:** carnivory physiology literature
- **Confidence:** high
- **Notes:** Carnivory in Drosera is facultative — plants survive on photosynthesis but benefit substantially from prey in nutrient-poor substrates; "carnivorous" describes capability, not obligate dependence.

## Digestion and uptake

### R-drosera-05
- **Subject:** structure:glandular_trichome
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:extracellular_digestion
- **Qualifiers:** secreted_molecules=proteases, esterases, phosphatases; pH_shift=acidic_microenvironment
- **Evidence:** direct-experimental (enzyme assays, pH measurements)
- **Source:** Drosera digestive literature
- **Confidence:** high

### R-drosera-06
- **Subject:** process:nutrient_absorption
- **Relationship:** REGULATES
- **Object:** trait:leaf_N_and_P_content
- **Qualifiers:** direction=positive; source=prey_digestion_products
- **Evidence:** direct-experimental (15N/32P labeling)
- **Source:** isotope tracer studies
- **Confidence:** high

### R-drosera-07
- **Subject:** structure:glandular_trichome
- **Relationship:** PART_OF_PROCESS
- **Object:** process:nutrient_uptake_from_prey
- **Qualifiers:** transporters=amino_acid_and_phosphate_transporters_upregulated_after_feeding
- **Evidence:** direct-experimental (transcriptomics)
- **Source:** Drosera transcriptomic studies
- **Confidence:** high

### R-drosera-08
- **Subject:** taxon:Drosera
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:insects (prey: flies, ants, small arthropods)
- **Qualifiers:** interaction_type=predation; prey_size=small_to_medium_arthropods
- **Evidence:** observational
- **Source:** field ecology literature
- **Confidence:** high

## Evolutionary and ecological context

### R-drosera-09
- **Subject:** taxon:Drosera
- **Relationship:** HAS_TRAIT
- **Object:** trait:convergent_carnivory
- **Qualifiers:** note=carnivory_evolved_independently_in_multiple_angiosperm_lineages; Droseraceae_in_Caryophyllales
- **Evidence:** comparative (phylogenetics)
- **Source:** carnivorous plant phylogeny literature; APG IV
- **Confidence:** high

### R-drosera-10
- **Subject:** taxon:Drosera
- **Relationship:** GROWS_IN
- **Object:** habitat:nutrient_poor_peat_bogs_acidic_soils_savannas
- **Qualifiers:** typical_substrates=low_N_low_P_acidic_organic_soils
- **Evidence:** observational
- **Source:** habitat ecology literature
- **Confidence:** high

### R-drosera-11
- **Subject:** trait:carnivory
- **Relationship:** REGULATES
- **Object:** process:niche_partitioning (coexistence with non-carnivorous plants on poor soils)
- **Qualifiers:** mechanism=access_to_organic_nutrients_unavailable_to_neighbors
- **Evidence:** comparative + experimental
- **Source:** carnivory ecology literature
- **Confidence:** medium

### R-drosera-12
- **Subject:** taxon:Drosera
- **Relationship:** POLLINATED_BY
- **Object:** fauna:small_insects (flies, bees)
- **Qualifiers:** note=flower_stalks_held_high_above_traps_to_avoid_predation_of_pollinators; some_species_self_pollinate
- **Evidence:** observational
- **Source:** Drosera pollination literature
- **Confidence:** high
- **Notes:** The tall scape separating flowers from traps is a classic anti-predation-of-pollinator adaptation.

### R-drosera-13
- **Subject:** taxon:Drosera
- **Relationship:** USED_FOR
- **Object:** use:ornamental (carnivorous plant horticulture)
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** horticulture literature
- **Confidence:** high

### R-drosera-14
- **Subject:** taxon:Drosera
- **Relationship:** HAS_TRAIT
- **Object:** trait:resting_bud_strategy (perennation)
- **Qualifiers:** types=hibernate_buds / turion-like resting buds in temperate species
- **Evidence:** observational
- **Source:** Drosera life-history literature
- **Confidence:** medium

## Comparison anchor

### R-drosera-15
- **Subject:** taxon:Drosera
- **Relationship:** INTERACTS_WITH
- **Object:** process:rapid_trap_closure (contrast with Dionaea muscipula)
- **Qualifiers:** comparison=Drosera_uses_slow_mucilage_mechanism_vs_Dionaea_action_potential_snap_trap
- **Evidence:** comparative
- **Source:** carnivory comparative literature; `venus_flytrap_action_potential.md`
- **Confidence:** high

## Linked corpus documents
n
- `11_plant_adaptations/carnivorous_plants.md`
- `06_plant_anatomy_and_morphology/` — glandular trichomes
- `12_plant_biochemistry/` — digestive enzymes, secondary metabolites
- `venus_flytrap_action_potential.md`, `sarracenia_fluid_digest.md`, `nepenthes_digestion.md` (this folder)
