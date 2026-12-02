---
title: Relationship Records — Phoradendron and Psittacanthus (New World Mistletoes)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_phoradendron_psittacanthus
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_phoradendron_psittacanthus.md
---

# Phoradendron and Psittacanthus — New World Mistletoes

This cluster records the relationships of **Phoradendron** (~230 species, Viscaceae/Santalaceae s.l.) — the dominant mistletoes of the Americas — and **Psittacanthus** (~20 species, Loranthaceae) — the showy-flowered "bird-of-paradise" mistletoes of Central/South America. Both are stem hemiparasites dispersed primarily by birds, with very different floral displays and host ranges.

## Phoradendron — the American mistletoe

### R-phorad-01
- **Subject:** taxon:Phoradendron
- **Relationship:** BELONGS_TO
- **Object:** taxon:Santalaceae (Viscaceae clade)
- **Qualifiers:** rank=genus; approx_species=230; dominant_mistletoe_genus_in_Americas; includes_the_Christmas_mistletoe_P._serotinum
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016; mistletoe taxonomy
- **Confidence:** high

### R-phorad-02
- **Subject:** taxon:Phoradendron_serotinum (Christmas mistletoe)
- **Relationship:** HAS_TRAIT
- **Object:** trait:hemiparasitism_and_host_range
- **Qualifiers:** note=parasitizes_deciduous_trees; broad_host_range_across_many_species; see `mistletoe_parasitism.md`
- **Evidence:** observational
- **Source:** mistletoe ecology literature
- **Confidence:** high

### R-phorad-03
- **Subject:** taxon:Phoradendron
- **Relationship:** DISPERSED_BY
- **Object:** fauna:birds
- **Qualifiers:** note=sticky_seeds_dispersed_by_birds_(esp._mistletoe_birds); seeds_germinate_on_host_bark; bird-dispersal_is_primary_vector
- **Evidence:** observational
- **Source:** mistletoe dispersal literature
- **Confidence:** high

## Psittacanthus — the showy mistletoes

### R-psittac-01
- **Subject:** taxon:Psittacanthus
- **Relationship:** BELONGS_TO
- **Object:** taxon:Loranthaceae
- **Qualifiers:** rank=genus; approx_species=20; showy_flowered_mistletoes_of_Central_and_South_America
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-psittac-02
- **Subject:** taxon:Psittacanthus
- **Relationship:** HAS_TRAIT
- **Object:** trait:brightly_colored_showy_flowers
- **Qualifiers:** note=red_or_orange_tubular_flowers; bird-pollinated; contrast_with_drab_Phoredendron_flowers
- **Evidence:** observational
- **Source:** Loranthaceae pollination literature; `parasitic_hemiparasitic_mistletoes.md`
- **Confidence:** high

### R-psittac-03
- **Subject:** taxon:Psittacanthus
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hummingbirds_and_other_birds
- **Qualifiers:** note=ornithophily; tubular_flowers_match_hummingbird_bills; see `hummingbird_ornithophily.md`
- **Evidence:** observational
- **Source:** mistletoe pollination literature
- **Confidence:** medium

## Ecology and evolution

### R-psittac-04
- **Subject:** taxon:Phoradendron and Psittacanthus
- **Relationship:** HAS_TRAIT
- **Object:** trait:convergent_mistletoe_evolution
- **Qualifiers:** note=hemiparasitic_mistletoes_evolved_independently_in_Santalaceae_and_Loranthaceae; both_are_stem_parasites_with_haustoria; see `mistletoe_parasitism.md`,_`parasitic_hemiparasitic_mistletoes.md`
- **Evidence:** comparative
- **Source:** mistletoe evolution literature
- **Confidence:** high

### R-psittac-05
- **Subject:** taxon:Phoradendron
- **Relationship:** HAS_TRAIT
- **Object:** trait:different_host_preferences
- **Qualifiers:** note=Phoradendron_parasitizes_deciduous_trees_broadly; Psittacanthus_more_restricted_to_tropical_hosts; host_specificity_varies
- **Evidence:** observational
- **Source:** mistletoe ecology literature
- **Confidence:** medium

## Linked corpus documents

- `mistletoe_parasitism.md` — general mistletoe biology
- `parasitic_hemiparasitic_mistletoes.md` — other mistletoe genera
- `parasitic_arceuthobium.md` — dwarf mistletoes
- `hummingbird_ornithophily.md` — bird pollination
