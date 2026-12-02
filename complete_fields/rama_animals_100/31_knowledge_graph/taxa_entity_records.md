---
title: Taxon Entity Records — Sample Knowledge Graph Entries
corpus_id: animals
domain: 31_knowledge_graph
subdomain: entities
topic: taxon-entity-records
document_type: record
biological_scale: organismal
geographic_scope: global
evidence_type: taxonomy
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/31_knowledge_graph/taxa_entity_records.md
---

# Taxon Entity Records — Sample Knowledge Graph Entries

This file contains sample taxon entity records in the format defined by `schema_and_record_format.md`. Records are illustrative examples; production records should be generated systematically from authoritative sources.

## Record 1: Common Chimpanzee

```yaml
taxon_id: sp_pan_trog
name: Pan troglodytes
accepted_name: Pan troglodytes (Blumenbach, 1776)
rank: species
authority: "Blumenbach, 1776"
parent_taxon: gen_pan
rank_path: [Animalia, Chordata, Mammalia, Primates, Hominidae, Pan, Pan troglodytes]
common_names: [Common chimpanzee, chimpanzee]
habitat: [tropical rainforest, forest-savanna mosaic]
geographic_scope: regional — Central and West Africa
time_period: extant
status: extant
iucn_status: "Endangered (EN), assessed 2016"
notes: "Four subspecies recognized: P. t. verus, P. t. ellioti, P. t. troglodytes, P. t. schweinfurthii. Population declining."
source: "Wilson & Reeder (2005); IUCN Red List"
last_reviewed: "2026-11-30"
```

## Record 2: Bengal Tiger

```yaml
taxon_id: sp_pan_tig_tig
name: Panthera tigris tigris
accepted_name: Panthera tigris tigris (Linnaeus, 1758)
rank: subspecies
authority: "Linnaeus, 1758"
parent_taxon: sp_pan_tig
rank_path: [Animalia, Chordata, Mammalia, Carnivora, Felidae, Panthera, Panthera tigris, Panthera tigris tigris]
common_names: [Bengal tiger, Indian tiger]
habitat: [tropical rainforest, mangrove forest, dry deciduous forest, grassland]
geographic_scope: regional — Indian subcontinent
time_period: extant
status: extant
iucn_status: "Endangered (EN), assessed 2015"
notes: "Largest tiger subspecies. Found in India, Bangladesh, Bhutan, Nepal. Population ~2,500-3,900 (2018 estimate, uncertain)."
source: "Kitchener et al. (2017); IUCN Red List"
last_reviewed: "2026-11-30"
```

## Record 3: Blue Whale

```yaml
taxon_id: sp_bal_mus
name: Balaenoptera musculus
accepted_name: Balaenoptera musculus (Linnaeus, 1758)
rank: species
authority: "Linnaeus, 1758"
parent_taxon: gen_bal
rank_path: [Animalia, Chordata, Mammalia, Cetartiodactyla, Balaenopteridae, Balaenoptera, Balaenoptera musculus]
common_names: [Blue whale, sulfur-bottom whale]
habitat: [open ocean, coastal waters]
geographic_scope: global — all major oceans
time_period: extant
status: extant
iucn_status: "Endangered (EN), assessed 2018"
notes: "Largest animal ever known; up to ~30 m, ~170-190 tonnes. Five subspecies recognized. Population recovering from whaling but remains far below pre-whaling numbers."
source: "IUCN Red List; Jefferson et al. (2015)"
last_reviewed: "2026-11-30"
```

## Record 4: Axolotl

```yaml
taxon_id: sp_amb_mex
name: Ambystoma mexicanum
accepted_name: Ambystoma mexicanum (Shaw, 1798)
rank: species
authority: "Shaw, 1798"
parent_taxon: gen_amb
rank_path: [Animalia, Chordata, Amphibia, Caudata, Ambystomatidae, Ambystoma, Ambystoma mexicanum]
common_names: [Axolotl, Mexican walking fish]
habitat: [lake Xochimilco, canals, aquatic]
geographic_scope: local — Lake Xochimilco and surrounding canals, Mexico City
time_period: extant
status: extant
iucn_status: "Critically Endangered (CR), assessed 2020"
notes: "Neotenic salamander; retains larval features (gills, aquatic life) throughout life. Critically endangered in wild; widely kept in captivity for research."
source: "IUCN Red List; Smith & Ecay (2019)"
last_reviewed: "2026-11-30"
```

