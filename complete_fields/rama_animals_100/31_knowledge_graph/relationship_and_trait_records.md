---
title: Relationship and Trait Records for the Zoological Knowledge Graph
corpus_id: animals
domain: 31_knowledge_graph
subdomain: relationships
topic: relationship-trait-records
document_type: record
biological_scale: multi
geographic_scope: global
evidence_type: mixed
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/31_knowledge_graph/relationship_and_trait_records.md
---

# Relationship and Trait Records for the Zoological Knowledge Graph

This file contains sample relationship and trait records in the format defined by `schema_and_record_format.md`. These records demonstrate how ecological, behavioral, and physiological relationships are encoded.

## Predator–prey relationships

### Record 1: Bengal tiger preys on chital deer

```yaml
relationship_id: rel_001
subject: sp_pan_tig_tig
predicate: preys_on
object: sp_axi_axi
strength: obligate
evidence: direct_observation
notes: "Bengal tigers primarily prey on chital (axis deer), sambar, and wild boar. Prey selection varies by region and prey availability."
source: "Sunquist & Sunquist (2002); Karanth & Nichols (1998)"
last_reviewed: "2026-11-30"
```

### Record 2: Common octopus preys on crustaceans

```yaml
relationship_id: rel_002
subject: sp_oct_vul
predicate: preys_on
object: "crustacea"
strength: obligate
evidence: direct_observation
notes: "Octopus feeds primarily on crabs, shrimp, and other crustaceans; also takes molluscs, fish, and other invertebrates."
source: "Mather & Anderson (1998); Smith et al. (2021)"
last_reviewed: "2026-11-30"
```

### Record 3: Bald eagle preys on fish

```yaml
relationship_id: rel_003
subject: sp_hal_leu
predicate: preys_on
object: "fish"
strength: obligate
evidence: direct_observation
notes: "Bald eagles feed primarily on fish, supplemented by waterfowl, carrion, and small mammals."
source: "Buehler (2000)"
last_reviewed: "2026-11-30"
```

## Mutualistic relationships

### Record 4: Western honey bee pollinates flowering plants

```yaml
relationship_id: rel_004
subject: sp_api_mel
predicate: pollinates
object: "angiosperms"
strength: obligate
evidence: direct_observation
notes: "Honey bees are generalist pollinators of many flowering plants; managed colonies are important for crop pollination."
source: "Seeley (1995); Klein et al. (2007)"
last_reviewed: "2026-11-30"
```

### Record 5: Oxpeckers clean large mammals

```yaml
relationship_id: rel_005
subject: "Buphagus erythrorhynchus"
predicate: mutualist_with
object: "large mammals (e.g., buffalo, giraffe, zebra)"
strength: facultative
evidence: direct_observation
notes: "Oxpeckers feed on ectoparasites and wound tissue; relationship benefits birds (food) and mammals (parasite removal), though some debate exists about whether they also harm by opening wounds."
source: "Weeks (2000)"
last_reviewed: "2026-11-30"
```

## Parasitic relationships

### Record 6: Liver fluke parasitizes mammals

```yaml
relationship_id: rel_006
subject: "Fasciola hepatica"
predicate: parasitizes
object: "mammals (e.g., cattle, sheep, humans)"
strength: obligate
evidence: direct_observation
notes: "Liver fluke infects the liver and bile ducts of mammals; lifecycle involves snail intermediate host and vegetation."
source: "Mas-Coma et al. (2009)"
last_reviewed: "2026-11-30"
```

## Mimicry relationships

### Record 7: Viceroy butterfly mimics monarch butterfly

```yaml
relationship_id: rel_007
subject: "Limenitis archippus"
predicate: mimics
object: "Danaus plexippus"
strength: obligate
evidence: comparative
notes: "Viceroy resembles monarch; historically classified as Batesian mimicry (viceroy palatable, monarch unpalatable), but recent evidence suggests viceroy is also unpalatable, making this Müllerian mimicry. Classification is debated."
source: "Ritland (1991); Roe et al. (2013)"
last_reviewed: "2026-11-30"
```

## Trait records

### Trait 1: Body size of blue whale

```yaml
trait_id: tr_001
taxon: sp_bal_mus
trait_name: body length
category: morphological
measurement: "up to ~30 m (maximum recorded)"
value_type: quantitative
notes: "Largest animal ever known; size varies by population and sex; females slightly larger than males."
source: "Jefferson et al. (2015)"
last_reviewed: "2026-11-30"
```

### Trait 2: Tool use in common octopus

