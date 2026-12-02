---
title: Relationship Records — Venus Flytrap (*Dionaea muscipula*) Action-Potential Trap
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: venus_flytrap_action_potential
biological_scale: cellular
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/venus_flytrap_action_potential.md
---

# The Venus Flytrap Snap Trap and Its Electrical Signaling

This cluster records the relationships of the Venus flytrap (*Dionaea muscipula* J.Ellis, Droseraceae, Caryophyllales, APG IV) — the only rapid snap-trap carnivorous plant, its action-potential-based trap closure, prey discrimination, and digestive physiology. *D. muscipula* is endemic to a small region of the coastal plain of North and South Carolina, USA.

## Taxonomy and trap morphology

### R-venus-01
- **Subject:** taxon:Dionaea_muscipula
- **Relationship:** BELONGS_TO
- **Object:** taxon:Droseraceae
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-venus-02
- **Subject:** taxon:Droseraceae
- **Relationship:** BELONGS_TO
- **Object:** order:Caryophyllales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-venus-03
- **Subject:** taxon:Dionaea_muscipula
- **Relationship:** HAS_TRAIT
- **Object:** trait:snap_trap
- **Qualifiers:** structure=two_lobed_leaf_with_trigger_hairs; mechanism=rapid_turgor_change_closes_in_~100ms-1s
- **Evidence:** direct-experimental (high-speed imaging, electrophysiology)
- **Source:** Venus flytrap physiology literature; corpus `11_plant_adaptations/carnivory`
- **Confidence:** high

## Electrical signaling and closure

### R-venus-04
- **Subject:** structure:trigger_hair
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:mechanosensory_electric_signal_generation
- **Qualifiers:** mechanism=touch_generates_action_potential_propagating_through_trap; threshold=two_stimulations_within_short_interval_required
- **Evidence:** direct-experimental (electrophysiology, e.g., Hedrich lab)
- **Source:** flytrap electrophysiology literature
- **Confidence:** high

### R-venus-05
- **Subject:** process:action_potential
- **Relationship:** REGULATES
- **Object:** process:trap_closure
- **Qualifiers:** direction=triggers; mechanism=calcium_signaling_and_turgor_changes_in_motor_cells
- **Evidence:** direct-experimental
- **Source:** flytrap signaling literature
- **Confidence:** high
- **Notes:** The "two-touch" requirement (two trigger-hair stimulations within ~20 s) prevents closure on debris — a classic prey-discrimination mechanism.

### R-venus-06
- **Subject:** taxon:Dionaea_muscipula
- **Relationship:** HAS_TRAIT
- **Object:** trait:prey_size_discrimination
- **Qualifiers:** mechanism=continued_movement_by_live_prey_maintains_closure; inert_objects_trigger_brief_closure_then_reopen
- **Evidence:** direct-experimental
- **Source:** flytrap behavior literature
- **Confidence:** high

## Digestion and nutrient uptake

### R-venus-07
- **Subject:** structure:trap_glands
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:extracellular_digestion
- **Qualifiers:** secreted=hydrolases_and_other_enzymes; secretion_induced_by_feeding
- **Evidence:** direct-experimental
- **Source:** flytrap digestive literature
- **Confidence:** high

### R-venus-08
- **Subject:** process:digestive_enzyme_secretion
- **Relationship:** REGULATES
- **Object:** trait:leaf_N_P_content
- **Qualifiers:** direction=positive_from_assimilated_prey_nutrients
- **Evidence:** direct-experimental (isotope + enzyme assays)
- **Source:** flytrap physiology literature
- **Confidence:** high

### R-venus-09
- **Subject:** taxon:Dionaea_muscipula
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:small_insects_and_arthropods (flies, ants, beetles, spiders)
- **Qualifiers:** interaction_type=predation; prey_size=fit_within_trap_lobes
- **Evidence:** observational
- **Source:** field ecology literature
- **Confidence:** high

## Ecology and conservation

### R-venus-10
- **Subject:** taxon:Dionaea_muscipula
- **Relationship:** GROWS_IN
- **Object:** habitat:nutrient-poor_peat_bogs_acidic_savannas (coastal Carolinas)
- **Qualifiers:** endemic=small_range_in_NC_SC_coastal_plain; soils=very_acidic_low_nutrient
- **Evidence:** observational
- **Source:** USFWS / botanical literature
- **Confidence:** high

### R-venus-11
- **Subject:** taxon:Dionaea_muscipula
- **Relationship:** HAS_TRAIT
- **Object:** trait:carnivory_is_facultative
- **Qualifiers:** photosynthesis=primary_carbon_source; carnivory=benefit_in_N_P_limited_habitat
- **Evidence:** direct-experimental
- **Source:** carnivory physiology literature
- **Confidence:** high

### R-venus-12
- **Subject:** taxon:Dionaea_muscipula
- **Relationship:** POLLINATED_BY
- **Object:** fauna:small_bees_and_flies
- **Qualifiers:** flower_position=scapes_above_traps; mechanism=self-compatible_but_insect_pollinated
- **Evidence:** observational
- **Source:** pollination literature
- **Confidence:** medium

### R-venus-13
- **Subject:** taxon:Dionaea_muscipula
- **Relationship:** THREATENED_BY
- **Object:** habitat:wetland_drainage_and_poaching
- **Qualifiers:** status=federally_listed_threatened_in_US; wild_collection_regulated_under_CITES
- **Evidence:** observational
- **Source:** USFWS listing; CITES
- **Confidence:** high

### R-venus-14
- **Subject:** taxon:Dionaea_muscipula
- **Relationship:** USED_FOR
- **Object:** use:ornamental (carnivorous plant trade)
- **Qualifiers:** evidence_level=established_agronomic; note=large_commercial_horticultural_demand
- **Evidence:** observational
- **Source:** horticulture literature
- **Confidence:** high

## Comparative anchor

### R-venus-15
- **Subject:** taxon:Dionaea_muscipula
- **Relationship:** INTERACTS_WITH
- **Object:** process:snap_trap_evolution
- **Qualifiers:** comparison=rapid_snap_vs_Drosera_slow_glue_vs_Sarracenia_passive_fluid_vs_Nepenthes_passive_fluid_vs_Utricularia_underwater_suction
- **Evidence:** comparative
- **Source:** carnivory comparative literature
- **Confidence:** high

## Linked corpus documents

- `11_plant_adaptations/carnivorous_plants.md`
- `05_plant_cell_biology/` — action potentials, turgor mechanics
- `07_plant_physiology/` — electrophysiology
- `17_conservation/` — threatened carnivorous plants
- `sundew_nutrient_capture.md`, `sarracenia_fluid_digest.md`, `nepenthes_digestion.md` (this folder)
