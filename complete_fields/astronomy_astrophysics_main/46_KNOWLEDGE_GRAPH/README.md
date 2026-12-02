---
domain_id: AA-KG-002
title: Knowledge Graph — Seed Graph Loading Guide
version: 0.2
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: knowledge-graph-specialist
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/46_KNOWLEDGE_GRAPH/README.md
document_type: index
last_reviewed: 2026-11-24
---

# 46_KNOWLEDGE_GRAPH — Astronomy & Astrophysics Master Corpus

Machine-readable seed knowledge graph for the corpus.

| File | Contents |
|------|----------|
| `ontology.md` | Entity classes (26), relationship/predicate classes (24), ID conventions, JSON-LD mapping, ingest targets |
| `entities.json` | 276 entities with persistent IDs, type, key properties, evidence status, source |
| `relations.csv` | 349 typed edges: `subject_id,predicate,object_id,confidence,evidence_status,source,notes` |
| `README.md` | This file — loading instructions |

**ID scheme:** `<CLASS_PREFIX>-<NAME>` (e.g., `STAR-SUN`, `GAL-MILKY-WAY`,
`PPL-EINSTEIN`). Prefixes are defined in `ontology.md` §3. Note: earlier draft
IDs (`AAO-SUN`, `AAG-MILKY-WAY`) normalize to `STAR-SUN`, `GAL-MILKY-WAY`.

**Evidence discipline:** every edge carries `confidence` (0–1) and
`evidence_status` from `01_CORPUS_ARCHITECTURE/STANDARDS.md` §4. Filter edges
by these fields rather than treating all relationships as equal.









## Load into NetworkX (Python)

```python
import json, csv, networkx as nx

g = nx.DiGraph()
for e in json.load(open('entities.json'))['entities']:
    g.add_node(e['id'], **{k: v for k, v in e.items() if k != 'id'})

with open('relations.csv') as f:
    for row in csv.DictReader(f):
        g.add_edge(row['subject_id'], row['object_id'],
                   predicate=row['predicate'],
                   confidence=float(row['confidence']),
                   evidence_status=row['evidence_status'],
                   source=row['source'],
                   notes=row.get('notes', ''))

print(g.number_of_nodes(), g.number_of_edges())
# Example query: everything observed by LIGO
print([n for n in g.neighbors('INST-LIGO')])
```

## Load into Neo4j (Cypher)

```cypher
// One-time schema
CREATE CONSTRAINT entity_id IF NOT EXISTS
FOR (e:Entity) REQUIRE e.id IS UNIQUE;
```

```python
# Python driver — entities
from neo4j import GraphDatabase
import json, csv

driver = GraphDatabase.driver("bolt://localhost:7687", auth=("neo4j", "password"))
with driver.session() as s:
    for e in json.load(open('entities.json'))['entities']:
        s.run("""
            MERGE (n:Entity {id: $id})
            SET n.type = $type, n.label = $label,
                n.evidence_status = $es, n.source = $src,
                n.properties = $props
        """, id=e['id'], type=e['type'], label=e['label'],
           es=e['evidence_status'], src=e['source'],
           props=json.dumps(e.get('properties', {})))

    with open('relations.csv') as f:
        for row in csv.DictReader(f):
            s.run("""
                MATCH (a:Entity {id: $s}), (b:Entity {id: $o})
                MERGE (a)-[r:REL {predicate: $p}]->(b)
                SET r.confidence = $c, r.evidence_status = $es,
                    r.source = $src, r.notes = $n
            """, s=row['subject_id'], o=row['object_id'],
               p=row['predicate'], c=float(row['confidence']),
               es=row['evidence_status'], src=row['source'],
               n=row.get('notes', ''))
```

Notes:
- Predicate is stored as a `REL` type plus a `predicate` property because
  Neo4j relationship types cannot contain arbitrary strings without schema
  commitment; alternatively generate one relationship type per predicate.
- `confidence` and `evidence_status` are queryable edge properties, e.g.
  `MATCH ()-[r]->() WHERE r.evidence_status = 'DIRECTLY OBSERVED' RETURN r`.

## Load into RDF / JSON-LD

`entities.json` already carries a JSON-LD `@context`. Options:

1. **Direct JSON-LD ingest** — serve `entities.json` as JSON-LD; nodes are
   `urn:astro:kg:<id>` resources.
2. **CSV → N-Triples** — convert edges with a small script:

```python
import csv
P = 'http://www.w3.org/1999/02/22-rdf-syntax-ns#'
KG = 'urn:astro:kg:'
with open('relations.csv') as f, open('graph.nt', 'w') as out:
    for r in csv.DictReader(f):
        s, o = f'{KG}{r["subject_id"]}', f'{KG}{r["object_id"]}'
        out.write(f'<{s}> <{KG}rel/{r["predicate"]}> <{o}> .\n')
        out.write(f'<{s}#edge> <{KG}confidence> "{r["confidence"]}"^^<{P}langString> .\n')
```

(For production, use `xsd:float`/`xsd:string` datatypes and a proper
ontology namespace — see `ontology.md` §6.)

## Querying patterns

- **Evidence-filtered traversal:** only follow edges with
  `evidence_status IN ('DIRECTLY OBSERVED','EXPERIMENTALLY ESTABLISHED')`.
- **Provenance walks:** `discovered_by`/`predicted_by`/`measured_by` edges
  connect results to `PPL-*`/`INST-*`/`MIS-*` nodes.
- **Contested-claim detection:** edges with `CONTESTED`/`PRELIMINARY` status
  (e.g., `GAL-ANDROMEDA -merges_with-> GAL-MILKY-WAY`,
  `CP-H0 -challenges-> PROB-HUBBLE-TENSION`).

## Extending the seed graph

1. Pick the narrowest fitting class from `ontology.md` §3; claim a new
   `PREFIX-NAME` ID.
2. Add the entity record to `entities.json` (keep `type`, `properties`,
   `evidence_status`, `source`).
3. Add edges to `relations.csv` with confidence + evidence status + real
   source — never invent citations.
4. When corpus treatises exist (e.g., `20_COSMOLOGY/`), cross-link claims
   with `supports`/`challenges`/`explained_by` edges instead of duplicating.

## Known limitations of this seed

- 276 entities / 349 edges — expanded 2026-11-24 from the original
  50/48 skeleton to cover named stars, exoplanets, moons, small bodies,
  galaxies, nebulae, black holes, cosmic structures, transient phenomena,
  particles/elements/isotopes, constants, equations, laws, models,
  cosmological parameters, instruments, observatories, missions, scientists,
  publications, datasets, observations, measurements, hypotheses, problems,
  and discoveries. Deep coverage still comes from ingesting corpus
  treatises and catalogues.
- Expansion edges were machine-validated for endpoint existence and
  predicate vocabulary; spot-check evidence labels before downstream use.
- Some `properties` values are strings carrying uncertainty (e.g.,
  `"4.297e6 +/- 0.013e6"`) pending a structured-uncertainty schema.
- A few edges point to entities by catalog name inside `properties` only
  (e.g., Europa's parent Jupiter exists as `PLT-JUPITER`; Saturn as
  `PLT-SATURN`) — see `relations.csv` notes.
