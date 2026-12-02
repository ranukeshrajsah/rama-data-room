---
title: Relationship Records — Giant Sequoia (*Sequoiadendron giganteum*) Wood Density and Ecology
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: sequoia_wood_density
biological_scale: organismal
document_type: dataset
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/sequoia_wood_density.md
---

# Giant Sequoia: Wood Properties, Longevity, and Fire Ecology

This cluster records the relationships of the giant sequoia (*Sequoiadendron giganteum* (Lindl.) J.Buchholz, Cupressaceae sensu lato / Taxodiaceae in older treatments, order Pinales) — its exceptional wood density and decay resistance, extreme longevity, fire-adapted reproductive strategy, and restricted distribution in the Sierra Nevada of California. Taxonomic placement follows POWO; the genus is monotypic.

## Taxonomy and distribution

### R-sequoia-01
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** BELONGS_TO
- **Object:** taxon:Sequoiadendron (monotypic genus)
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV (Cupressaceae)
- **Confidence:** high

### R-sequoia-02
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Sierra_Nevada_California
- **Qualifiers:** native_range=~70 groves on western Sierra Nevada slopes; elevation=~1,400–2,150 m; endemic_to=California
- **Evidence:** observational
- **Source:** US National Park Service / USDA forest data
- **Confidence:** high
- **Notes:** Natural range is highly restricted — roughly 70 scattered groves; the species is endemic to California.

### R-sequoia-03
- **Subject:** taxon:Sequoiadendron
- **Relationship:** SISTER_TO
- **Object:** taxon:Sequoia (coast redwood) — relationship debated at family level
- **Qualifiers:** note=three_monotypic_genera_(Sequoiadendron,_Sequoia,_Metasequoia)_form_a_clade; family_assignment=Cupressaceae_sensu_lato_or_older_Taxodiaceae
- **Evidence:** taxonomic-interpretation
- **Source:** molecular phylogenetics of Cupressaceae s.l.; POWO
- **Confidence:** high
- **Notes:** Older treatments placed these in Taxodiaceae; APG IV merges them into Cupressaceae. The three-genus clade (redwoods) is well supported.

## Wood properties and longevity

### R-sequoia-04
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** HAS_TRAIT
- **Object:** trait:wood_density
- **Qualifiers:** value=high_for_softwood (approx. 0.3–0.5 g/cm³ air-dry range reported; varies by age/position); comparison=denser_than_most_conifers
- **Evidence:** direct-experimental (wood density measurements)
- **Source:** wood technology literature; USDA Forest Service data
- **Confidence:** medium
- **Notes:** Wood density figures vary with measurement method and sample position; report as approximate.

### R-sequoia-05
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** HAS_TRAIT
- **Object:** trait:decay_resistance
- **Qualifiers:** mechanism=tannins_and_other_extractives_in_heartwood; consequence=dead_trunks_persist_centuries
- **Evidence:** direct-experimental (extractive chemistry) + observational
- **Source:** wood chemistry literature; corpus `15_horticulture_and_forestry`
- **Confidence:** high

### R-sequoia-06
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** HAS_TRAIT
- **Object:** trait:longevity
- **Qualifiers:** max_age=>3,000 years_reported (dendrochronology; estimates vary); among_oldest_living_trees
- **Evidence:** direct-experimental (ring counts) + observational
- **Source:** dendrochronology literature; National Park Service records
- **Confidence:** high
- **Notes:** Ages >3,000 yr reported for some individuals; exact maxima vary by study and individual.

### R-sequoia-07
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** HAS_TRAIT
- **Object:** trait:fire_adapted_reproduction
- **Qualifiers:** mechanism=serotinous_or_semi-serotinous_cones; canopy_reliant_on_high_severity_fire_for_gap_creation
- **Evidence:** observational + experimental
- **Source:** fire ecology literature; corpus `17_conservation/fire_ecology`
- **Confidence:** high
- **Notes:** Sequoia cones are semi-serotinous — many remain closed until fire heat opens them; regeneration depends on mineral soil exposed by fire.