## Record 5: Bald Eagle

```yaml
taxon_id: sp_hal_leu
name: Haliaeetus leucocephalus
accepted_name: Haliaeetus leucocephalus (Linnaeus, 1766)
rank: species
authority: "Linnaeus, 1766"
parent_taxon: gen_hal
rank_path: [Animalia, Chordata, Aves, Accipitriformes, Accipitridae, Haliaeetus, Haliaeetus leucocephalus]
common_names: [Bald eagle, American eagle]
habitat: [lakes, rivers, coastal areas, forests near water]
geographic_scope: regional — North America
time_period: extant
status: extant
iucn_status: "Least Concern (LC), assessed 2020"
notes: "National bird of the United States. Population recovered from near-extinction due to DDT; delisted from Endangered Species Act in 2007."
source: "IUCN Red List; National Wildlife Federation"
last_reviewed: "2026-11-30"
```

## Record 6: Common Octopus

```yaml
taxon_id: sp_oct_vul
name: Octopus vulgaris
accepted_name: Octopus vulgaris Cuvier, 1797
rank: species
authority: "Cuvier, 1797"
parent_taxon: gen_oct
rank_path: [Animalia, Mollusca, Cephalopoda, Octopoda, Octopodidae, Octopus, Octopus vulgaris]
common_names: [Common octopus, true octopus]
habitat: [rocky reefs, sandy bottoms, seagrass beds]
geographic_scope: regional — Mediterranean, eastern Atlantic
time_period: extant
status: extant
iucn_status: "Least Concern (LC), assessed 2020"
notes: "Highly intelligent cephalopod; capable of problem-solving, tool use, and camouflage. Short lifespan (~1-2 years)."
source: "IUCN Red List; Mather & Anderson (1998)"
last_reviewed: "2026-11-30"
```

## Record 7: Western Honey Bee

```yaml
taxon_id: sp_api_mel
name: Apis mellifera
accepted_name: Apis mellifera Linnaeus, 1758
rank: species
authority: "Linnaeus, 1758"
parent_taxon: gen_api
rank_path: [Animalia, Arthropoda, Insecta, Hymenoptera, Apidae, Apis, Apis mellifera]
common_names: [Western honey bee, European honey bee]
habitat: [managed hives, wild nests in trees and cavities]
geographic_scope: global — native to Europe, Africa, Middle East; introduced worldwide
time_period: extant
status: extant
iucn_status: "Not Evaluated (NE) — managed species"
notes: "Domesticated for honey and pollination; ~20+ subspecies/races. Important pollinator of crops and wild plants."
source: "IUCN Red List; Seeley (1995)"
last_reviewed: "2026-11-30"
```

## Record 8: Mountain Gorilla

```yaml
taxon_id: sp_gor_gor
name: Gorilla gorilla gorilla
accepted_name: Gorilla gorilla gorilla (Savage & Wyman, 1847)
rank: subspecies
authority: "Savage & Wyman, 1847"
parent_taxon: sp_gor_gorilla
rank_path: [Animalia, Chordata, Mammalia, Primates, Hominidae, Gorilla, Gorilla gorilla, Gorilla gorilla gorilla]
common_names: [Mountain gorilla, eastern gorilla]
habitat: [montane forest, bamboo forest]
geographic_scope: regional — Virunga Mountains, Uganda, Rwanda, DR Congo
time_period: extant
status: extant
iucn_status: "Critically Endangered (CR), assessed 2018"
notes: "Largest living primate; males up to ~200 kg. Population ~1,000 individuals. Recovery from near-extinction due to conservation efforts."
source: "IUCN Red List; Williamson et al. (2013)"
last_reviewed: "2026-11-30"
```

## References

- Wilson, D. E., & Reeder, D. M. (Eds.). (2005). *Mammal Species of the World* (3rd ed., 2 vols.). Johns Hopkins University Press.
- IUCN Red List of Threatened Species. <https://www.iucnredlist.org>.
- GBIF Backbone Taxonomy. <https://www.gbif.org>.
- Catalogue of Life. <https://www.catalogueoflife.org>.