```yaml
trait_id: tr_002
taxon: sp_oct_vul
trait_name: tool use
category: behavioral
measurement: qualitative
evidence: direct_observation
notes: "Octopus has been observed carrying coconut shells for shelter and using tools; considered one of the most intelligent invertebrates."
source: "Mather (2008); Finn et al. (2009)"
last_reviewed: "2026-11-30"
```

### Trait 3: Echolocation in bats

```yaml
trait_id: tr_003
taxon: "Chiroptera"
trait_name: echolocation
category: sensory
measurement: qualitative
evidence: direct_observation
notes: "Most bats use echolocation for navigation and prey detection; frequency-modulated (FM) or constant-frequency (CF) calls; some species have extremely high-frequency calls (>100 kHz)."
source: "Neuweiler (2000); Jones & Holderied (2007)"
last_reviewed: "2026-11-30"
```

### Trait 4: Countercurrent heat exchange in flippers

```yaml
trait_id: tr_004
taxon: "marine mammals"
trait_name: countercurrent heat exchange
category: physiological
measurement: qualitative
evidence: comparative
notes: "Arteries and veins in flippers are arranged in parallel; heat from outgoing arterial blood warms incoming venous blood, conserving heat. Found in seals, whales, and other marine mammals."
source: "Schmidt-Nielsen (1997)"
last_reviewed: "2026-11-30"
```

### Trait 5: Neoteny in axolotl

```yaml
trait_id: tr_005
taxon: sp_amb_mex
trait_name: neoteny
category: developmental
measurement: qualitative
evidence: direct_observation
notes: "Axolotl retains larval features (external gills, aquatic life, fin folds) throughout life; fails to undergo metamorphosis under normal conditions. Neoteny is a form of heterochrony."
source: "Smith & Ecay (2019); Duellman & Trueb (1986)"
last_reviewed: "2026-11-30"
```

### Trait 6: Migration in chinook salmon

```yaml
trait_id: tr_006
taxon: "Oncorhynchus tshawytscha"
trait_name: anadromous migration
category: behavioral
measurement: qualitative
evidence: direct_observation
notes: "Chinook salmon migrate from freshwater birth to ocean feeding grounds and return to freshwater to spawn; use olfactory cues for homing."
source: "Quinn (2005)"
last_reviewed: "2026-11-30"
```

### Trait 7: eusociality in honey bees

```yaml
trait_id: tr_007
taxon: sp_api_mel
trait_name: eusociality
category: behavioral
measurement: qualitative
evidence: direct_observation
notes: "Honey bees are eusocial: overlapping generations, cooperative brood care, reproductive division of labor (queen vs. workers). Colony can exceed 50,000 individuals."
source: "Seeley (1995); Wilson (1971)"
last_reviewed: "2026-11-30"
```

## Distribution records

### Record 8: Blue whale distribution

```yaml
distribution_id: dist_001
taxon: sp_bal_mus
geographic_scope: global
description: "Found in all major oceans; migrates between high-latitude feeding grounds and low-latitude breeding grounds."
source: "IUCN Red List; Jefferson et al. (2015)"
date: "2020"
```

### Record 9: Axolotl distribution

```yaml
distribution_id: dist_002
taxon: sp_amb_mex
geographic_scope: local
description: "Native to Lake Xochimilco and surrounding canals in Mexico City; wild population severely declined due to urbanization, pollution, and invasive species."
source: "IUCN Red List; Tovar-Gómez et al. (2018)"
date: "2020"
```

## Conservation records

### Record 10: Mountain gorilla conservation

```yaml
conservation_id: cons_001
taxon: sp_gor_gorilla
iucn_status: "Critically Endangered (CR)"
assessment_date: "2018"
trend: "increasing (slow recovery)"
major_threats: ["habitat loss", "poaching", "disease", "human-wildlife conflict"]
source: "IUCN Red List; Williamson et al. (2013)"
```

### Record 11: Blue whale conservation

```yaml
conservation_id: cons_002
taxon: sp_bal_mus
iucn_status: "Endangered (EN)"
assessment_date: "2018"
trend: "increasing (recovery from whaling)"
major_threats: ["ship strikes", "entanglement in fishing gear", "noise pollution", "climate change"]
source: "IUCN Red List; Branch et al. (2015)"
```

## References

- IUCN Red List of Threatened Species. <https://www.iucnredlist.org>.
- GBIF Backbone Taxonomy. <https://www.gbif.org>.
- Catalogue of Life. <https://www.catalogueoflife.org>.
- Specific references cited within records.