### R-sequoia-08
- **Subject:** process:high_severity_fire
- **Relationship:** REGULATES
- **Object:** process:sequoia_recruitment
- **Qualifiers:** direction=required_for_recruitment_in_many_sites; mechanism=soil_exposure + cone opening + reduced_competition
- **Evidence:** observational (post-fire studies)
- **Source:** Sierra Nevada fire ecology literature
- **Confidence:** high

### R-sequoia-09
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** HAS_TRAIT
- **Object:** trait:fire_resistance
- **Qualifiers:** mechanism=thick_insulating_bark (up_to ~1 m in old trees); also=high_canopy_above_flame_zone
- **Evidence:** observational + direct-experimental
- **Source:** fire ecology literature
- **Confidence:** high

### R-sequoia-10
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** GROWS_IN
- **Object:** habitat:montane_conifer_forest (mixed-conifer zone)
- **Qualifiers:** soil=deep_granite-derived_loams; water=high; associates=Pinus_sabiniana,_Abies_magnifica,_Calocedrus_decurrens
- **Evidence:** observational
- **Source:** Sierra Nevada vegetation literature
- **Confidence:** high

## Human use and conservation

### R-sequoia-11
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** USED_FOR
- **Object:** use:ornamental_and_botanical_interest
- **Qualifiers:** evidence_level=established_agronomic; note=timber_value_low_relative_to_size; cultivated_in_botanical_gardens_and_arboreta_worldwide
- **Evidence:** observational
- **Source:** horticulture literature; corpus `15_horticulture_and_forestry/arboriculture`
- **Confidence:** high
- **Notes:** Historically some logging occurred but giant sequoia timber is brittle and low-value; most trees are protected in parks/reserves.

### R-sequoia-12
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** THREATENED_BY
- **Object:** process:fire_suppression_and_climate_change
- **Qualifiers:** drivers=century_of_fire_exclusion → fuel_build-up_and_high-severity_fires_outside_historical_range; drought_mortality_events
- **Evidence:** observational
- **Source:** USNPS / recent fire ecology assessments (2010s–2020s)
- **Confidence:** high
- **Notes:** Recent megafires (e.g., Castle Fire 2020) killed significant percentages of large sequoias — an active conservation concern.

### R-sequoia-13
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** CONSERVATION_STATUS
- **Object:** IUCN category: Endangered (EN) — as of IUCN assessment
- **Evidence:** taxonomic-interpretation (conservation assessment)
- **Source:** IUCN Red List (assessments updated periodically — verify current category)
- **Confidence:** medium
- **Notes:** IUCN category has changed over time (was Least Concern historically); verify the current assessment date before use.

## Ecological role

### R-sequoia-14
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** DOMINATES
- **Object:** habitat:upper_montane_forest_groves
- **Qualifiers:** role=foundation_species_in_groves; microclimate=moderates_local_temperature_and_humidity
- **Evidence:** observational
- **Source:** Sierra Nevada ecology literature
- **Confidence:** medium

### R-sequoia-15
- **Subject:** taxon:Sequoiadendron_giganteum
- **Relationship:** PROVIDES_HABITAT_FOR
- **Object:** fauna: cavity-nesting birds, mycorrhizal fungi, epiphytic lichens
- **Qualifiers:** structure=large_persistent_trunks_and_snags; note=snags_persist_due_to_decay_resistance
- **Evidence:** observational
- **Source:** forest ecology literature
- **Confidence:** medium

## Linked corpus documents

- `03_plant_diversity/` — gymnosperm diversity, Cupressaceae
- `17_conservation/` — fire ecology, megafire impacts
- `15_horticulture_and_forestry/` — arboriculture, timber properties
- `10_plant_ecology/` — disturbance ecology, succession
