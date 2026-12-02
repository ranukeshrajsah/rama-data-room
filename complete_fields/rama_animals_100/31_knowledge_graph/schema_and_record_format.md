---
title: Knowledge Graph Schema and Record Format for Zoological Entities
corpus_id: animals
domain: 31_knowledge_graph
subdomain: schema
topic: knowledge-graph-schema
document_type: record
biological_scale: multi
geographic_scope: global
evidence_type: taxonomy
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/31_knowledge_graph/schema_and_record_format.md
---

# Knowledge Graph Schema and Record Format for Zoological Entities

This document defines the schema for structured zoological records in the knowledge graph. Records are stored as Markdown documents with YAML-like metadata blocks and tabular or list-based content. The schema supports taxa, traits, relationships, distributions, conservation status, and literature references.

## Entity types

### Taxon entity

Represents a taxonomic unit (species, genus, family, order, class, phylum, clade).

```yaml
taxon_id: <unique identifier, e.g., "sp_000123">
name: <accepted scientific name>
authority: <taxonomic authority and date>
rank: <species|genus|family|order|class|phylum|clade>
parent_taxon: <taxon_id of parent>
rank_path: [<kingdom>, <phylum>, <class>, <order>, <family>, <genus>, <species>]
synonyms: [<list of synonyms>]
common_names: [<list of common names>]
status: <extant|extinct|possibly extinct>
type_specimen: <museum and accession number if known>
source: <primary taxonomic reference>
last_reviewed: <date>
```

### Trait entity

Represents a biological trait or characteristic.

```yaml
trait_id: <unique identifier>
name: <trait name, e.g., "body size", "diet", "activity pattern">
category: <morphological|physiological|behavioral|ecological|genetic>
measurement: <units or qualitative scale>
homology: <homologous|analogous|unknown>
source: <reference>
```

### Relationship entity

Represents a relationship between entities.

```yaml
relationship_id: <unique identifier>
subject: <taxon_id or trait_id>
predicate: <relationship type>
object: <taxon_id or trait_id>
strength: <obligate|facultative|weak|unknown>
evidence: <direct observation|comparative|genetic|fossil|model>
source: <reference>
```

### Distribution entity

Represents geographic distribution information.

```yaml
distribution_id: <unique identifier>
taxon: <taxon_id>
geographic_scope: <global|regional|local>
range_description: <text description>
coordinates: <bounding box or polygon if available>
elevation_range: <min-max>
habitat: <habitat types>
source: <reference>
date: <observation or assessment date>
```

### Conservation entity

Represents conservation status and assessment.

```yaml
conservation_id: <unique identifier>
taxon: <taxon_id>
assessor: <organization, e.g., IUCN>
status: <category>
criteria: <IUCN criteria met>
assessment_date: <date>
trend: <increasing|stable|decreasing|unknown>
major_threats: [<list>]
source: <reference>
```

## Relationship types

### Taxonomic relationships

- `is_a`: taxon is a member of a higher taxon (e.g., species is_a genus).
- `synonym_of`: taxon name is a synonym of another name.
- `has_subspecies`: taxon has subspecies.
- `has_ectoparasite`: taxon hosts ectoparasites.
- `has_endoparasite`: taxon hosts endoparasites.
- `is_vector_of`: taxon transmits disease.

### Ecological relationships

- `preys_on`: predator-prey relationship.
- `is_preyed_by`: inverse of preys_on.
- `competes_with`: competitive relationship.
- `mutualist_with`: mutualistic relationship.
- `parasitizes`: parasite-host relationship.
- `commensal_with`: commensal relationship.
- `amensal_with`: amensal relationship.
- `pollinates`: pollinator-plant relationship.
- `disperses`: seed or propagule dispersal.
- `hosts`: host-parasite relationship (from host perspective).

### Behavioral relationships

- `mimics`: mimicry relationship.
- `is_mimicked_by`: inverse of mimics.
- `symbiotic_with`: symbiosis.
- `cooperates_with`: cooperative behavior.
- `aggressive_toward`: aggression.

### Physiological relationships

- `requires_habitat`: habitat requirement.
- `tolerates`: environmental tolerance.
- `cannot_tolerate`: environmental intolerance.
- `produces`: produces a substance (e.g., venom, pheromone).
- `uses`: uses a resource or strategy.

### Evolutionary relationships

- `evolved_from`: evolutionary ancestor.
- `gave_rise_to`: evolutionary descendant.
- `convergent_with`: convergent evolution.
- `homologous_to`: homologous trait.
- `analogous_to`: analogous trait.

## Evidence categories

Each relationship should carry an evidence category:

- `direct_observation`: observed in field or lab.
- `comparative`: inferred from comparative analysis.
- `genetic`: supported by genetic data.
- `fossil`: supported by fossil evidence.
- `model`: inferred from models.
- `expert_synthesis`: expert consensus.
- `traditional_knowledge`: indigenous or traditional knowledge.
- `hypothesis`: proposed but not confirmed.
- `disputed`: evidence is conflicting.
- `unverified`: not yet verified.

## Record quality rules

- Every taxon must have at least one source.
- Relationships must specify evidence category.
- Distribution data must include date and geographic scope.
- Conservation status must include assessment date and authority.
- Synonyms must be preserved, not deleted.
- Disputed classifications must be marked as disputed.

## References

- International Commission on Zoological Nomenclature. *International Code of Zoological Nomenclature* (4th ed., 1999).
- GBIF Backbone Taxonomy. <https://www.gbif.org>.
- Catalogue of Life. <https://www.catalogueoflife.org>.
- IUCN Red List. <https://www.iucnredlist.org>.
